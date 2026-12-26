"""História de IPM, perguntas acrescentadas aos Módulos 2 a 4 (matéria dos slides que ainda não tinha escolha múltipla).
Lido pelo perguntas.py: {id da pergunta anterior: [perguntas que entram logo a seguir]}. Formato de Q em historia_a.py.
Ids J01, J02...: não mudar nem reutilizar (o progresso guardado e a letra da certa dependem deles)."""


def novas(Q):
    return {
    # ═══════════════════════ Módulo 2 ═══════════════════════
    "I07": [
        Q("J03", "eixos", r"Dentro da mesma população há **diferenças individuais** de quatro tipos. Qual é a correspondência certa?",
          r"ler da direita para a esquerda → cultural; resistir à mudança → motivação e atitude",
          [r"ler da direita para a esquerda → física; ver mal ao perto → traço pessoal do utilizador",
           r"resistir à mudança → cultural; preferir aprender a experimentar → física",
           r"ver mal ao perto → motivação e atitude; usar gíria de adolescente → física"],
          r"""Os quatro tipos de diferença:

- **traços pessoais**: como a pessoa aprende ou trabalha;
- **físicas**: visão, audição, deficiências, efeitos da idade no corpo;
- **culturais**: sentido da leitura, expressões, símbolos, e também a idade como cultura (adolescente e adulto);
- **motivação e atitude**: vontade de coisas novas ou resistência à mudança.

Estas diferenças podem dividir uma população em **subgrupos** de utilizadores.""",
          [r"O sentido da leitura vem da cultura, e a visão é uma diferença física.",
           r"Resistir à mudança é atitude; a forma de aprender é um traço pessoal.",
           r"A visão é física; a gíria de uma geração é cultural."],
          r"pessoais, físicas, culturais, motivação e atitude."),
    ],
    "I08": [
        Q("J04", "pericia", r"A Rita já **prevê** o que o programa vai fazer, **diagnostica** os problemas sozinha e quer aprender mais. Ainda não inventou processos próprios. Em que nível está?",
          r"competente",
          [r"principiante",
           r"principiante avançada",
           r"perita"],
          r"""O **competente** ganhou, com o tempo de uso, um **modelo mental sólido**: prevê, planeia melhor, diagnostica e resolve problemas, e **está disposto a aprender mais**.

A fronteira com o vizinho de baixo é o modelo mental: o principiante avançado sabe **executar** as suas tarefas, mas não explica o que correu mal. A fronteira com o perito é a criação: o **perito** faz do produto parte da sua atividade, **cria processos próprios** e puxa pelos limites do sistema.""",
          [r"O principiante ainda não sabe o que fazer e tem medo de falhar.",
           r"Esse nível executa as tarefas de que precisa, mas não diagnostica problemas.",
           r"Falta-lhe criar processos próprios, que é o que marca o perito."],
          r"competente = prevê e diagnostica; perito = cria processos próprios."),
    ],
    "I12": [
        Q("J05", "vies", r"Perguntas a dez colegas se desperdiçam comida na cantina. Todos dizem “quase nunca”, mas os caixotes estão cheios. Que enviesamento é, e qual o antídoto?",
          r"desejabilidade social: pergunta por factos recentes, não por virtudes",
          [r"aquiescência: repete a mesma pergunta com mais entusiasmo da tua parte",
           r"confirmação: entrevista mais pessoas até alguém admitir que desperdiça",
           r"amostragem: troca os colegas por amigos que conheças melhor e há mais tempo"],
          r"""Na **desejabilidade social** as pessoas dizem o que as **faz parecer bem**. Perguntar por uma virtude ("desperdiças?") convida a isso. Perguntar por um facto ("o que ficou no teu tabuleiro ontem?") não.

Melhor ainda é **observar**: os caixotes não têm vergonha.""",
          [r"Ninguém estava a concordar com uma proposta tua, e o entusiasmo só piorava.",
           r"A confirmação é um erro de quem entrevista: notar só o que já esperava.",
           r"Os amigos são o exemplo do enviesamento de amostragem, não a cura."],
          r"desejabilidade social → factos recentes, não virtudes."),
        Q("J06", "vies", r"“Achas bem haver um botão para reservar a mesa?” Os oito entrevistados dizem que sim. Porque é que isto prova pouco?",
          r"as pessoas tendem a concordar com aquilo que quem pergunta lhes propõe",
          [r"oito entrevistas nunca chegam para tirar uma conclusão qualitativa",
           r"as pessoas esquecem-se do que fizeram na última visita à cantina",
           r"os entrevistados querem parecer mais organizados do que são"],
          r"""É a **aquiescência**: perante uma proposta, dizer "sim" é o caminho mais fácil. O antídoto é **evitar sim/não** e dar **alternativas reais** ("reservar a mesa, ver a fila em direto, ou pagar antes: qual te teria ajudado ontem?").

Distingue os dois parecidos: na **aquiescência** a pessoa concorda **contigo**; na **desejabilidade social** defende a **imagem dela**.""",
          [r"O problema está na forma da pergunta; com cem pessoas o “sim” continuava fraco.",
           r"Isso é o enviesamento de memória, e aqui não se perguntou pelo passado.",
           r"Isso é a desejabilidade social; um botão de reservas não mexe com a imagem de ninguém."],
          r"aquiescência → nada de sim/não, dar alternativas reais."),
        Q("J07", "vies", r"O grupo já está convencido de que o problema da cantina são as filas. O que deve fazer **antes** das entrevistas, para não ver só o que confirma isso?",
          r"escrever que resposta provaria que o grupo está errado",
          [r"combinar entre todos a conclusão a que querem chegar",
           r"perguntar logo de início se as filas são o maior problema",
           r"escolher pessoas que se queixem das filas todos os dias"],
          r"""É o antídoto do enviesamento de **confirmação**: decides **antes** o que te faria mudar de ideias. Se só escreves as notas depois, o cérebro guarda o que bate certo e deixa cair o resto.

Fica a lista completa: os enviesamentos **teus** são a confirmação, a indução e a amostragem; os **do entrevistado** são a desejabilidade social, a aquiescência e a memória.""",
          [r"Isso é fixar a confirmação por escrito.",
           r"Isso é uma pergunta indutora: já traz a resposta dentro.",
           r"Isso junta um enviesamento de amostragem ao de confirmação."],
          r"confirmação → escrever antes o que provaria que estás errado."),
    ],
    "I14": [
        Q("J08", "regras", r"Uma ficha começa assim: “**Rui, operador de nível 2, responsável pelo turno da noite**”, e a seguir lista as funções do posto. Que regra das personas falha?",
          r"representam padrões de comportamento, não cargos",
          [r"devem ter algum detalhe pessoal, como a hora do turno",
           r"devem ficar pelos 3 ou 4 objetivos em cada persona",
           r"devem ser criadas para o contexto de um projeto específico"],
          r"""É a **regra 7**: uma persona representa um **padrão de comportamento**, não a descrição de um cargo. Dois operadores de nível 2 podem trabalhar de formas opostas, e duas pessoas com cargos diferentes podem ter o mesmo padrão.

Junta-lhe a **regra 2**: o que **separa** uma persona de outra são os **objetivos**. O comportamento descreve-a; o objetivo distingue-a das outras.""",
          [r"O detalhe pessoal (regra 4) ajuda a lembrar, mas não é o que está mal aqui.",
           r"A ficha nem chegou aos objetivos: o erro está em descrever o posto.",
           r"A ficha é deste projeto; o problema é ser um cargo."],
          r"persona = padrão de comportamento, não cargo; separam-se por objetivos."),
        Q("J09", "regras", r"A cantina gostava que a persona principal fosse alguém que **janta lá todos os dias e compra sobremesa**. Quase ninguém é assim. O que dizem as regras?",
          r"satisfazer a audiência mais ampla, não a de vendas",
          [r"fazer uma persona por cada segmento de mercado da cantina",
           r"escolher o cliente que mais gasta, porque é ele quem paga",
           r"juntar todos os clientes numa só persona, com a média deles"],
          r"""É a **regra 3**: a persona serve a **audiência mais ampla**, quem vai mesmo usar o sistema, e não o cliente ideal de quem vende.

A **regra 9** completa: **não há correlação direta** entre segmentos de mercado e personas. Um segmento diz **quem compra**; uma persona diz **o que alguém quer conseguir**.""",
          [r"A regra 9 diz que segmentos e personas não correspondem um a um.",
           r"Esse é o público de vendas, que a regra 3 manda não seguir.",
           r"Uma média não se comporta como ninguém; a persona é uma pessoa-exemplo concreta."],
          r"audiência ampla, não a de vendas; segmento ≠ persona."),
        Q("J10", "regras", r"Um colega quer poupar tempo e trazer as personas de uma app de ginásio do ano passado para o projeto das barragens. Porque não?",
          r"cada persona cria-se no contexto de um projeto específico",
          [r"uma persona só pode ser usada pela pessoa que a escreveu",
           r"as personas de ginásio têm demasiados detalhes pessoais",
           r"um projeto novo obriga a ter pelo menos dez personas novas"],
          r"""É a **regra 6**. Os objetivos, as frustrações e o contexto só fazem sentido **para um projeto**: "ver o progresso num relance, de mãos ocupadas" não ajuda a decidir como se abre uma comporta.

E as novas seguem os limites que já conheces: **poucas** personas (regra 8), cada uma com **3 ou 4 objetivos** (regra 5), simples e **memoráveis** (regra 1).""",
          [r"As personas são uma ferramenta de toda a equipa.",
           r"O detalhe pessoal é recomendado pela regra 4.",
           r"O conjunto deve ser pequeno: 3 ou 4 no máximo."],
          r"persona: um projeto, poucas, 3 ou 4 objetivos cada."),
    ],
    "I16": [
        Q("J11", "t2", r"T2 tem três frentes: **utilizador**, **tecnologia** e **objetivos**. A que frente pertence a pergunta “que **metáforas** reconhece?”, e a que frente “o que é **crítico** e o que é opcional?”",
          r"utilizador; objetivos",
          [r"tecnologia; objetivos",
           r"utilizador; tecnologia",
           r"objetivos; utilizador"],
          r"""As perguntas de cada frente:

- **utilizador**: o que sabe? o que quer? do que é capaz? que **metáforas** reconhece? que à-vontade tem com a tecnologia?
- **tecnologia**: qual se pode usar? que características tem? que **alternativas** há?
- **objetivos**: o que deve o sistema fazer? o que é **crítico**, o que é **opcional**? que **prioridades**?

Uma metáfora (a pasta, o caixote do lixo) vive na cabeça da pessoa. O que é crítico decide-se pelo que o sistema tem de cumprir.""",
          [r"A metáfora é algo que a pessoa reconhece, não uma característica do aparelho.",
           r"Crítico ou opcional é uma prioridade do sistema, não uma propriedade da tecnologia.",
           r"Está trocado: a metáfora é do utilizador e a prioridade é dos objetivos."],
          r"T2: utilizador (sabe, quer, metáforas), tecnologia (alternativas), objetivos (crítico, prioridades)."),
    ],
    "I22": [
        Q("J12", "negoc", r"Na negociação do desenho, nem tudo pesa o mesmo. O que é a **linha de base**, que tem de ser sempre cumprida?",
          r"os objetivos funcionais do sistema",
          [r"as preferências do chefe",
           r"o orçamento e o prazo",
           r"a tecnologia mais recente"],
          r"""Os **objetivos funcionais têm de ser cumpridos**: se a comporta não abre, não há desenho que salve o sistema. A partir dessa base, **têm-se em conta** as limitações do **utilizador** e as da **tecnologia**, e negoceia-se.

A ordem é: cumprir a função, respeitar os limites dos dois lados, **negociar e depois iterar**.""",
          [r"O chefe é um *stakeholder* entre vários; decide-se com evidência.",
           r"São restrições reais, mas os slides põem a função como base.",
           r"A tecnologia entra como limitação a respeitar, não como objetivo."],
          r"a função é a base; os limites do utilizador e da tecnologia negoceiam-se."),
    ],
    "I26": [
        Q("J13", "esb_prot", r"Que grupo de palavras descreve só o **protótipo**?",
          r"didático, responde, testa, resolve",
          [r"evocativo, sugere, explora, pergunta",
           r"tentativo, propõe, descreve, refina",
           r"específico, provoca, testa, sugere"],
          r"""As duas listas dos slides:

- **esboço**: evocativo, sugere, explora, **pergunta**, propõe, provoca, tentativo, não compromete;
- **protótipo**: didático, descreve, refina, **responde**, testa, resolve, específico, é uma representação.

Para não decorar: o esboço **abre** (pergunta, propõe) e o protótipo **fecha** (responde, resolve). É o contraste de propósito em palavras.""",
          [r"São todas do esboço: abrem possibilidades.",
           r"“Tentativo” e “propõe” são do esboço; só as outras duas são do protótipo.",
           r"“Provoca” e “sugere” são do esboço."],
          r"esboço pergunta e propõe; protótipo responde e resolve."),
        Q("J14", "esb_prot", r"Do **desenho inicial** ao **desenho final**, qual é a ordem certa das atividades?",
          r"ideias → *walkthrough* → afinar ecrãs → heurística e testes → ensaio no terreno",
          [r"ideias → heurística e testes → *walkthrough* → ensaio no terreno → afinar os ecrãs",
           r"afinar ecrãs → ideias → ensaio no terreno → *walkthrough* → heurística e testes",
           r"*walkthrough* → ideias → afinar ecrãs → ensaio no terreno → heurística e testes"],
          r"""Cada etapa usa um artefacto mais acabado do que a anterior:

1. *brainstorming* de ideias → **muitos esboços**;
2. escolher uma representação → **variações e detalhes** em esboço;
3. ***walkthrough*** centrado na tarefa e redesenho → esboços ou protótipos de **baixa** fidelidade;
4. afinar a interface e os ecrãs → protótipos de **baixa a média** fidelidade;
5. **avaliação heurística** e **testes de usabilidade** → **alta** fidelidade;
6. ensaio limitado no terreno, testes alfa e beta → **sistemas a funcionar**.""",
          [r"O *walkthrough* vem antes: trabalha com esboços, a heurística com algo mais acabado.",
           r"Não se afina um ecrã antes de haver ideias entre as quais escolher.",
           r"O *walkthrough* precisa de um esboço, logo as ideias vêm primeiro."],
          r"a fidelidade sobe a cada etapa: esboço → baixa → média → alta → sistema."),
    ],
    "I29": [
        Q("J15", "buxton", r"“**Desenhar é escolher**.” Em que **dois sítios** do processo há lugar para a criatividade?",
          r"a enumerar opções mesmo distintas e a definir os critérios de escolha",
          [r"a escolher as cores do ecrã e a desenhar os ícones de cada botão",
           r"a gerar a primeira ideia e a defendê-la até ao fim do projeto",
           r"a escrever o relatório e a preparar a apresentação final do grupo"],
          r"""A primeira criatividade é óbvia: **gerar opções que sejam mesmo diferentes** umas das outras (elaboração). A segunda passa despercebida: **inventar os critérios**, ou heurísticas, com que se escolhe (redução).

- **elaboração** = procurar **oportunidades**;
- **redução** = tomar **decisões**.

O critério "que sensor têm todos os telemóveis?", que vais ver no 10x10, é um exemplo da segunda.""",
          [r"Isso é execução; os dois sítios são as opções e os critérios.",
           r"Agarrar-se à primeira ideia é o caminho para o máximo local.",
           r"Comunicar é preciso, mas não é aí que se escolhe o desenho."],
          r"criatividade nas opções (elaborar) e nos critérios (reduzir)."),
    ],
    "I30": [
        Q("J16", "caderno", r"No caderno há vários tipos de desenho. Qual é a correspondência certa?",
          r"*storyboard* → cenas-chave; visão geral → ecrãs ligados por setas",
          [r"*storyboard* → ecrãs ligados por setas; cenário → lista de cores e de tipos de letra",
           r"visão geral → cenas-chave, como uma banda desenhada; cenário → um botão em grande",
           r"cenário → variações do mesmo ícone; *storyboard* → fotografias tiradas de revistas"],
          r"""- **Visão geral** (*overview*): vários ecrãs, com **setas** que mostram relações e fluxo.
- ***Storyboard***: as **cenas-chave** em sequência, como uma **banda desenhada**.
- **Cenário**: a **história de um uso imaginado** da tecnologia.
- **Variações**: versões diferentes da mesma ideia.
- **Anotações**: o que não se consegue desenhar, a origem da ideia, a data.

Também se colam imagens e fotografias que inspiram, mas isso é recolha, não *storyboard*.""",
          [r"As setas entre ecrãs são da visão geral; um cenário conta uma história de uso.",
           r"A banda desenhada é o *storyboard*; um botão em grande é um detalhe.",
           r"Versões do mesmo ícone são variações; as fotografias são material recolhido."],
          r"visão geral = setas; storyboard = cenas; cenário = história de uso."),
    ],
    # ═══════════════════════ Módulo 3 ═══════════════════════
    "I35": [
        Q("J18", "10x10", r"Estás no **passo 3** (reduzir): mostraste os conceitos a outras pessoas e as reações foram fracas em todos. O que permite o método?",
          r"repetir o passo 2, para melhorar os conceitos que há",
          [r"passar ao protótipo com o conceito menos criticado",
           r"apagar os esboços e mudar o desafio de desenho",
           r"saltar para o passo 6 e apresentar tudo outra vez"],
          r"""O passo 3 tem um **"OU"**: reduz-se **ou**, com base na reflexão, **repete-se o passo 2**. Reduzir é:

- rever todos os desenhos;
- descartar os que não têm mérito;
- explicar os restantes a outros e pedir opinião;
- recolher as reações, **incluindo as tuas**.

Julgar só acontece **aqui**. No passo 2 não se julga, para não matar ideias à nascença.""",
          [r"Escolher o menos mau é ficar com um máximo local.",
           r"O desafio continua o mesmo, e os esboços guardam-se.",
           r"Antes de apresentar é preciso escolher e detalhar (passos 4 e 5)."],
          r"passo 3: reduzir OU voltar ao passo 2; julgar só aqui."),
        Q("J19", "10x10", r"No passo 4 sobreviveram **6** dos 10 conceitos. Segundo a nota do professor, o que se faz no passo 5?",
          r"10 variações do melhor, ou 10 para cada um dos 6",
          [r"10 variações no total, a dividir pelos 6 sobreviventes",
           r"mais 4 conceitos novos, para voltar a haver 10 ao todo",
           r"1 variação de cada, e os outros 4 conceitos vão para o lixo"],
          r"""O passo 5 é a segunda **expansão**: **10 detalhes ou variações** do melhor conceito, **ou** dos sobreviventes, **10 para cada um**. Explora-se o conceito, procuram-se formas diferentes de o concretizar e mostra-se o detalhe.

Os 4 que não passaram **não se deitam fora**: "don't trash the other designs". Podem voltar se o escolhido falhar.""",
          [r"A dezena é para cada conceito expandido, não para repartir.",
           r"Conceitos novos são o passo 2; aqui aprofundam-se os que ficaram.",
           r"Uma variação não chega para explorar, e nenhum conceito se deita fora."],
          r"passo 5: 10 variações por conceito; os outros guardam-se."),
        Q("J20", "10x10", r"Passo 7: “à medida que as ideias mudam, esboça-as”. Para onde se volta, e o que muda na segunda volta?",
          r"ao passo 1 ou 4, mais fundo no funil de desenho",
          [r"ao passo 2, sempre com o mesmo nível de detalhe",
           r"ao passo 6, para apresentar a outro grupo diferente",
           r"a lado nenhum: o passo 7 fecha o método 10x10"],
          r"""O 10x10 é um **ciclo**. Depois de apresentar (passo 6), as ideias mudam e volta-se ao **1** (se mudou o desafio†) ou ao **4** (se mudou a escolha†), mas **mais fundo no funil**: com decisões já tomadas e mais detalhe.

O ritmo é **expandir** (2), **reduzir** (3 e 4), **expandir** (5), **apresentar** (6), **iterar** (7).""",
          [r"O detalhe aumenta a cada volta: é o que quer dizer descer no funil.",
           r"Apresentar outra vez sem redesenhar não aproveita as reações.",
           r"Desenhar é iterar; o último passo manda voltar atrás."],
          r"passo 7 → volta ao 1 ou ao 4, mais fundo no funil."),
    ],
    "I37": [
        Q("J21", "connect", r"O conceito escolhido foi “fotografar um código no telemóvel do outro”. Qual destas ideias é uma **variação** dele (passo 5), e não outro conceito (passo 2)?",
          r"os dois fotografam a mesma coisa ao mesmo tempo",
          [r"os dois chocam os telemóveis um contra o outro",
           r"os dois escrevem uma palavra-chave combinada",
           r"os dois dizem o mesmo comando em voz alta"],
          r"""Uma **variação** mantém o **mecanismo** (reconhecer o outro **com a câmara**) e muda a forma de o concretizar. As dos slides: padrões a piscar nos ecrãs, **marcas fiduciárias** (códigos) na capa, **panorama cooperativo** e **a mesma fotografia** tirada pelos dois.

Chocar os telemóveis, escrever uma palavra ou falar usam **outros sensores**: são três dos dez conceitos do passo 2.""",
          [r"Usa o acelerómetro: é o conceito *bump*, com outro mecanismo.",
           r"Usa o teclado: é outro conceito do passo 2.",
           r"Usa o microfone: é outro conceito do passo 2."],
          r"variação = mesmo mecanismo; conceito = mecanismo diferente."),
        Q("J22", "turbina", r"Um grupo de anos anteriores tinha de desenhar o controlo de uma **turbina eólica no mar**. Qual foi o primeiro passo para tornar o problema tratável?",
          r"partir o sistema em cinco problemas, como as âncoras ou o drone",
          [r"desenhar logo o ecrã principal com todos os botões da turbina",
           r"copiar a interface de uma turbina em terra e mudar-lhe os nomes",
           r"escolher as cores e os ícones que os operadores já conheciam"],
          r"""O grupo **decompôs** o sistema em cinco problemas:

1. monitorizar a geração de eletricidade;
2. lançar e recolher as âncoras;
3. estabilizar a plataforma com as âncoras;
4. gerir a *nacelle* (orientação das pás e da cabeça);
5. gerir o drone.

Isto encaixa na regra **"um painel por membro"**: cada parte tem um dono, que escreve os seus *task flows*.""",
          [r"Desenhar tudo num ecrã salta a etapa de perceber o problema.",
           r"Uma plataforma flutuante tem problemas próprios, como as âncoras.",
           r"O aspeto vem muito depois; nesta altura ainda se percebe o problema."],
          r"decompor o sistema: um problema, um painel, um dono."),
        Q("J23", "turbina", r"O problema “**estabilizar a plataforma com as âncoras**” ainda é vago demais para esboçar. O que fez o grupo a seguir?",
          r"desdobrou-o em perguntas cada vez mais concretas",
          [r"pediu ao professor uma lista das respostas certas",
           r"passou para o problema do drone, que era mais fácil",
           r"construiu um protótipo para ver se o problema surgia"],
          r"""Os slides mostram três níveis: problemas, "+ detalhe" e "+++ detalhe". O das âncoras chegou a perguntas como:

- como se mostra a estabilidade em **dois eixos**, num ecrã 2D?
- **a partir de que ponto** há ameaça?
- como se vigiam **6 ou 8 âncoras**, e que ações há (libertar, recolher, soltar cabo)?
- qual a relação entre o controlo **automático e o manual**?

Cada pergunta concreta já se pode esboçar, e serve de ponto de partida a um 10x10.""",
          [r"As perguntas nascem do estudo do problema pelo próprio grupo.",
           r"Fugir do problema não o torna menos vago.",
           r"O protótipo verifica uma ideia; aqui ainda nem há ideia."],
          r"problema vago → perguntas concretas → esboços."),
    ],
    # ═══════════════════════ Módulo 4 ═══════════════════════
    "I39": [
        Q("J24", "dados", r"Os sensores das barragens mandam valores **a cada segundo**. A pergunta de interface é “redesenho sempre o ecrã, ou aviso só quando algo muda?”. Que **V** é este?",
          r"velocidade",
          [r"volume",
           r"variedade",
           r"variabilidade"],
          r"""**Velocidade** (*velocity*) é o **ritmo** a que os dados chegam. A pergunta de interface é quando mexer no ecrã.

O **volume** é parecido mas pergunta outra coisa: com milhões de leituras, **quais são as poucas** que a pessoa precisa de ver agora? Um é ritmo, o outro é quantidade.""",
          [r"O volume é a quantidade, e pergunta o que escolher mostrar.",
           r"A variedade é haver números, mapas, vídeo e alarmes no mesmo ecrã.",
           r"A variabilidade é o mesmo ecrã servir, ou não, situações diferentes."],
          r"velocidade = ritmo (quando atualizar); volume = quantidade (o que mostrar)."),
        Q("J25", "dados", r"Outros dois V confundem-se pelo nome. Qual é a correspondência certa?",
          r"variedade → mapas, vídeo e alarmes juntos; variabilidade → dia normal ou de cheia",
          [r"variedade → um sensor que pode estar avariado; variabilidade → milhões de leituras por dia",
           r"variedade → dia normal ou dia de cheia; variabilidade → mapas, vídeo e alarmes juntos num ecrã",
           r"variedade → valores novos a cada segundo; variabilidade → um sensor que pode estar avariado"],
          r"""- **Variedade**: **tipos** de dados diferentes (números, mapas, vídeo, alarmes). Como partilham um ecrã sem lutarem entre si?
- **Variabilidade**: a **situação** muda. O ecrã deve ser igual num dia normal e num dia de cheia?

Com veracidade, volume e velocidade, são os cinco V. Todos acabam na mesma: uma pessoa tem de **ver, perceber e agir**.""",
          [r"O sensor avariado é veracidade; os milhões de leituras são volume.",
           r"Está trocado: os tipos de dados são variedade e a situação é variabilidade.",
           r"Os valores a cada segundo são velocidade; o sensor avariado é veracidade."],
          r"variedade = tipos de dados; variabilidade = situações diferentes."),
        Q("J26", "invest", r"Porque é que os slides desenham o investimento em tecnologia como **curvas em S**?",
          r"cada tecnologia rende muito a meio e, no fim, cada vez menos por cada euro a mais",
          [r"o preço de cada tecnologia sobe e desce com as modas do mercado",
           r"cada tecnologia desaparece assim que a seguinte é posta à venda",
           r"o número de píxeis dos ecrãs duplica a cada dois anos, sem parar"],
          r"""Uma curva em S começa devagar, cresce depressa e **achata**. A **GUI** está na parte achatada: desde 1981 há ecrãs maiores e mais píxeis, com **retornos cada vez menores**. Um ecrã de 72" ajuda, mas **não duplica** a produtividade.

O crescimento seguinte vem de **outra curva**, que começa com uma **nova forma de mostrar e manipular informação**.""",
          [r"A curva é de rendimento do investimento, não de preços.",
           r"As curvas sobrepõem-se: a GUI continua cá, só rende menos por euro.",
           r"Um crescimento sem parar seria exponencial, não um S."],
          r"curva em S: no fim, cada euro rende menos; a próxima começa na interface."),
        Q("J27", "invest", r"O ChatGPT (2022) chegou a **100 milhões de utilizadores em dois meses**, sem hardware novo. O que quer o professor mostrar com isto?",
          r"uma nova forma de interagir abre mercado sem chips mais rápidos",
          [r"os utilizadores preferem sempre escrever a tocar no ecrã com os dedos",
           r"a interface gráfica deixou de ser usada a partir desse ano",
           r"a interface é um acabamento, que se trata depois do motor estar feito"],
          r"""Os três exemplos dizem o mesmo:

- **GUI e rato (1984 a 1995)**: a computação chegou a todas as secretárias;
- **multitoque (2007)**: em **2011** já se vendiam mais *smartphones* do que PCs;
- **conversa (2022)**: 100 milhões em dois meses, **sem hardware novo**.

"A próxima curva começa na interface." Por isso a IPM é uma **decisão de investimento**, não um acabamento final.""",
          [r"O argumento é sobre abrir mercados, não sobre preferir o teclado.",
           r"A GUI continua a ser usada; está é na parte achatada da curva.",
           r"É a ideia que os slides recusam, com estas palavras."],
          r"GUI, multitoque, conversa: a interface abre o mercado."),
    ],
    "I40": [
        Q("J28", "marcos", r"Os marcos da IPM. Qual é a correspondência certa?",
          r"Sketchpad → manipulação direta; Xerox Star → metáfora do *desktop*",
          [r"Sketchpad → metáfora do *desktop*; VisiCalc → manipulação direta de objetos",
           r"Xerox Star → folha de cálculo; Engelbart → primeiro navegador da Web",
           r"VisiCalc → invenção do rato; Sketchpad → primeira folha de cálculo"],
          r"""Os quatro primeiros marcos:

- **1963**: **manipulação direta** de objetos (Sutherland, *Sketchpad*);
- **1965**: o **rato** (Engelbart);
- **1979**: a **folha de cálculo** (*VisiCalc*, Bricklin e Frankston);
- **1981**: a **metáfora do *desktop*** (Xerox Star).

Repara que a manipulação direta apareceu **antes** do rato. No Sketchpad mexia-se nos objetos com uma caneta de luz†.""",
          [r"O *desktop* é do Xerox Star; o VisiCalc é a folha de cálculo.",
           r"A folha de cálculo é o VisiCalc; Engelbart é o rato.",
           r"O rato é de Engelbart; o Sketchpad é a manipulação direta."],
          r"1963 Sketchpad, 1965 rato, 1979 VisiCalc, 1981 Xerox Star."),
        Q("J29", "marcos", r"Continua a linha do tempo. Qual é a **ordem certa**, do mais antigo ao mais recente?",
          r"Web → iPhone → Kinect → Siri → ChatGPT",
          [r"iPhone → Web → Siri → Kinect → ChatGPT",
           r"Web → Kinect → iPhone → ChatGPT → Siri",
           r"Web → Siri → iPhone → Kinect → ChatGPT"],
          r"""- **1991**: a **Web** e o navegador;
- **2007**: **iPhone**, o multitoque como entrada principal;
- **2010**: iPad, e **Kinect** (o **corpo** como comando);
- **2011 a 2014**: assistentes de **voz** (Siri, Alexa);
- **2019 e 2024**: óculos de realidade virtual e aumentada (Quest, Vision Pro);
- **2022**: interfaces de **conversa** (ChatGPT);
- **2025 a 2026**: interfaces com **agentes**.

As máquinas mudaram **o como** (toque, voz, corpo, conversa), "**não o quem**": a pessoa é a mesma.""",
          [r"A Web é de 1991, dezasseis anos antes do iPhone.",
           r"O iPhone (2007) é anterior ao Kinect (2010), e a Siri ao ChatGPT.",
           r"A Siri (2011) veio depois do iPhone e do Kinect."],
          r"1991 Web, 2007 iPhone, 2010 Kinect, 2011 Siri, 2022 ChatGPT."),
        Q("J30", "marcos", r"O último marco são as **interfaces com agentes** (2025 a 2026). O que muda no papel da pessoa?",
          r"o sistema age e a pessoa supervisiona",
          [r"a pessoa age e o sistema só regista o que ela fez",
           r"a pessoa deixa de ter qualquer papel no processo",
           r"o sistema pergunta tudo e a pessoa escreve os comandos"],
          r"""Nas interfaces anteriores a pessoa **manipulava**; aqui **o sistema age e a pessoa supervisiona**.

Isto traz um risco para o desenho: **vigiar uma máquina é o que as pessoas fazem pior**. Já a seguir vais ver um carro que falha por isto.""",
          [r"Isso descreve uma ferramenta clássica, com registo de ações.",
           r"Continua a haver uma pessoa responsável: a que supervisiona.",
           r"Isso é uma linha de comandos, o contrário de um agente."],
          r"agentes: o sistema age, a pessoa supervisiona."),
        Q("J31", "interd", r"Na interface encontram-se duas famílias de disciplinas. Qual destes grupos está todo do **lado humano**?",
          r"psicologia, antropologia, design gráfico e tátil",
          [r"computação gráfica, psicologia, sistemas operativos",
           r"engenharia de software, antropologia, redes",
           r"linguagens de programação, sociologia, cinesiologia"],
          r"""**Lado da máquina**: computação gráfica, sistemas operativos, linguagens, ambientes de desenvolvimento, redes, engenharia de software.

**Lado humano**:

- **arte e design** gráfico e tátil → a **estética** (disposição, cor, ícones);
- **sociologia e antropologia** → comportamento de **grupo** e cultural;
- **psicologia e cinesiologia** → comportamento **cognitivo, percetivo e motor**;
- as **capacidades humanas** para usar e aprender máquinas.

O curso já cobre o lado da máquina. **Esta disciplina existe para o outro.**""",
          [r"A computação gráfica e os sistemas operativos são do lado da máquina.",
           r"A engenharia de software e as redes são do lado da máquina.",
           r"As linguagens de programação são do lado da máquina."],
          r"lado humano: design, sociologia e antropologia, psicologia e cinesiologia."),
        Q("J32", "interd", r"Queres saber se o operador consegue **acertar com o dedo** num botão pequeno, com pressa. A que disciplina do lado humano vais buscar a resposta?",
          r"psicologia e cinesiologia: comportamento motor",
          [r"sociologia e antropologia: comportamento de grupo",
           r"design gráfico: escolha das cores e dos ícones",
           r"design tátil: a sensação agradável ao toque"],
          r"""Acertar num alvo é **comportamento motor**, e a **cinesiologia** estuda o movimento do corpo. A psicologia junta a parte **cognitiva** (pensar) e **percetiva** (ver, ouvir).

Vais voltar a este botão no fim da história: a **lei de Fitts** calcula o tempo para lhe acertar, pelo tamanho e pela distância.""",
          [r"Aqui está uma pessoa sozinha a mexer a mão, não um grupo.",
           r"A cor ajuda a encontrar o botão, mas não a acertar-lhe.",
           r"Isso é estética; a pergunta é sobre a precisão do movimento."],
          r"movimento = cinesiologia; grupo = sociologia; aspeto = design."),
    ],
    "I42": [
        Q("J33", "doet", r"Norman conta que um **engenheiro** não consegue aquecer duas chávenas de leite no micro-ondas da empresa. O que mostra o exemplo?",
          r"a dificuldade vem do objeto, não da falta de capacidade",
          [r"os engenheiros devem ler o manual antes dos outros",
           r"o micro-ondas precisa de mais funções e de mais botões",
           r"só quem usa um objeto todos os dias o deve avaliar"],
          r"""É a **psicopatologia dos objetos do dia a dia**: se uma pessoa com formação técnica falha numa tarefa banal, o problema está **no objeto**. O mesmo se passa com o comando da televisão, o ecrã do carro, a placa de indução ou a máquina de lavar.

O livro é ***The Design of Everyday Things***, de **Don Norman** (1988, revisto em 2013), que saiu primeiro com o título *The Psychology of Everyday Things*.""",
          [r"Aquecer leite não devia precisar de manual, para ninguém.",
           r"Mais funções costumam piorar: é o compromisso simples ou completo.",
           r"Um objeto comum tem de servir também quem o usa pela primeira vez."],
          r"Norman, *The Design of Everyday Things*: se todos falham, a culpa é do objeto."),
        Q("J34", "leitz", r"O comando do projetor Leitz tem **um só botão**: toque curto avança, toque longo recua. Queres avançar, demoras um pouco a largar, e o diapositivo anda para trás. Qual é o defeito?",
          r"só a duração do toque separa duas ações opostas",
          [r"o botão é pequeno demais para se carregar depressa",
           r"o projetor demora demasiado tempo a trocar a imagem",
           r"falta um terceiro toque, para voltar ao início de tudo"],
          r"""O mesmo botão faz **duas coisas contrárias**, e nada no comando o diz. Não se vê que recuar existe, não se sabe **quanto tempo** é "longo", e a regra só está no **manual**.

O pior é a conclusão de quem o usa: "enganei-me eu". É a **lição 1** outra vez, o mito do erro humano.""",
          [r"O tamanho não muda nada: o problema é o que o toque quer dizer.",
           r"A demora do projetor não explica andar para trás.",
           r"Mais um código escondido no mesmo botão piorava o defeito."],
          r"Leitz: um botão, duas ações opostas, regra só no manual."),
    ],
    "I43": [
        Q("J35", "escondidas", r"Alugas um carro **japonês**. Queres fazer pisca e ligas o limpa-vidros. Qual das três falhas é esta?",
          r"códigos para decorar, que mudam de marca para marca",
          [r"um estado ligado que nada no carro deixa verificar",
           r"uma função em falta, porque este carro não tem piscas",
           r"um erro do condutor, que devia ter treinado mais antes"],
          r"""A alavanca de 2026 tem **sete funções**: uma passagem, intermitente, lento, rápido, lavar, vidro de trás e "auto". **Que direção faz o quê** é um código arbitrário, tal como o `*72` do telefone, e ainda por cima **muda de marca para marca**.

No carro japonês as duas alavancas estão **trocadas**. O condutor fez o gesto certo, mas para outro carro.""",
          [r"Aqui o estado vê-se logo: o limpa-vidros começou a trabalhar.",
           r"Os piscas existem, mas estão na outra alavanca.",
           r"É o mito do erro humano: o gesto estava treinado, o desenho é que mudou."],
          r"gestos arbitrários que mudam de marca = códigos para decorar."),
        Q("J36", "escondidas", r"Entras na **lavagem automática** e o limpa-vidros arranca sozinho: tinha ficado em “**auto**”. A que pergunta do telefone de escritório corresponde este problema?",
          r"“Como me lembro de que deixei as chamadas reencaminhadas?”",
          [r"“Consigo lembrar-me do código `*72` sem ir ver ao manual?”",
           r"“Porque é que o teclado tem as teclas `*` e `#` ao lado do zero?”",
           r"“Quantas funções diferentes cabem num teclado numérico de telefone?”"],
          r"""Nos dois casos o sistema ficou num **modo** e **nada o mostra**: é o **estado que não se verifica**. Só se descobre quando corre mal (uma chamada que não chega, um limpa-vidros a raspar na escova da lavagem).

A cura é mostrar o estado enquanto dura: uma luz, um ícone, uma linha no ecrã. No COL, uma manobra **em curso** tem de se ver sempre.""",
          [r"Essa é a falha dos códigos que não se lembram.",
           r"Essa pergunta é sobre a disposição das teclas, não sobre o estado.",
           r"Essa é sobre a quantidade de funções escondidas."],
          r"modo ligado sem sinal = estado que não se verifica."),
    ],
    "I44": [
        Q("J37", "iap", r"Aplica a lista ao carro. “**Pressão dos pneus só quando interessa**” e “**vermelho só para perigo**” são respostas a que preocupações, por esta ordem?",
          r"informação; apresentação",
          [r"apresentação; interação",
           r"interação; informação",
           r"apresentação; informação"],
          r"""- **Informação** = **que** dados mostrar, e quando: a velocidade sempre, os pneus só quando interessa.
- **Apresentação** = **como** se mostram: um ponteiro, um número, uma cor.
- **Interação** = **como** se mexe: um botão rotativo, um menu.

O truque para decidir: se a frase fala de **mostrar ou não**, é informação; se fala do **aspeto**, é apresentação; se fala das **mãos**, é interação.""",
          [r"Escolher se os pneus aparecem é decidir a informação, não o aspeto.",
           r"Nenhuma das duas frases fala de comandos que se manipulam.",
           r"Está trocado: a cor é aspeto, e mostrar ou não é informação."],
          r"que mostrar → informação; com que aspeto → apresentação; com que gesto → interação."),
        Q("J38", "iap", r"Desde janeiro de 2026, o **Euro NCAP** tira pontos aos carros com piscas, limpa-vidros, buzina, quatro piscas ou SOS num **ecrã tátil**. Porquê, em termos de IPM?",
          r"são ações urgentes que deixam de se encontrar pelo tato",
          [r"os ecrãs táteis gastam bateria a mais em viagens compridas",
           r"os ecrãs não conseguem mostrar cores vivas à luz do dia",
           r"os condutores preferem carros antigos, que têm mais botões"],
          r"""É uma falha de **interação**. Um comando físico encontra-se **sem tirar os olhos da estrada**; num ecrã liso é preciso **olhar**, e às vezes procurar num menu, justamente quando há pressa.

Volta a aparecer a 1.ª falha: **uma função que não se vê** (está noutro menu) é uma função que não existe quando se precisa dela.""",
          [r"A bateria não tem nada a ver com a forma de usar o carro.",
           r"Isso seria apresentação, e o critério é sobre os comandos.",
           r"O critério é de segurança, não de gosto."],
          r"ação urgente → comando físico, que se encontra pelo tato."),
        Q("J39", "iap", r"O **relógio de ginásio** tem hora, data, luz, cronómetro, alarme e dois fusos, com **quatro botões**. Como é que cabem lá tantas ações?",
          r"com modos: o mesmo botão faz coisas diferentes",
          [r"com menus: cada função tem o seu ícone no ecrã",
           r"com gestos: o utilizador desliza o dedo no vidro",
           r"com automatismos: o relógio adivinha o que queres"],
          r"""Contando ver, acertar, iniciar, parar e repor, são umas **14 ações para 4 botões**: cerca de 3,5 por botão. Só cabem com **modos**, toques longos e combinações.

E os modos trazem as **três falhas**: nada mostra que o *reset* existe, os toques longos são **códigos**, e o **modo atual** está em letras minúsculas num canto.""",
          [r"O relógio dos slides não tem menus de ícones: há só quatro botões.",
           r"O ecrã é LCD simples; a interação é toda pelos botões.",
           r"Nada é adivinhado: é a pessoa que tem de saber o modo."],
          r"muitas funções, poucos botões → modos → as três falhas."),
        Q("J40", "quatro", r"O relógio tem **tudo** e ninguém encontra o *reset*. Uma app pergunta “**Tem a certeza?**” antes de cada eliminação e toda a gente carrega em OK sem ler. Que compromissos correram mal, por esta ordem?",
          r"simples ou completo; seguro ou rápido",
          [r"seguro ou rápido; simples ou completo",
           r"barato ou caro; bonito ou funcional",
           r"simples ou completo; novo ou conhecido"],
          r"""São os dois **compromissos** do quarto assunto da IPM:

- **simples ou completo**: um comando com 6 botões ou com 60. No relógio ganhou o **completo**, e o custo foi para a pessoa;
- **seguro ou rápido**: avisar antes de cada eliminação. Ganhou o **seguro**, mas um aviso que aparece **sempre** deixa de ser lido, e afinal já não protege.

Um compromisso não se resolve levando um lado ao extremo.""",
          [r"Está trocado: o relógio é sobre a quantidade de funções, o aviso sobre a segurança.",
           r"Nem o preço nem a beleza são o que falha nestes dois casos.",
           r"O primeiro está certo, mas o aviso é sobre segurança contra rapidez."],
          r"simples ou completo (relógio), seguro ou rápido (avisos)."),
    ],
    }
