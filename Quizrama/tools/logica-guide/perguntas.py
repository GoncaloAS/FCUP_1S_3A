#!/usr/bin/env python3
"""
Quiz de Lógica Computacional, 2.º teste (logica2.html), em modo HISTÓRIA: lógica de primeira ordem
(sintaxe, semântica, validade, substituição, prenex, dedução natural, correção e completude) e o
início da programação lógica (forma clausal, substituições, unificação, resolução com variáveis).

Como o redes3: as perguntas são uma linha contínua. Cada pergunta parte do ponto onde a anterior
acabou, e a correção da certa ENSINA a matéria (em linguagem simples). Quem faz as perguntas todas
pela ordem e lê as correções percorre a matéria inteira, pela ordem das aulas, sem precisar do
resumo. As de desenvolvimento usam a resolução do SOLUCOES_Logica.md.

Regras de sempre: posição da certa sorteada e equilibrada; a certa não é a opção mais comprida em mais
de 30% das perguntas; sem "todas/nenhuma das anteriores". Os textos escrevem-se em markdown (pandoc);
deduções em ```{.fitch} (fitch.lua). Escreve \\not\\models (o MathML não conhece \\nmodels).

Gera: assets/js/data/questions-logica2/*.js, output-logica2.js, os <script> do logica2.html e
guia_logica_teste2.pdf (a mesma história, para ler de seguida). Corre depois do build.py.
"""
import json, random, re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOGICA = ROOT.parent / "Logica"
TPL = ROOT.parent / "_shared" / "template"
OUT = ROOT / "assets" / "js" / "data" / "questions-logica2"
GUIA = "guia_logica.html"
html_guia = (ROOT / GUIA).read_text()
TITULO = {i: re.sub(r"<[^>]+>", "", t).strip() for i, t in re.findall(r'<h[1-3] id="([^"]+)"[^>]*>(.*?)</h[1-3]>', html_guia, re.S)}
SOL = (LOGICA / ".fonte" / "SOLUCOES_Logica.md").read_text()

S = {
 "ling": "linguagens-de-primeira-ordem", "termos": "termos", "form": "fórmulas", "arit": "linguagem-da-aritmética",
 "trad": "traduzir-frases-para-fórmulas", "livres": "variáveis-livres-e-ligadas", "estr": "estruturas",
 "valor": "interpretação-das-variáveis-e-valor-dos-termos", "sat": "relação-de-satisfação",
 "valida": "satisfazível-válida-e-consequência", "equiv": "equivalência-semântica", "subst": "substituição",
 "prenex": "forma-normal-prenex", "dn": "aula-14-lógica-de-primeira-ordem-dedução-natural", "igual": "igualdade",
 "forall": "quantificador-universal", "exists": "quantificador-existencial", "dneq": "equivalência-dedutiva",
 "corr": "correção-integridade-de-dn", "cons": "conjuntos-consistentes", "compl": "completude-de-dn-teorema-de-gödel",
 "claus": "cláusulas-de-primeira-ordem", "skolem": "forma-clausal-skolemização", "subs": "substituições",
 "unif": "unificação-algoritmo-de-robinson", "res": "resolução-com-variáveis",
}
for k, v in S.items():
    assert v in TITULO, f"secção {k} ({v}) não existe no guia"

# ── contas verificadas (as respostas das perguntas sobre estruturas) ──
assert (lambda g: g(g(5)))(lambda n: n + 1) == 7
f37 = lambda n, m: n - m; g37 = lambda n: n * n
assert f37(0, g37(f37(1, -1))) == -4
N = range(0, 50)
assert all(any(n < m for m in range(0, 51)) for n in N)                   # ∀x∃y x<y
assert not any(all(n < m for n in N) for m in N)                          # ∃y∀x x<y (num pedaço de ℕ)
assert not any(all(n >= m for n in N) is False for m in [0])              # (ℕ, ≥): y=0 serve a todos
A2 = [1, 2]; P46, Q46 = {1}, set()
assert not all(a in P46 for a in A2) and not all((a not in P46) or (a in Q46) for a in A2)

L = "ABCD"
CAPITULOS = []   # (slug, título, abertura, [itens])
def cap(slug, titulo, abertura, itens): CAPITULOS.append((slug, titulo, abertura, itens))

def Q(qid, sec, texto, certa, erradas, porque, porque_erradas, lembrar):
    assert len(erradas) == 3 and len(porque_erradas) == 3, qid
    assert sec in S, qid
    for o in [certa] + erradas:
        assert not re.search(r"(todas|nenhuma) das anteriores", o, re.I), qid
    return dict(tipo="mc", id=qid, sec=sec, texto=texto, certa=certa, erradas=erradas, porque=porque,
                pe=porque_erradas, lembrar=lembrar)

def A(qid, sec, num, alineas, enunciado, lembrar):
    """Pergunta de desenvolvimento: resolução tirada do SOLUCOES_Logica.md (### num, alíneas #### (x))."""
    return dict(tipo="aberta", id=qid, sec=sec, num=num, alineas=alineas, texto=enunciado, lembrar=lembrar)

# ═══════════════════════ 1 · Falar de objetos ═══════════════════════
cap("01-linguagem", "1 · Falar de objetos",
 r"A lógica proposicional só tem frases inteiras: $p$, $q$. Este capítulo mostra porque é que isso não chega e monta a linguagem nova, peça a peça: termos (objetos) e fórmulas (afirmações).", [
 Q("L01", "ling", r"Queres formalizar: \"Todos os pássaros têm penas. O Piu é um pássaro. Logo, o Piu tem penas.\" Em lógica proposicional, com uma letra por frase ($p$, $q$, $r$), o que consegues mostrar?",
   r"nada: $p, q \models r$ é falso, as letras não partilham nada", [r"que é válido, por *modus ponens* entre $p$ e $q$", r"que é válido, desde que $r$ seja $p\land q$", r"que é inválido, porque na realidade os pássaros podem não ter penas"],
   r"""Em lógica proposicional cada frase é uma letra **sem estrutura**. A valoração $p=V$, $q=V$, $r=F$ satisfaz as premissas e falsifica a conclusão, por isso $p,q\not\models r$.

O argumento é bom porque as três frases falam **dos mesmos objetos** (o Piu) e de **todos** os pássaros. A **lógica de primeira ordem** (LPO) dá-te as peças para isso:

- **termos**: os objetos ($\mathit{piu}$, $x$, $\mathit{mae}(\mathit{piu})$);
- **predicados**: propriedades e relações, que dão V ou F ($\mathit{Passaro}(x)$, $\mathit{Penas}(x)$);
- **quantificadores**: $\forall x$ (para todo o $x$) e $\exists x$ (existe um $x$).

O argumento fica $\forall x\,(\mathit{Passaro}(x)\to\mathit{Penas}(x)),\ \mathit{Passaro}(\mathit{piu})\models\mathit{Penas}(\mathit{piu})$, e agora é válido.""",
   [r"O *modus ponens* precisa de $p\to r$; aqui não há nenhuma implicação entre as letras.",
    r"$r$ é uma frase sobre o Piu, não a conjunção das outras duas.",
    r"A pergunta é sobre a forma do argumento: com uma letra por frase, perdes a ligação entre elas."],
   r"LPO = termos (objetos) + predicados + $\forall$/$\exists$."),
 Q("L02", "ling", r"Na LPO, há símbolos que são iguais em todas as linguagens e outros que cada linguagem escolhe. Quais é que **mudam** de uma linguagem para outra?",
   r"os símbolos funcionais e os de predicado", [r"as variáveis e os quantificadores $\forall$ e $\exists$", r"os conectivos $\land$, $\lor$, $\neg$, $\to$ e os parêntesis", r"a igualdade, que só existe na aritmética"],
   r"""**Símbolos lógicos** (iguais em todas): as variáveis $x,y,z,\dots$; os conectivos; $\forall$, $\exists$; os parêntesis; e, se a linguagem a tiver, a igualdade $=$.

**Símbolos não lógicos** (escolhidos por cada linguagem $\mathcal{L}$):

- $\mathcal{F}_n$: **símbolos funcionais** de **aridade** $n$ (número de argumentos). Os de aridade 0 são as **constantes** ($a$, $b$, $c$).
- $\mathcal{R}_n$: **símbolos de predicado** de aridade $n$ ($P$, $Q$, $R$).

Um enunciado dá a linguagem assim: $\mathcal{F}_0=\{a,d\}$, $\mathcal{F}_2=\{f,h\}$, $\mathcal{R}_2=\{R,S\}$. O que não aparece é vazio. O mesmo símbolo pode ter duas aridades ($g\in\mathcal{F}_1$ e $g\in\mathcal{F}_3$).

A diferença que interessa: **funções dão objetos**, **predicados dão verdadeiro/falso**.""",
   [r"Variáveis e quantificadores são símbolos lógicos: existem em todas as linguagens.",
    r"Os conectivos e os parêntesis são lógicos: têm sempre o mesmo papel.",
    r"A igualdade é um símbolo lógico que uma linguagem pode ter ou não; não é só da aritmética."],
   r"lógicos fixos; $\mathcal{F}_n$ e $\mathcal{R}_n$ escolhidos, com aridade."),
 Q("L03", "termos", r"Seja $\mathcal{F}_0=\{a,d\}$, $\mathcal{F}_1=\{g\}$, $\mathcal{F}_2=\{f,h\}$, $\mathcal{F}_3=\{g\}$. Qual destas sequências é um **termo**?",
   r"$f(a,g(d,g(a),a))$", [r"$f(x,g(b,x))$", r"$h(d,f(a,h(d)))$", r"$x(d,g(y))$"],
   r"""Os **termos** são os nomes de objetos. Definem-se assim:

1. uma variável é termo;
2. uma constante da linguagem é termo;
3. se $t_1,\dots,t_n$ são termos e $f\in\mathcal{F}_n$, então $f(t_1,\dots,t_n)$ é termo.

**Como verificar**, de fora para dentro: cada símbolo é da linguagem? Cada função tem o número certo de argumentos? Os parêntesis fecham?

Em $f(a,g(d,g(a),a))$: $f$ tem 2 argumentos ($\mathcal{F}_2$); o $g$ de fora tem 3 ($\mathcal{F}_3$); o $g(a)$ de dentro tem 1 ($\mathcal{F}_1$); $a,d$ são constantes. Tudo certo.""",
   [r"$b$ não é constante da linguagem ($\mathcal{F}_0=\{a,d\}$).",
    r"$h(d)$ dá 1 argumento a $h$, que só tem aridade 2.",
    r"Uma variável não leva argumentos: $x(\dots)$ não é termo."],
   r"termo: símbolos da linguagem, aridade certa, parêntesis certos."),
 Q("L04", "termos", r"Com a mesma linguagem, um termo é **fechado** se não tem variáveis. Qual destes é um termo fechado?",
   r"$h(f(a,d),g(a))$", [r"$f(f(x,x),f(y,y))$", r"$g(d,h(y,z),f(d,a))$", r"$f(a,a(x))$"],
   r"""**Termo fechado**: um termo onde não aparece nenhuma variável. Representa sempre o mesmo objeto, seja qual for o valor das variáveis. O conjunto dos termos fechados chama-se $T_O$.

$h(f(a,d),g(a))$: $h\in\mathcal{F}_2$ com dois termos; $f(a,d)$ e $g(a)$ só têm constantes. É termo e é fechado.

Mais tarde (capítulo 9) as cláusulas **fechadas** são as que só têm termos fechados, e a estrutura da prova da completude é feita de termos.""",
   [r"É termo, mas tem $x$ e $y$: não é fechado.",
    r"É termo ($g$ com 3 argumentos), mas tem $y$ e $z$.",
    r"Não é sequer termo: a constante $a$ não leva argumentos."],
   r"fechado = sem variáveis."),
 Q("L05", "form", r"Agora as afirmações. Seja $\mathcal{F}_0=\{m,d\}$, $\mathcal{F}_1=\{f\}$, $\mathcal{F}_2=\{g\}$, $\mathcal{R}_2=\{R,S\}$. Qual destas é uma **fórmula**?",
   r"$R(x,y)\to\exists z\,S(z,f(y))$", [r"$\forall x\forall y\,(g(x,y)\to S(y,x))$", r"$R(R(m,x),y)$", r"$S(m,x)\land f(m)$"],
   r"""As fórmulas têm **duas camadas**:

- **dentro**: uma fórmula **atómica** é um predicado aplicado a termos, $R(t_1,\dots,t_n)$ com $R\in\mathcal{R}_n$, ou uma igualdade $t_1=t_2$;
- **fora**: conectivos e quantificadores ligam **fórmulas**: $\neg\phi$, $\phi\land\psi$, $\phi\lor\psi$, $\phi\to\psi$, $\forall x\,\phi$, $\exists x\,\phi$.

Por isso um predicado nunca recebe uma fórmula, e um conectivo nunca liga termos.

Em $R(x,y)\to\exists z\,S(z,f(y))$: $R(x,y)$ é atómica, $f(y)$ é termo dentro de $S$, e o $\to$ liga duas fórmulas.""",
   [r"$g(x,y)$ é um termo (um objeto): o $\to$ não o pode ligar.",
    r"$R(m,x)$ é uma fórmula, não pode ser argumento de $R$.",
    r"$f(m)$ é um termo: o $\land$ só liga fórmulas."],
   r"termos dentro dos predicados; conectivos e quantificadores fora."),
 Q("L06", "arit", r"Na **linguagem da aritmética** ($\mathcal{F}_0=\{0,1\}$, $\mathcal{F}_2=\{+,\times\}$, $\mathcal{R}_2=\{<\}$, com igualdade), como se escreve \"$x$ é par\"?",
   r"$\exists q\,(x=q\times(1+1))$", [r"$\exists q\,(x=q\times 2)$", r"$\forall q\,(x=q\times(1+1))$", r"$\mathit{Par}(x)$, com $\mathit{Par}\in\mathcal{R}_1$"],
   r"""Na aritmética só há as constantes $0$ e $1$. Os outros números são **termos fechados**: $1+1$, $1+(1+1)$, ... Escreve-se em notação infixa ($x+1$ em vez de $+(x,1)$).

As propriedades definem-se com **fórmulas com uma variável livre**:

- $x$ é múltiplo de $y$: $\exists q\; x=q\times y$;
- $\mathit{Par}(x)$: $\exists q\; x=q\times(1+1)$;
- $\mathit{Primo}(x)$: $\neg(x<1+1)\land\forall y\,\big((\exists q\; x=q\times y)\to(y=1\lor y=x)\big)$.

\"Par\" é uma **abreviatura** para a fórmula, não um símbolo da linguagem.""",
   [r"Não há constante $2$: escreve-se $1+1$.",
    r"Com $\forall$ dizia que $x$ é o dobro de **todos** os números, o que é falso para qualquer $x$.",
    r"$\mathit{Par}$ não está em $\mathcal{R}_1$ desta linguagem; é só um nome para a fórmula."],
   r"aritmética: só $0,1$; propriedades = fórmulas com $x$ livre."),
])

