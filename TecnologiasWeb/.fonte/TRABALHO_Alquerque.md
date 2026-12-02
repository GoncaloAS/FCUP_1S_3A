# Trabalho Prático — Alquerque

<!-- Fonte: https://www.dcc.fc.up.pt/~zp/SeWenta/TW-26-27/ → Práticas → Trabalho
     (regras/, entrega1/, envio, faq, grupos, apresenta) + Geral → Avaliação.
     Lido a 8 out 2026; 2ª entrega (§4) a 2 dez 2026. Este ano o jogo é o Alquerque; o Tâb era o de 2025/26. -->

```{=latex}
\newcommand{\alq}[1]{\begin{tikzpicture}[scale=0.5,baseline=(current bounding box.center)]
  \foreach \i in {0,...,4}{\draw[gray!60] (0,\i)--(4,\i); \draw[gray!60] (\i,0)--(\i,4);}
  \draw[gray!60] (0,0)--(4,4) (0,4)--(4,0) (0,2)--(2,4)--(4,2)--(2,0)--cycle;
  #1\end{tikzpicture}}
\newcommand{\pB}[2]{\fill[blue!65!black] ({#2},{4-#1}) circle (0.3);}
\newcommand{\pR}[2]{\fill[red!75!black] ({#2},{4-#1}) circle (0.3);}
\newcommand{\pS}[2]{\draw[orange,line width=1.4pt] ({#2},{4-#1}) circle (0.36);}
\newcommand{\pA}[4]{\draw[->,>=stealth,orange!90!black,line width=1pt,shorten >=5pt,shorten <=5pt] ({#2},{4-#1})--({#4},{4-#3});}
\newcommand{\coords}{\foreach \i in {0,...,4}{\node[font=\tiny,gray] at (-0.75,{4-\i}) {\i}; \node[font=\tiny,gray] at (\i,4.75) {\i};}}
```

## Em 30 segundos

- **O quê:** uma versão web do jogo de tabuleiro **Alquerque**, feita à mão
  (HTML + CSS + JavaScript, **sem frameworks**), em grupos de até 3.
- **Duas entregas** (o site fala em três "fases"; a 2ª e a 3ª são entregues
  juntas):

| Entrega | O que se faz | Prazo | Vale |
|---|---|---|--:|
| **1ª** | Cliente: página única, jogo **contra o computador** (IA) | **sex 30 out 2026** (tolerância seg 2 nov, 10:00) | 3 val. |
| **2ª** (fases 2+3) | Jogo entre 2 pessoas via servidor + **servidor próprio em Node.js** | **sex 11 dez 2026** (tolerância seg 14 dez, 10:00) | 5 val. |

- **Frequência:** precisas de pelo menos 1 entrega com ≥ 25% da cotação.
- Depois de cada entrega há uma **apresentação/discussão** (ver §5).
- **Agora** está em curso a 2ª entrega: a especificação completa está na
  §4 (pedidos, respostas, exemplos, servidor Node, submissão).

## 1. Regras do Alquerque

*(Há variantes do jogo — no trabalho contam só estas.)*

### Tabuleiro, peças e posição inicial

- Grelha de **5 × 5 = 25 posições** (as interseções das linhas). Os
  caminhos válidos são as linhas horizontais, verticais e **diagonais**
  desenhadas.
- Nem todas as posições têm diagonais: só as posições com
  `linha % 2 == coluna % 2` (os cantos, o centro, ...). Nas outras só se
  anda na horizontal e na vertical.
- Cada jogador tem **12 peças** da sua cor (ex.: azul e vermelho). As duas
  filas do seu lado são suas; na fila do meio fica com as **2 posições à
  sua direita**; o **centro começa vazio** (é a única posição vazia).

Convenção usada neste documento (é a mesma do código do site,
`Position(row, column)`): linha 0 em cima, coluna 0 à esquerda; as **azuis**
começam em baixo e avançam **para cima**, as **vermelhas** o contrário.

