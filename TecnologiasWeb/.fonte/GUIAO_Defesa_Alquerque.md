---
title: "Alquerque — Guião da defesa"
subtitle: "O projeto todo (cliente, rede e servidor Node): esquema, fluxos com ficheiro:linha, perguntas prováveis e como publicar"
---

<!-- Fonte: ramo entrega2 do repositório do grupo 11 (pasta local
     Tec-web-entrega2), commit d6a45df (d6a45df2be593534558eda8967c9f670b8e3ebf3),
     7 dez 2026 (comentários limpos, código igual ao 4744216; linhas remapeadas com difflib). Substitui o GUIAO_Defesa_1aEntrega (commit 297b5be).
     Servidor testado com curl a 6 dez 2026: as mensagens e os códigos
     citados aqui são os que ele devolve. -->

## Como usar este documento

Código: commit **`d6a45df`** do ramo `entrega2`. As referências são
`ficheiro:linha` desse commit. Ficheiros do **servidor**: `index.js` (raiz)
e `servidor/` (`pedidos.js`, `jogos.js`, `regras.js`, `dados.js`,
`estaticos.js`). Ficheiros do **cliente**: `index.html`, `css/` e `js/`.
Atenção ao nome parecido: **`js/servidor.js` é do cliente** (o `fetch`).

- **Partes 1–3:** como funciona (esquema, fluxos, servidor por dentro).
- **Parte 4:** o jogo contra o computador (1.ª entrega, atualizado).
- **Parte 6:** o índice "onde fica X?" para quando ele apontar para o código.
- **Partes 7–8:** perguntas difíceis, o que ele vai testar e as limitações.

Na 1.ª defesa o professor abriu o código e perguntou "onde é que fazem X?".
Resposta-modelo: **o ficheiro, a função e porquê**, em duas frases. No VS
Code, `Cmd+P` abre um ficheiro pelo nome e `Cmd+Shift+F` procura uma função.

# Parte 1 — O esquema do projeto

## 1.1 Cliente e servidor num relance

![](figuras/trab_arquitetura.pdf){width=100%}

A ideia que explica tudo: **contra o computador, o navegador é o árbitro**
(`Game` valida e aplica as jogadas); **em rede, o árbitro é o servidor**
(`OnlineGame` manda cada clique e desenha o que chega; só usa as regras do
`Board` para mostrar onde se pode jogar, como contra o computador).

| Ficheiro | Responsabilidade |
|---|---|
| `index.html` | As áreas, o tabuleiro em três camadas — `div#linhas` (105, os quadrados), `<canvas id="caminho">` (106) e `div#pecas` (107) —, os dois painéis, e os 11 `<script>` no fim do `<body>` (209–219) |
| `js/constantes.js` | Medidas, tempos, cores e, para a rede, `GRUPO = 11` (18) e `SERVIDOR = ".../grupo11/"` (19) |
| `js/pecas.js`, `js/tabuleiro.js` | `Position`, `Piece`; `Board` = matriz 5×5 e as regras do cliente (`gerarJogadas`) |
| `js/jogo.js` | `Game`: jogo contra o computador (vez, modos, sopro, empate, animação) |
| `js/ia.js` | As três estratégias do computador |
| `js/rede.js` | `OnlineGame`: `join`, `EventSource`, `notify`, `draw`, `leave`; destaques e sopro calculados com o `Board` |
| `js/servidor.js` | `pedido(funcao, dados)`: o único sítio com `fetch` |
| `js/interface.js` | Linhas (16 quadrados), canvas do caminho, as 25 `div`, destaques, mensagens |
| `js/classificacoes.js` | Tabela local (`localStorage`) e tabela da rede (`ranking`) |
| `js/identificacao.js` | Entrar (verifica a senha) / Registar (`register`); Sair |
| `js/comandos.js` | Botões; `iniciarJogo` cria o `Game` ou o `OnlineGame`; arranque |
| `index.js` | Servidor HTTP: *routing*, prefixo, corpo, CORS, `listen(8111)` |
| `servidor/pedidos.js` | Valida os argumentos de cada função e escolhe 200/400/401 |
| `servidor/jogos.js` | Jogos em memória: emparelhar, `notify`, SSE, *timeout*, fim |
| `servidor/regras.js` | As regras de novo, com o formato do protocolo (`"Blue"`/`"Red"`/`null`) |
| `servidor/dados.js` | Utilizadores e classificações em JSON (`fs`), senhas com `crypto` |
| `servidor/estaticos.js` | Serve `index.html`, `css/*.css`, `js/*.js` e mais nada; 404 |

## 1.2 Como um pedido viaja: clique → fetch → servidor → SSE → redesenho

![](figuras/trab_rede_pedido.pdf){width=82%}

Três coisas a dizer:

- **O `fetch` só traz `{}` (ou o erro).** O resultado da jogada chega
  pelo SSE, aos **dois** jogadores ao mesmo tempo. Assim o adversário não
  precisa de perguntar ("polling"): o servidor empurra.
- **O tabuleiro em rede só muda quando chega um `update`** (`receber`,
  `rede.js:87`): `lerPecas` constrói um `Board` novo a partir de `pieces`
  (`rede.js:309`). Não há cópia local "otimista".
- **Erro:** o `.then` de `pedido` vê `json.error` e lança
  (`js/servidor.js:12`); o `.catch` do `notify` mostra "Jogada inválida:
  …" com a mensagem do servidor (`rede.js:378`).

## 1.3 O que acontece quando a página abre

1. Os 5 CSS no `<head>`; as áreas desenham-se; painéis e formulário de
   registo vêm com a classe `escondido` (`geral.css:179`).
2. Os 11 scripts correm **por ordem** (`index.html:209–219`): constantes,
   `pedido`, classes, `Game`, `OnlineGame`, IA, ecrã, e por fim
   `comandos.js`.
3. `comandos.js:71–74`: `nomeJogador = "Anónimo"`, `senhaJogador = null`,
   **`let jogo = new Game()`** (só para haver um tabuleiro a desenhar, modo
   `fimDeJogo`) e `prepararPagina()` (liga os botões e desenha).
4. Nada corre sozinho a partir daqui. **`jogo` é `let`** porque cada
   "Iniciar jogo" cria um objeto novo (`comandos.js:14` ou `:19`): um
   `OnlineGame` ou um `Game`.

## 1.4 Dois jogos, a mesma interface

`interface.js` e `comandos.js` falam sempre com a variável `jogo`, sem
saber de que classe é. As duas classes têm os mesmos nomes:

| O ecrã usa | `Game` (computador) | `OnlineGame` (rede) |
|---|---|---|
| `jogo.tabuleiro`, `jogo.modo` | matriz alterada localmente | `Board` refeito de `pieces` |
| `jogo.cliqueCasa(l, c)` | valida e joga (`jogo.js:162`) | manda `notify` (`rede.js:360`) |
| `jogo.caminhoParaDesenhar()` | captura em curso ou última jogada | `selected` do servidor |
| `jogo.proporEmpate()`, `desistir()` | decide localmente | `draw`, `leave` |

