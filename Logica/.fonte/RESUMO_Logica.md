---
title: "Lógica Computacional --- Resumo Teórico"
author: "Gonçalo Sousa"
date: "Atualizado: Semana 14 (Aulas 1--23)"
---

<!-- processado: Teoricas/Aula_01.pdf, Teoricas/Aula_02.pdf, Teoricas/Aula_03.pdf, Teoricas/Aula_04.pdf, Teoricas/Aula_05-06.pdf, Teoricas/Aula_07.pdf, Teoricas/Aula_08.pdf, Teoricas/Aula_09-10.pdf, Teoricas/Aula_11.pdf, Teoricas/Aula_12.pdf, Teoricas/Aula_13.pdf, Teoricas/Aula_14.pdf, Teoricas/Aula_16-17.pdf, Teoricas/Aula_18-19.pdf, Teoricas/Aula_20-21.pdf, Teoricas/Aula_22-23.pdf -->

*O sinal † marca matéria que não está nos slides mas faz falta para as
práticas.*

# Aula 1 --- Introdução à Lógica e Sintaxe da Lógica Proposicional

## O que é a lógica

A **lógica** estuda os princípios que distinguem um raciocínio correto de
um incorreto. O que conta é a **forma** do argumento: "todos os homens são
mortais; Sócrates é homem; logo Sócrates é mortal" é válido, mas "todos os
homens são mortais; Sócrates era mortal; logo todos os homens são
Sócrates" não é, apesar de parecido.

Uma **lógica** tem três partes:

1. uma **linguagem** (sintaxe): um alfabeto e regras para construir
   *fórmulas*;
2. uma **semântica**: o que quer dizer uma fórmula ser verdadeira (pode
   haver várias para a mesma sintaxe);
3. um **sistema de dedução**: regras para obter fórmulas a partir de
   outras. Quer-se **correto** (*sound*: tudo o que se deduz é verdadeiro)
   e, se possível, **completo** (tudo o que é verdadeiro se deduz).

O curso trata a **lógica clássica** (proposicional e de primeira ordem):
cada proposição é verdadeira ou falsa, e só uma das duas. Há outras
(intuicionista, modais...), que não entram.

## Proposições

::: {.definicao title="--- Proposição"}
Uma **proposição** é uma frase declarativa à qual se pode atribuir um
valor de verdade, **V** ou **F**, e só um. Perguntas, ordens, expressões
sem verbo e frases com variáveis livres (cujo valor depende de algo não
fixado) **não são proposições**.
:::

::: {.exemplo title="--- Exercício 1.1 (lab, proplogic.pdf), 5 das 8 alíneas"}
**(a)** "O Porto é a capital de Portugal." --- É proposição, **F**.

**(d)** "$1+2+3$" --- **Não é proposição**: é um termo (um número), não
uma afirmação.

**(c)** "Hei de comparar-te a um dia de verão?" --- **Não é proposição**:
é uma pergunta.

**(g)** "$x+y$ é um número par." --- **Não é proposição**: $x$ e $y$ são
**variáveis livres**; é verdade para $x=y=1$ e falso para $x=1,y=2$.

**(h)** "Existe um $x$ tal que $7+x$ é um número par." --- É proposição,
**V** ($x=1$). O quantificador "existe" **fecha** a variável: a frase já
não depende de nenhum $x$ de fora. (A diferença entre variável livre e
quantificada fica formal na lógica de primeira ordem.)

As alíneas (b), (e) e (f) são a mesma ideia de (a).
:::

## Conectivos lógicos

Cada proposição simples é uma **variável proposicional** ($p, q, r,
\dots$); as compostas obtêm-se com **conectivos**:

| Conectivo | Símbolo | Aridade | Outros símbolos |
|---|---|---|---|
| Conjunção ("e") | $\land$ | 2 | `&`, `&&`, $\cdot$ |
| Disjunção ("ou") | $\lor$ | 2 | `|`, `+` |
| Negação ("não") | $\neg$ | 1 | $\sim$, $\bar{\ }$, `!` |
| Implicação ("se...então") | $\to$ | 2 | $\Rightarrow$, $\supset$ |

## Linguagem da lógica proposicional

::: {.definicao title="--- Alfabeto e fórmulas"}
**Alfabeto:** um conjunto **numerável** de variáveis proposicionais
$\mathcal{V}_{Prop} = \{p, q, r, \dots, p_1, \dots\}$, os conectivos
$\land, \lor, \neg, \to$ e os parêntesis `(` e `)`.

O conjunto das **fórmulas** ($\phi, \psi, \theta, \dots$) define-se
indutivamente:

1. uma variável proposicional $p$ é uma fórmula;
2. se $\phi$ é fórmula, $(\neg\phi)$ é fórmula;
3. se $\phi$ e $\psi$ são fórmulas, $(\phi \land \psi)$, $(\phi \lor \psi)$
   e $(\phi \to \psi)$ são fórmulas.

Nada mais é fórmula. Ex.: $((p \land (\neg p)) \to (\neg(p \land (q \lor r))))$.
:::

A definição indutiva dá a **árvore sintática** de uma fórmula: a raiz é o
conectivo principal e os filhos são as fórmulas que ele combina, até às
variáveis (as folhas).

### Convenção para omitir parêntesis

- os parêntesis mais exteriores podem omitir-se;
- prioridade: $\neg$ > $\land$ > $\lor$ > $\to$;
- $\land$ e $\lor$ associam **à esquerda**; $\to$ associa **à direita**.

::: exemplo
- $\phi \land \psi \lor \theta$ abrevia $((\phi \land \psi) \lor \theta)$.
- $p \land \neg p \to \neg(p \land (q \lor r))$ é
  $((p \land (\neg p)) \to (\neg(p \land (q \lor r))))$.
- $p \to q \to r$ é $p \to (q \to r)$.
:::

::: {.definicao title="--- Subfórmula"}
As **subfórmulas imediatas** de $\psi$ são: nenhuma, se $\psi$ é uma
variável; $\phi$, se $\psi = \neg\phi$; $\phi$ e $\psi'$, se
$\psi = \phi \land \psi'$, $\phi \lor \psi'$ ou $\phi \to \psi'$.

$\phi$ é **subfórmula** de $\psi$ se é subfórmula imediata de $\psi$, ou
se é subfórmula de uma subfórmula de $\psi$ (fecho transitivo). A
própria $\psi$ não entra na lista.
:::

**Método† para a árvore e as subfórmulas.** Primeiro repõem-se os
parêntesis pela convenção, e só depois se desenha a árvore. O conectivo
**principal** (a raiz) é o de **menor prioridade** entre os que estão fora
de parêntesis. As subfórmulas leem-se nos nós da árvore **abaixo da raiz** (cada nó é uma;
uma fórmula repetida conta uma vez).

::: {.exemplo title="--- Exercício 1.3(a) (lab, proplogic.pdf)"}
**Fórmula:** $p \land \neg q \to \neg p$.

**Parêntesis.** $\neg$ primeiro: $\neg q$ e $\neg p$. Depois $\land$:
$p \land (\neg q)$. Por fim $\to$, o de menor prioridade, que é a raiz
(apesar de o $\land$ aparecer mais à esquerda):
$$\big(p \land (\neg q)\big) \to (\neg p)$$

::: center
![Árvore sintática de p ∧ ¬q → ¬p](figuras/arvore_1_3a.pdf){height=4.3cm}
:::

**Subfórmulas:** $p \land \neg q$, $\neg p$,
$p$, $\neg q$, $q$.
:::

::: {.exemplo title="--- Exercício 1.3(c) (lab, proplogic.pdf)"}
**Fórmula:** $\neg(s \to (\neg(p \to (q \lor \neg s))))$. Os parêntesis já
estão explícitos; nomeiam-se as subfórmulas de dentro para fora:
$A = q \lor \neg s$, $B = p \to A$, $C = \neg B$, $D = s \to C$,
$E = \neg D$ (a fórmula toda).

::: center
![Árvore sintática de ¬(s → ¬(p → (q ∨ ¬s)))](figuras/arvore_1_3c.pdf){height=7.6cm}
:::

**Subfórmulas:** $D = s \to \neg(p \to (q\lor\neg s))$, $s$,
$C = \neg(p \to (q \lor \neg s))$, $B = p \to (q \lor \neg s)$, $p$,
$A = q \lor \neg s$, $q$, $\neg s$. ($s$ aparece em dois nós da árvore,
mas lista-se uma vez.)
:::

::: {.exemplo title="--- Exercício 1.3(e) (lab, proplogic.pdf)"}
**Fórmula:** $(p \to q) \land (\neg r \to (q \lor (\neg p \land r)))$. O
conectivo principal é o $\land$ exterior, com dois ramos:
$L = p \to q$ e $M = \neg r \to M_2$, onde $M_2 = q \lor M_1$ e
$M_1 = \neg p \land r$.

::: center
![Árvore sintática de (p → q) ∧ (¬r → (q ∨ (¬p ∧ r)))](figuras/arvore_1_3e.pdf){height=6.6cm}
:::

**Subfórmulas:** $L = p \to q$, $p$, $q$,
$M = \neg r \to (q \lor (\neg p \land r))$, $\neg r$, $r$,
$M_2 = q \lor (\neg p \land r)$, $M_1 = \neg p \land r$, $\neg p$.
:::

::: {.pratica title="--- Linguagem e árvores sintáticas (proplogic.pdf)"}
- **1.2** --- traduzir cada fórmula para português. É mecânico: lê cada
  conectivo com a tabela da secção "Conectivos lógicos" ($\to$ = "se...
  então"). Atenção à (d) vs. (e) vs. (f): são três implicações diferentes,
  não digas o mesmo por palavras diferentes.
- **1.3 (b)** e **(d)** --- árvore sintática e subfórmulas, mesma técnica de
  (a)/(c)/(e) acima. Na (b) compara com a (a): os parêntesis mudam o
  conectivo principal.
:::

## Semântica: valorações e tabelas de verdade

::: {.definicao title="--- Valoração"}
Uma **valoração** é uma função $v : \mathcal{V}_{Prop} \to \{V, F\}$.
Estende-se às fórmulas por indução na estrutura:

1. $v(p)$ já está definido, para $p \in \mathcal{V}_{Prop}$;
2. $v(\neg\phi) = V$ sse $v(\phi) = F$;
3. $v(\phi \land \psi) = V$ sse $v(\phi) = V$ e $v(\psi) = V$;
4. $v(\phi \lor \psi) = V$ sse $v(\phi) = V$ ou $v(\psi) = V$;
5. $v(\phi \to \psi) = F$ sse $v(\phi) = V$ e $v(\psi) = F$.
:::

| $\phi$ | $\neg\phi$ | | $\phi$ | $\psi$ | $\phi\land\psi$ | | $\phi$ | $\psi$ | $\phi\lor\psi$ | | $\phi$ | $\psi$ | $\phi\to\psi$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F | V | | F | F | F | | F | F | F | | F | F | V |
| V | F | | F | V | F | | F | V | V | | F | V | V |
| | | | V | F | F | | V | F | V | | V | F | F |
| | | | V | V | V | | V | V | V | | V | V | V |

A implicação só é **falsa** com antecedente verdadeiro e consequente
falso: com antecedente **falso** é sempre verdadeira. Uma fórmula com $n$
variáveis tem $2^n$ valorações; a **tabela de verdade** tem uma linha por
valoração e calcula o valor da fórmula coluna a coluna, das subfórmulas
interiores para a exterior (como na árvore).

::: {.exemplo title="--- Exercício 1.4(b) (lab, proplogic.pdf)"}
$\neg q \land (p \to q)$ (2 variáveis, 4 linhas):

| $p$ | $q$ | $\neg q$ | $p \to q$ | $\neg q \land (p \to q)$ |
|---|---|---|---|---|
| V | V | F | V | F |
| V | F | V | F | F |
| F | V | F | V | F |
| F | F | V | V | **V** |

Só é verdadeira com $p$ e $q$ ambos falsos.
:::

::: {.exemplo title="--- Exercício 1.4(c) (lab, proplogic.pdf)"}
$(p \land q) \to \neg(p \lor q)$:

| $p$ | $q$ | $p\land q$ | $p \lor q$ | $\neg(p\lor q)$ | $(p\land q) \to \neg(p\lor q)$ |
|---|---|---|---|---|---|
| V | V | V | V | F | **F** |
| V | F | F | V | F | **V** |
| F | V | F | V | F | **V** |
| F | F | F | F | V | **V** |

Só é falsa em $p=q=V$: o antecedente é verdadeiro e o consequente falso.
Nas outras linhas o antecedente já é falso, e a implicação é verdadeira.
:::

::: {.pratica title="--- Tabelas de verdade (proplogic.pdf)"}
- **1.4 (a)** e **(d)** --- tabelas de verdade, mesma técnica de (b)/(c)
  acima. Na (d), antes de acabar, repara em que linhas o antecedente é
  verdadeiro: é aí que tudo se decide.
:::

## Satisfazibilidade, tautologias e contradições

::: {.definicao title="--- Satisfazibilidade, tautologia, contradição"}
Uma fórmula $\phi$ é:

- **satisfazível** se existe $v$ com $v(\phi) = V$ (escreve-se
  $\models_v \phi$: $v$ **satisfaz** $\phi$);
- **tautologia** se $v(\phi) = V$ para **todas** as $v$; escreve-se
  $\models \phi$ (ex.: $\models p \lor \neg p$, o terceiro excluído);
- **contradição** se $v(\phi) = F$ para **todas** as $v$; escreve-se
  $\not\models \phi$ (ex.: $\not\models p \land \neg p$).

**Insatisfazível** = contradição. Satisfazível sem ser tautologia diz-se
**contingente**.
:::

# Aula 2 --- Consequência Semântica, Equivalência e Conectivos Completos

## A relação de satisfação $\models_v$

A extensão de $v$ às fórmulas escreve-se como uma relação $\models_v$, a
notação usada daqui em diante:

::: {.definicao title="--- Relação de satisfação"}
Dada uma valoração $v$:

1. $\models_v p$ sse $v(p) = V$;
2. $\models_v \neg\phi$ sse $\not\models_v \phi$;
3. $\models_v \phi \land \psi$ sse $\models_v \phi$ e $\models_v \psi$;
4. $\models_v \phi \lor \psi$ sse $\models_v \phi$ ou $\models_v \psi$;
5. $\models_v \phi \to \psi$ sse $\not\models_v \phi$ ou $\models_v \psi$.
:::

::: exemplo
Com $v(p)=V$, $v(q)=v(r)=F$: $\models_v (p \to (q\lor r)) \lor (r \to \neg p)$,
porque basta **um** lado da disjunção, e $\models_v r \to \neg p$ já que
$\not\models_v r$. Nem é preciso avaliar o lado esquerdo.
:::

::: {.exemplo title="--- Exercício 1.5(b) (lab, proplogic.pdf)"}
Com $v(p) = V$, $v(q) = F$: $\models_v (p \lor \neg q) \land (\neg p \land q)$?

Como $v(p)=V$, $\not\models_v \neg p$, logo $\not\models_v \neg p \land q$.
Uma conjunção precisa dos dois lados, por isso
$\not\models_v (p \lor \neg q) \land (\neg p \land q)$.
:::

::: {.exemplo title="--- Exercício 1.5(e) (lab, proplogic.pdf)"}
Com $v(p) = V$, $v(q) = F$: $\models_v ((p \to q) \to p) \to p$?

- $\models_v p$ e $\not\models_v q$, logo $\not\models_v p \to q$.
- Antecedente não satisfeito: $\models_v (p\to q) \to p$.
- $\models_v (p\to q)\to p$ e $\models_v p$, logo
  $\models_v ((p\to q)\to p)\to p$.

Esta fórmula é a **Lei de Peirce**, e é tautologia: vale para qualquer
$v$, não só para esta.
:::

::: {.pratica title="--- A relação $\models_v$ (proplogic.pdf)"}
- **1.5 (a)**, **(c)** e **(d)** --- com $v(p)=V$, $v(q)=F$, avalia de
  dentro para fora, como em (b)/(e) acima.
:::

## Satisfazibilidade de um conjunto de fórmulas

::: {.definicao title="--- Satisfazibilidade de um conjunto"}
Uma valoração $v$ **satisfaz** um conjunto $\Gamma$ ($\models_v \Gamma$)
se satisfaz **todas** as suas fórmulas: $\forall \psi \in \Gamma,\
\models_v \psi$. $\Gamma$ é **satisfazível** se alguma $v$ o satisfaz.
:::

## Consequência semântica e equivalência

::: {.definicao title="--- Consequência semântica ($\\models$)"}
$\phi$ é **consequência semântica** de $\Gamma$ ($\Gamma \models \phi$) se
**toda** a valoração que satisfaz $\Gamma$ também satisfaz $\phi$.

- $\emptyset \models \phi$ escreve-se $\models \phi$: $\phi$ é tautologia.
- Se $\Gamma = \{\psi\}$, escreve-se $\psi \models \phi$.
- Se $\psi \models \phi$ **e** $\phi \models \psi$, as duas são
  **semanticamente equivalentes**, $\psi \Leftrightarrow \phi$: têm o
  mesmo valor em todas as valorações.
:::

::: {.definicao title="--- Leis de equivalência semântica"}
| Lei | Equivalência |
|---|---|
| Comutatividade | $\phi\land\psi \Leftrightarrow \psi\land\phi$ ; $\phi\lor\psi \Leftrightarrow \psi\lor\phi$ |
| Lei de De Morgan | $\neg(\phi\land\psi) \Leftrightarrow \neg\phi\lor\neg\psi$ ; $\neg(\phi\lor\psi) \Leftrightarrow \neg\phi\land\neg\psi$ |
| Associatividade | $(\phi\land\psi)\land\theta \Leftrightarrow \phi\land(\psi\land\theta)$ ; idem para $\lor$ |
| Idempotência | $\phi\lor\phi \Leftrightarrow \phi$ ; $\phi\land\phi \Leftrightarrow \phi$ |
| Distributividade | $(\phi\land\psi)\lor\theta \Leftrightarrow (\phi\lor\theta)\land(\psi\lor\theta)$ ; $(\phi\lor\psi)\land\theta \Leftrightarrow (\phi\land\theta)\lor(\psi\land\theta)$ |
| Dupla negação | $\neg\neg\phi \Leftrightarrow \phi$ |
| Implicação | $\phi\to\psi \Leftrightarrow \neg\phi\lor\psi$ |
:::

As leis transformam uma fórmula noutra equivalente sem tabela de verdade,
substituindo uma subfórmula de cada vez, como na álgebra.

::: {.definicao title="--- Leis extra para simplificar †"}
Fazem falta para **simplificar** uma fórmula até se ver o que ela é; cada
uma confirma-se com uma tabela de 2 linhas. $V$ e $F$ representam uma
fórmula sempre verdadeira e uma sempre falsa.

| Lei | Equivalência |
|---|---|
| Complementaridade | $\phi\lor\neg\phi \Leftrightarrow V$ ; $\phi\land\neg\phi \Leftrightarrow F$ |
| Elemento neutro | $\phi\lor F \Leftrightarrow \phi$ ; $\phi\land V \Leftrightarrow \phi$ |
| Elemento absorvente | $\phi\lor V \Leftrightarrow V$ ; $\phi\land F \Leftrightarrow F$ |
| Absorção | $\phi\lor(\phi\land\psi) \Leftrightarrow \phi$ ; $\phi\land(\phi\lor\psi) \Leftrightarrow \phi$ |
:::

::: {.exemplo title="--- Exercício 1.6(a) (lab, proplogic.pdf)"}
$\neg(p \to q) \Leftrightarrow p \land \neg q$, pelas leis:

$$\neg(p\to q) \overset{\text{(implicação)}}{\Leftrightarrow} \neg(\neg p \lor q)
\overset{\text{(De Morgan)}}{\Leftrightarrow} \neg\neg p \land \neg q
\overset{\text{(dupla negação)}}{\Leftrightarrow} p \land \neg q$$

Cada passo aplica **uma** lei a uma subfórmula.
:::

::: {.exemplo title="--- Exercício 1.6(e) (lab, proplogic.pdf)"}
$(p \lor q) \to r \Leftrightarrow (p \to r) \land (q \to r)$:

$$(p\lor q) \to r
\overset{\text{(implicação)}}{\Leftrightarrow} \neg(p\lor q) \lor r
\overset{\text{(De Morgan)}}{\Leftrightarrow} (\neg p \land \neg q) \lor r$$

Distributividade $(\phi\land\psi)\lor\theta \Leftrightarrow (\phi\lor\theta)\land(\psi\lor\theta)$,
com $\phi=\neg p$, $\psi=\neg q$, $\theta=r$:

$$(\neg p \land \neg q) \lor r
\overset{\text{(distributividade)}}{\Leftrightarrow} (\neg p \lor r) \land (\neg q \lor r)
\overset{\text{(implicação, 2x)}}{\Leftrightarrow} (p \to r) \land (q \to r)$$
:::

::: {.exemplo title="--- Exercício 1.8(a) e 1.8(b) (lab, proplogic.pdf)"}
**(a) $(p\to q) \land (p\to r) \Leftrightarrow p \to (q\land r)$ --- válida.**
$$(p\to q)\land(p\to r) \Leftrightarrow (\neg p\lor q)\land(\neg p\lor r)
\overset{\text{(distributividade)}}{\Leftrightarrow} \neg p \lor (q\land r)
\Leftrightarrow p \to (q\land r)$$

**(b) $(p\to r) \land (q\to r) \Leftrightarrow (p\land q) \to r$ --- NÃO é
válida.** Contraexemplo: $v(p)=V$, $v(q)=F$, $v(r)=F$.
Esquerda: $p\to r = V\to F = F$, logo $(p\to r)\land(q\to r) = F$.
Direita: $p\land q = F$, logo $(p\land q)\to r = F \to F = V$.

Distribuir $\to$ sobre o $\land$ do **consequente** vale; sobre o do
**antecedente**, não.
:::

### Classificar uma fórmula simplificando-a (Exercício 1.9)

O Exercício 1.9 pede para classificar fórmulas (tautologia, contradição ou
satisfazível) e diz o método: *"You can start by simplifying the formulas
using semantic equivalences"*. Não se faz a tabela de verdade.

::: {.definicao title="--- Método: classificar por equivalências"}
1. **Eliminar as implicações** ($\phi\to\psi \Leftrightarrow \neg\phi\lor\psi$)
   e **empurrar as negações** para dentro (De Morgan, dupla negação).
2. **Simplificar** com as leis (complementaridade, absorção, elemento
   neutro/absorvente) até a fórmula se ler logo.
3. **Ler a classificação**:
   - chegou a $V$ → **tautologia**;
   - chegou a $F$ → **contradição**;
   - chegou a outra coisa (ex.: $p\lor\neg q$) → **satisfazível** (nem
     tautologia nem contradição). O enunciado pede então **uma valoração
     que a torna verdadeira e outra que a torna falsa**: leem-se da forma
     simplificada e **confirmam-se na fórmula original**.
:::

::: {.exemplo title="--- Exercício 1.9(d) (lab, proplogic.pdf) --- tautologia"}
$$\begin{aligned}
&p \to (q \to (p \lor q)) \\
\Leftrightarrow\ & \neg p \lor (\neg q \lor (p \lor q)) && \text{(implicação, 2 vezes)}\\
\Leftrightarrow\ & (\neg p \lor p) \lor (\neg q \lor q) && \text{(associatividade e comutatividade do } \lor\text{)}\\
\Leftrightarrow\ & V \lor V && \text{(complementaridade, 2 vezes)}\\
\Leftrightarrow\ & V && \text{(elemento absorvente)}
\end{aligned}$$

Chegou a $V$: **tautologia**. (Com tudo ligado por $\lor$, os parêntesis
reorganizam-se à vontade; foi isso que juntou $\neg p$ com $p$.)
:::

::: {.exemplo title="--- Exercício 1.9(j) (lab, proplogic.pdf) --- contradição"}
O segundo conjunto é a **negação** do primeiro:
$$\neg(p \lor \neg q) \overset{\text{(De Morgan)}}{\Leftrightarrow} \neg p \land \neg\neg q \overset{\text{(dupla negação)}}{\Leftrightarrow} \neg p \land q$$
Com $X = p\lor\neg q$:
$$(p \lor \neg q) \land (\neg p \land q) \;\Leftrightarrow\; X \land \neg X \;\overset{\text{(complementaridade)}}{\Leftrightarrow}\; F$$

Chegou a $F$: **contradição**.
:::

::: {.exemplo title="--- Exercício 1.9(i) (lab, proplogic.pdf) --- satisfazível"}
$$\begin{aligned}
&(p \lor q) \to (p \land q) \\
\Leftrightarrow\ & \neg(p \lor q) \lor (p \land q) && \text{(implicação)}\\
\Leftrightarrow\ & (\neg p \land \neg q) \lor (p \land q) && \text{(De Morgan)}
\end{aligned}$$

Não simplifica mais: é verdadeira quando $p$ e $q$ são **ambos falsos** ou
**ambos verdadeiros**. **Satisfazível, nem tautologia nem contradição.**

- **Verdadeira** com $p=q=V$: $(V\lor V)\to(V\land V) = V\to V = V$.
- **Falsa** com $p=V, q=F$: $(V\lor F)\to(V\land F) = V\to F = F$.
:::

::: {.pratica title="--- Consequência e equivalência (proplogic.pdf)"}
- **1.6 (b)**, **(c)** e **(d)** --- provar as equivalências, pela tabela
  ou pelas leis (tenta pelas leis: é o que treina para o exame). Na (b),
  usa $\varphi\to\psi \Leftrightarrow \neg\varphi\lor\psi$ dos dois lados.
- **1.8 (c)** --- é válida ou não? Mesma comparação de (a)/(b) acima:
  verifica com as leis de distributividade ou encontra um contraexemplo.
- **1.9 (c)** --- classificar **pelo método acima** (simplificar com as
  leis; nada de tabela). Se não for tautologia nem contradição, dá uma
  valoração que a torna verdadeira e outra que a torna falsa.
- **1.9 (h)** --- o mesmo, com 3 variáveis. Pista: depois de eliminar as
  implicações, procura uma **absorção**.

As restantes alíneas da 1.9 ((a), (b), (e), (f), (g), (k)) são a mesma
simplificação repetida --- não precisas de as fazer todas.
:::

## Propriedades da relação $\models$

Para mostrar que uma afirmação sobre $\models$ é **verdadeira** usa-se a
definição; para mostrar que é **falsa** basta um contraexemplo concreto.

::: {.definicao title="--- Método: provar com a definição de $\\models_v$ †"}
**Para mostrar $\Gamma \models \phi$** (ou $\models \phi$, com
$\Gamma=\emptyset$):

1. "Seja $v$ uma valoração tal que $\models_v \Gamma$." (Para $\models\phi$:
   "seja $v$ uma valoração qualquer".)
2. Abrir cada fórmula pelo **conectivo principal**, com as regras 1--5 de
   $\models_v$. Quando a regra dá um **"ou"**, **separar em casos** e
   fechar cada um.
3. Chegar a $\models_v \phi$ em todos os casos e concluir: "como $v$ é
   arbitrária, $\Gamma \models \phi$." $\blacksquare$

**Por absurdo:** supõe-se $\not\models_v \phi$ e abre-se com as regras da
negação. É a mais curta quando $\phi$ é uma implicação, porque
$\not\models_v \phi\to\psi$ força $\models_v \phi$ **e**
$\not\models_v \psi$. Chegar a $\models_v \theta$ e $\not\models_v \theta$
mostra que essa $v$ não existe.

**Para mostrar que é falso:** dá-se uma **valoração concreta** e
verifica-se com as regras que $\models_v \gamma$ para cada
$\gamma\in\Gamma$ e $\not\models_v \phi$.

Regras da negação (saem das regras 2--5):

- $\not\models_v \phi\land\psi$ sse $\not\models_v \phi$ ou $\not\models_v \psi$
- $\not\models_v \phi\lor\psi$ sse $\not\models_v \phi$ e $\not\models_v \psi$
- $\not\models_v \phi\to\psi$ sse $\models_v \phi$ e $\not\models_v \psi$

*Modus ponens*: se $\models_v \phi$ e $\models_v \phi\to\psi$, então
$\models_v \psi$ (pela regra 5, $\not\models_v\phi$ é impossível).
:::

::: {.exemplo title="--- Exercício 1.16(a), (b) e (f) (lab, proplogic.pdf) --- monotonicidade"}
**(a) Se $\Gamma \models \theta$ e $\Gamma \subseteq \Sigma$, então
$\Sigma \models \theta$ --- VERDADEIRO.**

Seja $v$ tal que $\models_v \Sigma$, isto é, $\models_v \psi$ para todo o
$\psi \in \Sigma$. Seja $\psi \in \Gamma$. Como $\Gamma \subseteq \Sigma$,
$\psi \in \Sigma$, logo $\models_v \psi$. Portanto $\models_v \Gamma$.
Como $\Gamma \models \theta$, tem-se $\models_v \theta$. Como $v$ é
arbitrária, $\Sigma \models \theta$. $\blacksquare$

**Acrescentar premissas nunca destrói** uma consequência
(**monotonicidade**).

**(b) Se $\Sigma \models \theta$ e $\Gamma \subseteq \Sigma$, então
$\Gamma \models \theta$ --- FALSO** (o recíproco de (a)).

Contraexemplo: $\Sigma = \{p,\ p\to q\}$, $\Gamma = \{p\}$, $\theta = q$;
$\Gamma \subseteq \Sigma$.

- $\Sigma \models q$: seja $v$ tal que $\models_v p$ e $\models_v p\to q$.
  Como $\models_v p\to q$ sse $\not\models_v p$ ou $\models_v q$, e
  $\not\models_v p$ é impossível, tem-se $\models_v q$.
- $\Gamma \not\models q$: com $v(p)=V$, $v(q)=F$, $\models_v \Gamma$ mas
  $\not\models_v q$.

**Tirar premissas** pode fazer perder a conclusão.

**(f) Se $\Sigma \models \theta$ e $\Sigma \subseteq \Gamma$, então
$\Sigma \cup \Gamma \models \theta$ --- VERDADEIRO.** Se
$\Sigma \subseteq \Gamma$, então $\Sigma \cup \Gamma = \Gamma$, e a
afirmação é a alínea (a) com $\Gamma$ e $\Sigma$ trocados. $\blacksquare$
:::

::: {.exemplo title="--- Exercício 1.13(a), (b) e (c) (lab, proplogic.pdf)"}
**(a) $\models (p\land\neg p) \to (p\land\neg r)$ --- VERDADEIRO.**

Seja $v$ uma valoração qualquer.
$$\models_v (p\land\neg p)\to(p\land\neg r) \ \text{ sse }\ \not\models_v p\land\neg p \ \text{ ou }\ \models_v p\land\neg r$$
Ora, $\models_v p\land\neg p$ sse $\models_v p$ e $\not\models_v p$, o que
é impossível. Logo $\not\models_v p\land\neg p$ e
$\models_v (p\land\neg p)\to(p\land\neg r)$. Como $v$ é arbitrária,
$\models (p\land\neg p)\to(p\land\neg r)$. $\blacksquare$

**(b) $\models (q\lor\neg r) \to (q\land\neg q)$ --- FALSO.**

Procura-se $v$ com $\models_v q\lor\neg r$ e $\not\models_v q\land\neg q$.
A segunda vale sempre, como em (a). **Contraexemplo:** $v(q)=V$, $v(r)=V$.

- $\models_v q$, logo $\models_v q\lor\neg r$.
- $\models_v q$, logo $\not\models_v \neg q$, logo $\not\models_v q\land\neg q$.
- Então $\not\models_v (q\lor\neg r)\to(q\land\neg q)$: não é tautologia.

**(c) $\{(p\to q)\lor r,\ ((p\to q)\lor r)\to\neg r,\ (p\to q)\to(q\to r)\} \models \neg q$
--- VERDADEIRO.**

Com a tabela de verdade (o método da professora quando o enunciado não a
proíbe), com $A = (p\to q)\lor r$:

| $p$ | $q$ | $r$ | $p\to q$ | $A$ | $\neg r$ | $A\to\neg r$ | $q\to r$ | $(p\to q)\to(q\to r)$ | $\neg q$ |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| V | V | V | V | V | F | F | V | V | F |
| V | V | F | V | V | V | V | F | F | F |
| V | F | V | F | V | F | F | V | V | V |
| V | F | F | F | F | V | V | V | V | V |
| F | V | V | V | V | F | F | V | V | F |
| F | V | F | V | V | V | V | F | F | F |
| F | F | V | V | V | F | F | V | V | V |
| F | F | F | V | **V** | V | **V** | V | **V** | **V** |

Na única linha em que as três premissas são V (a última), $\neg q$ também
é V. Logo o conjunto $\models \neg q$.
:::

::: {.exemplo title="--- Exercício 1.13(d) (lab, proplogic.pdf)"}
**$\{(p\lor q)\to r\} \models (p\to r)\lor(q\to r)$ --- VERDADEIRO.**
Sem tabela, pela definição de $\models_v$:

Seja $v$ tal que $\models_v (p\lor q)\to r$. Queremos
$\models_v (p\to r)\lor(q\to r)$.
$$\models_v (p\lor q)\to r \ \text{ sse }\ \not\models_v p\lor q \ \text{ ou }\ \models_v r$$

- **Caso 1: $\models_v r$.** Como $\models_v p\to r$ sse $\not\models_v p$
  ou $\models_v r$, tem-se $\models_v p\to r$. Logo
  $\models_v (p\to r)\lor(q\to r)$.
- **Caso 2: $\not\models_v p\lor q$**, isto é, $\not\models_v p$ e
  $\not\models_v q$. Como $\not\models_v p$, $\models_v p\to r$. Logo
  $\models_v (p\to r)\lor(q\to r)$.

Em ambos os casos $\models_v (p\to r)\lor(q\to r)$. Como $v$ é arbitrária,
$\{(p\lor q)\to r\} \models (p\to r)\lor(q\to r)$. $\blacksquare$

Os dois casos estão ligados por um **"ou"**: basta um deles. Não se pode
juntar "$v(r)=V$ **e** $v(p)=F$ **e** $v(q)=F$".
:::

::: {.exemplo title="--- Exercício 1.14(a) e 1.14(d) (lab, proplogic.pdf) --- sem tabela de verdade"}
**(a) $\models p \to (((q\to p)\to p) \to r)$ --- FALSO.**

Seja $v(p)=V$ e $v(r)=F$. De $\models_v p$ segue
$\models_v (q\to p)\to p$; com $\not\models_v r$, fica
$\not\models_v ((q\to p)\to p)\to r$. Como $\models_v p$,
$\not\models_v p \to (((q\to p)\to p)\to r)$: não é tautologia.

**(d) $\models ((p\land q)\to(s\lor t)) \to ((p\to s)\lor(q\to t))$ ---
VERDADEIRO.** Por absurdo: suponha-se $v$ com $\not\models_v$ da fórmula.

1. $\models_v (p\land q)\to(s\lor t)$ e
   $\not\models_v (p\to s)\lor(q\to t)$ (negação de $\to$).
2. $\not\models_v (p\to s)\lor(q\to t)$ sse $\not\models_v p\to s$ e
   $\not\models_v q\to t$: $\models_v p$, $\not\models_v s$,
   $\models_v q$, $\not\models_v t$.
3. De $\models_v p$ e $\models_v q$: $\models_v p\land q$. De
   $\not\models_v s$ e $\not\models_v t$: $\not\models_v s\lor t$.
4. Então $\not\models_v (p\land q)\to(s\lor t)$, o que contradiz 1.

Não existe tal $v$, logo
$\models ((p\land q)\to(s\lor t)) \to ((p\to s)\lor(q\to t))$. $\blacksquare$
:::

::: {.pratica title="--- Propriedades de $\models$ (proplogic.pdf)"}
- **1.15** --- mesma ideia do Exercício 1.16 acima, mas com $\models$ e
  $\Leftrightarrow$ entre fórmulas genéricas $\varphi,\psi,\theta,\gamma$,
  que se tratam como variáveis: verdadeiro → definição de $\models_v$, por
  absurdo, equivalências ou tabela sobre $\varphi,\psi$; falso → uma
  valoração ($v(\varphi)=F$, $v(\psi)=V$, ...) verificada regra a regra.
:::

## Quantas proposições podem ser simultaneamente verdadeiras

::: {.exemplo title="--- Exercício 1.7 (lab, proplogic.pdf)"}
Quantas de $p\lor\neg q,\ \neg p\lor q,\ q\lor r,\ q\lor\neg r,\ \neg q\lor\neg r$
podem ser verdadeiras ao mesmo tempo? Com 3 variáveis, faz-se a tabela (8
linhas) e conta-se:

| $p$ | $q$ | $r$ | $p\lor\neg q$ | $\neg p\lor q$ | $q\lor r$ | $q\lor\neg r$ | $\neg q\lor\neg r$ | nº de V |
|---|---|---|---|---|---|---|---|---|
| V | V | V | V | V | V | V | F | 4 |
| V | V | F | V | V | V | V | V | **5** |
| V | F | V | V | F | V | F | V | 3 |
| V | F | F | V | F | F | V | V | 3 |
| F | V | V | F | V | V | V | F | 3 |
| F | V | F | F | V | V | V | V | 4 |
| F | F | V | V | V | V | F | V | 4 |
| F | F | F | V | V | F | V | V | 4 |

O **máximo** é **5** (todas), em $p=V,q=V,r=F$. O mínimo é 3.
:::

## Conjuntos completos de conectivos

**Outros conectivos.** Cada função de verdade pode ter um conectivo próprio. Os
mais comuns, além de $\to$ e $\leftrightarrow$:

| Nome | Notação | Fórmula equivalente | VV | VF | FV | FF |
|---|---|---|---|---|---|---|
| Ou exclusivo (XOR) | $\phi\mathbin{\dot\lor}\psi$ | $(\phi\land\neg\psi)\lor(\neg\phi\land\psi)$ | F | V | V | F |
| Não-e (NAND) | $\phi\mathbin{\tilde\land}\psi$ | $\neg(\phi\land\psi)$ | F | V | V | V |
| Não-ou (NOR) | $\phi\mathbin{\tilde\lor}\psi$ | $\neg(\phi\lor\psi)$ | F | F | F | V |

**Quantas funções de verdade há?** Com $n$ variáveis a tabela tem $2^n$ linhas, e
cada linha pode dar V ou F: há $2^{2^n}$ funções. São 4 para $n=1$ e 16 para $n=2$.

::: {.definicao title="--- Conjunto completo de conectivos"}
Um conjunto de conectivos $C$ é **completo** se, para qualquer função de
verdade $f : \{V,F\}^n \to \{V,F\}$, existe uma fórmula $\phi$ com $n$
variáveis, só com conectivos de $C$, que **induz** $f$: $F_\phi = f$, onde
$F_\phi(x_1,\dots,x_n) = v_\chi(\phi)$ para $v_\chi(p_i)=x_i$. Isto é, $C$
exprime qualquer função booleana.
:::

**$\{\land,\lor,\neg\}$ é completo** (por indução em $n$):

- **Base ($n=1$):** há $2^2=4$ funções de aridade 1, e cada uma tem
  fórmula: "sempre F" $= p\land\neg p$; $\neg p$; $p$; "sempre V"
  $= p\lor\neg p$.
- **Passo:** dada $f:\{V,F\}^{n+1}\to\{V,F\}$, sejam
  $f_1(x_1,\dots,x_n)=f(x_1,\dots,x_n,V)$ e
  $f_2(x_1,\dots,x_n)=f(x_1,\dots,x_n,F)$. Por hipótese de indução há
  $\phi_1,\phi_2$ com $F_{\phi_i}=f_i$. Então
  $\phi = (p_{n+1}\land\phi_1)\lor(\neg p_{n+1}\land\phi_2)$ induz $f$:
  com $x_{n+1}=V$ reduz-se a $\phi_1$, com $x_{n+1}=F$ a $\phi_2$.

Daí, **$\{\neg,\to\}$ também é completo**:
$\phi\land\psi \Leftrightarrow \neg(\phi\to\neg\psi)$ e
$\phi\lor\psi \Leftrightarrow \neg\phi\to\psi$.

::: {.exemplo title="--- Exercício 1.19(a) (lab, proplogic.pdf) --- {negação, disjunção} é completo"}
Escrever $p\to q$, $p\land q$ e $p\leftrightarrow q$ só com $\neg$ e $\lor$:

- $p\to q \Leftrightarrow \neg p \lor q$ (lei da implicação).
- $p\land q \Leftrightarrow \neg\neg(p\land q) \Leftrightarrow \neg(\neg p\lor\neg q)$
  (dupla negação, De Morgan).
- $p\leftrightarrow q \Leftrightarrow (p\to q)\land(q\to p)$. Cada
  implicação dá $\neg p\lor q$ e $\neg q\lor p$, e a conjunção, pelo ponto
  anterior ($\phi\land\psi\Leftrightarrow\neg(\neg\phi\lor\neg\psi)$):
  $$p\leftrightarrow q \;\Leftrightarrow\; \neg\big(\neg(\neg p\lor q)\lor\neg(\neg q\lor p)\big)$$
:::

::: {.exemplo title="--- Exercício 1.19(b) (lab, proplogic.pdf) --- NAND é completo"}
$p\bar\land q \Leftrightarrow \neg(p\land q)$: só é falso com $p=q=V$.
Escrever $\neg p$, $p\land q$ e $p\lor q$ só com $\bar\land$:

**Negação:** $p \bar\land p \Leftrightarrow \neg(p\land p) \Leftrightarrow \neg p$
(idempotência). Logo $\neg p = p\bar\land p$.

**Conjunção:** $\neg(p\bar\land q) \Leftrightarrow p\land q$, e
$\neg X = X\bar\land X$ com $X = p\bar\land q$:
$$p \land q \;=\; (p\bar\land q)\ \bar\land\ (p\bar\land q)$$

**Disjunção:** por De Morgan, $p\lor q \Leftrightarrow \neg(\neg p\land\neg q) \Leftrightarrow \neg p \bar\land \neg q$.
Com $\neg p = p\bar\land p$ e $\neg q = q\bar\land q$:
$$p \lor q \;=\; (p\bar\land p)\ \bar\land\ (q\bar\land q)$$

Como $\{\neg,\land,\lor\}$ é completo, **$\{\bar\land\}$ sozinho é
completo**.
:::

## Aplicação: modelar problemas em lógica proposicional

Nos problemas de cavaleiros (dizem sempre a verdade) e vilões (mentem
sempre), a chave é a **auto-referência**: A é cavaleiro sse o que diz é
verdade ($a \leftrightarrow S$, com $a$ = "A é cavaleiro" e $S$ a frase).
A professora resolve-os **por casos, em frases curtas**: cada caso
impossível viola uma das regras (cavaleiro a mentir ou vilão a dizer a
verdade). Uma tabela de $a\leftrightarrow S$ dá o mesmo resultado.

::: {.exemplo title="--- Exercício 1.10(a) (lab, proplogic.pdf) --- cavaleiros e vilões"}
A diz: "Pelo menos um de nós [A, B] é vilão."

A não pode ser vilão e dizer isto: a frase seria verdadeira e um vilão
estaria a dizer a verdade. Logo **A é cavaleiro**, a frase é verdadeira e,
como A não é vilão, **B é vilão**.
:::

::: {.exemplo title="--- Exercício 1.10(e) (lab, proplogic.pdf) --- três pessoas"}
A diz: "Somos todos vilões." B diz: "Exatamente um de nós é cavaleiro."

A não pode ser cavaleiro e dizer isto (ele próprio seria vilão). Logo
**A é vilão** e a frase é falsa: B ou C é cavaleiro.

- B e C não podem ser os dois cavaleiros: a frase de B seria falsa e B
  um cavaleiro a mentir.
- B vilão e C cavaleiro também não: haveria exatamente um cavaleiro, a
  frase de B seria verdadeira e B um vilão a dizer a verdade.

Logo **B é cavaleiro e C é vilão** (e a frase de B é verdadeira: só B é
cavaleiro).
:::

::: {.exemplo title="--- Exercício 1.11 (lab, proplogic.pdf) --- suspeitos de um crime"}
A: "B é culpado, mas C é inocente." B: "Se A é culpado, então C é
culpado." C: "Eu sou inocente, mas um dos outros dois é culpado."

Com $g_a,g_b,g_c$ = "A/B/C é culpado":
$$S_A = g_b\land\neg g_c \qquad S_B = g_a\to g_c \qquad S_C = \neg g_c\land(g_a\lor g_b)$$

Uma só tabela responde a todas as alíneas:

| $g_a$ | $g_b$ | $g_c$ | $S_A=g_b\land\neg g_c$ | $S_B=g_a\to g_c$ | $S_C=\neg g_c\land(g_a\lor g_b)$ |
|---|---|---|---|---|---|
| V | V | V | F | V | F |
| V | V | F | **V** | F | **V** |
| V | F | V | F | V | F |
| V | F | F | F | F | **V** |
| F | V | V | F | V | F |
| F | V | F | **V** | **V** | **V** |
| F | F | V | F | V | F |
| F | F | F | F | V | F |

**(a) As três declarações são compatíveis?** $\{S_A,S_B,S_C\}$ é
satisfazível? Com $v(g_a)=F$, $v(g_b)=V$, $v(g_c)=F$:
$\models_v S_A$ ($\models_v g_b$, $\not\models_v g_c$),
$\models_v S_B$ ($\not\models_v g_a$) e
$\models_v S_C$ ($\not\models_v g_c$, $\models_v g_b$). **Sim**, e pela
tabela é a **única** valoração que as satisfaz (só B culpado).
:::

::: {.exemplo title="--- Exercício 1.11 (cont.) --- consequência"}
**(b) Alguma declaração é consequência das outras duas?**

*$\{S_A,S_B\}\models S_C$: sim.* Seja $v$ tal que $\models_v S_A$ e
$\models_v S_B$.

- $\models_v g_b\land\neg g_c$ sse $\models_v g_b$ e $\not\models_v g_c$.
- $\models_v g_a\to g_c$ sse $\not\models_v g_a$ ou $\models_v g_c$. Como
  $\not\models_v g_c$, tem-se $\not\models_v g_a$.
- Então $\models_v \neg g_c$ e, como $\models_v g_b$,
  $\models_v g_a\lor g_b$. Logo $\models_v \neg g_c\land(g_a\lor g_b)$,
  isto é, $\models_v S_C$. $\blacksquare$

*$\{S_B,S_C\}\models S_A$: sim.* Seja $v$ tal que $\models_v S_B$ e
$\models_v S_C$.

- $\models_v \neg g_c\land(g_a\lor g_b)$ sse $\not\models_v g_c$ e
  $\models_v g_a\lor g_b$.
- $\models_v g_a\to g_c$ sse $\not\models_v g_a$ ou $\models_v g_c$. Como
  $\not\models_v g_c$, tem-se $\not\models_v g_a$.
- $\models_v g_a\lor g_b$ sse $\models_v g_a$ ou $\models_v g_b$. Como
  $\not\models_v g_a$, tem-se $\models_v g_b$.
- Logo $\models_v g_b\land\neg g_c$, isto é, $\models_v S_A$.
  $\blacksquare$

*$\{S_A,S_C\}\not\models S_B$.* Contraexemplo: $v(g_a)=V$, $v(g_b)=V$,
$v(g_c)=F$ (2.ª linha).

- $\models_v g_b$ e $\not\models_v g_c$, logo $\models_v S_A$.
- $\not\models_v g_c$ e $\models_v g_a$, logo $\models_v S_C$.
- $\models_v g_a$ e $\not\models_v g_c$, logo $\not\models_v g_a\to g_c$,
  isto é, $\not\models_v S_B$.
:::

::: {.exemplo title="--- Exercício 1.11 (cont.) --- hipóteses sobre quem diz a verdade"}
Cada hipótese dá uma resposta diferente; leem-se todas na mesma tabela.

**(c) Se os três são inocentes, quem mentiu?** Linha
$g_a=g_b=g_c=F$: $S_A=F$, $S_B=V$, $S_C=F$. **A e C mentiram; B disse a
verdade.**

**(d) Se os três disseram a verdade, quem é culpado?**
$S_A=S_B=S_C=V$ só na linha de (a): **só B é culpado.**

**(e) Se o inocente disse a verdade e o culpado mentiu?** Cada pessoa é
inocente sse a sua declaração é verdadeira:
$$\Delta = \{\, S_A\leftrightarrow\neg g_a,\ \ S_B\leftrightarrow\neg g_b,\ \ S_C\leftrightarrow\neg g_c \,\}$$
($\models_v \phi\leftrightarrow\psi$ sse ambos valem ou nenhum vale.) Seja
$v$ tal que $\models_v \Delta$.

1. **$\models_v g_a$.** Suponha-se $\not\models_v g_a$. Então
   $\models_v \neg g_a$, logo $\models_v S_A$: $\models_v g_b$ e
   $\not\models_v g_c$. Como $\models_v g_b$, $\not\models_v \neg g_b$,
   logo $\not\models_v S_B$: $\models_v g_a$ e $\not\models_v g_c$.
   Contradição com $\not\models_v g_a$.
2. **$\models_v g_c$.** Por 1, $\not\models_v \neg g_a$, logo
   $\not\models_v S_A$: $\not\models_v g_b$ ou $\models_v g_c$. Suponha-se
   $\not\models_v g_c$. Então $\not\models_v g_b$, logo $\models_v \neg g_b$
   e $\models_v S_B$: $\not\models_v g_a$ ou $\models_v g_c$. Nenhuma vale
   (por 1 e pela suposição). Contradição.
3. **$\not\models_v g_b$.** Suponha-se $\models_v g_b$. Então
   $\not\models_v \neg g_b$, logo $\not\models_v S_B$: $\models_v g_a$ e
   $\not\models_v g_c$. Contradiz 2.

Logo $v(g_a)=V$, $v(g_b)=F$, $v(g_c)=V$. Verificação:

- $\not\models_v S_A$ (porque $\models_v g_c$) e $\not\models_v \neg g_a$. $\checkmark$
- $\models_v S_B$ (porque $\models_v g_c$) e $\models_v \neg g_b$. $\checkmark$
- $\not\models_v S_C$ (porque $\models_v g_c$) e $\not\models_v \neg g_c$. $\checkmark$

**A e C são culpados; B é inocente.**
:::

::: {.pratica title="--- Modelação (proplogic.pdf)"}
- **1.10 (g)** --- raciocínio indireto diferente: não analisas o que A/B
  disseram, mas o que **C disse**.
- **1.10 (j)** --- aqui és tu que **constróis** a pergunta certa (pista do
  enunciado: relaciona, por equivalência, o que queres saber com o tipo
  do habitante).
- **1.12** --- mesma técnica de modelação do Exercício 1.11 (uma variável
  por cadeira, uma fórmula por regra).
- *Opcional:* **1.10 (k)**, que o professor chama "um problema invulgar".

As restantes alíneas de 1.10 ((b), (c), (d), (f), (h), (i), (l)) repetem a
técnica de (a)/(e) --- não precisas de as fazer.
:::

# Aula 3 --- Formas Normais e Satisfazibilidade

Qualquer fórmula pode transformar-se numa fórmula equivalente com uma
**forma normal**, e para algumas dessas formas a satisfazibilidade ou a
validade decide-se só a olhar para a fórmula, sem a tabela de $2^n$
linhas. A negativa, a disjuntiva e a conjuntiva existem para **qualquer**
fórmula; a de Horn só para algumas.

## Literais e forma normal negativa (FNN)

::: {.definicao title="--- Literal e forma normal negativa"}
Um **literal** é uma variável $p$ (literal **positivo**) ou a sua negação
$\neg p$ (literal **negativo**).

Uma fórmula está em **forma normal negativa** se $\neg$ só aparece
aplicada a variáveis. Ex.: $(\neg p \land \neg q) \lor p$ está em FNN;
$\neg(p \lor q)$ não está.
:::

::: {.definicao title="--- Proposição (existência da FNN)"}
Qualquer fórmula só com $\land$, $\lor$ e $\neg$ é equivalente a uma
fórmula em FNN: aplicam-se as **leis de De Morgan** (que empurram cada
$\neg$ para dentro, trocando $\land$ por $\lor$) e a **dupla negação** até
cada $\neg$ ficar encostado a uma variável.

Se a fórmula tiver $\to$ ou $\leftrightarrow$, **eliminam-se primeiro**†:
$\phi\to\psi \Leftrightarrow \neg\phi\lor\psi$ e
$\phi\leftrightarrow\psi \Leftrightarrow (\phi\to\psi)\land(\psi\to\phi)$.
($\neg(p \to q)$ é $p \land \neg q$, não $\neg p \to \neg q$.)
:::

::: {.exemplo title="--- FNN de $\\neg((p \\lor q) \\land \\neg p)$"}
$$\begin{aligned}
&\neg\big((p \lor q) \land \neg p\big) \\
\overset{\text{(De Morgan, no } \land\text{ exterior)}}{\Leftrightarrow}\ & \neg(p \lor q) \lor \neg\neg p \\
\overset{\text{(De Morgan, em } \neg(p\lor q))}{\Leftrightarrow}\ & (\neg p \land \neg q) \lor \neg\neg p \\
\overset{\text{(dupla negação)}}{\Leftrightarrow}\ & (\neg p \land \neg q) \lor p
\end{aligned}$$

Em cada passo o $\neg$ desce um nível na árvore, até ficar encostado às
variáveis.
:::

## Forma normal disjuntiva (FND)

::: {.definicao title="--- Forma normal disjuntiva"}
Uma fórmula está em **forma normal disjuntiva** se é uma **disjunção de
conjunções de literais** ("um *ou* de *e*'s"):
$$(\alpha_{11} \land \dots \land \alpha_{1k_1}) \lor \dots \lor (\alpha_{n1} \land \dots \land \alpha_{nk_n})$$
Ex.: $p \land q$; $p \lor \neg p$; $(p \land q \land \neg r) \lor (\neg p \land r)$.
:::

Obtém-se **a partir da tabela de verdade** ou **a partir da fórmula**,
por equivalências.

### FND a partir da tabela de verdade

::: {.definicao title="--- Lema (toda a função de verdade tem uma FND)"}
Para qualquer $f : \{V,F\}^n \to \{V,F\}$ existe $\phi$ em FND, com $n$
variáveis, tal que $F_\phi = f$. **Prova (é o próprio método):**

- Se $f$ dá sempre $F$, $\phi = p_1 \land \neg p_1$.
- Senão, para cada linha $v$, seja $l_i^v = p_i$ se $v(p_i)=V$ e
  $l_i^v = \neg p_i$ se $v(p_i)=F$, e $\phi_v = l_1^v \land \dots \land l_n^v$.
  Cada $l_i^v$ é verdadeiro em $v$, logo $v(\phi_v)=V$; noutra linha $v'$
  alguma variável muda, esse literal é falso e $\phi_v$ é falsa. Ou seja,
  **$\phi_v$ é verdadeira exatamente na linha $v$.**
- $\phi = \bigvee_{f(v)=V} \phi_v$ é verdadeira exatamente nas linhas em
  que $f$ dá $V$: $F_\phi = f$.

Como $\phi$ só usa $\land$, $\lor$ e $\neg$, isto é outra prova (direta,
linha a linha) de que $\{\land,\lor,\neg\}$ é completo.
:::

::: {.exemplo title="--- FND a partir de uma tabela"}
| linha | $x_1$ | $x_2$ | $x_3$ | $f$ | conjunção $\phi_v$ (só nas linhas com $V$) |
|---|---|---|---|---|---|
| 1 | V | V | V | V | $p_1 \land p_2 \land p_3$ |
| 2 | V | V | F | V | $p_1 \land p_2 \land \neg p_3$ |
| 3 | V | F | V | V | $p_1 \land \neg p_2 \land p_3$ |
| 4 | V | F | F | F | --- |
| 5 | F | V | V | V | $\neg p_1 \land p_2 \land p_3$ |
| 6 | F | V | F | F | --- |
| 7 | F | F | V | F | --- |
| 8 | F | F | F | F | --- |

Variável a $V$ na linha → entra **positiva**; a $F$ → entra **negada**
(linha 3: $x_1=V, x_2=F, x_3=V$ dá $p_1 \land \neg p_2 \land p_3$).
Juntando com $\lor$ as 4 conjunções:
$$(p_1 \land p_2 \land p_3) \lor (p_1 \land p_2 \land \neg p_3) \lor (p_1 \land \neg p_2 \land p_3) \lor (\neg p_1 \land p_2 \land p_3)$$
:::

### FND a partir de uma fórmula

::: {.definicao title="--- Corolário (toda a fórmula tem uma FND equivalente)"}
1. eliminar $\to$ e $\leftrightarrow$;
2. passar para **FNN** (De Morgan + dupla negação);
3. aplicar a **distributividade do $\land$ sobre o $\lor$** até não haver
   $\lor$ dentro de um $\land$:
   $$(\phi \lor \psi) \land \theta \Leftrightarrow (\phi \land \theta) \lor (\psi \land \theta)
   \qquad \theta \land (\phi \lor \psi) \Leftrightarrow (\theta \land \phi) \lor (\theta \land \psi)$$
:::

::: {.exemplo title="--- FND de $(p \\lor r) \\leftrightarrow (q \\land \\neg p)$, passos 1 e 2"}
**Passo 1 --- eliminar $\leftrightarrow$ e $\to$:**
$$\begin{aligned}
&(p \lor r) \leftrightarrow (q \land \neg p) \\
\Leftrightarrow\ & \big((p \lor r) \to (q \land \neg p)\big) \land \big((q \land \neg p) \to (p \lor r)\big) && (\leftrightarrow \text{ como duas implicações})\\
\Leftrightarrow\ & \big(\neg(p \lor r) \lor (q \land \neg p)\big) \land \big(\neg(q \land \neg p) \lor (p \lor r)\big) && (\text{implicação, 2 vezes})
\end{aligned}$$

**Passo 2 --- FNN.** $\neg(p\lor r) \Leftrightarrow \neg p \land \neg r$
(De Morgan) e $\neg(q \land \neg p) \Leftrightarrow \neg q \lor \neg\neg p \Leftrightarrow \neg q \lor p$
(De Morgan + dupla negação):
$$\underbrace{\big((\neg p \land \neg r) \lor (q \land \neg p)\big)}_{X} \land \underbrace{\big((\neg q \lor p) \lor (p \lor r)\big)}_{A \,\lor\, B}$$
com $A = \neg q \lor p$ e $B = p \lor r$. Está em FNN, mas não em FND: há
$\lor$ dentro do $\land$ principal.
:::

::: {.exemplo title="--- FND de $(p \\lor r) \\leftrightarrow (q \\land \\neg p)$, passo 3: distributividade"}
**3a** --- $X \land (A \lor B) \Leftrightarrow (X \land A) \lor (X \land B)$:
$$\big(((\neg p \land \neg r) \lor (q \land \neg p)) \land A\big) \lor \big(((\neg p \land \neg r) \lor (q \land \neg p)) \land B\big)$$

**3b** --- em cada bloco, $X = C_1 \lor C_2$ ($C_1 = \neg p \land \neg r$,
$C_2 = q \land \neg p$) distribui outra vez:
$(C_1 \lor C_2) \land A \Leftrightarrow (C_1 \land A) \lor (C_2 \land A)$, e
o mesmo com $B$:
$$(\neg p \land \neg r \land (\neg q \lor p)) \lor (q \land \neg p \land (\neg q \lor p)) \lor (\neg p \land \neg r \land (p \lor r)) \lor (q \land \neg p \land (p \lor r))$$

**3c** --- cada termo ainda tem um $\lor$; distribui-se
($K \land (a \lor b) \Leftrightarrow (K \land a) \lor (K \land b)$):

- **Termo 1** --- $K = \neg p \land \neg r$, $a \lor b = \neg q \lor p$:
  $(\neg p \land \neg r \land \neg q) \lor (\neg p \land \neg r \land p)$
- **Termo 2** --- $K = q \land \neg p$, $a \lor b = \neg q \lor p$:
  $(q \land \neg p \land \neg q) \lor (q \land \neg p \land p)$
- **Termo 3** --- $K = \neg p \land \neg r$, $a \lor b = p \lor r$:
  $(\neg p \land \neg r \land p) \lor (\neg p \land \neg r \land r)$
- **Termo 4** --- $K = q \land \neg p$, $a \lor b = p \lor r$:
  $(q \land \neg p \land p) \lor (q \land \neg p \land r)$

A FND é a disjunção destas 8 conjunções:
$$(\neg p \land \neg r \land \neg q) \lor (\neg p \land \neg r \land p) \lor (q \land \neg p \land \neg q) \lor (q \land \neg p \land p) \lor (\neg p \land \neg r \land p) \lor (\neg p \land \neg r \land r) \lor (q \land \neg p \land p) \lor (q \land \neg p \land r)$$
:::

## Satisfazibilidade de uma FND

::: {.definicao title="--- Lema e corolário"}
**Lema.** Uma conjunção de literais $l_1 \land \dots \land l_n$ é
satisfazível **sse** não contém um par complementar ($l_i$ e
$l_j = \neg l_i$). Sem par, põe-se cada positivo a $V$ e cada negativo a
$F$; com $p$ e $\neg p$, nunca são ambos verdadeiros.

**Corolário.** Uma FND é satisfazível **sse alguma** das suas conjunções
é satisfazível.
:::

::: exemplo
- $p \land \neg q \land \neg r \land q$: tem $\neg q$ e $q$ → **não** é
  satisfazível.
- $\neg p \land q \land \neg r \land \neg s$: sem par → **é** satisfazível
  ($p=F$, $q=V$, $r=F$, $s=F$).
:::

::: {.exemplo title="--- $(p \\lor r) \\leftrightarrow (q \\land \\neg p)$ é satisfazível?"}
Verifica-se cada uma das 8 conjunções da FND acima:

| # | conjunção | par complementar? | satisfazível? |
|---|---|---|---|
| 1 | $\neg p \land \neg r \land \neg q$ | nenhum | **sim** |
| 2 | $\neg p \land \neg r \land p$ | $\neg p$, $p$ | não |
| 3 | $q \land \neg p \land \neg q$ | $q$, $\neg q$ | não |
| 4 | $q \land \neg p \land p$ | $\neg p$, $p$ | não |
| 5 | $\neg p \land \neg r \land p$ | $\neg p$, $p$ | não |
| 6 | $\neg p \land \neg r \land r$ | $\neg r$, $r$ | não |
| 7 | $q \land \neg p \land p$ | $\neg p$, $p$ | não |
| 8 | $q \land \neg p \land r$ | nenhum | **sim** |

Há uma conjunção satisfazível → a fórmula **é satisfazível**: a 1 dá
$p=q=r=F$; a 8 dá $p=F$, $q=r=V$. As insatisfazíveis são sempre falsas e
podem **apagar-se** ($\phi \lor F \Leftrightarrow \phi$):
$$(p \lor r) \leftrightarrow (q \land \neg p) \;\Leftrightarrow\; (\neg p \land \neg q \land \neg r) \lor (\neg p \land q \land r)$$

**Verificação:** com $p=V$, $p \lor r = V$ e $q \land \neg p = F$, logo a
equivalência é $F$. Com $p=F$ fica $r \leftrightarrow q$, verdadeira só
para $q=r=F$ ou $q=r=V$: as duas conjunções que sobraram. $\checkmark$
:::

**Custo†** (apontamentos de Nelma Moreira, em `Teoricas/`). Numa fórmula
**já** em FND o teste é linear no tamanho da fórmula. Mas *obter* a FND
pode ser caro: cada distributividade duplica parte da fórmula, e no pior
caso a FND tem tamanho exponencial. Não se conhece algoritmo polinomial
para a satisfazibilidade de uma fórmula qualquer (problema **SAT**; um
algoritmo destes resolveria "P = NP?").

## Forma normal conjuntiva (FNC)

::: {.definicao title="--- Forma normal conjuntiva"}
Uma fórmula está em **forma normal conjuntiva** se é uma **conjunção de
disjunções de literais** ("um *e* de *ou*'s"):
$$(\alpha_{11} \lor \dots \lor \alpha_{1k_1}) \land \dots \land (\alpha_{n1} \lor \dots \lor \alpha_{nk_n})$$
Cada disjunção de literais chama-se uma **cláusula**.
:::

::: {.definicao title="--- Lema dual (tautologia de uma FNC)"}
Uma disjunção de literais $l_1 \lor \dots \lor l_n$ é **tautologia sse
contém um par complementar** (com $p \lor \neg p$ é sempre verdadeira;
sem par, pondo cada literal a $F$ falha). Logo uma FNC é **tautologia sse
todas as suas cláusulas o são**.
:::

A FND decide a **satisfazibilidade** (basta **uma** conjunção sem par); a
FNC decide se é **tautologia** (**todas** as cláusulas com par). O
contrário não é fácil: saber se uma FNC é satisfazível é o problema SAT.

A FNC obtém-se pelos mesmos dois caminhos, "ao contrário":

1. **Da tabela**: para cada linha em que $f$ dá **F**, a **disjunção** com
   a variável **negada se está a $V$** e **positiva se está a $F$**; a
   FNC é a **conjunção** dessas disjunções.
2. **Da fórmula**: passos 1 e 2 como na FND; no passo 3, distributividade
   do **$\lor$ sobre o $\land$**:
   $$(\phi \land \psi) \lor \theta \Leftrightarrow (\phi \lor \theta) \land (\psi \lor \theta)
   \qquad \theta \lor (\phi \land \psi) \Leftrightarrow (\theta \lor \phi) \land (\theta \lor \psi)$$

::: {.exemplo title="--- FNC a partir de uma tabela (a mesma função da FND acima)"}
Interessam as linhas com **F** (4, 6, 7, 8). Cada cláusula é **falsa
exatamente nessa linha**: cada literal tem de ser $F$ ali.

| linha | $x_1$ | $x_2$ | $x_3$ | $f$ | cláusula |
|---|---|---|---|---|---|
| 4 | V | F | F | F | $\neg p_1 \lor p_2 \lor p_3$ |
| 6 | F | V | F | F | $p_1 \lor \neg p_2 \lor p_3$ |
| 7 | F | F | V | F | $p_1 \lor p_2 \lor \neg p_3$ |
| 8 | F | F | F | F | $p_1 \lor p_2 \lor p_3$ |

Linha 4: $\neg p_1 \lor p_2 \lor p_3 = F \lor F \lor F = F$, e em
qualquer outra linha algum literal é $V$. A conjunção é $F$ exatamente
nas linhas 4, 6, 7, 8:
$$(\neg p_1 \lor p_2 \lor p_3) \land (p_1 \lor \neg p_2 \lor p_3) \land (p_1 \lor p_2 \lor \neg p_3) \land (p_1 \lor p_2 \lor p_3)$$
:::

::: {.exemplo title="--- FNC de $(p \\lor r) \\leftrightarrow (q \\land \\neg p)$ e é tautologia?"}
Os passos 1 e 2 são os da FND:
$$\big((\neg p \land \neg r) \lor (q \land \neg p)\big) \land \big((\neg q \lor p) \lor (p \lor r)\big)$$
O lado direito já é a cláusula $\neg q \lor p \lor p \lor r$. Falta o
esquerdo, um $\lor$ de $\land$'s.

**3a** --- com $\theta = \neg p \land \neg r$, $\phi = q$, $\psi = \neg p$
em $\theta \lor (\phi \land \psi) \Leftrightarrow (\theta \lor \phi) \land (\theta \lor \psi)$:
$$(\neg p \land \neg r) \lor (q \land \neg p) \Leftrightarrow \big((\neg p \land \neg r) \lor q\big) \land \big((\neg p \land \neg r) \lor \neg p\big)$$

**3b** --- outra vez, com $(a \land b) \lor c \Leftrightarrow (a \lor c) \land (b \lor c)$:

- $(\neg p \land \neg r) \lor q \Leftrightarrow (\neg p \lor q) \land (\neg r \lor q)$
- $(\neg p \land \neg r) \lor \neg p \Leftrightarrow (\neg p \lor \neg p) \land (\neg r \lor \neg p)$

**FNC** (5 cláusulas):
$$(\neg p \lor q) \land (\neg r \lor q) \land (\neg p \lor \neg p) \land (\neg r \lor \neg p) \land (\neg q \lor p \lor p \lor r)$$

**É tautologia? Não**: $\neg p \lor q$ não tem par complementar.
Contraexemplo, pondo os seus literais a $F$: $p=V$, $q=F$; de facto
$p \lor r = V$ e $q \land \neg p = F$. $\checkmark$
:::

**Simplificar.** Uma FND/FNC limpa-se com as leis extra da Aula 2. Acima:
$\neg p \lor \neg p \Leftrightarrow \neg p$ (idempotência) e
$\neg r \lor \neg p$ é absorvida por $\neg p$, ficando
$(\neg p \lor q) \land (\neg r \lor q) \land \neg p \land (\neg q \lor p \lor r)$;
com $p=F$ forçado sobra $(\neg r \lor q) \land (\neg q \lor r)$, isto é,
$q \leftrightarrow r$, como na FND. Uma FND/FNC não é única: qualquer
uma equivalente está certa.

### Aplicação aos exercícios da prática: FND/FNC

::: {.exemplo title="--- Exercício 1.17(a) (lab, proplogic.pdf) --- FND e FNC a partir da tabela"}
A coluna (com $p,q,r$ de $VVV$ a $FFF$) é $V, V, V, V, F, V, V, V$: só a
linha $p=F, q=V, r=V$ dá $F$.

**FNC** (uma cláusula por linha com $F$): $p$ a $F$ entra positivo, $q$ e
$r$ a $V$ entram negados:
$$p \lor \neg q \lor \neg r$$

**FND** (uma conjunção por linha com $V$, sete):

| $p$ | $q$ | $r$ | conjunção |
|---|---|---|---|
| V | V | V | $p \land q \land r$ |
| V | V | F | $p \land q \land \neg r$ |
| V | F | V | $p \land \neg q \land r$ |
| V | F | F | $p \land \neg q \land \neg r$ |
| F | V | F | $\neg p \land q \land \neg r$ |
| F | F | V | $\neg p \land \neg q \land r$ |
| F | F | F | $\neg p \land \neg q \land \neg r$ |

Juntando-as com $\lor$:
$$(p \land q \land r) \lor (p \land q \land \neg r) \lor (p \land \neg q \land r) \lor (p \land \neg q \land \neg r) \lor (\neg p \land q \land \neg r) \lor (\neg p \land \neg q \land r) \lor (\neg p \land \neg q \land \neg r)$$

Com **poucos $F$** a FNC sai mais curta; com **poucos $V$**, a FND.
:::

::: {.exemplo title="--- Exercício 1.18(d) (lab, proplogic.pdf) --- $(p \\to q) \\to (\\neg p \\to \\neg q)$"}
$$\begin{aligned}
&(p \to q) \to (\neg p \to \neg q) \\
\Leftrightarrow\ & \neg(p \to q) \lor (\neg p \to \neg q) && \text{(implicação, na } \to \text{ exterior)}\\
\Leftrightarrow\ & \neg(\neg p \lor q) \lor (\neg\neg p \lor \neg q) && \text{(implicação, nas duas interiores)}\\
\Leftrightarrow\ & (\neg\neg p \land \neg q) \lor (\neg\neg p \lor \neg q) && \text{(De Morgan)}\\
\Leftrightarrow\ & (p \land \neg q) \lor p \lor \neg q && \text{(dupla negação, 2 vezes; associatividade)}
\end{aligned}$$

**FND:** $(p \land \neg q) \lor p \lor \neg q$ já é FND (conjunções
$p \land \neg q$, $p$, $\neg q$). Por absorção
($p \lor (p \land \neg q) \Leftrightarrow p$): $p \lor \neg q$.

**FNC:** distribui-se o $\lor$ sobre o $\land$ em $(p \land \neg q) \lor (p \lor \neg q)$,
com $\theta = p \lor \neg q$:
$$(p \lor p \lor \neg q) \land (\neg q \lor p \lor \neg q) \Leftrightarrow (p \lor \neg q) \land (p \lor \neg q) \Leftrightarrow p \lor \neg q$$
(idempotência duas vezes). $p \lor \neg q$ é ao mesmo tempo FND e FNC.

Não é tautologia (a cláusula não tem par): com $p=F, q=V$, $p \to q = V$
e $\neg p \to \neg q = V \to F = F$. (A alínea (k) é igual a esta.)
:::

::: {.exemplo title="--- Exercício 1.18(h) (lab, proplogic.pdf) --- $(p \\to q) \\land (\\neg q \\to (p \\lor \\neg q))$"}
**Eliminar implicações:** $p \to q \Leftrightarrow \neg p \lor q$ e
$\neg q \to (p \lor \neg q) \Leftrightarrow \neg\neg q \lor p \lor \neg q \Leftrightarrow q \lor p \lor \neg q$:
$$(\neg p \lor q) \land (q \lor p \lor \neg q)$$

**FNC:** já é. A segunda cláusula tem $q$ e $\neg q$: é tautologia e sai
($\phi \land V \Leftrightarrow \phi$). FNC simplificada: $\neg p \lor q$.

**FND** (distribuição toda, para treinar): com $X = q \lor p \lor \neg q$,
$(\neg p \lor q) \land X \Leftrightarrow (\neg p \land X) \lor (q \land X)$,
e cada um distribui sobre os 3 literais de $X$:
$$(\neg p \land q) \lor (\neg p \land p) \lor (\neg p \land \neg q) \lor (q \land q) \lor (q \land p) \lor (q \land \neg q)$$
Apagam-se $\neg p \land p$ e $q \land \neg q$, e $q \land q \Leftrightarrow q$:
$$(\neg p \land q) \lor (\neg p \land \neg q) \lor q \lor (p \land q)$$
Por absorção ($q$ absorve $\neg p \land q$ e $p \land q$) sobra
$(\neg p \land \neg q) \lor q \Leftrightarrow (\neg p \lor q) \land (\neg q \lor q) \Leftrightarrow \neg p \lor q$,
o mesmo da FNC. $\checkmark$

Detetar cedo uma cláusula-tautologia (ou uma conjunção contraditória)
poupa a distribuição.
:::

::: {.pratica title="--- Formas normais (proplogic.pdf)"}
- **1.17 (b)** e **(c)** --- FND e FNC pela tabela. Na (c), olha bem para a
  coluna antes de começar: há uma fórmula muito mais curta escondida (as
  formas canónicas saem longas, mas simplificam-se).
- **1.18 (e)** --- é a Lei de Peirce (Aula 2): o que acontece à FNC de uma
  tautologia?
- **1.18 (l)** --- a mais comprida, boa para treinar a distributividade
  com 4 variáveis.
- **1.20** --- o programa: valoração, tabela, classificação e FNC/FND
  (junta tudo o que viste até aqui).

As restantes alíneas de 1.18 são a mesma técnica; não precisas de as fazer
todas (e repara que (a) = (c) e (d) = (k) no próprio enunciado).
:::

## Fórmulas de Horn

::: {.definicao title="--- Fórmula de Horn"}
Uma **fórmula de Horn** é uma **FNC** em que **cada cláusula tem no
máximo um literal positivo**. Exemplos (nº de positivos por cláusula):

- $p \land \neg q \land (q \lor \neg p)$: 1, 0, 1 → Horn.
- $(\neg p \lor \neg q \lor \neg s \lor p) \land (\neg q \lor \neg r \lor p) \land (\neg p \lor \neg s \lor s)$:
  1, 1, 1 → Horn.
- $(\neg p \lor \neg q \lor \neg s) \land (\neg q \lor \neg r \lor p) \land s$:
  0, 1, 1 → Horn.
- $(p \lor q) \land \neg r$ **não** é Horn: $p \lor q$ tem dois positivos.
:::

Cada cláusula de Horn lê-se como uma **implicação**
($\neg a \lor b \Leftrightarrow a \to b$ e
$\neg p_1 \lor \dots \lor \neg p_n \Leftrightarrow \neg(p_1 \land \dots \land p_n)$):

| forma da cláusula | lida como implicação | nome informal |
|---|---|---|
| $\neg p_1 \lor \dots \lor \neg p_n \lor p$ | $(p_1 \land \dots \land p_n) \to p$ | regra |
| $\neg p_1 \lor \dots \lor \neg p_n$ (sem positivo) | $(p_1 \land \dots \land p_n) \to F$ | restrição |
| $p$ (sem negativos) | $V \to p$ | facto |

Nem todas as fórmulas têm uma fórmula de Horn equivalente (ex.:
$p \lor q$). A vantagem das de Horn é que a satisfazibilidade se decide
com um **algoritmo eficiente** (polinomial).

### Algoritmo de satisfazibilidade para fórmulas de Horn

Começa-se com todas as variáveis por decidir e só se põe uma a $V$ quando
é **obrigatório** (senão uma cláusula ficava falsa). Se as atribuições
obrigatórias tornam uma cláusula $F$, a fórmula é insatisfazível; senão,
as restantes ficam a $F$ e a fórmula fica satisfeita.

::: {.definicao title="--- Algoritmo"}
1. Escrever numa linha as variáveis e a fórmula (uma linha de tabela de
   verdade, vazia).
2. Cada **variável sozinha** na conjunção (um **facto**) fica a $V$: uma
   conjunção só é $V$ se cada elemento o for.
3. Se numa cláusula todos os literais negativos já estão a $F$ (as suas
   variáveis estão a $V$), o **literal positivo** tem de ser $V$ →
   atribuir-lhe $V$.
4. Repetir o passo 3 até nada mudar.
5. Se algum elemento da conjunção ficou $F$ → **não satisfazível**. Senão
   → **satisfazível**: as variáveis restantes ficam a $F$.
:::

::: {.exemplo title="--- $p \\land \\neg q \\land (q \\lor \\neg p)$"}
Cláusulas: $C_1 = p$, $C_2 = \neg q$, $C_3 = q \lor \neg p$ ($p \to q$).

**Passo 1** --- linha vazia:

| $p$ | $q$ | $C_1 = p$ | $C_2 = \neg q$ | $C_3 = q \lor \neg p$ |
|---|---|---|---|---|
| | | | | |

**Passo 2** --- $p$ é um facto → $p = V$:

| $p$ | $q$ | $C_1 = p$ | $C_2 = \neg q$ | $C_3 = q \lor \neg p$ |
|---|---|---|---|---|
| V | | V | | ($\neg p = F$) |

**Passo 3** --- em $C_3$, $\neg p$ é $F$; para $C_3$ ser $V$, $q = V$:

| $p$ | $q$ | $C_1 = p$ | $C_2 = \neg q$ | $C_3 = q \lor \neg p$ |
|---|---|---|---|---|
| V | V | V | | V |

**Passo 4** --- repete-se: $C_2 = \neg q$ com $q = V$ dá $F$:

| $p$ | $q$ | $C_1 = p$ | $C_2 = \neg q$ | $C_3 = q \lor \neg p$ |
|---|---|---|---|---|
| V | V | V | **F** | V |

**Passo 5** --- $C_2$ ficou $F$ → **não é satisfazível** ($p=V$ e $q=V$
foram ambos obrigatórios).
:::

**Porque é que o algoritmo está correto†** (é o Exercício 1.21(b)):

- **"Insatisfazível" está certo:** cada $V$ atribuído foi obrigatório,
  isto é, qualquer valoração que satisfaça a fórmula o tem. Se essas
  atribuições já tornam uma cláusula $F$, nenhuma valoração a satisfaz.
- **"Satisfazível" está certo:** com as marcadas a $V$ e as outras a $F$,
  seja uma cláusula qualquer. Se o seu positivo está marcado, é $V$.
  Senão, algum negativo $\neg x$ tem $x$ **não** marcado (se todos
  estivessem, o passo 3 marcava o positivo ou, sem positivo, a cláusula
  era $F$ e o passo 5 parava); logo $x = F$, $\neg x = V$ e a cláusula é
  $V$.

É aqui que conta "no máximo um positivo": pôr as restantes a $F$ torna
verdadeiros todos os negativos por decidir, e nunca é preciso escolher
entre dois positivos. Nunca há retrocesso.

::: {.exemplo title="--- O algoritmo em pseudo-código (base para o Exercício 1.21(a))"}
Cada cláusula vista como $(p_1 \land \dots \land p_n) \to h$, com $h$ uma
variável ou $F$ ($n = 0$ para factos):

```
marcadas := {}                       -- variáveis que TÊM de ser V
repetir
  mudou := falso
  para cada cláusula (p1 e ... e pn) -> h:
    se p1,...,pn estão todos em marcadas:   -- antecedente todo V
      se h = F: devolver INSATISFAZÍVEL
      se h não está em marcadas:
        acrescentar h a marcadas; mudou := verdadeiro
até não mudou
devolver SATISFAZÍVEL   -- v(x)=V se x em marcadas, senão v(x)=F
```

Cada volta marca uma variável nova (ou pára): no máximo (nº de variáveis
+ 1) voltas, polinomial.
:::

::: {.exemplo title="--- Exercício 1.21(c), 1.ª e 2.ª fórmulas (lab, proplogic.pdf)"}
Os valores escrevem-se por baixo de cada literal, à medida que se
propagam.

**(i) $(\neg p \lor \neg q) \land (\neg q \lor r) \land q$.** $q$ é um
elemento da conjunção, logo $q = V$ (os literais $\neg q$ ficam F):

| $p$ | $q$ | $r$ | $\neg p \lor \neg q$ | $\neg q \lor r$ | $q$ |
|:-:|:-:|:-:|:-:|:-:|:-:|
| | V | | $\cdot$ F | F $\cdot$ | V |

Em $\neg q \lor r$ o único negativo é F, logo $r = V$. Não há mais
propagação, nenhum elemento ficou F, e $p$ fica a F:

| $p$ | $q$ | $r$ | $\neg p \lor \neg q$ | $\neg q \lor r$ | $q$ |
|:-:|:-:|:-:|:-:|:-:|:-:|
| F | V | V | V F | F V | V |

**Satisfazível** para $v(p)=F$, $v(q)=v(r)=V$.

**(ii) $p \land (\neg p \lor q) \land (\neg q \lor p)$.** $p$ é elemento
da conjunção, logo $p = V$; em $\neg p \lor q$ o negativo fica F, logo
$q = V$; $\neg q \lor p$ já tem $p = V$. Não há mais propagação e nenhum
elemento ficou F:

| $p$ | $q$ | $p$ | $\neg p \lor q$ | $\neg q \lor p$ |
|:-:|:-:|:-:|:-:|:-:|
| V | V | V | F V | F V |

**Satisfazível** para $v(p)=v(q)=V$.
:::

::: {.pratica title="--- Horn (proplogic.pdf)"}
- **1.21 (c)**, 3.ª e 4.ª fórmulas: $\neg p \land (\neg p \lor q) \land \neg q$
  (o que acontece quando **não há nenhum facto**?) e
  $p \land (\neg p \lor q) \land \neg r$.
- **1.21 (a)** --- implementar o algoritmo a partir do pseudo-código acima.
:::

# Aula 4 --- Satisfazibilidade: cláusulas e o algoritmo de Davis-Putnam

## O problema SAT

**SAT** é o problema de decidir se uma fórmula é satisfazível. Muitos
problemas (horários, coloração de grafos, verificação) escrevem-se como
uma fórmula, e "há solução?" passa a "é satisfazível?". **SAT é
NP-completo**: fora de classes fáceis (FND, Horn) não se conhece
algoritmo melhor do que exponencial no pior caso. Mas, em vez de testar
valorações completas uma a uma, pode **construir-se uma valoração
parcial**, e isso fica simples com a fórmula em **FNC**, escrita como
conjunto de **cláusulas**.

## Cláusulas

::: {.definicao title="--- Cláusula"}
Uma **cláusula** é uma disjunção de literais $l_1 \lor \dots \lor l_n$,
$n \geq 0$, representada pelo **conjunto** $\{l_1, \dots, l_n\}$. Com
$n = 1$ é **unitária**. Uma **FNC** é um **conjunto de cláusulas** (a
conjunção fica implícita). Ex.: $p \lor \neg q \lor \neg p \lor s$ é
$\{p, \neg q, \neg p, s\}$.

Os dois "vazios"† são diferentes:

- **cláusula vazia** ($n = 0$, escreve-se $F$): uma disjunção sem
  literais é **falsa**; um conjunto que a contém é **insatisfazível**;
- **conjunto de cláusulas vazio**: uma conjunção sem termos é
  **verdadeira** (nenhuma cláusula falha); é **satisfazível**.
:::

::: exemplo
$$\neg p \land (q \lor r \lor q) \land (\neg r \lor \neg s) \land (p \lor s) \land (\neg q \lor \neg s)$$
é o conjunto de cláusulas
$$\{\{\neg p\},\ \{q, r\},\ \{\neg r, \neg s\},\ \{p, s\},\ \{\neg q, \neg s\}\}$$
$q \lor r \lor q$ fica $\{q, r\}$: um conjunto não tem repetidos
(idempotência). Pela mesma razão, uma cláusula repetida conta uma vez.
:::

::: {.definicao title="--- Literal complementar"}
$$\tilde{l} = \begin{cases} \neg l, & \text{se } l \text{ é uma variável (positivo)} \\ p, & \text{se } l \text{ é da forma } \neg p \text{ (negativo)} \end{cases}$$
Ex.: $\tilde{p} = \neg p$ e $\widetilde{\neg p} = p$.
:::

Uma cláusula com um par complementar $p$, $\neg p$ é **tautologia** e
**pode retirar-se** sem alterar a satisfazibilidade ($V \land \varphi
\Leftrightarrow \varphi$). Ex.: $\{p, \neg q, \neg p, s\}$ sai.

## Propagação unitária

O algoritmo de **Davis-Putnam** experimenta valores para as variáveis e
simplifica a fórmula com eles até poder concluir. A simplificação
principal é a **propagação unitária**.

::: {.definicao title="--- Propagação unitária"}
Seja $S$ um conjunto de cláusulas. Enquanto $S$ contém uma **cláusula
unitária** $l$:

1. **retiram-se** de $S$ todas as cláusulas que contêm $l$ (incluindo a
   própria $l$);
2. em cada cláusula que contém $\tilde{l}$, **tira-se** $\tilde{l}$
   ($\tilde{l} \lor C'$ passa a $C'$).

**Porquê†.** Qualquer valoração que satisfaça $S$ tem $l = V$ ($l$ é um
elemento da conjunção, como um facto de Horn). Com $l = V$, uma cláusula
com $l$ é $V$ e sai; numa com $\tilde{l}$, esse literal é $F$ e não ajuda
($F \lor C' \Leftrightarrow C'$). Se uma cláusula era só $\tilde{l}$,
fica **vazia** ($F$): $S$ é insatisfazível. Os literais propagados dão os
valores das variáveis numa valoração que satisfaça $S$.
:::

::: {.exemplo title="--- Só com propagação (1/2)"}
$$S = \{p_1,\ \neg p_1 \lor \neg p_2,\ p_3 \lor p_2,\ \neg p_7 \lor p_2,\ \neg p_3 \lor p_4,\ \neg p_3 \lor p_5,$$
$$\neg p_4 \lor \neg p \lor q,\ \neg p_5 \lor \neg p_6 \lor r,\ \neg p \lor \neg q \lor p_6,\ p \lor p_7,\ \neg r \lor p_7\}$$

**Propagar $p_1$.** Sai $p_1$. $\neg p_1 \lor \neg p_2$ fica $\neg p_2$.
$$\{\neg p_2,\ p_3 \lor p_2,\ \neg p_7 \lor p_2,\ \neg p_3 \lor p_4,\ \neg p_3 \lor p_5,\ \neg p_4 \lor \neg p \lor q,\ \neg p_5 \lor \neg p_6 \lor r,\ \neg p \lor \neg q \lor p_6,\ p \lor p_7,\ \neg r \lor p_7\}$$

**Propagar $\neg p_2$.** Sai $\neg p_2$. O complementar é $p_2$:
$p_3 \lor p_2$ fica $p_3$ e $\neg p_7 \lor p_2$ fica $\neg p_7$.
$$\{p_3,\ \neg p_7,\ \neg p_3 \lor p_4,\ \neg p_3 \lor p_5,\ \neg p_4 \lor \neg p \lor q,\ \neg p_5 \lor \neg p_6 \lor r,\ \neg p \lor \neg q \lor p_6,\ p \lor p_7,\ \neg r \lor p_7\}$$

**Propagar $p_3$.** Sai $p_3$. $\neg p_3 \lor p_4$ fica $p_4$;
$\neg p_3 \lor p_5$ fica $p_5$.

**Propagar $\neg p_7$.** Sai $\neg p_7$. $p \lor p_7$ fica $p$;
$\neg r \lor p_7$ fica $\neg r$.
$$\{p_4,\ p_5,\ \neg p_4 \lor \neg p \lor q,\ \neg p_5 \lor \neg p_6 \lor r,\ \neg p \lor \neg q \lor p_6,\ p,\ \neg r\}$$
:::

::: {.exemplo title="--- Só com propagação (2/2)"}
**Propagar $p_4$.** $\neg p_4 \lor \neg p \lor q$ fica $\neg p \lor q$.

**Propagar $p_5$.** $\neg p_5 \lor \neg p_6 \lor r$ fica $\neg p_6 \lor r$.

**Propagar $\neg r$.** $\neg p_6 \lor r$ fica $\neg p_6$.

**Propagar $p$.** Sai $p$. $\neg p \lor q$ fica $q$;
$\neg p \lor \neg q \lor p_6$ fica $\neg q \lor p_6$.
$$\{q,\ \neg p_6,\ \neg q \lor p_6\}$$

**Propagar $q$.** $\neg q \lor p_6$ fica $p_6$: $\{\neg p_6,\ p_6\}$.

**Propagar $\neg p_6$.** Sai $\neg p_6$; $p_6$ perde o único literal e
fica **vazia**:
$$\{F\}$$

**Insatisfazível**, só com propagação. Os slides propagam alguns literais
ao mesmo tempo; a ordem não altera o resultado.
:::

## O algoritmo DLL

Quando a propagação pára sem conclusão (sem unitárias, $S$ não vazio e
sem $F$), **escolhe-se** um literal e experimentam-se os dois valores.

::: {.definicao title="--- Algoritmo de Davis-Putnam (DLL)"}
```
DLL(S)
  input:  conjunto de clausulas S
  output: satisfazivel ou insatisfazivel
  S := propagate(S)
  if S vazio then return satisfazivel
  if S contem F then return insatisfazivel
  l := select_literal(S)
  if DLL(S uniao {l}) = satisfazivel
    then return satisfazivel
    else return DLL(S uniao {~l})       -- ~l: o complementar de l
```

- Acrescentar $\{l\}$ é **supor $l = V$**; a propagação da chamada
  recursiva faz o resto.
- Se dá insatisfazível, **volta-se atrás** (*backtracking*) e supõe-se
  $\tilde{l}$. "Insatisfazível" só quando **os dois ramos** falham.
- Quando responde "satisfazível", os literais **supostos** e
  **propagados** no ramo que teve sucesso formam uma valoração que
  satisfaz $S$†; as variáveis que não apareceram podem ter qualquer valor.
:::

`select_literal` devolve um literal de uma das cláusulas: é um
**parâmetro** do algoritmo, e uma boa escolha torna-o muito mais
eficiente. Critérios: a variável que **ocorre mais vezes**; a que tem o
**produto** das ocorrências de $l$ e de $\tilde{l}$ **máximo**; a que
ocorre mais em **cláusulas de tamanho mínimo**; etc.

::: {.exemplo title="--- É preciso escolher"}
$$S = \{\neg p \lor \neg q,\ \neg p \lor q,\ p \lor \neg q,\ p \lor q\}$$

Sem unitárias: a propagação não faz nada. Escolhe-se **$\neg p$**.

**Ramo $S \cup \{\neg p\}$.** Propagar $\neg p$: saem $\neg p \lor \neg q$
e $\neg p \lor q$; $p \lor \neg q$ fica $\neg q$ e $p \lor q$ fica $q$:
$\{\neg q, q\}$. Propagar $\neg q$: $q$ fica vazia, $\{F\}$. **Falha.**

**Ramo $S \cup \{p\}$.** Propagar $p$: saem $p \lor \neg q$ e $p \lor q$;
$\neg p \lor \neg q$ fica $\neg q$ e $\neg p \lor q$ fica $q$.
$\{\neg q, q\} \Rightarrow \{F\}$. **Falha.**

Os dois ramos falham: **insatisfazível** (as quatro cláusulas proíbem as
quatro combinações de $p$ e $q$).
:::

::: {.exemplo title="--- Exercício 1.22(a) (lab, proplogic.pdf)"}
$$S = \{p \lor q \lor r,\ \neg p \lor \neg q \lor \neg r,\ p \lor \neg q \lor \neg r,\ p \lor q \lor \neg r,\ \neg p \lor q,\ \neg p \lor r,\ p \lor \neg q \lor r\}$$

Não há cláusulas unitárias; escolhe-se $p$ (está nas 7 cláusulas) e
chama-se DLL$(S \cup \{p\})$. A propagação unitária de $p$ (saem as 4
cláusulas com $p$; tira-se $\neg p$ das outras 3) dá
$$S_1 = \{\neg q \lor \neg r,\ q,\ r\}$$
A propagação de $q$ dá $S_2 = \{\neg r,\ r\}$, e a de $r$ dá $\{F\}$.

Volta-se ao último ponto de escolha e chama-se DLL$(S \cup \{\neg p\})$.
A propagação unitária de $\neg p$ dá
$$S_3 = \{q \lor r,\ \neg q \lor \neg r,\ q \lor \neg r,\ \neg q \lor r\}$$
Não há cláusulas unitárias; escolhe-se $q$ e chama-se
DLL$(S_3 \cup \{q\})$. A propagação de $q$ dá $S_4 = \{\neg r,\ r\}$, e a
de $r$ dá $\{F\}$. Volta-se atrás: DLL$(S_3 \cup \{\neg q\})$; a
propagação de $\neg q$ dá $S_5 = \{r,\ \neg r\}$, e a de $r$ dá $\{F\}$.

Todos os ramos falham: $S$ é **insatisfazível**.

![](figuras/dll_arvore_1_22a.pdf){width=62%}
:::

::: {.pratica title="--- Davis-Putnam (proplogic.pdf, 1.22 e 1.23)"}
- **1.22 (c)** $\{p \lor \neg q \lor \neg r,\ \neg p \lor q \lor r,\ \neg p
  \lor q \lor r,\ \neg p \lor q,\ \neg p \lor r\}$. Repara na cláusula
  repetida. Depois de escolher o primeiro literal, a propagação faz o
  resto.
- **1.22 (e)** $\{p \lor \neg q \lor \neg r,\ \neg p \lor q \lor r,\ \neg p
  \lor \neg q \lor \neg r,\ \neg p \lor \neg q \lor r,\ \neg p \lor q \lor
  \neg r,\ p \lor q \lor \neg r\}$. Começa por $p$, como na 1.22(a); aqui
  é preciso voltar atrás antes de encontrar uma valoração. Diz qual é.
- **1.23** Implementar o algoritmo DLL (propagação + escolha + volta
  atrás), a partir do pseudo-código acima.

A 1.22(b) e a 1.22(d) são a mesma técnica com outros conjuntos; não é
preciso fazê-las todas.
:::

# Aulas 5--7 --- Dedução Natural

Até aqui, para saber se $\Gamma \models \phi$, percorriam-se valorações. A
**dedução natural (DN)** chega lá de outra maneira: escreve-se uma
**prova**, linha a linha, e cada linha só pode lá estar se uma **regra** a
autorizar. Não se fala de V e F, só da **forma** das fórmulas (é um método
**sintático**). Se existe uma dedução de $\phi$ a partir das premissas
$\Gamma$, escreve-se $\Gamma \vdash \phi$ ("$\phi$ deduz-se de $\Gamma$");
sem premissas escreve-se $\vdash \phi$ e diz-se que $\phi$ é um
**teorema**. Todos os exercícios da folha 2 pedem DN na **notação de
Fitch**.

## Como funciona uma dedução

### A notação de Fitch

```{.fitch seq="p /\ q, r |- q /\ r"}
p /\ q
r
---
q               ; &E, 1
q /\ r          ; &I, 3, 2
```

- Cada linha tem um número e, à direita, a **justificação**: o nome da
  regra e os números das linhas que ela usa. "$\land$E, 1" lê-se "tirei
  $q$ da conjunção da linha 1"; "$\land$I, 3, 2" lê-se "juntei a linha 3
  e a linha 2 num $\land$".
- As **premissas** vêm no topo, sem justificação, com um traço por baixo.
- A última linha, fora de todas as caixas, é a **conclusão**.

::: {.definicao title="--- O que pode ser uma linha"}
Cada linha é **uma** de três coisas:

1. uma **premissa** (acima do traço);
2. uma **hipótese**, um "imagina que $\phi$": abre uma **caixa**, uma
   barra vertical mais à direita com $\phi$ sublinhada no topo;
3. o resultado de uma **regra** aplicada a linhas **acima** que ainda se
   podem citar. Repetir uma linha também é uma regra (R).

Não há mais nada. Em particular, **não se usam equivalências** (De
Morgan, etc.) como passo: para usar uma, deduz-se.
:::

### Caixas: o que se pode citar

Uma caixa (**sub-dedução**) é um raciocínio por hipótese: "imagina que
$\phi$; então...". Lá dentro pode usar-se a hipótese e tudo o que está
acima e ainda aberto. Quando a caixa **fecha**, nada do que estava lá
dentro pode voltar a ser usado, porque só valia no caso imaginado.

Uma caixa fechada só se aproveita **inteira**, citada como intervalo
($i$--$j$), por uma das três regras que fecham caixas: $\to$I ("imaginei
$\phi$ e cheguei a $\psi$, logo $\phi\to\psi$"), $\neg$I ("imaginei $\phi$
e cheguei a um absurdo, logo $\neg\phi$") e $\lor$E (os dois casos de uma
disjunção).

::: {.definicao title="--- Que linhas pode a linha $k$ citar"}
Da linha $k$ olha-se para cima: pode citar-se uma linha da **mesma barra**
de $k$ ou de uma barra **à esquerda** dela. Nunca uma linha de dentro de
uma caixa **já fechada**. (Formalmente: $a < k$ e todas as barras abertas
na linha $a$ continuam abertas na linha $k$.)
:::

```{.fitch .nocheck}
p
---
|> q
|  p /\ q            ; &I, 1, 2
p /\ q               ; R, 3
```

A linha 3 pode citar a 1, que está numa barra à esquerda ainda aberta. A
linha 4 **está errada**: cita a linha 3, de uma caixa já fechada (o $q$
era só imaginado).

### As regras todas

Para cada conectivo há uma regra de **introdução** (I: como se chega a
uma fórmula com esse conectivo) e uma de **eliminação** (E: o que se tira
dela). Nos slides cada regra é uma fração, com o que é preciso em cima e o
que se obtém em baixo; $[\phi]$ sobre $\vdots$ é uma caixa com a hipótese
$\phi$. A folha 2 traz a mesma tabela na última página.

| Regra | Precisa de (linhas que se podem citar) | Escreve-se | Justificação |
|:--|:----------------------|:-----------|:--------|
| R | $\phi$ | $\phi$ | R, $a$ |
| $\land$I | $\phi$ e $\psi$ | $\phi\land\psi$ | $\land$I, $a$, $b$ |
| $\land$E | $\phi\land\psi$ | $\phi$ (ou $\psi$) | $\land$E, $a$ |
| $\lor$I | $\phi$ | $\phi\lor\psi$ ou $\psi\lor\phi$ ($\psi$ qualquer) | $\lor$I, $a$ |
| $\lor$E | $\phi\lor\psi$, caixa $[\phi]\dots\gamma$, caixa $[\psi]\dots\gamma$ | $\gamma$ | $\lor$E, $a$, $i$--$j$, $k$--$l$ |
| $\to$I | caixa $[\phi]\dots\psi$ | $\phi\to\psi$ | $\to$I, $i$--$j$ |
| $\to$E | $\phi$ e $\phi\to\psi$ | $\psi$ | $\to$E, $a$, $b$ |
| $\neg$I | caixa $[\phi]\dots\mathbf{F}$ | $\neg\phi$ | $\neg$I, $i$--$j$ |
| $\neg$E | $\neg\neg\phi$ | $\phi$ | $\neg$E, $a$ |
| $\mathbf{F}$I | $\phi$ e $\neg\phi$ | $\mathbf{F}$ | $\mathbf{F}$I, $a$, $b$ |
| $\mathbf{F}$E | $\mathbf{F}$ | qualquer fórmula | $\mathbf{F}$E, $a$ |

As secções seguintes explicam-nas uma a uma, com um exemplo e o erro
típico de cada.

### Verificar uma dedução

::: {.definicao title="--- Receita: verificar uma dedução dada (2.4)"}
Para cada linha, de cima para baixo:

1. É premissa ou hipótese (topo de uma caixa)? Então está certa.
2. Senão, procura a regra. Pistas:
    - a linha tem um conectivo que não vinha de cima: uma **introdução**
      ($\land$I, $\lor$I) ou $\mathbf{F}$I;
    - a linha é um pedaço de uma fórmula de cima: uma **eliminação**
      ($\land$E, $\to$E, $\neg$E);
    - a linha vem logo a seguir a uma caixa fechar: $\to$I, $\neg$I ou
      $\lor$E;
    - a linha é igual a uma de cima: R.
3. Confirma na tabela que as linhas usadas têm **exatamente** a forma que
   a regra pede e que **se podem citar** (não estão em caixas fechadas).
4. Se nenhuma regra serve, o passo está **errado**. Para saber se há uma
   dedução correta com as mesmas premissas e conclusão: se houver um
   contraexemplo (subsecção seguinte), não há; senão, escreve-se a
   dedução certa.
:::

O exemplo resolvido é o 2.4(b), na secção da disjunção.

### Quando não há dedução: integridade e completude

::: {.definicao title="--- Integridade e completude"}
- DN é **íntegra** (*sound*): o que se deduz é consequência semântica. Se
  $\Gamma \vdash \phi$ então $\Gamma \models \phi$. Em particular, todo o
  teorema é tautologia.
- DN é **completa**: o que é consequência semântica deduz-se. Se
  $\Gamma \models \phi$ então $\Gamma \vdash \phi$.

Logo $\Gamma \vdash \phi$ sse $\Gamma \models \phi$ (provas nas Aulas
9--10). A semântica fala de valores de verdade; a dedução só manipula
símbolos, e por isso funciona mesmo quando as valorações deixam de ser
finitas (lógica de primeira ordem).
:::

**Como se mostra $\Gamma \nvdash \phi$.** Não basta não encontrar uma
dedução. Dá-se um **contraexemplo**: uma valoração $v$ com
$\models_v \gamma$ para todo o $\gamma \in \Gamma$ e $\not\models_v \phi$,
verificada com as regras de $\models_v$. Então $\Gamma \not\models \phi$ e,
pela integridade, $\Gamma \nvdash \phi$ (se houvesse dedução, ter-se-ia
$\Gamma \models \phi$). Ex.: $p \nvdash p\land q$, porque com $v(p)=V$,
$v(q)=F$ se tem $\models_v p$ e $\not\models_v q$, logo
$\not\models_v p\land q$. É assim que se respondem as alíneas "não é
válida" das 2.4, 2.9 e 2.10.

## Regras da conjunção

::: {.definicao title="--- Introdução e eliminação de $\\land$"}
$$\dfrac{\phi \qquad \psi}{\phi\land\psi}\,{\scriptstyle\land\mathrm{I}}
\qquad\qquad
\dfrac{\phi\land\psi}{\phi}\,{\scriptstyle\land\mathrm{E}_1}
\qquad
\dfrac{\phi\land\psi}{\psi}\,{\scriptstyle\land\mathrm{E}_2}$$

- **$\land$I**: com $\phi$ **e** $\psi$ em linhas anteriores (por
  qualquer ordem), escreve-se $\phi\land\psi$.
- **$\land$E**: de $\phi\land\psi$ tira-se $\phi$, ou $\psi$ (em Fitch as
  duas chamam-se "$\land$E").
:::

**Erro típico:** aplicar $\land$E a uma linha que não é uma conjunção. De
$(p\land q)\to r$ não se tira $p$: o conectivo principal é $\to$, e o
$\land$ está só lá dentro.

::: {.exemplo title="--- $(p\\land q)\\land r \\vdash r\\land q$"}
Desmonta-se a premissa com $\land$E e monta-se o resultado com $\land$I:

```{.fitch seq="(p /\ q) /\ r |- r /\ q"}
(p /\ q) /\ r
---
p /\ q          ; &E, 1
r               ; &E, 1
q               ; &E, 2
r /\ q          ; &I, 3, 4
```

A linha 5 cita "3, 4": $r$ (linha 3) é o lado esquerdo e $q$ (linha 4) o
direito.
:::

::: {.pratica title="--- Conjunção (proplogicproofs.pdf)"}
- **2.11 (c)** $(\psi\land\phi)\land\delta \dashv\vdash \psi\land(\phi\land\delta)$.
  São duas deduções (uma em cada sentido; ver $\dashv\vdash$ na secção das
  estratégias), só com $\land$E e $\land$I.
:::

## Regras da disjunção

::: {.definicao title="--- Introdução e eliminação de $\\lor$"}
$$\dfrac{\phi}{\phi\lor\psi}\,{\scriptstyle\lor\mathrm{I}_1}
\qquad
\dfrac{\psi}{\phi\lor\psi}\,{\scriptstyle\lor\mathrm{I}_2}
\qquad\qquad
\dfrac{\phi\lor\psi \qquad \begin{array}{c}[\phi]\\ \vdots\\ \gamma\end{array} \qquad \begin{array}{c}[\psi]\\ \vdots\\ \gamma\end{array}}{\gamma}\,{\scriptstyle\lor\mathrm{E}}$$

- **$\lor$I**: de $\phi$ escreve-se **qualquer** disjunção com $\phi$ de
  um dos lados ($\phi\lor\psi$ ou $\psi\lor\phi$). Se $\phi$ é verdade,
  "$\phi$ ou o que for" também é.
- **$\lor$E** (**por casos**): de $\phi\lor\psi$ não se sabe qual dos dois
  vale, por isso experimentam-se os dois. Numa caixa imagina-se $\phi$ e
  chega-se a $\gamma$; noutra imagina-se $\psi$ e chega-se **ao mesmo**
  $\gamma$. Então $\gamma$ vale de certeza, fora das caixas. Cita-se a
  disjunção e os dois intervalos.
- **R** (repetição): pode sempre copiar-se uma linha que se possa citar.
  Faz falta quando, num caso, a hipótese já é $\gamma$: a caixa tem de
  terminar em $\gamma$ com um passo seu.
:::

**Erros típicos:**

- tirar $\phi$ de $\phi\lor\psi$ (isso não é regra nenhuma; só $\lor$E, por
  casos);
- fechar um $\lor$E com casos que acabam em fórmulas **diferentes**;
- usar fora das caixas uma linha que só foi deduzida dentro de um caso.

::: {.exemplo title="--- $(p\\land q)\\lor q \\vdash q$"}
Dois casos, e os dois têm de acabar em $q$.

```{.fitch seq="(p /\ q) \/ q |- q"}
(p /\ q) \/ q
---
|> p /\ q
|  q                 ; &E, 2
|> q
|  q                 ; R, 4
q                    ; vE, 1, 2-3, 4-5
```

Linhas 2--3: caso $p\land q$, de onde se tira $q$. Linhas 4--5: caso $q$;
a hipótese já é $q$, e a linha 5 repete-a para a caixa acabar em $q$. Os
dois casos acabam em $q$, por isso $\lor$E dá $q$ na linha 6.
:::

::: {.exemplo title="--- $p\\land(q\\lor r) \\vdash (p\\land q)\\lor(p\\land r)$"}
Tiram-se $p$ e $q\lor r$ da premissa; a disjunção pede $\lor$E com
$\gamma = (p\land q)\lor(p\land r)$.

```{.fitch seq="p /\ (q \/ r) |- (p /\ q) \/ (p /\ r)"}
p /\ (q \/ r)
---
p                    ; &E, 1
q \/ r               ; &E, 1
|> q
|  p /\ q            ; &I, 2, 4
|  (p /\ q) \/ (p /\ r)   ; vI, 5
|> r
|  p /\ r            ; &I, 2, 7
|  (p /\ q) \/ (p /\ r)   ; vI, 8
(p /\ q) \/ (p /\ r) ; vE, 3, 4-6, 7-9
```

A linha 5 usa a linha 2 ($p$), que está na barra principal, à esquerda e
ainda aberta. O contrário (usar cá fora o $q$ da linha 4) é que é
proibido.
:::

::: {.exemplo title="--- Exercício 2.4(b) (lab, proplogicproofs.pdf) --- verificar com a receita"}
Dedução dada (sem justificações):

```{.fitch .nocheck}
(p /\ q) \/ r
---
|> p /\ q
|  p
|  p \/ r
|> r
|  p \/ r
p /\ r
```

Linha a linha:

- **1**: premissa.
- **2**: hipótese (abre a caixa 2--4).
- **3**: $p$ é um pedaço de $p\land q$ (linha 2, mesma caixa): $\land$E, 2.
- **4**: $p\lor r$ tem um $\lor$ novo, a partir de $p$ (linha 3):
  $\lor$I, 3. A caixa fecha.
- **5**: hipótese (abre a caixa 5--6).
- **6**: $p\lor r$ a partir de $r$ (linha 5): $\lor$I, 5. A caixa fecha.
- **7**: $p\land r$ vem depois de duas caixas, mas $\lor$E dava o $\gamma$
  em que **as duas** acabam, $p\lor r$, e não $p\land r$. $\land$I
  precisava de $p$ e de $r$ citáveis, mas a linha 3 e a linha 5 estão em
  caixas fechadas. **O passo 7 está errado.**

**Há dedução correta de $p\land r$?** Não. Contraexemplo: $v(p)=F$,
$v(q)=F$, $v(r)=V$. Então $\models_v r$, logo
$\models_v (p\land q)\lor r$; e $\not\models_v p$, logo
$\not\models_v p\land r$. Assim $(p\land q)\lor r \not\models p\land r$ e,
pela integridade, $(p\land q)\lor r \nvdash p\land r$.

Corrigindo o passo 7, a dedução prova $p\lor r$:

```{.fitch seq="(p /\ q) \/ r |- p \/ r"}
(p /\ q) \/ r
---
|> p /\ q
|  p                 ; &E, 2
|  p \/ r            ; vI, 3
|> r
|  p \/ r            ; vI, 5
p \/ r               ; vE, 1, 2-4, 5-6
```
:::

::: {.pratica title="--- Disjunção (proplogicproofs.pdf)"}
- **2.4 (a)** A dedução de $p\land q$ a partir de $p\lor q$ é válida? Se
  não, qual o passo errado e existe uma dedução correta? Mesma receita do
  exemplo 2.4(b).
- **2.11 (h)** $(\delta\lor\phi)\land(\delta\lor\psi) \dashv\vdash
  \delta\lor(\phi\land\psi)$. Pista: no sentido $\vdash$ há um $\lor$E
  **dentro** de outro $\lor$E (no caso $\phi$, abre-se $\delta\lor\psi$).
:::

## Regras da negação e do absurdo ($\mathbf{F}$)

$\mathbf{F}$ é o **absurdo**, uma contradição (como $\phi\land\neg\phi$).
Semanticamente† é a fórmula sempre falsa ($\not\models_v \mathbf{F}$ para
toda a $v$), a mesma da cláusula vazia do DLL: $\Sigma \models \mathbf{F}$
quer dizer que $\Sigma$ é insatisfazível.

::: {.definicao title="--- Regras de $\\neg$ e de $\\mathbf{F}$"}
$$\dfrac{\begin{array}{c}[\phi]\\ \vdots\\ \mathbf{F}\end{array}}{\neg\phi}\,{\scriptstyle\neg\mathrm{I}}
\qquad
\dfrac{\neg\neg\phi}{\phi}\,{\scriptstyle\neg\mathrm{E}}
\qquad\qquad
\dfrac{\phi \qquad \neg\phi}{\mathbf{F}}\,{\scriptstyle\mathbf{F}\mathrm{I}}
\qquad
\dfrac{\mathbf{F}}{\phi}\,{\scriptstyle\mathbf{F}\mathrm{E}}$$

- **$\neg$I** (**por contradição**): se imaginar $\phi$ leva ao absurdo,
  $\phi$ não pode ser verdade. Caixa com hipótese $\phi$ que acaba em
  $\mathbf{F}$; fora dela, $\neg\phi$. Cita-se o intervalo.
- **$\neg$E**: de $\neg\neg\phi$ tira-se $\phi$ (dupla negação).
- **$\mathbf{F}$I**: de $\phi$ **e** $\neg\phi$ tem-se $\mathbf{F}$ (cita as
  duas linhas, por qualquer ordem).
- **$\mathbf{F}$E**: de $\mathbf{F}$ tira-se **qualquer** fórmula. Serve
  para fechar um caso impossível de um $\lor$E.

$\Sigma$ é **inconsistente** se $\Sigma \vdash \mathbf{F}$.
:::

**Erros típicos:**

- $\neg$E tira **duas** negações de uma vez; de $\neg\phi$ sozinho não se
  tira nada;
- $\mathbf{F}$I precisa de uma fórmula **e da sua negação exata**: $p$ e
  $\neg(p\lor q)$ não dão $\mathbf{F}$, primeiro tem de se obter $p\lor q$
  (por $\lor$I);
- "chegar a $\phi$ por contradição" são **dois** passos: imaginar
  $\neg\phi$, chegar a $\mathbf{F}$, concluir $\neg\neg\phi$ por $\neg$I e
  depois $\phi$ por $\neg$E (exemplo (d) abaixo).

::: {.exemplo title="--- $\\phi \\vdash \\neg\\neg\\phi$"}
Quer-se uma negação, $\neg(\neg\phi)$: imagina-se $\neg\phi$ e procura-se
$\mathbf{F}$.

```{.fitch seq="phi |- ~~phi"}
phi
---
|> ~phi
|  F                 ; FI, 1, 2
~~phi                ; ~I, 2-3
```
:::

::: {.exemplo title="--- Duas negações: (b) e (c)"}
**(b) $\neg p\lor\neg q \vdash \neg(p\land q)$.** O objetivo é uma
negação: imagina-se $p\land q$ e procura-se $\mathbf{F}$, usando a
premissa com $\lor$E e $\gamma = \mathbf{F}$.

```{.fitch seq="~p \/ ~q |- ~(p /\ q)"}
~p \/ ~q
---
|> p /\ q
|  p                 ; &E, 2
|  q                 ; &E, 2
||> ~p
||  F                ; FI, 3, 5
||> ~q
||  F                ; FI, 4, 7
|  F                 ; vE, 1, 5-6, 7-8
~(p /\ q)            ; ~I, 2-9
```

**(c) $\vdash \neg(p\land\neg p)$** (sem premissas, por isso a dedução
começa logo com uma caixa). Imagina-se $p\land\neg p$, que se contradiz a
si própria.

```{.fitch seq="|- ~(p /\ ~p)"}
|> p /\ ~p
|  p                 ; &E, 1
|  ~p                ; &E, 1
|  F                 ; FI, 2, 3
~(p /\ ~p)           ; ~I, 1-4
```
:::

::: {.exemplo title="--- (d) $\\neg(\\neg p\\lor q) \\vdash p$"}
$p$ não é negação nem tem conectivo para introduzir: **por contradição**.
Imagina-se $\neg p$; daí sai $\neg p\lor q$, o contrário da premissa.

```{.fitch seq="~(~p \/ q) |- p"}
~(~p \/ q)
---
|> ~p
|  ~p \/ q           ; vI, 2
|  F                 ; FI, 3, 1
~~p                  ; ~I, 2-4
p                    ; ~E, 5
```
:::

::: {.pratica title="--- Negação e F (proplogicproofs.pdf)"}
- **2.4 (c)** A dedução de $q$ a partir de $\neg(p\lor\neg q)$ é válida?
  Se sim, indica a regra de cada passo (receita da primeira secção).
- **2.9 (a)** $\neg\delta,\ \delta\lor\phi \vdash \phi$ é válida? Pista:
  $\lor$E; no caso $\delta$ há uma contradição, e de $\mathbf{F}$ tira-se
  o que se quiser.
- **2.9 (d)** $\delta\lor\psi,\ \neg\psi\lor\phi \vdash \delta\lor\phi$ é
  válida? Pista: dois $\lor$E, um dentro do outro.
- **2.11 (d)** $\neg(\neg\delta_1\land\neg\delta_2) \dashv\vdash
  \delta_1\lor\delta_2$. O sentido $\vdash$ é por contradição (imaginar
  $\neg(\delta_1\lor\delta_2)$), como no exemplo (d).
:::

## Regras da implicação

::: {.definicao title="--- Introdução e eliminação de $\\to$"}
$$\dfrac{\begin{array}{c}[\phi]\\ \vdots\\ \psi\end{array}}{\phi\to\psi}\,{\scriptstyle\to\mathrm{I}}
\qquad\qquad
\dfrac{\phi \qquad \phi\to\psi}{\psi}\,{\scriptstyle\to\mathrm{E}}$$

- **$\to$I** (regra da dedução): para provar "se $\phi$ então $\psi$",
  imagina-se $\phi$ numa caixa e chega-se a $\psi$; fecha-se a caixa e
  escreve-se $\phi\to\psi$ (hipótese $\to$ última linha da caixa). Cita-se
  o intervalo.
- **$\to$E** (*modus ponens*): com $\phi$ e $\phi\to\psi$, escreve-se
  $\psi$. Citam-se as duas linhas.
:::

**Erros típicos:**

- usar $\to$E sem ter o antecedente: de $\phi\to\psi$ e $\psi$ **não** se
  tira $\phi$ (é a falácia da afirmação do consequente);
- em $\to$I, escrever a implicação ainda dentro da caixa, ou com outra
  fórmula que não a última linha da caixa.

::: {.exemplo title="--- $\\to$E e $\\to$I: dois exemplos"}
$p\to(q\to r),\ p\to q,\ p \vdash r$ (só $\to$E):

```{.fitch seq="p -> (q -> r), p -> q, p |- r"}
p -> (q -> r)
p -> q
p
---
q -> r               ; ->E, 1, 3
q                    ; ->E, 2, 3
r                    ; ->E, 4, 5
```

$(p\lor q)\to r \vdash p\to r$: a conclusão é uma implicação, por isso
imagina-se $p$ e procura-se $r$.

```{.fitch seq="(p \/ q) -> r |- p -> r"}
(p \/ q) -> r
---
|> p
|  p \/ q            ; vI, 2
|  r                 ; ->E, 1, 3
p -> r               ; ->I, 2-4
```
:::

### Deduções sem premissas

Com $\to$I, uma dedução com premissas converte-se numa **sem premissas**:
imagina-se a premissa numa caixa e no fim aplica-se $\to$I. Em Fitch, uma
dedução sem premissas começa logo com uma caixa.

::: {.definicao title="--- Lema da dedução †"}
(Apontamentos de Nelma Moreira, Lema 1.4.)
$$\Sigma \cup \{\phi\} \vdash \psi \quad\text{sse}\quad \Sigma \vdash \phi\to\psi.$$

- ($\Rightarrow$) Imagina-se $\phi$ numa caixa, repetem-se lá dentro os
  passos da dedução de $\psi$ e aplica-se $\to$I.
- ($\Leftarrow$) Acrescenta-se $\phi$ às premissas e aplica-se $\to$E.

Logo $\phi_1, \dots, \phi_n \vdash \psi$ sse
$\vdash \phi_1 \to (\phi_2 \to \cdots (\phi_n \to \psi))$.
:::

::: {.exemplo title="--- $\\vdash \\phi\\to\\neg\\neg\\phi$ e uma distributividade"}
$\vdash \phi\to\neg\neg\phi$ é $\phi\vdash\neg\neg\phi$ "embrulhada" numa
caixa:

```{.fitch seq="|- phi -> ~~phi"}
|> phi
||> ~phi
||  F                ; FI, 1, 2
|  ~~phi             ; ~I, 2-3
phi -> ~~phi         ; ->I, 1-4
```

$\vdash (p\lor(q\land r))\to((p\lor q)\land(p\lor r))$: $\to$I por fora,
$\lor$E por dentro e, em cada caso, $\lor$I e $\land$I.

```{.fitch seq="|- (p \/ (q /\ r)) -> ((p \/ q) /\ (p \/ r))"}
|> p \/ (q /\ r)
||> p
||  p \/ q                         ; vI, 2
||  p \/ r                         ; vI, 2
||  (p \/ q) /\ (p \/ r)           ; &I, 3, 4
||> q /\ r
||  q                              ; &E, 6
||  r                              ; &E, 6
||  p \/ q                         ; vI, 7
||  p \/ r                         ; vI, 8
||  (p \/ q) /\ (p \/ r)           ; &I, 9, 10
|  (p \/ q) /\ (p \/ r)            ; vE, 1, 2-5, 6-11
(p \/ (q /\ r)) -> ((p \/ q) /\ (p \/ r))   ; ->I, 1-12
```
:::

::: {.exemplo title="--- Exercício 2.5(a) (lab, proplogicproofs.pdf)"}
$(p\land q)\to r,\ p \vdash q\to r$. A conclusão é uma implicação:
imaginar $q$, chegar a $r$, $\to$I.

```{.fitch seq="(p /\ q) -> r, p |- q -> r"}
(p /\ q) -> r
p
---
|> q
|  p /\ q            ; &I, 2, 3
|  r                 ; ->E, 1, 4
q -> r               ; ->I, 3-5
```
:::

::: {.exemplo title="--- Exercício 2.5(d) (lab, proplogicproofs.pdf)"}
$p\lor\neg q,\ \neg r\to q,\ r\to\neg s,\ s \vdash p$. A premissa
$p\lor\neg q$ tem $p$ de um lado: $\lor$E com $\gamma = p$.

- **Caso $p$**: repetição.
- **Caso $\neg q$**: mostra-se que é **impossível** ($\mathbf{F}$) e usa-se
  $\mathbf{F}$E. $\neg q$ e $\neg r\to q$ obrigam a $r$ (com $\neg r$
  vinha $q$); $r$ dá $\neg s$, contra $s$.

```{.fitch seq="p \/ ~q, ~r -> q, r -> ~s, s |- p"}
p \/ ~q
~r -> q
r -> ~s
s
---
|> p
|  p                 ; R, 5
|> ~q
||> ~r
||  q                ; ->E, 2, 8
||  F                ; FI, 9, 7
|  ~~r               ; ~I, 8-10
|  r                 ; ~E, 11
|  ~s                ; ->E, 3, 12
|  F                 ; FI, 4, 13
|  p                 ; FE, 14
p                    ; vE, 1, 5-6, 7-15
```
:::

::: {.pratica title="--- Implicação, parte 1 (proplogicproofs.pdf)"}
- **2.4 (d)** e **2.4 (f)** As deduções dadas são válidas? Se não, qual o
  passo errado e existe uma dedução correta? (Ambas têm um passo errado;
  numa delas há dedução correta, e tens de a escrever.)
- **2.5 (b)** $q\to p,\ q\to\neg p \vdash \neg q$.
- **2.5 (e)** $p\to(q\lor r),\ q\to s,\ r\to t \vdash p\to(s\lor t)$.
  Pista: $\to$I por fora, $\lor$E por dentro.
- **2.5 (g)** $(t\to(r\lor p))\to((\neg r\lor k)\land\neg k) \vdash \neg r$.
  Pista: imaginar $r$; para usar a premissa precisas de $t\to(r\lor p)$,
  que se obtém com $\to$I.
- **Slide 9** "Se chumbas, repetes. Se não estudas, chumbas. Não estás a
  repetir. Logo estudas, ou chumbas, ou as duas": com $r$ = chumbas, $t$ =
  repetes, $e$ = estudas, deduz
  $r\to t,\ \neg e\to r,\ \neg t \vdash e\lor r\lor(e\land r)$.

As alíneas (c) e (f) da 2.5 são a mesma técnica; não precisas de as
fazer.
:::

::: {.pratica title="--- Implicação, parte 2: deduções sem premissas (proplogicproofs.pdf)"}
- **2.6 (b)** $\vdash (\delta\to\psi)\to((\neg\delta\to\neg\phi)\to(\phi\to\psi))$.
  Três $\to$I encaixados; no fim, para chegar a $\delta$, contradição.
- **2.6 (d)** $\vdash \delta\to(\neg\phi\to\neg(\delta\to\phi))$.
- **2.6 (e)** $\vdash ((\phi\to\delta)\land(\delta\to\phi))\to((\phi\lor\delta)\to(\phi\land\delta))$.
- **2.8 (a)** $\delta\to(\phi\to\psi),\ \neg\psi,\ \delta \vdash \neg\phi$.
- **2.8 (c)** $\vdash (\delta\to(\phi\to\psi))\to(\phi\to(\delta\to\psi))$.
- **2.8 (e)** $\vdash ((\phi\to\delta)\to\delta)\to((\delta\to\phi)\to\phi)$.
  A mais difícil: para usar $(\phi\to\delta)\to\delta$ precisas de
  $\phi\to\delta$; consegue-se dentro de uma contradição sobre $\neg\phi$.
- **2.8 (g)** $\delta,\ \neg\phi \vdash \neg(\delta\to\phi)$.
- **2.9 (e)** e **2.9 (f)** São válidas? Para a que não for, dá um
  contraexemplo e usa a integridade.

Ficam de fora a 2.6 (a), (c) e a 2.8 (b), (d), (f): são as mesmas
técnicas.
:::

## Construir uma dedução: estratégias, regras derivadas e raciocínios

### Estratégias

Uma dedução constrói-se **de trás para a frente**: escreve-se a conclusão
em baixo e pergunta-se "que regra a dá, e o que me falta para a usar?".
Cada resposta é um objetivo mais pequeno.

::: {.definicao title="--- Estratégias (folha 2, página 1)"}
Olha para o que falta deduzir e para as premissas e hipóteses:

1. Falta uma **implicação** $\psi\to\theta$: imagina $\psi$, deduz
   $\theta$, aplica $\to$I.
2. Falta uma **negação** $\neg\psi$: imagina $\psi$, deduz $\mathbf{F}$,
   aplica $\neg$I.
3. **Por contradição**, quando nada mais serve (falta uma letra ou uma
   disjunção sem disjunção nas premissas): imagina $\neg\phi$, deduz
   $\mathbf{F}$, aplica $\neg$I e depois $\neg$E.
4. Tens uma **disjunção** $\phi\lor\psi$ e queres $\gamma$: imagina $\phi$
   e deduz $\gamma$, imagina $\psi$ e deduz $\gamma$, aplica $\lor$E.
5. Queres $\mathbf{F}$ e tens $\neg\phi$: deduz $\phi$ e aplica
   $\mathbf{F}$I.
6. Tens $\phi\to\theta$ e queres $\theta$: deduz $\phi$ e aplica $\to$E.
:::

::: {.definicao title="--- Equivalência dedutiva ($\\dashv\\vdash$)"}
(Aula 7; usada nas 2.11 e 2.12.) $\phi \dashv\vdash \psi$ se
$\phi \vdash \psi$ **e** $\psi \vdash \phi$: são **duas deduções**, uma em
cada sentido.
:::

::: {.exemplo title="--- Exercício 2.11(e) (lab, proplogicproofs.pdf)"}
$\delta_1\to\delta_2 \dashv\vdash \neg(\delta_1\land\neg\delta_2)$: duas
deduções.

**($\vdash$)** Falta uma negação (estratégia 2): imaginar
$\delta_1\land\neg\delta_2$, chegar a $\mathbf{F}$.

```{.fitch seq="delta1 -> delta2 |- ~(delta1 /\ ~delta2)"}
delta1 -> delta2
---
|> delta1 /\ ~delta2
|  delta1            ; &E, 2
|  ~delta2           ; &E, 2
|  delta2            ; ->E, 1, 3
|  F                 ; FI, 5, 4
~(delta1 /\ ~delta2) ; ~I, 2-6
```

**($\dashv$)** Falta uma implicação (estratégia 1): imaginar $\delta_1$ e
chegar a $\delta_2$. $\delta_2$ é uma letra: por contradição (estratégia
3), imaginar $\neg\delta_2$; com $\delta_1$ monta-se
$\delta_1\land\neg\delta_2$, contra a premissa (estratégia 5).

```{.fitch seq="~(delta1 /\ ~delta2) |- delta1 -> delta2"}
~(delta1 /\ ~delta2)
---
|> delta1
||> ~delta2
||  delta1 /\ ~delta2  ; &I, 2, 3
||  F                ; FI, 4, 1
|  ~~delta2          ; ~I, 3-5
|  delta2            ; ~E, 6
delta1 -> delta2     ; ->I, 2-7
```
:::

::: {.exemplo title="--- Aula 7, slide 9 (a): $\\phi\\to\\psi \\vdash \\neg\\phi\\lor\\psi$"}
Falta uma disjunção e não há disjunção nas premissas: por contradição
(estratégia 3), imaginar $\neg(\neg\phi\lor\psi)$. Para usar a premissa
($\to$E) falta $\phi$, outra letra: de novo por contradição, imaginar
$\neg\phi$, que dá $\neg\phi\lor\psi$ por $\lor$I, contra a hipótese
(estratégia 5). Com $\phi$ sai $\psi$ e, outra vez, $\neg\phi\lor\psi$.

```{.fitch seq="phi -> psi |- ~phi \/ psi"}
phi -> psi
---
|> ~(~phi \/ psi)
||> ~phi
||  ~phi \/ psi      ; vI, 3
||  F                ; FI, 4, 2
|  ~~phi             ; ~I, 3-5
|  phi               ; ~E, 6
|  psi               ; ->E, 1, 7
|  ~phi \/ psi       ; vI, 8
|  F                 ; FI, 9, 2
~~(~phi \/ psi)      ; ~I, 2-10
~phi \/ psi          ; ~E, 11
```
:::

### Regras derivadas

**Regras derivadas** (Aula 7) são atalhos: cada uma resume uma dedução
feita só com as regras base. A folha 2 diz "In case you use derived rules,
you should prove them separately": pode usar-se MT, RA, TE ou $\neg\neg$I,
mas escrevendo também a dedução de cada uma (as de baixo). As soluções
usam só as regras base.

::: {.definicao title="--- Regras derivadas e as suas deduções"}
**Modus tollens** (MT): de $\phi\to\psi$ e $\neg\psi$ tira-se $\neg\phi$.
$$\dfrac{\phi\to\psi \qquad \neg\psi}{\neg\phi}\,{\scriptstyle\mathrm{MT}}$$

```{.fitch seq="phi -> psi, ~psi |- ~phi"}
phi -> psi
~psi
---
|> phi
|  psi               ; ->E, 1, 3
|  F                 ; FI, 4, 2
~phi                 ; ~I, 3-5
```

**Introdução da dupla negação** ($\neg\neg$I) e **redução ao absurdo** (RA):
$$\dfrac{\phi}{\neg\neg\phi}\,{\scriptstyle\neg\neg\mathrm{I}}
\qquad\qquad
\dfrac{\begin{array}{c}[\neg\phi]\\ \vdots\\ \mathbf{F}\end{array}}{\phi}\,{\scriptstyle\mathrm{RA}}$$
$\neg\neg$I é $\phi \vdash \neg\neg\phi$ (secção da negação). RA abrevia
"$\neg$I (dá $\neg\neg\phi$) e depois $\neg$E", como no exemplo (d). Nos
slides, RA justifica-se assim: uma dedução de $\mathbf{F}$ a partir de
$\neg\phi$ dá, por $\to$I, $\neg\phi\to\mathbf{F}$; basta então
$\neg\phi\to\mathbf{F} \vdash \phi$:

```{.fitch seq="~phi -> F |- phi"}
~phi -> F
---
|> ~phi
|  F                 ; ->E, 1, 2
~~phi                ; ~I, 2-3
phi                  ; ~E, 4
```
:::

::: {.definicao title="--- Terceiro excluído (TE): $\\vdash \\phi\\lor\\neg\\phi$"}
Imagina-se $\neg(\phi\lor\neg\phi)$ e chega-se a $\mathbf{F}$: $\phi$ é
impossível (daria $\phi\lor\neg\phi$), logo $\neg\phi$; mas $\neg\phi$
também dá $\phi\lor\neg\phi$.

```{.fitch seq="|- phi \/ ~phi"}
|> ~(phi \/ ~phi)
||> phi
||  phi \/ ~phi      ; vI, 2
||  F                ; FI, 3, 1
|  ~phi              ; ~I, 2-4
|  phi \/ ~phi       ; vI, 5
|  F                 ; FI, 6, 1
~~(phi \/ ~phi)      ; ~I, 1-7
phi \/ ~phi          ; ~E, 8
```
:::

::: {.definicao title="--- Contraposição: $\\phi\\to\\psi \\dashv\\vdash \\neg\\psi\\to\\neg\\phi$"}
Sentido $\vdash$ (o outro é igual, com um $\neg$E no fim): MT dentro de
um $\to$I.

```{.fitch seq="phi -> psi |- ~psi -> ~phi"}
phi -> psi
---
|> ~psi
||> phi
||  psi              ; ->E, 1, 3
||  F                ; FI, 4, 2
|  ~phi              ; ~I, 3-5
~psi -> ~phi         ; ->I, 2-6
```
:::

::: {.exemplo title="--- Usar regras derivadas (Aula 7): $\\neg q\\to\\neg p \\vdash p\\to\\neg\\neg q$"}
Falta uma implicação: imaginar $p$ e chegar a $\neg\neg q$. O MT aplicado
a $\neg q\to\neg p$ precisa de $\neg\neg p$ (a negação do consequente
$\neg p$), que vem de $p$ por $\neg\neg$I. Em exame, MT e $\neg\neg$I
teriam de vir provados à parte (caixa acima).

```{.fitch seq="~q -> ~p |- p -> ~~q"}
~q -> ~p
---
|> p
|  ~~p               ; ~~I, 2
|  ~~q               ; MT, 1, 3
p -> ~~q             ; ->I, 2-4
```
:::

### Raciocínios em português (2.1--2.3, 2.7)

Um **raciocínio** é uma lista de **premissas** e uma **conclusão**. Para o
analisar, dá-se uma letra a cada frase simples e traduz-se; só interessa
a estrutura.

::: definicao
- **Válido**: a conclusão é consequência das premissas (verdadeira sempre
  que elas o são). Mostra-se com uma dedução.
- **Não válido**: mostra-se com um **contraexemplo**, uma valoração com as
  premissas verdadeiras e a conclusão falsa.
- Um raciocínio válido com premissas **de facto** verdadeiras diz-se
  **sólido**.
:::

::: {.exemplo title="--- O raciocínio do Paulo (Aula 5)"}
"Se o Paulo adormecer e alguém o acordar, ele pragueja. O Paulo
adormeceu. Ele não praguejou. Logo, ninguém o acordou." Com $p$ = "o
Paulo adormece", $q$ = "alguém o acorda" e $r$ = "ele pragueja":
$(p\land q)\to r,\ p,\ \neg r \vdash \neg q$.

Falta uma negação: imagina-se $q$; com $p$ monta-se $p\land q$, que dá
$r$, contra $\neg r$.

```{.fitch seq="(p /\ q) -> r, p, ~r |- ~q"}
(p /\ q) -> r
p
~r
---
|> q
|  p /\ q            ; &I, 2, 4
|  r                 ; ->E, 1, 5
|  F                 ; FI, 6, 3
~q                   ; ~I, 4-7
```
:::

::: {.definicao title="--- Formas de raciocínio com nome †"}
(A 2.1 pede para "identificar a regra de inferência".)

| Nome | Forma | Em DN |
|:-------------|:-----------------------|:----------------|
| *Modus ponens* | $\phi\to\psi,\ \phi$ logo $\psi$ | $\to$E |
| *Modus tollens* | $\phi\to\psi,\ \neg\psi$ logo $\neg\phi$ | MT |
| Silogismo hipotético | $\phi\to\psi,\ \psi\to\theta$ logo $\phi\to\theta$ | $\to$I com dois $\to$E |
| Silogismo disjuntivo | $\phi\lor\psi,\ \neg\phi$ logo $\psi$ | $\lor$E (2.9 a) |
| Prova por casos | $\phi\to\theta,\ \neg\phi\to\theta$ logo $\theta$ | TE + $\lor$E |
| Contraposição | $\phi\to\psi$ logo $\neg\psi\to\neg\phi$ | acima |

**Falácias** (parecem válidas mas **não são**): *afirmação do
consequente* ($\phi\to\psi,\ \psi$ logo $\phi$; contraexemplo
$v(\phi)=F$, $v(\psi)=V$) e *negação do antecedente*
($\phi\to\psi,\ \neg\phi$ logo $\neg\psi$; mesmo contraexemplo).
:::

::: {.pratica title="--- Regras derivadas, raciocínios e equivalências (proplogicproofs.pdf)"}
- **2.1 (a)** e **(b)** Escreve a forma lógica; se for válido, diz a
  regra (tabela acima); se não, dá o contraexemplo.
- **2.2** Completa cada argumento com uma conclusão que o torne válido.
- **2.3** Associa cada tautologia (1)--(6) a um dos argumentos (a)--(f).
- **2.7** Formaliza as três hipóteses e deduz "choveu". Pista:
  estratégia 3 (imaginar que não choveu).
- **2.11 (g)** $(\phi\lor\psi)\to\delta \dashv\vdash (\phi\to\delta)\land(\psi\to\delta)$.
- **Aula 7, slide 9 (b)** $\neg(\phi\land\psi) \vdash \neg\phi\lor\neg\psi$
  (De Morgan, deduzido). Pista: como a (a), mas é preciso obter $\phi$
  **e** $\psi$ para contradizer a premissa.

A 2.12 (sem seta na folha) tem mais equivalências do mesmo tipo (De
Morgan, distributividade...): só se te sobrar tempo.
:::

## Propriedades de $\vdash$

As 2.10 e 2.15 pedem para provar ou refutar afirmações gerais sobre
$\vdash$†:

- **Verdadeira:** constrói-se a dedução pedida **a partir das deduções
  dadas**, copiando as suas linhas (com os números ajustados) e
  acrescentando os passos que faltam. Uma dedução de $\phi$ a partir de
  $\Sigma$ é também dedução de $\phi$ a partir de qualquer
  $\Sigma' \supseteq \Sigma$: as regras não olham para as premissas que
  não usam.
- **Falsa:** instancia-se com fórmulas concretas e, para o "$\nvdash$",
  usa-se um contraexemplo + **integridade**.

::: {.exemplo title="--- Exercício 2.10(a) e (b) (lab, proplogicproofs.pdf)"}
**(a) Se $\vdash\psi$, então $\delta_1, \dots, \delta_n \vdash \psi$ ---
VERDADEIRO.**

Seja $\phi_1, \dots, \phi_m$ ($\phi_m = \psi$) uma dedução de $\psi$ sem
premissas. Escrevem-se $\delta_1, \dots, \delta_n$ como premissas (linhas
$1, \dots, n$) e a seguir $\phi_1, \dots, \phi_m$, somando $n$ aos números
de linha das justificações. Cada $\phi_i$ continua justificado pela mesma
regra, aplicada às mesmas fórmulas, que continuam acessíveis (as
premissas novas estão na barra principal e não fecham nenhuma
sub-dedução). A última linha é $\psi$: $\delta_1, \dots, \delta_n \vdash \psi$.
$\blacksquare$

**(b) Se $\delta_1, \dots, \delta_n \vdash \psi$, então $\vdash\psi$ ---
FALSO.** Contraexemplo: $n=1$, $\delta_1 = p$, $\psi = p$. Tem-se
$p \vdash p$:

```{.fitch seq="p |- p"}
p
---
p                    ; R, 1
```

Mas $\nvdash p$: com $v(p) = F$, $\not\models_v p$, logo $\not\models p$;
se houvesse uma dedução $\vdash p$, pela integridade ter-se-ia
$\models p$. $\blacksquare$
:::

::: {.pratica title="--- Propriedades de $\\vdash$ (proplogicproofs.pdf)"}
- **2.10 (e)** Se $\delta_1,\delta_2 \vdash \phi\to\psi$ e
  $\delta_1 \vdash \phi$, então $\delta_1,\delta_2 \vdash \psi$.
- **2.10 (f)** Se $\delta_1,\delta_2 \vdash \phi\to\psi$ e
  $\delta_1 \vdash \phi$, então $\delta_1 \vdash \psi$. (Compara com a (e):
  só muda o lado direito.)
- **2.10 (g)** Se $\delta_1 \vdash \phi\to\psi$ e $\delta_2 \vdash \phi$,
  então $\delta_1,\delta_2 \vdash \psi$.
- **2.15 (a)** e **(b)** Se para **qualquer** $\delta$ se tem
  $\Sigma\vdash\delta$ ou $\Gamma\vdash\delta$, então $\Sigma$ ou $\Gamma$
  é insatisfazível, e $\Sigma\cup\Gamma$ é insatisfazível. Pista: escolhe
  $\delta = \mathbf{F}$.

As restantes alíneas da 2.10 são a mesma técnica. As 2.13, 2.14 e 2.16
(sem seta) também.
:::


# Aula 8 --- Outros sistemas dedutivos

DN não tem axiomas e tem regras de introdução e eliminação para cada
conectivo. Esta aula apresenta três alternativas: um sistema **à Hilbert**
(só axiomas e *modus ponens*) e dois sistemas **automatizáveis** que
provam por refutação (*tableaux* e resolução).

## O sistema de Hilbert $\mathcal{H}$

::: {.definicao title="--- Sistema $\\mathcal{H}$"}
Usa só o conjunto completo de conectivos $\{\neg,\to\}$ (os outros são
abreviaturas). Tem três **axiomas** e uma **regra**:

- **(A1)** $\phi\to(\psi\to\phi)$
- **(A2)** $(\phi\to(\psi\to\theta))\to((\phi\to\psi)\to(\phi\to\theta))$
- **(A3)** $(\neg\psi\to\neg\phi)\to((\neg\psi\to\phi)\to\psi)$
- ***Modus ponens*** (MP): de $\phi$ e $\phi\to\psi$ infere-se $\psi$.

Os axiomas são **esquemas**†: qualquer fórmula obtida substituindo
$\phi,\psi,\theta$ por fórmulas é um axioma. Uma dedução em $\mathcal{H}$
é uma lista numerada em que cada linha é uma premissa, uma instância de
um axioma (dizendo a substituição) ou resulta de duas linhas anteriores
por MP ($\Sigma\vdash_{\mathcal{H}}\phi$).
:::

::: {.definicao title="--- Resultados sobre $\\mathcal{H}$"}
- **Teorema da dedução:** se $\Sigma\cup\{\psi\}\vdash_{\mathcal{H}}\theta$
  então $\Sigma\vdash_{\mathcal{H}}\psi\to\theta$. (Em DN isto é a própria
  regra $\to$I; em $\mathcal{H}$, sem hipóteses temporárias, é um teorema
  sobre o sistema.)
- **$\Sigma\vdash_{DN}\phi$ sse $\Sigma\vdash_{\mathcal{H}}\phi$.**
  ($\Leftarrow$) os três axiomas são teoremas de DN (provados abaixo e na
  prática) e MP é a regra $\to$E. ($\Rightarrow$) toda a dedução em DN se
  pode traduzir para $\mathcal{H}$ (não se faz na cadeira).
- **Corolário:** $\mathcal{H}$ é íntegro e completo, porque DN o é.
:::

::: {.exemplo title="--- Uma prova em $\\mathcal{H}$: $\\vdash_{\\mathcal{H}} \\phi\\to\\phi$ †"}
Sem $\to$I, nem uma fórmula tão simples se prova supondo $\phi$: é preciso
escolher bem as instâncias dos axiomas e encadear MPs.

| | Fórmula | Justificação |
|:-:|:-----------------------------|:-----------------------|
| 1 | $\phi\to((\phi\to\phi)\to\phi)$ | A1, $\psi:=\phi\to\phi$ |
| 2 | $(\phi\to((\phi\to\phi)\to\phi))\to((\phi\to(\phi\to\phi))\to(\phi\to\phi))$ | A2, $\psi:=\phi\to\phi$, $\theta:=\phi$ |
| 3 | $(\phi\to(\phi\to\phi))\to(\phi\to\phi)$ | MP, 1, 2 |
| 4 | $\phi\to(\phi\to\phi)$ | A1, $\psi:=\phi$ |
| 5 | $\phi\to\phi$ | MP, 4, 3 |

Em DN é uma linha: supor $\phi$ e aplicar $\to$I. É por isso que se
deduz em DN e se usa $\mathcal{H}$ para raciocinar *sobre* o sistema.
:::

::: {.exemplo title="--- A2 é teorema de DN (Aula 7, slide 9 (d))"}
Três implicações encaixadas: supor os três antecedentes e chegar a
$\theta$ com três $\to$E.

```{.fitch seq="|- (phi -> (psi -> theta)) -> ((phi -> psi) -> (phi -> theta))"}
|> phi -> (psi -> theta)
||> phi -> psi
|||> phi
|||  psi             ; ->E, 2, 3
|||  psi -> theta    ; ->E, 1, 3
|||  theta           ; ->E, 5, 4
||  phi -> theta     ; ->I, 3-6
|  (phi -> psi) -> (phi -> theta)  ; ->I, 2-7
(phi -> (psi -> theta)) -> ((phi -> psi) -> (phi -> theta))  ; ->I, 1-8
```
:::

::: {.pratica title="--- Axiomas de $\\mathcal{H}$ em DN (Aula 7, slide 9)"}
- **Aula 7, slide 9 (c)** $\vdash \phi\to(\psi\to\phi)$ (A1). Pista: a
  regra R.
- **Aula 7, slide 9 (e)** $\vdash (\neg\psi\to\neg\phi)\to((\neg\psi\to\phi)\to\psi)$
  (A3). Pista: depois de supor os dois antecedentes, $\psi$ é uma letra:
  por contradição.
:::

## *Tableaux* semânticos

**Para que serve.** Para mostrar que $\phi$ é tautologia (logo teorema)
sem inventar uma dedução. Supõe-se que $\phi$ é **falsa** (escreve-se
$\neg\phi$) e procura-se uma valoração que o permita, desmontando as
fórmulas em pedaços cada vez mais simples. Cada ramo da árvore é uma
tentativa. Se **todos** os ramos chegam a uma contradição ($\psi$ e
$\neg\psi$ no mesmo ramo), nenhuma valoração torna $\phi$ falsa e $\phi$ é
tautologia. Se sobrar um ramo aberto, ele dá o contraexemplo.

É um sistema **automatizável**: cada fórmula nova é subfórmula (ou
negação de subfórmula†) de uma de cima, por isso a procura é finita. Em
DN, o $\to$E não tem esta propriedade (de $\psi$ não se adivinha o $\phi$
de $\phi$ e $\phi\to\psi$). A resolução (secção seguinte) e o cálculo de
sequentes de Gentzen também são automatizáveis.

::: {.definicao title="--- Receita: dedução por tableau de φ"}
1. **Raiz:** $\neg\phi$ (nó 1).
2. Escolhe uma fórmula ainda por expandir num ramo aberto e expande-a com
   a tabela abaixo, citando o nó expandido (os números à esquerda e entre
   $[\,]$ nas figuras). Primeiro as $\alpha$ e os $\neg\neg$, que não
   ramificam; as $\beta$ no fim.
3. Uma $\beta$ expande-se em **todos** os ramos abertos abaixo dela.
4. Um ramo com $\psi$ e $\neg\psi$, para qualquer $\psi$ (não só letras),
   **fecha**: marca-se $\times$ e citam-se os dois nós.
5. Todos os ramos fechados: o tableau é **fechado** e $\phi$ é teorema. Um
   ramo aberto com tudo expandido: as suas letras dão uma valoração que
   satisfaz $\neg\phi$, isto é, um contraexemplo a $\models\phi$.
:::

### Como se expande cada fórmula (notação de Smullyan)

As fórmulas que não são literais dividem-se em dois tipos:

- **$\alpha$** ("e"): verdadeira sse **os dois** componentes o são. Os
  dois entram **seguidos no mesmo ramo**.
- **$\beta$** ("ou"): verdadeira sse **algum** componente o é. O ramo
  **divide-se em dois**, um para cada componente.

::: {.definicao title="--- Tabela α/β e regras de expansão"}
| $\alpha$ | $\alpha_1$ | $\alpha_2$ | | $\beta$ | $\beta_1$ | $\beta_2$ |
|:-:|:-:|:-:|---|:-:|:-:|:-:|
| $\phi\land\psi$ | $\phi$ | $\psi$ | | $\neg(\phi\land\psi)$ | $\neg\phi$ | $\neg\psi$ |
| $\neg(\phi\lor\psi)$ | $\neg\phi$ | $\neg\psi$ | | $\phi\lor\psi$ | $\phi$ | $\psi$ |
| $\neg(\phi\to\psi)$ | $\phi$ | $\neg\psi$ | | $\phi\to\psi$ | $\neg\phi$ | $\psi$ |

$$\dfrac{\neg\neg\phi}{\phi}\qquad
\dfrac{\neg\mathbf{F}}{\mathbf{V}}\qquad
\dfrac{\neg\mathbf{V}}{\mathbf{F}}\qquad
\dfrac{\alpha}{\begin{array}{c}\alpha_1\\ \alpha_2\end{array}}\qquad
\dfrac{\beta}{\beta_1 \mid \beta_2}$$

Para toda a valoração $v$: $v(\alpha)=v(\alpha_1)\land v(\alpha_2)$ e
$v(\beta)=v(\beta_1)\lor v(\beta_2)$. As linhas com $\neg$ são De Morgan e
$\neg(\phi\to\psi)\Leftrightarrow\phi\land\neg\psi$.
:::

**Erros típicos:** tratar $\neg(\phi\to\psi)$ como $\beta$ (é $\alpha$:
$\phi$ e $\neg\psi$); expandir $\phi\to\psi$ em $\phi \mid \psi$ (é
$\neg\phi \mid \psi$); expandir uma $\beta$ só num dos ramos abaixo dela.

::: {.definicao title="--- Definições formais e integridade"}
Um **tableau** para $\{\phi_1,\dots,\phi_n\}$ é a árvore de um só ramo
$\phi_1,\dots,\phi_n$, ou o que resulta de um tableau por uma regra de
expansão (os nós novos acrescentam-se no fim do ramo). Um ramo é
**satisfazível** se o conjunto das suas fórmulas o é; o tableau é
satisfazível se algum ramo o é. Uma **dedução por tableau** de $\phi$ é um
tableau fechado para $\{\neg\phi\}$.

- Expandir um tableau satisfazível dá um tableau satisfazível (pelas
  igualdades de Smullyan).
- Se há um tableau fechado para $\Gamma$, $\Gamma$ é **insatisfazível** (um
  ramo fechado nunca é satisfazível).
- **Integridade:** se $\phi$ tem dedução por tableau, $\models\phi$.
- **Completude:** se $\models\phi$, $\phi$ tem dedução por tableau.
:::

::: {.exemplo title="--- Tableau para $\\{p\\land(\\neg q\\lor\\neg p)\\}$ (slide 11)"}
$\alpha$ dá $p$ e $\neg q\lor\neg p$; a $\beta$ divide o ramo. O ramo da
direita fecha ($p$ no nó 2 e $\neg p$ no 5); o da esquerda fica aberto:
o tableau **não é fechado**. O ramo aberto $\{p,\neg q\}$ dá $v(p)=V$,
$v(q)=F$, que satisfaz a fórmula.

```{.tableau .aberto}
p /\ (~q \/ ~p)
p                    ; 1
~q \/ ~p             ; 1
[
~q                   ; 3
|
~p                   ; 3
x                    ; 2, 5
]
```
:::

::: {.exemplo title="--- Exercício 2.17(a) / slide 14 (a): $\\neg((p\\lor q)\\land(\\neg p\\land\\neg q))$"}
Raiz: a negação, $\neg\neg((p\lor q)\land(\neg p\land\neg q))$. O
$\neg\neg$ (nó 2) e as duas $\alpha$ (nós 3--6) vêm antes da única $\beta$,
$p\lor q$ (nó 3). Os dois ramos fecham: $\neg p$/$p$ e $\neg q$/$q$.

```{.tableau seq="~((p \\/ q) /\\ (~p /\\ ~q))"}
~~((p \/ q) /\ (~p /\ ~q))
(p \/ q) /\ (~p /\ ~q)   ; 1
p \/ q               ; 2
~p /\ ~q             ; 2
~p                   ; 4
~q                   ; 4
[
p                    ; 3
x                    ; 5, 7
|
q                    ; 3
x                    ; 6, 9
]
```

Tableau fechado para $\{\neg\phi\}$, logo $\phi$ é teorema (e tautologia).
:::

::: {.exemplo title="--- Exercício 2.20 / slide 14 (b), por tableau: $((p\\to q)\\land(q\\to r))\\to\\neg(\\neg r\\land p)$"}
A raiz $\neg(\dots\to\dots)$ é $\alpha$ (nós 2, 3); $\neg\neg$ e duas
$\alpha$ dão os literais $\neg r$, $p$ e as implicações $p\to q$,
$q\to r$ (nós 4--8). Só ficam $\beta$: $p\to q$ (nó 7) divide em
$\neg p$, que fecha com o nó 6, e $q$; neste, $q\to r$ (nó 8) divide em
$\neg q$, que fecha com $q$, e $r$, que fecha com $\neg r$.

```{.tableau seq="((p -> q) /\\ (q -> r)) -> ~(~r /\\ p)"}
~(((p -> q) /\ (q -> r)) -> ~(~r /\ p))
(p -> q) /\ (q -> r) ; 1
~~(~r /\ p)          ; 1
~r /\ p              ; 3
~r                   ; 4
p                    ; 4
p -> q               ; 2
q -> r               ; 2
[
~p                   ; 7
x                    ; 6, 9
|
q                    ; 7
[
~q                   ; 8
x                    ; 11, 12
|
r                    ; 8
x                    ; 5, 14
]
]
```
:::

::: {.pratica title="--- Tableaux (proplogicproofs.pdf)"}
- **2.17 (b)** $((p\to q)\land(q\to r))\to(p\to r)$. Pista: igual ao
  exemplo do 2.20.
- **2.17 (c)** $(\neg p\to q)\to((p\to q)\to q)$.
- **2.17 (d)** $((p\to q)\to p)\to p$ (lei de Peirce). Repara que se
  prova sem $\land$ nem $\lor$.

A 2.22 (tableaux das 2.8 (b)--(e)) é a mesma técnica.
:::

## Resolução

**Para que serve.** O mesmo que o tableau, provar $\models\phi$ por
refutação (mostrando que $\neg\phi$ é insatisfazível), mas com **uma só
regra** e no formato de cláusulas do DLL (Aula 4). O DLL procura uma
valoração; a resolução procura uma refutação.

::: {.definicao title="--- Receita: dedução por resolução de φ"}
1. Calcula a **FNC de $\neg\phi$** com as equivalências da Aula 3, uma
   lei por passo.
2. Cada conjunção da FNC é uma **cláusula** (o conjunto dos seus
   literais). Numera-as.
3. Escolhe duas cláusulas em que uma tem $p$ e a outra $\neg p$; junta os
   restantes literais das duas: é a **resolvente**. Numera-a e cita as
   duas cláusulas.
4. Repete até obteres a cláusula vazia $\mathbf{F}$. Então $\neg\phi$ é
   insatisfazível e $\phi$ é teorema.
:::

::: {.definicao title="--- Sistema de resolução"}
Também é por **refutação**: para deduzir $\phi$, mostra-se que $\neg\phi$
é contradição. Trabalha com um conjunto $\Sigma$ de **cláusulas**
(conjuntos de literais, lidos como disjunções); a **cláusula vazia**
representa-se por $\mathbf{F}$. Não tem axiomas e tem **uma só regra**:
$$\dfrac{C\cup\{p\} \qquad C'\cup\{\neg p\}}{C\cup C'}$$
$C\cup C'$ é a **resolvente** das premissas. Uma dedução de $\mathbf{F}$ a
partir de um conjunto de cláusulas $\mathcal{C}$ é uma **refutação** de
$\mathcal{C}$. Uma **dedução por resolução** de $\phi$ é uma refutação das
cláusulas da **FNC de $\neg\phi$**.
:::

A regra é válida porque, se $v$ satisfaz as duas premissas, ou
$v(p)=F$ e então algum literal de $C$ é verdadeiro, ou $v(p)=V$ e algum
de $C'$ o é.

**Erros típicos†:**

- resolve-se **um só par** $p$/$\neg p$ de cada vez: de $\{p,q\}$ e
  $\{\neg p,\neg q\}$ sai $\{q,\neg q\}$ (ou $\{p,\neg p\}$), **nunca**
  $\mathbf{F}$ (com $v(p)=V$, $v(q)=F$ as duas são verdadeiras);
- a resolvente é um **conjunto**: literais repetidos contam uma vez
  ($\{q,r\}$ e $\{\neg q,r\}$ dão $\{r\}$);
- para ter a FNC de $\neg\phi$, aplica as regras da secção FNC (Aula 3);
  as linhas $\alpha$ de Smullyan dão logo
  $\neg(\phi\to\psi)\Leftrightarrow\phi\land\neg\psi$.

::: {.definicao title="--- Integridade e completude da resolução"}
Seja $\mathcal{C}=\{C_1,\dots,C_n\}$ um conjunto não vazio de cláusulas.

- **Integridade:** (i) se $R$ é resolvente de $C_i, C_j\in\mathcal{C}$,
  então $\mathcal{C}\models R$; (ii) se $\mathcal{C}\vdash_R\mathbf{F}$,
  $\mathcal{C}$ é insatisfazível.
- **Completude:** se $\mathcal{C}$ é insatisfazível, então
  $\mathcal{C}\vdash_R\mathbf{F}$.
:::

::: {.exemplo title="--- Refutação de um conjunto de cláusulas (slide 16)"}
$\{\{\neg p\},\{q,r\},\{\neg r,\neg s\},\{p,s\},\{\neg q,\neg s\}\}$
(cláusulas 1--5). Cada resolvente cita as duas cláusulas e o literal
eliminado:

- 6: $\{q,\neg s\}$ de 2 e 3 (elimina $r$);
- 7: $\{s\}$ de 4 e 1 (elimina $p$);
- 8: $\{\neg s\}$ de 6 e 5 (elimina $q$);
- 9: $\mathbf{F}$ de 7 e 8 (elimina $s$).

```{.resolucao}
{~p}
{q, r}
{~r, ~s}
{p, s}
{~q, ~s}
{q, ~s}              ; 2, 3
{s}                  ; 4, 1
{~s}                 ; 6, 5
F                    ; 7, 8
```
:::

::: {.exemplo title="--- Exercício 2.20 / slide 14 (b), por resolução"}
$\phi = ((p\to q)\land(q\to r))\to\neg(\neg r\land p)$. **FNC de
$\neg\phi$:**
$$\begin{aligned}
\neg\phi &\Leftrightarrow ((p\to q)\land(q\to r))\land\neg\neg(\neg r\land p)
  && \neg(\phi'\to\psi')\Leftrightarrow\phi'\land\neg\psi'\\
&\Leftrightarrow ((p\to q)\land(q\to r))\land(\neg r\land p)
  && \text{dupla negação}\\
&\Leftrightarrow (\neg p\lor q)\land(\neg q\lor r)\land\neg r\land p
  && \phi'\to\psi'\Leftrightarrow\neg\phi'\lor\psi' \text{ (duas vezes), associatividade}
\end{aligned}$$
**Cláusulas:** 1 $\{\neg p,q\}$, 2 $\{\neg q,r\}$, 3 $\{\neg r\}$,
4 $\{p\}$. **Refutação:** 5 $\{q\}$ de 1 e 4; 6 $\{r\}$ de 2 e 5;
7 $\mathbf{F}$ de 3 e 6.

```{.resolucao de="((p -> q) /\\ (q -> r)) -> ~(~r /\\ p)"}
{~p, q}
{~q, r}
{~r}
{p}
{q}                  ; 1, 4
{r}                  ; 2, 5
F                    ; 3, 6
```
:::

::: {.pratica title="--- Resolução (proplogicproofs.pdf)"}
- **2.18 (a)** Converte $(p\lor\neg q\lor r)\land\neg p\land(q\lor r\lor p)\land(p\lor\neg r)$
  num conjunto de cláusulas.
- **2.18 (b)** Deduz $\mathbf{F}$ desse conjunto só com a regra da
  resolução.
- **2.19** Refuta $\{\{\neg p,\neg q,r\},\{p,r\},\{q,r\},\{\neg r\}\}$.
  Pista: começa pela cláusula unitária.
- **2.21 (a)** $(p\to q)\to((\neg p\to q)\to q)$, por tableau **e** por
  resolução (usa também a secção anterior).
- **2.21 (b)** $q\to(p\to(q\land p))$, pelos dois métodos.
- **2.21 (c)** $q\to(\neg p\to\neg(q\to p))$, pelos dois métodos.

A 2.22 por resolução é a mesma técnica.
:::

# Aulas 9--10 --- Integridade, completude e decidibilidade

Estas aulas provam que $\Gamma\vdash\phi$ sse $\Gamma\models\phi$
(definições em "Quando não há dedução", Aulas 5--7). Nas práticas usa-se
sobretudo a **integridade**, para mostrar que algo **não** se deduz. As
provas em si raramente saem como exercício; o que se pede são casos
pequenos (deduções do Lema 1). Mesmo havendo tabelas de verdade, as
deduções valem a pena: podem ser mais curtas do que $2^n$ linhas, um
computador verifica-as e são o único método na lógica de primeira ordem.

## Integridade de DN

::: {.definicao title="--- Integridade de DN"}
Se $\Sigma \vdash \phi$ então $\Sigma \models \phi$. **Corolário:** se
$\vdash \phi$ então $\models \phi$ (todo o teorema é tautologia).
:::

**Prova (por absurdo).** Seja $\phi_1, \dots, \phi_n = \phi$ uma dedução.
Mostra-se que **cada passo** é consequência semântica das premissas e
hipóteses abertas nesse passo. Suponha-se que não, e seja $p$ o
**primeiro** passo cuja fórmula não é consequência das premissas
$\phi_1, \dots, \phi_k$ abertas em $p$. Vê-se, regra a regra, que isso é
impossível:

- **$\to$E** (de $\phi\to\theta$ e $\phi$ obtém-se $\theta$). As premissas
  de $\phi\to\theta$ e de $\phi$ estão entre $\phi_1, \dots, \phi_k$ e,
  como esses passos vêm antes de $p$, ambas são consequência delas. Por
  hipótese há $v$ com $v(\phi_i) = V$ para todo o $i$ e $v(\theta) = F$;
  então também $v(\phi) = v(\phi\to\theta) = V$, o que contradiz a tabela
  da implicação.
- **$\to$I** (da sub-dedução $[\phi]\dots\theta$ obtém-se
  $\phi\to\theta$). As premissas de $\theta$ são algumas de
  $\phi_1, \dots, \phi_k$ e $\phi$, e $\theta$ é consequência delas. Por
  hipótese há $v$ com $v(\phi_i) = V$ e $v(\phi\to\theta) = F$, logo
  $v(\phi) = V$ e $v(\theta) = F$: contradiz $\phi_1, \dots, \phi_k,
  \phi \models \theta$.
- **$\mathbf{F}$E** (de $\mathbf{F}$ obtém-se $\phi$). As premissas de
  $\phi$ são as de $\mathbf{F}$, e $\mathbf{F}$ é consequência delas; isso
  só acontece se $\phi_1, \dots, \phi_k$ forem **insatisfazíveis**. Então
  $\phi$ é consequência delas (vacuamente: não há $v$ que as satisfaça).
- As restantes regras† resolvem-se da mesma maneira, com a tabela do
  conectivo:

| Regra | Porque é que a conclusão é consequência das premissas abertas† |
|:--|:----------------|
| $\land$I, $\land$E | $v(\phi\land\psi)=V$ sse $v(\phi)=V$ e $v(\psi)=V$ |
| $\lor$I | se $v(\phi)=V$, então $v(\phi\lor\psi)=V$ |
| $\lor$E | uma $v$ que satisfaz $\phi\lor\psi$ satisfaz $\phi$ ou $\psi$, e em cada caso a sub-dedução dá $v(\gamma)=V$ |
| $\neg$I | se as premissas mais $\phi$ dão $\mathbf{F}$, nenhuma $v$ que as satisfaz satisfaz $\phi$, logo $v(\neg\phi)=V$ |
| $\neg$E | $v(\neg\neg\phi)=V$ sse $v(\phi)=V$ |
| $\mathbf{F}$I | nenhuma $v$ satisfaz $\phi$ e $\neg\phi$: as premissas são insatisfazíveis |
| R | a fórmula repetida já era consequência (e as premissas abertas só crescem) |

Em todos os casos há contradição, logo esse passo $p$ não existe.

**Uso nas práticas.** Pela contraposição, se $\Sigma \not\models \psi$
então $\Sigma \nvdash \psi$: basta um contraexemplo (receita em "Quando
não há dedução", Aulas 5--7).

::: {.exemplo title="--- Afirmar o consequente não se deduz"}
**$p\to q,\ q \nvdash p$.** Seja $v(p)=F$, $v(q)=V$. De $\models_v q$
segue $\models_v p\to q$ e $\models_v q$, mas $\not\models_v p$. Logo
$p\to q,\ q \not\models p$ e, pela integridade de DN,
$p\to q,\ q \nvdash p$.
:::

::: {.pratica title="--- Integridade (Aulas 9-10, slide 11)"}
- **Aulas 9--10, slide 11** Mostra que $\neg p \lor (q \to p) \nvdash
  \neg p \land q$.
:::

## Completude de DN

Toda a consequência semântica se deduz em DN; em particular, toda a
tautologia é teorema. Parece mais difícil (quando todas as valorações
satisfazem $\phi$, tem de haver uma dedução), e a prova constrói-a.

::: {.definicao title="--- A fórmula ψ sob v"}
Para uma valoração $v$ e uma fórmula $\psi$:
$$\psi^v = \begin{cases} \psi & \text{se } v(\psi) = V\\ \neg\psi & \text{se } v(\psi) = F\end{cases}$$
$\psi^v$ é sempre verdadeira em $v$.
:::

::: {.definicao title="--- Lema 1"}
Se as variáveis de $\phi$ são $q_1, \dots, q_n$ e $v$ é uma valoração,
então $q_1^v, \dots, q_n^v \vdash \phi^v$.
:::

Exemplo: $\phi = p\land q$, $v(p) = V$, $v(q) = F$. Então $p^v = p$,
$q^v = \neg q$ e $(p\land q)^v = \neg(p\land q)$, e o lema dá
$p, \neg q \vdash \neg(p\land q)$: uma linha da tabela de verdade
transforma-se numa dedução.

**Prova do Lema 1**, por indução na estrutura de $\phi$ (número de
conectivos):

- $\phi = q_1$: $q_1^v \vdash q_1^v$ (R).
- $\phi = \neg\phi_1$, com $q_1^v, \dots, q_n^v \vdash \phi_1^v$ (hipótese
  de indução). Se $v(\phi) = V$, então $v(\phi_1) = F$ e
  $\phi^v = \neg\phi_1 = \phi_1^v$: já está. Se $v(\phi) = F$, então
  $v(\phi_1) = V$, $\phi_1^v = \phi_1$ e $\phi^v = \neg\neg\phi_1$:
  acrescenta-se $\neg\neg$I à dedução de $\phi_1$.
- $\phi = \phi_1 \circ \phi_2$, com $\circ \in \{\land, \lor, \to\}$. Sejam
  $p_1, \dots, p_l$ e $r_1, \dots, r_k$ as variáveis de $\phi_1$ e
  $\phi_2$ ($\{q_1, \dots, q_n\}$ é a sua união). De
  $p_1^v, \dots, p_l^v \vdash \phi_1^v$ e
  $r_1^v, \dots, r_k^v \vdash \phi_2^v$ obtém-se, por $\land$I,
  $q_1^v, \dots, q_n^v \vdash \phi_1^v \land \phi_2^v$. Falta, em cada
  caso de valores, uma dedução $\phi_1^v \land \phi_2^v \vdash \phi^v$:

| $\circ$ | $v(\phi_1)$ | $v(\phi_2)$ | $\phi^v$ | dedução que falta |
|:-:|:-:|:-:|:-:|:--|
| $\to$ | V | F | $\neg(\phi_1\to\phi_2)$ | $\phi_1\land\neg\phi_2 \vdash \neg(\phi_1\to\phi_2)$ |
| $\to$ | F | F | $\phi_1\to\phi_2$ | $\neg\phi_1\land\neg\phi_2 \vdash \phi_1\to\phi_2$ |
| $\to$ | F | V | $\phi_1\to\phi_2$ | $\neg\phi_1\land\phi_2 \vdash \phi_1\to\phi_2$ |
| $\to$ | V | V | $\phi_1\to\phi_2$ | $\phi_1\land\phi_2 \vdash \phi_1\to\phi_2$ |
| $\land$ | V | V | $\phi_1\land\phi_2$ | nenhuma (já é $\phi^v$) |
| $\land$ | F | V | $\neg(\phi_1\land\phi_2)$ | $\neg\phi_1\land\phi_2 \vdash \neg(\phi_1\land\phi_2)$ |
| $\land$ | V | F | $\neg(\phi_1\land\phi_2)$ | $\phi_1\land\neg\phi_2 \vdash \neg(\phi_1\land\phi_2)$ |
| $\land$ | F | F | $\neg(\phi_1\land\phi_2)$ | $\neg\phi_1\land\neg\phi_2 \vdash \neg(\phi_1\land\phi_2)$ |
| $\lor$ | F | F | $\neg(\phi_1\lor\phi_2)$ | $\neg\phi_1\land\neg\phi_2 \vdash \neg(\phi_1\lor\phi_2)$ |
| $\lor$ | V | V | $\phi_1\lor\phi_2$ | $\phi_1\land\phi_2 \vdash \phi_1\lor\phi_2$ |
| $\lor$ | F | V | $\phi_1\lor\phi_2$ | $\neg\phi_1\land\phi_2 \vdash \phi_1\lor\phi_2$ |
| $\lor$ | V | F | $\phi_1\lor\phi_2$ | $\phi_1\land\neg\phi_2 \vdash \phi_1\lor\phi_2$ |

::: {.exemplo title="--- Um caso do Lema 1 (slide 20)"}
$\phi_1\land\neg\phi_2 \vdash \neg(\phi_1\to\phi_2)$: supõe-se a
implicação e chega-se a $\mathbf{F}$.

```{.fitch seq="phi1 /\ ~phi2 |- ~(phi1 -> phi2)"}
phi1 /\ ~phi2
---
|> phi1 -> phi2
|  phi1              ; &E, 1
|  phi2              ; ->E, 2, 3
|  ~phi2             ; &E, 1
|  F                 ; FI, 4, 5
~(phi1 -> phi2)      ; ~I, 2-6
```
:::

::: {.definicao title="--- Proposição 2: tautologias são teoremas"}
Se $\models \phi$ então $\vdash \phi$.
:::

**Prova.** Sejam $p_1, \dots, p_n$ as variáveis de $\phi$. Como $\phi$ é
tautologia, $v(\phi) = V$ e portanto $\phi^v = \phi$ para **toda** a $v$;
pelo Lema 1, $p_1^v, \dots, p_n^v \vdash \phi$ para toda a $v$. Em
particular, para cada escolha de $p_1^v, \dots, p_{n-1}^v$:
$$p_1^v, \dots, p_{n-1}^v, p_n \vdash \phi \qquad\text{e}\qquad p_1^v, \dots, p_{n-1}^v, \neg p_n \vdash \phi$$
Juntam-se as duas com TE ($\vdash p_n\lor\neg p_n$) e $\lor$E: a primeira
dedução é o caso $p_n$, a segunda o caso $\neg p_n$, e fica
$p_1^v, \dots, p_{n-1}^v \vdash \phi$. Repetindo para
$p_{n-1}, \dots, p_1$, elimina-se uma variável de cada vez até
$\vdash \phi$.

![](figuras/completude_eliminacao.pdf){width=62%}

*Com duas variáveis $p, q$: as 4 deduções do Lema 1 juntam-se duas a duas.*

::: {.exemplo title="--- Proposição 2 para p → p"}
Uma variável, duas valorações. O Lema 1 dá $p \vdash p\to p$ (linhas
2--5) e $\neg p \vdash p\to p$ (linhas 6--10); TE e $\lor$E juntam-nas:

```{.fitch seq="|- p -> p"}
p \/ ~p              ; TE
|> p
||> p
||  p                ; R, 2
|  p -> p            ; ->I, 3-4
|> ~p
||> p
||  F                ; FI, 7, 6
||  p                ; FE, 8
|  p -> p            ; ->I, 7-9
p -> p               ; vE, 1, 2-5, 6-10
```
:::

Para passar das tautologias às consequências com premissas:

::: {.definicao title="--- Lema da dedução e Lema 4"}
- **Lema da dedução:** $\Sigma \cup \{\phi\} \vdash \psi$ sse
  $\Sigma \vdash \phi\to\psi$. ($\Rightarrow$: supõe-se $\phi$, copia-se a
  dedução até $\psi$ e aplica-se $\to$I. $\Leftarrow$: com $\phi$ como
  premissa, à dedução de $\phi\to\psi$ junta-se $\to$E.)
- **Lema 4:** $\phi_1, \dots, \phi_n \models \psi$ sse
  $\models \phi_1\to(\phi_2\to(\dots(\phi_n\to\psi)\dots))$. (Uma $v$ só
  falsifica a implicação encadeada se $v(\phi_i) = V$ para todo o $i$ e
  $v(\psi) = F$, que é exatamente uma $v$ que contradiz
  $\phi_1, \dots, \phi_n \models \psi$.)
:::

::: {.definicao title="--- Proposição 3: completude"}
Se $\phi_1, \dots, \phi_n \models \psi$ então
$\phi_1, \dots, \phi_n \vdash \psi$.
$$\begin{aligned}
\phi_1, \dots, \phi_n \models \psi
&\;\xrightarrow{\text{Lema 4}}\; \models \phi_1\to(\dots(\phi_n\to\psi)\dots)\\
&\;\xrightarrow{\text{Prop. 2}}\; \vdash \phi_1\to(\dots(\phi_n\to\psi)\dots)\\
&\;\xrightarrow{\text{lema da dedução, } n \text{ vezes}}\; \phi_1, \dots, \phi_n \vdash \psi
\end{aligned}$$
O resultado vale também para $\Sigma$ infinito. Com a integridade: para
qualquer conjunto $\Sigma$, $\Sigma \models \phi$ sse $\Sigma \vdash \phi$.
:::

::: {.pratica title="--- Completude: os casos do Lema 1 (Aulas 9-10, slides 20-22)"}
Deduz em DN (só regras base) os outros casos da tabela do Lema 1. Pista:
para $\to$, supor $\phi_1$; para $\neg(\dots)$, supor o que está negado e
chegar a $\mathbf{F}$.

- **Aulas 9--10, slides 20--22 (a)** $\neg\phi_1\land\neg\phi_2 \vdash \phi_1\to\phi_2$
- **Aulas 9--10, slides 20--22 (b)** $\neg\phi_1\land\phi_2 \vdash \neg(\phi_1\land\phi_2)$
- **Aulas 9--10, slides 20--22 (c)** $\neg\phi_1\land\neg\phi_2 \vdash \neg(\phi_1\lor\phi_2)$
- **Aulas 9--10, slides 20--22 (d)** $\neg\phi_1\land\phi_2 \vdash \phi_1\lor\phi_2$

Os casos restantes da tabela são a mesma técnica.
:::

## Decidibilidade da lógica proposicional

::: {.definicao title="--- Decidibilidade"}
Dados $\Sigma$ (finito†) e $\phi$, é **decidível** se $\Sigma \vdash
\phi$: há um algoritmo que responde sempre sim ou não.
:::

Pela integridade e pela completude, decidir $\Sigma \vdash \phi$ é o
mesmo que decidir $\Sigma \models \phi$. Pelo lema da dedução (e pelo
Lema 4) pode supor-se $\Sigma = \emptyset$. Basta então construir a tabela
de verdade de $\phi$, que é finita, e ver se é tautologia.

**Corolários.** É decidível se uma fórmula é **teorema** (= válida). É
decidível se uma fórmula é **satisfazível**: $\phi$ é satisfazível sse
$\neg\phi$ não é tautologia.

# Aula 11 --- Lógica de primeira ordem: sintaxe

Para que serve: a lógica proposicional não consegue dizer "**todos** os
pássaros têm penas" ou "**algum** pássaro canta", porque $p$ é uma frase
inteira sem estrutura. Na lógica de primeira ordem (LPO) as frases falam
de **objetos** (termos), das suas **propriedades e relações**
(predicados) e de **todos/alguns** objetos (quantificadores $\forall$,
$\exists$).

| Frase | Representação |
|:--|:--|
| O Carlos é irmão da Joana | $\mathit{irmao}(\mathit{carlos},\mathit{joana})$ |
| A Joana deu um livro ao Carlos | $\mathit{deu}(\mathit{joana},\mathit{livro},\mathit{carlos})$ |
| 2 é par | $\mathit{par}(2)$ |
| $2=1+1$ | $\mathit{igual}(2,\mathit{soma}(1,1))$ |

Os objetos podem ser simples ($\mathit{joana}$, $x$) ou compostos
($\mathit{mae}(\mathit{joana})$, $\mathit{soma}(1,1)$); as propriedades
podem combinar-se com conectivos ($\mathit{par}(2)\land\neg\mathit{par}(3)$).

## Linguagens de primeira ordem

::: {.definicao title="--- Linguagem de primeira ordem L"}
**Símbolos lógicos** (iguais em todas as linguagens): um conjunto
numerável de **variáveis** $\mathit{Var}=\{x,y,\dots,x_0,y_0,\dots\}$; os
conectivos $\land,\lor,\neg,\to$; os quantificadores $\forall$
(universal) e $\exists$ (existencial); os parêntesis; possivelmente a
igualdade $=$.

**Símbolos não lógicos** (são eles que distinguem uma linguagem de
outra):

- para cada $n\geq 0$, um conjunto (possivelmente vazio) $\mathcal{F}_n$
  de **símbolos funcionais** de aridade $n$. Os de $\mathcal{F}_0$ são as
  **constantes** ($a,b,c,\dots$); os outros escrevem-se $f,g,h,\dots$;
- para cada $n\geq 0$, um conjunto (possivelmente vazio) $\mathcal{R}_n$
  de **símbolos de predicado** (ou relacionais) de aridade $n$: $P,Q,R,\dots$
:::

A **aridade** é o número de argumentos. Um enunciado dá a linguagem
assim: $\mathcal{F}_0=\{a,d\}$, $\mathcal{F}_2=\{f,h\}$,
$\mathcal{R}_2=\{R,S\}$; o que não aparece é vazio. O mesmo símbolo pode
ter várias aridades (ex. $g\in\mathcal{F}_1$ e $g\in\mathcal{F}_3$).
Funções dão **objetos**; predicados dão **verdadeiro/falso**.

## Termos

::: {.definicao title="--- Termo e termo fechado"}
Os **termos** ($t, s, t_1,\dots$) representam objetos e definem-se
indutivamente:

1. uma variável $x$ é um termo;
2. uma constante $a$ é um termo;
3. se $t_1,\dots,t_n$ são termos e $f\in\mathcal{F}_n$ com $n>0$, então
   $f(t_1,\dots,t_n)$ é um termo.

Em BNF†: $t ::= x \mid a \mid f(t,\dots,t)$. Um termo é **fechado** se
não tem variáveis; $T_O$ é o conjunto dos termos fechados. Ex.: $a$,
$f(a,g(b,c))$.
:::

**Procedimento (é termo?).** De fora para dentro, para cada símbolo:

1. é uma variável ou uma constante **da linguagem**? Então é termo e
   não leva argumentos;
2. é um símbolo funcional da linguagem? Conta os argumentos: o número
   tem de ser uma das aridades desse símbolo, e cada argumento tem de ser
   termo (repete o procedimento);
3. os parêntesis fecham certo?

Erros típicos: usar uma constante que não está em $\mathcal{F}_0$; dar a
$f$ o número errado de argumentos; aplicar uma variável ou uma constante
a argumentos ($x(d)$, $a(x)$). Fechado = nenhuma variável em lado nenhum.

::: {.exemplo title="--- Termos (Aula 11, slide 9)"}
$\mathcal{F}_0=\{a,d\}$, $\mathcal{F}_1=\{g\}$, $\mathcal{F}_2=\{f,h\}$,
$\mathcal{F}_3=\{g\}$.

| Sequência | Termo? | Fechado? | Porquê |
|:--|:-:|:-:|:----------|
| $a$ | sim | sim | constante de $\mathcal{F}_0$ |
| $f(x,g(b,x))$ | não | --- | $b\notin\mathcal{F}_0$ |
| $f(c,c,g(h(x,y)))$ | não | --- | $c\notin\mathcal{F}_0$; $f$ tem aridade 2, não 3 |
| $f(f(y,a)))$ | não | --- | um $)$ a mais; o $f$ exterior só tem 1 argumento |
| $f(a,g(d,g(a),a))$ | sim | sim | $g$ com 3 argumentos ($\mathcal{F}_3$) e $g(a)$ com 1 ($\mathcal{F}_1$) |
| $g(d,h(y,z),f(d,a))$ | sim | não | $g\in\mathcal{F}_3$, $h,f\in\mathcal{F}_2$; tem $y$, $z$ |
| $h(d,f(a,h(d)))$ | não | --- | $h(d)$: $h$ tem aridade 2, não 1 |
| $f(f(x,x),f(y,y))$ | sim | não | tem $x$, $y$ |
| $x(d,g(y))$ | não | --- | uma variável não leva argumentos |
:::

::: {.pratica title="--- Termos (Apontamentos, Exemplo 2.1; folsem.pdf, 3.5)"}
Mesma linguagem do exemplo acima. Diz se é termo e se é fechado (técnica:
o procedimento acima, símbolo a símbolo).

- **Apontamentos, Exemplo 2.1 (a)** $f(a,g(x,g(a),a))$
- **Apontamentos, Exemplo 2.1 (b)** $g(d,h(y,z),d,f(a)))$
- **Apontamentos, Exemplo 2.1 (c)** $f(a,a(x))$
- **Apontamentos, Exemplo 2.1 (d)** $h(h(h(g(a),d),g(a)),d)$

Exercício 3.5: $\mathcal{F}_0=\{a,b\}$, $\mathcal{F}_1=\{g\}$,
$\mathcal{F}_2=\{f,h\}$, $\mathcal{R}_1=\{R,S\}$, $\mathcal{R}_2=\{P,Q\}$,
com igualdade. O **comprimento** de um termo é o número de caracteres
(sem espaços): $f(a,h(a,a))$ tem 11. Pista para (i): $|g(t)|=|t|+3$ e
$|f(t_1,t_2)|=|t_1|+|t_2|+4$; constrói por comprimentos crescentes.

- **3.5i (a)** Todos os termos fechados de comprimento $<10$ em que nenhum
  símbolo funcional aparece mais de uma vez.
- **3.5i (b)** Todos os termos fechados de comprimento $<8$.
- **3.5ii (a)** $h(a,f(a,g(a),g(a)))$; diz se é termo e se é fechado.
- **3.5ii (b)** $f(h(x,g(g(a))),x)$
- **3.5ii (c)** $f(a,P(a,g(x)))$
- **3.5ii (d)** $h(g(f(a,a)),f(b,a))$
- **3.5ii (e)** $f(h(x,h(y,y)),g(g(b)))$
- **3.5ii (f)** $f(a,g(h(g(x),x(a))))$
:::

## Fórmulas

::: {.definicao title="--- Fórmulas atómicas e fórmulas"}
**Atómicas:** se $t_1,\dots,t_n$ são termos e $R\in\mathcal{R}_n$, então
$R(t_1,\dots,t_n)$ é atómica; se $L$ tem igualdade, $t_1=t_2$ é atómica.
Ex.: $R(a)$, $R(x,y,z)$, $T(f(b,z),a)$.

**Fórmulas:** toda a atómica é fórmula; se $\phi,\psi$ são fórmulas e $x$
é variável, $(\neg\phi)$, $(\phi\land\psi)$, $(\phi\lor\psi)$,
$(\phi\to\psi)$, $(\forall x\,\phi)$ e $(\exists x\,\phi)$ são fórmulas.

Em BNF†: $\phi ::= R(t_1,\dots,t_n) \mid t_1=t_2 \mid \neg\phi \mid
\phi\land\phi \mid \phi\lor\phi \mid \phi\to\phi \mid \forall x\,\phi
\mid \exists x\,\phi$.
:::

**Duas camadas.** Termos ficam **dentro** dos predicados; conectivos e
quantificadores ficam **fora**, a ligar fórmulas. Logo: um predicado nunca
tem uma fórmula como argumento ($R(R(m,x))$ não é fórmula) e um conectivo
nunca liga termos ($g(x,y)\to S(y,x)$ não é fórmula, se $g$ é função).

**Parêntesis.** As convenções da lógica proposicional mantêm-se, e os
**quantificadores têm prioridade maior do que qualquer conectivo**: o
$\forall x$/$\exists x$ só abrange a fórmula imediatamente a seguir (um
átomo, um $\neg\dots$ ou um parêntesis). Assim $\exists x\,P(x)\lor\neg
P(x)$ é $(\exists x\,P(x))\lor\neg P(x)$, diferente de
$\exists x\,(P(x)\lor\neg P(x))$.

::: {.exemplo title="--- Fórmulas (Aula 11, slide 13)"}
$\mathcal{F}_0=\{m,d\}$, $\mathcal{F}_1=\{f\}$, $\mathcal{F}_2=\{g\}$,
$\mathcal{R}_2=\{R,S\}$.

| Expressão | Fórmula? | Porquê |
|:--|:-:|:----------|
| $S(m,x)$ | sim | $S\in\mathcal{R}_2$ com dois termos |
| $f(m)$ | não | é um termo (um objeto), não uma fórmula |
| $R(R(m,x))$ | não | $R(m,x)$ é fórmula, não termo; e $R$ pede 2 argumentos |
| $(R(x,y)\to(\exists z\,S(z,f(y))))$ | sim | $f(y)$ é termo; $\to$ liga duas fórmulas |
| $R(x,y)\to R(\exists z\,R(z,z))$ | não | fórmula como argumento de $R$ (e só 1 argumento) |
| $\forall x\,R(f(d),g(f(m),y))$ | sim | quantificar $x$ sem $x$ ocorrer é permitido |
| $\forall x\forall y\,(g(x,y)\to S(y,x))$ | não | $g(x,y)$ é termo; $\to$ liga fórmulas |
:::

### Linguagem da aritmética

$\mathcal{F}_0=\{0,1\}$, $\mathcal{F}_2=\{+,\times\}$, $\mathcal{R}_2=\{<\}$,
com igualdade. Os naturais são termos fechados: $0$, $1$, $+(1,1)$,
$+(1,+(1,1))$, ...; não há constante $2$, escreve-se $1+1$. Usa-se a
notação infixa: $(1\times 1)<(1+1)$ em vez de $<(\times(1,1),+(1,1))$.
Fórmulas: $\forall x\,(0+x=x)$; $\forall x\forall y\,(x+1=y+1\to x=y)$.

Definem-se propriedades como fórmulas com uma variável livre:

- $x$ é **múltiplo** de $y$: $\exists q\; x=q\times y$;
- $\mathit{Par}(x)$: $\exists q\; x=q\times(1+1)$;
- $\mathit{Primo}(x)$†: $\neg(x<1+1)\land\forall y\,\big((\exists q\;
  x=q\times y)\to(y=1\lor y=x)\big)$ ($x\geq 2$ e os únicos divisores são
  $1$ e $x$).

::: {.pratica title="--- Fórmulas (folsem.pdf, 3.4)"}
Diz se é fórmula e, se não for, porquê (técnica: as duas camadas; conta os
argumentos de cada predicado e de cada função).

Com $\mathcal{F}_0=\{m\}$, $\mathcal{F}_1=\{f\}$, $\mathcal{R}_2=\{S,B\}$:

- **3.4a (a)** $S(m,x)$
- **3.4a (b)** $B(m,f(m))$
- **3.4a (c)** $f(m)$
- **3.4a (d)** $B(B(m,x),y)$
- **3.4a (e)** $S(B(m),z)$
- **3.4a (f)** $(B(x,y)\to(\exists z\,S(z,y)))$
- **3.4a (g)** $(S(x,y)\to S(y,f(f(x))))$
- **3.4a (h)** $(B(x)\to B(B(x)))$

Com $\mathcal{F}_0=\{c,d\}$, $\mathcal{F}_1=\{f\}$, $\mathcal{F}_2=\{g\}$,
$\mathcal{F}_3=\{h\}$, $\mathcal{R}_3=\{P,Q\}$:

- **3.4b (a)** $\forall x\,P(f(d),h(g(c,x),d,y))$
- **3.4b (b)** $\forall x\,P(f(d),h(P(x,y),d,y))$
- **3.4b (c)** $\forall x\,Q(g(h(x,f(d),x),g(x,x)),h(x,x,x),c)$
- **3.4b (d)** $\exists z\,(Q(z,z,z)\to P(z))$
- **3.4b (e)** $\forall x\forall y\,(g(x,y)\to P(x,y,x))$
- **3.4b (f)** $Q(c,d,c)$
:::

## Traduzir frases para fórmulas

| Frase | Fórmula |
|:--|:--|
| Todos os P são Q | $\forall x\,(P(x)\to Q(x))$ |
| Alguns P são Q | $\exists x\,(P(x)\land Q(x))$ |
| Nenhum P é Q | $\forall x\,(P(x)\to\neg Q(x))$ |
| Nem todos os P são Q | $\exists x\,(P(x)\land\neg Q(x))$ |

**Regra:** $\forall$ anda com $\to$, $\exists$ anda com $\land$. Erros
típicos: $\forall x\,(P(x)\land Q(x))$ diz "tudo é P e Q", não "todos os
P são Q"; $\exists x\,(P(x)\to Q(x))$ é verdade logo que exista um
objeto que não seja P, por isso não diz "algum P é Q".

::: {.exemplo title="--- Pássaros (Aula 11, slide 5)"}
- Todos os pássaros têm penas: $\forall x\,(\mathit{passaro}(x)\to\mathit{penas}(x))$.
- Alguns pássaros cantam: $\exists x\,(\mathit{passaro}(x)\land\mathit{canta}(x))$.
- Nem todos os pássaros voam: $\exists x\,(\mathit{passaro}(x)\land\neg\mathit{voa}(x))$.
- Todos os pássaros são mais leves do que algum mamífero (encaixa-se
  "algum mamífero é mais pesado do que $x$" dentro de "todos os $x$"):
  $\forall x\,\big(\mathit{passaro}(x)\to\exists y\,(\mathit{mamifero}(y)\land\mathit{maisLeve}(x,y))\big)$.
:::

::: {.exemplo title="--- Todo o número par é primo (Aula 11, slide 16)"}
Padrão "todos os P são Q" com $P=\mathit{Par}$, $Q=\mathit{Primo}$:
$$\forall x\,(\mathit{Par}(x)\to\mathit{Primo}(x)).$$
Só na linguagem da aritmética, substitui-se $\mathit{Par}(x)$ pela fórmula
da secção anterior:
$\forall x\,\big(\exists q\,(x=q\times(1+1))\to\mathit{Primo}(x)\big)$.
:::

::: {.pratica title="--- Traduzir frases (Aula 11, slide 16)"}
Com os predicados $\mathit{Par}$ e $\mathit{Primo}$, exprime na linguagem
da aritmética (técnica: a tabela acima; o $2$ escreve-se $1+1$):

- **Aula 11, slide 16 (a)** Nem todos os números primos são pares.
- **Aula 11, slide 16 (b)** Alguns primos não são pares.
- **Aula 11, slide 16 (c)** Nenhum primo é par.
- **Aula 11, slide 16 (d)** Todo o primo é não par ou igual a 2.
:::

## Variáveis livres e ligadas

::: {.definicao title="--- Ocorrência livre e ligada; proposição"}
Uma ocorrência de $x$ em $\phi$ é **ligada** se está dentro de uma
subfórmula $\forall x\,\psi$ ou $\exists x\,\psi$ (o **alcance** do
quantificador); caso contrário é **livre**. A mesma variável pode ter
ocorrências livres e ligadas na mesma fórmula.

Uma **proposição** (ou fórmula fechada) é uma fórmula sem variáveis
livres.
:::

O $x$ escrito logo a seguir ao $\forall$/$\exists$ não se conta como
ocorrência; contam-se as que estão nos termos.

**Conjunto das variáveis livres†** $\mathit{VL}(\phi)$, por indução
($\mathit{Var}(t)$ = variáveis que aparecem no termo $t$):
$$\begin{aligned}
\mathit{VL}(R(t_1,\dots,t_n)) &= \mathit{Var}(t_1)\cup\dots\cup\mathit{Var}(t_n) &
\mathit{VL}(t_1=t_2) &= \mathit{Var}(t_1)\cup\mathit{Var}(t_2)\\
\mathit{VL}(\neg\phi) &= \mathit{VL}(\phi) &
\mathit{VL}(\phi\circ\psi) &= \mathit{VL}(\phi)\cup\mathit{VL}(\psi)\ \ (\circ\in\{\land,\lor,\to\})\\
\mathit{VL}(\forall x\,\phi) &= \mathit{VL}(\phi)\setminus\{x\} &
\mathit{VL}(\exists x\,\phi) &= \mathit{VL}(\phi)\setminus\{x\}
\end{aligned}$$
$\phi$ é proposição sse $\mathit{VL}(\phi)=\emptyset$.

**Procedimento.** (1) Repõe os parêntesis (o quantificador só abrange o
que vem imediatamente a seguir). (2) Para cada quantificador, sublinha o
seu alcance. (3) Para cada ocorrência de cada variável: está no alcance de
um quantificador **com essa mesma variável**? Ligada; senão, livre.
(4) Proposição sse não sobrou nenhuma livre. Erro típico: achar que
$\forall y$ liga o $x$, ou que um $\forall x$ à esquerda liga um $x$ que
está fora do seu parêntesis.

::: {.exemplo title="--- Livres e ligadas (Aula 11, slide 17)"}
$\phi=\forall x\,(P(x)\to Q(x))\to(\neg P(x)\lor Q(y))$. O conectivo
principal é o segundo $\to$; o $\forall x$ só abrange $(P(x)\to Q(x))$.

::: center
![Árvore de φ: as ocorrências abaixo de ∀x estão ligadas](figuras/livres_ligadas.pdf){height=3.6cm}
:::

- $x$: três ocorrências; em $P(x)$ e $Q(x)$ (dentro do alcance de
  $\forall x$) são **ligadas**; em $\neg P(x)$ é **livre**.
- $y$: uma ocorrência, em $Q(y)$, **livre** (não há $\forall y$/$\exists y$).
- $\mathit{VL}(\phi)=(\{x\}\setminus\{x\})\cup\{x\}\cup\{y\}=\{x,y\}\neq\emptyset$:
  não é proposição.

Ao contrário, $R(a,f(a,b))\land\forall x\,(R(x,x)\to\exists y\,P(y)\lor
P(x))$ é proposição: o $\forall x$ abrange o parêntesis inteiro (logo
os três $x$) e o $y$ está em $\exists y\,P(y)$.
:::

::: {.pratica title="--- Livres e ligadas (Aula 11, slide 18)"}
Indica as ocorrências livres e ligadas de cada variável e se a fórmula é
proposição (técnica: o procedimento acima). A $P(a,f(a,b))$ do slide é
imediata (sem variáveis, logo proposição).

- **Aula 11, slide 18 (a)** $\exists x\,(P(y,z)\land\forall y\,(\neg Q(x,y)\lor P(y,z)))$
- **Aula 11, slide 18 (b)** $\neg(\forall x\exists y\,P(x,y,z)\land\forall z\,P(x,y,z))$
- **Aula 11, slide 18 (c)** $\forall x\,((P(x)\land C(x))\to\exists y\,L(x,y))$
- **Aula 11, slide 18 (d)** $\exists x\,(P(x)\to\neg Q(x))$
:::

# Aula 12 --- Lógica de primeira ordem: semântica

Para que serve: na lógica proposicional bastava dar $V$ ou $F$ a cada
letra. Uma fórmula de 1.ª ordem fala de objetos, por isso, para saber se é
verdadeira, é preciso fixar **de que objetos se fala** e **o que significa
cada símbolo** (a estrutura $\mathcal{A}$) e **que objeto é cada variável
livre** (a interpretação $s$). Escreve-se $\mathcal{A}\models_s\phi$.

## Estruturas

::: {.definicao title="--- Estrutura de uma linguagem L"}
Uma **estrutura** de $L$ é um par $\mathcal{A}=(A,\cdot^{\mathcal{A}})$ em
que $A\neq\emptyset$ é o **domínio** (ou universo) e $\cdot^{\mathcal{A}}$
dá significado a cada símbolo não lógico:

- a cada constante $c\in\mathcal{F}_0$, um elemento $c^{\mathcal{A}}\in A$;
- a cada $f\in\mathcal{F}_n$ ($n>0$), uma função $f^{\mathcal{A}}:A^n\to A$
  (total: dá um elemento de $A$ para **todos** os argumentos);
- a cada $R\in\mathcal{R}_n$, uma relação $R^{\mathcal{A}}\subseteq A^n$:
  o conjunto dos tuplos para os quais $R$ é verdade.
:::

Os símbolos lógicos têm sempre o mesmo significado (o $=$ é sempre a
igualdade em $A$). Uma fórmula pode ser verdadeira numa estrutura e falsa
noutra: é isso que se usa para mostrar que algo **não** é válido (Aula 13).

::: {.exemplo title="--- Mundo dos blocos (Aula 12, slides 7--13)"}
Linguagem: $\mathcal{F}_1=\{\mathit{fm},\mathit{lm},\mathit{rm}\}$ (o
bloco mais à frente na mesma coluna, o mais à esquerda e o mais à direita
na mesma linha), $\mathcal{R}_1=\{\mathit{Cube},\mathit{Tetra},\mathit{Dodec},\mathit{Small},\mathit{Medium},\mathit{Large}\}$,
$\mathcal{R}_2=\{\mathit{Smaller},\mathit{Larger},\mathit{Left},\mathit{Right},\mathit{SameSize},\mathit{SameShape},\mathit{SameRow},\mathit{SameColumn}\}$,
$\mathcal{R}_3=\{\mathit{Between}\}$; não há constantes.

Estrutura $\mathcal{A}$ (o tabuleiro dos slides): $A=\{o_1,\dots,o_8\}$;
$\mathit{fm}^{\mathcal{A}}(o_1)=o_6$, $\mathit{fm}^{\mathcal{A}}(o_4)=o_7$
e $\mathit{fm}^{\mathcal{A}}(o)=o$ para os outros;
$\mathit{Cube}^{\mathcal{A}}=\{o_4,o_5\}$, $\mathit{Tetra}^{\mathcal{A}}=\{o_1,o_2,o_3\}$,
$\mathit{Dodec}^{\mathcal{A}}=\mathit{Small}^{\mathcal{A}}=\{o_6,o_7,o_8\}$,
$\mathit{Large}^{\mathcal{A}}=\{o_3\}$, $\mathit{Medium}^{\mathcal{A}}=\{o_1,o_2,o_4,o_5\}$;
$\mathit{Left}^{\mathcal{A}}=\{(o_1,o_2),(o_4,o_5),(o_6,o_7),(o_7,o_8),(o_6,o_8)\}$;
$\mathit{Between}^{\mathcal{A}}=\{(o_7,o_6,o_8)\}$.

- $\exists y\,(\mathit{Cube}(y)\land\mathit{Medium}(y))$ é **verdadeira**:
  $o_4\in\mathit{Cube}^{\mathcal{A}}$ e $o_4\in\mathit{Medium}^{\mathcal{A}}$.
- $\forall x\,(\mathit{Dodec}(x)\to\mathit{Small}(x))$ é **verdadeira**:
  os dodecaedros $o_6,o_7,o_8$ estão em $\mathit{Small}^{\mathcal{A}}$; para
  os outros cinco objetos o antecedente é falso, logo a $\to$ é verdadeira.
- $\forall x\,(\mathit{Medium}(x)\to\mathit{Cube}(x))$ é **falsa**:
  $o_2\in\mathit{Medium}^{\mathcal{A}}$ e $o_2\notin\mathit{Cube}^{\mathcal{A}}$.
- $\forall x\,(\mathit{Small}(x)\to\mathit{fm}(x)=x)$ é **verdadeira**: os
  pequenos são $o_6,o_7,o_8$ e $\mathit{fm}^{\mathcal{A}}$ só muda $o_1$ e
  $o_4$, logo $\mathit{fm}^{\mathcal{A}}(o)=o$ para cada pequeno.
- $\mathit{Cube}(x)$ **não tem valor só com** $\mathcal{A}$: depende do
  objeto que $x$ representa (verdadeira se $x$ for $o_4$, falsa se for
  $o_1$). Para isso serve a interpretação das variáveis.
:::

## Interpretação das variáveis e valor dos termos

::: {.definicao title="--- Interpretação s e valor de um termo"}
Uma **interpretação das variáveis** é uma função $s:\mathit{Var}\to A$.
Estende-se aos termos, $s:T\to A$, de dentro para fora:

- $s(x)$ já está dado, para $x\in\mathit{Var}$;
- $s(c)=c^{\mathcal{A}}$, para $c\in\mathcal{F}_0$;
- $s(f(t_1,\dots,t_n))=f^{\mathcal{A}}(s(t_1),\dots,s(t_n))$.

Se $t$ é fechado, $s(t)$ não depende de $s$ e escreve-se $t^{\mathcal{A}}$.
:::

**Procedimento.** Troca cada variável pelo seu valor $s(x)$ e cada
constante por $c^{\mathcal{A}}$; depois aplica as funções
$f^{\mathcal{A}}$ de dentro para fora. Um termo com o número errado de
argumentos não é termo e não tem valor.

::: {.exemplo title="--- Valor de termos"}
Domínio $\mathbb{N}$, $a^{\mathcal{A}}=2$, $g^{\mathcal{A}}(n)=n+1$, e
$s(x)=5$.

- $s(g(a))=g^{\mathcal{A}}(a^{\mathcal{A}})=g^{\mathcal{A}}(2)=3$ (termo
  fechado: é $g(a)^{\mathcal{A}}$, igual para qualquer $s$).
- $s(g(g(x)))=g^{\mathcal{A}}(g^{\mathcal{A}}(s(x)))=g^{\mathcal{A}}(g^{\mathcal{A}}(5))=g^{\mathcal{A}}(6)=7$.
- No mundo dos blocos, com $s(x)=o_1$: $s(\mathit{fm}(x))=\mathit{fm}^{\mathcal{A}}(o_1)=o_6$.
:::

::: {.pratica title="--- Valor de termos (folsem.pdf, 3.7 a)"}
Domínio $\mathbb{Z}$; $a^{\mathcal{A}}=0$, $b^{\mathcal{A}}=7$,
$g^{\mathcal{A}}(n)=n^2$, $f^{\mathcal{A}}(n,m)=n-m$. Interpretações
$s_1(x)=0$, $s_1(y)=7$ e $s_2(x)=1$, $s_2(y)=-1$. Calcula $s_1(t)$ e
$s_2(t)$ (técnica: o procedimento acima, de dentro para fora).

- **3.7a (a)** $f(g(x),a)$
- **3.7a (b)** $g(f(y,a))$
- **3.7a (c)** $f(a,g(f(x,y)))$
- **3.7a (d)** $g(g(f(b,b)))$
- **3.7a (e)** $f(a,x)$
- **3.7a (f)** $g(y,g(a))$
:::

## Relação de satisfação

::: {.definicao title="--- A satisfaz phi com s"}
$\mathcal{A}\models_s\phi$ define-se por indução na fórmula:

1. $\mathcal{A}\models_s t_1=t_2$ sse $s(t_1)=s(t_2)$;
2. $\mathcal{A}\models_s R(t_1,\dots,t_n)$ sse $(s(t_1),\dots,s(t_n))\in R^{\mathcal{A}}$;
3. $\mathcal{A}\models_s\neg\phi$ sse $\mathcal{A}\nmodels_s\phi$;
4. $\mathcal{A}\models_s\phi\land\psi$ sse $\mathcal{A}\models_s\phi$ e $\mathcal{A}\models_s\psi$;
5. $\mathcal{A}\models_s\phi\lor\psi$ sse $\mathcal{A}\models_s\phi$ ou $\mathcal{A}\models_s\psi$;
6. $\mathcal{A}\models_s\phi\to\psi$ sse $\mathcal{A}\nmodels_s\phi$ ou $\mathcal{A}\models_s\psi$;
7. $\mathcal{A}\models_s\forall x\,\phi$ sse para **todo** $a\in A$, $\mathcal{A}\models_{s[a/x]}\phi$;
8. $\mathcal{A}\models_s\exists x\,\phi$ sse **existe** $a\in A$ com $\mathcal{A}\models_{s[a/x]}\phi$;

onde $s[a/x]$ é igual a $s$ exceto em $x$, que passa a valer $a$:
$s[a/x](x)=a$ e $s[a/x](y)=s(y)$ para $y\neq x$.
:::

As regras 3--6 são as da lógica proposicional, só que agora o valor
depende de $\mathcal{A}$ e de $s$ e não de uma valoração. Nos
quantificadores, $x$ percorre o domínio: o valor que $s$ dava a $x$ deixa
de interessar (é substituído por $a$). Para os $\not\models$:

| | $\mathcal{A}\models_s$ | $\mathcal{A}\nmodels_s$ |
|:--|:---------------------|:---------------------|
| $\forall x\,\phi$ | todo o $a\in A$ dá $\models_{s[a/x]}\phi$ | **existe** $a$ com $\nmodels_{s[a/x]}\phi$ (contraexemplo) |
| $\exists x\,\phi$ | **existe** $a$ com $\models_{s[a/x]}\phi$ (testemunha) | todo o $a$ dá $\nmodels_{s[a/x]}\phi$ |

**Procedimento (decidir se $\mathcal{A}\models_s\phi$, formato de exame).**

1. Repõe os parêntesis e encontra o símbolo principal.
2. Abre-o pela regra 1--8 desse símbolo, uma linha por passo, a citar a
   regra, com $s[a/x][b/y]$ escrito por extenso: desdobra **todos** os
   quantificadores até ficar uma afirmação sobre os elementos do domínio
   (ex. "para todo $a$ existe $b$ com $b>a$"). Só então decides.
3. $\exists$ verdadeiro ou $\forall$ falso: basta **um** elemento. Dá-o
   (testemunha ou contraexemplo) e verifica-o.
4. $\forall$ verdadeiro ou $\exists$ falso: argumenta para um $a\in A$
   **arbitrário** ("seja $a\in A$ qualquer"); exemplos não chegam.
5. Nas atómicas, calcula os termos com $s[a/x]$ e vê se o tuplo está na
   relação.

Erros típicos: usar o $s(x)$ inicial dentro de $\forall x$; ver um
$\forall$ verdadeiro só com alguns exemplos; esquecer que uma $\to$ com
antecedente falso é verdadeira.

::: {.exemplo title="--- Aritmética (Aula 12, slide 20)"}
$\mathcal{N}=(\mathbb{N},\cdot^{\mathcal{N}})$ com $0^{\mathcal{N}}=0$,
$1^{\mathcal{N}}=1$, $+^{\mathcal{N}}(n,m)=n+m$,
$\times^{\mathcal{N}}(n,m)=n\times m$ e $<^{\mathcal{N}}=\{(n,m)\mid n<m\}$.

**(1)** $\mathcal{N}\models_s\forall x\,{<}(x,+(x,1))$, para qualquer $s$:
$$\begin{aligned}
\mathcal{N}\models_s\forall x\,{<}(x,+(x,1))
&\text{ sse para todo } n\in\mathbb{N},\ \mathcal{N}\models_{s[n/x]}{<}(x,+(x,1)) && (\text{regra }7)\\
&\text{ sse para todo } n,\ (s[n/x](x),\ s[n/x](+(x,1)))\in{<}^{\mathcal{N}} && (\text{regra }2)
\end{aligned}$$
Seja $n\in\mathbb{N}$ qualquer. $s[n/x](x)=n$ e
$s[n/x](+(x,1))=+^{\mathcal{N}}(n,1^{\mathcal{N}})=n+1$. Como $n<n+1$,
$(n,n+1)\in{<}^{\mathcal{N}}$. Como $n$ era arbitrário, a fórmula é
satisfeita.

**(2)** Se $s(x)=2$, $\mathcal{N}\models_s x=+(1,1)$: pela regra 1, sse
$s(x)=s(+(1,1))$; e $s(+(1,1))=+^{\mathcal{N}}(1^{\mathcal{N}},1^{\mathcal{N}})=1+1=2=s(x)$.
:::

::: {.exemplo title="--- Seis proposições numa estrutura (Aula 12, slide 21)"}
$\mathcal{F}_0=\{a\}$, $\mathcal{F}_1=\{g\}$, $\mathcal{R}_1=\{R\}$,
$\mathcal{R}_2=\{P,Q\}$. Domínio $\mathbb{N}$, $a^{\mathcal{A}}=2$,
$g^{\mathcal{A}}(n)=n+1$, $R^{\mathcal{A}}=\{n\mid n\text{ par}\}$,
$P^{\mathcal{A}}=\{(n,m)\mid n<m\}$, $Q^{\mathcal{A}}=\emptyset$. São
proposições, por isso $s$ não interessa.

**(1)** $\exists x\,g(x)=a\land\forall x\,g(x)\neq x$: **verdadeira**. Regra 4: as
duas partes. $\exists x\,g(x)=a$: testemunha $1$, pois
$g^{\mathcal{A}}(1)=2=a^{\mathcal{A}}$. $\forall x\,\neg(g(x)=x)$: seja
$n$ qualquer; $g^{\mathcal{A}}(n)=n+1\neq n$.

**(2)** $\exists x\exists y\,Q(x,y)$: **falsa**. Para quaisquer $n,m$,
$(n,m)\notin\emptyset=Q^{\mathcal{A}}$; não há testemunha.

**(3)** $\neg R(a)\to\forall x\forall y\,Q(x,y)$: **verdadeira**.
$a^{\mathcal{A}}=2$ é par, logo $\mathcal{A}\models R(a)$ e
$\mathcal{A}\nmodels\neg R(a)$ (regra 3); pela regra 6 a $\to$ é
verdadeira (antecedente falso).
:::

::: {.exemplo title="--- Seis proposições numa estrutura (cont.)"}
**(4)** $\forall x\,(R(x)\to\forall x\,R(g(g(x))))$: **falsa**. O
$\forall x$ interior volta a ligar $x$: o consequente não fala do $x$ de
fora. Contraexemplo $x=0$: $R(0)$ é verdade (0 é par), mas
$\forall x\,R(g(g(x)))$ é falsa (com $x=1$, $g^{\mathcal{A}}(g^{\mathcal{A}}(1))=3$,
ímpar). Antecedente verdadeiro e consequente falso: a $\to$ é falsa
para $x=0$, logo o $\forall$ é falso.

**(5)** $\forall x\exists y\,P(x,y)$: **verdadeira**. Seja $n$ qualquer;
testemunha $y=n+1$: $(n,n+1)\in P^{\mathcal{A}}$ porque $n<n+1$.

**(6)** $\exists y\forall x\,P(x,y)$: **falsa**. Seja $m$ qualquer
candidato a $y$; contraexemplo $x=m$: $(m,m)\notin P^{\mathcal{A}}$
($m<m$ é falso). Nenhum $m$ serve. Compara com (5): trocar $\forall$ e
$\exists$ muda o significado ("todo o número tem um maior" contra
"há um número maior do que todos").
:::

::: {.pratica title="--- Satisfação (folsem.pdf, 3.7 b e 3.8)"}
**3.7 b)** Mesma estrutura e $s_1$, $s_2$ da 3.7 a), e ainda
$T^{\mathcal{A}}=\{n\mid n>0\}$, $S^{\mathcal{A}}=\{(2,1),(3,3)\}$,
$R^{\mathcal{A}}=\{(-1,1),(3,9),(-4,16)\}$. Decide se
$\mathcal{A}\models_{s_1}\phi$ e se $\mathcal{A}\models_{s_2}\phi$
(técnica: o procedimento acima).

- **3.7b (a)** $S(f(x,y),x)$
- **3.7b (b)** $\exists x\,S(x,x)$
- **3.7b (c)** $\forall x\,(x=a\lor y=b)$
- **3.7b (d)** $\forall z\,S(z,x)\to\exists x\,S(x,x)$
- **3.7b (e)** $\neg\forall x\,(x=a\lor y=b)$
- **3.7b (f)** $\exists z\,S(z,x)\to\exists x\,S(x,x)$
- **3.7b (g)** $\forall y\forall z\,(f(y,z)=a\lor x\neq g(f(z,y)))$
- **3.7b (h)** $\exists z\,((f(x,y)=z\land S(z,x))\to\exists x\,S(x,x))$

**3.8** Linguagem do 3.5; domínio $\mathbb{N}$, $a^{\mathcal{A}}=1$,
$b^{\mathcal{A}}=0$, $g^{\mathcal{A}}(n)=n+4$, $h^{\mathcal{A}}(n,m)=n+m$,
$f^{\mathcal{A}}(n,m)=n\times m$, $S^{\mathcal{A}}$ = ímpares,
$R^{\mathcal{A}}$ = pares, $P^{\mathcal{A}}=\{(n,m)\mid n>m\}$,
$Q^{\mathcal{A}}=\emptyset$. Diz, justificando, se $\mathcal{A}\models\phi$.

- **3.8 (a)** $\forall x\exists y\,P(y,x)$
- **3.8 (b)** $\exists x\forall y\,P(y,x)$
- **3.8 (c)** $\forall x\exists y\,(f(x,y)=a)$
- **3.8 (d)** $\forall x\,S(x)\to\exists x\,S(x)$
- **3.8 (e)** $\forall x\,(S(x)\lor R(x))\to(\forall x\,S(x)\lor\forall x\,R(x))$

A 3.6 (mundo dos blocos) é a mesma técnica com a estrutura do exemplo da
secção Estruturas.
:::

# Aula 13 --- Lógica de primeira ordem: validade, equivalências e forma prenex

## Satisfazível, válida e consequência

::: {.definicao title="--- Satisfazível, válida, consequência semântica"}
Uma fórmula $\phi$ é **satisfazível** se existem $\mathcal{A}$ e $s$ com
$\mathcal{A}\models_s\phi$, e **válida** ($\models\phi$) se
$\mathcal{A}\models_s\phi$ para **todas** as estruturas $\mathcal{A}$ e
interpretações $s$.

Um conjunto $\Gamma$ é satisfeito em $\mathcal{A}$ com $s$
($\mathcal{A}\models_s\Gamma$) se $\mathcal{A}\models_s\gamma$ para cada
$\gamma\in\Gamma$. $\phi$ é **consequência semântica** de $\Gamma$
($\Gamma\models\phi$) se, para toda a $\mathcal{A}$ e toda a $s$,
$\mathcal{A}\models_s\Gamma$ implica $\mathcal{A}\models_s\phi$.
:::

Para qualquer $\phi$ (as duas primeiras como na lógica proposicional; as
outras porque $\models_s\forall x\,\phi$ para todo o $s$ é o mesmo que
$\models_s\phi$ para todo o $s$):

- $\phi$ é válida sse $\neg\phi$ não é satisfazível;
- $\phi$ é satisfazível sse $\neg\phi$ não é válida;
- $\phi$ é válida sse $\forall x\,\phi$ é válida;
- $\phi$ é satisfazível sse $\exists x\,\phi$ é satisfazível.

**Proposições e modelos.** O valor de $\mathcal{A}\models_s\phi$ só
depende do que $s$ dá às variáveis **livres** de $\phi$. Numa proposição
não há livres, logo ou $\mathcal{A}\models_s\phi$ para todas as $s$, ou
para nenhuma. Escreve-se $\mathcal{A}\models\phi$ ("$\phi$ é verdadeira em
$\mathcal{A}$", "$\mathcal{A}$ é **modelo** de $\phi$") ou
$\mathcal{A}\nmodels\phi$ ("falsa em $\mathcal{A}$"). Para um conjunto de
proposições $\Sigma$: $\mathcal{A}\models\Sigma$ se é modelo de todas, e
$\Sigma\models\phi$ sse todo o modelo de $\Sigma$ é modelo de $\phi$.

**Procedimento (dar estruturas).**

- **$\phi$ não é válida**: dá **uma** estrutura (domínio, constantes,
  funções, relações) onde $\phi$ é falsa (um contramodelo) e justifica com
  a definição de $\models$. Para ser satisfazível, uma onde é verdadeira.
- Para construir: domínio pequeno ($\{0\}$, $\{0,1\}$ ou $\mathbb{N}$);
  relações vazias ($\emptyset$) ou cheias ($A^n$) para tornar
  antecedentes falsos ou verdadeiros; funções constantes ou a identidade.
- **$\phi$ é válida**: não há contramodelo. Prova com a definição para
  $\mathcal{A}$ e $s$ **arbitrários** (como na lógica proposicional, com
  casos).

::: {.exemplo title="--- Válida ou não"}
**(1)** $\models\forall x\,P(x)\to\exists x\,P(x)$. Sejam $\mathcal{A}$ e
$s$ quaisquer. Pela regra 6 basta ver que, se $\mathcal{A}\models_s\forall
x\,P(x)$, então $\mathcal{A}\models_s\exists x\,P(x)$. Suponha-se
$\mathcal{A}\models_s\forall x\,P(x)$: para todo o $a\in A$,
$a\in P^{\mathcal{A}}$ (regras 7 e 2). Como $A\neq\emptyset$, existe
algum $a_0\in A$, e $a_0\in P^{\mathcal{A}}$: é testemunha de
$\exists x\,P(x)$ (regra 8). Como $\mathcal{A}$ e $s$ eram arbitrárias, é
válida. (Só funciona porque o domínio nunca é vazio.)

**(2)** $\phi=\forall x\exists y\,P(x,y)\to\exists y\forall x\,P(x,y)$ não
é válida nem a sua negação: é falsa em $(\mathbb{N},<)$ (o antecedente é
verdadeiro com $y=x+1$; o consequente é falso, como no exemplo (6) da Aula
12), e é verdadeira em $\mathcal{B}$ com $B=\{0\}$ e
$P^{\mathcal{B}}=\{(0,0)\}$ (o consequente é verdadeiro com $y=0$, logo a
$\to$ é verdadeira). Logo $\nmodels\phi$ e $\nmodels\neg\phi$.
:::

::: {.pratica title="--- Verdadeira numa estrutura, falsa noutra (folsem.pdf, 3.9)"}
Linguagem do 3.5. Para cada proposição, dá uma estrutura onde é verdadeira
e outra onde é falsa (técnica: o procedimento acima). A ficha usa $R$ com
dois argumentos em (c), (e), (g), um $T$ unário em (g), (h) e $h$ com um
argumento em (d): nessas alíneas toma $R\in\mathcal{R}_2$, $T\in\mathcal{R}_1$
e $h\in\mathcal{F}_1$. Nas (f), (g), (h) a ficha junta duas fórmulas: faz
cada uma. No fim: podes concluir que nem as proposições nem as suas
negações são válidas?

- **3.9 (a)** $\forall x\,(x=a)$
- **3.9 (b)** $\forall x\forall y\,(R(x)\to R(y))$
- **3.9 (c)** $\exists y\forall x\,R(x,y)\to\forall x\exists y\,R(x,y)$
- **3.9 (d)** $\exists x\,(h(x)=g(a)\to\exists z\,(g(z)=a))$
- **3.9 (e)** $\forall x\,Q(x,g(x))\to\exists x\,R(a,x)$
- **3.9 (f)** $\exists z\,((g(z)\neq a)\to\exists z\,(g(z)=a))$ e
  $\exists x\,Q(x,g(x))\to\forall x\,R(a,x)$
- **3.9 (g)** $\forall y\exists x\,R(x,y)$ e $\forall x\,(T(x)\to\exists y\,Q(x,y))$
- **3.9 (h)** $\exists y\exists x\,(g(x)\neq g(y))$ e $\exists x\,(T(x)\to\forall y\,Q(x,y))$
:::

## Equivalência semântica

$\phi\Leftrightarrow\psi$ se $\phi\models\psi$ e $\psi\models\phi$. Todas
as equivalências da lógica proposicional continuam válidas com fórmulas de
1.ª ordem no lugar das letras: comutatividade, associatividade,
idempotência, De Morgan, distributividade, $\neg\neg\phi\Leftrightarrow\phi$,
$\phi\to\psi\Leftrightarrow\neg\phi\lor\psi$. As novas são as dos
quantificadores:

| Equivalência | Nome / condição |
|:--|:--|
| $\neg\forall x\,\phi\Leftrightarrow\exists x\,\neg\phi$, $\ \neg\exists x\,\phi\Leftrightarrow\forall x\,\neg\phi$ | De Morgan dos quantificadores |
| $\forall x\,(\phi\land\psi)\Leftrightarrow\forall x\,\phi\land\forall x\,\psi$ | $\forall$ distribui por $\land$ (não por $\lor$) |
| $\exists x\,(\phi\lor\psi)\Leftrightarrow\exists x\,\phi\lor\exists x\,\psi$ | $\exists$ distribui por $\lor$ (não por $\land$) |
| $\forall x\forall y\,\phi\Leftrightarrow\forall y\forall x\,\phi$, $\ \exists x\exists y\,\phi\Leftrightarrow\exists y\exists x\,\phi$ | quantificadores iguais trocam (diferentes não) |
| $\forall x\,(\phi\circ\psi)\Leftrightarrow\forall x\,\phi\circ\psi$, $\ \exists x\,(\phi\circ\psi)\Leftrightarrow\exists x\,\phi\circ\psi$ | $x$ não livre em $\psi$; $\circ\in\{\land,\lor\}$ |
| $\forall x\,(\psi\to\phi)\Leftrightarrow\psi\to\forall x\,\phi$, $\ \exists x\,(\psi\to\phi)\Leftrightarrow\psi\to\exists x\,\phi$ | $x$ não livre em $\psi$ |
| $\exists x\,(\phi\to\psi)\Leftrightarrow\forall x\,\phi\to\psi$, $\ \forall x\,(\phi\to\psi)\Leftrightarrow\exists x\,\phi\to\psi$ | $x$ não livre em $\psi$; **troca** o quantificador |

Porque é que o quantificador troca no antecedente: $\phi\to\psi\Leftrightarrow\neg\phi\lor\psi$,
e o $\neg$ troca $\forall$ por $\exists$ (De Morgan). Contraexemplos para
as que falham, em $\mathbb{N}$ com $\phi=\mathit{Par}(x)$,
$\psi=\mathit{Impar}(x)$: $\forall x\,(\phi\lor\psi)$ é verdadeira, mas
$\forall x\,\phi\lor\forall x\,\psi$ é falsa; $\exists x\,\phi\land\exists
x\,\psi$ é verdadeira, mas $\exists x\,(\phi\land\psi)$ é falsa.

::: {.exemplo title="--- De Morgan dos quantificadores (Aula 13, slide 8)"}
$\neg\forall x\,\phi\Leftrightarrow\exists x\,\neg\phi$. Sejam
$\mathcal{A}$ e $s$ quaisquer.
$$\begin{aligned}
\mathcal{A}\models_s\neg\forall x\,\phi
&\text{ sse } \mathcal{A}\nmodels_s\forall x\,\phi && (\text{regra }3)\\
&\text{ sse não é verdade que, para todo } a\in A,\ \mathcal{A}\models_{s[a/x]}\phi && (\text{regra }7)\\
&\text{ sse existe } a\in A \text{ com } \mathcal{A}\nmodels_{s[a/x]}\phi\\
&\text{ sse existe } a\in A \text{ com } \mathcal{A}\models_{s[a/x]}\neg\phi && (\text{regra }3)\\
&\text{ sse } \mathcal{A}\models_s\exists x\,\neg\phi && (\text{regra }8)
\end{aligned}$$
Como é "sse" em todos os passos, dá as duas consequências. A outra lei
($\neg\exists x\,\phi\Leftrightarrow\forall x\,\neg\phi$) é igual, com as
regras 8 e 7 trocadas.
:::

::: {.pratica title="--- Equivalências com quantificadores (folsem.pdf, 3.10 e 3.11)"}
- **3.10 (c)** Mostra $\forall x\,\phi\to\exists x\,\psi\Leftrightarrow\exists
  x\,(\phi\to\psi)$ (técnica: a tabela e $\phi\to\psi\Leftrightarrow\neg\phi\lor\psi$,
  ou a definição como no exemplo).
- **3.11 (a)** Mostra que $\forall x\,(\phi\lor\psi)$ e $\forall
  x\,\phi\lor\forall x\,\psi$ não são equivalentes: dá $L$, $\phi$, $\psi$ e
  uma estrutura.
- **3.11 (f)** O mesmo para $\forall x\exists y\,\phi$ e $\exists y\forall x\,\phi$.

As outras alíneas da 3.10 e da 3.11 são a mesma técnica.
:::

## Substituição

::: {.definicao title="--- Substituição e termo livre para x"}
$\phi[t/x]$ é a fórmula que se obtém de $\phi$ trocando **todas as
ocorrências livres** de $x$ pelo termo $t$ (as ligadas ficam).

$x$ é **substituível** por $t$ em $\phi$ ($t$ é **livre para** $x$ em
$\phi$) se nenhuma ocorrência livre de $x$ em $\phi$ está dentro de uma
subfórmula $\forall y\,\psi$ ou $\exists y\,\psi$ com $y$ uma variável de
$t$.
:::

O problema que a condição evita é a **captura**: uma variável de $t$ que
era livre passa a ser ligada por um quantificador de $\phi$, e o
significado muda. As regras de dedução (Aula 14) só deixam substituir
quando $x$ é substituível.

**Procedimento.** (1) Marca as ocorrências **livres** de $x$ (Aula 11).
(2) Troca só essas por $t$. (3) Para ver se é substituível: alguma dessas
ocorrências está no alcance de um $\forall y$/$\exists y$ com $y$ em $t$?
Se sim, não é. Se $x$ não tem ocorrências livres, $\phi[t/x]=\phi$ e $x$ é
substituível por qualquer $t$.

::: {.exemplo title="--- Substituição e captura (Aula 13, slide 11)"}
$\phi=\forall x\,(P(x)\land Q(x))\to(\neg P(x)\lor Q(y))$. Só o $x$ de
$\neg P(x)$ é livre:
$$\phi[f(x,y)/x]=\forall x\,(P(x)\land Q(x))\to(\neg P(f(x,y))\lor Q(y)).$$
Aqui não há captura (o $x$ livre não está debaixo de nenhum quantificador).

Com $\phi=\forall y\,(\neg P(x)\lor Q(y))$:
$\phi[f(x,y)/x]=\forall y\,(\neg P(f(x,y))\lor Q(y))$, mas o $y$ de
$f(x,y)$, que era livre, ficou ligado por $\forall y$: **$x$ não é
substituível** por $f(x,y)$ em $\phi$.
:::

::: {.pratica title="--- Substituição (Aula 13, slide 12)"}
$\phi=\exists x\,(P(y,z)\land\forall y\,(\neg Q(x,y)\lor P(y,z)))$
(técnica: o procedimento acima).

- **Aula 13, slide 12 (a)** Calcula $\phi[w/x]$, $\phi[w/y]$, $\phi[f(x)/y]$ e $\phi[g(y,z)/z]$.
- **Aula 13, slide 12 (b)** Para quais dos termos $w$, $f(x)$, $g(y,z)$ é $x$
  substituível em $\phi$? E $y$?
:::

## Forma normal prenex

::: {.definicao title="--- Forma normal prenex"}
Uma fórmula está em **forma normal prenex** se não tem quantificadores ou
é da forma $Q_1x_1\,Q_2x_2\dots Q_nx_n\,\phi$, com cada
$Q_i\in\{\forall,\exists\}$ e $\phi$ **sem quantificadores** (todos os
quantificadores à frente). Ex.: $\forall x\forall y\forall
z\,\neg((\neg P(x,x)\lor(\neg P(x,y)\land P(z,z)))\lor\neg P(w,0))$.

**Proposição:** toda a fórmula é semanticamente equivalente a uma fórmula
em forma normal prenex.
:::

**Procedimento** (a prova da proposição):

1. Elimina $\to$ (e $\leftrightarrow$): $\phi\to\psi\Leftrightarrow\neg\phi\lor\psi$.
   Ficam só $\land,\lor,\neg$.
2. Renomeia as variáveis ligadas ($\forall x\,\phi\Leftrightarrow\forall
   w\,\phi[w/x]$, com $w$ nova) até que nenhuma variável seja ao mesmo
   tempo livre e ligada e cada uma seja quantificada no máximo uma vez.
3. Puxa os quantificadores para fora, nas subfórmulas, com ($\circ$ é
   $\land$ ou $\lor$):
   $$\neg\forall x\,\phi\to\exists x\,\neg\phi\qquad\neg\exists
   x\,\phi\to\forall x\,\neg\phi\qquad\forall x\,\psi\circ\phi\to\forall
   x\,(\psi\circ\phi)\qquad\exists x\,\psi\circ\phi\to\exists x\,(\psi\circ\phi)$$
   (e o mesmo com o quantificador à direita do $\circ$). São as
   equivalências da tabela; o passo 2 garante que $x$ não é livre na outra
   parte.

A forma prenex não é única (depende da ordem em que se puxam os
quantificadores). Erro típico: puxar um quantificador por cima de um
$\neg$ sem o trocar.

::: {.exemplo title="--- Forma prenex (Aula 13, slide 15)"}
$\forall x\,(P(x,x)\land(\forall y\,P(x,y)\lor\exists y\,\neg P(y,y)))\land G(x,0)$.
Não há $\to$. O $x$ é livre em $G(x,0)$ e ligado no resto, e $y$ é
quantificado duas vezes.

1. Renomeia as ligadas ($x\mapsto w$; o segundo $y\mapsto z$):
   $\forall w\,(P(w,w)\land(\forall y\,P(w,y)\lor\exists z\,\neg P(z,z)))\land G(x,0)$.
2. Puxa $\forall w$ ($w$ não é livre em $G(x,0)$):
   $\forall w\,((P(w,w)\land(\forall y\,P(w,y)\lor\exists z\,\neg P(z,z)))\land G(x,0))$.
3. Puxa $\forall y$ (primeiro por cima do $\lor$, depois do $\land$ e do
   $\land$ exterior; $y$ não ocorre no resto):
   $\forall w\forall y\,((P(w,w)\land(P(w,y)\lor\exists z\,\neg P(z,z)))\land G(x,0))$.
4. Puxa $\exists z$ da mesma maneira:
   $\forall w\forall y\exists z\,((P(w,w)\land(P(w,y)\lor\neg P(z,z)))\land G(x,0))$.
:::

::: {.pratica title="--- Forma prenex (Aula 13, slide 16)"}
- **Aula 13, slide 16** Encontra uma forma normal prenex de
  $\forall x\,R(x,y)\land\exists y\,(\neg(\forall z\,(R(y,z)\to Q(u,y))))$.
  Pista: o $y$ aparece livre e ligado.
:::

# Aula 14 --- Lógica de primeira ordem: dedução natural

Para que serve: provar $\Gamma\models\phi$ pela definição obriga a olhar
para **todas** as estruturas (infinitas). Uma dedução $\Gamma\vdash\phi$ é
sintática e finita; como o sistema é correto, $\Gamma\vdash\phi$ dá
$\Gamma\models\phi$. As regras dos conectivos são as da lógica
proposicional ($\land$, $\lor$, $\to$, $\neg$, $\mathbf{F}$, e as derivadas
RA, MT, TE); juntam-se seis regras novas:

| Regra | De | Conclui | Condição |
|:--|:--------|:-------|:----------------|
| $=$I | --- | $t=t$ | --- |
| $=$E | $t_1=t_2$, $\phi[t_1/x]$ | $\phi[t_2/x]$ | $x$ substituível por $t_1$ e $t_2$ |
| $\forall$E | $\forall x\,\phi$ | $\phi[t/x]$ | $x$ substituível por $t$ |
| $\forall$I | caixa $\boxed{v}$ que acaba em $\phi[v/x]$ | $\forall x\,\phi$ | $v$ nova |
| $\exists$I | $\phi[t/x]$ | $\exists x\,\phi$ | $x$ substituível por $t$ |
| $\exists$E | $\exists x\,\phi$; caixa $\boxed{v}\ \phi[v/x]\dots\psi$ | $\psi$ | $v$ nova e não ocorre em $\psi$ |

**Notação.** A caixa de $\forall$I e de $\exists$E abre com a variável
nova escrita num quadrado, $\boxed{v}$. **Nova** quer dizer que $v$ não
aparece em nenhuma linha acessível antes da caixa (premissas incluídas).
Na de $\exists$E a primeira linha é uma hipótese ($\phi[v/x]$, sublinhada);
na de $\forall$I não há hipótese: a primeira linha já é um passo
justificado. Várias caixas podem abrir na mesma linha (ex. $\boxed{u}$ à
volta de uma hipótese).

## Igualdade

$=$I: qualquer termo é igual a si próprio (reflexividade); não cita linhas.
$=$E: se $t_1=t_2$, pode trocar-se $t_1$ por $t_2$ em **algumas** das
ocorrências numa fórmula já deduzida (o $\phi$ diz quais: as que têm $x$).
Cita a igualdade e a fórmula.

::: {.exemplo title="--- Simetria e transitividade (Aula 14, slide 7)"}
**(a)** $t_1=t_2\vdash t_2=t_1$. A linha 2 é $\phi[t_1/x]$ com $\phi$ =
$x=t_1$; a $=$E troca o primeiro $t_1$ por $t_2$:

```{.fitch seq="t1 = t2 |- t2 = t1"}
t1 = t2
---
t1 = t1 ; =I
t2 = t1 ; =E, 1, 2
```

**(b)** $t_1=t_2,\ t_2=t_3\vdash t_1=t_3$, com $\phi$ = $t_1=x$ (troca
o $t_2$ da linha 1 por $t_3$):

```{.fitch seq="t1 = t2, t2 = t3 |- t1 = t3"}
t1 = t2
t2 = t3
---
t1 = t3 ; =E, 2, 1
```
:::

## Quantificador universal

**$\forall$E** (instanciar): de $\forall x\,\phi$ conclui-se $\phi[t/x]$
para **qualquer** termo $t$ (desde que não haja captura). Se é verdade
para todos, é verdade para $t$.

**$\forall$I** (generalizar): abre uma caixa com uma variável **nova**
$v$; se lá dentro se chega a $\phi[v/x]$, conclui-se $\forall x\,\phi$.
Como sobre $v$ não se sabe nada (não aparece em premissas nem hipóteses
anteriores), o raciocínio serve para qualquer objeto. Erro típico: usar
uma variável que já aparece numa premissa ($P(v)\vdash\forall x\,P(x)$
não vale).

::: {.exemplo title="--- Instanciar e generalizar (Aula 14, slides 9 e 11)"}
**(a)** $P(t),\ \forall x\,(P(x)\to\neg Q(x))\vdash\neg Q(t)$:

```{.fitch seq="P(t), forall x (P(x) -> ~Q(x)) |- ~Q(t)"}
P(t)
forall x (P(x) -> ~Q(x))
---
P(t) -> ~Q(t) ; AE, 2
~Q(t) ; ->E, 3, 1
```

**(b)** $\forall x\,(P(x)\to Q(x)),\ \forall x\,P(x)\vdash\forall
x\,Q(x)$. A caixa de $v$ instancia as duas premissas com o mesmo $v$ e
chega a $Q(v)=Q(x)[v/x]$:

```{.fitch seq="forall x (P(x) -> Q(x)), forall x P(x) |- forall x Q(x)"}
forall x (P(x) -> Q(x))
forall x P(x)
---
|> [v] P(v) -> Q(v) ; AE, 1
|  P(v) ; AE, 2
|  Q(v) ; ->E, 3, 4
forall x Q(x) ; AI, 3-5
```
:::

## Quantificador existencial

**$\exists$I**: de $\phi[t/x]$ conclui-se $\exists x\,\phi$ (o $t$ é a
testemunha).

**$\exists$E**: de $\exists x\,\phi$ sabe-se que **algum** objeto
satisfaz $\phi$, mas não qual. Dá-se-lhe um nome novo $v$, supõe-se
$\phi[v/x]$ numa caixa e deduz-se $\psi$; se $v$ **não aparece em
$\psi$**, $\psi$ vale fora da caixa. É como a $\lor$E com um caso por
objeto.

**Procedimento (dedução de 1.ª ordem).**

1. Premissa $\exists x\,\phi$: abre **logo** a caixa de $\exists$E com
   $v$ nova (antes de instanciar os $\forall$, para $v$ ser nova).
2. Premissa $\forall x\,\phi$: instancia com $\forall$E no termo de que
   precisas (normalmente o $v$ da caixa).
3. Conclusão $\forall x\,\psi$: caixa $\boxed{v}$ que acaba em $\psi[v/x]$.
4. Conclusão $\exists x\,\psi$: encontra um termo $t$ e prova $\psi[t/x]$.
5. O resto: as regras proposicionais (→I, ¬I, RA...).

::: {.exemplo title="--- Existencial (Aula 14, slides 13 e 14)"}
**(a)** $\forall x\,\phi\vdash\exists x\,\phi$ (instancia com um termo $t$
qualquer e generaliza):

```{.fitch seq="forall x phi |- exists x phi"}
forall x phi
---
phi[t/x] ; AE, 1
exists x phi ; EI, 2
```

**(b)** $\forall x\,(P(x)\to Q(x)),\ \exists x\,P(x)\vdash\exists x\,Q(x)$.
O $\exists$I fica **dentro** da caixa, para que a linha 6 já não tenha $v$:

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

**Errada:** fechar a caixa em $Q(v)$ e só depois fazer $\exists$I. A
linha 6 tem $v$, que só pode aparecer dentro da caixa:

```{.fitch .nocheck}
forall x (P(x) -> Q(x))
exists x P(x)
---
|> [v] P(v)
|  P(v) -> Q(v) ; AE, 1
|  Q(v) ; ->E, 4, 3
Q(v) ; EE, 2, 3-5
exists x Q(x) ; EI, 6
```
:::

::: {.pratica title="--- Deduções de primeira ordem (Aula 14, slides 22 e 24)"}
Mostra por dedução natural (técnica: o procedimento acima). As alíneas do
slide 24 são os seus pontos, por ordem. $\exists!x\,P(x)$ abrevia $\exists x\,(P(x)\land\forall y\,(P(y)\to y=x))$.

- **Aula 14, slide 22 (a)** $\vdash\forall x\,(\phi\to\psi)\to(\exists x\,\phi\to\exists x\,\psi)$
- **Aula 14, slide 22 (b)** $\exists x\,P(x),\ \forall x\forall y\,((P(x)\land P(y))\to x=y)\vdash\exists!x\,P(x)$.
  Pista: dentro da caixa de $\exists$E, um $\forall$I para o $\forall y$.
- **Aula 14, slide 24 (a)** $\vdash\forall x\forall y\,(x=y\to f(x)=f(y))$
- **Aula 14, slide 24 (d)** $\forall x\,(Q(x)\to R(x)),\ \exists x\,(P(x)\land Q(x))\vdash\exists x\,(P(x)\land R(x))$
- **Aula 14, slide 24 (e)** $\exists x\,P(x),\ \forall x\forall y\,(P(x)\to Q(y))\vdash\forall y\,Q(y)$
- **Aula 14, slide 24 (g)** $\forall x\,(P(x)\lor Q(x)),\ \neg\forall x\,Q(x),\ \forall x\,(R(x)\to\neg P(x))\vdash\neg\forall x\,R(x)$

As outras do slide 24 ((b) $\vdash(\forall x\,P(x)\land\forall x\,Q(x))\to\forall x\,(P(x)\land Q(x))$,
(c) $\vdash x=f(y)\to\forall z\,(P(x,z)\to P(f(y),z))$, (f)
$\vdash\forall x\,(P(x)\to Q(x))\to(\forall x\,P(x)\to\forall x\,Q(x))$)
são a mesma técnica. Da ficha 4 (`folproofs.pdf`):

- **4.3 (g)** $\exists x\forall y\,P(x,y)\vdash\forall y\exists x\,P(x,y)$.
  Pista: a caixa de $\boxed{u}$ por fora, o $\exists$E por dentro.
- **4.4 (f)** $\forall x\,(P(x)\to(Q(x)\lor R(x))),\ \neg\exists x\,(P(x)\land R(x))\vdash\forall x\,(P(x)\to Q(x))$.
  Pista: $\lor$E; no caso $R(u)$ chega-se a $\mathbf{F}$.

As restantes da 4.2--4.4 são a mesma técnica.
:::

## Equivalência dedutiva

$\phi\dashv\vdash\psi$ (**dedutivamente equivalentes**) se $\phi\vdash\psi$
e $\psi\vdash\phi$. As equivalências semânticas da Aula 13 têm versão
dedutiva:

1. $\neg\forall x\,\phi\dashv\vdash\exists x\,\neg\phi$;
2. $\neg\exists x\,\phi\dashv\vdash\forall x\,\neg\phi$;
3. $\forall x\,\phi\land\forall x\,\psi\dashv\vdash\forall x\,(\phi\land\psi)$;
4. $\exists x\,\phi\lor\exists x\,\psi\dashv\vdash\exists x\,(\phi\lor\psi)$;
5. se $x$ não é livre em $\psi$ e $\circ$ é $\land$ ou $\lor$:
   $\forall x\,\phi\circ\psi\dashv\vdash\forall x\,(\phi\circ\psi)$ e
   $\exists x\,\phi\circ\psi\dashv\vdash\exists x\,(\phi\circ\psi)$.

::: {.exemplo title="--- De Morgan dos quantificadores, por dedução (Aula 14, slides 16 e 17)"}
**(a)** $\neg\forall x\,\phi\vdash\exists x\,\neg\phi$, por redução ao
absurdo. Na linha 3 abrem duas caixas: a de $\boxed{u}$ (para o
$\forall$I da linha 7) e a hipótese da RA:

```{.fitch seq="~forall x phi |- exists x ~phi"}
~forall x phi
---
|> ~exists x ~phi
||> [u]
|||> ~phi[u/x]
|||  exists x ~phi ; EI, 3
|||  F ; FI, 4, 2
||  phi[u/x] ; RA, 3-5
| forall x phi ; AI, 3-6
| F ; FI, 7, 1
exists x ~phi ; RA, 2-8
```

**(b)** $\exists x\,\neg\phi\vdash\neg\forall x\,\phi$:

```{.fitch seq="exists x ~phi |- ~forall x phi"}
exists x ~phi
---
|> forall x phi
||> [u] ~phi[u/x]
||  phi[u/x] ; AE, 2
||  F ; FI, 3, 4
| F ; EE, 1, 3-5
~forall x phi ; ~I, 2-6
```
:::

::: {.exemplo title="--- Quantificador e conjunção ou disjunção (Aula 14, slides 18 e 20)"}
**(a)** $\forall x\,\phi\land\psi\vdash\forall x\,(\phi\land\psi)$, com
$x$ não livre em $\psi$ (por isso $(\phi\land\psi)[v/x]$ é
$\phi[v/x]\land\psi$, linha 6):

```{.fitch seq="forall x phi /\ psi |- forall x (phi /\ psi)" naolivre="psi:x"}
forall x phi /\ psi
---
forall x phi ; &E, 1
psi ; &E, 1
|> [v] phi[v/x] ; AE, 2
|  phi[v/x] /\ psi ; &I, 4, 3
|  (phi /\ psi)[v/x] ; R, 5
forall x (phi /\ psi) ; AI, 4-6
```

**(b)** $\exists x\,\phi\lor\exists x\,\psi\vdash\exists x\,(\phi\lor\psi)$:
$\lor$E com um $\exists$E em cada caso (o mesmo nome $v$ pode voltar a
usar-se, porque a primeira caixa já fechou):

```{.fitch seq="exists x phi \/ exists x psi |- exists x (phi \/ psi)"}
exists x phi \/ exists x psi
---
|> exists x phi
||> [v] phi[v/x]
||  phi[v/x] \/ psi[v/x] ; vI, 3
||  exists x (phi \/ psi) ; EI, 4
|  exists x (phi \/ psi) ; EE, 2, 3-5
|> exists x psi
||> [v] psi[v/x]
||  phi[v/x] \/ psi[v/x] ; vI, 8
||  exists x (phi \/ psi) ; EI, 9
|  exists x (phi \/ psi) ; EE, 7, 8-10
exists x (phi \/ psi) ; vE, 1, 2-6, 7-11
```
:::

::: {.pratica title="--- Equivalências dedutivas (Aula 14, slides 19 e 21)"}
As direções que faltam nos exemplos acima (técnica: os mesmos padrões de
caixas).

- **Aula 14, slide 15 (a)** $\forall x\,(\phi\land\psi)\vdash\forall x\,\phi\land\psi$,
  com $x$ não livre em $\psi$.
- **Aula 14, slide 15 (b)** $\exists x\,(\phi\lor\psi)\vdash\exists x\,\phi\lor\exists x\,\psi$.
:::

# Aulas 16--17 --- Correção e completude da lógica de primeira ordem

Estas aulas provam que a DN de 1.ª ordem é **correta** e **completa**:
para quaisquer $\Sigma$ e $\phi$, $\Sigma\vdash\phi$ sse $\Sigma\models\phi$.
Nas práticas isto serve para escolher o método. Para mostrar
$\Sigma\models\phi$ basta uma dedução. Para mostrar $\Sigma\nvdash\phi$ (ou
que $\phi$ não é teorema) basta um contramodelo.

## Correção (integridade) de DN

::: {.definicao title="--- Correção de DN de 1.ª ordem"}
Se $\Sigma\vdash\phi$ então $\Sigma\models\phi$. Em particular, se
$\vdash\phi$ (teorema) então $\models\phi$ (válida).
:::

**Prova**, por indução no número de passos da dedução. Mostra-se que a
fórmula de **cada passo** é consequência semântica das premissas e
hipóteses abertas nesse passo; no último passo, isso é $\Sigma\models\phi$.

- **Base** (um só passo): $\phi$ é uma premissa (consequência de si
  própria) ou $t=t$ por $=$I, que vale em qualquer $\mathcal{A}$ e $s$,
  porque $s(t)=s(t)$.
- **Passo**: supõe-se que todos os passos anteriores cumprem a condição e
  vê-se a regra aplicada no passo $n$. Sejam $\phi_1,\dots,\phi_k$ as
  premissas abertas em $n$.

**$\to$E** (de $\phi\to\theta$ e $\phi$ obtém-se $\theta$). As premissas
de $\phi\to\theta$ e de $\phi$ estão entre $\phi_1,\dots,\phi_k$, e por
hipótese de indução as duas são consequência delas. Sejam $\mathcal{A}$ e
$s$ com $\mathcal{A}\models_s\phi_i$ para todo o $i$. Então
$\mathcal{A}\models_s\phi\to\theta$ e $\mathcal{A}\models_s\phi$, e pela
definição de $\models_s$ para $\to$, $\mathcal{A}\models_s\theta$.

**$\exists$E** (de $\exists x\,\phi$ e da caixa
$\boxed{v}\ \phi[v/x]\dots\theta$ obtém-se $\theta$). Por hipótese de
indução, $\exists x\,\phi$ é consequência de $\phi_1,\dots,\phi_k$, e
$\theta$ é consequência de $\phi_1,\dots,\phi_k,\phi[v/x]$. Sejam
$\mathcal{A}$ e $s$ com $\mathcal{A}\models_s\phi_i$ para todo o $i$.

1. $\mathcal{A}\models_s\exists x\,\phi$: há $b\in A$ com
   $\mathcal{A}\models_{s[b/x]}\phi$.
2. Seja $s'=s[b/v]$. Como $v$ é nova, não ocorre em $\phi_1,\dots,\phi_k$,
   $\exists x\,\phi$ nem $\theta$.
3. $\mathcal{A}\models_{s'}\phi[v/x]$, porque $s'(v)=b$ e $\phi[v/x]$ diz
   de $v$ o que $\phi$ diz de $x$.
4. $\mathcal{A}\models_{s'}\phi_i$ para todo o $i$: o valor de uma fórmula
   só depende do valor das suas variáveis livres†, e $s'$ só difere de $s$
   em $v$, que não ocorre em $\phi_i$.
5. Por 3, 4 e a hipótese de indução para $\theta$:
   $\mathcal{A}\models_{s'}\theta$.
6. $v$ não ocorre em $\theta$, logo (pela mesma razão de 4)
   $\mathcal{A}\models_s\theta$.

**$\forall$I** (da caixa $\boxed{v}\dots\phi[v/x]$ obtém-se
$\forall x\,\phi$) é parecido†: dados $\mathcal{A}$ e $s$ que satisfazem
$\phi_1,\dots,\phi_k$, para cada $a\in A$ a interpretação $s[a/v]$ ainda as
satisfaz ($v$ nova). Pela hipótese de indução,
$\mathcal{A}\models_{s[a/v]}\phi[v/x]$, ou seja
$\mathcal{A}\models_{s[a/x]}\phi$. Como $a$ era qualquer,
$\mathcal{A}\models_s\forall x\,\phi$. As regras proposicionais são como
na proposicional (com $\mathcal{A},s$ em vez de $v$). As restantes de 1.ª
ordem†:

| Regra | Porque é que a conclusão é consequência das premissas abertas† |
|:--|:----------------|
| $\forall$E | se $\mathcal{A}\models_s\forall x\,\phi$, vale para $a=s(t)$: $\mathcal{A}\models_{s[s(t)/x]}\phi$, isto é, $\mathcal{A}\models_s\phi[t/x]$ ($x$ substituível por $t$) |
| $\exists$I | se $\mathcal{A}\models_s\phi[t/x]$, então $a=s(t)$ é testemunha de $\exists x\,\phi$ |
| $=$E | se $s(t_1)=s(t_2)$, $\phi[t_1/x]$ e $\phi[t_2/x]$ têm o mesmo valor |

**Uso nas práticas.** Pela contraposição: se há $\mathcal{A}$ e $s$ com
$\mathcal{A}\models_s\phi_i$ para todo o $i$ e $\mathcal{A}\nmodels_s\psi$,
então $\phi_1,\dots,\phi_n\nvdash\psi$. Para mostrar que uma fórmula **não
é teorema**, escolhe $\phi$, $\psi$ concretas e uma estrutura pequena onde
ela é falsa (receita dos contramodelos na Aula 13).

::: {.exemplo title="--- Não é teorema (folproofs.pdf, 4.6 b)"}
**$(\forall x\,\phi\to\forall x\,\psi)\to\forall x\,(\phi\to\psi)$.**
Sejam $\phi=P(x)$, $\psi=Q(x)$ e $\mathcal{A}=(\{1,2\},\cdot^{\mathcal{A}})$
com $P^{\mathcal{A}}=\{1\}$, $Q^{\mathcal{A}}=\emptyset$.

- $\mathcal{A}\nmodels_s\forall x\,P(x)$: com $a=2$, $2\notin P^{\mathcal{A}}$.
  Logo $\mathcal{A}\models_s\forall x\,P(x)\to\forall x\,Q(x)$ (antecedente
  falso).
- $\mathcal{A}\nmodels_s\forall x\,(P(x)\to Q(x))$: com $a=1$,
  $1\in P^{\mathcal{A}}$ e $1\notin Q^{\mathcal{A}}$.

A implicação tem antecedente verdadeiro e consequente falso:
$\mathcal{A}\nmodels_s$ a fórmula. Não é válida e, pela correção, não é
teorema.
:::

::: {.pratica title="--- Teorema ou não (folproofs.pdf, 4.6)"}
Para cada fórmula, uma dedução (se é teorema, para quaisquer $\phi,\psi$)
ou uma linguagem, fórmulas e uma estrutura onde é falsa (técnica: a
correção, como no exemplo).

- **4.6 (a)** $\forall x\,(\phi\to\psi)\to(\forall x\,\phi\to\forall x\,\psi)$
- **4.6 (d)** $(\exists x\,\phi\to\forall x\,\psi)\to\forall x\,(\phi\to\psi)$
- **4.6 (h)** $\forall x\exists y\,\psi\to\exists y\forall x\,\psi$
- **4.6 (i)** $(\exists x\,\psi\land\exists x\,\phi)\to\exists x\,(\psi\land\phi)$

As outras alíneas da 4.6 são a mesma técnica.
:::

## Conjuntos consistentes

::: {.definicao title="--- Consistente, inconsistente, maximal"}
$\Sigma$ é **consistente** se **não** há dedução $\Sigma\vdash\mathbf{F}$;
senão é **inconsistente**. Se $\Sigma$ é inconsistente, $\Sigma\vdash\psi$
para **toda** a $\psi$ (junta-se $\mathbf{F}$E à dedução de $\mathbf{F}$).

Um conjunto consistente $\Sigma$ de $\mathcal{L}$ é **maximal** se, para
toda a fórmula $\phi$ de $\mathcal{L}$, $\phi\in\Sigma$ ou
$\neg\phi\in\Sigma$.
:::

::: {.definicao title="--- Lemas"}
- $\Sigma\cup\{\neg\phi\}$ é inconsistente sse $\Sigma\vdash\phi$.
  ($\Rightarrow$: a dedução de $\mathbf{F}$ com a hipótese $\neg\phi$ dá
  $\phi$ por RA. $\Leftarrow$: com $\neg\phi$ como premissa, junta-se
  $\mathbf{F}$I à dedução de $\phi$.)
- **Lema da dedução:** $\Sigma\cup\{\phi\}\vdash\psi$ sse
  $\Sigma\vdash\phi\to\psi$ (prova igual à proposicional, Aulas 9--10).
:::

Um conjunto maximal consistente $\Delta$ "decide" todas as fórmulas, e é
isso que a prova da completude usa. Em particular, $\Delta$ é **fechado
para a dedução**:

::: {.exemplo title="--- Maximal consistente é fechado para ⊢ (folproofs.pdf, 4.9)"}
**Se $\Delta$ é maximal consistente e $\Delta\vdash\theta$, então
$\theta\in\Delta$.** Por absurdo: se $\theta\notin\Delta$, então
$\neg\theta\in\Delta$ (maximal), logo $\Delta\vdash\neg\theta$ (a premissa
basta). Com a dedução de $\theta$ e $\mathbf{F}$I, $\Delta\vdash\mathbf{F}$:
$\Delta$ seria inconsistente. Logo $\theta\in\Delta$.

Consequência usada abaixo: $\phi\land\psi\in\Delta$ sse $\phi\in\Delta$ e
$\psi\in\Delta$ ($\land$E e $\land$I); $\phi\lor\psi\in\Delta$ se
$\phi\in\Delta$ ou $\psi\in\Delta$ ($\lor$I); e $\phi\notin\Delta$ sse
$\neg\phi\in\Delta$.
:::

::: {.pratica title="--- Conjuntos consistentes (Aulas 16-17, slide 10; folproofs.pdf, 4.10)"}
Técnica: as definições e os lemas acima, juntando deduções.

- **Aulas 16--17, slide 10** Mostra que $\Sigma$ é inconsistente sse há
  uma fórmula $\phi$ com $\Sigma\vdash\phi$ e $\Sigma\vdash\neg\phi$.
- **4.10** $\Sigma$ (de proposições de $\mathcal{L}$) é **completo** se,
  para toda a proposição $\psi$, $\psi\in\Sigma$ ou $\neg\psi\in\Sigma$.
  Mostra que um $\Sigma$ consistente é completo sse, para toda a
  proposição $\psi$, se $\psi\notin\Sigma$ então $\Sigma\cup\{\psi\}$ é
  inconsistente.
:::

## Completude de DN (teorema de Gödel)

Supõe-se $\mathcal{L}$ **numerável** (os seus símbolos podem pôr-se numa
lista $s_0,s_1,\dots$).

::: {.definicao title="--- Teorema da completude"}
**(1)** Se $\Sigma\models\phi$ então $\Sigma\vdash\phi$. Equivalentemente,
**(2)** todo o conjunto consistente é satisfazível.
:::

**(1) e (2) são equivalentes.**

- (2) $\Rightarrow$ (1): se $\Sigma\models\phi$, nenhuma $\mathcal{A},s$
  satisfaz $\Sigma\cup\{\neg\phi\}$. Por (2), este conjunto é
  inconsistente, e pelo lema acima $\Sigma\vdash\phi$.
- (1) $\Rightarrow$ (2), pela contrarrecíproca: se $\Sigma\cup\{\phi\}$ não
  é satisfazível, $\Sigma\models\neg\phi$; por (1), $\Sigma\vdash\neg\phi$.
  Pelo lema, $\Sigma\cup\{\neg\neg\phi\}$ é inconsistente, e portanto
  $\Sigma\cup\{\phi\}$ também (de $\phi$ obtém-se $\neg\neg\phi$).

Prova-se (2), pelo método de Henkin: dado $\Sigma$ consistente, constrói-se
uma estrutura que o satisfaz, feita com os **próprios termos** da
linguagem.

![](figuras/completude_henkin.pdf){width=100%}

*Os passos da prova de Henkin.*

**Porque é preciso acrescentar constantes.** Só com os termos de
$\mathcal{L}$ pode não chegar:
$\{\exists x\,P(x)\}\cup\{\neg P(t): t \text{ termo de } \mathcal{L}\}$ é
consistente, mas numa estrutura feita de termos nenhum elemento seria
testemunha de $\exists x\,P(x)$. Por isso acrescentam-se constantes novas
$c_0,c_1,\dots$ e fórmulas-**testemunha** $\exists x\,\phi\to\phi[c/x]$
("se existe, $c$ é um").

::: {.definicao title="--- Lema 1 (extensão de Henkin)"}
Para todo o $\Sigma$ consistente há $\Delta\supseteq\Sigma$, na linguagem
$\mathcal{L}'=\mathcal{L}\cup\{c_0,c_1,\dots\}$ ($c_i$ constantes novas),
tal que:

1. $\Delta$ é consistente e maximal em $\mathcal{L}'$;
2. para toda a fórmula $\phi$ de $\mathcal{L}'$ e toda a variável $x$ há
   uma constante $c$ com $\exists x\,\phi\to\phi[c/x]\in\Delta$.
:::

**Prova do Lema 1**, em três passos.

**(i) $\Sigma$ continua consistente em $\mathcal{L}'$.** Se houvesse
$\Sigma\vdash\mathbf{F}$ em $\mathcal{L}'$, essa dedução usaria só um
número finito de constantes novas $c_1,\dots,c_k$. Trocando cada uma por
uma variável nova $y_1,\dots,y_k$, obtém-se uma dedução de $\mathbf{F}$ a
partir de $\Sigma$ em $\mathcal{L}$. Absurdo, porque $\Sigma$ é
consistente em $\mathcal{L}$.

**(ii) Juntar as testemunhas.** $\mathcal{L}'$ é numerável, logo os pares
(fórmula, variável) podem listar-se:
$\langle\phi_1,x_1\rangle,\langle\phi_2,x_2\rangle,\dots$ Define-se
$\theta_n = \exists x_n\,\phi_n\to\phi_n[c_n/x_n]$, com $c_n$ uma constante
que não ocorre em $\phi_n$ nem em $\theta_1,\dots,\theta_{n-1}$, e
$\Theta=\{\theta_1,\theta_2,\dots\}$.

$\Sigma\cup\Theta$ é consistente. Por absurdo: haveria um $m\geq0$ com
$\Sigma\cup\{\theta_1,\dots,\theta_m\}$ consistente e
$\Sigma\cup\{\theta_1,\dots,\theta_{m+1}\}$ inconsistente. Seja
$\Gamma=\Sigma\cup\{\theta_1,\dots,\theta_m\}$ e
$\theta_{m+1}=\exists x\,\phi\to\phi[c/x]$.

1. $\Gamma\cup\{\theta_{m+1}\}\vdash\mathbf{F}$, logo
   $\Gamma\vdash\neg\theta_{m+1}$ ($\neg$I).
2. De $\neg(\alpha\to\beta)$ deduz-se $\alpha$ e $\neg\beta$†: logo
   $\Gamma\vdash\exists x\,\phi$ e $\Gamma\vdash\neg\phi[c/x]$.
3. $c$ não ocorre em $\Gamma$: troca-se $c$ por uma variável nova e, por
   $\forall$I, $\Gamma\vdash\forall x\,\neg\phi$.
4. Como $\forall x\,\neg\phi\dashv\vdash\neg\exists x\,\phi$ (Aula 14),
   $\Gamma\vdash\neg\exists x\,\phi$.
5. Com 2 e 4, $\Gamma\vdash\mathbf{F}$: absurdo, porque $\Gamma$ é
   consistente.

**(iii) Completar até maximal.** Seja $\psi_1,\psi_2,\dots$ uma lista de
todas as fórmulas de $\mathcal{L}'$:
$$\Delta_0=\Sigma\cup\Theta,\qquad
\Delta_{n+1}=\begin{cases}\Delta_n\cup\{\psi_{n+1}\} & \text{se este conjunto é consistente}\\
\Delta_n\cup\{\neg\psi_{n+1}\} & \text{senão}\end{cases},\qquad
\Delta=\bigcup_n\Delta_n.$$
Cada $\Delta_n$ é consistente (prova-se por indução em $n$), e $\Delta$
também. $\Delta$ é maximal porque cada fórmula é algum $\psi_{n+1}$, e no
passo $n+1$ entrou $\psi_{n+1}$ ou $\neg\psi_{n+1}$. Tem as testemunhas
porque $\Theta\subseteq\Delta$.

::: {.exemplo title="--- O passo (iii) em pequeno†"}
$\Delta_0\supseteq\{P(a)\to Q(a),\ P(a)\}$ e a lista começa por
$\psi_1=\neg Q(a)$, $\psi_2=R(a)$.

- $n=0$: $\Delta_0\cup\{\neg Q(a)\}$ é inconsistente ($Q(a)$ por
  $\to$E, depois $\mathbf{F}$I). Entra $\neg\neg Q(a)$:
  $\Delta_1=\Delta_0\cup\{\neg\neg Q(a)\}$.
- $n=1$: $\Delta_1\cup\{R(a)\}$ é consistente (nada fala de $R$; uma
  estrutura com $R^{\mathcal{A}}=A$ satisfá-lo-ia). Entra $R(a)$:
  $\Delta_2=\Delta_1\cup\{R(a)\}$.
:::

**A estrutura dos termos.** Seja $\Delta$ do Lema 1 e $T$ o conjunto dos
termos de $\mathcal{L}'$. Define-se $t_1\sim t_2$ sse $t_1=t_2\in\Delta$.
Como $\Delta$ é fechado para $\vdash$, $\sim$ é de equivalência†
(reflexiva por $=$I; simétrica e transitiva por $=$E). $[t]$ é a classe de
$t$.

::: {.definicao title="--- A estrutura dos termos e a sua interpretação"}
- domínio: o conjunto das classes $[t]$, $t\in T$;
- $R^{\mathcal{A}_\Delta}=\{([t_1],\dots,[t_n]) \mid R(t_1,\dots,t_n)\in\Delta\}$;
- $f^{\mathcal{A}_\Delta}([t_1],\dots,[t_n])=[f(t_1,\dots,t_n)]$;
- $c^{\mathcal{A}_\Delta}=[c]$;
- $s_\Delta(x)=[x]$ para toda a variável $x$.
:::

Exemplo†: se $a=f(a)\in\Delta$, então $[a]=[f(a)]=[f(f(a))]=\dots$ é um só
elemento e $f^{\mathcal{A}_\Delta}([a])=[f(a)]=[a]$.

::: {.definicao title="--- Lemas 2 e 3"}
**Lema 2.** Para todo o termo $t$, $s_\Delta(t)=[t]$ (o valor de um termo
é a sua classe).

**Lema 3.** Para toda a fórmula $\psi$ de $\mathcal{L}'$:
$\mathcal{A}_\Delta\models_{s_\Delta}\psi$ sse $\psi\in\Delta$.
:::

**Prova do Lema 2**, por indução em $t$. Variáveis e constantes: pela
definição de $s_\Delta$ e de $c^{\mathcal{A}_\Delta}$. Para
$f(t_1,\dots,t_n)$:
$s_\Delta(f(t_1,\dots,t_n))=f^{\mathcal{A}_\Delta}(s_\Delta(t_1),\dots,s_\Delta(t_n))
=f^{\mathcal{A}_\Delta}([t_1],\dots,[t_n])=[f(t_1,\dots,t_n)]$.

**Prova do Lema 3**, por indução no número de conectivos e
quantificadores de $\psi$† (não nas subfórmulas: no caso $\forall$ usa-se
$\phi[c/x]$, que não é subfórmula, mas tem menos símbolos lógicos).

- **$t_1=t_2$:** $\models t_1=t_2$ sse $s_\Delta(t_1)=s_\Delta(t_2)$ sse
  $[t_1]=[t_2]$ (Lema 2) sse $t_1=t_2\in\Delta$.
- **$R(t_1,\dots,t_n)$:** sse $([t_1],\dots,[t_n])\in R^{\mathcal{A}_\Delta}$
  sse $R(t_1,\dots,t_n)\in\Delta$.
- **$\neg\phi$:** $\models\neg\phi$ sse $\nmodels\phi$ sse (h.i.)
  $\phi\notin\Delta$ sse ($\Delta$ maximal consistente) $\neg\phi\in\Delta$.
- **$\phi_1\lor\phi_2$:** $\models\phi_1\lor\phi_2$ sse $\models\phi_i$
  para algum $i$ sse (h.i.) $\phi_i\in\Delta$ para algum $i$ sse
  $\phi_1\lor\phi_2\in\Delta$. (O último $\Leftarrow$†: se nenhum
  $\phi_i\in\Delta$, então $\neg\phi_1,\neg\phi_2\in\Delta$ e
  $\phi_1\lor\phi_2$ daria $\mathbf{F}$ por $\lor$E.)
- **$\phi\to\theta$:** $\models\phi\to\theta$ sse $\nmodels\phi$ ou
  $\models\theta$ sse (h.i.) $\phi\notin\Delta$ ou $\theta\in\Delta$ sse
  $\phi\to\theta\in\Delta$. $\phi_1\land\phi_2$ é parecido.
- **$\forall x\,\phi$, sentido $\Rightarrow$** (pela contrarrecíproca). Pelo
  Lema 1, há $c$ com $\exists x\,\neg\phi\to\neg\phi[c/x]\in\Delta$. Então
  $$\forall x\,\phi\notin\Delta \iff \neg\forall x\,\phi\in\Delta \iff
  \exists x\,\neg\phi\in\Delta \;\Rightarrow\; \neg\phi[c/x]\in\Delta \iff
  \phi[c/x]\notin\Delta \overset{\text{h.i.}}{\iff}
  \mathcal{A}_\Delta\nmodels_{s_\Delta}\phi[c/x],$$
  (a 2.ª pelo fecho para $\vdash$ e $\neg\forall\dashv\vdash\exists\neg$;
  a 3.ª por $\to$E com a testemunha), logo
  $\mathcal{A}_\Delta\nmodels_{s_\Delta}\forall x\,\phi$.
- **$\forall x\,\phi$, sentido $\Leftarrow$** (também pela
  contrarrecíproca). Se $\mathcal{A}_\Delta\nmodels_{s_\Delta}\forall
  x\,\phi$, há um elemento $[t]$ com
  $\mathcal{A}_\Delta\nmodels_{s_\Delta[[t]/x]}\phi$. Renomeando as
  ligadas, há $\theta$ equivalente a $\phi$ onde $x$ é substituível por
  $t$; então $\mathcal{A}_\Delta\nmodels_{s_\Delta}\theta[t/x]$ e, pela
  h.i., $\theta[t/x]\notin\Delta$. Logo $\forall x\,\theta\notin\Delta$
  (senão $\forall$E dava $\theta[t/x]\in\Delta$) e, como
  $\theta$ e $\phi$ são equivalentes e $\Delta$ é maximal,
  $\forall x\,\phi\notin\Delta$.
- **$\exists x\,\phi$:** parecido.

**Prova do teorema.** Dado $\Sigma$ consistente, o Lema 1 dá
$\Delta\supseteq\Sigma$ em $\mathcal{L}'$; pelo Lema 3,
$\mathcal{A}_\Delta\models_{s_\Delta}\psi$ para todo o $\psi\in\Delta$, em
particular para os de $\Sigma$. Esquecendo as constantes novas (restrição
$\mathcal{A}_\Sigma$ de $\mathcal{A}_\Delta$ a $\mathcal{L}$), obtém-se
uma estrutura de $\mathcal{L}$ que satisfaz $\Sigma$.

::: {.pratica title="--- Completude (Aulas 16-17, slides 20 e 27)"}
Técnica: a definição de $\models_s$, a hipótese de indução e o fecho de
$\Delta$ para $\vdash$ (4.9).

- **Aulas 16--17, slides 20 e 27 (a)** Slide 20: escreve o caso $\psi=\phi_1\land\phi_2$ da
  prova do Lema 3.
- **Aulas 16--17, slides 20 e 27 (b)** Slide 27: mostra, por indução em $n$, que cada
  $\Delta_n$ é consistente, e depois que $\Delta=\bigcup_n\Delta_n$ é
  consistente. Pista: uma dedução usa só um número finito de premissas.
:::

# Aulas 18--19 --- Programação lógica: forma clausal, unificação e resolução

**Programação lógica:** um programa é um conjunto de fórmulas, e
executá-lo é provar que uma fórmula é teorema. Os sistemas que se vão ver
usam fórmulas em forma **prenex** com a matriz em **FNC** (cláusulas) e,
como sistema dedutivo, variantes da **resolução** (Aula 8). São corretos e
completos e computacionalmente universais (tanto como uma máquina de
Turing, C, Python ou Haskell).

## Cláusulas de primeira ordem

::: {.definicao title="--- Notação clausal"}
Na proposicional, a cláusula
$\{\alpha_1,\dots,\alpha_k,\neg\beta_1,\dots,\neg\beta_l\}$ equivale a
$(\beta_1\land\dots\land\beta_l)\to(\alpha_1\lor\dots\lor\alpha_k)$ e
escreve-se $\alpha_1,\dots,\alpha_k\leftarrow\beta_1,\dots,\beta_l$
("vale algum $\alpha$ se valem todos os $\beta$"). À esquerda ficam os
positivos, à direita os negados, sem o $\neg$.
:::

::: {.definicao title="--- Literais e cláusulas de 1.ª ordem"}
Seja $\mathcal{L}$ com igualdade e pelo menos uma constante.

- **Literal positivo** (átomo): fórmula atómica, ex. $P(x,y)$, $f(x)=a$.
  **Negativo**: a negação de uma, ex. $\neg P(x,y)$.
- **Cláusula**: fórmula
  $\forall x_1\dots\forall x_s\,(\alpha_1\lor\dots\lor\alpha_k\lor\neg\beta_1\lor\dots\lor\neg\beta_n)$,
  com $\alpha_i,\beta_i$ átomos e $x_1,\dots,x_s$ **todas** as variáveis
  que nela ocorrem. Também
  $\forall x_1\dots\forall x_s\,((\beta_1\land\dots\land\beta_n)\to(\alpha_1\lor\dots\lor\alpha_k))$,
  ou, em notação clausal, $\alpha_1,\dots,\alpha_k\leftarrow\beta_1,\dots,\beta_n$
  (os $\forall$ ficam subentendidos).
- Um literal é **fechado** se não tem variáveis (ex. $\neg P(f(a),c)$,
  $h(a,g(b))=f(g(a,f(a)))$, $\neg a=b$). Uma cláusula é **fechada** se
  todos os seus literais o são.
:::

## Forma clausal (skolemização)

Para toda a fórmula $\phi$ há um conjunto de cláusulas que é
**satisfazível sse $\phi$ o é**. Não é equivalente a $\phi$: só se
preserva a satisfazibilidade, que é o que a resolução precisa (ela prova
que algo é **insatisfazível**).

O passo novo é tirar os $\exists$. Numa fórmula prenex
$\forall y_1\dots\forall y_n\exists x\,\phi$, o $x$ que existe **depende**
de $y_1,\dots,y_n$: troca-se por um termo $f(y_1,\dots,y_n)$ com $f$ um
símbolo novo, a **função de Skolem**.

::: {.definicao title="--- Proposição (skolemização)"}
Seja $\mathcal{L}'$ a linguagem $\mathcal{L}$ mais um símbolo funcional
$n$-ário novo $f$. Então $\forall y_1\dots\forall y_n\exists x\,\phi$ é
satisfazível em $\mathcal{L}$ sse
$\forall y_1\dots\forall y_n\,\phi[f(y_1,\dots,y_n)/x]$ é satisfazível em
$\mathcal{L}'$.
:::

**Prova.** ($\Rightarrow$) Se $\mathcal{A}$ satisfaz a primeira, para
todos $a_1,\dots,a_n\in A$ há $b\in A$ com
$\mathcal{A}\models_{s[a_1/y_1]\dots[a_n/y_n][b/x]}\phi$. Seja
$\mathcal{A}'$ igual a $\mathcal{A}$ com
$f^{\mathcal{A}'}(a_1,\dots,a_n)=$ esse $b$ (escolhe-se um, para cada
$a_1,\dots,a_n$): $\mathcal{A}'$ satisfaz a segunda. ($\Leftarrow$) Em
$\mathcal{A}'$, o valor $f^{\mathcal{A}'}(a_1,\dots,a_n)$ serve de
testemunha $b$ para o $\exists x$.

::: {.definicao title="--- Algoritmo: forma clausal"}
1. **Prenex**: elimina $\to$, renomeia as ligadas, puxa os
   quantificadores (Aula 13): $Q_1x_1\dots Q_nx_n\,\psi$.
2. **Skolemiza**: para cada $Q_i=\exists$, sejam $x_{i_1},\dots,x_{i_m}$
   as variáveis com $\forall$ **à esquerda** de $\exists x_i$. Tira
   $\exists x_i$ e troca $x_i$ por $f_i(x_{i_1},\dots,x_{i_m})$, com $f_i$
   **novo** de aridade $m$ (se $m=0$, uma constante nova).
3. **FNC da matriz**:
   $\neg\neg\phi\to\phi$; $\neg(\phi\land\psi)\to\neg\phi\lor\neg\psi$;
   $\neg(\phi\lor\psi)\to\neg\phi\land\neg\psi$;
   $\phi\lor(\psi\land\theta)\to(\phi\lor\psi)\land(\phi\lor\theta)$.
4. **Distribui os $\forall$**: $\forall x\,(\phi\land\psi)\to\forall
   x\,\phi\land\forall x\,\psi$. Cada conjunção é uma cláusula (um
   $\forall x$ cujo $x$ não ocorre na cláusula cai).
5. Escreve cada cláusula em **notação clausal**.
:::

Erros típicos†: (1) a função de Skolem leva como argumentos só os
$\forall$ **antes** do $\exists$, não os de depois; (2) o símbolo tem de
ser **novo** (se a fórmula já usa $f$, chama-lhe $g$); (3) dois $\exists$
diferentes dão dois símbolos diferentes. No passo 1, puxar os $\exists$
antes dos $\forall$ (quando se pode escolher) dá funções com menos
argumentos.

::: {.exemplo title="--- Forma clausal (Aulas 18-19, slide 13)"}
$\forall x\,(\forall y\,(P(y)\to R(y,x))\to Q(x))$.

**1. Prenex.**
$$\begin{aligned}
&\forall x\,(\forall y\,(\neg P(y)\lor R(y,x))\to Q(x)) && \text{elimina o } \to \text{ de dentro}\\
&\forall x\,(\neg\forall y\,(\neg P(y)\lor R(y,x))\lor Q(x)) && \text{elimina o } \to \text{ de fora}\\
&\forall x\,(\exists y\,\neg(\neg P(y)\lor R(y,x))\lor Q(x)) && \neg\forall\to\exists\neg\\
&\forall x\exists y\,(\neg(\neg P(y)\lor R(y,x))\lor Q(x)) && y \text{ não é livre em } Q(x)
\end{aligned}$$
**2. Skolemiza.** Antes de $\exists y$ há $\forall x$: $y\mapsto f(x)$.
$$\forall x\,(\neg(\neg P(f(x))\lor R(f(x),x))\lor Q(x))$$
**3. FNC da matriz.**
$$\begin{aligned}
&\forall x\,((\neg\neg P(f(x))\land\neg R(f(x),x))\lor Q(x)) && \neg(\phi\lor\psi)\to\neg\phi\land\neg\psi\\
&\forall x\,((P(f(x))\land\neg R(f(x),x))\lor Q(x)) && \neg\neg\phi\to\phi\\
&\forall x\,((P(f(x))\lor Q(x))\land(\neg R(f(x),x)\lor Q(x))) && \text{distributividade (com comutatividade)}
\end{aligned}$$
**4. Distribui o $\forall$.**
$\forall x\,(P(f(x))\lor Q(x))\land\forall x\,(\neg R(f(x),x)\lor Q(x))$.

**5. Notação clausal.** $P(f(x)),Q(x)\leftarrow$ e
$Q(x)\leftarrow R(f(x),x)$.
:::

::: {.exemplo title="--- Skolem sem universais antes: uma constante (logicprog.pdf, 5.1 a)"}
$\forall x\,P(x)\to\forall y\,Q(y)$.

$$\begin{aligned}
&\neg\forall x\,P(x)\lor\forall y\,Q(y) && \phi\to\psi\Leftrightarrow\neg\phi\lor\psi\\
&\exists x\,\neg P(x)\lor\forall y\,Q(y) && \neg\forall\to\exists\neg\\
&\exists x\,(\neg P(x)\lor\forall y\,Q(y)) && x \text{ não é livre em } \forall y\,Q(y)\\
&\exists x\forall y\,(\neg P(x)\lor Q(y)) && y \text{ não é livre em } \neg P(x)\\
&\forall y\,(\neg P(c)\lor Q(y)) && \text{nenhum } \forall \text{ antes de } \exists x\text{: } x\mapsto c \text{ (constante nova)}
\end{aligned}$$
A matriz já é uma cláusula. Notação clausal: $Q(y)\leftarrow P(c)$.
:::

::: {.pratica title="--- Forma clausal (logicprog.pdf, 5.1)"}
Técnica: o algoritmo, um passo de cada vez, com a regra ao lado.

- **5.1 (b)** $(\forall x\,P(x)\to\exists x\,Q(x))\land\forall z\,(\neg P(z)\land Q(z))$
- **5.1 (c)** $\forall y\,(\exists x\,(P(x,y)\to(Q(x)\lor Q(f(x)))))$.
  Pista: o $f$ já está usado.
- **5.1 (d)** $\exists y\forall x\,P(x,y)\to\forall x\exists y\,P(x,y)$
- **5.1 (g)** $\exists x\,S(x,x)\lor\exists z\,(P(z)\land\forall x\,R(x,z))$

As outras alíneas da 5.1 são a mesma técnica.
:::

## Substituições

Para resolver cláusulas com variáveis é preciso **instanciar** variáveis
até dois literais ficarem complementares. As ferramentas são as
substituições.

::: {.definicao title="--- Substituição, instância"}
- Uma **substituição** é uma função $\sigma:\mathit{Var}\to T$ que só muda
  um número finito de variáveis; escreve-se
  $\sigma=[t_1/x_1,\dots,t_n/x_n]$ (as $x_i$ com $\sigma(x_i)=t_i\neq x_i$).
  A **identidade** $\iota$ não muda nenhuma. $\sigma$ é **fechada** se
  todos os $t_i$ são fechados ($[f(a)/x,b/y,g(b,b)/z]$ é;
  $[f(y)/x,x/y,a/z]$ não).
- Uma **expressão** é um termo, um literal, ou uma conjunção ou disjunção
  de literais; uma expressão **simples** é um termo ou um átomo.
- $E\sigma$ (ou $\sigma(E)$), a **instância** de $E$, obtém-se trocando
  **simultaneamente** todas as ocorrências de $x_1,\dots,x_n$ por
  $t_1,\dots,t_n$. É **fechada** se não tem variáveis. Para um conjunto,
  $S\sigma=\{E_1\sigma,\dots,E_m\sigma\}$.
:::

"Simultaneamente" quer dizer que um $t_i$ colocado não volta a ser
substituído (aqui não há quantificadores, por isso não há captura).
Exemplos (slide 18):

- $P(x,y,f(a))[b/x,x/y]=P(b,x,f(a))$: o $x$ que entrou por $y$ fica $x$.
- $f(x,g(y,z),z)[g(y,z)/x,a/z,z/y,f(f(b))/u]=f(g(y,z),g(z,a),a)$: o
  primeiro argumento recebe $g(y,z)$ e já não muda; em $g(y,z)$ o $y$
  passa a $z$ e o $z$ a $a$; $u$ não ocorre.
- $P(f(x),x)[a/y]=P(f(x),x)$: $y$ não ocorre.

::: {.definicao title="--- Composição θσ"}
Sejam $\theta=[s_1/x_1,\dots,s_n/x_n]$ e $\sigma=[t_1/y_1,\dots,t_m/y_m]$.
$\theta\sigma$ ("primeiro $\theta$, depois $\sigma$") obtém-se de
$$[s_1\sigma/x_1,\dots,s_n\sigma/x_n,\ t_1/y_1,\dots,t_m/y_m]$$
1. aplicando $\sigma$ a cada termo $s_i$ de $\theta$;
2. tirando os pares $s_i\sigma/x_i$ com $s_i\sigma=x_i$;
3. tirando os pares $t_j/y_j$ de $\sigma$ com $y_j\in\{x_1,\dots,x_n\}$
   ($\theta$ já tratou essa variável).
:::

::: {.exemplo title="--- Composição (Aulas 18-19, slide 19)"}
**(a)** $\theta=[f(z)/x,a/y,y/z]$, $\sigma=[a/x,z/y,b/z,d/u]$.

1. $\sigma$ nos termos de $\theta$: $f(z)\sigma=f(b)$, $a\sigma=a$,
   $y\sigma=z$: $[f(b)/x,a/y,z/z,\ a/x,z/y,b/z,d/u]$.
2. $z/z$ sai (fica igual à variável).
3. $a/x$, $z/y$, $b/z$ saem ($x,y,z$ são de $\theta$); $d/u$ fica.

$\theta\sigma=[f(b)/x,a/y,d/u]$.

**(b)** $\theta=[c/x,f(z)/y,u/v]$, $\sigma=[v/u,x/z]$.

1. $c\sigma=c$, $f(z)\sigma=f(x)$, $u\sigma=v$:
   $[c/x,f(x)/y,v/v,\ v/u,x/z]$.
2. $v/v$ sai.
3. $u,z\notin\{x,y,v\}$: $v/u$ e $x/z$ ficam.

$\theta\sigma=[c/x,f(x)/y,v/u,x/z]$.
:::

**Propriedades.** $\theta\iota=\iota\theta=\theta$;
$E(\theta\sigma)=(E\theta)\sigma$ (aplicar a composição é aplicar uma e
depois a outra); $(\theta\sigma)\gamma=\theta(\sigma\gamma)$. $\sigma$ é
**idempotente** se $\sigma\sigma=\sigma$.

::: {.definicao title="--- Renomeação e variantes"}
Seja $V$ o conjunto das variáveis de $E$. $\theta=[y_1/x_1,\dots,y_n/x_n]$
é uma **renomeação** para $E$ se: $\{x_1,\dots,x_n\}\subseteq V$; os $y_i$
são variáveis distintas; e nenhum $y_i$ é uma das variáveis de $E$ que
ficam ($(V\setminus\{x_1,\dots,x_n\})\cap\{y_1,\dots,y_n\}=\emptyset$).

$E$ e $F$ são **variantes** se há $\sigma,\tau$ com $E=F\sigma$ e
$F=E\tau$. **Proposição 1:** nesse caso, $\sigma$ e $\tau$ podem
escolher-se renomeações (de $F$ e de $E$).
:::

Variantes são "a mesma expressão a menos do nome das variáveis".
$P(f(x,y),g(z),a)$ e $P(f(y,x),g(u),a)$ são variantes:
$P(f(x,y),g(z),a)=P(f(y,x),g(u),a)[x/y,y/x,z/u]$ e, ao contrário,
$[y/x,x/y,u/z]$. $P(x,x)$ e $P(x,y)$ **não** são:
$P(x,x)=P(x,y)[x/y]$, mas nenhuma $\tau$ faz de $P(x,x)$ uma expressão com
duas variáveis diferentes ($P(x,x)\tau=P(x\tau,x\tau)$). Para mostrar que
não são variantes, procura uma posição que se repete numa e não na outra.

::: {.pratica title="--- Substituições (logicprog.pdf, 5.3 e 5.5)"}
Técnica: a receita da composição; para variantes, as renomeações (ou a
posição que se repete).

- **5.3 (1)** $\theta=[f(x)/y,b/z]$, $\sigma=[c/x]$: calcula $\theta\sigma$.
- **5.3 (3)** $\theta=[f(z)/x,g(z)/y,a/u]$, $\sigma=[f(b)/x,g(b)/y]$:
  calcula $\theta\sigma$.
- **5.5 (2)** $E=P(x,f(x))$, $F=P(y,f(z))$: são variantes?
- **5.5 (3)** $E=P(x,y)$, $F=P(y,x)$: são variantes? Se sim, dá as
  renomeações.
- **5.5 (4)** $E=P(x,y,y)$, $F=P(y,x,y)$: são variantes?

A 5.3 (2) é o exemplo (b) acima; a 5.5 (1) é o exemplo do texto.
:::

## Unificação (algoritmo de Robinson)

::: {.definicao title="--- Unificador e unificador mais geral"}
Seja $S$ um conjunto finito de expressões simples. Um **unificador** de
$S$ é uma $\theta$ tal que $S\theta$ tem **um só** elemento; então $S$ é
**unificável**. $\theta$ é um **unificador mais geral** (umg, *mgu*) se,
para todo o unificador $\sigma$ de $S$, há $\gamma$ com
$\sigma=\theta\gamma$ (qualquer unificador é o umg seguido de mais
substituições).
:::

Exemplos (slides 23--24):

- $\{P(f(x),z),P(y,a)\}$: $\sigma=[f(a)/y,a/x,a/z]$ é unificador;
  $\theta=[f(x)/y,a/z]$ é umg, e $\sigma=\theta[a/x]$.
- $\{P(y,g(u,z)),P(x,x)\}$: umg $[g(u,z)/y,g(u,z)/x]$.
- $\{P(f(x),a),P(y,f(w))\}$ não é unificável: $a$ e $f(w)$ começam por
  símbolos diferentes.

Dois umg de $S$ dão instâncias que são variantes (cada um é o outro
seguido de uma substituição); pela Proposição 1, **o umg é único a menos
de renomeação**.

::: {.definicao title="--- Conjunto das diferenças"}
O **conjunto das diferenças** $D$ de $S$: lê as expressões da esquerda
para a direita até à **primeira posição** em que nem todas têm o mesmo
símbolo; $D$ são as subexpressões que começam nessa posição, uma de cada
expressão. Ex.: $\{R(f(x),g(h(z)),a),R(f(x),g(f(u)),b),R(f(x),g(w),a)\}$
dá $D=\{h(z),f(u),w\}$; $\{R(f(a),g(x)),R(y,y)\}$ dá $D=\{f(a),y\}$.
:::

::: {.definicao title="--- Algoritmo de unificação de Robinson"}
Dado $S$ finito de expressões simples, devolve um umg de $S$ sse $S$ é
unificável:

1. $k=0$, $\sigma_0=\iota$.
2. Se $S\sigma_k$ tem um só elemento, para: $\sigma_k$ é umg de $S$.
   Senão, calcula o conjunto das diferenças $D_k$ de $S\sigma_k$.
3. Se em $D_k$ há uma **variável** $v$ e um termo $t$ **onde $v$ não
   ocorre**, $\sigma_{k+1}=\sigma_k[t/v]$ (composição), $k\gets k+1$ e
   volta a 2. Senão, para: $S$ não é unificável.
:::

O passo 3 falha em dois casos: $D_k$ não tem variáveis (dois símbolos
diferentes, ex. $\{g(x),f(a)\}$), ou a única variável ocorre no outro
termo (*occurs check*, ex. $\{y,f(y)\}$: $y=f(y)$ não tem solução finita).
$\sigma_k[t/v]$ é uma **composição**, não só juntar o par: o $v$ que já
estava nos termos de $\sigma_k$ também passa a $t$.

::: {.exemplo title="--- Robinson: unificável (Aulas 18-19, slide 28)"}
$S=\{P(a,x,h(g(z))),P(z,h(y),h(y))\}$.

- $\sigma_0=\iota$. $D_0=\{a,z\}$: $z$ não ocorre em $a$,
  $\sigma_1=[a/z]$. $S\sigma_1=\{P(a,x,h(g(a))),P(a,h(y),h(y))\}$.
- $D_1=\{x,h(y)\}$: $\sigma_2=[a/z][h(y)/x]=[a/z,h(y)/x]$.
  $S\sigma_2=\{P(a,h(y),h(g(a))),P(a,h(y),h(y))\}$.
- $D_2=\{g(a),y\}$: $\sigma_3=[a/z,h(y)/x][g(a)/y]$. Composição: os
  termos passam a $a$ e $h(g(a))$, e junta-se $g(a)/y$:
  $\sigma_3=[a/z,h(g(a))/x,g(a)/y]$.
  $S\sigma_3=\{P(a,h(g(a)),h(g(a)))\}$.
- Um só elemento: $S$ é unificável e $\sigma_3$ é umg.
:::

::: {.exemplo title="--- Robinson: não unificável (Aulas 18-19, slides 27 e 29)"}
**(a)** $S=\{R(f(x),g(h(z)),a),R(y,g(f(u)),b),R(f(x),g(w),a)\}$.

- $\sigma_0=\iota$. $D_0=\{f(x),y\}$: $\sigma_1=[f(x)/y]$.
  $S\sigma_1=\{R(f(x),g(h(z)),a),R(f(x),g(f(u)),b),R(f(x),g(w),a)\}$.
- $D_1=\{h(z),f(u),w\}$: $w$ não ocorre em $h(z)$,
  $\sigma_2=[f(x)/y,h(z)/w]$.
  $S\sigma_2=\{R(f(x),g(h(z)),a),R(f(x),g(f(u)),b)\}$ (a 1.ª e a 3.ª
  ficaram iguais).
- $D_2=\{h(z),f(u)\}$: não há variável. **Não unificável.**

**(b)** $S=\{P(x,x),P(y,f(y))\}$.

- $D_0=\{x,y\}$: $\sigma_1=[y/x]$. $S\sigma_1=\{P(y,y),P(y,f(y))\}$.
- $D_1=\{y,f(y)\}$: $y$ ocorre em $f(y)$. **Não unificável.**
:::

::: {.pratica title="--- Robinson (logicprog.pdf, 5.6)"}
Indica, em cada iteração, $\sigma_i$, $D_i$ e $S\sigma_i$, e a resposta
(técnica: o algoritmo).

- **5.6 (a)** $S=\{P(f(a),g(x)),P(y,y)\}$
- **5.6 (d)** $S=\{R(f(x,g(u))),R(f(g(u),g(z)))\}$
- **5.6 (f)** $S=\{P(x,f(z)),P(f(z),y),P(y,z)\}$
- **5.6 (j)** $S=\{P(g(x),y),P(y,y),P(u,f(w))\}$

A (b) e a (c) são os exemplos acima; as outras são a mesma técnica.
:::

## Resolução com variáveis

Para **cláusulas fechadas**, a regra é a da proposicional (Aula 8), com
átomos fechados no papel das variáveis proposicionais:
$$\dfrac{C\cup\{l\}\qquad C'\cup\{\neg l\}}{C\cup C'}$$
Ex.: $\{P(f(a),g(c)),Q(a,c)\}$ e $\{\neg P(f(a),g(c)),Q(f(a),g(c))\}$
têm a resolvente $\{Q(a,c),Q(f(a),g(c))\}$.

Com variáveis, dois literais podem só ficar complementares depois de uma
substituição: $\{P(f(x),g(y)),Q(x,y)\}$ e
$\{\neg P(f(f(a)),g(z)),Q(f(a),g(z))\}$ resolvem-se com
$\sigma=[f(a)/x,y/z]$, que faz $P(f(x),g(y))\sigma=P(f(f(a)),g(z))\sigma$.

::: {.definicao title="--- Regra da resolução (geral)"}
Para um conjunto de literais $L$, $\tilde L$ é o conjunto dos
complementares ($\tilde l$ é $\neg l$, e o de $\neg l$ é $l$). Sejam $C_1$
e $C_2$ cláusulas **sem variáveis em comum**, $L_1\subseteq C_1$ e
$L_2\subseteq C_2$ tais que $L_1\cup\tilde L_2$ é unificável com umg
$\sigma$. A **resolvente** é
$$\mathrm{Res}(C_1,C_2)=(C_1\sigma\setminus L_1\sigma)\cup(C_2\sigma\setminus L_2\sigma).$$
:::

**Procedimento†.** (1) Renomeia as variáveis de uma das cláusulas para que
não partilhem nenhuma (cada cláusula tem o seu $\forall$, por isso os
nomes são locais). (2) Escolhe um literal positivo numa e um negativo com
o mesmo predicado na outra. (3) Unifica os dois átomos com Robinson. (4)
Aplica $\sigma$ às duas cláusulas, tira os dois literais e junta o resto.
Usar conjuntos $L_1$, $L_2$ com mais de um literal serve para casos como
$\{P(x),P(y)\}$ e $\{\neg P(u),\neg P(v)\}$: com $L_1=\{P(x),P(y)\}$ e
$L_2=\{\neg P(u),\neg P(v)\}$ obtém-se $\mathbf{F}$, que um literal de cada
vez nunca dá.

::: {.exemplo title="--- Resolvente com umg (Aulas 18-19, slide 30)"}
$C_1=\{P(f(x),g(y)),Q(x,y)\}$, $C_2=\{\neg P(f(f(a)),g(z)),Q(f(a),g(z))\}$
(não partilham variáveis). $L_1=\{P(f(x),g(y))\}$,
$L_2=\{\neg P(f(f(a)),g(z))\}$, $\tilde L_2=\{P(f(f(a)),g(z))\}$.

- Robinson: $D_0=\{x,f(a)\}$, $\sigma_1=[f(a)/x]$; $D_1=\{y,z\}$,
  $\sigma_2=[f(a)/x,y/z]$; um só elemento, $P(f(f(a)),g(y))$.
- $C_1\sigma=\{P(f(f(a)),g(y)),Q(f(a),y)\}$,
  $C_2\sigma=\{\neg P(f(f(a)),g(y)),Q(f(a),g(y))\}$.
- $\mathrm{Res}(C_1,C_2)=\{Q(f(a),y),Q(f(a),g(y))\}$.
:::

::: {.definicao title="--- Algoritmo de satisfazibilidade por resolução"}
Entrada: um conjunto $S$ de cláusulas. $S_0=S$. No passo
$i=1,2,\dots$ escolhe $C_1,C_2$ com resolvente $C=\mathrm{Res}(C_1,C_2)$.

- Se $C$ é a cláusula vazia $\mathbf{F}$: termina, $S$ é
  **insatisfazível**.
- Senão $S_{i+1}=S_i\cup\{C\}$. Se $S_{i+1}=S_i$ e já não há pares por
  resolver: termina, $S$ é **satisfazível**.

**Pode não terminar**: com símbolos funcionais há infinitas resolventes
possíveis ($P(x)$, $P(f(x))$, $P(f(f(x)))$, ...).
:::

::: {.exemplo title="--- Refutação com variáveis†"}
$S=\{\{P(a)\},\{\neg P(x),Q(f(x))\},\{\neg Q(x)\}\}$ (cláusulas 1--3).

- 4: de 1 e 2, umg de $\{P(a),P(x)\}$ é $[a/x]$: $\{Q(f(a))\}$.
- A cláusula 3 usa o nome $x$; renomeia-se para $\{\neg Q(y)\}$.
- 5: de 4 e 3, umg de $\{Q(f(a)),Q(y)\}$ é $[f(a)/y]$: $\mathbf{F}$.

$S$ é insatisfazível.
:::

::: {.pratica title="--- Resolução (logicprog.pdf, 5.11; Aulas 18-19, slide 30)"}
Técnica: a regra geral (unificar, aplicar, juntar).

- **5.11** Refuta, por resolução,
  $\{\{a,\neg b\},\{b,\neg c\},\{b,\neg d\},\{c,\neg e\},\{d,\neg e\},\{d\},\{e\},\{\neg a\}\}$.
- **Aulas 18--19, slide 30** Calcula todas as resolventes de
  $\{P(x),Q(x)\}$ e $\{\neg P(f(y)),\neg Q(y)\}$ com $L_1$, $L_2$ de um só
  literal. Alguma é $\mathbf{F}$?
:::

# Aulas 20--21 --- Programação lógica: cláusulas de Horn e resolução SLD

A resolução geral (Aulas 18--19) deixa escolher quaisquer duas cláusulas e
qualquer número de literais. Se as cláusulas tiverem no máximo um literal
positivo, basta uma procura muito mais dirigida, a **resolução SLD**, que é
a que o Prolog executa.

## Cláusulas de Horn

Na proposicional já apareceram as fórmulas de Horn (Aula 3): uma FNC em que
cada cláusula tem **no máximo um literal positivo**, ou seja, é uma
implicação $(p_1\land\dots\land p_n)\to p$, um objetivo
$(p_1\land\dots\land p_n)\to\mathbf{F}$ ou um facto $\mathbf{V}\to p$. Em
1.ª ordem a ideia é a mesma, com átomos e $\forall$.

::: {.definicao title="--- Cláusula de Horn"}
Uma cláusula é **de Horn** se tem no máximo um literal positivo.

- **Positiva** (um positivo):
  $\forall x_1\dots\forall x_s\,(\alpha\lor\neg\beta_1\lor\dots\lor\neg\beta_n)$,
  escrita $\alpha\leftarrow\beta_1,\dots,\beta_n$. $\alpha$ é a **cabeça** e
  $\beta_1,\dots,\beta_n$ o **corpo**. Com corpo vazio ($\alpha\leftarrow$)
  diz-se **unitária** (um facto).
- **Negativa** ou **objetivo** (nenhum positivo):
  $\forall x_1\dots\forall x_s\,(\neg\beta_1\lor\dots\lor\neg\beta_n)$, que é
  $\neg\exists x_1\dots\exists x_s\,(\beta_1\land\dots\land\beta_n)$,
  escrita $\leftarrow\beta_1,\dots,\beta_n$.
- A **cláusula vazia**, $\varepsilon$ ou $[\,]$, não tem cabeça nem corpo: é
  a contradição $\mathbf{F}$.
:::

::: {.exemplo title="--- É de Horn? (Aulas 20-21, slide 5)"}
Passa-se a notação clausal: positivos à esquerda, negados à direita.

| Fórmula (todas fechadas com $\forall x\forall y\forall z$) | Notação clausal | Tipo |
|:--------------|:------------|:---------|
| $P(x,z)\lor Q(x,y)\lor\neg Q(x,z)$ | $P(x,z),Q(x,y)\leftarrow Q(x,z)$ | não é de Horn |
| $P(x,z)\lor\neg Q(x,y)\lor\neg Q(x,z)$ | $P(x,z)\leftarrow Q(x,y),Q(x,z)$ | positiva |
| $P(x,z)$ | $P(x,z)\leftarrow$ | unitária |
| $\neg P(x,z)\lor\neg Q(x,y)$ | $\leftarrow P(x,z),Q(x,y)$ | objetivo |
:::

::: {.pratica title="--- Cláusulas de Horn (logicprog.pdf, 5.12)"}
Verdadeiro ou falso, com justificação (linguagem de 1.ª ordem). Falso:
um contraexemplo. Verdadeiro sobre satisfazibilidade: constrói uma
estrutura.

- **5.12 (1)** Para toda a proposição $\phi$ há um conjunto finito $\Phi$ de
  fórmulas de Horn universais fechadas com $\Phi\models\phi$ e
  $\phi\models\psi$ para cada $\psi\in\Phi$.
- **5.12 (2)** Uma fórmula de Horn é positiva ou negativa.
- **5.12 (3)** Todo o conjunto de fórmulas de Horn positivas é
  satisfazível.
- **5.12 (4)** Todo o conjunto de fórmulas de Horn negativas é
  satisfazível.
- **5.12 (5)** Todo o conjunto de fórmulas de Horn é satisfazível.
:::

## Programas definidos

::: {.definicao title="--- Programa definido"}
Um **programa definido** é um conjunto **finito** de cláusulas de Horn
**positivas** (factos e regras). As cláusulas cuja cabeça usa o predicado
$P$ formam a **definição** de $P$. A pergunta que se faz ao programa é um
**objetivo** $G$ (cláusula negativa).
:::

Executar o programa $P$ com o objetivo $G=\;\leftarrow\beta_1,\dots,\beta_n$,
de variáveis $y_1,\dots,y_r$, é perguntar se há valores que tornam os
$\beta_i$ verdadeiros.

::: {.definicao title="--- Proposição (porquê refutar)"}
$P\models\exists y_1\dots\exists y_r\,(\beta_1\land\dots\land\beta_n)$
**sse** $P\cup\{G\}$ é insatisfazível.
:::

**Prova.** $G$ é
$\forall y_1\dots\forall y_r(\neg\beta_1\lor\dots\lor\neg\beta_n)$, que é
equivalente a
$\neg\exists y_1\dots\exists y_r(\beta_1\land\dots\land\beta_n)$. E
$P\models\phi$ sse $P\cup\{\neg\phi\}$ é insatisfazível.

Por isso basta procurar uma **refutação**, $P\cup\{G\}\vdash\mathbf{F}$. A
substituição $\theta$ que a refutação constrói é a resposta:
$P\models(\beta_1\land\dots\land\beta_n)\theta$.

::: {.exemplo title="--- O programa slowsort (Aulas 20-21, slides 6 a 8)"}
Linguagem sem igualdade com $\mathcal{F}_0=\{0,nil\}$,
$\mathcal{F}_1=\{s\}$, $\mathcal{F}_2=\{cons\}$,
$\mathcal{R}_1=\{sorted\}$, $\mathcal{R}_2=\{slowsort,perm,less\_eq\}$,
$\mathcal{R}_3=\{delete\}$. O inteiro $n$ é o termo $s(\dots s(0)\dots)$ com
$n$ símbolos $s$; a lista é $nil$ ou $cons(\text{cabeça},\text{cauda})$, e
$[2,1,3]$ é $cons(s(s(0)),cons(s(0),cons(s(s(s(0))),nil)))$.

```
slowsort(x, y) <- perm(x, y), sorted(y)
sorted(nil) <-
sorted(cons(x, nil)) <-
sorted(cons(x, cons(y, z))) <- less_eq(x, y), sorted(cons(y, z))
perm(nil, nil) <-
perm(cons(x, y), cons(u, v)) <- delete(u, cons(x, y), z), perm(z, v)
delete(x, cons(x, y), y) <-
delete(x, cons(y, z), cons(y, w)) <- delete(x, z, w)
less_eq(0, x) <-
less_eq(s(x), s(y)) <- less_eq(x, y)
```

Lê-se: ordenar $x$ é encontrar uma permutação $y$ de $x$ que esteja
ordenada. `delete(u, l, z)` diz que $z$ é a lista $l$ sem uma ocorrência de
$u$; assim, uma permutação começa por um elemento $u$ tirado da lista e
continua com uma permutação do resto. O objetivo
$\leftarrow slowsort([2,1,3],y)$ devolve em $y$ a lista $[1,2,3]$.
:::

::: {.pratica title="--- Programas como fórmulas (logicprog.pdf, 5.9)"}
Técnica: repor os $\forall$ e trocar $\leftarrow$ por $\to$ (corpo $\to$
cabeça).

- **5.9** Escreve sem notação clausal o programa $S(f(x))\leftarrow
  S(x),R(y)$; $R(b)\leftarrow$; $R(f(x))\leftarrow R(x)$.
:::

## Resolução SLD

**SLD** (*Selective Linear resolution for Definite clauses*): parte-se do
objetivo e, em cada passo, resolve-se **o objetivo atual** com **uma
cláusula do programa**. O resultado é outro objetivo.

::: {.definicao title="--- Passo de resolução SLD"}
Seja $P$ um programa, $R$ uma **regra de computação** (escolhe o literal do
objetivo) e
$G_i=\;\leftarrow\beta_1,\dots,\beta_i,\beta_{i+1},\dots,\beta_n$.
Escolhe-se $\beta_i$ por $R$ e uma cláusula
$C_i=\alpha\leftarrow\alpha_1,\dots,\alpha_k$ de $P$, **com variáveis
novas**, tal que $\alpha$ e $\beta_i$ têm umg $\theta_i$
($\alpha\theta_i=\beta_i\theta_i$). Então
$$G_{i+1}=\;\leftarrow(\beta_1,\dots,\beta_{i-1},\ \alpha_1,\dots,\alpha_k,\ \beta_{i+1},\dots,\beta_n)\,\theta_i.$$

Uma **derivação SLD** é a sequência $G_0=G,G_1,G_2,\dots$ Uma **refutação
SLD** é uma derivação que chega a $\varepsilon$; se $G_n=\varepsilon$, tem
**comprimento** $n$.
:::

Há duas escolhas em cada passo: a **regra de computação** diz que literal
se resolve (o Prolog toma o mais à esquerda) e a **estratégia de pesquisa**
diz que cláusula se tenta primeiro (o Prolog segue a ordem do programa e
volta atrás quando falha).

**Procedimento para escrever uma refutação†.**

1. Escreve $G_0$, o objetivo dado.
2. Escolhe o literal (o mais à esquerda, se não disserem outra coisa).
3. Escolhe uma cláusula cuja cabeça tenha o mesmo predicado. Copia-a com
   variáveis novas: índice 1 no passo 1, índice 2 no passo 2, etc.
4. Unifica o literal com a cabeça (Robinson) e escreve $\theta_i$. Se não
   unifica, tenta outra cláusula.
5. No objetivo, **troca** o literal pelo corpo da cláusula (um facto tem
   corpo vazio: o literal desaparece) e aplica $\theta_i$ a **todo** o
   objetivo.
6. Repete até $\varepsilon$. Se não houver cláusula, volta à última escolha.
7. Resposta: compõe $\theta_1\theta_2\dots\theta_n$ e fica só com as
   variáveis de $G_0$ (Aulas 22--23).

::: {.exemplo title="--- Refutação de Max (Aulas 20-21, slide 16)"}
$P$: (1) $Max(x,y,x)\leftarrow Leq(y,x)$; (2) $Max(x,y,y)\leftarrow
Leq(x,y)$; (3) $Leq(0,x)\leftarrow$; (4) $Leq(s(x),s(y))\leftarrow
Leq(x,y)$. Objetivo $G_0=\;\leftarrow Max(s(0),x,s(s(0)))$.

**Passo 1.** Cláusula (2), renomeada $Max(x_1,y_1,y_1)\leftarrow
Leq(x_1,y_1)$. Unificar com $Max(s(0),x,s(s(0)))$: $x_1=s(0)$, $x=y_1$,
$y_1=s(s(0))$, logo $\theta_1=[s(0)/x_1,s(s(0))/x,s(s(0))/y_1]$.
$G_1=\;\leftarrow Leq(s(0),s(s(0)))$.

**Passo 2.** Cláusula (4): $Leq(s(x_2),s(y_2))\leftarrow Leq(x_2,y_2)$,
$\theta_2=[0/x_2,s(0)/y_2]$. $G_2=\;\leftarrow Leq(0,s(0))$.

**Passo 3.** Cláusula (3): $Leq(0,x_3)\leftarrow$,
$\theta_3=[s(0)/x_3]$. $G_3=\varepsilon$.

É uma refutação de comprimento 3, e a resposta é $x=s(s(0))$. A cláusula
(1) no passo 1 pedia $x_1=s(0)$ e $x_1=s(s(0))$ ao mesmo tempo: não
unifica.
:::

::: {.exemplo title="--- Refutação com dois literais (Aulas 20-21, slides 11 e 12)"}
$P$: (1) $q(x,y)\leftarrow p(x,y)$; (2) $q(x,y)\leftarrow p(x,z),p(z,y)$;
(3) $p(b,a)\leftarrow$; (4) $p(c,a)\leftarrow$; (5) $p(d,b)\leftarrow$;
(6) $p(e,b)\leftarrow$. Objetivo $\leftarrow q(y,b),q(b,z)$.

| $i$ | Literal e cláusula | $\theta_i$ | $G_i$ |
|:-:|:----------------|:------------|:-------------|
| 1 | $q(y,b)$ com (1): $q(x_1,y_1)\leftarrow p(x_1,y_1)$ | $[y/x_1,b/y_1]$ | $\leftarrow p(y,b),q(b,z)$ |
| 2 | $p(y,b)$ com (5): $p(d,b)\leftarrow$ | $[d/y]$ | $\leftarrow q(b,z)$ |
| 3 | $q(b,z)$ com (1): $q(x_2,y_2)\leftarrow p(x_2,y_2)$ | $[b/x_2,z/y_2]$ | $\leftarrow p(b,z)$ |
| 4 | $p(b,z)$ com (3): $p(b,a)\leftarrow$ | $[a/z]$ | $\varepsilon$ |

A resposta é $[d/y,a/z]$: $P\models q(d,b)\land q(b,a)$, e portanto
$P\models\exists y\exists z\,(q(y,b)\land q(b,z))$.
:::

::: {.pratica title="--- Refutação SLD (logicprog.pdf, 5.10, 5.15 e 5.16)"}
Técnica: o procedimento acima; na 5.10, as fórmulas de 5.9 e dedução
natural. Em cada passo escreve a cláusula renomeada, $\theta_i$ e $G_i$.

- **5.10 (a)** $P$: $P(a)\leftarrow P(x),Q(x)$; $P(f(x))\leftarrow P(x)$;
  $Q(a)\leftarrow$; $Q(f(x))\leftarrow Q(x)$. $G=\;\leftarrow Q(f(f(a)))$.
  Escreve $P$ e $G$ sem notação clausal e mostra
  $P\cup\{G\}\vdash\mathbf{F}$ em dedução natural.
- **5.15** $G=\;\leftarrow P(x,x)$; $P$: $P(a,b)\leftarrow$;
  $P(x,z)\leftarrow P(x,y),P(y,z)$; $P(x,y)\leftarrow P(y,x)$. Refutação e
  resposta. Pista: começa pela transitividade.
- **5.16 (a)** $Add(x,0,x)\leftarrow$; $Add(x,s(y),s(z))\leftarrow
  Add(x,y,z)$; $G=\;\leftarrow Add(s(0),x,s(s(y)))$.
- **5.16 (b)** $Length(nil,0)\leftarrow$;
  $Length(cons(x,y),s(z))\leftarrow Length(y,z)$;
  $G=\;\leftarrow Length(x,s(s(y)))$.
- **5.16 (f)** $P(s(x),y)\leftarrow I(y,z),P(x,z)$; $P(nil,y)\leftarrow
  Fi(y)$; $I(a,b)\leftarrow$; $I(b,c)\leftarrow$; $I(c,b)\leftarrow$;
  $Fi(b)\leftarrow$; $G=\;\leftarrow P(s(x),a)$.

As outras alíneas da 5.10 e da 5.16 são a mesma técnica.
:::

## Árvore SLD

::: {.definicao title="--- Árvore SLD"}
Dados $P$, a regra de computação e $G$, a **árvore SLD** junta todas as
derivações: a raiz é $G$; cada nó é um objetivo $G_i$ e tem **um filho por
cada cláusula** cuja cabeça unifica com o literal escolhido. Uma folha
$\varepsilon$ é um **nó de sucesso** (dá uma solução); qualquer outra folha
é uma **falha**. Cada ramo é de sucesso, de falha ou **infinito** (uma
derivação que nunca acaba).
:::

Para a desenhar, em cada nó percorre **todas** as cláusulas pela ordem do
programa, mesmo depois de já teres um sucesso.

::: {.exemplo title="--- Árvore SLD completa (Aulas 20-21, slide 19)"}
Programa (1)--(6) do exemplo anterior, objetivo $\leftarrow
q(y,b),q(b,z)$, literal mais à esquerda. Nos ramos está o número da
cláusula e o que ela fixa.

::: center
![](figuras/sld_arvore_q.pdf){width=92%}
:::

- Há **dois ramos de sucesso**, $[d/y,a/z]$ e $[e/y,a/z]$, e todos os
  outros falham. Não há ramos infinitos.
- Na raiz, a cláusula (1) dá $p(y,b)$, que só unifica com (5) e (6).
- A cláusula (2) na raiz dá $p(y,w)$: os factos fixam $w=a$ (com (3), (4))
  ou $w=b$ (com (5), (6)), e depois $p(w,b)$ não unifica com nada.
:::

::: {.pratica title="--- Árvore SLD (logicprog.pdf, 5.14 e 5.16)"}
Técnica: um filho por cláusula que unifica; marca sucessos, falhas e ramos
infinitos.

- **5.14** $Max(x,y,x)\leftarrow Leq(y,x)$; $Max(y,x,x)\leftarrow Leq(y,x)$;
  $Leq(0,x)\leftarrow$; $Leq(s(x),s(y))\leftarrow Leq(x,y)$. Verifica se
  $P\models\exists x\,Max(s(x),x,s(x))$. Pista: olha para o *occurs check*.
- **5.16 (d)** Desenha a árvore SLD de
  $\leftarrow Member(x,cons(y,cons(x,z)))$ no programa
  $Member(x,cons(x,y))\leftarrow$;
  $Member(x,cons(y,z))\leftarrow Member(x,z)$.
:::

# Aulas 22--23 --- Programação lógica: modelos de Herbrand, correção e completude da SLD

Falta justificar que refutar por SLD responde mesmo à pergunta
$P\models\exists\dots$. Para mostrar que um conjunto de fórmulas é
insatisfazível há que ver que **nenhuma** estrutura é modelo. Com cláusulas
basta olhar para um tipo de estruturas, as **de Herbrand**, feitas só com os
termos da linguagem; com cláusulas de Horn basta **uma** delas, o modelo
mínimo. Nestas aulas a linguagem é **sem igualdade**†.

## Estruturas de Herbrand

::: {.definicao title="--- Estrutura de Herbrand"}
$\mathcal{A}=(A,\cdot^{\mathcal{A}})$ é uma **estrutura de Herbrand** de
$\mathcal{L}$ se:

- $A=T_0$, o conjunto dos termos fechados de $\mathcal{L}$;
- $c^{\mathcal{A}}=c$, para cada constante $c$;
- $f^{\mathcal{A}}(t_1,\dots,t_n)=f(t_1,\dots,t_n)$, para cada $f$ de
  aridade $n>0$.

Cada termo vale ele próprio. Todas as estruturas de Herbrand têm o mesmo
domínio e as mesmas funções: só diferem nos **predicados**. Se
$\mathcal{L}$ não tem constantes, junta-se uma, $c$.
:::

::: {.exemplo title="--- Universos de Herbrand (Aulas 22-23, slides 5 e 6)"}
- Linguagem do slowsort: $A=\{0,nil,s(0),s(nil),cons(0,0),cons(0,nil),$
  $cons(nil,0),\dots\}$, com $s^{\mathcal{A}}(0)=s(0)$. Há termos sem
  sentido para o programa, como $s(nil)$: o domínio tem todos os termos.
- $\mathcal{F}_1=\{f,g\}$, sem constantes: junta-se $c$ e
  $A=\{c,f(c),g(c),f(f(c)),f(g(c)),g(f(c)),g(g(c)),\dots\}$.
:::

::: {.definicao title="--- Satisfação de uma cláusula"}
Seja $\phi=\alpha_1,\dots,\alpha_k\leftarrow\beta_1,\dots,\beta_n$ com
variáveis $x_1,\dots,x_s$. $\mathcal{A}\models\phi$ sse para todos
$a_1,\dots,a_s\in A$ há um literal
$\lambda\in\{\alpha_1,\dots,\alpha_k,\neg\beta_1,\dots,\neg\beta_n\}$ com
$\mathcal{A}\models_s\lambda$, onde $s(x_i)=a_i$.
:::

Numa estrutura de Herbrand os $a_i$ são termos fechados: satisfazer uma
cláusula é satisfazer **todas as suas instâncias fechadas**.

::: {.definicao title="--- Teorema de Herbrand"}
Um conjunto de cláusulas $\Phi$ é satisfazível **sse** tem um modelo de
Herbrand. (Em particular vale para cláusulas de Horn.)
:::

**Prova.** ($\Leftarrow$) Um modelo de Herbrand é um modelo.
($\Rightarrow$) Seja $\mathcal{A}\models\Phi$. Define-se a estrutura de
Herbrand $\mathcal{A}_H$ com
$$R^{\mathcal{A}_H}=\{(t_1,\dots,t_n)\in T_0^n\mid(t_1^{\mathcal{A}},\dots,t_n^{\mathcal{A}})\in R^{\mathcal{A}}\}.$$
Seja $\forall(\lambda_1\lor\dots\lor\lambda_m)\in\Phi$ e $s_H$ uma
interpretação em $\mathcal{A}_H$. Toma-se $s(x)=t^{\mathcal{A}}$ quando
$s_H(x)=t$. Como $\mathcal{A}$ é modelo, há $k$ com
$\mathcal{A}\models_s\lambda_k$; por construção,
$\mathcal{A}\models_s\lambda_i$ sse $\mathcal{A}_H\models_{s_H}\lambda_i$,
logo $\mathcal{A}_H\models_{s_H}\lambda_k$.

Só vale para cláusulas. $\{P(c),\exists x\,\neg P(x)\}$, com
$\mathcal{F}_0=\{c\}$, é satisfazível (domínio $\{0,1\}$, $c^{\mathcal{A}}=0$,
$P^{\mathcal{A}}=\{0\}$), mas $T_0=\{c\}$ e as duas únicas estruturas de
Herbrand, $P=\emptyset$ e $P=\{c\}$, não são modelos.

::: {.definicao title="--- Universo, base e interpretação de um programa"}
Seja $P$ um programa definido.

- $\mathcal{L}_P$: a linguagem dos símbolos não lógicos de $P$ (mais uma
  constante $c$, se não houver nenhuma).
- **Universo de Herbrand** $U_P$: os termos fechados de $\mathcal{L}_P$.
- **Base de Herbrand** $B_P$: os átomos fechados de $\mathcal{L}_P$.
- Uma estrutura de Herbrand $\mathcal{A}$ identifica-se com o conjunto
  $I_{\mathcal{A}}\subseteq B_P$ dos átomos verdadeiros:
  $R(t_1,\dots,t_n)\in I_{\mathcal{A}}$ sse
  $(t_1,\dots,t_n)\in R^{\mathcal{A}}$.
:::

::: {.exemplo title="--- Universo, base e uma estrutura (Aulas 22-23, slide 14)"}
$P$: $p(x)\leftarrow q(f(x),g(x))$; $r(x)\leftarrow$. Não há constantes:
junta-se $c$.

- $U_P=\{c,f(c),g(c),f(f(c)),f(g(c)),g(f(c)),g(g(c)),\dots\}$.
- $B_P=\{p(c),r(c),q(c,c),p(f(c)),p(g(c)),q(f(c),c),\dots\}$.
- Seja $p^{\mathcal{A}}=r^{\mathcal{A}}=\{c,f(c),g(c)\}$ e
  $q^{\mathcal{A}}=\emptyset$:
  $I_{\mathcal{A}}=\{p(c),p(f(c)),p(g(c)),r(c),r(f(c)),r(g(c))\}$.
  $\mathcal{A}\not\models P$: a cláusula $r(x)\leftarrow$ pede $r(t)$ para
  todo $t\in U_P$, e $r(f(f(c)))$ falha.
:::

::: {.pratica title="--- Universo e base de Herbrand (programa da 5.10 a)"}
Técnica: termos fechados; átomos fechados.

- **A22.U** Para $P$: $P(a)\leftarrow P(x),Q(x)$; $P(f(x))\leftarrow P(x)$;
  $Q(a)\leftarrow$; $Q(f(x))\leftarrow Q(x)$, dá $U_P$ e $B_P$. A estrutura
  com $I=\{Q(a)\}$ é modelo de $P$?
:::

## Modelo mínimo de Herbrand

::: {.definicao title="--- Modelo mínimo"}
Dado um conjunto $\Phi$ de cláusulas de Horn, o **modelo mínimo de
Herbrand** $\mathcal{A}_\Phi$ é a estrutura de Herbrand com
$$R^{\mathcal{A}_\Phi}=\{(t_1,\dots,t_n)\in T_0^n\mid\Phi\vdash R(t_1,\dots,t_n)\}.$$

**Teorema.** Se $\Phi$ é satisfazível, então $\mathcal{A}_\Phi\models\Phi$
e, para qualquer modelo de Herbrand $\mathcal{A}_H$ de $\Phi$ e qualquer
$R$, $R^{\mathcal{A}_\Phi}\subseteq R^{\mathcal{A}_H}$.
:::

Ou seja: é verdadeiro no modelo mínimo **só o que se é obrigado a aceitar**.
A inclusão vem da correção: se $\Phi\vdash R(\bar t)$, então $R(\bar t)$ é
verdadeiro em todos os modelos.

::: {.definicao title="--- Teorema (perguntas existenciais)"}
Sejam $\Phi$ um conjunto de cláusulas de Horn e $\alpha_0,\dots,\alpha_l$
átomos, com $\exists x_1\dots\exists x_n(\alpha_0\land\dots\land\alpha_l)$
fechada. São equivalentes:

1. $\Phi\vdash\exists x_1\dots\exists x_n\,(\alpha_0\land\dots\land\alpha_l)$;
2. $\mathcal{A}_\Phi\models\exists x_1\dots\exists x_n\,(\alpha_0\land\dots\land\alpha_l)$;
3. há $t_1,\dots,t_n\in T_0$ com
   $\Phi\vdash(\alpha_0\land\dots\land\alpha_l)[t_1/x_1,\dots,t_n/x_n]$.
:::

**Prova.** ($1\Rightarrow2$) Correção da lógica de 1.ª ordem. ($2\Rightarrow3$)
Há $s$ com $s(x_i)=t_i\in T_0$ e $\mathcal{A}_\Phi\models_s\alpha_j$ para
todo $j$. Pela definição de $\mathcal{A}_\Phi$,
$\Phi\vdash\alpha_j[\bar t/\bar x]$ para todo $j$; com $\land$I ($l$ vezes)
sai (3). ($3\Rightarrow1$) $\exists$I, $n$ vezes.

Consequência: $P\cup\{G\}$ é insatisfazível **sse** $G$ é falso no modelo
mínimo de $P$. Para mostrar que $P\cup\{G\}$ é **satisfazível**, basta dar o
modelo mínimo e ver que lá $G$ é verdadeiro.

::: {.pratica title="--- Modelo mínimo (logicprog.pdf, 5.13)"}
Técnica: calcular os átomos que são consequência de $P$ e ver se o do
objetivo está lá.

- **5.13 (a)** $P$: $P(a)\leftarrow P(x),Q(x)$; $P(f(x))\leftarrow P(x)$;
  $Q(b)\leftarrow$; $Q(f(x))\leftarrow Q(x)$; $G=\;\leftarrow Q(f(f(a)))$.
  Mostra que $P\cup\{G\}$ é satisfazível.
:::

## Operador TP

O operador $T_P$ calcula o modelo mínimo por etapas: começa sem nada e
junta, de cada vez, as cabeças das regras cujo corpo já se tem.

::: {.definicao title="--- Operador de consequência imediata"}
Para um programa definido $P$ e $I\subseteq B_P$:
$$T_P(I)=\{\alpha\in B_P\mid\alpha\leftarrow\beta_1,\dots,\beta_n\text{ é instância fechada de uma cláusula de }P\text{ e }\{\beta_1,\dots,\beta_n\}\subseteq I\}.$$
$T_P\uparrow 0=\emptyset$; $T_P\uparrow n=T_P(T_P\uparrow(n-1))$;
$T_P\uparrow\omega=\bigcup_{n\in\mathbb{N}}T_P\uparrow n$. Em particular,
$T_P\uparrow 1=T_P(\emptyset)$ são as instâncias fechadas dos factos.
:::

**Procedimento†.** Para cada etapa, percorre **todas** as cláusulas. Num
facto, entram todas as suas instâncias fechadas. Numa regra, procura
valores das variáveis que ponham **todo** o corpo no conjunto da etapa
anterior, e junta a cabeça. Para quando duas etapas seguidas forem iguais.

::: {.exemplo title="--- Uma aplicação de TP (Aulas 22-23, slide 16)"}
$P$: (1) $S(f(x))\leftarrow P(x,y),Q(y)$; (2) $P(a,g(a))\leftarrow$;
(3) $P(b,g(b))\leftarrow$; (4) $P(g(x),x)\leftarrow Q(x)$;
(5) $Q(a)\leftarrow$; (6) $Q(c)\leftarrow$. $I=\{P(a,b),Q(b)\}$.

- (1): $P(x,y),Q(y)\in I$ com $x=a$, $y=b$: entra $S(f(a))$.
- (4): $Q(x)\in I$ com $x=b$: entra $P(g(b),b)$.
- Factos (2), (3), (5), (6): entram sempre.

$T_P(I)=\{S(f(a)),P(g(b),b),P(a,g(a)),P(b,g(b)),Q(a),Q(c)\}$. Os átomos de
$I$ não passam: só entra o que uma cláusula produz.
:::

::: {.exemplo title="--- TP até ao ponto fixo (Aulas 22-23, slide 17)"}
O mesmo programa. $F=\{Q(a),Q(c),P(a,g(a)),P(b,g(b))\}$.

- $T_P\uparrow0=\emptyset$.
- $T_P\uparrow1=F$ (só os factos).
- $T_P\uparrow2=F\cup\{P(g(a),a),P(g(c),c)\}$ (regra 4 com $Q(a)$, $Q(c)$).
  A regra 1 ainda não dá nada: pedia $Q(g(a))$ ou $Q(g(b))$.
- $T_P\uparrow3=T_P\uparrow2\cup\{S(f(g(a))),S(f(g(c)))\}$ (regra 1 com
  $P(g(a),a),Q(a)$ e $P(g(c),c),Q(c)$).
- $T_P\uparrow4=T_P\uparrow3$: ponto fixo, e
  $T_P\uparrow\omega=T_P\uparrow3$.
:::

::: {.exemplo title="--- TP sem ponto fixo finito (Aulas 22-23, slide 18)"}
$Double(0,0)\leftarrow$; $Double(s(x),s(s(y)))\leftarrow Double(x,y)$.

- $T_P\uparrow1=\{Double(0,0)\}$.
- $T_P\uparrow2=\{Double(0,0),Double(s(0),s(s(0)))\}$.
- $T_P\uparrow3$ junta $Double(s(s(0)),s(s(s(s(0)))))$.

Cada etapa acrescenta um átomo novo, para sempre:
$T_P\uparrow\omega=\{Double(s^n(0),s^{2n}(0))\mid n\ge0\}$, onde $s^n(0)$
tem $n$ símbolos $s$.
:::

::: {.definicao title="--- Propriedades de TP"}
1. $T_P\uparrow k\subseteq T_P\uparrow(k+1)$, para $k\ge0$.
2. $T_P(T_P\uparrow\omega)=T_P\uparrow\omega$: é um **ponto fixo**.
3. Uma estrutura de Herbrand $\mathcal{A}$ é modelo de $P$ **sse**
   $T_P(I_{\mathcal{A}})\subseteq I_{\mathcal{A}}$.
4. $M_P=T_P\uparrow\omega$, onde $M_P=I_{\mathcal{A}_P}$ são os átomos
   verdadeiros no modelo mínimo.
:::

**Prova de 3.** $\mathcal{A}\models P$ sse, para cada instância fechada
$\alpha\leftarrow\beta_1,\dots,\beta_n$, se
$\beta_1,\dots,\beta_n\in I_{\mathcal{A}}$ então
$\alpha\in I_{\mathcal{A}}$; isto é, sse tudo o que está em
$T_P(I_{\mathcal{A}})$ está em $I_{\mathcal{A}}$.

**Prova de 4.** ($\subseteq$) Por 2 e 3, $T_P\uparrow\omega$ é um modelo de
$P$, e $M_P$ está contido em todos. ($\supseteq$) Por indução em $n$, cada
$\alpha\in T_P\uparrow n$ é consequência de $P$ (a cabeça sai de uma
instância da cláusula e dos átomos do corpo, já consequências).

::: {.pratica title="--- Operador TP (programa da 5.10 a)"}
Técnica: o procedimento, etapa a etapa.

- **A22.T** Para o programa da 5.10 (a), calcula $T_P\uparrow n$ para
  $n=0,\dots,3$, diz o que é $M_P$ e usa-o para decidir se
  $P\models Q(f(f(a)))$.
:::

## Resposta correta e resposta calculada

::: {.definicao title="--- Respostas"}
Seja $G=\;\leftarrow\beta_1,\dots,\beta_k$ ($k\ge1$).

- Uma **resposta** para $P\cup\{G\}$ é uma substituição $\theta$ das
  variáveis de $G$.
- $\theta$ é **correta** se
  $P\models\forall x_1\dots\forall x_s\,((\beta_1\land\dots\land\beta_k)\theta)$,
  com $x_1,\dots,x_s$ as variáveis que restam depois de aplicar $\theta$.
  É o mesmo que $P\cup\{\neg\forall x_1\dots\forall x_s((\beta_1\land\dots\land\beta_k)\theta)\}$
  ser insatisfazível.
- A resposta **calculada** por uma refutação SLD com umg
  $\theta_1,\dots,\theta_n$ é a composição $\theta_1\theta_2\dots\theta_n$
  **restringida às variáveis de $G$**.
:::

A correta é uma noção **semântica**; a calculada é o que o algoritmo
devolve.

::: {.exemplo title="--- Correta ou não (Aulas 22-23, slide 21)"}
Programa $Double$, objetivo $\leftarrow Double(x,s(y))$.

- $[s(0)/x]$ é uma resposta, mas **não** correta: pede
  $\forall y\,Double(s(0),s(y))$, falso para $y=0$.
- $[s(0)/x,s(0)/y]$ é **correta**: $Double(s(0),s(s(0)))$ está em $M_P$.
- $[s(z)/x,s(z)/y]$ **não** é correta: pede
  $\forall z\,Double(s(z),s(s(z)))$, que falha com $z=s(0)$.
:::

::: {.exemplo title="--- Resposta calculada (Aulas 22-23, slide 25)"}
Na refutação de Max (Aulas 20--21):
$\theta_1=[s(0)/x_1,s(s(0))/x,s(s(0))/y_1]$, $\theta_2=[0/x_2,s(0)/y_2]$,
$\theta_3=[s(0)/x_3]$.

- $\theta_1\theta_2$: os termos de $\theta_1$ são fechados, não mudam;
  juntam-se os pares de $\theta_2$:
  $[s(0)/x_1,s(s(0))/x,s(s(0))/y_1,0/x_2,s(0)/y_2]$.
- $(\theta_1\theta_2)\theta_3$: junta-se $s(0)/x_3$.
- Restringir a $\{x\}$, a única variável de $G$: $\theta=[s(s(0))/x]$.
:::

::: {.definicao title="--- Teorema (respostas fechadas e modelo mínimo)"}
Se $(\beta_1\land\dots\land\beta_k)\theta$ é **fechada**, são equivalentes:

1. $\theta$ é uma resposta correta;
2. $\mathcal{A}\models(\beta_1\land\dots\land\beta_k)\theta$ para todo o
   modelo de Herbrand $\mathcal{A}$ de $P$;
3. $\mathcal{A}_P\models(\beta_1\land\dots\land\beta_k)\theta$.
:::

**Prova.** $1\Rightarrow2$ é a definição de $\models$; $2\Rightarrow3$ porque
$\mathcal{A}_P$ é um modelo de Herbrand. $3\Rightarrow1$: o que é verdadeiro
no mínimo é verdadeiro em todos os modelos de Herbrand; logo
$P\cup\{\neg(\beta_1\land\dots\land\beta_k)\theta\}$ não tem modelos de
Herbrand e, como $\neg(\beta_1\land\dots\land\beta_k)\theta$ é uma cláusula,
pelo teorema de Herbrand é insatisfazível.

Na prática: para uma $\theta$ fechada, basta ver se os átomos de
$G\theta$ estão em $T_P\uparrow\omega$.

::: {.pratica title="--- Respostas (programa Add, 5.16 a)"}
Técnica: as definições; para respostas com variáveis, a definição com
$\forall$.

- **A22.R** $Add(x,0,x)\leftarrow$; $Add(x,s(y),s(z))\leftarrow Add(x,y,z)$;
  $G=\;\leftarrow Add(x,0,z)$. (i) Que resposta calcula a SLD?
  (ii) $\theta=[s(0)/x,s(0)/z]$ é correta? (iii) Encontra $\gamma$ com
  $\theta=\sigma\gamma$, sendo $\sigma$ a calculada. (iv)
  $[s(0)/x]$ é correta?
:::

## Correção e completude da resolução SLD

::: {.definicao title="--- Correção"}
**Teorema.** Toda a resposta **calculada** para $P\cup\{G\}$ é **correta**.

**Corolário.** Se há uma refutação SLD de $P\cup\{G\}$, então $P\cup\{G\}$ é
insatisfazível.

O **conjunto de sucesso** de $P$ é
$Suc(P)=\{\alpha\in B_P\mid\text{há uma refutação de }P\cup\{\leftarrow\alpha\}\}$,
e $Suc(P)=M_P$.
:::

::: {.definicao title="--- Completude"}
**Teorema.** Se $P\cup\{G\}$ é insatisfazível, há uma refutação SLD de
$P\cup\{G\}$.

**Teorema (respostas).** Para toda a resposta **correta** $\theta$ há uma
resposta **calculada** $\sigma$ e uma substituição $\gamma$ com
$\theta=\sigma\gamma$.
:::

A SLD calcula as respostas **mais gerais**, porque usa umg; todas as
corretas saem delas instanciando. A completude garante que a refutação
**existe** na árvore, não que o Prolog a encontre†: a procura em
profundidade pode perder-se num ramo infinito antes de lá chegar.

::: {.pratica title="--- Correção e completude (sobre a árvore infinita)"}
Técnica: a árvore SLD, o modelo mínimo e os dois teoremas.

- **A22.C** $P$: $q(x)\leftarrow q(x)$; $r(a)\leftarrow$. (i) Descreve a
  árvore SLD de $\leftarrow q(a)$. (ii) Calcula $M_P$ e $Suc(P)$. (iii)
  $P\cup\{\leftarrow q(a)\}$ é satisfazível?
:::