```{=latex}
\begin{center}
\alq{\coords
 \foreach \c in {0,...,4}{\pR{0}{\c}\pR{1}{\c}\pB{3}{\c}\pB{4}{\c}}
 \pR{2}{0}\pR{2}{1}\pB{2}{3}\pB{2}{4}}
\qquad
\begin{minipage}[c]{0.5\linewidth}\small
Posição inicial.\\[2pt]
As azuis ficam com as colunas 3–4 da fila do meio (à direita de quem
joga de baixo); as vermelhas, que veem o tabuleiro rodado, ficam com as
colunas 0–1, que também são a direita delas. O tabuleiro é simétrico.
\end{minipage}
\end{center}
```

### Movimento simples (sem captura)

- Os jogadores alternam; em cada vez fazem **um movimento ou uma captura**.
- Um movimento leva uma peça para uma posição **adjacente e vazia**, desde
  que haja uma linha a ligá-las e a peça **não recue** em direção à sua
  fila inicial (para o lado pode).
- Na **última fila** (a do adversário) a peça só se pode mover na
  **horizontal**.

```{=latex}
\begin{center}
\begin{tabular}{ccc}
\alq{\pB{4}{1}\pS{4}{0}\pS{4}{2}\pS{3}{1}} &
\alq{\pB{2}{2}\pS{2}{1}\pS{1}{1}\pS{1}{2}\pS{1}{3}\pS{2}{3}} &
\alq{\pB{0}{3}\pS{0}{2}\pS{0}{4}} \\[2pt]
\footnotesize sem diagonais: lado ou frente &
\footnotesize centro: 5 destinos (não recua) &
\footnotesize última fila: só horizontal
\end{tabular}
\end{center}
```

### Capturar

- Captura-se **saltando por cima** de uma peça adversária adjacente para a
  posição vazia logo a seguir, na mesma linha. A peça saltada sai do
  tabuleiro.
- Ao contrário do movimento, **a captura pode ser para trás** (e uma peça
  na última fila pode capturar para o lado ou para trás).
- **Se houver captura possível, é obrigatório capturar** — quem não
  capturar arrisca o *sopro* (abaixo).

```{=latex}
\begin{center}
\begin{tabular}{ccc}
\alq{\pB{4}{1}\pR{3}{1}\pS{2}{1}\pA{4}{1}{2}{1}} &
\alq{\pB{3}{1}\pR{2}{2}\pS{1}{3}\pA{3}{1}{1}{3}} &
\alq{\pB{0}{3}\pR{1}{3}\pS{2}{3}\pA{0}{3}{2}{3}} \\[2pt]
\footnotesize em frente & \footnotesize na diagonal & \footnotesize para trás
\end{tabular}
\end{center}
```

### Capturas múltiplas

- Depois de capturar, a mesma peça pode continuar a capturar **no mesmo
  turno**, mudando de direção em cada salto, mas **sem passar duas vezes
  pela mesma posição** nem saltar duas vezes a mesma peça.
- Se houver vários percursos, escolhe-se **qualquer um** (não tem de ser o
  que captura mais). Mas no percurso escolhido é obrigatório continuar a
  capturar enquanto der.

```{=latex}
\begin{center}
\begin{tabular}{ccc}
\alq{\pB{4}{1}\pR{3}{1}\pR{1}{1}\pR{4}{2}\pR{1}{3}\pR{3}{3}\pS{2}{1}\pS{0}{1}\pA{4}{1}{2}{1}\pA{2}{1}{0}{1}} &
\alq{\pB{2}{0}\pR{1}{0}\pR{1}{1}\pS{0}{0}\pS{2}{2}\pA{2}{0}{0}{0}\pA{0}{0}{2}{2}} &
\alq{\pB{2}{0}\pR{1}{1}\pR{1}{3}\pR{3}{1}\pR{3}{3}\pS{0}{2}\pS{2}{4}\pS{4}{2}\pA{2}{0}{0}{2}\pA{0}{2}{2}{4}\pA{2}{4}{4}{2}} \\[2pt]
\footnotesize 2 capturas & \footnotesize a 2.ª é para trás &
\footnotesize 3 capturas; a 4.ª voltaria a (2,0)
\end{tabular}
\end{center}
```

### Regra do sopro (penalização)

- Se o adversário **podia ter capturado e não o fez** — moveu essa ou
  outra peça, ou fez só uma captura simples quando podia fazer uma
  múltipla — tu **podes** "soprar" (retirar definitivamente) **uma** peça
  dele: a que devia ter capturado.
