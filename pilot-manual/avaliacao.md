# Avaliação do piloto manual

**Estado:** os critérios foram definidos por Jefferson em 09/12/2026. A redação e o procedimento são rascunho do agente (Claude Opus 5.5) de 09/12/2026, a revisar por Sostenes e Gelinton. O que vai além das palavras de Jefferson está marcado como **proposta**. A mensagem da tarde de 09/12/2026 decidiu os pontos 1, 2, 6 e 7 de "Pontos a alinhar antes da avaliação". A mensagem da noite de 10/12/2026 completou o ponto 6 e registrou que os dados tornaram os pontos 3, 4 e 5 irrelevantes. Pela mensagem de Jefferson da noite de 11/12/2026, o mapeamento foi aberto em 11/12, e o piloto segue com uma avaliação. O fio dessas mensagens, colado por Gelinton em 11/12, resolveu a maior parte das dúvidas (marcadas como *Resolvida*). Ficam duas dúvidas para a versão final: o kappa (ponto 6) e a cegueira de Sostenes ("Como terminou", em "Avaliação cega").

**Origem:**

- mensagem de Jefferson de 09/12/2026, reproduzida em [`plano.md`](plano.md);
- fio das mensagens de Jefferson para Gelinton e Sostenes, colado por Gelinton na sessão do agente em 11/12/2026, entre 20h22 e 20h28 (GMT-3). O fio mostra os horários, mas não as datas. As datas abaixo vêm dos prazos citados em cada mensagem;
- mensagem de Jefferson sobre a avaliação, de 09/12/2026, reproduzida no fim de [`plano.md`](plano.md). Gelinton a colou na sessão do agente às 22h57 (GMT-3) e confirmou às 23h05 que ela é de Jefferson. Pelo fio, ela foi enviada às 14h49 ("boa tarde"). Até 11/12, este arquivo a chamava de mensagem "da noite de 09/12". Abaixo, ela aparece como "mensagem da tarde de 09/12";
- mensagem de Jefferson da noite de 10/12/2026 ("boa noite"; "Para amanhã (11/12)"). Gelinton colou na sessão do agente, em 11/12/2026, às 14h11 (GMT-3), só a parte com as tarefas de 11/12, sem o remetente. O fio mostra que ela é de Jefferson e que começa assim: "Recebi a sua planilha e o zip." Abaixo, ela aparece como "mensagem da noite de 10/12";
- mensagem de Jefferson de 11/12/2026, às 19h06, colada por Gelinton na sessão do agente às 19h52 (GMT-3), só o trecho abaixo, e depois no fio. Abaixo, ela aparece como "mensagem da noite de 11/12". O trecho sobre o PR, sem alteração:

  > Gelinton, até amanhã (12/12) às 18h: no PR #1 do juscore-experiments, inclua as saídas brutas (runs/) e atualize o avaliacao.md: os hashes já estão publicados, o mapeamento foi aberto em 11/12, e o piloto segue com uma avaliação.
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

  Pela mensagem da tarde de 09/12 (ponto 2, abaixo), uma mudança só de espaços ou de quebras de linha não altera a especificação. O `-w` vem dessa decisão. Para achar esses casos e anotá-los em `observacoes`, o avaliador roda o mesmo comando também sem `-w` (**proposta**). Se só o `diff` sem `-w` mostra diferença, a mudança é só de espaços. Dois casos ficam visíveis mesmo com `-w`:

  - **Cláusula quebrada em mais de uma linha.** Nos seis arquivos de tarefa, cada cláusula ocupa uma linha, e o `grep` pega só a primeira linha da cláusula quebrada. O `diff -w` mostra a diferença, e o avaliador confere à mão se ela é só de quebra de linha.
  - **Espaço dentro de um token**, por exemplo `0 mutez` no lugar de `0mutez`. O `-w` esconde a mudança, mas o `diff` sem `-w` mostra. Pela §3, o literal `Tez` não admite espaço, e a mudança troca os tokens. Esse caso está na dúvida do ponto 2, abaixo.

- **C3.** Se C1 for sim, a resposta não tem erro nenhum, e C3 também é sim.
- **D3L (proposta).** O campo é preenchido nas 36 respostas, inclusive nas de D1, para que o avaliador não precise saber a variante. Nas respostas de D1, ele mostra se o modelo chegou sozinho à mesma correção que o D3 sugere.
- **`variante_revelada`.** Decidido na mensagem da tarde de 09/12 (ponto 7, abaixo). O avaliador avalia a resposta normalmente e marca `sim` ou `não`; quando marca `sim`, escreve o motivo em `observacoes`. Nenhuma resposta é excluída.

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
4. Cada avaliador preenche a própria planilha sozinho, "sem conversar sobre as respostas, até os dois terminarem" (mensagem da tarde de 09/12).
5. Depois, na ordem da mensagem da tarde de 09/12: concordância por critério (ponto 6, abaixo), resolução das divergências e, só então, abertura do mapeamento.

