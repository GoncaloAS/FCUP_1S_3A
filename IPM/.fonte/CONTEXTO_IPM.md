# CONTEXTO_IPM (convenções e factos; não gera PDF)

**Nomes.** Os slides vêm por módulos: `Module N · Lecture k` → `Aula_NN`, para
Aula N = Módulo N até à Aula 8. A `Aula_09` é o fim do Módulo 08 (tópicos 4--6:
estratégia, micro-interações, protótipo de teste; título "Prototipagem II"), por
isso a partir daí **Aula N = Módulo N−1** (Aula 13 = Módulo 12, a última teórica). Slides em inglês, resumo em português (os termos ingleses
ficam em itálico na 1.ª vez). Alguns módulos vêm em `.pptx` (o `extrair.sh`
trata disso).

**Exercícios.** `Exercício P.N` (próximo número: ver o `prep.sh`); alíneas
`**(a)**`. Exercícios de desenho → **resposta-modelo**, dita como tal.
Entregáveis avaliados do grupo (personas, missões): sem solução gerada (regras
de IA da disciplina), só uma grelha de verificação mais um contraexemplo.
Exemplo-modelo: `SOLUCOES_IPM.md`, `### P.5` (l. ~424).

**Projeto COL** (Centro de Operações do Lima; detalhe no RESUMO, Aula 1):
- Barragens: Alto Lindoso (6 comportas, descarga de fundo 400 m³/s, 2 grupos,
  630 MW) e Touvedo (3 comportas, descarga de fundo 50 m³/s, 1 grupo, 22 MW).
- O operador decide sozinho: reconhecer alertas, caudal turbinado, descarga de
  fundo, comportas de Touvedo com o total < 300 m³/s, análises, equipas.
  Precisa do coordenador (na interface): descargas > 300 m³/s, avisos à
  população, fechar pontes/parques/Passeio 25 de Abril.
- Estados de uma manobra: pedida, à espera de autorização, autorizada, em
  curso, concluída, cancelada. Descarga de fundo: fechada, a abrir, aberta,
  avariada. Troço: normal, vigilância, alerta amarelo/laranja/vermelho,
  emergência.
- Sala: operador sentado, 2 monitores de 27" (privados) + parede 4×3 (pública).
  Regras: sempre visível sem scroll, sem menus escondidos, comandos que mudam
  o rio difíceis de acionar por engano, perceber tudo num relance às 3 da manhã.
- Fases: 1 esboços + *cognitive walkthrough* (fez-se na S5, 20 out, Handout 05: 3 avaliadores de 3 grupos, um por ronda); 2 *wireframes* +
  avaliação heurística; 3 protótipo + testes de usabilidade.

## Quiz (Quizrama)

- Quiz-história da matéria toda: `Quizrama/ipm.html` (gerado por `Quizrama/tools/ipm-guide/perguntas.py`; o texto está em `historia_a/b/c.py`, por aulas; `historia_d.py` tem as acrescentadas `J..`, Módulos 2-4, cada uma a seguir à pergunta que indica; 144 de escolha múltipla + 15 abertas). Ordem fixa e sem desconto nas erradas: o desconto do exame no Moodle não é conhecido. O PDF é `Quizrama/guia_ipm_historia.pdf`. Matéria nova → um capítulo novo no fim de `historia_c.py`.
- **Só matéria das teóricas no quiz** (Gonçalo, 26/12): nada de regras da cadeira que aparecem nos slides (assiduidade, nota, R1/PR2, uso de IA nos trabalhos, organização dos grupos).
