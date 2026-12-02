# CONTEXTO_Compiladores (convenções e factos; não gera PDF)

**Exercícios.** Como nas folhas de lab: `Ex. N` com alíneas `Ex. 1(b)` ou
`**(a)**`; exercícios inventados com letra (`Ex. D`); lab. de ASTs como
`ASTs N`. Exemplo-modelo: `SOLUCOES_Compiladores.md`, `### Ex. 2` (l. ~8)
para papel e lápis, `### ASTs 2` (l. ~1072) para código.

**Soluções de labs de código:** só o código que cada alínea acrescenta ou muda
e **uma** saída real por alínea; o código corre-se sempre (já apanhou erros
reais nos slides).

**Ferramentas** (todas instaladas):
- C: `gcc`; Java: `javac`;
- Flex + Bison: usar o Bison do brew (`/opt/homebrew/opt/bison/bin`; o do
  macOS é o 2.3);
- Haskell: Alex/Happy instalados com `cabal install` (em `~/.cabal/bin`);
  `happy -i` gera o `.info` com os conflitos reais.

**Labs.** Semana_1 scanner-c (folha 2), Semana_2 gramática (folha 3),
Semana_3 Parsing LR (folha 4), Semana_4 Abstract_Syntax_Trees, Semana_5
código intermédio (`pratica5_3address.pdf` = Folha lab. 5, papel e lápis;
`ficha_5_codigo_intermedio_{C,Haskell}.pdf` = "Ficha 5", gerador + MIPS).

**Verificar código intermédio e MIPS:** as traduções geram-se com uma
implementação em Python dos esquemas da Aula 10 (mesma ordem de
`newTemp`/`newLabel`); o MARS não está instalado, por isso o MIPS corre-se
num simulador próprio de um subconjunto (diz-se isso na solução). Análises
de fluxo (Aulas 14--15) também se verificam por programa.

**Trabalho prático.** Enunciados em `Trabalho/` (`Enunciado_TP1.pdf`: *scanner*
+ *parser* de um subconjunto de Pascal com impressão da AST, entrega
`COMP_TP1.zip` + `README.pdf` até 8 nov 2026; defesa sexta 13 nov 2026; versão entregue em `~/Downloads/COMP_TP1.zip`).
Guião em `.fonte/GUIAO_TP1_Compiladores.md` → `Trabalho/GUIAO_TP1_Compiladores.pdf`.
`Enunciado_TP2.pdf`: gerador de código para o mesmo Pascal (tabela de
símbolos, código de três endereços das Aulas 10--11 com impressão, MIPS das
Aulas 12--13 testado no MARS); entrega `COMP_TP2.zip` + `README.pdf` até
6 dez 2026; demonstração nas práticas de 7--11 dez 2026.

**Suplementar.** `Teoricas/Extra_*.pdf` (Debray, 3 endereços → MIPS; Monads em Haskell) é material de apoio do Moodle, não são aulas: não entram na numeração nem no resumo.

**REVISAO:** pode ter **4 páginas** (decisão do Gonçalo, 2026-12-02: são 15
aulas e as receitas do código intermédio, MIPS e análises de fluxo ocupam
uma página). A regra geral das 2--3 páginas não se aplica aqui.