# ═══════════════════════ 2 · Ler e escrever fórmulas ═══════════════════════
cap("02-ler-escrever", "2 · Ler e escrever fórmulas",
 r"Já sabes que peças há. Agora: onde acaba o alcance de um quantificador, como se traduz português para fórmulas e que variáveis ficam \"soltas\".", [
 Q("L07", "form", r"Os parêntesis seguem as regras da proposicional, e os quantificadores têm **prioridade maior** do que qualquer conectivo. Como se lê $\exists x\,P(x)\lor\neg P(x)$?",
   r"$(\exists x\,P(x))\lor\neg P(x)$", [r"$\exists x\,(P(x)\lor\neg P(x))$", r"$\exists x\,(P(x))\lor\exists x\,(\neg P(x))$", r"$\neg(\exists x\,P(x)\lor P(x))$"],
   r"""Um $\forall x$ ou $\exists x$ só abrange **a fórmula imediatamente a seguir**: um átomo, um $\neg\dots$ ou um parêntesis. Aqui abrange só $P(x)$.

O **alcance** do quantificador é essa subfórmula. O segundo $x$, em $\neg P(x)$, está fora do alcance: fala de outro objeto.

Para o $\exists$ abranger tudo, escreve-se $\exists x\,(P(x)\lor\neg P(x))$. São fórmulas diferentes.""",
   [r"Para isso era preciso o parêntesis à volta da disjunção.",
    r"O quantificador não se \"distribui\": o segundo $x$ simplesmente não está no seu alcance.",
    r"Não aparece nenhuma negação à volta de tudo; o $\neg$ só está antes do segundo $P(x)$."],
   r"$\forall x$/$\exists x$ só abrange o que vem logo a seguir."),
 Q("L08", "trad", r"Traduzir: \"**Todos** os pássaros têm penas.\"",
   r"$\forall x\,(\mathit{Passaro}(x)\to\mathit{Penas}(x))$", [r"$\forall x\,(\mathit{Passaro}(x)\land\mathit{Penas}(x))$", r"$\exists x\,(\mathit{Passaro}(x)\to\mathit{Penas}(x))$", r"$\forall x\,\mathit{Passaro}(x)\to\forall x\,\mathit{Penas}(x)$"],
   r"""A tabela que resolve quase todas as traduções:

| Frase | Fórmula |
|:--|:--|
| Todos os P são Q | $\forall x\,(P(x)\to Q(x))$ |
| Alguns P são Q | $\exists x\,(P(x)\land Q(x))$ |
| Nenhum P é Q | $\forall x\,(P(x)\to\neg Q(x))$ |
| Nem todos os P são Q | $\exists x\,(P(x)\land\neg Q(x))$ |

**Regra: $\forall$ anda com $\to$, $\exists$ anda com $\land$.** \"Todos os pássaros têm penas\" = \"para todo o objeto, **se** é pássaro, **então** tem penas\". Para os objetos que não são pássaros, a implicação é verdadeira e não diz nada.""",
   [r"Diz que **tudo** é pássaro e tem penas (as pedras incluídas).",
    r"Com $\exists$ e $\to$, basta haver um objeto que não seja pássaro para ser verdadeira.",
    r"Diz \"se tudo é pássaro, tudo tem penas\": fala de outra coisa."],
   r"$\forall$ com $\to$."),
 Q("L09", "trad", r"E \"**Alguns** pássaros cantam\"?",
   r"$\exists x\,(\mathit{Passaro}(x)\land\mathit{Canta}(x))$", [r"$\exists x\,(\mathit{Passaro}(x)\to\mathit{Canta}(x))$", r"$\exists x\,\mathit{Passaro}(x)\land\exists x\,\mathit{Canta}(x)$", r"$\forall x\,(\mathit{Passaro}(x)\land\mathit{Canta}(x))$"],
   r"""\"Alguns P são Q\" = existe **um objeto** que é P **e** Q: $\exists$ com $\land$.

O erro clássico é $\exists x\,(P(x)\to Q(x))$. Uma implicação com antecedente falso é verdadeira, por isso essa fórmula é verdadeira logo que exista **um objeto que não seja pássaro** (uma pedra). Não diz nada sobre pássaros.""",
   [r"Verdadeira se existir um objeto que não é pássaro: não garante nenhum pássaro que cante.",
    r"Pode ser um pássaro que não canta e outro objeto (não pássaro) que canta: os dois $\exists$ são independentes.",
    r"Diz que tudo é pássaro e canta."],
   r"$\exists$ com $\land$."),
 Q("L10", "trad", r"Agora encaixado: \"Todos os pássaros são mais leves do que **algum** mamífero.\"",
   r"$\forall x\,(\mathit{Pas}(x)\to\exists y\,(\mathit{Mam}(y)\land\mathit{Leve}(x,y)))$", [r"$\exists y\,(\mathit{Mam}(y)\land\forall x\,(\mathit{Pas}(x)\to\mathit{Leve}(x,y)))$", r"$\forall x\exists y\,(\mathit{Pas}(x)\land\mathit{Mam}(y)\land\mathit{Leve}(x,y))$", r"$\forall x\,(\mathit{Pas}(x)\to\exists y\,(\mathit{Mam}(y)\to\mathit{Leve}(x,y)))$"],
   r"""Traduz por camadas. Fora: \"todos os pássaros $x$ são ...\" → $\forall x\,(\mathit{Pas}(x)\to\dots)$. Dentro: \"$x$ é mais leve do que algum mamífero\" → $\exists y\,(\mathit{Mam}(y)\land\mathit{Leve}(x,y))$. Encaixa-se a segunda na primeira.

Repara na **ordem**: o $y$ vem depois do $x$, por isso cada pássaro pode ter o **seu** mamífero. Pôr o $\exists y$ à frente diz outra coisa: há **um só** mamífero mais pesado do que todos os pássaros.""",
   [r"Com $\exists y$ à frente, o mesmo mamífero serve para todos os pássaros: é mais forte do que a frase.",
    r"Com $\land$ dentro do $\forall x$, diz que tudo é pássaro.",
    r"$\exists y\,(\mathit{Mam}(y)\to\dots)$ é verdadeira escolhendo um $y$ que não é mamífero."],
   r"traduz por camadas; a ordem dos quantificadores conta."),
 Q("L11", "trad", r"Com os predicados $\mathit{Primo}$ e $\mathit{Par}$: \"**Nem todos** os primos são pares\"?",
   r"$\exists x\,(\mathit{Primo}(x)\land\neg\mathit{Par}(x))$", [r"$\forall x\,(\mathit{Primo}(x)\to\neg\mathit{Par}(x))$", r"$\neg\exists x\,(\mathit{Primo}(x)\land\mathit{Par}(x))$", r"$\exists x\,(\mathit{Primo}(x)\to\neg\mathit{Par}(x))$"],
   r"""\"Nem todos os P são Q\" é $\neg\forall x\,(P(x)\to Q(x))$. Empurrando a negação para dentro (capítulo 5): $\exists x\,\neg(P(x)\to Q(x))$, e $\neg(\alpha\to\beta)\Leftrightarrow\alpha\land\neg\beta$. Fica $\exists x\,(P(x)\land\neg Q(x))$: **há um primo que não é par** (o 3).

Compara com \"nenhum primo é par\" ($\forall x\,(\mathit{Primo}(x)\to\neg\mathit{Par}(x))$), que é falsa por causa do 2.""",
   [r"Isto é \"nenhum primo é par\": mais forte (e falso, por causa do 2).",
    r"Também é \"nenhum primo é par\", escrito com $\neg\exists$.",
    r"$\exists$ com $\to$: verdadeira logo que exista um não primo."],
   r"nem todos = $\neg\forall$ = $\exists\dots\land\neg$."),
 Q("L12", "livres", r"Uma ocorrência de $x$ é **ligada** se está no alcance de um $\forall x$ ou $\exists x$; senão é **livre**. Em $\phi=\forall x\,(P(x)\to Q(x))\to(\neg P(x)\lor Q(y))$, quais são as variáveis livres?",
   r"$\{x,y\}$", [r"$\{y\}$", r"$\emptyset$", r"$\{x\}$"],
   r"""**Procedimento.** (1) Repõe os parêntesis: o $\forall x$ só abrange $(P(x)\to Q(x))$. (2) Para cada ocorrência, pergunta: está no alcance de um quantificador **com essa variável**?

- $x$ em $P(x)$ e $Q(x)$: dentro do $\forall x$, **ligadas**.
- $x$ em $\neg P(x)$: fora do alcance, **livre**.
- $y$ em $Q(y)$: não há $\forall y$/$\exists y$, **livre**.

A mesma variável pode ter ocorrências livres e ligadas. $\mathit{VL}(\phi)=\{x,y\}$. O $x$ escrito logo a seguir ao $\forall$ não conta como ocorrência.""",
   [r"Esquece o $x$ de $\neg P(x)$, que está fora do alcance do $\forall x$.",
    r"O $\forall x$ não abrange a parte direita do segundo $\to$, e o $y$ nunca é quantificado.",
    r"O $y$ de $Q(y)$ também é livre."],
   r"livre = fora do alcance de um quantificador da mesma variável."),
 Q("L13", "livres", r"Uma **proposição** é uma fórmula sem variáveis livres. Qual destas é uma proposição?",
   r"$R(a)\land\forall x\,(R(x)\to\exists y\,P(y)\lor P(x))$", [r"$\exists x\,(P(y,z)\land\forall y\,Q(x,y))$", r"$\forall x\,P(x)\to Q(x)$", r"$\forall y\,R(x,y)\land\exists x\,P(x)$"],
   r"""Na certa, o $\forall x$ abrange o parêntesis inteiro, por isso liga os três $x$; o $y$ está em $\exists y\,P(y)$; $a$ é constante. Não sobra nenhuma variável livre.

Porque importa: numa proposição o valor de verdade **não depende** do valor dado às variáveis. Vais ver no capítulo 3 que isso deixa escrever \"$\mathcal{A}\models\phi$\" sem falar das variáveis.""",
   [r"Em $P(y,z)$, $y$ e $z$ estão fora de qualquer $\forall y$/$\exists z$: são livres.",
    r"O $\forall x$ só abrange $P(x)$; o $x$ de $Q(x)$ é livre.",
    r"O $x$ de $R(x,y)$ é livre (o $\exists x$ da direita não o abrange)."],
   r"proposição = nenhuma variável livre."),
 A("L13a", "livres", "A11.18", ["(a)", "(b)"],
   r"Indica as ocorrências livres e ligadas de cada variável e se a fórmula é proposição: (a) $\exists x\,(P(y,z)\land\forall y\,(\neg Q(x,y)\lor P(y,z)))$; (b) $\neg(\forall x\exists y\,P(x,y,z)\land\forall z\,P(x,y,z))$. (Aula 11, slide 18)",
   r"marca o alcance de cada quantificador; depois ocorrência a ocorrência."),
])

# ═══════════════════════ 3 · Dar significado: estruturas ═══════════════════════
cap("03-estruturas", "3 · Dar significado: estruturas",
 r"Uma fórmula de 1.ª ordem fala de objetos. Para saber se é verdadeira, é preciso dizer de que objetos se fala e o que quer dizer cada símbolo. Isso é uma estrutura.", [
 Q("L14", "estr", r"Para decidir se $\forall x\,(\mathit{Dodec}(x)\to\mathit{Small}(x))$ é verdadeira, o que tens de fixar?",
   r"um domínio não vazio e o significado de cada símbolo", [r"uma valoração que dê V ou F a cada fórmula atómica", r"só o domínio: os predicados têm um significado fixo", r"um domínio, que pode ser vazio, e o significado dos conectivos"],
   r"""Uma **estrutura** $\mathcal{A}=(A,\cdot^{\mathcal{A}})$ tem:

- um **domínio** $A\neq\emptyset$ (os objetos de que se fala);
- para cada constante $c$, um elemento $c^{\mathcal{A}}\in A$;
- para cada $f\in\mathcal{F}_n$, uma função **total** $f^{\mathcal{A}}:A^n\to A$;
- para cada $R\in\mathcal{R}_n$, uma relação $R^{\mathcal{A}}\subseteq A^n$ (os tuplos onde $R$ é verdade).

Os símbolos lógicos têm sempre o mesmo significado (o $=$ é a igualdade em $A$). A mesma fórmula pode ser verdadeira numa estrutura e falsa noutra: é assim que se mostra que algo **não** é válido (capítulo 5).""",
   [r"Isso era a lógica proposicional; aqui o valor de $\mathit{Dodec}(x)$ depende do objeto e do que $\mathit{Dodec}$ quer dizer.",
    r"Os predicados são símbolos não lógicos: cada estrutura escolhe o seu significado.",
    r"O domínio nunca é vazio, e os conectivos têm significado fixo."],
   r"estrutura = domínio $\neq\emptyset$ + $c^{\mathcal{A}}$, $f^{\mathcal{A}}$, $R^{\mathcal{A}}$."),
 Q("L15", "estr", r"Domínio $\mathbb{N}=\{0,1,2,\dots\}$. Qual destas pode ser $f^{\mathcal{A}}$, para $f\in\mathcal{F}_1$?",
   r"$f^{\mathcal{A}}(n)=n+1$", [r"$f^{\mathcal{A}}(n)=n-1$", r"$f^{\mathcal{A}}(n)=n/2$", r"$f^{\mathcal{A}}(n)=\sqrt n$"],
   r"""$f^{\mathcal{A}}$ tem de ser uma **função total de $A$ em $A$**: para **cada** $n\in\mathbb{N}$ tem de dar um resultado **em $\mathbb{N}$**.

$n+1$ cumpre: o sucessor de um natural é natural. As outras falham em algum argumento.""",
   [r"Em $n=0$ dá $-1$, que não está em $\mathbb{N}$.",
    r"Em $n=1$ dá $1/2$, que não está em $\mathbb{N}$.",
    r"Em $n=2$ dá $\sqrt2$, que não está em $\mathbb{N}$."],
   r"$f^{\mathcal{A}}:A^n\to A$ total, com valores em $A$."),
 Q("L16", "estr", r"No mundo dos blocos: $\mathit{Cube}^{\mathcal{A}}=\{o_4,o_5\}$, $\mathit{Medium}^{\mathcal{A}}=\{o_1,o_2,o_4,o_5\}$, $\mathit{Large}^{\mathcal{A}}=\{o_3\}$, $\mathit{Small}^{\mathcal{A}}=\{o_6,o_7,o_8\}$. Qual destas proposições é **verdadeira** em $\mathcal{A}$?",
   r"$\exists y\,(\mathit{Cube}(y)\land\mathit{Medium}(y))$", [r"$\forall x\,(\mathit{Medium}(x)\to\mathit{Cube}(x))$", r"$\exists x\,(\mathit{Cube}(x)\land\mathit{Small}(x))$", r"$\forall x\,(\mathit{Cube}(x)\to\mathit{Large}(x))$"],
   r"""$o_4$ está em $\mathit{Cube}^{\mathcal{A}}$ e em $\mathit{Medium}^{\mathcal{A}}$: é uma **testemunha** do $\exists$. Para um $\exists$ verdadeiro basta **um** objeto.

Para um $\forall$ falso também basta um: um **contraexemplo**. Para um $\forall$ verdadeiro tens de olhar para **todos** (e um $\to$ com antecedente falso conta como verdadeiro).""",
   [r"Contraexemplo $o_2$: é médio e não é cubo.",
    r"Os cubos são $o_4,o_5$ e nenhum está em $\mathit{Small}^{\mathcal{A}}$.",
    r"Contraexemplo $o_4$: é cubo e não é grande."],
   r"$\exists$ verdadeiro / $\forall$ falso: basta um objeto."),
 Q("L17", "valor", r"E $\mathit{Cube}(x)$, sozinha, é verdadeira nessa estrutura?",
   r"depende do objeto que $x$ representa: falta dizer qual", [r"sim, porque existe pelo menos um cubo no domínio", r"não, porque nem todos os objetos do domínio são cubos", r"sim se $\mathit{Cube}^{\mathcal{A}}\neq\emptyset$, não no caso contrário"],
   r"""$x$ é **livre**: a estrutura não diz que objeto é. Se $x$ for $o_4$, é verdadeira; se for $o_1$, é falsa.

Para isso há a **interpretação das variáveis**: uma função $s:\mathit{Var}\to A$ que dá um objeto a cada variável. Com ela calcula-se o valor de qualquer termo, de dentro para fora:

- $s(x)$ é dado; $s(c)=c^{\mathcal{A}}$;
- $s(f(t_1,\dots,t_n))=f^{\mathcal{A}}(s(t_1),\dots,s(t_n))$.

Escreve-se $\mathcal{A}\models_s\phi$: \"$\phi$ é verdadeira em $\mathcal{A}$ com $s$\".""",
   [r"Isso decidiria $\exists x\,\mathit{Cube}(x)$, não $\mathit{Cube}(x)$ com $x$ livre.",
    r"Isso decidiria $\forall x\,\mathit{Cube}(x)$.",
    r"Também é sobre $\exists x\,\mathit{Cube}(x)$; com $x$ livre o valor depende de $s(x)$."],
   r"variável livre → precisa de $s:\mathit{Var}\to A$."),
 Q("L18", "valor", r"Domínio $\mathbb{N}$, $a^{\mathcal{A}}=2$, $g^{\mathcal{A}}(n)=n+1$ e $s(x)=5$. Quanto vale $s(g(g(x)))$?",
   r"7", [r"6", r"4", r"5"],
   r"""De dentro para fora: $s(x)=5$; $s(g(x))=g^{\mathcal{A}}(5)=6$; $s(g(g(x)))=g^{\mathcal{A}}(6)=7$.

Um termo **fechado** não depende de $s$: $s(g(a))=g^{\mathcal{A}}(a^{\mathcal{A}})=g^{\mathcal{A}}(2)=3$ para qualquer $s$. Escreve-se $g(a)^{\mathcal{A}}=3$.""",
   [r"Aplicaste $g$ só uma vez.", r"Usaste $a^{\mathcal{A}}=2$ em vez de $s(x)=5$: $x$ é uma variável, não a constante $a$.", r"Esqueceste os dois $g$."],
   r"termos: de dentro para fora."),
 Q("L19", "valor", r"Domínio $\mathbb{Z}$, $a^{\mathcal{A}}=0$, $g^{\mathcal{A}}(n)=n^2$, $f^{\mathcal{A}}(n,m)=n-m$, $s(x)=1$, $s(y)=-1$. Quanto vale $s(f(a,g(f(x,y))))$? (folsem 3.7 a)",
   r"$-4$", [r"$4$", r"$0$", r"$-2$"],
   r"""De dentro para fora:

1. $s(f(x,y))=f^{\mathcal{A}}(1,-1)=1-(-1)=2$;
2. $s(g(f(x,y)))=g^{\mathcal{A}}(2)=4$;
3. $s(f(a,g(\dots)))=f^{\mathcal{A}}(0,4)=0-4=-4$.

A ordem dos argumentos conta: $f^{\mathcal{A}}(n,m)=n-m$, primeiro menos segundo.""",
   [r"Trocaste a ordem dos argumentos de $f$ no último passo ($4-0$).",
    r"$f^{\mathcal{A}}(1,-1)=2$, não $0$: menos um número negativo soma.",
    r"Faltou elevar ao quadrado: $g^{\mathcal{A}}(2)=4$."],
   r"atenção à ordem dos argumentos."),
])