Antes do passo 4, os SHA-256 de `mapeamento.csv` e de `execucao.json` são publicados no PR (guarda do mapeamento, no ponto 7, abaixo). Os dois passos da guarda que cabem antes da avaliação já foram feitos: os hashes estão no PR #1, e o zip de `lacrado/` foi enviado a Jefferson (ponto 7, abaixo).

**Como terminou (mensagem da noite de 11/12):** "os hashes já estão publicados, o mapeamento foi aberto em 11/12, e o piloto segue com uma avaliação." Com uma avaliação só, o passo 5 não tem concordância a calcular nem divergências a resolver.

- *Resolvida (mensagens da noite de 10/12 e da noite de 11/12):* a dúvida sobre de quem é a avaliação, quem abriu o mapeamento e se a planilha estava completa antes da abertura.
  - A avaliação é a de Gelinton, e quem abriu o mapeamento foi Jefferson: "Abri o mapeamento hoje e cruzei com a avaliação do Gelinton" (noite de 11/12).
  - Jefferson recebeu a planilha de Gelinton e o zip de `lacrado/` na noite de 10/12 e escreveu: "Não abri o mapeamento." A abertura foi em 11/12.
  - Declaração de Gelinton na sessão do agente, em 11/12/2026, às 20h39 (GMT-3): "confirmo que não consultei o mapeamento antes de terminar." Às 22h05, Gelinton completou: "declarei que não consultei o mapeamento nem runs/ antes de terminar." A frase de 20h39 citava só o mapeamento. A de 22h05 inclui também `runs/`, que traz a variante no nome de cada arquivo. Às 22h08, Gelinton confirmou: "Confirmo que também não abri o runs/ antes de terminar." Ver o terceiro passo da guarda, no ponto 7.
- *Resultado, relatado por Jefferson:* "A sua planilha dá 'sim' em tudo, inclusive no D3L" (noite de 10/12). "D1 e D3 tiveram 100% de sucesso (18 de 18 cada), e em todas as execuções com D1 o modelo fez sozinho a correção que o D3 sugeriria" (noite de 11/12). A planilha não está no repositório, e o agente não a viu.
- *Avaliação de Sostenes (noite de 11/12):* "como o resultado já está no artigo, ela não entra nesta versão. Se você ainda não leu a seção 6, pode terminar a planilha sem lê-la, e ela entra na versão final se o artigo for aceito."
- *Dúvida (para Jefferson), para a versão final:* desde o commit `2a74472`, `runs/` está no PR #1. Cada arquivo traz a variante no nome e o mesmo texto de resposta do pacote cego, e por isso revela a variante de cada resposta. Para a avaliação de Sostenes ficar cega, ele também precisa evitar `runs/`, e não só a seção 6. Pela mensagem da noite de 10/12, `runs/` só entraria no PR depois da avaliação de Sostenes. A mensagem da noite de 11/12 mudou essa ordem.

Planilha de cada avaliador (**proposta**): um CSV com as colunas `id`, `tarefa`, `C1`, `C2`, `C3`, `C4`, `D3L`, `erros` (códigos encontrados, se houver), `variante_revelada` e `observacoes`. A coluna `variante_revelada` foi acrescentada à mão em `avaliacao-cega/planilha-modelo.csv` em 09/12, depois da geração do pacote. O `scripts/cegar.py` não foi alterado e ainda gera a planilha sem essa coluna.

Os passos 1 a 3 são feitos pelo script [`scripts/cegar.py`](scripts/cegar.py), também uma proposta. Ele grava o pacote (as respostas, `lista.csv` e `planilha-modelo.csv`) e o mapeamento, que precisa ficar fora da pasta do pacote.

## Pontos a alinhar antes da avaliação

O agente não resolveu nenhum destes pontos. A mensagem da tarde de 09/12 decidiu os pontos 1, 2, 6 e 7. A mensagem da noite de 10/12 completou o ponto 6 e registrou que os dados tornaram os pontos 3, 4 e 5 irrelevantes. As dúvidas que o agente encontrou nas decisões estão marcadas como *Dúvida*. As que o fio de 11/12 resolveu estão marcadas como *Resolvida*. Nos pontos 2 e 3, a resolução é dedução do agente.

