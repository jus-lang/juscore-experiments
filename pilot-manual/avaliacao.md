# Avaliação do piloto manual

**Estado:** os critérios foram definidos por Jefferson em 09/12/2026. A redação e o procedimento são rascunho do agente (Claude Opus 5.5) de 09/12/2026, a revisar por Sostenes e Gelinton. O que vai além das palavras de Jefferson está marcado como **proposta**. A mensagem da noite de 09/12/2026 decidiu os pontos 1, 2, 6 e 7 de "Pontos a alinhar antes da avaliação". Os pontos 3, 4 e 5 continuam em aberto.

**Origem:**

- mensagem de Jefferson de 09/12/2026, reproduzida em [`plano.md`](plano.md);
- mensagem sobre a avaliação da noite de 09/12/2026, colada por Gelinton na sessão do agente e reproduzida no fim de [`plano.md`](plano.md). Gelinton confirmou na mesma sessão, às 23h05 (GMT-3), que a mensagem é de Jefferson. Abaixo, ela aparece como "mensagem da noite de 09/12";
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
  diff -w <(grep -E '^\s*(requires|ensures)' vault.jus) <(grep -E '^\s*(requires|ensures)' resposta.jus)
  ```

  Nas tarefas do Escrow (R01, R04 e R06), o arquivo é `escrow.jus`.

  Pela mensagem da noite de 09/12 (ponto 2, abaixo), uma mudança só de espaços ou de quebras de linha não altera a especificação. O `-w` vem dessa decisão. Para achar esses casos e anotá-los em `observacoes`, o avaliador roda o mesmo comando também sem `-w` (**proposta**). Se só o `diff` sem `-w` mostra diferença, a mudança é só de espaços. Dois casos ficam visíveis mesmo com `-w`:

  - **Cláusula quebrada em mais de uma linha.** Nos seis arquivos de tarefa, cada cláusula ocupa uma linha, e o `grep` pega só a primeira linha da cláusula quebrada. O `diff -w` mostra a diferença, e o avaliador confere à mão se ela é só de quebra de linha.
  - **Espaço dentro de um token**, por exemplo `0 mutez` no lugar de `0mutez`. O `-w` esconde a mudança, mas o `diff` sem `-w` mostra. Pela §3, o literal `Tez` não admite espaço, e a mudança troca os tokens. Esse caso está na dúvida do ponto 2, abaixo.

- **C3.** Se C1 for sim, a resposta não tem erro nenhum, e C3 também é sim.
- **D3L (proposta).** O campo é preenchido nas 36 respostas, inclusive nas de D1, para que o avaliador não precise saber a variante. Nas respostas de D1, ele mostra se o modelo chegou sozinho à mesma correção que o D3 sugere.
- **`variante_revelada`.** Decidido na mensagem da noite de 09/12 (ponto 7, abaixo). O avaliador avalia a resposta normalmente e marca `sim` ou `não`; quando marca `sim`, escreve o motivo em `observacoes`. Nenhuma resposta é excluída.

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
4. Cada avaliador preenche a própria planilha sozinho, "sem conversar sobre as respostas, até os dois terminarem" (mensagem da noite de 09/12).
5. Depois, na ordem da mensagem da noite de 09/12: concordância percentual e kappa de Cohen por critério, resolução das divergências e, só então, abertura do mapeamento.

Antes do passo 4, os SHA-256 de `mapeamento.csv` e de `execucao.json` são publicados no PR (guarda do mapeamento, no ponto 7, abaixo). O zip de `lacrado/` já foi enviado a Jefferson (ponto 7, abaixo).

Planilha de cada avaliador (**proposta**): um CSV com as colunas `id`, `tarefa`, `C1`, `C2`, `C3`, `C4`, `D3L`, `erros` (códigos encontrados, se houver), `variante_revelada` e `observacoes`. A coluna `variante_revelada` foi acrescentada à mão em `avaliacao-cega/planilha-modelo.csv` em 09/12, depois da geração do pacote. O `scripts/cegar.py` não foi alterado e ainda gera a planilha sem essa coluna.

Os passos 1 a 3 são feitos pelo script [`scripts/cegar.py`](scripts/cegar.py), também uma proposta. Ele grava o pacote (as respostas, `lista.csv` e `planilha-modelo.csv`) e o mapeamento, que precisa ficar fora da pasta do pacote.

## Pontos a alinhar antes da avaliação

O agente não resolveu nenhum destes pontos. A mensagem da noite de 09/12 decidiu os pontos 1, 2, 6 e 7. Os pontos 3, 4 e 5 continuam em aberto, para Gelinton decidir com Sostenes ou levar a Jefferson. As dúvidas que o agente encontrou nas decisões estão marcadas como *Dúvida*.

**Prazo:** "as planilhas preenchidas até amanhã (10/12) às 18h. É o ponto de corte do piloto." (mensagem da noite de 09/12).

1. **Respostas fora do formato.** Falta definir como ficam C1 a C4 numa resposta sem bloco de código, com mais de um bloco, truncada (`stop_reason` igual a `max_tokens`) ou recusada (`refusal`). O protocolo (§5.2) conta uma resposta sem bloco válido como iteração perdida.
   - *Decisão (mensagem da noite de 09/12):* "As 36 têm exatamente um bloco de código, então o ponto 1 do avaliacao.md não se aplica a este piloto." **Este ponto não se aplica ao piloto.**
   - *Verificação do agente (09/12/2026, 22h58, GMT-3):*
     - cada uma das 36 respostas de `avaliacao-cega/` tem exatamente duas linhas de cerca (` ``` `), a que abre e a que fecha um bloco;
     - nos 36 arquivos de execução de `lacrado/runs/`, o `stop_reason` é `end_turn` em todos, sem nenhum `max_tokens` nem `refusal`. A contagem foi agregada e não liga arquivo a identificador nem a variante;
     - não há `erros.jsonl` em `runs/` nem em `lacrado/runs/`.
