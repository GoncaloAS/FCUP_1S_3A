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

**REVISAO:** pode ter **4 páginas** (decisão do Gonçalo, 2026-12-02: são 16
aulas e as receitas do código intermédio, MIPS e análises de fluxo ocupam
uma página). A regra geral das 2--3 páginas não se aplica aqui.

**Exames antigos** (`Testes/`, trazidos de `~/Desktop/universidade 2` a
2026-12-02). **Só locais**: o Gonçalo não os quer publicados, por isso
`Compiladores/Testes/` está no `.gitignore`. As perguntas de
desenvolvimento de 2022--2024 estão nas caixas como `E24.N`, `E23.N`,
`E23R.N` (recurso) e `E22.N` (`N` = número da pergunta), com o índice
"pergunta → caixa" no início do RESUMO; as 4.ª e 5.ª perguntas têm caixas
próprias ("... nos exames"). Ficheiros: `Exame_2024_normal`, `Exame_2023_normal`/`_recurso` (+
`Resolucao_2023_*_alunos`, resoluções de alunos, não oficiais),
`Exame_2022_normal` (+ `Resolucao_2022_normal`), `Exame_2020_normal`,
`Exame_2017_*`, `Exame_2016_*`, `Exame_2015_normal` (de um `.txt`),
`Exame_2014_PL` (ainda "Processamento de Linguagens"). Os PDFs de 2016--2020
foram reescritos com `pdftocairo` para tirar o autor (email de um aluno).

**Formato do exame (estável em 2022--2024):** 2 h, partes 1 e 2 em folhas
separadas, 5 perguntas de 20%:

1. duas expressões regulares (notação Alex/Flex);
2. gramática: ambiguidade e desambiguação por precedência, ou tipos da AST
   (Haskell/C), ou *parser* por descida recursiva, ou árvores de derivação;
3. NULLABLE/FIRST/FOLLOW com as equações, autómatos LR (NFA e DFA), tabela
   SLR(1) e "é LR(0)/SLR(1)?";
4. uma função (C0, Pascal-0, Tiger-0) → código de três endereços, com a
   tabela variáveis → temporários;
5. código de três endereços dado: *gen*/*kill*/*succ*, grafo de fluxo com a
   *liveness* nos arcos (sem tabelar iterações), "x e y podem partilhar um
   registo?" (interferência) e tradução para MIPS sem *stack frame*.

Nos exames de 2014--2020 também saem LR(1), Bison com ações, tabelas de
símbolos, registos de ativação e otimizações.

**Treino do exame** (26/12): `Testes/Treino_exame.html` (só local), gerado por
`python3 Compiladores/Testes/.fonte/juntar.py`. São 35 exercícios (só matéria das teóricas deste ano) mais o Exame de 2024:
um por ideia, só com as alíneas novas (pedido do Gonçalo, como em Lógica). A escolha está
no `plano.py`, `X(chave, alíneas, trocas)`; os outros 62 ficam na fonte, para quando ele
pedir mais de um tema. Correr outra vez sempre que o RESUMO mudar.