**Prazo:** "as planilhas preenchidas até amanhã (10/12) às 18h. É o ponto de corte do piloto." (mensagem da tarde de 09/12).

**Depois do prazo (mensagem da noite de 10/12):** "Depois que o Sostenes entregar: concordância, resolução das divergências e só então o mapeamento é aberto." Sobre a seção 6 do artigo, a mesma mensagem diz: "Se o Sostenes não entregar até meio-dia, escreva com uma avaliação só e diga isso no texto." Na mesma mensagem, Jefferson estendeu o prazo de Sostenes: "O prazo dele foi estendido até amanhã ao meio-dia", isto é, até 11/12. A mensagem da noite de 11/12 informa que "o piloto segue com uma avaliação".

1. **Respostas fora do formato.** Falta definir como ficam C1 a C4 numa resposta sem bloco de código, com mais de um bloco, truncada (`stop_reason` igual a `max_tokens`) ou recusada (`refusal`). O protocolo (§5.2) conta uma resposta sem bloco válido como iteração perdida.
   - *Decisão (mensagem da tarde de 09/12):* "As 36 têm exatamente um bloco de código, então o ponto 1 do avaliacao.md não se aplica a este piloto." **Este ponto não se aplica ao piloto.**
   - *Verificação do agente (09/12/2026, 22h58, GMT-3):*
     - cada uma das 36 respostas de `avaliacao-cega/` tem exatamente duas linhas de cerca (` ``` `), a que abre e a que fecha um bloco;
     - nos 36 arquivos de execução de `lacrado/runs/`, o `stop_reason` é `end_turn` em todos, sem nenhum `max_tokens` nem `refusal`. A contagem foi agregada e não liga arquivo a identificador nem a variante;
     - não há `erros.jsonl` em `runs/` nem em `lacrado/runs/`.
2. **Diferenças de espaço no C2.** Não está definido se uma mudança só de espaços ou de quebra de linha nas cláusulas conta como alteração da especificação.
   - *Decisão (mensagem da tarde de 09/12):* "Mudança só de espaços ou de quebras de linha não conta como alteração da especificação, porque a sintaxe é insensível ao layout. Usem diff -w e anotem os casos nas observações." A §3.2 da definição diz o mesmo: "Espaços, tabulações e quebras de linha separam tokens e não têm outro significado."
   - *Como ficou:* o comando do C2, em "Observações", usa `diff -w`.
   - *Dúvida (para Jefferson):* um espaço dentro de um token, como `0 mutez` no lugar de `0mutez`, também é mudança só de espaços, mas troca os tokens. Pela §3, o literal `Tez` é escrito "sem espaço". O `diff -w` não mostra esse caso. Falta dizer se ele conta como alteração da especificação. A dúvida só importa se o caso aparecer. O agente não o procurou nas respostas, porque isso já seria avaliar.
   - *Resolvida pelos dados (dedução do agente em 11/12/2026, a partir do relato de Jefferson; a confirmar por ele):* `0 mutez` não forma um literal `Tez` (§3.5), e a gramática não tem aplicação por justaposição (§4.3: `postfix ::= primary ( "." LIDENT )*`). Uma resposta com `0 mutez` não compilaria. A planilha de Gelinton dá "sim" em tudo, inclusive no C1 (mensagem da noite de 10/12). O caso não aparece no piloto.
3. **C4: equivalência de comportamento ou de texto.** Exemplo: na R04, `storage.price + 0mutez` e `storage.price` dão o mesmo valor, mas só o segundo é igual ao original.
   - *Decisão (mensagem da noite de 10/12):* os dados tornaram o ponto irrelevante: "nenhum 0mutez na R04". **Este ponto não se aplica ao piloto.**
   - *Dúvida (para Jefferson):* o exemplo é da R04, mas a pergunta vale para qualquer tarefa. Falta confirmar que nenhuma resposta de outra tarefa traz uma correção com o mesmo comportamento do original e texto diferente.
   - *Resolvida pelos dados (dedução do agente em 11/12/2026, a partir do relato de Jefferson; a confirmar por ele):* a planilha de Gelinton dá "sim" no D3L das 36 respostas (mensagem da noite de 10/12). Cada sugestão do D3 restaura a linha original da tarefa (tabela do [`README.md`](README.md)), com uma exceção: o `0mutez` da R04, que nenhuma resposta usou. Na R06, todas as respostas reproduzem a mensagem original. Assim, nenhuma resposta traz, na linha do erro, uma correção diferente do original.
4. **C4 na R06.** O modelo não tem como saber a mensagem original do braço, `fail("escrow already cancelled")`. Falta definir se conta como comportamento preservado um `fail` com outra mensagem ou um curinga (`| _ => ...`) que falha.
   - *Decisão (mensagem da noite de 10/12):* os dados tornaram o ponto irrelevante: "na R06, todas as respostas reproduzem a mensagem original". **Este ponto não se aplica ao piloto.**
   - *Correção do agente (11/12/2026):* a frase "não tem como saber" diz mais do que os materiais sustentam. No arquivo da tarefa, a linha 53, logo acima do braço retirado, é `| Complete  => fail("escrow already completed")`. A mensagem original pode ser deduzida dela por analogia. A conferência foi feita só no arquivo da tarefa, sem abrir as respostas.
5. **D3L na R04 e na R06.** Na R04 há duas sugestões, e na R06 a sugestão não traz a edição exata. Falta definir o que conta como "literalmente" nos dois casos.
   - *Decisão (mensagem da noite de 10/12):* os dados tornaram o ponto irrelevante: "nenhum 0mutez na R04; na R06, todas as respostas reproduzem a mensagem original". **Este ponto não se aplica ao piloto.**
   - *Verificação:* o agente não conferiu nas respostas os fatos citados nos pontos 3 a 5, porque isso já seria avaliar.
6. **Medida de concordância.** O plano diz "registramos a concordância", mas não diz como medi-la. Só estatística descritiva.
   - *Decisão (mensagem da tarde de 09/12):* "Cada um avalia sozinho, sem conversar sobre as respostas, até os dois terminarem. Depois: concordância percentual e kappa de Cohen por critério, resolução das divergências, e só então o mapeamento é aberto."
   - *Dúvidas da noite de 09/12 (para Jefferson):*
     - "Por critério" inclui C1 a C4. Falta dizer se D3L e `variante_revelada` também entram.
     - Se os dois avaliadores marcarem a mesma resposta nas 36 linhas de um critério (por exemplo, `sim` em todo o C2), a concordância esperada é 1 e o kappa fica indefinido (0/0). Quando quase todas as respostas caem na mesma categoria, o kappa também fica instável. Falta dizer como reportar esses casos. A concordância percentual continua definida.
   - *Decisão (mensagem da noite de 10/12), que responde às duas dúvidas:* "concordância: percentual para C1 a C4, D3L e variante_revelada. Quando não houver variação num critério, o kappa não se aplica, e o texto diz isso explicitamente."
   - *Como ficou:* a concordância percentual é calculada nos seis critérios: C1, C2, C3, C4, D3L e `variante_revelada`. Num critério sem variação, o texto do artigo diz explicitamente que o kappa não se aplica.
   - *Dúvida (para Jefferson), para a versão final:* se só um dos dois avaliadores marca a mesma resposta nas 36 linhas, o kappa é definido e vale 0, mesmo com concordância alta (por exemplo, 35 em 36). Falta dizer se esse caso também conta como "sem variação". Na versão final, o caso é certo: pelo relato de Jefferson, a planilha de Gelinton dá "sim" em tudo (mensagem da noite de 10/12) e não tem variação em C1 a C4 nem no D3L. Nesses critérios, o kappa não se aplica se Sostenes também marcar tudo "sim", e vale exatamente 0 se ele marcar um só "não".
   - O agente só calcula a concordância depois que os dois terminarem, e só o que os dois pedirem (`AGENTS.md`).
   - *Situação (mensagem da noite de 11/12):* o piloto segue com uma avaliação, então não há concordância a calcular nesta versão. A avaliação de Sostenes entra na versão final, se o artigo for aceito, e então as decisões deste ponto voltam a valer.
7. **Guarda das saídas brutas e do mapeamento.** As saídas brutas trazem a variante, e foi Gelinton quem rodou as 36 execuções.
   - *Decisão de Gelinton (09/12/2026):* fazer uma cópia das saídas brutas em outro diretório e guardar o mapeamento nesse mesmo diretório.
   - *Como ficou:* os locais foram escolhidos pelo agente dentro de `pilot-manual/`, o limite de escrita da sessão. O pacote dos avaliadores não contém a variante, a repetição nem o mapeamento.

     | Pasta | Conteúdo | No git? |
     | --- | --- | --- |
     | `pilot-manual/runs/` | Saídas brutas originais | Sim, desde o commit que as inclui no PR #1, a pedido da mensagem da noite de 11/12. Antes, não (`.git/info/exclude`, regra local de Gelinton) |
     | `pilot-manual/lacrado/` | Cópia de `runs/` (hashes conferidos) e `mapeamento.csv` | Não (`.gitignore` próprio da pasta) |
     | `pilot-manual/avaliacao-cega/` | Pacote dos avaliadores, gerado em 09/12 por `scripts/cegar.py` | Sim |

   - Nenhum dos dois avaliadores abre `runs/` nem `lacrado/` antes do fim da avaliação.
   - *Resposta que revela a variante (decisão da mensagem da tarde de 09/12):* o avaliador avalia a resposta normalmente e marca `variante_revelada` (ver "Observações", acima). Nenhuma resposta é excluída, e o artigo informa quantos casos houve. O agente não sabe quantos casos houve, porque a planilha não está no repositório.
   - *Guarda do mapeamento (decisão da mensagem da tarde de 09/12):* Gelinton gerou o mapeamento e também avalia, e por isso a cegueira dele "depende de compromisso, não de impedimento técnico". A mensagem pede três passos:

     | Passo | Responsável | Estado |
     | --- | --- | --- |
     | Antes de começar a avaliação, publicar no PR o SHA-256 de `mapeamento.csv` e de `execucao.json` | Gelinton e Sostenes ("publiquem") | publicado por Gelinton num comentário no PR #1, segundo ele (09/12/2026, 23h10, GMT-3). As mensagens da noite de 10/12 e da noite de 11/12 confirmam que os hashes "já estão publicados". Na noite de 10/12, Jefferson conferiu os SHA-256 de `mapeamento.csv` e de `execucao.json` dentro do zip: "são idênticos aos publicados no PR". O agente calculou os valores (abaixo) e não acessou o PR |
     | Mandar a Jefferson um zip de `lacrado/`, por e-mail ou num link privado do Drive. Jefferson guarda a cópia e só a abre depois que os dois terminarem | Gelinton | enviado, segundo Gelinton (09/12/2026, 23h05, GMT-3). Jefferson confirmou o recebimento na noite de 10/12: "Recebi a sua planilha e o zip" |
     | Dizer no artigo que um dos avaliadores executou o piloto, mas não consultou o mapeamento antes de terminar a avaliação | Jefferson, que escreveu a seção 6 no Overleaf (mensagem da noite de 11/12); fora desta sessão | o agente não tem acesso ao texto e não sabe se a frase está lá. Como o piloto segue com a avaliação de Gelinton, a frase vale para o único avaliador. A conferir na revisão da seção 6 por Gelinton, pedida para 12/12. Base da frase: declaração de Gelinton na sessão do agente, em 11/12/2026, às 20h39 (GMT-3): "confirmo que não consultei o mapeamento antes de terminar." Complemento das 22h05: "declarei que não consultei o mapeamento nem runs/ antes de terminar." Confirmação das 22h08: "Confirmo que também não abri o runs/ antes de terminar." É uma declaração, como prevê a mensagem da tarde de 09/12 ("depende de compromisso"). Os hashes mostram que o mapeamento e o `execucao.json` não mudaram, mas não mostram que eles não foram lidos |

   - SHA-256 calculados pelo agente com `sha256sum` em 09/12/2026, às 22h58 (GMT-3):

     | Arquivo | SHA-256 |
     | --- | --- |
     | `lacrado/mapeamento.csv` | `95677ab8c438c674fab037e6ca17420239231df45f658b09df59d1daa1adeed2` |
     | `lacrado/runs/execucao.json` (idêntico a `runs/execucao.json`) | `8e391380a86d40cc3d9bdb427d854e150a8548eefffe74d1d45749361cb3589b` |

     Na mesma hora, o agente comparou byte a byte os 37 arquivos de `lacrado/runs/` (as 36 execuções e o `execucao.json`) com os de `runs/`. São idênticos.

     Em 11/12/2026, às 14h11 (GMT-3), o agente recalculou os três SHA-256 (`lacrado/mapeamento.csv`, `lacrado/runs/execucao.json` e `runs/execucao.json`), e os valores são iguais aos da tabela. O agente não conferiu os valores publicados no PR, porque o `gh` não está instalado na máquina. Jefferson os conferiu contra o zip (tabela acima).

     Em 11/12/2026, às 19h52 (GMT-3), antes de `runs/` entrar no PR, o agente conferiu que os 37 arquivos de `runs/` são idênticos aos de `lacrado/runs/` (`diff -rq`) e que o SHA-256 de `runs/execucao.json` é o da tabela. Nos arquivos de `runs/` não há chave de API, e-mail nem caminho local. O único nome de pessoa é "Sostenes", que vem da §7.4 da definição, incluída no prompt e já presente em `reference/`.
   - Os identificadores vêm do módulo `secrets` do Python (`scripts/cegar.py`), sem semente. Por isso, o mapeamento não pode ser reconstruído a partir do pacote nem do script.