- O sopro é opcional e faz-se **no início da tua jogada**, antes de mover
  ou capturar. Mesmo que várias peças pudessem ter capturado, só se sopra
  **uma**.

### Fim do jogo

- **Perde** quem, na sua vez, **não tem peças** ou **não tem nenhuma
  jogada válida** (nem movimento nem captura).
- **Empate** por **acordo mútuo**, por exemplo quando já não pode haver
  capturas (as peças já se cruzaram e não podem recuar) ou quando já não há
  capturas há muitas jogadas. Daí o comando "propor/aceitar empate".

## 2. 1ª entrega — o cliente (só contra o computador)

### Requisitos técnicos

- **Aplicação de página única** (*single-page application*): tudo numa só
  página `index.html`, sem carregar outras páginas HTML.
- CSS em **um ou mais ficheiros `.css`** próprios; JavaScript num ficheiro
  `.js` próprio.
- HTML e CSS **têm de passar no validador** do W3C; erros de CSS são
  penalizados. Se o validador rejeitar uma *feature* de CSS, não a uses.
- **Sem frameworks** de JS nem de CSS.

### As áreas da página

Não têm de estar todas visíveis ao mesmo tempo; algumas podem ser painéis
que se sobrepõem temporariamente aos outros.

| Área | O que tem de fazer |
|---|---|
| **Logotipo** | Nome do jogo em destaque ("Alquerque" ou um nome vosso), em texto formatado ou imagem. |
| **Configuração** | Escolher: contra o computador ou contra outro jogador (na 1ª entrega **só se implementa contra o computador**); quem joga primeiro; nível da IA. |
| **Comandos** | Ver instruções; iniciar jogo com a configuração atual; **propor/aceitar empate**; **desistir** (vitória para o adversário); ver classificações. |
| **Identificação** | Login (identificador + senha) e, depois de autenticado, mostrar o nome e permitir sair. Na 1ª entrega **não autentica nada**, mas a área tem de existir e estar formatada. |
| **Tabuleiro** | A área principal (ver abaixo). |
| **Instruções** | As regras do jogo (§1) e como jogar nesta aplicação. Pode ser um painel sobreposto, com um comando para abrir e outro para fechar. |
| **Classificações** | Tabela com os melhores resultados; na 1ª entrega, só dos jogos contra a IA. O conteúdo é livre desde que faça sentido (ex.: vitórias e derrotas por nível). Também pode ser um painel sobreposto. |
| **Mensagens** | É a tua vez; jogada inválida; fim do jogo e quem ganhou; o adversário propôs empate; desististe e perdeste. |

### Tabuleiro

1. **Fase 1:** escrever o tabuleiro à mão em HTML (contentores para as
   linhas e as peças), com o posicionamento e o aspeto em CSS.
2. **Fase 2:** gerar o tabuleiro **a partir de JavaScript**, através da DOM e
   da sintaxe JS do CSS (`elem.style...`, `classList`).
3. Começa pela **estrutura de dados** que representa o tabuleiro (ex.: uma
   matriz 5 × 5 com `'Blue'`, `'Red'` ou `null`, como no código do site). Os
   métodos que desenham o tabuleiro e tratam os cliques trabalham sobre
   esses dados; na 2ª entrega serão estes os dados trocados com o servidor.
4. É **valorizada uma abordagem orientada a objetos** (ex.: classes
   `Board`, `Position`, `Game`).

**Modos de interação.** O mesmo clique faz coisas diferentes consoante o
momento, por isso é preciso guardar o estado da interação em variáveis:

| Clique | Significado |
|---|---|
| 1.º clique numa peça **do adversário** | essa peça é **soprada** (se o sopro for possível) |
| 1.º clique numa peça **tua** | escolhes a peça a jogar |
| clique seguinte numa posição **adjacente** válida | a peça move-se logo |
| clique seguinte numa posição com uma peça adversária **pelo meio** | é uma captura; como pode ser múltipla, continuas a clicar nos destinos e **voltas a clicar** para terminar a jogada |

O utilizador tem de saber sempre em que modo está, através do cursor e/ou
de mensagens.

