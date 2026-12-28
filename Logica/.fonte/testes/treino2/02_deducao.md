# 30/12 Completar e verificar deduções

::: {.guia}
**O que sai.** Q2 do Teste 125 (4 valores): duas deduções com buracos. Ou falta a regra (com as linhas citadas), ou falta a fórmula.

1. Lê primeiro a conclusão e as premissas. Marca as caixas e as variáveis novas.
2. Falta a **regra**: olha para o conectivo principal. Se a linha é maior do que as que usa, é uma introdução (I). Se é menor, é uma eliminação (E).
3. Falta a **fórmula**: aplica a regra citada às linhas citadas.
4. Uma caixa fechada cita-se inteira (`2-7`), nunca uma linha de dentro.
5. $\exists$E: caixa com $v$ nova; a última linha não pode ter $v$. $\forall$I: caixa com $v$ nova que acaba em $\phi[v/x]$.
6. $=$I não cita linhas. $=$E cita a igualdade e a fórmula onde se troca.

**Lê antes:** {{ler:Aulas 5-7/As regras todas}}, {{ler:Aula 14/Quantificador universal}}, {{ler:Aula 14/Quantificador existencial}}
:::

:::: {.ex #ex-4-1-a .essencial teste="Q2"}
**4.1 (a)** --- dedução válida ou não (disjunção)

Indicate whether the following deductions are valid. If so, indicate the rules used in each step. If not valid, indicate which step it is not correct and if there is a correct deduction with the same premises and conclusion.

*(Aqui treinas só a dedução (a).)*

**(a)**

```{.fitch .nocheck}
forall x (P(x) \/ Q(x))
---
|> [u] P(u) \/ Q(u)
|  P(u)
forall x P(x)
forall x P(x) \/ forall x Q(x)
```

*Tens de entregar:* "válida", com a regra e as linhas de cada passo; ou "não válida", com o passo errado e o motivo, e ainda se existe outra dedução correta (escreve-a) ou não (dá uma estrutura que o prove).

**Lê antes:** {{ler:Aula 14/Quantificador universal}}, {{ler:Aulas 16-17/Correção (integridade) de DN}}

::: {.sol}
**(a)**

**Passo 1: procurar a regra de cada linha.**

- Linha 2: $\forall$E sobre a 1, com $u$ no lugar de $x$. Certa.
- Linha 3: tira $P(u)$ de $P(u)\lor Q(u)$. **Errada:** saber "um ou outro" não diz qual. A $\lor$E pede duas subdeduções, uma a partir de $P(u)$ e outra a partir de $Q(u)$, com a mesma conclusão.
- Linha 4 ($\forall$I, 2--3) e linha 5 ($\lor$I, 4): a regra está bem usada, mas dependem da linha 3.

**Passo 2: há outra dedução correta?** Pela correção, se houvesse, a conclusão seria verdadeira em todas as estruturas onde a premissa é verdadeira. Procura uma estrutura com a premissa verdadeira e a conclusão falsa. Serve a da 3.11 (a): 1 só tem $P$ e 2 só tem $Q$.

::: {.guia}
**Escreves no teste:** Não é válida. O passo 3 está errado: nenhuma regra deduz $P(u)$ de $P(u)\lor Q(u)$.

Também não existe outra dedução correta. Seja $\mathcal{A}=(\{1,2\},\cdot^{\mathcal{A}})$ com $P^{\mathcal{A}}=\{1\}$, $Q^{\mathcal{A}}=\{2\}$, e $s$ qualquer.

- Para todo $a\in\{1,2\}$, $a\in P^{\mathcal{A}}$ ou $a\in Q^{\mathcal{A}}$. Logo $\mathcal{A}\models_s\forall x\,(P(x)\lor Q(x))$.
- $2\notin P^{\mathcal{A}}$, logo $\mathcal{A}\not\models_s\forall x\,P(x)$. $1\notin Q^{\mathcal{A}}$, logo $\mathcal{A}\not\models_s\forall x\,Q(x)$. Logo $\mathcal{A}\not\models_s\forall x\,P(x)\lor\forall x\,Q(x)$.

Assim $\forall x\,(P(x)\lor Q(x))\not\models\forall x\,P(x)\lor\forall x\,Q(x)$. Pela correção, $\forall x\,(P(x)\lor Q(x))\not\vdash\forall x\,P(x)\lor\forall x\,Q(x)$.
:::
:::
::::

:::: {.ex #ex-4-1-b .essencial teste="Q2"}
**4.1 (b)** --- dedução válida ou não (sair da caixa)

Esta dedução é válida? Se não, diz que passo falha e corrige-a.

```{.fitch .nocheck}
forall x (P(x) -> Q(x))
exists x P(x)
---
|> [v] P(v)
|  P(v) -> Q(v)
|  Q(v)
exists x Q(x)
```

**Lê antes:** {{ler:Aula 14/Quantificador existencial}}, {{ler:Aulas 16-17/Correção (integridade) de DN}}

::: {.sol}
**Como pensar.** A caixa de $v$ acaba em $Q(v)$, que ainda fala de $v$. O $\exists$I tem de ficar lá dentro.

**Não é válida.** A **linha 6** não se justifica: a linha 5 está dentro da caixa, por isso um $\exists$I cá fora não a pode citar; e um $\exists$E exige que a caixa acabe na própria $\exists x\,Q(x)$.

**Há uma dedução correta:**

```{.fitch seq="forall x (P(x) -> Q(x)), exists x P(x) |- exists x Q(x)"}
forall x (P(x) -> Q(x))
exists x P(x)
---
|> [v] P(v)
|  P(v) -> Q(v) ; AE, 1
|  Q(v) ; ->E, 4, 3
|  exists x Q(x) ; EI, 5
exists x Q(x) ; EE, 2, 3-6
```

**Erro típico.** Fechar a caixa de $\exists$E numa fórmula que ainda tem $v$.
:::
::::

:::: {.ex #ex-4-1-c .essencial teste="Q2"}
**4.1 (c)** --- dedução válida ou não (variável nova)

Esta dedução é válida? Se não, há uma dedução correta?

```{.fitch .nocheck}
exists x P(x)
---
|> [u] P(u)
forall x P(x)
```

**Lê antes:** {{ler:Aula 14/Quantificador universal}}, {{ler:Aula 14/Quantificador existencial}}, {{ler:Aulas 16-17/Correção (integridade) de DN}}

::: {.sol}
**Como pensar.** De «existe um» não se passa a «todos».

**Não é válida.** A caixa abre com a hipótese $P(u)$: é uma caixa de $\exists$E. A linha 3 tenta usá-la como um $\forall$I, mas numa caixa de $\forall$I não há hipótese sobre $u$.

**Não há dedução correta.** Seja $\mathcal{A}=(\{1,2\},\cdot^{\mathcal{A}})$ com $P^{\mathcal{A}}=\{1\}$. Então $\mathcal{A}\models_s\exists x\,P(x)$ (testemunha $1$) e $\mathcal{A}\not\models_s\forall x\,P(x)$ (porque $2\notin P^{\mathcal{A}}$). Logo $\exists x\,P(x)\not\models\forall x\,P(x)$ e, pela correção, $\exists x\,P(x)\not\vdash\forall x\,P(x)$.
:::
::::

# 31/12 Completar deduções com lacunas

:::: {.ex #ex-q2-lac-a .essencial teste="Q2"}
**Lacunas A** --- buracos: instanciar e dar testemunha

Completa a dedução: cada `?` é uma regra (com as linhas) ou uma fórmula.

```{.fitch .nocheck}
forall x (P(x) -> Q(x))
P(a)
---
P(a) -> Q(a) ; ?
? ; ->E, 3, 2
exists x Q(x) ; ?
```

**Lê antes:** {{ler:Aula 14/Quantificador universal}}, {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**Como pensar.** A linha 3 é a 1 sem o $\forall$. A linha 5 ganha um $\exists$.

Linha 3: $\forall$E, 1. Linha 4: $Q(a)$. Linha 5: $\exists$I, 4.

```{.fitch seq="forall x (P(x) -> Q(x)), P(a) |- exists x Q(x)"}
forall x (P(x) -> Q(x))
P(a)
---
P(a) -> Q(a) ; AE, 1
Q(a) ; ->E, 3, 2
exists x Q(x) ; EI, 4
```
:::
::::

:::: {.ex #ex-q2-lac-b .essencial teste="Q2"}
**Lacunas B** --- buracos: eliminação do existencial

Completa a dedução: cada `?` é uma regra (com as linhas) ou uma fórmula.

```{.fitch .nocheck}
exists x (P(x) /\ R(x))
forall x (P(x) -> Q(x))
---
|> [v] ?
|  P(v) ; ?
|  P(v) -> Q(v) ; AE, 2
|  Q(v) ; ?
|  R(v) ; &E, 3
|  ? ; &I, 6, 7
|  exists x (Q(x) /\ R(x)) ; EI, 8
exists x (Q(x) /\ R(x)) ; ?
```

**Lê antes:** {{ler:Aula 14/Quantificador existencial}}, {{ler:Aulas 5-7/As regras todas}}

::: {.sol}
**Como pensar.** A caixa de $v$ é de $\exists$E: a hipótese é o corpo da linha 1 com $v$. A última linha cita 1 e a caixa toda.

Linha 3: $P(v)\land R(v)$. Linha 4: $\land$E, 3. Linha 6: $\to$E, 5, 4. Linha 8: $Q(v)\land R(v)$. Linha 10: $\exists$E, 1, 3--9.

```{.fitch seq="exists x (P(x) /\ R(x)), forall x (P(x) -> Q(x)) |- exists x (Q(x) /\ R(x))"}
exists x (P(x) /\ R(x))
forall x (P(x) -> Q(x))
---
|> [v] P(v) /\ R(v)
|  P(v) ; &E, 3
|  P(v) -> Q(v) ; AE, 2
|  Q(v) ; ->E, 5, 4
|  R(v) ; &E, 3
|  Q(v) /\ R(v) ; &I, 6, 7
|  exists x (Q(x) /\ R(x)) ; EI, 8
exists x (Q(x) /\ R(x)) ; EE, 1, 3-9
```

**Erro típico.** Escrever $\exists$E, 1, 9. Cita-se a caixa inteira, 3--9.
:::
::::

:::: {.ex #ex-q2-lac-c .essencial teste="Q2"}
**Lacunas C** --- buracos: igualdade

Completa a dedução. Cada `?` é uma regra (com as linhas que usa) ou uma fórmula.

```{.fitch .nocheck}
P(b)
---
|> [v]
||> v = b
||  v = v ; ?
||  ? ; =E, 2, 3
||  P(v) ; ?
|  v = b -> P(v) ; ?
forall x (x = b -> P(x)) ; ?
```

*Tens de entregar:* a regra das linhas 3, 5, 6 e 7 e a fórmula da linha 4.

**Lê antes:** {{ler:Aula 14/Igualdade}}, {{ler:Aula 14/Quantificador universal}}

::: {.sol}
**Passo 1: linha 3.** $v=v$ não vem de nenhuma linha: um termo é sempre igual a si próprio. É $=$I, sem linhas citadas.

**Passo 2: linhas 4 e 5, lidas de baixo para cima.** A linha 5 é $P(v)$ e a premissa é $P(b)$: é preciso trocar $b$ por $v$. A regra $=$E troca o lado **esquerdo** da igualdade pelo direito, logo precisa de $b=v$. A linha 2 é ao contrário ($v=b$). Então a linha 4 tem de ser $b=v$.

Confirma a linha 4: com $v=b$ (linha 2), troca o primeiro $v$ de $v=v$ (linha 3) por $b$. Dá $b=v$.

**Passo 3: linha 5.** Com $b=v$ (linha 4), troca $b$ por $v$ em $P(b)$ (linha 1): $=$E, 4, 1.

**Passo 4: fechar as caixas.** A linha 6 é uma implicação: fecha a hipótese $v=b$, com $\to$I, 2--5. A linha 7 é um $\forall$: fecha a caixa de $v$, que vai da linha 2 à 6, com $\forall$I, 2--6.

::: {.guia}
**Escreves no teste:** o que faltava nas linhas 3 a 7.

```{.fitch seq="P(b) |- forall x (x = b -> P(x))"}
P(b)
---
|> [v]
||> v = b
||  v = v ; =I
||  b = v ; =E, 2, 3
||  P(v) ; =E, 4, 1
|  v = b -> P(v) ; ->I, 2-5
forall x (x = b -> P(x)) ; AI, 2-6
```
:::
:::
::::

:::: {.ex #ex-q2-lac-d .essencial teste="Q2"}
**Lacunas D** --- buracos: negação e existencial

Completa a dedução: cada `?` é uma regra (com as linhas) ou uma fórmula.

```{.fitch .nocheck}
~exists x P(x)
---
|> [v]
||> P(v)
||  ? ; EI, 2
||  F ; ?
|  ~P(v) ; ?
forall x ~P(x) ; ?
```

**Lê antes:** {{ler:Aula 14/Quantificador universal}}, {{ler:Aula 14/Equivalência dedutiva}}

::: {.sol}
**Como pensar.** Queres $\neg P(v)$: supõe $P(v)$ e chega a $\mathbf{F}$.

Linha 3: $\exists x\,P(x)$. Linha 4: $\mathbf{F}$I, 3, 1. Linha 5: $\neg$I, 2--4. Linha 6: $\forall$I, 2--5.

```{.fitch seq="~exists x P(x) |- forall x ~P(x)"}
~exists x P(x)
---
|> [v]
||> P(v)
||  exists x P(x) ; EI, 2
||  F ; FI, 3, 1
|  ~P(v) ; ~I, 2-4
forall x ~P(x) ; AI, 2-5
```
:::
::::

:::: {.ex #ex-q2-lac-e .essencial teste="Q2"}
**Lacunas E** --- buracos: a sério, como no teste

Completa a dedução. Cada `?` é uma regra (com as linhas que usa) ou uma fórmula.

```{.fitch .nocheck}
forall x (Q(x) -> R(x))
---
|> exists w (Q(w) /\ ~R(w))
||> [v] ?
||  Q(v) ; &E, 3
||  Q(v) -> R(v) ; ?
||  ? ; ->E, 5, 4
||  ~R(v) ; ?
||  F ; ?
|  F ; ?
~exists w (Q(w) /\ ~R(w)) ; ?
```

*Tens de entregar:* as fórmulas das linhas 3 e 6 e a regra das linhas 5, 7, 8, 9 e 10.

**Lê antes:** {{ler:Aula 14/Quantificador existencial}}, {{ler:Aulas 5-7/As regras todas}}, {{ler:Aulas 5-7/Estratégias}}

::: {.sol}
**Passo 1: linha 3.** Abre uma caixa com a variável nova $v$ logo a seguir a um $\exists w$: é o início de um $\exists$E. A hipótese é o corpo do $\exists$ com $v$ no lugar de $w$: $Q(v)\land\neg R(v)$.

**Passo 2: linhas 5 e 6.** A linha 5 é a premissa com $v$ no lugar de $x$: $\forall$E, 1. A linha 6 usa $\to$E com $Q(v)\to R(v)$ (linha 5) e $Q(v)$ (linha 4): dá $R(v)$.

**Passo 3: linhas 7 e 8.** $\neg R(v)$ é a outra metade da linha 3: $\land$E, 3. As linhas 6 e 7 contradizem-se: $\mathbf{F}$I, 6, 7.

**Passo 4: linha 9.** Repete o $\mathbf{F}$, mas já fora da caixa de $v$. É o $\exists$E que o tira de lá: $\exists$E, 2, 3--8. Pode sair porque $\mathbf{F}$ não tem $v$. Sem esta linha não podias fechar a hipótese 2.

**Passo 5: linha 10.** A hipótese da linha 2 deu $\mathbf{F}$: $\neg$I, 2--9.

::: {.guia}
**Escreves no teste:** o que faltava nas linhas 3 e 5 a 10.

```{.fitch seq="forall x (Q(x) -> R(x)) |- ~exists w (Q(w) /\ ~R(w))"}
forall x (Q(x) -> R(x))
---
|> exists w (Q(w) /\ ~R(w))
||> [v] Q(v) /\ ~R(v)
||  Q(v) ; &E, 3
||  Q(v) -> R(v) ; AE, 1
||  R(v) ; ->E, 5, 4
||  ~R(v) ; &E, 3
||  F ; FI, 6, 7
|  F ; EE, 2, 3-8
~exists w (Q(w) /\ ~R(w)) ; ~I, 2-9
```
:::
:::
::::

:::: {.ex #ex-q2-erro .extra teste="Q2"}
**Lacunas F** --- encontra o passo errado (trocar quantificadores)

Esta «dedução» conclui algo falso. Que passo está mal e porquê?

```{.fitch .nocheck}
forall x exists y R(x,y)
---
|> [u] exists y R(u,y) ; AE, 1
||> [v] R(u,v)
||  R(u,v) ; R, 3
|  R(u,v) ; EE, 2, 3-4
forall x R(x,v) ; AI, 2-5
exists y forall x R(x,y) ; EI, 6
```

**Lê antes:** {{ler:Aula 14/Quantificador universal}}, {{ler:Aula 14/Quantificador existencial}}, {{ler:Aulas 16-17/Correção (integridade) de DN}}

::: {.sol}
**Como pensar.** Vê o que cada caixa deixa sair.

A **linha 5** está errada: o $\exists$E não pode concluir uma fórmula com a variável da caixa ($v$).

Não há dedução correta: com $\mathcal{A}=(\{1,2\},\cdot^{\mathcal{A}})$ e $R^{\mathcal{A}}=\{(1,1),(2,2)\}$, cada $a$ tem um $b$ (o próprio), mas nenhum $b$ serve para todos. Pela correção, $\forall x\exists y\,R(x,y)\not\vdash\exists y\forall x\,R(x,y)$.
:::
::::

# 2/1 Dedução natural de 1.ª ordem

::: {.guia}
**O que sai.** Q4 do Teste 125 (3 valores): uma dedução em Fitch, com todos os passos anotados. No modelo: $\vdash\forall x\exists y\,(Q(y)\to\neg P(x))\to\forall x\,(P(x)\to\neg\forall y\,Q(y))$.

**Estratégia (de baixo para cima, depois de cima para baixo).**

1. Conclusão $A\to B$: supõe $A$ ($\to$I). Conclusão $\neg A$: supõe $A$ e chega a $\mathbf{F}$ ($\neg$I).
2. Conclusão $\forall x\,\psi$: abre a caixa de $v$ nova e prova $\psi[v/x]$.
3. Tens $\exists x\,\phi$: abre **já** a caixa de $\exists$E com $v$ nova, antes de instanciar os $\forall$.
4. Tens $\forall x\,\phi$: instancia no termo que precisas ($\forall$E), em geral o $v$ de uma caixa.
5. Conclusão $\exists x\,\psi$: prova $\psi[t/x]$ para um $t$ e usa $\exists$I **dentro** da caixa.
6. Tens $A\lor B$: $\lor$E. Tens $t_1=t_2$: $=$E. Nada funciona: supõe o contrário e chega a $\mathbf{F}$.

**Lê antes:** {{ler:Aulas 5-7/Estratégias}}, {{ler:Aula 14/Quantificador universal}}, {{ler:Aula 14/Quantificador existencial}}
:::

:::: {.ex #ex-4-4-d .essencial teste="Q4"}
**4.4 (d)** --- só instanciar

Mostra por dedução natural: $\forall x\,P(a,x,x),\ \forall x\forall y\forall z\,(P(x,y,z)\to P(f(x),y,f(z)))\vdash P(f(a),a,f(a))$.

**Lê antes:** {{ler:Aula 14/Quantificador universal}}

::: {.sol}
**Como pensar.** A conclusão é um caso particular. Instancia com $a$.

```{.fitch seq="forall x P(a,x,x), forall x forall y forall z (P(x,y,z) -> P(f(x),y,f(z))) |- P(f(a),a,f(a))"}
forall x P(a,x,x)
forall x forall y forall z (P(x,y,z) -> P(f(x),y,f(z)))
---
P(a,a,a) ; AE, 1
forall y forall z (P(a,y,z) -> P(f(a),y,f(z))) ; AE, 2
forall z (P(a,a,z) -> P(f(a),a,f(z))) ; AE, 4
P(a,a,a) -> P(f(a),a,f(a)) ; AE, 5
P(f(a),a,f(a)) ; ->E, 3, 6
```

**Erro típico.** Tirar os três $\forall$ numa só linha. É um $\forall$E por linha.
:::
::::

:::: {.ex #ex-4-4-b .essencial teste="Q4"}
**4.4 (b)** --- universal dentro de implicação

Mostra por dedução natural: $\forall x\,(R(x)\to S(x))\vdash\forall x\,R(x)\to\forall x\,S(x)$.

**Lê antes:** {{ler:Aula 14/Quantificador universal}}

::: {.sol}
**Como pensar.** Supõe $\forall x\,R(x)$; para o $\forall x\,S(x)$ abre uma caixa de $u$.

```{.fitch seq="forall x (R(x) -> S(x)) |- forall x R(x) -> forall x S(x)"}
forall x (R(x) -> S(x))
---
|> forall x R(x)
||> [u] R(u) -> S(u) ; AE, 1
||  R(u) ; AE, 2
||  S(u) ; ->E, 4, 3
|  forall x S(x) ; AI, 3-5
forall x R(x) -> forall x S(x) ; ->I, 2-6
```
:::
::::

:::: {.ex #ex-4-3-a .extra teste="Q4"}
**4.3 (a)** --- ∀ e ∧

Mostra por dedução natural: $\forall x\,(R(x)\land S(x))\vdash\forall x\,R(x)\land\forall x\,S(x)$.

**Lê antes:** {{ler:Aula 14/Quantificador universal}}, {{ler:Aula 14/Equivalência dedutiva}}

::: {.sol}
**Como pensar.** Uma caixa por cada $\forall$ da conclusão.

```{.fitch seq="forall x (R(x) /\ S(x)) |- forall x R(x) /\ forall x S(x)"}
forall x (R(x) /\ S(x))
---
|> [u] R(u) /\ S(u) ; AE, 1
|  R(u) ; &E, 2
forall x R(x) ; AI, 2-3
|> [v] R(v) /\ S(v) ; AE, 1
|  S(v) ; &E, 5
forall x S(x) ; AI, 5-6
forall x R(x) /\ forall x S(x) ; &I, 4, 7
```
:::
::::

:::: {.ex #ex-4-3-d .extra teste="Q4"}
**4.3 (d)** --- trocar a ordem de dois ∀

Mostra por dedução natural: $\forall x\forall y\,R(x,y)\vdash\forall y\forall x\,R(x,y)$.

**Lê antes:** {{ler:Aula 14/Quantificador universal}}

::: {.sol}
**Como pensar.** A conclusão começa em $y$: a primeira caixa ($u$) é o valor de $y$, a segunda ($v$) o de $x$.

```{.fitch seq="forall x forall y R(x,y) |- forall y forall x R(x,y)"}
forall x forall y R(x,y)
---
|> [u]
||> [v] forall y R(v,y) ; AE, 1
||  R(v,u) ; AE, 2
|  forall x R(x,u) ; AI, 2-3
forall y forall x R(x,y) ; AI, 2-4
```
:::
::::

:::: {.ex #ex-4-2-b .essencial teste="Q4"}
**4.2 (b)** --- assimétrica implica irreflexiva

Mostra por dedução natural: $\forall x\forall y\,(R(x,y)\to\neg R(y,x))\vdash\forall x\,\neg R(x,x)$.

**Lê antes:** {{ler:Aula 14/Quantificador universal}}, {{ler:Aulas 5-7/As regras todas}}

::: {.sol}
**Como pensar.** Instancia os dois $\forall$ com o **mesmo** $v$.

```{.fitch seq="forall x forall y (R(x,y) -> ~R(y,x)) |- forall x ~R(x,x)"}
forall x forall y (R(x,y) -> ~R(y,x))
---
|> [v]
||> R(v,v)
||  forall y (R(v,y) -> ~R(y,v)) ; AE, 1
||  R(v,v) -> ~R(v,v) ; AE, 3
||  ~R(v,v) ; ->E, 4, 2
||  F ; FI, 2, 5
|  ~R(v,v) ; ~I, 2-6
forall x ~R(x,x) ; AI, 2-7
```
:::
::::

:::: {.ex #ex-4-4-a .essencial teste="Q4"}
**4.4 (a)** --- ∃ e ∧

Using the natural deduction system for 1st order logic and without using completeness, show using Fitch notation:

*(Aqui treinas só a alínea (a).)*

**(a)** $\exists x\,(R(x)\land S(x))\vdash\exists x\,R(x)\land\exists x\,S(x)$

*Tens de entregar:* a dedução em notação de Fitch, com a regra e as linhas usadas em cada passo. Não vale argumentar com estruturas.

**Lê antes:** {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**(a)**

**Passo 1: abrir a premissa.** A premissa é um $\exists$. Só se usa com $\exists$E: abre-se uma caixa com uma variável nova $u$ e a hipótese $R(u)\land S(u)$ (linha 2).

**Passo 2: ver o que se quer dentro da caixa.** A conclusão $\exists x\,R(x)\land\exists x\,S(x)$ não tem $u$, logo pode sair da caixa. Faz-se toda lá dentro: cada metade é um $\exists$I (linhas 4 e 6) a partir de $R(u)$ e de $S(u)$, que se tiram da linha 2 com $\land$E.

**Passo 3: juntar e sair.** $\land$I na linha 7. A linha 8 repete a mesma fórmula fora da caixa: é o $\exists$E, que cita a premissa (1) e a caixa toda (2--7).

::: {.guia}
**Escreves no teste:**

```{.fitch seq="exists x (R(x) /\ S(x)) |- exists x R(x) /\ exists x S(x)"}
exists x (R(x) /\ S(x))
---
|> [u] R(u) /\ S(u)
|  R(u) ; &E, 2
|  exists x R(x) ; EI, 3
|  S(u) ; &E, 2
|  exists x S(x) ; EI, 5
|  exists x R(x) /\ exists x S(x) ; &I, 4, 6
exists x R(x) /\ exists x S(x) ; EE, 1, 2-7
```
:::
:::
::::

:::: {.ex #ex-4-3-f .extra teste="Q4"}
**4.3 (f)** --- trocar a ordem de dois ∃

Mostra por dedução natural: $\exists y\exists x\,Q(y,x)\vdash\exists x\exists y\,Q(y,x)$.

**Lê antes:** {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**Como pensar.** Dois $\exists$E encaixados, depois dois $\exists$I.

```{.fitch seq="exists y exists x Q(y,x) |- exists x exists y Q(y,x)"}
exists y exists x Q(y,x)
---
|> [u] exists x Q(u,x)
||> [v] Q(u,v)
||  exists y Q(y,v) ; EI, 3
||  exists x exists y Q(y,x) ; EI, 4
|  exists x exists y Q(y,x) ; EE, 2, 3-5
exists x exists y Q(y,x) ; EE, 1, 2-6
```
:::
::::

:::: {.ex #ex-4-3-h .essencial teste="Q4"}
**4.3 (h)** --- ∀ implica ∃ → ∃

Mostra por dedução natural: $\vdash\forall x\,(P(x)\to Q(x))\to(\exists x\,P(x)\to\exists x\,Q(x))$.

**Lê antes:** {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**Como pensar.** Dois $\to$I, depois $\exists$E e instanciar o $\forall$ com o mesmo $v$.

```{.fitch seq="|- forall x (P(x) -> Q(x)) -> (exists x P(x) -> exists x Q(x))"}
|> forall x (P(x) -> Q(x))
||> exists x P(x)
|||> [v] P(v)
|||  P(v) -> Q(v) ; AE, 1
|||  Q(v) ; ->E, 4, 3
|||  exists x Q(x) ; EI, 5
||  exists x Q(x) ; EE, 2, 3-6
|  exists x P(x) -> exists x Q(x) ; ->I, 2-7
forall x (P(x) -> Q(x)) -> (exists x P(x) -> exists x Q(x)) ; ->I, 1-8
```
:::
::::

:::: {.ex #ex-4-3-i .essencial teste="Q4"}
**4.3 (i)** --- juntar ∃ com ∀

Mostra por dedução natural: $\exists x\,(P(x)\land Q(x)),\ \forall x\,(P(x)\to R(x))\vdash\exists x\,(R(x)\land Q(x))$.

**Lê antes:** {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**Como pensar.** $\exists$E na premissa 1; o $\forall$ aplica-se ao $v$.

```{.fitch seq="exists x (P(x) /\ Q(x)), forall x (P(x) -> R(x)) |- exists x (R(x) /\ Q(x))"}
exists x (P(x) /\ Q(x))
forall x (P(x) -> R(x))
---
|> [v] P(v) /\ Q(v)
|  P(v) ; &E, 3
|  P(v) -> R(v) ; AE, 2
|  R(v) ; ->E, 5, 4
|  Q(v) ; &E, 3
|  R(v) /\ Q(v) ; &I, 6, 7
|  exists x (R(x) /\ Q(x)) ; EI, 8
exists x (R(x) /\ Q(x)) ; EE, 1, 3-9
```
:::
::::

:::: {.ex #ex-4-3-b .extra teste="Q4"}
**4.3 (b)** --- ∃∃ com disjunção

Mostra por dedução natural: $\exists x\exists y\,(P(x,y)\lor P(y,x))\vdash\exists x\exists y\,P(x,y)$.

**Lê antes:** {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**Como pensar.** Dois $\exists$E e um $\lor$E. Em cada caso muda a ordem das testemunhas.

```{.fitch seq="exists x exists y (P(x,y) \/ P(y,x)) |- exists x exists y P(x,y)"}
exists x exists y (P(x,y) \/ P(y,x))
---
|> [u] exists y (P(u,y) \/ P(y,u))
||> [v] P(u,v) \/ P(v,u)
|||> P(u,v)
|||  exists y P(u,y) ; EI, 4
|||  exists x exists y P(x,y) ; EI, 5
|||> P(v,u)
|||  exists y P(v,y) ; EI, 7
|||  exists x exists y P(x,y) ; EI, 8
||  exists x exists y P(x,y) ; vE, 3, 4-6, 7-9
|  exists x exists y P(x,y) ; EE, 2, 3-10
exists x exists y P(x,y) ; EE, 1, 2-11
```

**Erro típico.** No 2.º caso, fazer $\exists$I como se a testemunha de $x$ fosse $u$. É $v$.
:::
::::

:::: {.ex #ex-4-4-e .essencial teste="Q4"}
**4.4 (e)** --- funções e igualdade

Using the natural deduction system for 1st order logic and without using completeness, show using Fitch notation:

*(Aqui treinas só a alínea (e).)*

**(e)** $\vdash\forall x\forall y\,(\neg(f(x)=f(y))\to\neg(x=y))$

*Tens de entregar:* a dedução em notação de Fitch, com a regra e as linhas usadas em cada passo. Não há premissas. Não vale argumentar com estruturas.

**Lê antes:** {{ler:Aula 14/Igualdade}}, {{ler:Aulas 5-7/As regras todas}}

::: {.sol}
**(e)**

**Passo 1: abrir de fora para dentro.** Sem premissas, segue-se a forma da conclusão: $\forall x$ e $\forall y$ são duas caixas, com $u$ e $v$ novas. Depois vem $\to$: supõe $\neg(f(u)=f(v))$ (linha 1). Depois vem $\neg$: supõe $u=v$ (linha 2). Falta chegar a $\mathbf{F}$.

**Passo 2: chegar a $\mathbf{F}$.** A hipótese 1 pede $f(u)=f(v)$. Constrói-se em dois passos:

- $f(u)=f(u)$ é sempre verdade: $=$I (linha 3);
- com $u=v$, troca-se o segundo $u$ por $v$: $f(u)=f(v)$, com $=$E, 2, 3 (linha 4).

As linhas 4 e 1 contradizem-se (linha 5).

**Passo 3: fechar de dentro para fora.** $\neg$I (6), $\to$I (7), $\forall$I da caixa de $v$ (8), $\forall$I da caixa de $u$ (9).

::: {.guia}
**Escreves no teste:**

```{.fitch seq="|- forall x forall y (~(f(x) = f(y)) -> ~(x = y))"}
|> [u]
||> [v]
|||> ~(f(u) = f(v))
||||> u = v
||||  f(u) = f(u) ; =I
||||  f(u) = f(v) ; =E, 2, 3
||||  F ; FI, 4, 1
|||  ~(u = v) ; ~I, 2-5
||  ~(f(u) = f(v)) -> ~(u = v) ; ->I, 1-6
|  forall y (~(f(u) = f(y)) -> ~(u = y)) ; AI, 1-7
forall x forall y (~(f(x) = f(y)) -> ~(x = y)) ; AI, 1-8
```
:::
:::
::::

:::: {.ex #ex-4-3-e .extra teste="Q4"}
**4.3 (e)** --- substituir iguais num predicado

Mostra por dedução natural: $\vdash\forall x\forall y\forall u\forall v\,((x=u\land y=v)\to(P(x,y)\to P(u,v)))$.

**Lê antes:** {{ler:Aula 14/Igualdade}}, {{ler:Aula 14/Quantificador universal}}

::: {.sol}
**Como pensar.** Quatro caixas de variáveis novas; dois $=$E, um por argumento.

Nomes das caixas: $w,z,r,s$ (para $x,y,u,v$).

```{.fitch seq="|- forall x forall y forall u forall v ((x = u /\ y = v) -> (P(x,y) -> P(u,v)))"}
|> [w]
||> [z]
|||> [r]
||||> [s]
|||||> w = r /\ z = s
||||||> P(w,z)
||||||  w = r ; &E, 1
||||||  P(r,z) ; =E, 3, 2
||||||  z = s ; &E, 1
||||||  P(r,s) ; =E, 5, 4
|||||  P(w,z) -> P(r,s) ; ->I, 2-6
||||  (w = r /\ z = s) -> (P(w,z) -> P(r,s)) ; ->I, 1-7
|||  forall v ((w = r /\ z = v) -> (P(w,z) -> P(r,v))) ; AI, 1-8
||  forall u forall v ((w = u /\ z = v) -> (P(w,z) -> P(u,v))) ; AI, 1-9
|  forall y forall u forall v ((w = u /\ y = v) -> (P(w,y) -> P(u,v))) ; AI, 1-10
forall x forall y forall u forall v ((x = u /\ y = v) -> (P(x,y) -> P(u,v))) ; AI, 1-11
```
:::
::::

:::: {.ex #ex-4-4-g .extra teste="Q4"}
**4.4 (g)** --- funções de iguais são iguais

Mostra por dedução natural: $\vdash\forall x\forall y\forall u\forall v\,((x=u\land y=v)\to f(x,y)=f(u,v))$.

**Lê antes:** {{ler:Aula 14/Igualdade}}

::: {.sol}
**Como pensar.** Parte de $f(w,z)=f(w,z)$ ($=$I) e troca só o lado direito.

```{.fitch seq="|- forall x forall y forall u forall v ((x = u /\ y = v) -> f(x,y) = f(u,v))"}
|> [w]
||> [z]
|||> [r]
||||> [s]
|||||> w = r /\ z = s
|||||  w = r ; &E, 1
|||||  f(w,z) = f(w,z) ; =I
|||||  f(w,z) = f(r,z) ; =E, 2, 3
|||||  z = s ; &E, 1
|||||  f(w,z) = f(r,s) ; =E, 5, 4
||||  (w = r /\ z = s) -> f(w,z) = f(r,s) ; ->I, 1-6
|||  forall v ((w = r /\ z = v) -> f(w,z) = f(r,v)) ; AI, 1-7
||  forall u forall v ((w = u /\ z = v) -> f(w,z) = f(u,v)) ; AI, 1-8
|  forall y forall u forall v ((w = u /\ y = v) -> f(w,y) = f(u,v)) ; AI, 1-9
forall x forall y forall u forall v ((x = u /\ y = v) -> f(x,y) = f(u,v)) ; AI, 1-10
```
:::
::::

:::: {.ex #ex-4-3-m .extra teste="Q4"}
**4.3 (m)** --- contrapositiva com ∃

Mostra por dedução natural: $\vdash\forall x\,(S(x)\to R(x))\to(\exists x\,\neg R(x)\to\exists x\,\neg S(x))$.

**Lê antes:** {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**Como pensar.** Dentro do $\exists$E prova $\neg S(v)$ com $\neg$I.

```{.fitch seq="|- forall x (S(x) -> R(x)) -> (exists x ~R(x) -> exists x ~S(x))"}
|> forall x (S(x) -> R(x))
||> exists x ~R(x)
|||> [v] ~R(v)
||||> S(v)
||||  S(v) -> R(v) ; AE, 1
||||  R(v) ; ->E, 5, 4
||||  F ; FI, 6, 3
|||  ~S(v) ; ~I, 4-7
|||  exists x ~S(x) ; EI, 8
||  exists x ~S(x) ; EE, 2, 3-9
|  exists x ~R(x) -> exists x ~S(x) ; ->I, 2-10
forall x (S(x) -> R(x)) -> (exists x ~R(x) -> exists x ~S(x)) ; ->I, 1-11
```
:::
::::

:::: {.ex #ex-4-3-n .extra teste="Q4"}
**4.3 (n)** --- contrapositiva com dupla negação

Mostra por dedução natural: $\vdash\forall x\,(\neg P(x)\to S(x))\to(\exists x\,\neg S(x)\to\exists x\,P(x))$.

**Lê antes:** {{ler:Aula 14/Quantificador existencial}}, {{ler:Aulas 5-7/As regras todas}}

::: {.sol}
**Como pensar.** Para $P(v)$: supõe $\neg P(v)$, chega a $\mathbf{F}$, e tira a dupla negação ($\neg$E).

```{.fitch seq="|- forall x (~P(x) -> S(x)) -> (exists x ~S(x) -> exists x P(x))"}
|> forall x (~P(x) -> S(x))
||> exists x ~S(x)
|||> [v] ~S(v)
||||> ~P(v)
||||  ~P(v) -> S(v) ; AE, 1
||||  S(v) ; ->E, 5, 4
||||  F ; FI, 3, 6
|||  ~~P(v) ; ~I, 4-7
|||  P(v) ; ~E, 8
|||  exists x P(x) ; EI, 9
||  exists x P(x) ; EE, 2, 3-10
|  exists x ~S(x) -> exists x P(x) ; ->I, 2-11
forall x (~P(x) -> S(x)) -> (exists x ~S(x) -> exists x P(x)) ; ->I, 1-12
```
:::
::::

:::: {.ex #ex-4-4-f .essencial teste="Q4"}
**4.4 (f)** --- ∨E e contradição

Mostra por dedução natural: $\forall x\,(P(x)\to(Q(x)\lor R(x))),\ \neg\exists x\,(P(x)\land R(x))\vdash\forall x\,(P(x)\to Q(x))$.

**Lê antes:** {{ler:Aula 14/Quantificador universal}}, {{ler:Aulas 5-7/As regras todas}}, {{ler:Aulas 5-7/Estratégias}}

::: {.sol}
**Como pensar.** Caixa de $u$, supõe $P(u)$, $\lor$E. No caso $R(u)$ contradizes a premissa 2.

```{.fitch seq="forall x (P(x) -> (Q(x) \/ R(x))), ~exists x (P(x) /\ R(x)) |- forall x (P(x) -> Q(x))"}
forall x (P(x) -> (Q(x) \/ R(x)))
~exists x (P(x) /\ R(x))
---
|> [u]
||> P(u)
||  P(u) -> (Q(u) \/ R(u)) ; AE, 1
||  Q(u) \/ R(u) ; ->E, 4, 3
|||> Q(u)
|||  Q(u) ; R, 6
|||> R(u)
|||  P(u) /\ R(u) ; &I, 3, 8
|||  exists x (P(x) /\ R(x)) ; EI, 9
|||  F ; FI, 10, 2
|||  Q(u) ; FE, 11
||  Q(u) ; vE, 5, 6-7, 8-12
|  P(u) -> Q(u) ; ->I, 3-13
forall x (P(x) -> Q(x)) ; AI, 3-14
```

(na linha 11 a folha oficial escreve «FI, 10»; faltam as duas linhas: FI, 10, 2; é gralha)
:::
::::

:::: {.ex #ex-4-4-c .essencial teste="Q4"}
**4.4 (c)** --- três premissas

Using the natural deduction system for 1st order logic and without using completeness, show using Fitch notation:

*(Aqui treinas só a alínea (c).)*

**(c)** $\forall x\,(P(x)\lor Q(x)),\ \exists x\,\neg Q(x),\ \forall x\,(R(x)\to\neg P(x))\vdash\exists x\,\neg R(x)$

*Tens de entregar:* a dedução em notação de Fitch, com a regra e as linhas usadas em cada passo. Não vale argumentar com estruturas.

**Lê antes:** {{ler:Aula 14/Quantificador existencial}}, {{ler:Aulas 5-7/As regras todas}}, {{ler:Aulas 5-7/Estratégias}}

::: {.sol}
**(c)**

**Passo 1: abrir primeiro o $\exists$.** Das três premissas, só a 2 dá um elemento concreto. Abre a caixa com $v$ nova e $\neg Q(v)$ (linha 4). As outras são $\forall$: usam-se depois, com esse $v$.

**Passo 2: ver o que falta.** Queres $\exists x\,\neg R(x)$. Chega ter $\neg R(v)$. É uma negação: supõe $R(v)$ (linha 5) e procura $\mathbf{F}$.

**Passo 3: chegar a $\mathbf{F}$.** A premissa 1 dá $P(v)\lor Q(v)$ (linha 6). Com um $\lor$ fazem-se dois casos, e os dois têm de dar $\mathbf{F}$:

- caso $P(v)$: de $R(v)$ e da premissa 3 sai $\neg P(v)$. Contradição (linhas 7--10);
- caso $Q(v)$: contradiz a linha 4 (linhas 11--12).

O $\lor$E junta os dois casos (linha 13).

**Passo 4: sair.** $\neg$I dá $\neg R(v)$ (linha 14), $\exists$I tira o $v$ (linha 15) e o $\exists$E sai da caixa (linha 16).

::: {.guia}
**Escreves no teste:**

```{.fitch seq="forall x (P(x) \/ Q(x)), exists x ~Q(x), forall x (R(x) -> ~P(x)) |- exists x ~R(x)"}
forall x (P(x) \/ Q(x))
exists x ~Q(x)
forall x (R(x) -> ~P(x))
---
|> [v] ~Q(v)
||> R(v)
||  P(v) \/ Q(v) ; AE, 1
|||> P(v)
|||  R(v) -> ~P(v) ; AE, 3
|||  ~P(v) ; ->E, 8, 5
|||  F ; FI, 7, 9
|||> Q(v)
|||  F ; FI, 11, 4
||  F ; vE, 6, 7-10, 11-12
|  ~R(v) ; ~I, 5-13
|  exists x ~R(x) ; EI, 14
exists x ~R(x) ; EE, 2, 4-15
```
:::
:::
::::

# 3/1 Dedução natural: as mais difíceis

:::: {.ex #ex-4-2-a .essencial teste="Q4"}
**4.2 (a)** --- transitiva e irreflexiva implica assimétrica

Mostra por dedução natural: de $\forall x\forall y\forall z\,((R(x,y)\land R(y,z))\to R(x,z))$ e $\forall x\,\neg R(x,x)$ conclui $\forall x\forall y\,(R(x,y)\to\neg R(y,x))$.

**Lê antes:** {{ler:Aula 14/Quantificador universal}}, {{ler:Aulas 5-7/Estratégias}}

::: {.sol}
**Como pensar.** Se $R(u,v)$ e $R(v,u)$, a transitividade dá $R(u,u)$, que é proibido. Instancia $z:=u$.

```{.fitch seq="forall x forall y forall z ((R(x,y) /\ R(y,z)) -> R(x,z)), forall x ~R(x,x) |- forall x forall y (R(x,y) -> ~R(y,x))"}
forall x forall y forall z ((R(x,y) /\ R(y,z)) -> R(x,z))
forall x ~R(x,x)
---
|> [u]
||> [v]
|||> R(u,v)
||||> R(v,u)
||||  forall y forall z ((R(u,y) /\ R(y,z)) -> R(u,z)) ; AE, 1
||||  forall z ((R(u,v) /\ R(v,z)) -> R(u,z)) ; AE, 5
||||  (R(u,v) /\ R(v,u)) -> R(u,u) ; AE, 6
||||  R(u,v) /\ R(v,u) ; &I, 3, 4
||||  R(u,u) ; ->E, 7, 8
||||  ~R(u,u) ; AE, 2
||||  F ; FI, 9, 10
|||  ~R(v,u) ; ~I, 4-11
||  R(u,v) -> ~R(v,u) ; ->I, 3-12
|  forall y (R(u,y) -> ~R(y,u)) ; AI, 3-13
forall x forall y (R(x,y) -> ~R(y,x)) ; AI, 3-14
```

(as caixas de $u$, $v$ abrem na linha 3; a folha oficial cita $\forall$I 2--13 e 2--14, o que aponta para a premissa 2; é gralha)
:::
::::

:::: {.ex #ex-4-2-c .essencial teste="Q4"}
**4.2 (c)** --- antissimetria

Construct proofs for the following arguments:

*(Aqui treinas só a alínea (c).)*

**(c)** From $\forall x\,\forall y\,(R(x,y)\land x\neq y\to\neg R(y,x))$ conclude $\forall x\,\forall y\,(R(x,y)\land R(y,x)\to x=y)$.

O $\land$ liga mais do que o $\to$, e $x\neq y$ é uma abreviatura de $\neg(x=y)$.

*Tens de entregar:* a dedução em notação de Fitch, com a regra e as linhas usadas em cada passo.

**Lê antes:** {{ler:Aula 14/Igualdade}}, {{ler:Aulas 5-7/As regras todas}}, {{ler:Aulas 5-7/Estratégias}}

::: {.sol}
**(c)**

**Passo 1: abrir de fora para dentro.** A conclusão tem $\forall x$, $\forall y$ e $\to$: duas caixas, com $u$ e $v$ novas, e a hipótese $R(u,v)\land R(v,u)$ (linha 2). Falta chegar a $u=v$.

**Passo 2: como se prova $u=v$?** Nenhuma linha dá uma igualdade. Então vai-se por absurdo: supõe $\neg(u=v)$ (linha 3) e chega a $\mathbf{F}$.

**Passo 3: chegar a $\mathbf{F}$.** Usa a premissa com $x=u$ e $y=v$. São dois $\forall$, logo dois $\forall$E (linhas 4 e 5). O antecedente é $R(u,v)\land\neg(u=v)$: tens as duas partes, nas linhas 6 e 3 (linha 7). Sai $\neg R(v,u)$ (linha 8), que contradiz a outra metade da linha 2 (linhas 9 e 10).

**Passo 4: tirar a dupla negação.** O $\neg$I dá $\neg\neg(u=v)$ (linha 11), não $u=v$. Falta a linha do $\neg$E (linha 12).

**Passo 5: fechar.** $\to$I (13) e dois $\forall$I (14 e 15).

::: {.guia}
**Escreves no teste:**

```{.fitch seq="forall x forall y ((R(x,y) /\ ~(x = y)) -> ~R(y,x)) |- forall x forall y ((R(x,y) /\ R(y,x)) -> x = y)"}
forall x forall y ((R(x,y) /\ ~(x = y)) -> ~R(y,x))
---
|> [u]
||> [v]
|||> R(u,v) /\ R(v,u)
||||> ~(u = v)
||||  forall y ((R(u,y) /\ ~(u = y)) -> ~R(y,u)) ; AE, 1
||||  (R(u,v) /\ ~(u = v)) -> ~R(v,u) ; AE, 4
||||  R(u,v) ; &E, 2
||||  R(u,v) /\ ~(u = v) ; &I, 6, 3
||||  ~R(v,u) ; ->E, 5, 7
||||  R(v,u) ; &E, 2
||||  F ; FI, 8, 9
|||  ~~(u = v) ; ~I, 3-10
|||  u = v ; ~E, 11
||  (R(u,v) /\ R(v,u)) -> u = v ; ->I, 2-12
|  forall y ((R(u,y) /\ R(y,u)) -> u = y) ; AI, 2-13
forall x forall y ((R(x,y) /\ R(y,x)) -> x = y) ; AI, 2-14
```
:::

**Extra (não era pedido)**

Se comparares com a resolução oficial: nas linhas 5 e 7 ela tem $y$ onde deve estar $v$. É gralha.
:::
::::

:::: {.ex #ex-4-3-c .essencial teste="Q4"}
**4.3 (c)** --- existem dois diferentes

Using the natural deduction system for 1st order logic and without using completeness, show using Fitch notation:

*(Aqui treinas só a alínea (c).)*

**(c)** $\exists x\exists y\,(H(x,y)\lor H(y,x)),\ \neg\exists x\,H(x,x)\vdash\exists x\exists y\,\neg(x=y)$

*Tens de entregar:* a dedução em notação de Fitch, com a regra e as linhas usadas em cada passo. Não vale argumentar com estruturas.

**Lê antes:** {{ler:Aula 14/Quantificador existencial}}, {{ler:Aula 14/Igualdade}}

::: {.sol}
**(c)**

**Passo 1: abrir os dois $\exists$ da premissa 1.** São dois $\exists$E, um dentro do outro: a caixa de $u$ (linha 3) e, lá dentro, a de $v$ (linha 4). Ficas com $H(u,v)\lor H(v,u)$.

**Passo 2: ver o que falta.** Queres dois elementos diferentes. Os candidatos são $u$ e $v$: falta $\neg(u=v)$. É uma negação: supõe $u=v$ (linha 5) e procura $\mathbf{F}$.

**Passo 3: chegar a $\mathbf{F}$.** A premissa 2 proíbe $H(x,x)$. Com $u=v$, troca-se $u$ por $v$. Dois casos, por causa do $\lor$:

- caso $H(u,v)$: dá $H(v,v)$, com $=$E, 5, 6 (linhas 6--9);
- caso $H(v,u)$: também dá $H(v,v)$, com $=$E, 5, 10 (linhas 10--13).

Em cada caso, $\exists$I dá $\exists x\,H(x,x)$, que contradiz a premissa 2. O $\lor$E junta os dois (linha 14).

**Passo 4: sair.** $\neg$I (15). Depois dois $\exists$I, primeiro o de $y$ (16) e depois o de $x$ (17): a fórmula já não tem $u$ nem $v$. Por fim um $\exists$E por cada caixa (18 e 19).

::: {.guia}
**Escreves no teste:**

```{.fitch seq="exists x exists y (H(x,y) \/ H(y,x)), ~exists x H(x,x) |- exists x exists y ~(x = y)"}
exists x exists y (H(x,y) \/ H(y,x))
~exists x H(x,x)
---
|> [u] exists y (H(u,y) \/ H(y,u))
||> [v] H(u,v) \/ H(v,u)
|||> u = v
||||> H(u,v)
||||  H(v,v) ; =E, 5, 6
||||  exists x H(x,x) ; EI, 7
||||  F ; FI, 8, 2
||||> H(v,u)
||||  H(v,v) ; =E, 5, 10
||||  exists x H(x,x) ; EI, 11
||||  F ; FI, 12, 2
|||  F ; vE, 4, 6-9, 10-13
||  ~(u = v) ; ~I, 5-14
||  exists y ~(u = y) ; EI, 15
||  exists x exists y ~(x = y) ; EI, 16
|  exists x exists y ~(x = y) ; EE, 3, 4-17
exists x exists y ~(x = y) ; EE, 1, 3-18
```
:::
:::
::::

:::: {.ex #ex-4-3-g .essencial teste="Q4"}
**4.3 (g)** --- ∃∀ e ∀∃

Using the natural deduction system for 1st order logic and without using completeness, show using Fitch notation:

*(Aqui treinas só a alínea (g).)*

**(g)** $\exists x\forall y\,P(x,y)\vdash\forall y\exists x\,P(x,y)$

*Tens de entregar:* a dedução em notação de Fitch, com a regra e as linhas usadas em cada passo. Não vale argumentar com estruturas.

**Lê antes:** {{ler:Aula 14/Quantificador universal}}, {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**(g)**

**Passo 1: começar pela conclusão.** Queres $\forall y\,\dots$: é um $\forall$I. Abre uma caixa com uma variável nova $u$; lá dentro tens de chegar a $\exists x\,P(x,u)$.

**Passo 2: usar a premissa.** É um $\exists$: abre uma segunda caixa, com $v$ nova e a hipótese $\forall y\,P(v,y)$ (linha 2). Como vale para todo o $y$, vale para $u$: $P(v,u)$, com $\forall$E (linha 3).

**Passo 3: esconder o $v$ antes de sair.** O $\exists$E não deixa sair uma fórmula com $v$. Por isso o $\exists$I faz-se ainda lá dentro (linha 4). A linha 5 já não tem $v$ e pode sair.

**Passo 4: fechar a caixa de $u$.** $\forall$I, 2--5.

::: {.guia}
**Escreves no teste:**

```{.fitch seq="exists x forall y P(x,y) |- forall y exists x P(x,y)"}
exists x forall y P(x,y)
---
|> [u]
||> [v] forall y P(v,y)
||  P(v,u) ; AE, 2
||  exists x P(x,u) ; EI, 3
|  exists x P(x,u) ; EE, 1, 2-4
forall y exists x P(x,y) ; AI, 2-5
```
:::

**Extra (não era pedido)**

O contrário não se deduz: é a 4.6 (h).
:::
::::

:::: {.ex #ex-4-3-l .extra teste="Q4"}
**4.3 (l)** --- igual à 4.6 (d)

Mostra por dedução natural: $\vdash(\exists x\,P(x)\to\forall x\,Q(x))\to\forall x\,(P(x)\to Q(x))$.

**Lê antes:** {{ler:Aula 14/Quantificador universal}}, {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**Como pensar.** De $P(v)$ sai $\exists x\,P(x)$, logo $\forall x\,Q(x)$, logo $Q(v)$.

```{.fitch seq="|- (exists x P(x) -> forall x Q(x)) -> forall x (P(x) -> Q(x))"}
|> exists x P(x) -> forall x Q(x)
||> [v]
|||> P(v)
|||  exists x P(x) ; EI, 2
|||  forall x Q(x) ; ->E, 1, 3
|||  Q(v) ; AE, 4
||  P(v) -> Q(v) ; ->I, 2-5
|  forall x (P(x) -> Q(x)) ; AI, 2-6
(exists x P(x) -> forall x Q(x)) -> forall x (P(x) -> Q(x)) ; ->I, 1-7
```
:::
::::

:::: {.ex #ex-4-3-k .extra teste="Q4"}
**4.3 (k)** --- atenção: a folha tem uma gralha

Na folha: $\vdash\exists x\,(P(x)\to R(x))\to\forall x\,(P(x)\to\exists x\,R(x))$. É mesmo um teorema? Se não, corrige e prova.

**Lê antes:** {{ler:Aula 14/Quantificador existencial}}, {{ler:Aulas 16-17/Correção (integridade) de DN}}

::: {.sol}
**Como pensar.** Testa primeiro: o $\exists$ pode ser testemunhado por um elemento sem $P$.

**Como está escrita não é teorema.** Em $\mathcal{A}=(\{1,2\},\cdot^{\mathcal{A}})$ com $P^{\mathcal{A}}=\{2\}$, $R^{\mathcal{A}}=\emptyset$: $\exists x\,(P(x)\to R(x))$ é verdadeira (com $1$, $P$ falha), mas $\forall x\,(P(x)\to\exists x\,R(x))$ é falsa (com $2$). Pela correção, não há dedução. (é gralha da folha)

A versão que faz sentido é $\exists x\,(P(x)\to R(x))\to(\forall x\,P(x)\to\exists x\,R(x))$:

```{.fitch seq="|- exists x (P(x) -> R(x)) -> (forall x P(x) -> exists x R(x))"}
|> exists x (P(x) -> R(x))
||> forall x P(x)
|||> [v] P(v) -> R(v)
|||  P(v) ; AE, 2
|||  R(v) ; ->E, 3, 4
|||  exists x R(x) ; EI, 5
||  exists x R(x) ; EE, 1, 3-6
|  forall x P(x) -> exists x R(x) ; ->I, 2-7
exists x (P(x) -> R(x)) -> (forall x P(x) -> exists x R(x)) ; ->I, 1-8
```
:::
::::

:::: {.ex #ex-4-3-j .essencial teste="Q4"}
**4.3 (j)** --- unicidade

Mostra por dedução natural: $\exists x\forall y\,(P(x)\land(P(y)\to y=x))\vdash\forall x\forall y\,((P(x)\land P(y))\to x=y)$.

**Lê antes:** {{ler:Aula 14/Igualdade}}, {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**Como pensar.** Há um $v$ único: tanto $u$ como $w$ são iguais a $v$, logo entre si.

```{.fitch seq="exists x forall y (P(x) /\ (P(y) -> y = x)) |- forall x forall y ((P(x) /\ P(y)) -> x = y)"}
exists x forall y (P(x) /\ (P(y) -> y = x))
---
|> [v] forall y (P(v) /\ (P(y) -> y = v))
||> [u]
|||> [w]
||||> P(u) /\ P(w)
||||  P(v) /\ (P(u) -> u = v) ; AE, 2
||||  P(u) -> u = v ; &E, 4
||||  P(u) ; &E, 3
||||  u = v ; ->E, 5, 6
||||  P(v) /\ (P(w) -> w = v) ; AE, 2
||||  P(w) -> w = v ; &E, 8
||||  P(w) ; &E, 3
||||  w = v ; ->E, 9, 10
||||  w = w ; =I
||||  v = w ; =E, 11, 12
||||  u = w ; =E, 13, 7
|||  (P(u) /\ P(w)) -> u = w ; ->I, 3-14
||  forall y ((P(u) /\ P(y)) -> u = y) ; AI, 3-15
|  forall x forall y ((P(x) /\ P(y)) -> x = y) ; AI, 3-16
forall x forall y ((P(x) /\ P(y)) -> x = y) ; EE, 1, 2-17
```
:::
::::

:::: {.ex #ex-4-4-h .essencial teste="Q4"}
**4.4 (h)** --- existe um só

Mostra por dedução natural: $\exists x\,P(x),\ \forall x\forall y\,((P(x)\land P(y))\to x=y)\vdash\exists x\,(P(x)\land\forall y\,(P(y)\to y=x))$.

**Lê antes:** {{ler:Aula 14/Igualdade}}, {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**Como pensar.** $\exists$E dá $v$ com $P(v)$. Depois mostra que qualquer $u$ com $P$ é igual a $v$.

```{.fitch seq="exists x P(x), forall x forall y ((P(x) /\ P(y)) -> x = y) |- exists x (P(x) /\ forall y (P(y) -> y = x))"}
exists x P(x)
forall x forall y ((P(x) /\ P(y)) -> x = y)
---
|> [v] P(v)
||> [u]
|||> P(u)
|||  forall y ((P(u) /\ P(y)) -> u = y) ; AE, 2
|||  (P(u) /\ P(v)) -> u = v ; AE, 5
|||  P(u) /\ P(v) ; &I, 4, 3
|||  u = v ; ->E, 6, 7
||  P(u) -> u = v ; ->I, 4-8
|  forall y (P(y) -> y = v) ; AI, 4-9
|  P(v) /\ forall y (P(y) -> y = v) ; &I, 3, 10
|  exists x (P(x) /\ forall y (P(y) -> y = x)) ; EI, 11
exists x (P(x) /\ forall y (P(y) -> y = x)) ; EE, 1, 3-12
```

(na folha oficial a linha 7 é $P(u)\land P(v)$ com a ordem dos factos ao contrário; não muda nada)
:::
::::

:::: {.ex #ex-4-4-i .essencial teste="Q4"}
**4.4 (i)** --- se e só se com constante

Mostra por dedução natural: $\forall x\,(P(x)\leftrightarrow x=b)\vdash P(b)\land\forall x\forall y\,((P(x)\land P(y))\to x=y)$, onde $\psi\leftrightarrow\varphi$ abrevia $(\psi\to\varphi)\land(\varphi\to\psi)$.

**Lê antes:** {{ler:Aula 14/Igualdade}}, {{ler:Aulas 5-7/As regras todas}}

::: {.sol}
**Como pensar.** $P(b)$: instancia em $b$ e usa $b=b$. A unicidade: os dois são iguais a $b$.

```{.fitch seq="forall x ((P(x) -> x = b) /\ (x = b -> P(x))) |- P(b) /\ forall x forall y ((P(x) /\ P(y)) -> x = y)"}
forall x ((P(x) -> x = b) /\ (x = b -> P(x)))
---
(P(b) -> b = b) /\ (b = b -> P(b)) ; AE, 1
b = b -> P(b) ; &E, 2
b = b ; =I
P(b) ; ->E, 3, 4
|> [v]
||> [u]
|||> P(v) /\ P(u)
|||  (P(v) -> v = b) /\ (v = b -> P(v)) ; AE, 1
|||  P(v) -> v = b ; &E, 7
|||  P(v) ; &E, 6
|||  v = b ; ->E, 8, 9
|||  (P(u) -> u = b) /\ (u = b -> P(u)) ; AE, 1
|||  P(u) -> u = b ; &E, 11
|||  P(u) ; &E, 6
|||  u = b ; ->E, 12, 13
|||  u = u ; =I
|||  b = u ; =E, 14, 15
|||  v = u ; =E, 16, 10
||  (P(v) /\ P(u)) -> v = u ; ->I, 6-17
|  forall y ((P(v) /\ P(y)) -> v = y) ; AI, 6-18
forall x forall y ((P(x) /\ P(y)) -> x = y) ; AI, 6-19
P(b) /\ forall x forall y ((P(x) /\ P(y)) -> x = y) ; &I, 5, 20
```

(a folha oficial escreve «$\land$I, 6» nas linhas 9 e 13; é $\land$E; é gralha)
:::
::::

:::: {.ex #ex-4-5-a .extra teste="Q4"}
**4.5 (a)** --- tirar um ∃ das premissas

Seja $\Sigma$ um conjunto de fórmulas onde $x$ não é livre, e $x$ não livre em $\varphi$. Mostra: se $\Sigma\cup\{\varphi\}\vdash\psi$ e $x$ não é livre em $\psi$, então $\Sigma\cup\{\exists x\,\varphi\}\vdash\psi$.

**Lê antes:** {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**Como pensar.** Usa a dedução dada dentro de uma caixa de $\exists$E.

Pelo lema da dedução, de $\Sigma\cup\{\varphi\}\vdash\psi$ vem $\Sigma\vdash\varphi\to\psi$. Essa dedução não usa $x$ livre em $\Sigma$. Com $\exists x\,\varphi$ e $v$ uma variável que não ocorre nela:

```{.fitch seq="exists x phi, phi -> psi |- psi" naolivre="phi:x psi:x"}
exists x phi
phi -> psi
---
|> [v] phi[v/x]
|  psi ; ->E, 2, 3
psi ; EE, 1, 3-4
```

Como $x$ não é livre em $\varphi$, $\varphi[v/x]$ é $\varphi$. A conclusão $\psi$ não tem $v$, por isso o $\exists$E é permitido. Logo $\Sigma\cup\{\exists x\,\varphi\}\vdash\psi$. ∎ (A folha oficial não resolve a 4.5.)
:::
::::

:::: {.ex #ex-4-5-b .extra teste="Q4"}
**4.5 (b)** --- ∃ na premissa e na conclusão

Com $x$ não livre em $\Sigma$ nem em $\varphi$, mostra: se $\Sigma\cup\{\varphi\}\vdash\psi$, então $\Sigma\cup\{\exists x\,\varphi\}\vdash\exists x\,\psi$.

**Lê antes:** {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**Como pensar.** Igual à (a), mas faz $\exists$I antes de fechar a caixa.

Pelo lema da dedução, de $\Sigma\cup\{\varphi\}\vdash\psi$ vem $\Sigma\vdash\varphi\to\psi$. Essa dedução não usa $x$ livre em $\Sigma$. Com $\exists x\,\varphi$ e $v$ uma variável que não ocorre nela:

```{.fitch seq="exists x phi, phi -> psi |- exists x psi" naolivre="phi:x"}
exists x phi
phi -> psi
---
|> [v] phi[v/x]
|  psi ; ->E, 2, 3
|  exists x psi ; EI, 4
exists x psi ; EE, 1, 3-5
```

Aqui $\psi$ pode ter $x$ livre: o $\exists$I ($t:=x$) liga-o, e $\exists x\,\psi$ já pode sair da caixa. ∎
:::
::::

# 4/1 Teorema ou não

::: {.guia}
**O que sai.** Q5 do Teste 125 (4 valores): duas fórmulas com $\varphi,\psi$ genéricas. Para cada uma: dedução, ou uma estrutura onde é falsa.

1. **Decide primeiro.** Experimenta um domínio $\{1,2\}$ com $\varphi=P(x)$, $\psi=Q(x)$ (ou com duas variáveis, $x=y$). Tenta antecedente verdadeiro e consequente falso.
2. Suspeitos (não são teoremas): $\forall$ a partir de $\exists$; $\exists$ a distribuir sobre $\land$; $\forall$ sobre $\lor$; trocar $\forall x\exists y$ por $\exists y\forall x$.
3. Seguros (são teoremas): $\exists y\forall x\Rightarrow\forall x\exists y$; De Morgan dos quantificadores; $\forall$ sobre $\land$, $\exists$ sobre $\lor$.
4. **Se é teorema**, escreve a dedução com $\varphi[v/x]$. Vale para quaisquer fórmulas.
5. **Se não é**, escreve: a linguagem $\mathcal{L}$, as fórmulas, a estrutura $\mathcal{A}$, e verifica antecedente e consequente. Termina com «pela correção, não é teorema».

**Lê antes:** {{ler:Aulas 16-17/Correção (integridade) de DN}}, {{ler:Aula 12/Relação de satisfação}}
:::

:::: {.ex #ex-4-6-a .essencial teste="Q5"}
**4.6 (a)** --- ∀ distribui sobre →

Teorema ou não (quaisquer $\varphi,\psi$)? Justifica.

$$\forall x\,(\varphi\to\psi)\to(\forall x\,\varphi\to\forall x\,\psi)$$

**Lê antes:** {{ler:Aulas 16-17/Correção (integridade) de DN}}, {{ler:Aula 14/Quantificador universal}}, {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**Como pensar.** Dois $\to$I e uma caixa de $v$.

**É teorema.**

```{.fitch seq="|- forall x (phi -> psi) -> (forall x phi -> forall x psi)"}
|> forall x (phi -> psi)
||> forall x phi
|||> [v] phi[v/x] ; AE, 2
|||  phi[v/x] -> psi[v/x] ; AE, 1
|||  psi[v/x] ; ->E, 4, 3
||  forall x psi ; AI, 3-5
|  forall x phi -> forall x psi ; ->I, 2-6
forall x (phi -> psi) -> (forall x phi -> forall x psi) ; ->I, 1-7
```

(a folha oficial escreve «$\forall$I, 3, 5»; é a caixa 3--5)
:::
::::

:::: {.ex #ex-4-6-b .essencial teste="Q5"}
**4.6 (b)** --- teorema ou não?

For each of the following formulas, indicate whether or not it is a 1st order logic theorem, whatever the formulas $\varphi$ and $\psi$. Justify, in the first case, showing that there is a natural deduction of the respective formula or, in the second case, indicating a language $\mathcal{L}$, formulas $\psi$ and $\varphi$ from $\mathcal{L}$ and a structure $\mathcal{A}=(A,\cdot^{\mathcal{A}})$ of $\mathcal{L}$, such that $\mathcal{A}$ is not a model of the corresponding formula.

*(Aqui treinas só a alínea (b).)*

**(b)** $(\forall x\,\varphi\to\forall x\,\psi)\to\forall x\,(\varphi\to\psi)$

*Tens de entregar:* "é teorema", com a dedução em notação de Fitch; ou "não é teorema", com a linguagem, as fórmulas, a estrutura e a prova de que a fórmula é falsa nela.

**Lê antes:** {{ler:Aulas 16-17/Correção (integridade) de DN}}, {{ler:Aula 12/Relação de satisfação}}

::: {.sol}
**(b)**

**Passo 1: ver o que a tornaria falsa.** Antecedente verdadeiro e consequente falso:

- $\forall x\,(\varphi\to\psi)$ falsa: alguém tem $\varphi$ e não tem $\psi$;
- $\forall x\,\varphi\to\forall x\,\psi$ verdadeira. O caminho mais fácil é ter $\forall x\,\varphi$ falsa: alguém não tem $\varphi$.

**Passo 2: dá para ter as duas coisas?** Sim, com dois elementos: 1 tem $P$ e não tem $Q$; 2 não tem $P$. Logo não é teorema.

**Passo 3: ligar a estrutura à dedução.** A estrutura mostra que a fórmula não é válida. É a correção (o que se deduz é válido) que permite concluir que não há dedução.

::: {.guia}
**Escreves no teste:** Não é teorema. $\mathcal{L}$ com $\mathcal{R}_1=\{P,Q\}$, $\varphi=P(x)$, $\psi=Q(x)$; $\mathcal{A}$ com $A=\{1,2\}$, $P^{\mathcal{A}}=\{1\}$, $Q^{\mathcal{A}}=\emptyset$; $s$ qualquer.

- $2\notin P^{\mathcal{A}}$, logo $\mathcal{A}\not\models_s\forall x\,P(x)$ e $\mathcal{A}\models_s\forall x\,P(x)\to\forall x\,Q(x)$.
- $1\in P^{\mathcal{A}}$ e $1\notin Q^{\mathcal{A}}$, logo $\mathcal{A}\not\models_{s[1/x]}P(x)\to Q(x)$ e $\mathcal{A}\not\models_s\forall x\,(P(x)\to Q(x))$.

O antecedente é verdadeiro e o consequente é falso: $\mathcal{A}$ não é modelo da fórmula. Logo a fórmula não é válida e, pela correção, não é teorema.
:::
:::
::::

:::: {.ex #ex-4-6-c .essencial teste="Q5"}
**4.6 (c)** --- ∀(→) dá ∃ → ∃

Teorema ou não (quaisquer $\varphi,\psi$)? Justifica.

$$\forall x\,(\varphi\to\psi)\to(\exists x\,\varphi\to\exists x\,\psi)$$

**Lê antes:** {{ler:Aulas 16-17/Correção (integridade) de DN}}, {{ler:Aula 14/Quantificador universal}}, {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**Como pensar.** $\exists$E na segunda hipótese, $\forall$E com o mesmo $v$.

**É teorema.**

```{.fitch seq="|- forall x (phi -> psi) -> (exists x phi -> exists x psi)"}
|> forall x (phi -> psi)
||> exists x phi
|||> [v] phi[v/x]
|||  phi[v/x] -> psi[v/x] ; AE, 1
|||  psi[v/x] ; ->E, 4, 3
|||  exists x psi ; EI, 5
||  exists x psi ; EE, 2, 3-6
|  exists x phi -> exists x psi ; ->I, 2-7
forall x (phi -> psi) -> (exists x phi -> exists x psi) ; ->I, 1-8
```
:::
::::

:::: {.ex #ex-4-6-d .essencial teste="Q5b"}
**4.6 (d)** --- teorema ou não?

For each of the following formulas, indicate whether or not it is a 1st order logic theorem, whatever the formulas $\varphi$ and $\psi$. Justify, in the first case, showing that there is a natural deduction of the respective formula or, in the second case, indicating a language $\mathcal{L}$, formulas $\psi$ and $\varphi$ from $\mathcal{L}$ and a structure $\mathcal{A}=(A,\cdot^{\mathcal{A}})$ of $\mathcal{L}$, such that $\mathcal{A}$ is not a model of the corresponding formula.

*(Aqui treinas só a alínea (d).)*

**(d)** $(\exists x\,\varphi\to\forall x\,\psi)\to\forall x\,(\varphi\to\psi)$

*Tens de entregar:* "é teorema", com a dedução em notação de Fitch; ou "não é teorema", com a linguagem, as fórmulas, a estrutura e a prova de que a fórmula é falsa nela.

**Lê antes:** {{ler:Aulas 16-17/Correção (integridade) de DN}}, {{ler:Aula 14/Quantificador universal}}, {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**(d)**

**Passo 1: decidir.** Tenta torná-la falsa. Era preciso alguém com $\varphi$ e sem $\psi$. Mas se alguém tem $\varphi$, então $\exists x\,\varphi$ é verdadeira e o antecedente obriga todos a ter $\psi$. Não dá: é teorema. Este raciocínio já é a dedução.

**Passo 2: abrir de fora para dentro.** $\to$: supõe o antecedente (linha 1). $\forall$: caixa com $v$ nova. $\to$: supõe $\varphi[v/x]$ (linha 2). Falta chegar a $\psi[v/x]$.

**Passo 3: o meio.** De $\varphi[v/x]$ sai $\exists x\,\varphi$ (linha 3). Com a linha 1 sai $\forall x\,\psi$ (linha 4). Em particular, $\psi[v/x]$ (linha 5).

**Passo 4: fechar.** $\to$I (6), $\forall$I (7), $\to$I (8).

::: {.guia}
**Escreves no teste:** É teorema.

```{.fitch seq="|- (exists x phi -> forall x psi) -> forall x (phi -> psi)"}
|> exists x phi -> forall x psi
||> [v]
|||> phi[v/x]
|||  exists x phi ; EI, 2
|||  forall x psi ; ->E, 1, 3
|||  psi[v/x] ; AE, 4
||  phi[v/x] -> psi[v/x] ; ->I, 2-5
|  forall x (phi -> psi) ; AI, 2-6
(exists x phi -> forall x psi) -> forall x (phi -> psi) ; ->I, 1-7
```
:::

**Extra (não era pedido)**

Se comparares com a resolução oficial: a linha 7 tem lá $\forall$E, mas é $\forall$I. É gralha.
:::
::::

:::: {.ex #ex-4-6-e .essencial teste="Q5"}
**4.6 (e)** --- ∀∃(∨) não dá ∃∀(∧)

Teorema ou não (quaisquer $\varphi,\psi$)? Justifica.

$$\forall x\exists y\,(\varphi\lor\psi)\to\exists x\forall y\,(\varphi\land\psi)$$

**Lê antes:** {{ler:Aulas 16-17/Correção (integridade) de DN}}, {{ler:Aula 12/Relação de satisfação}}

::: {.sol}
**Como pensar.** O antecedente é fraco ($\lor$), o consequente é forte ($\land$). Basta um elemento.

**Não é teorema.** $\mathcal{R}_1=\{P,Q\}$, $\varphi=P(x)$, $\psi=Q(x)$, $\mathcal{A}=(\{1\},\cdot^{\mathcal{A}})$ com $P^{\mathcal{A}}=\emptyset$, $Q^{\mathcal{A}}=\{1\}$.

- Para $a=1$ há $b=1$ com $\mathcal{A}\models_{s[a/x][b/y]}P(x)\lor Q(x)$ (porque $1\in Q^{\mathcal{A}}$). Antecedente verdadeiro.
- Para $a=1$ e $b=1$, $1\notin P^{\mathcal{A}}$, logo $P(x)\land Q(x)$ é falsa. Consequente falso.

A fórmula é falsa em $\mathcal{A}$, logo não é válida; pela correção, não é teorema.
:::
::::

:::: {.ex #ex-4-6-f .essencial teste="Q5"}
**4.6 (f)** --- teorema ou não?

For each of the following formulas, indicate whether or not it is a 1st order logic theorem, whatever the formulas $\varphi$ and $\psi$. Justify, in the first case, showing that there is a natural deduction of the respective formula or, in the second case, indicating a language $\mathcal{L}$, formulas $\psi$ and $\varphi$ from $\mathcal{L}$ and a structure $\mathcal{A}=(A,\cdot^{\mathcal{A}})$ of $\mathcal{L}$, such that $\mathcal{A}$ is not a model of the corresponding formula.

*(Aqui treinas só a alínea (f).)*

**(f)** $\forall x\,(\psi\lor\varphi)\to\neg\exists x\,(\neg\psi\land\neg\varphi)$

*Tens de entregar:* "é teorema", com a dedução em notação de Fitch; ou "não é teorema", com a linguagem, as fórmulas, a estrutura e a prova de que a fórmula é falsa nela.

**Lê antes:** {{ler:Aulas 16-17/Correção (integridade) de DN}}, {{ler:Aula 14/Quantificador universal}}, {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**(f)**

**Passo 1: decidir.** Tenta torná-la falsa. Era preciso todos terem $\psi$ ou $\varphi$ e, ao mesmo tempo, alguém não ter nenhuma. Não dá: é teorema.

**Passo 2: abrir de fora para dentro.** $\to$: supõe $\forall x\,(\psi\lor\varphi)$ (linha 1). $\neg$: supõe $\exists x\,(\neg\psi\land\neg\varphi)$ (linha 2) e procura $\mathbf{F}$.

**Passo 3: usar o $\exists$ antes do $\forall$.** Abre a caixa com $u$ nova e $\neg\psi[u/x]\land\neg\varphi[u/x]$ (linha 3). Só agora se usa a linha 1, com esse $u$ (linha 4).

**Passo 4: dois casos.** De $\psi[u/x]\lor\varphi[u/x]$, cada caso contradiz uma metade da linha 3 (linhas 5--7 e 8--10). O $\lor$E junta-os (linha 11).

**Passo 5: sair.** $\mathbf{F}$ não tem $u$: sai com $\exists$E (12). Depois $\neg$I (13) e $\to$I (14).

::: {.guia}
**Escreves no teste:** É teorema.

```{.fitch seq="|- forall x (psi \/ phi) -> ~exists x (~psi /\ ~phi)"}
|> forall x (psi \/ phi)
||> exists x (~psi /\ ~phi)
|||> [u] ~psi[u/x] /\ ~phi[u/x]
|||  psi[u/x] \/ phi[u/x] ; AE, 1
||||> psi[u/x]
||||  ~psi[u/x] ; &E, 3
||||  F ; FI, 5, 6
||||> phi[u/x]
||||  ~phi[u/x] ; &E, 3
||||  F ; FI, 8, 9
|||  F ; vE, 4, 5-7, 8-10
||  F ; EE, 2, 3-11
|  ~exists x (~psi /\ ~phi) ; ~I, 2-12
forall x (psi \/ phi) -> ~exists x (~psi /\ ~phi) ; ->I, 1-13
```
:::
:::
::::

:::: {.ex #ex-4-6-g .extra teste="Q5"}
**4.6 (g)** --- (∀ ∨ ∀) dá ∃(∨)

Teorema ou não (quaisquer $\varphi,\psi$)? Justifica.

$$(\forall x\,\psi\lor\forall x\,\varphi)\to\exists x\,(\psi\lor\varphi)$$

**Lê antes:** {{ler:Aulas 16-17/Correção (integridade) de DN}}, {{ler:Aula 14/Quantificador universal}}, {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**Como pensar.** $\lor$E. Em cada caso instancia com um $v$ qualquer (o domínio não é vazio).

**É teorema.**

```{.fitch seq="|- (forall x psi \/ forall x phi) -> exists x (psi \/ phi)"}
|> forall x psi \/ forall x phi
||> forall x psi
||  psi[v/x] ; AE, 2
||  psi[v/x] \/ phi[v/x] ; vI, 3
||  exists x (psi \/ phi) ; EI, 4
||> forall x phi
||  phi[v/x] ; AE, 6
||  psi[v/x] \/ phi[v/x] ; vI, 7
||  exists x (psi \/ phi) ; EI, 8
|  exists x (psi \/ phi) ; vE, 1, 2-5, 6-9
(forall x psi \/ forall x phi) -> exists x (psi \/ phi) ; ->I, 1-10
```

(a folha oficial cita «$\lor$E, 1, 2–6, 7–11»; os números estão desalinhados; é gralha)
:::
::::

:::: {.ex #ex-4-6-h .essencial teste="Q5"}
**4.6 (h)** --- teorema ou não?

For each of the following formulas, indicate whether or not it is a 1st order logic theorem, whatever the formulas $\varphi$ and $\psi$. Justify, in the first case, showing that there is a natural deduction of the respective formula or, in the second case, indicating a language $\mathcal{L}$, formulas $\psi$ and $\varphi$ from $\mathcal{L}$ and a structure $\mathcal{A}=(A,\cdot^{\mathcal{A}})$ of $\mathcal{L}$, such that $\mathcal{A}$ is not a model of the corresponding formula.

*(Aqui treinas só a alínea (h).)*

**(h)** $\forall x\exists y\,\psi\to\exists y\forall x\,\psi$

*Tens de entregar:* "é teorema", com a dedução em notação de Fitch; ou "não é teorema", com a linguagem, as fórmulas, a estrutura e a prova de que a fórmula é falsa nela.

**Lê antes:** {{ler:Aulas 16-17/Correção (integridade) de DN}}, {{ler:Aula 12/Relação de satisfação}}

::: {.sol}
**(h)**

**Passo 1: ver o que a tornaria falsa.** Antecedente verdadeiro e consequente falso:

- $\forall x\exists y\,\psi$ verdadeira: cada $x$ tem o seu $y$, que pode mudar com o $x$;
- $\exists y\forall x\,\psi$ falsa: não há um $y$ que sirva para todos os $x$ ao mesmo tempo.

**Passo 2: dá para ter as duas coisas?** Sim: basta que o par de cada um seja ele próprio. Com $\psi$ igual a $x=y$ e dois elementos, 1 só serve para 1 e 2 só serve para 2. Logo não é teorema.

**Passo 3: ligar a estrutura à dedução.** Como na (b): não é válida, logo, pela correção, não há dedução.

::: {.guia}
**Escreves no teste:** Não é teorema. $\mathcal{L}$ uma linguagem com igualdade, sem outros símbolos; $\psi$ é a fórmula $x=y$ ($\varphi$ não aparece na fórmula); $\mathcal{A}$ com $A=\{1,2\}$; $s$ qualquer.

- Para todo $a\in A$ existe $b\in A$ com $a=b$: é $b=a$. Logo $\mathcal{A}\models_s\forall x\exists y\,x=y$.
- Nenhum $b\in A$ é igual a todos os $a\in A$: se $b=1$, falha $a=2$; se $b=2$, falha $a=1$. Logo $\mathcal{A}\not\models_s\exists y\forall x\,x=y$.

O antecedente é verdadeiro e o consequente é falso: $\mathcal{A}$ não é modelo da fórmula. Logo a fórmula não é válida e, pela correção, não é teorema.
:::

**Extra (não era pedido)**

A resolução oficial usa $P^{\mathcal{A}}=\{(1,2),(2,1)\}$, que também serve. No fim diz que $\forall x\exists y\,\psi$ falha; o que falha é $\exists y\forall x\,\psi$. É gralha.
:::
::::

:::: {.ex #ex-4-6-i .essencial teste="Q5"}
**4.6 (i)** --- ∃ não distribui sobre ∧

Teorema ou não (quaisquer $\varphi,\psi$)? Justifica.

$$(\exists x\,\psi\land\exists x\,\varphi)\to\exists x\,(\psi\land\varphi)$$

**Lê antes:** {{ler:Aulas 16-17/Correção (integridade) de DN}}, {{ler:Aula 12/Relação de satisfação}}

::: {.sol}
**Como pensar.** As duas testemunhas podem ser diferentes.

**Não é teorema.** $\psi=P(x)$, $\varphi=Q(x)$, $\mathcal{A}=(\{1,2\},\cdot^{\mathcal{A}})$, $P^{\mathcal{A}}=\{1\}$, $Q^{\mathcal{A}}=\{2\}$.

- Testemunhas $1$ e $2$: o antecedente é verdadeiro.
- Nem $1$ nem $2$ está em $P^{\mathcal{A}}$ e em $Q^{\mathcal{A}}$. Consequente falso.

A fórmula é falsa em $\mathcal{A}$, logo não é válida; pela correção, não é teorema.
:::
::::

:::: {.ex #ex-4-6-j .essencial teste="Q5a"}
**4.6 (j)** --- ¬∧¬ dá ¬(∧)

Teorema ou não (quaisquer $\varphi,\psi$)? Justifica.

$$\exists x\,(\neg\psi\land\neg\varphi)\to\exists x\,\neg(\psi\land\varphi)$$

**Lê antes:** {{ler:Aulas 16-17/Correção (integridade) de DN}}, {{ler:Aula 14/Quantificador universal}}, {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**Como pensar.** $\exists$E e um $\neg$I.

**É teorema.**

```{.fitch seq="|- exists x (~psi /\ ~phi) -> exists x ~(psi /\ phi)"}
|> exists x (~psi /\ ~phi)
||> [v] ~psi[v/x] /\ ~phi[v/x]
|||> psi[v/x] /\ phi[v/x]
|||  ~psi[v/x] ; &E, 2
|||  psi[v/x] ; &E, 3
|||  F ; FI, 4, 5
||  ~(psi[v/x] /\ phi[v/x]) ; ~I, 3-6
||  exists x ~(psi /\ phi) ; EI, 7
|  exists x ~(psi /\ phi) ; EE, 1, 2-8
exists x (~psi /\ ~phi) -> exists x ~(psi /\ phi) ; ->I, 1-9
```

No Teste 125 (5a) pede-se a **recíproca**, que não é teorema: $\neg(\varphi\land\psi)$ só diz que uma delas falha.
:::
::::

:::: {.ex #ex-4-6-k .essencial teste="Q5"}
**4.6 (k)** --- igual à (c), letras trocadas

Teorema ou não (quaisquer $\varphi,\psi$)? Justifica.

$$\forall x\,(\psi\to\varphi)\to(\exists x\,\psi\to\exists x\,\varphi)$$

**Lê antes:** {{ler:Aulas 16-17/Correção (integridade) de DN}}, {{ler:Aula 14/Quantificador universal}}, {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**Como pensar.** É a (c) com $\psi$ e $\varphi$ trocadas.

**É teorema.**

```{.fitch seq="|- forall x (psi -> phi) -> (exists x psi -> exists x phi)"}
|> forall x (psi -> phi)
||> exists x psi
|||> [v] psi[v/x]
|||  psi[v/x] -> phi[v/x] ; AE, 1
|||  phi[v/x] ; ->E, 4, 3
|||  exists x phi ; EI, 5
||  exists x phi ; EE, 2, 3-6
|  exists x psi -> exists x phi ; ->I, 2-7
forall x (psi -> phi) -> (exists x psi -> exists x phi) ; ->I, 1-8
```
:::
::::

:::: {.ex #ex-4-6-l .extra teste="Q5"}
**4.6 (l)** --- ∃∃ não dá ∀∃

Teorema ou não (quaisquer $\varphi,\psi$)? Justifica.

$$\exists x\exists y\,(\varphi\lor\psi)\to\forall y\exists x\,(\varphi\lor\psi)$$

**Lê antes:** {{ler:Aulas 16-17/Correção (integridade) de DN}}, {{ler:Aula 12/Relação de satisfação}}

::: {.sol}
**Como pensar.** Um par bom não chega para todos os $y$.

**Não é teorema.** $\mathcal{R}_1=\{Q\}$, $\mathcal{R}_2=\{P\}$, $\varphi=P(x,y)$, $\psi=Q(x)$, $\mathcal{A}=(\{1,2\},\cdot^{\mathcal{A}})$, $P^{\mathcal{A}}=\{(1,1)\}$, $Q^{\mathcal{A}}=\emptyset$.

- $(1,1)\in P^{\mathcal{A}}$: o antecedente é verdadeiro.
- Para $y=2$ não há $a$ com $(a,2)\in P^{\mathcal{A}}$, e $Q$ é vazio. Consequente falso.

A fórmula é falsa em $\mathcal{A}$, logo não é válida; pela correção, não é teorema.
:::
::::

:::: {.ex #ex-4-6-m .essencial teste="Q5"}
**4.6 (m)** --- ∃∀ dá ∃∃

Teorema ou não (quaisquer $\varphi,\psi$)? Justifica.

$$\exists x\forall y\,\psi\to\exists x\exists y\,\psi$$

**Lê antes:** {{ler:Aulas 16-17/Correção (integridade) de DN}}, {{ler:Aula 14/Quantificador universal}}, {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**Como pensar.** $\exists$E, depois $\forall$E com um $u$ qualquer.

**É teorema.**

```{.fitch seq="|- exists x forall y psi -> exists x exists y psi"}
|> exists x forall y psi
||> [v] (forall y psi)[v/x]
||  psi[v/x][u/y] ; AE, 2
||  exists y psi[v/x] ; EI, 3
||  exists x exists y psi ; EI, 4
|  exists x exists y psi ; EE, 1, 2-5
exists x forall y psi -> exists x exists y psi ; ->I, 1-6
```
:::
::::

:::: {.ex #ex-4-6-n .extra teste="Q5"}
**4.6 (n)** --- ∀∃ não dá ∃∀

Teorema ou não (quaisquer $\varphi,\psi$)? Justifica.

$$\forall x\exists y\,(\varphi\land\psi)\to\exists x\forall y\,(\varphi\land\psi)$$

**Lê antes:** {{ler:Aulas 16-17/Correção (integridade) de DN}}, {{ler:Aula 12/Relação de satisfação}}

::: {.sol}
**Como pensar.** Relação «ser diferente» em $\{1,2\}$.

**Não é teorema.** $\mathcal{R}_2=\{P,Q\}$, $\varphi=P(x,y)$, $\psi=Q(x,y)$, $\mathcal{A}=(\{1,2\},\cdot^{\mathcal{A}})$, $P^{\mathcal{A}}=Q^{\mathcal{A}}=\{(1,2),(2,1)\}$.

- Cada $a$ tem um $b$ (o outro). Antecedente verdadeiro.
- Nenhum $a$ está relacionado com os dois elementos (falha $(a,a)$). Consequente falso.

A fórmula é falsa em $\mathcal{A}$, logo não é válida; pela correção, não é teorema.
:::
::::

:::: {.ex #ex-4-6-o .essencial teste="Q5"}
**4.6 (o)** --- ∀(→¬) dá ¬∃(∧)

Teorema ou não (quaisquer $\varphi,\psi$)? Justifica.

$$\forall x\,(\psi\to\neg\varphi)\to\neg\exists x\,(\psi\land\varphi)$$

**Lê antes:** {{ler:Aulas 16-17/Correção (integridade) de DN}}, {{ler:Aula 14/Quantificador universal}}, {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**Como pensar.** $\neg$I sobre o $\exists$, depois $\exists$E com conclusão $\mathbf{F}$.

**É teorema.**

```{.fitch seq="|- forall x (psi -> ~phi) -> ~exists x (psi /\ phi)"}
|> forall x (psi -> ~phi)
||> exists x (psi /\ phi)
|||> [v] psi[v/x] /\ phi[v/x]
|||  psi[v/x] -> ~phi[v/x] ; AE, 1
|||  psi[v/x] ; &E, 3
|||  ~phi[v/x] ; ->E, 4, 5
|||  phi[v/x] ; &E, 3
|||  F ; FI, 6, 7
||  F ; EE, 2, 3-8
|  ~exists x (psi /\ phi) ; ~I, 2-9
forall x (psi -> ~phi) -> ~exists x (psi /\ phi) ; ->I, 1-10
```
:::
::::

:::: {.ex #ex-4-6-p .essencial teste="Q5"}
**4.6 (p)** --- (∃ ∨ ∃) não dá ∃(∧)

Teorema ou não (quaisquer $\varphi,\psi$)? Justifica.

$$(\exists x\,\varphi\lor\exists x\,\psi)\to\exists x\,(\varphi\land\psi)$$

**Lê antes:** {{ler:Aulas 16-17/Correção (integridade) de DN}}, {{ler:Aula 12/Relação de satisfação}}

::: {.sol}
**Como pensar.** Só uma das duas é verdadeira.

**Não é teorema.** $\varphi=P(x)$, $\psi=Q(x)$, $\mathcal{A}=(\{1\},\cdot^{\mathcal{A}})$, $P^{\mathcal{A}}=\{1\}$, $Q^{\mathcal{A}}=\emptyset$.

- $\exists x\,P(x)$ é verdadeira, logo o antecedente também.
- $1\notin Q^{\mathcal{A}}$, logo $\exists x\,(P(x)\land Q(x))$ é falsa.

A fórmula é falsa em $\mathcal{A}$, logo não é válida; pela correção, não é teorema.
:::
::::

:::: {.ex #ex-4-6-q .essencial teste="Q5"}
**4.6 (q)** --- ∀(¬ψ→φ) e contrapositiva

Teorema ou não (quaisquer $\varphi,\psi$)? Justifica.

$$\forall x\,(\neg\psi\to\varphi)\to(\exists x\,\neg\varphi\to\exists x\,\psi)$$

**Lê antes:** {{ler:Aulas 16-17/Correção (integridade) de DN}}, {{ler:Aula 14/Quantificador universal}}, {{ler:Aula 14/Quantificador existencial}}

::: {.sol}
**Como pensar.** Para $\psi[v/x]$: supõe $\neg\psi[v/x]$, chega a $\mathbf{F}$, e $\neg$E.

**É teorema.**

```{.fitch seq="|- forall x (~psi -> phi) -> (exists x ~phi -> exists x psi)"}
|> forall x (~psi -> phi)
||> exists x ~phi
|||> [v] ~phi[v/x]
|||  ~psi[v/x] -> phi[v/x] ; AE, 1
||||> ~psi[v/x]
||||  phi[v/x] ; ->E, 4, 5
||||  F ; FI, 3, 6
|||  ~~psi[v/x] ; ~I, 5-7
|||  psi[v/x] ; ~E, 8
|||  exists x psi ; EI, 9
||  exists x psi ; EE, 2, 3-10
|  exists x ~phi -> exists x psi ; ->I, 2-11
forall x (~psi -> phi) -> (exists x ~phi -> exists x psi) ; ->I, 1-12
```

(na última linha a folha oficial escreve $\forall x(\psi\to\phi)$; falta o $\neg$; é gralha)
:::
::::

:::: {.ex #ex-4-6-r .extra teste="Q5"}
**4.6 (r)** --- negar uma implicação

Teorema ou não (quaisquer $\varphi,\psi$)? Justifica.

$$\neg(\forall x\exists y\,\psi\to\exists y\forall x\,\psi)$$

**Lê antes:** {{ler:Aulas 16-17/Correção (integridade) de DN}}, {{ler:Aula 12/Relação de satisfação}}

::: {.sol}
**Como pensar.** Para a negação falhar, a implicação tem de ser verdadeira: antecedente falso.

**Não é teorema.** $\mathcal{R}_2=\{P\}$, $\psi=P(x,y)$, $\mathcal{A}=(\{1,2\},\cdot^{\mathcal{A}})$, $P^{\mathcal{A}}=\emptyset$.

- Nenhum $b$ serve para $a=1$, logo $\forall x\exists y\,P(x,y)$ é falsa.
- Então $\forall x\exists y\,P(x,y)\to\exists y\forall x\,P(x,y)$ é verdadeira e a sua negação é falsa.

A fórmula é falsa em $\mathcal{A}$, logo não é válida; pela correção, não é teorema.

Cuidado: «$\to$ não é teorema» não quer dizer «$\neg(\ldots)$ é teorema». Aqui nenhuma das duas é.
:::
::::

:::: {.ex #ex-4-7-a .extra teste="Q5"}
**4.7 (a)** --- satisfazível ou válida?

Seja $\psi$ uma proposição. Compara: (1) há $\mathcal{A}$ e $s$ com $\mathcal{A}\not\models_s\neg\psi$; (2) $\psi$ é válida. São equivalentes, ou só uma implica a outra?

**Lê antes:** {{ler:Aula 13/Satisfazível, válida e consequência}}

::: {.sol}
**Como pensar.** $\mathcal{A}\not\models_s\neg\psi$ é o mesmo que $\mathcal{A}\models_s\psi$.

(1) diz que $\psi$ é **satisfazível**.

- **(2) $\Rightarrow$ (1):** há estruturas (domínio não vazio). Se $\psi$ é válida, é verdadeira numa delas, logo $\mathcal{A}\not\models_s\neg\psi$.
- **(1) $\not\Rightarrow$ (2):** $\psi=P(c)$, com $\mathcal{F}_0=\{c\}$, $\mathcal{R}_1=\{P\}$. Com $P^{\mathcal{A}}=A$ é verdadeira; com $P^{\mathcal{A}}=\emptyset$ é falsa. Satisfazível mas não válida.

Só (2) implica (1).
:::
::::

:::: {.ex #ex-4-7-b .extra teste="Q5"}
**4.7 (b)** --- ⊢ e ¬ψ sempre falsa

Compara: (1) $\vdash\psi$; (2) $\neg\psi$ é falsa em todas as estruturas de $\mathcal{L}$.

**Lê antes:** {{ler:Aulas 16-17/Correção (integridade) de DN}}, {{ler:Aulas 16-17/Completude de DN (teorema de Gödel)}}

::: {.sol}
**Como pensar.** Traduz (2) para $\models\psi$ e usa correção e completude.

(2) $\iff$ para todas $\mathcal{A}$ e $s$, $\mathcal{A}\not\models_s\neg\psi$ $\iff$ $\mathcal{A}\models_s\psi$ $\iff$ $\models\psi$.

- (1) $\Rightarrow$ (2): correção ($\vdash\psi$ dá $\models\psi$).
- (2) $\Rightarrow$ (1): completude ($\models\psi$ dá $\vdash\psi$).

São **equivalentes**.
:::
::::

:::: {.ex #ex-4-7-c .extra teste="Q5"}
**4.7 (c)** --- válida contra contingente

Compara: (1) $\models\psi$; (2) há $\mathcal{A}$ e $\mathcal{B}$ com $\mathcal{A}\models\neg\psi$ e $\mathcal{B}\not\models\neg\psi$.

**Lê antes:** {{ler:Aula 13/Satisfazível, válida e consequência}}

::: {.sol}
**Como pensar.** (2) diz que $\psi$ é falsa numa estrutura e verdadeira noutra.

$\psi$ é uma proposição. $\mathcal{A}\models\neg\psi$ quer dizer que $\psi$ é falsa em $\mathcal{A}$; $\mathcal{B}\not\models\neg\psi$ quer dizer que $\psi$ é verdadeira em $\mathcal{B}$.

- (1) $\not\Rightarrow$ (2): se $\models\psi$, não há nenhuma $\mathcal{A}$ onde $\psi$ seja falsa.
- (2) $\not\Rightarrow$ (1): há $\mathcal{A}$ onde $\psi$ é falsa, logo $\not\models\psi$.

Nenhuma implica a outra: **excluem-se**. (1) diz que $\psi$ é válida; (2), que é satisfazível e não válida.
:::
::::

:::: {.ex #ex-4-8 .extra teste="Q5"}
**4.8** --- verdadeira numa, falsa noutra

Há estruturas $\mathcal{A}$, $\mathcal{B}$ com $\mathcal{A}\models_s\psi$ para todo o $s$ e $\mathcal{B}\not\models_t\psi$ para todo o $t$. Verdadeiro ou falso: $\psi$ é proposição; $\psi$ não é válida; $\neg\psi$ não é válida.

**Lê antes:** {{ler:Aula 13/Satisfazível, válida e consequência}}, {{ler:Aula 12/Relação de satisfação}}

::: {.sol}
**Como pensar.** Procura uma fórmula com variável livre que cumpra a hipótese.

- **«$\psi$ é uma proposição»: falso.** $\psi=P(x)$, $\mathcal{A}=(\{1\})$ com $P^{\mathcal{A}}=\{1\}$, $\mathcal{B}=(\{1\})$ com $P^{\mathcal{B}}=\emptyset$. A hipótese vale e $\psi$ tem $x$ livre.
- **«$\psi$ não é válida»: verdadeiro.** $\mathcal{B}\not\models_t\psi$.
- **«$\neg\psi$ não é válida»: verdadeiro.** $\mathcal{A}\models_s\psi$, logo $\mathcal{A}\not\models_s\neg\psi$.
:::
::::

:::: {.ex #ex-4-9 .extra teste="Q5"}
**4.9** --- maximal consistente é fechado para ⊢

$\Delta$ consistente é **maximal** se para toda a $\psi$: $\psi\in\Delta$ ou $\neg\psi\in\Delta$. Mostra: se $\Delta$ é maximal consistente e $\Delta\vdash\theta$, então $\theta\in\Delta$.

**Lê antes:** {{ler:Aulas 16-17/Conjuntos consistentes}}

::: {.sol}
**Como pensar.** Por absurdo: se falta $\theta$, está $\neg\theta$.

Suponhamos $\theta\notin\Delta$. Por maximalidade, $\neg\theta\in\Delta$, logo $\Delta\vdash\neg\theta$ (basta a premissa). Junta-se a dedução de $\theta$ e aplica-se $\mathbf{F}$I: $\Delta\vdash\mathbf{F}$. Contradiz a consistência. Logo $\theta\in\Delta$. ∎
:::
::::

:::: {.ex #ex-4-10 .extra teste="Q5"}
**4.10** --- conjunto completo

$\Sigma$ (proposições) é **completo** se $\psi\in\Sigma$ ou $\neg\psi\in\Sigma$ para toda a proposição $\psi$. Mostra: um $\Sigma$ consistente é completo sse, para toda a $\psi\notin\Sigma$, $\Sigma\cup\{\psi\}$ é inconsistente.

**Lê antes:** {{ler:Aulas 16-17/Conjuntos consistentes}}

::: {.sol}
**Como pensar.** Prova os dois sentidos; no segundo usa $\neg$I.

**($\Rightarrow$)** $\Sigma$ completo e $\psi\notin\Sigma$: então $\neg\psi\in\Sigma$. Em $\Sigma\cup\{\psi\}$ há $\psi$ e $\neg\psi$; $\mathbf{F}$I dá $\mathbf{F}$. Inconsistente.

**($\Leftarrow$)** Seja $\psi\notin\Sigma$. Por hipótese $\Sigma\cup\{\psi\}\vdash\mathbf{F}$, logo ($\neg$I) $\Sigma\vdash\neg\psi$. Se $\neg\psi\notin\Sigma$, então $\Sigma\cup\{\neg\psi\}\vdash\mathbf{F}$. Como $\Sigma\vdash\neg\psi$, juntando as duas deduções fica $\Sigma\vdash\mathbf{F}$: contra a consistência. Logo $\neg\psi\in\Sigma$. ∎
:::
::::
