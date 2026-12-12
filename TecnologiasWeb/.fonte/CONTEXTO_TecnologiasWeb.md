# CONTEXTO_TecnologiasWeb (convenções e factos; não gera PDF)

**Fonte.** Não há slides em `Teoricas/`: a matéria vem do site da disciplina,
com cópia local em `.fonte/site_da_cadeira/` (`teoricas/`, `praticas/`, `geral/`).
O resumo organiza-se por `# Tema N --- Título` e o `processado:` lista as
pastas do site. Calendário ou sumários numa Google Sheet embutida: trocar
`pubhtml` por `pub?output=csv` no mesmo URL.

**Outros documentos** em `.fonte/` (cada um gera o seu PDF):
`INFO_TecnologiasWeb` (docentes, avaliação, datas e calendário aula a aula;
pessoal, fora do git; entra na `AGENDA` pela secção `## Datas`) e
`TRABALHO_Alquerque` (o trabalho deste ano, sai em `Trabalho/`; o Tâb era o
de 2025/26). Ainda não há `SOLUCOES_TecnologiasWeb.md`.

**Build.** O índice é a duas colunas (`INDICE_2COL` no `build.sh`).

**1.º teste (5 nov 2026).** Só escolha múltipla, em computador (as erradas
descontam). Matéria pelo aviso do professor no Slack: as linguagens do
cliente (HTML, CSS, JavaScript = Temas 2–6 do resumo) e a 1.ª fase do
trabalho; o HTTP fica de fora. Treino em `Quizrama/tw.html` (guia e banco
em `Quizrama/tools/tecnologiasweb-guide/`), sem perguntas abertas.

**Defesa da 1.ª entrega.** Não há apresentação: o professor testa o jogo à
frente do grupo e pergunta sobre o site todo; na 1.ª defesa abriu o
código e perguntou "onde é que fazem X?". HTML e os 5 CSS da 1.ª entrega
validados no W3C a 3 nov 2026 (0 erros, 0 avisos; repetir na 2.ª).

**Guião da defesa** (um só, para o projeto todo): `GUIAO_Defesa_Alquerque`
(sai em `Trabalho/`), feito do ramo `entrega2`, commit 7289838: esquema
cliente/servidor, fluxos com ficheiro:linha, servidor por dentro, índice
"onde fica X?", perguntas difíceis, limitações, publicar e ZIP. Substituiu
o `GUIAO_Defesa_1aEntrega` (commit 297b5be). Código novo → atualizar as
linhas e o hash.

**2.º teste (14 dez 2026, a confirmar; 8 valores).** Escolha múltipla em
computador, como o 1.º. Matéria confirmada pelo professor (aviso de 7 dez
2026: «comunicação cliente-servidor e servidor» + 2.ª e 3.ª fases do
projeto): o que foi dado depois do 1.º
teste = Temas 7–11 (HTTP, comunicação assíncrona, Web Storage e Canvas,
Node.js, CGI; aulas 12–23) e a 2.ª entrega do trabalho. Se o professor
avisar no Slack que é cumulativo, junta-se o `tw.html`. O 1.º teste
(12/20) tinha perguntas muito específicas (ex.: «qual é a lista de
definições?», `<dl>`): o `tw2.html` pergunta o pormenor (nomes exatos,
valores por omissão, códigos, variáveis) e «o que faz este código», pela
ordem da matéria; a teoria só pelo link da dica. Banco em
`Quizrama/tools/tecnologiasweb-guide/perguntas2.py`.

**2.ª entrega.** Especificação completa no `TRABALHO_Alquerque` §4, lida do
site a 2 dez 2026 (no site: Trabalho → Segunda fase e Terceira fase; o
`structure` do SeWenta lista as páginas: `.../TW-26-27/structure`, e cada
página é `<caminho>.mdown`). Cópia local em `site_da_cadeira/`.

**Grupo 11.** Servidor Node na porta 8111 (`http://twserver.alunos.dcc.fc.up.pt:8111/` fora da Eduroam, `.../grupo11/` em qualquer rede). Código da 2.ª entrega no ramo `entrega2` do repositório do grupo (pasta local `Tec-web-entrega2`).
Repositório `hugobolotoreis-wq/Tec-web` (público): o `entrega2` entra no `main` por PR (#1 e #2 já feitos, 7 dez 2026). Push direto para o `main`, não; o hook do nexus-workflow bloqueia o `gh pr merge` fora do `merge_batch.sh`, por isso o merge do PR é feito pelo Gonçalo.

**Verificado a 7 dez 2026 (commit 0a7b676, ramo entrega2 em 8292427).** W3C: `index.html` e os 5 CSS com 0 erros e 0 avisos. Sopro de uma peça que capturou e parou podendo saltar: testado num jogo em rede em servidor local (vermelho captura (1,3)→(3,3) e para; o cliente marca-a como soprável, o azul sopra-a, fica cinzenta e sai no fim da jogada). ZIP da submissão feito: `Personal Projects/Universidade/alquerque_g11.zip` (index.html e index.js na raiz, cliente para `/grupo11/`). Falta: publicar no twserver (§9.1; a 7 dez `/grupo11/` dava 502) e submeter no Mooshak.

**7 dez 2026, commit 4744216 (entrega2):** em rede as peças deslizam como contra a IA, a captura sem mais saltos termina sozinha, sem anel na casa vazia de origem e com tracejado depois das capturas (testes em `testes/cliente-rede.test.js`, 13 a passar). ZIP refeito deste commit. O guião ainda cita 0a7b676: atualizar linhas e hash.

**7 dez 2026, commit d6a45df (entrega2, PR #3):** comentários limpos ao estilo da 1.ª entrega (só títulos de secção, formatos, regras e exigências do protocolo; saíram os que repetiam o código e os que contavam a história das alterações). O código é igual ao do 4744216 (verificado sem comentários) e os 13 testes passam. Guião remapeado para d6a45df com difflib e ZIP refeito deste commit.

**7 dez 2026, publicado no twserver-be o d6a45df** (`~/alquerque`, node v20.19.2, PID em `servidor.pid`). Testado: `/grupo11/` e `:8111/` dão 200, os ficheiros servidos são os novos, `index.js` e `servidor/` dão 404 (não se servem), `ranking` responde. Para atualizar: refazer o ZIP e correr de novo o script de publicação (precisa de terminal para a senha LDAP; o socket do ssh tem de ter caminho curto, ex. `~/.ssh/alq-%C`).

**12 dez 2026, o `/grupo11/` dava 502 (o node tinha morrido).** Relançado com `~/Personal Projects/Universidade/reiniciar_twserver.sh` (fora do git: tem o número de aluno) (correr na app Terminal, não com `!`: o ssh precisa de TTY para a senha LDAP). O script instala `~/alquerque/vigia.sh` no cron (de 5 em 5 min e @reboot), que relança o node se morrer. Voltou a dar 200.
