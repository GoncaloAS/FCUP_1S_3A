#!/usr/bin/env python3
"""
Gera guia_logica.html (a matéria de Lógica Computacional) a partir do resumo cumulativo
(../Logica/.fonte/RESUMO_Logica.md, no mesmo repositório). É para lá que apontam os
"lê a teoria" do quiz-história (logica2.html, gerado pelo perguntas.py).

- tira as caixas "pratica" (exercícios das fichas; não são matéria);
- converte as figuras PDF para SVG em assets/guia-logica/;
- deduções (fitch.lua) e tableaux/resoluções (tableau.lua, SVG embutido) como no site de soluções;
- o pandoc dá um id a cada título; a lista fica em assets/guia-logica/ids.json.

Uso: python3 tools/logica-guide/build.py
"""
import json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOGICA = ROOT.parent / "Logica"
TPL = ROOT.parent / "_shared" / "template"
SRC = LOGICA / ".fonte" / "RESUMO_Logica.md"
OUTDIR = ROOT / "assets" / "guia-logica"
OUT = ROOT / "guia_logica.html"
OUTDIR.mkdir(parents=True, exist_ok=True)

md = SRC.read_text()
md = re.sub(r"^---\n.*?\n---\n", "", md, count=1, flags=re.S)
md = re.sub(r"<!--.*?-->\n?", "", md, flags=re.S)

out, skip = [], False
for line in md.splitlines():
    if line.startswith("::: {.pratica"):
        skip = True; continue
    if skip:
        if line.strip() == ":::": skip = False
        continue
    out.append(line)
md = "\n".join(out)

def fig(stem):
    pdf = LOGICA / "figuras" / (stem + ".pdf")
    svg = OUTDIR / (stem + ".svg")
    if not svg.exists() or svg.stat().st_mtime < pdf.stat().st_mtime:
        subprocess.run(["pdftocairo", "-svg", str(pdf), str(svg)], check=True)
    return f"assets/guia-logica/{svg.name}"
md = re.sub(r"figuras/([\w-]+)\.pdf", lambda m: fig(m.group(1)), md)
md = md.replace(r"\nmodels", r"\not\models")
md = re.sub(r"\{(?:width|height)=[\w.%]+\}", "", md)

# o tableau.lua procura a pasta da disciplina a partir do ficheiro de entrada: fica em Logica/.fonte/.cache/
tmp = LOGICA / ".fonte" / ".cache" / "_guia_quiz.md"
tmp.write_text(md)
subprocess.run(["pandoc", str(tmp), "-f", "markdown", "-t", "html5", "-s", "--toc", "--toc-depth=3",
                "--math-method=mathml", "--template", str(Path(__file__).with_name("template.html")),
                "--lua-filter", str(TPL / "fitch.lua"), "--lua-filter", str(TPL / "tableau.lua"),
                "--metadata", "title=Lógica Computacional — a matéria",
                "-o", str(OUT)], check=True)
tmp.unlink()

html = OUT.read_text()
ids = re.findall(r'<h[1-3] id="([^"]+)"', html)
(OUTDIR / "ids.json").write_text(json.dumps(ids, ensure_ascii=False, indent=1))
print(f"{OUT.name}: {len(ids)} secções com id")