Onde as distinguimos: `jogo instanceof OnlineGame` em `iniciarJogo`
(`comandos.js:4`), `sair` (`identificacao.js:116`) e na etiqueta da vez
(`interface.js:79`). Modos do `OnlineGame`: `esperaAdversario` (depois do
`join`), `rede` (a jogar), `fimDeJogo`.

## 1.5 Onde fica guardado o quê

| Informação | Onde | Dura até |
|---|---|---|
| Nick e senha da sessão | `nomeJogador`, `senhaJogador` (`comandos.js:71–72`), em memória | F5 ou Sair |
| Estado de um jogo local | o objeto `Game` | F5 ou novo jogo |
| Identificador do jogo em rede | `jogo.jogoId` (`rede.js:59`) | F5 ou novo jogo |
| Classificações contra o computador | `localStorage["alquerqueClassificacoes"]` (JSON) | apagar os dados do navegador |
| Jogos em rede a decorrer | objeto `jogos` em memória do servidor (`jogos.js:11`) | fim do jogo ou reiniciar o servidor |
| Contas (nick → senha cifrada) | `dados/utilizadores.json` | sempre |
| Ranking por grupo | `dados/classificacoes.json` | sempre |

# Parte 2 — Os fluxos, passo a passo

## 2.1 Login: Entrar e Registar

O protocolo **não tem login**: o `register` regista o nick se for novo e,
se já existe, confirma a senha. Se o Entrar chamasse o `register`, entrar
com um nome que não existe criava a conta sem avisar. Por isso os dois
separadores fazem pedidos diferentes:

1. `entrar`/`registar` (`identificacao.js:27`, `:69`): `trim` ao nome,
   campos vazios, e no registo a confirmação da senha.
2. Os dois chamam `verificarConta` (`identificacao.js:52`): um **`leave`
   com `game: ""`**, que só autentica e não muda nada. No servidor o
   `leave` autentica primeiro (`pedidos.js:123`): nick/senha errados ou
   nick inexistente → **401** `"Invalid nick or password"`; certos → passa
   à validação do jogo e dá **400** `"Invalid game reference"`. O cliente
   lê o 400 como "a conta existe e a senha está certa".
3. **Entrar:** conta certa → `iniciarSessao`; senão "Utilizador ou senha
   errados. Se ainda não tens conta, usa Registar." **Nunca cria contas.**
4. **Registar:** se a conta já existe → "Esse nome já está registado";
   senão `pedido("register", …)` (`identificacao.js:89`). No servidor,
   `register` (`pedidos.js:88`) verifica *strings* não vazias (400) e
   `dados.registar` (`dados.js:46`) guarda o *hash* da senha. Se entretanto
   alguém registou o nome com outra senha → 401 `"User registered with a
   different password"` → "Esse nome já está registado. Escolhe outro."
5. Sucesso → `iniciarSessao` guarda nick e senha **em memória** e mostra
   "Olá, nick!" (`identificacao.js:104`).

A senha fica em memória porque **todos** os pedidos seguintes a levam (o
protocolo não tem sessões nem *tokens*).

## 2.2 `join` até ao emparelhamento

| Passo | Jogador A (entra primeiro) | Servidor | Jogador B |
|---|---|---|---|
| 1 | Iniciar com "Outro jogador": `new OnlineGame().iniciar()` (`comandos.js:14`), modo `esperaAdversario` | | |
| 2 | `join {group: 11, nick, password}` (`rede.js:57`) | `pedidos.join` (`:110`): grupo, autenticação → `jogos.join` (`jogos.js:34`): ninguém à espera → cria o jogo, `id` = MD5, `aEspera[11] = id` → `{game}` | |
| 3 | `abrirUpdate` (`rede.js:69`): `new EventSource(".../update?nick=A&game=id")` | `jogos.update` (`:87`): cabeçalhos SSE, guarda o `res` em `jogo.respostas.A`; não envia nada (`vez` ainda `null`) | |
| 4 | | `join` de B: há `aEspera[11]` e não é o A → tira-o da espera, junta B, **`comecar`** (`jogos.js:60`): A = `Blue` e com a vez, B = `Red`, tabuleiro inicial, `enviar` o estado a quem está ligado (o A), arranca o *timer* | `join` → recebe o **mesmo** `game` |
| 5 | recebe `{pieces, initial, turn, players, selected}` → modo `rede`, "É a tua vez" | | abre o seu `update`: como o jogo já começou, o servidor manda logo o estado (`jogos.js:119–121`) |

O `join` **responde logo** nos dois casos; o emparelhamento chega pelo SSE.
Quem já está num jogo (à espera ou a jogar) e faz outro `join` recebe
**esse** jogo (`jogoDe`, `jogos.js:16`, chamado em `:36`): nunca fica em
dois jogos nem joga contra si próprio, e quem recarregou a página volta ao
jogo (entra, Iniciar em rede, e o `update` manda-lhe o estado).

Quem fecha a página **à espera** deixa de estar à espera: ao fechar o
`update` com `vez === null`, o servidor apaga o jogo e a espera
(`jogos.js:109–117`). Sem isto, o próximo emparelhava com um "fantasma".

## 2.3 Uma jogada simples em rede (vez do A, azul)

| Clique (`notify` com) | O servidor faz | `update` aos dois |
|---|---|---|
| a peça (3,2) | `escolherPeca` (`jogos.js:228`): é dele e tem jogadas → `caminho = [(3,2)]` | `selected [(3,2)]`, `turn` A (a vez mantém-se) |
| o destino (2,2) | casa vizinha livre e em `movimentos` (`jogos.js:210`) → `acabarJogada` | `pieces` novas, `selected [(3,2),(2,2)]`, `turn` B |

No cliente, `selected` vira `ultimoCaminho` (`rede.js:148`). Antes de se
aplicar, cada passo **desliza** como contra o computador: `receber` põe a
mensagem numa fila (`processarFila`), `passoAAnimar` vê se ela acrescenta um
passo (fim de um movimento `[origem, fim]` ou mais um salto) e chama
`animarPeca`; só depois de `ANIMACAO` se aplica (`aplicar`). Enquanto
desliza, os cliques são ignorados (`aAnimar`). O canvas risca a tracejado
amarelo a jogada em curso ou a última acabada (`caminhoFeito`, guardado em
`mudarVez`: numa captura o servidor manda `selected []`, por isso o caminho
é o da vez anterior). Os destaques são os do jogo contra o
computador, calculados no cliente com as regras do `Board`
(`marcarDestaquesRede`, `interface.js:171`): na minha vez, sem peça
escolhida, as peças com jogadas ficam `temJogada` (ou `podeCapturar`); a
meio de uma jogada (o `selected` começa numa peça minha, `jogadaEmCurso`,
`rede.js:268`) a peça que joga fica `selecionada` e as casas seguintes `destino`
(`destinos`, `rede.js:289`: movimentos e 1.º salto com só a origem, depois
só saltos). Fora da minha vez, só a peça que o adversário está a jogar fica
`selecionada` (nunca a casa vazia de onde saiu).
O servidor continua a ser o árbitro: o cliente só mostra.