# ═══════════════════════ 4 · Quando é que A ⊨s φ ═══════════════════════
cap("04-satisfacao", "4 · Quando é que uma fórmula é verdadeira",
 r"Com uma estrutura e uma interpretação já se calcula o valor dos termos. Falta o valor das fórmulas: a relação $\mathcal{A}\models_s\phi$, regra a regra.", [
 Q("L20", "sat", r"As regras dos conectivos são as da proposicional. A novidade são os quantificadores. Quando é que $\mathcal{A}\models_s\forall x\,\phi$?",
   r"quando $\mathcal{A}\models_{s[a/x]}\phi$ para todo o $a\in A$", [r"quando $\mathcal{A}\models_s\phi$, com o valor que $s$ já dá a $x$", r"quando $\mathcal{A}\models_{s[a/x]}\phi$ para algum $a\in A$", r"quando $\mathcal{A}\models_s\phi[a/x]$ para todo o termo fechado $a$"],
   r"""As 8 regras de $\models_s$ (numeradas assim nas soluções):

1. $t_1=t_2$: $s(t_1)=s(t_2)$; 2. $R(t_1,\dots,t_n)$: $(s(t_1),\dots,s(t_n))\in R^{\mathcal{A}}$;
3–6. $\neg,\land,\lor,\to$ como na proposicional;
7. $\forall x\,\phi$: para **todo** $a\in A$, $\mathcal{A}\models_{s[a/x]}\phi$;
8. $\exists x\,\phi$: **existe** $a\in A$ com $\mathcal{A}\models_{s[a/x]}\phi$.

$s[a/x]$ é igual a $s$ exceto em $x$, que passa a valer $a$. No quantificador, $x$ percorre o domínio todo: o valor antigo $s(x)$ deixa de interessar.""",
   [r"Dentro de $\forall x$, $x$ percorre o domínio; o $s(x)$ inicial não conta.",
    r"\"Para algum\" é a regra do $\exists$.",
    r"$a$ é um elemento do domínio, não um termo; o domínio pode ter elementos sem nome nenhum."],
   r"$\forall$: todo $a$ com $s[a/x]$; $\exists$: algum $a$."),
 Q("L21", "sat", r"Seja $s(x)=1$ e $s(y)=2$. Quanto vale $s[5/x](y)$?",
   r"$2$", [r"$5$", r"$1$", r"não está definido"],
   r"""$s[5/x]$ só muda o valor de $x$ (passa a 5). Todas as outras variáveis ficam como em $s$: $s[5/x](y)=s(y)=2$, e $s[5/x](x)=5$.

Quando há dois quantificadores, escreve-se $s[a/x][b/y]$: primeiro $x$ passa a $a$, depois $y$ passa a $b$.""",
   [r"Só $x$ passa a 5; $y$ não muda.", r"$1$ era o valor de $x$, e agora até esse mudou.", r"$s[5/x]$ está definida em todas as variáveis, como $s$."],
   r"$s[a/x]$ muda só o $x$."),
 Q("L22", "sat", r"Domínio $\mathbb{N}$, $P^{\mathcal{A}}=\{(n,m)\mid n<m\}$. $\forall x\exists y\,P(x,y)$ é verdadeira?",
   r"sim: para cada $n$, o $y=n+1$ é testemunha", [r"não: não há um $y$ maior do que todos os $n$", r"sim: o $y=0$ serve de testemunha para todos", r"não: com $x=0$ não há nenhum $y$"],
   r"""**Procedimento (formato de exame).** Desdobra **todos** os quantificadores com as regras, até ficar uma afirmação sobre o domínio, e só então decide.

$\mathcal{A}\models_s\forall x\exists y\,P(x,y)$ sse para todo $n$ existe $m$ com $(n,m)\in P^{\mathcal{A}}$ (regras 7, 8, 2) sse para todo $n$ existe $m$ com $n<m$.

Seja $n$ **qualquer**; testemunha $m=n+1$. Como $n$ era arbitrário, é verdadeira. Repara que a testemunha **depende de $n$**: está permitido, porque o $\exists y$ vem depois do $\forall x$.""",
   [r"Isso decide $\exists y\forall x$ (a próxima pergunta); aqui cada $x$ pode ter o seu $y$.",
    r"$0<n$ é falso para $n=0$, e o $y$ tem de estar à direita do $<$.",
    r"Com $x=0$ serve $y=1$."],
   r"desdobra tudo, depois decide; $\forall\exists$: a testemunha depende."),
 Q("L23", "sat", r"Mesma estrutura. E $\exists y\forall x\,P(x,y)$?",
   r"falsa: para cada $m$, o próprio $x=m$ falha", [r"verdadeira: o $y=n+1$ volta a servir", r"verdadeira, porque é equivalente à anterior", r"falsa, mas só porque $\mathbb{N}$ é infinito"],
   r"""Desdobrando: existe $m$ tal que, para todo $n$, $n<m$. Seja $m$ um candidato **qualquer**: com $n=m$, $m<m$ é falso. Nenhum $m$ serve.

**Trocar $\forall$ e $\exists$ muda o significado**: \"todo o número tem um maior\" (verdade) contra \"há um número maior do que todos\" (falso). Quantificadores **iguais** trocam ($\forall x\forall y\Leftrightarrow\forall y\forall x$); diferentes não.""",
   [r"Aqui o $y$ escolhe-se primeiro, sem conhecer $x$: não pode depender de $n$.",
    r"Não são equivalentes: esta estrutura torna uma verdadeira e a outra falsa.",
    r"Num domínio finito também falha: o próprio $m$ não é menor do que $m$."],
   r"$\forall x\exists y\neq\exists y\forall x$."),
 Q("L24", "sat", r"Domínio $\mathbb{N}$, $g^{\mathcal{A}}(n)=n+1$, $R^{\mathcal{A}}$ = pares. $\forall x\,(R(x)\to\forall x\,R(g(g(x))))$ é verdadeira? (Aula 12, slide 21)",
   r"não: com $x=0$, $R(0)$ vale e $\forall x\,R(g(g(x)))$ falha em $1$", [r"sim: se $x$ é par, $x+2$ também é par", r"sim, para qualquer $s$, porque é uma proposição", r"não: $R(0)$ é falsa porque $0$ não é par"],
   r"""O $\forall x$ de dentro **volta a ligar** o $x$: o consequente não fala do $x$ de fora, fala de **todos** os números. Diz \"todo o $n+2$ é par\", o que é falso ($1+2=3$).

Então, com $x=0$: antecedente $R(0)$ verdadeiro (0 é par), consequente falso. A $\to$ é falsa para $x=0$, e o $\forall x$ de fora é falso.

Ser proposição só quer dizer que o valor não depende de $s$; pode ser verdadeira ou falsa.""",
   [r"Seria assim sem o segundo $\forall x$; com ele, o $x$ de $g(g(x))$ já não é o de fora.",
    r"Proposição quer dizer \"sem livres\", não \"verdadeira\".",
    r"$0$ é par ($0=0\times2$)."],
   r"um quantificador interior com a mesma variável volta a ligá-la."),
 Q("L25", "sat", r"Mesma estrutura, $a^{\mathcal{A}}=2$ e $Q^{\mathcal{A}}=\emptyset$. $\neg R(a)\to\forall x\forall y\,Q(x,y)$ é verdadeira?",
   r"sim: o antecedente $\neg R(a)$ é falso", [r"não: $Q^{\mathcal{A}}$ é vazio, logo o consequente é falso", r"não: $R(a)$ e $\neg R(a)$ não podem ser ambas verdadeiras", r"não tem valor, porque $Q$ nunca é satisfeito"],
   r"""$a^{\mathcal{A}}=2$ é par, logo $\mathcal{A}\models R(a)$ e $\mathcal{A}\not\models\neg R(a)$ (regra 3). Pela regra 6, uma $\to$ com antecedente falso é **verdadeira**, seja qual for o consequente.

Erro típico: esquecer isto e decidir pelo consequente.""",
   [r"O consequente é mesmo falso, mas com antecedente falso a $\to$ é verdadeira.",
    r"Só aparece $\neg R(a)$, e é falsa; não há contradição nenhuma.",
    r"Toda a proposição tem valor; $\forall x\forall y\,Q(x,y)$ é simplesmente falsa."],
   r"antecedente falso → $\to$ verdadeira."),
 Q("L26", "sat", r"Estás num teste: tens de mostrar que um $\forall$ é **verdadeiro** em $\mathbb{N}$. O que escreves?",
   r"\"seja $n\in\mathbb{N}$ qualquer\" e mostras para esse $n$", [r"verificas para $n=0,1,2,3$ e generalizas", r"dás uma testemunha $n$ e verificas para ela", r"mostras que os primeiros valores não dão contraexemplo"],
   r"""A tabela que decide o que tens de fazer:

| | verdadeira | falsa |
|:--|:--|:--|
| $\forall x\,\phi$ | **todo** o $a$: argumento para $a$ arbitrário | **um** contraexemplo |
| $\exists x\,\phi$ | **uma** testemunha | **todo** o $a$ falha: argumento para $a$ arbitrário |

Exemplos nunca provam um \"para todo\". Um elemento só serve para $\exists$ verdadeiro ou $\forall$ falso.""",
   [r"Exemplos não provam um \"para todo\" num domínio infinito.",
    r"Uma testemunha serve para $\exists$ verdadeiro, não para $\forall$.",
    r"Não encontrar contraexemplo nos primeiros valores não garante nada."],
   r"$\forall$ verdadeiro / $\exists$ falso: \"seja $a$ qualquer\"."),
 A("L26a", "sat", "3.8", ["(a)", "(b)"],
   r"Domínio $\mathbb{N}$, $P^{\mathcal{A}}=\{(n,m)\mid n>m\}$ (e o resto da linguagem do 3.5). Diz, justificando, se $\mathcal{A}\models\phi$: (a) $\forall x\exists y\,P(y,x)$; (b) $\exists x\forall y\,P(y,x)$. (folsem.pdf, 3.8)",
   r"desdobra os dois quantificadores e decide sobre os números."),
])

