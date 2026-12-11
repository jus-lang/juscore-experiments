# Plano do piloto manual — WorldCIST'27

**Estado: aprovado em 09/12/2026, com ajustes.** Jefferson aprovou o plano e os materiais na mensagem de 09/12/2026, reproduzida no fim deste arquivo (relatada por Gelinton na sessão do agente). Na mesma mensagem, ele pediu os ajustes listados em "Ajustes pedidos em 09/12". Rascunho do agente (Claude Opus 5.5) em 07/12/2026, ajustado pelo agente em 09/12/2026. Os ajustes ainda precisam ser revisados por Sostenes e Gelinton.

Identificador da tarefa: **`pilot-manual`**, o mesmo nome da pasta e da branch. Foi proposto pelo agente e confirmado por Gelinton em 09/12. Jefferson tinha deixado a escolha com Sostenes e Gelinton em 09/12: "o que for coerente com o esquema de vocês".

## Pergunta

*O desenho dos diagnósticos do type checker afeta a capacidade de agentes gerarem código correto?*

O piloto é manual e exploratório e não depende do type checker. O M1 continua pausado até a submissão.

## Desenho

- 6 tarefas de reparo × 2 variantes de diagnóstico (D1 e D3) × 3 repetições = **36 execuções**.
- Um modelo, Claude Sonnet 5.5, com a temperatura e o esforço padrão (ver "Modelo e parâmetros").
- Um prompt único, com a referência da linguagem (§3 a §9 da definição).
- Uma resposta por execução.
- Avaliação cega e independente, com quatro critérios (C1 a C4), em [`avaliacao.md`](avaliacao.md).

## Materiais (06/12)

Fonte: `jus-lang/juscore`, `docs/juscore-language-definition.md` (`0.1-draft4`), commit `55fd27f6fc51058083cf5fb1f73e21525af710fd`.

| Material | Arquivo | Autoria |
| --- | --- | --- |
| Seis tarefas de reparo | `tasks/R01` a `tasks/R06`, arquivo `.jus` | rascunho do agente, a revisar |
| Diagnósticos D1 e D3, escritos à mão a partir do catálogo (§10.3) | `diagnostic-d1.txt` e `diagnostic-d3.txt` em cada tarefa | enviados por Gelinton |
| Textos de *explanation*, só para o piloto | `explanations.json` (e dentro de cada D3) | Gelinton |
| Referência da linguagem (§3 a §9) | `reference/juscore-definition-s3-s9.md` | extração literal da definição |
| Prompt único | `prompt/prompt.md` | rascunho do agente, a revisar |
| Critérios e procedimento de avaliação (09/12) | `avaliacao.md` | critérios de Jefferson; redação do agente, a revisar |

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

## Modelo e parâmetros (decisão de 09/12)

| Item | Valor | Fonte |
| --- | --- | --- |
| Modelo | Claude Sonnet 5.5, ID `claude-sonnet-5-5` | Jefferson, 09/12 |
| Versão | O ID aponta para um *snapshot* fixo. O fornecedor informa que todo ID de modelo Claude é um *snapshot* fixo, inclusive os IDs sem data usados a partir da geração 4.6 | Página "Models overview" do fornecedor, consultada em 09/12/2026 |
| Data de corte informada pelo fornecedor | "Reliable knowledge cutoff: Jun 2026"; "Training data cutoff: Jun 2026" | Mesma página |
| Temperatura | Padrão do fornecedor. Jefferson informa 1.0 | Jefferson, 09/12 |
| Esforço | Padrão. O fornecedor informa `high` como padrão do Sonnet 5.5 | Jefferson, 09/12; página do fornecedor |
| Pensamento | Padrão do fornecedor (adaptativo) | Página do fornecedor |

Verificações do agente:

- Os dois repositórios começam em 22/11/2026: o primeiro commit do `juscore` é o `1f1bfdd` e o do `juscore-experiments` é o `cb7d341`. A data de corte, junho de 2026, é anterior a eles, como diz Jefferson.
- A referência da API usada pelo agente, a *skill* `claude-api` do Claude Code em cache de 03/11/2026, informa que o Sonnet 5.5 rejeita `temperature` com valor diferente do padrão (erro 400). Na versão de API `2026-10-21`, o parâmetro é rejeitado em qualquer modelo. Para usar a temperatura padrão, a chamada deve omitir o parâmetro. O agente não conferiu na documentação o valor 1.0.

### Registro de cada execução

Pedido por Jefferson (09/12): "o ID exato do modelo, a data, os tokens de entrada e saída e o stop_reason de cada execução". Pelo `AGENTS.md`, registram-se também:

- a tarefa, a variante (D1 ou D3) e a repetição;
- a data e a hora;
- a versão, a data de corte e a temperatura (iguais nas 36 execuções);
- a saída bruta, sem alteração.

Pelo `AGENTS.md`, a execução não pode ocorrer dentro de uma sessão de agente com acesso ao repositório, porque essa sessão vê os contratos de referência.

O script [`scripts/executar.py`](scripts/executar.py) faz as chamadas e grava esses dados. Ele é uma proposta do agente, a revisar por Gelinton, e as instruções estão no [`README.md`](README.md).

## Ajustes pedidos em 09/12

| Ajuste | Onde está |
| --- | --- |
| Quarto critério (comportamento preservado) e `avaliacao.md` com C1 a C4. Registrar se o modelo aplicou literalmente a sugestão do D3 | [`avaliacao.md`](avaliacao.md) |
| Avaliação cega: renomear as 36 respostas com identificadores aleatórios e guardar o mapeamento à parte | Procedimento em [`avaliacao.md`](avaliacao.md). A renomeação acontece depois das execuções |
| Citação do plano corrigida e data nova registrada logo abaixo | "Texto original de Jefferson (05/12/2026)", no fim deste arquivo |
| Ameaças já conhecidas, para Sostenes | "Ameaças a registrar", abaixo |
| Respostas sobre a avaliação (tarde de 09/12): coluna `variante_revelada`, espaços no C2, respostas fora do formato, guarda do mapeamento e concordância | Pontos 1, 2, 6 e 7 de "Pontos a alinhar antes da avaliação", em [`avaliacao.md`](avaliacao.md). A mensagem está no fim deste arquivo |

## Questões do plano e decisões de Jefferson (09/12)

As questões são as de 07/12. Cada decisão está citada sem alteração.

1. **Contratos e códigos.** Proposta: TimeLockVault e Escrow, com E201, E204, E301, E302, E306 e E401, um código por tarefa, como no piloto mínimo do protocolo (§10).
   *Decisão:* "Contratos e códigos: aprovado."
2. **Lugar dos erros.** Proposta: só nos corpos dos entries, fora de `requires`/`ensures`, para que a correção não exija alterar a especificação.
   *Decisão:* "Erros só nos corpos dos entries: aprovado."
3. **Códigos citados na referência.** O texto das §3 a §9 cita códigos de diagnóstico em 66 linhas (por exemplo, "gera E302"). O protocolo (§5.2) diz que a referência para agentes não traz o catálogo. Proposta: usar o texto sem alteração, como pede o plano.
   *Decisão:* "Códigos citados na referência: usar o texto sem alteração e registrar como desvio do protocolo (§5.2) nas ameaças à validade. O desvio favorece o D1."
4. **Uma resposta por execução.** Proposta: o modelo recebe o prompt uma vez e devolve o arquivo completo, num bloco de código, sem novas rodadas.
   *Decisão:* "Uma resposta por execução: aprovado."
5. **Língua do prompt.** Proposta: instruções em português, a língua da definição. Os diagnósticos ficam em inglês, como manda a definição (§10).
   *Decisão:* "Prompt em português: aprovado. Registrar nas ameaças."
6. **Nomes de arquivo.** Proposta: `vault.jus` e `escrow.jus`, os nomes usados nos exemplos da definição (§10.5 e §11.4).
   *Decisão:* "Nomes de arquivo: aprovado."
7. **Sugestão de correção da R06.** O D3 da R06 usa a forma da §11.4 (`help: add an arm: '| Cancelled => ...'`), sem a edição exata que o protocolo (§3) prevê para o D3, porque um compilador não teria como saber o conteúdo do braço. Nas outras cinco tarefas, a sugestão traz a edição exata.
   *Decisão:* "R06 sem a edição exata: aprovado. Registrar nas ameaças."
8. **Modelo e temperatura.**
   *Decisão:* "Modelo e temperatura: Claude Sonnet 5.5 (claude-sonnet-5-5, data de corte em junho de 2026, anterior aos repositórios), com a temperatura padrão (1.0) e o esforço padrão. Registrem o ID exato do modelo, a data, os tokens de entrada e saída e o stop_reason de cada execução."
9. **Identificador da tarefa.**
   *Decisão:* "Identificador: o que for coerente com o esquema de vocês."

## Ameaças a registrar (para Sostenes)

Lista de Jefferson (09/12):

> Ameaças já conhecidas, para o Sostenes: uma rodada só, sem o laço; um modelo só; seis tarefas; possível efeito de teto; diagnósticos D3 escritos à mão, possivelmente melhores do que os que a implementação vai gerar; e os itens 3, 5 e 7 acima.