## 2.4 Captura múltipla terminada ao repetir a última casa

1. Clique na peça → `caminho = [origem]`.
2. Clique no 1.º destino: não é movimento simples, procura-se em
   `regras.saltos` (`jogos.js:215`) → `caminho.push`, `capturadas.push`,
   `selected` = caminho; **`turn` continua a ser o A** e `pieces` não muda.
3. Mais saltos: igual. O cliente mostra "Continua a captura, ou clica outra
   vez na última casa para terminar" (`jogadaEmCurso`, `rede.js:268`). As
   capturadas são as casas do meio do caminho (`casasDoMeio`, `rede.js:21`)
   e ficam cinzentas (`capturada`); a peça desenha-se já na casa onde está
   (`lerJogadaEmCurso` separa `pecas`, o tabuleiro do servidor, de
   `tabuleiro`, o que se desenha). A última casa fica clicável.
4. Clique **outra vez na última casa** → `regras.igual(pos, atual)` com
   `caminho.length > 1` → `acabarJogada` (`jogos.js:198–204`): tira a peça
   da origem, põe-na no fim, apaga as capturadas, `selected []`, vez ao B.

Porque o servidor não termina sozinho a captura quando não há mais saltos:
**o protocolo manda repetir a casa**, e é assim que o jogador escolhe
parar a meio (arriscando o sopro). Quando já não há saltos, é o **cliente**
que manda esse clique (`terminarCapturaSemSaltos`, com `aTerminar` para não
o mandar duas vezes), como contra o computador, onde a captura acaba
sozinha. Antes, outro clique dava `final position already occupied`.

## 2.5 Sopro

- No fim de cada jogada, `acabarJogada` calcula `sopraveis`
  (`jogos.js:267–282`): parou a meio de uma captura → a peça que parou;
  não capturou e podia → as peças que podiam (se a que devia capturar se
  mexeu, conta a casa nova).
- Na vez seguinte, o **primeiro** clique do adversário pode ser numa peça
  inimiga: `escolherPeca` (`jogos.js:232–246`) verifica que está em
  `sopraveis`, que ainda não soprou nesta vez e que **depois de soprar
  ainda consegue jogar**; marca `jogo.sopro`, `selected [pos]`.
- A peça soprada só sai no fim da jogada: `pecasDaJogada` (`jogos.js:172`)
  dá uma cópia do tabuleiro sem ela, e é essa cópia que fica no fim.
- **No cliente** (`mudarVez`, `rede.js:186`): quando a vez passa para mim,
  repete a regra de `acabarJogada` no tabuleiro de antes (guardado antes
  de ler o `pieces` novo). `selected []` = ele capturou: o caminho é o
  `selected` anterior e, se ainda podia saltar, a casa onde parou é
  `sopravel`. `selected [origem, fim]` = não capturou: as peças que podiam
  capturar (a origem passa a ser o fim). Depois de eu soprar
  (`selected [peça dele]`, `lerJogadaEmCurso`, `rede.js:232`) essa peça
  fica cinzenta e conta como vazia nos destinos.

## 2.6 Empate (`draw`)

Botão Propor empate → `proporEmpate` (`rede.js:390`) → `draw`. Servidor
(`jogos.js:156`): junta o nick a `jogo.empate`; com **dois** →
`terminar(jogo, null)`; com um → envia o estado com `acceptedDraw`. O
cliente do outro vê "X propôs empate" e o botão muda para **Aceitar
empate** (`rede.js:151`, `interface.js:100`); aceitar é fazer também `draw`.
Pode ser fora da vez. Antes do emparelhamento → 400 `"game has not started"`.

## 2.7 Desistir (`leave`)

`desistir` (`rede.js:407`) → `leave`. Servidor (`jogos.js:146`):

- **À espera** (`vez === null`): sai da espera, `terminar(jogo, null)` →
  `{winner: null}` → "Saíste da espera. Não houve jogo." Não conta no ranking.
- **A jogar:** ganha o adversário.

Sair da sessão a meio de um jogo também faz `leave` (`identificacao.js:116`).
Não se pode iniciar outro jogo com um em rede a decorrer (`comandos.js:4`).

## 2.8 *Timeout* de 2 minutos

`TEMPO_LIMITE = 2 * 60 * 1000` (`jogos.js:6`). `contarTempo`
(`jogos.js:124`) faz `clearTimeout` + `setTimeout` e é chamado quando o
jogo começa e **no fim de cada jogada completa** (`jogos.js:309`). Se
disparar: `terminar(jogo, adversario(jogo, jogo.vez))`. Os cliques a meio
de uma jogada não reiniciam o relógio: são 2 minutos para a jogada toda.

## 2.9 Fim do jogo e fecho do `EventSource`

`terminar` (`jogos.js:131`), o único sítio onde um jogo acaba (vitória,
`leave`, *timeout*, empate):

1. `clearTimeout`; se o jogo tinha começado, `dados.registarJogo` (ranking);
2. envia o último estado com `winner` (nick ou `null`);
3. `res.end()` a cada ligação SSE e `delete jogos[id]`.

No cliente, `receber` vê `winner` → `terminar` (`rede.js:344`):
**`this.fonte.close()`**, modo `fimDeJogo`, "Ganhaste!" / "X ganhou." /
empate. O tabuleiro final fica à vista (veio no mesmo evento).

Vitória normal: em `acabarJogada`, se o adversário não tem jogadas (sem
peças ou bloqueado), ganha quem acabou de jogar (`jogos.js:304–307`).

## 2.10 Ranking

Botão Classificações → `preencherClassificacoes()` (local) e
`preencherRanking()` (`classificacoes.js:82`) → `ranking {group: 11}`.
Servidor: `verificarGrupo` (inteiro > 0, senão `"Undefined group"` /
`"Invalid group '…'"`), `dados.ranking` (`dados.js:79`): lista do grupo,
`sort` por vitórias decrescentes, `slice(0, 10)`. Cada jogo que começou
soma `games` aos dois e `victories` ao vencedor (`dados.js:60`).

\newpage

# Parte 3 — O servidor por dentro

## 3.1 `index.js`: o *routing*

`http.createServer(processar).listen(PORTA)` com `PORTA = 8100 + GRUPO`
= 8111 (`index.js:6–7`, `84`). Só módulos do Node: `http`, `fs`, `path`,
`crypto` (sem `npm`, sem Express). `processar` (`index.js:31`):

| Pedido | Vai para |
|---|---|
| `OPTIONS` qualquer | 200 com `Access-Control-Allow-*` (*preflight* CORS) (`:36–42`) |
| `GET /update?nick=…&game=…` | `pedidos.update` com a *query string* (`:43`) |
| `POST /register`, `/join`, `/leave`, `/draw`, `/notify`, `/ranking` | lê o corpo, `JSON.parse`, `pedidos.funcoes[f]` (`:45–64`) |
| outro `GET` | `estaticos.servir` (`:66`) |
| resto (p. ex. `POST /foo`) | 404 `"Unknown request"` (`:68`) |

