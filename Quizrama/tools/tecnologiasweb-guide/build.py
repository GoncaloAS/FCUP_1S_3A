#!/usr/bin/env python3
"""
Gera os guias de Tecnologias Web a partir do resumo cumulativo
(../TecnologiasWeb/.fonte/RESUMO_TecnologiasWeb.md) e do enunciado do trabalho (TRABALHO_Alquerque.md):

- guia_tw_teste1.html/.pdf — 1.º teste: as linguagens do cliente (aviso do professor no Slack) = Temas 2 a 6
  (aulas 3–11) + regras e 1.ª entrega do trabalho (§1–2);
- guia_tw_teste2.html/.pdf — 2.º teste: a matéria dada depois do 1.º teste = Temas 7 a 11 (HTTP, comunicação
  assíncrona, Web Storage e Canvas, Node.js, CGI; aulas 12–23) + a 2.ª entrega do trabalho (§4).

Para cada guia: o pandoc dá um id a cada título (é para esses ids que apontam as dicas do quiz); a lista de
ids vai para assets/guia-tw/ids[2].json; as figuras PDF passam a SVG em assets/guia-tw/; o PDF sai com o
estilo do resumo (preamble-v2, tectonic), para o site.

Uso: python3 tools/tecnologiasweb-guide/build.py
"""
import json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TW = ROOT.parent / "TecnologiasWeb"
OUTDIR = ROOT / "assets" / "guia-tw"
OUTDIR.mkdir(parents=True, exist_ok=True)
TPL = ROOT.parent / "_shared" / "template"
RES = (TW / ".fonte" / "RESUMO_TecnologiasWeb.md").read_text()
TRAB = (TW / ".fonte" / "TRABALHO_Alquerque.md").read_text()
MACROS = re.search(r"```\{=latex\}\n\\newcommand.*?```\n", TRAB, re.S).group(0)
NOTA = "*O sinal † marca matéria que não está nos slides mas faz falta para as práticas.*\n"


def fig(stem):
    pdf = TW / "figuras" / (stem + ".pdf")
    svg = OUTDIR / (pdf.stem + ".svg")
    if not svg.exists() or svg.stat().st_mtime < pdf.stat().st_mtime:
        subprocess.run(["pdftocairo", "-svg", str(pdf), str(svg)], check=True)
    return f"assets/guia-tw/{svg.name}"


def gerar(nome, titulo, temas, trab_de, trab_ate, trab_titulo, quiz, lead, ids_json):
    ini, fim = RES.index(f"\n# Tema {temas[0]} ---"), RES.index(f"\n# Tema {temas[1]} ---") if temas[1] else len(RES)
    md = re.sub(r"<!--.*?-->\n?", "", RES[ini:fim], flags=re.S)
    trab = TRAB[TRAB.index(trab_de):TRAB.index(trab_ate)]
    trab = re.sub(r"<!--.*?-->\n?", "", trab, flags=re.S)
    trab = "\n# " + trab_titulo + "\n" + trab.replace("(ver §4)", "").replace("(abaixo)", "")
    md_pdf = NOTA + md + "\n" + MACROS + trab
    md_html = NOTA + md + "\n" + re.sub(r"```\{=latex\}\n.*?```\n", "", trab, flags=re.S)  # TikZ só no PDF
    md_html = re.sub(r"figuras/([\w-]+)\.pdf", lambda m: fig(m.group(1)), md_html)
    md_html = re.sub(r"\{width=\d+%\}", "", md_html)

    out = ROOT / f"{nome}.html"
    tmp = OUTDIR / "_guia.md"
    tmp.write_text(md_html)
    subprocess.run(["pandoc", str(tmp), "-f", "markdown", "-t", "html5", "-s", "--toc", "--toc-depth=2",
                    "--math-method=mathml", "--template", str(Path(__file__).with_name("template.html")),
                    "--metadata", f"title={titulo}", "-V", f"voltar={quiz}", "-V", f"lead={lead}",
                    "-o", str(out)], check=True)
    tmp.unlink()
    ids = re.findall(r'<h[1-3] id="([^"]+)"', out.read_text())
    (OUTDIR / ids_json).write_text(json.dumps(ids, ensure_ascii=False, indent=1))
    print(f"{out.name}: {len(ids)} secções com id")

    cab = f'---\ntitle: "{titulo.replace("—", "---")}"\nauthor: "Gonçalo Sousa"\n---\n'
    tmpd = Path(tempfile.mkdtemp())
    (tmpd / "guia.md").write_text(cab + md_pdf)
    subprocess.run(["pandoc", str(tmpd / "guia.md"), "-f", "markdown-implicit_figures", "-s",
                    "-H", str(TPL / "preamble-v2.tex"),
                    "--lua-filter", str(TPL / "div-envs.lua"), "--lua-filter", str(TPL / "auto-align.lua"),
                    "-V", "lang=pt-PT", "-M", "estilo=v2", "-V", "fontsize=10pt",
                    "-V", "geometry:left=2.2cm,right=2.2cm,top=2.1cm,bottom=2.3cm,headsep=14pt",
                    "-V", "mainfont=Charter", "-V", "sansfont=Avenir Next", "-V", "mathfont=STIX Two Math",
                    "--toc", "--toc-depth=2", "--syntax-highlighting=tango", "-o", str(tmpd / "guia.tex")],
                   check=True, cwd=str(TW))
    r = subprocess.run(["tectonic", "-Z", f"search-path={TW}", "--keep-logs", "--outdir", str(tmpd), str(tmpd / "guia.tex")],
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"Erro no PDF do guia {nome}:\n" + r.stderr[-2000:])
    shutil.copy(tmpd / "guia.pdf", ROOT / f"{nome}.pdf")
    shutil.rmtree(tmpd)
    print(f"{nome}.pdf gerado")


gerar("guia_tw_teste1", "Tecnologias Web — matéria do 1.º teste", (2, 7),
      "\n## 1. Regras do Alquerque", "\n## 3. Como submeter", "Trabalho prático --- 1.ª entrega (Alquerque)",
      "tw.html", "Gerado a partir do resumo de Tecnologias Web (Temas 2 a 6: HTML, CSS e JavaScript) e do "
      "enunciado da 1.ª entrega do trabalho. As dicas do quiz trazem-te diretamente à secção onde está a teoria "
      "de cada pergunta.", "ids.json")
gerar("guia_tw_teste2", "Tecnologias Web — matéria do 2.º teste", (7, None),
      "\n## 4. 2ª entrega", "\n## 5. Grupos", "Trabalho prático --- 2.ª entrega (Alquerque)",
      "tw2.html", "Gerado a partir do resumo de Tecnologias Web (Temas 7 a 11: HTTP, comunicação assíncrona, "
      "Web Storage e Canvas, Node.js e CGI) e da especificação da 2.ª entrega do trabalho. As dicas do quiz "
      "trazem-te diretamente à secção onde está a teoria de cada pergunta.", "ids2.json")
