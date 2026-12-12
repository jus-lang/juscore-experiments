#!/usr/bin/env python3
"""Executa as 36 chamadas do piloto manual (identificador: pilot-manual).

Rascunho do agente (Claude Opus 5.5) de 09/12/2026, a revisar por Gelinton.
Estado: proposta.

Pelo AGENTS.md, as execuções NÃO podem rodar dentro de uma sessão de agente
com acesso ao repositório. Rode este script num terminal comum.

Uso:
    pip install anthropic
    ant auth login    # ou defina ANTHROPIC_API_KEY
    python3 pilot-manual/scripts/executar.py --montar DIR   # só monta os 12 prompts em DIR
    python3 pilot-manual/scripts/executar.py                # executa as 36 (ou as que faltam)

Cada execução é uma chamada nova à API: uma única mensagem do usuário, sem
histórico e sem prompt de sistema. O modelo é o claude-sonnet-5-5. O script
não envia temperature, effort nem thinking, para que valham os padrões do
fornecedor (decisão de Jefferson de 09/12/2026). Também não ativa a troca
automática de modelo em caso de recusa: uma recusa fica registrada com
stop_reason "refusal".

Cada resposta é gravada sem alteração em
runs/<tarefa>-<variante>-<repetição>.json, junto com o pedido enviado. Um
arquivo que já existe nunca é sobrescrito, e rodar o script de novo executa
só as execuções que faltam. Os erros da API vão para runs/erros.jsonl.

A ordem das execuções é sorteada uma vez, com semente registrada em
runs/execucao.json, como no protocolo (§6).

O script não mostra o texto das respostas, para não atrapalhar a avaliação
cega.
"""

import argparse
import hashlib
import json
import platform
import random
import re
import secrets
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

PILOTO = "pilot-manual"
BASE = Path(__file__).resolve().parent.parent  # pasta pilot-manual/
MODELO = "claude-sonnet-5-5"
MAX_TOKENS = 64000
VARIANTES = ("D1", "D3")
REPETICOES = (1, 2, 3)
PARAMETROS_OMITIDOS = ["temperature", "top_p", "top_k", "thinking", "output_config.effort"]
DATA_DE_CORTE = {
    "reliable_knowledge_cutoff": "Jun 2026",
    "training_data_cutoff": "Jun 2026",
    "fonte": "https://platform.claude.com/docs/en/about-claude/models/overview, consultada em 09/12/2026",
}
MARCADOR = re.compile(r"\{\{(ARQUIVO|REFERENCIA|CONTRATO|DIAGNOSTICOS)\}\}")


def ler(caminho):
    return caminho.read_text(encoding="utf-8")


def carregar_tarefas():
    tarefas = []
    for pasta in sorted((BASE / "tasks").iterdir()):
        if not pasta.is_dir():
            continue
        contratos = sorted(pasta.glob("*.jus"))
        if len(contratos) != 1:
            sys.exit(f"{pasta}: esperava um arquivo .jus, achei {len(contratos)}")
        tarefas.append({
            "tarefa": pasta.name[:3],
            "pasta": pasta.name,
            "arquivo": contratos[0].name,
            "contrato": ler(contratos[0]),
            "diagnosticos": {v: ler(pasta / f"diagnostic-{v.lower()}.txt") for v in VARIANTES},
        })
    if [t["tarefa"] for t in tarefas] != [f"R0{i}" for i in range(1, 7)]:
        sys.exit("esperava as tarefas R01 a R06 em tasks/")
    return tarefas