- **Prefixo `/grupo11`:** no `twserver` o *proxy* da porta 80 chama-nos
  com `/grupo11/...`; `tirarPrefixo` (`index.js:10`) corta-o, por isso o
  mesmo código responde em `:8111/register` e em `/grupo11/register`.
- **Corpo:** chega aos bocados; `lerCorpo` (`index.js:21`) junta os
  eventos `data` e só no `end` chama o resto.
- **JSON inválido** → 400 `"Invalid JSON"`; JSON que não é objeto (`5`,
  `null`) → 400 (`index.js:48–57`).
- `pedidos.funcoes.hasOwnProperty(funcao)` impede chamar
  `/toString` ou `/constructor` como se fossem funções.

## 3.2 Validação e códigos

`responder(res, codigo, objeto)` (`pedidos.js:6`) é a única saída: JSON +
`Access-Control-Allow-Origin: *`.

| Código | Quando | Exemplo (testado) |
|---|---|---|
| 200 | correu bem | `{}`, `{"game": "c670…"}`, `{"ranking": […]}` |
| 400 | argumento em falta, tipo ou intervalo errado, jogada ilegal, JSON mau, jogo inválido | `"nick is undefined"`, `"row position is too large"`, `"not your turn to play"`, `"final position already occupied"`, `"Invalid game reference"` |
| 401 | nick/senha não batem | `"Invalid nick or password"`; `register` com outra senha |
| 404 | função ou ficheiro que não existe | `"Unknown request"` |
| 500 | erro inesperado no nosso código (não devia acontecer) | `"Internal server error"`: o `try/catch` à volta de cada função (`index.js:58`) e `processarComSeguranca` (`:73`) evitam que um pedido mau pare o servidor e os jogos de todos |

As verificações são pequenas funções que devolvem a **mensagem** ou
`null`, encadeadas com `||` (`pedidos.js:14–58`): `verificarTexto`,
`verificarGrupo` (`Number.isInteger` e > 0), `verificarCoordenada`
(inteiro, ≥ 0, < 5), `verificarPosicao`. Ordem em cada função: argumentos
→ autenticação (`autenticado`, `:61`) → jogo existe **e o nick faz parte
dele** (`jogoValido`, `:75`) → regras (`jogos.notify`).

**Objetos sem protótipo.** `jogos`, `aEspera` (`jogos.js:9–10`) e os
utilizadores e classificações (`semPrototipo`, `dados.js:11`) são
`Object.create(null)`. Com um `{}` normal, `jogos["constructor"]` encontrava
a função herdada de `Object`: um só `GET /update?game=constructor` dava um
`TypeError` e parava o servidor, e o nick `constructor` dava "registado com
outra senha" sem nunca ter sido registado.

**Testes.** `node --test` (na raiz do projeto) arranca o servidor numa porta e numa
pasta de dados temporárias (variáveis `PORTA` e `DADOS`) e testa estes
casos: nomes como `constructor`/`__proto__`, o Entrar que não cria contas,
a espera "fantasma" e o `join` de quem já está num jogo.

## 3.3 Dados em ficheiros JSON

`dados.js`: pasta `dados/` ao lado do código (`:6–8`, está no
`.gitignore`).

- **Arranque:** `ler` com `readFileSync` + `JSON.parse` (`:10`); se o
  ficheiro não existe, `{}`. Síncrono não faz mal: corre antes do `listen`.
- **Cada alteração:** `guardar` reescreve o ficheiro todo com
  `fs.writeFile` **assíncrono** (`:17`), para não parar o servidor
  enquanto escreve. Cria a pasta se faltar.
- Formatos: `{nick: hashDaSenha}` e
  `{grupo: {nick: {victories, games}}}` (`:28–31`).

## 3.4 Senhas

`cifrar` (`dados.js:41`): `sha256(nick + ":" + password)` em hexadecimal.
Guarda-se só o *hash*; para autenticar calcula-se o *hash* da senha
recebida e compara-se (`autenticar`, `:56`). Juntar o nick faz com que duas
pessoas com a mesma senha tenham *hashes* diferentes (é um "sal" simples).
Porque não MD5: o MD5 está partido para segurança; serve para o `game`.

## 3.5 O identificador do jogo (MD5)

`crypto.createHash("md5").update(grupo + nick + Date.now()).digest("hex")`
(`jogos.js:47`): o enunciado pede MD5 com dados do jogo **e o tempo**. O
tempo torna-o único (o mesmo nick em jogos seguidos dá ids diferentes) e
difícil de adivinhar.

## 3.6 Um jogo em memória

`jogos = {}` (id → jogo) e `aEspera = {}` (grupo → id) (`jogos.js:11–11`).

| Campo | Para quê |
|---|---|
| `id`, `grupo`, `jogadores` | `jogadores[0]` é quem entrou primeiro = `initial`, azul, começa |
| `respostas` | `{nick: res}`: as ligações SSE abertas, onde `enviar` escreve |
| `vez` | nick com a vez; `null` = ainda à espera |
| `cores`, `pecas` | `players` e `pieces` do protocolo; `pecas` **só muda em `acabarJogada`** |
| `caminho`, `capturadas` | a jogada em curso |
| `sopro`, `sopraveis` | peça soprada nesta vez; peças que se podem soprar |
| `selecionadas`, `posicao` | `selected` e `position` da última mensagem |
| `empate` | `acceptedDraw` |
| `temporizador` | o `setTimeout` dos 2 minutos |

`estado(jogo)` (`jogos.js:77`) monta a mensagem a partir destes campos.
SSE (`jogos.js:100`): `Content-Type: text/event-stream`, `Cache-Control:
no-cache`, `Connection: keep-alive`; cada mensagem é
`data: <JSON>\n\n`; quando a ligação fecha, `res.on("close")` tira-a de
`respostas`.

## 3.7 A máquina de estados do `notify`

![](figuras/trab_notify_estados.pdf){width=100%}

`notify` (`jogos.js:181`) começa por "já começou?" e "é a tua vez?". O
estado é **o tamanho de `caminho`**: vazio → `escolherPeca`; 1 → mesma
casa anula, casa vizinha livre joga, salto entra em captura; ≥ 2 → mesma
casa termina, salto continua. Tudo o resto devolve uma mensagem de erro
(`"invalid move"`, `"select one of your pieces"`, `"this piece cannot
move"`, …) e **não muda nada**. As regras trabalham sempre sobre
`pecasDaJogada`, uma cópia; o tabuleiro verdadeiro só é substituído no
fim (`jogos.js:295`).

\newpage

# Parte 4 — O jogo contra o computador (1.ª entrega)

## 4.1 Dados e regras

- `Board.casas`: matriz 5×5 de `null` ou `Piece {cor, capturada}`;
  `posicaoInicial` (`tabuleiro.js:14`): 12 de cada, centro vazio.
