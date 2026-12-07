# Piloto manual — registro dos artefatos

Fonte de todas as consultas: `jus-lang/juscore`, arquivo `docs/juscore-language-definition.md` (`0.1-draft4`), branch `m1-lexer-parser`, commit `55fd27f6fc51058083cf5fb1f73e21525af710fd`.

| Artefato | Origem | Autoria | Estado |
| --- | --- | --- | --- |
| `plano.md` | Plano de Jefferson (05/12/2026) e materiais desta pasta | rascunho do agente (Claude Opus 5.5), a revisar | proposta |
| `reference/juscore-definition-s3-s9.md` | Definição §3 a §9 (linhas 113 a 542), sem alteração | extração do agente | proposta |
| `prompt/prompt.md` | Plano de 06/12 | rascunho do agente (Claude Opus 5.5), a revisar | proposta |
| `explanations.json` | Textos de *explanation* de D3, um por código das tarefas (E201, E204, E301, E302, E306, E401), só para o piloto | Gelinton | proposta |
| `diagnostic-d1.txt` e `diagnostic-d3.txt` em `tasks/R01` a `tasks/R06` | Catálogo (definição §10.3); o texto de *explanation* vem de `explanations.json` | escritos à mão; enviados por Gelinton | proposta |
| `tasks/R01` a `tasks/R06` | Definição §11.1 (TimeLockVault) e §11.2 (Escrow); erros na tabela abaixo | rascunho do agente (Claude Opus 5.5), a revisar | proposta |

## Erro introduzido em cada tarefa

| Tarefa | Contrato | Linha: original → mutado | Código (§10.3) |
| --- | --- | --- | --- |
| R01 | Escrow (§11.2) | 34: `transfer(storage.seller, …)` → `transfer(seller, …)` | E201 |
| R02 | TimeLockVault (§11.1) | 31: `ctx.balance` → `storage.balance` | E204 |
| R03 | TimeLockVault (§11.1) | 32: `storage := { storage with state := Claimed }` → `storage := Claimed` | E301 |
| R04 | Escrow (§11.2) | 50: `storage.price` → `storage.price + 0` | E302 |
| R05 | TimeLockVault (§11.1) | 20: `{ ops := [], storage := storage }` → `{ storage := storage }` | E306 |
| R06 | Escrow (§11.2) | 54: braço `\| Cancelled => …` retirado | E401 |
