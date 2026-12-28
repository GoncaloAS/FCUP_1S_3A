# Passagem: enunciados e soluções do treino do 2.º teste (28/12/2026)

**Pedido do Gonçalo:** reescrever os cartões que entram na página (`escolha.txt` + `ex-t125-*`), dia a dia.
27/12 já está feito por ele: **não mexer** (ex-3-4-b, ex-3-16-subst, ex-3-16-livre).

## Feito
- 28/12: ex-3-7b-cf, ex-3-8-ab, ex-3-9-de
- 29/12: ex-3-13-iii, ex-3-13-iv, ex-3-11-ab, ex-3-12-cd
- 30/12: ex-3-18-b, ex-3-19-a, ex-4-1-a

## Falta (por esta ordem)
- 31/12: ex-q2-lac-c, ex-q2-lac-e (inventados: pergunta direta, sem original)
- 2/1 e 3/1: ex-4-4-a, ex-4-3-g, ex-4-4-c, ex-4-4-e, ex-4-2-c, ex-4-3-c (`folproofs.pdf`; oficial `folproofs_resolv.pdf`)
- 4/1: ex-4-6-b, ex-4-6-d, ex-4-6-f, ex-4-6-h
- 6/1: ex-5-1-d, ex-5-1-g, ex-5-3-2, ex-5-6-b, ex-5-6-f (`logicprog.pdf`; oficial `logicprog_resolv.pdf`)
- 7/1: ex-5-9, ex-5-15, ex-5-16-b, ex-5-16-f, ex-a22-universo, ex-a22-tpn
- 8/1: os 18 ex-t125-* (`Testes/Teste_125.pdf`, tem texto)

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
