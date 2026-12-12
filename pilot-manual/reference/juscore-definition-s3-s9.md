## 3. Léxico

### 3.1 Codificação e arquivos

- O arquivo-fonte **DEVE** estar em UTF-8. A extensão é `.jus`.
- Caracteres fora do ASCII só são permitidos dentro de literais de string e de comentários (E001).

### 3.2 Espaços e comentários

- Espaços, tabulações e quebras de linha separam tokens e não têm outro significado.
- O comentário de linha começa com `--` e vai até o fim da linha.
- O comentário de bloco é `/- ... -/`. Não aninha. Se não for fechado, gera E003.

### 3.3 Identificadores

```
LIDENT ::= [a-z_][A-Za-z0-9_]*      -- variáveis, funções, campos, entries
UIDENT ::= [A-Z][A-Za-z0-9_]*       -- tipos, construtores, módulos embutidos
```

O identificador `_` sozinho é o curinga de padrões e não pode ser usado como nome de variável.

### 3.4 Palavras reservadas

```
contract structure inductive where end def entry requires ensures
let in if then else match with true false
```

Os nomes `storage`, `ctx` e `result` não são palavras-chave, mas são **reservados**: não podem ser usados como nome de parâmetro, de variável ou de campo de padrão (E207).

### 3.5 Literais

| Literal  | Forma                                | Tipo      | Observações                                                                          |
|----------|--------------------------------------|-----------|--------------------------------------------------------------------------------------|
| Booleano | `true`, `false`                      | `Bool`    |                                                                                      |
| Natural  | `[0-9][0-9_]*`                       | `Nat`     | Precisão arbitrária; `_` é separador visual (`1_000`)                                |
| Tez      | `NAT tz` ou `NAT mutez` (sem espaço) | `Tez`     | `5tz` = 5 000 000 mutez; `250mutez`. Estouro de 2^63−1 mutez gera E004               |
| String   | `"..."`                              | `String`  | Escapes: `\"`, `\\`, `\n`. Outros escapes geram E005; string não terminada gera E002 |
| Endereço | `@[A-Za-z0-9]+`                      | `Address` | Ex.: `@tz1VSUr8wwNhLAzempoch5d6hLRiTh8Cjcjb`. O v0.1 não valida o checksum           |

Um literal numérico seguido de letras que não formem `tz` ou `mutez` gera E004 (ex.: `5tez`).

### 3.6 Símbolos

```
( ) [ ] { } , : := . | => _ @
== != < <= > >= + - * / % && || !
```

---

## 4. Gramática

A gramática está em EBNF. `X*` significa zero ou mais, `X+` um ou mais, `[X]` opcional. Terminais aparecem entre aspas.

### 4.1 Programa e declarações

```ebnf
program        ::= "contract" UIDENT decl* EOF

decl           ::= structDecl | inductiveDecl | defDecl | entryDecl

structDecl     ::= "structure" UIDENT "where" field* "end"
field          ::= LIDENT ":" type

inductiveDecl  ::= "inductive" UIDENT "where" ctorDecl+ "end"
ctorDecl       ::= "|" UIDENT [ "(" field ( "," field )* ")" ]

defDecl        ::= "def" LIDENT "(" [ params ] ")" ":" type spec* ":=" expr
entryDecl      ::= "entry" LIDENT "(" [ params ] ")" spec* ":=" expr
params         ::= param ( "," param )*
param          ::= LIDENT ":" type

spec           ::= "requires" expr
                 | "ensures" expr
```

Observações:

- As declarações podem aparecer em qualquer ordem, e nomes podem ser usados antes de declarados (§6.1).
- Um `entry` não declara tipo de retorno: o tipo é sempre `Result` (§5.3).
- Uma expressão de `spec` termina onde começa o próximo `requires`, `ensures` ou `:=`.
- O corpo de `def`/`entry` termina onde começa a próxima declaração (`structure`, `inductive`, `def`, `entry`) ou em EOF.

### 4.2 Tipos

