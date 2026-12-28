---
title: "Compiladores (CC3001) --- Resumo Teórico"
author: "Gonçalo Sousa"
date: "Atualizado: Semana 14 (Aulas 1--16)"
---

<!-- processado: Teoricas/Aula_01.pdf, Teoricas/Aula_02.pdf, Teoricas/Aula_03.pdf, Teoricas/Aula_04.pdf, Teoricas/Aula_05.pdf, Teoricas/Aula_06.pdf, Praticas/Semana_4/Abstract_Syntax_Trees, Teoricas/Aula_07.pdf, Teoricas/Aula_08.pdf, Teoricas/Aula_09.pdf, Teoricas/Aula_10.pdf, Teoricas/Aula_11.pdf, Teoricas/Aula_12.pdf, Teoricas/Aula_13.pdf, Teoricas/Aula_14.pdf, Teoricas/Aula_15.pdf, Teoricas/Aula_16.pdf -->

*O sinal † marca matéria que não está nos slides mas faz falta para as
práticas.*

**Treino para o exame.** O exame tem 2 h e 5 perguntas de 20%, sempre
dos mesmos tipos (2022--2024). As perguntas dos exames estão nas caixas
"Pratica agora" como `E24.N` (2024), `E23.N` (2023), `E23R.N` (recurso de
2023) e `E22.N` (2022), onde `N` é o número da pergunta:

| Pergunta | O que pede | Caixa |
|:--|:----------|:-------|
| 1 | duas expressões regulares | Aula 2, Expressões regulares |
| 2 | ambiguidade e precedências; tipos da AST; descida recursiva com FIRST/FOLLOW | Aula 4, Ambiguidade; Aula 6, ASTs; Aula 7, LL(1) |
| 3 | NULLABLE/FIRST/FOLLOW, autómatos LR(0), tabela SLR(1) | Aula 5, SLR(1) |
| 4 | uma função → código de três endereços | Aula 10, Funções nos exames |
| 5 | *gen*/*kill*, *liveness*, interferência, MIPS sem *frame* | Aula 14, fim de Interferência |

# Aula 1 --- Introdução e fases de um compilador

## O que é um compilador

Um **compilador** traduz um programa de uma **linguagem fonte** para um
programa equivalente numa **linguagem destino**, quase sempre de alto para
baixo nível (C → código máquina, Java → *bytecode* da JVM). O destino também
pode ser de alto nível (Elm → JavaScript). Um **interpretador** faz a mesma
análise lexical e sintática, mas **executa logo** o programa e não produz um
executável, por isso tem de estar presente durante a execução:

- compilador: fonte → *programa objeto*; depois, *input* → programa objeto → *output*;
- interpretador: fonte + *input* → *output*.

O interpretador **clássico** percorre a **AST** (Aula 16). Interpretar o
**código intermédio** é um híbrido entre compilador e interpretador.

| | Vantagem |
|:-----|:--------------------------|
| Interpretação | Mais simples de implementar (bom para prototipar uma linguagem nova); facilita o *debugging*; portável; permite um REPL (*read-eval-print-loop*). |
| Compilação | Execução mais eficiente; o executável distribui-se sem o compilador. |

Muitas implementações têm as duas coisas (o GHC tem `ghc` e `ghci`). Um
compilador é **self-hosted** se está escrito na linguagem que compila (GCC
em C); a primeira versão faz-se por **bootstrapping**: um compilador escrito
noutra linguagem compila a versão escrita na própria linguagem.

## Fases de um compilador

![Fases de um compilador: frontend, representação intermédia, backend](figuras/pipeline.pdf){width=85%}

::: {.definicao title="--- Frontend e backend"}
- **Frontend** (depende da linguagem fonte, não da máquina): análise
  lexical → análise sintática → análise semântica. Produz a AST e a tabela
  de símbolos.
- **Backend** (depende da máquina, não da linguagem): seleção de
  instruções → alocação de registos → *assembler* e *linker*.
- Entre os dois, o **código intermédio**, que não depende de nenhum.
:::

A separação permite **reutilizar** metades: o mesmo *backend* serve várias
linguagens (o LLVM serve Clang, Swift e Rust). A cadeira segue as fases
por ordem:

| Fase | Entra | Sai | Aulas |
|:--|:--|:--|:-:|
| Análise lexical | carateres | *tokens* | 2--3 |
| Análise sintática | *tokens* | árvore (AST) | 4--7 |
| Análise semântica | AST | AST + tabela de símbolos | 8--9 |
| Geração de código intermédio | AST + tabela | código de três endereços | 10--11 |
| Seleção de instruções | código intermédio | *assembly* MIPS simbólico | 12--13 |
| Alocação de registos e otimização | código com temporários | *assembly* com registos | 14--15 |
| Interpretação (em vez do *backend*) | AST + *input* | resultado | 16 |

# Aula 2 --- Análise lexical

## Tokens: o que o analisador lexical produz

O **analisador lexical** (*lexer*, *scanner*) parte o texto numa sequência
de ***tokens***, para que o analisador sintático trabalhe com "um
identificador, um `+`, um número" e não com carateres soltos. Os *tokens*
de uma linguagem (o seu **léxico**) são **identificadores**, **literais**
(números, carateres, cadeias), **palavras reservadas** (`if`, `while`) e
**operadores**.

::: {.definicao title="--- Representação de um token"}
Cada *token* tem uma **etiqueta** e, nalguns, um **valor**:

| Entrada | Etiqueta | Valor |
|---|---|---|
| `if` | `IF` | --- |
| `,` | `COMMA` | --- |
| `!=` | `NOTEQ` | --- |
| `main` | `ID` | `"main"` |
| `71` | `NUM` | `71` |
| `.5` | `REAL` | `0.5` |

Espaços, mudanças de linha e comentários **não dão *tokens***: só separam
*tokens*. O `EOF` marca o fim da entrada.
:::

::: exemplo
`float match0(char *s) { if (!strncmp(s, "0.0", 3)) return 0.0; }` dá:

`FLOAT, ID("match0"), LPAREN, CHAR, STAR, ID("s"), RPAREN, LBRACE, IF, LPAREN, BANG, ID("strncmp"), LPAREN, ID("s"), COMMA, STRING("0.0"), COMMA, NUM(3), RPAREN, RPAREN, RETURN, REAL(0.0), SEMI, RBRACE, EOF`
:::

O caminho para construir um *lexer* sem o escrever à mão é sempre o mesmo,
e é o resto desta aula e da seguinte:

1. descrever cada *token* com uma **expressão regular** (o quê);
2. traduzir a expressão num **NFA** (construção de Thompson);
3. converter o NFA num **DFA** (construção de subconjuntos) e minimizá-lo;
4. implementar o DFA, ou deixar um **gerador** (Alex, Flex) fazer 2--4.

## Expressões regulares

::: {.definicao title="--- Expressões regulares"}
Dado um alfabeto $\Sigma$, uma **linguagem** é um conjunto
$L \subseteq \Sigma^*$ de palavras. As expressões regulares são:

- $a$ --- uma letra $a \in \Sigma$ (reconhece só `"a"`);
- $\varepsilon$ --- a palavra vazia;
- $M \mid N$ --- **união**: o que $M$ ou $N$ reconhecem;
- $M \cdot N$ --- **concatenação**: $u v$ com $u \in L(M)$ e $v \in L(N)$;
- $M^*$ --- **repetição** (fecho de Kleene): zero ou mais palavras de $M$.

A concatenação escreve-se sem ponto ($abc$). **Prioridade**: repetição >
concatenação > união.
:::

**Erro típico:** ler mal a prioridade. $ab|c$ é $(ab)|c$, não $a(b|c)$; e
$ab^*$ é $a(b^*)$, não $(ab)^*$. Na dúvida, põe parêntesis.

| Abreviatura | Significado |
|:-----|:----------------|
| `M?` | opcional: $M \mid \varepsilon$ |
| `M+` | uma ou mais vezes: $M M^*$ |
| `[x1x2...xn]` | um dos carateres: $x_1\|x_2\|\dots\|x_n$ |
| `[a-z]` | intervalo de carateres |
| `[^a-z]` | qualquer carácter fora do intervalo |
| `.` | qualquer carácter exceto mudança de linha |
| `"a+"` | cadeia literal (o `+` não é operador) |

### Escrever a expressão de um *token* †

Pergunta, por esta ordem:

1. **Por que carácter pode começar?** Dá a primeira classe (`[_a-zA-Z]`).
2. **O que se repete, e pode faltar?** `*` se pode faltar, `+` se não, `?`
   para uma parte que aparece no máximo uma vez.
3. **Há partes opcionais que não podem faltar as duas?** Separa em
   alternativas. Em `[0-9]*"."[0-9]*` os dois lados são opcionais, por isso
   aceita `"."` sozinho; daí a forma do `REAL` abaixo.
4. **Há um terminador** (`*/`, `"`)? Proíbe-o no meio (ver a seguir).
5. **Testa** com palavras que devem passar, com as que não devem, e com a
   palavra vazia.

::: exemplo
Os *tokens* de um pequeno analisador em C:

```
if                                    palavra reservada (IF)
[_a-zA-Z][_a-zA-Z0-9]*                identificadores (ID)
[0-9]+                                número inteiro (NUM)
([0-9]+"."[0-9]*)|([0-9]*"."[0-9]+)   número fracionário (REAL)
//.*                                  comentário até ao fim da linha
```

`REAL`: ou há dígitos antes do ponto (`12.`, `12.5`), ou há dígitos depois
(`.5`); `"."` sozinho não passa em nenhuma das duas. A expressão dos
identificadores também reconhece `if`: quem ganha decide-se na Aula 3
(*first match*).
:::

**Parar no primeiro terminador.** Para um comentário `/* ... */`, a
expressão `"/*" .* "*/"` **está errada**: `.*` consome o máximo possível, e
em `/* a */ x /* b */` apanha tudo como **um** comentário, do primeiro `/*`
ao último `*/`. A técnica é proibir o terminador no meio. Para
`<!-- ... -->`: `"<!--" ([^-]|"-"[^-])* "-->"` (qualquer carácter que não
seja `-`, ou um `-` que não seja seguido de outro `-`). Para `*/` a ideia
é a mesma.

::: {.pratica title="--- Expressões regulares (Folha lab. 2, Exercício 2, e exames)"}
Papel e lápis, com as perguntas acima:

- **(a)** --- expressões regulares para todos os tokens do `scanner-c`
  (`ID`, `NUM`, `LPAREN`, `RPAREN`, `COMMA`, `IF` e os do Exercício 1:
  chavetas, `;`, `WHILE`, `FOR`, `INT`, `FLOAT`, `REAL`). Não te esqueças
  do `_` nos identificadores.
- **(b)** --- generaliza `REAL` para notação científica (`12.34e+12`,
  `1e-12`, `123.4E+9`): repara que em `1e-12` não há ponto.
- **(c)** --- comentários `// ...` e `/* ... */`. Para o multi-linha usa a
  técnica "parar no primeiro terminador", adaptada a `*/`.

**Exames (pergunta 1).** Notação do Alex ou do Flex; cada alínea vale 10%.

**E24.1** (Exame 2024)

- **(a)** Numerais hexadecimais começados por `0x`, com algarismos de
  `0` a `9` ou de `A` a `F` (minúsculas ou maiúsculas): `0x00`,
  `0x1faa99`, `0x7FF`.
- **(b)** Sequências de `0` e `1` com um número **par** de uns: `000`,
  `101`, `1111`.

**E23.1** (Exame 2023)

- **(a)** Números binários positivos, múltiplos de 4 e sem zeros à
  esquerda: `100`, `10100`, `11111100`.
- **(b)** Números fracionários com sinal, sem expoente: `123.456`,
  `+1.5`, `-.333`, `+123.`.

**E23R.1** (Exame 2023, recurso)

- **(a)** Sequências de `a` e `b` em que o número de `b` é múltiplo de 3
  (com qualquer número de `a`): ε, `aaaa`, `aaabbbaa`.
- **(b)** Cadeias delimitadas por aspas, com letras, algarismos ou `\`
  seguido de `n` ou `t`: `""`, `"Abc123"`, `"Hello\tWorld\n"`.

**E22.1** (Exame 2022)

- **(a)** Sequências das letras de `a` a `z` que começam por `ab`,
  terminam em `zz` e têm comprimento par: `abzz`, `ababzz`, `abdefgzz`.
- **(b)** Números em vírgula flutuante com mantissa fracionária e
  expoente inteiro: `1.2e4`, `123.456E-5`, `0.5e-10`.

Pista para "número par de uns" e "múltiplo de 3": agrupa os símbolos que
contam (aos pares, aos três) e deixa os outros soltos entre eles.
:::

## Autómatos finitos: DFA e NFA

Uma expressão regular diz **o que** se reconhece; um **autómato finito**
diz **como**: lê a palavra um carácter de cada vez, muda de estado em cada
um, e no fim vê se parou num estado final.

::: {.definicao title="--- DFA (autómato finito determinístico)"}
Um quíntuplo $(\Sigma, Q, q_0, F, \delta)$:

- $\Sigma$ --- alfabeto; $Q$ --- conjunto finito de estados;
- $q_0 \in Q$ --- estado inicial; $F \subseteq Q$ --- estados finais;
- $\delta \subseteq Q \times \Sigma \times Q$ --- transições, com **no
  máximo uma** saída por cada estado $q$ e símbolo $\sigma$ (uma função
  parcial $q' = \delta(q,\sigma)$).

Uma palavra é **aceite** se, partindo de $q_0$ e seguindo as transições dos
seus símbolos, se acaba num estado de $F$. Se faltar uma transição a meio,
a palavra é **rejeitada**.
:::

::: exemplo
DFA de `[_a-zA-Z][_a-zA-Z0-9]*` (identificadores):

![DFA para identificadores](figuras/dfa_identificadores.pdf){width=50%}

$Q=\{1,2\}$, $q_0=1$, $F=\{2\}$; $\delta$ tem $(1,\ell,2)$ para cada letra
ou `_` $\ell$, e $(2,\ell,2)$, $(2,d,2)$ para cada letra ou `_` $\ell$ e
dígito $d$. Para `x1`: $1 \xrightarrow{x} 2 \xrightarrow{1} 2$, e
$2 \in F$: **aceite**. Para `1x`: o estado 1 não tem transição com `1`:
**rejeitada**.
:::

::: {.definicao title="--- NFA (autómato finito não-determinístico)"}
Igual a um DFA, mas com $\delta \subseteq Q \times (\Sigma \cup
\{\varepsilon\}) \times Q$:

- pode haver **várias transições** com o mesmo símbolo a partir do mesmo
  estado;
- há **transições-$\varepsilon$**, que mudam de estado **sem consumir**
  nenhum símbolo.

Aceita se **algum** caminho leva a um estado final.
:::

Um NFA é fácil de construir a partir de uma expressão regular, mas não se
implementa diretamente (pode estar em vários estados ao mesmo tempo); um
DFA implementa-se com uma tabela. Por isso o caminho é **expressão → NFA →
DFA**.

## De expressão regular a DFA

### Construção de Thompson: de expressão regular a NFA

Cada sub-expressão vira um **fragmento** de autómato com **uma entrada e
uma saída**, e os fragmentos encaixam-se seguindo a estrutura da
expressão.

![Regras de Thompson: concatenação, união e repetição](figuras/thompson_rules.pdf){width=38%}

::: {.definicao title="--- Regras de Thompson"}
- **Símbolo** $\sigma$ (ou $\varepsilon$): uma transição $\sigma$ da
  entrada para a saída.
- **Concatenação $AB$**: a saída de $A$ liga à entrada de $B$.
- **União $A \mid B$**: entrada nova com $\varepsilon$ para as entradas de
  $A$ e $B$; as saídas de $A$ e $B$ ligam por $\varepsilon$ a uma saída
  nova.
- **Repetição $A^*$**: entrada e saída novas. A entrada liga por
  $\varepsilon$ à entrada de $A$ e **diretamente à saída** (zero
  repetições); a saída de $A$ liga por $\varepsilon$ à entrada de $A$
  (repetir) e à saída nova (terminar).
:::

**Procedimento:** (1) parte a expressão pelos operadores, respeitando a
prioridade (o último a aplicar é a raiz); (2) constrói os fragmentos de
dentro para fora, dos símbolos para a raiz; (3) numera os estados no fim.
**Erro típico:** no $A^*$, esquecer a ligação entrada → saída; sem ela o
autómato exige pelo menos uma repetição (fica $A^+$).

::: exemplo
NFA de $(a\mid b)^* a c$ (o exemplo da aula). A raiz é a concatenação
$((a|b)^*)\,a\,c$:

1. Fragmento `a` (estados 3→4) e fragmento `b` (5→6).
2. **União** `a|b`: estado 2 (entrada, $\varepsilon$ para 3 e 5) e
   estado 7 (saída, $\varepsilon$ a partir de 4 e 6).
3. **Repetição** `(a|b)*`: par 1 (entrada) / 8 (saída); $1 \to 2$
   (entrar), $1 \to 8$ (zero repetições), $7 \to 2$ (repetir), $7 \to 8$
   (terminar).
4. **Concatenação** com `a`: $8 \xrightarrow{a} 9$.
5. **Concatenação** com `c`: $9 \xrightarrow{c} 10$ (final).

![NFA de (a|b)*ac obtido por construção de Thompson](figuras/nfa_ab_star_ac.pdf){width=85%}
:::

### Construção de subconjuntos: de NFA a DFA

A ideia: o DFA segue **todos os caminhos do NFA ao mesmo tempo**. Cada
estado do DFA é o **conjunto** dos estados do NFA onde se pode estar.

::: {.definicao title="--- closure e construção de subconjuntos"}
Para um NFA $(\Sigma, Q, q_0, F, \delta)$:

$$\text{closure}(S) = \{\, q' : \text{há } q \in S \text{ e um caminho só de transições-}\varepsilon \text{ de } q \text{ a } q' \,\}$$

(os estados a que se chega a partir de $S$ **sem consumir símbolos**;
inclui os de $S$). O DFA tem:

$$S_0 = \text{closure}(\{q_0\}) \qquad \delta'(S,\sigma) = \text{closure}(\text{move}(S,\sigma)) \qquad F' = \{\, S : S \cap F \neq \emptyset \,\}$$

com $\text{move}(S,\sigma) = \{\, q' : q \in S,\ (q,\sigma,q') \in \delta \,\}$.
:::

**Procedimento** (para cada estado do DFA ainda não tratado, e cada
símbolo $\sigma$):

1. **Que estados de $S$ têm uma transição com $\sigma$?** Os destinos são
   o move.
2. **Closure do move:** junta tudo o que se alcança por $\varepsilon$, e
   repete a partir dos que entraram.
3. **O conjunto é vazio?** Não há transição. **Já existe?** Liga-o. **É
   novo?** É um estado novo, a tratar depois.
4. **É final?** Se contém algum estado final do NFA.

Para quando nenhum estado novo aparece.

**Erros típicos:** fazer o closure só um nível (de $4\to7$ também se
segue $7\to2$ e $2\to3$); esquecer que o closure inclui os próprios
estados do move (o 9 abaixo); fazer o move a partir de estados que não
estão em $S$.

::: exemplo
Subconjuntos para o NFA de $(a\mid b)^*ac$. Transições-$\varepsilon$:
$1{\to}2$, $1{\to}8$, $2{\to}3$, $2{\to}5$, $4{\to}7$, $6{\to}7$, $7{\to}2$,
$7{\to}8$. Com símbolo: $3\xrightarrow{a}4$, $5\xrightarrow{b}6$,
$8\xrightarrow{a}9$, $9\xrightarrow{c}10$.

**Estado inicial**: $S_0 = \text{closure}(\{1\}) = \{1,2,3,5,8\}$ (de 1:
$1\to2$, $2\to3$, $2\to5$, $1\to8$; nenhum destes tem mais $\varepsilon$).

- **$S_0$ com `a`**: em $S_0$ só 3 e 8 têm `a`, move $=\{4,9\}$.
  closure($\{4,9\}$): $4\to7$, $7\to2$, $7\to8$, $2\to3$, $2\to5$; o 9
  não tem $\varepsilon$. Dá $\{2,3,4,5,7,8,9\}$, novo: $S_1$.
- **$S_0$ com `b`**: só 5 tem `b`, move $=\{6\}$. closure($\{6\}$):
  $6\to7$, $7\to2$, $7\to8$, $2\to3$, $2\to5$. Dá $\{2,3,5,6,7,8\}$, novo:
  $S_2$.
- **$S_0$ com `c`**: só o 9 tem `c`, e $9 \notin S_0$: sem transição.
:::

::: exemplo
Continuação, com $S_1=\{2,3,4,5,7,8,9\}$ e $S_2=\{2,3,5,6,7,8\}$:

- **$S_1$ com `a`**: 3 e 8 $\in S_1$, move $=\{4,9\}$, closure $=S_1$:
  ciclo em `a`.
- **$S_1$ com `b`**: $5\in S_1$, move $=\{6\}$, closure $=S_2$.
- **$S_1$ com `c`**: $9\in S_1$, move $=\{10\}$, closure($\{10\}$) $=
  \{10\}$, novo: $S_3$. Contém o final 10, logo $S_3 \in F'$.
- **$S_2$ com `a`**: 3 e 8 $\in S_2$ (o 8 entrou pelo closure, $7\to8$),
  move $=\{4,9\}$, closure $=S_1$.
- **$S_2$ com `b`**: $5\in S_2$, move $=\{6\}$, closure $=S_2$: ciclo em
  `b`.
- **$S_2$ com `c`**: o 9 não está em $S_2$: sem transição.
- **$S_3$**: o 10 não tem transições: nenhuma.

Não aparecem estados novos: o DFA tem $S_0$ a $S_3$, com $F'=\{S_3\}$.

![DFA de (a|b)*ac obtido por construção de subconjuntos](figuras/dfa_ab_star_ac.pdf){width=55%}
:::

### Minimização

O DFA dos subconjuntos pode ter **estados equivalentes**, que se comportam
da mesma maneira para qualquer resto da entrada. Fundindo-os obtém-se o
**autómato mínimo**; os geradores (Alex, Flex) fazem isto sozinhos. Para
verificar à mão que dois estados $p$ e $q$ são equivalentes †:

1. São **os dois finais**, ou **os dois não-finais**?
2. Para **cada** símbolo, vão os dois para o mesmo estado (ou para estados
   equivalentes), ou nenhum tem transição?

Se sim às duas, fundem-se. **Erro típico:** comparar os conjuntos de
estados do NFA ($S_0$ e $S_2$ abaixo são conjuntos diferentes); o que conta
é o **comportamento** no DFA.

::: exemplo
No DFA acima, $S_0$ e $S_2$: (1) nenhum é final; (2) com `a` vão os dois
para $S_1$, com `b` os dois para $S_2$, e com `c` nenhum tem transição.
Logo **$S_0 \equiv S_2$**. Os outros pares não se fundem: $S_3$ é o único
final, e $S_1$ é o único com transição em `c`. O autómato mínimo tem 3
estados:

![DFA mínimo de (a|b)*ac](figuras/dfa_ab_star_ac_min.pdf){width=56%}

Lê-se: "$S_{02}$ = o último símbolo não foi um `a`; $S_1$ = o último foi
um `a`; $S_3$ = acabou em `ac`".
:::

# Aula 3 --- Geradores de analisadores lexicais

O último passo do caminho expressão → NFA → DFA: **implementar** o DFA, à
mão ou com um **gerador** que faz tudo a partir das expressões regulares.

## Implementação direta de um DFA em C

Um DFA implementa-se com uma **tabela de transições**
`delta[estado][símbolo]` e um ciclo que lê um carácter de cada vez e
consulta a tabela.

::: exemplo
DFA dos identificadores, com o estado `0` a representar "erro" e o estado
final `2`:

```c
#define STATES  3    // estados 0 (erro), 1, 2
#define SYMBOLS 128  // códigos ASCII
const int delta[STATES][SYMBOLS] = {
  /* estado 0 */ { 0, ..., 0, ... },            // erro é absorvente
  /* estado 1 */ { 0, ..., 2, ..., 2, ... 0 },  // letra/_ -> 2
  /* estado 2 */ { 0, ..., 2, ..., 2, ... 0 } };// letra/_/dígito -> 2

int state = 1;         // estado inicial
int c;
while ((c = getchar()) != EOF) {
  state = delta[state][c];
  if (state == 0) return ERROR;    // rejeita
  if (FINAL(state)) return ACCEPT; // aceita (FINAL(state) é state==2)
}
return ERROR; // fim do input sem atingir estado final
```

Traço com a entrada `"x1"`:

| Passo | `c` lido | `delta[state][c]` | novo `state` | ação |
|:-:|:--------|:---------------|:-:|:-------------------------------|
| 1 | `x` (letra) | `delta[1]['x']` = 2 | 2 | `FINAL(2)` → **`return ACCEPT`** já |

O ciclo **nunca lê o `1`**: aceita no primeiro estado final a que chega.
Isto **não** é o que um *lexer* quer (ver *longest match*, abaixo): um
*lexer* real guarda a posição do último estado final visto e continua a ler
até não haver transição. E cada *token* novo exige mais tabelas escritas à
mão: é esse trabalho que os geradores automatizam.
:::

::: {.pratica title="--- DFA em C (Folha lab. 2, Exercício 1)"}
O `src/CLexer.c` do `scanner-c` segue o padrão "ler carácter, decidir por
casos" desta secção (um `switch`/`while`, sem tabela explícita). Estende-o:

- **(a)**, **(b)** --- novos tokens `{`, `}`, `;` e palavras reservadas
  `WHILE`, `FOR`, `INT`, `FLOAT`: o mesmo padrão de `IF`/`LPAREN` já lá.
- **(c)** --- aceitar `_` como letra: é a expressão regular `[_a-zA-Z]`
  mal transcrita para o C (falta um `case '_':` a par de `isalpha(c)`).
- **(d)** --- `REAL` (`0.5`, `123.45`): um estado novo depois do `.`.
- **(e)** --- ignorar comentários `/* ... */` e `// ...`.
- **(f)** --- *buffer overrun* nos identificadores: testa o comprimento
  máximo antes de escrever no buffer.

Cuidado com a ordem `if` vs. `ID` (ver "Que regra ganha").
:::

## Geradores: Alex e Flex

Um **gerador de analisadores lexicais** recebe uma lista de regras
"expressão regular → ação" e produz o código de um *lexer* (faz Thompson,
subconjuntos e minimização sozinho):

$$\texttt{Lexer.x} \xrightarrow{\texttt{alex}} \texttt{Lexer.hs} \xrightarrow{\text{ghc}} \text{executável}
\qquad\qquad
\texttt{Lexer.l} \xrightarrow{\texttt{flex}} \texttt{lex.yy.c} \xrightarrow{\text{gcc}} \text{executável}$$

O **Alex** gera Haskell; o **Flex** gera C. Os dois ficheiros têm a mesma
forma: código da linguagem anfitriã, **definições** com nome
(`$digit`/`digit`), e as **regras** `padrão { ação }`, por ordem.

::: {.exemplo title="--- Alex"}
```
{
module Lexer where
}
%wrapper "basic"
$alpha = [_a-zA-Z]
$digit = [0-9]

tokens :-
$white+                      ;  -- ignorar carateres brancos
if                           { \_ -> IF }
$alpha($alpha|$digit)*       { \s -> ID s }
$digit+                      { \s -> NUM (read s) }
$digit+"."$digit+            { \s -> REAL (read s) }

{
data Token = IF | ID String | NUM Int | REAL Double
}
```

O que está entre `{ }` é Haskell. Cada ação é uma função
`String -> Token` que recebe o texto reconhecido; `;` em vez de ação quer
dizer "ignorar". O `Lexer.hs` exporta `alexScanTokens :: String -> [Token]`:

```haskell
module Main where
import Lexer
main = do
  txt <- getContents
  print (alexScanTokens txt)
```

Com `%wrapper "posn"` a ação recebe também a **posição**
(`AlexPosn -> String -> Token`, com `AlexPn` posição, linha, coluna).
:::

::: {.exemplo title="--- Flex"}
```
%{
#include "tokens.h"
%}
%option noyywrap
alpha       [_a-zA-Z]
digit       [0-9]
%%

[ \t\n\r]+                 /* skip whitespace */
if                          { return IF; }
{alpha}({alpha}|{digit})*   { return ID; }
{digit}+                    { yynum = atoi(yytext); return NUM; }
{digit}+"."{digit}+         { yyreal = atof(yytext); return REAL; }
<<EOF>>                     { return EOF; /* end of input */ }
```

Estrutura: `%{ código C %}` e definições, `%%`, regras, e opcionalmente
outro `%%` com mais código C. `yylex()` devolve o próximo *token* (um
inteiro definido num *header*); o texto reconhecido está na global
`yytext`, e os valores guardam-se noutras globais (`yynum`, `yyreal`):

```c
#include "tokens.h"
int main(void) {
  int token;
  while ((token = yylex()) != EOF) {
    switch (token) {
      case IF:   printf("IF ");               break;
      case ID:   printf("ID(%s) ", yytext);    break;
      case NUM:  printf("NUM(%d) ", yynum);    break;
      case REAL: printf("REAL(%f) ", yyreal);  break;
    }
  }
}
```

O Flex não guarda posições: `%option yylineno` mantém a linha em
`yylineno`, mas é o programador que a copia para cada *token* †.
:::

| | Alex | Flex |
|:-----|:----------|:----------|
| Linguagem gerada | Haskell (`.hs`) | C (`lex.yy.c`) |
| Ficheiro de entrada | `.x` | `.l` |
| Texto do token | argumento da ação (`\s -> ...`) | global `yytext` |
| Posição do token | `%wrapper "posn"` (automático) | `%option yylineno` (manual) |
| Arranque | `alexScanTokens :: String -> [Token]` | `yylex()` em ciclo |

## Que regra ganha: *longest match* e *first match*

Várias regras podem casar com o início da entrada (`if` casa com a regra
`if` **e** com a dos identificadores). O Alex e o Flex decidem assim:

::: {.definicao title="--- Regras de desambiguação"}
1. **Longest match**: ganha a regra que consome **mais carateres**;
2. **First match**: em caso de empate, ganha a que aparece **primeiro** no
   ficheiro.

Depois do *token*, recomeça-se no carácter a seguir.
:::

**Procedimento** para saber que *tokens* saem: (1) para cada regra, qual é
o prefixo **mais comprido** da entrada que ela aceita? (2) fica a maior;
(3) empate → a primeira no ficheiro; (4) recomeça depois desse prefixo.

**Erro típico:** pôr a regra dos identificadores **antes** das palavras
reservadas. Com a ordem trocada, `if` empata e ganha `ID`: nunca sai `IF`.
Por isso **as palavras reservadas vêm antes dos identificadores**.

::: exemplo
Regras do Flex acima, entrada `if iffy 12.5`:

- **`if`**: regra `if` → 2 carateres; `ID` → 2 (`if`, o espaço pára-o);
  `NUM`, `REAL` → nada. Empate a 2: ganha a primeira, **`IF`**.
- **espaço**: só a regra dos brancos casa: ignora-se.
- **`iffy`**: regra `if` → 2 (`if`); `ID` → 4 (`iffy`). Ganha a mais
  comprida: **`ID`** com `yytext = "iffy"`.
- **espaço**: ignora-se.
- **`12.5`**: `NUM` → 2 (`12`); `REAL` → 4 (`12.5`). Ganha **`REAL`**,
  `yyreal = 12.5`.

Saída: `IF ID(iffy) REAL(12.500000)`.
:::

::: {.pratica title="--- Flex (Folha lab. 2, Exercício 3)"}
- Reimplementa o `scanner-c` num ficheiro `Lexer.l`, com a estrutura de
  três partes do exemplo do Flex e as expressões regulares que escreveste
  no Exercício 2. Compila com `flex Lexer.l` e `gcc lex.yy.c -o Lexer`.
- Põe as palavras reservadas **antes** da regra de `ID` (*first match*) e
  confirma que `iffy` sai como `ID` (*longest match*).
:::

# Aula 4 --- Análise sintática e gramáticas independentes de contexto

## Gramáticas independentes de contexto

A **análise sintática** verifica se a sequência de *tokens* tem a forma
de um programa (parêntesis casados, operadores com os operandos certos,
instruções separadas por `;`) e constrói a **árvore sintática**. Se o
programa faz sentido (tipos, variáveis declaradas) já é a **análise
semântica**. A forma da linguagem descreve-se com uma **gramática**.

::: {.definicao title="--- Gramática independente de contexto (CFG)"}
Um quádruplo $G = (\Sigma, N, S, P)$:

- $\Sigma$ --- **terminais** (os *tokens*);
- $N$ --- **não-terminais** (categorias: "expressão", "instrução");
- $S \in N$ --- símbolo **inicial**;
- $P$ --- **produções** $X \to \alpha$, com $X \in N$ e $\alpha$ uma
  sequência (possivelmente vazia, $\varepsilon$) de terminais e
  não-terminais. $X \to \alpha \mid \beta$ abrevia duas produções.

"Independente de contexto": o lado esquerdo é **um só não-terminal**, por
isso uma produção aplica-se sem olhar ao que está à volta.
:::

Gramática usada nesta aula (a dos slides), com $\Sigma = \{a, b\}$,
$N = \{S, B\}$ e inicial $S$:

