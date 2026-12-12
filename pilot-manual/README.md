# Piloto manual — registro dos artefatos

Fonte de todas as consultas: `jus-lang/juscore`, arquivo `docs/juscore-language-definition.md` (`0.1-draft4`), branch `m1-lexer-parser`, commit `55fd27f6fc51058083cf5fb1f73e21525af710fd`.

Os estados seguem a mensagem de Jefferson de 09/12/2026, reproduzida em `plano.md`. Nela, ele aprova os materiais e o plano, com ajustes.

| Artefato | Origem | Autoria | Estado |
| --- | --- | --- | --- |
| `plano.md` | Plano de Jefferson (05/12/2026), decisões dele de 09/12/2026 e materiais desta pasta | rascunho do agente (Claude Opus 5.5); ajustes de 09/12 a revisar | aprovado em 09/12, com ajustes; os ajustes ainda precisam de revisão de Sostenes e Gelinton |
| `avaliacao.md` | Critérios C1 a C4 da mensagem de Jefferson de 09/12/2026; mensagem de Jefferson sobre a avaliação da tarde de 09/12/2026, reproduzida em `plano.md`; mensagens de Jefferson da noite de 10/12/2026 e da noite de 11/12/2026, citadas em `avaliacao.md`; definição §3 a §11 | critérios e decisões de Jefferson; redação e procedimento: rascunho do agente (Claude Opus 5.5), a revisar | critérios decididos em 09/12; pontos 1, 2, 6 e 7 decididos na tarde de 09/12; ponto 6 completado e pontos 3, 4 e 5 declarados irrelevantes pelos dados na mensagem da noite de 10/12; mapeamento aberto em 11/12 e piloto com a avaliação de Gelinton, pela mensagem da noite de 11/12; duas dúvidas abertas para a versão final; o restante do procedimento em proposta |
| `runs/` | Saídas brutas das 36 execuções de 09/12/2026 e `execucao.json`, gravados por `scripts/executar.py`, sem edição | execução: Gelinton | incluídas no PR #1 a pedido de Jefferson (mensagem da noite de 11/12, reproduzida em `avaliacao.md`) |
| `avaliacao-cega/planilha-modelo.csv` | Gerada por `scripts/cegar.py` em 09/12; coluna `variante_revelada` acrescentada à mão pelo agente na noite de 09/12 | agente (Claude Opus 5.5), a revisar | coluna decidida na tarde de 09/12 |
| `reference/juscore-definition-s3-s9.md` | Definição §3 a §9 (linhas 113 a 542), sem alteração | extração do agente | aprovado em 09/12 |
| `prompt/prompt.md` | Plano de 06/12 | rascunho do agente (Claude Opus 5.5), a revisar | aprovado em 09/12 |
| `explanations.json` | Textos de *explanation* de D3, um por código das tarefas (E201, E204, E301, E302, E306, E401), só para o piloto | Gelinton | aprovado em 09/12 |
| `diagnostic-d1.txt` e `diagnostic-d3.txt` em `tasks/R01` a `tasks/R06` | Catálogo (definição §10.3); o texto de *explanation* vem de `explanations.json` | escritos à mão; enviados por Gelinton | aprovado em 09/12 |
| `tasks/R01` a `tasks/R06` | Definição §11.1 (TimeLockVault) e §11.2 (Escrow); erros na tabela abaixo | rascunho do agente (Claude Opus 5.5), a revisar | aprovado em 09/12 |
| `scripts/executar.py` | Plano (execução das 36); decisões de Jefferson de 09/12 sobre o modelo e o registro; `AGENTS.md` | rascunho do agente (Claude Opus 5.5), a revisar por Gelinton | proposta |
| `scripts/cegar.py` | Avaliação cega pedida por Jefferson em 09/12; procedimento em `avaliacao.md` | rascunho do agente (Claude Opus 5.5), a revisar por Gelinton | proposta |

## Execução e pacote cego

Rode os scripts num terminal comum, fora de qualquer sessão de agente (`AGENTS.md`). Rode-os depois do commit dos materiais, para que `runs/execucao.json` registre o commit usado.

```sh
pip install anthropic
ant auth login    # ou defina ANTHROPIC_API_KEY
python3 pilot-manual/scripts/executar.py --montar /tmp/prompts   # opcional: grava os 12 prompts para conferência, sem chamar a API
python3 pilot-manual/scripts/executar.py                         # 36 chamadas; pede confirmação
python3 pilot-manual/scripts/cegar.py --pacote PASTA --mapeamento ARQUIVO.csv
```

- `executar.py` grava cada execução em `runs/<tarefa>-<variante>-<repetição>.json`. Cada arquivo traz o pedido, a resposta bruta, o ID do modelo pedido e o devolvido, a data e a hora, os tokens e o `stop_reason`.
- `runs/execucao.json` registra:
  - a semente e a ordem sorteada;
  - os parâmetros e a data de corte informada pelo fornecedor;
  - as versões do SDK e do Python;
  - o commit e o hash de cada um dos 12 prompts.
- Se uma chamada falhar, o erro vai para `runs/erros.jsonl`. Rodar o script de novo executa só as execuções que faltam, e nenhum arquivo é sobrescrito.
- As 36 execuções foram feitas em 09/12/2026. Onde ficam as saídas brutas, o mapeamento e o pacote está no ponto 7 de `avaliacao.md`: `lacrado/` fica fora do git, e `avaliacao-cega/` é o pacote dos avaliadores. `runs/` ficou fora do git até o mapeamento ser aberto e entra no PR #1 a pedido de Jefferson (11/12).

## Erro introduzido em cada tarefa

| Tarefa | Contrato | Linha: original → mutado | Código (§10.3) |
| --- | --- | --- | --- |
| R01 | Escrow (§11.2) | 34: `transfer(storage.seller, …)` → `transfer(seller, …)` | E201 |
| R02 | TimeLockVault (§11.1) | 31: `ctx.balance` → `storage.balance` | E204 |
| R03 | TimeLockVault (§11.1) | 32: `storage := { storage with state := Claimed }` → `storage := Claimed` | E301 |
| R04 | Escrow (§11.2) | 50: `storage.price` → `storage.price + 0` | E302 |
| R05 | TimeLockVault (§11.1) | 20: `{ ops := [], storage := storage }` → `{ storage := storage }` | E306 |
| R06 | Escrow (§11.2) | 54: braço `\| Cancelled => …` retirado | E401 |
