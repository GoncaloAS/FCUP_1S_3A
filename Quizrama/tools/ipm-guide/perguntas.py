#!/usr/bin/env python3
"""
Quiz de IPM (ipm.html) em modo HISTÓRIA: a matéria toda das Aulas 1 a 13, pela ordem.

Cada pergunta parte do ponto onde a anterior acabou, e a correção da certa ENSINA a matéria (em
linguagem simples). Quem faz as perguntas todas pela ordem e lê as correções percorre a matéria
inteira sem precisar do resumo. As de desenvolvimento usam a resolução do SOLUCOES_IPM.md.
O texto da história está em historia_a.py (Aulas 1-3), historia_b.py (4-7) e historia_c.py (8-13).
O historia_d.py traz perguntas acrescentadas depois: cada uma entra a seguir à pergunta que indica.

Regras de sempre: posição da certa sorteada e equilibrada; a certa não é a opção mais comprida em mais
de 30% das perguntas; sem "todas/nenhuma das anteriores". Os textos escrevem-se em markdown (pandoc).

Gera: assets/js/data/questions-ipm/*.js, output-ipm.js, os <script> do ipm.html e
guia_ipm_historia.pdf (a mesma história, para ler de seguida). Corre depois do build.py.
"""
import json, random, re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
IPM = ROOT.parent / "IPM"
OUT = ROOT / "assets" / "js" / "data" / "questions-ipm"
GUIA = "guia_ipm.html"   # o guia HTML tem o resumo todo (as âncoras do "lê a teoria")
html_guia = (ROOT / GUIA).read_text()
TITULO = {i: re.sub(r"<[^>]+>", "", t).strip() for i, t in re.findall(r'<h[1-3] id="([^"]+)"[^>]*>(.*?)</h[1-3]>', html_guia, re.S)}
SOL = (IPM / ".fonte" / "SOLUCOES_IPM.md").read_text()

