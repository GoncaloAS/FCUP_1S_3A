# 6/1 Forma clausal: skolemizar

::: {.guia}
No Teste 125 isto entra na **Q3a** (forma prenex) e na **Q6a** (escrever em notação clausal, 3 valores a Q6 toda). Método:

1. Elimina $\to$ com $\phi\to\psi\Leftrightarrow\neg\phi\lor\psi$ e leva as $\neg$ para dentro.
2. Renomeia as ligadas repetidas e puxa os quantificadores (prenex). Se puderes escolher, puxa os $\exists$ primeiro.
3. Skolemiza: cada $\exists x$ passa a $f(\text{variáveis com }\forall\text{ à esquerda})$. Sem $\forall$ antes: constante nova.
4. Põe a matriz em FNC e distribui os $\forall$ pelas conjunções.
5. Cada cláusula vira $\text{positivos}\leftarrow\text{negados}$.

Variável **livre** na fórmula: conta como uma constante (troca-a por uma constante nova antes de começar).

**Lê antes:** {{ler:Aulas 18-19/Forma clausal (skolemização)}}, {{ler:Aulas 18-19/Cláusulas de primeira ordem}}, {{ler:Aula 13/Forma normal prenex}}
:::

:::: {.ex #ex-5-1-a .essencial teste="Q6a"}
**5.1 (a)** --- Skolemizar com uma constante

**Ficha 5.1.** Acha uma fórmula em forma clausal: prenex, Skolemização, FNC da matriz, distribuição dos $\forall$, notação clausal.

$\forall x\,P(x)\to\forall y\,Q(y)$

**Lê antes:** {{ler:Aulas 18-19/Forma clausal (skolemização)}}

::: {.sol}
**Como pensar:** o $\forall x$ está no antecedente. Ao negar, passa a $\exists$. Puxa-o primeiro.

**1. Prenex.**
$$\begin{aligned}
&\neg\forall x\,P(x)\lor\forall y\,Q(y) && \phi\to\psi\Leftrightarrow\neg\phi\lor\psi\\
&\exists x\,\neg P(x)\lor\forall y\,Q(y) && \neg\forall\to\exists\neg\\
&\exists x\forall y\,(\neg P(x)\lor Q(y)) && \text{puxa } \exists x \text{ e depois } \forall y
\end{aligned}$$

**2. Skolemiza.** Antes de $\exists x$ não há $\forall$: $x\mapsto a$. Fica $\forall y\,(\neg P(a)\lor Q(y))$.

**3--4.** A matriz já é uma só cláusula.

**5.** $Q(y)\leftarrow P(a)$

**Erro típico:** escrever $x\mapsto f(y)$. O $\forall y$ está **depois** do $\exists x$, por isso não é argumento.
:::
::::

:::: {.ex #ex-5-1-c .essencial teste="Q6a"}
**5.1 (c)** --- Função de Skolem com um argumento

**Ficha 5.1.** Acha uma fórmula em forma clausal: prenex, Skolemização, FNC da matriz, distribuição dos $\forall$, notação clausal.

$\forall y\,(\exists x\,(P(x,y)\to(Q(x)\lor Q(f(x)))))$

**Lê antes:** {{ler:Aulas 18-19/Forma clausal (skolemização)}}

::: {.sol}
**Como pensar:** já é prenex. Há um $\forall y$ antes do $\exists x$. O símbolo $f$ já está usado.

**1. Prenex.** $\forall y\exists x\,(\neg P(x,y)\lor Q(x)\lor Q(f(x)))$ (só se eliminou o $\to$).

**2. Skolemiza.** $x\mapsto g(y)$, com $g$ novo:
$$\forall y\,(\neg P(g(y),y)\lor Q(g(y))\lor Q(f(g(y))))$$

**3--4.** Uma só cláusula.

**5.** $Q(g(y)),\,Q(f(g(y)))\leftarrow P(g(y),y)$

**Erro típico:** usar $f$ como função de Skolem.
:::
::::

:::: {.ex #ex-5-1-b .essencial teste="Q6a"}
**5.1 (b)** --- Três cláusulas

**Ficha 5.1.** Acha uma fórmula em forma clausal: prenex, Skolemização, FNC da matriz, distribuição dos $\forall$, notação clausal.

$(\forall x\,P(x)\to\exists x\,Q(x))\land\forall z\,(\neg P(z)\land Q(z))$

**Lê antes:** {{ler:Aulas 18-19/Forma clausal (skolemização)}}

::: {.sol}
**Como pensar:** os dois $x$ são diferentes: renomeia. Puxa os $\exists$ antes do $\forall$.

**1. Prenex.**
$$\begin{aligned}
&(\neg\forall x\,P(x)\lor\exists y\,Q(y))\land\forall z\,(\neg P(z)\land Q(z)) && \text{elimina} \to,\ \text{renomeia}\\
&(\exists x\,\neg P(x)\lor\exists y\,Q(y))\land\forall z\,(\neg P(z)\land Q(z)) && \neg\forall\to\exists\neg\\
&\exists x\exists y\forall z\,((\neg P(x)\lor Q(y))\land\neg P(z)\land Q(z)) && \text{puxa } \exists x,\exists y,\forall z
\end{aligned}$$

**2. Skolemiza.** $x\mapsto a$, $y\mapsto b$:
$\forall z\,((\neg P(a)\lor Q(b))\land\neg P(z)\land Q(z))$.

**3--4.** Já está em FNC. Distribuindo:
$(\neg P(a)\lor Q(b))\land\forall z\,\neg P(z)\land\forall z\,Q(z)$.

**5.** $Q(b)\leftarrow P(a)$; $\quad\leftarrow P(z)$; $\quad Q(z)\leftarrow$

(Também dá $Q(a)\leftarrow P(a)$, como na folha oficial, se juntares antes $\exists x\,\neg P(x)\lor\exists x\,Q(x)\Leftrightarrow\exists x\,(\neg P(x)\lor Q(x))$.)
:::
::::

:::: {.ex #ex-5-1-d .essencial teste="Q6a"}
**5.1 (d)** --- Duas funções de Skolem

**Ficha 5.1.** Acha uma fórmula em forma clausal: prenex, Skolemização, FNC da matriz, distribuição dos $\forall$, notação clausal.

$\exists y\forall x\,P(x,y)\to\forall x\exists y\,P(x,y)$

**Lê antes:** {{ler:Aulas 18-19/Forma clausal (skolemização)}}, {{ler:Aula 13/Forma normal prenex}}

::: {.sol}
**Como pensar:** renomeia o lado direito. Ao negar o lado esquerdo, os quantificadores trocam.

**1. Prenex.**
$$\begin{aligned}
&\neg\exists y\forall x\,P(x,y)\lor\forall u\exists w\,P(u,w) && \text{elimina} \to,\ \text{renomeia}\\
&\forall y\exists x\,\neg P(x,y)\lor\forall u\exists w\,P(u,w) && \neg\exists\to\forall\neg,\ \neg\forall\to\exists\neg\\
&\forall y\exists x\forall u\exists w\,(\neg P(x,y)\lor P(u,w)) && \text{puxa por ordem}
\end{aligned}$$

**2. Skolemiza.** $\exists x$ tem antes $\forall y$: $x\mapsto f(y)$. $\exists w$ tem antes $\forall y,\forall u$: $w\mapsto g(y,u)$.
$$\forall y\forall u\,(\neg P(f(y),y)\lor P(u,g(y,u)))$$

**3--4.** Uma só cláusula.

**5.** $P(u,g(y,u))\leftarrow P(f(y),y)$

**Erro típico:** dar a $w$ só $u$ como argumento. Contam **todos** os $\forall$ à esquerda.
:::
::::

:::: {.ex #ex-5-1-g .extra teste="Q6a"}
**5.1 (g)** --- Precisa de distributividade

**Ficha 5.1.** Acha uma fórmula em forma clausal: prenex, Skolemização, FNC da matriz, distribuição dos $\forall$, notação clausal.

$\exists x\,S(x,x)\lor\exists z\,(P(z)\land\forall x\,R(x,z))$

**Lê antes:** {{ler:Aulas 18-19/Forma clausal (skolemização)}}

::: {.sol}
**Como pensar:** há um $\land$ dentro de um $\lor$: no passo 3 distribui.

**1. Prenex** (o $x$ de dentro passa a $y$):
$$\exists x\exists z\forall y\,(S(x,x)\lor(P(z)\land R(y,z)))$$

**2. Skolemiza.** $x\mapsto a$, $z\mapsto b$: $\forall y\,(S(a,a)\lor(P(b)\land R(y,b)))$.

**3. FNC.** $\forall y\,((S(a,a)\lor P(b))\land(S(a,a)\lor R(y,b)))$.

**4.** $(S(a,a)\lor P(b))\land\forall y\,(S(a,a)\lor R(y,b))$.

**5.** $S(a,a),P(b)\leftarrow$ $\quad$ e $\quad$ $S(a,a),R(y,b)\leftarrow$
:::
::::

:::: {.ex #ex-5-1-e .extra teste="Q6a"}
**5.1 (e)** --- Com uma variável livre

**Ficha 5.1.** Acha uma fórmula em forma clausal: prenex, Skolemização, FNC da matriz, distribuição dos $\forall$, notação clausal.

$\neg\forall x\,R(x,u)\land\exists y\,(\neg\forall x\,R(y,x)\to Q(u,y))$

**Lê antes:** {{ler:Aulas 18-19/Forma clausal (skolemização)}}

::: {.sol}
**Como pensar:** $u$ é livre: não tem quantificador, por isso fica como está até ao fim (só se skolemizam as variáveis dos $\exists$).

**1. Prenex.**
$$\begin{aligned}
&\exists x\,\neg R(x,u)\land\exists y\,(\forall x\,R(y,x)\lor Q(u,y)) && \neg\forall\to\exists\neg;\ \neg\neg\phi\to\phi\\
&\exists x\exists y\forall w\,(\neg R(x,u)\land(R(y,w)\lor Q(u,y))) && \text{renomeia e puxa}
\end{aligned}$$

**2. Skolemiza.** $x\mapsto a$, $y\mapsto b$: $\forall w\,(\neg R(a,u)\land(R(b,w)\lor Q(u,b)))$.

**3--4.** Já está em FNC: $\neg R(a,u)\land\forall w\,(R(b,w)\lor Q(u,b))$.

**5.** $\leftarrow R(a,u)$ $\quad$ e $\quad$ $R(b,w),Q(u,b)\leftarrow$

(Este $u$ é livre, não é universal: numa refutação trata-se como uma constante, não se substitui.)
:::
::::

:::: {.ex #ex-5-1-h .extra teste="Q6a"}
**5.1 (h)** --- Negação de uma implicação

**Ficha 5.1.** Acha uma fórmula em forma clausal: prenex, Skolemização, FNC da matriz, distribuição dos $\forall$, notação clausal.

$\neg(\exists x\exists y\,Q(x,y)\to\neg\forall x\,(\forall z\,P(z,y,x)\to\neg\exists y\,P(y)))$

**Lê antes:** {{ler:Aulas 18-19/Forma clausal (skolemização)}}

::: {.sol}
**Como pensar:** $\neg(A\to\neg B)\Leftrightarrow A\land B$. O $y$ de $P(z,y,x)$ é livre: fica como está. O $y$ de $\exists y\,P(y)$ é outro, ligado, e muda de nome para $t$. (O $P$ aparece com 3 e com 1 argumento; a folha usa-os como dois predicados.)

**1. Prenex.**
$$\begin{aligned}
&\exists x\exists y\,Q(x,y)\land\forall x\,(\forall z\,P(z,y,x)\to\neg\exists y\,P(y)) && \neg(A\to\neg B)\Leftrightarrow A\land B\\
&\exists r\exists s\,Q(r,s)\land\forall x\,(\exists z\,\neg P(z,y,x)\lor\forall t\,\neg P(t)) && \text{elimina} \to,\ \text{renomeia}\\
&\exists r\exists s\forall x\exists z\forall t\,(Q(r,s)\land(\neg P(z,y,x)\lor\neg P(t))) && \text{puxa por ordem}
\end{aligned}$$

**2. Skolemiza.** $r\mapsto a$, $s\mapsto b$, $z\mapsto f(x)$:
$$\forall x\forall t\,(Q(a,b)\land(\neg P(f(x),y,x)\lor\neg P(t)))$$

**3--5.** Já está em FNC: $Q(a,b)\leftarrow$ $\quad$ e $\quad$ $\leftarrow P(f(x),y,x),P(t)$
:::
::::

# 6/1 Substituições e unificação

::: {.guia}
No Teste 125: **Q3b** pede $\sigma\theta$ e $\theta\sigma$ (composição). A **Q6c** pede o algoritmo de Robinson passo a passo, com $\sigma_i$ e $D_i$.

- $[t/x]$ quer dizer: $x$ passa a $t$. Aplica-se **tudo ao mesmo tempo**.
- **Composição $\theta\sigma$**: (1) aplica $\sigma$ aos termos de $\theta$; (2) tira os pares $x/x$; (3) junta os pares de $\sigma$ cuja variável $\theta$ não mudava.
- **Robinson**: $\sigma_0=\iota$. Se $S\sigma_k$ tem um só elemento, acabou. Senão $D_k$ = subexpressões na primeira posição diferente. Há variável $v$ e termo $t$ sem $v$? $\sigma_{k+1}=\sigma_k[t/v]$. Senão, não unificável.

**Lê antes:** {{ler:Aulas 18-19/Substituições}}, {{ler:Aulas 18-19/Unificação (algoritmo de Robinson)}}
:::

:::: {.ex #ex-5-3-1 .essencial teste="Q3b"}
**5.3 (1)** --- Composição simples

**Ficha 5.3.** Determina a composição $\theta\sigma$, com $\theta=[f(x)/y,\ b/z]$ e $\sigma=[c/x]$.

**Lê antes:** {{ler:Aulas 18-19/Substituições}}

::: {.sol}
**Como pensar:** primeiro $\theta$, depois $\sigma$.

1. $\sigma$ nos termos de $\theta$: $f(x)\sigma=f(c)$, $b\sigma=b$.
2. Nenhum par fica $v/v$.
3. $x$ não é do domínio de $\theta$: o par $c/x$ entra.

$$\theta\sigma=[f(c)/y,\ b/z,\ c/x]$$

**Erro típico:** esquecer o passo 3 e perder o $c/x$.
:::
::::

:::: {.ex #ex-5-3-2 .essencial teste="Q3b"}
**5.3 (2)** --- Composição em que um par desaparece

**Ficha 5.3.** Determina $\theta\sigma$, com $\theta=[c/x,\ f(z)/y,\ u/v]$ e $\sigma=[v/u,\ x/z]$.

**Lê antes:** {{ler:Aulas 18-19/Substituições}}

::: {.sol}
1. $\sigma$ nos termos de $\theta$: $c\sigma=c$, $f(z)\sigma=f(x)$, $u\sigma=v$. Dá $[c/x,\ f(x)/y,\ v/v]$.
2. O par $v/v$ sai.
3. $u$ e $z$ não são do domínio de $\theta$: entram $v/u$ e $x/z$.

$$\theta\sigma=[c/x,\ f(x)/y,\ v/u,\ x/z]$$

**Erro típico:** trocar $x$ por $c$ dentro de $f(x)$. Aplica-se $\sigma$ uma só vez; não se volta a aplicar $\theta$.
:::
::::

:::: {.ex #ex-5-3-3 .extra teste="Q3b"}
**5.3 (3)** --- Composição sem efeito

**Ficha 5.3.** Determina $\theta\sigma$, com $\theta=[f(z)/x,\ g(z)/y,\ a/u]$ e $\sigma=[f(b)/x,\ g(b)/y]$.

**Lê antes:** {{ler:Aulas 18-19/Substituições}}

::: {.sol}
1. $\sigma$ só mexe em $x$ e $y$; os termos de $\theta$ não as têm.
2. Nada sai.
3. $x$ e $y$ já são do domínio de $\theta$: os pares de $\sigma$ saem.

$$\theta\sigma=[f(z)/x,\ g(z)/y,\ a/u]=\theta$$
:::
::::

:::: {.ex #ex-5-4-a .extra teste="Q3b"}
**5.4 (a)** --- $(E\theta)\sigma$ e $E(\theta\sigma)$

**Ficha 5.4.** Para $\theta=[f(y)/x,\ y/z]$, $\sigma=[a/x,\ b/z]$ e $E=P(x,y,g(z))$, determina $\theta\sigma$, $E\theta$, $(E\theta)\sigma$ e $E(\theta\sigma)$.

**Lê antes:** {{ler:Aulas 18-19/Substituições}}

::: {.sol}
**$\theta\sigma$:** $f(y)\sigma=f(y)$ e $y\sigma=y$. Os pares de $\sigma$ são de $x$ e $z$, já em $\theta$: saem. Logo $\theta\sigma=[f(y)/x,\ y/z]=\theta$.

**$E\theta$** $=P(f(y),y,g(y))$.

**$(E\theta)\sigma$** $=P(f(y),y,g(y))$ (já não há $x$ nem $z$).

**$E(\theta\sigma)$** $=P(f(y),y,g(y))$.

Confirma a propriedade $(E\theta)\sigma=E(\theta\sigma)$.
:::
::::

:::: {.ex #ex-5-4-d .essencial teste="Q3b"}
**5.4 (d)** --- Composição completa

**Ficha 5.4.** Para $\theta=[h(u,y)/x,\ f(z)/v,\ b/y]$, $\sigma=[v/u,\ h(x)/y,\ z/v]$ e $E=P(h(u,v),y,g(y,x))$, determina $\theta\sigma$, $E\theta$, $(E\theta)\sigma$ e $E(\theta\sigma)$.

**Lê antes:** {{ler:Aulas 18-19/Substituições}}

::: {.sol}
**$\theta\sigma$.**

1. $\sigma$ nos termos de $\theta$: $h(u,y)\sigma=h(v,h(x))$; $f(z)\sigma=f(z)$; $b\sigma=b$.
2. Nada fica $w/w$.
3. De $\sigma$: $y$ e $v$ já são de $\theta$ (saem); $v/u$ fica.

$$\theta\sigma=[h(v,h(x))/x,\ f(z)/v,\ b/y,\ v/u]$$

**$E\theta$** $=P(h(u,f(z)),\ b,\ g(b,h(u,y)))$

**$(E\theta)\sigma$** $=P(h(v,f(z)),\ b,\ g(b,h(v,h(x))))$

**$E(\theta\sigma)$** $=P(h(v,f(z)),\ b,\ g(b,h(v,h(x))))$, igual, como tem de ser.

**Erro típico:** em $E\theta$, voltar a substituir o $y$ que veio dentro de $h(u,y)$. A substituição é simultânea.
:::
::::

:::: {.ex #ex-5-5-2 .essencial}
**5.5 (2)** --- Não são variantes

**Ficha 5.5.** Diz se $E$ e $F$ são variantes, justificando. Se forem, dá as renomeações com $E=F\theta$ e $F=E\sigma$.

$E=P(x,f(x))$, $F=P(y,f(z))$

**Lê antes:** {{ler:Aulas 18-19/Substituições}}

::: {.sol}
**Como pensar:** procura uma variável repetida num lado e não no outro.

**Não são variantes.** Tem-se $E=F[x/y,\ x/z]$. Mas para qualquer $\sigma$, $E\sigma=P(x\sigma,f(x\sigma))$ tem o mesmo termo nas duas posições. Em $F$ estão $y$ e $z$, diferentes. Logo não há $\sigma$ com $F=E\sigma$.
:::
::::

:::: {.ex #ex-5-5-1 .extra}
**5.5 (1)** --- São variantes

**Ficha 5.5.** Diz se $E$ e $F$ são variantes, justificando. Se forem, dá as renomeações com $E=F\theta$ e $F=E\sigma$.

$E=P(f(x,y),g(z),a)$, $F=P(f(y,x),g(u),a)$

**Lê antes:** {{ler:Aulas 18-19/Substituições}}

::: {.sol}
**Como pensar:** mesma forma; troca $x$ com $y$ e $z$ com $u$.

**São variantes.** $\sigma=[y/x,\ x/y,\ u/z]$ dá $E\sigma=F$. $\theta=[y/x,\ x/y,\ z/u]$ dá $F\theta=E$.
:::
::::

:::: {.ex #ex-5-5-4 .essencial}
**5.5 (4)** --- Repetições em posições diferentes

**Ficha 5.5.** Diz se $E$ e $F$ são variantes, justificando. Se forem, dá as renomeações com $E=F\theta$ e $F=E\sigma$.

$E=P(x,y,y)$, $F=P(y,x,y)$

**Lê antes:** {{ler:Aulas 18-19/Substituições}}

::: {.sol}
**Não são variantes.** Para qualquer $\sigma$, $E\sigma=P(x\sigma,y\sigma,y\sigma)$ tem as posições 2 e 3 iguais. Em $F$ são $x$ e $y$. Logo $F\ne E\sigma$.
:::
::::

:::: {.ex #ex-5-7 .extra}
**5.7** --- Variantes e unificáveis

**Ficha 5.7.** Sejam $E$ e $F$ expressões. Relaciona: (a) $E$ e $F$ são variantes; (b) $\{E,F\}$ é unificável.

**Lê antes:** {{ler:Aulas 18-19/Substituições}}, {{ler:Aulas 18-19/Unificação (algoritmo de Robinson)}}

::: {.sol}
**(a) $\Rightarrow$ (b).** Variantes têm os mesmos símbolos nas mesmas posições; só mudam nomes de variáveis. Robinson só encontra diferenças da forma $\{x,y\}$, com duas variáveis. Resolve-se sempre com $[y/x]$: nunca há choque de símbolos nem *occurs check*. Logo $\{E,F\}$ é unificável.

**(b) $\not\Rightarrow$ (a).** $E=P(x)$, $F=P(a)$: $[a/x]$ unifica, mas não há $\sigma$ com $E=F\sigma$, porque $F\sigma=P(a)$.

(A folha oficial de soluções não responde a esta.)
:::
::::

:::: {.ex #ex-5-6-a .essencial teste="Q6c"}
**5.6 (a)** --- Choque de símbolos

**Ficha 5.6.** Aplica o algoritmo de Robinson a $S$. Indica a resposta e, em cada iteração, $\sigma_i$, $D_i$ e $S\sigma_i$.

$S=\{P(f(a),g(x)),\,P(y,y)\}$

**Lê antes:** {{ler:Aulas 18-19/Unificação (algoritmo de Robinson)}}

::: {.sol}
- $\sigma_0=\iota$, $S\sigma_0=S$, $D_0=\{f(a),y\}$. $y$ não ocorre em $f(a)$: $\sigma_1=[f(a)/y]$.
- $S\sigma_1=\{P(f(a),g(x)),\,P(f(a),f(a))\}$, $D_1=\{g(x),f(a)\}$: não há variável.

**Resposta: $S$ não é unificável.**
:::
::::

:::: {.ex #ex-5-6-d .essencial teste="Q6c"}
**5.6 (d)** --- Unificável em dois passos

**Ficha 5.6.** Aplica o algoritmo de Robinson a $S$. Indica a resposta e, em cada iteração, $\sigma_i$, $D_i$ e $S\sigma_i$.

$S=\{R(f(x,g(u))),\,R(f(g(u),g(z)))\}$

**Lê antes:** {{ler:Aulas 18-19/Unificação (algoritmo de Robinson)}}

::: {.sol}
- $\sigma_0=\iota$, $S\sigma_0=S$, $D_0=\{x,g(u)\}$: $\sigma_1=[g(u)/x]$.
- $S\sigma_1=\{R(f(g(u),g(u))),\,R(f(g(u),g(z)))\}$, $D_1=\{u,z\}$: $\sigma_2=[g(u)/x][u/z]=[g(u)/x,\ u/z]$.
- $S\sigma_2=\{R(f(g(u),g(u)))\}$: um só elemento.

**Resposta: unificável, umg $[g(u)/x,\ u/z]$.** (Escolher $[z/u]$ dá $[g(z)/x,\ z/u]$, também certo.)
:::
::::

:::: {.ex #ex-5-6-b .essencial teste="Q6c"}
**5.6 (b)** --- A composição muda pares antigos

**Ficha 5.6.** Aplica o algoritmo de Robinson a $S$. Indica a resposta e, em cada iteração, $\sigma_i$, $D_i$ e $S\sigma_i$.

$S=\{P(a,x,h(g(z))),\,P(z,h(y),h(y))\}$

**Lê antes:** {{ler:Aulas 18-19/Unificação (algoritmo de Robinson)}}

::: {.sol}
- $\sigma_0=\iota$, $S\sigma_0=S$, $D_0=\{a,z\}$: $\sigma_1=[a/z]$.
- $S\sigma_1=\{P(a,x,h(g(a))),\,P(a,h(y),h(y))\}$, $D_1=\{x,h(y)\}$: $\sigma_2=[a/z,\ h(y)/x]$.
- $S\sigma_2=\{P(a,h(y),h(g(a))),\,P(a,h(y),h(y))\}$, $D_2=\{g(a),y\}$: $\sigma_3=\sigma_2[g(a)/y]=[a/z,\ h(g(a))/x,\ g(a)/y]$.
- $S\sigma_3=\{P(a,h(g(a)),h(g(a)))\}$: um só elemento.

**Resposta: unificável, umg $[a/z,\ h(g(a))/x,\ g(a)/y]$.**

**Erro típico:** deixar $h(y)/x$ em $\sigma_3$. O $y$ dentro dele também passa a $g(a)$.
:::
::::

:::: {.ex #ex-5-6-f .essencial teste="Q6c"}
**5.6 (f)** --- Três expressões e *occurs check*

**Ficha 5.6.** Aplica o algoritmo de Robinson a $S$. Indica a resposta e, em cada iteração, $\sigma_i$, $D_i$ e $S\sigma_i$.

$S=\{P(x,f(z)),\,P(f(z),y),\,P(y,z)\}$

**Lê antes:** {{ler:Aulas 18-19/Unificação (algoritmo de Robinson)}}

::: {.sol}
- $\sigma_0=\iota$, $S\sigma_0=S$, $D_0=\{x,f(z),y\}$: $\sigma_1=[f(z)/x]$.
- $S\sigma_1=\{P(f(z),f(z)),\,P(f(z),y),\,P(y,z)\}$, $D_1=\{f(z),y\}$: $\sigma_2=[f(z)/x,\ f(z)/y]$.
- $S\sigma_2=\{P(f(z),f(z)),\,P(f(z),z)\}$, $D_2=\{f(z),z\}$: $z$ ocorre em $f(z)$.

**Resposta: não unificável** (*occurs check*).
:::
::::

:::: {.ex #ex-5-6-i .essencial teste="Q6c"}
**5.6 (i)** --- Quatro passos

**Ficha 5.6.** Aplica o algoritmo de Robinson a $S$. Indica a resposta e, em cada iteração, $\sigma_i$, $D_i$ e $S\sigma_i$.

$S=\{P(f(x,f(x,y)),z),\,P(f(g(y),f(g(a),z)),u)\}$

**Lê antes:** {{ler:Aulas 18-19/Unificação (algoritmo de Robinson)}}

::: {.sol}
- $\sigma_0=\iota$, $S\sigma_0=S$, $D_0=\{x,g(y)\}$: $\sigma_1=[g(y)/x]$.
- $S\sigma_1=\{P(f(g(y),f(g(y),y)),z),\,P(f(g(y),f(g(a),z)),u)\}$, $D_1=\{y,a\}$: $\sigma_2=[g(a)/x,\ a/y]$.
- $S\sigma_2=\{P(f(g(a),f(g(a),a)),z),\,P(f(g(a),f(g(a),z)),u)\}$, $D_2=\{a,z\}$: $\sigma_3=[g(a)/x,\ a/y,\ a/z]$.
- $S\sigma_3=\{P(f(g(a),f(g(a),a)),a),\,P(f(g(a),f(g(a),a)),u)\}$, $D_3=\{a,u\}$: $\sigma_4=[g(a)/x,\ a/y,\ a/z,\ a/u]$.
- $S\sigma_4=\{P(f(g(a),f(g(a),a)),a)\}$.

**Resposta: unificável, umg $[g(a)/x,\ a/y,\ a/z,\ a/u]$.**
:::
::::

:::: {.ex #ex-5-6-k .extra teste="Q6c"}
**5.6 (k)** --- Longo, bom para treinar a composição

**Ficha 5.6.** Aplica o algoritmo de Robinson a $S$. Indica a resposta e, em cada iteração, $\sigma_i$, $D_i$ e $S\sigma_i$.

$S=\{P(z,g(x,f(x,w))),\,P(u,g(g(w),f(g(b),z)))\}$

**Lê antes:** {{ler:Aulas 18-19/Unificação (algoritmo de Robinson)}}

::: {.sol}
- $\sigma_0=\iota$, $S\sigma_0=S$, $D_0=\{z,u\}$: $\sigma_1=[u/z]$.
- $S\sigma_1=\{P(u,g(x,f(x,w))),\,P(u,g(g(w),f(g(b),u)))\}$, $D_1=\{x,g(w)\}$: $\sigma_2=[u/z,\ g(w)/x]$.
- $S\sigma_2=\{P(u,g(g(w),f(g(w),w))),\,P(u,g(g(w),f(g(b),u)))\}$, $D_2=\{w,b\}$: $\sigma_3=[u/z,\ g(b)/x,\ b/w]$.
- $S\sigma_3=\{P(u,g(g(b),f(g(b),b))),\,P(u,g(g(b),f(g(b),u)))\}$, $D_3=\{b,u\}$: $\sigma_4=[b/z,\ g(b)/x,\ b/w,\ b/u]$.
- $S\sigma_4=\{P(b,g(g(b),f(g(b),b)))\}$.

**Resposta: unificável, umg $[b/u,\ g(b)/x,\ b/w,\ b/z]$.**
:::
::::

# 7/1 Cláusulas de Horn e refutação SLD

::: {.guia}
É a **Q6** do Teste 125 (3 valores): (a) escrever em notação clausal e dizer o que é $P$ e o que é $G$; (b) refutação SLD com cláusulas, substituições e **resposta calculada**; (c) Robinson na primeira unificação.

1. Horn: no máximo um literal positivo. Com cabeça: cláusula do **programa**. Sem cabeça ($\leftarrow\beta_1,\dots$): **objetivo**.
2. Escolhe um literal do objetivo (usa o da esquerda) e uma cláusula cuja cabeça unifique.
3. **Renomeia** a cláusula ($x_1$, depois $x_2$, ...).
4. Calcula o umg $\theta_i$. Troca o literal pelo corpo da cláusula e aplica $\theta_i$ a tudo.
5. Repete até $[\,]$. Se encravar, volta atrás e tenta outra cláusula.
6. Resposta: $\theta_1\theta_2\cdots\theta_n$ **restringida às variáveis do objetivo**.

**Lê antes:** {{ler:Aulas 20-21/Cláusulas de Horn}}, {{ler:Aulas 20-21/Programas definidos}}, {{ler:Aulas 20-21/Resolução SLD}}, {{ler:Aulas 20-21/Árvore SLD}}
:::

:::: {.ex #ex-5-9 .essencial teste="Q6a"}
**5.9** --- Sair da notação clausal

**Ficha 5.9.** Escreve cada fórmula do programa $P$ sem notação clausal (com quantificadores e conectivos):

$$S(f(x))\leftarrow S(x),R(y)\qquad R(b)\leftarrow\qquad R(f(x))\leftarrow R(x)$$

**Lê antes:** {{ler:Aulas 18-19/Cláusulas de primeira ordem}}, {{ler:Aulas 20-21/Cláusulas de Horn}}

::: {.sol}
**Como pensar:** corpo é conjunção, vai para o antecedente; todas as variáveis ficam com $\forall$.

- $\forall x\forall y\,((S(x)\land R(y))\to S(f(x)))$
- $R(b)$
- $\forall x\,(R(x)\to R(f(x)))$

Na forma de disjunção: $\forall x\forall y\,(S(f(x))\lor\neg S(x)\lor\neg R(y))$, $R(b)$, $\forall x\,(R(f(x))\lor\neg R(x))$.
:::
::::

:::: {.ex #ex-5-12-2 .extra}
**5.12 (2)** --- Positiva ou negativa

**Ficha 5.12.** Justifica se é verdadeiro ou falso, numa linguagem de 1.ª ordem:

Se $\phi$ é uma fórmula de Horn, então $\phi$ é de Horn positiva ou de Horn negativa.

**Lê antes:** {{ler:Aulas 20-21/Cláusulas de Horn}}

::: {.sol}
**Verdadeira.** Uma fórmula de Horn tem no máximo um literal positivo. Se tem um, é positiva. Se tem zero, é negativa. Não há outro caso.
:::
::::

:::: {.ex #ex-5-12-5 .essencial}
**5.12 (5)** --- Todo o conjunto de Horn é satisfazível?

**Ficha 5.12.** Justifica se é verdadeiro ou falso, numa linguagem de 1.ª ordem:

Todo o conjunto de fórmulas de Horn é satisfazível.

**Lê antes:** {{ler:Aulas 20-21/Cláusulas de Horn}}

::: {.sol}
**Falso.** Contraexemplo: $\{P(a),\ \neg P(a)\}$, ou seja $P(a)\leftarrow$ e $\leftarrow P(a)$. São de Horn. Um modelo teria $a^{\mathcal A}\in P^{\mathcal A}$ e $a^{\mathcal A}\notin P^{\mathcal A}$. Impossível.
:::
::::

:::: {.ex #ex-5-12-3 .essencial}
**5.12 (3)** --- Só positivas

**Ficha 5.12.** Justifica se é verdadeiro ou falso, numa linguagem de 1.ª ordem:

Todo o conjunto de fórmulas de Horn positivas é satisfazível.

**Lê antes:** {{ler:Aulas 20-21/Cláusulas de Horn}}

::: {.sol}
**Verdadeiro.** Seja $\mathcal{A}$ com $A=\{d\}$, funções constantes iguais a $d$, e cada relação $R^{\mathcal A}=A^n$ (tudo verdadeiro). Cada cláusula positiva $\forall\vec x\,(\alpha\lor\neg\beta_1\lor\dots\lor\neg\beta_n)$ tem um literal positivo $\alpha$, que é verdadeiro em $\mathcal{A}$ (mesmo que seja uma igualdade, porque só há um elemento). Logo $\mathcal{A}$ é modelo de todas.
:::
::::

:::: {.ex #ex-5-12-4 .extra}
**5.12 (4)** --- Só negativas

**Ficha 5.12.** Justifica se é verdadeiro ou falso, numa linguagem de 1.ª ordem:

Todo o conjunto de fórmulas de Horn negativas é satisfazível.

**Lê antes:** {{ler:Aulas 20-21/Cláusulas de Horn}}

::: {.sol}
**Verdadeiro**, para átomos com predicados. Toma todas as relações vazias: em cada $\forall\vec x\,(\neg\beta_1\lor\dots\lor\neg\beta_n)$, com $n\ge1$, todos os $\neg\beta_i$ são verdadeiros.

Ressalvas: a cláusula vazia $[\,]$ não tem literal positivo e é insatisfazível; com igualdade, $\leftarrow a=a$ também. A folha oficial responde "verdadeiro" sem as referir.
:::
::::

:::: {.ex #ex-5-12-1 .extra}
**5.12 (1)** --- Tudo se escreve em Horn?

**Ficha 5.12.** Justifica se é verdadeiro ou falso, numa linguagem de 1.ª ordem:

Para toda a proposição $\phi$ há um conjunto finito $\Phi$ de fórmulas de Horn universais fechadas tal que $\Phi\models\phi$ e $\phi\models\psi$ para todo o $\psi\in\Phi$.

**Lê antes:** {{ler:Aulas 20-21/Cláusulas de Horn}}

::: {.sol}
**Falso.** Toma $\phi=P(a)\lor Q(a)$ e suponhamos que há $\Phi$. Então $\Phi$ e $\phi$ têm os mesmos modelos.

Sejam $\mathcal{A}_1,\mathcal{A}_2$ com domínio $\{a\}$: em $\mathcal{A}_1$, $P=\{a\}$, $Q=\emptyset$; em $\mathcal{A}_2$, $P=\emptyset$, $Q=\{a\}$. Ambas satisfazem $\phi$, logo $\Phi$.

Seja $\mathcal{B}$ a interseção: $P=Q=\emptyset$. Toma uma cláusula de $\Phi$ e uma atribuição. Se em $\mathcal{B}$ o corpo é verdadeiro, também é em $\mathcal{A}_1$ e $\mathcal{A}_2$; logo a cabeça é verdadeira nas duas, logo em $\mathcal{B}$. Se não há cabeça, o corpo não pode ser verdadeiro em $\mathcal{A}_1$. Então $\mathcal{B}\models\Phi$. Mas $\mathcal{B}\not\models\phi$. Contradição.
:::
::::

:::: {.ex #ex-5-11 .extra}
**5.11** --- Refutação proposicional de Horn

**Ficha 5.11.** Mostra por resolução que $C\vdash\mathbf{F}$, com
$C=\{\{a,\neg b\},\{b,\neg c\},\{b,\neg d\},\{c,\neg e\},\{d,\neg e\},\{d\},\{e\},\{\neg a\}\}$.

**Lê antes:** {{ler:Aula 8/Resolução}}

::: {.sol}
**Como pensar:** começa no objetivo $\{\neg a\}$ e anda para trás, como na SLD.

Cláusulas: 1 $\{a,\neg b\}$, 2 $\{b,\neg c\}$, 3 $\{b,\neg d\}$, 4 $\{c,\neg e\}$, 5 $\{d,\neg e\}$, 6 $\{d\}$, 7 $\{e\}$, 8 $\{\neg a\}$.

```{.resolucao}
{a, ~b}
{b, ~c}
{b, ~d}
{c, ~e}
{d, ~e}
{d}
{e}
{~a}
{~b}                 ; 8, 1
{~d}                 ; 9, 3
F                    ; 10, 6
```
:::
::::

:::: {.ex #ex-5-10-a .essencial teste="Q4"}
**5.10 (a)** --- Programa e dedução natural

**Ficha 5.10.** Dado o programa $P$ e o objetivo $G$: (1) escreve cada fórmula sem notação clausal; (2) mostra em dedução natural que $P\cup\{G\}\vdash\mathbf{F}$.

$P$: $P(a)\leftarrow P(x),Q(x)$; $\;P(f(x))\leftarrow P(x)$; $\;Q(a)\leftarrow$; $\;Q(f(x))\leftarrow Q(x)$.

$G$: $\leftarrow Q(f(f(a)))$

**Lê antes:** {{ler:Aulas 20-21/Cláusulas de Horn}}, {{ler:Aula 14/Quantificador universal}}

::: {.sol}
**Como pensar:** só as cláusulas de $Q$ interessam. Parte de $Q(a)$ e aplica a regra duas vezes.

**(1)** $\forall x\,((P(x)\land Q(x))\to P(a))$, $\;\forall x\,(P(x)\to P(f(x)))$, $\;Q(a)$, $\;\forall x\,(Q(x)\to Q(f(x)))$, $\;\neg Q(f(f(a)))$.

**(2)**

```{.fitch seq="forall x ((P(x) /\ Q(x)) -> P(a)), forall x (P(x) -> P(f(x))), Q(a), forall x (Q(x) -> Q(f(x))), ~Q(f(f(a))) |- F"}
forall x ((P(x) /\ Q(x)) -> P(a))
forall x (P(x) -> P(f(x)))
Q(a)
forall x (Q(x) -> Q(f(x)))
~Q(f(f(a)))
---
Q(a) -> Q(f(a)) ; AE, 4
Q(f(a)) ; ->E, 6, 3
Q(f(a)) -> Q(f(f(a))) ; AE, 4
Q(f(f(a))) ; ->E, 8, 7
F ; FI, 9, 5
```
:::
::::

:::: {.ex #ex-5-10-b .extra teste="Q4"}
**5.10 (b)** --- Somar em dedução natural

**Ficha 5.10.** Dado o programa $P$ e o objetivo $G$: (1) escreve cada fórmula sem notação clausal; (2) mostra em dedução natural que $P\cup\{G\}\vdash\mathbf{F}$.

$P$: $\mathit{Add}(x,0,x)\leftarrow$; $\;\mathit{Add}(x,s(y),s(z))\leftarrow\mathit{Add}(x,y,z)$.

$G$: $\leftarrow\mathit{Add}(s(0),s(s(0)),x)$

**Lê antes:** {{ler:Aulas 20-21/Cláusulas de Horn}}, {{ler:Aula 14/Quantificador universal}}

::: {.sol}
**Como pensar:** $1+2$. Começa em $\mathit{Add}(s0,0,s0)$, sobe duas vezes e instancia o objetivo com $sss0$.

**(1)** $\forall x\,\mathit{Add}(x,0,x)$, $\;\forall x\forall y\forall z\,(\mathit{Add}(x,y,z)\to\mathit{Add}(x,s(y),s(z)))$, $\;\forall x\,\neg\mathit{Add}(s(0),s(s(0)),x)$.

**(2)** (na dedução, a constante $0$ escreve-se $o$)

```{.fitch seq="forall x Add(x,o,x), forall x forall y forall z (Add(x,y,z) -> Add(x,s(y),s(z))), forall x ~Add(s(o),s(s(o)),x) |- F"}
forall x Add(x,o,x)
forall x forall y forall z (Add(x,y,z) -> Add(x,s(y),s(z)))
forall x ~Add(s(o),s(s(o)),x)
---
Add(s(o),o,s(o)) ; AE, 1
forall y forall z (Add(s(o),y,z) -> Add(s(o),s(y),s(z))) ; AE, 2
forall z (Add(s(o),o,z) -> Add(s(o),s(o),s(z))) ; AE, 5
Add(s(o),o,s(o)) -> Add(s(o),s(o),s(s(o))) ; AE, 6
Add(s(o),s(o),s(s(o))) ; ->E, 7, 4
forall z (Add(s(o),s(o),z) -> Add(s(o),s(s(o)),s(z))) ; AE, 5
Add(s(o),s(o),s(s(o))) -> Add(s(o),s(s(o)),s(s(s(o)))) ; AE, 9
Add(s(o),s(s(o)),s(s(s(o)))) ; ->E, 10, 8
~Add(s(o),s(s(o)),s(s(s(o)))) ; AE, 3
F ; FI, 11, 12
```
:::
::::

:::: {.ex #ex-5-10-d .extra teste="Q4"}
**5.10 (d)** --- Usar simetria e transitividade

**Ficha 5.10.** Dado o programa $P$ e o objetivo $G$: (1) escreve cada fórmula sem notação clausal; (2) mostra em dedução natural que $P\cup\{G\}\vdash\mathbf{F}$.

$P$: $P(a,b)\leftarrow$; $\;P(c,b)\leftarrow$; $\;P(x,z)\leftarrow P(x,y),P(y,z)$; $\;P(x,y)\leftarrow P(y,x)$.

$G$: $\leftarrow P(a,c)$

**Lê antes:** {{ler:Aulas 20-21/Cláusulas de Horn}}, {{ler:Aula 14/Quantificador universal}}

::: {.sol}
**Como pensar:** vira $P(c,b)$ para $P(b,c)$; depois transitividade com $P(a,b)$.

**(1)** $P(a,b)$, $P(c,b)$, $\forall x\forall y\forall z\,((P(x,y)\land P(y,z))\to P(x,z))$, $\forall x\forall y\,(P(y,x)\to P(x,y))$, $\neg P(a,c)$.

**(2)**

```{.fitch seq="P(a,b), P(c,b), forall x forall y forall z ((P(x,y) /\ P(y,z)) -> P(x,z)), forall x forall y (P(y,x) -> P(x,y)), ~P(a,c) |- F"}
P(a,b)
P(c,b)
forall x forall y forall z ((P(x,y) /\ P(y,z)) -> P(x,z))
forall x forall y (P(y,x) -> P(x,y))
~P(a,c)
---
forall y (P(y,b) -> P(b,y)) ; AE, 4
P(c,b) -> P(b,c) ; AE, 6
P(b,c) ; ->E, 7, 2
forall y forall z ((P(a,y) /\ P(y,z)) -> P(a,z)) ; AE, 3
forall z ((P(a,b) /\ P(b,z)) -> P(a,z)) ; AE, 9
(P(a,b) /\ P(b,c)) -> P(a,c) ; AE, 10
P(a,b) /\ P(b,c) ; &I, 1, 8
P(a,c) ; ->E, 11, 12
F ; FI, 13, 5
```
:::
::::

:::: {.ex #ex-5-14 .essencial teste="Q6b"}
**5.14** --- Existe $x$? Responde com SLD

**Ficha 5.14.** Seja $P$:

$$\begin{aligned}&\mathit{Max}(x,y,x)\leftarrow\mathit{Leq}(y,x)\qquad \mathit{Max}(y,x,x)\leftarrow\mathit{Leq}(y,x)\\ &\mathit{Leq}(0,x)\leftarrow\qquad \mathit{Leq}(s(x),s(y))\leftarrow\mathit{Leq}(x,y)\end{aligned}$$

Verifica se $P\models\exists x\,\mathit{Max}(s(x),x,s(x))$.

**Lê antes:** {{ler:Aulas 20-21/Resolução SLD}}, {{ler:Aulas 22-23/Correção e completude da resolução SLD}}

::: {.sol}
**Como pensar:** $P\models\exists x\,\beta$ sse $P\cup\{\leftarrow\beta\}$ é insatisfazível. Basta uma refutação SLD.

```
← Max(s(x), x, s(x))
│  C1: Max(x1, y1, x1) ← Leq(y1, x1)
│  θ1 = [s(x)/x1, x/y1]
↓
← Leq(x, s(x))
│  C3: Leq(0, x2) ←
│  θ2 = [0/x, s(0)/x2]
↓
[ ]
```

**Sim.** Há refutação SLD, logo (correção) $P\models\exists x\,\mathit{Max}(s(x),x,s(x))$. A resposta calculada é $[0/x]$: $P\models\mathit{Max}(s(0),0,s(0))$.

A 2.ª cláusula não serve: unificar $\mathit{Max}(y_1,x_1,x_1)$ com a meta dá $y_1=s(x)$, $x_1=x$ e $x_1=s(x)$: *occurs check*.
:::
::::

:::: {.ex #ex-5-16-a .essencial teste="Q6b"}
**5.16 (a)** --- Subtrair com Add

**Ficha 5.16.** $P$: $\mathit{Add}(x,0,x)\leftarrow$; $\;\mathit{Add}(x,s(y),s(z))\leftarrow\mathit{Add}(x,y,z)$. $\;G$: $\leftarrow\mathit{Add}(s(0),x,s(s(y)))$.

Escreve as fórmulas sem notação clausal e calcula uma refutação SLD, com as substituições e a resposta calculada.

**Lê antes:** {{ler:Aulas 20-21/Resolução SLD}}, {{ler:Aulas 20-21/Árvore SLD}}

::: {.sol}
**Fórmulas:** $\forall x\,\mathit{Add}(x,0,x)$; $\forall x\forall y\forall z\,(\mathit{Add}(x,y,z)\to\mathit{Add}(x,s(y),s(z)))$; $\forall x\forall y\,\neg\mathit{Add}(s(0),x,s(s(y)))$.

**Como pensar:** o facto não serve logo (pedia $0=s(y)$). Usa a regra.

```
← Add(s(0), x, s(s(y)))
│  C2: Add(x1, s(y1), s(z1)) ← Add(x1, y1, z1)
│  θ1 = [s(0)/x1, s(y1)/x, s(y)/z1]
↓
← Add(s(0), y1, s(y))
│  C1: Add(x2, 0, x2) ←
│  θ2 = [s(0)/x2, 0/y1, 0/y]
↓
[ ]
```

**Resposta calculada:** $\theta_1\theta_2$ restrita a $\{x,y\}$: $[s(0)/x,\ 0/y]$. Ou seja $1+1=2$.

**Erro típico:** responder $s(y_1)/x$. Falta aplicar $\theta_2$.
:::
::::

:::: {.ex #ex-5-16-d .extra teste="Q6b"}
**5.16 (d)** --- Pertencer a uma lista

**Ficha 5.16.** $P$: $\mathit{Member}(x,\mathit{cons}(x,y))\leftarrow$; $\;\mathit{Member}(x,\mathit{cons}(y,z))\leftarrow\mathit{Member}(x,z)$. $\;G$: $\leftarrow\mathit{Member}(x,\mathit{cons}(y,\mathit{cons}(x,z)))$.

Escreve as fórmulas e calcula uma refutação SLD com a resposta calculada.

**Lê antes:** {{ler:Aulas 20-21/Resolução SLD}}

::: {.sol}
**Fórmulas:** $\forall x\forall y\,\mathit{Member}(x,\mathit{cons}(x,y))$; $\forall x\forall y\forall z\,(\mathit{Member}(x,z)\to\mathit{Member}(x,\mathit{cons}(y,z)))$; $\forall x\forall y\forall z\,\neg\mathit{Member}(x,\mathit{cons}(y,\mathit{cons}(x,z)))$.

```
← Member(x, cons(y, cons(x, z)))
│  C1: Member(x1, cons(x1, y1)) ←
│  θ1 = [y/x1, y/x, cons(y, z)/y1]
↓
[ ]
```

**Resposta calculada:** $[y/x]$ (ou $[x/y]$, a menos de renomeação).

Usando antes C2 chega-se a outra refutação, com a resposta identidade.
:::
::::

:::: {.ex #ex-5-15 .essencial teste="Q6b"}
**5.15** --- Simetria e transitividade

**Ficha 5.15.** $P$: $P(a,b)\leftarrow$; $\;P(x,z)\leftarrow P(x,y),P(y,z)$; $\;P(x,y)\leftarrow P(y,x)$. $\;G$: $\leftarrow P(x,x)$.

Calcula uma refutação SLD de $P\cup\{G\}$ e a resposta.

**Lê antes:** {{ler:Aulas 20-21/Resolução SLD}}, {{ler:Aulas 20-21/Árvore SLD}}

::: {.sol}
**Como pensar:** de $P(a,b)$ e simetria sai $P(b,a)$; por transitividade $P(a,a)$.

```
← P(x, x)
│  C2: P(x1, z1) ← P(x1, y1), P(y1, z1)
│  θ1 = [x/x1, x/z1]
↓
← P(x, y1), P(y1, x)
│  C1: P(a, b) ←
│  θ2 = [a/x, b/y1]
↓
← P(b, a)
│  C3: P(x2, y2) ← P(y2, x2)
│  θ3 = [b/x2, a/y2]
↓
← P(a, b)
│  C1: P(a, b) ←
│  θ4 = ι
↓
[ ]
```

**Resposta calculada:** $\theta_1\theta_2\theta_3\theta_4$ restrita a $x$: $[a/x]$.

**Erro típico:** esperar que o Prolog a encontre: com esta ordem de cláusulas pode ficar em ciclo. No papel escolhes a cláusula.
:::
::::

:::: {.ex #ex-5-16-b .essencial teste="Q6b"}
**5.16 (b)** --- Lista de um certo tamanho

**Ficha 5.16.** $P$: $\mathit{Length}(\mathit{nil},0)\leftarrow$; $\;\mathit{Length}(\mathit{cons}(x,y),s(z))\leftarrow\mathit{Length}(y,z)$. $\;G$: $\leftarrow\mathit{Length}(x,s(s(y)))$.

Escreve as fórmulas e calcula uma refutação SLD com a resposta calculada. (A folha escreve "Lenght" na 2.ª cláusula; é gralha, é o mesmo predicado.)

**Lê antes:** {{ler:Aulas 20-21/Resolução SLD}}, {{ler:Aulas 20-21/Árvore SLD}}

::: {.sol}
**Fórmulas:** $\mathit{Length}(\mathit{nil},0)$; $\forall x\forall y\forall z\,(\mathit{Length}(y,z)\to\mathit{Length}(\mathit{cons}(x,y),s(z)))$; $\forall x\forall y\,\neg\mathit{Length}(x,s(s(y)))$.

**Como pensar:** cada passo da regra põe um elemento na lista. Renomeia de novo em cada uso.

```
← Length(x, s(s(y)))
│  C2: Length(cons(x1, y1), s(z1)) ← Length(y1, z1)
│  θ1 = [cons(x1, y1)/x, s(y)/z1]
↓
← Length(y1, s(y))
│  C2: Length(cons(x2, y2), s(z2)) ← Length(y2, z2)
│  θ2 = [cons(x2, y2)/y1, y/z2]
↓
← Length(y2, y)
│  C1: Length(nil, 0) ←
│  θ3 = [nil/y2, 0/y]
↓
[ ]
```

**Resposta calculada:** $[\mathit{cons}(x_1,\mathit{cons}(x_2,\mathit{nil}))/x,\ 0/y]$: uma lista qualquer com 2 elementos.
:::
::::

:::: {.ex #ex-5-16-f .essencial teste="Q6b"}
**5.16 (f)** --- Dois literais no corpo

**Ficha 5.16.** $P$: $P(s(x),y)\leftarrow I(y,z),P(x,z)$; $\;P(\mathit{nil},y)\leftarrow \mathit{Fi}(y)$; $\;I(a,b)\leftarrow$; $\;I(b,c)\leftarrow$; $\;I(c,b)\leftarrow$; $\;\mathit{Fi}(b)\leftarrow$. $\;G$: $\leftarrow P(s(x),a)$.

Escreve as fórmulas e calcula uma refutação SLD com a resposta calculada.

**Lê antes:** {{ler:Aulas 20-21/Resolução SLD}}, {{ler:Aulas 20-21/Árvore SLD}}

::: {.sol}
**Fórmulas:** $\forall x\forall y\forall z\,((I(y,z)\land P(x,z))\to P(s(x),y))$; $\forall y\,(\mathit{Fi}(y)\to P(\mathit{nil},y))$; $I(a,b)$; $I(b,c)$; $I(c,b)$; $\mathit{Fi}(b)$; $\forall x\,\neg P(s(x),a)$.

**Como pensar:** é um autómato: $I$ são as transições e $\mathit{Fi}$ os estados finais. Resolve sempre o literal da esquerda.

```
← P(s(x), a)
│  C1: P(s(x1), y1) ← I(y1, z1), P(x1, z1)
│  θ1 = [x/x1, a/y1]
↓
← I(a, z1), P(x, z1)
│  C3: I(a, b) ←
│  θ2 = [b/z1]
↓
← P(x, b)
│  C2: P(nil, y2) ← Fi(y2)
│  θ3 = [nil/x, b/y2]
↓
← Fi(b)
│  C6: Fi(b) ←
│  θ4 = ι
↓
[ ]
```

**Resposta calculada:** $[\mathit{nil}/x]$.
:::
::::

:::: {.ex #ex-5-16-g .extra teste="Q6b"}
**5.16 (g)** --- Termos com várias camadas

**Ficha 5.16.** $P$: $O(r(x))\leftarrow P(x)$; $\;P(0)\leftarrow$; $\;P(r(r(x)))\leftarrow P(x)$. $\;G$: $\leftarrow O(r(r(r(x))))$.

Escreve as fórmulas e calcula uma refutação SLD com a resposta calculada.

**Lê antes:** {{ler:Aulas 20-21/Resolução SLD}}

::: {.sol}
**Fórmulas:** $\forall x\,(P(x)\to O(r(x)))$; $P(0)$; $\forall x\,(P(x)\to P(r(r(x))))$; $\forall x\,\neg O(r(r(r(x))))$.

```
← O(r(r(r(x))))
│  C1: O(r(x1)) ← P(x1)
│  θ1 = [r(r(x))/x1]
↓
← P(r(r(x)))
│  C3: P(r(r(x2))) ← P(x2)
│  θ2 = [x/x2]
↓
← P(x)
│  C2: P(0) ←
│  θ3 = [0/x]
↓
[ ]
```

**Resposta calculada:** $[0/x]$. Em $\leftarrow P(x)$ também dava C3: há infinitas respostas ($rr0$, $rrrr0$, ...), num ramo cada uma.
:::
::::

:::: {.ex #ex-5-16-c .extra teste="Q6b"}
**5.16 (c)** --- Concatenar listas

**Ficha 5.16.** $P$: $\mathit{Append}(\mathit{cons}(x,r),l,\mathit{cons}(x,t))\leftarrow\mathit{Append}(r,l,t)$; $\;\mathit{Append}(\mathit{nil},l,l)\leftarrow$. $\;G$: $\leftarrow\mathit{Append}(\mathit{cons}(x,\mathit{nil}),\mathit{cons}(x,\mathit{nil}),y)$.

Escreve as fórmulas e calcula uma refutação SLD com a resposta calculada.

**Lê antes:** {{ler:Aulas 20-21/Resolução SLD}}

::: {.sol}
**Fórmulas:** $\forall x\forall r\forall l\forall t\,(\mathit{Append}(r,l,t)\to\mathit{Append}(\mathit{cons}(x,r),l,\mathit{cons}(x,t)))$; $\forall l\,\mathit{Append}(\mathit{nil},l,l)$; $\forall x\forall y\,\neg\mathit{Append}(\mathit{cons}(x,\mathit{nil}),\mathit{cons}(x,\mathit{nil}),y)$.

```
← Append(cons(x, nil), cons(x, nil), y)
│  C1: Append(cons(x1, r1), l1, cons(x1, t1)) ← Append(r1, l1, t1)
│  θ1 = [x/x1, nil/r1, cons(x, nil)/l1, cons(x, t1)/y]
↓
← Append(nil, cons(x, nil), t1)
│  C2: Append(nil, l2, l2) ←
│  θ2 = [cons(x, nil)/l2, cons(x, nil)/t1]
↓
[ ]
```

**Resposta calculada:** $[\mathit{cons}(x,\mathit{cons}(x,\mathit{nil}))/y]$.
:::
::::

# 7/1 Herbrand e operador TP

::: {.guia}
**Não saiu no Teste 125.** É matéria das Aulas 22-23, por isso treina o básico.

1. **Universo** $U_P$: os termos fechados (se não há constantes, junta $c$).
2. **Base** $B_P$: os átomos fechados.
3. $T_P(I)$: cabeças das instâncias fechadas cujo corpo está todo em $I$.
4. $T_P\uparrow0=\emptyset$, $T_P\uparrow(n+1)=T_P(T_P\uparrow n)$. A união de todos é o **modelo mínimo** $M_P$.
5. Resposta **correta**: $P\models\forall(\ldots)\theta$. Resposta **calculada**: a que sai da refutação SLD.

**Lê antes:** {{ler:Aulas 22-23/Estruturas de Herbrand}}, {{ler:Aulas 22-23/Modelo mínimo de Herbrand}}, {{ler:Aulas 22-23/Operador TP}}, {{ler:Aulas 22-23/Resposta correta e resposta calculada}}, {{ler:Aulas 22-23/Correção e completude da resolução SLD}}
:::

:::: {.ex #ex-a22-herbrand .extra}
**Slide 9** --- Satisfazível sem modelo de Herbrand

**Aulas 22-23.** Mostra que $\{P(c),\ \exists x\,\neg P(x)\}$, com $\mathcal F_0=\{c\}$ e $\mathcal R_1=\{P\}$, é satisfazível mas não tem modelo de Herbrand. Porque não contradiz o teorema de Herbrand?

**Lê antes:** {{ler:Aulas 22-23/Estruturas de Herbrand}}

::: {.sol}
**Satisfazível:** $A=\{0,1\}$, $c^{\mathcal A}=0$, $P^{\mathcal A}=\{0\}$. Então $\mathcal{A}\models P(c)$ e, como $1\notin P^{\mathcal A}$, $\mathcal{A}\models\exists x\,\neg P(x)$.

**Sem modelo de Herbrand:** o universo é $\{c\}$. Só há duas estruturas: $P=\emptyset$ (falha $P(c)$) e $P=\{c\}$ (falha $\exists x\,\neg P(x)$).

**Não contradiz:** o teorema é sobre **cláusulas** (universais). $\exists x\,\neg P(x)$ não é uma cláusula. Skolemizada, $\neg P(d)$, o universo passa a $\{c,d\}$ e já há modelo: $P=\{c\}$.
:::
::::

:::: {.ex #ex-a22-universo .essencial}
**Slide 14** --- Universo, base e uma estrutura

**Aulas 22-23.** $P$: $\;p(x)\leftarrow q(f(x),g(x))$; $\;r(x)\leftarrow$. (a) Dá $U_P$ e $B_P$. (b) A estrutura de Herbrand com $p=r=\{c,f(c),g(c)\}$ e $q=\emptyset$ é modelo de $P$? (c) Dá $M_P$.

**Lê antes:** {{ler:Aulas 22-23/Estruturas de Herbrand}}, {{ler:Aulas 22-23/Modelo mínimo de Herbrand}}

::: {.sol}
**(a)** Não há constantes: junta-se $c$. $U_P=\{c,f(c),g(c),f(f(c)),f(g(c)),g(f(c)),\dots\}$.
$B_P=\{p(t),\ r(t),\ q(t,t')\mid t,t'\in U_P\}$.

**(b)** $I=\{p(c),p(f(c)),p(g(c)),r(c),r(f(c)),r(g(c))\}$. **Não é modelo:** $r(f(f(c)))\leftarrow$ é instância fechada de $r(x)\leftarrow$ e $r(f(f(c)))\notin I$.

**(c)** $T_P\uparrow1=\{r(t)\mid t\in U_P\}$. Como não há átomos $q$, a regra de $p$ nunca dispara: $T_P\uparrow2=T_P\uparrow1$. Logo $M_P=\{r(t)\mid t\in U_P\}$.
:::
::::

:::: {.ex #ex-a22-tp1 .essencial}
**Slide 16** --- Aplicar $T_P$ uma vez

**Aulas 22-23.** $P$: $\;S(f(x))\leftarrow P(x,y),Q(y)$; $\;P(a,g(a))\leftarrow$; $\;P(b,g(b))\leftarrow$; $\;P(g(x),x)\leftarrow Q(x)$; $\;Q(a)\leftarrow$; $\;Q(c)\leftarrow$. Calcula $T_P(I)$ para $I=\{P(a,b),Q(b)\}$.

**Lê antes:** {{ler:Aulas 22-23/Operador TP}}

::: {.sol}
**Como pensar:** factos entram sempre. Nas regras, o corpo tem de estar em $I$.

- Factos: $P(a,g(a))$, $P(b,g(b))$, $Q(a)$, $Q(c)$.
- $P(g(x),x)\leftarrow Q(x)$: $Q(b)\in I$, com $x=b$: $P(g(b),b)$.
- $S(f(x))\leftarrow P(x,y),Q(y)$: $P(a,b),Q(b)\in I$: $S(f(a))$.

$$T_P(I)=\{P(a,g(a)),P(b,g(b)),Q(a),Q(c),P(g(b),b),S(f(a))\}$$

**Erro típico:** juntar $I$ ao resultado. $P(a,b)$ e $Q(b)$ **não** estão em $T_P(I)$.
:::
::::

:::: {.ex #ex-a22-tpn .essencial}
**Slide 17** --- Iterar até ao ponto fixo

**Aulas 22-23.** $P$: $\;S(f(x))\leftarrow P(x,y),Q(y)$; $\;P(a,g(a))\leftarrow$; $\;P(b,g(b))\leftarrow$; $\;P(g(x),x)\leftarrow Q(x)$; $\;Q(a)\leftarrow$; $\;Q(c)\leftarrow$. Calcula $T_P\uparrow n$ até estabilizar e dá $M_P$.

**Lê antes:** {{ler:Aulas 22-23/Operador TP}}, {{ler:Aulas 22-23/Modelo mínimo de Herbrand}}

::: {.sol}
- $T_P\uparrow0=\emptyset$
- $T_P\uparrow1=\{Q(a),Q(c),P(a,g(a)),P(b,g(b))\}$ (só factos).
- $T_P\uparrow2=T_P\uparrow1\cup\{P(g(a),a),P(g(c),c)\}$. $S$ ainda não: não há $Q(g(a))$ nem $Q(g(b))$.
- $T_P\uparrow3=T_P\uparrow2\cup\{S(f(g(a))),S(f(g(c)))\}$: de $P(g(a),a),Q(a)$ e $P(g(c),c),Q(c)$.
- $T_P\uparrow4=T_P\uparrow3$. Ponto fixo.

$$M_P=\{Q(a),Q(c),P(a,g(a)),P(b,g(b)),P(g(a),a),P(g(c),c),S(f(g(a))),S(f(g(c)))\}$$
:::
::::

:::: {.ex #ex-a22-tp-par .extra}
**Treino** --- $M_P$ infinito (programa da 5.16 g)

**Programa da ficha 5.16 (g):** $O(r(x))\leftarrow P(x)$; $\;P(0)\leftarrow$; $\;P(r(r(x)))\leftarrow P(x)$. Calcula $T_P\uparrow1,2,3$ e o modelo mínimo $M_P$.

**Lê antes:** {{ler:Aulas 22-23/Operador TP}}, {{ler:Aulas 22-23/Modelo mínimo de Herbrand}}

::: {.sol}
- $T_P\uparrow1=\{P(0)\}$
- $T_P\uparrow2=\{P(0),\ O(r(0)),\ P(r(r(0)))\}$
- $T_P\uparrow3=T_P\uparrow2\cup\{O(r^3(0)),\ P(r^4(0))\}$

$$M_P=\{P(r^{2n}(0))\mid n\ge0\}\cup\{O(r^{2n+1}(0))\mid n\ge0\}$$

Liga à SLD: $O(r^3(0))\in M_P$, e a refutação de $\leftarrow O(r(r(r(x))))$ dá $[0/x]$.
:::
::::

:::: {.ex #ex-a22-resposta .essencial}
**Slide 21** --- Resposta, correta ou não

**Aulas 22-23.** $P$: $\mathit{Double}(0,0)\leftarrow$; $\;\mathit{Double}(s(x),s(s(y)))\leftarrow\mathit{Double}(x,y)$. $G$: $\leftarrow\mathit{Double}(x,s(y))$. Diz se são respostas corretas: (a) $[s(0)/x]$; (b) $[s(0)/x,\ s(0)/y]$; (c) $[s(z)/x,\ s(z)/y]$.

**Lê antes:** {{ler:Aulas 22-23/Resposta correta e resposta calculada}}, {{ler:Aulas 22-23/Modelo mínimo de Herbrand}}

::: {.sol}
$M_P=\{\mathit{Double}(s^n(0),s^{2n}(0))\mid n\ge0\}$. $\theta$ é correta sse $P\models\forall\,(\mathit{Double}(x,s(y))\theta)$.

**(a) Não.** Fica $\forall y\,\mathit{Double}(s(0),s(y))$. Para $y=0$: $\mathit{Double}(s(0),s(0))\notin M_P$. (É uma *resposta*, mas não é correta.)

**(b) Sim.** $\mathit{Double}(s(0),s(s(0)))\in M_P$ ($n=1$).

**(c) Não.** Fica $\forall z\,\mathit{Double}(s(z),s(s(z)))$. Para $z=s(0)$: $\mathit{Double}(s^2(0),s^3(0))\notin M_P$.
:::
::::