```ebnf
type           ::= UIDENT [ "[" type ( "," type )* "]" ]
```

Exemplos: `Nat`, `Option[Tez]`, `List[Address]`, `Map[Address, Bool]`.

### 4.3 Expressões

A precedência vai da mais baixa (topo da lista) para a mais alta.

```ebnf
expr           ::= "let" LIDENT [ ":" type ] ":=" expr "in" expr
                 | "if" expr "then" expr "else" expr
                 | "match" expr "with" arm+ "end"
                 | orExpr

arm            ::= "|" pattern "=>" expr
pattern        ::= "_"
                 | UIDENT [ "(" subpat ( "," subpat )* ")" ]
subpat         ::= "_" | LIDENT

orExpr         ::= andExpr ( "||" andExpr )*
andExpr        ::= cmpExpr ( "&&" cmpExpr )*
cmpExpr        ::= addExpr [ cmpOp addExpr ]          -- não associativo
cmpOp          ::= "==" | "!=" | "<" | "<=" | ">" | ">="
addExpr        ::= mulExpr ( ( "+" | "-" ) mulExpr )*  -- associativo à esquerda
mulExpr        ::= unary ( ( "*" | "/" | "%" ) unary )* -- associativo à esquerda
unary          ::= "!" unary
                 | postfix
postfix        ::= primary ( "." LIDENT )*

primary        ::= literal
                 | LIDENT                              -- variável
                 | LIDENT "(" [ args ] ")"             -- chamada de def ou built-in global
                 | UIDENT "." LIDENT "(" [ args ] ")"  -- built-in de módulo (ex.: List.length)
                 | UIDENT [ "(" args ")" ]             -- construtor
                 | "{" fieldInit ( "," fieldInit )* "}"            -- literal de registro
                 | "{" expr "with" fieldInit ( "," fieldInit )* "}" -- atualização de registro
                 | "[" [ args ] "]"                    -- literal de lista
                 | "(" expr ")"
                 | "(" expr ":" type ")"               -- anotação de tipo

args           ::= expr ( "," expr )*
fieldInit      ::= LIDENT ":=" expr
literal        ::= "true" | "false" | NAT | TEZ | STRING | ADDRESS
```

Observações:

- `let`, `if` e `match` só aparecem no nível mais externo de uma expressão. Para usá-los como operando, é preciso parênteses: `a + (if c then 1 else 2)`.
- O ramo `else` é obrigatório. O `else` se estende o máximo possível: `if c then a else b + 1` é lido como `if c then a else (b + 1)`.
- `match` sempre termina com `end`, por isso `match` aninhados não são ambíguos.
- Comparações não encadeiam: `a < b < c` gera E101.
- Um construtor sem campos é escrito sem parênteses (`Claimed`). Escrever `Claimed()` gera E303.
- `UIDENT "." ...` é sempre uma chamada de built-in de módulo. Construtores não têm campos acessíveis por `.`.

---

## 5. Tipos

### 5.1 Tipos embutidos

| Tipo        | Valores                                         | Comparável (§5.4)                     |
|-------------|-------------------------------------------------|---------------------------------------|
| `Bool`      | `true`, `false`                                 | `==`, `!=`                            |
| `Nat`       | naturais de precisão arbitrária                 | ordem total                           |
| `Tez`       | inteiros de 0 a 2^63−1, em mutez                | ordem total                           |
| `String`    | sequências de bytes UTF-8                       | ordem total (lexicográfica por bytes) |
| `Address`   | endereços opacos                                | `==`, `!=`                            |
| `Timestamp` | segundos desde a época Unix                     | ordem total                           |
| `Option[T]` | `Some(v)`, `None`                               | não                                   |
| `List[T]`   | listas finitas                                  | não                                   |
| `Map[K, V]` | mapas finitos; `K` deve ser comparável          | não                                   |
| `Operation` | operações emitidas (no v0.1, só transferências) | não                                   |

### 5.2 Tipos definidos pelo usuário

