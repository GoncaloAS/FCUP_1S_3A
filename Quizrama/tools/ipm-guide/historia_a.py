"""História de IPM, parte A: Aulas 1 a 3 (a disciplina, o processo de desenho, personas, esboços, 10x10).
Lido pelo perguntas.py. Cada Q: (id, secção, pergunta, certa, [3 erradas], porquê, [porquê de cada errada], para lembrar)."""


def escrever(cap, Q, A):
    # ═══════════════════════ 1 · O que é a IPM ═══════════════════════
    cap("01-o-que-e-ipm", "1 · O que é a IPM, e como vais ser avaliado",
        r"Começa o semestre. Antes de desenhar seja o que for, convém saber do que trata a disciplina e o que conta para a nota.", [
        Q("I01", "ipm", r"A **Interação Pessoa-Máquina** (IPM, em inglês *HCI*) estuda o quê?",
          r"como as pessoas usam sistemas interativos e como desenhá-los bem",
          [r"como programar interfaces gráficas mais depressa e com menos linhas de código",
           r"como se fabricam ecrãs, teclados, ratos e outros dispositivos de entrada",
           r"como dois computadores trocam dados sem a intervenção de uma pessoa"],
          r"""A IPM estuda **as pessoas a usar sistemas interativos** e **como se desenham esses sistemas** para a interação funcionar. Tem dois blocos:

- **Fundamentos** (as teóricas): o processo de desenhar interfaces e a usabilidade;
- **Implementação** (as práticas): prototipagem e validação das metodologias, no projeto de grupo.

Os temas do semestre são, por esta ordem: o processo de desenho, os esboços e as personas, os modelos mentais, a avaliação (*walkthrough*, heurísticas, testes), a visualização de dados, a prototipagem e as capacidades humanas (perceção, atenção, memória). É exatamente o caminho desta história.""",
          [r"A programação da interface é das outras disciplinas; a IPM trata da **pessoa** do outro lado.",
           r"O hardware é engenharia eletrónica; a IPM pergunta como esse hardware serve uma pessoa.",
           r"Comunicação entre máquinas é Redes. Aqui há sempre uma pessoa no circuito."],
          r"IPM = pessoas + sistemas interativos + como desenhá-los."),
        Q("I02", "aval", r"A nota é $R1 + PR2 + FE$ (4 + 6 + 10). Tens R1 e PR2 perfeitos e **3 valores** no exame. Passas?",
          r"não: o exame exige pelo menos 3,5 dos seus 10 valores",
          [r"sim: 4 + 6 + 3 = 13, acima dos 9,5 que chegam",
           r"sim: o mínimo do exame é 3 valores, e tens 3",
           r"só se a média dos dois relatórios passar de 18"],
          r"""A condição é **FE ≥ 35 %**: pelo menos **3,5 dos 10** valores no próprio exame. É eliminatória por si só: com R1 e PR2 perfeitos, 3 valores no exame chumbam.

O exame é **individual, no Moodle**: escolha múltipla, correspondência (*matching*) e arrastar (*drag-and-drop*), cerca de 70 a 90 minutos. Por isso esta história é feita de perguntas desse tipo.

O R1 (4) e o PR2 (6) são do grupo de 4: o R1 vai até aos modelos conceptuais e à 1.ª avaliação; o PR2 é o protótipo, as outras avaliações e o relatório final.""",
          [r"A soma não chega: o exame tem uma nota mínima própria.",
           r"O mínimo é 35 % de 10 = 3,5, não 3.",
           r"Não há compensação pelas práticas: a regra é só sobre o exame."],
          r"FE ≥ 3,5/10, senão chumba; exame no Moodle, individual."),
    ])

    # ═══════════════════════ 2 · O processo e os stakeholders ═══════════════════════
    cap("02-processo-stakeholders", "2 · Antes de desenhar: as quatro tarefas e os stakeholders",
        r"O grupo está formado (4 pessoas, papéis a rodar). O projeto do ano é o COL, a sala de controlo das barragens do rio Lima. Por onde se começa?", [
        Q("I03", "t14", r"O processo tem quatro tarefas: **T1** utilizadores e *stakeholders*, **T2** estudos iniciais, **T3** desenho conceptual, **T4** avaliação. Depois de T4, para onde se volta?",
          r"a T3, com o que a avaliação ensinou",
          [r"a T1, para recomeçar tudo com outras personas",
           r"a lado nenhum: a avaliação é o fim do processo",
           r"a T2, para repetir os estudos iniciais do zero"],
          r"""As quatro tarefas fazem-se **por esta ordem**: T1 → T2 → T3 → T4. Mas o processo não acaba na avaliação: **o resultado de T4 realimenta T3**. Corrige-se o desenho conceptual com o que se aprendeu; não se recomeça do zero.

É o primeiro sinal de uma ideia que vai aparecer a história toda: **desenhar é iterar**. Desenha-se, avalia-se, redesenha-se.""",
          [r"Não se deita fora o que se sabe dos utilizadores: volta-se ao desenho.",
           r"Avaliar sem voltar a desenhar desperdiça o que a avaliação encontrou.",
           r"Os estudos iniciais continuam válidos; o que muda é o desenho."],
          r"T1 → T2 → T3 → T4 → T3 (ciclo)."),
        Q("I04", "stk", r"T1 pede os *stakeholders*. Num sistema de reservas da cantina, quem conta como *stakeholder*?",
          r"quem tem interesse no sistema, use-o ou não",
          [r"só os estudantes que vão fazer reservas na app todos os dias",
           r"só quem paga o desenvolvimento e decide se o projeto avança",
           r"só os utilizadores diretos e os programadores que o constroem"],
          r"""Um ***stakeholder*** é **qualquer pessoa ou entidade com interesse no sistema**, não só quem o usa. Pensa em quem o vai **usar**, **construir**, **vender**, **manter**, **regular**, e até nos vizinhos.

Sete perguntas para os encontrar: quem o pede? quem o usa? quem decide se é usado? quem paga? quem o desenha e constrói? quem tem lucro? **quem te torna a vida miserável se não gostar?**

Falar com eles serve para perceber o **contexto**, os **problemas** e as **prioridades**. A atitude pedida é **pró-ativa**: ir perguntar, não esperar.""",
          [r"Os estudantes são utilizadores, mas o funcionário da cantina e a direção também têm interesse.",
           r"Quem paga é um stakeholder entre muitos; o utilizador também é.",
           r"Faltam os que mantêm, regulam, vendem ou são afetados pelo sistema."],
          r"stakeholder = quem tem interesse, não só quem usa."),
        Q("I05", "stk", r"O chefe quer o mais barato, o programador o mais fácil de fazer, o utilizador o mais cómodo. Quem decide, muitas vezes, é o **HiPPO**. O que é, e qual a alternativa?",
          r"a opinião de quem ganha mais; responde-se com evidência",
          [r"o utilizador mais experiente; a alternativa é ouvir os novatos",
           r"o voto da maioria do grupo; a alternativa é o líder decidir",
           r"o cliente que paga; a alternativa é seguir o prazo mais curto"],
          r"""Os *stakeholders* são **muitos e estão em conflito**: o que um precisa vai contra o que outro precisa. Nessa altura decide muitas vezes o **HiPPO**: *Highest Paid Person's Opinion*, a opinião de quem ganha mais.

A alternativa é a **evidência**: o que o *walkthrough*, a avaliação heurística e os testes mostraram põe-se ao lado da opinião. É por isso que todas as decisões do projeto têm de **fornecer evidência**.""",
          [r"HiPPO não tem a ver com experiência: é a hierarquia a decidir.",
           r"Não é votação: é uma pessoa, a mais bem paga, a impor a opinião.",
           r"O HiPPO é a opinião de quem manda; o prazo não resolve o conflito."],
          r"HiPPO = Highest Paid Person's Opinion → responder com evidência."),
        Q("I06", "ucd", r"Entre todos os *stakeholders*, o utilizador fica **no centro** do processo (*User-Centred Design*). Porquê?",
          r"a experiência dele com o produto decide o sucesso real",
          [r"porque é ele que paga o desenvolvimento e escolhe as funcionalidades",
           r"porque os outros stakeholders deixam de contar depois da fase inicial",
           r"porque sabe sempre dizer de que precisa, se lhe perguntarem bem"],
          r"""O utilizador final tem necessidades e expectativas, **muitas vezes nem conscientes para ele**. A experiência que tem com o produto é o que decide se o produto tem sucesso. Por isso fica **no centro do desenho**: é o ***User-Centred Design***.

Repara na segunda metade: o utilizador **nem sempre sabe dizer** o que precisa. Por isso, a seguir, a história passa a **como** se investigam os utilizadores, e porque observar vale mais do que perguntar.""",
          [r"Muitas vezes quem paga não é quem usa; o centro é quem usa.",
           r"Os outros stakeholders contam sempre; o utilizador está no centro, não sozinho.",
           r"Pelo contrário: muitas necessidades não são conscientes. É preciso observar."],
          r"UCD: o utilizador no centro, porque a experiência dele decide o sucesso."),
    ])

    # ═══════════════════════ 3 · Investigar os utilizadores ═══════════════════════
    cap("03-investigar-utilizadores", "3 · Conhecer quem vai usar",
        r"O utilizador está no centro. Mas quem é ele, o que sabe, e como se descobre isso sem o enganar nem nos enganarmos?", [
        Q("I07", "eixos", r"Um utilizador caracteriza-se por **três eixos**. Qual destes **não** é um deles?",
          r"a idade, o género e a profissão",
          [r"o que sabe sobre as tarefas",
           r"o que sabe sobre as ferramentas",
           r"que modelos mentais tem"],
          r"""Os três eixos são:

1. **o que sabe sobre as tarefas** (conhecida, recente ou nova; o seu nível de perícia);
2. **o que sabe sobre as ferramentas** (o que usa hoje, e como);
3. **que modelos mentais tem**: como interpreta o sistema e **que vocabulário usa**. Isto **é** o modelo conceptual do utilizador.

Dados demográficos não são um eixo. Dentro da mesma população há ainda **diferenças individuais**: traços pessoais, diferenças físicas (visão, audição), culturais (ler da direita para a esquerda) e de motivação (entusiasmo vs. resistência à mudança).""",
          [r"É o primeiro eixo: inclui o nível de perícia.",
           r"É o segundo eixo: o que usa hoje e como.",
           r"É o terceiro, e o mais importante para o desenho conceptual."],
          r"tarefas, ferramentas, modelos mentais."),
        Q("I08", "pericia", r"Há quatro níveis de perícia: principiante, principiante avançado, competente, perito. Para qual se otimiza a interface?",
          r"principiante avançado: 80 % não passa daí",
          [r"perito: é quem usa mais e quem mais exige do sistema",
           r"principiante: se ele conseguir, toda a gente consegue",
           r"competente: é o nível médio entre o novato e o perito"],
          r"""- **Principiante**: não sabe o que fazer e tem medo de falhar; passa depressa ao nível seguinte.
- **Principiante avançado**: perdeu o medo, sabe o bastante para as suas tarefas e foca-se nelas. **80 % dos utilizadores fica aqui**: é para este nível que se otimiza.
- **Competente**: tem um modelo mental sólido, prevê, planeia, diagnostica problemas.
- **Perito**: usa o produto como parte do trabalho, cria processos próprios; é uma fração muito pequena.

Os peritos não são esquecidos: mais à frente aparecem os **atalhos** (heurística 7) para eles.""",
          [r"Os peritos são poucos; otimizar para eles serve uma minoria.",
           r"O principiante deixa depressa de o ser; não é aí que a maioria vive.",
           r"O competente já tem um modelo sólido; a maioria nunca lá chega."],
          r"otimizar para o principiante avançado (80 %)."),
        Q("I09", "metodos", r"Queres saber **o que os operadores fazem de facto** na sala de controlo, no seu trabalho real. Que método escolhes?",
          r"inquérito contextual: qualitativo e comportamental",
          [r"inquérito online: quantitativo e atitudinal, em escala",
           r"grupo de foco: qualitativo e atitudinal",
           r"teste A/B: quantitativo e comportamental"],
          r"""Os métodos organizam-se em **dois eixos**:

- **qualitativo** (direto; responde a "porquê" e "como resolver") vs. **quantitativo** (indireto; "quantos", "quanto");
- **comportamental** (o que as pessoas **fazem**) vs. **atitudinal** (o que **dizem**).

"O que fazem de facto, no contexto real" é **comportamental e qualitativo**: o **inquérito contextual** (ou um estudo de campo). Entrevistas, grupos de foco e inquéritos são atitudinais (o que dizem); testes A/B, *eye tracking* e *clickstream* são comportamentais mas quantitativos e precisam de um produto.

Regra que fica: **observar vale mais do que perguntar**. O relato passa pelo filtro da memória; a observação não.""",
          [r"Um inquérito mede o que as pessoas dizem, em escala, não o que fazem.",
           r"Um grupo de foco recolhe opiniões partilhadas, não o comportamento real.",
           r"Um A/B compara duas versões de um produto que ainda não existe."],
          r"dois eixos: quali/quanti e comportamental/atitudinal."),
        Q("I10", "perguntas", r"Vais entrevistar estudantes sobre a cantina. Qual é a **melhor** pergunta?",
          r"Conta-me como foi a última vez que almoçaste na cantina.",
          [r"Não achas que reservar pela app seria mais fácil?",
           r"Usarias uma app para reservar o almoço antes?",
           r"A fila foi rápida e fácil de perceber ontem?"],
          r"""A boa pergunta é **aberta**, pede um **episódio concreto e recente** e pergunta pelo **comportamento** ("o que fizeste"), não pela opinião.

O que evitar, e o que tem cada uma das más:

- **indutora** (*leading*): a pergunta já traz a resposta ("não achas que...?");
- **hipotética**: "usarias...?" (as pessoas não sabem prever o que fariam);
- **dois-em-um** (*double-barreled*): "rápida **e** fácil" pede duas respostas numa;
- fechadas de sim/não, e **jargão** que o utilizador não usa.

E **escreve as palavras exatas** dele: esse vocabulário é o seu modelo conceptual.""",
          [r"Indutora: a pergunta sugere a resposta que o entrevistador quer.",
           r"Hipotética: pede uma previsão, que as pessoas fazem mal.",
           r"Dois-em-um: “rápida e fácil” mistura duas perguntas numa resposta."],
          r"aberta, concreta, recente, comportamento, uma coisa de cada vez."),
        Q("I11", "conversa", r"A meio da entrevista, a pessoa responde e cala-se. O protocolo diz para fazer o quê?",
          r"ficar em silêncio uns cinco segundos antes da próxima pergunta",
          [r"passar logo à pergunta seguinte do guião, para não perder tempo",
           r"resumir o que ela disse e pedir-lhe que confirme com sim ou não",
           r"sugerir uma resposta possível para a ajudar a continuar"],
          r"""O **silêncio** é um estímulo: contar até cinco dá espaço à pessoa para continuar sozinha, e muitas vezes é aí que aparece o que importa (no exemplo da cantina: "às vezes nem sei se ainda há do prato que eu queria"). Outros estímulos: "conta-me mais", "porquê?", "o que aconteceu a seguir?", "podes mostrar-me?".

**Protocolo mínimo**: 6 a 8 perguntas abertas, cerca de 30 minutos, **semiestruturado** (segue o que a pessoa diz); **dois entrevistadores** (um pergunta, outro anota); pedir para gravar; acabar com "há mais alguma coisa que eu devesse ter perguntado?"; escrever o resumo logo a seguir.""",
          [r"Correr para a próxima pergunta corta o que a pessoa ainda ia dizer.",
           r"Pedir sim/não fecha a conversa e convida a concordar (aquiescência).",
           r"Sugerir respostas é induzir: contamina o que se recolhe."],
          r"silêncio de 5 s; 6-8 perguntas, 30 min, 2 entrevistadores."),
        Q("I12", "vies", r"Perguntas “o que costumas fazer **normalmente** ao almoço?”. Que enviesamento arriscas, e qual o antídoto?",
          r"o de memória: pergunta antes pela última vez concreta",
          [r"o de confirmação: escreve antes o que te daria razão",
           r"o de aquiescência: faz só perguntas de sim ou não",
           r"o de amostragem: entrevista quem te está mais à mão"],
          r"""A memória é uma **reconstrução**, não uma gravação: o "normalmente" é uma média inventada. O antídoto é perguntar **pela última vez concreta**.

Os seis enviesamentos e os antídotos:

- **confirmação** (notas o que confirma o que já crias) → escreve antes **o que provaria que estás errado**;
- **indução** → o mesmo guião, neutro;
- **desejabilidade social** (dizem o que os faz parecer bem) → factos e comportamento recente;
- **aquiescência** (concordam com o que propões) → evita sim/não, dá alternativas reais;
- **memória** → a última vez concreta;
- **amostragem** (os teus amigos não são os teus utilizadores) → procura as personas.""",
          [r"O antídoto da confirmação é escrever o que provaria que estás errado.",
           r"Perguntas de sim/não são a causa da aquiescência, não o antídoto.",
           r"Entrevistar quem está à mão é a causa do enviesamento de amostragem."],
          r"memória → “a última vez”; amostragem → as personas, não os amigos."),
    ])

    # ═══════════════════════ 4 · Personas ═══════════════════════
    cap("04-personas", "4 · Personas: desenhar para alguém",
        r"Já tens entrevistas e observações. Agora é preciso condensá-las numas poucas pessoas imaginárias que o grupo consiga ter sempre presentes.", [
        Q("I13", "persona", r"O que é uma **persona**?",
          r"um arquétipo de utilizador, definido por objetivos",
          [r"um segmento de mercado descrito pelos seus dados demográficos",
           r"o perfil médio de quem respondeu ao inquérito, com a sua idade",
           r"o cliente ideal que o marketing gostaria de atrair para o produto"],
          r"""Uma **persona** é um **arquétipo de utilizador** que guia decisões sobre funcionalidades, navegação, interações e aspeto (Goodwin). Diz **como os utilizadores se comportam, pensam, o que querem e porquê** (Cooper). E, sobretudo, **"ajuda a equipa a evitar desenhar para si própria"**.

Uma persona **não é**: dados demográficos ou segmentos de mercado; palpites ("*gut feelings*"); um perfil genérico ou um estereótipo.

A ficha tem nome, idade, um retrato curto e **quatro campos: objetivo, frustração, tecnologia e contexto**.""",
          [r"Não é um segmento: define-se por objetivos, não por demografia.",
           r"Uma média não é ninguém; a persona é uma pessoa concreta, com objetivos.",
           r"A regra 3 diz o contrário: a audiência mais ampla, não a de vendas."],
          r"persona = arquétipo por objetivos; evita desenhar para si."),
        Q("I14", "regras", r"A regra 10 diz “**objetivos, não tarefas**”. Para a Mariana (estudante entre aulas), qual destes é um **objetivo**?",
          r"não perder tempo de estudo numa fila",
          [r"consultar o menu do dia na app",
           r"tocar em “reservar” no prato vegetariano",
           r"escolher a hora de levantamento"],
          r"""Uma **tarefa** é algo que se faz **para** atingir um objetivo. Consultar o menu, tocar em reservar, escolher a hora são tarefas: caminhos possíveis. O **objetivo** é o que ela quer alcançar: não perder tempo de estudo.

Porque importa: se a persona guardar tarefas, o desenho fica preso a uma solução. Com o objetivo, o grupo pode inventar outra forma de lá chegar.

As 10 regras, em resumo: simples e **memoráveis**; separadas por **objetivos**; a audiência **mais ampla** (não a de vendas); algum **detalhe pessoal**; **3 ou 4 objetivos** cada; para **um projeto**; **padrões de comportamento**, não cargos; **conjunto pequeno**; **sem correlação** com segmentos; **objetivos, não tarefas**.""",
          [r"É uma tarefa: um passo na interface para chegar ao objetivo.",
           r"É uma tarefa, e já presa a uma solução (a app com um botão).",
           r"É uma tarefa; o objetivo é o que ela ganha com isso."],
          r"objetivo = o que quer alcançar; tarefa = o que faz para lá chegar."),
        Q("I15", "criar_p", r"O grupo tem as personas Susana e Rogério. Como se decide se **faltam** personas?",
          r"pergunta-se se alguém fica de fora entre as duas; no máximo 3 ou 4",
          [r"cria-se uma persona por curso ou por faixa etária da população",
           r"junta-se uma persona por cada membro do grupo, para todos terem a sua",
           r"acrescentam-se personas até cobrir todas as respostas do inquérito"],
          r"""O **teste de cobertura**: "há alguém que fique de fora, entre estas?" Se sim, falta uma persona. Mas o conjunto fica **pequeno: 3 ou 4 no máximo**.

O procedimento é **segmentar** (os grupos com necessidades diferentes) e escolher **uma pessoa-exemplo imaginária por segmento**. Isto não contradiz "persona não é segmento de mercado": a segmentação só garante **cobertura**; a persona continua definida por **objetivos, frustrações e contexto**.

Os quatro campos já dão decisões: a Susana quer registar **sem escrever** e precisa de letra grande no telemóvel; o Rogério quer ver o progresso **num relance**, no relógio, de mãos ocupadas.""",
          [r"Regra 9: não há correlação direta entre segmentos (cursos, idades) e personas.",
           r"As personas vêm dos utilizadores, não da composição do grupo.",
           r"Regra 8: o conjunto é pequeno; cobrir cada resposta dá dezenas."],
          r"teste de cobertura; 3 ou 4 personas no máximo."),
    ])

    # ═══════════════════════ 5 · Do problema ao conceito ═══════════════════════
    cap("05-problema-conceito", "5 · Perceber o problema e desenhar o conceito",
        r"Com personas e stakeholders, o grupo passa a T2 (perceber o problema a fundo) e a T3 (o desenho conceptual).", [
        Q("I16", "problema", r"Um lojista queixava-se: “não chego, sozinho não consigo... e depois é um problema com as contas”. Contrataram-lhe um contabilista. O que estava errado?",
          r"não chegava às prateleiras altas: era literal",
          [r"nada: o problema era mesmo a contabilidade em atraso",
           r"faltava um software de faturação simples para a loja",
           r"ele precisava de mais um empregado ao balcão"],
          r"""A história do professor: o senhor **não chegava fisicamente às prateleiras** onde estavam os registos das encomendas. Resolveram o problema errado.

Lições:

- leva **à letra** as palavras do utilizador e investiga-as;
- **observar** o contexto teria mostrado o problema verdadeiro;
- resolver o problema errado custa muito e não resolve nada.

Em T2 investigam-se **três frentes**: o **utilizador** (o que sabe, quer, consegue), a **tecnologia** (o que há, alternativas) e os **objetivos** (o que é crítico, o que é opcional). E todas as decisões precisam de **evidência**: dados de quem sabe, muitos dados, agregados, com conclusões.""",
          [r"A contabilidade era o sintoma; a causa era física.",
           r"Software não lhe punha os registos ao alcance da mão.",
           r"Ninguém observou: o problema era a altura das prateleiras."],
          r"levar à letra as palavras do utilizador; observar."),
        Q("I17", "t3", r"Na máquina de café: os tubos e aquecedores, a ideia “escolho, pago, sai”, e o ecrã com fotos e o som de confirmação. Como se chamam, por esta ordem?",
          r"funcionalidade, modelo conceptual, imagem do sistema",
          [r"imagem do sistema, funcionalidade, modelo conceptual",
           r"modelo conceptual, imagem do sistema, funcionalidade",
           r"funcionalidade, imagem do sistema, modelo mental"],
          r"""O desenho conceptual tem **três construções**:

1. **Funcionalidade**: como o sistema **é** por dentro (tubos, aquecedores).
2. **Modelo conceptual**: como **queres** que o utilizador o veja, uma simplificação ("escolho, pago, sai").
3. **Imagem do sistema**: tudo o que o produto **mostra** (ecrã, fotos, sons, comportamento, manual) para o utilizador formar esse modelo.

Se a imagem falhar (um ecrã que pede um código sem explicar), o utilizador forma um modelo errado ("é só para funcionários").""",
          [r"A imagem do sistema é o que se vê (ecrã, som), não os tubos.",
           r"O modelo conceptual é a ideia simples, não o mecanismo.",
           r"A ideia que o desenhador quer passar é o modelo conceptual."],
          r"funcionalidade (é) → modelo conceptual (queres) → imagem do sistema (mostras)."),
        Q("I18", "t3", r"Há o **modelo do desenhador**, a **imagem do sistema** e o **modelo do utilizador**. Por onde passa a mensagem do desenhador para o utilizador?",
          r"só pela imagem do sistema: o próprio produto",
          [r"pelo manual, que explica o mecanismo real",
           r"pela formação dada antes do primeiro uso",
           r"pela conversa direta com a equipa de desenho"],
          r"""**Três modelos e um só canal.** O desenhador espera que o utilizador construa o mesmo modelo que ele, mas **a única mensagem que lhe chega é o produto**. O manual faz parte da imagem do sistema, e "é o manual que ninguém lê".

Quando a imagem esconde ou contradiz o mecanismo, o modelo do utilizador sai errado, e o desenhador chama-lhe "erro do utilizador". Por isso **o desenho conceptual é o desenho da imagem do sistema**: o modelo do utilizador tem de ficar perto o bastante do real para **prever o que o sistema vai fazer**. No COL, às 3 da manhã de uma cheia, ninguém explica nada ao operador: os ecrãs têm de se explicar sozinhos.""",
          [r"O manual é parte da imagem do sistema, e quase ninguém o lê.",
           r"A formação ajuda, mas não está lá na noite da cheia.",
           r"A equipa não está ao lado de cada utilizador; o produto está."],
          r"três modelos, um canal: a imagem do sistema."),
        Q("I19", "pipeline", r"O *pipeline* do modelo conceptual tem seis passos. Qual é a ordem certa?",
          r"perceber, criar, esboçar, descrever, avaliar, melhorar",
          [r"criar, perceber, descrever, esboçar, melhorar, avaliar",
           r"perceber, esboçar, criar, avaliar, descrever, melhorar",
           r"esboçar, perceber, criar, descrever, melhorar, avaliar"],
          r"""1. **Perceber** o que tens de fazer.
2. **Criar** modelos para soluções (**vários**, não um).
3. **Esboçar** cada um, depressa.
4. **Descrever** o modelo por texto.
5. **Avaliar** os modelos.
6. **Melhorar** o(s) mais promissor(es).

Os quatro primeiros **produzem** candidatos; os dois últimos **selecionam e refinam**. Depois volta-se a esboçar com o modelo melhorado: é um ciclo. A forma concreta de gerar e reduzir é o **método 10x10** (Aula 3), e o resultado documenta-se com **esboço + texto**.""",
          [r"Não se cria antes de perceber o problema.",
           r"Cria-se o modelo antes de o esboçar.",
           r"Esboçar sem perceber o problema é desenhar às cegas."],
          r"perceber → criar → esboçar → descrever → avaliar → melhorar."),
        Q("I20", "grelhas", r"Para avaliar os modelos usam-se **grelhas**. Porque se pede uma escala de 1 a 4 e não de 1 a 5?",
          r"para não haver meio: o avaliador tem de se inclinar",
          [r"porque quatro níveis são mais fáceis de somar do que cinco",
           r"porque cada nível corresponde a um dos quatro critérios",
           r"porque assim a soma máxima de cada linha dá sempre 20"],
          r"""Regras das grelhas:

- **uma linha por modelo, uma coluna por critério, uma grelha por avaliador**;
- **muitos avaliadores, e diferentes** (de outros grupos, que conhecem o domínio);
- escalas com **número par de níveis**, para **evitar respostas neutras**: numa escala 1-5, o indeciso diz 3, que não diz para que lado tende;
- uma **heurística de agregação** definida **antes** de ver os resultados (como as notas viram decisão).""",
          [r"A facilidade de somar não muda; o que muda é não haver meio.",
           r"Os níveis são da escala; o número de critérios é independente.",
           r"A soma máxima depende do número de critérios, não da escala."],
          r"escala par = sem neutro; grelha por avaliador; agregação decidida antes."),
        Q("I21", "grelhas", r"Somando as grelhas de dois avaliadores: A = 19, B = 15, C = 18. A regra de agregação tem um **veto**: um 1 no critério da persona principal elimina o modelo. C tem um 1 nesse critério. Qual se escolhe?",
          r"A: C fica eliminado pelo veto, e A tem mais do que B",
          [r"C: a soma de 18 está muito perto da de A",
           r"A, mas só depois de deitar fora os desenhos de B e C",
           r"B: é o único sem notas extremas em nenhuma grelha"],
          r"""Passo 1, somar: A 19, B 15, C 18. Passo 2, o **veto**: C tem 1 no critério da persona principal, **eliminado**, apesar da segunda maior soma. Fica A (19 > 15).

A lição: a soma sozinha teria escondido que C falha o objetivo principal da persona. Por isso a heurística de agregação **pensa-se**, não é só "somar tudo".

E B e C **não se deitam fora**: podem dar ideias para as variações de A (o passo 5 do 10x10).""",
          [r"O veto elimina C, seja qual for a soma.",
           r"Os modelos perdedores guardam-se: são evidência e fonte de variações.",
           r"B tem a soma mais baixa; a regra não premeia a ausência de extremos."],
          r"agregação = soma + veto; nunca deitar fora os outros."),
        Q("I22", "triang", r"Um desenho negoceia-se entre os três vértices do **triângulo mágico**. Quais são, e quando acaba a negociação?",
          r"objetivos, tecnologia e utilizador; quando todos ficam satisfeitos",
          [r"pessoas, tarefas e tecnologia; quando a maioria do grupo concorda",
           r"custo, prazo e qualidade; quando o cliente aprova o orçamento",
           r"objetivos, tecnologia e utilizador; quando o líder decide"],
          r"""O **triângulo mágico** tem os vértices **objetivos**, **tecnologia** e **utilizador**: as mesmas três frentes dos estudos iniciais (T2), agora como **restrições a negociar**. Os objetivos funcionais têm de ser cumpridos; as limitações do utilizador e da tecnologia também contam.

Dica para o grupo: cada membro estuda e **defende um vértice**; o grupo negoceia, e a negociação **só acaba quando todos estão satisfeitos**, não quando a maioria vence.

A abordagem errada é tomar o utilizador como o **único** *stakeholder*; a certa considera **todos**.

(Não confundas com o **triângulo da IPM** da Aula 4: pessoas, tarefas, tecnologia.)""",
          [r"Esse é o triângulo da IPM (Aula 4); e não se decide por maioria.",
           r"Custo-prazo-qualidade é o triângulo da gestão de projetos.",
           r"Os vértices estão certos, mas não decide uma pessoa: todos têm de concordar."],
          r"triângulo mágico: objetivos, tecnologia, utilizador; negociar até todos aceitarem."),
        Q("I23", "ciclo", r"O ciclo de desenho iterativo é **analisar → conceptualizar → prototipar → avaliar**, e volta. Quando se para?",
          r"quando a evidência diz que já é bom o bastante",
          [r"ao fim de três voltas completas, como pede o método",
           r"quando o protótipo fica com alta fidelidade",
           r"quando o grupo deixa de ter ideias novas para testar"],
          r"""Repete-se **até a evidência dizer que chega**. É a mesma lógica de T1 → T4 → T3.

Preece, Rogers e Sharp dão a mesma ideia com quatro atividades: **(1)** identificar necessidades e requisitos, **(2)** desenvolver desenhos alternativos, **(3)** construir versões interativas, **(4)** avaliar. Num projeto real passa-se pelas quatro **numa ordem própria** (por exemplo 1-2-4-2-4-3-4-2-3). A avaliação é muito mais fácil quando se fixaram **objetivos de usabilidade** no início.""",
          [r"Não há número fixo de voltas: decide a evidência.",
           r"A fidelidade aumenta ao longo do ciclo, mas não o termina.",
           r"Falta de ideias não diz se o resultado é bom."],
          r"iterar até a evidência dizer que chega."),
    ])

    # ═══════════════════════ 6 · Esboçar ═══════════════════════
    cap("06-esbocar", "6 · Esboçar: falhar depressa e barato",
        r"Para criar e comparar modelos é preciso pô-los no papel. Mas não de qualquer maneira: há uma forma certa de esboçar.", [
        Q("I24", "porque_esb", r"Porque é que se começa por **esboços** e não por desenhos bonitos no computador?",
          r"porque tornam o falhar barato, e quase tudo falha no início",
          [r"porque o professor quer ver o processo à mão e não aceita o Figma",
           r"porque os esboços são mais precisos para medir o tamanho dos botões",
           r"porque assim se evita avaliar as ideias até ao protótipo final"],
          r""""**Queremos que falhes depressa**." Uma ideia má num esboço de dois minutos custa dois minutos; num protótipo acabado custa dias; no sistema construído, muito mais. Falha-se **cedo e muitas vezes**, enquanto é barato.

Três razões para esboçar: **criar** (ideação, *brainstorming*), **registar** (guardar ideias), e **refletir, partilhar, criticar, decidir**.

**Esboçar não é desenhar bem**: "um desenho feio pode captar uma ideia tão bem como um bonito". E **um esboço, uma ideia**: misturar ideias no mesmo esboço impede compará-las.""",
          [r"O Figma entra mais tarde (S7); o motivo é o custo de errar.",
           r"Esboços não são precisos de propósito: resolução limitada.",
           r"Pelo contrário: avalia-se logo, nos esboços (Fase 1)."],
          r"esboçar = falhar cedo e barato; um esboço, uma ideia."),
        Q("I25", "atrib", r"Um colega desenha em perspetiva, sombreado e com etiquetas técnicas, uma ideia que ainda é só “encostar os dois telemóveis”. Que atributo do esboço falha?",
          r"o refinamento: promete mais do que a ideia tem",
          [r"a abundância: é um só desenho em vez de uma série",
           r"a oportunidade: não está pronto quando é preciso",
           r"o catalisador: não deixa os outros escrever por cima"],
          r"""Os **atributos de um esboço** (Buxton) em três grupos:

- **o processo**: **rápido**, **oportuno** (está lá quando é preciso), **descartável** ("se não o podes deitar fora, não é um esboço"; mas nesta disciplina guarda-se como evidência), **abundante** (faz sentido numa série);
- **o aspeto**: **vocabulário claro** (percebe-se que é um esboço), **resolução limitada** (detalhe mínimo), **grau de refinamento adequado** (tão refinado como a ideia), **abertura** (incompleto, deixa espaço para criar);
- **o efeito**: **sugere e explora** em vez de confirmar; **catalisador** (provoca conversa).

Um desenho polido para uma ideia vaga falha o **refinamento adequado**.""",
          [r"Pode haver só um desenho e o problema ser outro: aqui é o excesso de acabamento.",
           r"Nada diz que chegou tarde; o problema é o detalhe.",
           r"Pode até provocar conversa; falha por prometer mais do que a ideia tem."],
          r"atributos: rápido, oportuno, descartável, abundante, vocabulário claro, resolução limitada, refinamento adequado, aberto, sugere, catalisador."),
        Q("I26", "esb_prot", r"O que separa **sempre** um esboço de um protótipo?",
          r"o propósito: o esboço comunica, o protótipo verifica",
          [r"a forma: o esboço é a lápis e o protótipo é no computador",
           r"o tempo: o esboço faz-se em minutos e o protótipo em dias",
           r"o autor: o esboço é do desenhador e o protótipo do programador"],
          r"""Há dois contrastes:

- de **propósito**, **sempre**: o esboço **comunica e explora**; o protótipo **verifica** (testa se funciona);
- de **forma**, **normalmente, mas nem sempre**: há protótipos em papel e esboços digitais.

É um **contínuo**, sem fronteira nítida. Pares de propriedades: esboço evocativo, sugere, explora, pergunta, propõe, provoca, tentativo; protótipo didático, descreve, refina, responde, testa, resolve, específico.

Do desenho inicial ao final: muitos esboços → variações → *walkthrough* sobre esboços → protótipos de baixa a média fidelidade → heurística e testes sobre alta fidelidade → sistemas a funcionar.""",
          [r"A forma costuma diferir, mas há protótipos em papel: não é o que os separa sempre.",
           r"O tempo varia; um protótipo em papel faz-se numa hora.",
           r"Ambos são do desenhador; não é uma questão de quem os faz."],
          r"esboço comunica, protótipo verifica (sempre); a forma, só normalmente."),
        Q("I27", "ia", r"Na S3, um colega traz **uma** imagem gerada por IA do seu painel, com cores e ícones. Qual é a regra da disciplina?",
          r"só ilustram um conceito que o grupo já escolheu",
          [r"imagens de IA são proibidas em todas as fases do projeto",
           r"imagens de IA servem para gerar as dez ideias do 10x10",
           r"imagens de IA substituem os esboços se tiverem legenda"],
          r"""A maqueta gerada por IA **falha precisamente nos atributos** que fazem o esboço útil: parece acabada (vocabulário errado), tem resolução muito acima do estado da ideia, é **uma** resposta polida em vez de muitas, **fecha a discussão** (as pessoas reagem às cores, não à ideia) e **não é tua** (ninguém tomou as decisões lá dentro).

Por isso a regra: são **opcionais** e só servem para **ilustrar um conceito já escolhido**, nunca como fonte de ideias.""",
          [r"Não são proibidas: são permitidas para ilustrar uma escolha feita.",
           r"É exatamente o uso proibido: fonte de ideias.",
           r"Nada substitui os esboços: são a evidência do processo."],
          r"IA: só ilustrar o conceito escolhido, nunca gerar ideias."),
        Q("I28", "buxton", r"Buxton separa ***getting the design right*** de ***getting the right design***. Qual é o risco do primeiro sozinho?",
          r"ficar preso num máximo local, a afinar a primeira ideia",
          [r"nunca chegar a um desenho concreto, de tanto explorar",
           r"gastar o orçamento em protótipos de alta fidelidade",
           r"perder a consistência entre os ecrãs da interface"],
          r"""- ***Getting the design right***: pega-se numa ideia e **itera-se** sobre ela, como subir uma colina. Risco: a **subida local** pára no **máximo local**, sem garantia de ser o mais alto.
- ***Getting the right design***: **exploram-se várias ideias em paralelo** e escolhem-se as melhores. Cerca de **5 ideias distintas** é o mínimo para uma revisão formal ("um designer que apresentasse três seria despedido").

Os dois **não se excluem**: **elaborar** (gerar opções), **reduzir** (escolher), **repetir**. "**Desenhar é escolher**": há criatividade em enumerar opções distintas e em definir os critérios de escolha.""",
          [r"Esse é o risco de explorar sem nunca reduzir, o oposto.",
           r"A fidelidade é outra questão; o risco é a ideia escolhida cedo demais.",
           r"Consistência é uma heurística; o risco aqui é ficar num ótimo local."],
          r"design right = afinar uma (máximo local); right design = explorar várias."),
        Q("I29", "funil", r"No **funil de desenho**, o que acontece de iteração para iteração?",
          r"alterna-se gerar e reduzir, com a granularidade cada vez mais fina",
          [r"gera-se tudo no início e depois só se reduz até sobrar uma ideia",
           r"reduz-se primeiro e só se geram ideias novas na última iteração",
           r"mantém-se o mesmo número de ideias, cada vez mais detalhadas"],
          r"""O funil faz um **zig-zag**: em cada iteração **converge** (reduz os conceitos), **gera** novos (que se juntam aos sobreviventes) e reduz outra vez. A granularidade passa de **geral** a **grosseira**, **média** e **fina**, até sobrar um conceito.

A **visão de produto**: o funil é só a primeira parte da vida do produto. Na visão sequencial o desenho "entrega" à engenharia; na **integrada**, desenho, engenharia, marketing e vendas **trocam informação desde o início**. É a lição do slide.

O exemplo dos telemóveis: dentro de cada linha (teclado físico, ecrã tátil) afina-se a mesma ideia; os saltos ("nova ideia") só aparecem quando alguém volta a explorar muitas alternativas.""",
          [r"Não é uma só geração: novas ideias entram em cada iteração.",
           r"A geração acontece em todas as iterações, não só na última.",
           r"O número de conceitos diminui até sobrar um."],
          r"funil = gerar/reduzir em zig-zag, granularidade cada vez mais fina."),
        Q("I30", "caderno", r"Qual destas é uma boa prática do **caderno de esboços**?",
          r"não apagar ideias, mesmo as más, e usá-lo só para desenho",
          [r"passar a limpo os melhores esboços e arrancar os outros",
           r"esboçar só quando há uma ideia boa, para não gastar páginas",
           r"deixá-lo na sala de projeto, para todo o grupo o encontrar"],
          r"""O caderno é **o registo de todas as ideias em desenvolvimento, boas e más**. Boas práticas:

- **leva-o sempre e usa-o** (só funciona se estiver contigo);
- **enche as páginas**;
- esboça **alternativas** (*right design*) e **detalhes** (*design right*);
- **anota** (o que não consegues desenhar, de onde veio a ideia, a data);
- **não apagues ideias e não o uses para outras coisas**.

Lá dentro: ideias e variações, **visões gerais** (ecrãs com setas de fluxo), ***storyboards*** (cenas-chave), transições, **cenários** (histórias de usos imaginados).""",
          [r"Arrancar esboços apaga a evidência e as ideias para mais tarde.",
           r"Pelo contrário: abundância, boas e más, é o que se pede.",
           r"Tem de andar contigo: esboça-se em qualquer sítio e hora."],
          r"caderno: sempre contigo, cheio, anotado, nada se apaga."),
        Q("I31", "t4", r"Chega a T4, a avaliação. O que se está realmente a avaliar quando se testa um protótipo?",
          r"o conceito: o protótipo é só o veículo",
          [r"o código: se o protótipo funciona sem erros",
           r"o aspeto: se as cores e a letra agradam",
           r"a equipa: se cumpriu o calendário do projeto"],
          r"""**Não se avalia um protótipo, avalia-se um conceito.** A avaliação tem de ser **objetiva e mensurável**.

As três fases do projeto, cada uma sobre um artefacto mais acabado:

- **Fase 1**: *cognitive walkthrough* sobre os **esboços**;
- **Fase 2**: avaliação heurística sobre os ***wireframes***;
- **Fase 3**: testes de usabilidade sobre o **protótipo**.

E **cada uma precisa de missões escritas como *task flows***: é a pergunta seguinte.""",
          [r"O código pode nem existir: um protótipo de papel também se avalia.",
           r"O aspeto distrai; o que interessa é se o conceito funciona.",
           r"Avalia-se o desenho, não o processo do grupo."],
          r"avalia-se o conceito; CW esboços → heurística wireframes → testes protótipo."),
        Q("I32", "flows", r"Escreves uma missão como ***task flow***. Qual é o objetivo bem escrito?",
          r"libertar a âncora 3, que não está a segurar",
          [r"clicar no botão da âncora 3 e depois em “libertar”",
           r"abrir o painel de estabilidade pelo menu principal",
           r"usar o ecrã de âncoras para mudar a tensão do cabo"],
          r"""Um ***task flow*** é **um objetivo** e a **sequência de passos** para o atingir:

- **uma linha por passo**: o que o utilizador faz, o que o sistema mostra;
- escrito **a partir do objetivo do utilizador, não da interface** ("libertar a âncora 3", não "clicar no botão");
- **cada dono de painel** escreve os *flows* das funcionalidades complexas do seu painel;
- acaba num **critério de sucesso verificável** ("o alerta desaparece").

Os *flows* tornam-se as **missões** do *walkthrough* e dos testes: os avaliadores seguem-nos passo a passo.""",
          [r"Fala de botões: está escrito a partir da interface.",
           r"Diz um caminho na interface, não o que o utilizador quer.",
           r"Começa no ecrã (“usar o ecrã”), não no objetivo."],
          r"task flow: objetivo do utilizador, passos fazer/mostrar, critério de sucesso."),
        A("I33", "esb_prot", "P.4", ["(b)"],
          r"Na S3 um colega aparece com **uma** imagem gerada por IA do painel dele, com cores, ícones e números. Que atributos de um esboço falham? Que risco traz para a discussão do grupo? Que regra da disciplina quebra?",
          r"atributos do esboço + regra da IA (só ilustrar o que já se escolheu)."),
    ])

    # ═══════════════════════ 7 · O procedimento e o 10x10 ═══════════════════════
    cap("07-procedimento-10x10", "7 · O procedimento completo e o método 10x10",
        r"A Aula 3 junta tudo numa sequência de etapas, e dá o método para gerar e reduzir ideias.", [
        Q("I34", "proc", r"O procedimento tem **oito etapas**, da formação do grupo ao relatório final. Onde acaba o R1 e começa o PR2?",
          r"R1 até aos modelos conceptuais; PR2 a partir do protótipo",
          [r"o R1 vai até às personas; o PR2 começa nos modelos conceptuais",
           r"o R1 vai até ao protótipo; o PR2 é só a avaliação e o relatório",
           r"o R1 é a investigação teórica; o PR2 é todo o desenho prático"],
          r"""As oito etapas: **1** formar o grupo; **2** estudos exploratórios, *stakeholders*, marcos; **3** recolher dados, agregar, concluir; **4** estudar o utilizador, personas, tecnologia; **5** modelos conceptuais e decisões; **6** protótipo; **7** avaliação de usabilidade; **8** relatório final.

**Fronteira**: o R1 vai até à **etapa 5**; o PR2 começa no **protótipo** (6). No COL o R1 inclui também o *walkthrough* sobre os esboços: não contradiz, porque avalia o **conceito** (esboços), não um protótipo.

Cada passo **produz evidência para o seguinte**. E no meio (entre os modelos e o protótipo) criam-se muitas soluções: é aí que entra o **10x10**.""",
          [r"As personas são a etapa 4; o R1 ainda inclui os modelos conceptuais.",
           r"O protótipo (etapa 6) já é do PR2.",
           r"Os dois são práticos; a divisão é pela etapa 5/6."],
          r"8 etapas; R1 até à 5 (modelos), PR2 a partir da 6 (protótipo)."),
        Q("I35", "10x10", r"O método **10x10**: o que são as duas “dezenas”?",
          r"10 conceitos diferentes; depois 10 variações do mais promissor",
          [r"10 esboços por pessoa; depois 10 votos do grupo",
           r"10 variações de uma ideia; depois 10 testes com utilizadores",
           r"10 critérios de avaliação; depois 10 avaliadores de fora"],
          r"""**Gerar 10 conceitos de desenho diferentes** (largura: *getting the right design*), depois **10 variações ou detalhes do mais promissor** (profundidade: *getting the design right*).

Os sete passos alternam **expandir** e **reduzir**:

1. enunciar o desafio;
2. gerar **≥ 10 conceitos** (sem julgar; captar a **essência**, não detalhes);
3. reduzir (rever, descartar, mostrar a outros, recolher reações) **ou** voltar ao passo 2;
4. escolher o(s) mais promissor(es), e **não deitar fora os outros**;
5. produzir 10 variações dos sobreviventes;
6. apresentar a um grupo e pedir *feedback* ("café e donuts são bem-vindos");
7. à medida que as ideias mudam, esboçá-las: voltar ao 1 (ou 4), **mais fundo no funil**.""",
          [r"Não é sobre pessoas nem votos: é largura e depois profundidade.",
           r"Dez variações da mesma ideia no início seriam um máximo local.",
           r"Critérios e avaliadores são das grelhas, não do 10x10."],
          r"10 conceitos (largura) → 10 variações (profundidade); 7 passos."),
        Q("I36", "10x10", r"No passo 2, um colega entrega dez versões da mesma app de reservas, só com o botão noutros sítios. Isto conta?",
          r"não: são variações de um conceito, não dez conceitos diferentes",
          [r"sim: dez esboços são dez conceitos, desde que sejam rápidos",
           r"sim, se cada versão for avaliada numa grelha à parte",
           r"não, porque no passo 2 cada esboço tem de estar detalhado"],
          r"""O primeiro 10 são **conceitos diferentes** para o mesmo desafio: **mecanismos** diferentes. Dez variações da mesma ideia no passo 2 **não contam**: seria voltar ao **máximo local**.

Teste prático: consegues dizer, para cada par, **o que os torna diferentes**? Se dois só diferem na cor ou na posição de um botão, contam como um.

No exemplo dos slides (ligar dois telemóveis), os 10 conceitos usam **sensores diferentes**: teclado, acelerómetro, ecrã tátil, microfone, câmara, sensor de luz. É isso que os torna distintos.""",
          [r"A rapidez não basta: têm de ser mecanismos diferentes.",
           r"Uma grelha não transforma variações em conceitos.",
           r"Pelo contrário: no passo 2 capta-se só a essência, sem detalhes."],
          r"conceitos diferentes = mecanismos diferentes, não botões noutro sítio."),
        Q("I37", "connect", r"No exemplo “ligar dois telemóveis sem diálogos”, escolheu-se o conceito **x** (fotografar um código no ecrã do outro). Com que critério?",
          r"a câmara: quase todos os telemóveis têm uma",
          [r"foi o conceito com mais votos na grelha do grupo",
           r"é o mais seguro, porque exige os dois telemóveis",
           r"é o mais rápido de fazer, segundo o modelo KLM"],
          r"""O **tema comum** dos 10 conceitos: as duas pessoas fazem uma ação que os dois telemóveis reconhecem como **"aperto de mão"** (uma convenção social, das **suposições** do passo 1).

Para reduzir, usou-se a **disponibilidade da tecnologia**: as **câmaras** existem em praticamente todos os telemóveis, ao contrário de sensores de luz ou acelerómetros fiáveis. É um exemplo de heurística de escolha ("desenhar é escolher") e do vértice **tecnologia** do triângulo mágico.

No passo 5: três esboços em sequência (abrir a app; fotografar o ecrã do outro; "Connected!") e **variações** (padrões a piscar, marcas fiduciárias, panorama cooperativo).""",
          [r"Não houve grelha no exemplo: o critério foi a tecnologia disponível.",
           r"A segurança aparece só numa variação, não na escolha.",
           r"O KLM é da Aula 12; aqui o critério foi a câmara."],
          r"reduzir com um critério explícito (aqui: a tecnologia que todos têm)."),
    ])