# ═══════════════════════ 5 · Válida, satisfazível, consequência ═══════════════════════
cap("05-validade", "5 · Válida, satisfazível e equivalente",
 r"Até aqui olhaste para uma estrutura de cada vez. Agora olhas para todas: quando é que uma fórmula é sempre verdadeira, e que fórmulas dizem o mesmo.", [
 Q("L27", "valida", r"Quando é que $\phi$ é **válida** ($\models\phi$)?",
   r"quando é verdadeira em todas as estruturas, com todas as $s$", [r"quando é verdadeira em pelo menos uma estrutura com uma $s$", r"quando, numa estrutura fixa, é verdadeira com todas as $s$", r"quando é uma proposição, sem nenhuma variável livre"],
   r"""- **Satisfazível**: existem $\mathcal{A}$ e $s$ com $\mathcal{A}\models_s\phi$.
- **Válida**: para **todas** as $\mathcal{A}$ e $s$.
- **Consequência** $\Gamma\models\phi$: toda a $\mathcal{A},s$ que satisfaz $\Gamma$ satisfaz $\phi$.

Como na proposicional: $\phi$ válida sse $\neg\phi$ não é satisfazível. E: $\phi$ válida sse $\forall x\,\phi$ válida.

Numa **proposição**, o valor não depende de $s$; escreve-se $\mathcal{A}\models\phi$ (\"$\mathcal{A}$ é **modelo** de $\phi$\").""",
   [r"Isso é satisfazível.", r"Isso é ser verdadeira **nessa** estrutura; válida é em todas.", r"Ser proposição não tem nada a ver com ser sempre verdadeira."],
   r"válida = todas as estruturas, todas as $s$."),
 Q("L28", "valida", r"$\forall x\,P(x)\to\exists x\,P(x)$ é válida?",
   r"sim, porque o domínio de uma estrutura nunca é vazio", [r"não: num domínio vazio o antecedente vale e o consequente não", r"não: se $P^{\mathcal{A}}=\emptyset$, a implicação é falsa", r"só nas estruturas em que $P^{\mathcal{A}}=A$"],
   r"""Sejam $\mathcal{A}$, $s$ quaisquer. Pela regra 6 basta ver: **se** $\mathcal{A}\models_s\forall x\,P(x)$, então $\mathcal{A}\models_s\exists x\,P(x)$.

Suponha-se que todo o $a\in A$ está em $P^{\mathcal{A}}$. Como $A\neq\emptyset$, há algum $a_0$, e $a_0\in P^{\mathcal{A}}$: é testemunha. Como $\mathcal{A}$ e $s$ eram arbitrárias, é válida.

**Para provar que é válida**: argumento para $\mathcal{A}$, $s$ arbitrárias. **Para provar que não é**: **um contramodelo** (uma estrutura onde é falsa).""",
   [r"Não há estruturas com domínio vazio.",
    r"Com $P^{\mathcal{A}}=\emptyset$ o antecedente é falso, logo a $\to$ é verdadeira.",
    r"É verdadeira em todas: quando $P^{\mathcal{A}}\neq A$ o antecedente é falso."],
   r"válida: $\mathcal{A},s$ arbitrárias; não válida: um contramodelo."),
 Q("L29", "valida", r"Queres mostrar que $\forall x\exists y\,P(x,y)\to\exists y\forall x\,P(x,y)$ **não** é válida. Que estrutura serve de contramodelo?",
   r"$\mathbb{N}$ com $P^{\mathcal{A}}=\{(n,m)\mid n<m\}$", [r"$\{0\}$ com $P^{\mathcal{A}}=\{(0,0)\}$", r"$\mathbb{N}$ com $P^{\mathcal{A}}=\{(n,m)\mid n\geq m\}$", r"$\mathbb{N}$ com $P^{\mathcal{A}}=\emptyset$"],
   r"""Um contramodelo tem de tornar o **antecedente verdadeiro e o consequente falso**. Com $<$: \"todo o número tem um maior\" é verdade, \"há um número maior do que todos\" é falso (capítulo 4).

**Receita para construir**: domínio pequeno ($\{0\}$, $\{0,1\}$) ou $\mathbb{N}$; relações vazias ou cheias para tornar partes falsas ou verdadeiras; justifica com as regras de $\models$.""",
   [r"Aí o consequente é verdadeiro ($y=0$), logo a $\to$ é verdadeira.",
    r"Com $\geq$, $y=0$ serve para todos os $x$: o consequente é verdadeiro.",
    r"Com $P$ vazio o antecedente é falso, logo a $\to$ é verdadeira."],
   r"contramodelo: antecedente V, consequente F."),
 A("L29a", "valida", "3.9", ["(a)", "(b)"],
   r"Para cada proposição, dá uma estrutura onde é verdadeira e outra onde é falsa: (a) $\forall x\,(x=a)$; (b) $\forall x\forall y\,(R(x)\to R(y))$. (folsem.pdf, 3.9)",
   r"domínios pequenos e relações vazias/cheias; se não encontras contramodelo, prova que é válida."),
 Q("L30", "equiv", r"$\phi\Leftrightarrow\psi$ quando $\phi\models\psi$ e $\psi\models\phi$. Qual destas equivalências **vale** sempre?",
   r"$\forall x\,(\phi\land\psi)\Leftrightarrow\forall x\,\phi\land\forall x\,\psi$", [r"$\forall x\,(\phi\lor\psi)\Leftrightarrow\forall x\,\phi\lor\forall x\,\psi$", r"$\exists x\,(\phi\land\psi)\Leftrightarrow\exists x\,\phi\land\exists x\,\psi$", r"$\forall x\exists y\,\phi\Leftrightarrow\exists y\forall x\,\phi$"],
   r"""As equivalências da proposicional continuam a valer. As novas:

- **De Morgan**: $\neg\forall x\,\phi\Leftrightarrow\exists x\,\neg\phi$; $\neg\exists x\,\phi\Leftrightarrow\forall x\,\neg\phi$.
- $\forall$ distribui por $\land$; $\exists$ distribui por $\lor$ (**não** ao contrário).
- Quantificadores iguais trocam; diferentes não.

Contraexemplos em $\mathbb{N}$ com $\phi=\mathit{Par}(x)$, $\psi=\mathit{Impar}(x)$: $\forall x\,(\phi\lor\psi)$ é verdadeira mas $\forall x\,\phi\lor\forall x\,\psi$ é falsa; $\exists x\,\phi\land\exists x\,\psi$ é verdadeira mas $\exists x\,(\phi\land\psi)$ é falsa.""",
   [r"$\forall$ não distribui por $\lor$: todo o número é par ou ímpar, mas nem todos são pares nem todos ímpares.",
    r"$\exists$ não distribui por $\land$: há pares e há ímpares, mas nenhum é as duas coisas.",
    r"Quantificadores diferentes não trocam (capítulo 4, $<$ em $\mathbb{N}$)."],
   r"$\forall$/$\land$ e $\exists$/$\lor$ distribuem; o resto não."),
 Q("L31", "equiv", r"Se $x$ **não é livre** em $\psi$, a que é equivalente $\forall x\,(\phi\to\psi)$?",
   r"$\exists x\,\phi\to\psi$", [r"$\forall x\,\phi\to\psi$", r"$\exists x\,(\phi\to\psi)$", r"$\phi\to\forall x\,\psi$"],
   r"""Quando $x$ não é livre numa parte, o quantificador pode entrar e sair dela. Com $\land$ e $\lor$, e no **consequente** de uma $\to$, fica igual. No **antecedente**, **troca**:
$$\forall x\,(\phi\to\psi)\Leftrightarrow\forall x\,(\neg\phi\lor\psi)\Leftrightarrow\forall x\,\neg\phi\lor\psi\Leftrightarrow\neg\exists x\,\phi\lor\psi\Leftrightarrow\exists x\,\phi\to\psi.$$
O $\neg$ escondido no antecedente troca $\forall$ por $\exists$ (De Morgan). Em português: \"para todo o $x$, se $x$ é P então chove\" = \"se algum $x$ é P, então chove\".""",
   [r"Esqueceste-te de trocar o quantificador: o antecedente tem um $\neg$ escondido.",
    r"$\exists x\,(\phi\to\psi)$ é equivalente a $\forall x\,\phi\to\psi$, não a esta.",
    r"O quantificador estava sobre $\phi$, não sobre $\psi$ (e $x$ nem é livre em $\psi$)."],
   r"quantificador a sair do antecedente troca."),
 A("L31a", "equiv", "3.11", ["(a)"],
   r"Mostra que $\forall x\,(\phi\lor\psi)$ e $\forall x\,\phi\lor\forall x\,\psi$ não são equivalentes: dá uma linguagem, $\phi$, $\psi$ e uma estrutura. (folsem.pdf, 3.11 a)",
   r"não equivalentes = uma estrutura onde uma é V e a outra F."),
])

# ═══════════════════════ 6 · Substituir e arrumar ═══════════════════════
cap("06-substituicao-prenex", "6 · Substituir variáveis e pôr os quantificadores à frente",
 r"Duas operações sintáticas que vais usar em tudo o que falta: trocar uma variável por um termo (as regras de dedução fazem-no) e arrumar a fórmula com os quantificadores à frente (a programação lógica precisa disso).", [
 Q("L32", "subst", r"$\phi[t/x]$ troca $x$ por $t$. Com $\phi=\forall x\,(P(x)\land Q(x))\to(\neg P(x)\lor Q(y))$, quanto é $\phi[f(x,y)/x]$?",
   r"$\forall x\,(P(x)\land Q(x))\to(\neg P(f(x,y))\lor Q(y))$", [r"$\forall x\,(P(f(x,y))\land Q(f(x,y)))\to(\neg P(f(x,y))\lor Q(y))$", r"$\forall x\,(P(f(x,y))\land Q(f(x,y)))\to(\neg P(x)\lor Q(y))$", r"$\forall x\,(P(x)\land Q(x))\to(\neg P(f(x,y))\lor Q(f(x,y)))$"],
   r"""$\phi[t/x]$ troca **só as ocorrências livres** de $x$. As ligadas ficam, porque são de outro \"$x$\" (o do quantificador).

**Procedimento**: (1) marca as ocorrências livres de $x$ (aqui só a de $\neg P(x)$); (2) troca só essas.""",
   [r"Trocaste também as ligadas, dentro do $\forall x$.", r"Trocaste as ligadas e deixaste a livre: é o contrário.", r"O $y$ não é o $x$: não se troca."],
   r"$\phi[t/x]$: só as ocorrências livres."),
 Q("L33", "subst", r"Agora $\phi=\forall y\,(\neg P(x)\lor Q(y))$. É $x$ **substituível** por $f(x,y)$ em $\phi$?",
   r"não: o $y$ de $f(x,y)$ ficaria ligado pelo $\forall y$", [r"sim: o $x$ é livre em $\phi$, por isso pode trocar-se", r"sim: só haveria problema se fosse o $x$ a ficar ligado", r"não: $x$ só pode ser trocado por variáveis"],
   r"""$\phi[f(x,y)/x]=\forall y\,(\neg P(f(x,y))\lor Q(y))$. O $y$ de $f(x,y)$, que era livre, ficou **capturado** pelo $\forall y$: o significado mudou.

$x$ é **substituível** por $t$ em $\phi$ se nenhuma ocorrência livre de $x$ está no alcance de um $\forall y$/$\exists y$ com $y$ uma variável de $t$. As regras de dedução (capítulo 7) só deixam substituir quando é substituível.""",
   [r"Ser livre é necessário, mas falta ver a captura das variáveis de $t$.",
    r"O problema é precisamente uma variável **do termo** ficar ligada.",
    r"Pode trocar-se por qualquer termo, desde que não haja captura."],
   r"substituível = nenhuma variável de $t$ fica capturada."),
 Q("L34", "prenex", r"Uma fórmula está em **forma normal prenex** se todos os quantificadores estão à frente de uma parte sem quantificadores. Qual destas está em forma prenex?",
   r"$\forall x\exists y\,(P(x)\to Q(y))$", [r"$\forall x\,P(x)\to\exists y\,Q(y)$", r"$\neg\forall x\,P(x)$", r"$\exists x\,(P(x)\land\forall y\,Q(y))$"],
   r"""Forma prenex: $Q_1x_1\dots Q_nx_n\,\phi$, com $\phi$ **sem** quantificadores. Toda a fórmula é equivalente a uma em forma prenex.

**Procedimento**:

1. Elimina $\to$: $\phi\to\psi\Leftrightarrow\neg\phi\lor\psi$.
2. **Renomeia** as ligadas, para nenhuma variável ser livre e ligada e cada uma ser quantificada uma vez.
3. Puxa os quantificadores para fora: $\neg\forall\to\exists\neg$, $\neg\exists\to\forall\neg$, e $\forall x\,\psi\circ\phi\to\forall x\,(\psi\circ\phi)$ (o passo 2 garante que $x$ não é livre em $\phi$).""",
   [r"Os quantificadores estão dentro dos dois lados da $\to$.", r"O $\neg$ está à frente do $\forall$: o quantificador não está no início.", r"O $\forall y$ está dentro do $\land$."],
   r"prenex: todos os quantificadores à frente."),
 Q("L35", "prenex", r"Ao puxar o quantificador de $\neg\forall x\,P(x)\lor\psi$ ($x$ não livre em $\psi$), o que fica?",
   r"$\exists x\,(\neg P(x)\lor\psi)$", [r"$\forall x\,(\neg P(x)\lor\psi)$", r"$\neg\forall x\,(P(x)\lor\psi)$", r"$\exists x\,\neg(P(x)\lor\psi)$"],
   r"""Primeiro tira-se o $\neg$ de cima do quantificador: $\neg\forall x\,P(x)\Leftrightarrow\exists x\,\neg P(x)$. Depois puxa-se o $\exists x$ por cima do $\lor$ (permitido, $x$ não é livre em $\psi$).

Erro típico: puxar um quantificador por cima de um $\neg$ sem o trocar.""",
   [r"Passou por cima do $\neg$ sem trocar $\forall$ por $\exists$.",
    r"O $\neg$ ficou a negar também $\psi$, que antes não estava negado.",
    r"O $\neg$ passou a negar a disjunção inteira; muda o significado."],
   r"$\neg$ por cima: troca o quantificador antes de o puxar."),
 Q("L36", "prenex", r"Forma prenex de $\forall x\,(P(x,x)\land(\forall y\,P(x,y)\lor\exists y\,\neg P(y,y)))\land G(x,0)$. O que fazes **primeiro**?",
   r"renomeias as ligadas: o $x$ ligado e o segundo $y$", [r"puxas logo o $\forall x$ para fora, por cima do $\land$", r"trocas o $x$ livre de $G(x,0)$ por uma variável nova", r"juntas os dois $y$ num só $\forall y$ à frente"],
   r"""O $x$ é **livre** em $G(x,0)$ e **ligado** no resto; o $y$ é quantificado **duas vezes**. Se puxasses o $\forall x$ sem renomear, ele capturava o $x$ de $G$.

1. Renomeia as ligadas ($x\mapsto w$, segundo $y\mapsto z$): $\forall w\,(P(w,w)\land(\forall y\,P(w,y)\lor\exists z\,\neg P(z,z)))\land G(x,0)$.
2. Puxa $\forall w$, depois $\forall y$, depois $\exists z$:
$$\forall w\forall y\exists z\,((P(w,w)\land(P(w,y)\lor\neg P(z,z)))\land G(x,0)).$$

A forma prenex não é única: depende da ordem em que puxas.""",
   [r"O $\forall x$ capturava o $x$ livre de $G(x,0)$ e mudava o significado.",
    r"As livres não se renomeiam: renomear uma livre muda a fórmula.",
    r"São dois quantificadores diferentes ($\forall$ e $\exists$), sobre partes diferentes."],
   r"prenex: elimina $\to$, renomeia ligadas, puxa."),
 A("L36a", "prenex", "A13.16", [None],
   r"Encontra uma forma normal prenex de $\forall x\,R(x,y)\land\exists y\,(\neg(\forall z\,(R(y,z)\to Q(u,y))))$. (Aula 13, slide 16)",
   r"o $y$ aparece livre e ligado: renomeia o ligado."),
])

