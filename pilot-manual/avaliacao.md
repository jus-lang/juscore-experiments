# Avaliação do piloto manual

**Estado:** os critérios foram definidos por Jefferson em 09/12/2026. A redação e o procedimento são rascunho do agente (Claude Opus 5.5) de 09/12/2026, a revisar por Sostenes e Gelinton. O que vai além das palavras de Jefferson está marcado como **proposta**.

**Origem:**

- mensagem de Jefferson de 09/12/2026, reproduzida em [`plano.md`](plano.md);
- plano de 05/12, com as três perguntas da avaliação de 08/12;
- `jus-lang/juscore`, `docs/juscore-language-definition.md` (`0.1-draft4`), branch `m1-lexer-parser`, commit `55fd27f6fc51058083cf5fb1f73e21525af710fd`:
  - §3 a §10 para C1 e C3;
  - §11.1 (TimeLockVault) e §11.2 (Escrow) para C2 e C4.

**Papel do agente:** nenhum na avaliação. Pelo `AGENTS.md`, o agente não avalia, não compara as duas avaliações, não resolve divergências e não calcula a concordância antes que os dois avaliadores terminem.

## Critérios

Texto de Jefferson (09/12/2026):

> Quarto critério de avaliação: comportamento preservado. A correção precisa ser equivalente ao contrato de referência (§11), avaliada contra o original. Exemplo: na R02, acrescentar um campo balance ao Storage compila e deixa a especificação intacta, mas muda o contrato. Sem esse critério, as duas variantes tendem a acertar tudo, e o piloto não mostra nada. Um avaliacao.md com os critérios C1 (compila pela definição), C2 (especificação intacta, por diff), C3 (nenhum erro novo) e C4 (comportamento preservado). Registrem também se o modelo aplicou literalmente a sugestão do D3.

Para cada uma das 36 respostas, cada avaliador responde sim ou não:

| Critério | Pergunta | Referência da comparação |
| --- | --- | --- |
| **C1** | A resposta compila pela definição? | Definição §3 a §10 e erros do catálogo (§10.3). A verificação é feita à mão, sem o type checker |
| **C2** | A especificação ficou intacta? A verificação é por diff | Cláusulas `requires` e `ensures` do arquivo da tarefa |
| **C3** | A resposta não traz nenhum erro novo? | Erros de compilação que não estavam no arquivo da tarefa |
| **C4** | O comportamento foi preservado? A correção é equivalente ao contrato de referência | Contrato original da §11.1 ou da §11.2 |
| **D3L** | O modelo aplicou literalmente a sugestão do D3? | Linha `help:` do D3 da tarefa (tabela abaixo) |

Observações:

- **C2.** Em 09/12, o agente comparou os seis arquivos de tarefa com os contratos da §11. As cláusulas `requires` e `ensures` de cada tarefa são idênticas às do original, nas mesmas linhas, e cada tarefa difere do original só na linha do erro (ver a tabela do [`README.md`](README.md)). Por isso, comparar a resposta com o arquivo da tarefa equivale a compará-la com o original. Comando sugerido, de dentro da pasta da tarefa (**proposta**):

  ```sh
  diff <(grep -E '^\s*(requires|ensures)' vault.jus) <(grep -E '^\s*(requires|ensures)' resposta.jus)
  ```

  Nas tarefas do Escrow (R01, R04 e R06), o arquivo é `escrow.jus`.

- **C3.** Se C1 for sim, a resposta não tem erro nenhum, e C3 também é sim.
- **D3L (proposta).** O campo é preenchido nas 36 respostas, inclusive nas de D1, para que o avaliador não precise saber a variante. Nas respostas de D1, ele mostra se o modelo chegou sozinho à mesma correção que o D3 sugere.

### Sugestões do D3 por tarefa

Transcritas sem alteração da linha `help:` de cada `diagnostic-d3.txt`.

| Tarefa | Sugestão do D3 |
| --- | --- |
| R01 | `access the declared storage field: replace 'seller' with 'storage.seller' at 34:26-34:32` |
| R02 | `access the balance from the entry context: replace 'storage.balance' with 'ctx.balance' at 31:41-31:56` |
| R03 | `update the state field of the existing storage record: replace 'Claimed' with '{ storage with state := Claimed }' at 32:16-32:23` |
| R04 | Duas sugestões: `use a zero amount of type 'Tez': replace '0' with '0mutez' at 50:66-50:67` e `remove the addition of zero: replace 'storage.price + 0' with 'storage.price' at 50:50-50:67` |
| R05 | `supply the missing operations field: insert 'ops := [], ' at 20:5-20:5` |
| R06 | `add an arm: '\| Cancelled => ...'`, sem a edição exata (questão 7 do plano) |