- **`structure`**: registro nominal com campos nomeados. Pode ter zero campos.
- **`inductive`**: soma nominal. Cada construtor tem zero ou mais campos tipados e posicionais; os nomes dos campos servem só como documentação.
- Um `inductive` cujos construtores não têm campos é uma **enumeração**.
- Tipos recursivos (diretos ou mútuos) não são permitidos (E311).
- Tipos do usuário não podem ter parâmetros de tipo.

### 5.3 Tipos especiais: `Storage`, `Context` e `Result`

- **`Storage`**: todo contrato **DEVE** declarar exatamente uma `structure Storage` (E501). Nenhum campo de `Storage` pode conter, direta ou transitivamente, o tipo `Operation` (E504).
- **`Context`** é um registro embutido com estes campos:

  | Campo     | Tipo        | Significado                                 |
  |-----------|-------------|---------------------------------------------|
  | `sender`  | `Address`   | quem chamou o entrypoint                    |
  | `amount`  | `Tez`       | valor enviado junto com a chamada           |
  | `balance` | `Tez`       | saldo do contrato **já incluindo** `amount` |
  | `now`     | `Timestamp` | horário do bloco                            |
  | `self`    | `Address`   | endereço do próprio contrato                |

- **`Result`** é um registro embutido com dois campos: `ops : List[Operation]` e `storage : Storage`.
- `Context` e `Result` não podem aparecer em campos de tipos do usuário nem em parâmetros (E504).

### 5.4 Comparabilidade

- **Igualdade** (`==`, `!=`) existe para `Bool`, `Nat`, `Tez`, `String`, `Address`, `Timestamp` e enumerações do usuário.
- **Ordem** (`<`, `<=`, `>`, `>=`) existe para `Nat`, `Tez`, `String` e `Timestamp`.
- **Chaves de `Map`** e o argumento de `List.contains` exigem tipos com igualdade (E304).
- Os demais tipos não são comparáveis. Para inspecioná-los, use `match`.

### 5.5 Igualdade de tipos

A igualdade é nominal para tipos do usuário e estrutural para os construtores embutidos (`List[Nat]` = `List[Nat]`). Não há subtipagem nem conversão implícita.

---

## 6. Boa formação e tipagem

### 6.1 Nomes e escopo

1. **Espaços de nomes:**
   - tipos (embutidos e do usuário);
   - construtores (`Some`, `None` e os do usuário);
   - funções (defs, entries e built-ins globais `transfer` e `fail`);
   - módulos embutidos (`Option`, `List`, `Map`, `Tez`, `Timestamp`, `Ops`).
2. **Unicidade:** dentro de cada espaço, nomes são únicos (E205). Um nome do usuário não pode coincidir com um nome embutido (E205).
3. **Construtores:** são únicos no contrato inteiro, mesmo pertencendo a tipos diferentes.
4. **Campos:** são únicos dentro de uma `structure` e dentro de um construtor (E206). Structures diferentes podem ter campos com o mesmo nome.
5. **Parâmetros:** os de um mesmo def ou entry são distintos (E206).
6. **Ordem:** declarações de nível superior valem no contrato inteiro, independentemente da posição.
7. **Sem sombreamento:** um `let`, parâmetro ou variável de padrão não pode reutilizar o nome de uma variável já em escopo (E211).
8. **`storage` e `ctx`:** só existem dentro de entries, inclusive nos seus `requires`/`ensures`. Em defs, geram E209.
9. **`result`:** só existe dentro de `ensures` (E208).
10. **Entries não são funções:** não podem ser chamados (E210).
11. **Sem recursão:** o grafo de chamadas entre defs **DEVE** ser acíclico (E309). Isso inclui auto-chamada e recursão mútua.
12. **Funções `Ops.*`:** só podem aparecer em `requires`/`ensures` (E601), porque operações são opacas em Michelson (§12).

### 6.2 Julgamentos

O type checker é **bidirecional**:

- `Γ ⊢ e ⇒ T` — a expressão `e` **sintetiza** o tipo `T`;
- `Γ ⊢ e ⇐ T` — a expressão `e` é **checada** contra o tipo esperado `T`.