# ═══════════════════════ 7 · Dedução natural ═══════════════════════
cap("07-deducao", "7 · Provar sem olhar para estruturas: dedução natural",
 r"Provar $\Gamma\models\phi$ pela definição obriga a pensar em todas as estruturas. A dedução natural de 1.ª ordem é a de sempre mais seis regras: duas para $=$, duas para $\forall$, duas para $\exists$.", [
 Q("L37", "dn", r"Porque é que se usa dedução natural em vez de verificar $\Gamma\models\phi$ diretamente?",
   r"uma dedução é finita e, como DN é correta, dá $\Gamma\models\phi$", [r"porque as tabelas de verdade de 1.ª ordem são grandes demais", r"porque $\models$ não está definido com quantificadores", r"porque a dedução natural encontra sozinha os contramodelos que faltam"],
   r"""$\Gamma\models\phi$ fala de **todas** as estruturas (infinitas). Uma dedução $\Gamma\vdash\phi$ é uma lista finita de passos, verificável à mão. A **correção** (capítulo 8) garante que $\Gamma\vdash\phi$ implica $\Gamma\models\phi$.

As regras novas:

| Regra | De | Conclui | Condição |
|:--|:--|:--|:--|
| $=$I | --- | $t=t$ | --- |
| $=$E | $t_1=t_2$, $\phi[t_1/x]$ | $\phi[t_2/x]$ | substituível |
| $\forall$E | $\forall x\,\phi$ | $\phi[t/x]$ | substituível |
| $\forall$I | caixa $\boxed{v}$ que acaba em $\phi[v/x]$ | $\forall x\,\phi$ | $v$ nova |
| $\exists$I | $\phi[t/x]$ | $\exists x\,\phi$ | substituível |
| $\exists$E | $\exists x\,\phi$ e caixa $\boxed{v}\ \phi[v/x]\dots\psi$ | $\psi$ | $v$ nova, fora de $\psi$ |""",
   [r"Não há tabelas de verdade em 1.ª ordem: há infinitas estruturas.",
    r"$\models$ está definido (capítulos 4 e 5); só é difícil de verificar.",
    r"Uma dedução mostra que algo se segue; contramodelos mostram o contrário."],
   r"DN: finita, e correta."),
 Q("L38", "igual", r"Tens $t_1=t_2$ e $P(t_1,t_1)$. Podes concluir $P(t_2,t_1)$ numa linha?",
   r"sim, por $=$E com $\phi=P(x,t_1)$: troca só uma ocorrência", [r"não: a $=$E obriga a trocar todas as ocorrências de $t_1$", r"só depois de deduzir $t_2=t_1$ com $=$I", r"só se $t_1$ e $t_2$ forem variáveis, e não termos compostos"],
   r"""$=$E: de $t_1=t_2$ e $\phi[t_1/x]$ conclui-se $\phi[t_2/x]$. Escolhendo $\phi$, escolhes **que ocorrências** trocar: as que têm $x$. Com $\phi=P(x,t_1)$: $\phi[t_1/x]=P(t_1,t_1)$ e $\phi[t_2/x]=P(t_2,t_1)$.

Exemplo dos slides, **simetria**: com $\phi$ = ($x=t_1$),

```{.fitch seq="t1 = t2 |- t2 = t1"}
t1 = t2
---
t1 = t1 ; =I
t2 = t1 ; =E, 1, 2
```""",
   [r"Trocas as ocorrências que o $\phi$ marcar com $x$; podem ser algumas.",
    r"Não precisas: $=$E aplica-se diretamente a $t_1=t_2$.",
    r"$=$E vale para quaisquer termos."],
   r"$=$E troca as ocorrências que escolheres."),
 Q("L39", "forall", r"Premissas $P(t)$ e $\forall x\,(P(x)\to\neg Q(x))$. Que tiras em dois passos?",
   r"$\neg Q(t)$: $\forall$E com $x:=t$, depois $\to$E", [r"$\neg Q(x)$: $\forall$E sem trocar a variável, depois $\to$E", r"$\forall x\,\neg Q(x)$: $\to$E aplicada dentro do $\forall$", r"nada: $\forall$E só instancia com variáveis novas"],
   r"""**$\forall$E** (instanciar): de $\forall x\,\phi$ tira-se $\phi[t/x]$ para **qualquer** termo $t$. Se vale para todos, vale para $t$.

```{.fitch seq="P(t), forall x (P(x) -> ~Q(x)) |- ~Q(t)"}
P(t)
forall x (P(x) -> ~Q(x))
---
P(t) -> ~Q(t) ; AE, 2
~Q(t) ; ->E, 3, 1
```""",
   [r"Com $x$ não ligas ao $P(t)$ que tens: instancia com o termo de que precisas.",
    r"Não há regra que aplique $\to$E dentro de um $\forall$; e só sabes $P(t)$, não $P$ de todos.",
    r"$\forall$E aceita qualquer termo; \"nova\" é a condição do $\forall$I e do $\exists$E."],
   r"$\forall$E: instancia no termo que te serve."),
 Q("L40", "forall", r"Porque é que $P(v)\vdash\forall x\,P(x)$ **não** se deduz com $\forall$I?",
   r"$v$ aparece na premissa: não é nova, e o raciocínio não vale para todos", [r"porque falta aplicar $\forall$E à premissa $P(v)$ primeiro", r"porque a caixa de $\forall$I tem de abrir com uma hipótese", r"porque $\forall$I só generaliza constantes, não variáveis"],
   r"""**$\forall$I** (generalizar): abre uma caixa com uma variável **nova** $\boxed{v}$, que não aparece em nenhuma linha anterior acessível (premissas incluídas). Se lá dentro chegas a $\phi[v/x]$, concluis $\forall x\,\phi$. Como sobre $v$ não sabes nada, o raciocínio serve para **qualquer** objeto.

Na caixa de $\forall$I **não** há hipótese: a primeira linha já é um passo justificado.

```{.fitch seq="forall x (P(x) -> Q(x)), forall x P(x) |- forall x Q(x)"}
forall x (P(x) -> Q(x))
forall x P(x)
---
|> [v] P(v) -> Q(v) ; AE, 1
|  P(v) ; AE, 2
|  Q(v) ; ->E, 3, 4
forall x Q(x) ; AI, 3-5
```""",
   [r"$P(v)$ não tem $\forall$; o problema é $v$ não ser nova.",
    r"A caixa de $\forall$I não tem hipótese (a de $\exists$E é que tem).",
    r"Generaliza uma variável nova; constantes têm significado fixo."],
   r"$\forall$I: caixa $\boxed{v}$ com $v$ nova."),
 Q("L41", "exists", r"$\forall x\,(P(x)\to Q(x)),\ \exists x\,P(x)\vdash\exists x\,Q(x)$. Na caixa do $\exists$E (com $\boxed{v}\ P(v)$), onde fica o $\exists$I?",
   r"dentro da caixa, para a linha que sai já não ter $v$", [r"fora, depois de fechar a caixa em $Q(v)$", r"antes de abrir a caixa, logo a seguir às premissas", r"não há: $\forall$E com $x:=x$ já dá $\exists x\,Q(x)$"],
   r"""**$\exists$I**: de $\phi[t/x]$ tira-se $\exists x\,\phi$ ($t$ é a testemunha).

**$\exists$E**: de $\exists x\,\phi$ sabes que **algum** objeto cumpre $\phi$, mas não qual. Dás-lhe um nome novo $v$, supões $\phi[v/x]$ numa caixa e deduzes $\psi$. Se $v$ **não aparece em $\psi$**, $\psi$ sai da caixa. É como $\lor$E com um caso por objeto.

```{.fitch seq="forall x (P(x) -> Q(x)), exists x P(x) |- exists x Q(x)"}
forall x (P(x) -> Q(x))
exists x P(x)
---
|> [v] P(v)
|  P(v) -> Q(v) ; AE, 1
|  Q(v) ; ->E, 4, 3
|  exists x Q(x) ; EI, 5
exists x Q(x) ; EE, 2, 3-6
```""",
   [r"$Q(v)$ tem $v$: não pode sair da caixa do $\exists$E.",
    r"Antes da caixa não tens nenhum objeto com $P$.",
    r"$\forall$E dá $P(x)\to Q(x)$, sem nenhum $\exists$; falta saber que algum $x$ é $P$."],
   r"o $\exists$I fica dentro da caixa do $\exists$E."),
 Q("L42", "exists", r"Tens uma premissa $\exists x\,\phi$ e outra $\forall x\,\psi$. Por onde começas?",
   r"abres logo a caixa do $\exists$E, com $v$ nova", [r"instancias primeiro o $\forall$, para ter o termo pronto", r"tanto faz a ordem: o resultado é sempre o mesmo", r"abres uma caixa de $\forall$I à volta de tudo"],
   r"""**Procedimento (dedução de 1.ª ordem)**:

1. Premissa $\exists x\,\phi$: abre **logo** a caixa de $\exists$E com $v$ nova (antes de instanciar os $\forall$, para $v$ ser mesmo nova).
2. Premissa $\forall x\,\phi$: instancia com $\forall$E no termo de que precisas (normalmente o $v$).
3. Conclusão $\forall x\,\psi$: caixa $\boxed{v}$ que acaba em $\psi[v/x]$.
4. Conclusão $\exists x\,\psi$: encontra um termo $t$ e prova $\psi[t/x]$.
5. O resto: as regras proposicionais ($\to$I, $\neg$I, RA...).""",
   [r"Se instancias primeiro com $v$, o $v$ já não é novo quando abres o $\exists$E.",
    r"A ordem conta, por causa da condição \"$v$ nova\".",
    r"Só abres $\forall$I se a conclusão for um $\forall$."],
   r"$\exists$E primeiro, depois $\forall$E com o mesmo $v$."),
 Q("L43", "exists", r"$\exists x\forall y\,P(x,y)\vdash\forall y\exists x\,P(x,y)$ (folproofs 4.3 g). Como se organizam as caixas?",
   r"$\boxed{u}$ por fora; lá dentro o $\exists$E, com o $\exists$I dentro dele", [r"$\boxed{u}$ por fora e o $\exists$I depois de fechar a caixa do $\exists$E", r"uma só caixa, com $u$ a fazer de testemunha e de variável nova", r"sem caixas: $\forall$E e $\exists$I chegam"],
   r"""A conclusão é $\forall y\,\dots$: abre $\boxed{u}$ e tens de chegar a $\exists x\,P(x,u)$. Lá dentro abre o $\exists$E da premissa ($\boxed{v}\ \forall y\,P(v,y)$), instancia em $u$ e faz $\exists$I **dentro** da caixa de $v$:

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

(Também funciona com o $\exists$E por fora e a caixa $\boxed{u}$ lá dentro: o que sai, $\forall y\exists x\,P(x,y)$, não tem $v$.)""",
   [r"Fora da caixa do $\exists$E não podes usar $P(v,u)$: tem $v$.",
    r"$u$ e $v$ fazem papéis diferentes: $v$ é o objeto do $\exists$, $u$ é o \"qualquer\" do $\forall$.",
    r"Sem caixas não consegues usar a premissa $\exists$ nem concluir o $\forall$."],
   r"a caixa do que se conclui por fora; $\exists$I dentro do $\exists$E."),
 Q("L44", "exists", r"E ao contrário: $\forall y\exists x\,P(x,y)\vdash\exists x\forall y\,P(x,y)$?",
   r"não se deduz: em $\mathbb{N}$ com $P(x,y)$ = $x>y$ a premissa vale e a conclusão não", [r"deduz-se, trocando a ordem das caixas da pergunta anterior", r"deduz-se, porque quantificadores iguais podem trocar de lugar", r"não se deduz, porque $\forall$E não se aplica a fórmulas com $\exists$"],
   r"""\"Para todo o $y$ há um $x>y$\" é verdade em $\mathbb{N}$; \"há um $x$ maior do que todos\" é falso. Então $\forall y\exists x\,P\not\models\exists x\forall y\,P$.

E porque é que isso mostra que **não há dedução**? Porque a DN é **correta**: se houvesse dedução, teria de ser consequência semântica. É o assunto do capítulo seguinte.

(Se tentares deduzir, ficas preso: precisas de um $x$ escolhido **antes** do $\forall y$, e o $\exists$E só dá um $x$ por cada $y$.)""",
   [r"A caixa de $\boxed{u}$ teria de ficar dentro do $\exists$E, e o $v$ dependia de $u$: não funciona.",
    r"$\forall$ e $\exists$ são quantificadores **diferentes**: não trocam.",
    r"$\forall$E aplica-se a qualquer $\forall x\,\phi$, tenha $\phi$ o que tiver."],
   r"não se deduz → mostra um contramodelo (pela correção)."),
 A("L44a", "exists", "A14.24", ["(d)"],
   r"Mostra por dedução natural: $\forall x\,(Q(x)\to R(x)),\ \exists x\,(P(x)\land Q(x))\vdash\exists x\,(P(x)\land R(x))$. (Aula 14, slide 24 d)",
   r"$\exists$E primeiro; $\forall$E no mesmo $v$; $\exists$I dentro da caixa."),
 Q("L45", "dneq", r"$\phi\dashv\vdash\psi$ quer dizer $\phi\vdash\psi$ e $\psi\vdash\phi$. Como se deduz $\neg\forall x\,\phi\vdash\exists x\,\neg\phi$?",
   r"por RA: supõe-se $\neg\exists x\,\neg\phi$ e chega-se a $\forall x\,\phi$", [r"com $\forall$E aplicado diretamente à premissa $\neg\forall x\,\phi$", r"com $\exists$I a partir de $\neg\phi[t/x]$, com $t$ qualquer", r"não se deduz: só vale como equivalência semântica"],
   r"""As equivalências semânticas do capítulo 5 têm versão dedutiva. Esta faz-se por **redução ao absurdo**: supõe $\neg\exists x\,\neg\phi$; numa caixa $\boxed{u}$, supõe $\neg\phi[u/x]$, tira $\exists x\,\neg\phi$ e $\mathbf{F}$, logo $\phi[u/x]$ (RA); fecha com $\forall$I e choca com a premissa.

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
```""",
   [r"A premissa é uma negação, não um $\forall$: $\forall$E não se aplica.",
    r"Não tens $\neg\phi[t/x]$ para nenhum $t$: é isso que a RA tem de produzir.",
    r"Deduz-se (acima); aliás, pela completude, tudo o que é consequência se deduz."],
   r"$\neg\forall\vdash\exists\neg$ por RA, com caixa $\boxed{u}$."),
])