S = {
 "ipm": "o-que-é-a-ipm", "t14": "visão-geral-as-quatro-tarefas-t1-t4",
 "stk": "t1-identificar-utilizadores-e-stakeholders", "ucd": "desenho-centrado-no-utilizador-user-centred-design",
 "eixos": "como-os-utilizadores-se-definem-e-diferem-entre-si", "pericia": "níveis-de-perícia-do-utilizador",
 "metodos": "métodos-para-investigar-utilizadores", "perguntas": "perguntar-aos-utilizadores-perguntas-boas-e-más",
 "conversa": "manter-a-conversa-a-fluir", "vies": "enviesamentos-bias-na-investigação-com-utilizadores", "criar_p": "como-criar-as-personas-segmentar-e-escolher-uma-pessoa-exemplo",
 "persona": "personas", "regras": "as-10-regras-para-criar-personas",
 "problema": "perceber-o-problema", "evid": "racionalizar-o-processo-evidência", "t3": "t3-desenho-conceptual",
 "pipeline": "do-problema-aos-modelos-conceptuais-o-pipeline", "grelhas": "avaliar-os-modelos-conceptuais-grelhas-de-avaliação",
 "negoc": "o-desenho-como-um-processo-de-negociação-iterativa", "triang": "o-triângulo-mágico",
 "ciclo": "o-ciclo-de-desenho-iterativo", "porque_esb": "porque-esboçar", "atrib": "os-atributos-de-um-esboço",
 "esb_prot": "um-esboço-não-é-um-protótipo", "ia": "um-esboço-vs.-uma-maqueta-gerada-por-ia",
 "caderno": "o-caderno-de-esboços-sketchbook", "buxton": "elaboração-e-redução", "funil": "o-funil-de-desenho",
 "t4": "t4-avaliação", "flows": "task-flows-como-escrever-as-missões", "proc": "criar-uma-ipm-é-um-processo",
 "10x10": "o-método-10x10", "connect": "exemplo-trabalhado-do-10x10-ligar-dois-telemóveis",
 "moore": "as-máquinas-melhoram-exponencialmente-as-pessoas-não", "dados": "onde-o-fosso-aparece-primeiro-os-dados",
 "desenho_if": "o-que-é-o-desenho-de-interfaces", "quatro": "o-que-faz-disto-ipm", "tratores": "os-primeiros-tratores-e-o-erro-do-condutor",
 "leitz": "o-comando-do-projetor-de-diapositivos-leitz", "escondidas": "funções-escondidas-ontem-e-hoje",
 "iap": "as-três-preocupações-da-ipm-informação-apresentação-interação", "conclusao4": "a-psicologia-dos-objetos-do-dia-a-dia-conclusão",
 "cognicao": "porquê-estudar-a-cognição", "mm": "modelos-mentais", "sete_c": "os-sete-conceitos-que-informam-o-modelo-mental",
 "exec": "os-modelos-são-executáveis-e-imperfeitos", "fases": "as-sete-fases", "golfos": "os-dois-golfos",
 "quando": "quando-se-aplicam-as-sete-fases", "carga": "carga-cognitiva-e-carga-atencional",
 "proc_info": "o-processamento-de-informação", "externos": "três-quadros-externos",
 "distrib": "cognição-distribuída-como-um-cockpit-se-lembra", "externa": "cognição-externa-três-mecanismos",
 "incorp": "interação-incorporada", "cw_porque": "porquê-avaliar-um-esboço", "cw": "o-que-é-o-cognitive-walkthrough",
 "cw_q": "as-quatro-perguntas", "tiago": "exemplo-do-módulo-o-tiago-em-touvedo", "cw_papeis": "o-procedimento-papéis-e-regras",
 "tarefa": "um-gráfico-faz-uma-tarefa", "catalogo": "o-catálogo", "barras": "comparar-barras",
 "tarte": "parte-de-um-todo-tarte-doughnut-ou-barras", "linhas": "tendência-linhas", "spark": "sparklines",
 "box": "distribuição-histograma-e-box-plot", "relacao": "relação-dispersão-e-bolhas",
 "muitas": "muitas-dimensões-hierarquias-redes-espaço-e-texto", "paineis": "painéis-parede-e-cor", "cor": "a-escala-de-cor",
 "integ": "integridade-gráfica", "prot": "para-que-serve-um-protótipo", "fid": "fidelidade-largura-e-profundidade",
 "story": "esboços-e-storyboards", "papel": "protótipo-em-papel", "wire": "wireframe-mockup-e-protótipo-clicável",
 "woz": "wizard-of-oz", "estrat": "estratégia-e-armadilhas", "micro": "micro-interações",
 "teste_prot": "o-protótipo-de-teste", "percecao": "não-vemos-a-cena-construímos-um-modelo-dela",
 "sr": "compatibilidade-estímulo-resposta", "stroop": "o-efeito-stroop", "fusao": "fusão-e-causalidade-percetiva",
 "memoria": "a-memória-por-estágios", "chunk": "chunking", "atencao": "atenção", "evoc": "evocação-e-reconhecimento",
 "mhp": "o-model-human-processor", "gestalt": "pôr-no-ecrã-gestalt-e-pistas-visuais", "he_onde": "onde-se-situa",
 "he_n": "porquê-três-a-cinco-avaliadores", "nielsen": "as-dez-heurísticas-de-nielsen",
 "he_col": "outras-listas-e-heurísticas-para-salas-de-controlo", "he_conduzir": "conduzir-uma-avaliação",
 "sev": "da-regra-quebrada-à-severidade", "linha": "registar-um-problema-por-linha", "agreg": "agregação-e-relatório",
 "he_fortes": "pontos-fortes-pontos-cegos-e-a-fase-2", "teste": "testar-com-utilizadores",
 "sucesso": "decidir-o-que-é-sucesso-antes-do-primeiro-testador", "sala": "quem-está-na-sala",
 "guiao": "antes-do-primeiro-testador-guião-consentimento-piloto", "quantos": "quantos-testadores",
 "sus": "satisfação-em-dois-minutos-o-sus", "exp": "comparar-dois-desenhos-experiências", "var": "variáveis-e-hipóteses",
 "desexp": "quem-faz-que-condição-desenho-experimental", "t": "o-teste-t", "klm": "o-klm-keystroke-level-model",
 "fitts": "a-lei-de-fitts", "metodo": "escolher-um-método-e-a-fase-3", "processo": "o-processo-de-desenho-ao-longo-do-projeto",
 "scrum": "cascata-ou-ágil-o-scrum", "spotify": "como-a-spotify-constrói-produtos",
 "fases_sp": "quatro-fases-think-it-build-it-ship-it-tweak-it", "patentes": "patentes-de-interface",
 "t2": "t2-estudos-iniciais",
 "turbina": "exemplo-de-projeto-de-anos-anteriores-a-turbina-eólica-offshore",
 "invest": "investimento-em-ipm-de-onde-vem-o-próximo-crescimento", "marcos": "alguns-marcos-da-história-da-ipm",
 "interd": "a-ipm-é-interdisciplinar", "doet": "the-design-of-everyday-things-don-norman",
}
for k, v in S.items():
    assert v in TITULO, f"secção {k} ({v}) não existe no guia"

