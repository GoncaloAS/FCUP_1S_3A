#!/usr/bin/env python3
"""Gera uma página de treino (cartões com solução e "onde ler").

Uso: python3 _shared/template/build_treino.py Logica treino2 Treino_2o_teste.html [--rascunho]

Junta <Disc>/.fonte/testes/<pasta>/[0-9]*.md e escreve <Disc>/Testes/<saída>.
{{ler:Aula N/Título}} passa a ligação para RESUMO_<Disc>.pdf#page=N, com as
páginas calculadas do PDF. Com --rascunho os erros são só avisos.
"""
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = ROOT / "_shared/template"
erros = []


def norm(s):
    s = unicodedata.normalize("NFKD", s.replace("--", "-"))
    return "".join(c for c in s.lower() if c.isalnum())


def titulos(md):
    """[(nível, título)] dos #, ## e ### do resumo, fora de blocos de código."""
    out, code = [], False
    for l in md.read_text().split("\n"):
        if l.startswith("```"):
            code = not code
        m = None if code else re.match(r"(#{1,3}) +(.*)", l)
        if m:
            t = re.sub(r"\s*\{[^{}]*\}\s*$", "", m.group(2)).strip()
            out.append((len(m.group(1)), t))
    return out


def paginas(md, pdf):
    """{(aula, título): (título visível, início, fim)}; título None = aula toda."""
    txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], check=True,
                         capture_output=True, text=True).stdout
    pags = txt.split("\f")
    if not pags[-1].strip():
        pags.pop()
    aberturas = {}
    linhas = []  # (página, linha, é a primeira coisa da página)
    for n, p in enumerate(pags, 1):
        ls = [l for l in p.split("\n") if l.strip()]
        if sum(". . ." in l for l in ls) >= 5:  # índice
            continue
        topo = True
        for l in ls:
            m = re.match(r"\s*(Aulas? [\d–-]+) —", l)
            if m:  # cabeçalho corrente; o 1.º de cada aula é a abertura
                aberturas.setdefault(norm(m.group(1).replace("–", "-")), n)
                continue
            linhas.append((n, l, topo))
            topo = False
    achados, cursor, aula = [], 0, ""
    for nivel, t in titulos(md):
        if nivel == 1:
            aula = norm(t.split("---")[0])
        alvo = aula if nivel == 1 else norm(t)
        if not alvo:
            continue
        if nivel == 1:
            n = aberturas.get(aula)
            if n:  # o capítulo começa sempre numa página nova
                achados.append((nivel, aula, t, n, True))
                cursor = next((i for i, x in enumerate(linhas) if x[0] >= n), cursor)
            continue
        for i in range(cursor, len(linhas)):
            n, l, topo = linhas[i]
            a = norm(l)
            ok = a == alvo or (len(a) > 15 and alvo.startswith(a) and i + 1 < len(linhas)
                               and norm(l + linhas[i + 1][1]) == alvo)
            if ok:
                achados.append((nivel, aula, t, n, topo))
                cursor = i + 1
                break
    mapa = {}
    for k, (nivel, aula, t, n, _) in enumerate(achados):
        fim = len(pags)
        for nivel2, _, _, n2, topo2 in achados[k + 1:]:
            if nivel2 <= nivel:
                fim = max(n, n2 - 1 if topo2 else n2)
                break
        mapa.setdefault((aula, None if nivel == 1 else norm(t)), (t, n, fim))
    return mapa


def escolher(texto, lista):
    """Só ficam os cartões de escolha.txt (e os do teste modelo, ex-t*); sem o ficheiro, ficam todos."""
    if not lista.exists():
        return texto
    ids = set(re.findall(r"(?m)(?<!\S)ex-\S+", re.sub(r"(?m)^#.*", "", lista.read_text())))
    vistos = set()

    def um(m):
        vistos.add(m[1])
        return m[0] if m[1] in ids or m[1].startswith("ex-t") else ""

    texto = re.sub(r"(?ms)^:::: \{\.ex #(\S+).*?^::::$", um, texto)
    erros.extend(f"escolha.txt: {i} não existe" for i in sorted(ids - vistos))
    return texto


