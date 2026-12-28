# Passagem: enunciados e soluções do treino do 2.º teste (28/12/2026)

**Pedido do Gonçalo:** reescrever os cartões que entram na página (`escolha.txt` + `ex-t125-*`), dia a dia.
27/12 já está feito por ele: **não mexer** (ex-3-4-b, ex-3-16-subst, ex-3-16-livre).

## Feito
- 28/12: ex-3-7b-cf, ex-3-8-ab, ex-3-9-de
- 29/12: ex-3-13-iii, ex-3-13-iv, ex-3-11-ab, ex-3-12-cd
- 30/12: ex-3-18-b, ex-3-19-a, ex-4-1-a

- 31/12 a 7/1: todos (lacunas, 4.2 a 4.6, 5.1 a 5.16, slides das Aulas 22-23), conferidos por programa e com as oficiais

## Falta
- 8/1: os 18 ex-t125-* (`04_teste_125.md`; enunciado em `Testes/Teste_125.pdf`, tem texto). As respostas atuais foram lidas e não se viram erros.
  - Q1: entrega-se só a letra; Q3: só a resposta (o "Escreves no teste" é curto; a justificação fica nos passos). Manter "Se falhaste, lê".
  - Gralhas a dizer no enunciado: 2 esquerda, linhas 2 e 10 têm Q(x) e R(x) em vez de w; 2 direita, linha 7 devia citar 4 e 6 e linha 9 devia citar 2-8; 3 (a) usa P com 1 e com 3 argumentos.
  - 6 (a): pôr a resposta em notação clausal com setas, como na ficha 5.1 (agora está em conjuntos). 6 (b) e 6 (c): repetir o conjunto de cláusulas no cartão.
- Títulos sem dar a resposta (já feito nos outros dias).

## Formato de cada cartão (copiar o de ex-3-8-ab ou ex-3-12-cd)
- A linha `:::: {.ex #id ...}` não muda. A seguir, o título em negrito (1.º parágrafo).
- Enunciado original da ficha, em inglês e com as letras originais; tudo o que é preciso (linguagem, estrutura) no cartão.
- `*(Aqui treinas só as alíneas ...)*` quando se treina uma parte; as outras não se mostram.
- `**(a)** ...` e por baixo `*Tens de entregar:* ...`, uma por alínea.
- Solução: `**(a)**` sozinho na linha, `**Passo N: ...**` com o porquê, e no fim um bloco
  `::: {.guia}` que começa por `**Escreves no teste:**` com a prova formal.
- `**Extra (não era pedido)**` para o que não era pedido. Gralhas da ficha: dizer no enunciado.

## Confirmar em cada dia
- Deduções com `_shared/tools/fitch_check.py`; o resto por programa (estruturas finitas, unificação, SLD); comparar com a oficial.
- As mesmas alíneas no enunciado e na solução; os mesmos ids que em `git show HEAD:...`; gerar a página sem erros e ver um cartão.
- Se o erro também estiver em `SOLUCOES_Logica.md`, corrigir lá. Até agora: 3.7 b, 3.8, 3.9 e 3.11 (a) estão certas lá; as outras feitas não estão lá.
- Commit por caminho; perguntar antes do push. No fim: tabela (exercício, mudança no enunciado, erros na solução).