L = "ABCD"
CAPITULOS = []   # (slug, título, abertura, [itens])
def cap(slug, titulo, abertura, itens): CAPITULOS.append((slug, titulo, abertura, itens))

def Q(qid, sec, texto, certa, erradas, porque, porque_erradas, lembrar):
    assert len(erradas) == 3 and len(porque_erradas) == 3, qid
    assert sec in S, qid
    for o in [certa] + erradas:
        assert not re.search(r"(todas|nenhuma) das anteriores", o, re.I), qid
    return dict(tipo="mc", id=qid, sec=sec, texto=texto, certa=certa, erradas=erradas, porque=porque,
                pe=porque_erradas, lembrar=lembrar)

def A(qid, sec, num, alineas, enunciado, lembrar):
    """Pergunta de desenvolvimento: resolução tirada do SOLUCOES_IPM.md (### num, alíneas #### (x))."""
    return dict(tipo="aberta", id=qid, sec=sec, num=num, alineas=alineas, texto=enunciado, lembrar=lembrar)

sys.path.insert(0, str(Path(__file__).parent))
import historia_a, historia_b, historia_c, historia_d
for h in (historia_a, historia_b, historia_c):
    h.escrever(cap, Q, A)

# perguntas acrescentadas: cada lista entra logo a seguir à pergunta com esse id
for h in (historia_d,):
    for depois, itens in h.novas(Q).items():
        its, i = next(((its, i) for _, _, _, its in CAPITULOS for i, it in enumerate(its) if it["id"] == depois), (None, None))
        assert its is not None, f"não há pergunta {depois} para acrescentar a seguir"
        its[i + 1:i + 1] = itens

# ═══════════════════════ gerar ═══════════════════════
ITENS = [it for _, _, _, its in CAPITULOS for it in its]
ids = [it["id"] for it in ITENS]
assert len(ids) == len(set(ids)), "id repetido"

def bloco_sol(num):
    m = re.search(rf"^### {re.escape(num)} ---.*?\n(.*?)(?=^### |^## |\Z)", SOL, re.S | re.M)
    assert m, f"{num} não está no SOLUCOES_IPM.md"
    return m.group(1)

def resolucao_md(num, alineas):
    partes = re.split(r"^#### ", bloco_sol(num), flags=re.M)
    dados = partes[0].strip()
    blocos = {p.partition("\n")[0]: p.partition("\n")[2].strip() for p in partes[1:]}
    out = []
    for a in alineas:
        tit = next((t for t in blocos if a is None or t.startswith(a)), None)
        assert tit is not None, f"{num} {a}: alínea não encontrada"
        out.append((f"**{a}** " if a and len(alineas) > 1 else "") + blocos[tit])
    pre = (dados + "\n\n") if dados and len(dados) < 3000 else ""
    return pre + "\n\n".join(out)

for it in ITENS:
    if it["tipo"] == "aberta":
        it["resolucao"] = resolucao_md(it["num"], it["alineas"])

# markdown → HTML, tudo numa só chamada ao pandoc
SEP = "QZSEPQZ"
campos = []   # (item, chave, índice|None, inline?)
for it in ITENS:
    campos.append((it, "texto", None, False)); campos.append((it, "lembrar", None, True))
    if it["tipo"] == "mc":
        campos += [(it, "certa", None, True), (it, "porque", None, False)]
        campos += [(it, "erradas", i, True) for i in range(3)] + [(it, "pe", i, True) for i in range(3)]
    else:
        campos.append((it, "resolucao", None, False))
def valor(it, k, i): return it[k] if i is None else it[k][i]
fonte = f"\n\n{SEP}\n\n".join(valor(*c[:3]) for c in campos)
r = subprocess.run(["pandoc", "-f", "markdown-implicit_figures", "-t", "html5", "--mathml", "--wrap=none"],
                   input=fonte, capture_output=True, text=True, check=True)
pedacos = r.stdout.split(f"<p>{SEP}</p>")
assert len(pedacos) == len(campos), (len(pedacos), len(campos))
H = {}
for (it, k, i, inline), h in zip(campos, pedacos):
    h = h.strip()
    if inline:
        m = re.fullmatch(r"<p>(.*)</p>", h, re.S)
        if m and "<p>" not in m.group(1): h = m.group(1)
    H[(it["id"], k, i)] = h