def montar_prompt(modelo_prompt, referencia, tarefa, variante):
    # Substituição numa única passada, para que o texto inserido nunca seja
    # lido como marcador. O \n final de cada arquivo inserido é retirado,
    # porque o modelo do prompt já põe a quebra de linha antes de cada ```.
    valores = {
        "ARQUIVO": tarefa["arquivo"],
        "REFERENCIA": referencia.rstrip("\n"),
        "CONTRATO": tarefa["contrato"].rstrip("\n"),
        "DIAGNOSTICOS": tarefa["diagnosticos"][variante].rstrip("\n"),
    }
    prompt = MARCADOR.sub(lambda m: valores[m.group(1)], modelo_prompt)
    if "{{" in prompt:
        sys.exit(f"{tarefa['tarefa']}-{variante}: sobrou um marcador {{...}} no prompt")
    return prompt


def sha256(texto):
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


def estado_git():
    try:
        commit = subprocess.run(["git", "-C", str(BASE), "rev-parse", "HEAD"],
                                capture_output=True, text=True, check=True).stdout.strip()
        mudancas = subprocess.run(["git", "-C", str(BASE), "status", "--porcelain", "--", "."],
                                  capture_output=True, text=True, check=True).stdout.strip()
        return {"commit": commit, "alteracoes_nao_commitadas_em_pilot_manual": bool(mudancas)}
    except (OSError, subprocess.CalledProcessError) as e:
        return {"erro": str(e)}


def agora():
    utc = datetime.now(timezone.utc)
    return utc.isoformat(), utc.astimezone().isoformat()


def gravar_novo(caminho, dados):
    # "x": falha se o arquivo já existir; nada é sobrescrito.
    with open(caminho, "x", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)
        f.write("\n")


def montar(destino, prompts):
    destino = Path(destino)
    destino.mkdir(parents=True, exist_ok=True)
    for nome, prompt in prompts.items():
        (destino / f"{nome}.md").write_text(prompt, encoding="utf-8")
    print(f"{len(prompts)} prompts gravados em {destino}")


