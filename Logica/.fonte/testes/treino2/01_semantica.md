# 27/12 Sintaxe, variáveis livres e substituição

::: {.guia}
No Teste 125 isto é a **Q1e** (está bem formado?), a **Q1d** (termo livre para uma variável) e ajuda na **Q3** (substituição). Método:

1. **Duas camadas.** Termos (objetos) vão dentro dos predicados. Conectivos e quantificadores ligam fórmulas.
2. Para cada símbolo, confirma que está na linguagem e **conta os argumentos**.
3. **Fechado** = sem variáveis (termo). **Proposição** = sem ocorrências livres (fórmula).
4. $\phi[t/x]$ troca só as ocorrências **livres** de $x$.
5. $x$ é substituível por $t$ se nenhuma ocorrência livre de $x$ está debaixo de um $\forall y$/$\exists y$ com $y$ em $t$.

**Lê antes:** {{ler:Aula 11/Termos}}, {{ler:Aula 11/Fórmulas}}, {{ler:Aula 11/Variáveis livres e ligadas}}, {{ler:Aula 13/Substituição}}
:::

:::: {.ex #ex-3-5ii .essencial teste="Q1e"}
**3.5 ii** --- É termo? É termo fechado?

$\mathcal{F}_0=\{a,b\}$, $\mathcal{F}_1=\{g\}$, $\mathcal{F}_2=\{f,h\}$, $\mathcal{R}_1=\{R,S\}$, $\mathcal{R}_2=\{P,Q\}$, com igualdade. Diz, justificando, quais são termos de $L$ e quais são termos fechados.

(a) $h(a,f(a,g(a),g(a)))$  (b) $f(h(x,g(g(a))),x)$  (c) $f(a,P(a,g(x)))$  (d) $h(g(f(a,a)),f(b,a))$  (e) $f(h(x,h(y,y)),g(g(b)))$  (f) $f(a,g(h(g(x),x(a))))$

**Lê antes:** {{ler:Aula 11/Termos}}

::: {.sol}
**Como pensar:** de fora para dentro. Cada símbolo funcional tem de receber o número certo de **termos**.

| | Termo? | Fechado? | Porquê |
|:-|:-:|:-:|:--------|
| (a) | não | --- | $f\in\mathcal{F}_2$ e aqui tem 3 argumentos |
| (b) | sim | não | $g(g(a))$, $h(x,g(g(a)))$ e $f(\dots,x)$ têm os argumentos certos; há a variável $x$ |
| (c) | não | --- | $P$ é predicado: $P(a,g(x))$ é fórmula e não pode ser argumento de $f$ |
| (d) | sim | sim | $f(a,a)$, $g(f(a,a))$, $f(b,a)$, $h(\dots,\dots)$ certos; só constantes |
| (e) | sim | não | $h(y,y)$, $h(x,\dots)$, $g(g(b))$, $f$ certos; há $x$ e $y$ |
| (f) | não | --- | $x$ é variável: não leva argumentos, $x(a)$ não é termo |

**Erro típico:** dizer "fórmula" de um termo ou o contrário.
:::
::::

:::: {.ex #ex-3-4-a .essencial teste="Q1e"}
**3.4 (a)** --- É fórmula? (1.ª linguagem)

$\mathcal{F}_0=\{m\}$, $\mathcal{F}_1=\{f\}$, $\mathcal{R}_2=\{S,B\}$. Quais das cadeias são fórmulas? Para as que não são, diz porquê.

(a) $S(m,x)$  (b) $B(m,f(m))$  (c) $f(m)$  (d) $B(B(m,x),y)$  (e) $S(B(m),z)$  (f) $(B(x,y)\to(\exists z\,S(z,y)))$  (g) $(S(x,y)\to S(y,f(f(x))))$  (h) $(B(x)\to B(B(x)))$

**Lê antes:** {{ler:Aula 11/Fórmulas}}

::: {.sol}
**Como pensar:** um predicado recebe termos. Um conectivo liga fórmulas.

| | Fórmula? | Porquê |
|:-|:-:|:---------|
| (a) | sim | atómica: $S\in\mathcal{R}_2$ com dois termos |
| (b) | sim | $f(m)$ é termo; $B$ tem dois termos |
| (c) | não | é um termo, não tem predicado |
| (d) | não | $B(m,x)$ é fórmula e não pode ser argumento de $B$ |
| (e) | não | $B(m)$ tem 1 argumento (pede 2) e está dentro de $S$ |
| (f) | sim | $\exists z\,S(z,y)$ é fórmula; $\to$ liga duas fórmulas |
| (g) | sim | $f(f(x))$ é termo; duas atómicas ligadas por $\to$ |
| (h) | não | $B$ com 1 argumento e uma fórmula como argumento |
:::
::::

:::: {.ex #ex-3-4-b .essencial teste="Q1e"}
**3.4 (b)** --- É fórmula? (2.ª linguagem)

$\mathcal{F}_0=\{c,d\}$, $\mathcal{F}_1=\{f\}$, $\mathcal{F}_2=\{g\}$, $\mathcal{F}_3=\{h\}$, $\mathcal{R}_3=\{P,Q\}$. Quais são fórmulas? Justifica as que não são.

(a) $\forall x\,P(f(d),h(g(c,x),d,y))$

(b) $\forall x\,P(f(d),h(P(x,y),d,y))$

(c) $\forall x\,Q(g(h(x,f(d),x),g(x,x)),h(x,x,x),c)$

(d) $\exists z\,(Q(z,z,z)\to P(z))$

(e) $\forall x\forall y\,(g(x,y)\to P(x,y,x))$

(f) $Q(c,d,c)$

**Lê antes:** {{ler:Aula 11/Fórmulas}}

::: {.sol}
**Como pensar:** conta os argumentos de cada $P$, $Q$, $h$, $g$, $f$.

| | Fórmula? | Porquê |
|:-|:-:|:---------|
| (a) | não | os termos estão certos, mas $P$ tem 2 argumentos e pede 3 |
| (b) | não | $P(x,y)$ dentro de $h$ (só aceita termos); $P$ com 2 argumentos |
| (c) | sim | $h(x,f(d),x)$ tem 3, $g(x,x)$ 2, $h(x,x,x)$ 3, $c$ constante; $Q$ tem 3 |
| (d) | não | $P(z)$ tem só 1 argumento |
| (e) | não | $g(x,y)$ é termo; $\to$ só liga fórmulas |
| (f) | sim | atómica com 3 constantes (até é proposição) |
:::
::::

:::: {.ex #ex-3-16-a .essencial teste="Q1d"}
**3.16 (a, b)** --- Livres e ligadas

$\mathcal{F}_1=\{f\}$, $\mathcal{F}_2=\{g\}$, $\mathcal{R}_2=\{P,Q\}$ e
$$\phi=\exists x\,\big(P(y,z)\land\forall y\,(\neg Q(y,x)\lor P(y,z))\big).$$
(a) Identifica as ocorrências livres e ligadas. (b) Há alguma variável com ocorrências livres e ligadas?

**Lê antes:** {{ler:Aula 11/Variáveis livres e ligadas}}

::: {.sol}
**Como pensar:** marca o alcance de cada quantificador. $\exists x$ apanha tudo; $\forall y$ apanha só $(\neg Q(y,x)\lor P(y,z))$.

**(a)**

- $x$: a ocorrência em $Q(y,x)$ é **ligada** (por $\exists x$).
- $y$: em $P(y,z)$ (o primeiro) é **livre**. Em $Q(y,x)$ e no segundo $P(y,z)$ é **ligada** (por $\forall y$).
- $z$: as duas ocorrências são **livres**.

**(b)** Sim, $y$. Logo $\mathit{VL}(\phi)=\{y,z\}$ e $\phi$ não é proposição.

(A folha oficial diz "a segunda" ocorrência de $y$ é ligada; na verdade são duas as ligadas.)
:::
::::

:::: {.ex #ex-3-16-subst .essencial teste="Q3c"}
**3.16 (c)(a)** --- Calcular substituições

Com $\phi=\exists x\,(P(y,z)\land\forall y\,(\neg Q(y,x)\lor P(y,z)))$, calcula $\phi[w/x]$, $\phi[w/y]$, $\phi[f(x)/y]$ e $\phi[g(y,z)/z]$.

**Lê antes:** {{ler:Aula 13/Substituição}}

::: {.sol}
**Como pensar:** troca só as ocorrências livres. $x$ não tem nenhuma; $y$ tem uma; $z$ tem duas.

$$\begin{aligned}
\phi[w/x]&=\phi\\
\phi[w/y]&=\exists x\,(P(w,z)\land\forall y\,(\neg Q(y,x)\lor P(y,z)))\\
\phi[f(x)/y]&=\exists x\,(P(f(x),z)\land\forall y\,(\neg Q(y,x)\lor P(y,z)))\\
\phi[g(y,z)/z]&=\exists x\,(P(y,g(y,z))\land\forall y\,(\neg Q(y,x)\lor P(y,g(y,z))))
\end{aligned}$$

**Erro típico:** trocar o $y$ ligado em $\phi[w/y]$.
:::
::::

:::: {.ex #ex-3-16-livre .essencial teste="Q1d"}
**3.16 (c)(b, c)** --- Termo livre para uma variável

Com a mesma $\phi=\exists x\,(P(y,z)\land\forall y\,(\neg Q(y,x)\lor P(y,z)))$: quais de $w$, $f(x)$, $g(y,z)$ são livres para $x$? E para $y$?

**Lê antes:** {{ler:Aula 13/Substituição}}

::: {.sol}
**Como pensar:** olha só para as ocorrências **livres** da variável e para os quantificadores que as rodeiam.

**Para $x$:** $x$ não tem ocorrências livres. Não há nada que capturar. Logo $w$, $f(x)$ e $g(y,z)$ são **todos** livres para $x$.

**Para $y$:** a única ocorrência livre está em $P(y,z)$, só dentro de $\exists x$.

- $w$: não tem $x$. **Livre para $y$.**
- $f(x)$: tem $x$, que seria capturado por $\exists x$. **Não é.**
- $g(y,z)$: não tem $x$. **Livre para $y$.** (O $\forall y$ não rodeia a ocorrência livre.)

**Erro típico:** olhar para quantificadores que não rodeiam a ocorrência livre.
:::
::::

# 28/12 Estruturas e satisfação

::: {.guia}
No Teste 125 é a **Q1b** (escolher a relação que torna a fórmula falsa), a **Q3d** (dar uma estrutura) e a **Q3e** (escrever uma fórmula sobre um grafo). Método:

1. $\mathcal{A}\models_s\phi$: abre o símbolo principal pela regra (1 $=$, 2 predicado, 3 $\neg$, 4 $\land$, 5 $\lor$, 6 $\to$, 7 $\forall$, 8 $\exists$).
2. Desdobra todos os quantificadores até ficar uma frase sobre o domínio. Só depois decides.
3. $\exists$ verdadeiro ou $\forall$ falso: basta **um** elemento. $\forall$ verdadeiro ou $\exists$ falso: elemento **qualquer**.
4. Para inventar estruturas: domínio pequeno, relações vazias ou cheias.
5. Para grafos: "existem $n$ vértices" = $\exists$ em série com os $\neq$; "no máximo" = $\forall v\,(\dots\to v=v_1\lor v=v_2)$.

**Lê antes:** {{ler:Aula 12/Relação de satisfação}}, {{ler:Aula 11/Traduzir frases para fórmulas}}
:::

:::: {.ex #ex-3-1 .extra teste="Q3e"}
**3.1** --- Traduzir frases sobre família

Constantes $ed,patsy,carl,monique$. $F(x,y)$: $x$ é pai de $y$. $M(x,y)$: $x$ é mãe de $y$. $H(x,y)$, $S(x,y)$, $B(x,y)$: $x$ é marido / irmã / irmão de $y$. Traduz:

(a) Toda a gente tem mãe. (b) Toda a gente tem pai e mãe. (c) Quem tem mãe tem pai. (d) O Ed é avô. (e) A avó de ninguém é pai de alguém. (f) Ed e Patsy são marido e mulher. (g) Carl é cunhado de Monique.

**Lê antes:** {{ler:Aula 11/Traduzir frases para fórmulas}}

::: {.sol}
**Como pensar:** $\forall$ anda com $\to$, $\exists$ anda com $\land$. Atenção à ordem dos argumentos.

- (a) $\forall x\exists y\,M(y,x)$
- (b) $\forall x\exists y\exists z\,(M(y,x)\land F(z,x))$
- (c) $\forall x\,(\exists y\,M(y,x)\to\exists z\,F(z,x))$
- (d) $\exists x\exists y\,(F(ed,x)\land(F(x,y)\lor M(x,y)))$
- (e) $\forall x\,\big(\exists y\exists z\,(M(x,y)\land(F(y,z)\lor M(y,z)))\to\forall w\,\neg F(x,w)\big)$
- (f) $H(ed,patsy)$
- (g) $\exists x\,\big((B(carl,x)\land H(x,monique))\lor(H(carl,x)\land S(x,monique))\big)$

(g): cunhado é o irmão do marido dela ou o marido da irmã dela.
:::
::::

:::: {.ex #ex-3-7b-ab .essencial teste="Q1b"}
**3.7 b (a, b)** --- Atómica e existencial

Domínio $\mathbb{Z}$, $f^{\mathcal{A}}(n,m)=n-m$, $S^{\mathcal{A}}=\{(2,1),(3,3)\}$. $s_1(x)=0$, $s_1(y)=7$; $s_2(x)=1$, $s_2(y)=-1$. Decide se $\mathcal{A}\models_{s_1}\phi$ e $\mathcal{A}\models_{s_2}\phi$:

(a) $S(f(x,y),x)$  (b) $\exists x\,S(x,x)$

**Lê antes:** {{ler:Aula 12/Interpretação das variáveis e valor dos termos}}, {{ler:Aula 12/Relação de satisfação}}

::: {.sol}
**Como pensar:** calcula os termos de dentro para fora e vê se o par está na relação.

**(a)** $\mathcal{A}\models_sS(f(x,y),x)$ sse $(s(f(x,y)),s(x))\in S^{\mathcal{A}}$ (regra 2).

- $s_1$: $s_1(f(x,y))=0-7=-7$. $(-7,0)\notin S^{\mathcal{A}}$, logo $\mathcal{A}\not\models_{s_1}$.
- $s_2$: $s_2(f(x,y))=1-(-1)=2$. $(2,1)\in S^{\mathcal{A}}$, logo $\mathcal{A}\models_{s_2}$.

**(b)**
$$\begin{aligned}
\mathcal{A}\models_s\exists x\,S(x,x)&\text{ sse existe } n\in\mathbb{Z} \text{ com } \mathcal{A}\models_{s[n/x]}S(x,x) && (8)\\
&\text{ sse existe } n \text{ com } (n,n)\in S^{\mathcal{A}} && (2)
\end{aligned}$$
Verdade com $n=3$. Vale para $s_1$ e $s_2$ (é proposição).
:::
::::

:::: {.ex #ex-3-7b-cf .essencial teste="Q1b"}
**3.7 b (c--f)** --- Universal, negação e implicação

Estrutura com domínio $\mathbb{Z}$, $a^{\mathcal{A}}=0$, $b^{\mathcal{A}}=7$, $s_1(x)=0$, $s_1(y)=7$, $s_2(x)=1$, $s_2(y)=-1$, $S^{\mathcal{A}}=\{(2,1),(3,3)\}$.

(c) $\forall x\,(x=a\lor y=b)$  (d) $\forall z\,S(z,x)\to\exists x\,S(x,x)$  (e) $\neg\forall x\,(x=a\lor y=b)$  (f) $\exists z\,S(z,x)\to\exists x\,S(x,x)$

**Lê antes:** {{ler:Aula 12/Relação de satisfação}}

::: {.sol}
**Como pensar:** (c) depende de $s(y)$. Em (d) e (f) o consequente já é verdadeiro.

**(c)**
$$\begin{aligned}
\mathcal{A}\models_s\forall x\,(x=a\lor y=b)&\text{ sse para todo } n\in\mathbb{Z},\ \mathcal{A}\models_{s[n/x]}x=a \text{ ou } \mathcal{A}\models_{s[n/x]}y=b && (7,5)\\
&\text{ sse para todo } n\in\mathbb{Z},\ n=0 \text{ ou } s(y)=7 && (1)
\end{aligned}$$

- $s_1$: $s_1(y)=7$, logo $\mathcal{A}\models_{s_1}$.
- $s_2$: $s_2(y)=-1$ e $n=1$ falha as duas partes: $\mathcal{A}\not\models_{s_2}$.

**(d)** Pela regra 6: $\mathcal{A}\not\models_s\forall z\,S(z,x)$ ou $\mathcal{A}\models_s\exists x\,S(x,x)$. A segunda vale para qualquer $s$ (testemunha 3). Logo $\mathcal{A}\models_{s_1}$ e $\mathcal{A}\models_{s_2}$.

**(e)** Pela regra 3, é o contrário de (c): $\mathcal{A}\not\models_{s_1}$ e $\mathcal{A}\models_{s_2}$.

**(f)** Como (d): o consequente é verdadeiro. $\mathcal{A}\models_{s_1}$ e $\mathcal{A}\models_{s_2}$.
:::
::::

:::: {.ex #ex-3-7b-gh .extra teste="Q1b"}
**3.7 b (g, h)** --- Dois quantificadores

Mesma estrutura: $g^{\mathcal{A}}(n)=n^2$, $f^{\mathcal{A}}(n,m)=n-m$, $a^{\mathcal{A}}=0$, $s_1(x)=0$, $s_2(x)=1$.

(g) $\forall y\forall z\,(f(y,z)=a\lor x\neq g(f(z,y)))$  (h) $\exists z\,((f(x,y)=z\land S(z,x))\to\exists x\,S(x,x))$

**Lê antes:** {{ler:Aula 12/Relação de satisfação}}

::: {.sol}
**Como pensar:** em (g) chega a uma frase sobre $n,m$. Depois vê $s(x)$.

**(g)** Seja $s'=s[n/y][m/z]$.
$$\begin{aligned}
\mathcal{A}\models_s\phi&\text{ sse para todos } n,m\in\mathbb{Z},\ \mathcal{A}\models_{s'}f(y,z)=a \text{ ou } \mathcal{A}\not\models_{s'}x=g(f(z,y)) && (7,7,5,3)\\
&\text{ sse para todos } n,m,\ n-m=0 \text{ ou } s(x)\neq(m-n)^2 && (1)
\end{aligned}$$

- $s_1$ ($s_1(x)=0$): se $n=m$, vale a 1.ª parte. Se $n\neq m$, $(m-n)^2\geq1\neq0$. Logo $\mathcal{A}\models_{s_1}$.
- $s_2$ ($s_2(x)=1$): com $n=0$, $m=1$: $n-m\neq0$ e $(1-0)^2=1=s_2(x)$. Logo $\mathcal{A}\not\models_{s_2}$.

**(h)** Pelas regras 8 e 6: existe $m$ com $\mathcal{A}\not\models_{s[m/z]}(f(x,y)=z\land S(z,x))$ ou $\mathcal{A}\models_{s[m/z]}\exists x\,S(x,x)$. A segunda vale sempre (testemunha 3). Logo $\mathcal{A}\models_{s_1}$ e $\mathcal{A}\models_{s_2}$.
:::
::::

:::: {.ex #ex-3-8-ab .essencial teste="Q1b"}
**3.8 (a, b)** --- Trocar $\forall$ e $\exists$

Domínio $\mathbb{N}$ e $P^{\mathcal{A}}=\{(n,m)\mid n>m\}$. Verdadeira ou falsa em $\mathcal{A}$?

(a) $\forall x\exists y\,P(y,x)$  (b) $\exists x\forall y\,P(y,x)$

**Lê antes:** {{ler:Aula 12/Relação de satisfação}}

::: {.sol}
**Como pensar:** (a) "todo o número tem um maior". (b) "há um número menor do que todos, ele incluído".

São proposições: basta uma interpretação $s$ qualquer.

**(a)**
$$\begin{aligned}
\mathcal{A}\models_s\forall x\exists y\,P(y,x)&\text{ sse para todo } a\in\mathbb{N} \text{ existe } b\in\mathbb{N} \text{ com } \mathcal{A}\models_{s[a/x][b/y]}P(y,x) && (7,8)\\
&\text{ sse para todo } a \text{ existe } b \text{ com } b>a && (2)
\end{aligned}$$
Seja $a$ qualquer; $b=a+1>a$. **Verdadeira**: $\mathcal{A}\models\phi$.

**(b)** Do mesmo modo (regras 8, 7, 2): existe $a$ tal que para todo $b$, $b>a$. Seja $a$ qualquer; com $b=0$ temos $0>a$ falso. **Falsa**: $\mathcal{A}\not\models\phi$.
:::
::::

:::: {.ex #ex-3-8-c .essencial teste="Q1b"}
**3.8 (c)** --- Com função e igualdade

Domínio $\mathbb{N}$, $a^{\mathcal{A}}=1$, $f^{\mathcal{A}}(n,m)=n\times m$. Verdadeira ou falsa? $\forall x\exists y\,(f(x,y)=a)$

**Lê antes:** {{ler:Aula 12/Relação de satisfação}}

::: {.sol}
**Como pensar:** "todo o número tem inverso". Falso em $\mathbb{N}$.

$$\begin{aligned}
\mathcal{A}\models_s\forall x\exists y\,(f(x,y)=a)&\text{ sse para todo } n \text{ existe } m \text{ com } \mathcal{A}\models_{s[n/x][m/y]}f(x,y)=a && (7,8)\\
&\text{ sse para todo } n\in\mathbb{N} \text{ existe } m\in\mathbb{N} \text{ com } n\times m=1 && (1)
\end{aligned}$$
Contraexemplo $n=2$: $2\times m\neq1$ para todo o $m$. Logo $\mathcal{A}\not\models\phi$.
:::
::::

:::: {.ex #ex-3-8-de .essencial teste="Q1a"}
**3.8 (d, e)** --- Implicações com quantificadores

Domínio $\mathbb{N}$, $S^{\mathcal{A}}$ = ímpares, $R^{\mathcal{A}}$ = pares. Verdadeira ou falsa?

(d) $\forall x\,S(x)\to\exists x\,S(x)$  (e) $\forall x\,(S(x)\lor R(x))\to(\forall x\,S(x)\lor\forall x\,R(x))$

**Lê antes:** {{ler:Aula 12/Relação de satisfação}}

::: {.sol}
**Como pensar:** para uma $\to$, vê o antecedente e o consequente (regra 6).

**(d)** $\mathcal{A}\models_s\exists x\,S(x)$ sse existe $n$ ímpar (8, 2): verdade ($n=1$). O consequente é verdadeiro, logo $\mathcal{A}\models\phi$.

**(e)**

- $\mathcal{A}\models_s\forall x\,(S(x)\lor R(x))$ sse todo o $n$ é ímpar ou par (7, 5, 2): **verdade**.
- $\mathcal{A}\models_s\forall x\,S(x)$ sse todo o $n$ é ímpar: **falso** ($n=0$).
- $\mathcal{A}\models_s\forall x\,R(x)$ sse todo o $n$ é par: **falso** ($n=1$).

Antecedente verdadeiro e consequente falso: $\mathcal{A}\not\models\phi$. Ou seja, $\forall$ não distribui por $\lor$.
:::
::::

:::: {.ex #ex-3-9-ab .essencial teste="Q3d"}
**3.9 (a, b)** --- Uma estrutura onde é verdadeira, outra onde é falsa

Para cada fórmula, dá uma estrutura onde é verdadeira e outra onde é falsa.

(a) $\forall x\,(x=a)$  (b) $\forall x\forall y\,(R(x)\to R(y))$

**Lê antes:** {{ler:Aula 13/Satisfazível, válida e consequência}}

::: {.sol}
**Como pensar:** domínio $\{0\}$ ou $\{0,1\}$ chega.

**(a)** $\mathcal{A}\models\forall x\,(x=a)$ sse todo o $n\in A$ é $a^{\mathcal{A}}$ (7, 1).

- Verdadeira: $A=\{0\}$, $a^{\mathcal{A}}=0$.
- Falsa: $A=\{0,1\}$, $a^{\mathcal{A}}=0$; o $n=1$ não é $a^{\mathcal{A}}$.

**(b)** Sse para todos $n,m$: $n\notin R^{\mathcal{A}}$ ou $m\in R^{\mathcal{A}}$ (7, 7, 6, 2).

- Verdadeira: $A=\{0,1\}$, $R^{\mathcal{A}}=\emptyset$ (nenhum $n$ está em $R$).
- Falsa: $A=\{0,1\}$, $R^{\mathcal{A}}=\{0\}$; com $n=0$, $m=1$ falham as duas partes.
:::
::::

:::: {.ex #ex-3-9-c .essencial teste="Q1c"}
**3.9 (c)** --- Cuidado: esta é válida

Indica uma estrutura onde é verdadeira e outra onde é falsa: $\exists y\forall x\,R(x,y)\to\forall x\exists y\,R(x,y)$ ($R$ binário).

**Lê antes:** {{ler:Aula 13/Satisfazível, válida e consequência}}

::: {.sol}
**Como pensar:** se há um $b$ que serve a todos, cada um tem um. Não há contramodelo.

- Verdadeira: $A=\{0\}$, $R^{\mathcal{A}}=\emptyset$ (antecedente falso).
- **Falsa: não existe.** Prova: sejam $\mathcal{A}$ e $s$ quaisquer. Se $\mathcal{A}\not\models_s\exists y\forall x\,R(x,y)$, a $\to$ é verdadeira (6). Senão, existe $b_0$ tal que $(a,b_0)\in R^{\mathcal{A}}$ para todo o $a$ (8, 7). Seja $a$ qualquer; $b=b_0$ dá $(a,b)\in R^{\mathcal{A}}$. Logo $\mathcal{A}\models_s\forall x\exists y\,R(x,y)$.

Portanto $\models\phi$. Só a negação não é válida. A pergunta final da ficha ("nem a fórmula nem a negação são válidas?") é **não** para a (c).
:::
::::

:::: {.ex #ex-3-9-de .essencial teste="Q3d"}
**3.9 (d, e)** --- Funções e implicações

(d) $\exists x\,(h(x)=g(a)\to\exists z\,(g(z)=a))$  (e) $\forall x\,Q(x,g(x))\to\exists x\,R(a,x)$

Dá uma estrutura onde é verdadeira e outra onde é falsa. (Na ficha, (d) usa $h$ com 1 argumento, embora $h\in\mathcal{F}_2$ no 3.5: é gralha; toma $h$ unário.)

**Lê antes:** {{ler:Aula 13/Satisfazível, válida e consequência}}

::: {.sol}
**Como pensar:** para falsificar $\exists x\,(\alpha\to\beta)$ é preciso $\alpha$ verdadeira em todos os $x$ e $\beta$ falsa.

**(d)**

- Verdadeira: $A=\{0,1\}$, $a^{\mathcal{A}}=0$, $g$ e $h$ a identidade. Há $z=0$ com $g(0)=a$, logo a $\to$ é verdadeira para qualquer $x$.
- Falsa: $A=\{0,1\}$, $a^{\mathcal{A}}=0$, $g(n)=1$, $h(n)=1$. $\exists z\,g(z)=a$ é falso. Para todo o $n$, $h(n)=1=g(a)$. Logo a $\to$ é falsa para todo o $n$.

**(e)**

- Verdadeira: $A=\{0\}$, $g(0)=0$, $Q^{\mathcal{A}}=\emptyset$ (antecedente falso).
- Falsa: $A=\{0\}$, $a^{\mathcal{A}}=0$, $g(0)=0$, $Q^{\mathcal{A}}=\{(0,0)\}$, $R^{\mathcal{A}}=\emptyset$. Antecedente verdadeiro, consequente falso.
:::
::::

# 29/12 Escrever fórmulas sobre grafos

:::: {.ex #ex-3-13-i .essencial teste="Q3e"}
**3.13 i** --- Grafo sem vértices isolados

$\mathcal{R}_2=\{R\}$, com igualdade. Uma estrutura é um grafo dirigido $(A,E)$. (a) Define $\phi$ tal que $G\models\phi$ sse $G$ não tem vértices isolados. (b) Dá $G_1\models\phi$ e $G_2\models\neg\phi$, justificando.

**Lê antes:** {{ler:Aula 11/Traduzir frases para fórmulas}}

::: {.sol}
**Como pensar:** "todo o vértice tem uma aresta que sai ou que entra, para outro vértice".

**(a)** $\phi=\forall v\,\exists u\,(v\neq u\land(R(v,u)\lor R(u,v)))$

**(b)** $A=\{1,2\}$.

- $G_1$: $R=\{(1,2)\}$. Para $v=1$, $u=2$ ($R(v,u)$). Para $v=2$, $u=1$ ($R(u,v)$). Logo $G_1\models\phi$.
- $G_2$: $R=\emptyset$. Para $v=1$ nenhum $u$ serve. Logo $G_2\models\neg\phi$.

A folha oficial exige $v\neq u$: um vértice só com um laço conta como isolado. Se contares laços como arestas, tira o $v\neq u$. Diz no teste qual usas.
:::
::::

:::: {.ex #ex-3-13-ii .essencial teste="Q3e"}
**3.13 ii** --- Caminho de comprimento 3

Um caminho de comprimento 3 é $a_0,a_1,a_2,a_3$ **todos distintos** com $(a_0,a_1),(a_1,a_2),(a_2,a_3)\in E$. (a) Define $\phi$. (b) Dá $G_1\models\phi$ e $G_2\models\neg\phi$.

**Lê antes:** {{ler:Aula 11/Traduzir frases para fórmulas}}

::: {.sol}
**Como pensar:** 4 vértices, 3 arestas, e os 6 pares têm de ser diferentes.

**(a)**
$$\begin{aligned}
\phi=\exists v_0\exists v_1\exists v_2\exists v_3\,(&v_0\neq v_1\land v_0\neq v_2\land v_0\neq v_3\land v_1\neq v_2\land v_1\neq v_3\land v_2\neq v_3\\
&\land R(v_0,v_1)\land R(v_1,v_2)\land R(v_2,v_3))
\end{aligned}$$

**(b)** $A=\{1,2,3,4\}$.

- $G_1$: $R=\{(1,2),(2,3),(3,4)\}$. As testemunhas $v_i=i+1$ satisfazem tudo.
- $G_2$: $R=\emptyset$. Nenhuma escolha torna $R(v_0,v_1)$ verdadeira.

**Erro típico:** esquecer os $\neq$ (senão um ciclo de 2 contaria).
:::
::::

:::: {.ex #ex-3-13-iii .essencial teste="Q3e"}
**3.13 iii** --- Sem ciclos de comprimento 3

Há um ciclo de comprimento 3 se há $a_1,a_2,a_3$ com $(a_1,a_2),(a_2,a_3),(a_3,a_1)\in E$. (a) Define $\phi$ tal que $G\models\phi$ sse $G$ **não** tem ciclos de comprimento 3. (b) Dá $G_1\models\phi$ e $G_2\models\neg\phi$.

**Lê antes:** {{ler:Aula 11/Traduzir frases para fórmulas}}

::: {.sol}
**Como pensar:** escreve "há um ciclo" e nega.

**(a)** $\phi=\neg\exists v_1\exists v_2\exists v_3\,(R(v_1,v_2)\land R(v_2,v_3)\land R(v_3,v_1))$

**(b)** $A=\{1,2,3\}$.

- $G_1$: $R=\emptyset$. Não há nenhuma aresta, logo não há ciclo.
- $G_2$: $R=\{(1,2),(2,3),(3,1)\}$. Com $v_i=i$ há ciclo, logo $G_2\models\neg\phi$.

A folha oficial junta $v_1\neq v_2$, $v_1\neq v_3$, $v_2\neq v_3$. A definição da folha não pede distintos. Com os $\neq$, um laço não conta como ciclo de 3. Diz no teste qual lês. O Teste 125 pede a versão com ciclo de tamanho 4: mesma técnica.
:::
::::

:::: {.ex #ex-3-13-iv .essencial teste="Q3e"}
**3.13 iv** --- Grafo não dirigido 2-regular

$G$ é não dirigido se $E$ é simétrica. É 2-regular se todos os vértices têm grau 2 (supõe sem laços). (a) Define $\phi$. (b) Dá $G_1\models\phi$ e $G_2\models\neg\phi$.

**Lê antes:** {{ler:Aula 11/Traduzir frases para fórmulas}}

::: {.sol}
**Como pensar:** "exatamente 2" = "há 2 distintos" **e** "qualquer vizinho é um deles".

**(a)** $\phi=\phi_1\land\phi_2$ com
$$\begin{aligned}
\phi_1&=\forall v\forall u\,(R(v,u)\to R(u,v))\\
\phi_2&=\forall v\,\big(\neg R(v,v)\land\exists u_1\exists u_2\,(u_1\neq u_2\land R(v,u_1)\land R(v,u_2)\land\forall w\,(R(v,w)\to w=u_1\lor w=u_2))\big)
\end{aligned}$$

**(b)**

- $G_1$: triângulo, $A=\{1,2,3\}$, $R=\{(1,2),(2,1),(1,3),(3,1),(2,3),(3,2)\}$. É simétrica, sem laços, cada vértice tem exatamente 2 vizinhos.
- $G_2$: $A=\{1,2,3\}$, $R=\emptyset$. Nenhum vértice tem vizinhos.

A folha oficial não tem o "$\forall w$" (é gralha): assim só diz "**pelo menos** 2" e o grafo completo com 4 vértices (grau 3) passaria.
:::
::::

:::: {.ex #ex-3-14-i .extra teste="Q3e"}
**3.14 i** --- Grau de entrada pelo menos 3

O grau de entrada de $b$ é o número de arestas $(a,b)\in E$. (a) Define $\phi$: todos os vértices têm grau de entrada pelo menos 3. (b) Dá $G_1\models\phi$ e $G_2\models\neg\phi$.

**Lê antes:** {{ler:Aula 11/Traduzir frases para fórmulas}}

::: {.sol}
**Como pensar:** três vértices diferentes que apontam para $v$.

**(a)**
$$\phi=\forall v\,\exists u_1\exists u_2\exists u_3\,(u_1\neq u_2\land u_1\neq u_3\land u_2\neq u_3\land R(u_1,v)\land R(u_2,v)\land R(u_3,v))$$

**(b)**

- $G_1$: $A=\{1,2,3,4\}$ e $R=\{(n,m)\mid n\neq m\}$. Cada $v$ recebe as arestas dos outros 3.
- $G_2$: $A=\{1\}$, $R=\emptyset$. Não há três vértices a apontar para 1.
:::
::::

:::: {.ex #ex-3-15 .extra teste="Q3e"}
**3.15** --- Composição de relações

$(a,b)\in M\circ N$ se existe $a'$ com $(a,a')\in M$ e $(a',b)\in N$. $\mathcal{R}_2=\{R,Q,P\}$, com igualdade. (a) Define $\psi$ tal que $\mathcal{A}\models\psi$ sse $P^{\mathcal{A}}=Q^{\mathcal{A}}\circ R^{\mathcal{A}}$. (b) Dá $\mathcal{A}_1\models\psi$ e $\mathcal{A}_2\not\models\psi$.

**Lê antes:** {{ler:Aula 11/Traduzir frases para fórmulas}}

::: {.sol}
**Como pensar:** igualdade de conjuntos = as duas implicações (não há $\leftrightarrow$ na linguagem).

**(a)**
$$\psi=\forall x\forall y\,\Big(\big(P(x,y)\to\exists z\,(Q(x,z)\land R(z,y))\big)\land\big(\exists z\,(Q(x,z)\land R(z,y))\to P(x,y)\big)\Big)$$

**(b)** $A=\{1,2,3\}$, $Q=\{(1,2)\}$, $R=\{(2,3)\}$. Só há um par na composição: $(1,3)$ (com $z=2$).

- $\mathcal{A}_1$: $P=\{(1,3)\}$. $P$ é exatamente a composição: $\mathcal{A}_1\models\psi$.
- $\mathcal{A}_2$: $P=\emptyset$. Para $x=1$, $y=3$ a segunda implicação é falsa: $\mathcal{A}_2\not\models\psi$.
:::
::::

# 29/12 Validade e equivalências

::: {.guia}
No Teste 125 é a **Q1a** (válida, satisfazível ou insatisfazível), a **Q1c** (qual não é válida) e a **Q3a** (forma prenex). Método:

1. **Válida?** Se sim, prova com $\mathcal{A}$ e $s$ quaisquer. Se não, um contramodelo com domínio $\{1,2\}$ e $P$, $Q$ unários chega quase sempre.
2. De cor: $\forall$ distribui por $\land$, $\exists$ por $\lor$. O contrário só dá **uma** direção.
3. $\neg\forall=\exists\neg$ e $\neg\exists=\forall\neg$.
4. **Prenex:** elimina $\to$; leva os $\neg$ para dentro; renomeia as ligadas repetidas; puxa os quantificadores.
5. Variáveis **livres** nunca são renomeadas nem quantificadas.

**Lê antes:** {{ler:Aula 13/Satisfazível, válida e consequência}}, {{ler:Aula 13/Equivalência semântica}}, {{ler:Aula 13/Forma normal prenex}}
:::

:::: {.ex #ex-3-17 .essencial teste="Q3a"}
**3.17** --- Empurrar as negações para dentro

Escreve cada proposição com $\neg$ só nos predicados.

(a) $\neg\exists y\exists x\,P(x,y)$  (b) $\neg\forall x\exists y\,P(x,y)$  (c) $\neg\exists y\,(Q(y)\land\forall x\,\neg R(x,y))$  (d) $\neg\exists y\,(\exists x\,R(x,y)\lor\forall x\,S(x,y))$  (e) $\neg\exists y\,(\forall x\exists z\,T(x,y,z)\lor\exists x\forall z\,U(x,y,z))$

**Lê antes:** {{ler:Aula 13/Equivalência semântica}}

::: {.sol}
**Como pensar:** o $\neg$ passa um símbolo de cada vez: troca $\forall$/$\exists$ e $\land$/$\lor$.

- (a) $\forall y\forall x\,\neg P(x,y)$
- (b) $\exists x\forall y\,\neg P(x,y)$
- (c) $\forall y\,(\neg Q(y)\lor\exists x\,R(x,y))$ (usa $\neg\neg R\Leftrightarrow R$)
- (d) $\forall y\,(\forall x\,\neg R(x,y)\land\exists x\,\neg S(x,y))$
- (e) $\forall y\,(\exists x\forall z\,\neg T(x,y,z)\land\forall x\exists z\,\neg U(x,y,z))$
:::
::::

:::: {.ex #ex-3-10-ab .essencial teste="Q1c"}
**3.10 (a, b)** --- $\forall$ com $\land$, $\exists$ com $\lor$

Mostra: (a) $\forall x\,(\phi\land\psi)\Leftrightarrow\forall x\,\phi\land\forall x\,\psi$  (b) $\exists x\,\phi\lor\exists x\,\psi\Leftrightarrow\exists x\,(\phi\lor\psi)$

**Lê antes:** {{ler:Aula 13/Equivalência semântica}}

::: {.sol}
**Como pensar:** com as definições, cada passo é um "sse".

Sejam $\mathcal{A}$ e $s$ quaisquer.

**(a)**
$$\begin{aligned}
\mathcal{A}\models_s\forall x\,(\phi\land\psi)&\text{ sse para todo } a\in A,\ \mathcal{A}\models_{s[a/x]}\phi \text{ e } \mathcal{A}\models_{s[a/x]}\psi && (7,4)\\
&\text{ sse (para todo } a,\ \models_{s[a/x]}\phi\text{) e (para todo } a,\ \models_{s[a/x]}\psi\text{)}\\
&\text{ sse } \mathcal{A}\models_s\forall x\,\phi\land\forall x\,\psi && (7,4)
\end{aligned}$$

**(b)**
$$\begin{aligned}
\mathcal{A}\models_s\exists x\,(\phi\lor\psi)&\text{ sse existe } a \text{ com } \mathcal{A}\models_{s[a/x]}\phi \text{ ou } \mathcal{A}\models_{s[a/x]}\psi && (8,5)\\
&\text{ sse (existe } a \text{ com } \models_{s[a/x]}\phi\text{) ou (existe } a \text{ com } \models_{s[a/x]}\psi\text{)}\\
&\text{ sse } \mathcal{A}\models_s\exists x\,\phi\lor\exists x\,\psi && (8,5)
\end{aligned}$$
Como $\mathcal{A}$ e $s$ eram quaisquer, há equivalência. $\blacksquare$
:::
::::

:::: {.ex #ex-3-10-c .essencial teste="Q1c"}
**3.10 (c)** --- Implicação e $\exists$

Mostra: $\forall x\,\phi\to\exists x\,\psi\Leftrightarrow\exists x\,(\phi\to\psi)$.

**Lê antes:** {{ler:Aula 13/Equivalência semântica}}

::: {.sol}
**Como pensar:** cadeia de leis, uma por passo.

$$\begin{aligned}
\exists x\,(\phi\to\psi)&\Leftrightarrow\exists x\,(\neg\phi\lor\psi) && (\phi\to\psi\Leftrightarrow\neg\phi\lor\psi)\\
&\Leftrightarrow\exists x\,\neg\phi\lor\exists x\,\psi && (\exists \text{ distribui por } \lor)\\
&\Leftrightarrow\neg\forall x\,\phi\lor\exists x\,\psi && (\text{De Morgan})\\
&\Leftrightarrow\forall x\,\phi\to\exists x\,\psi && (\neg\alpha\lor\beta\Leftrightarrow\alpha\to\beta)
\end{aligned}$$
:::
::::

:::: {.ex #ex-3-10-de .extra teste="Q1c"}
**3.10 (d, e)** --- Trocar quantificadores iguais

Mostra: (d) $\forall x\forall y\,\phi\Leftrightarrow\forall y\forall x\,\phi$  (e) $\exists x\exists y\,\phi\Leftrightarrow\exists y\exists x\,\phi$

**Lê antes:** {{ler:Aula 13/Equivalência semântica}}

::: {.sol}
**Como pensar:** se $x\neq y$, $s[a/x][b/y]=s[b/y][a/x]$. (Se $x=y$ é trivial.)

**(d)** $\mathcal{A}\models_s\forall x\forall y\,\phi$ sse para todos $a,b\in A$, $\mathcal{A}\models_{s[a/x][b/y]}\phi$ (7, 7) sse para todos $b,a$, $\mathcal{A}\models_{s[b/y][a/x]}\phi$ sse $\mathcal{A}\models_s\forall y\forall x\,\phi$.

**(e)** Igual com "existem $a,b$" (8, 8). $\blacksquare$
:::
::::

:::: {.ex #ex-3-11-ab .essencial teste="Q1c"}
**3.11 (a, b)** --- Onde não se distribui

Mostra que não são equivalentes, dando $L$, $\phi$, $\psi$ e uma estrutura:

(a) $\forall x\,(\phi\lor\psi)$ e $\forall x\,\phi\lor\forall x\,\psi$  (b) $\exists x\,\phi\land\exists x\,\psi$ e $\exists x\,(\phi\land\psi)$

**Lê antes:** {{ler:Aula 13/Equivalência semântica}}

::: {.sol}
**Como pensar:** $P$ e $Q$ em elementos diferentes.

$\mathcal{R}_1=\{P,Q\}$, $\phi=P(x)$, $\psi=Q(x)$; $\mathcal{A}$ com $A=\{1,2\}$, $P^{\mathcal{A}}=\{1\}$, $Q^{\mathcal{A}}=\{2\}$.

**(a)** $\mathcal{A}\models\forall x\,(\phi\lor\psi)$: todo o $a$ está em $\{1\}$ ou em $\{2\}$. Mas $\mathcal{A}\not\models\forall x\,\phi$ ($a=2$) e $\mathcal{A}\not\models\forall x\,\psi$ ($a=1$). Logo $\mathcal{A}\not\models\forall x\,\phi\lor\forall x\,\psi$.

**(b)** $\mathcal{A}\models\exists x\,\phi$ ($a=1$) e $\mathcal{A}\models\exists x\,\psi$ ($a=2$). Mas nenhum $a$ está em $P$ e em $Q$, logo $\mathcal{A}\not\models\exists x\,(\phi\land\psi)$.
:::
::::

:::: {.ex #ex-3-11-ce .essencial teste="Q1c"}
**3.11 (c, e)** --- Implicação com $\forall$

Não equivalentes: (c) $\forall x\,(\phi\to\psi)$ e $\exists x\,\phi\to\forall x\,\psi$  (e) $\forall x\,(\phi\to\psi)$ e $\forall x\,\phi\to\forall x\,\psi$

**Lê antes:** {{ler:Aula 13/Equivalência semântica}}

::: {.sol}
**Como pensar:** (c) $P=Q=\{2\}$. (e) antecedente de fora falso: $\forall x\,P$ falso.

$\mathcal{R}_1=\{P,Q\}$, $\phi=P(x)$, $\psi=Q(x)$, $A=\{1,2\}$.

**(c)** $P^{\mathcal{A}}=Q^{\mathcal{A}}=\{2\}$. $\mathcal{A}\models\forall x\,(\phi\to\psi)$ (para $a=1$, $\phi$ é falsa; para $a=2$, $\psi$ é verdadeira). $\mathcal{A}\models\exists x\,\phi$ e $\mathcal{A}\not\models\forall x\,\psi$ ($a=1$). Logo a segunda é falsa.

**(e)** $P^{\mathcal{A}}=\{1\}$, $Q^{\mathcal{A}}=\emptyset$. $\mathcal{A}\not\models\forall x\,\phi$ ($a=2$), logo $\mathcal{A}\models\forall x\,\phi\to\forall x\,\psi$. Mas $\mathcal{A}\not\models\forall x\,(\phi\to\psi)$ ($a=1$).
:::
::::

:::: {.ex #ex-3-11-d .essencial teste="Q1c"}
**3.11 (d)** --- Implicação com $\exists$

Não equivalentes: $\exists x\,(\phi\to\psi)$ e $\exists x\,\phi\to\exists x\,\psi$

**Lê antes:** {{ler:Aula 13/Equivalência semântica}}

::: {.sol}
**Como pensar:** $\exists x\,(\phi\to\psi)$ é verdadeira se algum elemento não satisfaz $\phi$.

$\mathcal{R}_1=\{P,Q\}$, $\phi=P(x)$, $\psi=Q(x)$, $A=\{1,2\}$, $P^{\mathcal{A}}=\{1\}$, $Q^{\mathcal{A}}=\emptyset$.

- $\mathcal{A}\models\exists x\,(\phi\to\psi)$: com $a=2$, $\phi$ é falsa.
- $\mathcal{A}\models\exists x\,\phi$ ($a=1$) e $\mathcal{A}\not\models\exists x\,\psi$. Logo $\mathcal{A}\not\models\exists x\,\phi\to\exists x\,\psi$.
:::
::::

:::: {.ex #ex-3-11-f .essencial teste="Q1c"}
**3.11 (f)** --- $\forall\exists$ não é $\exists\forall$

Não equivalentes: $\forall x\exists y\,\phi$ e $\exists y\forall x\,\phi$

**Lê antes:** {{ler:Aula 13/Equivalência semântica}}

::: {.sol}
**Como pensar:** a relação "igualdade" em dois elementos.

$\mathcal{R}_2=\{P\}$, $\phi=P(x,y)$, $A=\{1,2\}$, $P^{\mathcal{A}}=\{(1,1),(2,2)\}$.

- $\mathcal{A}\models\forall x\exists y\,P(x,y)$: para cada $a$, $b=a$.
- $\mathcal{A}\not\models\exists y\forall x\,P(x,y)$: para cada $b$, o $a\neq b$ dá $(a,b)\notin P^{\mathcal{A}}$.

(Na folha oficial esta alínea aparece como (d).) Só vale $\exists y\forall x\,\phi\models\forall x\exists y\,\phi$.
:::
::::

:::: {.ex #ex-3-12-ab .essencial teste="Q1a"}
**3.12 (a, b)** --- Distribuir $\forall$ sobre $\to$

Mostra que é válida, ou dá $L$, $\phi$, $\psi$ e uma estrutura onde é falsa:

(a) $\forall x\,(\phi\to\psi)\to(\forall x\,\phi\to\forall x\,\psi)$  (b) $(\forall x\,\phi\to\forall x\,\psi)\to\forall x\,(\phi\to\psi)$

**Lê antes:** {{ler:Aula 13/Satisfazível, válida e consequência}}

::: {.sol}
**Como pensar:** (a) é modus ponens em cada elemento. (b) falha se $\forall x\,\phi$ for falso.

**(a) Válida.** Sejam $\mathcal{A}$, $s$ com $\mathcal{A}\models_s\forall x\,(\phi\to\psi)$ e $\mathcal{A}\models_s\forall x\,\phi$. Seja $a\in A$ qualquer. Então $\mathcal{A}\models_{s[a/x]}\phi\to\psi$ e $\mathcal{A}\models_{s[a/x]}\phi$, logo $\mathcal{A}\models_{s[a/x]}\psi$ (6). Como $a$ era qualquer, $\mathcal{A}\models_s\forall x\,\psi$. Pela regra 6 (duas vezes) a fórmula é satisfeita. $\blacksquare$

**(b) Não válida.** $\phi=P(x)$, $\psi=Q(x)$, $A=\{1,2\}$, $P^{\mathcal{A}}=\{1\}$, $Q^{\mathcal{A}}=\emptyset$. $\forall x\,P(x)$ é falsa, logo o antecedente $\forall x\,\phi\to\forall x\,\psi$ é verdadeiro. Mas para $a=1$, $P$ é verdadeira e $Q$ falsa: o consequente é falso.
:::
::::

:::: {.ex #ex-3-12-cd .essencial teste="Q1a"}
**3.12 (c, d)** --- Com $\exists x\,\phi$

(c) $\forall x\,(\phi\to\psi)\to(\exists x\,\phi\to\forall x\,\psi)$  (d) $(\exists x\,\phi\to\exists x\,\psi)\to\forall x\,(\phi\to\psi)$

Válidas ou não? Justifica.

**Lê antes:** {{ler:Aula 13/Satisfazível, válida e consequência}}

::: {.sol}
**Como pensar:** nenhuma é válida. Procura uma estrutura com 2 elementos.

$\phi=P(x)$, $\psi=Q(x)$, $A=\{1,2\}$.

**(c)** $P^{\mathcal{A}}=Q^{\mathcal{A}}=\{2\}$. Antecedente verdadeiro ($P\subseteq Q$). $\exists x\,P(x)$ verdadeira e $\forall x\,Q(x)$ falsa ($a=1$). Logo $\mathcal{A}\not\models$ (c).

**(d)** $P^{\mathcal{A}}=\{1\}$, $Q^{\mathcal{A}}=\{2\}$. $\exists x\,P$ e $\exists x\,Q$ verdadeiras, logo o antecedente é verdadeiro. Para $a=1$, $P\to Q$ é falsa. Logo $\mathcal{A}\not\models$ (d).
:::
::::

:::: {.ex #ex-3-12-ef .essencial teste="Q1a"}
**3.12 (e, f)** --- De Morgan dentro de $\exists$; $\exists$ para $\forall$

(e) $\exists x\,\neg(\phi\lor\psi)\to\exists x\,(\neg\phi\lor\neg\psi)$  (f) $\exists y\,(\phi\land\psi)\to(\forall y\,\phi\land\forall y\,\psi)$

Válidas ou não? Justifica.

**Lê antes:** {{ler:Aula 13/Satisfazível, válida e consequência}}

::: {.sol}
**Como pensar:** (e) de $\neg\phi$ e $\neg\psi$ sai $\neg\phi\lor\neg\psi$. (f) de um elemento não sai "todos".

**(e) Válida.** Seja $\mathcal{A}\models_s\exists x\,\neg(\phi\lor\psi)$. Existe $a$ com $\mathcal{A}\not\models_{s[a/x]}\phi\lor\psi$ (8, 3), logo $\mathcal{A}\not\models_{s[a/x]}\phi$ e $\mathcal{A}\not\models_{s[a/x]}\psi$ (5). Então $\mathcal{A}\models_{s[a/x]}\neg\phi\lor\neg\psi$ (3, 5) e $\mathcal{A}\models_s\exists x\,(\neg\phi\lor\neg\psi)$ (8). $\blacksquare$

**(f) Não válida.** $\phi=P(y)$, $\psi=Q(y)$, $A=\{1,2\}$, $P^{\mathcal{A}}=Q^{\mathcal{A}}=\{1\}$. $\exists y\,(P(y)\land Q(y))$ verdadeira ($1$), mas $\forall y\,P(y)$ falsa ($2$).
:::
::::

# 30/12 Forma prenex

:::: {.ex #ex-3-18-a .essencial teste="Q3a"}
**3.18 (a)** --- Prenex com renomeação

Forma prenex de: $\neg\forall x\,R(x,u)\land\exists y\,(\neg\forall x\,R(y,x)\to Q(u,y))$.

**Lê antes:** {{ler:Aula 13/Forma normal prenex}}

::: {.sol}
**Como pensar:** $x$ é ligado duas vezes; renomeia a segunda para $z$. $u$ é livre.

$$\begin{aligned}
&\neg\forall x\,R(x,u)\land\exists y\,(\neg\neg\forall x\,R(y,x)\lor Q(u,y)) && (\to)\\
&\neg\forall x\,R(x,u)\land\exists y\,(\forall z\,R(y,z)\lor Q(u,y)) && (\neg\neg;\ \text{renomeia})\\
&\exists x\,\neg R(x,u)\land\exists y\forall z\,(R(y,z)\lor Q(u,y)) && (\text{De Morgan};\ \text{puxa } \forall z)\\
&\exists x\exists y\forall z\,(\neg R(x,u)\land(R(y,z)\lor Q(u,y))) && (\text{puxa } \exists x,\ \exists y,\ \forall z)
\end{aligned}$$

Também vale $\exists y\forall z\exists x\,(\dots)$.
:::
::::

:::: {.ex #ex-3-18-c .essencial teste="Q3a"}
**3.18 (c)** --- Sem implicações

Forma prenex de: $\exists x\,S(x,x)\lor\exists z\,(P(z)\land\forall x\,R(x,z))$.

**Lê antes:** {{ler:Aula 13/Forma normal prenex}}

::: {.sol}
**Como pensar:** só falta renomear o segundo $x$ para $y$.

$$\begin{aligned}
&\exists x\,S(x,x)\lor\exists z\,(P(z)\land\forall y\,R(y,z)) && (\text{renomeia})\\
&\exists x\,S(x,x)\lor\exists z\forall y\,(P(z)\land R(y,z)) && (\text{puxa } \forall y)\\
&\exists x\exists z\forall y\,(S(x,x)\lor(P(z)\land R(y,z))) && (\text{puxa } \exists x,\ \exists z,\ \forall y)
\end{aligned}$$
:::
::::

:::: {.ex #ex-3-18-b .essencial teste="Q3a"}
**3.18 (b)** --- Muitas variáveis livres

Forma prenex de: $\forall x\,\neg\exists y\forall u\,P(x,y)\to\neg(\exists z\,P(x,y)\to\forall y\,P(u,y))$.

**Lê antes:** {{ler:Aula 13/Forma normal prenex}}

::: {.sol}
**Como pensar:** as variáveis **livres** são $x$, $y$, $u$ (parte da direita). Renomeia só as ligadas: $x\mapsto w$, $y\mapsto r$, $u\mapsto v$, e o último $y\mapsto t$.

$$\begin{aligned}
&\neg\forall w\,\neg\exists r\forall v\,P(w,r)\lor\neg(\neg\exists z\,P(x,y)\lor\forall t\,P(u,t)) && (\to,\ \text{renomeia})\\
&\exists w\exists r\forall v\,P(w,r)\lor(\exists z\,P(x,y)\land\exists t\,\neg P(u,t)) && (\text{De Morgan},\ \neg\neg)\\
&\exists w\exists r\forall v\exists z\exists t\,\big(P(w,r)\lor(P(x,y)\land\neg P(u,t))\big) && (\text{puxa})
\end{aligned}$$

**Erro típico:** renomear o $x$ livre do lado direito.
:::
::::

:::: {.ex #ex-3-19-a .essencial teste="Q3a"}
**3.19 (a)** --- Negar uma implicação

Forma prenex de: $\neg\big(\exists x\,Q(x,y)\to\neg\forall x\,(\forall z\,P(z,y,x)\to\neg\exists y\,P(y))\big)$.

**Lê antes:** {{ler:Aula 13/Forma normal prenex}}

::: {.sol}
**Como pensar:** $\neg(\alpha\to\beta)\Leftrightarrow\alpha\land\neg\beta$. Aqui $\neg\beta$ fica $\neg\neg\forall x$. Livre: $y$.

$$\begin{aligned}
&\exists x\,Q(x,y)\land\forall x\,(\forall z\,P(z,y,x)\to\neg\exists y\,P(y)) && (\neg(\alpha\to\beta),\ \neg\neg)\\
&\exists x\,Q(x,y)\land\forall x\,(\exists z\,\neg P(z,y,x)\lor\forall y\,\neg P(y)) && (\to,\ \text{De Morgan})\\
&\exists v\,Q(v,y)\land\forall x\,(\exists z\,\neg P(z,y,x)\lor\forall w\,\neg P(w)) && (\text{renomeia})\\
&\exists v\forall x\exists z\forall w\,\big(Q(v,y)\land(\neg P(z,y,x)\lor\neg P(w))\big) && (\text{puxa})
\end{aligned}$$
($P$ aparece com 3 e com 1 argumento; a linguagem permite as duas aridades.)
:::
::::

:::: {.ex #ex-3-19-b .extra teste="Q3a"}
**3.19 (b)** --- Duas negações seguidas

Forma prenex de: $\neg\big(\forall x\,R(x,y)\to\exists x\,\neg(\exists z\,Q(z,y,x)\to\forall y\,P(y))\big)$.

**Lê antes:** {{ler:Aula 13/Forma normal prenex}}

::: {.sol}
**Como pensar:** $\neg\exists x\,\neg\gamma\Leftrightarrow\forall x\,\gamma$. Livre: $y$.

$$\begin{aligned}
&\forall x\,R(x,y)\land\neg\exists x\,\neg(\exists z\,Q(z,y,x)\to\forall y\,P(y)) && (\neg(\alpha\to\beta))\\
&\forall x\,R(x,y)\land\forall x\,(\exists z\,Q(z,y,x)\to\forall y\,P(y)) && (\text{De Morgan},\ \neg\neg)\\
&\forall x\,R(x,y)\land\forall x\,(\forall z\,\neg Q(z,y,x)\lor\forall w\,P(w)) && (\to,\ \text{De Morgan, renomeia})\\
&\forall x\,\big(R(x,y)\land\forall z\forall w\,(\neg Q(z,y,x)\lor P(w))\big) && (\forall \text{ distribui por } \land)\\
&\forall x\forall z\forall w\,\big(R(x,y)\land(\neg Q(z,y,x)\lor P(w))\big) && (\text{puxa})
\end{aligned}$$
:::
::::

:::: {.ex #ex-3-19-c .extra teste="Q3a"}
**3.19 (c)** --- Fórmula sem livres

Forma prenex de: $\neg\big(\forall x\,Q(x)\lor\neg\forall x\,(\exists z\,R(z,x)\to\neg\forall y\,R(y,x))\big)$.

**Lê antes:** {{ler:Aula 13/Forma normal prenex}}

::: {.sol}
**Como pensar:** primeiro De Morgan no $\lor$. Depois renomeia o primeiro $x$.

$$\begin{aligned}
&\neg\forall x\,Q(x)\land\forall x\,(\exists z\,R(z,x)\to\neg\forall y\,R(y,x)) && (\text{De Morgan},\ \neg\neg)\\
&\exists v\,\neg Q(v)\land\forall x\,(\forall z\,\neg R(z,x)\lor\exists y\,\neg R(y,x)) && (\to,\ \text{De Morgan, renomeia})\\
&\exists v\forall x\forall z\exists y\,\big(\neg Q(v)\land(\neg R(z,x)\lor\neg R(y,x))\big) && (\text{puxa})
\end{aligned}$$
:::
::::