def ligar(texto, mapa, pdf_nome):
    def um(m):
        aula, titulo = m.group(1).strip(), (m.group(2) or "").strip()
        r = mapa.get((norm(aula), norm(titulo) if titulo else None))
        if not r:
            erros.append(f"onde ler: não encontro «{m.group(1)}/{titulo}» no resumo")
            return f"[{aula} · {titulo} (p. ?)]{{.ler .falta}}"
        _, ini, fim = r
        nome = f"{aula} · {titulo}" if titulo else aula
        pp = str(ini) if ini == fim else f"{ini}-{fim}"
        return f'[{nome} (p. {pp})](../{pdf_nome}#page={ini}){{.ler target="_blank"}}'
    return re.sub(r"\{\{ler:([^/{}]+)(?:/([^{}]+))?\}\}", um, texto)


def pandoc(texto, *args):
    r = subprocess.run(["pandoc", "-f", "markdown", *args], input=texto,
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"Erro do pandoc:\n{r.stderr}")
    if r.stderr.strip():
        print(r.stderr.strip(), file=sys.stderr)
        # fórmula que não passa a MathML ou bloco de árvore errado
        erros.extend(l for l in r.stderr.splitlines() if "WARNING" in l or "AVISO" in l)
    return r.stdout


def classes(no):
    return no["c"][0][1] if no.get("t") in ("Div", "Span") else (
        no["c"][0][1] if no.get("t") == "Link" else [])


def percorre(no):
    if isinstance(no, dict):
        if "t" in no:
            yield no
        for v in no.values():
            yield from percorre(v)
    elif isinstance(no, list):
        for v in no:
            yield from percorre(v)


def validar(ast):
    vistos = {}
    cartoes = [n for n in percorre(ast) if n.get("t") == "Div" and "ex" in classes(n)]
    for c in cartoes:
        ident = c["c"][0][0]
        dentro = list(percorre(c["c"][1]))
        if not ident:
            erros.append("há um cartão sem id")
        vistos[ident] = vistos.get(ident, 0) + 1
        if not any("sol" in classes(n) for n in dentro):
            erros.append(f"{ident}: cartão sem .sol")
        if not any("ler" in classes(n) for n in dentro):
            erros.append(f"{ident}: cartão sem «onde ler»")
        if any("ex" in classes(n) for n in dentro):
            erros.append(f"{ident}: tem outro cartão lá dentro (falta um :::: )")
    erros.extend(f"id repetido: {i} ({k} vezes)" for i, k in vistos.items() if k > 1)
    return len(cartoes)


