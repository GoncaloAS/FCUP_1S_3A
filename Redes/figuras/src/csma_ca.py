"""Figura do CSMA/CA (slides 88-89 da Aula_06). Correr a partir de Redes/:
uv run -q --with matplotlib==3.9.2 python -I figuras/src/csma_ca.py"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "Helvetica", "font.size": 9, "pdf.fonttype": 42})
fig, (a, b) = plt.subplots(2, 1, figsize=(6.6, 4.1), gridspec_kw={"height_ratios": [1.15, 1]})
def eixo(ax, nomes, tit):
    ax.set_title(tit, loc="left", fontsize=9.5, fontweight="bold")
    for i, n in enumerate(nomes):
        ax.axhline(-i, color="#999", lw=.7, zorder=0); ax.text(-.4, -i, n, ha="right", va="center", fontweight="bold")
    ax.set_xlim(-1.6, 30); ax.set_ylim(-len(nomes) + .4, .75); ax.set_yticks([])
    for s in ("top", "left", "right"): ax.spines[s].set_visible(False)
def bloco(ax, y, x0, x1, t, cor):
    ax.barh(-y + .17, x1 - x0, left=x0, height=.34, color=cor, edgecolor="#333", lw=.6)
    ax.text((x0 + x1) / 2, -y + .17, t, ha="center", va="center", fontsize=8)
D, F, B, K = "#b9cdea", "#eeeeee", "#f6dfa4", "#cfe3c4"
def chega(ax, y, x): ax.annotate("", (x, -y), (x, -y + .5), arrowprops=dict(arrowstyle="-|>", color="#b03030", lw=1.4))
eixo(a, ["S1", "S2", "S3"], "Acesso e backoff (sem os ACK)")
chega(a, 0, 0); chega(a, 1, 3); chega(a, 2, 5)
bloco(a, 0, 0, 2, "DIFS", F); bloco(a, 0, 2, 8, "dados S1", D)
bloco(a, 1, 8, 10, "DIFS", F); bloco(a, 1, 10, 14, "backoff 4", B); bloco(a, 1, 14, 20, "dados S2", D)
bloco(a, 2, 8, 10, "DIFS", F); bloco(a, 2, 10, 14, "gasta 4 de 6", B); a.text(17, -1.83, "parado em 2", ha="center", va="center", fontsize=8, style="italic")
bloco(a, 2, 20, 22, "DIFS", F); bloco(a, 2, 22, 24, "2", B); bloco(a, 2, 24, 30, "dados S3", D)
a.set_xticks([0, 2, 8, 10, 14, 20, 22, 24, 30])
eixo(b, ["S1", "AP", "S2"], "Com ACK")
chega(b, 0, 0); chega(b, 2, 1)
bloco(b, 0, 0, 2, "DIFS", F); bloco(b, 0, 2, 8, "dados S1", D); bloco(b, 1, 9, 11, "ACK", K)
b.text(8.5, -.38, "SIFS", ha="center", fontsize=8); b.text(21.5, -.38, "SIFS", ha="center", fontsize=8)
bloco(b, 2, 11, 13, "DIFS", F); bloco(b, 2, 13, 15, "2", B); bloco(b, 2, 15, 21, "dados S2", D); bloco(b, 1, 22, 24, "ACK", K)
b.set_xticks([0, 2, 8, 9, 11, 13, 15, 21, 22, 24])
fig.tight_layout(); fig.savefig("figuras/csma_ca.pdf")