`Γ` associa variáveis a tipos. As declarações globais (tipos, construtores, defs) ficam disponíveis implicitamente.

### 6.3 Regras de síntese (⇒)

| Expressão                                   | Regra                                                                                                                                                                   |
|---------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| literais                                    | `true`/`false` ⇒ `Bool`; `NAT` ⇒ `Nat`; `TEZ` ⇒ `Tez`; `STRING` ⇒ `String`; `ADDRESS` ⇒ `Address`                                                                       |
| `x`                                         | `x : T ∈ Γ` ⇒ `T`; senão E201                                                                                                                                           |
| `e.f`                                       | `e ⇒ S`, sendo `S` uma structure, `Context` ou `Result` com campo `f : T` ⇒ `T`; senão E204                                                                             |
| `f(e₁,…,eₙ)` (def)                          | `def f(x₁:T₁,…,xₙ:Tₙ) : T`; cada `eᵢ ⇐ Tᵢ` ⇒ `T`; aridade errada gera E303                                                                                              |
| `C(e₁,…,eₙ)` (construtor do usuário de `D`) | cada `eᵢ ⇐` tipo do i-ésimo campo ⇒ `D`; aridade errada gera E303                                                                                                       |
| `Some(e)`                                   | `e ⇒ T` ⇒ `Option[T]`                                                                                                                                                   |
| `[e₁,…,eₙ]`, n ≥ 1                          | `e₁ ⇒ T`; `eᵢ ⇐ T` para i > 1 ⇒ `List[T]`                                                                                                                               |
| `{ e with f₁ := e₁, … }`                    | `e ⇒ S` (structure); cada `fᵢ` é campo de `S` (E204), sem repetição (E206); `eᵢ ⇐` tipo de `fᵢ` ⇒ `S`                                                                   |
| `(e : T)`                                   | `e ⇐ T` ⇒ `T`                                                                                                                                                           |
| built-ins                                   | conforme a §9                                                                                                                                                           |
| `e₁ op e₂` (aritmética)                     | `e₁ ⇒ T₁`, `e₂ ⇒ T₂`, consulta à tabela da §6.6; combinação ausente gera E302                                                                                           |
| `e₁ cmp e₂`                                 | `e₁ ⇒ T`, `e₂ ⇐ T`; `T` deve suportar `cmp` (§5.4), senão E302                                                                                                          |
| `e₁ && e₂`, `e₁ \|\| e₂`                    | `eᵢ ⇐ Bool` ⇒ `Bool`                                                                                                                                                    |
| `!e`                                        | `e ⇐ Bool` ⇒ `Bool`                                                                                                                                                     |
| `let x [: T] := e₁ in e₂`                   | com `T`: `e₁ ⇐ T`; sem `T`: `e₁ ⇒ T`. Depois, `Γ, x:T ⊢ e₂ ⇒ U` ⇒ `U`                                                                                                   |
| `if c then a else b`                        | `c ⇐ Bool`. Se `a` não for `fail(…)`: `a ⇒ T` e `b ⇐ T`. Se `a` for `fail(…)`: `b ⇒ T` e `a ⇐ T`. Os dois são `fail` ⇒ E305                                             |
| `match e with arms end`                     | `e ⇒ D` (inductive do usuário ou `Option[T]`), senão E404. O tipo do resultado é sintetizado pelo primeiro braço que não é `fail(…)`; os demais são checados contra ele |

Expressões que **não sintetizam** e geram E305 quando aparecem sem tipo esperado: `[]`, `None`, `Map.empty()`, literais de registro `{ f := … }` e `fail(…)`.

Uma comparação cujo operando esquerdo não sintetiza (ex.: `None == x`) gera E305. O conserto é anotar: `(None : Option[Nat]) == x`.

### 6.4 Regras de checagem (⇐ T)

