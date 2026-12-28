---
title: "Compiladores --- Soluções dos exercícios \"Pratica agora\""
subtitle: "Folha laboratorial 2 (Praticas/Semana_1/scanner-c), Folha laboratorial 3 (Praticas/Semana_2/gramatica) Folha laboratorial 4 (Praticas/Semana_3/Parsing) lab. ASTs (Praticas/Semana_4/Abstract_Syntax_Trees), Folha laboratorial 5 e Ficha 5 (Praticas/Semana_5) exercícios das Aulas 7 a 16 (slides e inventados) e perguntas de desenvolvimento dos exames de 2022 a 2024 (E22, E23, E23R, E24). Tenta primeiro sozinho; abre uma alínea só depois de a teres feito."
---

## Aula 2 --- Expressões regulares

### Ex. 2 --- Expressões regulares (papel e lápis)

#### (a) Expressões regulares para todos os tokens (incluindo os do Exercício 1)

Com as abreviaturas `letra = [_a-zA-Z]` (o `_` conta como letra, alínea
1(c)) e `digito = [0-9]`:

| Token | Expressão regular |
|:--|:--|
| `IF` | `if` |
| `WHILE` | `while` |
| `FOR` | `for` |
| `INT` | `int` |
| `FLOAT` | `float` |
| `ID` | `letra (letra | digito)*` |
| `NUM` | `digito+` |
| `REAL` | `digito+ \. digito+` |
| `LPAREN`, `RPAREN` | `\(`, `\)` |
| `LBRACE`, `RBRACE` | `\{`, `\}` |
| `COMMA` | `,` |
| `SEMICOLON` | `;` |

As palavras reservadas também são aceites pela expressão de `ID`. A
ambiguidade resolve-se com a regra do *first match*: as palavras
reservadas vêm **antes** de `ID` na lista. O `.`, os parêntesis e as
chavetas levam `\` porque são operadores nas expressões regulares.

#### (b) `REAL` também em notação científica (`12.34e+12`, `1e-12`, `123.4E+9`)

A parte do expoente é `[eE] [+-]? digito+`: um `e` ou `E`, um sinal
opcional e pelo menos um dígito.

O `1e-12` **não tem ponto**. Tornar só o expoente opcional,
`digito+ \. digito+ ([eE][+-]?digito+)?`, não chega. A solução é juntar
dois casos:
```
digito+ \. digito+ ( [eE] [+-]? digito+ )?      -- com ponto, expoente opcional
| digito+ [eE] [+-]? digito+                     -- sem ponto, expoente obrigatório
```

Teste:

| Entrada | É REAL? | Porquê |
|:--|:-:|:--|
| `12.34e+12` | sim | 1.º caso |
| `1e-12` | sim | 2.º caso |
| `123.4E+9` | sim | 1.º caso |
| `42` | **não** | continua a ser `NUM` |
| `1e` | não | o expoente precisa de dígitos |

Não se escreve `digito+ (\. digito+)? ([eE][+-]?digito+)?`, porque essa
expressão também aceita `42` e passaria a haver dois tokens para o mesmo
texto.

#### (c) Comentários `// ...` e `/* ... */`

**Até ao fim da linha:**
```
"//" [^\n]*
```

**Multi-linha**, a expressão "difícil":
```
"/*" ( [^*] | "*"+ [^*/] )* "*"+ "/"
```

Leitura, parte a parte:

- `"/*"` abre o comentário.
- `( [^*] | "*"+ [^*/] )*` é o miolo. Em cada passo aceita um carácter
  que **não** é `*`, **ou** uma série de `*` seguida de um carácter que
  **não** é `*` nem `/`. Assim nunca se consome um `*/`, porque um `*`
  só passa se o que vem a seguir não for `/`.
- `"*"+ "/"` fecha. É `"*"+` e não só `"*"` para aceitar `**/` e `***/`.

Casos que a versão "ingénua" `"/*" .* "*/"` falha e esta acerta:

| Entrada | Ingénua | Correta |
|:--|:--|:--|
| `/* a */ x = 1; /* b */` | engole **tudo** até ao último `*/` (*longest match*) | só `/* a */` |
| `/* a **/` | ok | ok (o `"*"+` final come os dois `*`) |
| `/***/` | ok | ok (miolo vazio, `"*"+` = `**`) |
| `/* linha 1`↵`linha 2 */` | falha: o `.` não aceita `\n` | ok (`[^*]` aceita `\n`) |

### E24.1 --- Expressões regulares (Exame 2024, pergunta 1)

#### (a) Hexadecimais começados por `0x`

```
0x[0-9a-fA-F]+
```

O prefixo `0x` é literal. Depois vem **pelo menos um** algarismo
hexadecimal: o `+` exclui `0x` sozinho. A classe `[0-9a-fA-F]` aceita as
duas caixas. Aceita `0x00`, `0x1faa99`, `0x7FF`; rejeita `0x`, `0X12` e
`0xg`.

**Escreves no exame:** só a expressão, `0x[0-9a-fA-F]+`.

#### (b) Número par de uns

```
0*(10*10*)*
```

Ideia: ler os uns **aos pares**.

- `0*`: os zeros antes do primeiro `1`.
- Cada repetição de `10*10*` junta exatamente **dois** uns, cada um
  seguido dos zeros que houver até ao próximo `1`.
- Zero repetições dá as sequências só de zeros (e a vazia, com zero uns,
  que é par).

`101` = `ε` + (`1` `0` `1` ε). `1111` = duas repetições. Verificado por
força bruta com todas as sequências até 8 símbolos.

**Escreves no exame:** só a expressão, `0*(10*10*)*`.

### E23.1 --- Expressões regulares (Exame 2023, pergunta 1)

#### (a) Binários positivos múltiplos de 4, sem zeros à esquerda

```
1[01]*00
```

- Um número é múltiplo de 4 = `100`₂ se e só se os **dois últimos bits**
  são `00`: os bits mais altos valem múltiplos de 4.
- Sem zeros à esquerda: começa por `1`. O meio é qualquer.
- O mais pequeno é `100` = 4. O `0` não é positivo, por isso fica de fora.

Verificado por força bruta até 8 bits.

#### (b) Fracionários com sinal

```
[+\-]?([0-9]+\.[0-9]*|\.[0-9]+)
```

- Sinal opcional. Dentro de `[ ]` o `-` escapa-se (ou põe-se no fim:
  `[+-]`).
- O ponto é obrigatório: é ele que faz o número fracionário (`123` sem
  ponto fica de fora; se o quiseres aceitar, torna o ponto opcional no
  primeiro ramo).
- Há sempre pelo menos um algarismo: ou há parte inteira, e a
  fracionária pode faltar (`+123.`); ou não há, e a fracionária tem de
  existir (`-.333`). Assim `.` e `+.` ficam de fora.

### E23R.1 --- Expressões regulares (Exame 2023, recurso, pergunta 1)

#### (a) Número de `b` múltiplo de 3

```
a*(ba*ba*ba*)*
```

A mesma ideia do número par de uns (E24.1, alínea b), com grupos de
**três** `b`: `a*` antes do primeiro `b`, e cada repetição junta três `b`,
cada um seguido dos `a` que houver. Zero repetições dá ε e `aaaa`.
Verificado por força bruta até 8 símbolos.

#### (b) Cadeias entre aspas

```
\"([A-Za-z0-9]|\\[nt])*\"
```

- Entre as aspas, qualquer número de "caracteres": uma letra ou um
  algarismo, ou uma barra seguida de `n` ou `t`.
- Em Flex e Alex, as aspas e a barra escapam-se: `\"` e `\\`.
- Aceita `""`, `"Abc123"` e `"Hello\tWorld\n"`. Rejeita `"a b"` (o espaço
  não é alfanumérico) e `"\x"`.

### E22.1 --- Expressões regulares (Exame 2022, pergunta 1)

#### (a) Começa por `ab`, acaba em `zz`, comprimento par

```
ab([a-z][a-z])*zz
```

`ab` e `zz` já somam 4 letras (par). Então o meio também tem de ter
comprimento par, e escreve-se como letras **aos pares**. `abzz` tem o meio
vazio; `abdefgzz` tem o meio `de` `fg`. `abczz` (comprimento 5) fica de
fora.

#### (b) Vírgula flutuante com expoente

```
[0-9]+\.[0-9]+[eE]-?[0-9]+
```

Mantissa com parte inteira e parte fracionária (os exemplos têm sempre as
duas), depois `e` ou `E` e um expoente inteiro com `-` opcional. Para
aceitar também `e+5`, troca `-?` por `[+\-]?`. Aceita os quatro exemplos;
rejeita `1e4` (sem ponto) e `1.2` (sem expoente).

## Aula 3 --- Implementação direta de um DFA em C

### Ex. 1 --- Estender `CLexer.c`

A versão completa, que passa os 5 testes de `tests/`, está em
`Praticas/Semana_1/scanner-c/src/CLexer.c`. Abaixo fica só o que cada
alínea acrescenta.

#### (a) Tokens `LBRACE` `{`, `RBRACE` `}` e `SEMICOLON` `;`

São tokens de um carácter só, com o mesmo padrão de `LPAREN`. Basta
acrescentar ao `enum` e ao `switch`:

```c
typedef enum { ID, NUM, REAL, SEMICOLON, COMMA, LPAREN, RPAREN,
               LBRACE, RBRACE, IF, INT, FLOAT, WHILE, FOR, END_OF_FILE } TokenType;
...
switch (c) {
  case '(': return LPAREN;
  case ')': return RPAREN;
  case ',': return COMMA;
  case ';': return SEMICOLON;   /* novo */
  case '{': return LBRACE;      /* novo */
  case '}': return RBRACE;      /* novo */
  ...
```

E também os `case` correspondentes em `printToken()`, para imprimir
`LBRACE`, etc.

#### (b) Palavras reservadas `WHILE`, `FOR`, `INT`, `FLOAT`

**Não** se criam estados novos para cada palavra. Lê-se o identificador
inteiro como já se fazia para `if`, e **no fim** compara-se o texto:

```c
token_value->text[k] = '\0';
if      (strcmp(token_value->text, "if")    == 0) return IF;
else if (strcmp(token_value->text, "for")   == 0) return FOR;
else if (strcmp(token_value->text, "while") == 0) return WHILE;
else if (strcmp(token_value->text, "int")   == 0) return INT;
else if (strcmp(token_value->text, "float") == 0) return FLOAT;
else return ID;
```

Isto implementa o *longest match* sem esforço: `integer` é lido
**inteiro** antes de comparar, e por isso dá `ID(integer)` e não
`INT ID(eger)`. O teste 2 verifica exatamente isso, e também que `WHILE`
em maiúsculas é `ID`.

#### (c) Aceitar `_` como letra

O `isalpha(c)` não aceita `_`. É preciso acrescentá-lo nos **dois**
sítios: no carácter inicial e no ciclo que lê o resto do identificador.

```c
else if (isalpha(c) || c == '_') {                  /* início */
    ...
    while (isalpha(c) || isdigit(c) || c == '_') {  /* resto  */
```

Se só se mudar o primeiro sítio, `a_bc` dá `ID(a)` seguido de `ID(_bc)`.
O teste 3 (`Abc123 a_bc123 _abc123`) apanha os dois erros.

#### (d) Token `REAL` (`0.5`, `123.45`)

Depois de ler os dígitos de um número, **se o carácter seguinte for `.`**,
continua-se no "estado" da parte decimal em vez de devolver `NUM`:

```c
if (isdigit(c)) {
    int val = 0; float fval = 0.0, divisor = 10.0;
    while (isdigit(c)) { val = 10 * val + c - '0'; c = getchar(); }

    if (c == '.') {                       /* estado novo: parte decimal */
        c = getchar();
        while (isdigit(c)) {
            fval += (c - '0') / divisor;
            divisor *= 10.0;
            c = getchar();
        }
        ungetc(c, stdin);
        token_value->fval = val + fval;
        return REAL;
    }
    ungetc(c, stdin);
    token_value->ival = val;
    return NUM;
}
```

**Traço de `123.375`:** `val` fica 1, 12, 123. Aparece o `.`. Depois:

- `3`: `fval` = 3/10 = 0.3
- `7`: `fval` = 0.3 + 7/100 = 0.37
- `5`: `fval` = 0.37 + 5/1000 = 0.375

Resultado: `REAL(123.375000)` $\checkmark$ (teste 4).

#### (e) Ignorar comentários `/* ... */` e `// ...`

Os comentários, tal como os espaços, **não** são tokens. Por isso
salta-se num ciclo, alternadamente, "espaços, comentário, espaços,
comentário...", até aparecer um carácter que começa um token a sério:

```c
for (;;) {
    while (isspace(c)) c = getchar();
    if (c != '/') break;                  /* não é comentário */
    int next = getchar();
    if (next == '*') {                    /* /* ... */
        c = getchar();
        for (;;) {
            while (c != '*' && c != EOF) c = getchar();
            if (c == EOF) { fprintf(stderr, "comentário não fechado\n"); exit(-1); }
            c = getchar();                /* o que vem depois do '*' */
            if (c == '/') { c = getchar(); break; }
            /* se for outro '*' (ex: "**/"), o while volta a testá-lo */
        }
    } else if (next == '/') {             /* // até ao fim da linha */
        c = next;
        while (c != '\n' && c != EOF) c = getchar();
    } else {                              /* '/' sozinho: devolve o next */
        ungetc(next, stdin);
        break;
    }
}
```

É o DFA da expressão regular da 2(c) escrito à mão. O "depois de um `*`,
se vier `/` fecha, senão continua" corresponde ao `"*"+ [^*/]` do miolo.
O `for (;;)` exterior trata `/* a */ // b` e comentários seguidos. O
teste 5 cobre os dois tipos.

#### (f) *Buffer overrun* nos identificadores

`text` tem 255 posições. Um identificador com 300 letras escrevia para
lá do fim do array, o que é comportamento indefinido: pode estragar a
memória ou fazer crashar o programa. A correção é só escrever enquanto
houver espaço, reservando um lugar para o `'\0'`:

```c
int k = 0;
while (isalpha(c) || isdigit(c) || c == '_') {
    if (k < sizeof(token_value->text) - 1) {   /* deixa espaço para o '\0' */
        token_value->text[k] = c;
        k++;
    }
    c = getchar();          /* continua a CONSUMIR o identificador todo */
}
token_value->text[k] = '\0';
```

O `getchar()` fica **fora** do `if`. O identificador é consumido todo
mesmo que não caiba, e só se truncam os caracteres guardados. Se se
parasse de ler, o resto do identificador apareceria como um segundo
token. Outra opção válida é dar erro
(`fprintf(stderr, "identificador demasiado longo")`), mas nunca escrever
fora do array.

## Aula 3 --- Flex

### Ex. 3 --- Reimplementar com `flex`

#### Ficheiro `lexer.l` completo e como testar

```lex
%{
#include <stdio.h>
%}
%option noyywrap
alpha    [_a-zA-Z]
digit    [0-9]
%%
[ \t\n]+                      { }
"("                           { printf("LPAREN "); }
")"                           { printf("RPAREN "); }
","                           { printf("COMMA "); }
";"                           { printf("SEMICOLON "); }
"{"                           { printf("LBRACE "); }
"}"                           { printf("RBRACE "); }
"if"                          { printf("IF "); }
"while"                       { printf("WHILE "); }
"for"                         { printf("FOR "); }
"int"                         { printf("INT "); }
"float"                       { printf("FLOAT "); }
{alpha}({alpha}|{digit})*     { printf("ID(%s) ", yytext); }
[0-9]+                        { printf("NUM(%d) ", atoi(yytext)); }
[0-9]+"."[0-9]*               { printf("REAL(%f) ", atof(yytext)); }
"//".*                        { }
"/*"([^*]|"*"+[^*/])*"*"+"/"  { }
%%
int main(void) {
  yylex();
  printf("\n");
  return 0;
}
```

```
$ flex lexer.l && gcc lex.yy.c -o Lexer
$ ./Lexer < tests/input1.txt
```

Este ficheiro (é o que está em `scanner-c/lexer.l`) dá a saída esperada
nos 5 testes.

**Pontos a verificar:**

- **Ordem (first match):** `"if"` e as outras palavras reservadas estão
  **antes** de `{alpha}(...)*`. Com `if`, as duas regras casam 2
  caracteres e ganha a primeira da lista, que é `IF`.
- **Longest match:** com `iffy`, a regra de `ID` casa 4 caracteres e
  `"if"` só 2. Ganha a mais comprida, e sai `ID(iffy)`, **não**
  `IF ID(fy)`. Testado: `echo "iffy if_" | ./Lexer` dá `ID(iffy) ID(if_)`.
- `"//".*`: no flex o `.` não aceita `\n`, por isso isto pára no fim da
  linha, como se quer.
- O comentário multi-linha é **exatamente** a expressão da 2(c).
- Sem `%option noyywrap` é preciso definir `yywrap()` ou ligar com `-lfl`.
- Esta versão de `REAL` aceita `5.` (zero dígitos depois do ponto) e não
  tem notação científica. `12.5e3` sai como `REAL(12.5) ID(e3)`. Para
  tratar a 2(b), troca a regra de `REAL` pela expressão dessa alínea.

## Aula 4 --- Escrever uma gramática para uma linguagem

### Ex. 1 --- Escrever gramáticas (Folha lab. 3)

Terminais indicados em cada alínea; símbolo inicial $S$.

#### (b) Mesmo número de `a`s e `b`s, por qualquer ordem

$$S \to a\,S\,b\,S \mid b\,S\,a\,S \mid \varepsilon$$

**Porque é que gera todas as palavras certas.** Seja $w$ não vazia com
tantos `a`s como `b`s. Lê-se $w$ da esquerda para a direita, contando
$d = (\text{nº de a's}) - (\text{nº de b's})$ já lidos. No fim $d=0$.

- Se $w$ começa por `a`, $d$ passa a 1. Há um **primeiro** ponto em que
  $d$ volta a 0, e esse passo tem de ser um `b` (só um `b` faz $d$
  descer). Então $w = a\,u\,b\,v$, em que:
  - $u$ (entre o `a` e esse `b`) começa e acaba com $d=1$, logo tem
    tantos `a`s como `b`s;
  - $v$ (o resto) vai de $d=0$ a $d=0$, logo também.

  Isto é exatamente $S\to a\,S\,b\,S$, com o primeiro $S$ a gerar $u$ e o
  segundo a gerar $v$ (por indução, porque são mais curtas).
- Se $w$ começa por `b`, é simétrico: $w = b\,u\,a\,v$, $S\to b\,S\,a\,S$.

**Porque é que não gera palavras erradas.** Cada produção acrescenta um
`a` e um `b` (ou nada), por isso as contagens ficam sempre iguais.

**Exemplo:** `abba`. Começa por `a`; $d$ vale 1, 0 depois de `ab`: $u=\varepsilon$,
$v=$ `ba`.
$$S \Rightarrow a\underline{S}bS \Rightarrow ab\underline{S} \Rightarrow abb\underline{S}aS \Rightarrow abba\underline{S} \Rightarrow abba$$
(o segundo, o quarto e o quinto passos usam $S\to\varepsilon$; o terceiro
usa $S\to bSaS$ para gerar `ba`).

Verificado por força bruta: gera exatamente as palavras certas até
comprimento 8. Também serve $S\to SS\mid aSb\mid bSa\mid\varepsilon$, mas
essa é **ambígua** (por causa de $S\to SS$, como o $S\to S;S$ do Ex. 2).

#### (c) Parêntesis casados

$$S \to (\,S\,)\,S \mid \varepsilon$$

É a mesma ideia da alínea (b), com `(` no papel de `a` e `)` no papel de
`b`, mas **só com a primeira produção**: uma palavra casada nunca pode
começar por `)`. Uma palavra não vazia começa por `(`; esse `(` fecha
num certo `)`. O que está lá dentro é casado (é o primeiro $S$) e o que
vem depois também (é o segundo $S$).

**Exemplo:** `(()(()))`. O primeiro `(` fecha no último `)`: dentro está
`()(())`, depois não há nada.
$$\begin{aligned}
S &\Rightarrow (S)S \Rightarrow ((S)S)S \Rightarrow (()S)S \Rightarrow (()(S)S)S\\
&\Rightarrow (()((S)S)S)S \Rightarrow (()(()S)S)S \Rightarrow (()(())S)S\\
&\Rightarrow (()(()))S \Rightarrow (()(()))
\end{aligned}$$
(derivação mais à esquerda; os passos 3, 6, 7, 8 e 9 usam $S\to\varepsilon$).

As palavras rejeitadas do enunciado não se geram: `)` e `)(` começam por
`)`; `(` e `(()` têm mais `(` do que `)`; `()())` tem mais `)`. Esta é
a gramática que a Aula 5 usa como exemplo para a análise LR.

#### (e) `((0|1)+"."(0|1)*)|((0|1)*"."(0|1)+)`

Terminais `0`, `1` e `.`. Pela tabela "de expressão regular para
gramática" do resumo, um não-terminal por sub-expressão:

$$\begin{aligned}
S &\to P\ .\ Q \mid Q\ .\ P && \text{a alternativa de topo}\\
P &\to D\,P \mid D && (0|1)^+\text{: um ou mais dígitos}\\
Q &\to D\,Q \mid \varepsilon && (0|1)^*\text{: zero ou mais dígitos}\\
D &\to 0 \mid 1 && \text{um dígito}
\end{aligned}$$

- `10.` vem de $S\to P.Q$, com $P$ a gerar `10` e $Q\to\varepsilon$.
- `.1` vem de $S\to Q.P$, com $Q\to\varepsilon$ e $P$ a gerar `1`.
- `.` sozinho não se gera: as duas alternativas precisam de pelo menos
  um dígito ($P$ nunca é vazio).

