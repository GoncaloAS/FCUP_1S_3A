"""História de IPM, parte B: Aulas 4 a 7 (porquê IPM e como falham as interfaces, modelos mentais e cognição,
cognitive walkthrough, representação visual de dados). Lido pelo perguntas.py."""


def escrever(cap, Q, A):
    # ═══════════════════════ 8 · Porquê IPM, e como falham as interfaces ═══════════════════════
    cap("08-porque-falham", "8 · Porquê IPM, e como falham as interfaces",
        r"O grupo já sabe como se desenha. A Aula 4 recua um passo: porque é que isto importa, e o que acontece quando o desenho falha.", [
        Q("I38", "moore", r"Os computadores melhoram todos os anos. Porque é que a IPM importa **cada vez mais**, e não menos?",
          r"as máquinas melhoram exponencialmente; as pessoas ficam iguais",
          [r"porque os computadores mais rápidos precisam de interfaces mais rápidas",
           r"porque as pessoas aprendem hoje mais devagar do que há vinte anos",
           r"porque a lei de Moore deixou de valer e o hardware parou de melhorar"],
          r"""**Lei de Moore**: velocidade, tamanho e custo dos computadores melhoram **exponencialmente**. **"Lei de Darwin"** (nome irónico): os **sentidos, o cérebro e as mãos** são os mesmos do ano 0. **O fosso entre as duas curvas é onde vive o desenho de interação.**

Três razões a mais:

1. **o estrangulamento mudou**: computação é barata; **atenção, tempo e compreensão humanas não**;
2. **hoje toda a gente é utilizador**: mais de cinco mil milhões, sem formação nem manual;
3. **os erros custam mais**: ecrãs controlam carros, bombas de infusão, comportas; um número mal lido **é um incidente**.

E o investimento já lá está: cerca de **metade do código e do tempo** de uma aplicação vai para a interface (Myers e Rosson, 1992).""",
          [r"A velocidade da máquina não é o problema; o problema é a pessoa, que não muda.",
           r"As pessoas não pioraram: ficaram iguais, e é isso que abre o fosso.",
           r"A lei de Moore continua a abrir o fosso; não parou."],
          r"Moore (máquina sobe) vs. “Darwin” (pessoa igual): o fosso é a IPM."),
        Q("I39", "dados", r"Cada “V” do *big data* é uma pergunta de interface. “Um sensor pode avariar” é que V, e que pergunta?",
          r"veracidade: como mostra o ecrã quanto se pode confiar num valor?",
          [r"variabilidade: o ecrã de um dia normal serve num dia de cheia?",
           r"velocidade: redesenha-se o ecrã sempre ou só se alerta?",
           r"volume: quais das leituras a pessoa precisa de ver agora?"],
          r"""Os cinco V e a pergunta de interface de cada um:

- **Volume**: milhões de leituras; quais são as poucas que a pessoa precisa de ver **agora**?
- **Velocidade**: valores novos a cada segundo; redesenhar sempre ou alertar só quando algo muda?
- **Variedade**: números, mapas, vídeo, alarmes; como partilham um ecrã?
- **Veracidade**: um sensor pode avariar; como mostra o ecrã **quanto se pode confiar**?
- **Variabilidade**: dia normal e dia de cheia; o mesmo ecrã?

No COL: o estado **sensor suspeito** é a veracidade. "Uma pessoa ainda tem de o ver, perceber e agir. Esse é o trabalho." """,
          [r"Variabilidade é dia normal vs. dia de cheia.",
           r"Velocidade é a frequência de valores novos.",
           r"Volume é a quantidade de leituras."],
          r"volume, velocidade, variedade, veracidade, variabilidade."),
        Q("I40", "desenho_if", r"No Multibanco, porque é que o **cartão sai antes do dinheiro**?",
          r"as pessoas vão-se embora quando têm o que vieram buscar",
          [r"para o banco confirmar o saldo antes de entregar as notas",
           r"porque a ranhura do cartão fica mais perto da mão",
           r"para dar tempo à máquina de contar as notas"],
          r"""O **desenho de interfaces** são métodos e teorias para, **iterativamente**, desenhar, implementar e avaliar a interação com um computador. Fica no meio de um triângulo: **pessoas, tarefas, tecnologia**.

No Multibanco: **pessoas** dos 15 aos 85, com pressa, alguém atrás; **tarefas** raras e curtas, onde um erro custa dinheiro; **tecnologia** com ecrã pequeno e teclado numérico. O desenho faz os três encaixar. Se o dinheiro saísse primeiro, o cartão ficava na máquina: as pessoas saem quando têm **aquilo que vieram buscar**.

E **iterativamente**: nada disto era óbvio em 1967. Cada passo foi aprendido **a ver pessoas a usar e a falhar**.""",
          [r"A ordem não é técnica: é sobre o comportamento das pessoas.",
           r"A posição da ranhura não explica a ordem dos passos.",
           r"A máquina conta as notas de qualquer forma; a ordem protege o cartão."],
          r"triângulo da IPM: pessoas, tarefas, tecnologia; desenha-se a ver falhar."),
        Q("I41", "quatro", r"Um assistente de condução guia horas e depois espera que a pessoa retome o controlo em dois segundos. Qual dos quatro assuntos da IPM falha?",
          r"o desempenho conjunto: a máquina ficou com a parte fácil",
          [r"a comunicação: a máquina fala por códigos e bips",
           r"os métodos: saltou-se a avaliação com utilizadores",
           r"os compromissos: o “seguro” ganhou ao “rápido”"],
          r"""Os **quatro assuntos** da IPM, cada um com a forma como falha:

1. **desempenho conjunto de tarefas** por pessoas e máquinas: decidir quem faz o quê **é** o desenho. Falha quando a máquina fica com o fácil e a pessoa com o difícil: **vigiar uma máquina é o que as pessoas fazem pior**;
2. **comunicação** (máquina → pessoa, pessoa → pessoa pela máquina): "Error 0x80070057"; os vistos azuis, **um estado lido como mensagem**;
3. **métodos de desenho**: o passo saltado é a **avaliação**. "Funciona para mim" não é teste;
4. **compromissos**: simples vs. completo (o relógio de ginásio), seguro vs. rápido (avisos que ninguém lê).

“Todas as linhas acabam numa falha.”""" ,
          [r"A comunicação falha com códigos; aqui o problema é a divisão de trabalho.",
           r"Pode faltar avaliação, mas a falha descrita é quem faz o quê.",
           r"Não é um aviso a mais: é a pessoa a vigiar horas e a agir em 2 s."],
          r"desempenho conjunto, comunicação, métodos, compromissos."),
        Q("I42", "tratores", r"Os primeiros tratores capotavam e chamava-se a isso “erro do condutor”. Os acidentes quase desapareceram quando...",
          r"o desenho baixou o centro de gravidade e afastou as rodas",
          [r"os condutores passaram a ter formação obrigatória antes de conduzir",
           r"se proibiu usar os tratores em terrenos inclinados e irregulares",
           r"se acrescentou um aviso sonoro quando o trator inclinava demais"],
          r"""Mudou **só o desenho**, não os condutores, e os acidentes acabaram. Logo o erro **não era do condutor**: o desenho ignorou o terreno, o centro de gravidade e a distância entre eixos.

As duas lições da psicologia dos objetos do dia a dia (Norman):

1. **o mito do erro humano**: a maior parte das falhas vem de **desenhos fracos**, que não reconhecem as capacidades (+) nem as falibilidades (−) das pessoas. Daí o aparente "mau uso" e "erro humano";
2. **um bom desenho tem em conta as limitações humanas**. As pessoas não vão mudar (lei de "Darwin"): o desenho é que se adapta.""",
          [r"Os condutores não mudaram; só o desenho mudou.",
           r"O terreno típico era esse; o desenho é que o tinha de aguentar.",
           r"Um aviso não impede o capotamento; o desenho estável sim."],
          r"mito do erro humano: o erro é quase sempre do desenho."),
        Q("I43", "escondidas", r"No telefone de escritório, `*72` + número reencaminha as chamadas. “Como sei que ainda estão reencaminhadas?” Que falha é esta?",
          r"um estado que não se consegue verificar",
          [r"uma função que não se vê na interface",
           r"um código que não se consegue lembrar",
           r"um *feedback* que chega tarde demais"],
          r"""**Trinta anos de diferença, as mesmas três falhas** (o telefone dos anos 90 e a alavanca do limpa-vidros de 2026, com sete funções):

1. **funções que não se veem** (estão lá, nada as mostra);
2. **códigos que não se lembram** (`*72`; para que lado é o lavar?);
3. **estado que não se verifica** (reencaminhado? "auto" ligado?).

Servem de grelha para qualquer interface: o comando Leitz (um botão: toque curto avança, **toque longo recua**; nada mostra que recuar existe) e o relógio de ginásio (14 ações em 4 botões, com **modos**).""",
          [r"A função até se usa; o problema é saber se ficou ativa.",
           r"Lembrar o código é outra falha; aqui já o marcaste.",
           r"Não é atraso: não há nenhum sinal do estado, nem tarde."],
          r"funções invisíveis, códigos para decorar, estado sem verificação."),
        Q("I44", "iap", r"“Um botão rotativo de volume encontra-se **pelo tato** a 120 km/h; um menu num ecrã tátil não.” Qual das três preocupações da IPM é esta?",
          r"a interação: como se manipula a informação",
          [r"a informação: que informação se mostra",
           r"a apresentação: como se mostra a informação",
           r"a perceção: o que o condutor consegue ver"],
          r"""A **lista de verificação da IPM**, a usar em cada painel:

1. **Informação**: **que** informação mostrar? (velocidade sempre; pressão dos pneus só quando interessa);
2. **Apresentação**: **como** mostrar? (um ponteiro lê-se num relance, um número tem de ser lido; vermelho **só para perigo**);
3. **Interação**: **como** manipular? (o botão rotativo encontra-se pelo tato).

É por isso que o **Euro NCAP**, desde 2026, tira pontos aos carros que põem piscas, buzina e SOS num ecrã tátil: é uma falha de interação (e de funções que não se veem sem olhar).""",
          [r"O que se mostra é o mesmo; muda a forma de o manipular.",
           r"Não é sobre o que se vê, mas sobre como se age.",
           r"Perceção não é uma das três; a lista é informação, apresentação, interação."],
          r"informação (que), apresentação (como se mostra), interação (como se mexe)."),
        Q("I45", "conclusao4", r"Uma porta tem uma **pega** e uma placa “PUSH”. Alguém puxa. De quem é o erro?",
          r"da porta: a pega é um sinal que diz “puxa”",
          [r"da pessoa: a placa estava à vista e era clara",
           r"de ninguém: a porta abre nos dois sentidos",
           r"de quem pôs a placa num sítio pouco visível"],
          r"""Pela lição 1, **quem puxa não se enganou: foi a porta que lhe disse para puxar**. Uma pega convida a puxar; a placa é um remendo para um erro de desenho.

Norman chama **sinalizador** (*signifier*)† a qualquer sinal que diz que ação é possível e onde. Quando a forma contradiz a ação, nenhuma placa resolve bem: **as pessoas reagem à forma antes de lerem**.

Conclusão da Aula 4: muitos "erros humanos" são **erros de desenho**; quem desenha dá às coisas um **bom modelo conceptual** e escolhe um público (as **personas**); desenhar é difícil (o triângulo mágico); **é preciso experimentar e testar várias vezes**.""",
          [r"A forma fala antes da placa: a pessoa fez o que a pega pedia.",
           r"A placa “PUSH” diz que só abre a empurrar.",
           r"Mudar a placa de sítio não resolve: a pega continua a dizer “puxa”."],
          r"sinalizador: a forma diz a ação; placas são remendos."),
        A("I46", "leitz", "P.5", ["(b)"],
          r"O comando do projetor Leitz tem **um botão**: toque curto avança, toque longo recua. Diagnostica-o com as **três falhas** (funções que não se veem, códigos que não se lembram, estado que não se verifica) e propõe um redesenho que as resolva, justificado pela lista **informação / apresentação / interação**.",
          r"as três falhas + a lista de verificação."),
    ])

    # ═══════════════════════ 9 · Modelos mentais ═══════════════════════
    cap("09-modelos-mentais", "9 · O que está na cabeça do utilizador: modelos mentais",
        r"Se o erro é quase sempre do desenho, é preciso perceber como as pessoas pensam que as coisas funcionam. É a Aula 5.", [
        Q("I47", "cognicao", r"Está frio e pões o termóstato a **30 °C** “para aquecer mais depressa”. Aquece mais depressa?",
          r"não: a caldeira vai sempre no máximo; só para mais tarde",
          [r"sim: um valor mais alto faz a caldeira aquecer com mais força",
           r"sim, mas só se a casa estiver muito abaixo da temperatura pedida",
           r"não: acima de 25 °C o termóstato desliga-se por segurança"],
          r"""**Agimos sobre um modelo de como a coisa funciona, não sobre a coisa.** A maioria dos termóstatos é um **interruptor**: a caldeira trabalha no máximo até ao valor pedido e para. Pôr 30 °C só faz com que pare mais tarde.

O mesmo com o botão da passadeira (carregar três vezes; muitos nem estão ligados) e com reiniciar o portátil (resulta, mas por outra razão, e reforça o modelo).

Porque estudar a cognição: os modelos teóricos têm **poder preditivo e explicativo**. Há quadros **internos** (modelos mentais, golfos de Norman, processamento de informação) e **externos** (cognição distribuída, externa, incorporada).""",
          [r"É exatamente o modelo errado: o valor diz quando parar, não a força.",
           r"A força é sempre a máxima; o valor só muda o fim.",
           r"Não há corte aos 25 °C; o efeito é só parar mais tarde."],
          r"agimos sobre o modelo, não sobre a coisa."),
        Q("I48", "mm", r"O Wi-Fi está lento. Uma pessoa reinicia o *router* (“cansa-se”); outra muda de canal (“os vizinhos estão no mesmo”). O que mostra isto sobre os modelos mentais?",
          r"o modelo não se vê: só as ações que produz",
          [r"quem reinicia tem um modelo errado e quem muda de canal tem o certo",
           r"os modelos mentais formam-se lendo o manual do equipamento",
           r"as duas pessoas têm o mesmo modelo e escolhem ações diferentes"],
          r"""Um **modelo mental** é o modelo interno que as pessoas formam de si e das coisas com que interagem (Norman, 1983). Serve para **raciocinar** (como funciona, como interagir) e **reagir** (o que fazer quando corre mal).

O mesmo sintoma, dois modelos, duas ações. **O modelo nunca se vê; só se veem as ações que ele produz.** E **a interface é o único sítio onde se pode corrigir**: mostrando, por exemplo, a ocupação dos canais.""",
          [r"Pode até resultar reiniciar; a questão é que modelos diferentes dão ações diferentes.",
           r"Formam-se a usar e a partir da imagem do sistema, não do manual.",
           r"São dois modelos diferentes (“cansa-se” vs. “canal”), daí as ações."],
          r"modelo invisível → ações visíveis; corrige-se na interface."),
        Q("I49", "sete_c", r"A USB-C entra dos dois lados; uma comporta não abre mais de 100 %. Que conceito de desenho é este?",
          r"restrições: o que não se pode fazer",
          [r"*affordance*: o que o objeto oferece",
           r"mapeamento: comandos ligados aos efeitos",
           r"visibilidade: ver o estado e os comandos"],
          r"""Os **sete conceitos** que informam o modelo mental:

- **visibilidade**: vê-se o estado e os comandos? (o combustível vê-se; a bateria do rato não);
- ***affordance***: o que o objeto oferece fazer (uma pega convida a puxar);
- **mapeamento**: comandos ↔ efeitos (quatro bicos num quadrado, quatro botões em linha);
- **restrições**: o que **não** se pode fazer (USB-C, 100 %);
- **efeitos de transferência**: o que trazes de objetos parecidos;
- **associações culturais**: vermelho = perigo, mas nas bolsas chinesas = subiu;
- ***feedback***: o que diz o que aconteceu (atrasado = segundo toque).

Nenhum é o mecanismo: **todos são imagem do sistema**.""",
          [r"Affordance é o que se oferece fazer; aqui é o que se impede.",
           r"Mapeamento é a relação comando-efeito.",
           r"Visibilidade é ver o estado; aqui o que conta é o limite."],
          r"visibilidade, affordance, mapeamento, restrições, transferência, cultura, feedback."),
        Q("I50", "sete_c", r"Mudas de marca de telemóvel e o gesto de “voltar” está do outro lado: deslizas para o vazio. Que conceito é?",
          r"um efeito de transferência negativo",
          [r"um efeito de transferência positivo",
           r"uma associação cultural",
           r"um problema de *feedback* atrasado"],
          r"""Os **efeitos de transferência** são o que o uso de objetos parecidos traz. Podem ser **positivos** (o que já sabes ajuda: a tesoura, igual desde a infância) ou **negativos**† (atrapalham: o "voltar" do outro lado; as alavancas trocadas nos carros japoneses, em que queres fazer pisca e ligas o limpa-vidros).

A tesoura vista pelos conceitos: *affordance* (corta, pode magoar), mapeamento (os buracos dizem onde vão os dedos), restrições (buraco grande para vários dedos), transferência positiva. Mas um **canhoto** mostra que o modelo "de olhar" não é perfeito.""",
          [r"Positivo seria o que já sabias a ajudar; aqui atrapalha.",
           r"Não é um significado cultural; é um hábito de outro aparelho.",
           r"O feedback está lá; o problema é o hábito trazido."],
          r"transferência: positiva ajuda, negativa atrapalha."),
        Q("I51", "exec", r"Carregar três vezes no botão da passadeira “para o verde vir mais cedo” mostra que característica dos modelos mentais?",
          r"são supersticiosos",
          [r"são incompletos",
           r"são instáveis",
           r"são simplificados"],
          r"""**Características** (Norman, 1983). Os modelos mentais são:

1. **incompletos** (cerca de 40 % dos adultos desenha a corrente da bicicleta na roda da frente: a **ilusão de profundidade explicativa**);
2. **instáveis** (esquecem-se detalhes; evoluem com o uso);
3. **pouco exatos** (o frigorífico);
4. **simplificados**;
5. **supersticiosos** (o termóstato a 30 °C, o botão da passadeira);
6. **expressáveis em regras se-então**.

E são **executáveis**: corre-se o modelo na cabeça para **prever** (o que acontece se...? lado da execução) e **explicar** (porque respondeu assim? lado da avaliação). Cada clique é precedido de uma previsão e seguido de uma explicação.""",
          [r"Incompleto é faltar uma peça (a corrente); aqui é uma crença sem base.",
           r"Instável é mudar e esquecer com o tempo.",
           r"Simplificado é reduzir; aqui a crença é falsa, um ritual."],
          r"incompletos, instáveis, pouco exatos, simplificados, supersticiosos, se-então."),
        A("I52", "exec", "P.6", ["(a)"],
          r"Para o termóstato a 30 °C, o botão da passadeira e o portátil reiniciado: que **característica** do modelo mental mostra cada um? Para o termóstato e para a passadeira, que **conceito de desenho**, aplicado à imagem do sistema, corrigia o modelo? (Pista: o que é que o utilizador não vê?)",
          r"características dos modelos + os sete conceitos (visibilidade, feedback)."),
    ])

    # ═══════════════════════ 10 · Norman, golfos e cognição ═══════════════════════
    cap("10-norman-cognicao", "10 · Agir e verificar: as sete fases, os golfos e a cognição fora da cabeça",
        r"O modelo mental corre a cada ação. Norman parte essa ação em fases, e mostra onde ela pode cair.", [
        Q("I53", "fases", r"Nas sete fases de Norman, em que fase o utilizador pergunta “o que é que o sistema acabou de fazer?”",
          r"6, interpretação da perceção",
          [r"5, perceção do estado do mundo",
           r"7, avaliação da interpretação",
           r"3, sequência de ações"],
          r"""As sete fases de uma ação orientada a um objetivo:

| Fase | Lado | Pergunta |
|:--|:--|:--|
| 1 Objetivo | --- | O que quero fazer? |
| 2 Intenção | execução | Acho que se pode. Como? |
| 3 Sequência | execução | Faço isto, depois isto... |
| 4 Execução | execução | (a mão mexe-se) |
| 5 Perceção | avaliação | O que vejo agora? |
| 6 Interpretação | avaliação | O que fez o sistema? |
| 7 Avaliação | avaliação | Era isto que eu queria? |

Desce-se pela execução (2-4) e sobe-se pela avaliação (5-7). No COL, a fase 5 pede *feedback* em menos de uma décima de segundo; a 6 pede **comando e estado em separado** (pedido 120, atual 92).""",
          [r"A 5 é só ver (“o que vejo?”); a 6 é perceber o que isso quer dizer.",
           r"A 7 compara com o objetivo (“era isto?”).",
           r"A 3 é do lado da execução: planear as ações."],
          r"1 objetivo; 2-4 execução; 5-7 perceção, interpretação, avaliação."),
        Q("I54", "golfos", r"Um ecrã diz “A guardar...” sem progresso nenhum durante um minuto. Que golfo é?",
          r"o da avaliação: perceber o estado pelo que se mostra",
          [r"o golfo da execução: descobrir como se faz o que se quer",
           r"os dois golfos, porque a ação ainda não terminou",
           r"nenhum: é um problema de desempenho do sistema"],
          r"""- **Golfo da execução** ("como é que o faço?"): a distância entre o que quero e as ações oferecidas. Ex.: o comando do projetor; um comando de comporta num submenu. Cobre as fases 2-4.
- **Golfo da avaliação** ("o que aconteceu?"): o esforço de perceber o estado a partir do que o sistema mostra. Ex.: o botão da passadeira sem luz; "A guardar..." sem progresso; uma comporta que leva 3 minutos e não mostra nada. Cobre as fases 5-7.

Atravessa-se com **comandos que correspondem às intenções** e **mostradores que respondem às perguntas**. Visibilidade, *affordance*, mapeamento, restrições e transferência estreitam a execução; *feedback* e visibilidade do estado, a avaliação.""",
          [r"A ação já foi feita; a dúvida é sobre o resultado.",
           r"A execução correu (carregaste em guardar); só falta saber o estado.",
           r"Mesmo lento, o ecrã devia mostrar progresso: é desenho, não só desempenho."],
          r"execução = como faço? avaliação = o que aconteceu?"),
        Q("I55", "golfos", r"O frigorífico de Norman tem os controlos “FREEZER” e “FRESH FOOD”. O congelador está quente. O utilizador roda só o “FREEZER”. Porque falha?",
          r"há uma só unidade de frio, partilhada pelos dois controlos",
          [r"porque a etiqueta “FREEZER” regula o frigorífico e vice-versa",
           r"porque é preciso rodar os dois controlos para o mesmo número",
           r"porque o congelador só arrefece com a porta do frigorífico fechada"],
          r"""**O modelo do utilizador**: duas unidades independentes, um controlo para cada.

**O modelo real**: **uma só unidade de frio**. O controlo "FREEZER" regula o compressor (o frio total); o "FRESH FOOD" regula uma **válvula que divide** o ar frio entre os dois. Mudar qualquer um muda **os dois** compartimentos, e **nada no painel o diz**.

Os dois golfos de uma vez: **execução** (que botão, e quanto?) e **avaliação** (só se sabe daqui a **24 horas**). **Não é erro do utilizador: o desenhador escondeu o mecanismo.**""",
          [r"As etiquetas não estão trocadas; é o mecanismo que está escondido.",
           r"Não é preciso igualar os números; é preciso saber o que cada um faz.",
           r"A porta não entra no problema: o mecanismo de frio é que é partilhado."],
          r"imagem do sistema que esconde o mecanismo = os dois golfos."),
        Q("I56", "quando", r"Para que tipo de uso servem melhor as sete fases?",
          r"aprendizagem exploratória: primeiro uso ou uma situação nova",
          [r"uso automático: tarefas muito treinadas, feitas sem pensar",
           r"uso por peritos, que conhecem todos os atalhos do sistema",
           r"uso repetido, medido em tempo por tarefa"],
          r"""- **Servem melhor para a aprendizagem exploratória**: primeiro uso ou situação nova. Cada fase é consciente e pode falhar (o primeiro dia no COL).
- **Servem menos para o comportamento automático**: as fases encolhem em ciclos minúsculos (conduzir para o trabalho; uma terça-feira normal).
- ...**a não ser que aconteça algo inesperado**: então voltam por inteiro (o primeiro alarme de uma noite de cheia).

Consequência: o ***cognitive walkthrough*** (Aula 6) avalia o **primeiro uso**, fase a fase; os **testes de usabilidade** olham para o uso repetido e o tempo.""",
          [r"No uso automático as fases encolhem e quase não se veem.",
           r"O perito está em modo automático; as fases servem o novato.",
           r"O tempo é dos testes e dos modelos preditivos."],
          r"sete fases = primeiro uso (daí o walkthrough)."),
        Q("I57", "carga", r"Vigiar a parede de 12 ecrãs durante um turno de 8 horas sem incidentes pesa sobretudo em quê?",
          r"na carga atencional: vigiar e manter-se na tarefa",
          [r"na carga cognitiva: perceber, decidir e calcular",
           r"na memória de longo prazo do operador",
           r"na carga motora: carregar em muitos comandos"],
          r"""- **Carga cognitiva**: quanto "poder cerebral" a tarefa gasta (perceber, decidir, calcular). Ex.: um slide denso; decidir uma descarga numa cheia.
- **Carga atencional**: quanta **atenção** gasta (vigiar, reparar, manter-se). Ex.: duas horas de aula; doze ecrãs o dia todo.

Não são o mesmo custo. **Regra**: manter **baixa a carga atencional da parede** (poucas coisas mexem, poucas piscam), para a capacidade cognitiva estar intacta quando chegar a decisão.

O terceiro quadro interno é o **processamento de informação**: o humano como processador com **etapas ordenadas**; serve para prever e encontrar **estrangulamentos**, e leva ao *Model Human Processor* (Aula 10).""",
          [r"Num turno calmo há pouco a decidir; o custo é vigiar.",
           r"A memória de longo prazo não é uma carga da tarefa.",
           r"Sem incidentes quase não há comandos."],
          r"cognitiva = pensar; atencional = vigiar. Parede calma."),
        Q("I58", "distrib", r"No *cockpit*, a autorização de subida passa pela rádio, pelo indicador do piloto e pelo olhar do comandante. Que quadro descreve isto?",
          r"a cognição distribuída",
          [r"a cognição externa: usar papel para fazer contas",
           r"a interação incorporada: o corpo dá significado",
           r"o processamento de informação: etapas numa cabeça"],
          r"""Três quadros **externos**:

- **cognição distribuída**: a cognição acontece **entre pessoas, artefactos e tempo**; a unidade é a tripulação, a sala, não uma cabeça. Hutchins (1995) mostra a **propagação de estados representacionais** (verbal → mental e físico → visual → ...). Estuda a partilha do conhecimento, o verbal e o não verbal, e os mecanismos de coordenação;
- **cognição externa**: representações externas para pensar (listas, mapas, post-its);
- **interação incorporada**: o significado vem da interação física e social.

No COL: **onde fica guardada a última ordem de descarga?** Na cabeça, no ecrã, no registo, na chamada? **É a interface que decide.**""",
          [r"Aqui não é uma pessoa e um papel: é uma equipa e vários meios.",
           r"O foco não é o corpo, mas a informação a passar entre meios.",
           r"Esse é um quadro interno, dentro de uma só cabeça."],
          r"distribuída (entre pessoas e artefactos), externa (papel), incorporada (corpo)."),
        Q("I59", "externa", r"234 × 456 de cabeça, em papel, na calculadora, e CCXXXIV × CDLVI em papel. O que mostra?",
          r"a representação muda a tarefa",
          [r"a memória de trabalho não chega para multiplicar números grandes",
           r"os números romanos são uma associação cultural negativa",
           r"o papel é sempre melhor do que a cabeça para qualquer conta"],
          r"""É **o mesmo problema** com **quatro dificuldades diferentes**: **a representação muda a tarefa**.

Os três mecanismos da **cognição externa**:

1. **externalizar para reduzir a carga de memória** (calendários, listas, alarmes);
2. **descarga computacional**: a ferramenta + uma boa representação faz parte da conta (a multiplicação em colunas; os romanos não deixam);
3. **anotação e rastreio cognitivo** (riscar, sublinhar; mudar post-its de monte).

No projeto, os post-its, *storyboards* e o caderno **são** onde o grupo pensa: **a parede é o modelo**.""",
          [r"Também é verdade, mas não explica porque os romanos são piores no papel.",
           r"Não é cultura: é a notação romana não ter posições para fazer colunas.",
           r"Depende da representação: em romano, o papel quase não ajuda."],
          r"externalizar; descarga computacional; anotar e rastrear."),
        Q("I60", "incorp", r"No COL, a parede é **pública** e os dois ecrãs são **privados**. Onde vai o rascunho de um aviso público ainda por enviar?",
          r"para um ecrã do operador: ainda é só assunto dele",
          [r"para a parede: todos devem ver o aviso a ser escrito",
           r"para a parede, mas a piscar até ser enviado",
           r"para os dois sítios ao mesmo tempo, por segurança"],
          r"""A **interação incorporada** (Dourish, 2001): perceber a interação como **envolvimento prático num ambiente social e físico**.

- **qualidade emocional**: um aparelho hostil usa-se menos e pior;
- **ações públicas em espaços partilhados**: quando o operador se levanta e aponta para a parede, a sala percebe que se passa algo;
- **o corpo faz a mediação**: um grande botão vermelho e uma opção de menu fazem o mesmo, mas **não são a mesma ação**.

Decide-se o que é **de todos** (o estado dos troços, na parede) e o que é **de um operador** (um rascunho, um formulário, no ecrã).""",
          [r"Um rascunho na parede distrai a sala e pode ser lido como enviado.",
           r"Piscar gasta a atenção de todos com algo que ainda não é deles.",
           r"Duplicar confunde: a parede é para o que a sala inteira precisa."],
          r"parede = pública (o que todos veem); ecrãs = privados."),
        A("I61", "golfos", "P.7", ["(c)"],
          r"O frigorífico de Norman: com o **modelo real** (uma só unidade de frio, controlo A = compressor, controlo B = válvula que divide o ar frio), o que se muda para arrefecer o congelador sem estragar o frigorífico? Propõe um redesenho do painel que **estreite os dois golfos**.",
          r"modelo real + golfo da execução e da avaliação."),
    ])

    # ═══════════════════════ 11 · O cognitive walkthrough ═══════════════════════
    cap("11-walkthrough", "11 · Avaliar um esboço: o cognitive walkthrough",
        r"As sete fases dizem onde a ação cai. A Fase 1 do projeto usa-as para avaliar os esboços, antes de haver um protótipo.", [
        Q("I62", "cw_porque", r"Porque se avaliam os **esboços** logo na Fase 1, em vez de esperar pelo protótipo?",
          r"porque corrigir é mais barato cedo: num esboço, minutos",
          [r"porque o walkthrough só funciona em papel e não em ecrã",
           r"porque os utilizadores reais só estão disponíveis no início",
           r"porque os esboços mostram os tempos de resposta do sistema"],
          r"""Corrigir um problema custa: **minutos** a redesenhar um esboço (Fase 1, *walkthrough*), **uma hora** no Figma (Fase 2, heurística sobre *wireframes*), **um dia** (Fase 3, testes sobre o protótipo).

Os **métodos de inspeção** (um avaliador examina, sem utilizadores reais) encontram **30 a 90 %** dos problemas que os testes encontram. **Um avaliador sozinho encontra cerca de um terço**, por isso a Fase 1 usa **dois ou três avaliadores por esboço**. Custa horas, não uma semana.""",
          [r"Também se faz sobre ecrãs; o motivo é o custo de corrigir tarde.",
           r"O walkthrough não usa utilizadores reais: é uma inspeção.",
           r"Esboços não mostram tempos; isso é dos testes."],
          r"inspeção cedo: barata; 1 avaliador ≈ 1/3 → 2 ou 3."),
        Q("I63", "cw", r"Quem deve fazer o *cognitive walkthrough* aos esboços do teu grupo?",
          r"alguém com distância do desenho, a fazer de novato",
          [r"os membros do grupo, que sabem o que cada ecrã quer dizer",
           r"utilizadores reais experientes, para medir a rapidez",
           r"o professor sozinho, como perito em usabilidade"],
          r"""Um avaliador **que não desenhou** simula um **utilizador de primeira vez** a fazer **uma tarefa**, **um passo de cada vez**, e pergunta: **saberia o que fazer? perceberia o que aconteceu?**

Quanto mais **distância**, mais veem (não sabem o que o desenhador "queria dizer"). Não precisam de ser peritos; 2 ou 3 por esboço.

- **Encontra**: confusão, becos sem saída, *feedback* em falta, etiquetas erradas, **passos que ninguém desenhou**.
- **Não encontra**: **rapidez**, **erros de treinados**, nem o que fica fora das tarefas escolhidas; e dá alguns **falsos alarmes**.""",
          [r"Quem desenhou sabe o que queria dizer: é o pior avaliador.",
           r"Rapidez e peritos são dos testes; aqui simula-se o primeiro uso.",
           r"Um avaliador só encontra cerca de um terço; e precisa de distância, não de título."],
          r"avaliador com distância; persona de primeira vez; passo a passo."),
        Q("I64", "cw_q", r"Num aviso de *cookies*, “Rejeitar tudo” está escondido atrás de “Gerir preferências”. Que pergunta do *walkthrough* falha?",
          r"Q2: vai reparar que a ação certa está disponível?",
          [r"Q1: vai tentar atingir o efeito certo?",
           r"Q3: vai associar a ação certa ao efeito que quer?",
           r"Q4: depois de agir, vê que está a progredir?"],
          r"""Em cada passo da sequência correta, quatro perguntas, **sim ou não, sempre com a razão**:

| | Pergunta | Fases | Falha típica |
|:-:|:--|:--|:--|
| Q1 | Vai tentar o **efeito certo**? | 1-2 | START que só funciona com o travão: ninguém sabe que o passo existe |
| Q2 | Vai **reparar que a ação está disponível**? | 3 | "Rejeitar tudo" escondido |
| Q3 | Vai **associar a ação ao efeito**? | 3-4 | quatro bicos, quatro botões em linha |
| Q4 | **Vê que progride**? | 5-7 | o botão do elevador que não acende |

Versão curta (Spencer): sabe o que fazer? (Q1-Q3) sabe que fez e progride? (Q4)""",
          [r"A pessoa até quer rejeitar (efeito certo); não vê onde.",
           r"Se a visse, saberia o que faz; o problema é não a ver.",
           r"Nem chega a agir: a falha é antes."],
          r"Q1 efeito certo; Q2 vê a ação; Q3 liga ação-efeito; Q4 vê progresso."),
        Q("I65", "cw_q", r"Um avaliador responde “sim, ele saberia” à Q3 de um passo, mas não aponta nada no esboço. Como se regista?",
          r"como “não”: sem algo no esboço, a resposta é não",
          [r"como “sim”, porque o avaliador conhece bem o domínio",
           r"como “talvez”, e decide-se no fim da sessão",
           r"não se regista: discute-se até haver consenso"],
          r"""**Um "sim" também precisa de razão**: o que, no esboço, faz o utilizador acertar? "Ele saberia" não é evidência. **Se não consegues apontar para nada no esboço, a resposta é não.**

Cada "não" é um problema com uma **severidade** (Nielsen):

| 0 | 1 | 2 | 3 | 4 |
|:-:|:-:|:-:|:-:|:-:|
| não é problema | cosmético | menor | **maior** | **catástrofe** (bloqueia) |

O resultado é uma **tabela**: uma linha por passo, Q1 a Q4, a razão de cada "não" e a severidade.""",
          [r"O conhecimento do avaliador não substitui o que está no esboço.",
           r"As respostas são sim ou não; o “talvez” esconde o problema.",
           r"Regista-se tudo; discussões longas viram um problema registado."],
          r"sem razão apontável no esboço = não. Severidade 0-4."),
        Q("I66", "tiago", r"O Tiago (1.ª semana) quer subir Touvedo para **120 m³/s**. O campo diz “Setpoint (%)”. Que pergunta falha e com que severidade?",
          r"Q3, severidade 4: o termo é do mecanismo, não da tarefa",
          [r"Q2, severidade 3: o campo parece só de leitura",
           r"Q4, severidade 3: o valor aparece como se estivesse feito",
           r"Q1, severidade 2: ele não sabe que tem de mudar o caudal"],
          r"""O *walkthrough* do Tiago (5 passos, 4 problemas, **um por pergunta**):

| Passo | Falha | Problema | Sev. |
|:--|:-:|:--|:-:|
| 2 encontrar os comandos | Q2 | **comando que parece mostrador** | 3 |
| 3 escrever 120 | Q3 | **% onde se esperava m³/s** | 4 |
| 4 verificar Ponte da Barca | Q1 | a regra **vive na cabeça das pessoas, não no ecrã** | 3 |
| 5 confirmar | Q4 | o valor aparece **como se já estivesse feito** | 3 |

No passo 3 ele pode escrever 120 %, que abre a comporta toda, ou desistir: **bloqueia**, severidade 4.""",
          [r"Esse é o passo 2 (encontrar os comandos).",
           r"Esse é o passo 5 (confirmar).",
           r"Ele sabe o que quer; não sabe o que o campo quer dizer."],
          r"Tiago: Q2 mostrador, Q3 %, Q1 regra na cabeça, Q4 feito/pedido."),
        Q("I67", "cw_papeis", r"A meio do *walkthrough*, um desenhador diz: “é óbvio que o setpoint é a abertura; explica-se na formação”. O que dizem as regras de Spencer?",
          r"não se defende o desenho: regista-se a falha e segue-se",
          [r"o facilitador deve explicar o termo e repetir o passo",
           r"o grupo deve redesenhar o campo ali mesmo, num post-it",
           r"o avaliador deve aceitar, já que haverá formação"],
          r"""Papéis: **facilitador** (do grupo que desenhou; mostra o esboço e diz o que está lá, **mais nada**), **avaliadores** (2 ou 3, do outro grupo, em voz alta, com razão), **registador** (escreve **todas** as falhas), **cronometrista** (opcional).

**Regras de Spencer**:

1. **não se desenha** durante o *walkthrough* (a ideia vai para um post-it, discutida no fim);
2. **não se defende o desenho**;
3. **regista-se todas as falhas**, mesmo as "óbvias";
4. **três minutos por passo**.

Sem estas regras, vira uma reunião de desenho e deixa de avaliar. A **Fase 1**: persona, 3 missões (rotina, alarme, coordenador), sequência correta de 5 a 10 passos, ~15 min por grupo, e as tabelas + meia página com os 3 piores problemas **no mesmo dia**.""",
          [r"O facilitador só diz o que está no esboço: não explica.",
           r"Regra 1: não se desenha durante; a ideia fica num post-it.",
           r"A formação não está lá às 3 da manhã: regista-se a falha."],
          r"Spencer: não desenhar, não defender, registar tudo, 3 min/passo."),
        A("I68", "cw_papeis", "P.11", ["(c)"],
          r"Se um avaliador encontra cerca de **um terço** dos problemas, quantos encontram **três** avaliadores? Supõe que cada um encontra cada problema com probabilidade 1/3, independentemente dos outros.",
          r"fração encontrada = 1 − (1 − L)^i."),
    ])

    # ═══════════════════════ 12 · Mostrar dados ═══════════════════════
    cap("12-visualizacao", "12 · Mostrar dados: um gráfico faz uma tarefa",
        r"Os painéis do COL estão cheios de números. A Aula 7 ensina a escolher a imagem certa para cada pergunta do operador.", [
        Q("I69", "tarefa", r"O operador quer saber **quando** a subida de Touvedo das 14:00 chega a Ponte de Lima. Tabela, mapa ou gráfico?",
          r"um gráfico de linhas: responde a “quando”",
          [r"uma tabela: responde a “quando” com o valor exato",
           r"um mapa: responde a “quando” pela ordem das estações",
           r"uma tarte: mostra a parte de cada estação no total"],
          r"""Regra do módulo: **primeiro nomeia-se a tarefa**, depois os dados, só no fim a imagem. Escolhe-se a que transforma a tarefa num **relance**.

- **Tabela**: que **valor** está fora do normal?
- **Mapa** (esquema do rio): **onde**, e por que ordem?
- **Gráfico** de linhas: **quando** chega a onda?

O operador precisa das três **à vista e ligadas** (selecionar no mapa realça na tabela e no gráfico).

Os exemplos históricos: **Minard** (Napoleão na Rússia, seis variáveis numa folha) e **Snow** (cólera no Soho: as mortes à volta da bomba de Broad Street).""",
          [r"A tabela dá o valor exato, não o momento da chegada.",
           r"O mapa diz onde; o tempo vê-se num gráfico.",
           r"Parte de um todo não é a pergunta; é tempo."],
          r"tabela = valor; mapa = onde; gráfico = quando."),
        Q("I70", "tarefa", r"O mantra de Shneiderman: **visão geral primeiro, zoom e filtro, detalhes**. Como fica no COL?",
          r"parede = visão geral; ecrãs = zoom; detalhes sempre à vista",
          [r"ecrãs = visão geral; parede = zoom; detalhes num menu",
           r"parede = detalhes; ecrãs = visão geral; zoom por pedido",
           r"tudo na parede, para nada ficar escondido dos outros"],
          r"""- **Visão geral primeiro**: a **parede de 12 ecrãs**, o rio inteiro num relance;
- **zoom e filtro**: os **dois ecrãs do operador** (uma barragem, um troço, uma janela de tempo);
- **detalhes, sempre à vista**: cada número com o seu detalhe no ecrã do painel. **Nada espera atrás de um clique** (no COL não há menus).

As outras tarefas de Shneiderman: **relacionar**, **histórico**, **extrair**. E os **sete tipos de dados**: 1D (o registo das ordens), 2D (o rio), 3D (o corte da barragem), temporal (caudais hora a hora), multidimensional (cada comporta com vários atributos), árvore (categorias de alarmes), rede (quem é avisado).""",
          [r"Ao contrário: a parede é a visão geral; e no COL não há menus.",
           r"A parede não serve para detalhe pequeno: é pública e vista a 4 m.",
           r"O detalhe de uma decisão é do operador, nos ecrãs."],
          r"overview (parede) → zoom/filtro (ecrãs) → detalhe à vista."),
        Q("I71", "catalogo", r"Cleveland e McGill mediram a precisão com que se leem as codificações visuais. Qual é a ordem, da melhor para a pior, para “quanto”?",
          r"posição e comprimento; depois ângulo e área; por fim a cor",
          [r"cor; depois área; depois posição e comprimento",
           r"ângulo e área; depois posição; por fim o comprimento",
           r"área; depois cor; depois ângulo e posição"],
          r"""**Posição e comprimento** leem-se melhor; **ângulo e área** mal; **cor** pior de todas para "quanto".

Daí o catálogo:

- **comparar → barras**: eixo **em zero**, ordenadas (exceto o tempo), horizontais com etiquetas compridas, **uma cor** (outra só para a que importa);
- **parte de um todo**: a **tarte** só com **até 5 fatias, uma dominante**; a **barra empilhada a 100 %** compara composições (uma tarte **nunca** compara duas);
- **tendência → linhas**: tempo na horizontal, **nunca ligar categorias**, **sem suavizar**, eventos marcados, inclinações perto de **45°**;
- ***sparklines*** (do tamanho de uma palavra; só se comparam com a mesma escala).""",
          [r"A cor é a pior para quantidades.",
           r"O ângulo (tarte) lê-se pior do que o comprimento (barras).",
           r"A área lê-se mal; não pode vir primeiro."],
          r"posição/comprimento > ângulo/área > cor."),
        Q("I72", "box", r"Onze caudais ordenados: 60, 75, 80, 90, 95, 100, 110, 120, 140, 150, 260. Q1 = 80, Q3 = 140. Qual é *outlier*?",
          r"260: está acima da barreira de cima, 230",
          [r"60 e 260: são o mínimo e o máximo",
           r"nenhum: todos ficam dentro de 1,5 × a mediana",
           r"150 e 260: estão acima do terceiro quartil"],
          r"""O ***box plot*** (Tukey): mínimo, Q1, mediana, Q3, máximo e os *outliers*.

1. Mediana: o 6.º de 11 = **100**.
2. Q1 = mediana da metade de baixo (60, 75, **80**, 90, 95) = **80**; Q3 = mediana da de cima (110, 120, **140**, 150, 260) = **140**.
3. **IQR** = 140 − 80 = **60**; 1,5 × 60 = **90**.
4. Barreiras: 80 − 90 = **−10** e 140 + 90 = **230**.
5. **260 > 230 → *outlier*** (um ponto). O bigode de cima vai até ao maior valor dentro, **150**; o de baixo até **60**.

**Metade dos dias está dentro da caixa.** No COL, a faixa "normal para este mês" atrás de um valor é um *box plot* deitado.""",
          [r"60 está acima de −10: é o fim do bigode, não um outlier.",
           r"A barreira usa 1,5 × IQR a partir dos quartis, não a mediana.",
           r"Estar acima de Q3 não basta: 150 está dentro da barreira (230)."],
          r"IQR = Q3 − Q1; barreiras Q1 − 1,5·IQR e Q3 + 1,5·IQR."),
        Q("I73", "muitas", r"Para mostrar as palavras mais usadas pelos operadores nas entrevistas, um colega propõe uma **nuvem de palavras**. O que diz o módulo?",
          r"nunca: uma lista ordenada de frequências diz mais",
          [r"bom, desde que as cores sigam uma escala sequencial",
           r"só com até cinco palavras, uma delas dominante",
           r"bom para a parede, porque se lê num relance"],
          r"""A **nuvem de palavras**: sem contexto, sem comparação, sem ordem, e **as palavras compridas parecem importantes**. Uma **lista ordenada** diz mais. **Nunca.**

O resto do catálogo para muitas dimensões e estruturas:

- **dispersão** (relação entre duas variáveis; **correlação não é causa**) e **bolhas** (o tamanho só para "grande ou pequeno");
- **coordenadas paralelas** (a ordem dos eixos muda o que se vê);
- ***heatmap*** (a cor lê-se mal para "quanto", bem para **padrão**: a onda a descer);
- ***treemap***, **nós e ligações** (o que são nós, arestas, tamanho, cores?), ***Sankey*** (de onde, para onde, quanto), **coroplético** (a escala de cor decide tudo).""",
          [r"A cor não resolve: o tamanho da palavra engana na mesma.",
           r"Essa é a regra da tarte, não da nuvem.",
           r"Lê-se depressa, mas mal: o comprimento da palavra parece importância."],
          r"nuvem de palavras: nunca; lista ordenada."),
        Q("I74", "paineis", r"Um painel do COL mostra só “122”. Pelas regras do módulo, o que falta a esta **métrica**?",
          r"unidade, hora da leitura, tendência e limiar",
          [r"uma cor diferente para cada estação do rio",
           r"um manómetro 3D para o valor parecer mais real",
           r"o mesmo número repetido em cima de uma barra"],
          r"""Vocabulário: ***dashboard*** = um ecrã; **painel** = **uma pergunta**; **métrica** = **um número com unidade, tendência e limiar** (e a hora).

O painel de Touvedo, pela ordem **número → tendência → estado → comando**: o número grande com unidade e hora (122 m³/s, 14:52); as últimas 24 h em *sparkline* com o limiar; **comando e estado separados** (pedido 120, atual 122); a abertura contra o máximo; quem deu a última ordem e o que muda a jusante; **azul para dados, âmbar para ordem ativa, vermelho só para alarme**. Nada pisca.

As oito regras do COL incluem: um painel, uma pergunta; números com unidade e hora ("sem hora, um dado velho parece vivo"); limiares desenhados; a mesma escala em painéis comparáveis (*small multiples*); barras em zero, sem 3D, uma cor um significado.""",
          [r"Cor por estação é decoração; o que falta é o contexto do número.",
           r"3D é chartjunk e quebra a integridade gráfica.",
           r"Repetir o número é tinta redundante."],
          r"métrica = número + unidade + hora + tendência + limiar."),
        Q("I75", "cor", r"Que escala de cor para o **desvio do nível em relação ao normal do mês**?",
          r"divergente: o normal é um meio com significado",
          [r"sequencial: é uma quantidade, de claro a escuro",
           r"categórica: cada estação com a sua cor",
           r"arco-íris: mais cores dão mais precisão"],
          r"""- **Sequencial**: quantidades, claro → escuro (caudal, chuva).
- **Divergente**: há um **ponto médio com significado** (zero, normal, limiar): duas cores a partir do meio.
- **Categórica**: classes **sem ordem**: poucas cores, bem separadas.

O mapa dos condados dos EUA: com **intervalos iguais**, 3138 de 3141 condados caem em duas classes e o mapa fica em dois tons; com **quantis** e escala **divergente** vê-se quem cresce e quem encolhe.

**Daltonismo**: ~**8 % dos homens** e 0,5 % das mulheres confundem vermelho e verde: usa azul e laranja, ou dá ao vermelho um **segundo sinal** (forma, posição, texto).""",
          [r"O desvio tem sinal (acima/abaixo do normal); o meio conta.",
           r"Não são classes sem ordem: é um valor com sinal.",
           r"Mais cores não dão precisão; confundem."],
          r"sequencial, divergente (meio com significado), categórica."),
        Q("I76", "integ", r"NYT, 1978: o consumo sobe de 18 para 27,5 mpg (+53 %); no gráfico a linha passa de 0,6 para 5,3 polegadas (+783 %). Qual é o **fator de mentira**?",
          r"cerca de 14,8",
          [r"cerca de 1,5",
           r"cerca de 8,8",
           r"cerca de 0,07"],
          r"""**Fator de mentira** = efeito mostrado no gráfico ÷ efeito nos dados, com efeito = (novo − velho)/velho.

- Dados: (27,5 − 18)/18 = 9,5/18 = **0,53**.
- Gráfico: (5,3 − 0,6)/0,6 = 4,7/0,6 = **7,83**.
- Fator: 7,83/0,53 ≈ **14,8**. Tufte só aceita **0,95 a 1,05**.

Mais integridade (Tufte): **razão de tinta de dados perto de 1** (apagar o que não é dados e o redundante); sem ***chartjunk*** (moiré, grelhas pesadas, "patos"). **Cinco princípios**: proporcional; **variação nos dados, não no desenho**; **sem dimensões a mais** (nada de 3D para um número); etiquetar tudo; **em contexto**.""",
          [r"1,5 é 27,5/18, a razão dos valores, não o fator de mentira.",
           r"8,8 é 5,3/0,6, a razão dos comprimentos; falta dividir pelo efeito real.",
           r"Está invertido: dados ÷ gráfico."],
          r"fator = efeito no gráfico / efeito nos dados (aceitável 0,95-1,05)."),
        A("I77", "box", "P.13", ["(c)"],
          r"Faz o *box plot* (cinco números, barreiras, *outliers*) de nove dias: 40, 120, 70, 95, 85, 100, 300, 90, 110 m³/s.",
          r"ordenar; mediana; Q1/Q3 das metades; IQR; barreiras a 1,5·IQR."),
        A("I78", "integ", "P.15", ["(a)"],
          r"Duas barras: Alto Lindoso **118** e Touvedo **122** m³/s, com o eixo a começar em **116**. Qual parece largar muito mais? Calcula o fator de mentira. Como mostrarias a diferença sem mentir?",
          r"fator de mentira com o eixo cortado."),
    ])