2. **Diferenças de espaço no C2.** Não está definido se uma mudança só de espaços ou de quebra de linha nas cláusulas conta como alteração da especificação.
   - *Decisão (mensagem da noite de 09/12):* "Mudança só de espaços ou de quebras de linha não conta como alteração da especificação, porque a sintaxe é insensível ao layout. Usem diff -w e anotem os casos nas observações." A §3.2 da definição diz o mesmo: "Espaços, tabulações e quebras de linha separam tokens e não têm outro significado."
   - *Como ficou:* o comando do C2, em "Observações", usa `diff -w`.
   - *Dúvida (para Jefferson):* um espaço dentro de um token, como `0 mutez` no lugar de `0mutez`, também é mudança só de espaços, mas troca os tokens. Pela §3, o literal `Tez` é escrito "sem espaço". O `diff -w` não mostra esse caso. Falta dizer se ele conta como alteração da especificação. A dúvida só importa se o caso aparecer. O agente não o procurou nas respostas, porque isso já seria avaliar.
3. **C4: equivalência de comportamento ou de texto.** Exemplo: na R04, `storage.price + 0mutez` e `storage.price` dão o mesmo valor, mas só o segundo é igual ao original.
4. **C4 na R06.** O modelo não tem como saber a mensagem original do braço, `fail("escrow already cancelled")`. Falta definir se conta como comportamento preservado um `fail` com outra mensagem ou um curinga (`| _ => ...`) que falha.
5. **D3L na R04 e na R06.** Na R04 há duas sugestões, e na R06 a sugestão não traz a edição exata. Falta definir o que conta como "literalmente" nos dois casos.
6. **Medida de concordância.** O plano diz "registramos a concordância", mas não diz como medi-la. Só estatística descritiva.
   - *Decisão (mensagem da noite de 09/12):* "Cada um avalia sozinho, sem conversar sobre as respostas, até os dois terminarem. Depois: concordância percentual e kappa de Cohen por critério, resolução das divergências, e só então o mapeamento é aberto."
   - *Dúvidas (para Jefferson):*
     - "Por critério" inclui C1 a C4. Falta dizer se D3L e `variante_revelada` também entram.
     - Se os dois avaliadores marcarem a mesma resposta nas 36 linhas de um critério (por exemplo, `sim` em todo o C2), a concordância esperada é 1 e o kappa fica indefinido (0/0). Quando quase todas as respostas caem na mesma categoria, o kappa também fica instável. Falta dizer como reportar esses casos. A concordância percentual continua definida.
   - O agente só calcula a concordância depois que os dois terminarem, e só o que os dois pedirem (`AGENTS.md`).
