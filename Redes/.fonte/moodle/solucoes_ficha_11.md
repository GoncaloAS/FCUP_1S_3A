# Soluções da Ficha de Exercícios nº 11

*Última alteração: segunda-feira, 14 de setembro de 2026 às 17:46*

1.a)

| Técnica | nó recebe múltiplas cópias? | nó envia múltiplas cópias pela mesma saída? |
| --- | --- | --- |
| Inundação | sim | sim |
| Inundação controlada | sim | não |
| Árvore de cobertura | não | não |

1.b) 

![exemplo](img/65446-1bi.png)

O algoritmo de Dijkstra minimiza individualmente o custo entre um nó e cada um dos outros. A árvore resultante depende do nó de origem. A MST minimiza o custo total das transmissões para chegar a todos os nós, não depende do nó de origem. Optimizações com objectivos diferentes dão resultados diferentes.

2.a) 1010101010101011|1

2.b)

```
1010101010101[1]11|1  → 11 uns (ímpar) → Erro detectado
1010101010101011|[0]  → 9 uns (ímpar)  → Erro detectado
```

2.c) Erros que afectem um número ímpar de bits

2.d)

```
1010 | 0
1010 | 0
1010 | 0
1011 | 1
--------
0001 | 1
```

2.e)

```
1010 | 0
1110 | 0  < erro de paridade
1010 | 0
1011 | 1
--------
0001 | 1
 ^ erro de paridade
```

Cruzando a linha com a coluna identificamos a posição errada; invertendo esse bit corrigimos o erro.

2.f)

```
1010 | 0
1110 | 0  < erro de paridade
1010 | 0
1010 | 1  < erro de paridade
--------
0001 | 1
 ^ ^ erros de paridade
```

Como não sabemos como cruzar linhas e colunas, não conseguimos corrigir o erro, apesar de o detectarmos.

2.g) Se estiverem na mesma linha (coluna) não é detectada a linha (coluna) com erro. Se estiverem em linhas e colunas diferentes é o caso ilustrado na alínea anterior.

2.h)

```
1010 | 0
1111 | 0
1010 | 0
1110 | 1
--------
0001 | 1
```

2.i) CRC=0001 (ver como calcular nos slides das teóricas ou [aqui](https://www.dcc.fc.up.pt/~rprior/2021/RC/CRCcalc/))

3.a) Por exemplo, se ambos começarem a transmitir em t=0 e acabarem em t=τ-ε

3.b) 2τ

![](img/65446-image.png)

3.c) O caso anterior já é o pior, portanto se a trama durar mais de 2τ qualquer colisão é detectada por todos.

3.d) As tramas têm um período inicial (2τ) sujeito a colisão, e um período posterior livre de colisões. Quanto maior for o atraso de propagação, maior será o período inicial e a probabilidade de colisão, diminuindo a eficiência. Quanto mais longa for a trama, maior será o período livre de colisões, aumentando a eficiência (mas aumentando também a latência).
