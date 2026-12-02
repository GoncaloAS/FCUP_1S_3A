"""História de IPM, parte C: Aulas 8 a 13 (prototipagem, capacidades humanas, avaliação heurística,
testes, experiências, KLM e Fitts, ágil, Spotify e patentes). Lido pelo perguntas.py."""


def escrever(cap, Q, A):
    # ═══════════════════════ 13 · Prototipagem I ═══════════════════════
    cap("13-prototipagem", "13 · Construir para verificar: protótipos",
        r"Os esboços passaram a Fase 1. Agora é preciso construir coisas que se possam experimentar: a Aula 8.", [
        Q("I79", "prot", r"O grupo quer saber se o ecrã do operador está **cheio demais**. Que protótipo constrói?",
          r"um esboço em tamanho real, visto a um metro: 20 minutos",
          [r"um protótipo clicável no Figma com todos os ecrãs ligados",
           r"uma página web a funcionar com dados reais do SCADA",
           r"um Wizard of Oz com um hidrólogo atrás da cortina"],
          r"""**Um protótipo responde a uma pergunta**: constrói-se **o mais barato que responda à tua**. A pergunta vem primeiro, o artefacto depois. **Sem pergunta, não há protótipo.**

Um protótipo é uma **representação limitada** de um desenho, com que as pessoas podem **interagir**: papel, diapositivos com *links*, vídeo, Figma, uma pessoa escondida, código.

Para quê: **comunicar**, **descobrir requisitos** ("esquecemo-nos disso"), **aprender**, **avaliar**, **dar forma ao desenho**, **poupar** ("não programes a coisa errada").

Das cinco perguntas do módulo, só uma precisa de código e **nenhuma precisa de Figma**: o Figma entra quando a pergunta é sobre **passar entre ecrãs e estados**.""",
          [r"Para “está cheio?” não é preciso clicar: basta ver.",
           r"Código com dados reais custa dias e responde a outra pergunta.",
           r"O Wizard of Oz serve para sistemas que ainda não existem, como sugestões automáticas."],
          r"protótipo = o mais barato que responde à pergunta."),
        Q("I80", "prot", r"“O vermelho do alarme distingue-se do âmbar da ordem ativa, na parede, com a luz da sala?” Em que canto do triângulo de Houde e Hill está esta pergunta?",
          r"aspeto (*look and feel*): o que se vê, ouve e toca",
          [r"papel (*role*): o que o sistema faz pelo operador",
           r"implementação: como funciona por dentro, e se é possível",
           r"integração: os três cantos ao mesmo tempo"],
          r"""O triângulo de **Houde e Hill** (1997): diz-se o canto **antes** de construir.

- **Papel** (*role*): o que faz pelo utilizador (a missão de descarga em papel);
- **aspeto** (*look and feel*): o que se vê, ouve, toca (a parede projetada em tamanho real);
- **implementação**: como funciona e se é possível (o SCADA alimenta a 100 ms?);
- **integração**: os três juntos, o protótipo clicável com dados plausíveis. **O caro.**

A maior parte dos protótipos da disciplina fica nos cantos de **papel e aspeto**.""",
          [r"Não é sobre o que o sistema faz, mas sobre como se vê.",
           r"Não é sobre o código; é sobre a perceção das cores.",
           r"Só precisa do aspeto; integrar tudo seria caro sem razão."],
          r"Houde e Hill: papel, aspeto, implementação; integração ao centro."),
        Q("I81", "fid", r"O grupo mostra ao professor, logo na S5, um protótipo de **alta fidelidade**. Que dois perigos traz isto?",
          r"comentários “no pequeno” e quem vê julga que está acabado",
          [r"custa pouco, mas não serve para testar com utilizadores",
           r"não mostra o aspeto final e os gestores rejeitam-no",
           r"só cobre uma funcionalidade e esconde o resto do sistema"],
          r"""**Fidelidade**: quão parecido com o produto, **no aspeto e no comportamento**.

| | Baixa | Média | Alta |
|:--|:--|:--|:--|
| O que é | esboços, papel | *wireframes*, *mockups* | clicável ou código |
| Serve para | *walkthrough* (Fase 1) | heurística (Fase 2) | testes (Fase 3) |

**Não é uma só escala**: uma *mockup* bonita que não clica é alta no aspeto e baixa na interação. A baixa é barata e boa para requisitos, mas guiada pelo facilitador; a alta é completa e testável, mas cara, má para requisitos e difícil de deitar fora.

**Alta cedo demais**: reações **"no pequeno"** (a cor de um botão) e **gestores que julgam o produto acabado**.""",
          [r"A alta fidelidade é cara, e serve precisamente para testar.",
           r"Pelo contrário: mostra o aspeto, e por isso parece acabado.",
           r"Isso é a largura (vertical), não a fidelidade."],
          r"fidelidade alta cedo → comentários no pequeno + parece acabado."),
        Q("I82", "fid", r"Os testes da Fase 3 usam que **largura** de protótipo?",
          r"de cenário: as três missões completas",
          [r"horizontal: todas as funcionalidades, à superfície",
           r"vertical: uma só funcionalidade, a fundo",
           r"o sistema completo, tudo a funcionar a fundo"],
          r"""**Largura ou profundidade** (Nielsen, 1993):

- **horizontal**: **todas** as funcionalidades, à superfície (o primeiro ecrã de cada painel, para discutir a arquitetura);
- **vertical**: **uma** funcionalidade, a fundo (a ordem de descarga completa, **incluindo a recusa**);
- **cenário**: o caminho de **uma tarefa**, tão fundo quanto ela precisa;
- sistema completo: o produto.

A Fase 3 usa um **protótipo de cenário**: as três missões escolhidas, completas e **sem becos**. O resto pode ser um ecrã que não faz nada.""",
          [r"À superfície não se completa uma missão.",
           r"Uma funcionalidade só não cobre as três missões.",
           r"Seria caro e desnecessário: testam-se só as missões."],
          r"horizontal (tudo, raso), vertical (uma, fundo), cenário (uma tarefa)."),
        Q("I83", "papel", r"Num teste com protótipo em papel, o utilizador toca num botão para o qual não há folha. O que faz o “computador”?",
          r"não improvisa; o observador escreve “estado em falta”",
          [r"desenha a folha que falta ali mesmo, para não parar",
           r"explica ao utilizador o que aconteceria nesse ecrã",
           r"pede ao facilitador que mude a tarefa do utilizador"],
          r"""O protótipo em papel é um teste com um **"computador humano"** (Rettig; Snyder). Quatro papéis:

- **utilizador**: faz a tarefa, **a pensar em voz alta**;
- **computador**: troca folhas e post-its, **em silêncio**;
- **facilitador**: dá a tarefa, faz perguntas;
- **observador**: escreve tudo.

**Regra do computador**: quando o utilizador toca em algo que não existe, **não improvisa**; o observador escreve **"estado em falta"**. Essas notas são a lista dos ecrãs por desenhar.

Quase não custa, muda-se entre testes, e as pessoas comentam o essencial (parece provisório). **Não** mede tempo nem animação.""",
          [r"Improvisar esconde o buraco que o teste devia encontrar.",
           r"O computador está em silêncio; explicar estraga o teste.",
           r"Mudar a tarefa apaga a evidência do estado em falta."],
          r"papel: 4 papéis; o computador não improvisa → “estado em falta”."),
        Q("I84", "wire", r"No projeto: *wireframes* na S7, heurística na S8, só depois *mockups* e o clicável. Porque é que o **aspeto** vem no fim?",
          r"porque distrai a avaliação: as pessoas comentam a cor",
          [r"porque o Figma só permite cores depois de ligar os ecrãs",
           r"porque o aspeto não conta para a nota do protótipo",
           r"porque a heurística só se aplica a ecrãs sem texto"],
          r"""- ***Wireframe***: **só estrutura** (o que vai onde, de que tamanho), caixas cinzentas, sem cor nem dados reais;
- ***mockup***: o **aspeto final, estático**; não clica. É um protótipo horizontal fino;
- **protótipo clicável**: **ecrãs ligados**, com estados e transições, para percorrer uma tarefa. Não diz os dados reais nem o desempenho.

**O aspeto vem no fim porque distrai a avaliação.**

E o ***Wizard of Oz***: o utilizador acredita que o sistema funciona; um **feiticeiro escondido** faz o que o sistema faria. Bom para **fala, linguagem natural, IA** (a *listening typewriter* da IBM, 1983; no COL, um hidrólogo a escrever as sugestões do assistente de cheias).""",
          [r"Não é limitação da ferramenta: é uma escolha de método.",
           r"O aspeto conta; só não deve vir antes da avaliação.",
           r"A heurística avalia wireframes com texto, sem cor."],
          r"wireframe (estrutura) → mockup (aspeto) → clicável (estados)."),
        A("I85", "prot", "P.16", ["(a)"],
          r"Tens uma tarde e uma pergunta: um operador da primeira semana **encontra o comando da comporta** no painel novo? Um esboço em papel em tamanho real, um *click-through* no Figma, ou uma página web a funcionar? Porquê?",
          r"o protótipo mais barato que responde à pergunta."),
    ])

    # ═══════════════════════ 14 · Prototipagem II ═══════════════════════
    cap("14-estrategia-micro", "14 · Estratégia, micro-interações e o protótipo de teste",
        r"Antes de construir, decide-se o que acontece ao protótipo depois. E os pequenos momentos da interface também se desenham.", [
        Q("I86", "estrat", r"O protótipo que absorve cada mudança até **passar a ser o produto** chama-se... e qual é a armadilha?",
          r"evolutivo; a armadilha é evoluir sem pergunta",
          [r"descartável; a armadilha é deitá-lo fora cedo demais",
           r"incremental; a armadilha é testar cada componente sozinho",
           r"evolutivo; a armadilha é chegar ao mercado devagar"],
          r"""Três abordagens, decididas **no início**:

- **descartável**: só para obter uma reação, depois fora (tem de ser rápido);
- **incremental**: o produto constrói-se por componentes, cada um prototipado e testado;
- **evolutivo**: o protótipo **passa a ser o produto** (rápido ao mercado).

**A armadilha é o evolutivo sem pergunta** (o DigiScope: cada versão melhorava a anterior, mas faltava **uma pergunta antes de cada versão e uma avaliação entre versões**).

Cinco armadilhas: avançar sem rumo; reações "no pequeno"; "está acabado"; o protótipo vira produto; **prototipar para adiar uma decisão** (regra: pergunta e critério antes; depois, decidir).""",
          [r"O descartável deita-se fora de propósito; não vira produto.",
           r"O incremental junta componentes testados; é outra abordagem.",
           r"O evolutivo até chega depressa; o risco é não ter estratégia."],
          r"descartável, incremental, evolutivo (só com pergunta e avaliação)."),
        Q("I87", "micro", r"Uma micro-interação tem quatro partes. Na ordem da comporta, “em modo cheia o coordenador valida e o painel muda de cor” é qual?",
          r"*loops* e modos",
          [r"gatilho: o que inicia a micro-interação",
           r"regras: os limites do que pode acontecer",
           r"*feedback*: o que o utilizador vê e ouve"],
          r"""Uma **micro-interação** (Saffer, 2013) é um momento pequeno que faz **uma** coisa. Quatro partes:

- **gatilho**: do **utilizador** (carregar em confirmar) ou do **sistema** (o nível passa um limiar);
- **regras**: o que pode acontecer (0 ao máximo; acima de 100 m³/s, segunda confirmação);
- ***feedback***: como se percebem as regras (em 100 ms, "pedido 120" separado de "atual 92"; som **só na recusa**);
- ***loops* e modos**: o que muda com a repetição e o tempo; os **modos** mudam as regras (o modo cheia).

Servem para comunicar o resultado, reforçar a manipulação direta, evitar erros e **criar afeição**. Para **esperar**, *loaders* e animações servem entre **1 e 10 s**.""",
          [r"O gatilho é o que a inicia (o botão, o limiar).",
           r"As regras são os limites; o modo é o que as muda.",
           r"O feedback é o que se vê; aqui muda o comportamento."],
          r"gatilho, regras, feedback, loops e modos."),
        Q("I88", "teste_prot", r"O que **tem** de ter o protótipo dos testes da Fase 3?",
          r"as três missões completas, sem becos, com o mesmo início",
          [r"todos os painéis a funcionar a fundo, com dados reais do sistema",
           r"o aspeto final em todos os ecrãs, mesmo nos que nenhuma missão usa",
           r"um tutorial no início que explique como cada painel se usa"],
          r"""O **protótipo de teste**: as **3 missões completas**; **todos os estados** que elas tocam (normal, ordem ativa, alarme, recusa); proporções reais; **dados coerentes**; **sem becos**; o **mesmo ecrã inicial** para todos; um *link* que abre **sem conta**. E **testa-se antes com um colega**.

Ferramentas, **escolhidas pela pergunta**: Figma (a da disciplina), Penpot (*open source*), Balsamiq (*wireframes* com ar de esboço), Axure (lógica, pesado), papel + câmara.""",
          [r"Não é preciso tudo a fundo nem dados reais: é um protótipo de cenário.",
           r"Ecrãs que nenhuma missão usa podem não fazer nada.",
           r"Ninguém explica a interface num teste: um tutorial estraga-o."],
          r"protótipo de teste: 3 missões completas, estados, sem becos, mesmo início."),
        A("I89", "micro", "P.20", ["(a)"],
          r"Descreve com as quatro partes de uma micro-interação o **reconhecimento de um alarme** no COL. O que faz “reconhecer”, e o que não faz? Quem fica registado? O que acontece se o valor continuar a subir?",
          r"gatilho, regras, feedback, loops e modos."),
    ])

    # ═══════════════════════ 15 · Capacidades humanas ═══════════════════════
    cap("15-capacidades-humanas", "15 · Os limites da pessoa: perceção, memória e atenção",
        r"Os protótipos vão ser vistos por pessoas reais, com olhos, memória e atenção limitados. A Aula 10 põe números nesses limites.", [
        Q("I90", "percecao", r"Uma leitura passa de 280 para 320 m³/s sem nenhum evento visual, e ninguém repara. Como se chama isto?",
          r"cegueira à mudança",
          [r"efeito Stroop: a palavra interfere com a cor",
           r"fusão percetiva: dois estímulos viram um só",
           r"evocação falhada: o valor antigo não se lembra"],
          r"""**Não vemos a cena: construímos um modelo dela**, atualizado com observações isoladas. O **canal é estreito** e a **atenção decide** o que passa; fora do que reconhecemos, **a procura é em série**. A visão é **como o tato**, não como uma câmara.

**Cegueira à mudança**: não detetar uma mudança quando a atenção não está nela (cerca de metade não vê o que atravessa o vídeo da atenção seletiva). **A atenção, não o olho, decide o que se vê.**

Por isso existem **alarmes, mudanças de cor e movimento**, e por isso têm de ser **raros**: se tudo pisca, nada pisca.""",
          [r"Stroop é o conflito entre ler e nomear a cor.",
           r"Fusão é sobre estímulos no mesmo ciclo de 100 ms.",
           r"Não é memória: a mudança nunca chegou a ser vista."],
          r"cegueira à mudança → alarmes raros e visíveis."),
        Q("I91", "stroop", r"O painel mostra o botão “Abrir” a **vermelho** e “Fechar” a **verde**. Que efeito explica os erros sob pressão?",
          r"o efeito Stroop: ler é automático e a cor contradiz a palavra",
          [r"a compatibilidade estímulo-resposta: o botão está do lado errado",
           r"a cegueira à mudança: o operador não vê os botões",
           r"a lei de Fitts: os botões são pequenos e afastados"],
          r"""**Efeito Stroop** (1935): nomear a cor da tinta de palavras de cores **incongruentes** demorou **74 % mais** (110 s vs. 63 s). **Ler é automático**; quando conflitua, suprimi-lo custa tempo e erros.

Lições: **a etiqueta e a cor concordam**; **uma cor, um significado, em todo o lado**; **cada regra extra paga-se em cada ação**.

A **compatibilidade estímulo-resposta** é outra coisa: a ligação espacial entre o que se vê e a resposta (a mão direita responde mais depressa à direita; o fogão de Norman). No COL: **montante à esquerda, jusante à direita**, em todos os painéis.""",
          [r"S-R é sobre posição; aqui o conflito é palavra vs. cor.",
           r"Os botões veem-se; o problema é a cor contradizer o texto.",
           r"Fitts é sobre tempo de apontar, não sobre o significado."],
          r"Stroop: cor e palavra têm de concordar; uma cor, um significado."),
        Q("I92", "fusao", r"Depois de “Enviar ordem”, o painel fica igual durante 2 s e o operador carrega outra vez. Porquê?",
          r"o *feedback* veio depois de ~100 ms, e ele não o ligou à ação",
          [r"2 s está acima do limite de 10 s em que se perde a atenção",
           r"ele confundiu o botão com outro de cor parecida",
           r"a memória de trabalho esqueceu o primeiro clique"],
          r"""**Fusão percetiva**: estímulos dentro de **um ciclo percetivo** (~**100 ms**, 50 a 200) **fundem-se num só**. É por isso que o cinema parece movimento.

**Causalidade percetiva** (Michotte): o primeiro estímulo **parece causar** o segundo. Na interface, o clique e a mudança fundem-se em **"fui eu"**. **Quando o *feedback* chega tarde**, a pessoa assume que nada aconteceu e **repete**: encomendas e comandos duplicados.

Limites de Nielsen: **0,1 s** instantâneo; **1 s** mantém o fluxo; **10 s** limite da atenção. No COL: reconhecer o comando em 100 ms, mesmo que a comporta demore 3 minutos.""",
          [r"2 s está abaixo dos 10 s; o problema é não ser instantâneo.",
           r"Não é a cor: é a ausência de resposta no momento.",
           r"Ele lembra-se do clique; acha que não resultou."],
          r"feedback em ~100 ms; Nielsen 0,1 / 1 / 10 s."),
        Q("I93", "memoria", r"Quanto cabe na **memória de trabalho**, e quanto tempo dura um item que não se ensaia?",
          r"7 ± 2 itens (~4 *chunks*), uns 7 s",
          [r"praticamente ilimitada, sem decaimento",
           r"um só item, cerca de 200 milissegundos",
           r"20 itens, cerca de um minuto"],
          r"""A memória por estágios (Atkinson e Shiffrin):

| | Sensorial | Trabalho | Longo prazo |
|:--|:--|:--|:--|
| Capacidade | buffers (icónico, ecoico, háptico) | **7 ± 2** (~**4 chunks**) | ~ilimitada |
| Decaimento | visual ~**200 ms**, auditivo ~**1,5 s** | ~**7 s** sem ensaio | ~nenhum |
| Acesso | entra **pela atenção** | ~**70 ms** | por **pistas** |

Sai-se da memória de trabalho por **decaimento** ou **deslocamento**; o **ensaio** mantém, e a repetição passa à longo prazo, que guarda **o significado**.

***Chunking***: 6 1 7 4 5 9 1 7 6 são nove *chunks*; 617 459 176 são três. **O limite é o número de *chunks*.** Na interface: separação, diferenciação e progressão visual.""",
          [r"Essa é a memória de longo prazo.",
           r"200 ms é o decaimento da memória sensorial visual.",
           r"É muito mais pequena e mais curta."],
          r"trabalho: 7±2 (~4 chunks), ~7 s; sensorial ~200 ms / 1,5 s."),
        Q("I94", "atencao", r"Um alarme sonoro tira o operador do gráfico que estava a ler. Que tipo de atenção é?",
          r"capturada (exógena): exigida de fora",
          [r"seletiva (endógena): escolhida por ele",
           r"dividida: duas tarefas ao mesmo tempo",
           r"sustentada: manter-se horas na mesma tarefa"],
          r"""A atenção é **a porta da memória**. Três tipos:

- **seletiva** (**endógena**): escolher **uma** coisa (o efeito *cocktail party*);
- **dividida**: várias tarefas, que interferem (vigiar doze ecrãs);
- **capturada** (**exógena**): exigida de fora (flash, bip, movimento). Funciona, e por isso é **abusada**: 72 a 99 % dos alarmes hospitalares são falsos ou não acionáveis, e o pessoal deixa de responder.

E **evocação vs. reconhecimento**: a evocação reproduz de memória (palavra-passe, comando); o reconhecimento vê e lembra (menu, ícone). **Reconhecimento primeiro**, e **evocação (atalhos) para as ações frequentes**, porque o reconhecimento custa espaço e tempo ao perito.""",
          [r"Seletiva é ele a escolher; aqui foi o som a puxá-lo.",
           r"Não está a fazer duas coisas: foi interrompido.",
           r"A lista do módulo é seletiva, dividida e capturada."],
          r"seletiva (dentro), dividida, capturada (fora, abusada)."),
        Q("I95", "mhp", r"Com o *Model Human Processor*, quanto demora uma reação simples (acende-se uma luz, carregas numa tecla)?",
          r"cerca de 240 ms: 100 + 70 + 70",
          [r"cerca de 100 ms: um só ciclo percetivo",
           r"cerca de 1,35 s: o tempo de pensar do KLM",
           r"cerca de 70 ms: um ciclo cognitivo"],
          r"""O **MHP** (Card, Moran e Newell, 1983): três processadores com tempos de ciclo.

| Processador | Ciclo | Intervalo |
|:--|:-:|:-:|
| Percetivo τP | 100 ms | 50-200 |
| Cognitivo τC | 70 ms | 25-170 |
| Motor τM | 70 ms | 30-100 |

Reação simples: 100 + 70 + 70 = **240 ms**; mínimo 50 + 25 + 30 = **105**, máximo 200 + 170 + 100 = **470**.

Uma **escolha** acrescenta ciclos cognitivos (lei de **Hick**: cresce com $\log_2(n + 1)$); **cada coisa a verificar** acrescenta um ciclo percetivo. No COL: um quarto de segundo para reagir, vários segundos para perceber.""",
          [r"Falta decidir e mover a mão.",
           r"O M do KLM é uma decisão inteira, não uma reação simples.",
           r"Falta ver e carregar."],
          r"MHP: 100 + 70 + 70 = 240 ms (105-470)."),
        Q("I96", "gestalt", r"Itens que **deslizam juntos** num clique parecem um grupo, mesmo afastados. Que princípio da Gestalt é?",
          r"destino comum",
          [r"proximidade",
           r"semelhança",
           r"continuação"],
          r"""*Gestalt*: "todo unificado"; vemos agrupando, reconhecendo padrões e simplificando. "O todo é **outro** que a soma das partes."

1. **proximidade**: o que está perto parece relacionado (espaço em branco entre grupos);
2. **semelhança**: o parecido agrupa-se; a **diferença** faz saltar à vista (o alarme);
3. **continuação**: o olho segue um caminho (alinhar);
4. **fecho, figura e fundo**: o cérebro completa (o anel a 80 %);
5. **simetria e ordem** (*prägnanz*);
6. **destino comum**: o que se move junto pertence junto.

Pistas visuais para os painéis: relações espaciais, tamanho relativo, cor, densidade, **estabilidade espacial**, movimento (só o que mudou se mexe). **Uma sala de controlo quer calma.**""",
          [r"Proximidade é estar perto; aqui estão afastados.",
           r"Semelhança é parecerem-se; aqui é moverem-se juntos.",
           r"Continuação é seguir um caminho alinhado."],
          r"proximidade, semelhança, continuação, fecho, simetria, destino comum."),
        A("I97", "mhp", "P.23", ["(c)"],
          r"Com o MHP: quanto tempo leva a reagir a um alarme e a carregar em “reconhecer”, se antes tiver de verificar que a luz é **vermelha** (um ciclo percetivo extra)? Dá o valor típico e o intervalo.",
          r"somar os ciclos; cada verificação = mais um τP."),
    ])

    # ═══════════════════════ 16 · Avaliação heurística ═══════════════════════
    cap("16-heuristica", "16 · A Fase 2: avaliação heurística",
        r"Os *wireframes* da S7 estão prontos. Antes de os pôr à frente de utilizadores, outros grupos inspecionam-nos com uma lista de regras.", [
        Q("I98", "he_onde", r"Em que difere a avaliação heurística do *cognitive walkthrough*?",
          r"segue uma lista ecrã a ecrã; o walkthrough segue tarefas",
          [r"usa utilizadores reais; o walkthrough usa só colegas",
           r"faz-se sobre esboços; o walkthrough faz-se sobre wireframes",
           r"mede tempos; o walkthrough conta os erros"],
          r"""**Avaliação heurística** (Nielsen e Molich, 1990): **3 a 5 avaliadores**, nenhum desenhador, julgam **ecrã a ecrã** se a interface cumpre as **heurísticas**. **Cada um sozinho primeiro.** É usabilidade de **"desconto"**.

Precisa de: um protótipo (os ***wireframes* chegam e são melhores** que *mockups*), a lista, e um cenário com as tarefas. O **"duplo perito"** (usabilidade + domínio) encontra mais.

O *walkthrough* pergunta "esta persona passava?" (**tarefas**); a heurística pergunta "este ecrã quebra uma regra?" (**lista**). As duas são **inspeções**. Juntas: ***heuristic walkthrough*** (Sears).""",
          [r"Nenhuma das duas usa utilizadores reais: são inspeções.",
           r"Ao contrário: walkthrough nos esboços, heurística nos wireframes.",
           r"Nenhuma mede tempos; isso é dos testes e do KLM."],
          r"walkthrough = tarefas; heurística = lista, ecrã a ecrã."),
        Q("I99", "he_n", r"Se cada avaliador encontra 31 % dos problemas, que fração encontram **cinco**?",
          r"cerca de 84 %",
          [r"cerca de 67 %",
           r"cerca de 100 %",
           r"cerca de 155 %"],
          r"""Nielsen e Landauer: encontrados = N(1 − (1 − L)^i). Com L = 0,31, a fração é 1 − 0,69^i:

| i | 1 | 2 | 3 | 4 | 5 | 6 | 10 |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| | 31 % | 52 % | 67 % | 77 % | **84 %** | 89 % | 98 % |

0,69^5 = 0,156, logo 84 %. Do 5.º para o 6.º ganham-se só 5 pontos: **depois de cinco, cada avaliador acrescenta pouco e custa o mesmo**. Avaliadores diferentes são **cegos a problemas diferentes**: se três entregam a mesma lista, falaram antes de escrever.""",
          [r"67 % é com três avaliadores.",
           r"A curva nunca chega a 100 %.",
           r"Não se soma: 5 × 31 % não faz sentido, os achados sobrepõem-se."],
          r"1 − 0,69^i: 31, 52, 67, 77, 84 %."),
        Q("I100", "nielsen", r"Um ecrã diz “Submeter”, o seguinte “Enviar”, o terceiro “Aplicar”, para a mesma ação. Que heurística quebra?",
          r"H4, consistência e normas",
          [r"H2, correspondência com o mundo real",
           r"H8, desenho estético e minimalista",
           r"H6, reconhecimento em vez de evocação"],
          r"""As **dez heurísticas de Nielsen**:

1. **visibilidade do estado** do sistema;
2. **correspondência com o mundo real** (a língua do utilizador);
3. **controlo e liberdade** (saída de emergência, desfazer);
4. **consistência e normas**;
5. **prevenção de erros**;
6. **reconhecimento em vez de evocação**;
7. **flexibilidade e eficiência** (aceleradores para peritos);
8. **estético e minimalista**;
9. **reconhecer, diagnosticar e recuperar de erros** (linguagem simples);
10. **ajuda e documentação**.

Três palavras diferentes para o mesmo: o utilizador pergunta-se se são o mesmo. É **H4**.""",
          [r"As palavras até são normais; o problema é variarem.",
           r"Não há excesso de informação; há incoerência.",
           r"Nada tem de ser lembrado; as palavras é que mudam."],
          r"H1 estado, H2 mundo real, H3 controlo, H4 consistência, H5 prevenção."),
        Q("I101", "nielsen", r"Um formulário pede o **código do aeroporto** (OPO) em vez de deixar escolher “Porto”. Que heurística?",
          r"H6, reconhecimento em vez de evocação",
          [r"H5, prevenção de erros",
           r"H7, flexibilidade e eficiência",
           r"H10, ajuda e documentação"],
          r"""Pedir um código obriga a **evocar** de memória; mostrar "Porto" para escolher deixa **reconhecer**. É a **H6**, a mesma ideia da Aula 10.

As restantes: **H6** reconhecimento, **H7** flexibilidade (atalhos, "50 vezes por dia"), **H8** minimalista (sem 3D, sombras, logótipos), **H9** erros em linguagem simples ("Erro 0x80004005" quebra; "1200 está acima do máximo de 180 m³/s" cumpre), **H10** ajuda curta e focada na tarefa.""",
          [r"Um seletor também previne erros, mas a falha descrita é ter de lembrar.",
           r"Não é sobre atalhos para peritos.",
           r"Não falta ajuda; falta mostrar as opções."],
          r"H6 reconhecer, H7 atalhos, H8 minimalista, H9 erros claros, H10 ajuda."),
        Q("I102", "sev", r"Sem desfazer depois de “Apagar tudo”: numa *app* de fotos é severidade 2; no COL, sem cancelar uma ordem com a comporta a mexer, é 4. Porquê a diferença?",
          r"mede o custo para o utilizador: a água não volta",
          [r"a heurística quebrada é outra em cada caso",
           r"o COL tem mais ecrãs, por isso a extensão é maior",
           r"os avaliadores do COL são mais exigentes"],
          r"""A heurística é **sim/não**: está ou não quebrada (aqui, **H3** nos dois). A **severidade** diz **quanto custa**, e decide o que se corrige primeiro. Nielsen combina **frequência**, **impacto** e **persistência**.

Severidade **0 a 4** (a mesma da Fase 1) e **extensão** **1** (um caso), **2** (vários sítios), **3** (generalizado). Nas fotos recupera-se de uma cópia (2); no COL a água largada não volta (4).""",
          [r"É a mesma, H3, nos dois casos.",
           r"A extensão é 1 nos dois: é um diálogo.",
           r"A diferença está nas consequências, não nos avaliadores."],
          r"severidade = frequência + impacto + persistência; extensão 1-3."),
        Q("I103", "linha", r"Um avaliador escreve: “Falta um botão de cancelar.” O que está mal?",
          r"é uma solução; escreve-se o problema e a heurística",
          [r"falta a severidade, que se dá logo ao escrever",
           r"é demasiado específico para uma heurística",
           r"devia juntar este e outros problemas numa linha"],
          r"""**Escreve o problema, não a solução.** "A ordem não se pode parar depois de confirmada, enquanto a comporta se mexe (H3)" é o problema; o botão é uma sugestão, que vai para uma coluna à parte, lida **no fim**.

**Um problema por linha**: "sem unidades e sem hora" são dois problemas.

Passos: **1, sozinho** (duas passagens, uma lista por avaliador, porquê, sem falar); **2, agregação** (juntar, severidade e extensão por consenso, ordenar). **Relatório no mesmo dia**: a lista e meia página com os 5 piores e o padrão; **sem redesenho e sem nota**. O grupo responde: **corrigido, adiado ou recusado com razão**.

Pontos cegos: **falsos alarmes**, nada sobre tempo e satisfação, **não é repetível**.""",
          [r"A severidade vem na agregação, por consenso.",
           r"Específico é bom; o problema é ser uma solução.",
           r"É o contrário: um problema por linha."],
          r"problema, não solução; um por linha; relatório no mesmo dia."),
        Q("I104", "he_col", r"As heurísticas do domínio do COL incluem C1 a C4. Porque é que “o painel deve ser claro” não serve como C4?",
          r"não é sim/não: precisa de interpretação",
          [r"porque repete a H1 de Nielsen palavra por palavra",
           r"porque as heurísticas do COL só falam de cores",
           r"porque C4 tem de ser escrita pelo professor"],
          r"""**Uma heurística é uma verificação sim/não sobre um ecrã**: um nome curto, um número, e está na lista antes da sessão. Uma que precisa de interpretação é **uma opinião**.

As do COL: **C1** comando e estado à parte; **C2** vermelho só para alarme, uma cor um significado; **C3** a parede lê-se a quatro metros; **C4** a do grupo.

Para salas de controlo, a **HMI de alto desempenho** (ISA-101): **cinzento no normal**, cor só para o anormal; sem 3D; **tendência e gama** ao lado de cada valor; alarmes com prioridades.""",
          [r"Não repete nada em concreto; o problema é ser vaga.",
           r"C1 e C3 não são de cores.",
           r"C4 é do grupo: a sua experiência com o briefing."],
          r"heurística = verificação sim/não; C1-C4; HMI cinzenta."),
        A("I105", "he_n", "P.26", ["(c)"],
          r"Numa equipa em que um avaliador encontra **25 %** dos problemas, que fração encontram **três**? E quantos são precisos para passar dos **75 %**?",
          r"1 − (1 − L)^i com L = 0,25."),
    ])

    # ═══════════════════════ 17 · Testes, experiências, KLM, Fitts ═══════════════════════
    cap("17-testes-modelos", "17 · A Fase 3: testar com pessoas, comparar e prever",
        r"Com o protótipo clicável, chegam finalmente utilizadores reais. A Aula 12 diz como os testar, como comparar dois desenhos e como prever sem ninguém.", [
        Q("I106", "teste", r"Num teste de usabilidade, o participante fica encravado e pergunta “onde é que envio isto?”. O facilitador...",
          r"não explica; pergunta “em que está a pensar?”",
          [r"explica onde está o botão, para o teste poder continuar",
           r"aponta para a zona certa sem dizer nada",
           r"pede a outro membro do grupo para mostrar"],
          r"""**Teste de usabilidade**: **utilizadores representativos** fazem **tarefas representativas** no protótipo, observados. **Ninguém ajuda e ninguém explica a interface.** Pensam **em voz alta**.

Se ficar encravado o tempo combinado (por exemplo 2 minutos), a missão regista-se **não completada** e só então se ajuda.

Papéis: **participante** (um de cada vez), **facilitador** (as mesmas palavras para todos), **observador** (um evento por linha, com hora), **cronometrista**.

**Usabilidade** (ISO 9241-11): **eficácia** (completou? erros), **eficiência** (tempo), **satisfação** (o SUS).""",
          [r"Explicar estraga a medida: o problema real desaparece.",
           r"Apontar também é ajudar.",
           r"Ninguém ajuda antes do tempo combinado."],
          r"ninguém ajuda; pensar em voz alta; eficácia, eficiência, satisfação."),
        Q("I107", "sucesso", r"Quando se escreve o **alvo** e o **pior aceitável** de cada missão?",
          r"antes do primeiro testador",
          [r"depois de ver os resultados do piloto",
           r"no relatório, com os tempos medidos",
           r"depois de cinco testadores, pela média"],
          r"""**Escrito antes**: depois do teste, qualquer resultado se defende como bom. Um alvo escrito antes deixa dizer que uma missão **falhou**. **Definido antes**: quando o relógio começa e para, o que conta como erro e como ajuda.

Exemplo: missão 1, completar sem ajuda: alvo 5 de 5, **pior aceitável 4 de 5**; SUS alvo 75, pior 68.

Antes do primeiro testador também: o **guião** (missões como **cenário**: uma situação e um objetivo nas palavras do utilizador, **sem nomear controlos**), o **consentimento** (o que se pede, quanto dura, compensação, **direito a parar**, anonimato, confidencialidade) e um **piloto**.""",
          [r"O piloto testa o guião; o alvo já tem de existir.",
           r"Escrito depois, qualquer resultado parece bom.",
           r"Fixar o alvo pelos resultados é andar ao contrário."],
          r"alvo e pior aceitável escritos antes."),
        Q("I108", "quantos", r"Quantos testadores para **encontrar problemas**, e quantos para **medir** um tempo médio?",
          r"cerca de 5 para problemas; cerca de 40 para medir",
          [r"cerca de 40 para problemas; cerca de 5 para medir",
           r"cerca de 5 para os dois: os resultados repetem-se",
           r"cerca de 15 numa só ronda, para os dois"],
          r"""**Para encontrar problemas: cinco** (a curva da Aula 11 vale para testadores: ~85 %). **Três rondas de cinco**, a corrigir entre elas, encontram mais do que uma ronda de quinze. **Para medir: cerca de quarenta** (margem de 15 %).

Com cinco pessoas escreve-se **"4 de 5"**, não "80 %". E usa-se a **mediana**: tempos 38, 47, 52 e 131 s dão média 67 s mas **mediana 49,5 ≈ 50 s**; um lento puxa a média 17 s para cima.""",
          [r"Está trocado.",
           r"Cinco não chegam para uma média com margem aceitável.",
           r"Três rondas de cinco encontram mais do que uma de quinze."],
          r"5 para problemas; ~40 para medir; “4 de 5”; mediana."),
        Q("I109", "sus", r"Um testador responde ao SUS: ímpares 4, 4, 4, 5, 4 e pares 2, 1, 2, 2, 2. Qual é o SUS?",
          r"80",
          [r"32",
           r"64",
           r"90"],
          r"""**SUS** (Brooke, 1996): dez afirmações de 1 a 5; **ímpares positivas, pares negativas**.

- Ímpares: resposta − 1 → 3 + 3 + 3 + 4 + 3 = **16**.
- Pares: 5 − resposta → 3 + 4 + 3 + 3 + 3 = **16**.
- Soma 32; **× 2,5 = 80**.

**Não é uma percentagem**: lê-se contra a **média, 68**; **80 ou mais** é dos 10 % melhores.""",
          [r"32 é a soma antes de multiplicar por 2,5.",
           r"64 resultaria de multiplicar por 2.",
           r"90 não sai destas respostas."],
          r"SUS: ímpares −1, pares 5−r, soma × 2,5; média 68."),
        Q("I110", "var", r"Para provar que os botões +10 são mais rápidos do que escrever o valor, faz-se uma experiência. Qual é a **variável dependente**?",
          r"o tempo para definir o caudal novo",
          [r"o desenho usado: escrever ou botões",
           r"o monitor, o rato e as instruções",
           r"o número de participantes"],
          r"""Um teste **encontra problemas**; para dizer que **um desenho é melhor** é preciso uma **experiência** (na web: **teste A/B**).

- **Variável independente**: o que se **muda** (escrever vs. botões); cada valor é uma **condição**.
- **Variável dependente**: o que se **mede** (o tempo).
- **Controladas**: o resto, igual (missão, monitor, rato).

**Confusão**: algo que muda junto com a VI (letra de 10 pt num menu e 14 pt no outro). **Muda-se uma coisa, mede-se uma coisa.**

**$H_0$**: não há efeito. **$H_1$**: há; **bicaudal** (diferem) ou **unicaudal** (B mais rápido, quando uma teoria prevê o sentido). Os dados **rejeitam** $H_0$; não a provam.""",
          [r"Essa é a independente: o que se muda.",
           r"Essas são as controladas.",
           r"O tamanho da amostra não é uma variável da hipótese."],
          r"VI muda, VD mede, controladas iguais; cuidado com confusões."),
        Q("I111", "desexp", r"Cada participante experimenta **os dois** desenhos. Que cuidado é obrigatório?",
          r"contrabalançar: metade começa por A, metade por B",
          [r"distribuir as pessoas ao acaso pelos dois grupos",
           r"usar o dobro dos participantes",
           r"medir só o segundo desenho de cada pessoa"],
          r"""- **Entre sujeitos**: cada pessoa usa **um** desenho. Nada passa de um para o outro, mas precisa do dobro das pessoas, **distribuídas ao acaso**.
- **Dentro dos sujeitos**: cada pessoa usa **os dois**. Metade das pessoas, cada uma comparada consigo; mas o segundo beneficia da prática. **Contrabalançar.**

**Validade interna**: a diferença vem do desenho e de mais nada. **Validade externa**: vale para operadores reais.

O **teste t**: t = 4,53, **gl = (9 − 1) + (12 − 1) = 19**, **p < 0,05** → rejeita-se $H_0$. **p não é a probabilidade de $H_0$ ser verdadeira**, e "significativo" **não diz o tamanho** do efeito.""",
          [r"Ao acaso é para entre sujeitos.",
           r"O dobro é o custo do entre sujeitos.",
           r"Deitava fora metade dos dados e não resolvia a ordem."],
          r"entre (ao acaso) vs. dentro (contrabalançar); gl = (nA−1)+(nB−1)."),
        Q("I112", "klm", r"No KLM, quanto demora escolher num **botão de opção**: apontar (P) e clicar (B)?",
          r"1,33 s: 1,10 + 0,23",
          [r"2,66 s: 1,10 + 0,23 + 1,10 + 0,23",
           r"1,63 s: 1,10 + 0,23 + 0,28 + 0,02",
           r"2,45 s: 1,35 + 1,10"],
          r"""O **KLM** (Card, Moran e Newell): uma tarefa é uma sequência de operadores.

| K tecla | B botão | H mão | P apontar | M pensar | R esperar |
|:-:|:-:|:-:|:-:|:-:|:-:|
| 0,28 | 0,23 | 0,36 | 1,10 | 1,35 | medido |

Escrever o método, dar operadores, **um M antes de cada decisão**, somar. Precisão de **10 a 20 %** para **experientes sem erros**.

Botões de opção: P + B = **1,33 s**; lista pendente: P + B + P + B = **2,66 s**, o dobro.

No COL: escrever 120 = M P B H KKK K = **4,16 s**; botões +10 (4 cliques) = M P BBBB = **3,37 s**. Os botões ganham **até 7 cliques**. **Não prevê** primeiro uso, erros, aprendizagem, satisfação.""",
          [r"2,66 s é a lista pendente.",
           r"Não há K num botão de opção.",
           r"2,45 s é M + P, o início dos botões +10."],
          r"K 0,28 B 0,23 H 0,36 P 1,10 M 1,35."),
        Q("I113", "fitts", r"Pela **lei de Fitts**, onde se põe o botão “Enviar”, usado em cada ordem?",
          r"grande e junto ao último campo preenchido",
          [r"pequeno e no canto oposto, para evitar cliques por engano",
           r"no meio do segundo monitor, para ficar à vista de todos",
           r"na parede, onde toda a sala o consegue ver"],
          r"""**Lei de Fitts**: MT = a + b · $\log_2(D/W + 1)$ (Shannon; a original era $\log_2(2D/W)$). O tempo **cresce com a distância** D e **diminui com o tamanho** W.

- **Maior e mais perto é mais rápido.**
- **Bordas e cantos param o ponteiro** (W efetivamente infinito).
- **No ponteiro, a distância é zero** (menu de contexto).
- **Táteis**: alvos de pelo menos **44 pt** (iOS) / **48 dp** (Android).

No COL: o "Enviar" ao lado do campo (D = 3 cm, W = 3 cm) = **1 bit**; no canto oposto = **5 bits**. **Frequente e seguro → perto e grande**; **raro e perigoso → longe, pequeno, com confirmação** (H5). A parede **lê-se, nunca se aponta**.

Outras leis: **Miller** (7 ± 2), **posição serial** (primeiro e último), **Von Restorff** (o diferente lembra-se).""",
          [r"Isso é para o raro e perigoso, não para o frequente.",
           r"Longe do campo aumenta D e o tempo, em cada ordem.",
           r"A parede não se aponta; lê-se a 4 m."],
          r"Fitts: perto e grande para o frequente; longe e guardado para o perigoso."),
        Q("I114", "metodo", r"Queres escolher entre duas disposições de uma ordem de rotina **antes de construir** qualquer uma. Que método?",
          r"um modelo preditivo: KLM ou lei de Fitts",
          [r"um teste de usabilidade com cinco pessoas",
           r"uma avaliação heurística com três avaliadores",
           r"um Wizard of Oz com um feiticeiro escondido"],
          r"""| | Walkthrough | Heurística | Teste | Preditivo |
|:--|:--|:--|:--|:--|
| Quem | colegas como persona | 3-5 com lista | utilizadores reais | um desenhador |
| Precisa | esboços | *wireframes* | clicável | desenho + passos |
| Custo | uma hora | uma manhã | caro | minutos |
| Encontra | sequência, *feedback* | regras quebradas | o que fazem | tempo do perito |
| Falha | tarefas não escolhidas | falsos alarmes | o que 5 não tentaram | erros, aprendizagem |

O ***Wizard of Oz* não é um método de avaliação**: é uma técnica de prototipagem.""",
          [r"Um teste precisa de um protótipo clicável já construído.",
           r"A heurística encontra regras quebradas, não qual é mais rápido.",
           r"O Wizard of Oz é prototipagem, não avaliação."],
          r"preditivo = escolher antes de construir; WoZ não avalia."),
        A("I115", "sus", "P.27", ["(c)"],
          r"Pontua o SUS deste testador: 1→3, 2→3, 3→4, 4→2, 5→3, 6→3, 7→4, 8→3, 9→3, 10→2. Como o lês?",
          r"ímpares −1, pares 5−r, soma × 2,5; comparar com 68."),
        A("I116", "klm", "P.29", ["(a)"],
          r"Com o KLM, compara A (escrever o valor) e B (botões de +10) para uma ordem de **80 para 170 m³/s**. O mesmo desenho continua a ser o mais rápido?",
          r"somar operadores; botões: 2,45 + 0,23·n."),
        A("I117", "t", "P.28", ["(c)"],
          r"10 testadores no desenho A e 14 no B, entre sujeitos. Quantos **graus de liberdade**? Sai $p = 0{,}03$: o que podes e o que não podes concluir?",
          r"gl = (nA − 1) + (nB − 1); p não é a probabilidade de $H_0$."),
    ])

    # ═══════════════════════ 18 · Ágil, Spotify, patentes ═══════════════════════
    cap("18-agil-spotify-patentes", "18 · O processo no mundo real: ágil, Spotify e patentes",
        r"Última aula. Como trabalham as equipas reais, como uma empresa constrói produtos, e o que não se pode copiar.", [
        Q("I118", "scrum", r"Qual é a diferença essencial entre **cascata** e **ágil**?",
          r"cascata: cada fase uma vez; ágil: ciclos curtos avaliados",
          [r"na cascata não há testes; no ágil testa-se só no fim de cada ano",
           r"na cascata há utilizadores desde o início; no ágil só no fim",
           r"na cascata trabalha-se em equipa; no ágil cada um trabalha sozinho"],
          r"""- **Cascata**: requisitos → desenho → construção → teste → entrega, **cada fase uma vez**. Serve problemas simples e bem percebidos; **um problema encontrado tarde custa caro**.
- **Ágil**: **ciclos curtos**, cada um acaba com **uma versão que funciona** e é avaliada; o plano muda com o que se aprende. Serve problemas complexos e arriscados.

A escolha decide **quando os utilizadores veem o produto pela primeira vez**.

O ciclo real verga a cinco **restrições**: prazos, orçamento, acesso a utilizadores, **envolvimento tardio dos programadores**, o valor dado à IPM.""",
          [r"A cascata testa (uma vez, no fim); o ágil avalia em cada ciclo.",
           r"É ao contrário: no ágil os utilizadores veem versões cedo.",
           r"Os dois trabalham em equipa; a diferença é o ritmo."],
          r"cascata: uma vez, erros tardios caros; ágil: ciclos curtos avaliados."),
        Q("I119", "scrum", r"No Scrum, quem **ordena o *product backlog***?",
          r"o *Product Owner*",
          [r"o *Scrum Master*",
           r"os *Developers*",
           r"os *stakeholders*"],
          r"""**Scrum**: inspecionar e adaptar; resultados reais antes de especulação; ***sprints*** de **um mês no máximo**; sempre entregável; ***review*** no fim.

Três papéis:

- ***Product Owner***: a visão e a autoridade; **ordena o backlog** (nas aulas: o professor);
- ***Scrum Master***: facilita, **remove obstáculos** (o líder da equipa);
- ***Developers***: organizam o trabalho (10 pessoas ou menos).

O ciclo: *product backlog* → *sprint planning* (tira-se **do topo**) → *sprint* com ***Daily Scrum*** (feito, a fazer, obstáculos) → **incremento** → ***review*** e **retrospetiva**.""",
          [r"O Scrum Master remove obstáculos.",
           r"Os Developers tiram do topo do backlog; não o ordenam.",
           r"Alimentam o backlog, mas quem o ordena é o PO."],
          r"PO ordena o backlog; SM remove obstáculos; Daily: feito, a fazer, obstáculos."),
        Q("I120", "spotify", r"O modelo **freemium** do Spotify funciona com três condições. Qual destas **não** é uma delas?",
          r"a maioria dos utilizadores acabar por pagar",
          [r"uma base grande de utilizadores grátis",
           r"um custo baixo por cada utilizador a mais",
           r"um valor que cresce com o tempo de uso"],
          r"""**Freemium** = **a maioria usa de graça e uma minoria paga** (cerca de 39 % pagam e dão ~90 % da receita). Difere de um produto pago com amostra grátis, onde a maioria deve pagar.

Três condições: (1) **base grande de grátis**; (2) **custo baixo por mais um**; (3) **valor que cresce** (as tuas *playlists* de anos).

O **paradoxo**: só se quer lançar o que as pessoas gostam, mas não se sabe antes de lançar. Organização: ***squad*** (pequena *start-up*), ***tribe***, ***chapter***, ***guild***. Filosofia: protótipos cedo e baratos; **"lança-se na qualidade, não na data"**; afinar sem parar.""",
          [r"É a primeira condição.",
           r"É a segunda condição.",
           r"É a terceira condição."],
          r"freemium: base grande, custo marginal baixo, valor que cresce."),
        Q("I121", "fases_sp", r"Nas fases *Think it*, *Build it*, *Ship it*, *Tweak it*, porque é que ***Build it*** deve ser curta?",
          r"é a que mais custa e menos ensina",
          [r"é a que tem mais risco de o produto falhar",
           r"é a única feita sem nenhum protótipo",
           r"é onde o produto passa a maior parte da vida"],
          r"""- ***Think it***: um *squad* pequeno escreve a **narrativa** e as **métricas**, prototipa barato. Custo baixo; o risco cai.
- ***Build it***: o **MVP**, "adorável e limitado". **Custo máximo, risco igual**: por isso é **curta**.
- ***Ship it***: para uma **pequena percentagem** dos utilizadores; testes **A/B**; depois 100 %.
- ***Tweak it***: medir e melhorar; **a maior parte da vida** do produto. Mas as pequenas mudanças sobem a um **máximo local**: para ir mais alto, **reimaginar** e voltar a *Think it*.

É o ciclo de sempre, cada fase batizada pelo risco que tira.""",
          [r"O risco caiu em Think it; em Build it fica igual.",
           r"Think it já usou protótipos; o MVP é construído a sério.",
           r"Isso é Tweak it."],
          r"Build it: custo máximo, nada novo aprendido → curta."),
        Q("I122", "patentes", r"“Deslizar para desbloquear” e o **contorno da bolha de mensagem** da Apple: que tipo de patente é cada um?",
          r"utilidade (como funciona) e desenho (como parece)",
          [r"desenho (como parece) e utilidade (como funciona)",
           r"as duas de utilidade, por serem funções do telemóvel",
           r"as duas de desenho, por serem elementos visuais"],
          r"""| | Desenho | Utilidade |
|:--|:--|:--|
| Protege | **como parece** | **como funciona** |
| Dura | **15 anos da concessão** | **20 anos do pedido** |
| Taxas depois | nenhuma | manutenção |

Deslizar para desbloquear é um **método** → **utilidade**. A bolha é um **contorno** → **desenho**.

**Como ler**: **linhas cheias** = reivindicado; **tracejadas** = só contexto. Não se patenteia o **puramente funcional** nem **só uma cor**. **Antes de pegar num padrão, veem-se duas datas** (Netflix: 2018 + 15 = 2033).

**Na UE**: desenho registado até **25 anos** (5 em 5); desde 2025, **GUIs e animações** são produtos; **software "enquanto tal" não se patenteia**.""",
          [r"Está trocado: o deslizar é um método; a bolha é uma forma.",
           r"A bolha não é uma função: é o aspeto de um elemento.",
           r"O deslizar é um modo de funcionar, não um aspeto."],
          r"desenho = aspeto, 15 anos da concessão; utilidade = função, 20 anos do pedido."),
        A("I123", "patentes", "P.34", ["(b)"],
          r"Uma patente de **desenho** concedida em março de 2019 (pedida depois de maio de 2015): até quando está em vigor? E uma patente de **utilidade** pedida em 2012 e concedida em 2015?",
          r"desenho: concessão + 15; utilidade: pedido + 20."),
    ])