CSS = """
:root{color-scheme:dark;--bg:#16171a;--fg:#e4e2dc;--mut:#9a9890;--line:#2e3036;--card:#1e2024;--acc:#8fb4e0;--ok:#5fbf86;--rev:#e0b36a}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 Charter,'Iowan Old Style',Georgia,serif}
a{color:var(--acc)}
main{max-width:860px;margin:0 auto;padding:24px 16px 80px}
header{position:sticky;top:0;background:var(--bg);border-bottom:1px solid var(--line);z-index:5}
header .in{max-width:860px;margin:0 auto;padding:10px 16px;display:flex;gap:6px 14px;align-items:center;flex-wrap:wrap}
h1{font:600 19px/1.2 Avenir,'Helvetica Neue',sans-serif;margin:0;flex:1 1 100%}
.prog,nav,.filtros{font:14px Avenir,sans-serif;color:var(--mut)}
.bar{height:6px;background:var(--line);border-radius:3px;width:160px;overflow:hidden}
.bar i{display:block;height:100%;background:var(--ok);width:0}
button{font:13px Avenir,sans-serif;background:none;color:var(--mut);border:1px solid var(--line);border-radius:12px;padding:1px 10px;cursor:pointer}
button[aria-pressed=true]{color:var(--bg);background:var(--acc);border-color:var(--acc)}
nav a{display:inline-block;margin:0 14px 4px 0;text-decoration:none}
h2{font:600 17px Avenir,sans-serif;margin:40px 0 12px;color:var(--acc);scroll-margin-top:110px}
h2 small{color:var(--mut);font-weight:400;margin-left:8px}
.guia{border-left:3px solid var(--acc);padding:2px 0 2px 14px;margin:0 0 16px}
.ex{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:12px 16px;margin:10px 0}
.ex.done{opacity:.55}
.ex.rev{border-color:var(--rev)}
.ex > p:first-of-type{font:600 15px Avenir,sans-serif;margin:0 0 6px;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.tag{font:12px Avenir,sans-serif;font-weight:400;color:var(--mut);border:1px solid var(--line);border-radius:4px;padding:0 6px}
.tag.ess{color:var(--ok)}
.ex button.rv{margin-left:auto}
.ex button.rv[aria-pressed=true]{background:var(--rev);border-color:var(--rev)}
.ex input[type=checkbox]{width:18px;height:18px;accent-color:var(--ok);cursor:pointer}
.ler{font:14px Avenir,sans-serif}
.falta{color:var(--rev)}
details.sol{margin-top:8px;border-top:1px dashed var(--line);padding-top:6px}
details.sol summary{cursor:pointer;color:var(--acc);font:14px Avenir,sans-serif}
details.sol[open] summary{margin-bottom:8px}
[hidden]{display:none!important}
math[display=block]{overflow-x:auto;max-width:100%}
table{border-collapse:collapse;margin:8px 0}
table.fitch{font-size:15px}
table.fitch td{padding:1px 6px;vertical-align:top}
table.fitch td.n{color:var(--mut);text-align:right;font:13px Menlo,monospace}
table.fitch td.b{width:10px;padding:0;border-left:1.5px solid var(--fg)}
table.fitch td.f.hyp span{border-bottom:1.5px solid var(--fg);padding-bottom:1px}
table.fitch td.j{color:var(--mut);font-size:14px;padding-left:18px;white-space:nowrap}
.tab,.arvore{overflow-x:auto;margin:8px 0}
.arvore svg{max-width:100%;height:auto;filter:invert(.9) hue-rotate(180deg)}
pre{background:#24262b;padding:8px;border-radius:6px;overflow-x:auto}
table:not(.fitch) td,table:not(.fitch) th{border:1px solid var(--line);padding:2px 8px;vertical-align:top}
"""

JS = """
const K=CHAVE;
let st={};try{st=JSON.parse(localStorage.getItem(K)||'{}')}catch(e){}
st.feito=st.feito||{};st.rever=st.rever||{};
const save=()=>{try{localStorage.setItem(K,JSON.stringify(st))}catch(e){}};
const main=document.querySelector('main'),exs=[...main.querySelectorAll('.ex')];
const el=(t,txt,c)=>{const x=document.createElement(t);if(txt)x.textContent=txt;if(c)x.className=c;return x;};
let filtro='tudo';
const blocos=[];let b=null;
[...main.children].forEach(n=>{
  if(n.tagName==='H2'){b={h:n,nos:[n],ex:[],s:el('small')};n.appendChild(b.s);blocos.push(b);}
  else if(b){b.nos.push(n);if(n.classList.contains('ex'))b.ex.push(n);}
});
blocos.forEach(b=>{const a=el('a',b.h.firstChild?b.h.textContent:'');a.href='#'+b.h.id;document.querySelector('nav').appendChild(a);});
function upd(){
  const n=exs.filter(e=>st.feito[e.id]).length;
  document.getElementById('cnt').textContent=n+' / '+exs.length+' feitos · '+exs.filter(e=>st.rever[e.id]).length+' para rever';
  document.querySelector('.bar i').style.width=(100*n/(exs.length||1))+'%';
  exs.forEach(e=>{e.classList.toggle('done',!!st.feito[e.id]);e.classList.toggle('rev',!!st.rever[e.id]);
    e.hidden=(filtro==='por fazer'&&!!st.feito[e.id])||(filtro==='para rever'&&!st.rever[e.id]);});
  blocos.forEach(b=>{
    b.s.textContent=b.ex.length?b.ex.filter(e=>st.feito[e.id]).length+'/'+b.ex.length:'';
    const vazio=filtro!=='tudo'&&!b.ex.some(e=>!e.hidden);
    b.nos.forEach(x=>{if(!x.classList.contains('ex'))x.hidden=vazio;});
  });
}
exs.forEach(ex=>{
  const s=ex.querySelector(':scope > div.sol');
  if(s){const d=el('details','','sol');d.appendChild(el('summary','Ver solução'));
    while(s.firstChild)d.appendChild(s.firstChild);s.replaceWith(d);}
  let t=ex.firstElementChild;
  if(!t||t.tagName!=='P'){t=el('p',ex.id);ex.prepend(t);}
  const cb=el('input');cb.type='checkbox';cb.title='Marcar como feito';cb.checked=!!st.feito[ex.id];
  cb.onchange=()=>{if(cb.checked)st.feito[ex.id]=1;else delete st.feito[ex.id];save();upd();};
  const nome=el('span');while(t.firstChild)nome.appendChild(t.firstChild);t.append(cb,nome);
  if(ex.dataset.teste)t.appendChild(el('span','treina '+ex.dataset.teste,'tag'));
  const r=el('button','rever','rv');r.type='button';r.setAttribute('aria-pressed',!!st.rever[ex.id]);
  r.onclick=()=>{if(st.rever[ex.id])delete st.rever[ex.id];else st.rever[ex.id]=1;r.setAttribute('aria-pressed',!!st.rever[ex.id]);save();upd();};
  t.appendChild(r);
});
['tudo','por fazer','para rever'].forEach(f=>{
  const x=el('button',f);x.type='button';x.setAttribute('aria-pressed',f===filtro);
  x.onclick=()=>{filtro=f;document.querySelectorAll('.filtros button').forEach(y=>y.setAttribute('aria-pressed',y===x));upd();};
  document.querySelector('.filtros').appendChild(x);
});
main.querySelectorAll('table:not(.fitch)').forEach(t=>{const d=el('div','','tab');t.replaceWith(d);d.appendChild(t);});
upd();
"""