| Nº | Produção |
|:-:|:--|
| (1) | $S \to aSB$ |
| (2) | $S \to \varepsilon$ |
| (3) | $S \to B$ |
| (4) | $B \to Bb$ |
| (5) | $B \to b$ |

### Derivações

::: {.definicao title="--- Derivação"}
Um passo $\Rightarrow$ substitui **um** não-terminal pelo lado direito de
uma das suas produções; $\Rightarrow^*$ é zero ou mais passos. Quando há
vários não-terminais, a derivação é †:

- **mais à esquerda** (*leftmost*) se substitui sempre o mais à esquerda;
- **mais à direita** (*rightmost*) se substitui sempre o mais à direita.

As duas dão a **mesma árvore**. A análise *top-down* (LL, Aula 7) constrói
a derivação mais à esquerda; a *bottom-up* (LR, Aula 5) constrói a mais à
direita, de trás para a frente.
:::

**Erro típico:** substituir dois não-terminais no mesmo passo, ou numa
derivação mais à direita deixar um não-terminal da direita por resolver.

::: exemplo
Derivação **mais à esquerda** de $aabbb$ (número da produção por cima):

$$S \overset{1}{\Rightarrow} aSB \overset{1}{\Rightarrow} aaSBB \overset{2}{\Rightarrow} aaBB \overset{4}{\Rightarrow} aaBbB \overset{5}{\Rightarrow} aabbB \overset{5}{\Rightarrow} aabbb$$

A 1 duas vezes dá os dois `a` e dois $B$; a 2 apaga o $S$; a 4 faz do
primeiro $B$ um $Bb$; a 5 resolve esse $B$ em `b`, e a 5 outra vez o
último $B$.

Derivação **mais à direita** da mesma árvore (sublinhado: o próximo a
substituir):

$$S \overset{1}{\Rightarrow} aS\underline{B} \overset{5}{\Rightarrow} a\underline{S}b \overset{1}{\Rightarrow} aaS\underline{B}b \overset{4}{\Rightarrow} aaS\underline{B}bb \overset{5}{\Rightarrow} aa\underline{S}bbb \overset{2}{\Rightarrow} aabbb$$

Os $B$ resolvem-se antes do $S$ do meio porque estão à direita dele.
:::

## Linguagem de uma gramática e como escrever uma

::: {.definicao title="--- L(G)"}
$L(G) = \{\, w \in \Sigma^* : S \Rightarrow^* w \,\}$: as palavras **só de
terminais** que se derivam do símbolo inicial.
:::

**Procedimento para descobrir $L(G)$** †:

1. **O que gera cada não-terminal sozinho?** Começa pelos que não dependem
   de outros.
2. **Em que ordem ficam os terminais?** (Os `a` todos antes dos `b`?)
3. **Que relação há entre as quantidades?** Conta quantos de cada saem por
   cada produção.
4. **Há produções que não acrescentam palavras?** (Só dão outra derivação
   para a mesma palavra.)
5. **Verifica** com a palavra mais pequena, com uma maior e com uma que
   não deve pertencer.

::: {.exemplo title="--- Exercício 1(a) (Folha lab. 3, também nos slides)"}
Que linguagem descreve a gramática acima?

1. **$B$ sozinho:** $B\to b$ dá `b` e $B\to Bb$ junta mais um. $B$ gera
   $b^+$ (um ou mais `b`; não há $B\to\varepsilon$).
2. **Ordem:** $S\to aSB$ aplicada $n$ vezes dá $a^n\,S\,B_1\cdots B_n$: os
   `a` ficam todos à esquerda.
3. **Quantidades:** cada $B_i$ dá $b^{k_i}$ com $k_i \geq 1$. O $S$ do meio
   acaba por (2) $S\to\varepsilon$, e o total de `b` é $m=k_1+\dots+k_n
   \geq n$; qualquer $m \geq n$ se atinge, aumentando um $k_i$. Com $n=0$
   dá a palavra vazia.
4. **(3) $S\to B$** junta mais um $B$ ($m \geq n+1$): palavras que **já**
   saíam pela via (2). Não acrescenta palavras, só **derivações
   alternativas** (é o que a torna ambígua, ver abaixo).
5. **Verificação:** $\varepsilon$ (com $n=0$), `abb` ($n=1$, $m=2$) estão;
   `aab` não ($m<n$), `ba` não (`b` antes de `a`).

$$L(G) = \{\, a^n b^m : n \geq 0,\ m \geq n \,\}$$

Numa frase: **`a`s seguidos de `b`s, com pelo menos tantos `b` como `a`**.
:::

### Escrever uma gramática para uma linguagem

Não há algoritmo geral, mas uma **expressão regular** traduz-se
mecanicamente †, com um não-terminal novo para cada `*`, `+` ou `|`:

| Expressão regular | Produções |
|:--------|:--------------------|
| $rs$ (concatenação) | um lado direito com $r$ seguido de $s$ |
| $r \mid s$ (alternativa) | $X \to r$ e $X \to s$ |
| $r^*$ (zero ou mais) | $X \to r\,X \mid \varepsilon$ |
| $r^+$ (uma ou mais) | $X \to r\,X \mid r$ |

Por isso **toda a linguagem regular é independente de contexto**. O
contrário é falso: $\{a^nb^m : m\geq n\}$ não é regular (um autómato
finito não consegue contar os `a`). Para uma linguagem que **não** é
regular, pergunta **como se parte uma palavra em pedaços que são outra vez
palavras da linguagem** (ex.: o que está dentro e o que está depois de um
par de parêntesis): cada pedaço é uma chamada recursiva.

::: {.exemplo title="--- Exercício 1(d) (Folha lab. 3)"}
Gramática para `((ab*a)|(ba*b))`.

1. **Alternativa de topo**: `ab*a` ou `ba*b`, duas produções para $S$.
2. **`ab*a`**: `b*` precisa de um não-terminal, $B \to b\,B \mid
   \varepsilon$; a concatenação fica $S \to a\,B\,a$.
3. **`ba*b`**: da mesma forma, $A \to a\,A \mid \varepsilon$ e
   $S \to b\,A\,b$.

$$S \to a\,B\,a \mid b\,A\,b \qquad B \to b\,B \mid \varepsilon \qquad A \to a\,A \mid \varepsilon$$

**Verificação**: `abba` é aceite, $S \Rightarrow aBa \Rightarrow abBa
\Rightarrow abbBa \Rightarrow abba$. `ab` não é: começa por `a`, só pode
vir de $S\to aBa$, que acaba em `a`.
:::

::: {.pratica title="--- Escrever gramáticas (Folha lab. 3, Exercício 1)"}
**Ex. 1(b)** Gramática para as palavras com o mesmo número de `a`s e `b`s,
por qualquer ordem. Aqui não há expressão regular (a linguagem não é
regular). Pista: olha para a **primeira** letra da palavra e para o ponto
onde as contagens voltam a ficar iguais pela primeira vez.

**Ex. 1(c)** Gramática para os parêntesis casados (`()`, `(())`, `()()`,
...). Pista: uma palavra não vazia começa por um `(` que fecha num certo
`)`; o que está lá dentro e o que vem a seguir são outra vez parêntesis
casados.

**Ex. 1(e)** Gramática para `((0|1)+"."(0|1)*)|((0|1)*"."(0|1)+)`. Usa a
tabela acima, como no exemplo da 1(d). Um não-terminal para "um dígito"
(`0|1`) simplifica tudo.

A 1(a) e a 1(d) estão resolvidas acima.
:::

## Árvores sintáticas e ambiguidade

::: {.definicao title="--- Árvore sintática"}
Cada produção $X \to \alpha_1 \dots \alpha_n$ usada numa derivação é um nó
$X$ com $n$ filhos, um por símbolo $\alpha_i$, da esquerda para a direita
($X\to\varepsilon$ dá um nó sem filhos). As folhas, lidas da esquerda para
a direita, são a palavra. Esta árvore, com um nó por símbolo, é a **árvore
sintática concreta**; o compilador guarda uma versão compacta, a **AST**
(Aula 6).
:::

::: exemplo
Árvore da derivação de $aabbb$ acima:

![Árvore sintática de aabbb, usando (2) S→ε no S mais interno](figuras/arvore_aabbb_1.pdf){height=4.2cm}

A raiz usa (1): filhos `a`, o $S$ do meio e um $B$ (o exterior). O $S$ do
meio usa (1): `a`, o $S$ interno e um segundo $B$. O $S$ interno usa (2) e
fica vazio. O segundo $B$ usa (4), com filhos $B$ (que usa (5)) e `b`. O
$B$ exterior usa (5). Folhas: `a`, `a`, `b`, `b`, `b`.
:::

::: {.definicao title="--- Gramática ambígua"}
Uma gramática é **ambígua** se alguma palavra tem **duas ou mais árvores
diferentes**. O compilador usa a árvore para dar **significado** ao
programa (em `1+2*3`, o que se calcula primeiro), por isso as gramáticas
das linguagens de programação não podem ser ambíguas, ou têm regras
explícitas de desambiguação.
:::

**Procedimento para mostrar que é ambígua:**

1. **Procura a fonte:** uma produção $X\to X\,op\,X$ (o mesmo não-terminal
   dos dois lados de um operador), ou dois caminhos que geram o mesmo
   (aqui, $S\to\varepsilon$ seguido de $B$, ou $S\to B$).
2. **Escolhe a palavra mais curta** onde as duas escolhas se cruzam
   (`1+2+3` para $E\to E+E$).
3. **Desenha as duas árvores** e confirma que as folhas dão a mesma
   palavra.

**Erro típico:** apresentar duas **derivações** diferentes como prova.
Não chega: a mais à esquerda e a mais à direita são diferentes e dão a
**mesma** árvore. Têm de ser duas **árvores**.

::: exemplo
A gramática acima é ambígua. Fonte: (3) $S\to B$ faz o mesmo que deixar o
$S$ vazio e juntar um $B$. `aabbb` também se obtém com (3) no $S$ interno:
$S \overset{1}{\Rightarrow} aSB \overset{1}{\Rightarrow} aaSBB
\overset{3}{\Rightarrow} aaBBB \overset{5}{\Rightarrow} aabBB
\overset{5}{\Rightarrow} aabbB \overset{5}{\Rightarrow} aabbb$. Ficam três
$B$, todos por (5), sem usar (4):

![Segunda árvore sintática de aabbb, usando (3) S→B](figuras/arvore_aabbb_2.pdf){height=4.2cm}

O $S$ interno tem agora um filho $B$ (antes não tinha filhos): árvore
diferente, mesma palavra. **É ambígua.**
:::

## Eliminar ambiguidade: associatividade e precedência

O caso central são as expressões: $E \to E+E \mid E*E \mid \texttt{num}
\mid (E)$ é ambígua.

::: exemplo
`1+2+3` tem duas árvores (o valor é o mesmo, 6):

![1+2+3 associado à direita: 1+(2+3)](figuras/arith_soma_dir.pdf){height=2.8cm}\hspace{1cm} ![1+2+3 associado à esquerda: (1+2)+3](figuras/arith_soma_esq.pdf){height=2.8cm}\hspace{1cm}

Em `1+2*3` as duas árvores dão **valores diferentes**, 7 ou 9:

![Árvore correta: 1+(2*3)=7 — * agrupado primeiro](figuras/arith_mix_correta.pdf){height=2.8cm}\hspace{1cm} ![Árvore errada: (1+2)*3=9 — + agrupado primeiro](figuras/arith_mix_errada.pdf){height=2.8cm}\hspace{1cm}
:::

Há duas coisas a fixar: a **associatividade** (`1+2+3` é $(1{+}2){+}3$ ou
$1{+}(2{+}3)$?) e a **precedência** (`1+2*3` é $1+(2{\times}3)$ ou
$(1{+}2){\times}3$?). Fixam-se **reescrevendo a gramática**, sem mudar a
linguagem, ou declarando-as no gerador de analisadores (Aula 6).

**Procedimento para reescrever** †:

1. **Um não-terminal por nível de precedência**, do mais fraco (o inicial)
   para o mais forte; o último nível tem os átomos e os parêntesis, que
   voltam ao topo: $F\to\texttt{num}\mid(E)$.
2. **Cada nível usa o seguinte**: $E\to \dots \mid T$, $T\to\dots\mid F$.
3. **Associatividade à esquerda** → recursão à esquerda,
   $E\to E+T$; **à direita** → recursão à direita, $E\to T+E$.

::: {.definicao title="--- Gramática de expressões desambiguada"}
$$E \to E+T \mid T \qquad T \to T*F \mid F \qquad F \to \texttt{num} \mid (E)$$

Uma **expressão** ($E$) é uma soma de **termos** ($T$), um termo é um
produto de **fatores** ($F$), e um fator é um número ou uma expressão
entre parêntesis.

- A recursão à esquerda ($E\to E+T$) dá **associatividade à esquerda**:
  em `1+2+3`, só o lado esquerdo pode conter outro `+`.
- Um `*` só aparece **dentro** de um $T$, por isso agarra os operandos
  antes de a soma os usar: **`*` tem mais precedência que `+`**.
:::

**Erros típicos:** escrever $E\to E+E\mid T$ (continua ambígua: os dois
lados podem ter `+`); escrever $E\to T+E$ por engano (passa a associar à
direita, e `1-2-3` daria $1-(2-3)=2$).

::: exemplo
Com esta gramática, `1+2*3` só tem uma árvore:

![Árvore única de 1+2*3 com a gramática desambiguada](figuras/arith_desambiguada.pdf){height=4.2cm}

A raiz tem de ser $E\to E+T$ (o `+` só aparece aí). À esquerda,
$E\to T\to F\to 1$; à direita, um $T$ com $T\to T*F$, $T\to F\to 2$ e
$F\to 3$. O `*` fica no ramo direito do `+`: o valor é sempre
$1+(2\times3)=7$.
:::

::: {.pratica title="--- Ambiguidade (Folha lab. 3, Exercício 2, e Exame 2024)"}
Gramática de "programas sequenciais" (também um exercício dos slides):
$S \to S;S \mid \texttt{ident}=E \mid \texttt{ident}{+}{+}$ e
$E \to \texttt{ident} \mid \texttt{num} \mid E+E$.

**Ex. 2(a)** Mostra que é ambígua, com duas árvores diferentes para a
mesma frase. O enunciado pergunta se há mais do que um exemplo: há, em
**dois** sítios distintos. Um é nas expressões (`E→E+E`, o mesmo problema
do `E→E+E` acima). O outro é nas próprias instruções: `S→S;S` tem a mesma
forma que `E→E+E`, por isso tem o mesmo problema de associatividade.

**Ex. 2(b)** Reescreve a gramática sem ambiguidade. Usa a recursão à
esquerda de `E→E+T|T` acima, aplicada nos dois sítios (também a `S`).

**E24.2** (Exame 2024, pergunta 2) Expressões com os terminais `num`,
`+`, `*`, `(` e `)`: $E\to E+E \mid E*E \mid (E) \mid \texttt{num}$.

- **(a)** Mostra que a gramática é ambígua.
- **(b)** Escreve uma gramática equivalente, não ambígua, em que `*` tem
  mais prioridade do que `+`. Escolhe a associatividade e diz qual é.
:::

## O problema do "dangling else"

$$S \to \texttt{if } E \texttt{ then } S \texttt{ else } S \mid \texttt{if } E \texttt{ then } S \mid \dots$$

Com o `else` opcional, `if e1 then if e2 then s1 else s2` tem duas
árvores: o `else` liga-se ao `if e2` (o mais próximo) ou ao `if e1`. Quase
todas as linguagens querem **o `else` ligado ao `if` mais próximo**. Há
duas formas de o impor:

- **Corrigir a gramática**, com $M$ (*matched*: todo o `if` tem `else`) e
  $U$ (*unmatched*: há um `if` por fechar):
  $$S \to M \mid U \qquad M \to \texttt{if } E \texttt{ then } M \texttt{ else } M \mid \dots \qquad U \to \texttt{if } E \texttt{ then } S \mid \texttt{if } E \texttt{ then } M \texttt{ else } U$$
  Antes de um `else` só pode estar um $M$, ou seja, um `if` já fechado:
  o `else` fica obrigado a agarrar o `if` mais próximo.
- **Deixar a gramática** e resolver no analisador: um analisador LR
  escolhe *shift* no conflito (Aula 5, "Conflitos"). É o mais comum.

# Aula 5 --- Análise sintática *bottom-up* (LR)

Um analisador LR lê os *tokens* e, com uma **pilha** e uma **tabela**,
decide se a entrada pertence à gramática e qual é a árvore. Esta aula
mostra como funciona (shift/reduce), como se **constrói a tabela** (LR(0),
depois SLR(1)) e o que são os **conflitos**.

## Análise *bottom-up*: shift e reduce

::: {.definicao title="--- Análise LR"}
**LR** = *Left-to-right parse, Rightmost derivation*: lê a entrada da
esquerda para a direita e constrói a **derivação mais à direita ao
contrário**, das folhas (os *tokens*) até ao símbolo inicial. Por isso é
***bottom-up***.

Tem a **entrada** (os terminais por ler) e uma **pilha** de símbolos, no
início vazia. Em cada passo faz uma de duas coisas:

- ***Shift***: tira o próximo terminal da entrada e empilha-o.
- ***Reduce*** por $X \to \gamma$: se $\gamma$ está no **topo** da pilha,
  tira $\gamma$ e empilha $X$.

Acrescenta-se à gramática um símbolo inicial novo $S'$, o terminal \$
(**fim da entrada**) e a produção $S' \to S\,\$$. Aceita-se quando sobra
$S$ e a entrada é só \$.
:::

Em relação à LL (Aula 7), a LR reconhece **mais linguagens**, a gramática
reescreve-se **mais facilmente** para ela, e as ambiguidades resolvem-se
com **prioridades e associatividades**, sem mexer na gramática (Aula 6).

::: {.exemplo title="--- Exemplo 1 dos slides: parêntesis equilibrados"}
Gramática: $S' \to S\,\$$ e $S \to (S)S \mid \varepsilon$. Entrada `()`.

| Pilha | Entrada | Ação | Porquê |
|:--|--:|:--------|:------------|
| $\varepsilon$ | `()$` | shift | nada no topo para reduzir |
| `(` | `)$` | reduce $S\to\varepsilon$ | dentro dos parêntesis há um $S$ (vazio) |
| `(S` | `)$` | shift | |
| `(S)` | `$` | reduce $S\to\varepsilon$ | falta o $S$ final de $(S)S$; é vazio |
| `(S)S` | `$` | reduce $S\to(S)S$ | o topo é o lado direito |
| $S$ | `$` | accept | sobrou $S$ e a entrada acabou |

*Reduce* $S\to\varepsilon$ tira **zero** símbolos e empilha $S$. Os
*reduce* lidos de baixo para cima dão a derivação mais à direita:
$S \Rightarrow (S)\underline{S} \Rightarrow (\underline{S}) \Rightarrow ()$.
:::

::: {.exemplo title="--- Exemplo 2 dos slides: expressões simples"}
Gramática: $E' \to E\,\$$ e $E \to E + \texttt{n} \mid \texttt{n}$.
Entrada `n+n`.

| Pilha | Entrada | Ação |
|:--|--:|:--|
| $\varepsilon$ | `n+n$` | shift |
| `n` | `+n$` | reduce $E\to\texttt{n}$ |
| $E$ | `+n$` | shift |
| $E$`+` | `n$` | shift |
| $E$`+n` | `$` | reduce $E\to E+\texttt{n}$ |
| $E$ | `$` | accept |

Com a pilha $E$`+n`, **não** se reduz o `n` sozinho a $E$: daria $E+E$,
que não é lado direito de nada. A decisão depende do que está **por
baixo** do topo, não só do topo: é o que a tabela LR resume num estado.
:::

## Tabela LR e o algoritmo de *parsing*

Para não olhar para a pilha toda em cada passo, **resume-se a pilha num
estado** (um número), e as ações ficam numa **tabela** indexada por
(estado no topo, próximo terminal).

::: {.definicao title="--- Tabela de parsing LR"}
Linhas = **estados**; colunas = **símbolos** (terminais, depois
não-terminais). Cada entrada é:

- **$s\,q$** (*shift q*): consome o próximo terminal e empilha o estado $q$;
- **$r\,k$** (*reduce k*), sendo a produção $k$ $X \to \alpha_1\dots
  \alpha_n$: **tira $n$ estados**, olha para o estado que fica no topo, e
  empilha o que estiver em ($\text{topo}$, $X$) --- um $g\,q$. **Não
  consome** a entrada;
- **$g\,q$** (*go q*): só nas colunas de não-terminais, usado depois de um
  *reduce*;
- **$a$** (*accept*): aceita;
- **vazia**: erro de sintaxe.
:::

**Procedimento** (cada passo):

1. **Estado no topo e próximo terminal?** Lê essa entrada da tabela.
2. **$s\,q$:** empilha $q$ e avança na entrada.
3. **$r\,k$:** quantos símbolos tem o lado direito da produção $k$?
   Tira esse número de estados ($X\to\varepsilon$ tira **zero**). Com o
   estado que ficou no topo e a coluna do lado esquerdo $X$, lê $g\,q$ e
   empilha $q$. A entrada fica igual.
4. **$a$:** aceita. **Vazia:** erro.

**Erros típicos:** depois de um *reduce*, ir buscar o *goto* ao estado que
**foi tirado** em vez do que **ficou** no topo; avançar na entrada num
*reduce*; tirar um estado num *reduce* por $\varepsilon$.

::: {.exemplo title="--- Tabela dos slides"}
| Nº | Produção |
|:-:|:--|
| (0) | $T' \to T\,\$$ |
| (1) | $T \to R$ |
| (2) | $T \to aTc$ |
| (3) | $R \to \varepsilon$ |
| (4) | $R \to bR$ |

| | a | b | c | \$ | T | R |
|---|---|---|---|---|---|---|
| 0 | s3 | s4 | r3 | r3 | g1 | g2 |
| 1 | | | | a | | |
| 2 | | | r1 | r1 | | |
| 3 | s3 | s4 | r3 | r3 | g5 | g2 |
| 4 | | s4 | r3 | r3 | | g6 |
| 5 | | | s7 | | | |
| 6 | | | r4 | r4 | | |
| 7 | | | r2 | r2 | | |

Leitura: estado 0 com `a` → *shift*, vai para 3. Estado 3 com `c` →
*reduce* pela produção 3 ($R\to\varepsilon$). Estado 0 depois de um
*reduce* para $T$ → g1. Estado 1 com \$ → aceita.
:::

::: {.exemplo title="--- Análise de aabbbcc com a tabela acima (1/2)"}
"Estados" é a **pilha de estados** (o topo é o último número); "Símbolos"
é a pilha de símbolos correspondente, só para ajudar a ler.

| Estados | Símbolos | Entrada | Ação |
|:--|:--|--:|:-------------|
| 0 | $\varepsilon$ | `aabbbcc$` | (0,a) = s3: shift 3 |
| 0 3 | a | `abbbcc$` | (3,a) = s3: shift 3 |
| 0 3 3 | a a | `bbbcc$` | (3,b) = s4: shift 4 |
| 0 3 3 4 | a a b | `bbcc$` | (4,b) = s4: shift 4 |
| 0 3 3 4 4 | a a b b | `bcc$` | (4,b) = s4: shift 4 |
| 0 3 3 4 4 4 | a a b b b | `cc$` | (4,c) = r3 |
| 0 3 3 4 4 4 6 | a a b b b R | `cc$` | (6,c) = r4 |
| 0 3 3 4 4 6 | a a b b R | `cc$` | (6,c) = r4 |

- **(4,c) = r3**, $R\to\varepsilon$: tira **0** estados. Topo 4;
  (4,R) = g6, empilha 6.
- **(6,c) = r4**, $R \to bR$: tira **2** estados, fica `0 3 3 4 4`. Topo
  4; (4,R) = g6, empilha 6.
- **(6,c) = r4** outra vez: tira 2, fica `0 3 3 4`; (4,R) = g6, empilha 6.
:::

::: {.exemplo title="--- Análise de aabbbcc com a tabela acima (2/2)"}
| Estados | Símbolos | Entrada | Ação |
|:--|:--|--:|:-------------|
| 0 3 3 4 6 | a a b R | `cc$` | (6,c) = r4 |
| 0 3 3 2 | a a R | `cc$` | (2,c) = r1 |
| 0 3 3 5 | a a T | `cc$` | (5,c) = s7: shift 7 |
| 0 3 3 5 7 | a a T c | `c$` | (7,c) = r2 |
| 0 3 5 | a T | `c$` | (5,c) = s7: shift 7 |
| 0 3 5 7 | a T c | `$` | (7,\$) = r2 |
| 0 1 | T | `$` | (1,\$) = a: **accept** |

- **(6,c) = r4**: tira 2 de `0 3 3 4 6`, fica `0 3 3`. (3,R) = g2,
  empilha 2.
- **(2,c) = r1**, $T\to R$: tira 1, fica `0 3 3`. (3,T) = g5, empilha 5.
- **(7,c) = r2**, $T\to aTc$: tira **3** de `0 3 3 5 7`, fica `0 3`.
  (3,T) = g5, empilha 5.
- **(7,\$) = r2**: tira 3 de `0 3 5 7`, fica `0`. (0,T) = g1, empilha 1.
  Com \$, (1,\$) = a: aceita.
:::

::: {.definicao title="--- Algoritmo de parsing LR"}
```
stack = empty; push(0, stack); next = getToken()
loop
  case table[top(stack), next] of
    shift s:  push(s, stack); next = getToken()
    reduce p: let X = lado esquerdo da producao p
                  n = comprimento do lado direito da producao p
              pop n elementos da pilha
              lookup table[top(stack), X] e encontra "go s"
              push(s, stack)
    accept:   termina com sucesso
    vazio:    reporta erro
```

A decisão vem **só da tabela**, e basta guardar estados na pilha. **O
difícil é construir a tabela**, o que se faz uma vez, a partir da
gramática.
:::

**LR(0), LR(1), LR(k)** é o número de símbolos de *look-ahead* que a tabela
usa para decidir. LR(0) não usa nenhum e reconhece poucas linguagens;
LR(k) com $k\geq2$ dá tabelas enormes; **LR(1) chega para quase todas as
linguagens de programação**.

## Autómato e tabela LR(0)

### Items LR(0)

::: {.definicao title="--- Item LR(0)"}
Uma produção com uma **posição marcada** ($\bullet$) no lado direito.
$A \to \beta \bullet \gamma$ quer dizer: **$\beta$ já está no topo da
pilha**, e falta reconhecer $\gamma$.

- $A \to \bullet\gamma$ --- **item inicial**: ainda nada reconhecido.
- $A \to \gamma\bullet$ --- **item completo**: pode reduzir-se a $A$.

Um lado direito de comprimento $n$ dá $n+1$ items ($S\to\varepsilon$ dá só
$S\to\bullet$). Os **estados** do autómato LR são **conjuntos de items**.
:::

::: exemplo
Os 9 items da gramática dos parêntesis:

| Produções | Items |
|:--|:--------|
| $S' \to S\,\$$ | $S'\to\bullet S\,\$ \quad S'\to S\bullet\$ \quad S'\to S\,\$\bullet$ |
| $S \to (S)S$ | $S\to\bullet(S)S \quad S\to(\bullet S)S \quad S\to(S\bullet)S$ |
| | $S\to(S)\bullet S \quad S\to(S)S\bullet$ |
| $S \to \varepsilon$ | $S\to\bullet$ |
:::

### O autómato: fecho e goto

Os items ligam-se num **NFA**: por um símbolo $X$, de $A\to\alpha\bullet
X\gamma$ para $A\to\alpha X\bullet\gamma$ (um terminal depois de um
*shift*, um não-terminal depois de um *reduce*); e por $\varepsilon$, de
$A\to\alpha\bullet B\gamma$ para **todos** os $B\to\bullet\beta$ (para
passar por cima de $B$ é preciso começar a reconhecer um $B$). O estado
inicial é $S'\to\bullet S\,\$$, e não há estados finais (aceita-se no
\$).

![](figuras/lr0_nfa_parenteses.pdf){width=95%}

*NFA de items dos parêntesis; tracejado: transições-$\varepsilon$.*

Este NFA passa a DFA pela construção de subconjuntos (Aula 2). Na prática
faz-se logo o DFA, sem desenhar o NFA:

::: {.definicao title="--- Fecho e goto"}
- **fecho(I)** (o closure): para cada item de $I$ com o ponto **antes de
  um não-terminal** $B$, junta **todos** os $B\to\bullet\beta$; repete
  com os que entraram, até não entrar nada.
- **goto(I, X)**: pega nos items de $I$ com o ponto **antes de $X$**,
  avança o ponto por cima de $X$, e faz o **fecho**.
:::

**Procedimento para o autómato e a tabela LR(0):**

1. **Aumenta e numera:** junta $S'\to S\,\$$ (produção 0) e numera as
   outras.
