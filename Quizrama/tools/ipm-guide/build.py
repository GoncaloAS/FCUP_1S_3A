#!/usr/bin/env python3
"""
Gera guia_ipm.html (a matéria toda de IPM) a partir do resumo cumulativo
(../IPM/.fonte/RESUMO_IPM.md, no mesmo repositório). É para as secções deste guia
que apontam os "lê a teoria" do quiz-história (ipm.html, feito pelo perguntas.py).

- tira as caixas "pratica" (os exercícios estão no resumo em PDF e no site de soluções);
- figuras: PDF → SVG e PNG copiado, em assets/guia-ipm/;
- grava a lista de ids das secções em assets/guia-ipm/ids.json.

Não gera PDF: o RESUMO_IPM.pdf já é o guia completo; o PDF do quiz é a história (perguntas.py).
"""
import json, re, shutil, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
IPM = ROOT.parent / "IPM"
SRC = IPM / ".fonte" / "RESUMO_IPM.md"
OUTDIR = ROOT / "assets" / "guia-ipm"
OUT = ROOT / "guia_ipm.html"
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

def fig(m):
    stem, ext = m.group(1), m.group(2)
    src = IPM / "figuras" / f"{stem}.{ext}"
    dst = OUTDIR / (f"{stem}.svg" if ext == "pdf" else f"{stem}.{ext}")
    if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
        if ext == "pdf":
            subprocess.run(["pdftocairo", "-svg", str(src), str(dst)], check=True)
        else:
            shutil.copy(src, dst)
    return f"assets/guia-ipm/{dst.name}"
md = re.sub(r"figuras/([\w-]+)\.(pdf|png)", fig, md)
md = re.sub(r"\{width=\d+%\}", "", md)

tmp = OUTDIR / "_guia.md"
tmp.write_text(md)
subprocess.run(["pandoc", str(tmp), "-f", "markdown", "-t", "html5", "-s", "--wrap=none", "--toc", "--toc-depth=3",
                "--math-method=mathml", "--template", str(Path(__file__).with_name("template.html")),
                "--metadata", "title=Interfaces Pessoa-Máquina — a matéria toda (Aulas 1–13)",
                "-o", str(OUT)], check=True)
tmp.unlink()

html = OUT.read_text()
ids = re.findall(r'<h[1-3] id="([^"]+)"', html)
(OUTDIR / "ids.json").write_text(json.dumps(ids, ensure_ascii=False, indent=1))
print(f"{OUT.name}: {len(ids)} secções com id")