### IA (obrigatória)

As jogadas do computador são calculadas **no cliente**. Podes usar uma
destas abordagens ou combiná-las:

- **aleatória:** gerar todas as jogadas válidas e escolher uma ao calhas;
- **gulosa:** preferir as jogadas que capturam;
- **níveis de dificuldade:** em cada jogada sortear qual das duas usar, com
  mais probabilidade de usar a gulosa nos níveis mais altos;
- **opcional:** [Minimax](https://pt.wikipedia.org/wiki/Minimax), com o
  nível a determinar a profundidade da procura.

Repara que, para qualquer uma delas, precisas de uma função que **gera
todas as jogadas válidas** de um jogador, incluindo as capturas múltiplas,
a obrigação de capturar e o sopro. Essa função é também a que valida as
jogadas do humano e deteta o fim do jogo, por isso é o núcleo do trabalho.

### Plano semanal sugerido pelo professor (folhas das práticas)

1. **Estrutura da interface:** ficheiros HTML + CSS + JS; definir em HTML e
   posicionar em CSS as áreas fixas (autenticação, jogo) e as temporárias
   (regras, pontuação); pôr conteúdo de exemplo (peças, tabela, texto das
   regras e os formulários de autenticação, configuração e comandos);
   formatar com CSS.
2. **Peças e tabuleiro:** primeiro em HTML e CSS estáticos, depois gerados
   pela DOM, e por fim a interação em JavaScript.
3. **Interação e jogo:** controlo do jogo, jogador humano, IA e níveis de
   dificuldade.

As aulas práticas **não chegam** para acabar cada folha, por isso é preciso
trabalhar também fora delas.

### O que no site ainda é do jogo do ano passado (ignorar)

O enunciado foi adaptado do Tâb e ficaram restos que não se aplicam ao
Alquerque:

- a página **"Dado de paus"** está listada nas áreas da 1ª entrega, mas o
  Alquerque **não tem dado**, por isso essa área não deve ser precisa;
- a página do Tabuleiro fala em "pilhas" e em "remover a peça e as que
  estão acima", o que também não é deste jogo;
- a FAQ diz que deve haver um **seletor de tamanhos de tabuleiro**, mas o
  tabuleiro do Alquerque é fixo em 5 × 5 (a opção de tamanho está
  comentada na página da Configuração).

Na dúvida, confirma no Slack ou com o professor. Se a área do dado for
mesmo pedida, isso é dito lá.

## 3. Como submeter

- Submete-se **online** um **ZIP**, por qualquer elemento do grupo. Podes
  submeter várias vezes e só conta a última.
- O ZIP tem `index.html` **na raiz** (sem pasta por cima) e um ou mais
  `.css` e `.js`:

```bash
cd $PASTA_TRABALHO
zip trabalho.zip index.html *.{css,js}
```

- Submete-se em <https://mooshak.dcc.fc.up.pt/~tw/cgi-bin/execute?login>,
  com as credenciais LDAP do LabCC. Se o ZIP estiver bem, aparece
  **Accepted**; se aparecer **Compile Time Error**, clica na mensagem para
  ver a causa.

## 4. 2ª entrega — especificação completa

<!-- Fonte: site da cadeira → Práticas → Trabalho → Segunda fase (pedidos/,
     respostas/, exemplos/, valorizacoes/) e Terceira fase (+ servidor/).
     Lido a 2 dez 2026 (páginas atualizadas a 12, 13 e 26 nov). -->

A 2ª entrega junta **duas fases** do site, entregues no mesmo ZIP até
**sex 11 dez 2026** (tolerância seg 14 dez, 10:00), 5 valores:

| Fase | O quê | Onde corre |
|---|---|---|
| **2** | O **cliente** (o jogo da 1ª entrega) passa a jogar **contra outra pessoa**, noutro computador, através do servidor do professor | navegador + servidor do professor (§4.1) |
| **3** | Um **servidor próprio em Node.js** que faz o mesmo que o do professor e o substitui | `twserver`, porta `81XX` do grupo |

Primeiro faz-se o cliente contra o servidor do professor (fase 2); depois
escreve-se o servidor Node (fase 3) e muda-se o cliente para ele.

### 4.1 Fase 2 — o servidor do professor

- URL base: `http://twserver.alunos.dcc.fc.up.pt/` (porta 80). Fora da
  **Eduroam** também responde em `http://twserver.alunos.dcc.fc.up.pt:8008/`.
- Cada **função** é um caminho: `.../register`, `.../join`, `.../update`...
- Todas as funções, **exceto `update`**, são `POST` com `fetch` (ou
  `XMLHttpRequest`) e mandam no corpo um **objeto JSON** com as
  propriedades dessa função.
- O `update` é o único `GET`: é um ***Server-Sent Events*** (`EventSource`),
  com os argumentos na *query string* em *urlencoded*.
- Todas as respostas são **objetos JSON**. Se o código HTTP não for 200,
  a resposta traz `{"error": "mensagem"}`. Sucesso sem dados é `{}`.

**Propriedades (argumentos) dos pedidos.**

| Propriedade | Tipo | O que é |
|---|---|---|
| `group` | inteiro positivo | n.º do grupo (o da 1ª entrega). Evita emparelhar com jogos de outros grupos enquanto se testa; cada grupo tem também a sua tabela classificativa |
| `nick` | *string* | identificador do jogador |
| `password` | *string* | senha do jogador; vai com o `nick` sempre que é preciso autenticar |
| `game` | *string* | identificador do jogo (um *hash*), devolvido pelo `join` |
| `position` | objeto `{row, column}` | uma casa do tabuleiro, inteiros com `0 ≤ row < 5` e `0 ≤ column < 5` |

**As funções.**

| Função | Método | Envia | Responde (se correr bem) | Faz |
|---|---|---|---|---|
| `register` | POST | `nick`, `password` | `{}` | regista o jogador com essa senha |
| `join` | POST | `group`, `nick`, `password` | `{"game": "..."}` | emparelha 2 jogadores para um jogo |
| `leave` | POST | `nick`, `password`, `game` | `{}` | desiste do jogo (ou da espera) |
| `draw` | POST | `nick`, `password`, `game` | `{}` | propõe / aceita o empate |
| `notify` | POST | `nick`, `password`, `game`, `position` | `{}` | indica uma casa que faz parte da jogada |
| `update` | GET (SSE) | `nick`, `game` (na URL) | eventos com o estado do jogo | recebe as alterações do jogo |
| `ranking` | POST | `group` | `{"ranking": [...]}` | tabela classificativa do grupo |

#### `register`

- Regista o `nick` com a `password`. Se o `nick` já existe com **outra**
  senha, dá erro; com a **mesma** senha, sucede.
- Por isso serve também de **login**: chama-se ao iniciar sessão para
  confirmar a senha.
- Erros: propriedades em falta ou que não são *strings*; `nick` registado
  com outra senha (`"User registered with a different password"`).

#### `join`

- Se já há um jogador **do mesmo grupo** à espera, emparelha logo. Senão,
  o jogador fica registado à espera de adversário.
- Retorna **logo** nos dois casos, com o `game`. O emparelhamento chega
  depois, pelo `update`.
- Logo a seguir ao `join`, o cliente abre o `update` desse jogo.
- Erros: propriedade em falta, valores inválidos, `nick`/`password` que
  não correspondem a um jogador registado.

#### `leave`

- Durante a **espera** por adversário: cancela, sem consequências (o
  `update` recebe `{"winner": null}`).
- Com o jogo **a decorrer**: o adversário **ganha**.
- **Timeout de 2 minutos**: se o jogador com a vez não joga em 2 min, o
  servidor faz um `leave` automático por ele (o adversário ganha).
- Erros: propriedade em falta, autenticação falhada, `game` inválido.

#### `draw`

- Propõe o empate. Pode ser feito **a qualquer momento**, mesmo **fora da
  vez**.
- Retorna logo; os dois jogadores recebem `acceptedDraw` pelo `update`.
- Quando os **dois** fizeram `draw`, o jogo acaba empatado
  (`"winner": null`). Aceitar o empate é fazer também `draw`.
- Erros: propriedade em falta, valores inválidos, autenticação falhada.

#### `notify`

Uma jogada **não** é um só pedido: cada clique numa casa é um `notify`
com essa `position`, por esta ordem:

1. *(opcional)* a peça do adversário a **soprar**;
2. a peça do jogador a **mover**;
3. a casa livre para onde vai. Num **movimento simples**, a jogada acaba
   aqui;
4. *(capturas múltiplas)* outra casa livre, para cada salto seguinte;
5. a **repetição** da última casa, para **terminar** uma captura.

- Clicar outra vez na peça já selecionada **anula** a seleção (volta-se a
  escolher a peça).
- Cada `notify` retorna logo `{}`; o resultado chega aos dois pelo
  `update`.
- Erros: propriedade em falta, valores inválidos, autenticação falhada,
  **fora da vez**, jogada contra as regras.
- Mensagens de exemplo: `"not your turn to play"`,
  `"position is missing column"`, `"row position is negative"`,
  `"final position already occupied"`.

#### `update` (Server-Sent Events)

```js
const url = base + "update?nick=" + encodeURIComponent(nick)
                 + "&game=" + encodeURIComponent(game);
const fonte = new EventSource(url);
fonte.onmessage = (e) => { const dados = JSON.parse(e.data); /* atualizar o jogo */ };
// no fim de CADA jogo (winner recebido, leave, empate):
fonte.close();
```

- Argumentos: `nick` e `game`, em *urlencoded* na URL.
- Erro se o `game` for inválido (`"Invalid game reference"`).
- O `EventSource` **tem de ser fechado no fim de cada jogo**.

**Propriedades das mensagens do `update`** (cada mensagem traz só algumas):

| Propriedade | Tipo | Significado |
|---|---|---|
| `pieces` | *array* 5×5 | o tabuleiro: cada casa é `"Blue"`, `"Red"` ou `null` (vazia) |
| `initial` | *string* | `nick` do jogador inicial. As peças dele começam nas **últimas** linhas: a sua fila de partida é a **linha 4**; a do adversário é a **linha 0** |
| `players` | objeto | `{"nick1": "Blue", "nick2": "Red"}`: a cor de cada jogador |
| `turn` | *string* | `nick` de quem tem a vez; só se aceitam jogadas dele |
| `position` | `{row, column}` | a última casa que participou numa jogada |
| `selected` | *array* de posições | casas envolvidas na última alteração, para destacar: a de partida, a de chegada e, nas capturas múltiplas, as intermédias. `[]` quando a jogada acaba ou a seleção é anulada |
| `acceptedDraw` | *array* de *nicks* | quem já aceitou o empate; com os dois, acaba empatado |
| `winner` | *string* ou `null` | quem ganhou. `null`: sem vencedor (saiu durante a espera, ou empate aceite pelos dois) |

O tabuleiro inicial, com o jogador inicial a azul (a casa do meio, `[2][2]`,
fica vazia):

```
[ ["Red", "Red", "Red", "Red", "Red"],
  ["Red", "Red", "Red", "Red", "Red"],
  ["Red", "Red", null, "Blue", "Blue"],
  ["Blue","Blue","Blue","Blue","Blue"],
  ["Blue","Blue","Blue","Blue","Blue"] ]
```

#### `ranking`

- Envia `{"group": 99}`; recebe no máximo **10** jogadores desse grupo,
  por ordem **decrescente de vitórias**:
  `{"ranking": [{"nick": "jpleal", "victories": 2, "games": 2}, ...]}`.
- Erros: grupo em falta (`"Undefined group"`) ou inválido
  (`"Invalid group '3 of us'"`).

### 4.2 Sequências de exemplo (do site)

**Registo e início** (pedido → resposta):

1. `register` `{"nick":"zp","password":"secret"}` → `{}`.
2. `register` `{"nick":"zp","password":"just checking"}` →
   `{"error":"User registered with a different password"}`.
3. `join` `{"group":99,"nick":"zp","password":"secret"}` →
   `{"game":"fa93b40..."}`; `zp` fica à espera.
4. `zp` abre `update?nick=zp&game=fa93b40...` e espera.
5. `join` `{"group":99,"nick":"jpleal","password":"another"}` →
   `{"game":"fa93b40..."}`: o mesmo jogo, emparelhado.
6. Os dois recebem pelo `update`:

```
{"pieces": [...], "initial": "zp", "turn": "zp",
 "players": {"zp": "Blue", "jpleal": "Red"}}
```

**Movimento simples** (vez de `zp`):

| `notify` com | `update` aos dois |
|---|---|
| `{row:3, column:2}` (peça) | `position` (3,2), `selected` [(3,2)], `turn` "zp" (mantém a vez) |
| `{row:2, column:2}` (destino) | `position` (2,2), `selected` [(3,2),(2,2)], `turn` "jpleal" (muda a vez) |

**Captura**: depois de selecionar a peça e saltar, a vez **mantém-se**
(pode haver captura múltipla). Repetir a casa final termina:
`selected: []` e a vez muda. Um destino ocupado dá
`"final position already occupied"`.

**Soprar + captura múltipla**: `notify` na peça do adversário (sopro) →
na peça a mover → 1.º salto → 2.º salto → **repetir** a última casa. Só
neste último o tabuleiro muda e a vez passa ao adversário.

**Fim do jogo**: o `update` traz `winner` (por captura da última peça,
`leave`, *timeout* de 2 min, ou `null` por empate). Fecha-se sempre o
`EventSource`.

### 4.3 Fase 2 — o que fazer no cliente

- Área de **identificação**: `nick` + senha → `register`; mostrar o `nick`
  e permitir terminar sessão.
- **Configuração**: escolher jogar contra o computador (1ª entrega) ou
  contra outro jogador (servidor).
- **Comandos**: iniciar (`join` + abrir `update`), desistir (`leave`),
  propor/aceitar empate (`draw`), ver classificações (`ranking`).
- **Tabuleiro**: cada clique numa casa → `notify`; **só** se redesenha
  com o que chega pelo `update` (`pieces`, `selected` para destacar,
  `turn` para a mensagem "é a tua vez").
- **Mensagens**: à espera de adversário, vez de quem, erro do servidor
  (`error`), proposta de empate (`acceptedDraw`), vencedor.
- **Classificações**: dos jogos em rede vêm do `ranking`; dos jogos contra
  o computador vêm do **WebStorage** (valorização abaixo).

**Valorizações da fase 2** (sem elas não se tem a nota máxima):

- **WebStorage** (`localStorage`) para guardar as classificações dos
  jogos contra o computador; têm de sobreviver a reiniciar o navegador;
- **Canvas** para melhorar a apresentação, por exemplo animar o
  movimento das peças.

### 4.4 Fase 3 — o servidor em Node.js

**O que implementa.** As **mesmas funções**, com as mesmas propriedades e
as mesmas respostas da fase 2. Verifica que **todos** os argumentos
obrigatórios vieram, com o **tipo** e o **intervalo** certos.

**Códigos de estado** obrigatórios:

| Código | Quando |
|---|---|
| `200` | pedido bem sucedido |
| `400` | erro no pedido (ex.: argumento em falta ou inválido) |
| `401` | não autorizado (par `nick`/`password` inválido) |
| `404` | pedido desconhecido (função que não existe) |

**Estruturação.** Em **módulos** (`require` / `module.exports`). O ficheiro
principal chama-se **`index.js`**: carrega os módulos, define a função que
processa os pedidos e põe o servidor à escuta.

**Persistência.** Os dados (utilizadores, classificações) guardam-se em
ficheiros **JSON** com o módulo **`fs`**. (Numa aplicação real seria uma
base de dados, NoSQL como o Redis ou SQL como o MySQL/MariaDB; fora do
âmbito da UC.)

**Hash e cifras** (módulo `crypto`):

- o `game` gera-se a partir de dados do jogo, **incluindo o tempo**, com
  um *hash* **MD5** em hexadecimal;
- as **senhas** cifram-se (com *hash*) **antes** de as guardar.

```js
const crypto = require('crypto');
const hash = crypto.createHash('md5').update(value).digest('hex');
```

**Mínimo e valorização.**

- Mínimo: **`register`** e **`ranking`**. Só com estas duas tem-se
  **um pouco menos de 50%**.
- Valorização (só depois das duas): `join`, `leave`, `notify`, `update`
  (e `draw`, para o jogo ficar completo).
- **Particularmente valorizado**: o servidor Node servir também os
  ficheiros **estáticos** do cliente (HTML, CSS, JS), no `twserver`.

**Publicar no `twserver`.**

- Cada grupo usa a porta **`81XX`** (XX = n.º do grupo).
- O servidor fica acessível em:
  - `http://twserver.alunos.dcc.fc.up.pt:81XX/` — fora da **Eduroam**;
  - `http://twserver.alunos.dcc.fc.up.pt/grupoXX/` — em qualquer rede.
- O servidor real chama-se **`twserver-be`** (*back-end*, rede interna).
  Chega-se a ele **através** do *jump server* `ssh.alunos.dcc.fc.up.pt`.
  As contas SSH (nos dois) usam as credenciais **LDAP do LabCC**. Pede a
  senha **duas vezes** (*jump server* e `twserver-be`).

```bash
# shell no back-end
ssh -J up999999999@ssh.alunos.dcc.fc.up.pt up999999999@twserver-be
# copiar os ficheiros da pasta atual para "pasta" no back-end
scp -J up999999999@ssh.alunos.dcc.fc.up.pt * up999999999@twserver-be:pasta
```

- O desenvolvimento pode ser feito no computador pessoal; as versões
  **estáveis** publicam-se no `twserver`.

### 4.5 Submissão da 2ª entrega

O ZIP (submetido como na §3) contém:

- os módulos JS do **servidor**, com o **`index.js` na raiz**;
- o **`index.html`**, os **CSS** e os **JS do cliente** da 1ª entrega,
  com o cliente **configurado para o servidor Node do grupo** (no
  `twserver`, porta 81XX), não para o do professor.

A 1ª entrega **não é reavaliada**. Depois do prazo há apresentação (§5),
na semana de 14 a 18 dez.

### 4.6 Lista de verificação

- [ ] `register` como login; `nick` mostrado na identificação
- [ ] `join` → guardar `game` → abrir `EventSource` do `update`
- [ ] tabuleiro desenhado **só** a partir de `pieces`; `selected` destacado
- [ ] `notify` por clique: sopro, peça, destino, saltos, repetir a última
- [ ] mensagens para `turn`, `error`, `acceptedDraw`, `winner`
- [ ] `leave` e `draw` ligados aos comandos; fechar o `EventSource` no fim
- [ ] `ranking` com o `group` na tabela de classificações
- [ ] WebStorage para as classificações locais; Canvas na apresentação
- [ ] servidor: `index.js` + módulos; `register` e `ranking` primeiro
- [ ] validação de argumentos com 400/401/404; dados em JSON com `fs`
- [ ] MD5 do `game` com o tempo; senhas cifradas com `crypto`
- [ ] servidor a servir os estáticos; publicado na porta 81XX
- [ ] cliente apontado ao servidor do grupo; ZIP com `index.js` na raiz

**Incoerências no site** (seguimos os exemplos):

- a tabela das Respostas marca `game` na coluna do `leave`, mas o texto e
  os exemplos mostram que é o **`join`** que o devolve;
- a página do `ranking` fala em "tamanho de tabuleiro", que já não
  existe (o tabuleiro é sempre 5×5): só se envia o `group`.

## 5. Grupos, apresentação e regras gerais

- **Grupos** de até 3 pessoas. A lista está numa
  [folha partilhada](https://docs.google.com/spreadsheets/d/e/2PACX-1vTAFI_23NJjf1DvKUvdRWoB5pFdS4cWraPHTIlMc4KYP1oPHG4-_ThGP5nvTTbhVAlSF4c1kDKJiRW9/pubhtml);
  para encontrar grupo usa o Slack. Em último caso podes fazer sozinho.
- **Apresentação:** na semana seguinte a cada prazo, inscreves o grupo no
  [calendário partilhado](https://docs.google.com/spreadsheets/d/1nKH8SYfdcDFVT8TcxIqOMSkpv6UCU_ZKaFPyRuM1x3c/edit#gid=0),
  num horário livre, escolhendo o modo (presencial ou remoto).
- **Plágio:** a prova é anulada e há processo disciplinar (regulamento da
  UP). Na avaliação distribuída não há melhoria nem recurso.