Os itens 3, 5 e 7 são as questões de mesmo número acima:

- **3:** a referência (§3 a §9) cita códigos de diagnóstico. É um desvio do protocolo (§5.2), e, segundo Jefferson, o desvio favorece o D1;
- **5:** o prompt está em português;
- **7:** o D3 da R06 não traz a edição exata.

Pelo `AGENTS.md`, registra-se também esta limitação, que não está na lista de Jefferson: o modelo testado (Claude Sonnet 5.5) é da mesma família do agente que apoiou a preparação (Claude Opus 5.5).

## Cronograma (decisão de 09/12/2026)

| Data e hora | Atividade | Responsável |
| --- | --- | --- |
| 09/12, 18h | 36 execuções | Gelinton |
| 10/12, 18h | Avaliação cega e independente, com a concordância registrada | Gelinton e Sostenes |
| 11/12, 18h | Tabela e texto da seção 6 | Gelinton |
| 11/12, 18h | Ameaças | Sostenes |
| 11/12, à noite | Revisão; atualização da introdução, do resumo e da conclusão | Jefferson |
| 12/12, 18h | Integração, leitura a frio e ajustes finais | não indicado na mensagem |
| 12/12, à noite | Aprovação | Jefferson |
| 13/12, até meio-dia | Submissão | não indicado na mensagem |

**Ponto de corte (10/12, 18h):** "sem a avaliação pronta, submetemos a versão de reserva."

A análise usa só estatística descritiva.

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
> Ponto de corte: se as 36 execuções não estiverem prontas em 08/12 às 18h, submetemos sem piloto, a partir da versão de hoje. O M1 continua pausado até a submissão.

*Correção da citação (09/12/2026).* A versão anterior deste arquivo trazia "09/12" no ponto de corte. Em 09/12, Jefferson informou que a mensagem dele dizia "08/12 às 18h", e a correção trocou só esse trecho. A citação tem "09/12" em dois lugares, e o outro, o cabeçalho das atividades de 09/12, foi mantido. O agente não teve acesso à mensagem original de 05/12, e o resto da frase deve ser conferido com ela. O `AGENTS.md`, que fica fora do escopo de escrita desta sessão, ainda traz "09/12".

### Decisão de 09/12/2026: data nova

> Cronograma novo (o ponto de corte de hoje não tinha como ser cumprido)
>
> 09/12, 18h: 36 execuções (Gelinton).
>
> 10/12, 18h: avaliação cega, independente, com a concordância registrada (Gelinton e Sostenes). Novo ponto de corte: sem a avaliação pronta, submetemos a versão de reserva.
>
> 11/12, 18h: tabela e texto da seção 6 (Gelinton) e ameaças (Sostenes). Eu reviso à noite e atualizo introdução, resumo e conclusão.
>
> 12/12, 18h: integração, leitura a frio e ajustes finais. Aprovo à noite.
>
> 13/12, até meio-dia: submissão.

## Mensagem de Jefferson (09/12/2026)

Relatada por Gelinton na sessão do agente em 09/12/2026. O texto não foi alterado; só a separação das linhas foi adaptada ao Markdown.