- Diagonais só onde `linha % 2 === coluna % 2` (`pecas.js:8`); uma
  direção é `[Δlinha, Δcoluna]`, `andar(d, passos)`.
- `movimentosSimples` (`tabuleiro.js:62`): não recua (`sentidoFrente`:
  azuis −1, vermelhas +1); na `ultimaFila` só na horizontal.
- `saltosPossiveis` (`tabuleiro.js:85`): meio com peça adversária ainda
  não saltada, destino dentro, vazio e fora do caminho. Para trás pode.
- `procurarCapturas` (`tabuleiro.js:113`): **recursão com
  *backtracking*** (`push`, chama-se, `pop`) → todas as sequências.
- `gerarJogadas(cor)` (`tabuleiro.js:134`): todas as jogadas válidas,
  cada uma `{origem, caminho, capturadas, tipo}`.

## 4.2 Uma vez de jogo

![](figuras/trab_vez.pdf){width=66%}

**No início de cada vez calcula-se a lista de jogadas válidas**
(`iniciarVez`, `jogo.js:43`). O humano só consegue fazer jogadas da lista
(`procurarJogada`, `jogo.js:314`) e a IA escolhe uma delas: as regras
estão num só sítio e o computador nunca faz jogadas ilegais.

## 4.3 Os modos

![](figuras/trab_modos.pdf){width=74%}

`cliqueCasa` (`jogo.js:162`) faz `switch (this.modo)`; durante uma
animação (`aAnimar`) ignora o clique.

| Modo | Um clique faz |
|---|---|
| `esperaJogada` | peça com jogadas → seleciona; vermelha soprável → sopra; resto → "Jogada inválida" |
| `pecaSelecionada` | destino válido → joga; a mesma peça → cancela; outra peça minha → troca |
| `capturaMultipla` | destino de captura → salta; a própria peça → pára (fica soprável) |
| `vezComputador`, `fimDeJogo` | nada |

## 4.4 Captura e sopro (humano e computador)

- Humano, um salto de cada vez: `saltar` (`jogo.js:141`) move a peça e
  marca a saltada `capturada = true` (cinzenta, **fica** para não ser
  saltada outra vez); `continuarOuTerminar` (`:282`) → `capturaMultipla`
  ou `terminarJogada` (`:89`), que só então remove as capturadas.
- Computador: a IA escolhe a sequência inteira; `passoComputador`
  (`:395`) faz cada salto com 1,1 s (`ESPERA`) e o mesmo `terminarJogada`.
- Sopro: `calcularSopraveis` (`:107`), a mesma lógica do servidor (§2.5).
  O humano clica na vermelha tracejada (`soprar`, `:292`); o computador
  sopra em `computadorSopra` (`:345`): fácil nunca, médio 50 %, difícil
  sempre.
- Capturar é obrigatório, mas o jogo não obriga: é isso que dá sentido ao
  sopro. Avisa ao selecionar outra peça (`selecionarPeca`, `:260`).
- Um salto nunca pode cair na casa de partida nem noutra do caminho
  (`contemPosicao(caminho, destino)`): é a regra "sem passar duas vezes
  pela mesma posição". Uma peça saltada nunca bloqueia um destino
  (destinos a distância par da partida, saltadas a distância ímpar;
  testado em 200 000 tabuleiros, 4 nov 2026).

## 4.5 A IA

`escolherJogada` (`jogo.js:422`), estratégias em `ia.js`:

| Nível | Escolhe | Sopra |
|---|---|---|
| Fácil | ao calhas (`jogadaAleatoria`) | nunca |
| Médio | 50 % ao calhas, 50 % gulosa | 50 % |
| Difícil | entre as que mais capturam, a que deixa ao humano a menor captura seguinte (`jogadaDificil`: `copiar` + `aplicarJogada` + `maiorCaptura`) | sempre |

Não é Minimax (era opcional): o difícil vê uma resposta à frente. A cópia
serve para experimentar sem estragar o tabuleiro verdadeiro.

## 4.6 Empate e desistir (local)

Contador `jogadasSemCaptura` (`terminarJogada`), limite 20
(`LIMITE_SEM_CAPTURAS`). O computador **aceita** se ≥ 20
(`computadorAceitaEmpate`, `jogo.js:460`) e **propõe** uma vez por jogo no
início da vez dele (`computadorJoga`, `:384`); jogar em vez de aceitar é
recusar. Só se propõe no início da nossa vez. Na prática (2000 jogos por
nível, 3 nov 2026): no Fácil propõe em ~90 % dos jogos por volta da jogada
70–80; no Médio e Difícil quase nunca. Desistir conta derrota.

## 4.7 Animações e mensagens

- **Deslizar:** `.posicao` tem `transition: left 0.3s, top 0.3s`
  (`tabuleiro.css:75`); `animarPeca` (`interface.js:107`) muda
  `left`/`top` e põe `aMover` (`z-index`); `animarEDepois` (`jogo.js:270`)
  espera `ANIMACAO` = 300 ms e só então muda a matriz e redesenha.
- **Mensagem a pulsar:** `@keyframes pulsar` (`mensagens.css:20`) na
  classe `destaque`. `mostrarMensagem` (`interface.js:217`) tira a classe,
  lê `offsetWidth` (força o *reflow*) e volta a pô-la, para a animação
  recomeçar. `mostrarVez` não pulsa.
- `self = this` antes de cada `setTimeout`, porque dentro de uma
  `function` normal o `this` já não é o jogo (uma *arrow function*
  resolvia). `clearTimeout(jogo.temporizador)` ao iniciar outro jogo
  (`comandos.js:8`) cancela a jogada agendada do computador.

# Parte 5 — Valorizações

## 5.1 WebStorage (classificações contra o computador)

- `localStorage`, chave `alquerqueClassificacoes` (`classificacoes.js:2`),
  formato `{nick: {nivel: {vitorias, derrotas, empates}}}`.
- `registarResultado` (`:13`): lê (`JSON.parse`), cria a zeros o que
  falta, soma 1, grava (`JSON.stringify` + `setItem`). Chamado no fim do
  jogo, no empate aceite e ao desistir (`jogo.js:133–136`, `:452`, `:472`).
- Sobrevive a fechar o navegador (é o que o enunciado pede; o
  `sessionStorage` não). Só nesse navegador e computador, por origem.
- Os jogos em rede **não** vão para aqui: o ranking deles é do servidor.
  O painel mostra as duas tabelas (`index.html:182–205`).

## 5.2 Canvas (o tabuleiro)

O tabuleiro tem três camadas em `position: absolute` dentro de
`#tabuleiro` (`index.html:105–107`, `tabuleiro.css:25–66`):

1. **Linhas:** `div#linhas` com 16 `div.quadrado` (`desenharLinhas`,
   `interface.js:8`, chamado uma vez em `prepararPagina`). Cada quadrado
   tem borda de 3 px e uma diagonal feita com `linear-gradient`:
   `diagDesce` onde a casa do canto tem diagonais, senão `diagSobe`
   (`tabuleiro.css:44–58`). Os vizinhos sobrepõem as bordas, por isso a
   linha não fica a dobrar. É o tabuleiro da 1.ª entrega.