# ═══════════════════════ 8 · ⊢ e ⊨ ═══════════════════════
cap("08-correcao-completude", "8 · Deduzir e ser verdade são a mesma coisa",
 r"Tens dois mundos: o sintático ($\vdash$, deduções) e o semântico ($\models$, estruturas). As Aulas 16–17 provam que coincidem. Na prática, isto diz-te que método usar.", [
 Q("L46", "corr", r"A **correção** da DN de 1.ª ordem diz que:",
   r"se $\Sigma\vdash\phi$, então $\Sigma\models\phi$", [r"se $\Sigma\models\phi$, então $\Sigma\vdash\phi$", r"se $\Sigma\models\phi$, então $\Sigma\not\models\neg\phi$", r"toda a fórmula satisfazível é teorema"],
   r"""- **Correção** (integridade): o que se deduz é verdade. $\Sigma\vdash\phi\Rightarrow\Sigma\models\phi$; todo o teorema é válido.
- **Completude**: o que é verdade deduz-se. $\Sigma\models\phi\Rightarrow\Sigma\vdash\phi$.

**Uso nas práticas**: para $\Sigma\models\phi$ chega uma dedução (correção). Para $\Sigma\nvdash\phi$ chega um contramodelo (correção, pela contrarrecíproca).""",
   [r"Isso é a completude (o sentido contrário).",
    r"Não é a correção; e é falso quando $\Sigma$ não tem modelos.",
    r"Teorema = válida; satisfazível é muito menos."],
   r"correção: $\vdash\Rightarrow\models$; completude: $\models\Rightarrow\vdash$."),
 Q("L47", "corr", r"A prova da correção é por indução. Em quê?",
   r"no número de passos: cada passo é consequência das premissas abertas nele", [r"na estrutura da fórmula final $\phi$, conectivo a conectivo", r"no tamanho do domínio das estruturas, começando em 1", r"no número de variáveis livres das premissas de $\Sigma$"],
   r"""Mostra-se que a fórmula de **cada passo** é consequência semântica das premissas e hipóteses **abertas** nesse passo. No último passo isso é $\Sigma\models\phi$.

- **Base**: um passo só é uma premissa (consequência de si própria) ou $t=t$ por $=$I, verdadeira sempre ($s(t)=s(t)$).
- **Passo**: vê-se regra a regra. Ex. $\to$E: se $\mathcal{A}\models_s\phi_i$ para as premissas, então $\mathcal{A}\models_s\phi\to\theta$ e $\mathcal{A}\models_s\phi$, e pela regra 6 $\mathcal{A}\models_s\theta$.""",
   [r"A indução é sobre a dedução, não sobre a fórmula.",
    r"O domínio não entra na indução; as estruturas são quaisquer.",
    r"As variáveis livres não são a medida da indução."],
   r"correção: indução nos passos da dedução."),
 Q("L48", "corr", r"No caso $\exists$E da prova: há $b\in A$ com $\mathcal{A}\models_{s[b/x]}\phi$ e usa-se $s'=s[b/v]$. Porque é que é essencial $v$ ser **nova**?",
   r"$s'$ só muda $v$, que não está nas premissas nem em $\theta$, logo tudo se mantém", [r"para $v$ ficar com o mesmo valor que $x$ tem em $s$", r"porque, se $v$ ocorresse em $\theta$, o domínio teria de ser infinito", r"para o $\exists$E poder ser obtido a partir das outras regras"],
   r"""O raciocínio:

1. $\mathcal{A}\models_s\exists x\,\phi$: há $b$ com $\mathcal{A}\models_{s[b/x]}\phi$.
2. $s'=s[b/v]$; logo $\mathcal{A}\models_{s'}\phi[v/x]$.
3. O valor de uma fórmula só depende das suas variáveis livres. $v$ não está nas premissas, logo $s'$ ainda as satisfaz.
4. Pela hipótese de indução, $\mathcal{A}\models_{s'}\theta$.
5. $v$ não está em $\theta$, logo $\mathcal{A}\models_s\theta$.

Sem $v$ nova, o passo 3 ou o 5 falhavam. O $\forall$I é parecido.""",
   [r"$v$ fica com o valor $b$ (a testemunha), não com $s(x)$.",
    r"O tamanho do domínio não entra.",
    r"$\exists$E é uma regra base; a condição serve para a prova da correção funcionar."],
   r"$v$ nova = mudar $v$ não estraga premissas nem conclusão."),
 Q("L49", "corr", r"$(\forall x\,\phi\to\forall x\,\psi)\to\forall x\,(\phi\to\psi)$ é teorema? (folproofs 4.6 b)",
   r"não: em $\{1,2\}$ com $P=\{1\}$, $Q=\emptyset$ é falsa", [r"sim: é a 4.6 (a) com os lados trocados", r"sim, porque é verdadeira no domínio $\{0\}$", r"não se sabe sem tentar todas as deduções"],
   r"""Escolhe $\phi=P(x)$, $\psi=Q(x)$ e $\mathcal{A}=(\{1,2\})$ com $P^{\mathcal{A}}=\{1\}$, $Q^{\mathcal{A}}=\emptyset$.

- $\forall x\,P(x)$ é falsa ($2\notin P$), logo $\forall x\,P(x)\to\forall x\,Q(x)$ é verdadeira.
- $\forall x\,(P(x)\to Q(x))$ é falsa: $1\in P$, $1\notin Q$.

Antecedente V, consequente F: não é válida. **Pela correção, não é teorema.**

**Receita (4.6)**: teorema → dedução; não teorema → $\phi,\psi$ concretas e uma estrutura pequena onde falha.""",
   [r"Trocar os lados de uma implicação não preserva a validade.",
    r"Ser verdadeira numa estrutura não chega: teorema = válida = em todas.",
    r"Não é preciso: um contramodelo e a correção decidem."],
   r"não teorema = contramodelo + correção."),
 A("L49a", "corr", "4.6", ["(h)"],
   r"$\forall x\exists y\,\psi\to\exists y\forall x\,\psi$ é teorema, para quaisquer $\psi$? Justifica com uma dedução ou com uma linguagem, uma $\psi$ e uma estrutura onde é falsa. (folproofs.pdf, 4.6 h)",
   r"ordem dos quantificadores: procura um contramodelo."),
 Q("L50", "cons", r"Um conjunto $\Sigma$ é **inconsistente** quando:",
   r"$\Sigma\vdash\mathbf{F}$, e então $\Sigma\vdash\psi$ para toda a $\psi$", [r"$\Sigma$ não tem nenhum modelo com domínio finito", r"$\Sigma$ contém uma fórmula $\phi$ e também $\neg\phi$", r"há pelo menos uma fórmula $\phi$ com $\Sigma\nvdash\phi$"],
   r"""$\Sigma$ é **consistente** se **não** há dedução $\Sigma\vdash\mathbf{F}$; senão é inconsistente. De $\mathbf{F}$ tira-se tudo ($\mathbf{F}$E).

Dois lemas que a completude usa:

- $\Sigma\cup\{\neg\phi\}$ é inconsistente sse $\Sigma\vdash\phi$ ($\Rightarrow$ por RA; $\Leftarrow$ por $\mathbf{F}$I);
- **lema da dedução**: $\Sigma\cup\{\phi\}\vdash\psi$ sse $\Sigma\vdash\phi\to\psi$.

Um $\Sigma$ consistente é **maximal** se, para toda a $\phi$, $\phi\in\Sigma$ ou $\neg\phi\in\Sigma$.""",
   [r"Inconsistência é sintática ($\vdash$); e há conjuntos consistentes só com modelos infinitos.",
    r"Isso basta para ser inconsistente, mas não é preciso: $\{p, p\to\neg p\}$ é inconsistente sem ter $\phi$ e $\neg\phi$ lá dentro.",
    r"Isso é o contrário: um conjunto inconsistente deduz tudo."],
   r"inconsistente = $\vdash\mathbf{F}$."),
 Q("L51", "cons", r"$\Delta$ é maximal consistente e $\Delta\vdash\theta$. O que podes concluir? (folproofs 4.9)",
   r"$\theta\in\Delta$", [r"$\neg\theta\in\Delta$", r"$\theta\in\Delta$, mas só se $\theta$ for atómica", r"nada: $\theta$ pode não estar em $\Delta$"],
   r"""Por absurdo: se $\theta\notin\Delta$, por ser maximal, $\neg\theta\in\Delta$. Então $\Delta\vdash\neg\theta$ e $\Delta\vdash\theta$, e $\mathbf{F}$I dá $\Delta\vdash\mathbf{F}$: inconsistente. Logo $\theta\in\Delta$.

Um maximal consistente é **fechado para $\vdash$**. Daí: $\phi\land\psi\in\Delta$ sse os dois estão; $\phi\notin\Delta$ sse $\neg\phi\in\Delta$. É o que a prova da completude usa.""",
   [r"$\neg\theta$ e $\theta$ juntos tornavam $\Delta$ inconsistente.",
    r"Vale para qualquer fórmula.",
    r"Ser maximal obriga a ter $\theta$ ou $\neg\theta$, e $\neg\theta$ é impossível."],
   r"maximal consistente é fechado para $\vdash$."),
 Q("L52", "compl", r"O teorema da completude, \"se $\Sigma\models\phi$ então $\Sigma\vdash\phi$\", é equivalente a:",
   r"todo o conjunto consistente é satisfazível", [r"todo o conjunto satisfazível é consistente", r"toda a fórmula válida é uma proposição", r"todo o conjunto consistente é um conjunto finito"],
   r"""**(2) $\Rightarrow$ (1)**: se $\Sigma\models\phi$, nada satisfaz $\Sigma\cup\{\neg\phi\}$. Por (2) é inconsistente; pelo lema, $\Sigma\vdash\phi$.

**(1) $\Rightarrow$ (2)**, pela contrarrecíproca: se $\Sigma\cup\{\phi\}$ não é satisfazível, $\Sigma\models\neg\phi$, e por (1) $\Sigma\vdash\neg\phi$. Então $\Sigma\cup\{\phi\}$ é inconsistente.

Prova-se (2): dado $\Sigma$ consistente, **constrói-se** um modelo. É a prova de Henkin.""",
   [r"Isso é a correção, vista do outro lado.",
    r"Não tem relação com a completude.",
    r"Consistente não quer dizer finito."],
   r"completude ⇔ consistente ⇒ satisfazível."),
 Q("L53", "compl", r"Na prova de Henkin acrescentam-se constantes novas $c_0,c_1,\dots$ e fórmulas $\exists x\,\phi\to\phi[c/x]$. Para quê?",
   r"para cada $\exists$ verdadeiro ter um termo que seja a testemunha", [r"para o domínio da estrutura construída ficar finito", r"para tirar os $\exists$ das fórmulas de $\Sigma$ antes de começar", r"para nenhuma variável ter de ser, ela própria, um elemento do domínio"],
   r"""O modelo vai ser feito **de termos**. Mas só com os termos de $\mathcal{L}$ pode não chegar: $\{\exists x\,P(x)\}\cup\{\neg P(t): t \text{ termo}\}$ é consistente, e nenhum termo seria testemunha.

Por isso: (i) $\Sigma$ continua consistente com as constantes novas; (ii) juntam-se as **testemunhas** $\theta_n=\exists x_n\,\phi_n\to\phi_n[c_n/x_n]$ (cada $c_n$ nova), e continua consistente; (iii) completa-se até **maximal**: para cada fórmula $\psi_{n+1}$, junta-se $\psi_{n+1}$ se fica consistente, senão $\neg\psi_{n+1}$.

![](assets/guia-logica/completude_henkin.svg)""",
   [r"O domínio é feito de classes de termos, que em geral são infinitas.",
    r"As fórmulas de $\Sigma$ não mudam; juntam-se fórmulas novas.",
    r"As variáveis são elementos: $s_\Delta(x)=[x]$."],
   r"Henkin: testemunhas $\exists x\,\phi\to\phi[c/x]$, depois maximal."),
 Q("L54", "compl", r"A estrutura $\mathcal{A}_\Delta$ da prova: qual é o domínio?",
   r"as classes $[t]$ dos termos, juntando $t_1,t_2$ se $t_1=t_2\in\Delta$", [r"os números naturais, com as operações usuais", r"as fórmulas de $\Delta$, uma por elemento", r"as constantes novas $c_0,c_1,\dots$ e mais nada"],
   r"""$t_1\sim t_2$ sse $t_1=t_2\in\Delta$ (é de equivalência porque $\Delta$ é fechado para $\vdash$). E:

- $R^{\mathcal{A}_\Delta}=\{([t_1],\dots,[t_n])\mid R(t_1,\dots,t_n)\in\Delta\}$;
- $f^{\mathcal{A}_\Delta}([t_1],\dots)=[f(t_1,\dots)]$, $c^{\mathcal{A}_\Delta}=[c]$, $s_\Delta(x)=[x]$.

**Lema 2**: $s_\Delta(t)=[t]$. **Lema 3**: $\mathcal{A}_\Delta\models_{s_\Delta}\psi$ sse $\psi\in\Delta$ (por indução; no $\forall$ usa as testemunhas). Restringindo a $\mathcal{L}$, satisfaz $\Sigma$. Fim da prova.""",
   [r"O modelo constrói-se com a sintaxe, não com números.",
    r"Os elementos são objetos (classes de termos); as fórmulas dizem que relações valem.",
    r"Todos os termos entram (variáveis e funções também), não só as constantes novas."],
   r"modelo de Henkin: elementos = classes de termos."),
 A("L54a", "cons", "4.10", [None],
   r"$\Sigma$ (de proposições de $\mathcal{L}$) é **completo** se, para toda a proposição $\psi$, $\psi\in\Sigma$ ou $\neg\psi\in\Sigma$. Mostra que um $\Sigma$ consistente é completo sse, para toda a proposição $\psi$, se $\psi\notin\Sigma$ então $\Sigma\cup\{\psi\}$ é inconsistente. (folproofs.pdf, 4.10)",
   r"junta deduções; usa $\neg$I e $\mathbf{F}$I."),
])

# ═══════════════════════ 9 · Forma clausal ═══════════════════════
cap("09-forma-clausal", "9 · Para o computador: a forma clausal",
 r"A programação lógica usa a lógica como linguagem de programação. Primeiro, qualquer fórmula tem de ser posta num formato fixo: cláusulas.", [
 Q("L55", "claus", r"Em programação lógica, o que é \"correr um programa\"?",
   r"provar que uma fórmula é consequência das fórmulas do programa", [r"calcular o valor de uma fórmula numa estrutura dada", r"traduzir as fórmulas do programa para tabelas de verdade", r"encontrar um contramodelo para todas as fórmulas do programa"],
   r"""Um **programa** é um conjunto de fórmulas; **executá-lo** é provar que uma fórmula é teorema (consequência delas). Os sistemas que se usam:

- fórmulas em **forma prenex** com a matriz em **FNC**: **cláusulas**;
- como sistema dedutivo, variantes da **resolução**;
- corretos e completos, e tão poderosos como qualquer linguagem (C, Python, Haskell).""",
   [r"Isso é avaliar $\models_s$ (capítulo 4), não executar um programa.",
    r"Não há tabelas de verdade em 1.ª ordem.",
    r"A resolução procura uma refutação, não um contramodelo."],
   r"programa = fórmulas; executar = provar."),
 Q("L56", "claus", r"A cláusula $\{P(x),Q(x),\neg R(x)\}$ em **notação clausal** é:",
   r"$P(x),Q(x)\leftarrow R(x)$", [r"$R(x)\leftarrow P(x),Q(x)$", r"$P(x),Q(x),\neg R(x)\leftarrow$", r"$P(x)\leftarrow Q(x),R(x)$"],
   r"""Uma **cláusula** de 1.ª ordem é $\forall x_1\dots\forall x_s\,(\alpha_1\lor\dots\lor\alpha_k\lor\neg\beta_1\lor\dots\lor\neg\beta_n)$, com $\alpha_i,\beta_i$ **átomos** e os $\forall$ sobre **todas** as variáveis. Equivale a $(\beta_1\land\dots\land\beta_n)\to(\alpha_1\lor\dots\lor\alpha_k)$.

Notação clausal: $\alpha_1,\dots,\alpha_k\leftarrow\beta_1,\dots,\beta_n$. **Positivos à esquerda, negados à direita sem o $\neg$**; os $\forall$ ficam subentendidos. Um literal ou cláusula é **fechado** se não tem variáveis.""",
   [r"Está ao contrário: os positivos vão para a esquerda.",
    r"O negado vai para a direita, sem o $\neg$.",
    r"$Q(x)$ é positivo: fica à esquerda."],
   r"positivos $\leftarrow$ negados (sem $\neg$)."),
 Q("L57", "skolem", r"Para a forma clausal é preciso tirar os $\exists$. Com $c$ uma constante nova, $\exists x\,P(x)$ e $P(c)$ são equivalentes?",
   r"não, mas uma é satisfazível sse a outra é", [r"sim: $c$ é só um nome para o $x$ que existe", r"não, e $P(c)$ pode ser satisfazível sem $\exists x\,P(x)$ o ser", r"sim, desde que $c$ não apareça em mais nenhuma fórmula"],
   r"""Numa estrutura onde $c$ é um objeto fora de $P$, $\exists x\,P(x)$ pode ser verdadeira e $P(c)$ falsa: **não são equivalentes**. Mas se $\exists x\,P(x)$ é satisfazível, escolhe-se $c^{\mathcal{A}}$ = a testemunha, e $P(c)$ fica satisfeita; e vice-versa.

Em geral (**skolemização**): $\forall y_1\dots y_n\exists x\,\phi$ é satisfazível sse $\forall y_1\dots y_n\,\phi[f(y_1,\dots,y_n)/x]$ o é, com $f$ novo. O $x$ **depende** dos $y$, e $f$ dá-o.

Chega, porque a resolução só prova **insatisfazibilidade**.""",
   [r"Há estruturas onde uma é verdadeira e a outra falsa.",
    r"Se $P(c)$ é verdadeira, $c^{\mathcal{A}}$ é testemunha de $\exists x\,P(x)$.",
    r"Mesmo assim não são equivalentes; só a satisfazibilidade se mantém."],
   r"Skolem preserva a satisfazibilidade, não a equivalência."),
 Q("L58", "skolem", r"Algoritmo, passo 2: em $\forall y\exists x\forall u\exists w\,\phi$, o $w$ é trocado por quê?",
   r"$g(y,u)$, com $g$ um símbolo funcional novo", [r"$g(y)$, com $g$ um símbolo funcional novo", r"$g(u)$, com $g$ um símbolo funcional novo", r"$g(x,y,u)$, com $g$ um símbolo funcional novo"],
   r"""**Algoritmo da forma clausal**:

1. **Prenex**.
2. **Skolemiza**: cada $\exists x_i$ sai e $x_i$ passa a $f_i(\text{os } \forall \text{ **à esquerda** de } \exists x_i)$, com $f_i$ **novo** (sem $\forall$ antes: uma constante nova).
3. **FNC da matriz** ($\neg\neg$, De Morgan, distributividade).
4. **Distribui os $\forall$**: $\forall x\,(\phi\land\psi)\to\forall x\,\phi\land\forall x\,\psi$.
5. **Notação clausal**.

À esquerda de $\exists w$ estão $\forall y$ e $\forall u$ (o $\exists x$ não conta: já foi trocado por $f(y)$).""",
   [r"Faltou o $u$, que também está antes do $\exists w$.",
    r"Faltou o $y$.",
    r"O $x$ é existencial: só os $\forall$ entram."],
   r"Skolem: argumentos = os $\forall$ antes do $\exists$."),
 Q("L59", "skolem", r"E em $\exists x\forall y\,P(x,y)$?",
   r"$\forall y\,P(c,y)$, com $c$ uma constante nova", [r"$\forall y\,P(f(y),y)$, com $f$ um símbolo novo", r"$\forall y\,P(y,y)$, porque $x$ passa a ser $y$", r"$P(c,d)$, com $c$ e $d$ duas constantes novas"],
   r"""Antes do $\exists x$ não há nenhum $\forall$: a função de Skolem tem **0 argumentos**, é uma **constante nova**. Fica $\forall y\,P(c,y)$.

Só se trocam os $\exists$; os $\forall$ ficam (e na notação clausal ficam subentendidos).""",
   [r"$\forall y$ vem depois do $\exists x$: o $x$ não depende de $y$.",
    r"$x$ passaria a depender de $y$ e ainda por cima igual: muda tudo.",
    r"O $\forall y$ não se troca por constante; só os $\exists$."],
   r"$\exists$ sem $\forall$ antes → constante nova."),
 Q("L60", "skolem", r"Em $\forall y\exists x\,(P(x,y)\to Q(f(x)))$, o $x$ passa a:",
   r"$g(y)$: $f$ já existe na fórmula", [r"$f(y)$: é o nome habitual da função de Skolem", r"$c$: há um só quantificador existencial", r"$f(x)$: o $x$ já está dentro de um $f$"],
   r"""Erros típicos: (1) os argumentos são só os $\forall$ **antes** do $\exists$; (2) o símbolo tem de ser **novo**: se a fórmula já usa $f$, chama-lhe $g$; (3) dois $\exists$ diferentes dão dois símbolos diferentes.

Fica $\forall y\,(\neg P(g(y),y)\lor Q(f(g(y))))$, em notação clausal $Q(f(g(y)))\leftarrow P(g(y),y)$.""",
   [r"$f$ já tem significado na fórmula; usá-lo mudava o que se diz.",
    r"Há um $\forall y$ antes: tem de ser uma função de $y$.",
    r"Um termo não se define à custa da própria variável que está a substituir."],
   r"símbolo de Skolem sempre novo."),
 Q("L61", "skolem", r"Slide 13: $\forall x\,(\forall y\,(P(y)\to R(y,x))\to Q(x))$. Que cláusulas saem?",
   r"$P(f(x)),Q(x)\leftarrow$ e $Q(x)\leftarrow R(f(x),x)$", [r"$Q(x)\leftarrow P(y),R(y,x)$ (uma só cláusula, com $y$ universal)", r"$P(c),Q(x)\leftarrow$ e $Q(x)\leftarrow R(c,x)$", r"$Q(x)\leftarrow P(f(x))$ e $R(f(x),x)\leftarrow Q(x)$"],
   r"""1. **Prenex**: tira os $\to$: $\forall x\,(\neg\forall y\,(\neg P(y)\lor R(y,x))\lor Q(x))$; $\neg\forall\to\exists\neg$: $\forall x\,(\exists y\,\neg(\neg P(y)\lor R(y,x))\lor Q(x))$; puxa: $\forall x\exists y\,(\neg(\neg P(y)\lor R(y,x))\lor Q(x))$.
2. **Skolem**: antes de $\exists y$ há $\forall x$: $y\mapsto f(x)$.
3. **FNC**: De Morgan e $\neg\neg$: $(P(f(x))\land\neg R(f(x),x))\lor Q(x)$; distributividade: $(P(f(x))\lor Q(x))\land(\neg R(f(x),x)\lor Q(x))$.
4. **Distribui o $\forall x$** pelas duas.
5. **Notação clausal**: $P(f(x)),Q(x)\leftarrow$ e $Q(x)\leftarrow R(f(x),x)$.""",
   [r"O $\forall y$ estava no antecedente: passa a $\exists y$, e é skolemizado.",
    r"$\exists y$ está depois do $\forall x$: dá $f(x)$, não uma constante.",
    r"Os sinais estão trocados: $P(f(x))$ é positivo e $R(f(x),x)$ é negado."],
   r"prenex → Skolem → FNC → distribui $\forall$ → $\leftarrow$."),
 A("L61a", "skolem", "5.1", ["(c)", "(d)"],
   r"Encontra a forma clausal (prenex, Skolem, FNC, distribuir $\forall$, notação clausal): (c) $\forall y\,(\exists x\,(P(x,y)\to(Q(x)\lor Q(f(x)))))$; (d) $\exists y\forall x\,P(x,y)\to\forall x\exists y\,P(x,y)$. (logicprog.pdf, 5.1)",
   r"um passo de cada vez, com a regra ao lado."),
])

