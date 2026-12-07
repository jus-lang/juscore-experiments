# Plano do piloto manual — WorldCIST'27

**Estado: proposta,** para aprovação de Jefferson. Rascunho do agente (Claude Opus 5.5) em 07/12/2026, a revisar por Sostenes e Gelinton.

Identificador da tarefa: **a definir.**

## Pergunta

*O desenho dos diagnósticos do type checker afeta a capacidade de agentes gerarem código correto?*

O piloto é manual e exploratório e não depende do type checker. O M1 continua pausado até a submissão.

## Desenho

- 6 tarefas de reparo × 2 variantes de diagnóstico (D1 e D3) × 3 repetições = **36 execuções**.
- Um modelo, com temperatura fixa.
- Um prompt único, com a referência da linguagem (§3 a §9 da definição).

## Materiais (06/12)

Fonte: `jus-lang/juscore`, `docs/juscore-language-definition.md` (`0.1-draft4`), commit `55fd27f6fc51058083cf5fb1f73e21525af710fd`.

| Material | Arquivo | Autoria |
| --- | --- | --- |
| Seis tarefas de reparo | `tasks/R01` a `tasks/R06`, arquivo `.jus` | rascunho do agente, a revisar |
| Diagnósticos D1 e D3, escritos à mão a partir do catálogo (§10.3) | `diagnostic-d1.txt` e `diagnostic-d3.txt` em cada tarefa | enviados por Gelinton |
| Textos de *explanation*, só para o piloto | `explanations.json` (e dentro de cada D3) | Gelinton |
| Referência da linguagem (§3 a §9) | `reference/juscore-definition-s3-s9.md` | extração literal da definição |
| Prompt único | `prompt/prompt.md` | rascunho do agente, a revisar |

### Tarefas

Cada tarefa é um contrato de referência com um erro de compilação.

| Tarefa | Contrato | Erro | Código |
| --- | --- | --- | --- |
| R01 | Escrow (§11.2) | `seller` no lugar de `storage.seller` | E201 |
| R02 | TimeLockVault (§11.1) | `storage.balance` no lugar de `ctx.balance` | E204 |
| R03 | TimeLockVault (§11.1) | `Claimed` no lugar de `{ storage with state := Claimed }` | E301 |
| R04 | Escrow (§11.2) | `storage.price + 0` no lugar de `storage.price` | E302 |
| R05 | TimeLockVault (§11.1) | literal de `Result` sem o campo `ops` | E306 |
| R06 | Escrow (§11.2) | `match` sem o braço `Cancelled` | E401 |

### Variantes

As duas variantes seguem o protocolo (§3.1):

- **D1:** uma linha, com o código, a localização e a mensagem.
- **D3:** a mensagem, o trecho do código marcado, as notas, as localizações relacionadas, as sugestões de correção e a explicação do código.

### Prompt

`prompt/prompt.md` é igual em todas as execuções. Em cada combinação de tarefa e variante, ele recebe:

- o nome do arquivo;
- a referência;
- o contrato com o erro;
- o diagnóstico da variante.

## Cronograma

| Data | Atividade | Responsável |
| --- | --- | --- |
| 06/12 | Plano, tarefas e diagnósticos | Sostenes e Gelinton |
| 06/12, à noite | Aprovação do plano | Jefferson |
| 07/12 | Execução das 36 execuções, com um modelo e temperatura fixa. Registrar modelo, versão, data de corte e tokens | Gelinton |
| 08/12 | Avaliação, feita por cada um separadamente: a resposta compila pela definição? A especificação ficou intacta? Apareceu erro novo? Depois, resolver as divergências e registrar a concordância | Sostenes e Gelinton |
| 09/12 | Tabela e texto da seção 6 | Gelinton |
| 09/12 | Ameaças à validade do piloto | Sostenes |

A análise usa só estatística descritiva.

**Ponto de corte:** se as 36 execuções não estiverem prontas em 09/12, o artigo é submetido sem piloto, a partir da versão de 05/12.

## Questões para Jefferson decidir

Onde há proposta, ela já está nos materiais, mas depende da aprovação dele.

1. **Contratos e códigos.** O plano não diz quais usar. Proposta: TimeLockVault e Escrow, com E201, E204, E301, E302, E306 e E401, um código por tarefa, como no piloto mínimo do protocolo (§10).
2. **Lugar dos erros.** Proposta: só nos corpos dos entries, fora de `requires`/`ensures`, para que a correção não exija alterar a especificação.
3. **Códigos citados na referência.** O texto das §3 a §9 cita códigos de diagnóstico em 66 linhas (por exemplo, "gera E302"). O protocolo (§5.2) diz que a referência para agentes não traz o catálogo. Proposta: usar o texto sem alteração, como pede o plano.
4. **Uma resposta por execução.** Proposta: o modelo recebe o prompt uma vez e devolve o arquivo completo, num bloco de código, sem novas rodadas.
5. **Língua do prompt.** Proposta: instruções em português, a língua da definição. Os diagnósticos ficam em inglês, como manda a definição (§10).
6. **Nomes de arquivo.** Proposta: `vault.jus` e `escrow.jus`, os nomes usados nos exemplos da definição (§10.5 e §11.4).
7. **Sugestão de correção da R06.** O D3 da R06 usa a forma da §11.4 (`help: add an arm: '| Cancelled => ...'`), sem a edição exata que o protocolo (§3) prevê para o D3, porque um compilador não teria como saber o conteúdo do braço. Nas outras cinco tarefas, a sugestão traz a edição exata.
8. **Modelo e temperatura.** Ainda não foram definidos.
9. **Identificador da tarefa.** Ainda não foi definido.

## Texto original de Jefferson (05/12/2026)

> Piloto manual, exploratório (não depende do type checker):
>
> 06/12 — plano, tarefas e diagnósticos (Sostenes e Gelinton): seis tarefas de reparo a partir dos contratos de referência, cada uma com um erro de compilação. Os diagnósticos D1 e D3 são escritos à mão a partir do catálogo. Os textos de explanation são do Gelinton, só para o piloto. O prompt é único e traz a referência da linguagem (§3 a §9 da definição). Tudo em juscore-experiments/pilot-manual/. Eu aprovo o plano à noite.
>
> 07/12 — execução (Gelinton): 6 tarefas × 2 variantes × 3 repetições = 36 execuções, com um modelo e temperatura fixa. Registre modelo, versão, data de corte e tokens.
>
> 08/12 — avaliação (os dois, separadamente): a resposta compila pela definição? A especificação ficou intacta? Apareceu erro novo? Depois resolvemos as divergências e registramos a concordância.
>
> 09/12: tabela e texto da seção 6 (Gelinton) e ameaças à validade do piloto (Sostenes). Só estatística descritiva.
>
> Ponto de corte: se as 36 execuções não estiverem prontas em 09/12, submetemos sem piloto, a partir da versão de hoje. O M1 continua pausado até a submissão.