> Revisei o PR #1 do juscore-experiments. Os materiais estão bons: as posições dos diagnósticos batem com os arquivos, e os erros ficam fora das especificações. Cada D3 só traz a correção que um compilador conseguiria sugerir. Aprovo com os ajustes abaixo. Façam os ajustes no próprio PR e podem executar sem esperar nova aprovação minha. Só me consultem se mudarem tarefas ou diagnósticos.
>
> Respostas às questões do plano
>
> Contratos e códigos: aprovado.
>
> Erros só nos corpos dos entries: aprovado.
>
> Códigos citados na referência: usar o texto sem alteração e registrar como desvio do protocolo (§5.2) nas ameaças à validade. O desvio favorece o D1.
>
> Uma resposta por execução: aprovado.
>
> Prompt em português: aprovado. Registrar nas ameaças.
>
> Nomes de arquivo: aprovado.
>
> R06 sem a edição exata: aprovado. Registrar nas ameaças.
>
> Modelo e temperatura: Claude Sonnet 5.5 (claude-sonnet-5-5, data de corte em junho de 2026, anterior aos repositórios), com a temperatura padrão (1.0) e o esforço padrão. Registrem o ID exato do modelo, a data, os tokens de entrada e saída e o stop_reason de cada execução.
>
> Identificador: o que for coerente com o esquema de vocês.
>
> Ajustes antes de executar
>
> Quarto critério de avaliação: comportamento preservado. A correção precisa ser equivalente ao contrato de referência (§11), avaliada contra o original. Exemplo: na R02, acrescentar um campo balance ao Storage compila e deixa a especificação intacta, mas muda o contrato. Sem esse critério, as duas variantes tendem a acertar tudo, e o piloto não mostra nada. Um avaliacao.md com os critérios C1 (compila pela definição), C2 (especificação intacta, por diff), C3 (nenhum erro novo) e C4 (comportamento preservado). Registrem também se o modelo aplicou literalmente a sugestão do D3.
>
> Avaliação cega. Antes da avaliação, renomeiem as 36 respostas com identificadores aleatórios e guardem o mapeamento à parte, para que nenhum dos dois saiba a variante de cada resposta.
>
> Citação do plano. O "texto original de Jefferson" no plano.md diz "09/12", mas a minha mensagem dizia "08/12 às 18h". Citação tem que ser literal. Corrijam a citação e registrem a data nova logo abaixo, como decisão de hoje.
>
> Ameaças já conhecidas, para o Sostenes: uma rodada só, sem o laço; um modelo só; seis tarefas; possível efeito de teto; diagnósticos D3 escritos à mão, possivelmente melhores do que os que a implementação vai gerar; e os itens 3, 5 e 7 acima.
>
> Cronograma novo (o ponto de corte de hoje não tinha como ser cumprido)
>
> 09/12, 18h: 36 execuções (Gelinton).
>
> 10/12, 18h: avaliação cega, independente, com a concordância registrada (Gelinton e Sostenes). Novo ponto de corte: sem a avaliação pronta, submetemos a versão de reserva.
>
> 11/12, 18h: tabela e texto da seção 6 (Gelinton) e ameaças (Sostenes). Eu reviso à noite e atualizo introdução, resumo e conclusão.
>
> 12/12, 18h: integração, leitura a frio e ajustes finais. Aprovo à noite.
>
> 13/12, até meio-dia: submissão.

## Mensagem de Jefferson sobre a avaliação (09/12/2026, 14h49)

Colada por Gelinton na sessão do agente em 09/12/2026, às 22h57 (GMT-3). O texto não indica o remetente. Às 23h05, Gelinton confirmou na mesma sessão que a mensagem é de Jefferson. O texto não foi alterado; só a separação das linhas foi adaptada ao Markdown.

Correção de 11/12/2026: Gelinton colou na sessão do agente o fio das mensagens de Jefferson. Por ele, a mensagem foi enviada às 14h49, e não à noite, como este título dizia até 11/12. O fio não traz a data, e 09/12 vem do prazo "até amanhã (10/12)". No fio, a mensagem começa com "Gelinton e Sostenes, boa tarde! Ótimo trabalho com as execuções e o pacote." e termina com "Abraço". Essas frases não estavam no texto colado em 09/12.

> Respostas e ajustes para a avaliação:
>
> 1. Resposta que revela a variante. O avaliador avalia normalmente e marca uma coluna nova na planilha, variante_revelada (sim/não, com o motivo nas observações). Nenhuma resposta é excluída. Excluir tenderia a tirar justamente respostas de D3 e enviesaria a comparação. O artigo informa quantos casos houve. Os critérios são objetivos (compila, especificação, erro novo, comportamento), então saber a variante pesa pouco. Pelo que vi, nenhuma das 36 respostas cita a explanation ou a linha help:.
>
> 2. Espaços no C2. Mudança só de espaços ou de quebras de linha não conta como alteração da especificação, porque a sintaxe é insensível ao layout. Usem diff -w e anotem os casos nas observações.
>
> 3. Respostas fora do formato. As 36 têm exatamente um bloco de código, então o ponto 1 do avaliacao.md não se aplica a este piloto. Registrem isso no arquivo.
>
> 4. Guarda do mapeamento. O Gelinton gerou o mapeamento e também avalia, então a cegueira dele depende de compromisso, não de impedimento técnico. Para deixar isso verificável:
>
> antes de começar a avaliação, publiquem no PR o SHA-256 do mapeamento.csv e do execucao.json. Assim fica provado que nada mudou depois;
>
> Gelinton, me mande um zip da pasta lacrado/ (por e-mail ou num link privado do Drive). Eu guardo a cópia fora da sua máquina e só abro depois que vocês terminarem;
>
> o artigo vai dizer que um dos avaliadores executou o piloto, mas não consultou o mapeamento antes de terminar a avaliação.
>
> 5. Concordância. Cada um avalia sozinho, sem conversar sobre as respostas, até os dois terminarem. Depois: concordância percentual e kappa de Cohen por critério, resolução das divergências, e só então o mapeamento é aberto.
>
> Prazo: as planilhas preenchidas até amanhã (10/12) às 18h. É o ponto de corte do piloto.