2. **Canvas:** `<canvas id="caminho" width="400" height="400">`,
   transparente, com `pointer-events: none` (`tabuleiro.css:61–66`) para
   os cliques passarem às peças. `desenharCaminho` (`interface.js:27`),
   chamado em cada `desenharTabuleiro`: `clearRect` e a jogada em curso
   ou a última, a tracejado amarelo (`setLineDash([12, 8])`, `moveTo /
   lineTo / stroke`) com um ponto na origem (`arc`), entre `save()` e
   `restore()`. Coordenadas com `centro(i) = MARGEM + i × ESPACO` =
   40 + 80i, as mesmas das `div`. Em rede é o `selected` do servidor, por
   isso os dois jogadores veem o caminho do outro a crescer durante uma
   captura.
3. **Peças:** `div#pecas` com as 25 `div.posicao`.

Porque as peças continuam em `div` e não no canvas: cada uma tem o seu
`click` e as classes de destaque, e a animação é uma `transition` CSS.
Num canvas teríamos de converter as coordenadas do rato numa casa e
redesenhar à mão cada fotograma.

\newpage

# Parte 6 — Onde fica X?

| Pergunta provável | Onde |
|---|---|
| Onde se valida a jogada (rede)? | `jogos.js:181` `notify` + `regras.js` (`movimentos` :99, `saltos` :126) |
| Onde se valida a jogada (local)? | `jogo.js:314` `procurarJogada` sobre `gerarJogadas` (`tabuleiro.js:134`) |
| Onde se validam os argumentos? | `pedidos.js:14–86` (`verificar*`, `autenticado`, `jogoValido`) |
| Onde se abre o `EventSource`? | `rede.js:72` (`abrirUpdate`), logo depois da resposta do `join` (:55) |
| Onde se fecha o `EventSource`? | `rede.js:346` (`terminar`); no servidor `res.end()` em `jogos.js:141` |
| Onde se trata cada mensagem do `update`? | `rede.js:87` `receber` |
| Onde se envia o SSE? | `jogos.js:94` `enviar`; cabeçalhos em `jogos.js:102` |
| Onde se troca a vez? | rede: `jogos.js:303` (`acabarJogada`); local: `jogo.js:103` (`terminarJogada`) |
| Onde se decide quem ganha? | rede: `jogos.js:304` (sem jogadas), `:153` (`leave`), `:128` (*timeout*), `:166` (empate); local: `jogo.js:59`, `:380` |
| Onde acaba um jogo em rede? | `jogos.js:131` `terminar` (o único sítio) |
| Onde se emparelha? | `jogos.js:34` `join`; `comecar` :61 |
| Onde se gera o `game`? | `jogos.js:47` (MD5 com `Date.now()`) |
| Onde se guarda a senha? | `dados.js:49` (`cifrar` :41, SHA-256); no cliente `comandos.js:72` |
| Onde se autentica? | `pedidos.js:61` → `dados.js:56` |
| Onde se lê/grava o disco? | `dados.js:15` `ler`, `:22` `guardar` |
| Onde se faz o ranking? | `dados.js:79` (servidor); `classificacoes.js:82` (cliente) |
| Onde se servem os estáticos? | `estaticos.js:14`; lista branca `:12`; chamado em `index.js:66` |
| Onde está o *routing*? | `index.js:31` `processar` |
| Onde se trata o CORS? | `index.js:36` (`OPTIONS`), `pedidos.js:9`, `jogos.js:106` |
| Onde está o *timeout*? | `jogos.js:6`, `:125` `contarTempo` |
| Onde está a porta? | `index.js:8` (servidor); `constantes.js:19` (`SERVIDOR`, cliente) |
| Onde está o `fetch`? | `js/servidor.js:4` (o único) |
| Onde está a IA? | `ia.js`; escolha do nível em `jogo.js:422` |
| Onde se gera o tabuleiro? | dados: `tabuleiro.js:14`, `regras.js:8`; ecrã: `interface.js:52` (`div`), `:8` (linhas) e `:28` (canvas) |
| Onde se lê o tabuleiro do servidor? | `rede.js:309` `lerPecas` (cores: `corDoServidor` :4) |
| Onde se trata o clique? | `interface.js:132` → `jogo.js:162` ou `rede.js:360` |
| Onde está o sopro? | rede: `jogos.js:232`, `:269`; local: `jogo.js:107`, `:292`, `:345` |
| Onde está o empate? | rede: `rede.js:390`, `jogos.js:156`; local: `jogo.js:439` |
| Onde se escolhe computador/rede? | `comandos.js:9` (`iniciarJogo`) |
| Onde está o login? | `identificacao.js:27` `entrar` → `verificarConta` (`:52`, um `leave` sem jogo) · registo: `:69` `registar` → `pedidos.js:88` `register` |
| Onde estão as classificações locais? | `classificacoes.js:13` (grava), `:60` (tabela) |
| Onde se desenha o caminho a amarelo? | `interface.js:27` `desenharCaminho` |
| Onde estão os destaques? | `interface.js:138` `marcarDestaques` (rede: `:173` `marcarDestaquesRede`, com `rede.js:186–307`) |

# Parte 7 — Perguntas e respostas

## 7.1 Rede e servidor

**P: E se os dois clicarem ao mesmo tempo?**
O Node corre o nosso código numa só *thread*: os pedidos entram numa fila
e cada `notify` corre do princípio ao fim sem ser interrompido (não há
`await` entre verificar e alterar). O de quem não tem a vez recebe 400
`"not your turn to play"` (`jogos.js:186`); aliás o cliente nem o envia
(`rede.js:365`). Dois cliques rápidos do mesmo jogador na mesma peça:
o 1.º escolhe-a, o 2.º anula (é a regra "clicar outra vez anula").

**P: E se o servidor reiniciar?**
Contas e ranking ficam (ficheiros JSON, relidos no arranque). Os jogos
estavam em memória e perdem-se. O `EventSource` tenta religar sozinho,
o servidor responde 400 `"Invalid game reference"`, a ligação fecha e o
cliente mostra "Perdeu-se a ligação ao servidor." (`rede.js:77–82`). Para
sobreviver teríamos de gravar também os jogos.

**P: E se alguém mandar JSON inválido, ou uma posição fora do tabuleiro?**
JSON que não se lê → 400 `"Invalid JSON"` (`index.js:48`). Posição:
`verificarCoordenada` (`pedidos.js:34`) → `"position is missing row"`,
`"row position is not an integer"`, `"… is negative"`, `"… is too large"`.
Tipo errado no nick → `"nick is not a string"`. Testámos com `curl`.

**P: Porque é que o tabuleiro só muda no fim da captura?**
É o protocolo: os `notify` intermédios só mudam `selected`; `pieces` muda
quando a jogada termina. A jogada fica **atómica**: anular, um erro a meio
ou um *timeout* nunca deixam um tabuleiro meio jogado, e os dois veem
sempre uma posição legal. No nosso servidor as regras trabalham sobre uma
cópia (`pecasDaJogada`) e `jogo.pecas` só é trocado em `acabarJogada`.