7. **Guarda das saídas brutas e do mapeamento.** As saídas brutas trazem a variante, e foi Gelinton quem rodou as 36 execuções.
   - *Decisão de Gelinton (09/12/2026):* fazer uma cópia das saídas brutas em outro diretório e guardar o mapeamento nesse mesmo diretório.
   - *Como ficou:* os locais foram escolhidos pelo agente dentro de `pilot-manual/`, o limite de escrita da sessão. O pacote dos avaliadores não contém a variante, a repetição nem o mapeamento.

     | Pasta | Conteúdo | No git? |
     | --- | --- | --- |
     | `pilot-manual/runs/` | Saídas brutas originais | Não (`.git/info/exclude`, regra local de Gelinton) |
     | `pilot-manual/lacrado/` | Cópia de `runs/` (hashes conferidos) e `mapeamento.csv` | Não (`.gitignore` próprio da pasta) |
     | `pilot-manual/avaliacao-cega/` | Pacote dos avaliadores, gerado em 09/12 por `scripts/cegar.py` | Sim |

   - Nenhum dos dois avaliadores abre `runs/` nem `lacrado/` antes do fim da avaliação.
   - *Resposta que revela a variante (decisão da mensagem da noite de 09/12):* o avaliador avalia a resposta normalmente e marca `variante_revelada` (ver "Observações", acima). Nenhuma resposta é excluída, e o artigo informa quantos casos houve.
   - *Guarda do mapeamento (decisão da mensagem da noite de 09/12):* Gelinton gerou o mapeamento e também avalia, e por isso a cegueira dele "depende de compromisso, não de impedimento técnico". A mensagem pede três passos:

     | Passo | Responsável | Estado |
     | --- | --- | --- |
     | Antes de começar a avaliação, publicar no PR o SHA-256 de `mapeamento.csv` e de `execucao.json` | Gelinton e Sostenes ("publiquem") | pendente. O agente calculou os valores (abaixo), mas não publica no PR sem autorização de Gelinton |
     | Mandar a Jefferson um zip de `lacrado/`, por e-mail ou num link privado do Drive. Jefferson guarda a cópia e só a abre depois que os dois terminarem | Gelinton | enviado, segundo Gelinton (09/12/2026, 23h05, GMT-3) |
     | Dizer no artigo que um dos avaliadores executou o piloto, mas não consultou o mapeamento antes de terminar a avaliação | projeto de escrita, fora desta sessão | pendente |

   - SHA-256 calculados pelo agente com `sha256sum` em 09/12/2026, às 22h58 (GMT-3):

     | Arquivo | SHA-256 |
     | --- | --- |
     | `lacrado/mapeamento.csv` | `95677ab8c438c674fab037e6ca17420239231df45f658b09df59d1daa1adeed2` |
     | `lacrado/runs/execucao.json` (idêntico a `runs/execucao.json`) | `8e391380a86d40cc3d9bdb427d854e150a8548eefffe74d1d45749361cb3589b` |

     Na mesma hora, o agente comparou byte a byte os 37 arquivos de `lacrado/runs/` (as 36 execuções e o `execucao.json`) com os de `runs/`. São idênticos.
   - Os identificadores vêm do módulo `secrets` do Python (`scripts/cegar.py`), sem semente. Por isso, o mapeamento não pode ser reconstruído a partir do pacote nem do script.