# ═══════════════════════ 10 · Substituições ═══════════════════════
cap("10-substituicoes", "10 · Substituições: instanciar variáveis",
 r"Para resolver cláusulas com variáveis vais precisar de trocar variáveis por termos até dois literais ficarem iguais. Primeiro as ferramentas: substituições e a sua composição.", [
 Q("L62", "subs", r"Uma substituição $\sigma=[t_1/x_1,\dots,t_n/x_n]$ troca **simultaneamente** cada $x_i$ por $t_i$. Quanto é $P(x,y,f(a))[b/x,x/y]$?",
   r"$P(b,x,f(a))$", [r"$P(b,b,f(a))$", r"$P(x,b,f(a))$", r"$P(b,y,f(a))$"],
   r"""**Substituição**: função $\sigma:\mathit{Var}\to T$ que só muda um número finito de variáveis. $\iota$ é a identidade. $\sigma$ é **fechada** se todos os $t_i$ são fechados.

$E\sigma$ (a **instância**) troca **todas as ocorrências ao mesmo tempo**: o $x$ que entra por $y$ já não volta a ser trocado. Aqui não há quantificadores, por isso não há captura.

Outros exemplos: $f(x,g(y,z),z)[g(y,z)/x,a/z,z/y,f(f(b))/u]=f(g(y,z),g(z,a),a)$; $P(f(x),x)[a/y]=P(f(x),x)$.""",
   [r"Trocaste em sequência: o $x$ que entrou por $y$ voltou a ser trocado.",
    r"Trocaste as posições: $x\mapsto b$ é na 1.ª.",
    r"Esqueceste-te de trocar o $y$."],
   r"instância: troca simultânea."),
 Q("L63", "subs", r"Composição $\theta\sigma$ (primeiro $\theta$, depois $\sigma$), com $\theta=[f(z)/x,a/y,y/z]$ e $\sigma=[a/x,z/y,b/z,d/u]$. Quanto é? (slide 19)",
   r"$[f(b)/x,a/y,d/u]$", [r"$[f(b)/x,a/y,z/z,d/u]$", r"$[f(z)/x,a/y,y/z,d/u]$", r"$[f(b)/x,a/y,b/z,d/u]$"],
   r"""**Receita da composição**: parte de $[s_1\sigma/x_1,\dots,\ t_1/y_1,\dots]$ e

1. aplica $\sigma$ a cada termo de $\theta$: $f(z)\sigma=f(b)$, $a\sigma=a$, $y\sigma=z$;
2. tira os pares que ficaram $x/x$: sai $z/z$;
3. tira os pares de $\sigma$ cuja variável $\theta$ já trata: saem $a/x$, $z/y$, $b/z$; fica $d/u$.

Resultado: $[f(b)/x,a/y,d/u]$. Propriedades: $E(\theta\sigma)=(E\theta)\sigma$; $(\theta\sigma)\gamma=\theta(\sigma\gamma)$; $\theta\iota=\iota\theta=\theta$.""",
   [r"Faltou o passo 2: $z/z$ não muda nada e sai.",
    r"Faltou aplicar $\sigma$ aos termos de $\theta$.",
    r"$b/z$ é de $\sigma$ e $z$ já era tratado por $\theta$: sai."],
   r"composição: aplica, tira $x/x$, tira os repetidos de $\sigma$."),
 Q("L64", "subs", r"$E$ e $F$ são **variantes** se $E=F\sigma$ e $F=E\tau$ para algumas $\sigma,\tau$. $P(x,x)$ e $P(x,y)$ são variantes?",
   r"não: $P(x,x)=P(x,y)[x/y]$, mas o contrário é impossível", [r"sim, renomeando $y$ para $x$ na segunda", r"sim, porque têm o mesmo predicado e a mesma aridade", r"não, porque as duas expressões usam variáveis com nomes diferentes"],
   r"""Variantes = a mesma expressão **a menos do nome das variáveis**. Proposição 1: as $\sigma,\tau$ podem ser **renomeações**.

$\theta=[y_1/x_1,\dots]$ é **renomeação** para $E$ se: os $x_i$ são variáveis de $E$; os $y_i$ são variáveis distintas; nenhum $y_i$ é uma variável de $E$ que fica.

$P(x,x)\tau=P(x\tau,x\tau)$ tem sempre o mesmo termo nas duas posições, e $P(x,y)$ não. Para mostrar que **não** são variantes, procura uma posição que se repete numa e não na outra. $P(f(x,y),g(z),a)$ e $P(f(y,x),g(u),a)$ são variantes.""",
   [r"Isso só dá um sentido ($P(x,y)\to P(x,x)$), e $[x/y]$ nem é renomeação para $P(x,y)$ ($x$ fica).",
    r"Isso não chega: a estrutura das variáveis tem de ser a mesma.",
    r"Nomes diferentes não impedem: $P(x,y)$ e $P(y,x)$ são variantes."],
   r"variantes = iguais a menos de renomeação."),
 A("L64a", "subs", "5.3", ["(3)"],
   r"Calcula $\theta\sigma$ com $\theta=[f(z)/x,g(z)/y,a/u]$ e $\sigma=[f(b)/x,g(b)/y]$. (logicprog.pdf, 5.3)",
   r"a receita: aplica, tira $x/x$, tira os repetidos."),
])

# ═══════════════════════ 11 · Unificação ═══════════════════════
cap("11-unificacao", "11 · Tornar duas expressões iguais: unificação",
 r"Duas expressões unificam se há uma substituição que as torna iguais. O algoritmo de Robinson encontra a mais geral, ou diz que não há.", [
 Q("L65", "unif", r"$\{P(f(x),z),P(y,a)\}$: qual é o **unificador mais geral** (umg)?",
   r"$[f(x)/y,a/z]$", [r"$[f(a)/y,a/x,a/z]$", r"$[y/f(x),a/z]$", r"$[f(x)/y]$"],
   r"""**Unificador** de $S$: $\theta$ com $S\theta$ de **um só** elemento. **Umg**: $\theta$ tal que **todo** o unificador $\sigma$ é $\theta\gamma$ para algum $\gamma$ (o umg não escolhe nada que não seja obrigado a escolher).

$[f(a)/y,a/x,a/z]$ também unifica, mas fixa $x=a$ sem precisar: é $[f(x)/y,a/z]\,[a/x]$.

O umg é **único a menos de renomeação**.""",
   [r"Unifica, mas não é o mais geral: escolhe $x=a$ sem necessidade.",
    r"$f(x)$ não é uma variável: não pode estar à direita da barra.",
    r"Falta $a/z$: sem ele fica $P(f(x),z)$ e $P(f(x),a)$."],
   r"umg: unifica sem escolher nada a mais."),
 Q("L66", "unif", r"O **conjunto das diferenças** de $\{R(f(a),g(x)),R(y,y)\}$ é:",
   r"$\{f(a),y\}$", [r"$\{g(x),y\}$", r"$\{a,y\}$", r"$\{f(a),g(x)\}$"],
   r"""Lê as expressões da esquerda para a direita até à **primeira posição** em que nem todas têm o mesmo símbolo. As subexpressões **que começam aí** (uma de cada) formam $D$.

$R$ = $R$; depois $f(\dots)$ contra $y$: diferem. $D=\{f(a),y\}$ (a subexpressão inteira $f(a)$, não só o $a$).

**Algoritmo de Robinson**:

1. $k=0$, $\sigma_0=\iota$.
2. Se $S\sigma_k$ tem um só elemento, para: $\sigma_k$ é umg. Senão calcula $D_k$.
3. Se em $D_k$ há uma variável $v$ e um termo $t$ **sem $v$**, $\sigma_{k+1}=\sigma_k[t/v]$ (**composição**) e volta a 2. Senão, **não unificável**.""",
   [r"É a 2.ª posição; a 1.ª já difere.",
    r"A diferença começa em $f$: entra a subexpressão inteira $f(a)$.",
    r"$f(a)$ e $g(x)$ são da mesma expressão; cada expressão contribui com a sua subexpressão."],
   r"$D$: subexpressões na 1.ª posição diferente."),
 Q("L67", "unif", r"Slide 28: $S=\{P(a,x,h(g(z))),P(z,h(y),h(y))\}$, $\sigma_1=[a/z]$, $D_1=\{x,h(y)\}$. Quanto é $\sigma_2$?",
   r"$[a/z,h(y)/x]$", [r"$[h(y)/x]$", r"$[a/z,x/h(y)]$", r"parar: $S$ não é unificável"],
   r"""$D_0=\{a,z\}$ deu $\sigma_1=[a/z]$, e
$$S\sigma_1=\{P(a,x,h(g(a))),\ P(a,h(y),h(y))\}.$$
Em $D_1=\{x,h(y)\}$, $x$ é variável e não ocorre em $h(y)$: $\sigma_2=\sigma_1[h(y)/x]=[a/z,h(y)/x]$, e
$$S\sigma_2=\{P(a,h(y),h(g(a))),\ P(a,h(y),h(y))\}.$$""",
   [r"$\sigma_{k+1}$ é a composição com $\sigma_k$: não se perde o $a/z$.",
    r"$h(y)$ não é variável: escreve-se $t/v$, com a variável à direita.",
    r"Há a variável $x$ e $x$ não ocorre em $h(y)$: continua."],
   r"$\sigma_{k+1}=\sigma_k[t/v]$."),
 Q("L68", "unif", r"Continuação: $D_2=\{g(a),y\}$. Quanto é $\sigma_3$?",
   r"$[a/z,h(g(a))/x,g(a)/y]$", [r"$[a/z,h(y)/x,g(a)/y]$", r"$[a/z,h(g(a))/x]$", r"$[g(a)/y]$"],
   r"""$\sigma_3=[a/z,h(y)/x][g(a)/y]$ é uma **composição**: aplica-se $[g(a)/y]$ aos termos de $\sigma_2$ ($h(y)\mapsto h(g(a))$) e junta-se $g(a)/y$.

$S\sigma_3=\{P(a,h(g(a)),h(g(a)))\}$: um só elemento. $S$ é unificável e $\sigma_3$ é umg.

Erro típico: só juntar o par novo e deixar o $y$ antigo nos termos.""",
   [r"Não aplicaste $[g(a)/y]$ ao $h(y)$: $x$ ficaria $h(y)$ e $S\sigma$ teria dois elementos.",
    r"Perdeste o par $g(a)/y$.",
    r"A composição guarda os pares anteriores."],
   r"compor = aplicar aos termos antigos + juntar."),
 Q("L69", "unif", r"$S=\{P(x,x),P(y,f(y))\}$: $\sigma_1=[y/x]$ e $D_1=\{y,f(y)\}$. E agora?",
   r"para: $y$ ocorre em $f(y)$, $S$ não é unificável", [r"$\sigma_2=[y/x,f(y)/y]$, e $S$ unifica", r"$\sigma_2=[f(y)/x]$, trocando o par anterior", r"troca-se $y$ por uma variável nova e continua"],
   r"""O passo 3 falha em dois casos:

- $D_k$ **não tem variáveis** (dois símbolos diferentes, ex. $\{g(x),f(a)\}$);
- a única variável **ocorre** no outro termo: *occurs check*. $y=f(y)$ não tem solução finita ($y$ seria $f(f(f(\dots)))$).

Slide 27: $\{R(f(x),g(h(z)),a),R(y,g(f(u)),b),R(f(x),g(w),a)\}$ chega a $D_2=\{h(z),f(u)\}$, sem variáveis: também não unificável.""",
   [r"$[f(y)/y]$ não é permitido: $y$ ocorre em $f(y)$.",
    r"O algoritmo nunca desfaz passos.",
    r"Renomear não resolve: continuava $y$ contra $f(y)$."],
   r"*occurs check*: $v$ em $t$ → não unificável."),
 A("L69a", "unif", "5.6", ["(d)", "(f)"],
   r"Aplica o algoritmo de Robinson, indicando em cada iteração $\sigma_i$, $D_i$ e $S\sigma_i$: (d) $S=\{R(f(x,g(u))),R(f(g(u),g(z)))\}$; (f) $S=\{P(x,f(z)),P(f(z),y),P(y,z)\}$. (logicprog.pdf, 5.6)",
   r"escreve as três coisas em cada passo; compõe."),
])