**P: Porque é que o `update` é GET e os outros POST?**
O `update` usa o `EventSource`, que **só faz GET** e não tem corpo: os
argumentos vão na *query string* (com `encodeURIComponent`). Os outros
mudam estado no servidor e levam a senha: vão no corpo de um POST (não
ficam no URL, no histórico nem nos *logs*). Por isso o `update` não leva
senha, só nick e jogo, e o servidor confirma que o nick está nesse jogo.

**P: Porque é que se fecha o `EventSource`?**
O enunciado obriga, e porque o `EventSource` **religa sozinho** quando a
ligação cai: sem `close()`, depois de o servidor terminar o jogo o
navegador voltava a pedir `update` de um jogo que já não existe. E cada
ligação aberta ocupa uma das poucas (6 por servidor em HTTP/1.1) que o
navegador permite.

**P: A senha viaja em claro?**
Sim: o `twserver` é HTTP, sem TLS, por isso quem estiver na rede pode
lê-la no corpo dos POST. A solução é HTTPS. No servidor nunca fica em
claro (só o *hash*), e no cliente fica só em memória, nunca em
`localStorage`.

**P: SSE ou WebSocket?**
SSE: só servidor → cliente, por cima de HTTP normal (um GET que não
acaba), texto `data: …\n\n`, religa sozinho, API `EventSource`. WebSocket:
nos dois sentidos, protocolo próprio (`ws://`, *upgrade* do HTTP), sem
religação automática, e em Node precisa de mais código ou de uma
biblioteca. Aqui o cliente fala pouco (cliques, com POST) e o servidor
empurra: o SSE chega, e é o que o enunciado pede.

**P: Porque não servem os ficheiros do servidor?**
`estaticos.js:12` só aceita `/index.html`, `/css/<letras>.css` e
`/js/<letras>.js`. Senão qualquer pessoa podia descarregar
`dados/utilizadores.json` (os *hashes*), o código do servidor, ou tentar
`../` para sair da pasta. Lista branca em vez de lista negra: o que não
está previsto fica de fora. Testado: `/index.js`, `/servidor/dados.js` e
`/dados/utilizadores.json` dão 404.

**P: O cliente valida as regras em rede?**
Não, de propósito: só não envia fora da vez. **Nunca se confia no
cliente** (qualquer um pode mandar pedidos com `curl`), por isso as regras
estão no servidor. Ter as regras nos dois sítios seria duplicar e arriscar
que discordem.

**P: Então as regras estão duplicadas entre `tabuleiro.js` e `regras.js`?**
Sim, para o jogo local e para o servidor. Formatos diferentes
(`Piece`/`"azul"` vs `"Blue"`/`null`) e ambientes diferentes (globais do
navegador vs `require`). Podia ser um módulo partilhado, mas fica mais
complicado carregar o mesmo ficheiro nos dois lados.

**P: Porque é que o `fetch` não manda `Content-Type: application/json`?**
Sem ele, o corpo vai como `text/plain` e o pedido é "simples" em CORS:
não há *preflight* `OPTIONS`. O servidor faz `JSON.parse` ao corpo
qualquer que seja o tipo. Mesmo assim respondemos ao `OPTIONS`
(`index.js:36`), para clientes que o mandem.

**P: Porque precisam de CORS?**
A página pode ser aberta de uma origem diferente da do servidor (`:8111`,
`/grupo11/` na porta 80, ou um ficheiro local). Sem
`Access-Control-Allow-Origin` o navegador não deixa o JS ler a resposta.

**P: Porque é que o `join` responde logo, sem esperar pelo adversário?**
Um pedido HTTP pendurado minutos era frágil (*timeouts* de *proxies*) e o
cliente não saberia o `game` para abrir o `update`. Responde já; o
emparelhamento chega pelo SSE.

**P: `readFileSync` não bloqueia o servidor?**
Só no arranque, antes do `listen`. Durante os pedidos escrevemos com
`fs.writeFile` assíncrono.

**P: Como sabe o servidor quem é o jogador no `update`, sem senha?**
Pelo `nick` na URL, e só aceita se esse nick está nesse jogo
(`jogos.existe`). Quem souber o `game` de outro e o nick podia ouvir o
jogo (só ler, nunca jogar: o `notify` pede senha). É como o protocolo do
professor.

**P: Como testaram o servidor?**
Com `curl` a cada função (casos bons e de erro) e com dois navegadores
(ou uma janela normal e uma privada) a jogar um contra o outro.

## 7.2 Cliente, HTML e CSS

**P: Porque é que `jogo` passou de `const` a `let`?**
Na 1.ª entrega havia um só objeto, reiniciado. Agora cada jogo é um
objeto novo, e de uma de duas classes; `iniciarJogo` reatribui a
variável. Assim um jogo em rede acabado não deixa estado nenhum no
seguinte (nem `EventSource`, nem `jogoId`).

**P: Porque é que `primeiro` e `nivel` ficam desativados em rede?**
Em rede quem começa é quem entrou primeiro, e não há IA
(`atualizarConfiguracao`, `comandos.js:25`).

**P: Porque é que o jogador vermelho vê as suas peças em cima?**
O servidor tem uma só orientação (azuis = `initial`, partida na linha 4)
e desenhamos `pieces` tal como vêm. Rodar era trocar `l` por `4 − l` ao
ler e ao enviar.

**P: Porque `textContent` e não `innerHTML`?**
O nick vem de outra pessoa (aparece nas mensagens e no ranking). Com
`innerHTML`, um nick `<img src=x onerror=…>` corria código (XSS); com
`textContent` aparece escrito.

**P: Scripts no fim do `<body>` e por ordem?**
Para os elementos já existirem quando o JS corre, e porque partilham o
espaço global: uma classe tem de estar definida antes de ser usada.

**P: `type="button"`?** Um botão num formulário submete-o e recarrega a
página; com `type="button"` só corre o nosso JS.

**P: Como abrem os painéis?** `.painel` com `position: fixed` e uma
`box-shadow` de 2000 px que escurece o resto (`geral.css:159`); abrir e
fechar é tirar e pôr a classe `escondido`.

**P: O Iniciar é amarelo e os outros botões verdes?** Especificidade:
`button` < `#comandos button` < `#comandos #botaoIniciar`.

**P: Layout?** `#principal` em `display: flex` (`geral.css:47`): coluna
esquerda fixa, a do jogo com `flex: 1`. Separadores do login também flex.

**P: HTML semântico?** `header`, `main`, `section` por área com `h2`,
`table` com `thead`/`tbody`, `label for` em todos os campos,
`type="password"`, `autocomplete`, `lang="pt"`, `charset`.

\newpage

# Parte 8 — O professor a testar

## 8.1 Antes de ele chegar