# posição da certa: equilibrada em todo o quiz, sorteada com semente fixa
mcs = [it for it in ITENS if it["tipo"] == "mc"]
base = [it["id"] for it in mcs if it["id"].startswith("I")]
# perguntas retiradas (eram regras da cadeira, não matéria): guardam o lugar no sorteio, para as outras não mudarem de letra
for retirada, anterior in (("I02", "I01"), ("I34", "I32")):
    base.insert(base.index(anterior) + 1, retirada)
pos = [i % 4 for i in range(len(base))]
random.Random(20261203).shuffle(pos)
POS = dict(zip(base, pos))
# as acrescentadas (J01, J02...) sorteiam-se em grupos de 4 pelo número do id: assim, juntar mais perguntas
# nunca muda a letra das que já existem (o progresso guardado tem a letra escolhida)
for it in mcs:
    if it["id"] not in POS:
        num = int(it["id"][1:]) - 1
        POS[it["id"]] = random.Random(20261226 + num // 4).sample(range(4), 4)[num % 4]
pos = [POS[it["id"]] for it in mcs]

txt = lambda s: re.sub(r"[`*$]", "", s)
mais_comprida = sum(len(txt(it["certa"])) > max(len(txt(w)) for w in it["erradas"]) for it in mcs)
print(f"história: {len(mcs)} de escolha múltipla + {len(ITENS) - len(mcs)} de desenvolvimento; "
      f"certa A-D: {[pos.count(i) for i in range(4)]}; a certa é a mais comprida em {mais_comprida} ({100*mais_comprida/len(mcs):.0f}%)")
assert mais_comprida <= 0.30 * len(mcs), "a certa é a opção mais comprida demasiadas vezes"

def nota(it):
    return (f"<b>Para lembrar:</b> {H[(it['id'], 'lembrar', None)]}<br>"
            f'Se quiseres ver no resumo: <a class="teoria" href="{GUIA}#{S[it["sec"]]}" target="_blank">'
            f'📖 {TITULO[S[it["sec"]]]}</a>')

def entrada(it, capitulo, n):
    qid = it["id"]
    cab = f'<span class="story-step">{n}.</span> '
    if it["tipo"] == "aberta":
        exp = f'<div class="sol-title">Resolução</div><div class="sol-aberta">{H[(qid, "resolucao", None)]}</div>'
        return [capitulo, qid, cab + "<b>Desenvolvimento.</b> " + H[(qid, "texto", None)], None, -1, exp, nota(it)]
    p = POS[qid]
    opts = [H[(qid, "erradas", i)] for i in range(3)]; whys = [H[(qid, "pe", i)] for i in range(3)]
    opts.insert(p, H[(qid, "certa", None)]); whys.insert(p, None)
    ok = f'<div class="sol-ok"><b>({L[p]}) Certa.</b> <div class="sol-story">{H[(qid, "porque", None)]}</div></div>'
    no = "".join(f"<li><b>({L[i]}) Errada.</b> {whys[i]}</li>" for i in range(4) if i != p)
    exp = f'<div class="sol-title">A explicação (lê antes de passar à seguinte)</div>{ok}<ul class="sol-no">{no}</ul>'
    return [capitulo, qid, cab + H[(qid, "texto", None)], opts, p, exp, nota(it)]

OUT.mkdir(parents=True, exist_ok=True)
for f in OUT.glob("*.js"): f.unlink()
variaveis, ficheiros, n = [], [], 0
for k, (slug, titulo, abertura, its) in enumerate(CAPITULOS, 1):
    entries = []
    for j, it in enumerate(its):
        n += 1
        e = entrada(it, titulo, n)
        if j == 0:   # a abertura do capítulo vai antes da 1.ª pergunta
            e[2] = f'<div class="story-open"><b>{titulo}.</b> {abertura}</div>' + e[2]
        entries.append(e)
    var = f"Q_IPM_C{k}"
    body = ",\n".join("  " + json.dumps(e, ensure_ascii=False) for e in entries)
    (OUT / f"{slug}.js").write_text(
        f"/**\n * Quiz-história — {titulo} (Interfaces Pessoa-Máquina, história).\n"
        f" * GERADO por tools/ipm-guide/perguntas.py — edita lá, não aqui.\n"
        f" * Esquema: [topic, id, questionHtml, [4 options] | null, correctIdx | -1, explanationHtml, hintHtml]\n */\n"
        f"/* eslint-disable */\nconst {var} = [\n{body},\n];\n")
    variaveis.append(var); ficheiros.append(slug)

(ROOT / "output-ipm.js").write_text(
    "/* GERADO por tools/ipm-guide/perguntas.py: o quiz-história de IPM, pela ordem da história. */\n"
    f"const ALL = [{', '.join('...' + v for v in variaveis)}];\n")
pagina = ROOT / "ipm.html"
h = pagina.read_text()
tags = "\n".join(f'<script src="assets/js/data/questions-ipm/{f}.js"></script>' for f in ficheiros)
h = re.sub(r'(?:<script src="assets/js/data/questions-ipm/[^"]+"></script>\n)+', tags + "\n", h)
pagina.write_text(h)

# ── a mesma história em PDF, para ler de seguida ──
doc = ["---", 'title: "Interfaces Pessoa-Máquina --- a matéria toda como uma história"',
       'subtitle: "Aulas 1 a 13, pela ordem: cada resposta prepara a pergunta seguinte"', "---", "",
       r"""Este guia é o quiz-história de IPM escrito de seguida. Cada pergunta começa onde a anterior acabou. Depois de cada pergunta vem a resposta certa e a explicação, que ensina o que é preciso para a pergunta seguinte. Lido do princípio ao fim, percorre a matéria toda pela ordem das aulas. O exemplo que atravessa a história é o projeto COL: a sala de controlo das barragens do rio Lima.

| palavra | quer dizer sempre |
|:--|:--|
| utilizador | a pessoa que usa a interface (no COL, o operador) |
| *stakeholder* | qualquer pessoa ou entidade com interesse no sistema |
| persona | um utilizador imaginário, definido por objetivos, que representa um grupo |
| modelo mental | a ideia que a pessoa tem de como o sistema funciona |
| imagem do sistema | tudo o que o produto mostra: ecrãs, etiquetas, sons, comportamento |
| esboço | desenho rápido para explorar ideias |
| protótipo | representação limitada para verificar uma ideia |
| inspeção | avaliação feita por avaliadores, sem utilizadores reais |
| severidade | quanto um problema custa ao utilizador (0 a 4) |
"""]
n = 0
for slug, titulo, abertura, its in CAPITULOS:
    doc += [f"## {titulo}", "", f"*{abertura}*", ""]
    for it in its:
        n += 1
        if it["tipo"] == "mc":
            doc += [f"**{n}.** {it['texto']}", "", f"**Resposta:** {it['certa']}" + ('' if it['certa'][-1] in '.?!' else '.'), "", it["porque"], "",
                    f"*Para lembrar:* {it['lembrar']}", ""]
        else:
            doc += [f"**{n}. Exercício de desenvolvimento.** {it['texto']}", "", "**Resolução.**", "",
                    it["resolucao"], "", f"*Para lembrar:* {it['lembrar']}", ""]
fonte_pdf = "\n".join(doc).replace("▶", "→").replace("◀", "←")

TPL = IPM.parent / "_shared" / "template"
tmpd = Path(tempfile.mkdtemp())
(tmpd / "guia.md").write_text(fonte_pdf)
subprocess.run(["pandoc", str(tmpd / "guia.md"), "-f", "markdown-implicit_figures", "-s",
                "-H", str(TPL / "preamble-v2.tex"),
                "--lua-filter", str(TPL / "div-envs.lua"), "--lua-filter", str(TPL / "auto-align.lua"),
                "-V", "lang=pt-PT", "-M", "estilo=v2", "-V", "fontsize=10pt",
                "-V", "geometry:left=2.2cm,right=2.2cm,top=2.1cm,bottom=2.3cm,headsep=14pt",
                "-V", "mainfont=Charter", "-V", "sansfont=Avenir Next", "-V", "mathfont=STIX Two Math",
                "--toc", "--toc-depth=2", "-o", str(tmpd / "guia.tex")], check=True, cwd=str(IPM))
r = subprocess.run(["tectonic", "-Z", f"search-path={IPM}", "--keep-logs", "--outdir", str(tmpd), str(tmpd / "guia.tex")],
                   capture_output=True, text=True)
if r.returncode != 0:
    sys.exit("Erro no PDF guia_ipm_historia.pdf:\n" + r.stderr[-2000:])
log = (tmpd / "guia.log").read_text(errors="replace")
for aviso in sorted(set(re.findall(r"Missing character.*|Overfull \\hbox \((?:[2-9]\d|\d{3,})\..*", log))):
    print(f"AVISO (guia_ipm_historia.pdf): {aviso}")
shutil.copy(tmpd / "guia.pdf", ROOT / "guia_ipm_historia.pdf")
shutil.rmtree(tmpd)
print("guia_ipm_historia.pdf gerado")