TITULOS = {
    ("Logica", "treino2"): ("Lógica Computacional — treino para o 2.º teste (9 jan, 9h)",
                            "Treino 2.º teste LC", "lc-treino2"),
}


def main():
    args = [a for a in sys.argv[1:] if a != "--rascunho"]
    rascunho = "--rascunho" in sys.argv
    if len(args) != 3:
        sys.exit(__doc__)
    disc, pasta, saida = args
    fontes = sorted((ROOT / disc / ".fonte/testes" / pasta).glob("[0-9]*.md"))
    if not fontes:
        sys.exit("Não há ficheiros [0-9]*.md")
    resumo_pdf = ROOT / disc / f"RESUMO_{disc}.pdf"
    mapa = paginas(ROOT / disc / ".fonte" / f"RESUMO_{disc}.md", resumo_pdf)
    texto = escolher("\n\n".join(f.read_text() for f in fontes), fontes[0].parent / "escolha.txt")
    texto = re.sub(r"(?m)^# Bloco: *(.)", lambda m: "# " + m.group(1).upper(), texto)
    texto = ligar(texto, mapa, resumo_pdf.name)
    n = validar(json.loads(pandoc(texto, "-t", "json")))
    corpo = pandoc(
        texto, "-t", "html5", "--math-method=mathml", "--shift-heading-level-by=1",
        "--syntax-highlighting=none",
        "--lua-filter", str(TEMPLATE / "fitch.lua"),
        "--lua-filter", str(TEMPLATE / "tableau.lua"),
        "--lua-filter", str(TEMPLATE / "auto-align.lua"))
    for e in dict.fromkeys(erros):
        print(("AVISO: " if rascunho else "ERRO: ") + e, file=sys.stderr)
    if erros and not rascunho:
        sys.exit(f"{len(set(erros))} erros; nada escrito.")
    h1, titulo, chave = TITULOS.get((disc, pasta), (f"{disc} — treino", "Treino", f"{disc}-{pasta}"))
    destino = ROOT / disc / "Testes" / saida
    destino.write_text(
        '<!doctype html>\n<html lang="pt"><head><meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{titulo}</title><style>{CSS}</style></head>\n"
        f'<body><header><div class="in"><h1>{h1}</h1>\n'
        '<div class="bar"><i></i></div><span class="prog" id="cnt"></span>'
        '<span class="filtros"></span></div></header>\n'
        f"<main><nav></nav>\n{corpo}</main>\n"
        f"<script>{JS.replace('CHAVE', json.dumps(chave))}</script></body></html>\n")
    print(f"Gerado: {destino} ({n} cartões, {len(fontes)} ficheiros)")


if __name__ == "__main__":
    main()