- Servidor a correr no `twserver` (§9) e a página aberta em
  `http://twserver.alunos.dcc.fc.up.pt/grupo11/` em **dois computadores**
  (ou dois navegadores), com dois nicks já registados e 2–3 jogos feitos
  (para o ranking e as classificações não estarem vazios).
- Consola (F12) aberta: sem erros. Separador Network pronto para mostrar
  os POST e o pedido `update` (tipo `eventsource`).
- Um terminal com `curl` pronto para mostrar um erro:
  `curl -i -X POST http://twserver.alunos.dcc.fc.up.pt/grupo11/notify --data '{}'`
- **Voltar a correr os validadores W3C** sobre esta versão (o HTML mudou:
  canvas, novo texto das instruções, tabela do ranking): o resultado de 3
  nov (0 erros) era da 1.ª entrega.
- VS Code aberto no commit `d6a45df`, com este guião ao lado.

## 8.2 O que ele vai provavelmente experimentar

| Ele faz | O que acontece | Onde |
|---|---|---|
| Entrar com nick que não existe | "Utilizador ou senha errados. Se ainda não tens conta, usa Registar." (não cria conta) | `identificacao.js:27`, §2.1 |
| Entrar com senha errada | a mesma mensagem (não diz se o nick existe) | `identificacao.js:52` |
| Registar um nick que já existe | "Esse nome já está registado." | `identificacao.js:69` |
| Registar um nick novo | fica registado e entra | `register` |
| Rede sem ter entrado | "Para jogar contra outro jogador tens de entrar primeiro" | `comandos.js:10` |
| Iniciar em rede num só computador | "À procura de adversário…" e etiqueta "À espera de adversário" | `rede.js:54`, `interface.js:77` |
| Desistir durante a espera | "Saíste da espera. Não houve jogo." | `jogos.js:148` |
| Dois computadores, os dois em rede | emparelham; quem entrou primeiro é azul e começa | `jogos.js:60` |
| Clica fora da vez | "Não é a tua vez." (nem chega ao servidor) | `rede.js:365` |
| Clica numa casa vazia para começar | "Jogada inválida: select one of your pieces" | `jogos.js:230` |
| Escolhe uma peça e depois outra peça sua | "final position already occupied": tem de clicar outra vez na 1.ª para anular | `jogos.js:207` |
| Movimento para trás | "invalid move" | `regras.js:90` |
| Captura múltipla | a vez mantém-se, o caminho cresce a amarelo nos dois ecrãs; repetir a última casa acaba | §2.4 |
| Não captura quando podia | o outro pode soprar (clicar primeiro na peça) | §2.5 |
| Propor empate | o outro vê "propôs empate" e "Aceitar empate"; aceitar acaba empatado | §2.6 |
| Desistir a jogar | o outro ganha | `jogos.js:152` |
| Espera 2 minutos sem jogar | o adversário ganha | `jogos.js:126` |
| Fecha o separador a meio | o jogo continua no servidor; o *timeout* resolve-o | `jogos.js:109` |
| Classificações | tabela local (por nível) e ranking do grupo | `classificacoes.js` |
| Mostra-me o `localStorage` | F12 → Application → Local Storage → `alquerqueClassificacoes` | §5.1 |
| Pede um erro do servidor | `curl` com JSON inválido / posição (9,0) / função `foo` → 400 / 400 / 404 | §3.2 |
| Pede `.../grupo11/index.js` | 404 | `estaticos.js:12` |

## 8.3 Limitações conhecidas — dizer com calma

| Limitação | O que dizer |
|---|---|
| F5 a meio de um jogo em rede | Perde a sessão (nick e senha em memória). Entrar de novo e Iniciar em rede devolve o mesmo jogo (`jogoDe`), com o estado pelo `update`. |
| Reiniciar o servidor perde os jogos a decorrer | Estão em memória (§7.1). Contas e ranking ficam. |
| Para trocar de peça em rede é preciso anular primeiro | É o protocolo: clicar outra vez na peça anula; outra casa ocupada é "final position already occupied". |
| O vermelho vê as suas peças em cima | §7.2. |
| A proposta de empate fica válida até ao fim do jogo | O enunciado não diz que expira. |
| As respostas 404 não têm `Access-Control-Allow-Origin` | Só afeta funções que não existem, que o cliente nunca chama. |
| Senha em claro na rede; SHA-256 é rápido | HTTPS; e para guardar, `crypto.scrypt` com sal aleatório. |
| Cada alteração reescreve o ficheiro JSON todo, sem bloqueio | Para um trabalho chega; numa aplicação real seria uma base de dados (o enunciado di-lo). |
| Ranking sem desempate | Ordena só por vitórias, como pede o enunciado. |
| Enter não submete o login; não é responsivo; não se joga com teclado | Campos fora de `<form>`; larguras fixas; posições são `div`. |

\newpage

# Parte 9 — Publicar no twserver e submeter

## 9.1 Publicar

O servidor real é o `twserver-be`, só acessível pelo *jump server*; pede a
senha LDAP do LabCC duas vezes. `upXXXXXXXXX` = o nosso utilizador.

```bash
cd ~/"Personal Projects/Universidade/Tec-web-entrega2"   # no commit d6a45df
J=upXXXXXXXXX@ssh.alunos.dcc.fc.up.pt
B=upXXXXXXXXX@twserver-be
ssh -J $J $B 'mkdir -p alquerque'
scp -r -J $J index.html index.js css js servidor $B:alquerque/
ssh -J $J $B
# já no twserver-be:
cd alquerque && node --version
nohup node index.js > servidor.log 2>&1 &
echo $! > servidor.pid     # PID, para o parar depois
exit
```

- `nohup … &` deixa o node a correr depois de sair do SSH; a saída fica
  em `servidor.log` ("Servidor à escuta na porta 8111").
- Testar em qualquer rede: `twserver.alunos.dcc.fc.up.pt/grupo11/`;
  fora da Eduroam também `twserver.alunos.dcc.fc.up.pt:8111/`.
- **Atualizar:** `scp` outra vez, depois no `twserver-be`
  `kill $(cat servidor.pid)` e arrancar de novo. Nunca copiar a pasta
  `dados/` local por cima da do servidor (apagava as contas e o ranking).
- "Address already in use" → já há um node nosso na 8111: `kill` ao PID
  do `servidor.pid`.

## 9.2 O ZIP da submissão

`index.js` **na raiz**, os módulos do servidor e o cliente apontado para
o nosso servidor (`constantes.js:19` já aponta para `/grupo11/`). Sem
`dados/` nem `.git`. O `git archive` usa só o que está no commit:

```bash
cd ~/"Personal Projects/Universidade/Tec-web-entrega2"
git archive --format=zip -o ../alquerque_g11.zip entrega2 \
  index.html index.js css js servidor
unzip -l ../alquerque_g11.zip    # conferir: index.html e index.js na raiz
```

Submeter no Mooshak (credenciais LDAP), como na 1.ª entrega: tem de dar
**Accepted**. Prazo: sex 11 dez 2026 (tolerância seg 14 dez, 10:00).
