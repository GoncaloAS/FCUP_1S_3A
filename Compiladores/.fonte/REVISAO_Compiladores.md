---
title: "Compiladores --- Folha de revisão"
author: "Gonçalo Sousa"
date: "Aulas 1--16. As receitas do resumo, sem exemplos: para rever antes do exame."
---

## Análise lexical

**Expressões regulares.** $a$, $\varepsilon$, $M\mid N$, $MN$, $M^*$.
Prioridade: $^*$ > concatenação > $\mid$ ($ab|c = (ab)|c$). Abreviaturas:
`M?` $= M\mid\varepsilon$, `M+` $= MM^*$, `[abc]`, `[a-z]`, `[^a-z]`, `.`
(tudo menos `\n`), `"a+"` (literal).

**Parar no primeiro terminador**: proibir o terminador no meio, ex.:
`"<!--" ([^-]|"-"[^-])* "-->"`. Nunca `"/*" .* "*/"` (apanha do primeiro
`/*` ao último `*/`).

**Thompson (ER → NFA)**, um fragmento com uma entrada e uma saída por
sub-expressão:

| | Construção |
|:-----|:------------------------|
| $\sigma$ | entrada $\xrightarrow{\sigma}$ saída |
| $AB$ | saída de $A$ ligada à entrada de $B$ |
| $A\mid B$ | entrada nova $\xrightarrow{\varepsilon}$ $A$ e $B$; saídas de $A$ e $B$ $\xrightarrow{\varepsilon}$ saída nova |
| $A^*$ | entrada nova $\xrightarrow{\varepsilon}$ $A$ e $\xrightarrow{\varepsilon}$ saída nova; saída de $A$ $\xrightarrow{\varepsilon}$ entrada de $A$ e saída nova |

**Subconjuntos (NFA → DFA).**

1. $S_0 = \text{closure}(\{q_0\})$ (tudo o que se alcança só por $\varepsilon$).
2. Para cada estado $S$ ainda não tratado e cada símbolo $\sigma$:
   $\text{move}(S,\sigma)$ = destinos das transições $\sigma$ que saem de
   estados de $S$; depois $\delta'(S,\sigma) = \text{closure}(\text{move})$.
   Vazio: sem transição. Conjunto novo: estado novo.
3. Finais: os conjuntos que contêm um final do NFA.

**Minimização**: estados com as mesmas transições para todos os símbolos e
o mesmo estatuto (final ou não) fundem-se.

**Geradores (Alex/Flex)**: *longest match* primeiro, depois *first match*
→ palavras reservadas **antes** da regra de identificadores. Alex:
`padrão { \s -> Token }`, `alexScanTokens`. Flex: `padrão { ação C }`,
`yytext`, `yylex()`.

## Gramáticas

$G=(\Sigma, N, S, P)$, produções $X\to\alpha$. $L(G) = \{w\in\Sigma^* :
S\Rightarrow^* w\}$. Derivação **mais à esquerda** (LL) / **mais à
direita** (LR, ao contrário). **Ambígua** = uma palavra com **duas
árvores** diferentes (duas derivações não chegam).

**ER → gramática**: $rs$ → um lado direito $r\,s$; $r\mid s$ → $X\to
r\mid s$; $r^*$ → $X\to rX\mid\varepsilon$; $r^+$ → $X\to rX\mid r$.
**Desambiguar expressões**: $E\to E+T\mid T$, $T\to T*F\mid F$,
$F\to\texttt{num}\mid(E)$. Recursão à esquerda → associatividade à
esquerda; um nível por precedência (o mais "fundo" liga mais).
**Dangling else**: o `else` liga ao `if` mais próximo. Gramática com $M$
(*matched*) / $U$ (*unmatched*), ou deixar e fazer *shift* no conflito.

## Análise LR