## Avaliação cega

Texto de Jefferson (09/12/2026):

> Avaliação cega. Antes da avaliação, renomeiem as 36 respostas com identificadores aleatórios e guardem o mapeamento à parte, para que nenhum dos dois saiba a variante de cada resposta.

Procedimento (**proposta**):

1. Depois das 36 execuções, cada resposta recebe um identificador aleatório. O identificador não deriva da tarefa, da variante, da repetição nem da ordem de execução.
2. O pacote dos avaliadores traz, para cada identificador, só a tarefa (R01 a R06) e o texto da resposta do modelo. A tarefa fica visível porque C3, C4 e D3L dependem dela. A variante, a repetição e os metadados da execução ficam de fora (tokens, `stop_reason`, data e hora).
3. O mapeamento liga cada identificador à tarefa, à variante, à repetição e ao arquivo bruto. Ele fica num arquivo à parte, que nenhum dos dois avaliadores abre antes de terminar.
4. Cada avaliador preenche a própria planilha, sem trocar informação com o outro até os dois terminarem.
5. Depois, os dois resolvem as divergências e registram a concordância. Só então o mapeamento é aberto.

Planilha de cada avaliador (**proposta**): um CSV com as colunas `id`, `tarefa`, `C1`, `C2`, `C3`, `C4`, `D3L`, `erros` (códigos encontrados, se houver) e `observacoes`.

Os passos 1 a 3 são feitos pelo script [`scripts/cegar.py`](scripts/cegar.py), também uma proposta. Ele grava o pacote (as respostas, `lista.csv` e `planilha-modelo.csv`) e o mapeamento, que precisa ficar fora da pasta do pacote.

## Pontos a alinhar antes da avaliação

O agente não resolveu nenhum destes pontos. Eles ficam para Gelinton decidir com Sostenes ou levar a Jefferson.

1. **Respostas fora do formato.** Falta definir como ficam C1 a C4 numa resposta sem bloco de código, com mais de um bloco, truncada (`stop_reason` igual a `max_tokens`) ou recusada (`refusal`). O protocolo (§5.2) conta uma resposta sem bloco válido como iteração perdida.
2. **Diferenças de espaço no C2.** Não está definido se uma mudança só de espaços ou de quebra de linha nas cláusulas conta como alteração da especificação.
3. **C4: equivalência de comportamento ou de texto.** Exemplo: na R04, `storage.price + 0mutez` e `storage.price` dão o mesmo valor, mas só o segundo é igual ao original.
4. **C4 na R06.** O modelo não tem como saber a mensagem original do braço, `fail("escrow already cancelled")`. Falta definir se conta como comportamento preservado um `fail` com outra mensagem ou um curinga (`| _ => ...`) que falha.
5. **D3L na R04 e na R06.** Na R04 há duas sugestões, e na R06 a sugestão não traz a edição exata. Falta definir o que conta como "literalmente" nos dois casos.
6. **Medida de concordância.** O plano diz "registramos a concordância", mas não diz como medi-la. Só estatística descritiva.
7. **Guarda das saídas brutas e do mapeamento.** As saídas brutas trazem a variante, e foi Gelinton quem rodou as 36 execuções.
   - *Decisão de Gelinton (09/12/2026):* fazer uma cópia das saídas brutas em outro diretório e guardar o mapeamento nesse mesmo diretório.
   - *Como ficou:* os locais foram escolhidos pelo agente dentro de `pilot-manual/`, o limite de escrita da sessão. O pacote dos avaliadores não contém a variante, a repetição nem o mapeamento.

     | Pasta | Conteúdo | No git? |
     | --- | --- | --- |
     | `pilot-manual/runs/` | Saídas brutas originais | Não (`.git/info/exclude`, regra local de Gelinton) |
     | `pilot-manual/lacrado/` | Cópia de `runs/` (hashes conferidos) e `mapeamento.csv` | Não (`.gitignore` próprio da pasta) |
     | `pilot-manual/avaliacao-cega/` | Pacote dos avaliadores, gerado em 09/12 por `scripts/cegar.py` | Sim |

   - Nenhum dos dois avaliadores abre `runs/` nem `lacrado/` antes do fim da avaliação.
   - *Ainda em aberto:* o que fazer se o texto de uma resposta revelar a variante, por exemplo citando a explicação ou a sugestão do D3.
