#!/usr/bin/env python3
"""Prepara o pacote da avaliação cega do piloto manual (identificador: pilot-manual).

Rascunho do agente (Claude Opus 5.5) de 09/12/2026, a revisar por Gelinton.
Estado: proposta. O procedimento está em avaliacao.md, "Avaliação cega".

Uso:
    python3 pilot-manual/scripts/cegar.py --pacote DIR --mapeamento ARQUIVO.csv
        [--execucoes pilot-manual/runs]

Lê as 36 execuções gravadas por executar.py e grava em DIR:
    <ID>.md              o texto da resposta do modelo, sem alteração (só os
                         blocos de texto; os blocos de pensamento ficam de fora)
    lista.csv            o id e a tarefa de cada resposta
    planilha-modelo.csv  a planilha em branco que cada avaliador copia

Os identificadores são aleatórios, com 6 caracteres hexadecimais, e não
derivam da tarefa, da variante, da repetição nem da ordem de execução. Os
que contêm "D1" ou "D3" são descartados, para não parecerem o nome de uma
variante.

O mapeamento (id, tarefa, variante, repetição, arquivo bruto, stop_reason) vai
para ARQUIVO.csv, que precisa ficar fora de DIR. Nenhum dos avaliadores deve
abri-lo antes de terminar. O script não mostra o mapeamento nem o texto das
respostas, e nunca sobrescreve um pacote ou um mapeamento que já exista.
"""

import argparse
import csv
import json
import secrets
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent  # pasta pilot-manual/
ESPERADAS = sorted(f"R0{t}-{v}-{r}" for t in range(1, 7) for v in ("D1", "D3") for r in (1, 2, 3))
COLUNAS_PLANILHA = ["id", "tarefa", "C1", "C2", "C3", "C4", "D3L", "erros", "observacoes"]


def texto_da_resposta(bruta):
    # Junta os blocos de texto, na ordem, separados por uma linha em branco.
    # Numa resposta sem bloco de texto (por exemplo, uma recusa), o texto é vazio.
    return "\n\n".join(b["text"] for b in bruta.get("content", []) if b.get("type") == "text")


def main():
    p = argparse.ArgumentParser(description="Pacote da avaliação cega do piloto manual.")
    p.add_argument("--execucoes", default=str(BASE / "runs"),
                   help="pasta das execuções (padrão: pilot-manual/runs)")
    p.add_argument("--pacote", required=True, help="pasta nova do pacote dos avaliadores")
    p.add_argument("--mapeamento", required=True, help="arquivo CSV novo do mapeamento, fora do pacote")
    args = p.parse_args()

    execucoes = Path(args.execucoes)
    pacote = Path(args.pacote).resolve()
    mapeamento = Path(args.mapeamento).resolve()

    if pacote.exists() and any(pacote.iterdir()):
        sys.exit(f"{pacote} já existe e não está vazia; nada foi gravado")
    if mapeamento.exists():
        sys.exit(f"{mapeamento} já existe; nada foi gravado")
    if pacote == mapeamento.parent or pacote in mapeamento.parents:
        sys.exit("o mapeamento precisa ficar fora da pasta do pacote; nada foi gravado")

    encontradas = sorted(c.stem for c in execucoes.glob("R0?-D?-?.json"))
    faltando = sorted(set(ESPERADAS) - set(encontradas))
    sobrando = sorted(set(encontradas) - set(ESPERADAS))
    if faltando or sobrando:
        sys.exit(f"esperava as 36 execuções em {execucoes}. Faltam: {faltando or 'nenhuma'}. "
                 f"Sobram: {sobrando or 'nenhuma'}. Nada foi gravado")

    registros = []
    for nome in ESPERADAS:
        caminho = execucoes / f"{nome}.json"
        dados = json.loads(caminho.read_text(encoding="utf-8"))
        if dados.get("execucao") != nome:
            sys.exit(f"{caminho}: o campo 'execucao' não corresponde ao nome do arquivo")
        registros.append({
            "tarefa": dados["tarefa"],
            "variante": dados["variante"],
            "repeticao": dados["repeticao"],
            "arquivo_bruto": caminho.name,
            "stop_reason": dados["resposta_bruta"].get("stop_reason"),
            "texto": texto_da_resposta(dados["resposta_bruta"]),
        })

    # Um identificador hexadecimal pode conter "D1" ou "D3" por acaso, e isso
    # pareceria o nome de uma variante. Esses identificadores são descartados.
    ids = set()
    while len(ids) < len(registros):
        candidato = secrets.token_hex(3).upper()
        if "D1" not in candidato and "D3" not in candidato:
            ids.add(candidato)
    ids = list(ids)
    secrets.SystemRandom().shuffle(ids)
    for registro, ident in zip(registros, ids):
        registro["id"] = ident

    pacote.mkdir(parents=True, exist_ok=True)
    mapeamento.parent.mkdir(parents=True, exist_ok=True)
    ordenados = sorted(registros, key=lambda r: (r["tarefa"], r["id"]))

    for r in ordenados:
        with open(pacote / f"{r['id']}.md", "x", encoding="utf-8") as f:
            f.write(r["texto"])
    with open(pacote / "lista.csv", "x", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "tarefa"])
        w.writerows([r["id"], r["tarefa"]] for r in ordenados)
    with open(pacote / "planilha-modelo.csv", "x", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(COLUNAS_PLANILHA)
        w.writerows([r["id"], r["tarefa"]] + [""] * (len(COLUNAS_PLANILHA) - 2) for r in ordenados)
    with open(mapeamento, "x", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "tarefa", "variante", "repeticao", "arquivo_bruto", "stop_reason"])
        w.writerows([r["id"], r["tarefa"], r["variante"], r["repeticao"], r["arquivo_bruto"],
                     r["stop_reason"]] for r in ordenados)

    print(f"Pacote com {len(ordenados)} respostas em {pacote}.")
    print(f"Mapeamento gravado em {mapeamento}. Não o abra antes do fim da avaliação.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