# ═══════════════════════ 12 · Resolução com variáveis ═══════════════════════
cap("12-resolucao", "12 · Resolução com variáveis",
 r"Fecha-se o círculo: a regra da resolução proposicional, com unificação para os literais com variáveis. É o motor da programação lógica.", [
 Q("L70", "res", r"Cláusulas **fechadas** $\{P(f(a),g(c)),Q(a,c)\}$ e $\{\neg P(f(a),g(c)),Q(f(a),g(c))\}$. Qual é a resolvente?",
   r"$\{Q(a,c),Q(f(a),g(c))\}$", [r"$\mathbf{F}$, a cláusula vazia", r"$\{Q(a,c)\}$", r"$\{P(f(a),g(c)),Q(a,c),Q(f(a),g(c))\}$"],
   r"""Para cláusulas fechadas a regra é a da proposicional, com os átomos fechados a fazer de letras:
$$\dfrac{C\cup\{l\}\qquad C'\cup\{\neg l\}}{C\cup C'}$$
Tira-se o par $P(f(a),g(c))$/$\neg P(f(a),g(c))$ e junta-se o resto das duas.""",
   [r"Sobram dois literais $Q$: não é vazia.", r"Faltou o resto da segunda cláusula.", r"O literal resolvido sai."],
   r"resolvente = resto das duas cláusulas."),
 Q("L71", "res", r"Com variáveis: $\{P(x)\}$ e $\{\neg P(f(x))\}$. Resolvem-se?",
   r"sim: renomeia-se a 2.ª para $\{\neg P(f(y))\}$; com $[f(y)/x]$ dá $\mathbf{F}$", [r"não: $x$ ocorre em $f(x)$, falha o *occurs check*", r"sim, e a resolvente é $\{P(x),\neg P(f(x))\}$", r"não: só se resolvem cláusulas fechadas"],
   r"""Cada cláusula tem o seu $\forall$: os nomes das variáveis são **locais**. Antes de resolver, **renomeia** para não partilharem variáveis.

**Regra geral**: $C_1$, $C_2$ sem variáveis em comum; $L_1\subseteq C_1$, $L_2\subseteq C_2$ com $L_1\cup\tilde L_2$ unificável com umg $\sigma$ ($\tilde L$ = complementares):
$$\mathrm{Res}(C_1,C_2)=(C_1\sigma\setminus L_1\sigma)\cup(C_2\sigma\setminus L_2\sigma).$$

**Procedimento**: (1) renomeia; (2) escolhe um positivo e um negativo do mesmo predicado; (3) unifica os átomos (Robinson); (4) aplica $\sigma$, tira os dois e junta o resto.""",
   [r"O *occurs check* falhava só por usarem o mesmo nome; depois de renomear não há problema.",
    r"Resolver tira o par complementar; aqui não sobra nada.",
    r"A regra geral existe precisamente para cláusulas com variáveis."],
   r"renomeia antes de unificar."),
 Q("L72", "res", r"Slide 30: $C_1=\{P(f(x),g(y)),Q(x,y)\}$, $C_2=\{\neg P(f(f(a)),g(z)),Q(f(a),g(z))\}$. Resolvente?",
   r"$\{Q(f(a),y),Q(f(a),g(y))\}$", [r"$\{Q(x,y),Q(f(a),g(z))\}$", r"$\{Q(f(a),y)\}$", r"$\mathbf{F}$, a cláusula vazia"],
   r"""1. Não partilham variáveis.
2. $P(f(x),g(y))$ contra $\neg P(f(f(a)),g(z))$.
3. Robinson: $D_0=\{x,f(a)\}$, $\sigma_1=[f(a)/x]$; $D_1=\{y,z\}$, $\sigma_2=[f(a)/x,y/z]$.
4. Aplica $\sigma$ e tira o par:
$$C_1\sigma=\{P(f(f(a)),g(y)),\ Q(f(a),y)\},\qquad C_2\sigma=\{\neg P(f(f(a)),g(y)),\ Q(f(a),g(y))\}.$$
Resolvente: $\{Q(f(a),y),Q(f(a),g(y))\}$.""",
   [r"Faltou aplicar o umg ao resto das cláusulas.", r"Faltou o resto de $C_2$.", r"Os dois $Q$ têm o mesmo sinal: não se cancelam."],
   r"aplica o umg ao resto, depois junta."),
 Q("L73", "res", r"$\{P(x),P(y)\}$ e $\{\neg P(u),\neg P(v)\}$. Consegue-se $\mathbf{F}$?",
   r"sim: com $L_1=\{P(x),P(y)\}$, $L_2=\{\neg P(u),\neg P(v)\}$, unificando os quatro", [r"não: um par de cada vez dá sempre dois literais", r"não: cláusulas com dois literais não se resolvem", r"só se as duas cláusulas tiverem a mesma variável"],
   r"""Na regra geral, $L_1$ e $L_2$ são **conjuntos** de literais. Unificando $\{P(x),P(y),P(u),P(v)\}$ num só átomo, saem todos de uma vez e fica $\mathbf{F}$.

Um par de cada vez dava $\{P(y),\neg P(v)\}$, nunca $\mathbf{F}$. É por isso que a regra deixa $L_1$, $L_2$ com mais de um literal: sem isso a resolução não seria completa.""",
   [r"É verdade com um literal de cada vez; a regra geral permite conjuntos.",
    r"Resolvem-se, com quaisquer literais.",
    r"Pelo contrário: primeiro renomeia-se para não partilharem variáveis."],
   r"$L_1$, $L_2$ podem ter vários literais."),
 Q("L74", "res", r"O algoritmo de satisfazibilidade por resolução: junta resolventes até aparecer $\mathbf{F}$ (insatisfazível) ou não haver nada novo (satisfazível). Termina sempre?",
   r"não: com funções pode haver infinitas resolventes novas", [r"sim, porque o conjunto inicial de cláusulas é finito", r"não, porque o Robinson pode entrar em ciclo infinito", r"sim, porque a 1.ª ordem é decidível como a proposicional"],
   r"""Com símbolos funcionais, as resolventes podem crescer para sempre: $P(x)$, $P(f(x))$, $P(f(f(x)))$, ... Se o conjunto é insatisfazível, acaba por aparecer $\mathbf{F}$ (a resolução é completa); se é satisfazível, pode nunca parar.

Exemplo de refutação: $\{P(a)\}$, $\{\neg P(x),Q(f(x))\}$, $\{\neg Q(x)\}$. De 1 e 2 com $[a/x]$: $\{Q(f(a))\}$. Renomeia a 3 para $\{\neg Q(y)\}$; com $[f(a)/y]$: $\mathbf{F}$. Insatisfazível.

Daqui em diante (Horn, resolução SLD, Prolog) a matéria usa exatamente isto.""",
   [r"Finitas cláusulas podem gerar infinitas resolventes.",
    r"O Robinson termina sempre (cada passo elimina uma variável).",
    r"A 1.ª ordem não é decidível como a proposicional (não há tabelas finitas)."],
   r"resolução de 1.ª ordem pode não terminar."),
 A("L74a", "res", "A18.30", [None],
   r"Calcula todas as resolventes de $\{P(x),Q(x)\}$ e $\{\neg P(f(y)),\neg Q(y)\}$ com $L_1$, $L_2$ de um só literal. Alguma é $\mathbf{F}$? (Aulas 18-19, slide 30)",
   r"uma resolvente por par $P$/$\neg P$ e $Q$/$\neg Q$."),
])

# ═══════════════════════ gerar ═══════════════════════
ITENS = [it for _, _, _, its in CAPITULOS for it in its]
ids = [it["id"] for it in ITENS]
assert len(ids) == len(set(ids)), "id repetido"

def bloco_sol(num):
    m = re.search(rf"^### {re.escape(num)} ---.*?\n(.*?)(?=^### |^## |\Z)", SOL, re.S | re.M)
    assert m, f"{num} não está no SOLUCOES_Logica.md"
    return m.group(1)

def resolucao_md(num, alineas):
    partes = re.split(r"^#### ", bloco_sol(num), flags=re.M)
    dados = partes[0].strip()
    blocos = {p.partition("\n")[0]: p.partition("\n")[2].strip() for p in partes[1:]}
    out = []
    for a in alineas:
        tit = next((t for t in blocos if a is None or t.startswith(a)), None)
        assert tit is not None, f"{num} {a}: alínea não encontrada"
        out.append((f"**{a}** " if a and len(alineas) > 1 else "") + blocos[tit])
    pre = (dados + "\n\n") if dados and len(dados) < 3000 else ""
    return pre + "\n\n".join(out)

for it in ITENS:
    if it["tipo"] == "aberta":
        it["resolucao"] = resolucao_md(it["num"], it["alineas"])

# markdown → HTML, tudo numa só chamada ao pandoc
SEP = "QZSEPQZ"
campos = []   # (item, chave, índice|None, inline?)
for it in ITENS:
    campos.append((it, "texto", None, False)); campos.append((it, "lembrar", None, True))
    if it["tipo"] == "mc":
        campos += [(it, "certa", None, True), (it, "porque", None, False)]
        campos += [(it, "erradas", i, True) for i in range(3)] + [(it, "pe", i, True) for i in range(3)]
    else:
        campos.append((it, "resolucao", None, False))
def valor(it, k, i): return it[k] if i is None else it[k][i]
fonte = f"\n\n{SEP}\n\n".join(valor(*c[:3]) for c in campos)
r = subprocess.run(["pandoc", "-f", "markdown-implicit_figures", "-t", "html5", "--mathml", "--wrap=none",
                    "--lua-filter", str(TPL / "fitch.lua")],
                   input=fonte, capture_output=True, text=True, check=True)
pedacos = r.stdout.split(f"<p>{SEP}</p>")
assert len(pedacos) == len(campos), (len(pedacos), len(campos))
H = {}
for (it, k, i, inline), h in zip(campos, pedacos):
    h = h.strip()
    if inline:
        m = re.fullmatch(r"<p>(.*)</p>", h, re.S)
        if m and "<p>" not in m.group(1): h = m.group(1)
    H[(it["id"], k, i)] = h

# posição da certa: equilibrada em todo o quiz, sorteada com semente fixa
mcs = [it for it in ITENS if it["tipo"] == "mc"]
pos = [i % 4 for i in range(len(mcs))]
random.Random(20261203).shuffle(pos)
POS = {it["id"]: p for it, p in zip(mcs, pos)}

txt = lambda s: re.sub(r"[`*$]", "", s)
mais_comprida = sum(len(txt(it["certa"])) > max(len(txt(w)) for w in it["erradas"]) for it in mcs)
print(f"história: {len(mcs)} de escolha múltipla + {len(ITENS) - len(mcs)} de desenvolvimento; "
      f"certa A-D: {[pos.count(i) for i in range(4)]}; a certa é a mais comprida em {mais_comprida} ({100*mais_comprida/len(mcs):.0f}%)")
assert mais_comprida <= 0.30 * len(mcs), "a certa é a opção mais comprida demasiadas vezes"

def nota(it):
    return (f"<b>Para lembrar:</b> {H[(it['id'], 'lembrar', None)]}<br>"
            f'Se quiseres ver no resumo: <a class="teoria" href="{GUIA}#{S[it["sec"]]}" target="_blank">'
            f'📖 {TITULO[S[it["sec"]]]}</a>')

def entrada(it, capitulo, n):
    qid = it["id"]
    cab = f'<span class="story-step">{n}.</span> '
    if it["tipo"] == "aberta":
        exp = f'<div class="sol-title">Resolução</div><div class="sol-aberta">{H[(qid, "resolucao", None)]}</div>'
        return [capitulo, qid, cab + "<b>Desenvolvimento.</b> " + H[(qid, "texto", None)], None, -1, exp, nota(it)]
    p = POS[qid]
    opts = [H[(qid, "erradas", i)] for i in range(3)]; whys = [H[(qid, "pe", i)] for i in range(3)]
    opts.insert(p, H[(qid, "certa", None)]); whys.insert(p, None)
    ok = f'<div class="sol-ok"><b>({L[p]}) Certa.</b> <div class="sol-story">{H[(qid, "porque", None)]}</div></div>'
    no = "".join(f"<li><b>({L[i]}) Errada.</b> {whys[i]}</li>" for i in range(4) if i != p)
    exp = f'<div class="sol-title">A explicação (lê antes de passar à seguinte)</div>{ok}<ul class="sol-no">{no}</ul>'
    return [capitulo, qid, cab + H[(qid, "texto", None)], opts, p, exp, nota(it)]

# aberturas dos capítulos (têm matemática): markdown → HTML numa só chamada
r = subprocess.run(["pandoc", "-f", "markdown", "-t", "html5", "--mathml", "--wrap=none"],
                   input=f"\n\n{SEP}\n\n".join(c[2] for c in CAPITULOS), capture_output=True, text=True, check=True)
ABER = {c[0]: re.sub(r"^<p>(.*)</p>$", r"\1", h.strip(), flags=re.S) for c, h in zip(CAPITULOS, r.stdout.split(f"<p>{SEP}</p>"))}
assert len(ABER) == len(CAPITULOS)

OUT.mkdir(parents=True, exist_ok=True)
for f in OUT.glob("*.js"): f.unlink()
variaveis, ficheiros, n = [], [], 0
for k, (slug, titulo, abertura, its) in enumerate(CAPITULOS, 1):
    entries = []
    for j, it in enumerate(its):
        n += 1
        e = entrada(it, titulo, n)
        if j == 0:   # a abertura do capítulo vai antes da 1.ª pergunta
            e[2] = f'<div class="story-open"><b>{titulo}.</b> {ABER[slug]}</div>' + e[2]
        entries.append(e)
    var = f"Q_L2_C{k}"
    body = ",\n".join("  " + json.dumps(e, ensure_ascii=False) for e in entries)
    (OUT / f"{slug}.js").write_text(
        f"/**\n * Quiz-história — {titulo} (Lógica Computacional, 2.º teste).\n"
        f" * GERADO por tools/logica-guide/perguntas.py — edita lá, não aqui.\n"
        f" * Esquema: [topic, id, questionHtml, [4 options] | null, correctIdx | -1, explanationHtml, hintHtml]\n */\n"
        f"/* eslint-disable */\nconst {var} = [\n{body},\n];\n")
    variaveis.append(var); ficheiros.append(slug)

(ROOT / "output-logica2.js").write_text(
    "/* GERADO por tools/logica-guide/perguntas.py: o quiz-história do 2.º teste, pela ordem da história. */\n"
    f"const ALL = [{', '.join('...' + v for v in variaveis)}];\n")
pagina = ROOT / "logica2.html"
h = pagina.read_text()
tags = "\n".join(f'<script src="assets/js/data/questions-logica2/{f}.js"></script>' for f in ficheiros)
h = re.sub(r'(?:<script src="assets/js/data/questions-logica2/[^"]+"></script>\n)+', tags + "\n", h)
pagina.write_text(h)

# ── a mesma história em PDF, para ler de seguida (guia do 3.º teste) ──
def para_pdf(md):
    return re.sub(r"assets/guia-logica/([\w-]+)\.svg", r"figuras/\1.pdf", md).replace(r"\not\models", r"\nmodels")

doc = ["---", 'title: "Lógica Computacional --- 2.º teste: a matéria como uma história"',
       'subtitle: "Lógica de primeira ordem (Aulas 11--19): da sintaxe à resolução com variáveis"', "---", "",
       r"""Este guia é o quiz do 2.º teste escrito de seguida. Cada pergunta começa onde a anterior acabou. Depois de cada pergunta vem a resposta certa e a explicação, que ensina o que é preciso para a pergunta seguinte. Lido do princípio ao fim, percorre a matéria toda pela ordem das aulas.

| palavra | quer dizer sempre |
|:--|:--|
| termo | o nome de um objeto ($x$, $a$, $f(x,a)$) |
| fórmula | uma afirmação, verdadeira ou falsa |
| estrutura | domínio + significado de cada símbolo |
| interpretação $s$ | o objeto que cada variável representa |
| válida | verdadeira em todas as estruturas, com todas as $s$ |
| teorema | fórmula que se deduz sem premissas |
| cláusula | disjunção de literais, com $\forall$ subentendidos |
| umg | unificador mais geral |
"""]
n = 0
for slug, titulo, abertura, its in CAPITULOS:
    doc += [f"## {titulo}", "", f"*{abertura}*", ""]
    for it in its:
        n += 1
        if it["tipo"] == "mc":
            doc += [f"**{n}.** {it['texto']}", "", f"**Resposta:** {it['certa']}.", "", it["porque"], "",
                    f"*Para lembrar:* {it['lembrar']}", ""]
        else:
            doc += [f"**{n}. Exercício de desenvolvimento.** {it['texto']}", "", "**Resolução.**", "",
                    it["resolucao"], "", f"*Para lembrar:* {it['lembrar']}", ""]
fonte_pdf = para_pdf("\n".join(doc))

tmpd = Path(tempfile.mkdtemp())
(tmpd / "guia.md").write_text(fonte_pdf)
subprocess.run(["pandoc", str(tmpd / "guia.md"), "-f", "markdown-implicit_figures", "-s",
                "-H", str(TPL / "preamble-v2.tex"),
                "--lua-filter", str(TPL / "fitch.lua"), "--lua-filter", str(TPL / "div-envs.lua"), "--lua-filter", str(TPL / "auto-align.lua"),
                "-V", "lang=pt-PT", "-M", "estilo=v2", "-V", "fontsize=10pt",
                "-V", "geometry:left=2.2cm,right=2.2cm,top=2.1cm,bottom=2.3cm,headsep=14pt",
                "-V", "mainfont=Charter", "-V", "sansfont=Avenir Next", "-V", "mathfont=STIX Two Math",
                "--toc", "--toc-depth=2", "-o", str(tmpd / "guia.tex")], check=True, cwd=str(LOGICA))
r = subprocess.run(["tectonic", "-Z", f"search-path={LOGICA}", "--keep-logs", "--outdir", str(tmpd), str(tmpd / "guia.tex")],
                   capture_output=True, text=True)
if r.returncode != 0:
    sys.exit("Erro no PDF guia_logica_teste2.pdf:\n" + r.stderr[-2000:])
log = (tmpd / "guia.log").read_text(errors="replace")
for aviso in sorted(set(re.findall(r"Missing character.*|Overfull \\hbox \((?:[2-9]\d|\d{3,})\..*", log))):
    print(f"AVISO (guia_logica_teste2.pdf): {aviso}")
shutil.copy(tmpd / "guia.pdf", ROOT / "guia_logica_teste2.pdf")
shutil.rmtree(tmpd)
print("guia_logica_teste2.pdf gerado")