2. **Estado 0** = fecho($\{S'\to\bullet S\,\$\}$).
3. **Para cada estado: que símbolos aparecem logo a seguir a um
   $\bullet$?** Para cada um, calcula o goto.
4. **O resultado (já com o fecho) é um estado que já existe?** Liga-o. Se
   não, é um estado novo. Repete até não aparecerem novos.
5. **Tabela:** transição por terminal $t$ de $i$ para $j$ → $s\,j$ em
   $(i,t)$; por não-terminal $X$ → $g\,j$ em $(i,X)$; item completo
   $A\to\gamma\bullet$ (produção $k$) no estado $i$ → $r\,k$ em **todas**
   as colunas de terminais da linha $i$; $S'\to S\bullet\$$ → accept em
   $(i,\$)$.
6. **Há entradas com duas ações?** Se não, a gramática é **LR(0)**.

**Erros típicos:** fazer o fecho só um nível (com $E\to(\bullet L)$ entram
$L\to\bullet L,E$ e $L\to\bullet E$; este tem o ponto antes de $E$, por
isso entram também $E\to\bullet(L)$ e $E\to\bullet\texttt{a}$); comparar
estados **antes** do fecho (dois goto diferentes podem dar o mesmo
estado); pôr *reduce* nas colunas dos não-terminais.

::: {.exemplo title="--- DFA LR(0) dos parêntesis, passo a passo (1/2)"}
Gramática: (0) $S'\to S\,\$$, (1) $S\to(S)S$, (2) $S\to\varepsilon$.
Numeração dos estados como nos slides.

**Estado 0** = fecho($\{S'\to\bullet S\,\$\}$). O ponto está antes de
$S$: entram $S\to\bullet(S)S$ e $S\to\bullet$. Nestes, o ponto está antes
de `(` ou no fim: não entra mais nada.
$$0 = \{\, S'\to\bullet S\,\$,\ \ S\to\bullet(S)S,\ \ S\to\bullet \,\}$$

**De 0** (a seguir a um ponto aparecem `(` e $S$):

- goto(0, `(`): de $S\to\bullet(S)S$ vem $S\to(\bullet S)S$; o fecho junta
  $S\to\bullet(S)S$ e $S\to\bullet$. **Estado 2** $= \{S\to(\bullet S)S,\
  S\to\bullet(S)S,\ S\to\bullet\}$.
- goto(0, $S$): de $S'\to\bullet S\,\$$ vem $S'\to S\bullet\$$; ponto
  antes de \$, o fecho não junta nada. **Estado 1** $= \{S'\to S\bullet\$\}$.

**De 1**: só por \$, que é o *accept*.
:::

::: {.exemplo title="--- DFA LR(0) dos parêntesis, passo a passo (2/2)"}
**De 2** $= \{S\to(\bullet S)S,\ S\to\bullet(S)S,\ S\to\bullet\}$:

- goto(2, `(`): de $S\to\bullet(S)S$ vem $S\to(\bullet S)S$, cujo fecho é
  o **estado 2** outra vez (ciclo).
- goto(2, $S$): de $S\to(\bullet S)S$ vem $S\to(S\bullet)S$; ponto antes
  de `)`. **Estado 3** $= \{S\to(S\bullet)S\}$.

**De 3**: goto(3, `)`) dá $S\to(S)\bullet S$; ponto antes de $S$, entram
$S\to\bullet(S)S$ e $S\to\bullet$. **Estado 4** $= \{S\to(S)\bullet S,\
S\to\bullet(S)S,\ S\to\bullet\}$.

**De 4**:

- goto(4, `(`): de $S\to\bullet(S)S$ vem o **estado 2**.
- goto(4, $S$): de $S\to(S)\bullet S$ vem $S\to(S)S\bullet$. **Estado 5**
  $= \{S\to(S)S\bullet\}$.

**De 5**: nada (só um item completo). Fim: estados 0 a 5.

![](figuras/lr0_dfa_parenteses.pdf){width=95%}

*A rosa: os estados que vão ter conflitos na tabela LR(0).*
:::

::: {.exemplo title="--- Tabela LR(0) dos parêntesis"}
Passo 5 do procedimento:

- *Shifts*: s2 em (0,`(`), (2,`(`), (4,`(`); s4 em (3,`)`).
- *Gotos*: g1, g3, g5 na coluna $S$ das linhas 0, 2, 4.
- *Reduces*: 0, 2 e 4 têm $S\to\bullet$ (produção 2): r2 em todas as
  colunas terminais. O 5 tem $S\to(S)S\bullet$ (produção 1): r1 em todas.
- *Accept*: (1, \$).

| | ( | ) | \$ | S |
|---|---|---|---|---|
| 0 | **s2, r2** | r2 | r2 | g1 |
| 1 | | | a | |
| 2 | **s2, r2** | r2 | r2 | g3 |
| 3 | | s4 | | |
| 4 | **s2, r2** | r2 | r2 | g5 |
| 5 | r1 | r1 | r1 | |

Em 0, 2 e 4 com `(` há **duas ações**: *shift* (abrir um par novo) ou
*reduce* $S\to\varepsilon$. São **conflitos shift/reduce**: a gramática
**não é LR(0)**. (A SLR(1), abaixo, resolve-os.)
:::

::: {.exemplo title="--- Exercício 3(a) (Folha lab. 3) = Exercício 1 dos slides: autómato"}
Mostrar que $A \to (A) \mid \texttt{a}$ é LR(0). Passo 1: (0)
$A'\to A\,\$$, (1) $A\to(A)$, (2) $A\to\texttt{a}$.

**Estado 0** = fecho($\{A'\to\bullet A\,\$\}$): ponto antes de $A$, entram
$A\to\bullet(A)$ e $A\to\bullet\texttt{a}$.
$0 = \{A'\to\bullet A\,\$,\ A\to\bullet(A),\ A\to\bullet\texttt{a}\}$.

- goto(0, `(`) = fecho($\{A\to(\bullet A)\}$) = $\{A\to(\bullet A),\
  A\to\bullet(A),\ A\to\bullet\texttt{a}\}$: **estado 1**.
- goto(0, `a`) = $\{A\to\texttt{a}\bullet\}$: **estado 2**.
- goto(0, $A$) = $\{A'\to A\bullet\$\}$: **estado 3**.

**De 1**: goto(1, `(`) = **estado 1**; goto(1, `a`) = **estado 2**;
goto(1, $A$) = $\{A\to(A\bullet)\}$: **estado 4**.

**De 2** (só item completo) e **de 3** (só \$, accept): nada.

**De 4**: goto(4, `)`) = $\{A\to(A)\bullet\}$: **estado 5**, sem
transições.

![](figuras/lr0_dfa_A_parenteses.pdf){width=80%}
:::

::: {.exemplo title="--- Exercício 3(a) (Folha lab. 3): tabela e verificação"}
*Shifts*: s1 em (0,`(`) e (1,`(`); s2 em (0,`a`) e (1,`a`); s5 em (4,`)`).
*Gotos*: g3 em (0,$A$), g4 em (1,$A$). *Reduces*: estado 2 (produção 2) r2
em todas as colunas terminais; estado 5 (produção 1) r1 em todas.
*Accept*: (3,\$).

| | ( | ) | a | \$ | A |
|---|---|---|---|---|---|
| 0 | s1 | | s2 | | g3 |
| 1 | s1 | | s2 | | g4 |
| 2 | r2 | r2 | r2 | r2 | |
| 3 | | | | a | |
| 4 | | s5 | | | |
| 5 | r1 | r1 | r1 | r1 | |

**Nenhuma entrada tem duas ações** (os estados com *reduce* não têm
*shift*): a gramática **é LR(0)**. Teste com `((a))`:

| Estados | Símbolos | Entrada | Ação |
|:--|:--|--:|:------------|
| 0 | $\varepsilon$ | `((a))$` | s1 |
| 0 1 | ( | `(a))$` | s1 |
| 0 1 1 | ( ( | `a))$` | s2 |
| 0 1 1 2 | ( ( a | `))$` | r2: tira 1, topo 1, (1,A) = g4 |
| 0 1 1 4 | ( ( A | `))$` | s5 |
| 0 1 1 4 5 | ( ( A ) | `)$` | r1: tira 3, topo 1, (1,A) = g4 |
| 0 1 4 | ( A | `)$` | s5 |
| 0 1 4 5 | ( A ) | `$` | r1: tira 3, topo 0, (0,A) = g3 |
| 0 3 | A | `$` | accept |
:::

::: {.pratica title="--- Autómato e tabela LR(0) (Folha lab. 3, Exercícios 4 e 5)"}
**Ex. 4** Gramática $E \to (L) \mid \texttt{a}$, $L \to L,E \mid E$.

- **(a)** Derivação de `((a),a,(a,a))`. Usa as derivações da Aula 4;
  escolhe sempre o não-terminal mais à esquerda para não te perderes.
- **(b)** Autómato LR(0). Atenção ao estado depois de `(`: tem o ponto
  antes de $L$, e $L\to\bullet L,E$ também tem o ponto antes de $L$.
- **(c)** É LR(0)? Procura estados com um item completo **e** outro item
  (com *shift* ou outro *reduce*).

**Ex. 5** Declarações de C: $Decl \to Type\ Varlist\ ;$,
$Type \to \texttt{int} \mid \texttt{float}$,
$Varlist \to Varlist\,,\,\texttt{ident} \mid \texttt{ident}$.

- **(a)** Autómato e tabela LR(0), como no Exercício 3(a) acima.
- **(b)** Simula `int x,y,z;` com a pilha de estados, como no teste de
  `((a))` acima (o analisador lexical dá `int ident , ident , ident ;`).
:::

## Análise SLR(1)

A LR(0) põe o *reduce* em todas as colunas, e por isso tem conflitos em
gramáticas simples (a dos parêntesis). A **SLR(1)** (*Simple LR*) olha
para o **próximo terminal**: só reduz para $A$ se esse terminal **pode
vir a seguir a um $A$**. Esse conjunto é o FOLLOW($A$).

### NULLABLE, FIRST e FOLLOW

Servem para a SLR(1) e para a LL(1) (Aula 7).

::: {.definicao title="--- NULLABLE, FIRST e FOLLOW"}
Numa gramática com inicial $S$, e $\gamma$ uma sequência de símbolos:

- **NULLABLE($\gamma$)**: verdade se $\gamma\Rightarrow^*\varepsilon$
  ($\gamma$ é **anulável**).
- **FIRST($\gamma$)** $=\{x\in\Sigma : \gamma\Rightarrow^* x\beta\}$: os
  terminais por que podem **começar** as palavras derivadas de $\gamma$.
- **FOLLOW($X$)** $=\{c\in\Sigma : S\Rightarrow^*\alpha X c\beta\}$: os
  terminais que podem aparecer **logo a seguir** a $X$. Com $S'\to S\,\$$,
  o \$ está em FOLLOW($S$).
:::

As definições não dizem como calcular; para isso há **equações** ($a$
terminal, $\alpha,\beta$ sequências, $X\to\gamma_1\mid\dots\mid\gamma_n$
todas as produções de $X$):

| | NULLABLE | FIRST |
|:--|:--|:--|
| $\varepsilon$ | True | $\emptyset$ |
| $a$ | False | $\{a\}$ |
| $\alpha\beta$ | NULLABLE($\alpha$) $\wedge$ NULLABLE($\beta$) | FIRST($\alpha$) $\cup$ FIRST($\beta$) se NULLABLE($\alpha$); senão FIRST($\alpha$) |
| $X$ | NULLABLE($\gamma_1$) $\vee\dots\vee$ NULLABLE($\gamma_n$) | FIRST($\gamma_1$) $\cup\dots\cup$ FIRST($\gamma_n$) |

**FOLLOW**: para **cada ocorrência** de um não-terminal $X$ num lado
direito, $Y\to\alpha X\beta$:

1. FOLLOW($X$) $\supseteq$ FIRST($\beta$);
2. se NULLABLE($\beta$) (incluindo $\beta$ vazio), FOLLOW($X$) $\supseteq$
   FOLLOW($Y$).

**Procedimento (ponto fixo):**

1. **NULLABLE primeiro**, depois **FIRST**, depois **FOLLOW** (cada um usa
   os anteriores).
2. Começa com tudo False / $\emptyset$.
3. Calcula os lados direitos das equações com os valores atuais; repete
   até uma passagem não mudar nada.

Termina sempre (os conjuntos só crescem e são finitos), e dá a **menor**
solução. Nos slides cada iteração usa **só a coluna anterior**; à mão
pode usar-se logo cada valor novo na mesma passagem, o que chega ao mesmo
resultado em menos passagens (interpretação).

**Erros típicos:** pôr $\varepsilon$ dentro do FIRST (aqui o vazio é o
NULLABLE, à parte); esquecer o \$ em FOLLOW($S$); no FOLLOW de um $X$ no
fim de $Y\to\alpha X$, juntar FIRST($Y$) em vez de **FOLLOW($Y$)**; em
$\alpha\beta$ com $\alpha$ anulável, esquecer o FIRST($\beta$).

::: {.exemplo title="--- NULLABLE e FIRST das expressões aritméticas"}
$E \to E+T \mid T$, $T\to T*F\mid F$, $F\to\texttt{num}\mid(E)$.

**NULLABLE**: $N(E) = (N(E)\wedge N(+)\wedge N(T))\vee N(T)$,
$N(T) = (N(T)\wedge N(*)\wedge N(F))\vee N(F)$,
$N(F) = N(\texttt{num})\vee N((E)) =$ False. Partindo de tudo False, a
iteração 1 dá tudo False: estabiliza logo. **Nada é anulável.**

**FIRST**: como $E$ e $T$ não são anuláveis, FIRST($E+T$) = FIRST($E$) e
FIRST($T*F$) = FIRST($T$):

- FIRST($E$) = FIRST($E$) $\cup$ FIRST($T$)
- FIRST($T$) = FIRST($T$) $\cup$ FIRST($F$)
- FIRST($F$) = FIRST(num) $\cup$ FIRST($(E)$) = $\{\texttt{num}, (\}$

| | 0 | 1 | 2 | 3 | 4 |
|:--|:-:|:-:|:-:|:-:|:-:|
| FIRST($E$) | $\emptyset$ | $\emptyset$ | $\emptyset$ | $\{\texttt{num}, (\}$ | $\{\texttt{num}, (\}$ |
| FIRST($T$) | $\emptyset$ | $\emptyset$ | $\{\texttt{num}, (\}$ | $\{\texttt{num}, (\}$ | $\{\texttt{num}, (\}$ |
| FIRST($F$) | $\emptyset$ | $\{\texttt{num}, (\}$ | $\{\texttt{num}, (\}$ | $\{\texttt{num}, (\}$ | $\{\texttt{num}, (\}$ |

Na 1 só muda FIRST($F$), que é constante; na 2, FIRST($T$) recebe o
FIRST($F$) da coluna 1; na 3, FIRST($E$) recebe o FIRST($T$) da coluna 2;
a 4 é igual à 3: ponto fixo. **FIRST($E$) = FIRST($T$) = FIRST($F$) =
$\{\texttt{num}, (\}$.**
:::

::: {.exemplo title="--- FOLLOW da gramática dos parêntesis"}
Produções: $S'\to S\,\$$, $S\to(S)S$, $S\to\varepsilon$. Ocorrências de
$S$ num lado direito:

1. $S'\to \underline{S}\,\$$: FIRST(\$) = $\{\$\}$, logo $\$ \in$ FOLLOW($S$).
2. $S\to(\underline{S})S$: FIRST($)S$) = $\{)\}$, logo $) \in$ FOLLOW($S$).
3. $S\to(S)\underline{S}$: no fim, junta FOLLOW($S$) a si próprio: nada.

Segunda passagem: nada muda. **FOLLOW($S$) = $\{\,),\ \$\,\}$**: um $S$
acaba antes de um `)` ou no fim da entrada.
:::

::: {.exemplo title="--- FOLLOW das expressões aritméticas"}
$E'\to E\,\$$, $E \to E+T \mid T$, $T\to T*F\mid F$,
$F\to\texttt{num}\mid(E)$, com NULLABLE e FIRST do exemplo anterior.

- **$E$** em $E'\to\underline{E}\,\$$ (\$), $E\to\underline{E}+T$ ($+$) e
  $F\to(\underline{E})$ (`)`). FOLLOW($E$) = $\{\$, +, )\}$.
- **$T$** em $E\to E+\underline{T}$ e $E\to\underline{T}$ (no fim: junta
  FOLLOW($E$)) e em $T\to\underline{T}*F$ ($*$). FOLLOW($T$) =
  $\{\$,+,),*\}$.
- **$F$** em $T\to T*\underline{F}$ e $T\to\underline{F}$, sempre no fim:
  junta FOLLOW($T$). FOLLOW($F$) = $\{\$,+,),*\}$.

Segunda passagem: nada muda.
:::

### Tabela SLR(1)

::: {.definicao title="--- Tabela SLR(1)"}
Mesmo **autómato** e mesmo **algoritmo** do LR(0). Muda só o passo dos
*reduces*: um item completo $A\to\gamma\bullet$ (produção $k$) no estado
$i$ dá $r\,k$ **só nas colunas dos terminais de FOLLOW($A$)**. A gramática
é **SLR(1)** se a tabela não tiver conflitos.
:::

**Procedimento:** (1) autómato LR(0); (2) FOLLOW de cada não-terminal que
tenha item completo; (3) tabela com os *reduces* só no FOLLOW; (4) há
entradas duplas?

::: {.exemplo title="--- Tabela SLR(1) dos parêntesis"}
Mesmo DFA (estados 0 a 5), mesmos *shifts* e *gotos*. Os *reduces* vão só
para FOLLOW($S$) = $\{\,),\ \$\,\}$:

- 0, 2 e 4 ($S\to\bullet$, produção 2): r2 em `)` e \$, **não** em `(`;
- 5 ($S\to(S)S\bullet$, produção 1): r1 em `)` e \$.

| | ( | ) | \$ | S |
|---|---|---|---|---|
| 0 | s2 | r2 | r2 | g1 |
| 1 | | | a | |
| 2 | s2 | r2 | r2 | g3 |
| 3 | | s4 | | |
| 4 | s2 | r2 | r2 | g5 |
| 5 | | r1 | r1 | |

**Sem conflitos**: a gramática **é SLR(1)** (sem ser LR(0)). O conflito em
`(` desaparece porque `(` não está em FOLLOW($S$): com `(` à frente, um $S$
vazio nunca estaria certo, e faz-se *shift*.
:::

::: {.exemplo title="--- Análise de (()) com a tabela SLR(1)"}
| Estados | Símbolos | Entrada | Ação |
|:--|:--|--:|:-------------|
| 0 | $\varepsilon$ | `(())$` | s2 |
| 0 2 | ( | `())$` | s2 |
| 0 2 2 | ( ( | `))$` | r2: tira 0, topo 2, (2,S) = g3 |
| 0 2 2 3 | ( ( S | `))$` | s4 |
| 0 2 2 3 4 | ( ( S ) | `)$` | r2: tira 0, topo 4, (4,S) = g5 |
| 0 2 2 3 4 5 | ( ( S ) S | `)$` | r1: tira 4, topo 2, (2,S) = g3 |
| 0 2 3 | ( S | `)$` | s4 |
| 0 2 3 4 | ( S ) | `$` | r2: tira 0, topo 4, (4,S) = g5 |
| 0 2 3 4 5 | ( S ) S | `$` | r1: tira 4, topo 0, (0,S) = g1 |
| 0 1 | S | `$` | accept |

No primeiro passo (estado 0 com `(`), onde a LR(0) tinha conflito, a
SLR(1) diz s2.
:::

::: {.pratica title="--- SLR(1) (Folha lab. 3, Exercício 3(b), e exames)"}
**Ex. 3(b)** Mostra que $T\to R$, $T\to aTc$, $R\to\varepsilon$,
$R\to bR$ é SLR(1): constrói o autómato e a tabela. Justifica que **não**
é LR(0) mostrando os conflitos da tabela LR(0).

Pista: é a gramática da "Tabela dos slides", por isso podes comparar no
fim. Os slides avisam que a tua numeração dos estados pode sair diferente,
mas sem conflitos. Calcula FOLLOW($T$) e FOLLOW($R$) primeiro (a produção
$T\to R$ faz com que FOLLOW($T$) entre em FOLLOW($R$)).

**Exames (pergunta 3).** Em cada gramática: **(a)** NULLABLE, FIRST e
FOLLOW dos não-terminais, justificados com as equações de cada produção;
**(b)** o autómato LR(0) não determinístico (um estado por item), o
determinístico e a tabela SLR(1); **(c)** "é LR(0)? é SLR(1)?",
justificado com a tabela.

- **E24.3** (Exame 2024) Tipos, com os terminais `int`, `bool` e `->`:
  $S\to T\,\$$, $T\to B\texttt{->}T$, $T\to B$, $B\to\texttt{int}$,
  $B\to\texttt{bool}$. Alíneas **(a)**, **(b)** e **(c)**.
- **E23.3** (Exame 2023) Listas de números, com os terminais `num`, `(`
  e `)`: $S\to T\,\$$, $T\to\texttt{num}$, $T\to(L)$, $L\to LT$,
  $L\to\varepsilon$. Alíneas **(a)** e **(b)**.
- **E23R.3** (Exame 2023, recurso) $S\to T\,\$$, $T\to R$, $T\to aTb$,
  $R\to bR$, $R\to\varepsilon$. **(a)** conjuntos; **(b)** autómatos,
  tabela e "a **linguagem** é SLR(1)?". Compara com o Ex. 3, alínea b (o mesmo, com `c` no
  lugar do último `b`).
- **E22.3** (Exame 2022) $S\to E\,\$$, $E\to\texttt{num}$,
  $E\to E+E$. Sem NULLABLE: **(a)** DFA e tabela, **(b)** é SLR(1)?
:::

## Conflitos e como resolvê-los

::: {.definicao title="--- Conflito"}
Uma entrada da tabela com **duas ou mais ações**:

- **shift/reduce**: um *shift* e um *reduce* na mesma entrada;
- **reduce/reduce**: dois *reduce* na mesma entrada.
:::

Uma gramática ambígua dá **sempre** conflitos (duas árvores querem dizer
que nalgum passo duas ações levam à aceitação). O contrário não: a dos
parêntesis não é ambígua e tinha conflitos LR(0). Para os eliminar:

- **reescrever a gramática** (Aula 4);
- declarar **associatividades e precedências** dos *tokens* (Aula 6);
- escolher ***shift*** em vez de *reduce*, que é o que os geradores fazem
  por omissão.

**Para decidir um conflito à mão:** escreve uma entrada que chegue a esse
estado com esse terminal à frente, e vê **que árvore dá cada ação**; fica
a que dá a árvore que queres.

::: {.exemplo title="--- Dangling else num analisador SLR(1)"}
$S \to \texttt{if cond then } S \texttt{ else } S \mid \texttt{if cond then } S \mid \texttt{skip}$.
Há um estado com estes dois items:
$$S \to \texttt{if cond then } S \bullet \qquad\qquad S \to \texttt{if cond then } S \bullet \texttt{ else } S$$

Com `else` à frente pode fazer-se **shift** do `else` (segundo item) ou
**reduce** pela produção sem `else` (primeiro item), porque
$\texttt{else} \in$ FOLLOW($S$) = $\{\texttt{else}, \$\}$. Conflito
shift/reduce.

Em `if cond then if cond then skip else skip`, com a pilha
`if cond then if cond then S` e `else` à frente:

- **shift**: o `else` junta-se ao `if` **de dentro**:
  `if cond then { if cond then skip else skip }`;
- **reduce**: fecha o `if` de dentro sem `else`, e o `else` fica para o de
  fora: `if cond then { if cond then skip } else skip`.

Quer-se a primeira (Pascal, C, Java: o `else` liga-se ao `if` mais
próximo), por isso o *shift* por omissão resolve este caso sem mexer na
gramática.
:::

## Extras: LR(1) e LALR(1)

A SLR(1) não chega para algumas construções das linguagens de
programação. A **LR(1)** resolve-as, mas pode ter **muitos mais estados**;
os geradores usam a **LALR(1)**, mais compacta. Percebendo a SLR(1) já se
percebe e usa um gerador; o resto fica numa linha cada.

- **Item LR(1)**: $(A\to\alpha\bullet\beta,\ a)$, um item LR(0) com um
  terminal $a$ de *look-ahead*: "$\alpha$ está no topo e o resto da
  entrada deriva de $\beta a$".
- **Fecho**: de $(A\to\alpha\bullet B\gamma,\ a)$ entram
  $(B\to\bullet\beta,\ b)$ para **todos** os $B\to\beta$ e **todos** os
  $b\in$ FIRST($\gamma a$). Avançar o ponto não muda o *look-ahead*.
- **Reduce** $A\to\alpha$ só quando o estado tem $(A\to\alpha\bullet,\ a)$
  **e o próximo terminal é $a$** (mais preciso do que o FOLLOW).
- **LALR(1)**: junta os estados LR(1) com os mesmos items LR(0); fica com
  o número de estados do LR(0) e *look-aheads* mais precisos que o FOLLOW.

::: {.exemplo title="--- O início do autómato LR(1) dos parêntesis †"}
$S'\to S\,\$$, $S\to(S)S\mid\varepsilon$.

**Estado inicial.** De $S'\to\bullet S\,\$$: ponto antes de $S$, com
$\gamma = \$$, FIRST(\$) = $\{\$\}$. Entram $(S\to\bullet(S)S,\ \$)$ e
$(S\to\bullet,\ \$)$.

**Depois de `(`.** De $(S\to\bullet(S)S,\ \$)$ vem $(S\to(\bullet S)S,\
\$)$. Ponto antes de $S$, com $\gamma = )S$: FIRST($)S\$$) $= \{)\}$.
Entram $(S\to\bullet(S)S,\ ))$ e $(S\to\bullet,\ ))$.

Aqui o *reduce* $S\to\varepsilon$ faz-se **só com `)`** (em SLR(1) era com
`)` e \$).
:::

# Aula 6 --- Geradores de analisadores sintáticos e sintaxe abstrata

A tabela LR só se faz à mão para gramáticas pequenas; para uma linguagem
real usa-se um **gerador**. Esta aula: os geradores **Happy** (Haskell) e
**Bison** (C), as **ações semânticas** que calculam valores ou constroem a
árvore, os **conflitos** resolvidos com precedências, e a **sintaxe
abstrata** (a AST), que é o que a análise sintática entrega.

## Geradores de analisadores LR

::: {.definicao title="--- Gerador de analisadores sintáticos"}
Recebe uma **gramática** com uma ação em cada produção e produz o
**código** de um analisador LR para ela: o autómato, a tabela e o ciclo de
*parsing* da Aula 5. **Yacc** (o original do UNIX, para C), **Bison** (a
versão GNU, C/C++) e **Happy** (Haskell) geram analisadores **LALR(1)**.
:::

Cada um trabalha com um gerador lexical da Aula 3: **Happy + Alex** em
Haskell, **Bison + Flex** em C.

![Pipeline Alex/Happy e Flex/Bison](figuras/pipeline_happy_bison.pdf){width=70%}

```
$ alex Lexer.x                        $ bison -d parser.y
$ happy Parser.y                      $ flex lexer.x
$ ghc -o prog Lexer.hs Parser.hs ...  $ gcc -o prog parser.tab.c lex.yy.c ...
```

Os dois lados têm de concordar nos *tokens*. Em C, o `-d` do Bison gera o
*header* `parser.tab.h` com os códigos dos *tokens*, que o *lexer* inclui.
Em Haskell, o tipo `Token` define-se no `Lexer.x` e o `Parser.y` importa-o.

## Happy

Um ficheiro `Parser.y` tem cinco partes. Exemplo dos slides, expressões
com `+` e parêntesis já desambiguadas (Aula 4):

```
{                                   -- (1) código Haskell do início
module Parser where
import Lexer
}

%name parser                        -- (2) diretivas
%tokentype { Token }
%error { parseError }

%token                              -- (3) tokens
num         { TOK_NUM $$ }
'+'         { TOK_PLUS }
'('         { TOK_LPAREN }
')'         { TOK_RPAREN }

%%                                  -- (4) gramática

Exp : Term                 { () }
    | Exp '+' Term         { () }

Term : num                 { () }
     | '(' Exp ')'         { () }

{                                   -- (5) código Haskell do fim
parseError :: [Token] -> a
parseError toks = error "parse error"
}
```

com `data Token = TOK_NUM Int | TOK_PLUS | TOK_LPAREN | TOK_RPAREN` no
`Lexer.x`.

- **(1)** e **(5)**: Haskell copiado para o `Parser.hs`. A `parseError` é
  chamada num erro sintático (entrada vazia da tabela).
- **(2)**: `%name` é o **nome da função** gerada; `%tokentype` o tipo dos
  *tokens*; `%error` a função de erro.
- **(3)**: `%token` liga cada **terminal** da gramática (à esquerda) ao
  **padrão Haskell** do *token* (à direita). O `$$` marca o **valor** do
  *token*: o de `TOK_NUM 42` é `42`. Sem `$$`, o valor é o próprio *token*.
- **(4)**: as produções, com `:` no lugar de $\to$. **O primeiro
  não-terminal é o símbolo inicial.**

Aqui as ações devolvem todas `()`, por isso `parser :: [Token] -> ()` só
**reconhece**. O programa principal faz
`print (parser $ alexScanTokens txt)` sobre o `getContents`: imprime `()`
se a entrada respeita a gramática, ou a `parseError` lança uma exceção.

## Ações semânticas

Um **compilador** quer uma **representação do programa** (a árvore); um
**interpretador** quer o **resultado**. As duas coisas fazem-se com as
**ações** das produções.

::: {.definicao title="--- Ação semântica e valor semântico"}
Cada símbolo tem um **valor semântico**: o de um **terminal** vem do
`%token` (o `$$`); o de um **não-terminal** é o resultado da ação da sua
produção. Numa ação, **`$1`, `$2`, `$3`, ...** são os valores dos
símbolos do **lado direito**, contando todos, terminais incluídos: em
`Exp : Exp '+' Term`, `$1` é o `Exp`, `$2` o `'+'` e `$3` o `Term`.

**A ação corre no *reduce*** dessa produção †: os símbolos do lado direito
estão no topo da pilha, cada um com o seu valor; a ação calcula o valor do
lado esquerdo, que é empilhado no lugar deles. Por isso as ações correm
**de baixo para cima** na árvore: os filhos antes do pai.
:::

**Erro típico:** contar só os não-terminais (`Exp '+' Term` → "`$2` é o
`Term`"). Conta-se **cada** símbolo: o `Term` é `$3`.

**Construir a árvore.** Declara-se um tipo algébrico e cada ação monta o
nó a partir dos filhos:

```
Exp : Term                 { $1 }
    | Exp '+' Term         { Add $1 $3 }

Term : num                 { Num $1 }
     | '(' Exp ')'         { $2 }

{
data Exp = Num Int | Add Exp Exp deriving Show
}
```

`Exp : Term { $1 }` passa a árvore do termo sem nó novo; `Add $1 $3`
deixa o `'+'` de fora (o construtor já diz que é soma); `'(' Exp ')'
{ $2 }` faz desaparecer os parêntesis (a forma da árvore guarda o
agrupamento). Fica `parser :: [Token] -> Exp`, e o resultado já é a
**AST** (ver abaixo).

**Calcular o resultado.** Com `{ $1 + $3 }` na soma, `{ $1 }` em `num` e
o resto igual, `parser :: [Token] -> Int` é um **interpretador**.

::: {.exemplo title="--- Os valores na pilha ao analisar (1+2)+3"}
Ações do interpretador; cada símbolo aparece como `símbolo:valor`. As
decisões *shift*/*reduce* são as da tabela LALR(1) do Happy.

| \# | Pilha | Entrada | Ação | Valor |
|:-:|:---------|--:|:--------------------|:---------|
| 1 | | `(1+2)+3` | shift `(` | |
| 2 | `(` | `1+2)+3` | shift `num` | *token*: 1 |
| 3 | `(` `num:1` | `+2)+3` | reduce `Term : num` | `$1` = 1 |
| 4 | `(` `Term:1` | `+2)+3` | reduce `Exp : Term` | `$1` = 1 |
| 5 | `(` `Exp:1` | `+2)+3` | shift `'+'` | |
| 6 | `(` `Exp:1` `+` | `2)+3` | shift `num` | *token*: 2 |
| 7 | `(` `Exp:1` `+` `num:2` | `)+3` | reduce `Term : num` | `$1` = 2 |
| 8 | `(` `Exp:1` `+` `Term:2` | `)+3` | reduce `Exp : Exp '+' Term` | 1+2 = 3 |
| 9 | `(` `Exp:3` | `)+3` | shift `')'` | |
| 10 | `(` `Exp:3` `)` | `+3` | reduce `Term : '(' Exp ')'` | `$2` = 3 |
| 11 | `Term:3` | `+3` | reduce `Exp : Term` | `$1` = 3 |
| 12 | `Exp:3` | `+3` | shift `'+'` | |
| 13 | `Exp:3` `+` | `3` | shift `num` | *token*: 3 |
| 14 | `Exp:3` `+` `num:3` | | reduce `Term : num` | `$1` = 3 |
| 15 | `Exp:3` `+` `Term:3` | | reduce `Exp : Exp '+' Term` | 3+3 = 6 |
| 16 | `Exp:6` | | accept | **6** |

No passo 8 o *reduce* tira os três símbolos do topo: `Exp:1` é `$1`, `+`
é `$2`, `Term:2` é `$3`, e a ação dá `$1 + $3`. No passo 10, `(` é `$1`,
`Exp:3` é `$2` e `)` é `$3`: a ação é `$2`.

Com as ações que constroem a árvore, os *shift*/*reduce* são os mesmos (a
tabela só depende da gramática); só mudam os valores: passos 3--4
`Num 1`; 7 `Num 2`; 8 `Add (Num 1) (Num 2)`; 10--11 o mesmo; 14 `Num 3`;
15 `Add (Add (Num 1) (Num 2)) (Num 3)`, que é o resultado.
:::

::: {.pratica title="--- Ações semânticas (exercício inventado)"}
**Ex. A** Com a gramática `Exp : Term | Exp '+' Term`,
`Term : num | '(' Exp ')'` desta secção:

- **(a)** Faz a tabela "pilha / entrada / ação / valor" para `2+(3+4)`,
  com as ações do interpretador (`$1 + $3`, ...). Diz em cada *reduce*
  quem são `$1`, `$2`, `$3`.
- **(b)** Que valor devolve `parser` para a mesma entrada com as ações
  que constroem a árvore (`Add $1 $3`, `Num $1`, `$2`)? Compara a forma da
  árvore com a de `(1+2)+3` no exemplo acima.
:::

## Bison

A calculadora dos slides em Bison (gerador LR do GNU para C, usado com o
Flex):

```
%{
#include <stdio.h>
#include <stdlib.h>
int yylex (void);
void yyerror (char const *);
%}
%define api.value.type {int}
%token TOK_NUM

%%

top : exp            { printf("%d\n", $1); }
    ;

exp :  term          { $$ = $1; }
    | exp '+' term   { $$ = $1 + $3; }
    ;

term : TOK_NUM       { $$ = $1; }
     | '(' exp ')'   { $$ = $2; }
     ;

%%

void yyerror (char const *msg) {
  printf("parse error: %s\n", msg);
  exit(-1);
}

int main(void) {
  yyparse();
}
```

A estrutura é a do Flex (`%{ C %}` e declarações, `%%`, regras, `%%`, C).
Cada regra acaba em `;`, e cada ação é um **bloco C** que dá o resultado
**atribuindo a `$$`**. A regra `top` é o símbolo inicial: a sua ação corre
uma vez, no último *reduce*, e imprime o resultado. O resto compara-se
com o Happy na tabela:

| | Happy | Bison |
|:------|:----------|:----------|
| Linguagem gerada | Haskell (`Parser.hs`) | C (`parser.tab.c`, `.h` com `-d`) |
| Analisador lexical | Alex | Flex |
| Ação semântica | expressão Haskell | bloco C com `$$ = ...;` |
| Tipo dos valores | um por não-terminal (inferido) | `%define api.value.type` (um só) ou `%union` |
| Valor dos terminais | `$$` no padrão de `%token` | o *lexer* escreve em `yylval` |
| Função gerada | nome de `%name`, recebe `[Token]` | `yyparse()`, chama `yylex()` |
| Símbolo inicial | primeiro não-terminal | primeira regra |
| Erros | função de `%error` | `yyerror` |
| Relatório do autómato | `happy -i` → `Parser.info` | `bison --report=all` → `parser.output` |

**Valor de um terminal.** O *lexer* põe-no na global `yylval` antes de
devolver o *token*:
`[0-9]+ { yylval = atoi(yytext); return TOK_NUM; }`.

**Terminais de um carácter** †, como `'+'` e `'('`, usam-se na gramática
sem os declarar: o código do *token* é o código ASCII, e o Flex faz
`return yytext[0];`. Os *tokens* com nome (`%token TOK_NUM`) recebem
números a partir de 258; o fim da entrada é o *token* 0.

## Conflitos, associatividade e precedência

Os geradores constroem a tabela LALR(1) e **reportam os conflitos** (Aula
5). Com a gramática ambígua da Aula 4:

```
Exp : num               { ... }
    | Exp '+' Exp       { ... }
    | Exp '*' Exp       { ... }

$ happy Parser.y
shift/reduce conflicts:  4
```

::: {.exemplo title="--- De onde vêm os 4 conflitos (relatório real do Happy) †"}
`happy -i` escreve o relatório; os conflitos estão em dois estados (o
Happy escreve `.` em vez de $\bullet$):

```
State 6
    Exp -> Exp . '+' Exp        (rule 2)
    Exp -> Exp . '*' Exp        (rule 3)
    Exp -> Exp '*' Exp .        (rule 3)

    '+'     shift, and enter state 4
            (reduce using rule 3)
    '*'     shift, and enter state 5
            (reduce using rule 3)
    %eof    reduce using rule 3
```

No estado 6 a pilha acaba em `Exp * Exp`. O item completo diz "reduz"; os
outros dizem que o último `Exp` pode começar um `Exp + Exp` ou `Exp * Exp`
maior, e então faz-se *shift* do operador. Com `+` à frente há conflito,
com `*` também: 2. O estado 7 é igual com `Exp -> Exp '+' Exp .`: mais 2.
**Total: 2 estados × 2 operadores = 4.** A linha entre parêntesis é a
ação que **perdeu**: o gerador **escolheu *shift***.
:::

O *shift* por omissão **pode estar errado**. Sem declarações, `2*3+4` dá
**14** †: com `Exp * Exp` na pilha e `+` à frente, faz *shift* em vez de
fechar `2*3`; no fim reduz `3+4 = 7` e depois `2*7 = 14`. O *shift*
sistemático põe **todos os operadores a associar à direita, com a mesma
precedência**. Resolve-se reescrevendo a gramática (Aula 4) ou declarando
associatividade e precedência (igual no Happy e no Bison).

::: {.definicao title="--- Declarações de associatividade e precedência"}
Antes do `%%`:

```
%nonassoc '<' '>' '=='           -- precedência mais baixa
%left '+' '-'
%left '*' '/'                    -- precedência mais elevada
```

- `%left` (associa à esquerda), `%right` (à direita), `%nonassoc` (não
  associa: `1<2<3` é erro).
- **A ordem das linhas dá a precedência**: cada linha tem **mais** do que
  as anteriores; *tokens* na mesma linha têm a mesma.
:::

**Procedimento** † (o que o gerador faz num conflito entre **reduzir pela
regra $R$** e **fazer *shift* do *token* $a$**):

1. **Precedência de $R$?** É a do seu **último terminal** (em
   `Exp : Exp '+' Exp`, a do `'+'`).
2. **Compara com a de $a$:** $a$ com **mais** → *shift*; com **menos** →
   *reduce*.
3. **Iguais?** Decide a associatividade: `%left` → *reduce*, `%right` →
   *shift*, `%nonassoc` → **erro sintático**.
4. **Algum dos dois sem precedência?** Fica o *shift*, e o conflito
   continua a ser reportado.

**Erro típico:** achar que a primeira linha é a mais forte. É ao
contrário: **a última linha ganha**.

::: {.exemplo title="--- Associatividade: 1+2+3 (um só operador)"}
Depois de `1+2`, pilha `Exp + Exp`, próximo `+`:

```
Exp -> Exp . '+' Exp        (rule 2)
Exp -> Exp '+' Exp .        (rule 2)

'+'     shift, and enter state 6
        (reduce using rule 2)
```

(1) A regra 2 tem a precedência do `'+'`; (2) o *token* é o `'+'`: igual;
(3) decide a associatividade:

- `%left '+'` → ***reduce***: $(1+2)+3$.
- `%right '+'` → ***shift***: $1+(2+3)$.
- `%nonassoc '+'` → `1+2+3` é **erro sintático** (é o que se quer para
  `<`).
:::

::: {.exemplo title="--- Precedência: 1+2*3 (dois operadores)"}
Depois de `1+2`, próximo `*`:

```
Exp -> Exp . '+' Exp        (rule 2)
Exp -> Exp '+' Exp .        (rule 2)
Exp -> Exp . '*' Exp        (rule 3)

'*'     shift, and enter state 7
        (reduce using rule 2)
```

(1) A regra 2 tem a precedência do `'+'`; (2) o *token* é `'*'`. Com
`%left '+'` **antes** de `%left '*'`, o `*` tem mais → ***shift***:
$1+(2\times3)$.

No caso inverso, `2*3+4`: a pilha é `Exp * Exp` (regra 3, precedência do
`*`) e o *token* `+` tem menos → ***reduce***: $(2\times3)+4 = 10$. Com
estas duas declarações o relatório deixa de ter conflitos.
:::

**Dangling else.** Nem sempre é preciso eliminar o conflito. O relatório
mostra

```
Stm -> if Exp then Stm .                (rule 1)
Stm -> if Exp then Stm . else Stm       (rule 2)

else    shift, and enter state 15
        (reduce using rule 1)
```

e o *shift* por omissão liga o `else` ao `if` mais próximo, que é o
correto (Aula 5): o gerador avisa, mas o analisador fica certo.

**Em resumo**, para cada conflito do relatório: (1) que árvore dá cada
ação, e qual queres? (2) reescreve a gramática, declara
`%left`/`%right`/`%nonassoc` (operadores binários) ou deixa o *shift* (só
se é o que queres); (3) volta a gerar e confirma que o conflito
desapareceu.

::: {.pratica title="--- Precedências no papel (exercício inventado)"}
**Ex. B** Gramática ambígua `Exp : num | Exp '+' Exp | Exp '-' Exp |
Exp '*' Exp | Exp '<' Exp`, com o procedimento acima. Diz que árvore é
escolhida e que valor dá:

- **(a)** `8-4-2` com `%right '-'`.
- **(b)** `1+2*3` com as declarações por esta ordem: `%nonassoc '<'`,
  `%left '*'`, `%left '+' '-'` (repara na ordem!).
- **(c)** `1<2+3` e `1<2<3`, com as mesmas declarações da (b). Para a
  comparação, conta verdadeiro como 1 e falso como 0.
:::

::: {.pratica title="--- Calculadora com Flex/Bison ou Alex/Happy (Folha lab. 4, Exercício 1)"}
Ficheiros em `Praticas/Semana_3/Parsing/` (`srcC` ou `srcHaskell`, e os
testes em `testsC`/`testsHaskell`). Em C precisas do Bison 3
(`brew install bison`, fica em `/opt/homebrew/opt/bison/bin`): o do macOS
é o 2.3 e não aceita `%define api.value.type`. O Happy e o Alex
instalam-se com `cabal install happy alex`.

**Ex. 1(a)** Completa o *lexer* e o *parser* para a gramática ambígua
$E \to E{+}E \mid E{-}E \mid E{*}E \mid E/E \mid (E) \mid \texttt{num}$,
calculando o valor durante a análise (como em "Calcular o resultado").
Resolve as ambiguidades com `%left` (dois níveis de precedência). Usa
vírgula flutuante (`float`/`Float`): o `num` tem de aceitar `1.5`.
Confirma `1+2*3` = 7, `1+2/3` $\approx$ 1.667, `1-2-3` = −4 e `1/2/3`
$\approx$ 0.167, e corre os testes.

**Ex. 1(b)** Acrescenta $E \to F(E)$ com $F \to$ `sqrt` | `exp` | `log`.
Pistas: as palavras `sqrt`/`exp`/`log` são *tokens* novos no *lexer* (a
ordem das regras importa? há identificadores aqui?). Em C, `sqrtf`,
`expf`, `logf` de `<math.h>` (o `Makefile` já liga com `-lm`). O
`input5.txt` testa isto.
:::

## Sintaxe concreta e abstrata

A árvore de derivação tem coisas que **não interessam** ao resto do
compilador: **parêntesis** de agrupamento, **palavras reservadas** que só
delimitam partes (`then`, `else`, `begin`/`end`) e **não-terminais que só
servem para desambiguar** (o $T$ e o $F$ das expressões).

::: {.definicao title="--- Sintaxe concreta e sintaxe abstrata"}
- **Árvore sintática concreta** (de derivação): um nó por cada símbolo de
  cada produção usada.
- **Árvore sintática abstrata** (AST): só a **estrutura essencial**, com
  **um nó por operação** (ou construção da linguagem) e os operandos como
  filhos.

As ações semânticas constroem logo a AST; a árvore concreta nunca chega a
existir em memória.
:::

**Procedimento para passar da concreta à AST** †: (1) apaga os
parêntesis e as palavras reservadas que só separam; (2) apaga as cadeias
de um filho só ($E\to T\to F$); (3) cada operador ou construção passa a
**um nó** com os operandos como filhos, pela mesma ordem.

::: {.exemplo title="--- (1+2)*3 com a gramática desambiguada"}
$E\to E+T \mid T$, $T\to T*F \mid F$, $F\to \texttt{num} \mid (E)$.
Derivação: $E \Rightarrow T \Rightarrow T*F \Rightarrow F*F \Rightarrow
(E)*F \Rightarrow \dots \Rightarrow$ `(1+2)*3`.

![Árvore concreta](figuras/arvore_concreta_1mais2vezes3.pdf){height=6cm}
\hspace{1.5cm}
![AST](figuras/ast_1mais2vezes3.pdf){height=2.6cm}

*Árvore concreta (17 nós) e AST (5 nós).* As cadeias $E\to T\to F$ só
impõem a precedência e os parêntesis só agrupam. A AST tem um nó por
operação (`Mult`, `Add`) e um por constante; o agrupamento `(1+2)` está na
**forma** da árvore (o `Add` é filho do `Mult`).
:::

::: {.exemplo title="--- Comandos: if-then-else"}
$Stm \to \texttt{if } Exp \texttt{ then } Stm \texttt{ else } Stm \mid \dots$
Na árvore concreta cada palavra reservada é um nó; na AST
`if`/`then`/`else` é **um só nó** com três filhos:

![Árvore concreta de if-then-else](figuras/arvore_concreta_ifthenelse.pdf){width=45%}
\hspace{1cm}
![AST de if-then-else](figuras/ast_ifthenelse.pdf){width=22%}

`then` e `else` só servem ao analisador para saber onde acaba cada parte;
depois, a posição do filho já o diz.
:::

**Para que serve:** as fases seguintes ficam mais simples e menos ligadas
à linguagem-fonte, e o **açúcar sintático** desfaz-se logo no analisador
(ex.: $x > y \longrightarrow y < x$ e $x >= y \longrightarrow y <= x$, e o
resto do compilador só implementa 2 comparações em vez de 4).

## Representar sintaxe abstrata

O compilador tem de **construir** ASTs (nas ações) e **processá-las**
(uma função com um caso por construção). O exemplo é a linguagem dos
**programas sequenciais** (Folha lab. 3, Exercício 2): instruções
`ident = exp`, `ident++` e `stm1; stm2`; expressões com identificadores,
números e operadores binários. A regra é a mesma em todas as linguagens:
**um tipo por categoria sintática, uma alternativa por produção da AST**.

### Linguagens funcionais (Haskell, ML, OCaml, F#)

Cada categoria sintática é um **tipo algébrico**; cada alternativa é um
**construtor** com os seus atributos (possivelmente recursivos).
Distinguem-se por **encaixe de padrões**.

```haskell
data Stm = AssignStm String Exp    -- ident = exp
         | IncrStm String          -- ident++
         | CompoundStm Stm Stm     -- stm1; stm2

data Exp = IdExp String            -- x, y, z, etc.
         | NumExp Int              -- 123, etc.
         | OpExp Exp BinOp Exp     -- e1+e2, e1*e2, ...

data BinOp = Plus | Minus | Times | Div
```

::: {.exemplo title="--- A AST de a = 5+3; b = a-2"}
```haskell
example :: Stm
example =
  CompoundStm
    (AssignStm "a"
       (OpExp (NumExp 5) Plus (NumExp 3)))
    (AssignStm "b"
       (OpExp (IdExp "a") Minus (NumExp 2)))
```

![AST de a = 5+3; b = a-2](figuras/ast_exemplo_stm.pdf){height=3.8cm}
:::

Processa-se com uma função com um caso por construtor, em equações ou
com `case`:

```haskell
process :: Stm -> ...                 process stm = case stm of
process (IncrStm id)         = ...       IncrStm id         -> ...
process (AssignStm id exp)   = ...       AssignStm id exp   -> ...
process (CompoundStm s1 s2)  = ...       CompoundStm s1 s2  -> ...
```

### Linguagem C

::: {.definicao title="--- AST em C"}
- Uma **`struct`** por categoria sintática, com uma **etiqueta** (*tag*, um
  `enum` com a alternativa) e uma **`union`** das alternativas; uma
  alternativa com mais de um atributo é ela própria uma `struct`.
- **Funções construtoras** que reservam memória e preenchem todos os
  campos.
- **Estilo funcional**: estruturas **imutáveis** e memória **libertada só
  no fim** (de uma fase ou do programa).
- Processa-se com um **`switch` sobre a *tag***.
:::

```c
struct _stm {
  enum {COMPOUND, ASSIGN, INCR} tag;
  union {
    struct { struct _stm *fst, *snd; } compound;          // COMPOUND
    struct { char *ident; struct _exp *expr; } assign;    // ASSIGN
    char *ident;                                          // INCR
  };
};
typedef struct _stm *Stm;
```

```c
typedef enum {PLUS, MINUS, TIMES, DIV} binop;
struct _exp {
  enum {ID, NUM, OP} tag;
  union {
    int val;                                              // NUM
    char *id;                                             // ID
    struct { binop op; struct _exp *left, *right; } binop;// OP
  };
};
typedef struct _exp *Exp;
```

```c
Exp mk_num(int v) {
  Exp e = (Exp) malloc(sizeof(struct _exp));
  e->tag = NUM;
  e->val = v;
  return e;
}

Exp mk_ident(char *txt) {
  Exp e = (Exp) malloc(sizeof(struct _exp));
  char *str = malloc(strlen(txt)+1);
  strcpy(str, txt);     // "clonar" a cadeia
  e->tag = ID;
  e->id = str;
  return e;
}

Exp mk_op(binop op, Exp e1, Exp e2) {
  Exp e = (Exp) malloc(sizeof(struct _exp));
  e->tag = OP;
  e->binop.op = op;
  e->binop.left = e1;
  e->binop.right = e2;
  return e;
}
```

(E o mesmo para `mk_assign`, `mk_incr`, `mk_compound`.)

**Erro típico: guardar o `yytext` sem o copiar** †. O Flex reescreve o
`yytext` a cada *token*, e o *reduce* pode acontecer **depois** de o Flex
já ter lido mais *tokens* (o *look-ahead*, ou toda a expressão em
`ID '=' expr`). Nessa altura o ponteiro guardado já aponta para outro
texto (do tipo `"x = 10;"`). Por isso copia-se **logo no Flex**:
`yylval.str = strdup(yytext);` †.

```c
Stm example =
    mk_compound
    (mk_assign("a", mk_op(PLUS, mk_num(5), mk_num(3))),
     mk_assign("b", mk_op(TIMES, mk_ident("a"), mk_num(2))));
```

Nas ações do Bison os valores **não têm todos o mesmo tipo** (`TOK_NUM` é
`int`, `exp`/`term` são `Exp`), por isso usa-se `%union` em vez de
`%define api.value.type` †, e no Flex escreve-se no campo certo
(`yylval.num = atoi(yytext);`):

```
%union { int num; Exp exp; }
%token <num> TOK_NUM
%type  <exp> exp term
%%
exp : term             { $$ = $1; }
    | exp '+' term     { $$ = mk_op(PLUS, $1, $3); }
    ;
term : TOK_NUM         { $$ = mk_num($1); }
     | '(' exp ')'     { $$ = $2; }
     ;
```

Para processar, um `switch` sobre a *tag*; cada caso só deve usar os
campos da sua alternativa, porque o C não o impede:

```c
void process(Stm stm) {
  switch(stm->tag) {
  case COMPOUND: /* stm->compound.fst e stm->compound.snd */ break;
  case ASSIGN:   /* stm->assign.ident e stm->assign.expr  */ break;
  case INCR:     /* stm->ident                             */ break;
  }
}
```

**O lab de ASTs** (`Praticas/Semana_4/Abstract_Syntax_Trees`) usa
exatamente este esquema: o `Expr` tem a *tag* `kind` (`E_INTEGER` ou
`E_OPERATION`) e a `union attr` (`value` ou `op`, com o `operator` e os
ramos `left`/`right`). O Bison guarda a árvore na global `root` e o `main`
chama `eval(root)`, um `switch` recursivo sobre a *tag*. O esqueleto, tal
como vem, não liga (`Undefined symbols: _root`): o `parser.bison` declara
`extern Expr* root;` mas nenhum ficheiro a define. Basta acrescentar
`Expr* root = NULL;` depois do segundo `%%` do `parser.bison` †.

::: {.exemplo title="--- Lab. ASTs: o esqueleto com 4 + 3 + 2 + 1 (example2.txt)"}
**Flex**: a linha `# A sum of 4 numbers` é comentário (`#.*\n`) e os
espaços são ignorados. Tokens: `INT(4) PLUS INT(3) PLUS INT(2) PLUS INT(1)`.

**Bison**, com `%left PLUS`:

1. shift `INT(4)` e reduz `expr → INT`: `ast_integer(4)` = nó $a$.
2. shift `PLUS` e `INT(3)` e reduz `expr → INT`: nó $b$ = `ast_integer(3)`.
3. Pilha `expr PLUS expr`, *look-ahead* `PLUS`: conflito *shift/reduce*
   entre regra e *token* com a mesma precedência, e `%left` manda
   **reduzir**: `ast_operation(PLUS, a, b)` = nó $c$ ($4+3$).
4. shift `PLUS` e `INT(2)` e reduz: nó $d$ = `ast_integer(2)`.
   *Look-ahead* `PLUS`, reduz outra vez: nó $e$ =
   `ast_operation(PLUS, c, d)`.
5. shift `PLUS` e `INT(1)` e reduz: nó $f$ = `ast_integer(1)`.
   *Look-ahead* fim, reduz: nó $g$ = `ast_operation(PLUS, e, f)`.
6. `program → expr`: `root = g`.

Árvore (associativa à esquerda): `((4 + 3) + 2) + 1`.

**`eval(g)`**: `kind == E_OPERATION`, por isso calcula os dois ramos:

- `eval(e)` é `eval(c) + eval(d)`, com `eval(c)` = `eval(a) + eval(b)`
  = $4 + 3 = 7$ e `eval(d)` = 2, portanto `eval(e)` = $7 + 2 = 9$;
- `eval(f)` = 1;
- `operator == PLUS`, portanto o resultado é $9 + 1 = 10$.

Sai `Result = 10`.
:::

### Java e outras linguagens

Em **Java** (OO): uma **classe abstrata** por categoria
(`abstract class Stm`), uma **subclasse** por alternativa com um
construtor que inicializa os atributos (`class AssignStm extends Stm {
String id; Exp exp; ... }`), objetos imutáveis; processa-se com uma cadeia
de **`instanceof` + *downcast*** (ou com o padrão *visitor*). Scala,
Kotlin, Swift e Rust têm tipos algébricos e encaixe de padrões. **Para
ASTs prefere-se a abordagem funcional**: o compilador avisa se faltar um
caso; em C é preciso disciplina com a `union`, e em Java ficam os *casts*.

::: {.pratica title="--- Construir e processar ASTs (lab. ASTs, inventados e Exame 2023)"}
Lab em `Praticas/Semana_4/Abstract_Syntax_Trees` (C, Flex e Bison 3:
`PATH=/opt/homebrew/opt/bison/bin:$PATH make`). Antes de mais, define o
`root` em falta (ver acima).

**Lab. ASTs, Ex. 2** Acrescenta `-`, `*`, `/` e `%` (*tokens* no Flex,
`%left` em dois níveis, regras de `expr`, casos no `eval`). Escreve
`printExpr(Expr*)` num `printAbsTree.c` novo e chama-a no `main`. O
`example3.txt` tem de dar 999. Depois experimenta `4-1` sem espaços. O
erro vem da regra `\-?[0-9]+` (*longest match*, Aula 3).

**Lab. ASTs, Ex. 3** Expressões booleanas: um inteiro (0/1) ou
`expr <relop> expr`, com `==`, `!=`, `<`, `>`, `<=` e `>=`. Define o tipo
`BoolExpr` e os seus construtores, os *tokens* e as regras, e
`printBool(BoolExpr*)`. Atenção ao Flex: o `<=` tem de ganhar ao `<`.

**Lab. ASTs, Ex. 4** Comandos: atribuição, `if-then`, `if-then-else`,
`while`, sequência `c1 ; c2` e blocos `{ }`. Define o tipo `Cmd`, os
construtores e as regras (a raiz passa a ser um comando), e
`printCmd(Cmd*)`. Pistas: a atribuição precisa de **variáveis** nas
expressões, que o enunciado não pede (o `ID` e o `E_VAR` †). Copia o
`yytext` no Flex. O `else` pendente e o `;` resolvem-se com precedências,
como em "Conflitos, associatividade e precedência".

**Ex. C** Escreve a AST do programa `x = 1; y = x * (2 + 3); x++`,
agrupando as instruções à direita (`x = 1; (y = ...; x++)`):

- **(a)** como valor Haskell, com os tipos `Stm`/`Exp`/`BinOp` acima;
- **(b)** em C, com os construtores `mk_...` (escreve também `mk_assign`,
  `mk_incr` e `mk_compound`, que os slides não mostram).

**Ex. D** Escreve um **interpretador** em Haskell para a linguagem dos
programas sequenciais: `exec :: Env -> Stm -> Env`, com
`type Env = [(String, Int)]` (o valor atual de cada variável). Usa encaixe
de padrões, como no `process` acima, e uma função auxiliar
`evalExp :: Env -> Exp -> Int`. Testa com o programa do Ex. C: no fim
deve dar `x = 2` e `y = 5`.

**E23.2** (Exame 2023, pergunta 2; usa também a Aula 4) Expressões
booleanas com os terminais `id`, `&&`, `||`, `!`, `(` e `)`:
$E\to\texttt{id}\mid E\,\texttt{\&\&}\,E\mid E\,\texttt{||}\,E\mid
\texttt{!}E\mid(E)$.

- **(a)** Define tipos para as AST desta linguagem, em Haskell ou em C
  (em C, também as funções construtoras).
- **(b)** Reescreve a gramática numa equivalente e não ambígua, com as
  precedências `!` > `&&` > `||`: `!x||y&&z` tem de ficar
  `(!x)||(y&&z)`. Escolhe a associatividade.
:::

# Aula 7 --- Análise sintática *top-down* (LL)

A análise ***top-down*** constrói a árvore a partir da **raiz** (o
símbolo inicial) até às folhas, ao contrário da LR. Escreve-se à mão como
**descida recursiva**, ou com uma **tabela** e uma pilha (*parsing*
preditivo). Nos dois casos a gramática tem de deixar **escolher a
produção só pelo próximo *token***: são as gramáticas **LL(1)**.

## Descida recursiva

::: {.definicao title="--- Parsing por descida recursiva"}
O analisador escreve-se diretamente numa linguagem de programação:

- cada **não-terminal** é uma **função**;
- cada **produção** é um **caso** dessa função, escolhido pelo **próximo
  terminal** (o *look-ahead*);
- dentro de um caso, os símbolos do lado direito tratam-se por ordem: um
  terminal **consome-se** (tem de ser o próximo, senão é erro), um
  não-terminal **chama** a sua função.
:::

**Procedimento para escrever o analisador:**

1. **Cada produção de $X$ começa por um terminal diferente?** Se não, a
   gramática tem de ser transformada primeiro (secção seguinte).
2. **Uma função `parseX` por não-terminal**, com um caso por produção,
   escolhido pelo primeiro *token*.
3. **Em cada caso**, percorre o lado direito: terminal → `consume`;
   não-terminal → chama `parseY`.
4. **Marcador do final:** no fim, verifica que não sobram *tokens*.

**Erros típicos:** voltar a consumir o primeiro terminal, que o `case` já
viu; esquecer o marcador do final (aceitar `print 1=1 end`).

O exemplo dos slides reconhece "programas" como este:

```
begin
  if 1=1 then begin print 0=11 ; print 123=4 end
  else print 11=42
end
```

$$S\to\texttt{if}\ E\ \texttt{then}\ S\ \texttt{else}\ S \mid
\texttt{begin}\ S\ L \mid \texttt{print}\ E \qquad
L\to\texttt{end}\mid\texttt{;}\ S\ L \qquad
E\to\texttt{num} = \texttt{num}$$

Passo 1: as produções de $S$ começam por `if`, `begin`, `print`, e as de
$L$ por `end`, `;`: todas diferentes. Pode escrever-se já.

### Em Haskell

Cada `parseX :: [Token] -> [Token]` recebe a lista de *tokens* e devolve
os que **não consumiu** (ou aborta com `error`). Só **reconhece** a frase,
não constrói a árvore. O `deriving (Eq, Show)` † é o que permite o `==` e o
`show` do `consume`.

```haskell
data Token = IF | THEN | ELSE | BEGIN | END | PRINT | SEMI | NUM | EQUAL
  deriving (Eq, Show)

consume :: Token -> [Token] -> [Token]       -- consome um token ou aborta
consume tok (first:rest) | tok == first = rest
consume tok _ = error ("expected " ++ show tok)

parseS, parseL, parseE :: [Token] -> [Token]
parseS (first:toks) = case first of
  IF    -> let toks1 = parseE toks           -- S -> if E then S else S
               toks2 = consume THEN toks1
               toks3 = parseS toks2
               toks4 = consume ELSE toks3
           in parseS toks4
  BEGIN -> let toks1 = parseS toks           -- S -> begin S L
           in parseL toks1
  PRINT -> parseE toks                       -- S -> print E
  _     -> error "syntax error"

parseL (first:toks) = case first of
  END  -> toks                               -- L -> end
  SEMI -> let toks1 = parseS toks            -- L -> ; S L
          in parseL toks1
  _    -> error "syntax error"

parseE toks = let toks1 = consume NUM toks   -- E -> num = num
                  toks2 = consume EQUAL toks1
              in consume NUM toks2

accepted :: [Token] -> Bool                  -- marcador do final
accepted toks = null (parseS toks)
```

A lista que sai de uma função entra na seguinte (`toks1`, `toks2`, ...).
O padrão `(first:toks)` já tirou o primeiro terminal, por isso não se volta
a consumir. Sem o `accepted`, `print 1=1 end` passava (o `parseS`
devolve `[END]`). A alternativa é um *token* \$ (fim do ficheiro) e uma
produção $S'\to S\,\$$.

::: {.exemplo title="--- Traçar accepted em begin print 1=1 ; print 2=3 end"}
*Tokens*: `[BEGIN, PRINT, NUM, EQUAL, NUM, SEMI, PRINT, NUM, EQUAL, NUM, END]`.

1. `parseS` vê `BEGIN`: produção $S\to\texttt{begin}\,S\,L$. Chama
   `parseS` com o resto, `[PRINT, NUM, EQUAL, NUM, SEMI, PRINT, NUM, EQUAL, NUM, END]`.
2. Esse `parseS` vê `PRINT`: $S\to\texttt{print}\,E$, chama `parseE` com
   `[NUM, EQUAL, NUM, SEMI, ...]`.
3. `parseE`: `consume NUM` deixa `[EQUAL, NUM, SEMI, ...]`; `consume EQUAL`
   deixa `[NUM, SEMI, ...]`; `consume NUM` deixa
   `[SEMI, PRINT, NUM, EQUAL, NUM, END]`. É o `toks1` do passo 1.
4. `parseL [SEMI, PRINT, NUM, EQUAL, NUM, END]` vê `SEMI`:
   $L\to\texttt{;}\,S\,L$, chama `parseS [PRINT, NUM, EQUAL, NUM, END]`.
5. Vê `PRINT`: `parseE [NUM, EQUAL, NUM, END]` consome os três e devolve
   `[END]`.
6. `parseL [END]` vê `END`: $L\to\texttt{end}$, devolve `[]`.
7. Todas as chamadas devolvem `[]`, e `accepted` dá `null [] = True`.

A pilha de chamadas (`parseS` → `parseS` → `parseE`, depois `parseL` →
`parseS`/`parseL`) segue a árvore sintática da raiz para as folhas.
:::

### Em C

As funções **consomem os *tokens* da entrada** (`Token getToken(void)`, o
*lexer*) em vez de transformarem listas; o *token* de *look-ahead* fica
numa global. Aqui o `case` não consome nada, por isso cada caso começa
por `advance()`:

```c
Token next;                                  // próximo token (global)
void advance(void) { next = getToken(); }    // avançar um token
void consume(Token t) {                      // consumir um token específico †
  if (next == t) advance(); else error("syntax error");
}

void parse_S(void) {
  switch (next) {
  case IF:    advance(); parse_E(); consume(THEN); parse_S();
              consume(ELSE); parse_S(); break;
  case BEGIN: advance(); parse_S(); parse_L(); break;
  case PRINT: advance(); parse_E(); break;
  default:    error("syntax error");
  }
}
void parse_E(void) { consume(NUM); consume(EQUAL); consume(NUM); }
void parse_L(void) {
  switch (next) {
  case END:  advance(); break;
  case SEMI: advance(); parse_S(); parse_L(); break;
  default:   error("syntax error");
  }
}
void accepted(void) { parse_S(); consume(EOF); }   // marcador do final
```

Antes da primeira chamada faz-se um `advance()` † para carregar o primeiro
*token* em `next`.

::: {.pratica title="--- Descida recursiva (exercícios inventados)"}
**Ex. E** Com o analisador Haskell acima:

- **(a)** traça `accepted` em
  `if 1=1 then print 2=3 else begin print 4=4 end`, mostrando a lista que
  cada chamada recebe e devolve;
- **(b)** diz onde e porquê falha `begin print 1=1 print 2=2 end`;
- **(c)** diz o que dá `parseS` e `accepted` em `print 1=1 end`.

**Ex. F** Completa a versão em C num programa que corre: um `getToken`
que lê de um *array* de *tokens* terminado em `EOF`, o `error` e o
`main`. Testa com `begin print 1=1 ; print 2=3 end` e com
`print 1=1 end`. Pista: no `enum`, `EOF` já é uma macro do `stdio.h`;
dá-lhe outro nome.
:::

## Gramáticas LL(1) e *parsing* preditivo

A gramática das expressões

$$E\to E+T\mid E-T\mid T \qquad T\to T*F\mid T/F\mid F \qquad
F\to\texttt{num}\mid(E)$$

falha o passo 1 da descida recursiva de duas maneiras:

- as três produções de $E$ (e as de $T$) começam todas por `num` ou `(`:
  o próximo símbolo não diz qual usar;
- a **recursão à esquerda** entra em ciclo: `parseE` chamaria logo
  `parseE`, sem consumir nada.

### Transformar a gramática

::: {.definicao title="--- Eliminar recursão à esquerda"}
$A\to A\alpha_1\mid\dots\mid A\alpha_m\mid\beta_1\mid\dots\mid\beta_n$
(nenhum $\beta_i$ começa por $A$) passa a

$$A\to\beta_1A'\mid\dots\mid\beta_nA' \qquad
A'\to\alpha_1A'\mid\dots\mid\alpha_mA'\mid\varepsilon$$

(regra geral †). A linguagem é a mesma: primeiro um $\beta$, depois zero
ou mais $\alpha$. A recursão passa a ser **à direita**, e $A'$ decide pelo
próximo símbolo: com o início de um $\alpha$ continua, senão usa
$\varepsilon$.
:::

**Procedimento:** (1) separa as produções de $A$ em **recursivas**
($A\to A\alpha$: fica o $\alpha$) e **não recursivas** ($A\to\beta$);
(2) cada $\beta$ passa a $\beta A'$; (3) cada $\alpha$ passa a $\alpha A'$;
(4) junta $A'\to\varepsilon$.

**Erro típico:** esquecer $A'\to\varepsilon$ (a repetição nunca pára) ou
pôr o $A'$ à esquerda ($A'\to A'\alpha$, que volta a ser recursão à
esquerda).

::: exemplo
$E\to E+T\mid E-T\mid T$: recursivas com $\alpha = +T$ e $\alpha = -T$;
não recursiva com $\beta = T$. Dá $E\to T\,E'$ e
$E'\to +\,T\,E' \mid -\,T\,E' \mid \varepsilon$. O mesmo para $T$:

$$\begin{aligned}
E &\to T\,E' & T &\to F\,T' & F &\to\texttt{num}\\
E' &\to +\,T\,E' \mid -\,T\,E' \mid \varepsilon \quad &
T' &\to *\,F\,T' \mid /\,F\,T' \mid \varepsilon \quad & F &\to (E)
\end{aligned}$$

![](figuras/arvore_ll_1mais2vezes3.pdf){height=4.6cm}

*Árvore de `1 + 2 * 3` na gramática transformada.* A precedência mantém-se
(o `*` fica mais fundo, dentro do $T$ do `2`), mas a árvore deixa de
mostrar a associatividade à esquerda: em `1 - 2 - 3` os $E'$ encadeiam-se
para a direita. Ao construir a AST, passa-se o valor já acumulado à
esquerda para dentro de $E'$, para recuperar $(1-2)-3$ (†).
:::

**Fatorização à esquerda †.** Duas produções com o mesmo prefixo,
$A\to\alpha\beta_1\mid\alpha\beta_2$, também impedem a escolha. Adia-se a
decisão para depois do prefixo: $A\to\alpha A'$, $A'\to\beta_1\mid\beta_2$.

### A classe LL(1)

::: {.definicao title="--- Gramática LL(1)"}
**LL(1)** = *Left-to-right parse, Leftmost derivation, 1-symbol
look-ahead*: as gramáticas que se analisam por descida recursiva (ou com a
tabela abaixo). Com NULLABLE, FIRST e FOLLOW (Aula 5), com o próximo
terminal $x$, usa-se $X\to\gamma$ se:

- $x\in$ FIRST($\gamma$); ou
- $\gamma$ é anulável e $x\in$ FOLLOW($X$) (o $X$ desaparece e o $x$ é o
  que vem a seguir).

É LL(1) se, para cada $X$, **nenhum terminal serve duas produções**.
:::

Uma gramática com recursão à esquerda **nunca** é LL(1) †: FIRST($A\alpha$)
contém FIRST($\beta$), e com esse terminal servem as duas produções. A
das expressões original não é (FIRST($E+T$) = FIRST($T$) =
$\{\texttt{num}, (\}$); a transformada é (Ex. H).

::: {.definicao title="--- Tabela de parsing preditivo (LL(1))"}
Linhas = não-terminais; colunas = terminais (com o \$). Cada produção
$X\to\gamma$ vai para:

- a linha $X$, nas colunas $t\in$ FIRST($\gamma$);
- se NULLABLE($\gamma$), também nas colunas $t\in$ FOLLOW($X$).

A gramática é **LL(1) se e só se cada entrada tiver no máximo uma
produção**. Uma entrada vazia é erro sintático.
:::

**Procedimento para decidir se é LL(1)** (e construir a tabela):

1. **Há recursão à esquerda?** Então não é; elimina-a.
2. **Há produções do mesmo $X$ com o mesmo prefixo?** Fatoriza.
3. **Calcula NULLABLE, FIRST e FOLLOW** (com $S'\to S\,\$$).
4. **Para cada produção**, as colunas do FIRST do lado direito, e as do
   FOLLOW do lado esquerdo se o lado direito for anulável.
5. **Alguma entrada com duas produções?** Não é LL(1).

**Erro típico:** pôr uma produção $X\to\varepsilon$ em nenhuma coluna (o
FIRST de $\varepsilon$ é vazio): ela vai para as colunas de
**FOLLOW($X$)**.

::: {.exemplo title="--- NULLABLE, FIRST e FOLLOW de S para AB (exercício dos slides)"}
$S'\to S\,\$$, $S\to AB$, $A\to aAb\mid\varepsilon$,
$B\to bB\mid\varepsilon$ (cada iteração usa a coluna anterior). Passos 1
e 2: não há recursão à esquerda nem prefixos comuns.

**NULLABLE**: $N(S)=N(A)\wedge N(B)$; $N(A) = (N(a)\wedge N(A)\wedge
N(b))\vee N(\varepsilon) =$ True; $N(B) = (N(b)\wedge N(B))\vee$ True $=$
True; $N(S') = N(S)\wedge N(\$) =$ False. Iteração 1: $A$ e $B$ True, $S$
ainda False ($A$, $B$ eram False na 0). Iteração 2: $S$ = True $\wedge$
True = True. Iteração 3: igual. **NULLABLE($S$) = NULLABLE($A$) =
NULLABLE($B$) = True.**

**FIRST**: FIRST($S$) = FIRST($A$) $\cup$ FIRST($B$) ($A$ anulável);
FIRST($A$) = $\{a\}\cup\emptyset$; FIRST($B$) = $\{b\}\cup\emptyset$.
Iteração 1: FIRST($A$) = $\{a\}$, FIRST($B$) = $\{b\}$; iteração 2:
FIRST($S$) = $\{a,b\}$; iteração 3: igual. **FIRST($S$) = $\{a,b\}$,
FIRST($A$) = $\{a\}$, FIRST($B$) = $\{b\}$.**

**FOLLOW**, ocorrência a ocorrência:

| Produção | Ocorrência | Contribuição |
|:--|:--|:--|
| $S'\to S\,\$$ | $S$, $\beta=\$$ | FOLLOW($S$) $\supseteq$ FIRST(\$) = $\{\$\}$ |
| $S\to AB$ | $A$, $\beta=B$ | FOLLOW($A$) $\supseteq$ FIRST($B$) = $\{b\}$; $B$ anulável: FOLLOW($A$) $\supseteq$ FOLLOW($S$) |
| $S\to AB$ | $B$, $\beta=\varepsilon$ | FOLLOW($B$) $\supseteq$ FOLLOW($S$) |
| $A\to aAb$ | $A$, $\beta=b$ | FOLLOW($A$) $\supseteq\{b\}$ |
| $B\to bB$ | $B$, $\beta=\varepsilon$ | FOLLOW($B$) $\supseteq$ FOLLOW($B$) (nada) |

| | 0 | 1 | 2 | 3 |
|:--|:-:|:-:|:-:|:-:|
| FOLLOW($S$) | $\emptyset$ | $\{\$\}$ | $\{\$\}$ | $\{\$\}$ |
| FOLLOW($A$) | $\emptyset$ | $\{b\}$ | $\{b,\$\}$ | $\{b,\$\}$ |
| FOLLOW($B$) | $\emptyset$ | $\emptyset$ | $\{\$\}$ | $\{\$\}$ |

Na 1, FOLLOW($A$) e FOLLOW($B$) recebem o FOLLOW($S$) da coluna 0
($\emptyset$); só na 2 recebem o \$.
:::

::: {.exemplo title="--- Tabela de S para AB"}
Passo 4, produção a produção:

- $S'\to S\,\$$: $S$ anulável, FIRST($S\,\$$) = $\{a,b\}\cup\{\$\}$:
  colunas $a$, $b$, \$.
- $S\to AB$: FIRST($AB$) = $\{a\}\cup\{b\}$ ($A$ anulável), e $AB$ é
  anulável, por isso também FOLLOW($S$) = $\{\$\}$: colunas $a$, $b$, \$.
- $A\to aAb$: coluna $a$. $A\to\varepsilon$: FIRST vazio, anulável:
  colunas de FOLLOW($A$) = $\{b,\$\}$.
- $B\to bB$: coluna $b$. $B\to\varepsilon$: FOLLOW($B$) = $\{\$\}$.

| | $a$ | $b$ | \$ |
|:--|:--|:--|:--|
| $S'$ | $S'\to S\,\$$ | $S'\to S\,\$$ | $S'\to S\,\$$ |
| $S$ | $S\to AB$ | $S\to AB$ | $S\to AB$ |
| $A$ | $A\to aAb$ | $A\to\varepsilon$ | $A\to\varepsilon$ |
| $B$ | | $B\to bB$ | $B\to\varepsilon$ |

Passo 5: no máximo uma produção por entrada: **a gramática é LL(1)**.
:::

### *Parsing* preditivo com pilha explícita

A descida recursiva usa a pilha de chamadas da linguagem. Com a tabela
faz-se o mesmo **sem recursão**, com uma pilha dos símbolos que **ainda
faltam reconhecer**:

```
stack := empty; push(S', stack);
while (stack not empty) do
  if top(stack) is a terminal then          /* consumir input */
    consume(top(stack)); pop(stack);
  else if table[top(stack), next] is empty then
    report_error();
  else                                       /* usar uma produção */
    symbols := right_hand_side(table[top(stack), next]);
    pop(stack);
    pushList(symbols, stack);                /* 1.º símbolo fica no topo */
```

**Procedimento** (cada passo): **o topo é um terminal?** Tem de ser igual
ao próximo da entrada: consome-se e tira-se. **É um não-terminal $X$?**
Lê (linha $X$, coluna do próximo); tira $X$ e põe o lado direito, com o
**primeiro símbolo no topo**. As produções usadas, por ordem, formam a
**derivação mais à esquerda** da entrada (o segundo L de LL, †).

**Erro típico:** empilhar o lado direito ao contrário (com o último
símbolo no topo).

::: {.exemplo title="--- Parsing de aabbb com a tabela de S para AB"}
Pilha com o topo à esquerda.

| Pilha | Entrada | Ação |
|:--|--:|:--|
| $S'$ | `aabbb$` | $S'\to S\,\$$ |
| $S\,\$$ | `aabbb$` | $S\to AB$ |
| $A\,B\,\$$ | `aabbb$` | $A\to aAb$ (linha $A$, coluna $a$) |
| $a\,A\,b\,B\,\$$ | `aabbb$` | consumir $a$ |
| $A\,b\,B\,\$$ | `abbb$` | $A\to aAb$ |
| $a\,A\,b\,b\,B\,\$$ | `abbb$` | consumir $a$ |
| $A\,b\,b\,B\,\$$ | `bbb$` | $A\to\varepsilon$ (coluna $b$) |
| $b\,b\,B\,\$$ | `bbb$` | consumir $b$ |
| $b\,B\,\$$ | `bb$` | consumir $b$ |
| $B\,\$$ | `b$` | $B\to bB$ |
| $b\,B\,\$$ | `b$` | consumir $b$ |
| $B\,\$$ | `$` | $B\to\varepsilon$ (coluna \$) |
| \$ | `$` | consumir \$ |
| $\varepsilon$ | $\varepsilon$ | aceitação |
:::

::: {.pratica title="--- Gramáticas LL(1) e descida recursiva (slides, inventados e exames)"}
**Ex. G** (Exercício dos slides) Implementa em Haskell o analisador por
descida recursiva da gramática das expressões **transformada** (uma
função por não-terminal, `accepted` no fim). Testa com `1+2*3`,
`1*(2-3)/4`, `1+)` e `1+`. Pista: em $E'$ e $T'$, o caso "outro símbolo"
é a produção $\varepsilon$ (devolve a lista intacta).

**Ex. H** Para a gramática transformada, com $S'\to E\,\$$:

- **(a)** escreve as equações e calcula NULLABLE, FIRST e FOLLOW pelo
  método iterativo;
- **(b)** constrói a tabela de *parsing* preditivo e diz se é LL(1).

**Ex. I** Com a tabela do Ex. H, faz o *parsing* de `num + num * num`
com a pilha explícita.

**Ex. J** $S\to aSb\mid ab$:

- **(a)** mostra que não é LL(1);
- **(b)** fatoriza-a à esquerda, mostra que o resultado é LL(1) e faz o
  *parsing* de `aabb` com a tabela.

**E23R.2** (Exame 2023, recurso, pergunta 2) A gramática transformada
das expressões ($E\to TE'$, $E'\to{+}TE'\mid\varepsilon$, $T\to FT'$,
$T'\to{*}FT'\mid\varepsilon$, $F\to\texttt{num}\mid(E)$):

- **(a)** desenha as árvores de derivação de `1+2*3` e de `(3+4)*5`;
- **(b)** implementa um *parser* por descida recursiva que só reconhece a
  linguagem (Haskell ou C). É o Ex. G.

**E22.2** (Exame 2022, pergunta 2) Alfabeto `id`, `num`, `(`, `)` e `;`,
símbolo inicial $E$: $E\to\texttt{id}\,(L)$, $E\to\texttt{num}$,
$L\to ER$, $R\to\,;L$, $R\to\varepsilon$.

- **(a)** NULLABLE, FIRST e FOLLOW, com as equações de cada regra
  (acrescenta $S\to E\,\$$);
- **(b)** um *parser* por descida recursiva que só decide se aceita a
  frase, com um tipo para os *tokens* (sem o analisador lexical).
:::

# Aula 8 --- Âmbitos e tabelas de símbolos

## Análise semântica

::: {.definicao title="--- Análise semântica"}
Todas as verificações de correção que **dependem do contexto**, e que por
isso uma gramática independente de contexto não consegue fazer:

- cada variável é **declarada antes de ser usada**;
- o **tipo** declarado de cada variável é compatível com as operações
  feitas sobre ela;
- cada função é chamada com o **número e os tipos certos** de argumentos.
:::

Os primeiros compiladores de C faziam-nas durante a análise sintática; hoje
faz-se uma **passagem separada sobre a AST**, que já tem a estrutura do
programa toda. Essa passagem junta a informação sobre cada identificador
(variável, função, ...) numa **tabela de símbolos**, que a geração de
código volta a usar (por exemplo, para saber onde está guardada cada
variável). A saída da fase é a **AST + a tabela de símbolos**.

## Âmbitos

Um identificador é **declarado uma vez** e **usado muitas**. As
declarações têm **âmbito** limitado, e o mesmo nome pode ser reutilizado
noutro âmbito sem colisão: uma variável local pode ter o nome de uma
global, e **esconde-a** enquanto o âmbito durar.

::: {.definicao title="--- Âmbito lexical (estático)"}
Cada **uso** de um identificador associa-se à **declaração envolvente
mais próxima na AST**: procura-se no bloco atual, depois no que o
envolve, e assim por diante até ao global. Depende só do texto do
programa, não da execução. É a regra de C, C++, Java, Pascal, Haskell e
SML; só os primeiros LISP e algumas linguagens de *scripting* usam
**âmbito dinâmico** (a declaração mais recente **na execução**, †).
:::

::: {.exemplo title="--- Âmbitos num fragmento de C"}
```c
int i, j;              // global: i, j
int f(int size)        // global: f
{ char i, temp;        // função: size, i, temp   (este i esconde o global)
  ...
  { double j;          // bloco 1: j esconde o global
    ...
  }
  ...                  // aqui j volta a ser o int global
  { char *j;           // bloco 2: outro j, também esconde o global
    ...
  }
}
```

Um uso de `i` dentro de `f` é o `char` (declaração mais próxima); um uso
de `j` no bloco 1 é o `double`, entre os blocos é o `int` global.
:::

**Funções dentro de funções.** Pascal, Modula, Ada, as linguagens
funcionais (Haskell, ML, Scheme) e JavaScript, Ruby e Python deixam
declarar funções em qualquer âmbito; C só as deixa no âmbito global (o GCC
aceita-as como extensão) e C++/Java dentro de classes. Servem para
**esconder** funções auxiliares, simplificar o controlo de fluxo e, nas
linguagens funcionais, substituir ciclos. A função local vê as variáveis
da que a envolve (o `x` abaixo):

```haskell
e :: Float -> Float                isPrime :: Int -> Bool
e x = f 3 + f 4                    isPrime n = n > 1 && checkDivs 2
  where f y = x + y                  where checkDivs d
                                           | n `mod` d == 0 = False
                                           | d*d <= n       = checkDivs (d+1)
                                           | otherwise      = True
```

O `checkDivs` faz o papel do ciclo `while (d*d <= n)` da versão em C.

**Espaços de nomes.** Muitas linguagens separam os identificadores em
espaços distintos: em Haskell um tipo e um construtor podem ter o mesmo
nome (`data Expr = Int Int | Add Expr Expr`: `Int` é tipo e construtor);
módulos e *packages* também são espaços de nomes. Usa-se uma tabela por
espaço, ou uma só com os nomes distinguidos por prefixo
(`Prelude.lookup`, `Data.Map.lookup`).

::: {.pratica title="--- Âmbitos (exercício inventado)"}
**Ex. K** No fragmento abaixo, diz a que declaração (linha e tipo)
corresponde cada uso de `x` e de `y` nas linhas 5, 7 e 9.

```c
1  int x; float y;
2  void g(int y) {
3    char x;
4    { float x;
5      x = y; }
6    { int z;
7      z = x + y; }
8  }
9  int h(void) { return x; }
```
:::

## Tabelas de símbolos

::: {.definicao title="--- Tabela de símbolos"}
Estrutura de dados que associa cada **identificador** a uma
**informação**: o valor da variável (num interpretador), o tipo declarado
(num compilador), os tipos dos argumentos e do resultado (numa função) ou
a localização em registo/memória (na geração de código).
:::

**Operações.** As três de qualquer dicionário (`Map` em Java, `Data.Map`
em Haskell, `dict` em Python, `std::map` em C++), mais duas para os
âmbitos:

| Operação | O que faz |
|:--|:--|
| **inicializar** | cria uma tabela vazia |
| **inserir**$(id, info)$ | acrescenta a entrada; se $id$ já existe, passa a valer a nova |
| **procurar**$(id)$ | devolve a informação, ou falha (exceção ou resultado opcional) |
| **abrir** âmbito | à entrada de um bloco ou função |
| **fechar** âmbito | repõe **todas** as associações como estavam antes de abrir |

Fechar não é só apagar as entradas do âmbito: se o bloco escondeu um `j`
global, o `j` global tem de **voltar a ser visível**.

### Persistentes e efémeras

::: {.definicao title="--- Estrutura persistente vs. efémera"}
- **Persistente**: cada operação devolve uma versão nova e a **anterior
  continua válida** (normal em Haskell, SML).
- **Efémera**: as operações **destroem** a versão anterior (normal em C,
  Java).
:::

![](figuras/persistente_vs_efemera.pdf){width=62%}

*À esquerda, `append` muda o último nó de `xs`: o `xs` antigo deixa de
existir. À direita, `xs ++ ys` copia os nós de `xs` (tracejado) e partilha
`ys`: `xs`, `ys` e `zs` continuam válidos. Num conjunto em árvore binária,
`Set.insert "e" xs` copia só o caminho da raiz até ao sítio novo e
partilha o resto.*

Com uma tabela **persistente** os âmbitos são triviais: ao abrir,
**guarda-se uma referência** para a tabela; ao fechar, **volta-se a
ela** (o que ficou sem uso é libertado pelo *garbage collector*). Com uma
**efémera** é preciso trabalho extra: guardar o que cada inserção mudou e
**desfazê-lo** ao fechar.

### Implementações simples: lista funcional e pilha imperativa

| Operação | Lista de pares (Haskell) | Pilha (C) |
|:--|:--|:--|
| inicializar | `[]` | pilha vazia |
| inserir | `(id,info)` à **cabeça** | empilhar `(id,info)` |
| procurar | da cabeça para o fim (`lookup` do prelúdio) | do **topo** para a base |
| abrir âmbito | lembrar a lista atual | guardar o topo atual |
| fechar âmbito | voltar à lista guardada | repor o topo guardado |

Procurar a partir da entrada **mais recente** é o que faz a declaração
mais interior esconder a exterior; repor o topo é o que a faz reaparecer.

::: {.exemplo title="--- Pilha para o fragmento de C dos âmbitos"}
Tabela de tipos; pilha com a base à esquerda, $\mid$ marca um topo
guardado.

| Ponto do programa | Operação | Pilha | procurar |
|:--|:--|:--|:--|
| `int i, j;` | inserir i, j | (i,int) (j,int) | |
| `int f(...)` | inserir f; abrir | (i,int) (j,int) (f,fun) $\mid$ | |
| parâmetro, `char i, temp;` | inserir size, i, temp | ... (f,fun) $\mid$ (size,int) (i,char) (temp,char) | i → **char** |
| `{ double j;` | abrir; inserir j | ... (temp,char) $\mid$ (j,double) | j → **double** |
| `}` do bloco 1 | fechar | ... (f,fun) $\mid$ (size,int) (i,char) (temp,char) | j → **int** |
| `}` de `f` | fechar | (i,int) (j,int) (f,fun) | i → **int** |

Na 3.ª linha, procurar `i` percorre do topo: temp (não), i (**sim**,
char); o (i,int) da base nunca é visto. Depois do bloco 1 o topo volta a
(temp,char) e o `j` encontrado é o da base.
:::

Com listas funcionais é igual; fechar o âmbito de `f` é voltar a usar a
lista de fora, que nunca foi alterada:

```haskell
dentroDeF = [("temp",char), ("i",char), ("size",int), ("f",fun), ("j",int), ("i",int)]
foraDeF   = [("f",fun), ("j",int), ("i",int)]     -- a cauda de dentroDeF
```

### Eficiência: árvores de pesquisa e tabelas de partição

Listas e pilhas procuram **sequencialmente**: $O(n)$ para $n$ entradas.
Num protótipo não importa, mas num compilador real $n$ inclui os
identificadores das bibliotecas.

- **Árvores de pesquisa binária equilibradas** (AVL, *red-black*):
  pesquisa e inserção em $O(\log n)$ **comparações**, com uma ordem total
  sobre as chaves. As funcionais são persistentes (`Data.Map`) e servem
  bem; as imperativas são efémeras (`java.util.TreeMap`) e tornam os
  âmbitos difíceis.
- Comparar duas cadeias **não é $O(1)$** (percorre os carateres). As
  **tabelas de partição** (*hash tables*) procuram **sem comparar
  chaves**.

::: {.definicao title="--- Tabela de partição imperativa"}
Um *array* $b[0],\dots,b[N-1]$ de **listas ligadas** (*buckets*) e uma
**função de *hash*** $h$ que leva cada identificador a um inteiro de $0$ a
$N-1$. A chave $k$ procura-se só no *bucket* $b[h(k)]$. Duas chaves no
mesmo *bucket* (**colisão**) ficam na mesma lista; as novas entram **à
cabeça** e procura-se sempre do início para o fim, por isso uma
redeclaração esconde a anterior. Ao **fechar** um âmbito retiram-se todas
as entradas que ele inseriu. Com $h$ rápida, que **espalhe as chaves de
forma uniforme**, e $N$ bem escolhido (centenas ou milhares), as colisões
são raras e a pesquisa é, na prática, de tempo constante.
:::

**Função de *hash* para identificadores.** Com $x = x_0x_1\dots x_{k-1}$
(os códigos dos carateres):
$$h(x) = \left(x_0\alpha^{k-1} + x_1\alpha^{k-2} + \cdots + x_{k-1}\alpha^0\right) \bmod N$$
Com $\alpha$ potência de 2, multiplicar por $\alpha$ é um *shift*. Em C,
com $\alpha = 2^4 = 16$ (o ciclo é a regra de Horner: $h \leftarrow 16h +
x_i$):

```c
unsigned hash(char *ptr) {
  unsigned h = 0;
  while (*ptr) {
    h = (h << 4) + (unsigned)(*ptr++);   /* h*16 + código do carater */
  }
  return (h % N);
}
```

Um compilador real usa funções mais robustas. Em Haskell há tabelas de
partição **persistentes**: `Data.HashMap` (pacote `unordered-containers`),
feitas com árvores $n$-árias (*hashed array mapped tries*); a função de
*hash* vem da classe `Hashable`.

::: {.exemplo title="--- Tabela de partição do fragmento de C, com N = 5"}
Códigos ASCII: `i`=105, `j`=106, `f`=102, `s`=115, `z`=122, `e`=101,
`t`=116, `m`=109, `p`=112. Um só carater: $h = x_0 \bmod 5$.

- $h(\texttt{i}) = 105 \bmod 5 = 0$; $h(\texttt{j}) = 106 \bmod 5 = 1$;
  $h(\texttt{f}) = 102 \bmod 5 = 2$.
- `size`: $115 \to 115\cdot16+105 = 1945 \to 1945\cdot16+122 = 31242
  \to 31242\cdot16+101 = 499973$; $499973 \bmod 5 = 3$.
- `temp`: $116 \to 116\cdot16+101 = 1957 \to 1957\cdot16+109 = 31421
  \to 31421\cdot16+112 = 502848$; $502848 \bmod 5 = 3$.

Depois de `int i, j; int f(int size) { char i, temp;` (corrido em C):

| *Bucket* | Lista (cabeça à esquerda) |
|:-:|:--|
| 0 | (i,char) → (i,int) |
| 1 | (j,int) |
| 2 | (f,fun) |
| 3 | (temp,char) → (size,int) |
| 4 | |

Há duas colisões: a chave repetida `i` (a nova esconde a antiga) e
`size`/`temp`, chaves diferentes com o mesmo *hash* (a pesquisa compara
o nome dentro do *bucket*). Fechar o âmbito de `f` retira (i,char),
(temp,char) e (size,int), e o (i,int) volta a ser o primeiro do
*bucket* 0.
:::

### Para o trabalho

A eficiência **não é crítica**: vale mais uma solução simples, obviamente
correta, do que uma complicada. A tabela deve ser um **módulo com
interface bem definida** (é mais fácil de testar e a implementação pode
trocar-se depois). Em C, uma **pilha**; em Haskell, `Data.Map` ou
`Data.HashMap`.

::: {.exemplo title="--- Tabela de símbolos em C com uma pilha †"}
```c
typedef struct { char *name; char *info; } Entry;
static Entry stack[MAX];  static int top = 0;      /* 1.ª posição livre */
static int scopes[MAX];   static int nscopes = 0;  /* topos guardados   */

void st_insert(char *n, char *i) { stack[top].name = n; stack[top].info = i; top++; }
char *st_lookup(char *n) {
  for (int k = top - 1; k >= 0; k--)              /* do topo para a base */
    if (strcmp(stack[k].name, n) == 0) return stack[k].info;
  return NULL;                                     /* não declarado */
}
void st_open(void)  { scopes[nscopes++] = top; }
void st_close(void) { top = scopes[--nscopes]; }
```

Corrido com o fragmento: dentro de `f` `st_lookup("i")` dá `char`; no
bloco 1 `j` dá `double`; depois do primeiro `st_close` `j` dá `int` (e
`top` = 6); depois do segundo, `i` dá `int` e `size` dá `NULL`.
:::

::: {.pratica title="--- Tabelas de símbolos (exercícios inventados)"}
**Ex. L** Para o código do Ex. K, desenha a pilha e o resultado de
procurar `x` e `y`: **(a)** na linha 5; **(b)** na linha 7; **(c)** na
linha 9. Pista: os parâmetros de `g` entram no âmbito de `g`.

**Ex. M** Com a função `hash` acima e $N = 7$ (`x`=120, `y`=121, `n`=110):

- **(a)** calcula $h$ de `x`, `y`, `n` e `yx`;
- **(b)** desenha os *buckets* depois de inserir os globais `x`, `y`, `n`
  e, num âmbito novo, `yx` e `x`;
- **(c)** desenha-os depois de fechar o âmbito.

**Ex. N** Implementa em Haskell a tabela com `Data.Map`
(`type Table = Map String String`) e a função `scopes` que, dada a lista
de declarações de cada âmbito do fragmento de C, devolve o tipo de `j`
dentro do bloco 1 e depois dele. Pista: abrir/fechar não precisam de
código, basta guardar a tabela num `let`.
:::

# Aula 9 --- Análise de tipos

## Sistemas de tipos

::: {.definicao title="--- Sistema de tipos"}
Conjunto de **regras lógicas** que todos os programas de uma linguagem
têm de respeitar. Exemplos: `+ - * /` só operam sobre números; a condição
de um `if` é um booleano; em `var = expr`, `var` foi declarada com um tipo
compatível com o de `expr`.
:::

Classificam-se em **dois eixos independentes**:

| Eixo | | |
|:--|:--|:--|
| **quando** se verifica | **estático**: antes da execução (compilação) | **dinâmico**: durante a execução |
| o que acontece a um erro | **forte**: operações com erro de tipos são proibidas | **fraco**: são permitidas |

Haskell, SML e Java são **estáticos e fortes**; Python e Scheme
**dinâmicos e fortes**; C **estático e fraco** (um *cast* deixa ler
qualquer memória como outro tipo, †). As classes são graduais: Java é mais
forte do que C e mais fraco do que Haskell. Em código máquina a distinção
deixa de fazer sentido.

Verificar **na compilação** poupa as verificações em execução e deixa
gerar código mais eficiente; em qualquer caso, os tipos apanham erros
lógicos do programador.

## Atributos sintetizados e herdados

A análise de tipos é uma (ou mais) **travessias recursivas da AST**, que
calculam **atributos** dos nós: o tipo de cada subexpressão, a tabela
identificador → tipo (o **ambiente**).

::: {.definicao title="--- Atributos sintetizados e herdados"}
- **Sintetizado**: calcula-se **das folhas para a raiz**, a partir dos
  atributos dos filhos (o **tipo** de uma expressão: é o **resultado** da
  função recursiva).
- **Herdado**: passa **da raiz para as folhas** (o **ambiente**: é um
  **argumento** da função recursiva).

O mesmo atributo pode ser sintetizado numa parte da AST e herdado noutra:
a tabela de símbolos é **sintetizada nas declarações** e **herdada nas
expressões** que as usam.
:::

![](figuras/atributos_tipos.pdf){width=48%}

*`(1+x) < y`: o ambiente desce (tracejado) e os tipos sobem (setas).*

## Expressões

Linguagem com inteiros, variáveis, `+` e `<`, e dois tipos, `int` e
`bool`. `1+2*3`, `(1+2)<3` são válidas; `1+x*3` só se `x` for `int`;
`1+(2<3)` é um **erro de tipos** (soma um inteiro com um booleano).

```haskell
data Expr = Num Int | Var Ident | Add Expr Expr | LessThan Expr Expr
data Type = TyInt | TyBool  deriving Eq
type TypeEnv = Map Ident Type          -- ambiente (tabela de símbolos)

checkExpr :: TypeEnv -> Expr -> Type   -- tipo sintetizado, ou erro
checkExpr env (Num n) = TyInt
checkExpr env (Var x) = case Map.lookup x env of
                          Nothing -> error "undeclared var"
                          Just t  -> t
checkExpr env (Add e1 e2)
  = let t1 = checkExpr env e1
        t2 = checkExpr env e2
    in if t1==TyInt && t2==TyInt then TyInt else error "type error in +"
checkExpr env (LessThan e1 e2)
  = let t1 = checkExpr env e1
        t2 = checkExpr env e2
    in if t1==TyInt && t2==TyInt then TyBool else error "type error in <"
```

**Procedimento** (uma equação por construtor): **tipar os filhos** com o
mesmo `env` (herdado), **confirmar** que são os que o operador exige e
**devolver** o tipo do resultado (sintetizado). O ambiente inicial dá-se
na chamada de topo, na raiz.

::: {.exemplo title="--- checkExpr de (1+x) menor que y"}
`env = {x ↦ int, y ↦ int}`, AST `LessThan (Add (Num 1) (Var "x")) (Var "y")`.

1. `LessThan`: tipa os filhos com o mesmo `env`.
2. `Add (Num 1) (Var "x")`: `Num 1` ⇒ `TyInt`; `Var "x"`: `lookup` dá
   `Just TyInt` ⇒ `TyInt`. Ambos `TyInt` ⇒ **`TyInt`**.
3. `Var "y"`: `lookup` dá `Just TyInt` ⇒ `TyInt`.
4. `LessThan`: `t1 = TyInt`, `t2 = TyInt` ⇒ **`TyBool`**.

Com `env = {x ↦ bool}`, `Add (Var "x") (Num 1)` falha no passo 2:
`t1 = TyBool` ⇒ `type error in +`. Sem `x` no ambiente:
`undeclared var`.
:::

## Declarações e comandos

```haskell
data Stm = Assign Ident Expr          -- x := e
         | IfThenElse Expr Stm Stm    -- if cond then stm1 else stm2
         | IfThen Expr Stm            -- if cond then stm
         | While Expr Stm             -- while cond stm
         | Block [Decl] [Stm]         -- { decls; stms }
type Decl = (Ident, Type)
```

Por exemplo:

```haskell
-- if x<y then x=y else x=0
IfThenElse (LessThan (Var "x") (Var "y")) (Assign "x" (Var "y")) (Assign "x" (Num 0))
-- { int n; n = 1; while (n < 10) n = n+1; }
Block [("n",TyInt)] [ Assign "n" (Num 1)
                    , While (LessThan (Var "n") (Num 10))
                            (Assign "n" (Add (Var "n") (Num 1))) ]
```

**Regras de tipos** (um comando não tem tipo: ou está **bem tipado** ou
não):

| Comando | Bem tipado se |
|:--|:--|
| `var = expr` | `var` está declarada **com o mesmo tipo** de `expr` |
| `if (c) s1 else s2` | `c` é `bool` e `s1`, `s2` bem tipados (sem `else`: igual, só com `s1`) |
| `while (c) s` | `c` é `bool` e `s` bem tipado |
| `{decls; stms}` | com `decls` **acrescentadas ao ambiente**, todos os `stms` bem tipados |

```haskell
checkStm :: TypeEnv -> Stm -> Bool     -- True: bem tipado; senão erro
checkStm env (Assign id expr)
  = case Map.lookup id env of
      Just typ -> if checkExpr env expr == typ then True
                  else error "type error in assign"
      Nothing  -> error "undeclared variable"
checkStm env (IfThenElse cond stm1 stm2)
  = let tycond = checkExpr env cond
        check1 = checkStm env stm1
        check2 = checkStm env stm2
    in if tycond == TyBool && check1 && check2 then True
       else error "type error in if then else"
checkStm env (While cond stm)
  = let tycond = checkExpr env cond
        check  = checkStm env stm
    in if tycond == TyBool && check then True else error "type error in while"
checkStm env (Block decls stms)
  = let env' = extendEnv env decls
    in all (checkStm env') stms        -- all :: (a -> Bool) -> [a] -> Bool

extendEnv :: TypeEnv -> [Decl] -> TypeEnv
extendEnv env [] = env
extendEnv env ((v,t):rest) = extendEnv (Map.insert v t env) rest
```

O bloco é onde entram os **âmbitos**: `env'` só existe dentro do bloco, e
como `Data.Map` é persistente, à saída o `env` de fora está intacto (a
regra da tabela persistente da Aula 8). `Map.insert` de uma variável que
já existe substitui-a: a declaração interior esconde a exterior.

::: {.exemplo title="--- checkStm do bloco com while"}
`checkStm {} (Block [("n",TyInt)] [s1, s2])`, com `s1 = Assign "n" (Num 1)`
e `s2 = While (LessThan (Var "n") (Num 10)) (Assign "n" (Add (Var "n") (Num 1)))`.

1. `env' = extendEnv {} [("n",TyInt)] = {n ↦ int}`.
2. `s1`: `lookup n` = `Just TyInt`; `checkExpr env' (Num 1)` = `TyInt`;
   iguais ⇒ `True`.
3. `s2`: `tycond = checkExpr env' (LessThan (Var "n") (Num 10))` =
   `TyBool` (dois `TyInt`). Corpo: `lookup n` = `TyInt`, `Add (Var "n")
   (Num 1)` ⇒ `TyInt`, iguais ⇒ `True`. `TyBool` e `True` ⇒ `True`.
4. `all` de `[True, True]` ⇒ **`True`**: bem tipado (corrido em GHC).

Com `env = {x ↦ int}`, `While (Var "x") ...` dá `type error in while`:
a condição é `int`, não `bool`.
:::

::: {.pratica title="--- Tipos de expressões e comandos (exercícios inventados)"}
**Ex. O** Com `env = {x ↦ int, b ↦ bool}`, aplica `checkExpr`/`checkStm`
passo a passo e diz o resultado:

- **(a)** `Add (Var "x") (LessThan (Num 1) (Var "x"))`;
- **(b)** `IfThen (Var "b") (Assign "b" (LessThan (Var "x") (Num 0)))`;
- **(c)** `Block [("b",TyInt)] [Assign "b" (Add (Var "b") (Num 1))]`
  (o `b` de fora é `bool`!).

**Ex. P** Estende o verificador com `Mul`, `And` e `Not` (expressões) e
com o caso `IfThen`. Testa `Not (LessThan (Num 1) (Num 2))` e
`And (Num 1) (Var "b")`.
:::

## Funções

A linguagem ganha chamadas, `return` e definições:

```haskell
data Expr   = ... | FunCall Ident [Expr]                 -- f(e1, e2, ...)
data Stm    = ... | Return Expr
data FunDef = FunDef Ident [(Ident,Type)] Type Stm       -- t f(t1 x1,...,tn xn) stm
data Type   = ... | TyFun [Type] Type                    -- (t1,...,tn) -> tr
```

`int incr(int x) { return x+1; }` é
`FunDef "incr" [("x",TyInt)] TyInt (Return (Add (Var "x") (Num 1)))`, de
tipo $(\texttt{int}) \to \texttt{int}$, ou `TyFun [TyInt] TyInt`.

**Chamada** $f(e_1,\dots,e_n)$: (1) procurar $f$ no ambiente, que tem de
dar um tipo $(t_1,\dots,t_n)\to t_r$; (2) sintetizar os tipos de
$e_1,\dots,e_n$; (3) se forem **iguais** a $t_1,\dots,t_n$ (mesmo número
e pela ordem), o tipo da chamada é $t_r$; senão, erro.

```haskell
checkExpr env (FunCall f args)
  = case Map.lookup f env of
      Just (TyFun argTypes result) ->
        if map (checkExpr env) args == argTypes then result
        else error "invalid argument types"
      _ -> error "invalid function name"     -- não existe, ou não é função
```

**`return expr`**: sintetiza-se o tipo de `expr` e compara-se com o tipo
**esperado**, que tem de vir de cima: é mais um **atributo herdado**.
Como `return` só pode aparecer dentro de uma função, passa-se um
`Maybe Type` (`Nothing` fora de funções), e **todas** as outras equações
de `checkStm` o passam aos comandos de dentro:

```haskell
checkStm :: TypeEnv -> Maybe Type -> Stm -> Bool
checkStm env (Just typ) (Return exp) = checkExpr env exp == typ
checkStm env Nothing    (Return _)   = error "return outside of function"
checkStm env tr (While cond stm)                     -- as outras: propagar tr
  = let tycond = checkExpr env cond
        check  = checkStm env tr stm
    in if tycond == TyBool && check then True else error "type error in while"
```

**Definição** de função: (1) estender o ambiente com os tipos dos
parâmetros; (2) verificar o corpo nesse ambiente, (3) com o tipo do
resultado como tipo esperado (herdado); (4) devolver o ambiente
**estendido com o tipo da função** (sintetizado), para o resto do
programa a poder chamar. O ambiente é ao mesmo tempo herdado e
sintetizado.

```haskell
checkFunDef :: TypeEnv -> FunDef -> TypeEnv
checkFunDef env (FunDef fun decls tyret stm)
  = let tyargs = map snd decls
        env'   = extendEnv env ((fun, TyFun tyargs tyret):decls)
    in if checkStm env' (Just tyret) stm
       then extendEnv env [(fun, TyFun tyargs tyret)]
       else error "type error in function definition"
```

**Recursão.** O corpo é verificado em `env'`, que **já tem a própria
função**: por isso o corpo pode chamá-la.

::: {.exemplo title="--- checkFunDef de incr"}
`checkFunDef {} (FunDef "incr" [("x",TyInt)] TyInt (Return (Add (Var "x") (Num 1))))`

1. `tyargs = map snd [("x",TyInt)] = [TyInt]`.
2. `env' = extendEnv {} [("incr", TyFun [TyInt] TyInt), ("x", TyInt)]`
   `= {incr ↦ TyFun [TyInt] TyInt, x ↦ int}`.
3. `checkStm env' (Just TyInt) (Return (Add (Var "x") (Num 1)))`:
   `checkExpr env' (Add (Var "x") (Num 1))` = `TyInt` (`x` é `TyInt`),
   igual a `TyInt` ⇒ `True`.
4. Resultado: `extendEnv {} [("incr", TyFun [TyInt] TyInt)]`
   = **`{incr ↦ TyFun [TyInt] TyInt}`** (corrido em GHC).

Uma chamada `incr(1<2)` com este ambiente: `map (checkExpr env) [LessThan
(Num 1) (Num 2)] = [TyBool]` ≠ `[TyInt]` ⇒ `invalid argument types`.
:::

**Erro típico:** um `return` com o tipo errado dá `False` (a equação
compara com `==`), não `error`; o `False` sobe pelo `&&`/`all` e quem
decide o erro é `checkFunDef`.

::: {.pratica title="--- Funções (exercício inventado)"}
**Ex. Q** Escreve a AST de
`int sum(int n) { if (n < 1) return 0; else return n + sum(n + -1); }`
e aplica `checkFunDef {}`. Que passo deixa a chamada recursiva
`sum(...)` ser aceite?
:::

## Extras: *overloading*, coerção, polimorfismo e inferência

- ***Overloading***: o mesmo operador para operações em tipos diferentes
  (`1 + 2` em `int`, `1.0 + 2.5` em `float`). **Coerção**: conversão de
  tipo **explícita** (`(float)x + 2.5`) ou **implícita** (`x + 2.5`, com
  `x` inteiro). Com operadores e tipos pré-definidos (C, Pascal) a
  verificação é simples: escolhe-se a operação pelos tipos dos operandos;
  é muito mais difícil quando o programador define operadores sobre tipos
  novos (C++, Haskell).
- **Polimorfismo**: código que opera sobre vários tipos. **Paramétrico**:
  `reverse :: [t] -> [t]` em Haskell, *generics* em Java/C#
  (`void reverse(List<T> list)`). ***Ad-hoc***: *overloading*,
  interfaces, herança.
- **Inferência**: em alguns sistemas os tipos **deduzem-se** em vez de
  só se verificarem as declarações; as linguagens funcionais usam o
  algoritmo **Damas-Milner** (com extensões).

# Aula 10 --- Geração de código intermédio

## Código de três endereços

Um **código intermédio** é a linguagem das fases do meio do compilador, um
compromisso entre a fonte e a máquina: mais alto nível facilita a tradução
da fonte (e dificulta gerar código máquina); mais baixo nível faz o
contrário. Também serve para implementar interpretadores. A linguagem
fonte costuma ditar o seu (JVM para Java, LLVM para C/C++), mas é
reutilizado (Scala e Clojure compilam para a JVM; Rust, Swift e Julia para
o LLVM), e há compiladores com vários (o GHC usa três).

::: {.definicao title="--- Código de três endereços"}
Número **ilimitado de temporários**, operações com 2 ou 3 operandos e
nenhuma instrução de um processador concreto; chega para uma linguagem
imperativa simples (C, Pascal).

```
Instr → temp := Atom
      | temp := temp binop Atom          binop: + - * / %
      | LABEL label
      | JUMP label
      | COND temp relop Atom label label  relop: < > == != <= >=
Atom  → temp | num
```

- `LABEL l` marca um ponto do programa; `JUMP l` salta sempre;
  `COND t relop a lt lf` compara e salta para `lt` se for verdade, para
  `lf` se for falso. São as **únicas** formas de controlo de fluxo, e a
  condição é sempre uma comparação simples.
- Não há declarações de variáveis nem de funções: só o corpo.
:::

**Porquê "três endereços":** cada nó de uma expressão ganha um temporário,
e cada instrução refere no máximo três (dois operandos e o destino):

```
x = 3*(4+5)   ⇒   t1 := 3;  t2 := 4;  t3 := 5;
                  t4 := t2 + t3;  t5 := t1 * t4;  x := t5
```

O ciclo `while (b != 0) { r = a%b; a = b; b = r; }` (Euclides) fica

```
LABEL loop
COND b != 0 next end
LABEL next
r := a % b
a := b
b := r
JUMP loop
LABEL end
```

A tradução é **dirigida pela sintaxe**: uma função recursiva por
categoria sintática (expressões, condições, comandos), com argumentos
extra conforme o contexto (**atributos herdados**: o destino, as
etiquetas) e uma lista de instruções como resultado. Escreve-se com a
sintaxe concreta; implementa-se sobre a AST.

## Tradução de expressões

Uma **tabela de símbolos** liga cada variável do programa ao seu
temporário. `newTemp()` e `newLabel()` dão um temporário ou uma etiqueta
**novos a cada chamada** (não são funções puras: têm um contador). A
função recebe o **destino** do resultado (atributo herdado):

```
transExpr : (Exp, Table, Temp) → [Instr]
transExpr(exp, table, dest) = case exp of
  num         → [dest := num]
  id          → [dest := lookup(id, table)]
  e1 binop e2 → t1 = newTemp();  t2 = newTemp()
                code1 = transExpr(e1, table, t1)
                code2 = transExpr(e2, table, t2)
                return code1 ++ code2 ++ [dest := t1 binop t2]
```

Cada subexpressão calcula para o seu temporário e a última instrução
combina-os. Os dois temporários pedem-se **antes** das chamadas
recursivas, e é isso que fixa a numeração.

::: {.exemplo title="--- x + (3*y), com [x → t1, y → t2], destino t0"}
O próximo temporário livre é `t3`.

1. Raiz `+`: `t3`, `t4` novos. `e1 = x` → `[t3 := t1]` (o temporário de `x`).
2. `e2 = 3*y` com destino `t4`: `t5`, `t6` novos; `3` → `[t5 := 3]`;
   `y` → `[t6 := t2]`; junta `[t4 := t5 * t6]`.
3. Junta `[t0 := t3 + t4]`.

```
t3 := t1
t5 := 3
t6 := t2
t4 := t5 * t6
t0 := t3 + t4
```
:::

## Tradução de comandos

```
Stm     → id = Exp;  |  if (Cond) Stm  |  if (Cond) Stm else Stm
        | while (Cond) Stm  |  { StmList }
Cond    → Exp relop Exp
StmList → Stm StmList | ε
```

`transStm : (Stm, Table) → [Instr]`. Os casos simples:

- `id = exp;` → `transExpr(exp, table, lookup(id, table))`: o resultado
  vai **direto** para o temporário da variável.
- `{ stm1 ... stmn }` → `transStm(stm1) ++ ... ++ transStm(stmn)`.

As condições têm uma função própria, que recebe as etiquetas para onde
saltar se a condição for verdadeira (`lt`) ou falsa (`lf`), herdadas:

```
transCond : (Cond, Table, Label, Label) → [Instr]
transCond(e1 relop e2, table, lt, lf) =
    t1 = newTemp();  t2 = newTemp()
    code1 = transExpr(e1, table, t1);  code2 = transExpr(e2, table, t2)
    return code1 ++ code2 ++ [COND t1 relop t2 lt lf]
```

Com ela, cada comando de controlo pede etiquetas novas (pela ordem
`L1`, `L2`, `L3`), traduz as partes e cola-as nesta forma:

```
if (c) s1           if (c) s1 else s2       while (c) s1
-----------------   ---------------------   -----------------
transCond(c,L1,L2)  transCond(c,L1,L2)      LABEL L1
LABEL L1            LABEL L1                transCond(c,L2,L3)
transStm(s1)        transStm(s1)            LABEL L2
LABEL L2            JUMP L3                 transStm(s1)
                    LABEL L2                JUMP L1
                    transStm(s2)            LABEL L3
                    LABEL L3
```

- **if/else**: o `JUMP L3` impede que, acabado `s1`, se caia em `s2`.
- **while**: `L1` fica antes da condição para a testar em cada volta;
  cada iteração faz **dois** saltos (o `COND` e o `JUMP L1`).

::: {.exemplo title="--- if/else, com [x → t0, y → t1, z → t2]"}
`if (x < y) z = y; else z = x;` (próximo livre: `t3`, `L1`)

1. `L1`, `L2`, `L3` novas.
2. `transCond(x < y, L1, L2)`: `t3`, `t4` novos; `[t3 := t0]`,
   `[t4 := t1]`, `[COND t3 < t4 L1 L2]`.
3. `s1 = (z = y)` → `transExpr(y, table, t2)` = `[t2 := t1]`.
4. `s2 = (z = x)` → `[t2 := t0]`.

```
t3 := t0
t4 := t1
COND t3 < t4 L1 L2
LABEL L1
t2 := t1
JUMP L3
LABEL L2
t2 := t0
LABEL L3
```
:::

::: {.exemplo title="--- while, com [n → t0, r → t1]"}
`{ n = 5; r = 1; while (n > 0) { r = r*n; n = n-1; } }`
(próximo livre: `t2`, `L1`)

1. `n = 5` → `[t0 := 5]`; `r = 1` → `[t1 := 1]`.
2. `while`: `L1`, `L2`, `L3` novas; `[LABEL L1]`.
3. `transCond(n > 0, L2, L3)`: `t2`, `t3`; `[t2 := t0, t3 := 0,
   COND t2 > t3 L2 L3]`; depois `[LABEL L2]`.
4. `r = r*n` → `transExpr(r*n, table, t1)`: `t4`, `t5`;
   `[t4 := t1, t5 := t0, t1 := t4 * t5]`.
5. `n = n-1` → `t6`, `t7`: `[t6 := t0, t7 := 1, t0 := t6 - t7]`.
6. `[JUMP L1, LABEL L3]`.

```
t0 := 5             t4 := t1
t1 := 1             t5 := t0
LABEL L1            t1 := t4 * t5
t2 := t0            t6 := t0
t3 := 0             t7 := 1
COND t2 > t3 L2 L3  t0 := t6 - t7
LABEL L2            JUMP L1
                    LABEL L3
```
(lê-se a coluna da esquerda e depois a da direita)
:::

::: {.pratica title="--- Tradução de comandos (Folha lab. 5)"}
Usa uma tabela à tua escolha (`x ↦ t0`, `y ↦ t1`, `z ↦ t2`) e numera os
temporários novos a partir de `t3`.

**Ex. 1(a)** `y = 1+x+3*x*x;` (`+` e `*` associam à esquerda).

**Ex. 1(c)** `if(x<0) x = -1*x;` (o `-1` é uma constante).

**Ex. 4(a)** Escreve a regra geral para `do s while (c);` (a condição
testa-se no fim), como no exemplo `i := 0; LABEL loop; i := i + 1;
COND i < 10 loop end; LABEL end`.

**Ex. 4(b)** Escreve a regra para um `while` que salta primeiro para a
condição, posta no fim do ciclo (`JUMP cond; LABEL loop; corpo;
LABEL cond; COND ... loop end; LABEL end`). Quantos saltos faz por
iteração?
:::

## Funções

O código intermédio ganha definições e chamadas. Restrições: os
**argumentos têm de ser temporários** (uma expressão complexa calcula-se
antes da chamada), a passagem real dos parâmetros (registos ou pilha)
fica para o código máquina (Aula 13) e há um só tipo, `int`.

```
-- linguagem fonte
Function → int id(Decls) {Decls; Stms}
Decls    → int id, ..., id
Stm      → ... | return Exp;
Exp      → ... | id(Exp, ..., Exp)
-- código intermédio
Function → id(TempList) [ InstrList ]
TempList → temp, ..., temp
Instr    → ... | temp := CALL id(TempList) | RETURN temp
```

- **Chamada** `id(e1,...,en)` em `transExpr`: traduzir os argumentos com
  `transArgs`, que dá o código **e** a lista dos temporários:

  ```
  id(exps) → (code, temps) = transArgs(exps, table)
             return code ++ [dest := CALL id(temps)]
  transArgs(e1,...,en, table) = t1..tn = newTemp() (n vezes)
             codei = transExpr(ei, table, ti)   (i = 1..n)
             return (code1 ++ ... ++ coden, [t1, ..., tn])
  ```

- **`return e;`** (em `transStm`): `t = newTemp()`;
  `transExpr(e, table, t) ++ [RETURN t]`.
- **Definição**: cada função traduz-se à parte e os temporários são
  locais a ela. `t0, t1, ...` ficam para os **parâmetros**, pela ordem;
  os seguintes para as variáveis locais e depois para os valores
  intermédios (`int foo(int x, int y, int z) { int a, b; ... }` dá
  `x ↦ t0, y ↦ t1, z ↦ t2, a ↦ t3, b ↦ t4` e intermédios a partir de
  `t5`). Constrói-se a tabela e traduz-se o corpo com `transStm`.

Os exemplos dos slides poupam as cópias quando uma expressão já é uma
variável (`RETURN t1` em vez de `t5 := t1; RETURN t5`); o esquema à letra
gera-as. Os dois são corretos.

```
int max(int x, int y) {             max(t0, t1) [
  if (x<y) return y;                  COND t0 < t1 ltrue lfalse
  else return x;                      LABEL ltrue
}                                     RETURN t1
                                      LABEL lfalse
                                      RETURN t0
                                    ]
```

::: {.exemplo title="--- return max(x, max(y,z)), pelo esquema à letra"}
`int max3(int x, int y, int z) { return max(x, max(y,z)); }`:
tabela `[x ↦ t0, y ↦ t1, z ↦ t2]`, próximo livre `t3`.

1. `return`: `t3` novo; `transExpr(max(x, max(y,z)), table, t3)`.
2. `transArgs([x, max(y,z)])`: `t4`, `t5` novos; `x` → `[t4 := t0]`.
3. `max(y,z)` com destino `t5`: `transArgs([y, z])` dá `t6`, `t7` e
   `[t6 := t1, t7 := t2]`; junta `[t5 := CALL max(t6, t7)]`.
4. Junta `[t3 := CALL max(t4, t5)]` e `[RETURN t3]`.

```
max3(t0, t1, t2) [
  t4 := t0
  t6 := t1
  t7 := t2
  t5 := CALL max(t6, t7)
  t3 := CALL max(t4, t5)
  RETURN t3
]
```

Sem as cópias: `t3 := CALL max(t1, t2); t4 := CALL max(t0, t3); RETURN t4`.
:::

::: {.pratica title="--- Funções (Folha lab. 5)"}
**Ex. 1(b)** `z = 3+f(x+y,x*y);` com a tabela da caixa anterior.

**Ex. 2(a)** Traduz a função (o `int i = 1;` é uma declaração seguida da
atribuição):

```c
int fact(int n) {
  int i = 1;  int r = 1;
  while (i <= n) { r = r*i; i = i+1; }
  return r;
}
```

**Ex. 2(b)** Traduz
`int fact(int n) { if (n > 1) return n * fact(n-1); else return 1; }`.

:::

::: {.pratica title="--- Funções nos exames (pergunta 4)"}
**Exames (pergunta 4, 20%).** Traduz para código de três endereços, pelo
esquema das aulas, e diz que temporário fica com cada variável. Numa
função Pascal o resultado é a variável com o nome da função; devolve-se
com `RETURN` no fim †.

**E24.4** (Exame 2024, C0)

```c
int power(int x, int n) {
  int r;
  r = 1;
  while (n>0) {
    if (n%2!=0) r = r*x;
    x = x*x;
    n = n/2;
  }
  return r;
}
```

**E23.4** (Exame 2023, Pascal-0)

```pascal
function collatz(n: integer) : integer;
begin
  collatz := 0;
  while n <> 1 do
  begin
    collatz := collatz+1;
    if n%2 = 0 then n := n/2
    else n := 3*n+1
  end;
end
```

**E23R.4** (Exame 2023, recurso, Pascal-0)

```pascal
function is_prime(n: integer) : boolean;
begin
  var k : integer;
  is_prime := false;
  k := 2;
  while k*k<=n do
  begin
    if n%k=0 then is_prime := true;
    k := k+1;
  end;
end
```

**E22.4** (Exame 2022, Tiger-0; o valor do `let` é o de `s`)

```
function sumsq(n: int): int =
  let var s := 0
      var i := 1
  in while i <= n do
       (if i%2==1 then s := s + i*i;
        i := i+1);
     s
```
:::

## Operadores lógicos

As condições ganham `&&`, `||` e `!`. Quase todas as linguagens usam
**avaliação em curto-circuito**: o segundo operando não se avalia se o
primeiro já decide o resultado. Assim, `if (k!=0 && n%k==0) {...}` é o
mesmo que `if (k!=0) { if (n%k==0) {...} }` (nunca divide por zero).
Também se passa a poder usar condições como expressões e vice-versa
(`c = a==0 || b==0; if (c) {...}`):

```
Exp  → num | id | Exp binop Exp | id(Exps) | true | false | Cond
Cond → Exp relop Exp | !Cond | Cond && Cond | Cond || Cond
     | true | false | Exp
```

Os valores lógicos são os inteiros **0** (falso) e **1** (verdade).

**Em `transExpr`** (condição usada como valor):

```
true  → [dest := 1]
false → [dest := 0]
cond  → L1, L2, L3 = newLabel() (3 vezes)
        return transCond(cond, table, L1, L2)
            ++ [LABEL L1, dest := 1, JUMP L3, LABEL L2, dest := 0, LABEL L3]
```

**Em `transCond`** (gera código que salta para `lt` ou para `lf`):

```
true      → [JUMP lt]
false     → [JUMP lf]
!c1       → transCond(c1, table, lf, lt)       -- troca as etiquetas
c1 && c2  → L = newLabel()
            return transCond(c1, table, L, lf) ++ [LABEL L]
                ++ transCond(c2, table, lt, lf)
c1 || c2  → L = newLabel()
            return transCond(c1, table, lt, L) ++ [LABEL L]
                ++ transCond(c2, table, lt, lf)
exp       → t = newTemp()
            return transExpr(exp, table, t) ++ [COND t != 0 lt lf]
```

- **`&&`**: se `c1` é falso, salta logo para `lf` (curto-circuito); se é
  verdade, continua em `L`, onde se testa `c2`.
- **`||`**: se `c1` é verdade, salta logo para `lt`; senão, testa `c2` em `L`.
- **`!`** não gera código: só troca os destinos.
- **expressão** como condição: é verdade se for diferente de 0.

O código intermédio **não tem operadores lógicos**: tudo vira saltos.
Tratá-los como os aritméticos obrigaria a avaliar sempre os dois lados.
`Cond` e `Exp` sobrepõem-se (a gramática é ambígua); a alternativa é uma
só categoria `Exp` com duas funções mutuamente recursivas,
`transExpr : (Exp, Table, Temp)` e `transCond : (Exp, Table, Label,
Label)`, usando a segunda nas condições de `if` e `while`.

::: {.exemplo title="--- if (a != 0 e b > a) b = b - a;, com [a → t0, b → t1]"}
1. `if` sem `else`: `L1`, `L2` novas; `transCond(c, L1, L2)`.
2. `&&`: `L3` nova; `transCond(a != 0, L3, L2)`: `t2`, `t3`;
   `[t2 := t0, t3 := 0, COND t2 != t3 L3 L2]`; depois `[LABEL L3]`.
3. `transCond(b > a, L1, L2)`: `t4`, `t5`;
   `[t4 := t1, t5 := t0, COND t4 > t5 L1 L2]`.
4. `[LABEL L1]`; `b = b - a` → `t6`, `t7`: `[t6 := t1, t7 := t0,
   t1 := t6 - t7]`; `[LABEL L2]`.

```
t2 := t0                  LABEL L1
t3 := 0                   t6 := t1
COND t2 != t3 L3 L2       t7 := t0
LABEL L3                  t1 := t6 - t7
t4 := t1                  LABEL L2
t5 := t0
COND t4 > t5 L1 L2
```

Com `a = 0`, o primeiro `COND` salta logo para `L2`: `b > a` nem se avalia.
:::

::: {.pratica title="--- Operadores lógicos (Folha lab. 5)"}
**Ex. 1(d)** `y = (x == 1) || (x == 2);` (condição usada como valor).

**Ex. 1(e)** `if (x<=y && !(x==y || x==1)) x=3; else x=5;`

**Ex. 3** Mostra que `transCond` gera o mesmo código para `!(p || q)` e
para `(!p) && (!q)` (leis de De Morgan). Pista: desenrola as duas com
`lt`, `lf` genéricas.
:::

## Arrays

```
Exp   → ... | id[Exp]
Stm   → ... | id[Exp] := Exp
Instr → ... | temp := M[Atom]      -- ler da memória
            | M[Atom] := temp      -- escrever na memória
```

A tabela de símbolos liga o nome do *array* ao seu **endereço base**. Com
elementos de 4 bytes, o elemento `i` está em `base + 4*i`. Uma função
auxiliar calcula esse endereço e devolve o código e o temporário onde ele
fica:

```
transIndex(id[e1], table) = base = lookup(id, table);  addr = newTemp()
    code1 = transExpr(e1, table, addr)
    return (code1 ++ [addr := addr * 4, addr := addr + base], addr)
transExpr:  id[e1]       → (code1, addr) = transIndex(id[e1], table)
                           return code1 ++ [dest := M[addr]]
transStm:   id[e1] := e2 → (code1, addr) = transIndex(id[e1], table)
                           t = newTemp()
                           code2 = transExpr(e2, table, t)
                           return code1 ++ code2 ++ [M[addr] := t]
```

A memória dos *arrays* também se tem de **reservar**: estática (global),
ou dinâmica, na pilha (Aula 13) ou no *heap*. A estática declara-se no
segmento de dados: `int my_array[10];` dá, em MIPS,
`.data` e `my_array: .space 40` (10 elementos × 4 bytes).

::: {.exemplo title="--- x[i] = 5, com [x → t0 (base), i → t1]"}
1. `transIndex(x[i])`: `addr = t2`; `transExpr(i, table, t2)` =
   `[t2 := t1]`; junta `[t2 := t2 * 4, t2 := t2 + t0]`.
2. `t3` novo; `transExpr(5, table, t3)` = `[t3 := 5]`.
3. Junta `[M[t2] := t3]`.

```
t2 := t1
t2 := t2 * 4
t2 := t2 + t0
t3 := 5
M[t2] := t3
```
:::

::: {.pratica title="--- Arrays (exercício inventado)"}
**Ex. R** Traduz `a[i] = a[i+1] + x;` com a tabela
`[a ↦ t0 (base), i ↦ t1, x ↦ t2]` (próximo livre `t3`). Pista: o `transIndex` do lado esquerdo
corre antes de `t = newTemp()`.
:::

# Aula 11 --- Implementação do código intermédio

## Representação das instruções

**Em Haskell**, um tipo algébrico com um construtor por forma de
instrução; os operadores são uma enumeração. Distingue-se o operando
temporário do constante (`MOVE`/`MOVEI`, `OP`/`OPI`), que no esquema era o
`Atom`:

```haskell
data Instr = MOVE Temp Temp               -- temp1 := temp2
           | MOVEI Temp Int               -- temp1 := num
           | OP BinOp Temp Temp Temp      -- temp1 := temp2 op temp3
           | OPI BinOp Temp Temp Int      -- temp1 := temp2 op num
           | LABEL Label
           | JUMP Label
           | COND Temp BinOp Temp Label Label
type Temp  = String
type Label = String
data BinOp = Plus | Minus | ... | Lt | Lteq | Eq | ...
```

**Em C** "simula-se" o tipo algébrico com uma estrutura de campos fixos:
um *opcode* por forma de instrução e os argumentos num tipo que cabe um
inteiro ou um apontador. Os campos que uma instrução não usa ficam a `0`
ou `NULL`; a maioria usa 2 ou 3 argumentos (o `COND` usa mais).

```c
#include <stdint.h>
typedef enum { MOVE, MOVEI, OP, OPI, LABEL, JUMP, COND } Opcode;
typedef intptr_t Addr;              // inteiro ou apontador
typedef struct { Opcode opcode;
                 Addr arg1, arg2, arg3, ...;  // argumentos
} Instr;
```

## Geração de código em C

As instruções acumulam-se num **vetor global**; o *instruction pointer*
(`IP`) marca a primeira posição livre e `emit2(opc,a1,a2)`,
`emit3(opc,a1,a2,a3)` escrevem aí e avançam-no. Como as chamadas
recursivas emitem o seu código pela ordem certa, **não há concatenação de
listas**: basta emitir a instrução final depois delas.

```c
void transExp(Exp exp, int dest) {
  switch (exp->kind) {
    case BINOP:
      t1 = newTemp();  t2 = newTemp();
      transExp(exp->binop.left, t1);               // lado esquerdo
      transExp(exp->binop.right, t2);              // lado direito
      emit3(opcode(exp->binop.op), dest, t1, t2);  // instrução final
      break;
    ...
  }
}
```

Os temporários e as etiquetas são inteiros, com **contadores globais**:

```c
int temp_count = 0, label_count = 0;
int newTemp()  { return temp_count++; }
int newLabel() { return label_count++; }
```

## Geração de código em Haskell

Não há variáveis globais, por isso os contadores têm de passar de função
em função. **1.ª solução: passá-los explicitamente**, como um par
`Supply` que entra e sai de cada função:

```haskell
type Supply = (Int, Int)     -- contadores de temporários e de etiquetas
newTemp :: Supply -> (Temp, Supply)
newTemp (temps, labels) = ("t" ++ show temps, (temps+1, labels))

transExpr :: Expr -> Table -> Temp -> Supply -> ([Instr], Supply)
transExpr (Num n) table dest supply = ([MOVEI dest n], supply)
transExpr (Op op e1 e2) table dest supply0
  = let (t1, supply1)    = newTemp supply0
        (t2, supply2)    = newTemp supply1
        (code1, supply3) = transExpr e1 table t1 supply2
        (code2, supply4) = transExpr e2 table t2 supply3
    in (code1 ++ code2 ++ [OP op dest t1 t2], supply4)
```

É trabalhoso e dado a erros: usar `supply1` onde devia ir `supply2`
**reutiliza um temporário** e gera código errado sem dar erro.

**2.ª solução: a mónada `State`** (`import Control.Monad.State`), que
passa o contador **implicitamente**. † `State s a` é, por dentro, uma
função `s -> (a, s)`: recebe o estado, devolve um resultado e o estado
novo. `get` lê o estado, `put` substitui-o, e a notação `do` encadeia os
passos passando o estado de um para o seguinte (é o encadeamento
`supply0 → supply1 → ...` acima, feito sem erros). O tipo muda para

```haskell
transExpr :: Expr -> Table -> Temp -> State Supply [Instr]
```

(um `Supply` inicial implícito na entrada e um final implícito na saída):

- nos **casos terminais** tira-se o contador e usa-se `return`:
  `transExpr (Num n) table dest = return [MOVEI dest n]`;
- nos **casos recursivos** tira-se o contador e troca-se o `let` por `do`:

```haskell
transExpr (Op op e1 e2) table dest
  = do t1 <- newTemp
       t2 <- newTemp
       code1 <- transExpr e1 table t1
       code2 <- transExpr e2 table t2
       return (code1 ++ code2 ++ [OP op dest t1 t2])

newTemp :: State Supply Temp
newTemp = do (temps, labels) <- get
             put (temps+1, labels)
             return ("t" ++ show temps)
newLabel :: State Supply Label
newLabel = do (temps, labels) <- get
              put (temps, labels+1)
              return ("L" ++ show labels)
```

Corre-se com o valor inicial dos contadores: `runState m s0` devolve o
par (resultado, estado final); `evalState m s0` só o resultado.

::: {.exemplo title="--- runState de 3*(4+5) com destino r"}
`runState (transExpr (Op Mult (Num 3) (Op Plus (Num 4) (Num 5))) Map.empty "r") (0,0)`

| Passo | Estado antes | Faz | Código |
|:--|:-:|:--|:--|
| `newTemp` | (0,0) | `t1 = "t0"` | |
| `newTemp` | (1,0) | `t2 = "t1"` | |
| `Num 3` em `t0` | (2,0) | `return` | `MOVEI "t0" 3` |
| `Op Plus` em `t1`: `newTemp`, `newTemp` | (2,0) | `"t2"`, `"t3"` | |
| `Num 4` em `t2`, `Num 5` em `t3` | (4,0) | `return` | `MOVEI "t2" 4`, `MOVEI "t3" 5` |
| fim do `Op Plus` | (4,0) | | `OP Plus "t1" "t2" "t3"` |
| fim do `Op Mult` | (4,0) | | `OP Mult "r" "t0" "t1"` |

Resultado: `([MOVEI "t0" 3, MOVEI "t2" 4, MOVEI "t3" 5, OP Plus "t1" "t2"
"t3", OP Mult "r" "t0" "t1"], (4,0))`; o `evalState` dá só a lista.
:::

::: {.pratica title="--- Gerador de código intermédio (Ficha 5, C ou Haskell)"}
`Praticas/Semana_5/ficha_5_codigo_intermedio_{C,Haskell}.pdf`, com as
expressões aritméticas do TP1 (sem a ficha, define um `Expr` mínimo).

**Ficha 5, Ex. 2** Define o tipo das instruções
`VAR := atom | VAR := atom binop atom` (`atom → VAR | NUMBER`,
`binop → + - / *`) e uma função que imprime uma lista delas.

**Ficha 5, Ex. 3** Escreve `compileExpr`, que devolve o código **e** o
temporário do resultado (`x - 2*5` dá `t1 := x; t2 := 2; t3 := 5;
t4 := t2 * t3; t5 := t1 - t4`, resultado em `t5`).

**Ficha 5, Ex. 5** Acrescenta `GOTO`, `IF VAR relop atom THEN l1 ELSE
l2` e `LAB`, e escreve `compileBool` (com `&&`, `||`, `!`) e
`compileCmd` (atribuição, `if`, `if/else`, `while`, sequência).
:::

# Aula 12 --- Geração de código máquina

## Código máquina simbólico e MIPS

O **código máquina simbólico** (*assembly*) é a forma textual do código
máquina: mais legível, com etiquetas simbólicas para endereços e
constantes. Um **assemblador** transforma-o no executável.

**MIPS**: arquitetura RISC com 32 registos inteiros de 32 bits, conjunto
de instruções *load/store* (só `lw`/`sw` mexem na memória), instruções de
tamanho fixo (32 bits) e operações entre 3 registos ou entre registos e
uma constante (*immediate*).

| Registo | Nome | Uso |
|:--|:--|:--------|
| `$0` | `$zero` | sempre zero |
| `$1` | `$at` | temporário do assemblador |
| `$2`--`$3` | `$v0`--`$v1` | valores de retorno |
| `$4`--`$7` | `$a0`--`$a3` | argumentos |
| `$8`--`$25` | `$t0`--`$t7`, `$s0`--`$s7`, `$t8`--`$t9` | temporários |
| `$26`--`$27` | | reservados ao *kernel* |
| `$28`, `$29`, `$30`, `$31` | `$gp`, `$sp`, `$fp`, `$ra` | *global*, *stack*, *frame pointer*; endereço de retorno |

† As instruções que se usam nos exercícios (`off(r)` é o endereço
`r + off`):

| Instrução | Faz |
|:--|:--------|
| `lw rt, off(rs)` / `sw rt, off(rs)` | `rt := M[rs+off]` / `M[rs+off] := rt` |
| `li rd, k` / `la rd, etiq` / `move rd, rs` | `rd := k` / endereço de `etiq` / `rd := rs` |
| `add rd, rs, rt` / `addi rd, rs, k` | `rd := rs + rt` / `rd := rs + k` (`sub`, `mul` como `add`) |
| `sll rd, rs, k` / `slt rd, rs, rt` | `rd := rs · 2^k` / `rd := 1` se `rs < rt`, senão `0` |
| `beq rs, rt, L` / `bne rs, rt, L` | salta para `L` se `rs = rt` / `rs ≠ rt` |
| `j L` / `jal L` / `jr rs` | salta / salta e guarda o regresso em `$ra` / salta para o endereço em `rs` |
| `syscall` | serviço `$v0` (1: imprimir `$a0`; 5: ler inteiro para `$v0`; 10: terminar) |

```
.data                       # dados
val:    .word 10, -14, 30   # array de constantes
str:    .asciiz "Hello!"    # string terminada em zero
_heap_: .space 10000        # reservar 10k bytes
.text                       # instruções
.global main                # main é visível do exterior
        la   $gp, _heap_    # $28 = _heap_
        jal  main           # chamar main ($31 = regresso)
_stop_: li   $2, 10         # syscall 10: exit
        syscall
main:   la   $8, val        # $8 = val
        lw   $9, 4($8)      # $9 = val[1] = -14
        addi $9, $9, 4      # $9 = -10
        sw   $9, 8($8)      # val[2] = -10
        jr   $ra            # regressar
```

## Do código intermédio ao código máquina

O código máquina difere do intermédio em cinco pontos:

1. tem um número **finito de registos** (Aula 14);
2. não tem `CALL`: faz-se com registos e a pilha (Aula 13);
3. os saltos condicionais têm **um só destino**;
4. pode ser preciso fazer a **comparação à parte** do salto;
5. as arquiteturas RISC só aceitam **constantes pequenas**.

**Saltos com dois destinos (3).** `COND c lt lf` traduz-se em
`branch_if_c lt` seguido de `j lf`. Se a instrução seguinte for
`LABEL lt`, poupa-se um salto: `branch_if_not_c lf` e depois `lt:` (a
etiqueta fica, porque outra instrução pode saltar para ela). Se a
seguinte for `LABEL lf`, basta `branch_if_c lt`.

**Comparações (4).** Em MIPS, `=` e `≠` são diretas (`beq`, `bne`); `<`,
`>`, ... calculam primeiro a condição num registo (`slt`, `sgt`, ...) e
depois saltam. Em ARM e x86, as operações aritméticas marcam *flags*
(zero, negativo, *overflow*, *carry*) que os saltos consultam.

```
beq $t1, $t2, ltrue        # =: salta se $t1 == $t2
slt $1, $t1, $t2           # <: $1 = ($t1 < $t2)
bne $1, $zero, ltrue       #    salta se $1 != 0
```

**Constantes (5).** MIPS só tem constantes de 16 bits (ARM, de 8 bits
deslocáveis). Uma maior parte-se em várias instruções: `lui` carrega 16
bits na metade de cima de um registo e `ori` junta a de baixo.
`t0 := 0x87fe00` dá `lui $1, 0x87` (`$1 = 0x870000`) e
`ori $t0, $1, 0xfe00` (`$t0 = 0x87fe00`).

**Pseudo-instruções.** O assemblador MIPS aceita instruções que não
existem no *hardware* e traduz cada uma numa sequência curta; facilitam
a geração de código:

| Pseudo-instrução | Tradução |
|:--|:--|
| `move $t1, $t2` | `addu $t1, $zero, $t2` |
| `li $t0, 0x87fe00` | `lui $1, 0x87`; `ori $t0, $1, 0xfe00` |
| `blt $t0, $t1, L` | `slt $1, $t0, $t1`; `bne $1, $zero, L` |

(Também `bgt`, `ble`, `bge`.)

## Padrões de instruções

Traduzem-se **padrões** de instruções intermédias em instruções MIPS
(`*` = pseudo-instrução):

| Código intermédio | MIPS |
|:--|:--|
| `COND rs = rt lt lf` + `LABEL lf` | `beq rs, rt, lt` + `lf:` |
| `COND rs = rt lt lf` + `LABEL lt` | `bne rs, rt, lf` + `lt:` |
| `COND rs = rt lt lf` | `beq rs, rt, lt` + `j lf` |
| `COND rs < rt lt lf` + `LABEL lf` | `blt* rs, rt, lt` + `lf:` |
| `COND rs < rt lt lf` + `LABEL lt` | `bge* rs, rt, lf` + `lt:` |
| `COND rs < rt lt lf` | `blt* rs, rt, lt` + `j lf` |
| `LABEL l` / `JUMP l` | `l:` / `j l` |
| `rd := rs + rt` / `rd := rs + k` | `add rd, rs, rt` / `addi rd, rs, k` |
| `rd := rs * rt` | `mul rd, rs, rt` |
| `rd := rt` / `rd := k` | `move rd, rt` / `li rd, k` |
| `rt := M[rs]` / `M[rs] := rt` | `lw rt, 0(rs)` / `sw rt, 0(rs)` |

Tem de haver padrão para **todas** as formas do código intermédio (as
outras operações aritméticas e relações seguem o mesmo modelo: `≤` usa
`ble`/`bgt`, ...). Uma sequência traduz-se com um algoritmo **guloso**:
(1) traduzir o **maior** padrão que encaixa no início do código;
(2) repetir para o resto. A alternativa é dar um custo a cada instrução
máquina e escolher o encaixe de custo mínimo por programação dinâmica; o
guloso é mais simples e funciona bem em RISC.

::: {.exemplo title="--- max, padrão a padrão"}
| Código intermédio | Padrão usado | MIPS |
|:--|:--|:--|
| `LABEL max` | `LABEL l` | `max:` |
| `COND t1<t2 label1 label2` + `LABEL label1` | `<` seguido de `LABEL lt` | `bge $t1, $t2, label2` + `label1:` |
| `t3 := t2` | `rd := rt` | `move $t3, $t2` |
| `JUMP label3` | `JUMP l` | `j label3` |
| `LABEL label2` | `LABEL l` | `label2:` |
| `t3 := t1` | `rd := rt` | `move $t3, $t1` |
| `LABEL label3` | `LABEL l` | `label3:` |

O `COND` encaixou no padrão de **duas** instruções (o maior), por isso
não precisou de `j`.
:::

**Índices de *arrays*.** Multiplicar por uma potência de 2 é um
deslocamento à esquerda (mais rápido): `rd := rs * 2^k` traduz-se por
`sll rd, rs, k` (`t1 := t1 * 8` dá `sll $t1, $t1, 3`).

::: {.exemplo title="--- x[i] = 5 em MIPS (código da Aula 10)"}
| Código intermédio | MIPS |
|:--|:--|
| `t2 := t1` | `move $t2, $t1` |
| `t2 := t2 * 4` | `sll $t2, $t2, 2` (4 = 2²) |
| `t2 := t2 + t0` | `add $t2, $t2, $t0` |
| `t3 := 5` | `li $t3, 5` |
| `M[t2] := t3` | `sw $t3, 0($t2)` |
:::

**Instruções complexas.** Muitas arquiteturas juntam várias operações
numa instrução (*load/store* que calculam o endereço, somas com
deslocamentos, transferir vários registos de uma vez), por isso várias
instruções intermédias podem dar **uma** instrução máquina:
`t2 := t1 + 8; t3 := M[t2]` dá `lw $t3, 8($t1)`, mas **só se `t2` não
for usado depois** (senão perdia-se o seu valor). Isso sabe-se com a
análise de *liveness* (Aula 14).

## Temporários e registos

Os padrões assumem que cada temporário **é** um registo. Atribuir
registos a temporários de forma ótima é uma análise à parte (alocação de
registos, Aula 14). Uma alternativa mais simples, que chega para o
projeto (o MIPS tem bastantes registos), é:

- **reutilizar temporários** durante a geração do código intermédio;
- dar a cada temporário um registo MIPS diferente.

Pode não compilar expressões muito longas. O esquema cria sempre
temporários para as subexpressões, mas depois de usados já não fazem
falta: `popTemp(k)` decrementa o contador e liberta os `k` últimos.

```
e1 binop e2 → t1 = newTemp();  t2 = newTemp()
              code1 = transExp(e1, table, t1)
              code2 = transExp(e2, table, t2)
              popTemp(2)                      -- t1, t2 já não fazem falta
              return code1 ++ code2 ++ [dest := t1 binop t2]
```

```c
int temp_count = 0;
int  newTemp()       { return temp_count++; }
void popTemp(int k)  { temp_count -= k; }
```

O número de temporários de uma função passa a ser a **profundidade
máxima** das expressões, e não o número de instruções.

::: {.exemplo title="--- int f(int x, int y) { return 3*x + 2*y; }"}
Os parâmetros ficam em `a0`, `a1`; o contador começa em 0.

1. `return`: `t0 = newTemp()` (contador 1).
2. `+` com destino `t0`: `t1`, `t2` (contador 3).
3. `3*x` com destino `t1`: `t3`, `t4` (contador 5); `[t3 := 3, t4 := a0]`;
   `popTemp(2)` (contador 3); `[t1 := t3 * t4]`.
4. `2*y` com destino `t2`: outra vez `t3`, `t4` (contador 5);
   `[t3 := 2, t4 := a1]`; `popTemp(2)` (3); `[t2 := t3 * t4]`.
5. `popTemp(2)` (contador 1); `[t0 := t1 + t2]`; `[RETURN t0]`.

```
f(a0, a1) [
  t3 := 3
  t4 := a0
  t1 := t3 * t4
  t3 := 2
  t4 := a1
  t2 := t3 * t4
  t0 := t1 + t2
  RETURN t0
]
```

Só se usam `t0`--`t4`, que vão para `$t0`--`$t4`.
:::

::: {.pratica title="--- Código MIPS (exercício inventado e Ficha 5)"}
**Ex. S** Traduz para MIPS, com os padrões e `tN ↦ $tN`, o código do
`fact` iterativo (Ex. 2, alínea a) (de `t1 := 1` até `RETURN t9`). Assume
`n` em `$t0` e traduz `RETURN t9` por `move $v0, $t9` e `jr $ra`.
Pista: o `COND ... <= ...` vem seguido do `LABEL` do ramo verdadeiro.

**Ficha 5, Ex. 4** Escreve `printMIPS`, que escreve num ficheiro o MIPS
da lista de instruções (testa no simulador MARS).
:::

# Aula 13 --- Geração de código para funções

## Pilha de execução e convenções de chamada

`r := CALL f(t1,...,tn)` e `RETURN t` não dizem **como** se transfere o
controlo nem como passam os parâmetros. Isso faz-se com a **pilha de
execução**, que liga quem chama (*caller*) à função chamada (*callee*) e
guarda:

- o endereço para onde voltar no fim;
- o conteúdo dos registos antes da chamada, para os repor depois;
- possivelmente os parâmetros e o valor de retorno;
- as variáveis locais que não cabem em registos (por exemplo, *arrays*).

A pilha **cresce para endereços mais baixos**; `$sp` (*stack pointer*)
aponta para o topo e tudo abaixo dele está livre. Cada chamada reserva um
bloco contíguo, o **registo de ativação** (*frame*), cujo início é
apontado por `$fp` (*frame pointer*); no fim da função o bloco sai da
pilha (o último a entrar é o primeiro a sair).

Uma **convenção de chamada** fixa como se passam argumentos e
resultados. Não é ditada pelo processador, mas por cada arquitetura ou
sistema operativo, e permite juntar código de compiladores e linguagens
diferentes (uma linguagem pode usar a sua própria, se lhe convier).

- **Caller --- sequência de chamada**: (possivelmente) guardar registos
  temporários na pilha; pôr os argumentos na pilha ou em registos;
  guardar o endereço de retorno; saltar para o *callee*; repor os
  registos guardados.
- **Callee --- prelúdio**: atualizar `$sp`/`$fp`, tirar os argumentos da
  pilha para registos e (possivelmente) guardar registos. **Epílogo**:
  repor os registos, pôr o valor de retorno (em registo ou na pilha) e
  voltar ao *caller*. `RETURN` só põe o resultado no registo certo e
  salta para o epílogo.

Se `g` chama `f`, quem guarda os registos? **Caller-saved**: `g` guarda
os registos com variáveis **vivas** antes de chamar `f`.
**Callee-saved**: `f` guarda os registos que **modifica**, e repõe-nos
antes de voltar. Pode haver uma estratégia mista (uns registos de cada
tipo).

Passar tudo pela pilha obriga a muitas transferências entre registos e
memória (lentas). Por isso as convenções passam os primeiros 4--8
argumentos num subconjunto de registos *caller-saved* (o resto vai na
pilha), o resultado em registos e, muitas vezes, o endereço de retorno
também num registo.

::: {.definicao title="--- Convenção de chamada MIPS"}
- `$a0`--`$a3`: os primeiros 4 argumentos (os restantes na pilha);
  `$v0`--`$v1`: o resultado; `$ra`: o endereço de retorno.
- `$t0`--`$t9` são **caller-saved** (o *callee* pode escrevê-los);
  `$s0`--`$s7` são **callee-saved** (se o *callee* os usar, guarda-os na
  pilha e repõe-nos).

**Simplificação da cadeira:** **todos** os argumentos vão na pilha (e o
*callee* pode usar `$a0`--`$a3` como temporários).
:::

## Registo de ativação

| Endereço | Conteúdo |
|:--|:--|
| `4(n-1)($fp)` | argumento *n* |
| ... | ... |
| `4($fp)` | argumento 2 |
| `0($fp)` ← `$fp` | argumento 1 |
| `-4($fp)` | `$fp` anterior |
| `-8($fp)` | `$ra` anterior |
| `-12($fp)`, `-16($fp)`, ... | registos guardados, variáveis locais e temporários |
| ← `$sp` | (topo; abaixo está livre) |

Argumentos com deslocamentos **não negativos** a partir de `$fp`; o resto
com deslocamentos **negativos**.

**Sequência de chamada** de `t := CALL F(r1,...,rn)` (`k = 4n`):

```
        ...                  # guardar $t0-$t9 (os que estão vivos)
sw      rn, -4($sp)          # argumento n
sw      rn-1, -8($sp)        # argumento n-1
...
sw      r1, -k($sp)          # argumento 1
addiu   $sp, $sp, -k         # crescer a pilha: arg 1 fica em 0($sp)
jal     labelF               # saltar; $ra = instrução seguinte
addiu   $sp, $sp, k          # encolher a pilha
        ...                  # repor $t0-$t9
move    t, $v0               # guardar o resultado
```

**Prelúdio** da definição `F(...) [ ... ]` e **epílogo** (o `RETURN r`):

```
labelF:                      # etiqueta de entrada
sw      $fp, -4($sp)         # guardar o $fp antigo
sw      $ra, -8($sp)         # guardar o endereço de retorno
move    $fp, $sp             # novo $fp: aponta para o argumento 1
addiu   $sp, $sp, -n         # espaço para $fp, $ra, registos e locais
        ...                  # guardar $s0-$s7 (se forem usados)
        ...                  # código da função
move    $v0, r               # RETURN r: pôr o resultado
returnF:
        ...                  # repor $s0-$s7
move    $sp, $fp             # repor o stack pointer
lw      $ra, -8($sp)         # repor o endereço de retorno
lw      $fp, -4($sp)         # repor o frame pointer
jr      $ra                  # voltar
```

Com vários `RETURN`, cada um faz `move $v0, r` e `j returnF`: o epílogo
partilha-se.

::: {.exemplo title="--- int add(int x, int y) { return x+y+3; }, com add(2, 5)"}
O código, com `n = 8` (só `$fp` e `$ra` no registo de ativação):

```
add:  sw    $fp, -4($sp)     # prelúdio
      sw    $ra, -8($sp)
      move  $fp, $sp
      addiu $sp, $sp, -8
      lw    $a0, 0($fp)      # $a0 := x
      lw    $a1, 4($fp)      # $a1 := y
      add   $t0, $a0, $a1    # $t0 := $a0 + $a1
      addi  $t0, $t0, 3      # $t0 := $t0 + 3
      move  $v0, $t0         # RETURN $t0
      move  $sp, $fp         # epílogo
      lw    $ra, -8($sp)
      lw    $fp, -4($sp)
      jr    $ra
```

A correr, com `$sp = 1000` no *caller* antes da chamada:

1. *Caller*: `sw 5, 996` (arg 2), `sw 2, 992` (arg 1); `$sp = 992`;
   `jal add`.
2. Prelúdio: `M[988] := $fp` antigo, `M[984] := $ra`; `$fp = 992`;
   `$sp = 984`.
3. `$a0 = M[992] = 2`, `$a1 = M[996] = 5`; `$t0 = 7`, depois `10`;
   `$v0 = 10`.
4. Epílogo: `$sp = 992`; `$ra = M[984]`, `$fp = M[988]`; `jr $ra`.
5. *Caller*: `$sp = 992 + 8 = 1000` (como antes); `t := $v0 = 10`.
:::

## Extras: biblioteca, otimizações e *arrays* locais

**Funções de biblioteca** usam a convenção normal, mas podem ser escritas
diretamente em *assembly*; as de I/O usam *syscalls*:

```
print_int:  li $v0, 1         # syscall 1
            lw $a0, 0($sp)    # argumento da pilha
            syscall
            jr $ra
read_int:   li $v0, 5         # syscall 5: resultado em $v0
            syscall
            jr $ra
```

**Otimizações de chamada.** O *caller* só guarda os registos cujos
valores ainda vão ser precisos (*liveness*, Aula 14). O *callee* só
guarda `$ra` se chamar outras funções e, se não precisar de espaço na
pilha, pode **nem criar o registo de ativação**. O `add` não chama
ninguém e só usa temporários, por isso fica com 6 instruções (os
argumentos leem-se de `$sp`, porque não há `$fp` novo):

```
add:  lw   $a0, 0($sp)
      lw   $a1, 4($sp)
      add  $t0, $a0, $a1
      addi $t0, $t0, 3
      move $v0, $t0
      jr   $ra
```

**Arrays locais** reservam-se no registo de ativação. `int x[5];`:
`addiu $sp, $sp, -20` (5 × 4 bytes) e `move $t1, $sp`; `x[k]` fica em
`4k($t1)`. Com tamanho dinâmico, `int x[n];` (`n` em `$a0`):
`sll $t0, $a0, 2` (`4n`), `sub $sp, $sp, $t0`, `move $t1, $sp`. O
registo de ativação desaparece no retorno, por isso um *array* local
**não sobrevive** à função: `int[] f(...) { int x[5]; ... return x; }`
devolve um apontador para memória já libertada (*dangling pointer*).

::: {.pratica title="--- Chamadas em MIPS (exercício inventado)"}
**Ex. T** Traduz para MIPS, com a convenção da cadeira (argumentos na
pilha), a versão sem cópias de `max3` da Aula 10
(`t3 := CALL max(t1, t2); t4 := CALL max(t0, t3); RETURN t4`), com
prelúdio e epílogo. Que registo tem de ser guardado à volta da
primeira chamada, e porquê? Pista: o `max` também usa `$t0` e `$t1`.
:::

# Aula 14 --- Análise de *liveness* e alocação de registos

## O problema

Um programa pode usar quantas variáveis quiser, mas o processador tem
poucos registos (x86: 8, ARM: 16, MIPS: 31). Solução: **reutilizar o
mesmo registo** para várias variáveis sempre que possível e, se não
chegarem, **guardar variáveis na memória** (*spilling*).

- **Onde**: no código intermédio (independente da arquitetura,
  parametrizado pelo número *K* de registos, mas menos preciso, porque a
  tradução para máquina pode tirar ou pôr temporários) ou no código
  máquina (mais preciso, mas refeito para cada arquitetura). A cadeira
  faz no **código intermédio**; as técnicas são as mesmas.
- **Âmbito**: por bloco sequencial (simples, mas guarda as variáveis na
  memória a cada salto), por **função** (mantém-nas em registos nos
  saltos; guarda-as antes das chamadas; é o mais comum e o da cadeira) ou
  pelo programa todo (otimiza entre funções, mas é bem mais complexo).

Em `a := 1; c := a + 1; a := c + 3; a := a + 2`, `a` e `c` **nunca são
precisas ao mesmo tempo**, por isso podem partilhar um registo:
`r := 1; r := r + 1; r := r + 3; r := r + 2` calcula o mesmo.

## Análise de *liveness*

::: {.definicao title="--- Variável viva"}
Uma variável está **viva** num ponto do programa se o valor que tem
nesse ponto **pode vir a ser usado** no futuro. Duas variáveis podem
partilhar um registo se nunca estão vivas ao mesmo tempo (afinado mais
abaixo pela interferência).
:::

O corpo da função vê-se como um **grafo de controlo de fluxo**: um nó
por instrução e um arco $i \to j$ se $j$ pode executar logo a seguir a
$i$. Quase todas as instruções têm um sucessor; um salto condicional tem
dois, e `RETURN` ou a última instrução não têm nenhum.

**Regras** (para cada instrução $i$ e variável $x$):

1. se $i$ **usa** o valor de $x$, $x$ está viva à entrada de $i$;
2. se $i$ **atribui** a $x$ (e a regra 1 não se aplica), $x$ está morta
   à entrada de $i$;
3. se $x$ está viva à saída de $i$ (e a regra 2 não se aplica), está
   viva à entrada;
4. $x$ está viva à saída de $i$ se e só se está viva à entrada de
   **algum** sucessor de $i$.

Os conjuntos, com as instruções numeradas de 1 a $n$:

| Conjunto | O que é |
|:-:|:--------|
| $succ[i]$ | instruções que podem executar logo depois de $i$ |
| $gen[i]$ | variáveis cujo valor $i$ **usa** |
| $kill[i]$ | variáveis que $i$ **escreve** |
| $in[i]$, $out[i]$ | variáveis vivas à entrada / à saída de $i$ |

$succ$, $gen$ e $kill$ leem-se do programa; o objetivo é calcular $in$ e
$out$. $succ[i] = \{i+1\}$, exceto: `JUMP l` → a instrução `LABEL l`;
`COND c l1 l2` → as duas instruções `LABEL l1` e `LABEL l2`; `RETURN` ou
a última instrução (se não for `JUMP` nem `COND`) → $\emptyset$.

| Instrução $i$ | $gen[i]$ | $kill[i]$ |
|:--|:-:|:-:|
| `LABEL l`, `JUMP l` | $\emptyset$ | $\emptyset$ |
| `x := y` | $\{y\}$ | $\{x\}$ |
| `x := k` | $\emptyset$ | $\{x\}$ |
| `x := y binop z` | $\{y, z\}$ | $\{x\}$ |
| `x := y binop k` | $\{y\}$ | $\{x\}$ |
| `x := M[y]` | $\{y\}$ | $\{x\}$ |
| `M[x] := y` | $\{x, y\}$ | $\emptyset$ |
| `COND x relop y lt lf` | $\{x, y\}$ | $\emptyset$ |
| `x := CALL f(args)` | args | $\{x\}$ |
| `RETURN x` | $\{x\}$ | $\emptyset$ |

::: {.definicao title="--- Equações de fluxo de liveness"}
$$in[i] = gen[i] \cup (out[i] \setminus kill[i]) \qquad\qquad out[i] = \bigcup_{j \in succ[i]} in[j]$$

A primeira junta as regras 1--3; a segunda é a regra 4. São recursivas
(o ciclo faz $out[i]$ depender de $in$ mais à frente), por isso
resolvem-se **por iteração**:

1. começar com $in[i] = out[i] = \emptyset$ para todo $i$;
2. recalcular todos com as equações;
3. repetir até **nenhum** conjunto mudar.

Converge seja qual for a ordem, mas mais depressa **de trás para a
frente**: $out[n], in[n], out[n-1], in[n-1], \dots, out[1], in[1]$ (a
informação corre para trás).
:::

::: {.exemplo title="--- Liveness de um ciclo: conjuntos e 1.ª iteração"}
| $i$ | Instrução | $succ$ | $gen$ | $kill$ |
|:-:|:--|:-:|:-:|:-:|
| 1 | `a := 0` | 2 | | a |
| 2 | `LABEL L1` | 3 | | |
| 3 | `b := a + 1` | 4 | a | b |
| 4 | `c := c + b` | 5 | b, c | c |
| 5 | `a := b * 2` | 6 | b | a |
| 6 | `COND a < N L1 L2` | 2, 7 | a | |
| 7 | `LABEL L2` | 8 | | |
| 8 | `RETURN c` | | c | |

(`N` é uma constante.) **Iteração 1**, de trás para a frente:

- $out[8] = \emptyset$; $in[8] = \{c\}$.
- $out[7] = in[8] = \{c\}$; $in[7] = \{c\}$.
- $out[6] = in[2] \cup in[7] = \emptyset \cup \{c\} = \{c\}$ ($in[2]$
  ainda é $\emptyset$); $in[6] = \{a\} \cup \{c\} = \{a, c\}$.
- $out[5] = \{a, c\}$; $in[5] = \{b\} \cup (\{a,c\} \setminus \{a\}) = \{b, c\}$.
- $out[4] = \{b, c\}$; $in[4] = \{b,c\} \cup (\{b,c\} \setminus \{c\}) = \{b, c\}$.
- $out[3] = \{b, c\}$; $in[3] = \{a\} \cup (\{b,c\} \setminus \{b\}) = \{a, c\}$.
- $out[2] = in[3] = \{a, c\}$; $in[2] = \{a, c\}$.
- $out[1] = \{a, c\}$; $in[1] = \{a,c\} \setminus \{a\} = \{c\}$.
:::

::: {.exemplo title="--- Liveness de um ciclo: iterações 2 e 3"}
**Iteração 2**: só muda $out[6] = in[2] \cup in[7] = \{a,c\} \cup \{c\}
= \{a, c\}$ ($in[6]$ fica $\{a,c\}$). **Iteração 3**: nada muda; parou.

| $i$ | $in$ (it. 1) | $out$ (it. 1) | $in$ (final) | $out$ (final) |
|:-:|:-:|:-:|:-:|:-:|
| 1 | c | a, c | c | a, c |
| 2 | a, c | a, c | a, c | a, c |
| 3 | a, c | b, c | a, c | b, c |
| 4 | b, c | b, c | b, c | b, c |
| 5 | b, c | a, c | b, c | a, c |
| 6 | a, c | c | a, c | **a, c** |
| 7 | c | c | c | c |
| 8 | c | | c | |

![](figuras/cfg_liveness.pdf){height=7cm}

*Variáveis vivas em cada arco (sem as etiquetas).*

- `a` e `b` **nunca** estão vivas ao mesmo tempo: podem partilhar um
  registo.
- `c` está viva **à entrada**: ou é um parâmetro, ou é uma variável
  local usada sem inicialização (um erro).
:::

::: {.pratica title="--- Liveness (exercício inventado)"}
**Ex. U** O `fact` iterativo, já com nomes de variáveis (`n` é o
parâmetro):

```
1 i := 1            6 r := r * i
2 r := 1            7 i := i + 1
3 LABEL L1          8 JUMP L1
4 COND i <= n L2 L3 9 LABEL L3
5 LABEL L2         10 RETURN r
```

**(a)** Escreve $succ$, $gen$ e $kill$ de cada instrução.

**(b)** Calcula $in$ e $out$ por iteração, de trás para a frente, até
estabilizar. Quantas iterações são precisas?
:::

## Interferência e coloração

::: {.definicao title="--- Interferência"}
$x$ **interfere** com $y$ se $x \neq y$ e existe uma instrução $i$ com
$x \in kill[i]$, $y \in out[i]$, e $i$ **não** é `x := y`. Duas
variáveis podem partilhar um registo **se e só se não interferem**.
:::

Não é exatamente "estarem vivas ao mesmo tempo":

- depois de `x := y`, mesmo com $x, y \in out[i]$, podem partilhar o
  registo, porque têm o **mesmo valor**;
- mesmo que $x$ **não** esteja viva depois de $i$ ($x \notin out[i]$), se
  $i$ escreve $x$, essa escrita **estragaria** qualquer $y \in out[i]$
  que estivesse no mesmo registo.

As interferências formam um **grafo não dirigido** (nós = variáveis,
arestas = interferências). Alocar registos é dar a cada variável um
número $1..K$, com vizinhos diferentes e $K \le$ registos disponíveis: é
**colorir o grafo com K cores**. É um problema NP-completo; uma
heurística que funciona bem é tirar primeiro os nós com **menos de K
vizinhos** (pinta-se cada um no fim, porque há sempre uma cor livre para
ele) e resolver recursivamente o resto.

::: {.exemplo title="--- Fibonacci: liveness"}
`fib(n)` (`n` é o parâmetro):

| $i$ | Instrução | $succ$ | $gen$ | $kill$ | $in$ | $out$ |
|:-:|:--|:-:|:-:|:-:|:-:|:-:|
| 1 | `a := 0` | 2 | | a | n | a, n |
| 2 | `b := 1` | 3 | | b | a, n | a, b, n |
| 3 | `z := 0` | 4 | | z | a, b, n | a, b, n, z |
| 4 | `LABEL loop` | 5 | | | a, b, n, z | a, b, n, z |
| 5 | `COND n == z end body` | 6, 13 | n, z | | a, b, n, z | a, b, n |
| 6 | `LABEL body` | 7 | | | a, b, n | a, b, n |
| 7 | `t := a + b` | 8 | a, b | t | a, b, n | b, n, t |
| 8 | `a := b` | 9 | b | a | b, n, t | a, n, t |
| 9 | `b := t` | 10 | t | b | a, n, t | a, b, n |
| 10 | `n := n - 1` | 11 | n | n | a, b, n | a, b, n |
| 11 | `z := 0` | 12 | | z | a, b, n | a, b, n, z |
| 12 | `JUMP loop` | 4 | | | a, b, n, z | a, b, n, z |
| 13 | `LABEL end` | 14 | | | a | a |
| 14 | `RETURN a` | | a | | a | |

São os valores finais. Na iteração 1, as linhas 8--12 ficam mais
pequenas, porque o arco de volta $12 \to 4$ ainda não trouxe nada
($in[4]$ era $\emptyset$ quando se calculou $out[12]$); a 2 dá a tabela,
a 3 confirma.
:::

::: {.exemplo title="--- Fibonacci: interferência e 4 cores"}
Para cada instrução que escreve ($kill$), a variável escrita contra o
seu $out$:

| $i$ | Escreve | Interfere com | Porquê |
|:-:|:-:|:--|:--------|
| 1 | a | n | $out = \{a, n\}$ |
| 2 | b | a, n | |
| 3 | z | a, b, n | |
| 7 | t | b, n | |
| 8 | a | n, t | `a := b`: `b` não conta |
| 9 | b | a, n | |
| 10 | n | a, b | |
| 11 | z | a, b, n | |

![](figuras/interf_fib.pdf){width=28%}

**K = 4**: `z` e `t` têm 3 vizinhos (< 4), por isso ficam para o fim.
Sobram `a`, `b`, `n`, ligados entre si: cores 1, 2, 3. Depois `z` e
`t`, cujos vizinhos são `a`, `b`, `n`, levam a cor 4 (não se tocam, por
isso podem ter a mesma).
:::

::: {.pratica title="--- Interferência (exercício inventado)"}
**Ex. V** Com o resultado do Ex. U, escreve a tabela das interferências
e o grafo. Colore-o com 3 cores. Há alguma interferência que não venha de
as variáveis estarem vivas ao mesmo tempo?

:::

::: {.pratica title="--- Liveness, interferência e MIPS nos exames (pergunta 5)"}
**Exames (pergunta 5, 20%; usa também a Aula 12).** Para cada função em
código de três endereços:

- **(a)** os conjuntos *gen*, *kill* e *succ* de cada instrução;
- **(b)** o grafo de fluxo com a *liveness* nos arcos (sem tabelar as
  iterações);
- **(c)** "os temporários indicados podem partilhar um registo?",
  justificado com a definição de interferência;
- **(d)** o MIPS, sem criar *stack frame* (a função não chama outras).

**E24.5** (Exame 2024) Argumentos **na pilha**; em (c), `j` e `k`.
Alíneas **(a)** a **(d)**.

```
fun(n, k):
  i := 0
  j := k
  JUMP cond
  LABEL loop
  i := i+j
  LABEL cond
  t := i*i
  COND t < n loop end
  LABEL end
  RETURN i
```

**E23.5** (Exame 2023) Argumentos em `$a0` e `$a1`. Sem *gen*/*kill*, as
letras são outras: **(a)** grafo, **(b)** `t` e `z`, **(c)** MIPS.

```
mdc(a, b):
  LABEL loop
  COND a<b next swap
  LABEL swap
  t := a
  a := b
  b := t
  LABEL next
  z := 0
  b := b-a
  COND b!=z loop end
  LABEL end
  RETURN a
```

**E23R.5** (Exame 2023, recurso) O código do E24.5 com `j := 1` em vez
de `j := k` e só o argumento `n`, em `$a0`. Alíneas **(a)** a **(d)**,
com `t` e `j` em (c).

**E22.5** (Exame 2022) Argumento `n` em `$a0`. Letras como no E23.5:
**(a)** grafo, **(b)** `i` e `n`, **(c)** MIPS.

```
fun(n):
  i := n
  r := 1
  j := 1
  z := 0
  JUMP cond
  LABEL loop
  r := r * i
  i := i - j
  LABEL cond
  COND i > z loop end
  LABEL end
  RETURN r
```
:::

## Alocação com *spilling*

E se houver só 3 cores? No grafo de Fibonacci nenhum nó tem menos de 3
vizinhos. O algoritmo melhorado deixa escolher um nó mesmo assim e só
desiste (marca *spill*) se, na altura de pintar, não houver cor:

::: {.definicao title="--- Coloração com spilling"}
**Simplificação** (com uma pilha, vazia no início):

1. se há um nó com **menos de K vizinhos**, empilhá-lo **com a lista dos
   vizinhos** e tirá-lo do grafo (com as arestas);
2. senão, escolher **um nó qualquer** e fazer o mesmo;
3. continuar até o grafo ficar vazio.

**Seleção**: desempilhar um nó e dar-lhe uma cor **diferente das dos
vizinhos**; se não houver, marcá-lo para ***spill***. Repetir até a pilha
ficar vazia.
:::

A qualidade depende de que nó se escolhe na simplificação e de que cor
se escolhe na seleção.

::: {.exemplo title="--- Fibonacci com 3 cores"}
**Simplificação** (os vizinhos são os que ainda estão no grafo):

| Empilha | Vizinhos | Porquê |
|:-:|:-:|:--------|
| z | a, b, n | nenhum nó tem < 3 vizinhos; escolhe-se `z` |
| a | b, n, t | ainda nenhum tem < 3; escolhe-se `a` |
| b | n, t | 2 vizinhos |
| t | n | 1 vizinho |
| n | | 0 vizinhos |

**Seleção** (do topo para o fundo):

| Nó | Cores dos vizinhos | Cor |
|:-:|:--|:-:|
| n | --- | 1 |
| t | n = 1 | 2 |
| b | n = 1, t = 2 | 3 |
| a | b = 3, n = 1, t = 2 | **spill** |
| z | a = spill, b = 3, n = 1 | 2 |
:::

::: {.definicao title="--- Spilling"}
Uma variável *spilled* vive **na memória** (exceto durante instantes).
Para cada variável $x$ marcada:

1. escolher um endereço de memória $addr_x$ para o valor de $x$;
2. em cada instrução $i$ que usa $x$, renomeá-la localmente para $x_i$;
3. **antes** de uma instrução $i$ que **lê** $x_i$, inserir
   $x_i := M[addr_x]$;
4. **depois** de uma instrução $i$ que **escreve** $x_i$, inserir
   $M[addr_x] := x_i$;
5. se $x$ está viva no início da função, inserir $M[addr_x] := x$ antes
   da primeira instrução;
6. se $x$ está viva no fim, inserir $x := M[addr_x]$ depois da última.

Depois, **refazer a liveness e a alocação** (as $x_i$ vivem muito pouco,
por isso interferem pouco).
:::

::: {.exemplo title="--- Fibonacci depois do spill de a"}
```
 1 a1 := 0                     8 a8 := b
   M[addr_a] := a1               M[addr_a] := a8
 2 b := 1                      9 b := t
 3 z := 0                     10 n := n - 1
 4 LABEL loop                 11 z := 0
 5 COND n == z end body       12 JUMP loop
 6 LABEL body                 13 LABEL end
   a7 := M[addr_a]               a14 := M[addr_a]
 7 t := a7 + b                14 RETURN a14
```

(`addr_a` é uma constante: não é variável.) Interferências novas:
`a1`–`n`; `a7`–`b`, `a7`–`n`; `a8`–`n`, `a8`–`t`; `b`, `n`, `t`, `z` como
antes; `a14` não interfere com nada.

![](figuras/interf_fib_spill.pdf){width=50%}

Agora todos os nós se podem tirar com < 3 vizinhos (por exemplo, `a14`,
`a1`, `a7`, `a8`, `t`, `z`, `b`, `n`). A seleção dá `n` = 1, `b` = 2,
`z` = 3, `t` = 3, `a8` = 2, `a7` = 3, `a1` = 2, `a14` = 1: **3 cores
chegam**.
:::

::: {.pratica title="--- Coloração e spilling (exercício inventado)"}
**Ex. W** Para

```
1 a := 1          4 d := c + b
2 b := a + 2      5 e := d + a
3 c := b * 3      6 RETURN e
```

**(a)** Calcula a liveness (quantas iterações são precisas num programa
sem saltos?) e o grafo de interferência.

**(b)** Colore com K = 3.

**(c)** Aplica o algoritmo com K = 2. Que nó vai para *spill*? (Quando
nenhum nó tem < 2 vizinhos, escolhe o de mais vizinhos.)

**(d)** Reescreve o programa com o *spill* e mostra que 2 cores chegam.
:::

# Aula 15 --- Análise de fluxo e otimização de código

## Otimizações

A tradução para código intermédio é dirigida pela sintaxe: o código de
cada parte da AST gera-se **sem olhar para as outras**, o que dá
sequências pouco eficientes. **Passagens de otimização** suplementares
trocam-nas por outras melhores. Nenhum compilador produz sempre o código
ótimo (é incomputável), mas um mais sofisticado produz código melhor do
que um simples.

- **Em que código**: no intermédio (mais simples que o *assembly* e
  beneficia qualquer *backend*) ou no *assembly* (só aí se aproveitam
  instruções especializadas). A cadeira otimiza o intermédio; as técnicas
  para *assembly* são parecidas.
- **Onde**: no programa todo, o custo cresce muito com o tamanho e a
  compilação separada obriga a otimizar no *link* (os compiladores
  genéricos não o fazem); **por função**, o tamanho é limitado e as
  oportunidades são boas (todos os compiladores otimizadores: GCC, GHC).
- **Segurança**: só se faz uma otimização se não mudar o **comportamento
  observável** do programa. Para responder "é seguro aqui?", usam-se
  **análises de fluxo de dados** (*dataflow*), que calculam conjuntos que
  aproximam a semântica do programa. A resposta é sempre aproximada
  (incomputabilidade) e **conservadora**: na dúvida, não se otimiza.

| Otimização | O que faz | Análise |
|:--|:--------|:--|
| alocação de registos | dois temporários que não interferem no mesmo registo | *liveness* |
| *constant propagation* / *folding* | trocar uma variável constante pelo valor; fazer as contas entre constantes ao compilar | *reaching definitions* |
| *common subexpression elimination* | não calcular duas vezes a mesma expressão | *available assignments* |
| *dead-code elimination* | eliminar um cálculo cujo resultado nunca se usa | *liveness* |

## Análises de fluxo

Todas são **intraprocedimentais** (uma função de cada vez) e têm a
mesma forma: nós (instruções) numerados de 1 a $n$, conjuntos $in[i]$ e
$out[i]$ à entrada e à saída de cada instrução, o efeito de cada
instrução dado por $gen[i]$ e $kill[i]$, e cálculo **por iteração até
estabilizar**. Diferem na direção e na junção:

- ***forward***: a informação vai do $out$ de um nó para o $in$ dos
  **sucessores** ($in$ = junção dos $out$ dos predecessores);
- ***backward***: vai do $in$ de um nó para o $out$ dos
  **predecessores** ($out$ = junção dos $in$ dos sucessores).

| Análise | Direção | Junção | Elementos | Início |
|:--|:-:|:-:|:--|:--|
| *liveness* (Aula 14) | *backward* | $\cup$ | variáveis | todos $\emptyset$ |
| *reaching definitions* | *forward* | $\cup$ | números de instruções | todos $\emptyset$ |
| *available assignments* | *forward* | $\cap$ | atribuições `x := e` | $in[1] = \emptyset$, resto $= A$ |

## *Reaching definitions*

Que **definições** (atribuições) podem chegar a cada ponto? A instrução
$i$, da forma `t := e`, **chega** a $j$ se há um caminho no grafo de $i$
até $j$ sem outra definição `t := e'`. $in$ e $out$ são conjuntos de
**números de instruções**. $defs(t)$ é o conjunto das instruções da forma
`t := ...`.

| Instrução $i$ | $gen[i]$ | $kill[i]$ |
|:--|:-:|:-:|
| `t := a ⊕ b`, `t := a`, `t := M[a]`, `t := CALL f(args)` | $\{i\}$ | $defs(t) \setminus \{i\}$ |
| `M[a] := b`, `COND`, `JUMP`, `LABEL` | $\emptyset$ | $\emptyset$ |

$$in[i] = \bigcup_{j \in pred[i]} out[j] \qquad\qquad out[i] = gen[i] \cup (in[i] \setminus kill[i])$$

Uma definição chega a um nó se e só se sai de **algum** predecessor; ao
passar pela instrução, as outras definições da mesma variável morrem e a
dela nasce. Começa-se com tudo $\emptyset$ e itera-se **da frente para
trás** (a informação corre para a frente).

::: {.exemplo title="--- Reaching definitions: conjuntos e 1.ª iteração"}
| $i$ | Instrução | $pred$ | $gen$ | $kill$ |
|:-:|:--|:-:|:-:|:-:|
| 1 | `a := 5` | | 1 | 9 |
| 2 | `c := 1` | 1 | 2 | 6, 10 |
| 3 | `LABEL L1` | 2, 7 | | |
| 4 | `COND c>a L2 L3` | 3 | | |
| 5 | `LABEL L3` | 4 | | |
| 6 | `c := c+c` | 5 | 6 | 2, 10 |
| 7 | `JUMP L1` | 6 | | |
| 8 | `LABEL L2` | 4 | | |
| 9 | `a := c-a` | 8 | 9 | 1 |
| 10 | `c := 0` | 9 | 10 | 2, 6 |

**Iteração 1** (de 1 a 10):

- $in[1] = \emptyset$, $out[1] = \{1\}$; $in[2] = \{1\}$,
  $out[2] = \{2\} \cup (\{1\} \setminus \{6,10\}) = \{1, 2\}$.
- $in[3] = out[2] \cup out[7] = \{1,2\} \cup \emptyset = \{1, 2\}$ ($out[7]$
  ainda é $\emptyset$); 4, 5 e 8 só copiam: $\{1, 2\}$.
- $out[6] = \{6\} \cup (\{1,2\} \setminus \{2,10\}) = \{1, 6\}$;
  $out[7] = \{1, 6\}$.
- $out[9] = \{9\} \cup (\{1,2\} \setminus \{1\}) = \{2, 9\}$;
  $out[10] = \{10\} \cup (\{2,9\} \setminus \{2,6\}) = \{9, 10\}$.
:::

::: {.exemplo title="--- Reaching definitions: iteração 2 e resultado"}
**Iteração 2**: $in[3] = out[2] \cup out[7] = \{1,2\} \cup \{1,6\} =
\{1, 2, 6\}$, que passa a 4, 5 e 8; $out[6] = \{6\} \cup (\{1,2,6\}
\setminus \{2,10\}) = \{1, 6\}$ (igual);
$out[9] = \{9\} \cup (\{1,2,6\} \setminus \{1\}) = \{2, 6, 9\}$;
$out[10] = \{10\} \cup (\{2,6,9\} \setminus \{2,6\}) = \{9, 10\}$.
**Iteração 3** igual à 2: parou.

| $i$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $in$ | | 1 | 1,2,6 | 1,2,6 | 1,2,6 | 1,2,6 | 1,6 | 1,2,6 | 1,2,6 | 2,6,9 |
| $out$ | 1 | 1,2 | 1,2,6 | 1,2,6 | 1,2,6 | 1,6 | 1,6 | 1,2,6 | 2,6,9 | 9,10 |
:::

**Usar**: ***constant propagation*** troca uma variável pelo seu valor
quando a **única** definição dela que chega é uma constante. Em 4,
das definições de `a` só chega a 1 (`a := 5`; a 9 não chega), por isso
`COND c>a L2 L3` passa a `COND c>5 L2 L3`. De `c` chegam a 2 e a 6: não
se troca. Combina-se com ***constant folding***, que faz ao compilar as
contas entre constantes:

```
a := 5         a := 5         a := 5
b := 3    →    b := 3    →    b := 3
t := a*b       t := 5*3       t := 15
```

::: {.pratica title="--- Reaching definitions (exercício inventado)"}
**Ex. X** Calcula as *reaching definitions* e diz que instruções se
podem simplificar com *constant propagation* e *folding*:

```
1 x := 2             6 z := x * y
2 y := 3             7 y := y + z
3 LABEL L1           8 JUMP L1
4 COND y > 10 L2 L3  9 LABEL L2
5 LABEL L3          10 RETURN y
```
:::

## *Available assignments*

***Common subexpression elimination*** (CSE) simplifica expressões
repetidas. `a[i] = a[i] + 19` compila para

```
t1 := 4*i          t1 := 4*i          t1 := 4*i
t2 := a+t1         t2 := a+t1         t2 := a+t1
t3 := M[t2]        t3 := M[t2]        t3 := M[t2]
t4 := t3+19   →    t4 := t3+19   →    t4 := t3+19
t5 := 4*i          t5 := t1           t5 := t1
t6 := a+t5         t6 := a+t5         t6 := t2
M[t6] := t4        M[t6] := t4        M[t6] := t4
```

(`4*i` já está em `t1`; depois, `a+t5` = `a+t1`, que já está em `t2`.)
Para isto é preciso saber que **atribuições** `x := e` estão
**disponíveis** em cada ponto: em todos os caminhos até lá, `x := e` foi
feita e nem `x` nem as variáveis de `e` mudaram desde então. $in$, $out$,
$gen$, $kill$ são conjuntos de atribuições (pares variável--expressão;
numeram-se pela primeira instrução que as faz).

| Instrução $i$ ($x \neq y$, $x \neq z$) | $gen[i]$ | $kill[i]$ |
|:--|:-:|:-:|
| `x := y ⊕ z` | $\{$`x := y ⊕ z`$\}$ | $assg(x)$ |
| `x := x ⊕ z` | $\emptyset$ | $assg(x)$ |
| `x := k` | $\{$`x := k`$\}$ | $assg(x)$ |
| `x := M[y]` | $\{$`x := M[y]`$\}$ | $assg(x)$ |
| `M[x] := y` | $\emptyset$ | $loads$ |
| `x := CALL f(args)` | $\emptyset$ | $assg(x) \cup loads$ |
| `JUMP`, `COND`, `LABEL` | $\emptyset$ | $\emptyset$ |

$assg(x)$: atribuições em que `x` aparece **à esquerda ou à direita**
(mudar `x` invalida-as). $loads$: atribuições `z := M[...]` (escrever na
memória, ou uma função que pode escrever, invalida as leituras).
`x := x ⊕ z` não gera nada: depois dela, `x` já não vale `x ⊕ z`.

::: {.definicao title="--- Equações de available assignments"}
$$in[i] = \bigcap_{j \in pred[i]} out[j] \;\; (i \neq 1) \qquad\qquad out[i] = gen[i] \cup (in[i] \setminus kill[i])$$

*Forward*, com **interseção**: uma atribuição só está disponível à
entrada se está à saída de **todos** os predecessores. Início:
$in[1] = \emptyset$, e $in[i] = out[i] = A$ (o conjunto de **todas** as
atribuições do programa) para $i \neq 1$. † Começa-se em $A$ porque a
interseção só tira: partindo de $\emptyset$, um ciclo nunca teria nada
disponível (o arco de volta daria sempre $\emptyset$). Parte-se de "tudo"
e tira-se o que algum caminho invalida.
:::

::: {.exemplo title="--- Available assignments: conjuntos"}
| $i$ | Instrução | $pred$ | $gen$ | $kill$ |
|:-:|:--|:-:|:-:|:-:|
| 1 | `i := 0` | | 1 | 1, 5, 9 |
| 2 | `a := n*3` | 1 | 2 | 2 |
| 3 | `COND i<a loop end` | 2 | | |
| 4 | `LABEL loop` | 3, 14 | | |
| 5 | `b := i*4` | 4 | 5 | 5, 6 |
| 6 | `c := p+b` | 5 | 6 | 6, 7 |
| 7 | `d := M[c]` | 6 | 7 | 7, 8 |
| 8 | `e := d*2` | 7 | 8 | 8 |
| 9 | `f := i*4` | 8 | 9 | 9, 10 |
| 10 | `g := p+f` | 9 | 10 | 10 |
| 11 | `M[g] := e` | 10 | | 7 |
| 12 | `i := i+1` | 11 | | 1, 5, 9 |
| 13 | `a := n*3` | 12 | 2 | 2 |
| 14 | `COND i<a loop end` | 13 | | |
| 15 | `LABEL end` | 3, 14 | | |
| 16 | `RETURN p` | 15 | | |

$A = \{1, 2, 5, 6, 7, 8, 9, 10\}$: a 12 é da forma `x := x ⊕ z`, e a 13
é a mesma atribuição que a 2 (por isso $gen[13] = \{2\}$). Os $kill$
contam só os elementos de $A$ (o $assg(i)$ também apanharia a 12).
:::

::: {.exemplo title="--- Available assignments: iterações"}
**Iteração 1** (de 1 a 16, com os $out$ ainda em $A$ onde não se
calcularam): $in[4] = out[3] \cap out[14] = \{1,2\} \cap A = \{1, 2\}$;
de 5 a 10 junta-se uma de cada vez: $out[10] = \{1,2,5,6,7,8,9,10\}$;
$out[11] = out[10] \setminus \{7\}$; $out[12] = \{1,2,5,6,8,9,10\}
\setminus \{1,5,9\} = \{2, 6, 8, 10\}$; $out[13] = \{2\} \cup (\{2,6,8,10\}
\setminus \{2\}) = \{2, 6, 8, 10\}$; $in[15] = out[3] \cap out[14] = \{1,2\}
\cap \{2,6,8,10\} = \{2\}$.

**Iteração 2**: $in[4] = \{1,2\} \cap \{2,6,8,10\} = \{2\}$, e o 1 sai de
5 a 12. **Iteração 3** igual: parou.

| $i$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $in$ | | 1 | 1,2 | 2 | 2 | 2,5 | 2,5,6 | 2,5,6,7 |
| $out$ | 1 | 1,2 | 1,2 | 2 | 2,5 | 2,5,6 | 2,5,6,7 | 2,5,6,7,8 |

| $i$ | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $in$ | 2,5--8 | 2,5--9 | 2,5--10 | 2,5,6,8,9,10 | 2,6,8,10 | 2,6,8,10 | 2 | 2 |
| $out$ | 2,5--9 | 2,5--10 | 2,5,6,8,9,10 | 2,6,8,10 | 2,6,8,10 | 2,6,8,10 | 2 | 2 |
:::

**Usar**: se a instrução $i$ é `x := e` e $in[i]$ contém uma atribuição
`y := e` (a **mesma** expressão), troca-se por `x := y`.

- Em 9 (`f := i*4`) está disponível a 5 (`b := i*4`): passa a `f := b`.
- Em 13 (`a := n*3`) está disponível a 2 (`a := n*3`): passa a `a := a`,
  que não faz nada e se elimina.
- O `p+f` da 10 tem o mesmo valor que a 6 (`c := p+b`), mas não é a mesma
  expressão; depois de trocar `f` por `b` e repetir a análise, apanha-se.

::: {.pratica title="--- Available assignments (exercício inventado)"}
**Ex. Y** Calcula as atribuições disponíveis e aplica a CSE:

```
1 a := x + y        5 f := M[a]
2 e := M[a]         6 x := c + 1
3 c := x + y        7 g := x + y
4 M[c] := e         8 RETURN g
```

Porque é que a 5 e a 7 não se simplificam?
:::

## *Liveness* e eliminação de código morto

A *liveness* (Aula 14) também serve para otimizar. ***Dead-code
elimination***: se `x` **não está viva** depois de `x := e`
($x \notin out[i]$) e `e` **não tem efeitos colaterais**, a atribuição
elimina-se.

- **Com** efeitos colaterais: ler da memória, chamar funções.
- **Sem**: constantes, variáveis, operações aritméticas (exceto se houver
  verificação de *overflow* ou de divisão por zero).

$in$ e $out$ calculam-se como na Aula 14 (de trás para a frente, a
partir de $\emptyset$, até estabilizar). Eliminar uma instrução pode
tornar outras mortas: **repete-se** a análise até não haver mais nada.

::: {.exemplo title="--- Eliminação de código morto em três passagens"}
Em cada célula, o $out$ da instrução nessa passagem:

| $i$ | Instrução | 1.ª passagem | 2.ª passagem | 3.ª passagem |
|:-:|:--|:-:|:-:|:-:|
| 1 | `x := a + b` | a, b, x | a, b, x | a, b → **morta** |
| 2 | `y := x * 2` | a, b, y | a, b → **morta** | --- |
| 3 | `x := a - b` | x, y | x | x |
| 4 | `z := y + 1` | x → **morta** | --- | --- |
| 5 | `w := x + 1` | x → **morta** | --- | --- |
| 6 | `RETURN x` | | | |

1.ª: `z` e `w` não estão vivas depois de 4 e 5. 2.ª: sem a 4, ninguém
usa `y`, por isso a 2 morre; mas nesta passagem a 2 ainda lá estava e
usava `x`, por isso a 1 só morre na 3.ª (`x` é redefinida em 3 antes de
ser usada). Fica `x := a - b; RETURN x`. Se a 4 fosse `z := M[y]`, não
se podia eliminar (lê da memória), e a 1 e a 2 ficavam.
:::

::: {.pratica title="--- Código morto (exercício inventado)"}
**Ex. Z** Que instruções se eliminam? (`n` é o parâmetro.)

```
1 s := 0             8 v := s * 2
2 i := 0             9 s := s + i
3 LABEL L1          10 i := i + 1
4 COND i < n L2 L3  11 JUMP L1
5 LABEL L2          12 LABEL L3
6 t := i * 4        13 RETURN s
7 u := M[t]
```
:::

# Aula 16 --- Interpretadores

## Uma linguagem funcional de 1.ª ordem

O interpretador da aula executa uma linguagem pequena em que tudo são
**expressões** (não há atribuições nem ciclos; repete-se com recursão). É de
**1.ª ordem**: as funções definem-se no início e não são valores (não se
passam como argumento).

$$\begin{aligned}
expr &::= x \mid n \mid expr_1\ binop\ expr_2 \mid f(expr_1,\dots,expr_n)\\
&\ \mid \texttt{if}\ expr_1\ \texttt{then}\ expr_2\ \texttt{else}\ expr_3 \mid \texttt{let}\ x = expr_1\ \texttt{in}\ expr_2\\
fundecl &::= f(x_1,\dots,x_n) = expr\\
prog &::= \texttt{let}\ fundecl_1;\ \dots;\ fundecl_n\ \texttt{in}\ expr
\end{aligned}$$

A sintaxe abstrata tem um construtor por alternativa (Aula 6):

```haskell
type Ident = String
data Expr = Var Ident                 -- x, y, z
          | Num Int                   -- 1, 2, 3
          | Op BinOp Expr Expr        -- e1+e2, e1*e2, e1<e2, ...
          | Fun Ident [Expr]          -- f(e1,...,en)
          | IfElse Expr Expr Expr     -- if e1 then e2 else e3
          | Let Ident Expr Expr       -- let x=e1 in e2
data BinOp  = Plus | Minus | Mult | Div | Mod | Lt | Eq | Neq
data Fundef = Fundef Ident [Ident] Expr   -- nome, parâmetros, corpo
data Prog   = Prog [Fundef] Expr          -- funções, expressão principal
```

::: {.exemplo title="--- AST do fatorial"}
`let fact(n) = if n<1 then 1 else n*fact(n-1) in fact(5)`

```haskell
Prog [Fundef "fact" ["n"]
        (IfElse (Op Lt (Var "n") (Num 1))
                (Num 1)
                (Op Mult (Var "n")
                         (Fun "fact" [Op Minus (Var "n") (Num 1)])))]
     (Fun "fact" [Num 5])
```
:::

## Interpretador em Haskell

O interpretador dá o significado de cada construção da linguagem fonte
usando a **linguagem hospedeira** (Haskell): é uma **especificação
executável da semântica**. Tem a mesma forma que o `checkExpr` da Aula 9, mas
devolve um **valor** em vez de um tipo.

::: {.definicao title="--- Valores e ambientes"}
- **Valor**: o resultado de avaliar uma expressão, um inteiro ou um
  booleano.
- **Ambiente de valores** (`vtabl`): variável → valor.
- **Ambiente de funções** (`ftabl`): nome da função → definição.

```haskell
data Value  = IntVal Int | BoolVal Bool
type ValEnv = Map Ident Value
type FunEnv = Map Ident Fundef
```
:::

A função principal tem um caso por construtor e chama-se a si própria nas
subexpressões. O resultado é um valor ou um **erro de execução**.

```haskell
evalExpr :: ValEnv -> FunEnv -> Expr -> Value
evalExpr vtabl ftabl (Num n) = IntVal n
evalExpr vtabl ftabl (Var x) = case Map.lookup x vtabl of
    Nothing  -> error "unknown variable"
    Just val -> val
evalExpr vtabl ftabl (Op binop e1 e2)
  = let val1 = evalExpr vtabl ftabl e1
        val2 = evalExpr vtabl ftabl e2
    in evalOp binop val1 val2
evalExpr vtabl ftabl (IfElse e1 e2 e3)
  = case evalExpr vtabl ftabl e1 of
      BoolVal True  -> evalExpr vtabl ftabl e2
      BoolVal False -> evalExpr vtabl ftabl e3
      _             -> error "type error"
evalExpr vtabl ftabl (Let x e1 e2)
  = let v1     = evalExpr vtabl ftabl e1
        vtabl' = Map.insert x v1 vtabl
    in evalExpr vtabl' ftabl e2
evalExpr vtabl ftabl (Fun f exprs)
  = let vals = map (evalExpr vtabl ftabl) exprs
    in case Map.lookup f ftabl of
         Nothing -> error "undefined function"
         Just (Fundef _ args body) ->
           let vtabl' = bindArgs (zip args vals) vtabl
           in evalExpr vtabl' ftabl body
```

O que cada caso decide:

| Caso | Regra |
|:--|:--------|
| `Num`, `Var` | a constante é o próprio valor; a variável procura-se em `vtabl` |
| `Op` | avalia os dois lados e `evalOp` faz a conta |
| `IfElse` | avalia a condição e **só um** dos ramos (se avaliasse os dois, a recursão nunca parava); condição inteira é erro de tipos |
| `Let` | avalia `e1` no ambiente **de fora**; o `x` novo só existe em `e2` |
| `Fun` | avalia os argumentos no ambiente de quem chama, liga-os aos parâmetros e avalia o corpo |

O `Map` é persistente (Aula 8): `Map.insert` devolve um ambiente novo e o
antigo não muda, por isso "fechar o âmbito" não precisa de código. As
auxiliares e o arranque:

```haskell
evalOp :: BinOp -> Value -> Value -> Value
evalOp Plus  (IntVal a) (IntVal b) = IntVal (a+b)
evalOp Minus (IntVal a) (IntVal b) = IntVal (a-b)
evalOp Mult  (IntVal a) (IntVal b) = IntVal (a*b)
evalOp Lt    (IntVal a) (IntVal b) = BoolVal (a<b)
...                                   -- Div, Mod, Eq, Neq: iguais
evalOp _ _ _ = error "type error"     -- †

bindArgs :: [(Ident,Value)] -> ValEnv -> ValEnv
bindArgs []           vtabl = vtabl
bindArgs ((x,v):rest) vtabl = bindArgs rest (Map.insert x v vtabl)

evalProg :: Prog -> Value
evalProg (Prog defs main)
  = let ftabl = Map.fromList [(name, def) | def@(Fundef name _ _) <- defs]
    in evalExpr Map.empty ftabl main
```

O `evalProg` põe **todas** as funções em `ftabl` antes de avaliar, por isso
podem ser recursivas e chamar-se umas às outras. O ambiente de valores
começa vazio.

::: {.exemplo title="--- Traçar fact(2) passo a passo"}
`ftabl = {fact ↦ Fundef "fact" ["n"] corpo}` nunca muda.

1. `Fun "fact" [Num 2]`, `vtabl = {}`: argumentos `[IntVal 2]`;
   `bindArgs [("n",IntVal 2)]` dá `{n ↦ 2}`. Avalia o corpo.
2. `IfElse`, `{n ↦ 2}`: `Op Lt (Var "n") (Num 1)` é `2 < 1`, `BoolVal
   False`. Avalia só o `else`: `n * fact(n-1)`.
3. `Op Mult`: `val1` = 2; `val2` = valor de `fact(n-1)`. O argumento
   `n-1` avalia-se em `{n ↦ 2}` e dá 1; o corpo avalia-se em `{n ↦ 1}`.
4. `{n ↦ 1}`: `1 < 1` é `False`; `val1` = 1; `val2` = `fact(0)`, com o
   corpo em `{n ↦ 0}`.
5. `{n ↦ 0}`: `0 < 1` é `True`; o resultado é `IntVal 1`, sem avaliar o
   `else`.
6. Volta atrás: em 4, $1\times1 = 1$; em 3, $2\times1 = 2$. Resultado:
   `IntVal 2`.

O `n` de cada chamada está no seu próprio ambiente: em 3, depois de
`fact(n-1)` acabar, `n` continua a ser 2.
:::

**Âmbito das variáveis no corpo** †. O corpo da função avalia-se em
`bindArgs (...) vtabl`, com o ambiente **de quem chama**. Uma variável livre
no corpo fica então com o valor que tiver no sítio da chamada: é **âmbito
dinâmico**. Com `f(y) = x+y`, `let x = 10 in f(1)` dá 11. Para o âmbito
**lexical** (Aula 8), o corpo só pode ver os parâmetros: usa-se
`bindArgs (zip args vals) Map.empty`, e o mesmo programa dá o erro
`unknown variable`. Nos programas em que o corpo só usa os seus parâmetros
(como `fact`), as duas versões dão o mesmo.

::: {.pratica title="--- Interpretadores (exercícios inventados)"}
**Ex. AA** Programa
`let mdc(a,b) = if b==0 then a else mdc(b, a%b) in mdc(12,8)`:

- **(a)** escreve a AST (`Prog`);
- **(b)** traça `evalProg`, com o `vtabl` de cada chamada.

**Ex. AB** Diz o valor de cada programa com o `evalExpr` acima e com a
versão de âmbito lexical:

- **(a)** `let x = 2 in (let x = x*5 in x+1) + x` (sem funções);
- **(b)** `let f(y) = x+y in let x = 10 in f(1)`.

**Ex. AC** Acrescenta à linguagem `Not Expr` e `And Expr Expr`, em que o
`And` **não** avalia o segundo operando se o primeiro for falso. Porque é
que o `And` não pode ser mais um `BinOp` tratado pelo `evalOp`, se a
linguagem hospedeira avaliasse sempre os argumentos?

**Ex. AD** Faz com que a divisão por zero e o número errado de argumentos
numa chamada deem mensagens de erro próprias. O que faz o código dos slides
em `fact(5, 6)`? E em `mdc(12)`?
:::