def executar(args, tarefas, prompts, materiais):
    import anthropic  # importado só aqui, para que --montar funcione sem o SDK

    saida = Path(args.saida)
    saida.mkdir(parents=True, exist_ok=True)
    caminho_manifesto = saida / "execucao.json"
    por_nome = {f"{t['tarefa']}-{v}-{r}": (t, v, r)
                for t in tarefas for v in VARIANTES for r in REPETICOES}

    if caminho_manifesto.exists():
        manifesto = json.loads(ler(caminho_manifesto))
        ordem = manifesto["ordem"]
        if sorted(ordem) != sorted(por_nome) or manifesto["modelo"] != MODELO:
            sys.exit(f"{caminho_manifesto} não corresponde a este script")
        if manifesto["materiais_sha256"] != materiais:
            sys.exit("os materiais mudaram desde a primeira sessão (ver materiais_sha256 em "
                     f"{caminho_manifesto}); nada foi executado")
    else:
        manifesto = None
        semente = args.semente if args.semente is not None else secrets.randbits(32)
        ordem = sorted(por_nome)
        random.Random(semente).shuffle(ordem)

    pendentes = [n for n in ordem if not (saida / f"{n}.json").exists()]
    if not pendentes:
        print(f"As {len(ordem)} execuções já estão gravadas em {saida}.")
        return 0

    print(f"Modelo {MODELO}; {len(pendentes)} chamadas a fazer; saída em {saida}.")
    if not args.sim:
        if input("Executar? [s/N] ").strip().lower() not in ("s", "sim"):
            print("Nada foi executado.")
            return 1

    cliente = anthropic.Anthropic()
    info_modelo = cliente.models.retrieve(MODELO).to_dict(mode="json")

    if manifesto is None:
        criado_utc, criado_local = agora()
        gravar_novo(caminho_manifesto, {
            "piloto": PILOTO,
            "criado_utc": criado_utc,
            "criado_local": criado_local,
            "modelo": MODELO,
            "modelo_api": info_modelo,
            "data_de_corte_informada_pelo_fornecedor": DATA_DE_CORTE,
            "max_tokens": MAX_TOKENS,
            "parametros_omitidos": PARAMETROS_OMITIDOS,
            "sdk_anthropic": anthropic.__version__,
            "python": platform.python_version(),
            "git": estado_git(),
            "materiais_sha256": materiais,
            "semente": semente,
            "ordem": ordem,
        })

    gravadas = 0
    for k, nome in enumerate(pendentes, 1):
        tarefa, variante, repeticao = por_nome[nome]
        pedido = {
            "model": MODELO,
            "max_tokens": MAX_TOKENS,
            "messages": [{"role": "user", "content": prompts[f"{tarefa['tarefa']}-{variante}"]}],
        }
        inicio_utc, inicio_local = agora()
        try:
            with cliente.messages.stream(**pedido) as stream:
                mensagem = stream.get_final_message()
        except (anthropic.APIStatusError, anthropic.APIConnectionError) as e:
            with open(saida / "erros.jsonl", "a", encoding="utf-8") as f:
                f.write(json.dumps({
                    "execucao": nome,
                    "inicio_utc": inicio_utc,
                    "tipo": type(e).__name__,
                    "status": getattr(e, "status_code", None),
                    "mensagem": str(e),
                }, ensure_ascii=False) + "\n")
            print(f"[{k}/{len(pendentes)}] {nome}: erro da API ({type(e).__name__}); ver erros.jsonl")
            continue
        fim_utc, _ = agora()
        bruta = mensagem.to_dict(mode="json")
        gravar_novo(saida / f"{nome}.json", {
            "piloto": PILOTO,
            "execucao": nome,
            "tarefa": tarefa["tarefa"],
            "pasta_tarefa": tarefa["pasta"],
            "variante": variante,
            "repeticao": repeticao,
            "posicao_na_ordem": ordem.index(nome) + 1,
            "inicio_utc": inicio_utc,
            "inicio_local": inicio_local,
            "fim_utc": fim_utc,
            "sdk_anthropic": anthropic.__version__,
            "resumo": {
                "modelo_pedido": MODELO,
                "modelo_resposta": bruta.get("model"),
                "id_mensagem": bruta.get("id"),
                "stop_reason": bruta.get("stop_reason"),
                "stop_details": bruta.get("stop_details"),
                "tokens_entrada": bruta.get("usage", {}).get("input_tokens"),
                "tokens_saida": bruta.get("usage", {}).get("output_tokens"),
            },
            "pedido": pedido,
            "resposta_bruta": bruta,
        })
        gravadas += 1
        print(f"[{k}/{len(pendentes)}] {nome}: gravada")

    faltam = sum(1 for n in ordem if not (saida / f"{n}.json").exists())
    print(f"Gravadas nesta sessão: {gravadas}. Faltam: {faltam} de {len(ordem)}.")
    return 0 if faltam == 0 else 2


def main():
    p = argparse.ArgumentParser(description="Execuções do piloto manual (36 chamadas à API).")
    p.add_argument("--montar", metavar="DIR",
                   help="só monta os 12 prompts (tarefa × variante) em DIR, sem chamar a API")
    p.add_argument("--saida", default=str(BASE / "runs"),
                   help="pasta das execuções (padrão: pilot-manual/runs)")
    p.add_argument("--semente", type=int,
                   help="semente do sorteio da ordem (padrão: aleatória, registrada em execucao.json)")
    p.add_argument("--sim", action="store_true", help="não pede confirmação antes de executar")
    args = p.parse_args()

    tarefas = carregar_tarefas()
    modelo_prompt = ler(BASE / "prompt" / "prompt.md")
    referencia = ler(BASE / "reference" / "juscore-definition-s3-s9.md")
    prompts = {f"{t['tarefa']}-{v}": montar_prompt(modelo_prompt, referencia, t, v)
               for t in tarefas for v in VARIANTES}
    materiais = {nome: sha256(prompt) for nome, prompt in sorted(prompts.items())}

    if args.montar:
        montar(args.montar, prompts)
        return 0
    return executar(args, tarefas, prompts, materiais)


if __name__ == "__main__":
    sys.exit(main())
