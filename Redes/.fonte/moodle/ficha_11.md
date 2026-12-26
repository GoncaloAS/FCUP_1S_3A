# Ficha de Exercícios nº 11

*Última alteração: segunda-feira, 14 de setembro de 2026 às 17:46*

1. **Broadcast:**  Tendo em conta o que aprendeu sobre difusão (broadcast), responda às seguintes questões: 
      1. Em cada uma das técnicas de difusão estudadas (inundação, inundação controlada e usando uma árvore de cobertura) pode acontecer que um nó receba múltiplas cópias de um mesmo pacote? E que um nó envie múltiplas cópias dum mesmo pacote pela mesma ligação de saída?
      2. Usando o algoritmo de Dijkstra, um nó consegue encontrar o caminho de menor custo para cada um dos restantes nós na rede. A união destes caminhos (árvore dos caminhos unicast de menor custo) é uma árvore de cobertura. Contudo, ela não é, em geral, a árvore de cobertura mínima. 
               1. Ilustre esta diferença com um exemplo concreto.
               2. Explique a razão por detrás desta diferença.
2. **Detetectando erros:**  Considere um pacote que consiste na sequência de bits `1010101010101011`. 
      1. Se o pacote for protegido por um bit de paridade par, calcule o valor desse bit.
      2. Introduza um erro num bit qualquer do pacote (ou no bit de paridade) e confirme que esse erro é detectado.
      3. Que padrões de erro conseguem detectar-se usando um bit de paridade?
      4. Calcule os bits EDC resultantes do uso de paridade par bidimensional (a resposta deve usar o menor tamanho possível para o campo EDC).
      5. Introduza um erro num bit qualquer (dados ou EDC) e verifique que é possível detectá-lo e corrigi-lo.
      6. Introduza erros em dois bits e verifique que é possível detectá-los, mas não corrigi-los.
      7. Mostre que é possível detectar, mas não corrigir, qualquer padrão de erro que afecte exactamente dois bits.
      8. Introduza um erro que não seja possível detectar nem corrigir.
      9. Calcule os bits de CRC usando o gerador x^4^+x+1 (padrão de bits `10011`).
3. **CSMA/CD:**  Considere o seguinte segmento de rede onde o acesso ao meio é controlado usando CSMA/CD e o atraso de propagação entre A e B é τ:
    
   ![CSMA/CD segment](img/65445-CSMA-CD-seg.png)
    
      1. Encontre uma combinação de tempos de transmissão e durações de trama tais que uma transmissão de A e outra de B colidam em C mas sem que os emissores se possam aperceber do facto.
      2. No pior caso, quanto tempo pode demorar desde que um nó começa a transmitir até detectar uma colisão?
      3. Se for possível acrescentar mais nós em qualquer ponto do segmento de rede, qual é a menor duração de trama que garante que todos eles podem detectar uma eventual colisão?
      4. Face aos resultados anteriores, explique porque é que a eficiência das redes que usam CSMA/CD cresce com o aumento do tamanho das tramas e diminui com o aumento do tempo de propagação.