**Ações**: *shift* (empilha o terminal), *reduce* $X\to\gamma$ (tira
$\gamma$ do topo, empilha $X$). Gramática aumentada $S'\to S\,\$$.
**Tabela**: $s\,q$, $r\,k$, $g\,q$ (só em não-terminais), $a$, vazia =
erro. **Reduce $k$** ($X\to\alpha_1..\alpha_n$): tira $n$ estados, olha
para o estado do topo, empilha o $g$ da coluna $X$ desse estado.

**Items LR(0)**: $A\to\beta\bullet\gamma$ ($\beta$ está no topo). Inicial
$A\to\bullet\gamma$; completo $A\to\gamma\bullet$. Comprimento $n$ dá
$n+1$ items; $A\to\varepsilon$ dá só $A\to\bullet$.

**Autómato**: estado inicial $\text{fecho}(\{S'\to\bullet S\,\$\})$.

- **fecho(I)**: para cada item com o ponto antes de um não-terminal $B$,
  junta todos os $B\to\bullet\beta$; repete.
- **goto(I, X)**: items de $I$ com o ponto antes de $X$, avança o ponto,
  aplica o fecho.

**Tabela LR(0)**: terminal $i\xrightarrow{t}j$ → $s\,j$; não-terminal
$i\xrightarrow{X}j$ → $g\,j$; item completo da produção $k$ → $r\,k$ em
**todas** as colunas terminais; $S'\to S\bullet\$$ → $a$ na coluna \$.
Uma entrada com duas ações = **conflito** (shift/reduce ou
reduce/reduce).

**NULLABLE, FIRST e FOLLOW.** N($\varepsilon$) = True, N($a$) = False,
N($\alpha\beta$) = N($\alpha$) $\wedge$ N($\beta$), N($X$) = $\bigvee$ N($\gamma_i$).
FIRST($\varepsilon$) = $\emptyset$, FIRST($a$) = $\{a\}$, FIRST($\alpha\beta$) =
FIRST($\alpha$) $\cup$ (FIRST($\beta$) se N($\alpha$)), FIRST($X$) = $\bigcup$
FIRST($\gamma_i$). FOLLOW: \$ $\in$ FOLLOW($S$); para cada $Y\to\alpha
X\beta$: FIRST($\beta$) ⊆ FOLLOW($X$); se N($\beta$) ($\beta$ vazio
incluído), FOLLOW($Y$) ⊆ FOLLOW($X$). Tudo começa em False/$\emptyset$;
NULLABLE → FIRST → FOLLOW; repetir até estabilizar.

**SLR(1)**: igual à LR(0), mas o *reduce* de $A\to\gamma\bullet$ só nas
colunas de FOLLOW($A$).
**LR(1)**: items $(A\to\alpha\bullet\beta,\ a)$; a transição-$\varepsilon$
de $(A\to\alpha\bullet B\gamma, a)$ vai para $(B\to\bullet\beta, b)$ com
$b\in$ FIRST($\gamma a$); *reduce* só com o *look-ahead* $a$. **LALR(1)**
= LR(1) com os estados de items LR(0) iguais fundidos (é o que os
geradores usam). Gramática ambígua ⇒ conflitos sempre. Conflitos ⇏ ambígua.

## Geradores LR (Happy / Bison)

| | Happy | Bison |
|:------|:----------|:----------|
| Ação | expressão: `{ $1 + $3 }` | bloco: `{ $$ = $1 + $3; }` |
| Valor de um terminal | `$$` no padrão de `%token` | o *lexer* põe em `yylval` |
| Tipos diferentes | inferidos | `%union` + `%token <num>` + `%type <exp>` |
| Função | `%name parser`, recebe `[Token]` | `yyparse()`, chama `yylex()` |
| Relatório | `happy -i` → `.info` | `bison --report=all` → `.output` |

`$1`, `$2`, ... = valores do lado direito por ordem. A ação corre no
**reduce**, de baixo para cima na árvore. Terminais de um carácter
(`'+'`) usam o código ASCII (Flex: `return yytext[0];`).

**Conflitos**: por omissão, **shift** (tudo associa à direita, com a mesma
precedência). Declarações antes do `%%`, **cada linha com mais
precedência do que as anteriores**: `%left`, `%right`, `%nonassoc`.
**Regra**: a precedência da regra $R$ é a do seu **último terminal**;
*token* $a$ com mais precedência → *shift*; menos → *reduce*; igual →
`%left` *reduce*, `%right` *shift*, `%nonassoc` erro.

## Sintaxe abstrata

**AST**: um nó por operação, sem parêntesis, palavras reservadas nem não-terminais de
desambiguação; as ações semânticas constroem-na logo.

| | Representação | Distinguir casos |
|:-----|:-----------------|:-----------------|
| Haskell | `data` com um construtor por alternativa | encaixe de padrões |
| C | `struct` com *tag* (`enum`) + `union`; funções `mk_...` | `switch` na *tag* |
| Java | classe abstrata + uma subclasse por alternativa | `instanceof` + *cast* (ou *visitor*) |

**Receita em C/Flex/Bison** (lab. ASTs): um `struct` com *tag* por
categoria (`Expr`, `BoolExpr`, `Cmd`); um campo por tipo no `%union` e
`%type <campo>` por não-terminal; a ação chama o construtor; a raiz vai
para uma global (`root`), **definida** num `.c`; as funções sobre a AST
(`eval`, `print...`) são recursivas, com um `switch` na *tag*.
Identificadores: `yylval.s = strdup(yytext)` **no Flex**. `c1 ; c2`, `if` e `else`
pendente resolvem-se com `%left SEMI` < `%nonassoc THEN WHILE` <
`%nonassoc ELSE`.

## Análise LL (*top-down*)

**Descida recursiva**: uma função por não-terminal, um caso por produção,
escolhida pelo próximo *token*; terminal → `consume`, não-terminal →
chamada. Haskell: `[Token] -> [Token]` devolve o resto; `accepted =
null . parseS`. C: `next` global, `advance()`, `consume(t)`; no fim
`consume(EOF)` (ou $S'\to S\,\$$).

**Recursão à esquerda**: $A\to A\alpha\mid\beta$ ⇒ $A\to\beta A'$,
$A'\to\alpha A'\mid\varepsilon$. Expressões: $E\to TE'$,
$E'\to +TE'\mid -TE'\mid\varepsilon$, $T\to FT'$,
$T'\to *FT'\mid /FT'\mid\varepsilon$, $F\to\texttt{num}\mid(E)$.
**Fatorização**: $A\to\alpha\beta_1\mid\alpha\beta_2$ ⇒ $A\to\alpha A'$,
$A'\to\beta_1\mid\beta_2$. Recursão à esquerda ⇒ não é LL(1).
**Tabela LL(1)**: $X\to\gamma$ na linha $X$, colunas FIRST($\gamma$); se
N($\gamma$), também colunas FOLLOW($X$). LL(1) ⇔ no máximo uma produção
por entrada; vazia = erro.
**Pilha explícita**: começa com $S'$. Topo terminal → tem de ser igual ao
próximo: consumir e tirar. Topo não-terminal $X$ → produção de
table[$X$, próximo]: tira $X$, empilha o lado direito (1.º símbolo no
topo). Pilha e entrada vazias → aceita.

## Âmbitos e tabelas de símbolos

**Âmbito lexical**:
cada uso liga-se à declaração envolvente **mais próxima** na AST; a
interior esconde a exterior.
**Operações**: inicializar, inserir, procurar (falha se não existe),
**abrir** âmbito, **fechar** âmbito (repor as associações de antes, não
só apagar). **Persistente** (Haskell): abrir = guardar a tabela, fechar =
voltar a ela. **Efémera** (C): desfazer à mão.

| Estrutura | Procurar | Abrir / fechar |
|:--|:--|:--|
| lista `(id,info)` / pilha | da cabeça/topo, $O(n)$ | guardar / repor a lista ou o topo |
| árvore equilibrada | $O(\log n)$ comparações | trivial se persistente (`Data.Map`) |
| *hash*: $b[h(k)]$, novas à cabeça | ~$O(1)$ | fechar retira as entradas do âmbito |

$h(x) = (x_0\alpha^{k-1}+\dots+x_{k-1}) \bmod N$; em C com $\alpha=16$:
`h = (h<<4) + c`, ou seja $h \leftarrow 16h + c$, e no fim `h % N`.

## Análise de tipos

Estático/dinâmico (quando) × forte/fraco (erros proibidos ou não):
Haskell, Java estáticos fortes; Python dinâmico forte; C estático fraco.
**Sintetizado** (folhas → raiz, resultado da função: o tipo); **herdado**
(raiz → folhas, argumento: o ambiente, o tipo de retorno esperado).

`checkExpr :: TypeEnv -> Expr -> Type`: tipar os filhos com o mesmo
`env`, exigir os tipos do operador, devolver o do resultado (`+`: int,
int → int; `<`: int, int → bool; `Var`: `lookup`, senão "undeclared").
`checkStm :: TypeEnv -> Maybe Type -> Stm -> Bool`: atribuição = tipo
declarado igual ao da expressão; `if`/`while` = condição `bool` e corpos
bem tipados; bloco = `extendEnv` com as declarações e `all`; `return e`
= tipo de `e` igual ao esperado (`Nothing` ⇒ erro).

**Chamada** $f(e_1..e_n)$: $f$ tem tipo `TyFun [t1..tn] tr` e
`map (checkExpr env) args == [t1..tn]` ⇒ `tr`. **Definição**: `env'` =
`env` + $f$ + parâmetros (por isso pode ser recursiva); corpo com
`Just tr`; devolve `env` + $f$.

## Código intermédio (três endereços)

`t := a`, `t := t binop a`, `LABEL l`, `JUMP l`, `COND t relop a lt lf`,
`t := M[a]`, `M[a] := t`, `t := CALL f(ts)`, `RETURN t` (`a` = temporário
ou número). `newTemp`/`newLabel` **antes** das chamadas recursivas.
Parâmetros em `t0, t1, ...`, depois locais, depois intermédios.

| Fonte | Código |
|:--|:--------|
| `e1 op e2` → `d` | `t1,t2` novos; `e1→t1`; `e2→t2`; `d := t1 op t2` |
| `x = e` | `e → lookup(x)` (direto no temporário de `x`) |
| `e1 relop e2` (lt, lf) | `t1,t2`; `e1→t1`; `e2→t2`; `COND t1 relop t2 lt lf` |
| `if (c) s` | `L1,L2`; `c(L1,L2)`; `LABEL L1`; `s`; `LABEL L2` |
| `if (c) s1 else s2` | `L1,L2,L3`; `c(L1,L2)`; `LABEL L1`; `s1`; `JUMP L3`; `LABEL L2`; `s2`; `LABEL L3` |
| `while (c) s` | `L1,L2,L3`; `LABEL L1`; `c(L2,L3)`; `LABEL L2`; `s`; `JUMP L1`; `LABEL L3` |
| `c1 && c2` (lt, lf) | `L`; `c1(L, lf)`; `LABEL L`; `c2(lt, lf)` |
| `c1` \|\| `c2` (lt, lf) | `L`; `c1(lt, L)`; `LABEL L`; `c2(lt, lf)` |
| `!c` (lt, lf) / `true` / `false` | `c(lf, lt)` / `JUMP lt` / `JUMP lf` |
| condição `c` como valor → `d` | `L1,L2,L3`; `c(L1,L2)`; `L1: d:=1; JUMP L3`; `L2: d:=0`; `LABEL L3` |
| `f(e1..en)` → `d` | `t1..tn`; `ei→ti`; `d := CALL f(t1..tn)`; `return e`: `t`; `e→t`; `RETURN t` |
| `a[e]` | `addr`; `e→addr`; `addr := addr*4`; `addr := addr+base`; ler `d := M[addr]` |

## MIPS e funções

Padrões: `COND` + `LABEL lt` → *branch* com a condição **negada** para
`lf` (`<` → `bge`, `<=` → `bgt`, `=` → `bne`); sem etiqueta a seguir:
*branch* para `lt` + `j lf`. `d := s op t` → `add/sub/mul`; `d := k` →
`li`; `d := s` → `move`; `M[s]` → `lw/sw r, 0(s)`; `*2^k` → `sll`.
Guloso: o maior padrão primeiro.

**Frame**: `arg i` em `4(i-1)($fp)`; `-4($fp)` = `$fp` antigo,
`-8($fp)` = `$ra`; locais/guardados abaixo. **Chamada**: guardar os
`$t` vivos; `sw rn,-4($sp)` … `sw r1,-4n($sp)`; `addiu $sp,$sp,-4n`;
`jal F`; `addiu $sp,$sp,4n`; repor; `move t,$v0`. **Prelúdio**:
`sw $fp,-4($sp)`; `sw $ra,-8($sp)`; `move $fp,$sp`;
`addiu $sp,$sp,-n`. **Epílogo**: `move $v0,r`; `move $sp,$fp`;
`lw $ra,-8($sp)`; `lw $fp,-4($sp)`; `jr $ra`. `$t` *caller-saved*,
`$s` *callee-saved*; sem chamadas nem pilha, sem *frame*.

## Liveness, registos e otimização

| Análise | Dir. | Equações | Início |
|:-------|:--:|:------------------|:----------|
| *liveness* | ← | $in = gen \cup (out \setminus kill)$, $out = \bigcup_{succ} in$ | $\emptyset$ |
| *reaching defs* | → | $in = \bigcup_{pred} out$, $out = gen \cup (in \setminus kill)$ | $\emptyset$ |
| *available assg.* | → | $in = \bigcap_{pred} out$, $out = gen \cup (in \setminus kill)$ | $in[1]=\emptyset$, resto $A$ |

*Liveness*: $gen$ = lidas, $kill$ = escritas (`M[x] := y` lê `x`, `y`);
iterar de trás para a frente. *Reaching*: $gen=\{i\}$,
$kill = defs(t)\setminus\{i\}$. *Available*: `x := y⊕z` gera-se e mata
$assg(x)$ (onde `x` aparece); `x := x⊕z` não gera; `M[..] :=` mata as
leituras; `CALL` mata $assg(x)$ e leituras.

**Interferência**: $x \in kill[i]$, $y \in out[i]$, $x \neq y$, $i$ não
é `x := y`. **Coloração K**: empilhar nós com < K vizinhos (senão um
qualquer) com os vizinhos; desempilhar e dar cor livre, senão *spill*.
**Spill** de $x$: renomear $x_i$; $x_i := M[addr_x]$ antes de ler,
$M[addr_x] := x_i$ depois de escrever; refazer tudo.

**Usos**: só uma definição constante chega ⇒ *constant propagation* (+
*folding*); `y := e` disponível em `x := e` ⇒ `x := y` (CSE);
$x \notin out[i]$ em `x := e` sem efeitos (não lê memória nem chama) ⇒
eliminar; repetir.

## Interpretadores

Mais simples e portável, mas mais lento. `evalExpr :: ValEnv -> FunEnv -> Expr -> Value`, um caso
por construtor: `Var` = `lookup`; `Op` = avaliar os dois e `evalOp`;
`IfElse` = condição e **um só** ramo; `Let x e1 e2` = `e1` no ambiente de
fora, `e2` com `x` inserido; `Fun` = argumentos no ambiente de quem chama,
`bindArgs`, corpo. `evalProg`: `ftabl` com todas as funções, `vtabl` vazio.
Corpo avaliado em `vtabl` de quem chama = âmbito dinâmico; em `Map.empty` =
lexical.