| Expressão            | Regra                                                                                                                                            |
|----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| `[]`                 | `T = List[U]`                                                                                                                                    |
| `None`               | `T = Option[U]`                                                                                                                                  |
| `Map.empty()`        | `T = Map[K, V]`                                                                                                                                  |
| `{ f₁ := e₁, … }`    | `T` é uma structure ou `Result`; os campos são exatamente os de `T` (faltando: E306; sobrando: E307; repetidos: E206); cada `eᵢ ⇐` tipo do campo |
| `fail(s)`            | `s ⇐ String`; aceito para qualquer `T`                                                                                                           |
| `let`, `if`, `match` | o tipo esperado é propagado para o corpo, os ramos e os braços                                                                                   |
| qualquer outra       | `e ⇒ T'` e `T' = T`; senão E301, informando o tipo esperado e o encontrado                                                                       |

### 6.5 Padrões

- O *scrutinee* deve ter tipo inductive do usuário ou `Option[T]` (E404).
- `C(p₁,…,pₙ)`: `C` deve ser construtor do tipo do scrutinee (E403), com o mesmo número de subpadrões (E405). Cada subpadrão `x` liga uma variável com o tipo do campo correspondente; `_` não liga nada.
- `_` casa com qualquer valor.
- **Exaustividade:** se nenhum braço for `_`, todo construtor do tipo deve ter um braço; caso contrário, E401. A mensagem lista os construtores faltantes.
- **Redundância:** um braço depois de `_`, ou um segundo braço para o mesmo construtor, gera o aviso W402.
- Padrões não aninham: subpadrões são só variáveis ou `_`.

### 6.6 Aritmética

| Operador | Operandos                | Resultado              | Falha em tempo de execução       |
|----------|--------------------------|------------------------|----------------------------------|
| `+`      | `Nat, Nat`               | `Nat`                  | —                                |
| `+`      | `Tez, Tez`               | `Tez`                  | R007 (estouro)                   |
| `-`      | `Nat, Nat`               | `Nat`                  | R004 se o resultado for negativo |
| `-`      | `Tez, Tez`               | `Tez`                  | R004 se o resultado for negativo |
| `*`      | `Nat, Nat`               | `Nat`                  | —                                |
| `*`      | `Tez, Nat` ou `Nat, Tez` | `Tez`                  | R007                             |
| `/`      | `Nat, Nat`               | `Nat` (piso)           | R005 se o divisor for 0          |
| `/`      | `Tez, Nat`               | `Tez` (piso, em mutez) | R005                             |
| `%`      | `Nat, Nat`               | `Nat`                  | R005                             |

Qualquer outra combinação gera E302. A mensagem lista as combinações válidas para o operador e, quando houver uma correção óbvia, sugere-a (ex.: `5` → `5mutez`).

### 6.7 Declarações

- **def** `f(x₁:T₁,…,xₙ:Tₙ) : T`:
  - com `Γ = x₁:T₁,…,xₙ:Tₙ`, o corpo é checado contra `T`;
  - cada `requires` é checado contra `Bool` em `Γ`;
  - cada `ensures` é checado contra `Bool` em `Γ, result:T`.
- **entry** `e(x₁:T₁,…)`:
  - com `Γ = x₁:T₁,…, storage:Storage, ctx:Context`, o corpo é checado contra `Result`;
  - cada `requires` é checado contra `Bool` em `Γ`;
  - cada `ensures` é checado contra `Bool` em `Γ, result:Result`.
- **Avisos de especificação:**
  - uma cláusula que é literalmente `true` gera W602 (especificação trivial);
  - uma cláusula que é literalmente `false` gera W603.
- **Contrato:** deve ter pelo menos um entry (E502) e exatamente um cabeçalho `contract` (E103).

---

## 7. Especificações

### 7.1 Sintaxe

As cláusulas `requires` e `ensures` ficam entre a assinatura e o `:=`. Pode haver qualquer número delas, em qualquer ordem. A ordem importa para a execução (§8).

### 7.2 Significado no v0.1

No v0.1, todas as cláusulas são **checadas em tempo de execução**, tanto em entries quanto em defs:

- `requires` é avaliado antes do corpo. Se der `false`, a execução aborta com R001.
- `ensures` é avaliado depois do corpo, com `result` ligado ao valor devolvido. Se der `false`, a execução aborta com R002.

Num entry, `storage` dentro de um `ensures` continua sendo o storage **anterior** à chamada. O novo storage é `result.storage`. Como a linguagem é pura, não é preciso `old(…)` nem `modifies`.

### 7.3 Uso pretendido (informativo)

- `requires` em entries funciona como **guarda**. Quem chama um entry pode ser adversário, então a pré-condição precisa ser checada.
- `ensures` expressa propriedades de segurança que a implementação deve garantir. Exemplo: `ensures ctx.sender == storage.owner` num entry obriga a implementação a conter uma guarda de autorização. Se a guarda faltar, a chamada indevida é revertida em tempo de execução (R002).
- As funções `Ops.total` e `Ops.sentTo` (§9) permitem especificar **quem recebe quanto**, que é o tipo de propriedade que falhava nos exemplos legados.

### 7.4 Ponto de extensão para verificação estática

*Informativo; não é requisito do v0.1.* No futuro, o verificador do trabalho de Sostenes:

- tratará `requires` de entries como guardas, compiladas como `FAILWITH`, e provará os `ensures` sob essas guardas;
- tratará `requires` de defs como obrigação de prova de quem chama.

O front-end **DEVE** preservar na AST as cláusulas, na ordem e com suas localizações, para que esse trabalho possa usá-las sem alterar o parser.

---

## 8. Semântica operacional

### 8.1 Valores

- **Valores atômicos:** booleanos, naturais, tez (inteiro de mutez), strings, endereços, timestamps (inteiro de segundos).
- **Valores compostos:** listas, mapas (finitos e ordenados pela chave), opções, registros, valores de construtor e operações `Transfer(to, amount)`.

### 8.2 Avaliação de expressões

A semântica é de passo grande. O julgamento `ρ ⊢ e ⇓ v` significa que, no ambiente `ρ`, a expressão `e` avalia para o valor `v`. O julgamento `ρ ⊢ e ⇓ abort(r)` significa que ela aborta com o motivo `r` (um código R, §10.4, e uma mensagem).

- **Avaliação estrita**, da esquerda para a direita: argumentos de chamadas, operandos, elementos de listas e campos de registros na ordem em que aparecem no texto.
- **Curto-circuito:** `&&` e `||` avaliam o segundo operando somente se necessário.
- **`if`** avalia somente o ramo escolhido.
- **`match`** avalia o scrutinee e depois o primeiro braço cujo padrão casa.
- **`let`** avalia a definição e depois o corpo.
- **Propagação de abort:** qualquer abort interrompe a avaliação inteira; não existe mecanismo de captura.
- **`fail(s)`** aborta com R003 e a mensagem `s`.
- **Chamada de def:**
  1. avalia os argumentos;
  2. avalia os `requires` em ordem; o primeiro `false` aborta com R001, identificando o def e o índice da cláusula;
  3. avalia o corpo, obtendo `v`;
  4. avalia os `ensures` com `result = v`; o primeiro `false` aborta com R002;
  5. devolve `v`.
- **Aritmética:** conforme a §6.6, inclusive as falhas.

Como não há recursão nem laços, toda avaliação termina.

### 8.3 Execução de um entry

Dados o storage `s`, o contexto `c` e os argumentos `v₁…vₙ`:

1. `ρ = { x₁ ↦ v₁, …, storage ↦ s, ctx ↦ c }`;
2. avalia os `requires` em ordem; o primeiro `false` gera R001;
3. avalia o corpo, obtendo `r : Result`;
4. avalia os `ensures` em `ρ ∪ { result ↦ r }`; o primeiro `false` gera R002;
5. devolve `r`.

### 8.4 Semântica de transação (interpretador de referência)

O interpretador mantém um *ledger* simulado: o saldo de cada endereço, o storage do contrato e o seu saldo `B`. Uma chamada `call(entry, args, sender, amount, now)` funciona assim:

1. `B' := B + amount`; estouro gera R007.
2. `ctx := { sender, amount, balance := B', now, self }`.
3. Executa o entry (§8.3), obtendo `r`.
4. Processa `r.ops` **em ordem**. Para cada `Transfer(to, x)`: se `B' < x`, R006; senão, `B' := B' − x` e o saldo de `to` aumenta em `x`.
5. **Commit:** `storage := r.storage` e `B := B'`.

Se **qualquer** passo abortar, a transação é revertida por completo: o storage não muda, nenhum saldo muda (o `amount` volta a quem enviou) e nenhuma operação é executada. O resultado da chamada é o código e a mensagem do abort.

No v0.1, o interpretador trata qualquer endereço como capaz de receber tez e não executa código de outros contratos.

O formato de cenários (storage inicial, sequência de chamadas e resultados esperados) está definido na arquitetura da implementação, §8.

---

## 9. Biblioteca embutida

| Nome                    | Assinatura                                       | Falha | Observações                                                                        |
|-------------------------|--------------------------------------------------|-------|------------------------------------------------------------------------------------|
| `transfer`              | `(Address, Tez) → Operation`                     | —     | A falha de saldo acontece só na execução da transação (R006)                       |
| `fail`                  | `(String) → T` (qualquer tipo; só em modo check) | R003  |                                                                                    |
| `Some`                  | `(T) → Option[T]`                                | —     | Construtor                                                                         |
| `None`                  | `Option[T]` (só em modo check)                   | —     | Construtor                                                                         |
| `Option.isSome`         | `(Option[T]) → Bool`                             | —     |                                                                                    |
| `Option.getOr`          | `(Option[T], T) → T`                             | —     |                                                                                    |
| `List.length`           | `(List[T]) → Nat`                                | —     |                                                                                    |
| `List.contains`         | `(List[T], T) → Bool`                            | —     | `T` com igualdade (E304)                                                           |
| `List.cons`             | `(T, List[T]) → List[T]`                         | —     |                                                                                    |
| `Map.empty`             | `() → Map[K, V]` (só em modo check)              | —     | `K` comparável                                                                     |
| `Map.get`               | `(Map[K, V], K) → Option[V]`                     | —     |                                                                                    |
| `Map.contains`          | `(Map[K, V], K) → Bool`                          | —     |                                                                                    |
| `Map.put`               | `(Map[K, V], K, V) → Map[K, V]`                  | —     | Substitui o valor se a chave já existir                                            |
| `Map.remove`            | `(Map[K, V], K) → Map[K, V]`                     | —     | Não faz nada se a chave não existir                                                |
| `Map.size`              | `(Map[K, V]) → Nat`                              | —     |                                                                                    |
| `Tez.fromMutez`         | `(Nat) → Tez`                                    | R007  |                                                                                    |
| `Tez.toMutez`           | `(Tez) → Nat`                                    | —     |                                                                                    |
| `Timestamp.fromSeconds` | `(Nat) → Timestamp`                              | —     |                                                                                    |
| `Timestamp.addSeconds`  | `(Timestamp, Nat) → Timestamp`                   | —     |                                                                                    |
| `Ops.total`             | `(List[Operation]) → Tez`                        | R007  | **Só em `requires`/`ensures`** (E601). Soma dos valores transferidos               |
| `Ops.sentTo`            | `(List[Operation], Address) → Tez`               | R007  | **Só em `requires`/`ensures`** (E601). Soma do que foi transferido para o endereço |

**Tipagem dos built-ins:**

- **Monomórficos** (ex.: `transfer`, `Tez.fromMutez`, `Ops.total`): cada argumento é checado contra o tipo do parâmetro.
- **Polimórficos** (`Option.*`, `List.*`, `Map.*`): o **primeiro** argumento é sintetizado e instancia as variáveis de tipo. Os demais são checados contra a instância. Se o primeiro argumento não sintetizar (ex.: `List.length([])`), o erro é E305, e o conserto sugerido é uma anotação.