A gramática é ambígua (`1.0` vem das duas alternativas), tal como a
própria expressão regular; o enunciado não pede mais. Uma versão não
ambígua com a mesma linguagem é $S\to P\,.\,Q \mid .\,P$ ("pelo menos um
dígito antes do ponto" ou "nenhum antes e pelo menos um depois").
Ambas verificadas por força bruta até comprimento 7.

## Aula 4 --- Ambiguidade

### Ex. 2 --- Programas sequenciais (Folha lab. 3, também exercício dos slides)

$S \to S;S \mid \texttt{ident}=E \mid \texttt{ident}{+}{+}$ e
$E \to \texttt{ident} \mid \texttt{num} \mid E+E$.

#### (a) Mostrar que é ambígua (e encontrar mais do que um exemplo)

Há dois sítios diferentes onde a ambiguidade aparece.

**Exemplo 1, nas instruções ($S \to S;S$).** Frase: `a=1; b=2; c++`. Tem **duas** árvores sintáticas diferentes. Nas
duas, a raiz é $S \to S;S$, e o que muda é onde fica o segundo `;`:

- **agrupar à esquerda:** `(a=1; b=2); c++`
  $$S \Rightarrow \underline{S};S \Rightarrow (S;S);S \Rightarrow \dots$$
  O filho esquerdo da raiz é outro $S;S$.
- **agrupar à direita:** `a=1; (b=2; c++)`
  $$S \Rightarrow S;\underline{S} \Rightarrow S;(S;S) \Rightarrow \dots$$
  O filho direito da raiz é outro $S;S$.

Duas árvores diferentes para a mesma frase chegam para a gramática ser
ambígua. (Aqui as duas leituras executam o mesmo, mas a gramática
continua a ser ambígua.)

**Exemplo 2, nas expressões ($E \to E+E$).** Frase: `x = a+b+c`. É o mesmo problema de `E → E+E` do resumo:

- `x = (a+b)+c`: o $E$ de topo é $E+E$ e o seu filho **esquerdo** é
  outro $E+E$.
- `x = a+(b+c)`: o filho **direito** é que é outro $E+E$.

São duas árvores diferentes para a mesma frase.

#### (b) Reescrever a gramática sem ambiguidade

Aplica-se a técnica do resumo (recursão à esquerda, que dá associatividade
à esquerda) **nos dois sítios**, introduzindo um não-terminal novo para
cada nível:

$$
\begin{aligned}
S &\to S\,;\,I \mid I \\
I &\to \texttt{ident} = E \mid \texttt{ident}{+}{+} \\
E &\to E + T \mid T \\
T &\to \texttt{ident} \mid \texttt{num}
\end{aligned}
$$

- $I$ é "uma instrução só". Numa sequência, o lado direito de cada `;` é
  sempre uma instrução, e por isso `a=1; b=2; c++` só tem a leitura
  `(a=1; b=2); c++`.
- $T$ é "uma parcela". O lado direito de cada `+` é sempre uma parcela, e
  por isso `a+b+c` só tem a leitura `(a+b)+c`.

A linguagem é a mesma: continuam a gerar-se todas as sequências de uma ou
mais instruções, e todas as somas de uma ou mais parcelas. Só se retirou
a escolha de agrupamento.

### E24.2 --- Ambiguidade e precedência (Exame 2024, pergunta 2)

$E\to E+E \mid E*E \mid (E) \mid \texttt{num}$.

#### (a) Mostrar que é ambígua

Uma gramática é ambígua se **uma** frase tem **duas** árvores de derivação
(o mesmo que duas derivações mais à esquerda). Com `1+2*3`:

1. $E \Rightarrow E+E \Rightarrow 1+E \Rightarrow 1+E*E \Rightarrow
   1+2*E \Rightarrow 1+2*3$;
2. $E \Rightarrow E*E \Rightarrow E+E*E \Rightarrow 1+E*E \Rightarrow
   1+2*E \Rightarrow 1+2*3$.

![As duas árvores de 1+2\*3: à esquerda 1+(2\*3), à direita (1+2)\*3](figuras/sol_arv_amb_exame2024.svg){width=80%}

A primeira começa por $E\to E+E$ e lê `1+(2*3)` = 7; a segunda começa por
$E\to E*E$ e lê `(1+2)*3` = 9. Duas árvores para a mesma frase: **a
gramática é ambígua.**

**Escreves no exame:** as duas árvores de `1+2*3` e "a mesma frase tem duas árvores, logo a gramática é ambígua".

#### (b) Gramática não ambígua

Um não-terminal por nível de precedência, do mais fraco (o inicial) para
o mais forte. Associatividade **à esquerda** (recursão à esquerda):

$$E\to E+T \mid T \qquad T\to T*F \mid F \qquad F\to (E)\mid\texttt{num}$$

- O `+` só aparece na regra de $E$ e o `*` só na de $T$. Um `*` fica
  sempre **abaixo** de um `+` na árvore: `*` tem mais prioridade.
- Em $E\to E+T$ o lado direito é um $T$, que não pode ter `+` sem
  parênteses. Por isso `1+2+3` só se lê `(1+2)+3`: associatividade à
  esquerda.
- Os parênteses voltam a $E$ e deixam pôr qualquer expressão lá dentro.

À direita seria $E\to T+E\mid T$ e $T\to F*T\mid F$. Verificado por força
bruta: as duas gramáticas geram as mesmas frases até 7 *tokens*, e a nova
dá no máximo uma árvore a cada uma.

**Escreves no exame:** as três linhas da gramática e "associatividade à esquerda".

## Aula 5 --- Autómato e tabela LR(0)

### Ex. 4 --- Extensão da gramática de parêntesis (Folha lab. 3)

$E \to (L) \mid \texttt{a}$ e $L \to L,E \mid E$. Produções numeradas,
com a produção nova: (0) $S'\to E\,\$$, (1) $E\to(L)$, (2) $E\to\texttt{a}$,
(3) $L\to L,E$, (4) $L\to E$.

#### (a) Derivação de `((a),a,(a,a))`

A palavra é um $E$ da forma `( L )`, e o $L$ de fora é a lista
`(a)`, `a`, `(a,a)` (três $E$ separados por vírgulas). Derivação mais à
esquerda (sublinhado: o não-terminal que vai ser substituído):

$$\begin{aligned}
\underline{E} &\Rightarrow (\underline{L}) && E\to(L)\\
&\Rightarrow (\underline{L},E) && L\to L,E\\
&\Rightarrow (\underline{L},E,E) && L\to L,E\\
&\Rightarrow (\underline{E},E,E) && L\to E\\
&\Rightarrow ((\underline{L}),E,E) && E\to(L)\\
&\Rightarrow ((\underline{E}),E,E) && L\to E\\
&\Rightarrow ((a),\underline{E},E) && E\to a\\
&\Rightarrow ((a),a,\underline{E}) && E\to a\\
&\Rightarrow ((a),a,(\underline{L})) && E\to(L)\\
&\Rightarrow ((a),a,(\underline{L},E)) && L\to L,E\\
&\Rightarrow ((a),a,(\underline{E},E)) && L\to E\\
&\Rightarrow ((a),a,(a,\underline{E})) && E\to a\\
&\Rightarrow ((a),a,(a,a)) && E\to a
\end{aligned}$$

Repara que uma lista de $n$ elementos usa $L\to L,E$ $(n-1)$ vezes e
depois $L\to E$ uma vez: é a recursão à esquerda a construir a lista da
direita para a esquerda.

#### (b) Autómato LR(0)

**Estado 0** = fecho($\{S'\to\bullet E\,\$\}$). Ponto antes de $E$: entram
$E\to\bullet(L)$ e $E\to\bullet\texttt{a}$ (ponto antes de terminais:
pára). $0 = \{S'\to\bullet E\,\$,\ E\to\bullet(L),\ E\to\bullet\texttt{a}\}$.

- goto(0, `(`) = fecho($\{E\to(\bullet L)\}$). Ponto antes de $L$: entram
  $L\to\bullet L,E$ e $L\to\bullet E$. Em $L\to\bullet L,E$ o ponto está
  outra vez antes de $L$, mas esses items já lá estão. Em $L\to\bullet E$
  o ponto está antes de $E$: entram $E\to\bullet(L)$ e $E\to\bullet\texttt{a}$.
  **Estado 1** $= \{E\to(\bullet L),\ L\to\bullet L,E,\ L\to\bullet E,\
  E\to\bullet(L),\ E\to\bullet\texttt{a}\}$.
- goto(0, `a`) = $\{E\to\texttt{a}\bullet\}$: **estado 2**.
- goto(0, $E$) = $\{S'\to E\bullet\$\}$: **estado 3**.

**Transições de 1:**

- goto(1, `(`): de $E\to\bullet(L)$ vem $E\to(\bullet L)$, cujo fecho é o
  **estado 1**.
- goto(1, `a`) = **estado 2**.
- goto(1, $E$): de $L\to\bullet E$ vem $\{L\to E\bullet\}$: **estado 4**.
- goto(1, $L$): **dois** items têm o ponto antes de $L$: $E\to(\bullet L)$
  e $L\to\bullet L,E$. Avançam os dois: $\{E\to(L\bullet),\ L\to L\bullet,E\}$
  (pontos antes de terminais: o fecho não junta nada). **Estado 5**.

**Transições de 5:**

- goto(5, `)`) = $\{E\to(L)\bullet\}$: **estado 6**.
- goto(5, `,`) = fecho($\{L\to L,\bullet E\}$). Ponto antes de $E$: entram
  $E\to\bullet(L)$ e $E\to\bullet\texttt{a}$. **Estado 7**.

**Transições de 7:** goto(7, `(`) = **estado 1**; goto(7, `a`) = **estado 2**;
goto(7, $E$) = $\{L\to L,E\bullet\}$: **estado 8**.

Os estados 2, 4, 6 e 8 só têm um item completo (sem transições) e o
estado 3 só tem a transição por \$ (accept). Total: estados 0 a 8.

![Autómato LR(0) do Exercício 4](figuras/sol_lr0_dfa_EL.svg){width=100%}

#### (c) É LR(0)? Tabela de *parsing*

**É LR(0).** Um conflito só pode aparecer num estado com um item completo
e mais alguma coisa. Os estados com item completo são 2, 4, 6 e 8, e
cada um tem **só esse item** (nenhum *shift*, nenhum outro *reduce*).
Os estados com *shifts* (0, 1, 5, 7) não têm items completos. Logo não
há conflitos.

Tabela (*reduce* em todas as colunas terminais, porque é LR(0)):

| | ( | ) | a | , | \$ | E | L |
|---|---|---|---|---|---|---|---|
| 0 | s1 | | s2 | | | g3 | |
| 1 | s1 | | s2 | | | g4 | g5 |
| 2 | r2 | r2 | r2 | r2 | r2 | | |
| 3 | | | | | a | | |
| 4 | r4 | r4 | r4 | r4 | r4 | | |
| 5 | | s6 | | s7 | | | |
| 6 | r1 | r1 | r1 | r1 | r1 | | |
| 7 | s1 | | s2 | | | g8 | |
| 8 | r3 | r3 | r3 | r3 | r3 | | |

O estado 5 é o único que podia parecer perigoso (dois items), mas os dois
têm o ponto antes de um terminal diferente (`)` e `,`): são dois *shifts*
em colunas diferentes.

### Ex. 5 --- Declarações de variáveis em C (Folha lab. 3)

Produções numeradas: (0) $S'\to Decl\,\$$, (1) $Decl\to Type\ Varlist\ ;$,
(2) $Type\to\texttt{int}$, (3) $Type\to\texttt{float}$,
(4) $Varlist\to Varlist\,,\,\texttt{ident}$, (5) $Varlist\to\texttt{ident}$.

#### (a) Autómato LR e tabela LR(0)

**Estado 0** = fecho($\{S'\to\bullet Decl\,\$\}$). Ponto antes de $Decl$:
entra $Decl\to\bullet Type\ Varlist\ ;$. Aí o ponto está antes de $Type$:
entram $Type\to\bullet\texttt{int}$ e $Type\to\bullet\texttt{float}$.

- goto(0, `int`) = $\{Type\to\texttt{int}\bullet\}$: **estado 1**.
- goto(0, `float`) = $\{Type\to\texttt{float}\bullet\}$: **estado 2**.
- goto(0, $Decl$) = $\{S'\to Decl\bullet\$\}$: **estado 3**.
- goto(0, $Type$) = fecho($\{Decl\to Type\bullet Varlist\ ;\}$). Ponto
  antes de $Varlist$: entram $Varlist\to\bullet Varlist,\texttt{ident}$ e
  $Varlist\to\bullet\texttt{ident}$. **Estado 4**.

**Transições de 4:**

- goto(4, `ident`) = $\{Varlist\to\texttt{ident}\bullet\}$: **estado 5**.
- goto(4, $Varlist$): avançam $Decl\to Type\bullet Varlist\ ;$ e
  $Varlist\to\bullet Varlist,\texttt{ident}$. **Estado 6** $=
  \{Decl\to Type\ Varlist\bullet ;,\ Varlist\to Varlist\bullet,\texttt{ident}\}$.

**Transições de 6:** goto(6, `,`) = $\{Varlist\to Varlist,\bullet\texttt{ident}\}$:
**estado 7**; goto(6, `;`) = $\{Decl\to Type\ Varlist\ ;\bullet\}$: **estado 8**.

**Transições de 7:** goto(7, `ident`) = $\{Varlist\to Varlist,\texttt{ident}\bullet\}$:
**estado 9**.

![Autómato LR(0) do Exercício 5](figuras/sol_lr0_dfa_Decl.svg){width=100%}

Tabela LR(0) (`id` = `ident`). Os estados com item completo (1, 2, 5, 8,
9) só têm esse item, por isso não há conflitos: a gramática é LR(0).

| | int | float | , | ; | id | \$ | Decl | Type | Varlist |
|---|---|---|---|---|---|---|---|---|---|
| 0 | s1 | s2 | | | | | g3 | g4 | |
| 1 | r2 | r2 | r2 | r2 | r2 | r2 | | | |
| 2 | r3 | r3 | r3 | r3 | r3 | r3 | | | |
| 3 | | | | | | a | | | |
| 4 | | | | | s5 | | | | g6 |
| 5 | r5 | r5 | r5 | r5 | r5 | r5 | | | |
| 6 | | | s7 | s8 | | | | | |
| 7 | | | | | s9 | | | | |
| 8 | r1 | r1 | r1 | r1 | r1 | r1 | | | |
| 9 | r4 | r4 | r4 | r4 | r4 | r4 | | | |

#### (b) Simulação para `int x,y,z;`

O analisador lexical entrega `int id , id , id ;` e acrescenta-se o \$.

| Estados | Símbolos | Entrada | Ação |
|:--|:--|--:|:------------|
| 0 | $\varepsilon$ | `int id,id,id;$` | s1 |
| 0 1 | int | `id,id,id;$` | r2: tira 1, topo 0, (0,Type) = g4 |
| 0 4 | Type | `id,id,id;$` | s5 |
| 0 4 5 | Type id | `,id,id;$` | r5: tira 1, topo 4, (4,Varlist) = g6 |
| 0 4 6 | Type Varlist | `,id,id;$` | s7 |
| 0 4 6 7 | Type Varlist , | `id,id;$` | s9 |
| 0 4 6 7 9 | Type Varlist , id | `,id;$` | r4: tira 3, topo 4, (4,Varlist) = g6 |
| 0 4 6 | Type Varlist | `,id;$` | s7 |
| 0 4 6 7 | Type Varlist , | `id;$` | s9 |
| 0 4 6 7 9 | Type Varlist , id | `;$` | r4: tira 3, topo 4, (4,Varlist) = g6 |
| 0 4 6 | Type Varlist | `;$` | s8 |
| 0 4 6 8 | Type Varlist ; | `$` | r1: tira 3, topo 0, (0,Decl) = g3 |
| 0 3 | Decl | `$` | accept |

Repara no padrão da lista: o primeiro `x` vira $Varlist$ com a regra 5,
e cada `, id` seguinte é "colado" à lista com a regra 4. Os *reduce*
lidos de baixo para cima dão a derivação mais à direita:
$Decl \Rightarrow Type\ Varlist\,; \Rightarrow Type\ Varlist,\texttt{z}\,;
\Rightarrow Type\ Varlist,\texttt{y},\texttt{z}\,; \Rightarrow
Type\ \texttt{x},\texttt{y},\texttt{z}\,; \Rightarrow \texttt{int x,y,z;}$

## Aula 5 --- Análise SLR(1)

### Ex. 3 --- SLR(1) (Folha lab. 3, também Exercício 2 dos slides)

$T\to R$, $T\to aTc$, $R\to\varepsilon$, $R\to bR$. Produções numeradas
como na tabela dos slides: (0) $T'\to T\,\$$, (1) $T\to R$, (2) $T\to aTc$,
(3) $R\to\varepsilon$, (4) $R\to bR$.

#### (b) Autómato, tabela SLR(1) e conflitos LR(0)

**1. Autómato.**

**Estado 0** = fecho($\{T'\to\bullet T\,\$\}$). Ponto antes de $T$: entram
$T\to\bullet R$ e $T\to\bullet aTc$. Em $T\to\bullet R$ o ponto está antes
de $R$: entram $R\to\bullet$ e $R\to\bullet bR$.
$0 = \{T'\to\bullet T\,\$,\ T\to\bullet R,\ T\to\bullet aTc,\ R\to\bullet,\ R\to\bullet bR\}$.

- goto(0, `a`) = fecho($\{T\to a\bullet Tc\}$): ponto antes de $T$, entram
  $T\to\bullet R$, $T\to\bullet aTc$, e por causa do primeiro, $R\to\bullet$
  e $R\to\bullet bR$. **Estado 1**.
- goto(0, `b`) = fecho($\{R\to b\bullet R\}$): ponto antes de $R$, entram
  $R\to\bullet$ e $R\to\bullet bR$. **Estado 2**.
- goto(0, $T$) = $\{T'\to T\bullet\$\}$: **estado 3**.
- goto(0, $R$) = $\{T\to R\bullet\}$: **estado 4**.

**Transições de 1:** goto(1, `a`) = fecho($\{T\to a\bullet Tc\}$) = **estado 1**;
goto(1, `b`) = **estado 2**; goto(1, $T$) = $\{T\to aT\bullet c\}$: **estado 5**;
goto(1, $R$) = $\{T\to R\bullet\}$ = **estado 4**.

**Transições de 2:** goto(2, `b`) = fecho($\{R\to b\bullet R\}$) = **estado 2**;
goto(2, $R$) = $\{R\to bR\bullet\}$: **estado 6**.

**Transições de 5:** goto(5, `c`) = $\{T\to aTc\bullet\}$: **estado 7**.
Os estados 3, 4, 6 e 7 não têm mais transições.

![Autómato LR(0) do Exercício 3(b); a rosa, os estados com conflitos LR(0)](figuras/sol_lr0_dfa_TR.svg){width=100%}

**2. Não é LR(0).** Na tabela LR(0), o item completo $R\to\bullet$
(produção 3) dos estados 0, 1 e 2 põe r3 em **todas** as colunas
terminais, incluindo as que já têm *shifts*:

| | a | b | c | \$ | T | R |
|---|---|---|---|---|---|---|
| 0 | **s1, r3** | **s2, r3** | r3 | r3 | g3 | g4 |
| 1 | **s1, r3** | **s2, r3** | r3 | r3 | g5 | g4 |
| 2 | r3 | **s2, r3** | r3 | r3 | | g6 |
| 3 | | | | a | | |
| 4 | r1 | r1 | r1 | r1 | | |
| 5 | | | s7 | | | |
| 6 | r4 | r4 | r4 | r4 | | |
| 7 | r2 | r2 | r2 | r2 | | |

Há **cinco conflitos shift/reduce**: (0,a), (0,b), (1,a), (1,b), (2,b).
Por exemplo, em (0,a) o analisador não sabe se começa um $aTc$ (*shift*)
ou se declara que o $R$ ali é vazio (*reduce*). Logo **não é LR(0)**.

**3. FOLLOW.** Ocorrências de não-terminais nos lados direitos:

- $T'\to\underline{T}\,\$$: $\$ \in$ FOLLOW($T$).
- $T\to a\underline{T}c$: $c \in$ FOLLOW($T$).
- $T\to\underline{R}$: $R$ no fim, junta FOLLOW($T$) a FOLLOW($R$).
- $R\to b\underline{R}$: $R$ no fim, junta FOLLOW($R$) a FOLLOW($R$) (nada).

Primeira passagem: FOLLOW($T$) = $\{\$, c\}$, e FOLLOW($R$) recebe
FOLLOW($T$) = $\{\$, c\}$. Segunda passagem: nada muda.
**FOLLOW($T$) = FOLLOW($R$) = $\{c, \$\}$.**

**4. Tabela SLR(1).** Os *reduce* só vão para as colunas `c` e \$ (o
FOLLOW do lado esquerdo, que aqui é igual para $T$ e $R$):

| | a | b | c | \$ | T | R |
|---|---|---|---|---|---|---|
| 0 | s1 | s2 | r3 | r3 | g3 | g4 |
| 1 | s1 | s2 | r3 | r3 | g5 | g4 |
| 2 | | s2 | r3 | r3 | | g6 |
| 3 | | | | a | | |
| 4 | | | r1 | r1 | | |
| 5 | | | s7 | | | |
| 6 | | | r4 | r4 | | |
| 7 | | | r2 | r2 | | |

**Sem conflitos: a gramática é SLR(1).** Os conflitos desapareceram
porque `a` e `b` não estão em FOLLOW($R$): se o próximo símbolo é `a` ou
`b`, um $R$ vazio nunca estaria certo ali.

**Comparação com a tabela dos slides.** É a mesma tabela com outra
numeração: os estados 1, 2, 3, 4 daqui são os 3, 4, 1, 2 dos slides
(0, 5, 6, 7 coincidem). É esta a "tabela diferente mas sem conflitos"
de que os slides falam.

### E24.3 --- SLR(1) de uma gramática de tipos (Exame 2024, pergunta 3)

Produções numeradas: (0) $S\to T\,\$$, (1) $T\to B\texttt{->}T$,
(2) $T\to B$, (3) $B\to\texttt{int}$, (4) $B\to\texttt{bool}$.

#### (a) NULLABLE, FIRST e FOLLOW

**Equações**, uma por produção:

| Produção | NULLABLE | FIRST | FOLLOW |
|:--|:--|:--|:--|
| $S\to T\,\$$ | $N(S)\supseteq N(T)\wedge\text{falso}$ | $F(S)\supseteq F(T)$ | $\$\in FW(T)$ |
| $T\to B\texttt{->}T$ | $N(T)\supseteq N(B)\wedge\text{falso}\wedge N(T)$ | $F(T)\supseteq F(B)$ | $\texttt{->}\in FW(B)$; $FW(T)\subseteq FW(T)$ |
| $T\to B$ | $N(T)\supseteq N(B)$ | $F(T)\supseteq F(B)$ | $FW(T)\subseteq FW(B)$ |
| $B\to\texttt{int}$ | falso | $\texttt{int}\in F(B)$ | |
| $B\to\texttt{bool}$ | falso | $\texttt{bool}\in F(B)$ | |

($N$ = NULLABLE, $F$ = FIRST, $FW$ = FOLLOW.) Em $T\to B\texttt{->}T$ só
conta FIRST($B$), porque $B$ não é anulável.

**Solução mínima:**

- NULLABLE: $B$ = falso (as duas regras têm um terminal), logo $T$ =
  falso e $S$ = falso.
- FIRST($B$) = FIRST($T$) = FIRST($S$) = $\{\texttt{int},\texttt{bool}\}$.
- FOLLOW($T$) = $\{\$\}$; FOLLOW($B$) = $\{\texttt{->}\}\cup$ FOLLOW($T$)
  = $\{\texttt{->},\$\}$.

**Escreves no exame:** a tabela das equações e os três resultados.

#### (b) Autómatos e tabela SLR(1)

**NFA:** um estado por item. Arco $X$ de $A\to\alpha\bullet X\beta$ para
$A\to\alpha X\bullet\beta$; arco ε de $A\to\alpha\bullet B\beta$ para
cada $B\to\bullet\gamma$.

![NFA LR(0) do E24.3 (ε a tracejado)](figuras/sol_lr0_nfa_exame2024.svg){width=100%}

**DFA** (construção por subconjuntos: cada estado é o fecho-ε dos itens):

- **0** = fecho($S\to\bullet T\$$) = $\{S\to\bullet T\$,\ T\to\bullet
  B\texttt{->}T,\ T\to\bullet B,\ B\to\bullet\texttt{int},\ B\to\bullet
  \texttt{bool}\}$.
- goto(0, $T$) = $\{S\to T\bullet\$\}$ = **1**; goto(0, $B$) =
  $\{T\to B\bullet\texttt{->}T,\ T\to B\bullet\}$ = **2**;
  goto(0, `int`) = $\{B\to\texttt{int}\bullet\}$ = **3**; goto(0, `bool`)
  = $\{B\to\texttt{bool}\bullet\}$ = **4**.
- goto(2, `->`) = fecho($T\to B\texttt{->}\bullet T$) = $\{T\to
  B\texttt{->}\bullet T$ + os 4 itens de 0 menos o de $S\}$ = **5**.
- goto(5, $T$) = $\{T\to B\texttt{->}T\bullet\}$ = **6**; goto(5, $B$) =
  2, goto(5, `int`) = 3, goto(5, `bool`) = 4.

![DFA LR(0) do E24.3; a rosa, o estado com conflito LR(0)](figuras/sol_lr0_dfa_exame2024.svg){width=100%}

**Tabela SLR(1).** *Shift*/*goto* pelos arcos; *reduce* $A\to\gamma$ só
nas colunas de FOLLOW($A$): r2 em FOLLOW($T$) = {\$}, r3 e r4 em
FOLLOW($B$) = {`->`, \$}, r1 em {\$}.

| | `->` | `int` | `bool` | \$ | $T$ | $B$ |
|---|---|---|---|---|---|---|
| 0 | | s3 | s4 | | g1 | g2 |
| 1 | | | | a | | |
| 2 | s5 | | | r2 | | |
| 3 | r3 | | | r3 | | |
| 4 | r4 | | | r4 | | |
| 5 | | s3 | s4 | | g6 | g2 |
| 6 | | | | r1 | | |

**Escreves no exame:** as produções numeradas de (0) a (4), o NFA, o DFA e a tabela. Podes numerar os estados por outra ordem.

#### (c) LR(0)? SLR(1)?

- **Não é LR(0).** Na tabela LR(0) o *reduce* vai para **todas** as
  colunas terminais. O estado 2 tem $T\to B\bullet$ (r2 em todas) e
  $T\to B\bullet\texttt{->}T$ (s5 em `->`): conflito **shift/reduce** em
  (2, `->`).
- **É SLR(1).** Com FOLLOW, r2 só fica em \$, porque `->` ∉ FOLLOW($T$).
  A tabela acima não tem nenhuma célula com duas ações.

**Gramática ou linguagem?** A resposta esperada é a de cima. Em rigor, a
tabela só fala desta **gramática**: a mesma linguagem tem a gramática
$S\to T\,\$$, $T\to T\,\texttt{->}\,B\mid B$, que é LR(0).

**Escreves no exame:** "Não é LR(0): no estado 2, com `->`, há *shift* (s5) e *reduce* (r2). É SLR(1): `->` não está em FOLLOW($T$), por isso r2 fica só na coluna \$ e nenhuma célula tem duas ações."

### E23.3 --- SLR(1) de listas de números (Exame 2023, pergunta 3)

Produções: (0) $S\to T\,\$$, (1) $T\to\texttt{num}$, (2) $T\to(L)$, (3) $L\to LT$,
(4) $L\to\varepsilon$.

#### (a) NULLABLE, FIRST e FOLLOW
**Passo 1: NULLABLE** (quem pode dar a sequência vazia). Um terminal nunca
é anulável; ε é sempre.

- NULLABLE($S$) = NULLABLE($T$) ∧ NULLABLE(\$) = **False**, porque \$ é terminal.
- NULLABLE($T$) = NULLABLE(`num`) ∨ NULLABLE($(L)$) = **False**: as duas
  produções têm terminais.
- NULLABLE($L$) = NULLABLE($LT$) ∨ NULLABLE(ε) = **True**, por causa de $L\to\varepsilon$.

**Passo 2: FIRST** (por que terminais pode começar). Olha-se para o primeiro
símbolo; se for anulável, junta-se também o seguinte.

- FIRST($S$) = FIRST($T$).
- FIRST($T$) = {`num`} ∪ {`(`}.
- FIRST($L$) = FIRST($L$) ∪ FIRST($T$). O FIRST($T$) entra porque $L$ é
  anulável: a lista pode começar logo pelo $T$.

Solução mínima: FIRST($S$) = FIRST($T$) = FIRST($L$) = {`num`, `(`}.

**Passo 3: FOLLOW** (o que pode vir a seguir). Procura-se cada não-terminal
nos lados direitos.

| Produção | Equação | Porquê |
|:--|:--|:--|
| $S\to T\,\$$ | FOLLOW($T$) ⊇ {\$} | a seguir a $T$ vem \$ |
| $T\to(L)$ | FOLLOW($L$) ⊇ {`)`} | a seguir a $L$ vem `)` |
| $L\to LT$ | FOLLOW($L$) ⊇ FIRST($T$) | a seguir a $L$ vem $T$ |
| $L\to LT$ | FOLLOW($T$) ⊇ FOLLOW($L$) | $T$ está no fim de $L$ |

$T\to\texttt{num}$ e $L\to\varepsilon$ não têm não-terminais à direita: não dão equações.

Solução mínima: FOLLOW($L$) = {`)`, `num`, `(`} e
FOLLOW($T$) = {\$} ∪ FOLLOW($L$) = {\$, `)`, `num`, `(`}. $S$ não aparece em
nenhum lado direito: FOLLOW($S$) = ∅.

**Escreves no exame:** as equações dos três passos e esta tabela.

| | NULLABLE | FIRST | FOLLOW |
|:--|:--|:--|:--|
| $S$ | False | `num`, `(` | ∅ |
| $T$ | False | `num`, `(` | \$, `)`, `num`, `(` |
| $L$ | True | `num`, `(` | `)`, `num`, `(` |

#### (b) NFA, DFA e tabela SLR(1)
**Passo 1: NFA.** Um estado por item (produção com um ponto). Há dois tipos
de arco:

- com um símbolo: o ponto passa por cima desse símbolo;
- com ε: se o ponto está antes de um não-terminal, vai para as produções
  dele com o ponto no início.

![NFA LR(0) do E23.3](figuras/sol_lr0_nfa_exame2023n.svg){width=100%}

**Passo 2: DFA.** Juntam-se num só estado os itens ligados por ε (o fecho).
Depois faz-se um arco por cada símbolo a seguir ao ponto.

- **0** = $\{S\to\bullet T\$,\ T\to\bullet\texttt{num},\ T\to\bullet(L)\}$.
  O ponto está antes de $T$, por isso entram as produções de $T$.
- De 0, com $T$: **1** = $\{S\to T\bullet\$\}$. Com `num`: **2** =
  $\{T\to\texttt{num}\bullet\}$. Com `(`: **3**.
- **3** = $\{T\to(\bullet L),\ L\to\bullet LT,\ L\to\bullet\}$. O ponto está
  antes de $L$, por isso entram as produções de $L$. Em $L\to\varepsilon$ não
  há nada para ler: o item já está completo.
- De 3, com $L$: **4** = $\{T\to(L\bullet),\ L\to L\bullet T,\
  T\to\bullet\texttt{num},\ T\to\bullet(L)\}$.
- De 4, com `)`: **5** = $\{T\to(L)\bullet\}$. Com $T$: **6** =
  $\{L\to LT\bullet\}$. Com `num` volta a 2, com `(` volta a 3.

![DFA LR(0) do E23.3](figuras/sol_lr0_dfa_exame2023n.svg){width=100%}

**Passo 3: tabela.** Arco com terminal → *shift* (s). Arco com não-terminal →
*goto* (g). Estado 1 com \$ → *accept* (a). Item completo → *reduce* (r) com o
número da produção, só nas colunas do FOLLOW do lado esquerdo:

- estado 2 (r1) e estado 5 (r2): FOLLOW($T$) = {`num`, `(`, `)`, \$};
- estado 6 (r3) e estado 3 (r4): FOLLOW($L$) = {`num`, `(`, `)`}.

| | `num` | `(` | `)` | \$ | $T$ | $L$ |
|---|---|---|---|---|---|---|
| 0 | s2 | s3 | | | g1 | |
| 1 | | | | a | | |
| 2 | r1 | r1 | r1 | r1 | | |
| 3 | r4 | r4 | r4 | | | g4 |
| 4 | s2 | s3 | s5 | | g6 | |
| 5 | r2 | r2 | r2 | r2 | | |
| 6 | r3 | r3 | r3 | | | |

**Escreves no exame:** as produções numeradas de (0) a (4), o NFA, o DFA e a tabela.

#### Extra (não era pedido): é LR(0)? É SLR(1)?
- **É SLR(1)**, porque nenhuma célula da tabela tem duas ações.
- **É LR(0)**, porque nenhum estado mistura um item completo com um *shift*
  ou com outro item completo. O estado 3 parece um problema, mas só tem um
  *reduce* ($L\to\bullet$): o outro arco é com $L$, um *goto*, e não um *shift*.

**Escreves no exame:** "É LR(0), porque nenhum estado do DFA tem conflitos. Logo
também é SLR(1): a tabela tem no máximo uma ação por célula."

### E23R.3 --- Uma gramática que não é SLR(1) (Exame 2023, recurso, pergunta 3)

Produções: (0) $S\to T\,\$$, (1) $T\to R$, (2) $T\to aTb$, (3) $R\to bR$,
(4) $R\to\varepsilon$.

#### (a) NULLABLE, FIRST e FOLLOW
**Passo 1: NULLABLE** (quem pode dar a sequência vazia).

- NULLABLE($R$) = NULLABLE($bR$) ∨ NULLABLE(ε) = **True**, por causa de $R\to\varepsilon$.
- NULLABLE($T$) = NULLABLE($R$) ∨ NULLABLE($aTb$) = **True**, porque $R$ é anulável.
- NULLABLE($S$) = NULLABLE($T$) ∧ NULLABLE(\$) = **False**, porque \$ é terminal.

**Passo 2: FIRST** (por que terminais pode começar).

- FIRST($R$) = FIRST($bR$) ∪ FIRST(ε) = {$b$}.
- FIRST($T$) = FIRST($R$) ∪ FIRST($aTb$) = {$b$} ∪ {$a$} = {$a$, $b$}.
- FIRST($S$) = FIRST($T$) ∪ {\$} = {$a$, $b$, \$}. O \$ entra porque $T$ é anulável.

**Passo 3: FOLLOW** (o que pode vir a seguir).

| Produção | Equação | Porquê |
|:--|:--|:--|
| $S\to T\,\$$ | FOLLOW($T$) ⊇ {\$} | a seguir a $T$ vem \$ |
| $T\to R$ | FOLLOW($R$) ⊇ FOLLOW($T$) | $R$ está no fim de $T$ |
| $T\to aTb$ | FOLLOW($T$) ⊇ {$b$} | a seguir a $T$ vem $b$ |
| $R\to bR$ | FOLLOW($R$) ⊇ FOLLOW($R$) | $R$ no fim de $R$: não traz nada novo |

$R\to\varepsilon$ não dá equações. Solução mínima: FOLLOW($T$) = {\$, $b$} e
FOLLOW($R$) = FOLLOW($T$) = {\$, $b$}. $S$ não aparece à direita: FOLLOW($S$) = ∅.

**Escreves no exame:** as equações dos três passos e esta tabela.

| | NULLABLE | FIRST | FOLLOW |
|:--|:--|:--|:--|
| $S$ | False | $a$, $b$, \$ | ∅ |
| $T$ | True | $a$, $b$ | \$, $b$ |
| $R$ | True | $b$ | \$, $b$ |

#### (b) NFA, DFA e tabela SLR(1). A linguagem é SLR(1)?
**Passo 1: NFA.** Um estado por item. Arco com símbolo: o ponto passa por cima
dele. Arco ε: o ponto está antes de um não-terminal, vai para as produções dele.

![NFA LR(0) do E23R.3](figuras/sol_lr0_nfa_exame2023r.svg){width=100%}

**Passo 2: DFA.** Cada estado junta os itens ligados por ε (o fecho).

- **0** = $\{S\to\bullet T\$,\ T\to\bullet R,\ T\to\bullet aTb,\
  R\to\bullet bR,\ R\to\bullet\}$. Antes de $T$ entram as produções de $T$;
  em $T\to\bullet R$ o ponto está antes de $R$, por isso entram também as de $R$.
- De 0, com $T$: **1** = $\{S\to T\bullet\$\}$. Com $R$: **2** =
  $\{T\to R\bullet\}$. Com $a$: **3**. Com $b$: **4**.
- **3** = $\{T\to a\bullet Tb,\ T\to\bullet R,\ T\to\bullet aTb,\
  R\to\bullet bR,\ R\to\bullet\}$, pela mesma razão do estado 0.
- **4** = $\{R\to b\bullet R,\ R\to\bullet bR,\ R\to\bullet\}$.
- De 3, com $T$: **5** = $\{T\to aT\bullet b\}$. Com $R$ vai a 2, com $a$
  volta a 3, com $b$ vai a 4.
- De 4, com $R$: **6** = $\{R\to bR\bullet\}$. Com $b$ volta a 4.
- De 5, com $b$: **7** = $\{T\to aTb\bullet\}$.

![DFA LR(0) do E23R.3; a rosa, os estados com conflito](figuras/sol_lr0_dfa_exame2023r.svg){width=100%}

**Passo 3: tabela.** Cada *reduce* só vai para as colunas do FOLLOW do lado
esquerdo. Aqui FOLLOW($T$) = FOLLOW($R$) = {$b$, \$}, por isso todos os
*reduce* ficam nas colunas $b$ e \$.

| | $a$ | $b$ | \$ | $T$ | $R$ |
|---|---|---|---|---|---|
| 0 | s3 | **s4, r4** | r4 | g1 | g2 |
| 1 | | | a | | |
| 2 | | r1 | r1 | | |
| 3 | s3 | **s4, r4** | r4 | g5 | g2 |
| 4 | | **s4, r4** | r4 | | g6 |
| 5 | | s7 | | | |
| 6 | | r3 | r3 | | |
| 7 | | r2 | r2 | | |

**Passo 4: é SLR(1)?** Procuram-se células com duas ações. Há três: (0, $b$),
(3, $b$) e (4, $b$), todas com s4 e r4. É um conflito *shift/reduce*. Por
exemplo, no estado 3 já se leu um $a$ e vem um $b$. Esse $b$ pode:

- começar um $R\to bR$: faz-se *shift*;
- ser o $b$ que fecha $aTb$, com $R$ vazio: faz-se *reduce* de $R\to\varepsilon$.

Com um só símbolo à vista não se consegue escolher. **A gramática não é SLR(1).**

**E a linguagem?** Em rigor, a tabela só prova que **esta gramática** não é
SLR(1). A linguagem ($a^nb^m$ com $m\ge n$) tem outra gramática que é SLR(1):
$S\to XB\,\$$, $X\to aXb\mid\varepsilon$, $B\to Bb\mid\varepsilon$ (a tabela
dela não tem conflitos; confirmado por programa).

**Escreves no exame:** as produções numeradas, o NFA, o DFA, a tabela, e:
"Não. A tabela tem conflitos *shift/reduce* em (0, $b$), (3, $b$) e (4, $b$),
por isso a gramática dada não é SLR(1). (Em rigor, a linguagem tem outra
gramática que é SLR(1): $S\to XB\,\$$, $X\to aXb\mid\varepsilon$,
$B\to Bb\mid\varepsilon$.)"

### E22.3 --- SLR(1) de uma gramática ambígua (Exame 2022, pergunta 3)

Produções: (0) $S\to E\,\$$, (1) $E\to\texttt{num}$, (2) $E\to E+E$.

#### (a) DFA e tabela SLR(1)
**Passo 1: DFA.** Cada estado é um conjunto de itens (produções com um ponto,
que marca até onde já se leu). Se o ponto está antes de $E$, juntam-se as
produções de $E$ com o ponto no início: é o fecho.

- **0** = $\{S\to\bullet E\$,\ E\to\bullet\texttt{num},\ E\to\bullet E+E\}$.
- De 0, com $E$: **1** = $\{S\to E\bullet\$,\ E\to E\bullet+E\}$. Com `num`:
  **2** = $\{E\to\texttt{num}\bullet\}$.
- De 1, com `+`: **3** = $\{E\to E+\bullet E,\ E\to\bullet\texttt{num},\
  E\to\bullet E+E\}$. O ponto está antes de $E$, por isso entram outra vez as
  produções de $E$.
- De 3, com $E$: **4** = $\{E\to E+E\bullet,\ E\to E\bullet+E\}$. Com `num`
  volta a 2.
- De 4, com `+`: volta a 3.

![DFA LR(0) do E22.3; o conflito está no estado 4](figuras/sol_lr0_dfa_exame2022.svg){width=90%}

**Passo 2: FOLLOW($E$)**, para saber onde pôr os *reduce*.

- $S\to E\,\$$: a seguir a $E$ vem \$, logo FOLLOW($E$) ⊇ {\$}.
- $E\to E+E$: a seguir ao primeiro $E$ vem `+`, logo FOLLOW($E$) ⊇ {`+`}.
- Solução mínima: FOLLOW($E$) = {`+`, \$}.

**Passo 3: tabela.** Arco com terminal → *shift* (s). Arco com $E$ → *goto*
(g). Estado 1 com \$ → *accept* (a). Os itens completos dão *reduce* nas
colunas `+` e \$: r1 no estado 2 e r2 no estado 4.

| | `num` | `+` | \$ | $E$ |
|---|---|---|---|---|
| 0 | s2 | | | g1 |
| 1 | | s3 | a | |
| 2 | | r1 | r1 | |
| 3 | s2 | | | g4 |
| 4 | | **s3, r2** | r2 | |

**Escreves no exame:** as produções numeradas de (0) a (2), o DFA,
FOLLOW($E$) = {`+`, \$} e a tabela. Podes numerar os estados por outra ordem.

#### (b) A linguagem é SLR(1)?
**Passo 1: procurar células com duas ações.** A célula (4, `+`) tem s3 e r2:
é um conflito *shift/reduce*.

**Passo 2: explicar o conflito.** No estado 4 já se leu $E+E$ e vem outro `+`:

- *reduce* agrupa à esquerda, `(1+2)+3`;
- *shift* agrupa à direita, `1+(2+3)`.

As duas árvores são possíveis para `1+2+3`: a gramática é **ambígua**, e uma
gramática ambígua nunca é SLR(1).

**Passo 3: gramática ou linguagem?** A resposta esperada é "não". Em rigor, a
tabela só o prova para **esta gramática**. A mesma linguagem tem outra
gramática que é SLR(1): $S\to E\,\$$, $E\to E+\texttt{num}\mid\texttt{num}$
(a tabela dela não tem conflitos; confirmado por programa).

**Escreves no exame:** "Não. A tabela tem um conflito *shift/reduce* no estado
4 com o símbolo `+` (s3 e r2). Acontece porque a gramática é ambígua: `1+2+3`
tem duas árvores. (Em rigor, isto prova que a gramática não é SLR(1); a
linguagem tem outra gramática que é: $E\to E+\texttt{num}\mid\texttt{num}$.)"

#### Extra (não era pedido): NFA
Um estado por item, em vez de um conjunto de itens. Há dois tipos de arco:

- com um símbolo: o ponto passa por cima desse símbolo;
- com ε: se o ponto está antes de $E$, vai para $E\to\bullet\texttt{num}$ e
  para $E\to\bullet E+E$.

Se juntares os itens ligados por ε, obténs os estados do DFA da (a).

![NFA LR(0) do E22.3](figuras/sol_lr0_nfa_exame2022.svg){width=90%}

**Escreves no exame** (se for pedido): só o desenho.

## Aula 6 --- Ações semânticas

### Ex. A --- Valores semânticos na pilha (inventado)

Gramática: `Exp : Term | Exp '+' Term` e `Term : num | '(' Exp ')'`.

#### (a) Tabela pilha / entrada / ação / valor para `2+(3+4)`, com as ações do interpretador

Ações: `Exp : Term { $1 }`, `Exp : Exp '+' Term { $1 + $3 }`,
`Term : num { $1 }`, `Term : '(' Exp ')' { $2 }`.

| \# | Pilha | Entrada | Ação | Valor calculado |
|:-:|:--------------|--:|:------------|:------------|
| 1 | | `2+(3+4)` | shift `num` | valor do *token*: 2 |
| 2 | `num:2` | `+(3+4)` | reduce `Term : num` | `$1` = 2 |
| 3 | `Term:2` | `+(3+4)` | reduce `Exp : Term` | `$1` = 2 |
| 4 | `Exp:2` | `+(3+4)` | shift `'+'` | |
| 5 | `Exp:2` `+` | `(3+4)` | shift `'('` | |
| 6 | `Exp:2` `+` `(` | `3+4)` | shift `num` | valor do *token*: 3 |
| 7 | `Exp:2` `+` `(` `num:3` | `+4)` | reduce `Term : num` | `$1` = 3 |
| 8 | `Exp:2` `+` `(` `Term:3` | `+4)` | reduce `Exp : Term` | `$1` = 3 |
| 9 | `Exp:2` `+` `(` `Exp:3` | `+4)` | shift `'+'` | |
| 10 | `Exp:2` `+` `(` `Exp:3` `+` | `4)` | shift `num` | valor do *token*: 4 |
| 11 | `Exp:2` `+` `(` `Exp:3` `+` `num:4` | `)` | reduce `Term : num` | `$1` = 4 |
| 12 | `Exp:2` `+` `(` `Exp:3` `+` `Term:4` | `)` | reduce `Exp : Exp '+' Term` | `$1+$3` = 3+4 = 7 |
| 13 | `Exp:2` `+` `(` `Exp:7` | `)` | shift `')'` | |
| 14 | `Exp:2` `+` `(` `Exp:7` `)` | | reduce `Term : '(' Exp ')'` | `$2` = 7 |
| 15 | `Exp:2` `+` `Term:7` | | reduce `Exp : Exp '+' Term` | `$1+$3` = 2+7 = 9 |
| 16 | `Exp:9` | | accept | resultado: **9** |

Quem são `$1`, `$2`, `$3` em cada *reduce* de três símbolos:

- **Passo 12**: o *reduce* só olha para os **três símbolos do topo**:
  `$1` = `Exp:3`, `$2` = `+`, `$3` = `Term:4`. O `Exp:2 + (` que está
  mais abaixo não é tocado.
- **Passo 14**: `$1` = `(`, `$2` = `Exp:7`, `$3` = `)`. A ação é `$2`.
- **Passo 15**: `$1` = `Exp:2`, `$2` = `+`, `$3` = `Term:7`.

Repara que no passo 4 (pilha `Exp:2`, próximo `+`) o analisador **não**
espera: o `2` já foi reduzido até `Exp` nos passos 2 e 3. Em contraste, no
passo 12 a soma `3+4` só é fechada quando aparece o `)`. Isto é o que faz
os parêntesis agruparem: a soma de dentro é reduzida **antes** da de fora.

**Escreves no exame:** a tabela, com o valor de cada símbolo na pilha, e o resultado, 9.

#### (b) Valor de `parser` com as ações que constroem a árvore

Ações: `{ $1 }`, `{ Add $1 $3 }`, `{ Num $1 }`, `{ $2 }`. Os
*shift*/*reduce* são os mesmos da alínea (a); mudam só os valores:

- passos 2 e 3: `Num 2`;
- passos 7 e 8: `Num 3`;
- passo 11: `Num 4`;
- passo 12: `Add (Num 3) (Num 4)`;
- passo 14: `Add (Num 3) (Num 4)` (os parêntesis não criam nó);
- passo 15: `Add (Num 2) (Add (Num 3) (Num 4))`.

**Resultado: `Add (Num 2) (Add (Num 3) (Num 4))`.**

Comparação: `(1+2)+3` deu `Add (Add (Num 1) (Num 2)) (Num 3)`, com a soma
aninhada no filho **esquerdo**; aqui a soma aninhada está no filho
**direito**. Os parêntesis desaparecem da AST, mas o agrupamento que
impuseram fica na forma da árvore.

## Aula 6 --- Conflitos, associatividade e precedência

### Ex. B --- Precedências no papel (inventado)

Gramática ambígua `Exp : num | Exp '+' Exp | Exp '-' Exp | Exp '*' Exp
| Exp '<' Exp`. (Confirmado com o Happy: geradas as gramáticas com estas
declarações e corridas as entradas.)

#### (a) `8-4-2` com `%right '-'`

1. Lê `8`, reduz a `Exp`; *shift* `-`; lê `4`, reduz a `Exp`. Pilha:
   `Exp - Exp`. Próximo: `-`.
2. Conflito: reduzir `Exp - Exp` (precedência do `-`) ou *shift* do `-`
   (precedência do `-`). **Mesma precedência** → associatividade.
   `%right` → ***shift***.
3. Pilha `Exp - Exp -`; lê `2`, reduz a `Exp`. Pilha: `Exp - Exp - Exp`,
   fim da entrada → só se pode reduzir. Reduz o `Exp - Exp` do topo:
   $4-2 = 2$. Pilha `Exp - Exp` (8 e 2). Reduz: $8-2 = 6$.

**Árvore: $8-(4-2)$. Valor: 6.** (Com `%left` seria $(8-4)-2 = 2$, que
é a convenção algébrica; por isso o lab pede `%left`.)

#### (b) `1+2*3` com `%nonassoc '<'`, `%left '*'`, `%left '+' '-'` (por esta ordem)

**Passo 1: ler as precedências.** Cada linha tem mais do que as anteriores:
`<` é a mais baixa, depois `*`, e **`+` e `-` são a mais alta**. É a ordem ao
contrário da habitual.

**Passo 2: chegar ao conflito.** Lê `1`, reduz; *shift* `+`; lê `2`, reduz.
Pilha: `Exp + Exp`. Próximo: `*`.

**Passo 3: decidir.** A regra a reduzir tem a precedência do seu operador.
Compara-se com a do próximo *token*:

- *token* com mais → *shift*; com menos → *reduce*;
- igual → `%left` *reduce*, `%right` *shift*, `%nonassoc` erro.

Aqui a regra tem a do `+` (a mais alta) e o *token* é `*`, com **menos** →
***reduce***: $1+2 = 3$.

**Passo 4: acabar.** Pilha `Exp` (3); *shift* `*`; lê `3`, reduz; fim da
entrada → reduz `Exp * Exp`: $3 \times 3 = 9$.

**Escreves no exame:** "Com `Exp + Exp` na pilha e `*` a seguir, a regra tem
mais precedência do que o *token*: *reduce*. Árvore $(1+2)\times3$, valor 9."

É o erro de pôr as declarações pela ordem errada: com `%left '+' '-'` antes de
`%left '*'` dava 7.

#### (c) `1<2+3` e `1<2<3`, com as declarações da (b)

**`1<2+3`.**

1. Lê `1`, reduz; *shift* `<`; lê `2`, reduz. Pilha: `Exp < Exp`.
   Próximo: `+`.
2. A regra tem a precedência do `<` (a mais baixa) e o *token* `+` tem
   **mais** → ***shift***.
3. Lê `3`, reduz. Pilha `Exp < Exp + Exp`, fim da entrada: reduz
   $2+3 = 5$, depois `Exp < Exp`: $1 < 5$ é verdadeiro.

É o que se quer: os operadores aritméticos ligam mais do que as comparações.

**`1<2<3`.**

1. Pilha `Exp < Exp` (1 e 2), próximo `<`.
2. Regra com a precedência do `<`, *token* `<`: **mesma precedência**, e o
   `<` é `%nonassoc` → **erro sintático**.

(Com o Happy 2.2 o erro aparece como `Internal Happy parser panic` em vez de
chamar a `parseError`; o Bison diz `syntax error`.)

**Escreves no exame:** "`1<2+3`: *shift*, porque `+` tem mais precedência do
que `<`; árvore $1<(2+3)$, valor 1. `1<2<3`: erro sintático, porque a
precedência é a mesma e o `<` é `%nonassoc`."

## Aula 6 --- Calculadora com geradores

### 1 --- Calculadora (Folha lab. 4, `Praticas/Semana_3/Parsing`)

Gramática ambígua $E \to E{+}E \mid E{-}E \mid E{*}E \mid E/E \mid (E)
\mid \texttt{num}$. As duas versões abaixo (C e Haskell) foram compiladas
e passam os 5 testes de `testsC`/`testsHaskell`.

#### (a) Calculadora com as quatro operações, precedência e associatividade

**Ideia.** Dois níveis de precedência, ambos à esquerda:

```
%left '+' '-'        -- precedência mais baixa
%left '*' '/'        -- precedência mais alta
```

Verificação contra os exemplos do enunciado, com a regra da Aula 6:

- `1+2*3`: pilha `E + E`, próximo `*`; o `*` tem mais precedência do que
  a regra do `+` → *shift* → $1+(2\times3) = 7$.
- `1+2/3`: igual, com `/` na linha do `*` → $1+(2/3) \approx 1.667$.
- `1-2-3`: pilha `E - E`, próximo `-`; mesma precedência, `%left` →
  *reduce* → $(1-2)-3 = -4$.
- `1/2/3`: igual com `/` → $(1/2)/3 \approx 0.167$.

**Versão C (Flex + Bison).** `lexer.x`:

```
%{
#include <stdlib.h>
#include "parser.tab.h"
void yyerror(char const *);
%}
%option noyywrap

digit   [0-9]

%%

[ \t\r\n]+               ;  /* ignorar brancos */
{digit}+("."{digit}+)?   { yylval = atof(yytext); return NUM; }
[-+*/()]                 { return yytext[0]; }
.                        { yyerror("caracter invalido"); }
```

- O `num` aceita inteiros e decimais (`1.5`). `yylval` é `float`
  (porque o `parser.y` diz `%define api.value.type {float}`), e o
  `atof` converte o texto.
- Os operadores e parêntesis são devolvidos pelo próprio código do
  carácter (`yytext[0]`), que é o que o Bison espera para `'+'`, `'('`,
  etc. Dentro de `[...]` o `-` vem **primeiro** para não ser lido como
  intervalo.
- O `\n` também é ignorado: os testes têm linhas em branco no fim.

`parser.y` (só as partes a completar; o resto é o fornecido):

```
%token NUM
%left '+' '-'
%left '*' '/'

%%

top : expr                    { printf("%f\n", $1); }
    ;

expr : expr '+' expr          { $$ = $1 + $3; }
     | expr '-' expr          { $$ = $1 - $3; }
     | expr '*' expr          { $$ = $1 * $3; }
     | expr '/' expr          { $$ = $1 / $3; }
     | '(' expr ')'           { $$ = $2; }
     | NUM                    { $$ = $1; }
     ;
```

Compilar e testar (com o Bison 3: o do macOS é o 2.3 e não aceita
`%define api.value.type`; `brew install bison`):

```
export PATH=/opt/homebrew/opt/bison/bin:$PATH
make
for i in 1 2 3 4; do ./calc < ../testsC/input$i.txt | diff - ../testsC/output$i.txt; done
```

**Versão Haskell (Alex + Happy).** `Lexer.x`:

```
{
module Lexer where
}
%wrapper "basic"

$digit = [0-9]

tokens :-

$white+                    ;
$digit+ ("." $digit+)?     { \s -> TOK_NUM (read s) }
"+"                        { \_ -> TOK_PLUS }
"-"                        { \_ -> TOK_MINUS }
"*"                        { \_ -> TOK_TIMES }
"/"                        { \_ -> TOK_DIV }
"("                        { \_ -> TOK_LPAREN }
")"                        { \_ -> TOK_RPAREN }

{
data Token = TOK_NUM Float
           | TOK_PLUS | TOK_MINUS | TOK_TIMES | TOK_DIV
           | TOK_LPAREN | TOK_RPAREN
           deriving (Eq, Show)
}
```

`read s :: Float` aceita tanto `"1"` como `"1.5"`.

`Parser.y` (partes a completar):

```
%token

num      { TOK_NUM $$ }
'+'      { TOK_PLUS }
'-'      { TOK_MINUS }
'*'      { TOK_TIMES }
'/'      { TOK_DIV }
'('      { TOK_LPAREN }
')'      { TOK_RPAREN }

%left '+' '-'
%left '*' '/'

%%

Exp : Exp '+' Exp          { $1 + $3 }
    | Exp '-' Exp          { $1 - $3 }
    | Exp '*' Exp          { $1 * $3 }
    | Exp '/' Exp          { $1 / $3 }
    | '(' Exp ')'          { $2 }
    | num                  { $1 }
```

Compilar e testar:

```
alex Lexer.x && happy --ghc -i Parser.y && ghc -o calc Main.hs Lexer.hs Parser.hs
./calc < ../testsHaskell/input1.txt          # 7.0
```

Com o `-i`, o `Parser.info` deve dizer que **não há conflitos**. Se
retirares as linhas `%left`, aparecem 16 conflitos *shift/reduce* (4
operadores × 4 operadores, em 4 estados).

#### (b) Funções `sqrt`, `exp` e `log`

**Léxico:** três *tokens* novos para as palavras. Não há identificadores
nesta linguagem, por isso não há conflito com nenhuma outra regra, e a
ordem só importaria se mais tarde se acrescentasse um `ID` (aí as
palavras teriam de vir antes, *first match*).

**Sintaxe:** $E \to F(E)$ com $F \to$ `sqrt` | `exp` | `log`. É mais
simples pôr uma produção por função do que um não-terminal $F$, porque
cada uma tem uma ação diferente. Estas produções **não criam conflitos**:
começam por um *token* que nenhuma outra produção usa, e acabam em `)`.

**Versão C.** No `lexer.x`, **antes** da regra dos números:

```
"sqrt"                   { return SQRT; }
"exp"                    { return EXP; }
"log"                    { return LOG; }
```

No `parser.y`: `%token NUM SQRT EXP LOG` e mais três alternativas de
`expr`:

```
     | SQRT '(' expr ')'      { $$ = sqrtf($3); }
     | EXP  '(' expr ')'      { $$ = expf($3); }
     | LOG  '(' expr ')'      { $$ = logf($3); }
```

`$3` é o valor do `expr` dentro dos parêntesis (`$1` é o nome da função,
`$2` o `(`). `sqrtf`/`expf`/`logf` são as versões `float` de `<math.h>`.

**Versão Haskell.** No `Lexer.x`:

```
sqrt                       { \_ -> TOK_SQRT }
exp                        { \_ -> TOK_EXP }
log                        { \_ -> TOK_LOG }
```

e `| TOK_SQRT | TOK_EXP | TOK_LOG` no `data Token`. No `Parser.y`:

```
sqrt     { TOK_SQRT }
exp      { TOK_EXP }
log      { TOK_LOG }
```

em `%token`, e na gramática:

```
    | sqrt '(' Exp ')'     { sqrt $3 }
    | exp '(' Exp ')'      { exp $3 }
    | log '(' Exp ')'      { log $3 }
```

(Os nomes dos terminais do Happy, `sqrt`/`exp`/`log`, não colidem com as
funções Haskell `sqrt`/`exp`/`log` das ações: os primeiros só existem na
gramática.)

**Teste 5:** `sqrt(2)+log(1)+exp(0)` → $1.4142135 + 0 + 1$ →
`2.414214` em C e `2.4142137` em Haskell (o `print` de um `Float` mostra
todos os dígitos significativos; o `%f` do C arredonda a 6 casas).

## Aula 6 --- Representar sintaxe abstrata

### ASTs 2 --- Operadores `-`, `*`, `/`, `%` e `printExpr` (lab. ASTs, `Praticas/Semana_4`)

Tudo foi compilado com o Bison 3.8 e corrido com os `example*.txt`. Começa por
definir o `root` em falta: `Expr* root = NULL;` depois do segundo `%%`
do `parser.bison`.

#### Resposta

**`scanner.flex`**: um *token* por operador, a seguir ao `"+"`:

```c
"-" { return MINUS; }
"*" { return TIMES; }
"/" { return DIV; }
"%" { return MOD; }
```

**`parser.bison`**: os *tokens* novos, a precedência e as regras. Cada
`%left` declarado mais abaixo tem precedência maior, por isso `*`, `/`
e `%` ficam acima de `+` e `-`, e todos são associativos à esquerda:

```
%token INT PLUS MINUS TIMES DIV MOD
%left PLUS MINUS
%left TIMES DIV MOD
...
expr:
    INT              { $$ = ast_integer($1); }
  | expr PLUS expr   { $$ = ast_operation(PLUS, $1, $3); }
  | expr MINUS expr  { $$ = ast_operation(MINUS, $1, $3); }
  | expr TIMES expr  { $$ = ast_operation(TIMES, $1, $3); }
  | expr DIV expr    { $$ = ast_operation(DIV, $1, $3); }
  | expr MOD expr    { $$ = ast_operation(MOD, $1, $3); }
  ;
%%
Expr* root = NULL;
```

**`interpreter.c`**: no `switch` do `eval`, em vez do `TODO`:

```c
      case MINUS: result = vLeft - vRight; break;
      case TIMES: result = vLeft * vRight; break;
      case DIV:   result = vLeft / vRight; break;
      case MOD:   result = vLeft % vRight; break;
```

**`printAbsTree.c`** (novo) e um `printAbsTree.h` com o protótipo
`void printExpr(Expr* exp);`. A árvore imprime-se em pré-ordem, com dois
espaços de indentação por nível:

```c
#include <stdio.h>
#include "parser.h"        // PLUS, MINUS, ... e ast.h
#include "printAbsTree.h"

static void printExprAt(Expr* e, int depth) {
  for (int i = 0; i < depth; i++) printf("  ");
  if (e->kind == E_INTEGER) {
    printf("INT %d\n", e->attr.value);
  } else {
    switch (e->attr.op.operator) {
      case PLUS:  printf("OP +\n"); break;
      case MINUS: printf("OP -\n"); break;
      case TIMES: printf("OP *\n"); break;
      case DIV:   printf("OP /\n"); break;
      case MOD:   printf("OP %%\n"); break;
    }
    printExprAt(e->attr.op.left, depth + 1);
    printExprAt(e->attr.op.right, depth + 1);
  }
}

void printExpr(Expr* exp) { printExprAt(exp, 0); }
```

No `main`, `printExpr(root);` antes do `printf("Result = ...")`, e no
`Makefile`, `OBJS=scanner.o parser.o ast.o printAbsTree.o interpreter.o`.

**Saída real para `example3.txt`** (`900 + 3 * 32 + 2 % 5 + 4 / 2 - 1`):

```
OP -
  OP +
    OP +
      OP +
        INT 900
        OP *
          INT 3
          INT 32
      OP %
        INT 2
        INT 5
    OP /
      INT 4
      INT 2
  INT 1
Result = 999
```

Conta: $3\cdot32 = 96$, $2 \bmod 5 = 2$ e $4/2 = 2$. Depois, da esquerda para
a direita, $900+96 = 996$, $996+2 = 998$, $998+2 = 1000$ e $1000-1 = 999$.

**`4-1` sem espaços** dá `Line 1: syntax error - '-1'`. Depois do `4`,
o Flex tenta as regras em `-1`. A `\-?[0-9]+` apanha 2 caracteres e a `"-"`
só 1, e ganha o *longest match*. Os *tokens* ficam `INT(4) INT(-1)`, e
nenhuma regra aceita dois `INT` seguidos. Com espaços, `4 - -1` dá 5. A
correção habitual é tirar o `\-?` ao `INT` e tratar o menos unário na
gramática.

O `example4.txt` (três expressões seguidas) dá erro de sintaxe na linha
4, porque o `program` só aceita **uma** expressão.

### ASTs 3 --- Expressões booleanas e `printBool` (lab. ASTs)

#### Resposta

**`ast.h`**: um tipo novo, com a mesma estrutura de *tag* e `union`:

```c
struct _BoolExpr {
  enum { B_CONST, B_RELOP } kind;   // 0/1  ou  expr <relop> expr
  union {
    int value;
    struct { int operator; Expr* left; Expr* right; } relop;
  } attr;
};
typedef struct _BoolExpr BoolExpr;

BoolExpr* ast_bool_const(int v);
BoolExpr* ast_relop(int operator, Expr* left, Expr* right);
```

**`ast.c`**:

```c
BoolExpr* ast_bool_const(int v) {
  BoolExpr* node = (BoolExpr*) malloc(sizeof(BoolExpr));
  node->kind = B_CONST;
  node->attr.value = v;
  return node;
}

BoolExpr* ast_relop(int operator, Expr* left, Expr* right) {
  BoolExpr* node = (BoolExpr*) malloc(sizeof(BoolExpr));
  node->kind = B_RELOP;
  node->attr.relop.operator = operator;
  node->attr.relop.left = left;
  node->attr.relop.right = right;
  return node;
}
```

**`scanner.flex`**: os operadores de dois caracteres. O *longest match* já
faz `<=` ganhar a `<` em qualquer ordem, mas pô-los primeiro deixa isso
claro:

```c
"==" { return EQ; }
"!=" { return NE; }
"<=" { return LE; }
">=" { return GE; }
"<"  { return LT; }
">"  { return GT; }
```

**`parser.bison`**: os *tokens* `EQ NE LT GT LE GE`, um campo novo no
`%union` e as regras:

```
%union { int intValue; Expr* exprValue; BoolExpr* boolValue; }
%type <boolValue> bexpr
...
bexpr:
    INT            { $$ = ast_bool_const($1); }
  | expr EQ expr   { $$ = ast_relop(EQ, $1, $3); }
  | expr NE expr   { $$ = ast_relop(NE, $1, $3); }
  | expr LT expr   { $$ = ast_relop(LT, $1, $3); }
  | expr GT expr   { $$ = ast_relop(GT, $1, $3); }
  | expr LE expr   { $$ = ast_relop(LE, $1, $3); }
  | expr GE expr   { $$ = ast_relop(GE, $1, $3); }
  ;
```

Os relacionais **não precisam de `%left`**, porque o `bexpr` não é
recursivo: `1 + 2 < 3` só pode ser `(1+2) < 3`, já que nenhuma regra de
`expr` aceita um `LT` a seguir. O `INT` de `bexpr` e o de `expr` também
não chocam. Depois de `INT`, se o *lookahead* for um relacional ou
aritmético reduz-se a `expr`, e se for o que vem depois de uma condição
(`then`, `{`, ...) reduz-se a `bexpr`. O Bison 3.8 não reporta conflitos.

**`printAbsTree.c`**: o mesmo esquema do `printExpr`, com um nível a mais.
O `indent(depth)` é o ciclo de espaços do `printExprAt`, e o `opName`
devolve o texto de cada operador (`EQ` → `"=="`, etc.):

```c
static void printBoolAt(BoolExpr* b, int depth) {
  indent(depth);
  switch (b->kind) {
    case B_CONST: printf("BOOL %d\n", b->attr.value); break;
    case B_RELOP:
      printf("RELOP %s\n", opName(b->attr.relop.operator));
      printExprAt(b->attr.relop.left, depth + 1);
      printExprAt(b->attr.relop.right, depth + 1);
      break;
  }
}
void printBool(BoolExpr* b) { printBoolAt(b, 0); }
```

Para testar sozinho, basta pôr `program: bexpr` e `BoolExpr* root`. No Ex. 4
a raiz passa a ser um comando, e as condições aparecem dentro do
`if`/`while` (ver a saída abaixo).

### ASTs 4 --- Comandos e `printCmd` (lab. ASTs)

#### Resposta

**Variáveis** †: uma atribuição `x = ...` precisa de um *token* `ID` e
de variáveis nas expressões (senão `x = x - 1` não se escreve). Por isso
o `Expr` ganha a alternativa `E_VAR` (`char* var`, construtor
`ast_var`), e há a regra `expr: ID { $$ = ast_var($1); }`.

**`ast.h`**:

```c
struct _Cmd {
  enum { C_ASSIGN, C_IF, C_WHILE, C_SEQ } kind;
  union {
    struct { char* var; Expr* expr; } assign;
    struct { BoolExpr* cond; struct _Cmd* thenCmd;
             struct _Cmd* elseCmd; } ifCmd;      // elseCmd == NULL: sem else
    struct { BoolExpr* cond; struct _Cmd* body; } whileCmd;
    struct { struct _Cmd* fst; struct _Cmd* snd; } seq;
  } attr;
};
typedef struct _Cmd Cmd;

Cmd* ast_assign(char* var, Expr* expr);
Cmd* ast_if(BoolExpr* cond, Cmd* thenCmd, Cmd* elseCmd);
Cmd* ast_while(BoolExpr* cond, Cmd* body);
Cmd* ast_seq(Cmd* fst, Cmd* snd);
```

**`ast.c`**: os construtores seguem o padrão de sempre, como este:

```c
Cmd* ast_if(BoolExpr* cond, Cmd* thenCmd, Cmd* elseCmd) {
  Cmd* node = (Cmd*) malloc(sizeof(Cmd));
  node->kind = C_IF;
  node->attr.ifCmd.cond = cond;
  node->attr.ifCmd.thenCmd = thenCmd;
  node->attr.ifCmd.elseCmd = elseCmd;
  return node;
}
```

(`ast_assign`, `ast_while` e `ast_seq` são iguais, cada um com os seus
campos.)

**`scanner.flex`**: as palavras reservadas vêm **antes** do `ID`. Em
empate de comprimento ganha a primeira regra (*first match*), por isso
`if` dá `IF` e não `ID`. O nome **copia-se logo aqui**:

```c
"="     { return ASSIGN; }
";"     { return SEMI; }
"{"     { return LBRACE; }
"}"     { return RBRACE; }
"if"    { return IF; }
"then"  { return THEN; }
"else"  { return ELSE; }
"while" { return WHILE; }
[a-zA-Z_][a-zA-Z0-9_]* { yylval.strValue = strdup(yytext); return ID; }
```

Sem o `strdup` (com `yylval.strValue = yytext`), a primeira versão
imprimiu `ASSIGN x = 10;` em vez de `ASSIGN x`. Quando se reduz
`ID ASSIGN expr`, o Flex já leu a expressão toda, e o ponteiro guardado
aponta para o *buffer* sem o `\0` no sítio.

**`parser.bison`**:

```
%token INT ID PLUS MINUS TIMES DIV MOD EQ NE LT GT LE GE
%token ASSIGN SEMI LBRACE RBRACE IF THEN ELSE WHILE

%left SEMI              // precedência mais baixa
%nonassoc THEN WHILE
%nonassoc ELSE
%left PLUS MINUS
%left TIMES DIV MOD

%union { int intValue; char* strValue; Expr* exprValue;
         BoolExpr* boolValue; Cmd* cmdValue; }
%type <strValue> ID
%type <cmdValue> cmd
... (extern Cmd* root; no %code requires)
%%
program: cmd { root = $1; }

cmd:
    ID ASSIGN expr                { $$ = ast_assign($1, $3); }
  | IF bexpr THEN cmd             { $$ = ast_if($2, $4, NULL); }
  | IF bexpr THEN cmd ELSE cmd    { $$ = ast_if($2, $4, $6); }
  | WHILE bexpr cmd               { $$ = ast_while($2, $3); }
  | cmd SEMI cmd                  { $$ = ast_seq($1, $3); }
  | LBRACE cmd RBRACE             { $$ = $2; }
  ;
... (bexpr do Ex. 3; expr do Ex. 2 mais  | ID { $$ = ast_var($1); })
%%
Cmd* root = NULL;
```

As precedências resolvem os três conflitos que a gramática tem:

- **`c1 ; c2 ; c3`**: `%left SEMI` agrupa como `(c1 ; c2) ; c3`.
- **`if b then x = 1 ; y = 2`**: com a pilha `IF bexpr THEN cmd` e o
  *lookahead* `;`, a regra (com a precedência de `THEN`) é **maior** do
  que `SEMI`, por isso reduz-se. Fica `(if b then x = 1) ; y = 2`, como em
  C. O `while b c1 ; c2` funciona da mesma forma (por isso `WHILE` também
  leva precedência).
- **`else` pendente**: com `IF bexpr THEN cmd` e *lookahead* `ELSE`, o
  `ELSE` é maior do que `THEN`, por isso faz-se *shift*. O `else` fica no
  `if` mais interior, como em C.

O Bison 3.8 compila esta gramática **sem conflitos**.

**`printAbsTree.c`**:

```c
static void printCmdAt(Cmd* c, int depth) {
  indent(depth);
  switch (c->kind) {
    case C_ASSIGN:
      printf("ASSIGN %s\n", c->attr.assign.var);
      printExprAt(c->attr.assign.expr, depth + 1);
      break;
    case C_IF:
      printf(c->attr.ifCmd.elseCmd ? "IF-ELSE\n" : "IF\n");
      printBoolAt(c->attr.ifCmd.cond, depth + 1);
      printCmdAt(c->attr.ifCmd.thenCmd, depth + 1);
      if (c->attr.ifCmd.elseCmd) printCmdAt(c->attr.ifCmd.elseCmd, depth + 1);
      break;
    case C_WHILE:
      printf("WHILE\n");
      printBoolAt(c->attr.whileCmd.cond, depth + 1);
      printCmdAt(c->attr.whileCmd.body, depth + 1);
      break;
    case C_SEQ:
      printf("SEQ\n");
      printCmdAt(c->attr.seq.fst, depth + 1);
      printCmdAt(c->attr.seq.snd, depth + 1);
      break;
  }
}
void printCmd(Cmd* command) { printCmdAt(command, 0); }
```

O `main` passa a chamar `printCmd(root)`. O `eval` de expressões já não
chega, porque as variáveis precisam de um ambiente.

**Saída real** para `if 1 then if x < 2 then y = 1 else y = 2`. O `else`
fica no `if` de dentro:

```
IF
  BOOL 1
  IF-ELSE
    RELOP <
      VAR x
      INT 2
    ASSIGN y
      INT 1
    ASSIGN y
      INT 2
```

### Ex. C --- AST de `x = 1; y = x * (2 + 3); x++` (inventado)

Agrupando à direita: `CompoundStm (x = 1) (CompoundStm (y = ...) (x++))`.
A expressão `x * (2 + 3)` é um `OpExp` com `Times`, cujo filho direito é
outro `OpExp` com `Plus` (os parêntesis não aparecem na AST).

#### (a) Valor Haskell

```haskell
prog :: Stm
prog =
  CompoundStm
    (AssignStm "x" (NumExp 1))
    (CompoundStm
       (AssignStm "y"
          (OpExp (IdExp "x")
                 Times
                 (OpExp (NumExp 2) Plus (NumExp 3))))
       (IncrStm "x"))
```

#### (b) Em C, com os construtores `mk_...`

Os três construtores que faltam seguem o padrão de `mk_op`: reservar a
estrutura, pôr a *tag*, preencher os campos **da alternativa certa** da
`union`, e clonar as cadeias (como em `mk_ident`):

```c
static char *clone(char *txt) {
  char *str = malloc(strlen(txt) + 1);
  strcpy(str, txt);
  return str;
}

Stm mk_assign(char *txt, Exp e) {
  Stm s = (Stm) malloc(sizeof(struct _stm));
  s->tag = ASSIGN;
  s->assign.ident = clone(txt);
  s->assign.expr = e;
  return s;
}

Stm mk_incr(char *txt) {
  Stm s = (Stm) malloc(sizeof(struct _stm));
  s->tag = INCR;
  s->ident = clone(txt);          // INCR: só um atributo
  return s;
}

Stm mk_compound(Stm s1, Stm s2) {
  Stm s = (Stm) malloc(sizeof(struct _stm));
  s->tag = COMPOUND;
  s->compound.fst = s1;
  s->compound.snd = s2;
  return s;
}
```

O programa:

```c
Stm prog =
  mk_compound(mk_assign("x", mk_num(1)),
    mk_compound(mk_assign("y", mk_op(TIMES, mk_ident("x"),
                                     mk_op(PLUS, mk_num(2), mk_num(3)))),
                mk_incr("x")));
```

Verificado: compilado com `gcc -Wall -std=c11`, e uma função que imprime
a AST percorrendo-a com `switch` na *tag* mostra
`{x = 1; {y = (x * (2 + 3)); x++}}`.

### Ex. D --- Interpretador para programas sequenciais (inventado)

#### Resposta

```haskell
type Env = [(String, Int)]

evalExp :: Env -> Exp -> Int
evalExp env (IdExp x) = case lookup x env of
  Just v  -> v
  Nothing -> error ("variavel nao definida: " ++ x)
evalExp _   (NumExp n) = n
evalExp env (OpExp e1 op e2) =
  let v1 = evalExp env e1
      v2 = evalExp env e2
  in case op of
       Plus  -> v1 + v2
       Minus -> v1 - v2
       Times -> v1 * v2
       Div   -> v1 `div` v2

-- substitui (ou acrescenta) o valor de x
update :: String -> Int -> Env -> Env
update x v env = (x, v) : filter ((/= x) . fst) env

exec :: Env -> Stm -> Env
exec env (AssignStm x e)     = update x (evalExp env e) env
exec env (IncrStm x)         = update x (evalExp env (IdExp x) + 1) env
exec env (CompoundStm s1 s2) = exec (exec env s1) s2
```

- Um caso por construtor, como no `process` dos slides.
- `CompoundStm s1 s2`: executa `s1` e usa o **ambiente que resulta** para
  executar `s2` (é isso que faz a sequência `;`).
- `IncrStm x` é açúcar sintático para `x = x + 1`: reaproveita o
  `evalExp`.

**Execução com o programa do Ex. C**, `exec [] prog`, passo a passo:

1. `CompoundStm (x = 1) resto`: executa primeiro `x = 1`.
   `evalExp [] (NumExp 1)` = 1. Ambiente: `[("x",1)]`.
2. Executa o `resto` = `CompoundStm (y = ...) (x++)` com `[("x",1)]`.
   Primeiro `y = x * (2 + 3)`: `evalExp` de `OpExp (IdExp "x") Times (...)`
   calcula $v_1$ = valor de `x` = 1 e $v_2$ = `evalExp` de
   `OpExp (NumExp 2) Plus (NumExp 3)` = $2+3 = 5$; `Times` → $1\times5 = 5$.
   Ambiente: `[("y",5),("x",1)]`.
3. `x++`: valor de `x` = 1, mais 1 = 2. `update` tira o `("x",1)` antigo
   e põe `("x",2)`. Ambiente: `[("x",2),("y",5)]`.

**Resultado: `[("x",2),("y",5)]`**, ou seja $x = 2$, $y = 5$ (corrido
com `runghc`). O exemplo dos slides (`a = 5+3; b = a-2`) dá
`[("b",6),("a",8)]`.

### E23.2 --- AST e precedências de expressões booleanas (Exame 2023, pergunta 2)

$E\to\texttt{id}\mid E\,\texttt{\&\&}\,E\mid E\,\texttt{||}\,E\mid\texttt{!}E\mid(E)$.

#### (a) Tipos para a AST

**Passo 1: um construtor por produção.** Os campos são as subexpressões e o
que o *token* traz (o nome, no `id`). Os operadores não são campos: já se
sabem pelo construtor.

| Produção | Construtor | Campos |
|:--|:--|:--|
| $E\to\texttt{id}$ | `Id` | o nome |
| $E\to E\,\texttt{\&\&}\,E$ | `And` | as duas expressões |
| $E\to E\,\texttt{||}\,E$ | `Or` | as duas expressões |
| $E\to\texttt{!}E$ | `Not` | uma expressão |
| $E\to(E)$ | nenhum | --- |

Os **parênteses não entram** na AST: só servem para agrupar, e a forma da
árvore já guarda o agrupamento.

**Passo 2, em Haskell** (o mais curto):

```haskell
data BExp = Id String       -- identificador
          | And BExp BExp   -- e1 && e2
          | Or  BExp BExp   -- e1 || e2
          | Not BExp        -- !e
```

Confirmar com o exemplo: `!x||(y&&z)` fica
`Or (Not (Id "x")) (And (Id "y") (Id "z"))`.

**Passo 2, em C:** uma etiqueta (`kind`) diz que nó é, uma `union` guarda os
campos de cada caso, e há uma função construtora por caso.

```c
typedef enum { ID, AND, OR, NOT } Kind;

typedef struct BExp {
  Kind kind;
  union {
    char *id;                                  /* ID      */
    struct { struct BExp *left, *right; } bin; /* AND, OR */
    struct BExp *arg;                          /* NOT     */
  } u;
} BExp;

BExp *mk_id(char *name) {
  BExp *e = malloc(sizeof(BExp));
  e->kind = ID;  e->u.id = strdup(name);
  return e;
}
BExp *mk_bin(Kind k, BExp *l, BExp *r) {
  BExp *e = malloc(sizeof(BExp));
  e->kind = k;  e->u.bin.left = l;  e->u.bin.right = r;
  return e;
}
BExp *mk_and(BExp *l, BExp *r) { return mk_bin(AND, l, r); }
BExp *mk_or (BExp *l, BExp *r) { return mk_bin(OR,  l, r); }
BExp *mk_not(BExp *a) {
  BExp *e = malloc(sizeof(BExp));
  e->kind = NOT;  e->u.arg = a;
  return e;
}
```

Compilado com `gcc -Wall`. Com uma função de impressão,
`mk_or(mk_not(mk_id("x")), mk_and(mk_id("y"), mk_id("z")))` escreve
`(!x || (y && z))`.

**Escreves no exame:** só uma das versões. Em Haskell bastam as quatro linhas
do `data`; em C são precisas a `struct` **e** as funções construtoras.

#### (b) Gramática não ambígua

**Passo 1: um não-terminal por nível**, do mais fraco (o inicial) para o
mais forte: $E$ para `||`, $A$ para `&&`, $N$ para `!`, `id` e parênteses.

**Passo 2: escolher a associatividade.** À esquerda, o não-terminal repete-se
do lado **esquerdo** do operador; do outro lado fica o nível seguinte.

$$E\to E\,\texttt{||}\,A\mid A \qquad A\to A\,\texttt{\&\&}\,N\mid N
\qquad N\to\texttt{!}N\mid\texttt{id}\mid(E)$$

- Cada nível tem a alternativa "passar ao seguinte" ($E\to A$, $A\to N$);
  sem ela, `x` sozinho não se derivava.
- É $N\to\texttt{!}N$ e não $\texttt{!}E$: com $\texttt{!}E$, `!x||y` também
  se lia `!(x||y)`.
- Os parênteses voltam ao início ($E$), por isso lá dentro cabe tudo.

**Passo 3: confirmar com o exemplo** `!x||y&&z`. O `||` só pode vir de
$E\to E\,\texttt{||}\,A$, que fica na raiz:

- à esquerda, $E\Rightarrow A\Rightarrow N\Rightarrow\texttt{!}N\Rightarrow
  \texttt{!x}$;
- à direita, $A\Rightarrow A\,\texttt{\&\&}\,N$, que dá `y&&z`.

Fica `(!x)||(y&&z)`, como se pede. Verificado por força bruta: mesmas frases
que a gramática original até 7 *tokens*, e no máximo uma árvore por frase.

**Escreves no exame:** as três linhas da gramática e "associatividade à
esquerda". À direita também valia: $E\to A\,\texttt{||}\,E\mid A$ e
$A\to N\,\texttt{\&\&}\,A\mid N$, com o mesmo $N$.

## Aula 7 --- Descida recursiva

### Ex. E --- Traçar o analisador Haskell (inventado)

#### (a) `accepted` em `if 1=1 then print 2=3 else begin print 4=4 end`

*Tokens*: `[IF, NUM, EQUAL, NUM, THEN, PRINT, NUM, EQUAL, NUM, ELSE, BEGIN, PRINT, NUM, EQUAL, NUM, END]`.

1. `parseS` vê `IF`: $S\to\texttt{if}\,E\,\texttt{then}\,S\,\texttt{else}\,S$;
   `toks` = `[NUM, EQUAL, NUM, THEN, PRINT, ...]`.
2. `toks1 = parseE toks`: consome `NUM`, `EQUAL`, `NUM`; devolve
   `[THEN, PRINT, NUM, EQUAL, NUM, ELSE, BEGIN, PRINT, NUM, EQUAL, NUM, END]`.
3. `toks2 = consume THEN toks1` = `[PRINT, NUM, EQUAL, NUM, ELSE, BEGIN, PRINT, NUM, EQUAL, NUM, END]`.
4. `toks3 = parseS toks2`: vê `PRINT`, $S\to\texttt{print}\,E$;
   `parseE [NUM, EQUAL, NUM, ELSE, ...]` devolve
   `[ELSE, BEGIN, PRINT, NUM, EQUAL, NUM, END]`.
5. `toks4 = consume ELSE toks3` = `[BEGIN, PRINT, NUM, EQUAL, NUM, END]`.
6. `parseS toks4`: vê `BEGIN`, $S\to\texttt{begin}\,S\,L$;
   `parseS [PRINT, NUM, EQUAL, NUM, END]` vê `PRINT` e o `parseE`
   devolve `[END]`.
7. `parseL [END]`: vê `END`, $L\to\texttt{end}$, devolve `[]`.

O `parseS` inicial devolve `[]`, por isso `accepted` = `null []` = `True`
(saída real do `runghc`: `True`).

#### (b) Onde falha `begin print 1=1 print 2=2 end`

`parseS` vê `BEGIN` e chama `parseS [PRINT, NUM, EQUAL, NUM, PRINT, ...]`,
que consome `print 1=1` e devolve `[PRINT, NUM, EQUAL, NUM, END]`. Esta
lista vai para `parseL`, que só tem casos para `END` ($L\to\texttt{end}$)
e `SEMI` ($L\to\texttt{;}\,S\,L$): o `PRINT` cai no `_` e dá
`error "syntax error"`. Falta o `;` entre as duas instruções. Saída real:
`Desc.hs: syntax error`.

#### (c) `parseS` e `accepted` em `print 1=1 end`

`parseS [PRINT, NUM, EQUAL, NUM, END]` vê `PRINT`, o `parseE` consome
`NUM EQUAL NUM` e devolve **`[END]`**: o `parseS` não dá erro, porque só
reconhece um prefixo. `accepted` = `null [END]` = **`False`**: sobra um
*token*. É para isto que serve o marcador do final.

### Ex. F --- Descida recursiva em C completa (inventado)

#### Resposta

O `getToken` simula o *lexer* lendo de um *array*; `EOF` passa a `EOF_`
(o `stdio.h` define `EOF` como macro).

```c
#include <stdio.h>
#include <stdlib.h>
typedef enum { IF, THEN, ELSE, BEGIN, END, PRINT, SEMI, NUM, EQUAL, EOF_ } Token;
static const char *nome[] = {"IF","THEN","ELSE","BEGIN","END","PRINT","SEMI","NUM","EQUAL","EOF"};

static Token *input; static int pos;
Token getToken(void) { return input[pos++]; }   /* simula o lexer */

Token next;
void advance(void) { next = getToken(); }
void error(const char *msg) { printf("erro: %s (token %s)\n", msg, nome[next]); exit(1); }
void consume(Token t) { if (next == t) advance(); else error("token inesperado"); }

void parse_S(void); void parse_L(void); void parse_E(void);
/* parse_S, parse_E e parse_L exatamente como no resumo */

void accepted(void) { parse_S(); consume(EOF_); printf("aceite\n"); }

int main(int argc, char **argv) {
  Token p1[] = {BEGIN, PRINT, NUM, EQUAL, NUM, SEMI, PRINT, NUM, EQUAL, NUM, END, EOF_};
  Token p2[] = {PRINT, NUM, EQUAL, NUM, END, EOF_};
  input = argc > 1 ? p2 : p1; pos = 0;
  advance();            /* carrega o primeiro token em next */
  accepted();
  return 0;
}
```

Saídas reais (`gcc -Wall`, sem avisos):

```
$ ./desc            # begin print 1=1 ; print 2=3 end
aceite
$ ./desc x          # print 1=1 end
erro: token inesperado (token END)
```

No segundo, `parse_S` reconhece `print 1=1` sem erro e é o
`consume(EOF_)` do `accepted` que falha, porque o próximo é `END`.

## Aula 7 --- Gramáticas LL(1)

### Ex. G --- Descida recursiva para as expressões (Exercício dos slides)

#### Resposta

Uma função por não-terminal; em $E'$ e $T'$ o último caso é a produção
$\varepsilon$, usada com qualquer outro símbolo (como nos slides: "outro
→ $E'\to\varepsilon$").

```haskell
data Token = NUM | PLUS | MINUS | TIMES | DIV | LPAREN | RPAREN
  deriving (Eq, Show)

consume :: Token -> [Token] -> [Token]
consume tok (first:rest) | tok == first = rest
consume tok _ = error ("expected " ++ show tok)

parseE, parseE', parseT, parseT', parseF :: [Token] -> [Token]
parseE toks = parseE' (parseT toks)               -- E  -> T E'

parseE' (PLUS  : toks) = parseE' (parseT toks)    -- E' -> + T E'
parseE' (MINUS : toks) = parseE' (parseT toks)    -- E' -> - T E'
parseE' toks           = toks                     -- E' -> eps

parseT toks = parseT' (parseF toks)               -- T  -> F T'

parseT' (TIMES : toks) = parseT' (parseF toks)    -- T' -> * F T'
parseT' (DIV   : toks) = parseT' (parseF toks)    -- T' -> / F T'
parseT' toks           = toks                     -- T' -> eps

parseF (NUM    : toks) = toks                     -- F  -> num
parseF (LPAREN : toks) = consume RPAREN (parseE toks)  -- F -> ( E )
parseF _               = error "syntax error"

accepted :: [Token] -> Bool
accepted toks = null (parseE toks)
```

Saídas reais (`runghc`):

| Entrada | Resultado |
|:--|:--|
| `1+2*3` | `True` |
| `1*(2-3)/4` | `True` |
| `1+)` | `syntax error` (o `parseF` vê `RPAREN`) |
| `1+` | `syntax error` (o `parseF` vê a lista vazia) |

Em `1+)`, o `+` leva a $E'\to +\,T\,E'$ e o $T$ precisa de um $F$, que
não pode começar por `)`.

### Ex. H --- NULLABLE, FIRST, FOLLOW e tabela das expressões transformadas (inventado)

Gramática: $S'\to E\,\$$, $E\to TE'$,
$E'\to +TE'\mid -TE'\mid\varepsilon$, $T\to FT'$,
$T'\to *FT'\mid /FT'\mid\varepsilon$, $F\to\texttt{num}\mid(E)$.

#### (a) Equações e cálculo iterativo de NULLABLE, FIRST e FOLLOW

**NULLABLE** ($N$):

- $N(S') = N(E)\wedge N(\$) = N(E)\wedge$ False
- $N(E) = N(T)\wedge N(E')$
- $N(E') = (N(+)\wedge\dots)\vee(N(-)\wedge\dots)\vee N(\varepsilon) =$ True
- $N(T) = N(F)\wedge N(T')$
- $N(T') =$ True (mesma razão)
- $N(F) = N(\texttt{num})\vee N((E)) =$ False

Iteração 1 (com a coluna 0, tudo False): $E'$ e $T'$ True, o resto False.
Iteração 2: $N(E)$ = False $\wedge$ True = False, $N(T)$ = False
$\wedge$ True = False; nada muda. **Só $E'$ e $T'$ são anuláveis.**

**FIRST** ($T$ e $F$ não anuláveis, por isso só conta o 1.º símbolo):

- FIRST($S'$) = FIRST($E$); FIRST($E$) = FIRST($T$); FIRST($T$) = FIRST($F$)
- FIRST($E'$) = $\{+\}\cup\{-\}\cup\emptyset$; FIRST($T'$) = $\{*\}\cup\{/\}\cup\emptyset$
- FIRST($F$) = $\{\texttt{num}, (\}$

| | 0 | 1 | 2 | 3 | 4 | 5 |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|
| $S'$ | $\emptyset$ | $\emptyset$ | $\emptyset$ | $\emptyset$ | num ( | num ( |
| $E$ | $\emptyset$ | $\emptyset$ | $\emptyset$ | num ( | num ( | num ( |
| $E'$ | $\emptyset$ | + $-$ | + $-$ | + $-$ | + $-$ | + $-$ |
| $T$ | $\emptyset$ | $\emptyset$ | num ( | num ( | num ( | num ( |
| $T'$ | $\emptyset$ | $*$ / | $*$ / | $*$ / | $*$ / | $*$ / |
| $F$ | $\emptyset$ | num ( | num ( | num ( | num ( | num ( |

**FOLLOW**, ocorrência a ocorrência:

- $S'\to\underline{E}\,\$$: FOLLOW($E$) $\supseteq\{\$\}$.
- $E\to\underline{T}E'$: FOLLOW($T$) $\supseteq$ FIRST($E'$) = $\{+,-\}$;
  $E'$ anulável: FOLLOW($T$) $\supseteq$ FOLLOW($E$).
- $E\to T\underline{E'}$: FOLLOW($E'$) $\supseteq$ FOLLOW($E$).
- $E'\to +\underline{T}E'$ (e $-$): FOLLOW($T$) $\supseteq\{+,-\}$ e
  $\supseteq$ FOLLOW($E'$).
- $E'\to +T\underline{E'}$: FOLLOW($E'$) $\supseteq$ FOLLOW($E'$) (nada).
- $T\to\underline{F}T'$: FOLLOW($F$) $\supseteq\{*,/\}$ e $\supseteq$
  FOLLOW($T$). $T\to F\underline{T'}$: FOLLOW($T'$) $\supseteq$ FOLLOW($T$).
- $T'\to *\underline{F}T'$ (e $/$): FOLLOW($F$) $\supseteq\{*,/\}$ e
  $\supseteq$ FOLLOW($T'$); $T'\to *F\underline{T'}$: nada.
- $F\to(\underline{E})$: FOLLOW($E$) $\supseteq\{)\}$.

Juntando: FOLLOW($E$) $\supseteq\{\$,)\}$; FOLLOW($E'$) $\supseteq$
FOLLOW($E$); FOLLOW($T$) $\supseteq\{+,-\}\cup$ FOLLOW($E$) $\cup$
FOLLOW($E'$); FOLLOW($T'$) $\supseteq$ FOLLOW($T$); FOLLOW($F$)
$\supseteq\{*,/\}\cup$ FOLLOW($T$) $\cup$ FOLLOW($T'$).

| | 0 | 1 | 2 | 3 | 4 |
|:--|:-:|:-:|:-:|:-:|:-:|
| $E$ | $\emptyset$ | \$ ) | \$ ) | \$ ) | \$ ) |
| $E'$ | $\emptyset$ | $\emptyset$ | \$ ) | \$ ) | \$ ) |
| $T$ | $\emptyset$ | + $-$ | + $-$ \$ ) | + $-$ \$ ) | + $-$ \$ ) |
| $T'$ | $\emptyset$ | $\emptyset$ | + $-$ | + $-$ \$ ) | + $-$ \$ ) |
| $F$ | $\emptyset$ | $*$ / | $*$ / + $-$ | $*$ / + $-$ \$ ) | $*$ / + $-$ \$ ) |

Ex.: na 2, FOLLOW($T$) = $\{+,-\}\cup\{\$,)\}$ (FOLLOW($E$) da coluna 1)
$\cup\,\emptyset$ (FOLLOW($E'$) da coluna 1). A 4 repete a 3. (Confirmado
por um programa que aplica as equações.)

#### (b) Tabela de *parsing* preditivo; é LL(1)?

- $S'\to E\,\$$, $E\to TE'$, $T\to FT'$: FIRST = $\{\texttt{num}, (\}$.
- $E'\to +TE'$ em $+$; $E'\to -TE'$ em $-$; $E'\to\varepsilon$ em
  FOLLOW($E'$) = $\{\$,)\}$.
- $T'\to *FT'$ em $*$; $T'\to /FT'$ em $/$; $T'\to\varepsilon$ em
  FOLLOW($T'$) = $\{+,-,\$,)\}$.
- $F\to\texttt{num}$ em num; $F\to(E)$ em `(`.

| | num | $+$ | $-$ | $*$ | / | ( | ) | \$ |
|:--|:--|:--|:--|:--|:--|:--|:--|:--|
| $S'$ | $E\,\$$ | | | | | $E\,\$$ | | |
| $E$ | $TE'$ | | | | | $TE'$ | | |
| $E'$ | | $+TE'$ | $-TE'$ | | | | $\varepsilon$ | $\varepsilon$ |
| $T$ | $FT'$ | | | | | $FT'$ | | |
| $T'$ | | $\varepsilon$ | $\varepsilon$ | $*FT'$ | $/FT'$ | | $\varepsilon$ | $\varepsilon$ |
| $F$ | num | | | | | $(E)$ | | |

(cada entrada é o lado direito da produção da linha). No máximo uma
produção por entrada: **é LL(1)**.

### Ex. I --- Parsing de num + num * num com a pilha (inventado)

#### Resposta

Tabela do Ex. H(b); pilha com o topo à esquerda.

| Pilha | Entrada | Ação |
|:--|--:|:--|
| $S'$ | `num+num*num$` | $S'\to E\,\$$ |
| $E\,\$$ | `num+num*num$` | $E\to TE'$ |
| $T\,E'\,\$$ | `num+num*num$` | $T\to FT'$ |
| $F\,T'\,E'\,\$$ | `num+num*num$` | $F\to\texttt{num}$ |
| num $T'\,E'\,\$$ | `num+num*num$` | consumir num |
| $T'\,E'\,\$$ | `+num*num$` | $T'\to\varepsilon$ (coluna $+$) |
| $E'\,\$$ | `+num*num$` | $E'\to +TE'$ |
| $+\,T\,E'\,\$$ | `+num*num$` | consumir $+$ |
| $T\,E'\,\$$ | `num*num$` | $T\to FT'$ |
| $F\,T'\,E'\,\$$ | `num*num$` | $F\to\texttt{num}$ |
| num $T'\,E'\,\$$ | `num*num$` | consumir num |
| $T'\,E'\,\$$ | `*num$` | $T'\to *FT'$ |
| $*\,F\,T'\,E'\,\$$ | `*num$` | consumir $*$ |
| $F\,T'\,E'\,\$$ | `num$` | $F\to\texttt{num}$ |
| num $T'\,E'\,\$$ | `num$` | consumir num |
| $T'\,E'\,\$$ | `$` | $T'\to\varepsilon$ |
| $E'\,\$$ | `$` | $E'\to\varepsilon$ |
| \$ | `$` | consumir \$ |
| $\varepsilon$ | $\varepsilon$ | aceitação |

As produções usadas formam a árvore da figura de `1 + 2 * 3` no resumo.

### Ex. J --- Fatorização à esquerda de S para aSb ou ab (inventado)

#### (a) Não é LL(1)

Com $S'\to S\,\$$: nada é anulável, FIRST($aSb$) = $\{a\}$ e FIRST($ab$)
= $\{a\}$. As duas produções de $S$ vão para a entrada (linha $S$, coluna
$a$): **duas produções na mesma entrada**, logo não é LL(1). Com um só
símbolo de *look-ahead* não se sabe se o `a` abre um $aSb$ ou um $ab$.

#### (b) Fatorizar, mostrar que é LL(1) e fazer o *parsing* de `aabb`

O prefixo comum é $a$: $S\to aX$, $X\to Sb\mid b$ (mesma linguagem,
$a^nb^n$ com $n\ge 1$).

- NULLABLE: tudo False (nenhuma produção $\varepsilon$; cada lado direito
  tem um terminal ou um $S$ não anulável).
- FIRST($S$) = $\{a\}$; FIRST($X$) = FIRST($Sb$) $\cup$ FIRST($b$) =
  $\{a\}\cup\{b\}$ = $\{a,b\}$.
- FOLLOW($S$) $\supseteq\{\$\}$ ($S'\to S\$$) e $\{b\}$ ($X\to Sb$);
  FOLLOW($X$) $\supseteq$ FOLLOW($S$) ($S\to aX$, $X$ no fim):
  ambos $\{b,\$\}$. Sem produções anuláveis, não entram na tabela.

| | $a$ | $b$ | \$ |
|:--|:--|:--|:--|
| $S'$ | $S'\to S\,\$$ | | |
| $S$ | $S\to aX$ | | |
| $X$ | $X\to Sb$ | $X\to b$ | |

FIRST($Sb$) = $\{a\}$ e FIRST($b$) = $\{b\}$ são disjuntos: no máximo
uma produção por entrada, **é LL(1)**.

| Pilha | Entrada | Ação |
|:--|--:|:--|
| $S'$ | `aabb$` | $S'\to S\,\$$ |
| $S\,\$$ | `aabb$` | $S\to aX$ |
| $a\,X\,\$$ | `aabb$` | consumir $a$ |
| $X\,\$$ | `abb$` | $X\to Sb$ (coluna $a$) |
| $S\,b\,\$$ | `abb$` | $S\to aX$ |
| $a\,X\,b\,\$$ | `abb$` | consumir $a$ |
| $X\,b\,\$$ | `bb$` | $X\to b$ (coluna $b$) |
| $b\,b\,\$$ | `bb$` | consumir $b$ |
| $b\,\$$ | `b$` | consumir $b$ |
| \$ | `$` | consumir \$ |
| $\varepsilon$ | $\varepsilon$ | aceitação |

### E23R.2 --- Árvores e descida recursiva (Exame 2023, recurso, pergunta 2)

#### (a) Árvores de derivação

Cada $E'$ e $T'$ que "acaba" usa a produção vazia (folha ε).

![Árvore de derivação de 1+2*3](figuras/sol_arv_exame2023r_a.svg){width=75%}

![Árvore de derivação de (3+4)*5](figuras/sol_arv_exame2023r_b.svg){width=95%}

Em `1+2*3`, o `*` fica dentro do $T$ do segundo termo, por baixo do `+`:
a gramática dá a precedência certa. Em `(3+4)*5`, a soma está dentro de
$F\to(E)$.

#### (b) *Parser* por descida recursiva

Uma função por não-terminal, que consome os *tokens* desse não-terminal.
Traduz-se o lado direito por ordem: terminal → `consume`, não-terminal →
chamar a sua função. A produção escolhe-se pelo próximo *token* (a gramática
é LL(1)); em $E'$ e $T'$, um *token* que não seja `+`/`*` escolhe a produção
vazia. Em C (o enunciado aceita C ou Haskell):

```c
typedef enum { NUM, PLUS, TIMES, LPAR, RPAR, END } Token;   // END = fim ($)

Token next;                                 // próximo token (global)
void advance(void) { next = getToken(); }   // getToken: o analisador lexical
void consume(Token t) {                     // aqui tem de estar o token t
  if (next == t) advance(); else error("erro de sintaxe");
}

void parse_E(void); void parse_E1(void);    // E1 é o E', T1 é o T'
void parse_T(void); void parse_T1(void); void parse_F(void);

void parse_E(void) { parse_T(); parse_E1(); }   // E  -> T E'
void parse_E1(void) {
  if (next == PLUS) {                       // E' -> + T E'
    consume(PLUS); parse_T(); parse_E1();
  }                                         // E' -> (vazio): não faz nada
}
void parse_T(void) { parse_F(); parse_T1(); }   // T  -> F T'
void parse_T1(void) {
  if (next == TIMES) {                      // T' -> * F T'
    consume(TIMES); parse_F(); parse_T1();
  }                                         // T' -> (vazio): não faz nada
}
void parse_F(void) {
  if (next == NUM) {                        // F  -> num
    consume(NUM);
  } else if (next == LPAR) {                // F  -> ( E )
    consume(LPAR); parse_E(); consume(RPAR);
  } else error("esperava num ou (");
}

int main(void) {
  advance();                                // carrega o 1.º token
  parse_E();
  consume(END);                             // não pode sobrar nada
  printf("aceite\n");
  return 0;
}
```

O `getToken` é o analisador lexical e o `error` escreve a mensagem e termina.
Compilado e corrido: `1+2*3` e `(3+4)*5` são aceites; `1+2)` dá
`erro de sintaxe` no `consume(END)` (sobra o `)`).

### E22.2 --- FIRST/FOLLOW e descida recursiva (Exame 2022, pergunta 2)

$E\to\texttt{id}\,(L)$, $E\to\texttt{num}$, $L\to ER$, $R\to\,;L$,
$R\to\varepsilon$, mais $S\to E\,\$$.

#### (a) NULLABLE, FIRST e FOLLOW

| Produção | NULLABLE | FIRST | FOLLOW |
|:--|:--|:--|:--|
| $S\to E\,\$$ | falso | $F(S)\supseteq F(E)$ | $\$\in FW(E)$ |
| $E\to\texttt{id}\,(L)$ | falso | $\texttt{id}\in F(E)$ | $\texttt{)}\in FW(L)$ |
| $E\to\texttt{num}$ | falso | $\texttt{num}\in F(E)$ | |
| $L\to ER$ | $N(L)\supseteq N(E)\wedge N(R)$ | $F(L)\supseteq F(E)$ | $F(R)\subseteq FW(E)$; $FW(L)\subseteq FW(E)$ (porque $R$ é anulável); $FW(L)\subseteq FW(R)$ |
| $R\to\,;L$ | falso | $\texttt{;}\in F(R)$ | $FW(R)\subseteq FW(L)$ |
| $R\to\varepsilon$ | $N(R)$ = verdadeiro | | |

**Solução mínima:**

- NULLABLE: $R$ = verdadeiro; $E$ = falso; $L$ = $N(E)\wedge N(R)$ =
  falso.
- FIRST($E$) = FIRST($L$) = {`id`, `num`}; FIRST($R$) = {`;`}.
- FOLLOW($L$) = {`)`} e FOLLOW($R$) = FOLLOW($L$) = {`)`}.
- FOLLOW($E$) = {\$} ∪ FIRST($R$) ∪ FOLLOW($L$) = {\$, `;`, `)`}.

#### (b) *Parser* por descida recursiva

Uma função por não-terminal. Traduz-se o lado direito por ordem: terminal →
`consume`, não-terminal → chamar a sua função. Em C (o enunciado aceita C ou
Haskell):

```c
typedef enum { ID, NUM, LPAR, RPAR, SEMI, END } Token;   // END = fim ($)

Token next;                                 // próximo token (global)
void advance(void) { next = getToken(); }   // getToken: o analisador lexical
void consume(Token t) {                     // aqui tem de estar o token t
  if (next == t) advance(); else error("erro de sintaxe");
}

void parse_E(void); void parse_L(void); void parse_R(void);

void parse_E(void) {
  if (next == ID) {                         // E -> id ( L )
    consume(ID); consume(LPAR); parse_L(); consume(RPAR);
  } else if (next == NUM) {                 // E -> num
    consume(NUM);
  } else error("esperava id ou num");
}
void parse_L(void) { parse_E(); parse_R(); }   // L -> E R
void parse_R(void) {
  if (next == SEMI) {                       // R -> ; L
    consume(SEMI); parse_L();
  }                                         // R -> (vazio): não faz nada
}

int main(void) {
  advance();                                // carrega o 1.º token
  parse_E();
  consume(END);                             // não pode sobrar nada
  printf("aceite\n");
  return 0;
}
```

O `getToken` é o analisador lexical (o enunciado dispensa-o) e o `error`
escreve a mensagem e termina. Em `parse_R`, o *token* `;` escolhe $R\to\,;L$ e
qualquer outro escolhe a produção vazia. É o FOLLOW($R$) = {`)`} da alínea
(a): o `)` é depois consumido por `parse_E`. Compilado e corrido: `7` e
`f(1;g(2;3))` são aceites; `f(1;)` dá o erro `esperava id ou num`.

## Aula 8 --- Âmbitos

### Ex. K --- Âmbitos de x e y (inventado)

#### Resposta

Regra: cada uso liga-se à declaração envolvente **mais próxima**.

| Linha | `x` | `y` |
|:-:|:--|:--|
| 5 | `float x` da linha 4 (bloco interior) | parâmetro `int y` da linha 2 |
| 7 | `char x` da linha 3 (o bloco da linha 4 já fechou) | parâmetro `int y` da linha 2 |
| 9 | `int x` global da linha 1 (`h` não declara `x`) | (não é usado; seria o `float y` global) |

O parâmetro `y` de `g` esconde o `float y` global dentro de todo o corpo
de `g`.

## Aula 8 --- Tabelas de símbolos

### Ex. L --- Pilha da tabela de símbolos (inventado)

Base à esquerda, $\mid$ marca um topo guardado. `g` e `h` entram no âmbito
global antes de se abrir o âmbito da função.

#### (a) Linha 5

(x,int) (y,float) (g,fun) $\mid$ (y,int) (x,char) $\mid$ (x,float)

- `x`: do topo, (x,float) ⇒ **float**.
- `y`: (x,float) não, (x,char) não, (y,int) ⇒ **int**.

#### (b) Linha 7

O bloco da linha 4 fechou (topo reposto) e abriu-se o da linha 6:

(x,int) (y,float) (g,fun) $\mid$ (y,int) (x,char) $\mid$ (z,int)

- `x`: (z,int) não, (x,char) ⇒ **char**.
- `y`: (z,int), (x,char) não, (y,int) ⇒ **int**.

#### (c) Linha 9

O âmbito de `g` fechou; inseriu-se `h` e abriu-se o seu âmbito (vazio):

(x,int) (y,float) (g,fun) (h,fun) $\mid$

- `x`: (h,fun), (g,fun), (y,float) não, (x,int) ⇒ **int**.
- `y`: (h,fun), (g,fun) não, (y,float) ⇒ **float**.

### Ex. M --- Tabela de partição com N = 7 (inventado)

#### (a) Valores de h

- $h(\texttt{x}) = 120 \bmod 7 = 1$ ($7\cdot17 = 119$).
- $h(\texttt{y}) = 121 \bmod 7 = 2$.
- $h(\texttt{n}) = 110 \bmod 7 = 5$ ($7\cdot15 = 105$).
- `yx`: $121 \to 121\cdot16 + 120 = 2056$; $2056 \bmod 7 = 5$
  ($7\cdot293 = 2051$).

Confirmado com a função em C.

#### (b) Buckets dentro do âmbito novo

| *Bucket* | Lista (cabeça à esquerda) |
|:-:|:--|
| 0, 3, 4, 6 | |
| 1 | x (local) → x (global) |
| 2 | y |
| 5 | yx → n |

Duas colisões: `x` repetido (o local esconde o global) e `yx`/`n`
(chaves diferentes, mesmo *hash*).

#### (c) Buckets depois de fechar o âmbito

Retiram-se as entradas que o âmbito inseriu (`yx` e o `x` local):

| *Bucket* | Lista |
|:-:|:--|
| 1 | x (global) |
| 2 | y |
| 5 | n |

### Ex. N --- Tabela com Data.Map (inventado)

#### Resposta

Como `Data.Map` é persistente, cada âmbito é só um nome novo para a
tabela estendida; "fechar" é voltar a usar o nome de fora.

```haskell
import qualified Data.Map as Map
type Table = Map.Map String String

scopes :: (String, String)          -- (j no bloco 1, j depois do bloco 1)
scopes =
  let global = Map.fromList [("i","int"), ("j","int"), ("f","fun")]
      emF    = foldl (\t (k,v) -> Map.insert k v t) global
                     [("size","int"), ("i","char"), ("temp","char")]
      bloco1 = Map.insert "j" "double" emF
  in (Map.findWithDefault "?" "j" bloco1, Map.findWithDefault "?" "j" emF)
```

Saída (GHC): `("double","int")`. O `Map.insert` do bloco 1 não mexeu em
`emF`.

## Aula 9 --- Declarações e comandos

### Ex. O --- Aplicar checkExpr e checkStm (inventado)

`env = {x ↦ int, b ↦ bool}`.

#### (a) Soma com uma comparação

`checkExpr env (Add (Var "x") (LessThan (Num 1) (Var "x")))`:

1. `t1 = checkExpr env (Var "x")`: `lookup` dá `Just TyInt` ⇒ `TyInt`.
2. `t2 = checkExpr env (LessThan (Num 1) (Var "x"))`: `Num 1` ⇒ `TyInt`,
   `Var "x"` ⇒ `TyInt`; ambos `TyInt` ⇒ `TyBool`.
3. `Add`: `t2 = TyBool` ≠ `TyInt` ⇒ **`type error in +`**.

**Escreves no exame:** "`Var "x"` é `TyInt`; `LessThan (Num 1) (Var "x")` é `TyBool`; o `Add` exige dois `TyInt`, logo dá `type error in +`."

#### (b) if-then

`checkStm env (IfThen (Var "b") (Assign "b" (LessThan (Var "x") (Num 0))))`:

1. `tycond = checkExpr env (Var "b")` = `TyBool`.
2. Corpo: `lookup b` = `Just TyBool`; `checkExpr env (LessThan (Var "x")
   (Num 0))` = `TyBool` (dois `TyInt`); iguais ⇒ `True`.
3. `TyBool` e `True` ⇒ **`True`** (bem tipado).

#### (c) Bloco que redeclara b

1. `env' = extendEnv env [("b",TyInt)] = {x ↦ int, b ↦ int}`:
   `Map.insert` substitui o `b ↦ bool`.
2. `Assign "b" (Add (Var "b") (Num 1))`: `lookup b` em `env'` =
   `TyInt`; `Add`: `Var "b"` ⇒ `TyInt`, `Num 1` ⇒ `TyInt` ⇒ `TyInt`;
   iguais ⇒ `True`.
3. `all` de `[True]` ⇒ **`True`**. O `b` interior esconde o exterior.

**Escreves no exame:** "Dentro do bloco, `env' = {x ↦ int, b ↦ int}`. `Add (Var "b") (Num 1)` é `TyInt`, o mesmo tipo de `b` em `env'`: `True`."

### Ex. P --- Mul, And, Not e IfThen (inventado)

#### Resposta

```haskell
data Expr = ... | Mul Expr Expr | And Expr Expr | Not Expr

checkExpr env (Mul e1 e2)
  = let t1 = checkExpr env e1
        t2 = checkExpr env e2
    in if t1==TyInt && t2==TyInt then TyInt else error "type error in *"
checkExpr env (And e1 e2)
  = let t1 = checkExpr env e1
        t2 = checkExpr env e2
    in if t1==TyBool && t2==TyBool then TyBool else error "type error in &&"
checkExpr env (Not e)
  = if checkExpr env e == TyBool then TyBool else error "type error in not"

checkStm env (IfThen cond stm)
  = let tycond = checkExpr env cond
        check  = checkStm env stm
    in if tycond == TyBool && check then True else error "type error in if then"
```

Saídas (GHC, `env = {x ↦ int, b ↦ bool}`):
`checkExpr env (Not (LessThan (Num 1) (Num 2)))` = `TyBool`;
`checkExpr env (And (Num 1) (Var "b"))` ⇒ `type error in &&` (`Num 1` é
`TyInt`).

## Aula 9 --- Funções

### Ex. Q --- checkFunDef de uma função recursiva (inventado)

#### Resposta

Não há subtração, por isso `n + -1` é `Add (Var "n") (Num (-1))`:

```haskell
FunDef "sum" [("n",TyInt)] TyInt
  (IfThenElse (LessThan (Var "n") (Num 1))
     (Return (Num 0))
     (Return (Add (Var "n") (FunCall "sum" [Add (Var "n") (Num (-1))]))))
```

1. `tyargs = [TyInt]`.
2. `env' = {sum ↦ TyFun [TyInt] TyInt, n ↦ int}`.
3. `checkStm env' (Just TyInt) (IfThenElse ...)`:
   - condição: `LessThan (Var "n") (Num 1)` ⇒ `TyBool`;
   - `Return (Num 0)`: `TyInt == TyInt` ⇒ `True`;
   - `Return (Add (Var "n") (FunCall "sum" [...]))`: o argumento
     `Add (Var "n") (Num (-1))` ⇒ `TyInt`; `lookup sum` em `env'` =
     `TyFun [TyInt] TyInt`, `[TyInt] == [TyInt]` ⇒ a chamada é `TyInt`;
     `Add` de dois `TyInt` ⇒ `TyInt`, igual ao esperado ⇒ `True`;
   - `TyBool`, `True`, `True` ⇒ `True`.
4. Resultado: **`{sum ↦ TyFun [TyInt] TyInt}`** (corrido em GHC).

A chamada recursiva é aceite no passo 2: `env'` já tem `sum` com o seu
tipo **antes** de se verificar o corpo.

## Aula 10 --- Tradução de comandos

Todas as traduções desta aula foram geradas por uma implementação dos
esquemas dos slides (a mesma ordem de `newTemp`/`newLabel`) e conferidas
à mão. Tabela: `x ↦ t0`, `y ↦ t1`, `z ↦ t2`; temporários novos a partir
de `t3`, etiquetas a partir de `L1`.

### Ex. 1 --- Traduzir para código de três endereços (Folha lab. 5)

#### (a) `y = 1+x+3*x*x;`

Com a associatividade à esquerda, a árvore é `(1+x) + ((3*x)*x)`, e a
atribuição é `transExpr(..., table, t1)` (o temporário de `y`).

1. Raiz `+`, destino `t1`: `t3`, `t4` novos.
2. `1+x` com destino `t3`: `t5`, `t6`; `[t5 := 1, t6 := t0, t3 := t5 + t6]`.
3. `(3*x)*x` com destino `t4`: `t7`, `t8`.
4. `3*x` com destino `t7`: `t9`, `t10`; `[t9 := 3, t10 := t0, t7 := t9 * t10]`.
5. `x` com destino `t8`: `[t8 := t0]`; junta `[t4 := t7 * t8]`.
6. Junta `[t1 := t3 + t4]`.

```
t5 := 1
t6 := t0
t3 := t5 + t6
t9 := 3
t10 := t0
t7 := t9 * t10
t8 := t0
t4 := t7 * t8
t1 := t3 + t4
```

#### (c) `if(x<0) x = -1*x;`

1. `if` sem `else`: `L1`, `L2`.
2. `transCond(x < 0, L1, L2)`: `t3`, `t4`; `[t3 := t0, t4 := 0,
   COND t3 < t4 L1 L2]`.
3. `[LABEL L1]`; `x = -1*x` → `transExpr(-1*x, table, t0)`: `t5`, `t6`;
   `[t5 := -1, t6 := t0, t0 := t5 * t6]`.
4. `[LABEL L2]`.

```
t3 := t0
t4 := 0
COND t3 < t4 L1 L2
LABEL L1
t5 := -1
t6 := t0
t0 := t5 * t6
LABEL L2
```

### Ex. 4 --- Regras para outros ciclos (Folha lab. 5)

#### (a) Regra para `do s while (c);`

O corpo vem primeiro e a condição volta ao início se for verdadeira:

```
transStm(do stm1 while (cond), table) =
    L1 = newLabel();  L2 = newLabel()
    code1 = transStm(stm1, table)
    code2 = transCond(cond, table, L1, L2)
    return [LABEL L1] ++ code1 ++ code2 ++ [LABEL L2]
```

Com `loop = L1` e `end = L2`, dá exatamente o exemplo do enunciado:
`LABEL loop; i := i + 1; COND i < 10 loop end; LABEL end`.

#### (b) Regra para o `while` com a condição no fim

```
transStm(while (cond) stm1, table) =
    L1 = newLabel();  L2 = newLabel();  L3 = newLabel()     -- loop, cond, end
    code1 = transStm(stm1, table)
    code2 = transCond(cond, table, L1, L3)
    return [JUMP L2, LABEL L1] ++ code1 ++ [LABEL L2] ++ code2 ++ [LABEL L3]
```

Faz **um** salto por iteração (o `COND`, que volta a `L1` enquanto a
condição for verdadeira), mais um `JUMP L2` só à entrada. A regra das
aulas faz dois por iteração (o `COND` e o `JUMP L1`).

## Aula 10 --- Funções

### Ex. 1 --- Chamada de função (Folha lab. 5)

#### (b) `z = 3+f(x+y,x*y);`

1. Raiz `+`, destino `t2` (o de `z`): `t3`, `t4`; `3` → `[t3 := 3]`.
2. `f(x+y, x*y)` com destino `t4`: `transArgs` dá `t5`, `t6`.
3. `x+y` com destino `t5`: `t7`, `t8`; `[t7 := t0, t8 := t1, t5 := t7 + t8]`.
4. `x*y` com destino `t6`: `t9`, `t10`; `[t9 := t0, t10 := t1, t6 := t9 * t10]`.
5. `[t4 := CALL f(t5, t6)]`; depois `[t2 := t3 + t4]`.

```
t3 := 3
t7 := t0
t8 := t1
t5 := t7 + t8
t9 := t0
t10 := t1
t6 := t9 * t10
t4 := CALL f(t5, t6)
t2 := t3 + t4
```

### Ex. 2 --- Definições de funções (Folha lab. 5)

#### (a) `fact` iterativo

Parâmetro `n ↦ t0`; locais `i ↦ t1`, `r ↦ t2`; intermédios a partir de
`t3`. `int i = 1;` é `i = 1;` (o mesmo para `r`).

1. `i = 1` → `[t1 := 1]`; `r = 1` → `[t2 := 1]`.
2. `while`: `L1`, `L2`, `L3`; `[LABEL L1]`; `transCond(i <= n, L2, L3)`:
   `t3`, `t4`; `[t3 := t1, t4 := t0, COND t3 <= t4 L2 L3]`; `[LABEL L2]`.
3. `r = r*i` → `t5`, `t6`: `[t5 := t2, t6 := t1, t2 := t5 * t6]`.
4. `i = i+1` → `t7`, `t8`: `[t7 := t1, t8 := 1, t1 := t7 + t8]`.
5. `[JUMP L1, LABEL L3]`.
6. `return r` → `t9`: `[t9 := t2, RETURN t9]`.

```
fact(t0) [
  t1 := 1                 t6 := t1
  t2 := 1                 t2 := t5 * t6
  LABEL L1                t7 := t1
  t3 := t1                t8 := 1
  t4 := t0                t1 := t7 + t8
  COND t3 <= t4 L2 L3     JUMP L1
  LABEL L2                LABEL L3
  t5 := t2                t9 := t2
                          RETURN t9
]
```

(Lê-se a coluna da esquerda e depois a da direita.)

#### (b) `fact` recursivo

`n ↦ t0`; intermédios a partir de `t1`.

1. `if/else`: `L1`, `L2`, `L3`; `transCond(n > 1, L1, L2)`: `t1`, `t2`;
   `[t1 := t0, t2 := 1, COND t1 > t2 L1 L2]`.
2. `[LABEL L1]`; `return n * fact(n-1)` → `t3` novo;
   `transExpr(n * fact(n-1), table, t3)`: `t4`, `t5`; `n` → `[t4 := t0]`.
3. `fact(n-1)` com destino `t5`: `transArgs` dá `t6`; `n-1` com destino
   `t6`: `t7`, `t8`; `[t7 := t0, t8 := 1, t6 := t7 - t8]`;
   `[t5 := CALL fact(t6)]`.
4. `[t3 := t4 * t5, RETURN t3]`; depois `[JUMP L3, LABEL L2]`.
5. `return 1` → `t9`: `[t9 := 1, RETURN t9]`; `[LABEL L3]`.

```
fact(t0) [
  t1 := t0                t6 := t7 - t8
  t2 := 1                 t5 := CALL fact(t6)
  COND t1 > t2 L1 L2      t3 := t4 * t5
  LABEL L1                RETURN t3
  t4 := t0                JUMP L3
  t7 := t0                LABEL L2
  t8 := 1                 t9 := 1
                          RETURN t9
                          LABEL L3
]
```

O `JUMP L3` a seguir a `RETURN t3` nunca executa: o esquema gera-o
porque não sabe que o ramo acaba num `return`.

**Escreves no exame:** "`n ↦ t0`" e o bloco de código.

## Aula 10 --- Funções nos exames

### E24.4 --- power para três endereços (Exame 2024, pergunta 4)

#### Resposta

**Tabela:** `x ↦ t0`, `n ↦ t1` (parâmetros, pela ordem), `r ↦ t2`
(local); os intermédios começam em `t3`. Os temporários e etiquetas
seguem a ordem do esquema: num `while`, `newLabel` dá L1, L2, L3 antes de
se traduzir a condição.

```
power(t0, t1):
  t2 := 1                 # r = 1
  LABEL L1                # while: início
  t3 := t1
  t4 := 0
  COND t3 > t4 L2 L3      # n > 0
  LABEL L2                # corpo
  t7 := t1                # if: t5, t6 para a comparação;
  t8 := 2                 #     t7, t8 para n % 2
  t5 := t7 % t8
  t6 := 0
  COND t5 != t6 L4 L5     # n%2 != 0
  LABEL L4
  t9 := t2
  t10 := t0
  t2 := t9 * t10          # r = r*x
  LABEL L5
  t11 := t0
  t12 := t0
  t0 := t11 * t12         # x = x*x
  t13 := t1
  t14 := 2
  t1 := t13 / t14         # n = n/2
  JUMP L1
  LABEL L3
  t15 := t2
  RETURN t15              # return r
```

Sem as cópias de variáveis, como nos slides, ficava por exemplo
`COND t1 > t3 L2 L3` com `t3 := 0`, ou `t2 := t2 * t0`; as duas formas
são corretas. Verificado com um interpretador de código de três
endereços: dá $x^n$ para $x$ de −3 a 4 e $n$ de 0 a 7.

**Escreves no exame:** a tabela e o código. Confirma o `JUMP L1` no fim do corpo e que o `if` sem `else` só tem duas etiquetas.

### E23.4 --- collatz para três endereços (Exame 2023, pergunta 4)

#### Resposta

**Passo 1: tabela.** O parâmetro primeiro, depois as variáveis: `n ↦ t0`;
`collatz ↦ t1`. Em Pascal, atribuir ao nome da função define o valor que ela
devolve, por isso `collatz` é tratada como uma variável local e no fim há
`RETURN t1`.

**Passo 2: esqueleto.** Antes das contas, escreve os esquemas do `while` e do
`if-then-else` com as etiquetas:

```
  LABEL L1                      COND ... L4 L5     # if
  COND ... L2 L3   # while      LABEL L4
  LABEL L2                        ... then ...
    ... corpo ...                 JUMP L6
  JUMP L1                       LABEL L5
  LABEL L3                        ... else ...
                                LABEL L6
```

**Passo 3: preencher**, com um temporário novo para cada operando. O `=` de
Pascal é o `==` do código intermédio e o `<>` é o `!=`.

```
collatz(t0):
  t1 := 0                 # collatz := 0
  LABEL L1
  t2 := t0
  t3 := 1
  COND t2 != t3 L2 L3     # n <> 1
  LABEL L2
  t4 := t1
  t5 := 1
  t1 := t4 + t5           # collatz := collatz+1
  t8 := t0                # if-then-else: L4, L5, L6
  t9 := 2
  t6 := t8 % t9
  t7 := 0
  COND t6 == t7 L4 L5     # n%2 = 0
  LABEL L4
  t10 := t0
  t11 := 2
  t0 := t10 / t11         # n := n/2
  JUMP L6
  LABEL L5
  t14 := 3
  t15 := t0
  t12 := t14 * t15
  t13 := 1
  t0 := t12 + t13         # n := 3*n+1
  LABEL L6
  JUMP L1
  LABEL L3
  RETURN t1               # resultado da função
```

**Passo 4: confirmar o que se costuma esquecer:** o `JUMP L6` no fim do
`then` (sem ele, corria também o `else`), o `JUMP L1` no fim do corpo e o
`RETURN t1`.

**Escreves no exame:** a tabela e o código do passo 3. A numeração dos
temporários pode ser outra, e podes usar as variáveis diretamente
(`COND t0 != t2 L2 L3`, com `t2 := 1`).

Verificado: dá o número de passos de Collatz para $n$ de 1 a 59.

### E23R.4 --- is_prime para três endereços (Exame 2023, recurso, pergunta 4)

#### Resposta

**Tabela:** `n ↦ t0`, `is_prime ↦ t1`, `k ↦ t2`. Os booleanos são
inteiros: `false` = 0, `true` = 1.

```
is_prime(t0):
  t1 := 0                 # is_prime := false
  t2 := 2                 # k := 2
  LABEL L1
  t5 := t2
  t6 := t2
  t3 := t5 * t6           # k*k
  t4 := t0
  COND t3 <= t4 L2 L3     # k*k <= n
  LABEL L2
  t9 := t0
  t10 := t2
  t7 := t9 % t10          # n%k
  t8 := 0
  COND t7 == t8 L4 L5
  LABEL L4
  t1 := 1                 # is_prime := true
  LABEL L5
  t11 := t2
  t12 := 1
  t2 := t11 + t12         # k := k+1
  JUMP L1
  LABEL L3
  RETURN t1
```

Traduz-se o programa como está, embora devolva `true` quando $n$ **tem**
um divisor. Verificado para $n$ de 2 a 79.

### E22.4 --- sumsq para três endereços (Exame 2022, pergunta 4)

#### Resposta

**Tabela:** `n ↦ t0`, `s ↦ t1`, `i ↦ t2`. O valor do `let` é `s`, por
isso termina em `RETURN t1`.

```
sumsq(t0):
  t1 := 0                 # var s := 0
  t2 := 1                 # var i := 1
  LABEL L1
  t3 := t2
  t4 := t0
  COND t3 <= t4 L2 L3     # i <= n
  LABEL L2
  t7 := t2
  t8 := 2
  t5 := t7 % t8
  t6 := 1
  COND t5 == t6 L4 L5     # i%2 == 1
  LABEL L4
  t9 := t1
  t11 := t2
  t12 := t2
  t10 := t11 * t12        # i*i
  t1 := t9 + t10          # s := s + i*i
  LABEL L5
  t13 := t2
  t14 := 1
  t2 := t13 + t14         # i := i+1
  JUMP L1
  LABEL L3
  RETURN t1
```

A condição é `<=`, como no enunciado (não `<`). Verificado: dá a soma dos
quadrados dos ímpares até $n$, para $n$ de 0 a 19.

## Aula 10 --- Operadores lógicos

### Ex. 1 --- Condições e operadores lógicos (Folha lab. 5)

#### (d) `y = (x == 1) || (x == 2);`

A expressão é uma condição usada como valor (caso `cond` de `transExpr`),
com destino `t1`.

1. `L1`, `L2`, `L3` novas; `transCond(c, L1, L2)`.
2. `||`: `L4` nova; `transCond(x == 1, L1, L4)`: `t3`, `t4`;
   `[t3 := t0, t4 := 1, COND t3 == t4 L1 L4]`; `[LABEL L4]`.
3. `transCond(x == 2, L1, L2)`: `t5`, `t6`;
   `[t5 := t0, t6 := 2, COND t5 == t6 L1 L2]`.
4. `[LABEL L1, t1 := 1, JUMP L3, LABEL L2, t1 := 0, LABEL L3]`.

```
t3 := t0                  LABEL L1
t4 := 1                   t1 := 1
COND t3 == t4 L1 L4       JUMP L3
LABEL L4                  LABEL L2
t5 := t0                  t1 := 0
t6 := 2                   LABEL L3
COND t5 == t6 L1 L2
```

Com `x = 1`, o primeiro `COND` salta logo para `L1` (`y = 1`), sem
testar `x == 2`.

**Escreves no exame:** o bloco de código. O essencial é o fim: `t1 := 1`, `JUMP L3`, `LABEL L2`, `t1 := 0`, `LABEL L3`.

#### (e) `if (x<=y && !(x==y || x==1)) x=3; else x=5;`

1. `if/else`: `L1`, `L2`, `L3`; `transCond(c, L1, L2)`.
2. `&&`: `L4` nova; `transCond(x <= y, L4, L2)`: `t3`, `t4`;
   `[t3 := t0, t4 := t1, COND t3 <= t4 L4 L2]`; `[LABEL L4]`.
3. `!(x==y || x==1)` com `L1`, `L2` → `transCond(x==y || x==1, L2, L1)`
   (trocadas).
4. `||`: `L5` nova; `transCond(x == y, L2, L5)`: `t5`, `t6`;
   `[t5 := t0, t6 := t1, COND t5 == t6 L2 L5]`; `[LABEL L5]`.
5. `transCond(x == 1, L2, L1)`: `t7`, `t8`;
   `[t7 := t0, t8 := 1, COND t7 == t8 L2 L1]`.
6. `[LABEL L1, t0 := 3, JUMP L3, LABEL L2, t0 := 5, LABEL L3]`.

```
t3 := t0                  t7 := t0
t4 := t1                  t8 := 1
COND t3 <= t4 L4 L2       COND t7 == t8 L2 L1
LABEL L4                  LABEL L1
t5 := t0                  t0 := 3
t6 := t1                  JUMP L3
COND t5 == t6 L2 L5       LABEL L2
LABEL L5                  t0 := 5
                          LABEL L3
```

Se `x == y` é verdade, a disjunção é verdade e a negação é falsa: salta
para `L2` (o `else`), como deve.

**Escreves no exame:** o bloco de código. Confirma a troca de etiquetas na negação: os dois `COND` de dentro do `!` saltam para `L2` quando são verdade.

### Ex. 3 --- De Morgan com `transCond` (Folha lab. 5)

#### Resposta

Desenrola-se cada uma com etiquetas `lt`, `lf` quaisquer.

**`!(p || q)`**: a negação troca as etiquetas,
`transCond(!(p||q), lt, lf) = transCond(p || q, lf, lt)`. A disjunção
pede `L` nova:

```
transCond(p, lf, L) ++ [LABEL L] ++ transCond(q, lf, lt)
```

**`(!p) && (!q)`**: a conjunção pede `L` nova:

```
transCond(!p, L, lf) ++ [LABEL L] ++ transCond(!q, lt, lf)
```

e cada negação troca as suas etiquetas: `transCond(!p, L, lf) =
transCond(p, lf, L)` e `transCond(!q, lt, lf) = transCond(q, lf, lt)`.
Fica

```
transCond(p, lf, L) ++ [LABEL L] ++ transCond(q, lf, lt)
```

**igual** à primeira. Com `p = x < y`, `q = x == 1` e a tabela de cima,
as duas dão (gerado e comparado):

```
t3 := t0
t4 := t1
COND t3 < t4 Lf L1
LABEL L1
t5 := t0
t6 := 1
COND t5 == t6 Lf Lt
```

## Aula 10 --- Arrays

### Ex. R --- `a[i] = a[i+1] + x;` (inventado)

#### Resposta

Tabela `[a ↦ t0 (base), i ↦ t1, x ↦ t2]`, próximo livre `t3`.

1. `transIndex(a[i])`: `addr = t3`; `[t3 := t1, t3 := t3 * 4,
   t3 := t3 + t0]`.
2. `t = t4` novo; `transExpr(a[i+1] + x, table, t4)`: `t5`, `t6`.
3. `a[i+1]` com destino `t5`: `transIndex` dá `addr = t7`;
   `transExpr(i+1, table, t7)`: `t8`, `t9`; `[t8 := t1, t9 := 1,
   t7 := t8 + t9]`; depois `[t7 := t7 * 4, t7 := t7 + t0]`;
   `[t5 := M[t7]]`.
4. `x` com destino `t6`: `[t6 := t2]`; `[t4 := t5 + t6]`.
5. `[M[t3] := t4]`.

```
t3 := t1                  t7 := t7 * 4
t3 := t3 * 4              t7 := t7 + t0
t3 := t3 + t0             t5 := M[t7]
t8 := t1                  t6 := t2
t9 := 1                   t4 := t5 + t6
t7 := t8 + t9             M[t3] := t4
```

**Escreves no exame:** o bloco de código. Confirma os dois `* 4` (4 bytes por inteiro) e que a leitura é `t5 := M[t7]` e a escrita `M[t3] := t4`.

## Aula 11 --- Gerador de código intermédio

Feito em Haskell, com a mónada `State` da Aula 11 (a versão em C é
igual, com `emit` e contadores globais). O ficheiro foi compilado com o
GHC 9.4 e corrido; abaixo está só o que cada alínea acrescenta.

### Ficha 5, Ex. 2 --- Tipo das instruções e impressão

#### Resposta

```haskell
data BinOp = Plus | Minus | Mult | Div deriving (Eq, Show)
type Temp  = String
data Atom  = AVar String | ANum Int deriving Show
data Instr = Move Temp Atom                  -- VAR := atom
           | Bin Temp Atom BinOp Atom        -- VAR := atom binop atom
           deriving Show

showAtom (AVar v) = v
showAtom (ANum n) = show n
showOp o = case o of Plus -> "+"; Minus -> "-"; Mult -> "*"; Div -> "/"

printInstr :: Instr -> String
printInstr (Move t a)    = t ++ " := " ++ showAtom a
printInstr (Bin t a o b) = t ++ " := " ++ showAtom a ++ " " ++ showOp o
                           ++ " " ++ showAtom b
printListInstrs :: [Instr] -> String
printListInstrs = unlines . map printInstr
```

### Ficha 5, Ex. 3 --- compileExpr

#### Resposta

Aqui o temporário do resultado é **sintetizado** (devolvido), como a
ficha sugere, em vez de herdado: cada folha ganha o seu temporário e cada
operação um novo, **depois** dos filhos (é isso que dá a numeração da
ficha).

```haskell
import Control.Monad.State
data Expr = Num Int | Var String | Op BinOp Expr Expr

type Count = (Int, Int)                        -- temporários, etiquetas
newTemp :: State Count Temp
newTemp = do (t, l) <- get; put (t+1, l); return ("t" ++ show t)

compileExpr :: Expr -> State Count ([Instr], Temp)
compileExpr (Num n) = do t <- newTemp; return ([Move t (ANum n)], t)
compileExpr (Var x) = do t <- newTemp; return ([Move t (AVar x)], t)
compileExpr (Op o e1 e2) = do
  (c1, r1) <- compileExpr e1
  (c2, r2) <- compileExpr e2
  t <- newTemp
  return (c1 ++ c2 ++ [Bin t (AVar r1) o (AVar r2)], t)
```

`evalState (compileExpr (Op Minus (Var "x") (Op Mult (Num 2) (Num 5)))) (1,1)`:

```
t1 := x
t2 := 2
t3 := 5
t4 := t2 * t3
t5 := t1 - t4
resultado em t5
```

(A ficha escreve `t4 := t1*t2`, mas o produto é `2*5`, ou seja `t2 * t3`.)

### Ficha 5, Ex. 5 --- Condições e comandos

#### Resposta

Instruções novas e impressão:

```haskell
type Label = String
data RelOp = Equal | Dif | Less | Gt | Le | Ge deriving (Eq, Show)
data Instr = ...
           | Goto Label                          -- GOTO label
           | IfI Temp RelOp Atom Label Label     -- IF VAR relop atom THEN l1 ELSE l2
           | Lab Label                           -- LAB label
printInstr (Goto l)          = "GOTO " ++ l
printInstr (IfI t r a l1 l2) = "IF " ++ t ++ " " ++ showRel r ++ " " ++ showAtom a
                               ++ " THEN " ++ l1 ++ " ELSE " ++ l2
printInstr (Lab l)           = "LAB " ++ l

newLabel :: State Count Label
newLabel = do (t, l) <- get; put (t, l+1); return ("L" ++ show l)
```

`compileBool` recebe as duas etiquetas (herdadas), como o `transCond` das
aulas; o enunciado em Haskell sugere devolvê-las, mas quem chama
(`if`, `while`) é que sabe para onde se salta:

```haskell
data ExprBool = Rel RelOp Expr Expr | And ExprBool ExprBool
              | Or ExprBool ExprBool | Not ExprBool | BTrue | BFalse

compileBool :: ExprBool -> Label -> Label -> State Count [Instr]
compileBool (Rel r e1 e2) lt lf = do
  (c1, r1) <- compileExpr e1
  (c2, r2) <- compileExpr e2
  return (c1 ++ c2 ++ [IfI r1 r (AVar r2) lt lf])
compileBool BTrue  lt _   = return [Goto lt]
compileBool BFalse _  lf  = return [Goto lf]
compileBool (Not b) lt lf = compileBool b lf lt
compileBool (And b1 b2) lt lf = do
  l <- newLabel
  c1 <- compileBool b1 l lf
  c2 <- compileBool b2 lt lf
  return (c1 ++ [Lab l] ++ c2)
compileBool (Or b1 b2) lt lf = do
  l <- newLabel
  c1 <- compileBool b1 lt l
  c2 <- compileBool b2 lt lf
  return (c1 ++ [Lab l] ++ c2)
```

```haskell
data Cmd = Assign String Expr | If ExprBool Cmd | IfElse ExprBool Cmd Cmd
         | While ExprBool Cmd | Seq [Cmd]

compileCmd :: Cmd -> State Count [Instr]
compileCmd (Assign x e) = do (c, r) <- compileExpr e
                             return (c ++ [Move x (AVar r)])
compileCmd (Seq cs) = fmap concat (mapM compileCmd cs)
compileCmd (If b c) = do
  l1 <- newLabel; l2 <- newLabel
  cb <- compileBool b l1 l2
  cc <- compileCmd c
  return (cb ++ [Lab l1] ++ cc ++ [Lab l2])
compileCmd (IfElse b c1 c2) = do
  l1 <- newLabel; l2 <- newLabel; l3 <- newLabel
  cb <- compileBool b l1 l2
  cc1 <- compileCmd c1
  cc2 <- compileCmd c2
  return (cb ++ [Lab l1] ++ cc1 ++ [Goto l3, Lab l2] ++ cc2 ++ [Lab l3])
compileCmd (While b c) = do
  l1 <- newLabel; l2 <- newLabel; l3 <- newLabel
  cb <- compileBool b l2 l3
  cc <- compileCmd c
  return ([Lab l1] ++ cb ++ [Lab l2] ++ cc ++ [Goto l1, Lab l3])
```

Saída para `n = 5; r = 1; while (n > 0 && !(n == 2)) { r = r*n; n = n-1; }`:

```
t1 := 5                              LAB L2
n := t1                              t7 := r
t2 := 1                              t8 := n
r := t2                              t9 := t7 * t8
LAB L1                               r := t9
t3 := n                              t10 := n
t4 := 0                              t11 := 1
IF t3 > t4 THEN L4 ELSE L3           t12 := t10 - t11
LAB L4                               n := t12
t5 := n                              GOTO L1
t6 := 2                              LAB L3
IF t5 == t6 THEN L3 ELSE L2
```

## Aula 12 --- Código MIPS

### Ex. S --- `fact` iterativo em MIPS (inventado)

#### Resposta

Padrão a padrão (o maior que encaixa), com `tN ↦ $tN`:

| Código intermédio | Padrão | MIPS |
|:--|:--|:--|
| `t1 := 1`, `t2 := 1` | `rd := k` | `li $t1, 1`, `li $t2, 1` |
| `LABEL L1` | `LABEL l` | `L1:` |
| `t3 := t1`, `t4 := t0` | `rd := rt` | `move $t3, $t1`, `move $t4, $t0` |
| `COND t3 <= t4 L2 L3` + `LABEL L2` | `≤` seguido de `LABEL lt` | `bgt $t3, $t4, L3` + `L2:` |
| `t5 := t2`, `t6 := t1` | `rd := rt` | `move $t5, $t2`, `move $t6, $t1` |
| `t2 := t5 * t6` | `rd := rs * rt` | `mul $t2, $t5, $t6` |
| `t7 := t1`, `t8 := 1` | `rd := rt`, `rd := k` | `move $t7, $t1`, `li $t8, 1` |
| `t1 := t7 + t8` | `rd := rs + rt` | `add $t1, $t7, $t8` |
| `JUMP L1` / `LABEL L3` | | `j L1` / `L3:` |
| `t9 := t2` | `rd := rt` | `move $t9, $t2` |
| `RETURN t9` | (dado) | `move $v0, $t9`, `jr $ra` |

O `COND` com `<=` seguido do ramo verdadeiro salta com a condição
**negada** (`>`) para o falso: `bgt`. Corrido num simulador de um
subconjunto do MIPS (o MARS não está instalado aqui) com `$t0` = 0, 1 e
5: `$v0` = 1, 1 e 120.

### Ficha 5, Ex. 4 --- printMIPS

#### Resposta

A forma mais simples (a do documento do Debray que a ficha indica): cada
variável e cada temporário é uma palavra no segmento `.data`; cada
instrução lê os operandos para `$t0`/`$t1`, calcula em `$t2` e guarda.
No fim imprime uma variável (*syscall* 1) e termina (*syscall* 10).

```haskell
loadAtom r (ANum n) = ["li " ++ r ++ ", " ++ show n]
loadAtom r (AVar v) = ["lw " ++ r ++ ", " ++ v]
mipsOp o  = case o of Plus -> "add"; Minus -> "sub"; Mult -> "mul"; Div -> "div"
mipsRel r = case r of Equal -> "beq"; Dif -> "bne"; Less -> "blt"
                      Gt -> "bgt"; Le -> "ble"; Ge -> "bge"

mipsInstr :: Instr -> [String]
mipsInstr (Move t a)    = loadAtom "$t0" a ++ ["sw $t0, " ++ t]
mipsInstr (Bin t a o b) = loadAtom "$t0" a ++ loadAtom "$t1" b
                          ++ [mipsOp o ++ " $t2, $t0, $t1", "sw $t2, " ++ t]
mipsInstr (Goto l)      = ["j " ++ l]
mipsInstr (IfI t r a l1 l2) = ["lw $t0, " ++ t] ++ loadAtom "$t1" a
                              ++ [mipsRel r ++ " $t0, $t1, " ++ l1, "j " ++ l2]
mipsInstr (Lab l)       = [l ++ ":"]
```

```haskell
names (Move t a)      = t : atomV a           -- variáveis de cada instrução
names (Bin t a _ b)   = t : atomV a ++ atomV b
names (IfI t _ a _ _) = t : atomV a
names _               = []
atomV (AVar v) = [v]
atomV _        = []

printMIPS :: FilePath -> String -> [Instr] -> IO ()
printMIPS file out code = writeFile file (unlines (dataSeg ++ textSeg))
  where vars    = nub (concatMap names code)                -- Data.List
        dataSeg = ".data" : [v ++ ": .word 0" | v <- vars]
        textSeg = [".text", "main:"] ++ map ("  " ++) (concatMap mipsInstr code
                  ++ ["lw $a0, " ++ out, "li $v0, 1", "syscall", "li $v0, 10", "syscall"])
```

Saída para `x = 20; y = x - 2*5` (impressão de `y`; o `.data` tem
`t1`, `x`, `t2`, ..., `t6`, `y`, todos `.word 0`):

```
main:                     lw $t0, t3
  li $t0, 20              lw $t1, t4
  sw $t0, t1              mul $t2, $t0, $t1
  lw $t0, t1              sw $t2, t5
  sw $t0, x               lw $t0, t2
  lw $t0, x               lw $t1, t5
  sw $t0, t2              sub $t2, $t0, $t1
  li $t0, 2               sw $t2, t6
  sw $t0, t3              lw $t0, t6
  li $t0, 5               sw $t0, y
  sw $t0, t4              (imprimir y e terminar)
```

No simulador imprime `10`; o `while` do Ex. 5 imprime `r = 60`
(5·4·3, porque para quando `n == 2`).

## Aula 13 --- Chamadas em MIPS

### Ex. T --- `max3` com duas chamadas a `max` (inventado)

#### Resposta

Argumentos de `max3` em `0($fp)`, `4($fp)`, `8($fp)` (`x`, `y`, `z`, que
ficam em `$t0`, `$t1`, `$t2`). O `max` (Aula 10) traduzido com a mesma
convenção usa `$t0` e `$t1` (*caller-saved*), por isso **estraga** o
`$t0` de `max3`. Depois da primeira chamada, `t0` (`x`) ainda faz falta
(é argumento da segunda): `max3` tem de o guardar antes e repor depois.
`t1`, `t2` já não fazem falta. O prelúdio reserva 12 bytes: `$fp`, `$ra`
(o `max3` chama outra função) e o lugar para `$t0`, em `-12($fp)`.

```
max3: sw    $fp, -4($sp)       # prelúdio
      sw    $ra, -8($sp)
      move  $fp, $sp
      addiu $sp, $sp, -12
      lw    $t0, 0($fp)        # x
      lw    $t1, 4($fp)        # y
      lw    $t2, 8($fp)        # z
      sw    $t0, -12($fp)      # guardar t0 (vivo depois da chamada)
      sw    $t2, -4($sp)       # arg 2
      sw    $t1, -8($sp)       # arg 1
      addiu $sp, $sp, -8
      jal   max                # t3 := CALL max(t1, t2)
      addiu $sp, $sp, 8
      lw    $t0, -12($fp)      # repor t0
      move  $t3, $v0
```

```
      sw    $t3, -4($sp)       # arg 2
      sw    $t0, -8($sp)       # arg 1
      addiu $sp, $sp, -8
      jal   max                # t4 := CALL max(t0, t3)
      addiu $sp, $sp, 8
      move  $t4, $v0           # (nada vivo a guardar)
      move  $v0, $t4           # RETURN t4
      move  $sp, $fp           # epílogo
      lw    $ra, -8($sp)
      lw    $fp, -4($sp)
      jr    $ra
```

```
max:  sw    $fp, -4($sp)       # prelúdio
      sw    $ra, -8($sp)
      move  $fp, $sp
      addiu $sp, $sp, -8
      lw    $t0, 0($fp)        # x
      lw    $t1, 4($fp)        # y
      bge   $t0, $t1, lfalse   # COND t0 < t1 ltrue lfalse; LABEL ltrue
ltrue:  move $v0, $t1          # RETURN t1
      j     return_max
lfalse: move $v0, $t0          # RETURN t0
return_max:
      move  $sp, $fp
      lw    $ra, -8($sp)
      lw    $fp, -4($sp)
      jr    $ra
```

Corrido num simulador (com um `main` que empilha os 3 argumentos):
`max3(3,9,4)`, `(9,3,4)`, `(3,4,9)` dão 9 e `(7,7,1)` dá 7; o `$sp`
volta ao valor inicial. **Sem** guardar `$t0`, `max3(9,3,4)` dá **4**: o
primeiro `max(3,4)` deixa `$t0 = 3` e a segunda chamada compara 3 com 4.

**Escreves no exame:** o código e "guarda-se `$t0` (`x`), porque é *caller-saved*, o `max` escreve nele, e ainda faz falta na segunda chamada".

## Aula 14 --- Liveness

### Ex. U --- Liveness do `fact` iterativo (inventado)

#### (a) $succ$, $gen$ e $kill$

| $i$ | Instrução | $succ$ | $gen$ | $kill$ |
|:-:|:--|:-:|:-:|:-:|
| 1 | `i := 1` | 2 | | i |
| 2 | `r := 1` | 3 | | r |
| 3 | `LABEL L1` | 4 | | |
| 4 | `COND i <= n L2 L3` | 5, 9 | i, n | |
| 5 | `LABEL L2` | 6 | | |
| 6 | `r := r * i` | 7 | r, i | r |
| 7 | `i := i + 1` | 8 | i | i |
| 8 | `JUMP L1` | 3 | | |
| 9 | `LABEL L3` | 10 | | |
| 10 | `RETURN r` | | r | |

#### (b) Iterações

**Iteração 1** (de 10 para 1, tudo começa em $\emptyset$):

- $out[10] = \emptyset$, $in[10] = \{r\}$; $out[9] = in[9] = \{r\}$.
- $out[8] = in[3] = \emptyset$ (ainda não calculado), $in[8] = \emptyset$.
- $out[7] = \emptyset$, $in[7] = \{i\}$.
- $out[6] = \{i\}$, $in[6] = \{r, i\} \cup (\{i\} \setminus \{r\}) = \{i, r\}$.
- $out[5] = in[5] = \{i, r\}$.
- $out[4] = in[5] \cup in[9] = \{i, r\} \cup \{r\} = \{i, r\}$;
  $in[4] = \{i, n\} \cup \{i, r\} = \{i, n, r\}$.
- $out[3] = in[3] = \{i, n, r\}$; $out[2] = \{i, n, r\}$,
  $in[2] = \{i, n\}$; $out[1] = \{i, n\}$, $in[1] = \{n\}$.

**Iteração 2**: $out[8] = in[3] = \{i, n, r\}$, $in[8] = \{i, n, r\}$;
$out[7] = \{i,n,r\}$, $in[7] = \{i\} \cup (\{i,n,r\} \setminus \{i\}) =
\{i, n, r\}$; $out[6] = \{i,n,r\}$, $in[6] = \{i, r\} \cup (\{i,n,r\}
\setminus \{r\}) = \{i, n, r\}$; $in[5] = out[5] = \{i, n, r\}$;
$out[4] = \{i,n,r\} \cup \{r\} = \{i, n, r\}$; de 3 a 1 nada muda.
**Iteração 3**: nada muda; parou. São precisas **3** iterações (a última
só confirma).

| $i$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $in$ | n | i,n | i,n,r | i,n,r | i,n,r | i,n,r | i,n,r | i,n,r | r | r |
| $out$ | i,n | i,n,r | i,n,r | i,n,r | i,n,r | i,n,r | i,n,r | i,n,r | r | |

(Verificado com um programa que itera as equações.)

## Aula 14 --- Interferência

### Ex. V --- Interferência do `fact` iterativo (inventado)

#### Resposta

| $i$ | Escreve | $out[i]$ | Interfere com |
|:-:|:-:|:-:|:--|
| 1 | i | i, n | n |
| 2 | r | i, n, r | i, n |
| 6 | r | i, n, r | i, n |
| 7 | i | i, n, r | n, r |

(Os $out$ são os finais do Ex. U.) O grafo é
um **triângulo** `i`–`n`–`r`. Com 3 cores, todos têm 2 vizinhos (< 3):
empilha-se `i` (vizinhos n, r), `n` (r), `r` (nenhum); a seleção dá
`r` = 1, `n` = 2, `i` = 3.

Não há interferências "extra": cada aresta liga duas variáveis vivas ao
mesmo tempo (por exemplo, à saída de 4 estão as três), e não há
nenhuma instrução `x := y`.

## Aula 14 --- Liveness, interferência e MIPS nos exames

### E24.5 --- Liveness, interferência e MIPS (Exame 2024, pergunta 5)

Instruções numeradas de 1 a 10 pela ordem do código.

#### (a) gen, kill e succ

| | Instrução | *gen* | *kill* | *succ* |
|--:|:--|:--|:--|:--|
| 1 | `i := 0` | ∅ | {i} | {2} |
| 2 | `j := k` | {k} | {j} | {3} |
| 3 | `JUMP cond` | ∅ | ∅ | {6} |
| 4 | `LABEL loop` | ∅ | ∅ | {5} |
| 5 | `i := i+j` | {i, j} | {i} | {6} |
| 6 | `LABEL cond` | ∅ | ∅ | {7} |
| 7 | `t := i*i` | {i} | {t} | {8} |
| 8 | `COND t < n loop end` | {t, n} | ∅ | {4, 9} |
| 9 | `LABEL end` | ∅ | ∅ | {10} |
| 10 | `RETURN i` | {i} | ∅ | ∅ |

**Escreves no exame:** a tabela.

#### (b) Grafo de fluxo com liveness

$in[k] = gen[k]\cup(out[k]\setminus kill[k])$ e $out[k]$ = união dos $in$
dos sucessores, de trás para a frente até nada mudar (3 passagens). No
grafo omitem-se os `LABEL` e o `JUMP`, que não mudam nada; cada arco leva
as variáveis vivas nesse ponto.

![Grafo de fluxo do E24.5 com as variáveis vivas em cada arco](figuras/sol_cfg_exame2024.svg){width=40%}

Ideias-chave: `n` está viva em todo o ciclo (o `COND` lê-a sempre); `j`
também, porque o arco de volta leva a `i := i+j`; `k` só está viva até
`j := k`.

**Escreves no exame:** só o grafo com os conjuntos nos arcos.

#### (c) j e k podem partilhar um registo?

**Sim.** $x$ interfere com $y$ se alguma instrução define $x$ ($x\in
kill$) com $y$ viva à saída ($y\in out$), exceto numa cópia `x := y`.

- `j` só é definida em 2: $out[2]$ = {i, j, n} não tem `k` (e a
  instrução é a cópia `j := k`, que nunca conta).
- `k` não é definida no corpo (é argumento): à entrada estão vivas {k, n}
  e `j` não.

Logo `j` e `k` não interferem e podem ficar no mesmo registo (a cópia
`j := k` até desaparece).

**Escreves no exame:** "Sim. Duas variáveis interferem se uma é escrita com a outra viva à saída. `j` só é escrita em `j := k`, com {i, j, n} vivas à saída, sem `k`; `k` nunca é escrita. Não interferem."

#### (d) MIPS

Argumentos na pilha: `n` em `0($sp)` e `k` em `4($sp)`. Registos: `n ↦
$t0`, `k ↦ $t1`, `i ↦ $t2`, `j ↦ $t3`, `t ↦ $t4`.

```
fun:  lw   $t0, 0($sp)      # n
      lw   $t1, 4($sp)      # k
      li   $t2, 0           # i := 0
      move $t3, $t1         # j := k
      j    cond             # JUMP cond
loop: add  $t2, $t2, $t3    # i := i+j
cond: mul  $t4, $t2, $t2    # t := i*i
      blt  $t4, $t0, loop   # COND t < n loop end (a seguir vem end)
end:  move $v0, $t2         # RETURN i
      jr   $ra
```

O `COND` é seguido de `LABEL end`, por isso basta o salto para `loop`. O
MARS não está instalado; corrido num simulador próprio, coincide com o
código intermédio para $n$ de 0 a 39 e $k$ de 1 a 4 (`fun(10, 2)` = 4).

**Escreves no exame:** a linha com os registos e o código.

### E23.5 --- Liveness, interferência e MIPS do mdc (Exame 2023, pergunta 5)

Instruções numeradas de 1 (`LABEL loop`) a 12 (`RETURN a`).

#### (a) Grafo de fluxo com liveness

**Passo 1: os nós e os arcos.** Os `LABEL` omitem-se. Há dois `COND`: o
primeiro (2) vai para `next` (8) ou `swap` (4); o segundo (10) volta a `loop`
(2) ou vai para `end` (12).

**Passo 2: *gen* e *kill***, só para rascunho (este exame não os pede), e
depois, de trás para a frente, vivas antes = *gen* ∪ (vivas depois −
*kill*), até nada mudar.

| | Instrução | *gen* | *kill* | *out* |
|--:|:--|:--|:--|:--|
| 2 | `COND a<b next swap` | {a, b} | ∅ | {a, b} |
| 4 | `t := a` | {a} | {t} | {b, t} |
| 5 | `a := b` | {b} | {a} | {a, t} |
| 6 | `b := t` | {t} | {b} | {a, b} |
| 8 | `z := 0` | ∅ | {z} | {a, b, z} |
| 9 | `b := b-a` | {a, b} | {b} | {a, b, z} |
| 10 | `COND b!=z loop end` | {b, z} | ∅ | {a, b} |
| 12 | `RETURN a` | {a} | ∅ | ∅ |

**Passo 3: escrever nos arcos.** O arco da 10 para `loop` leva {a, b} (a volta
seguinte compara-as); o da 10 para `end` leva só {a}.

![Grafo de fluxo do E23.5 com as variáveis vivas em cada arco](figuras/sol_cfg_exame2023.svg){width=45%}

**Escreves no exame:** só o grafo com os conjuntos nos arcos.

#### (b) t e z podem partilhar um registo?

**Passo 1: a definição.** $x$ interfere com $y$ se alguma instrução escreve
$x$ e $y$ está viva à saída dela (exceto na cópia `x := y`). Só podem
partilhar um registo se não interferirem.

**Passo 2: ver as escritas de cada uma.**

- `t` só é escrita em 4, e $out[4]$ = {b, t} não tem `z`.
- `z` só é escrita em 8, e $out[8]$ = {a, b, z} não tem `t`.

**Escreves no exame:** "Sim. Duas variáveis interferem se uma é escrita com a
outra viva à saída. `t` é escrita com {b, t} vivas à saída e `z` com {a, b, z}:
nenhuma tem a outra, por isso não interferem." Faz sentido: `t` morre em
`b := t`, antes de `z` nascer.

#### (c) MIPS

**Passo 1: registos.** `a ↦ $t0`, `b ↦ $t1`, e `t` e `z` partilham `$t2`
(alínea b).

**Passo 2: cada `COND`.** Se a seguir vem a etiqueta do caso falso, salta-se
só no caso verdadeiro. Em `COND a<b next swap` vem `swap`: `blt` para `next`.
Em `COND b!=z loop end` vem `end`: `bne` para `loop`.

```
mdc:  move $t0, $a0         # a
      move $t1, $a1         # b
loop: blt  $t0, $t1, next   # COND a<b next swap (a seguir vem swap)
swap: move $t2, $t0         # t := a
      move $t0, $t1         # a := b
      move $t1, $t2         # b := t
next: li   $t2, 0           # z := 0
      sub  $t1, $t1, $t0    # b := b-a
      bne  $t1, $t2, loop   # COND b!=z loop end (a seguir vem end)
end:  move $v0, $t0         # RETURN a
      jr   $ra
```

**Escreves no exame:** a linha com os registos e o código. Não te esqueças de
copiar os argumentos de `$a0` e `$a1` no início e de pôr o resultado em `$v0`.

Corrido no simulador: dá o máximo divisor comum para $a, b$ de 1 a 24
(`mdc(12, 18)` = 6).

### E23R.5 --- Liveness, interferência e MIPS (Exame 2023, recurso, pergunta 5)

O código do E24.5 com `j := 1` e só o argumento `n`.

#### (a) gen, kill e succ

Igual à tabela do E24.5, exceto a instrução 2, `j := 1`: *gen* = ∅,
*kill* = {j}, *succ* = {3}.

#### (b) Grafo de fluxo com liveness

![Grafo de fluxo do E23R.5](figuras/sol_cfg_exame2023r.svg){width=40%}

À entrada só `n` está viva (já não há `k`).

#### (c) t e j podem partilhar um registo?

**Não.** A instrução 7, `t := i*i`, define `t`, e $out[7]$ = {i, j, n, t}
contém `j`: `j` continua viva porque o ciclo pode voltar a `i := i+j`.
Logo `t` e `j` interferem e precisam de registos diferentes.

#### (d) MIPS

`n` fica em `$a0`; `i ↦ $t0`, `j ↦ $t1`, `t ↦ $t2`.

```
fun:  li   $t0, 0           # i := 0
      li   $t1, 1           # j := 1
      j    cond
loop: add  $t0, $t0, $t1    # i := i+j
cond: mul  $t2, $t0, $t0    # t := i*i
      blt  $t2, $a0, loop   # COND t<n loop end
end:  move $v0, $t0         # RETURN i
      jr   $ra
```

Corrido no simulador: devolve o menor $i$ com $i^2\ge n$ ($n$ de 0 a 49;
`fun(10)` = 4).

### E22.5 --- Liveness, interferência e MIPS (Exame 2022, pergunta 5)

Instruções numeradas de 1 (`i := n`) a 12 (`RETURN r`).

#### (a) Grafo de fluxo com liveness

**Passo 1: os nós e os arcos.** Um nó por instrução; os `LABEL` e o `JUMP`
podem omitir-se, porque não leem nem escrevem nada. O `COND` tem dois arcos:
para `loop` (instrução 7) e para `end` (12). O `JUMP cond` leva da 4 à 10.

**Passo 2: *gen* e *kill***, só para rascunho (este exame não os pede):
*gen* são as variáveis lidas, *kill* a que é escrita.

**Passo 3: de trás para a frente.** Vivas antes = *gen* ∪ (vivas depois −
*kill*). No `COND`, vivas depois é a união dos dois arcos. Começa em
`RETURN r`, com {r} antes dele, e dá a volta ao ciclo até nada mudar.

| | Instrução | *gen* | *kill* | *out* |
|--:|:--|:--|:--|:--|
| 1 | `i := n` | {n} | {i} | {i} |
| 2 | `r := 1` | ∅ | {r} | {i, r} |
| 3 | `j := 1` | ∅ | {j} | {i, j, r} |
| 4 | `z := 0` | ∅ | {z} | {i, j, r, z} |
| 7 | `r := r * i` | {i, r} | {r} | {i, j, r, z} |
| 8 | `i := i - j` | {i, j} | {i} | {i, j, r, z} |
| 10 | `COND i > z loop end` | {i, z} | ∅ | {i, j, r, z} |
| 12 | `RETURN r` | {r} | ∅ | ∅ |

**Passo 4: escrever nos arcos.** O arco que entra na 1 leva {n}; o do `COND`
para `loop` leva {i, j, r, z} e o do `COND` para `end` só {r}.

![Grafo de fluxo do E22.5](figuras/sol_cfg_exame2022.svg){width=40%}

**Escreves no exame:** só o grafo com os conjuntos nos arcos. O que mais
falha: `j` e `z` estão vivas em todo o ciclo, porque a volta seguinte ainda
as lê.

#### (b) i e n podem partilhar um registo?

**Passo 1: onde está `n` viva?** Só à entrada, até à instrução 1, que é a
última (e única) que a lê.

**Passo 2: onde é escrita `i`?** Em 1 e em 8. Em 1, $out[1]$ = {i} não tem
`n`; em 8, $out[8]$ = {i, j, r, z} também não. E `n` nunca é escrita no corpo.

**Escreves no exame:** "Sim. `n` só está viva até `i := n`, e `i` só fica viva
a partir daí. Nunca há uma escrita de uma com a outra viva à saída, por isso
não interferem."

#### (c) MIPS

`n` em `$a0`; `i ↦ $t0`, `r ↦ $t1`, `j ↦ $t2`, `z ↦ $t3`.

```
fun:  move $t0, $a0         # i := n
      li   $t1, 1           # r := 1
      li   $t2, 1           # j := 1
      li   $t3, 0           # z := 0
      j    cond
loop: mul  $t1, $t1, $t0    # r := r*i
      sub  $t0, $t0, $t2    # i := i-j
cond: bgt  $t0, $t3, loop   # COND i > z loop end
end:  move $v0, $t1         # RETURN r
      jr   $ra
```

O `COND` é seguido de `LABEL end`, por isso basta o salto para `loop`. Pela
alínea (b), `i` podia usar o próprio `$a0` e o `move` desaparecia.
Corrido no simulador: é o fatorial ($n$ de 0 a 9; `fun(5)` = 120).

**Escreves no exame:** a linha com os registos e o código.

## Aula 14 --- Coloração e spilling

### Ex. W --- Coloração e spill num programa sem saltos (inventado)

#### (a) Liveness e grafo de interferência

Sem saltos, uma passagem de trás para a frente já dá o resultado (cada
$out[i]$ só depende de $in[i+1]$, que já foi calculado); a 2.ª só
confirma.

| $i$ | Instrução | $in$ | $out$ | Interfere |
|:-:|:--|:-:|:-:|:--|
| 1 | `a := 1` | | a | --- |
| 2 | `b := a + 2` | a | a, b | b–a |
| 3 | `c := b * 3` | a, b | a, b, c | c–a, c–b |
| 4 | `d := c + b` | a, b, c | a, d | d–a |
| 5 | `e := d + a` | a, d | e | --- |
| 6 | `RETURN e` | e | | |

Arestas: `a`–`b`, `a`–`c`, `b`–`c`, `a`–`d`; `e` fica sozinho.

**Escreves no exame:** a tabela e as arestas. Numa só iteração, porque não há saltos.

#### (b) K = 3

Têm < 3 vizinhos `b` (2), `c` (2), `d` (1), `e` (0). Empilha `e`, `d`
(vizinho a), `b` (a, c), `c` (a), `a` (nenhum). Seleção: `a` = 1;
`c` = 2 (a = 1); `b` = 3 (a = 1, c = 2); `d` = 2 (a = 1); `e` = 1.
Três cores chegam.

#### (c) K = 2

1. `e` (0 vizinhos) e `d` (1: a) saem.
2. Sobram `a`, `b`, `c`, cada um com 2 vizinhos: nenhum tem < 2. Escolhe
   `a` (tinha 3 no grafo inicial) e empilha-o com `b`, `c`.
3. `b` (vizinho c) e `c` (nenhum) saem.

Seleção: `c` = 1; `b` = 2 (c = 1); `a`: vizinhos `b` = 2, `c` = 1, sem
cor livre ⇒ **spill**; `d` = 1 (o vizinho `a` não tem cor); `e` = 1.

**Escreves no exame:** "Saem `e` e `d`; `a`, `b` e `c` têm 2 vizinhos cada; sai `a`, candidato a *spill*; saem `b` e `c`. Cores: `c` = 1, `b` = 2, `a` sem cor (*spill*), `d` = 1, `e` = 1."

#### (d) Spill de `a` e nova coloração

`a` é escrita em 1 e lida em 2 e 5 (regras 2--4; `a` não está viva no
início nem no fim):

```
1 a1 := 1
  M[addr_a] := a1          -- depois de escrever
  a2 := M[addr_a]          -- antes de ler
2 b := a2 + 2
3 c := b * 3
4 d := c + b
  a5 := M[addr_a]          -- antes de ler
5 e := d + a5
6 RETURN e
```

Nova liveness: `a1` só vive até ao `M[...] :=`, `a2` até 2, `a5` até 5.
Interferências: `c`–`b` (em 3) e `a5`–`d` (no `a5 := M[...]`, com `d`
viva). Com 2 cores: `b` = 1, `c` = 2, `d` = 1, `a5` = 2, e `a1`, `a2`,
`e` (sem vizinhos) = 1. **Duas cores chegam.** (Verificado por programa.)

**Escreves no exame:** o programa novo e as cores.

## Aula 15 --- Reaching definitions

### Ex. X --- Propagação de constantes (inventado)

#### Resposta

| $i$ | Instrução | $pred$ | $gen$ | $kill$ |
|:-:|:--|:-:|:-:|:-:|
| 1 | `x := 2` | | 1 | |
| 2 | `y := 3` | 1 | 2 | 7 |
| 3 | `LABEL L1` | 2, 8 | | |
| 4 | `COND y > 10 L2 L3` | 3 | | |
| 5 | `LABEL L3` | 4 | | |
| 6 | `z := x * y` | 5 | 6 | |
| 7 | `y := y + z` | 6 | 7 | 2 |
| 8 | `JUMP L1` | 7 | | |
| 9 | `LABEL L2` | 4 | | |
| 10 | `RETURN y` | 9 | | |

(`x` e `z` só têm uma definição, por isso $kill[1] = kill[6] = \emptyset$.)

**Iteração 1** (de 1 a 10): $out[1] = \{1\}$; $out[2] = \{1, 2\}$;
$in[3] = out[2] \cup out[8] = \{1,2\} \cup \emptyset = \{1, 2\}$, igual
em 4, 5, 9, 10; $out[6] = \{1, 2, 6\}$; $out[7] = \{7\} \cup (\{1,2,6\}
\setminus \{2\}) = \{1, 6, 7\}$; $out[8] = \{1, 6, 7\}$.

**Iteração 2**: $in[3] = \{1,2\} \cup \{1,6,7\} = \{1, 2, 6, 7\}$, que
passa a 4, 5, 9, 10; $out[6] = \{1, 2, 6, 7\}$; $out[7] = \{7\} \cup
(\{1,2,6,7\} \setminus \{2\}) = \{1, 6, 7\}$ (igual). **Iteração 3**
igual: parou.

| $i$ | 1 | 2 | 3--5 | 6 | 7 | 8 | 9--10 |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $in$ | | 1 | 1,2,6,7 | 1,2,6,7 | 1,2,6,7 | 1,6,7 | 1,2,6,7 |
| $out$ | 1 | 1,2 | 1,2,6,7 | 1,2,6,7 | 1,6,7 | 1,6,7 | 1,2,6,7 |

**Simplificações**: em 6, das definições de `x` só chega a 1 (`x := 2`):
`z := x * y` passa a **`z := 2 * y`**. De `y` chegam a 2 e a 7 em 4, 6,
7 e 10, por isso `y` nunca se troca, e `z` (em 7) vem de uma conta. Não
há *folding*: `2 * y` ainda tem uma variável. (Verificado por programa.)

**Escreves no exame:** as duas tabelas e "`z := x * y` passa a `z := 2 * y`, porque só chega a definição `x := 2`; `y` não se troca, porque chegam duas definições (2 e 7)".

## Aula 15 --- Available assignments

### Ex. Y --- CSE num programa sem saltos (inventado)

#### Resposta

Atribuições: 1 `a := x+y`, 2 `e := M[a]`, 3 `c := x+y`, 5 `f := M[a]`,
6 `x := c+1`, 7 `g := x+y`; $A = \{1, 2, 3, 5, 6, 7\}$ (a 1 e a 3 têm a
mesma expressão, mas variáveis diferentes: são pares diferentes).
$loads = \{2, 5\}$.

| $i$ | Instrução | $gen$ | $kill$ | $in$ | $out$ |
|:-:|:--|:-:|:-:|:-:|:-:|
| 1 | `a := x + y` | 1 | 1, 2, 5 ($assg(a)$) | | 1 |
| 2 | `e := M[a]` | 2 | 2 | 1 | 1, 2 |
| 3 | `c := x + y` | 3 | 3, 6 | 1, 2 | 1, 2, 3 |
| 4 | `M[c] := e` | | 2, 5 ($loads$) | 1, 2, 3 | 1, 3 |
| 5 | `f := M[a]` | 5 | 5 | 1, 3 | 1, 3, 5 |
| 6 | `x := c + 1` | 6 | 1, 3, 6, 7 ($assg(x)$) | 1, 3, 5 | 5, 6 |
| 7 | `g := x + y` | 7 | 7 | 5, 6 | 5, 6, 7 |
| 8 | `RETURN g` | | | 5, 6, 7 | 5, 6, 7 |

Sem saltos, cada $in[i]$ é o $out[i-1]$: a 1.ª iteração já dá isto (a
2.ª confirma).

**CSE**: em 3, $in[3]$ tem a 1 (`a := x+y`), a mesma expressão:
**`c := a`**. A 5 (`f := M[a]`) não se troca por `f := e`: a escrita
`M[c] := e` em 4 pode ter mudado `M[a]` (aqui `c` até tem o mesmo valor que `a`), por isso
matou as leituras. A 7 (`g := x+y`) também não: `x` mudou em 6, que
matou a 1 e a 3.

**Escreves no exame:** a tabela, "a 3 passa a `c := a`" e os dois motivos: a escrita `M[c] := e` matou as leituras da memória, e `x := c + 1` matou `x + y`.

## Aula 15 --- Código morto

### Ex. Z --- Código morto num ciclo (inventado)

#### Resposta

A *liveness* estabiliza na 3.ª iteração (como no Ex. U). Valores finais:

| $i$ | Instrução | $out$ | Escreve viva? |
|:-:|:--|:-:|:--|
| 1 | `s := 0` | n, s | sim |
| 2 | `i := 0` | i, n, s | sim |
| 6 | `t := i * 4` | i, n, s, t | sim (usada em 7) |
| 7 | `u := M[t]` | i, n, s | **não**, mas lê da memória: fica |
| 8 | `v := s * 2` | i, n, s | **não** e sem efeitos: **elimina-se** |
| 9 | `s := s + i` | i, n, s | sim |
| 10 | `i := i + 1` | i, n, s | sim |

(As outras instruções não escrevem variáveis.) Só a **8** se elimina.
Sem ela, repetir a análise não muda nada (`v` não era usada por
ninguém), por isso acaba aqui. A 7 fica porque ler da memória conta como
efeito colateral (e, como fica, `t` continua viva). (Verificado por
programa.)

**Escreves no exame:** a tabela e "elimina-se só a 8: `v` não está viva à saída e a instrução não tem efeitos. A 7 também escreve uma variável morta, mas lê da memória, por isso fica".

## Aula 16 --- Interpretadores

### Ex. AA --- `mdc` no interpretador (inventado)

`let mdc(a,b) = if b==0 then a else mdc(b, a%b) in mdc(12,8)`

#### (a) AST

Um `Fundef` com dois parâmetros; `==` é `Eq` e `%` é `Mod`:

```haskell
Prog [Fundef "mdc" ["a","b"]
        (IfElse (Op Eq (Var "b") (Num 0))
                (Var "a")
                (Fun "mdc" [Var "b", Op Mod (Var "a") (Var "b")]))]
     (Fun "mdc" [Num 12, Num 8])
```

O `let` do programa não é o construtor `Let` das expressões: as funções vão
para a lista do `Prog`.

**Escreves no exame:** o valor `Prog [...] (...)` acima.

#### (b) Traço de `evalProg`

`evalProg` constrói `ftabl = {mdc ↦ Fundef "mdc" ["a","b"] corpo}` e avalia
`Fun "mdc" [Num 12, Num 8]` com `vtabl = {}`.

| Chamada | Argumentos avaliados em | `vtabl` do corpo | `b==0`? | O que faz |
|:--|:--|:--|:-:|:--|
| `mdc(12,8)` | `{}` | `{a ↦ 12, b ↦ 8}` | `False` | avalia `mdc(b, a%b)` |
| `mdc(8,4)` | `{a ↦ 12, b ↦ 8}`: $b=8$, $12 \bmod 8=4$ | `{a ↦ 8, b ↦ 4}` | `False` | avalia `mdc(b, a%b)` |
| `mdc(4,0)` | `{a ↦ 8, b ↦ 4}`: $b=4$, $8 \bmod 4=0$ | `{a ↦ 4, b ↦ 0}` | `True` | devolve `a` = `IntVal 4` |

A chamada é a última coisa que cada corpo faz, por isso o valor 4 volta
sem mais contas. **Resultado: `IntVal 4`** (corrido com `runghc`).

Erro típico: ligar `a` primeiro e calcular `a%b` já com o `a` novo. Os
argumentos avaliam-se **todos** no ambiente de quem chama e só depois se
ligam aos parâmetros.

**Escreves no exame:** a tabela e "resultado: `IntVal 4`".

### Ex. AB --- Âmbitos no interpretador (inventado)

#### (a) `let x = 2 in (let x = x*5 in x+1) + x`

1. `Let "x" (Num 2) ...`: `vtabl = {x ↦ 2}`.
2. `Op Plus`: avalia os dois lados em `{x ↦ 2}`.
3. Lado esquerdo, `Let "x" (x*5) (x+1)`: `x*5` avalia-se no ambiente **de
   fora**, `{x ↦ 2}`, e dá 10. O corpo `x+1` avalia-se em `{x ↦ 10}` e dá
   11.
4. Lado direito, `x`: continua em `{x ↦ 2}`, porque o `Map.insert` do passo
   3 criou outro ambiente. Dá 2.
5. $11 + 2 = 13$.

**`IntVal 13` nas duas versões**: não há funções, e as versões só diferem na
chamada de funções.

#### (b) `let f(y) = x+y in let x = 10 in f(1)`

No corpo de `f`, `y` é o parâmetro e `x` é uma variável **livre**.

- **`evalExpr` dos slides:** `f(1)` avalia-se em `{x ↦ 10}`. O corpo
  avalia-se em `bindArgs [("y",1)] {x ↦ 10}` = `{x ↦ 10, y ↦ 1}`, e `x+y`
  dá **`IntVal 11`** (âmbito dinâmico: vale o `x` de quem chama).
- **Âmbito lexical:** o corpo avalia-se em `bindArgs [("y",1)] Map.empty` =
  `{y ↦ 1}`. `Map.lookup "x"` dá `Nothing`: **erro `unknown variable`**. É
  o resultado certo, porque onde `f` está definida não há nenhum `x`.

**Escreves no exame:** "Slides: corpo em `{x ↦ 10, y ↦ 1}`, `IntVal 11` (âmbito dinâmico). Lexical: corpo em `{y ↦ 1}`, erro `unknown variable`."

### Ex. AC --- `Not` e `And` (inventado)

#### Resposta

```haskell
data Expr = ...
          | Not Expr
          | And Expr Expr

evalExpr vtabl ftabl (Not e)
  = case evalExpr vtabl ftabl e of
      BoolVal b -> BoolVal (not b)
      _         -> error "type error"
evalExpr vtabl ftabl (And e1 e2)
  = case evalExpr vtabl ftabl e1 of
      BoolVal False -> BoolVal False          -- não avalia e2
      BoolVal True  -> case evalExpr vtabl ftabl e2 of
                         BoolVal b -> BoolVal b
                         _         -> error "type error"
      _             -> error "type error"
```

O `And` tem a forma do `IfElse`: decide pelo primeiro operando se avalia o
segundo. É o mesmo que `if e1 then e2 else false`.

**Porque não um `BinOp`.** O caso `Op` calcula `val1` **e** `val2` e só
depois chama `evalOp`. Numa linguagem hospedeira que avalie sempre os
argumentos (C, Java), o segundo operando já foi avaliado quando `evalOp`
começa: `b != 0 && a/b > 1` com `b = 0` dava divisão por zero. Em Haskell
funcionava, porque a avaliação é preguiçosa (`val2` só se calcula se for
preciso), mas aí a semântica da nossa linguagem dependia da hospedeira sem
isso estar escrito.

### Ex. AD --- Erros de execução (inventado)

#### Resposta

**O que faz o código dos slides.** `zip args vals` para na lista mais
curta:

- `fact(5, 6)`: `zip ["n"] [5,6]` = `[("n",5)]`. O 6 é ignorado e o
  resultado é 120, **sem erro**.
- `mdc(12)`: `zip ["a","b"] [12]` = `[("a",12)]`. O `b` fica sem valor e o
  corpo falha em `b==0` com `unknown variable`, que não diz qual foi o
  problema.

**Correção**: comparar os comprimentos antes de ligar os argumentos, e dois
casos no `evalOp` **antes** dos casos gerais (o Haskell usa o primeiro
padrão que encaixa):

```haskell
evalExpr vtabl ftabl (Fun f exprs)
  = case Map.lookup f ftabl of
      Nothing -> error ("undefined function " ++ f)
      Just (Fundef _ args body)
        | length args /= length exprs ->
            error ("wrong number of arguments in " ++ f)
        | otherwise ->
            let vals = map (evalExpr vtabl ftabl) exprs
            in evalExpr (bindArgs (zip args vals) vtabl) ftabl body

evalOp Div (IntVal _) (IntVal 0) = error "division by zero"
evalOp Div (IntVal a) (IntVal b) = IntVal (a `div` b)
evalOp Mod (IntVal _) (IntVal 0) = error "division by zero"
evalOp Mod (IntVal a) (IntVal b) = IntVal (a `mod` b)
```

Num compilador, o número de argumentos verifica-se na análise de tipos
(Aula 9), antes de executar. A divisão por zero só se descobre em execução.
