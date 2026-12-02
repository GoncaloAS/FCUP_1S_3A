# Quizrama

Quizzes de estudo para testes da FCUP: **Sistemas de Operações** (`index.html`, `teste2.html`) e **Redes de Comunicação — 1.º e 2.º testes** (`redes.html`, `redes2.html`) e **Tecnologias Web — 1.º e 2.º testes** (`tw.html`, `tw2.html`).

## Redes de Comunicação (Testes 1 e 2)

- `redes2.html` — 2.º teste (Cap. 3 Transporte e Cap. 4 até à fragmentação IP): 9 tópicos pela ordem de estudo (sem dependências para a frente): 121 de escolha múltipla e 22 de desenvolvimento das fichas 6–8 logo a seguir à matéria que usam; no fim, revisão com exames antigos (as do exame de 2025/26 estão dentro dos tópicos: `EXAME`). Ordem no `PLANO` de `tools/redes-guide/perguntas2.py` (corre no fim do `perguntas.py`, e gera também o `output-redes2.js` e os scripts do `redes2.html`).

- `redes.html` — 157 perguntas dos Capítulos 1–2 (matéria do 1.º teste), mais a escolha múltipla do teste modelo e treino da Parte II (cálculos e diagramas). Mostra a nota /20 com o desconto de 1/3 por errada.
- `guia_redes_teste1.html` — a matéria, gerada a partir do resumo de Redes; cada correção liga à secção certa.
- `guia_redes_teste2.pdf` — guia curto do 2.º teste, em linguagem simples; fonte: `tools/redes-guide/guia2.md` (cobre tudo o que o `redes2.html` pergunta).
- Para regenerar depois de o resumo mudar:

```bash
python3 tools/redes-guide/build.py      # guia + figuras + ids das secções
python3 tools/redes-guide/perguntas.py  # banco de perguntas (edita as perguntas aqui)
npm test
```

## Tecnologias Web (Teste 1)

- `tw.html` — 166 perguntas de escolha múltipla do 1.º teste (5 nov 2026): HTML, CSS, JavaScript (Temas 2–6 do resumo) e a 1.ª entrega do trabalho (Alquerque). Nota /20 com desconto de 1/3 por errada.
- `guia_tw_teste1.html` / `.pdf` — a matéria, gerada a partir do resumo e do enunciado do trabalho.
- `tw2.html` — 249 perguntas de escolha múltipla do 2.º teste: HTTP, AJAX/fetch, SSE e WebSockets, Web Storage, Canvas, Node.js, CGI (Temas 7–11) e a 2.ª entrega. Pela ordem da matéria, perguntas de pormenor (nomes exatos, valores por omissão, códigos) e de «o que faz este código». Banco em `tools/tecnologiasweb-guide/perguntas2.py`.
- `guia_tw_teste2.html` / `.pdf` — a matéria do 2.º teste (mesmo `build.py`).
- A certa está equilibrada pelas letras e não é a opção mais comprida mais vezes do que o acaso (o `npm test` recusa > 30%).

```bash
python3 tools/tecnologiasweb-guide/build.py
python3 tools/tecnologiasweb-guide/perguntas.py   # edita as perguntas aqui
npm test
```

## Sistemas de Operações

Quiz interactivo para estudar **Sistemas de Operações** (FCUP 2025/2026), com ~540 perguntas de exames anteriores e treinos estilo exame, organizadas por tópico (C, processos, escalonamento, sincronização, deadlocks, IPC, etc.). Persistência local de progresso, modo retry, heatmap de respostas e atalhos de teclado.

Inclui um **gerador de guia de estudo** em formato `.docx` (Word), construído a partir de módulos JavaScript — útil para imprimir ou ler offline.

## Stack

- HTML5 + CSS3 + JavaScript ES2020 vanilla — **sem framework, sem bundler**.
- Node.js v20+ — apenas necessário para correr os smoke tests e o gerador de `.docx`.
- 1 dependência npm: `docx` (usada só pelo gerador de guia).

## Como correr localmente

A app é estática — basta servir os ficheiros. Qualquer servidor HTTP serve.

```bash
# Opção 1 — abrir directamente
open index.html         # macOS
xdg-open index.html     # Linux

# Opção 2 — servidor local (recomendado para evitar restrições de CORS)
python3 -m http.server 8000
# depois: http://localhost:8000/
```

## Como correr os smoke tests

```bash
npm test               # corre os 4 smoke tests
npm run validate       # smoke tests + node --check em todos os .js
```

Os tests usam só `assert` built-in do Node, sem framework adicional. Verificam:

- estrutura das 538 entradas em `output.js` (banco de perguntas);
- IDs DOM e funções globais referenciados pelo HTML existem nos módulos JS;
- todos os `<script src=…>` e `<link href=…>` apontam para ficheiros que existem;
- o gerador `tools/os-guide` carrega e monta um Document válido.

## Como gerar o guia de estudo `.docx`

```bash
npm run build:guide
# output: OS_Improved_Study_Guide.docx (na raiz)
```

## Estrutura do projecto

Ver [ARCHITECTURE.md](ARCHITECTURE.md) para detalhe.

```
.
├── index.html                  # entry-point da app web
├── output.js                   # banco de perguntas (define o global ALL)
├── sistemas_operacoes_estudo__2_.html  # guia de estudo (linkado pelas explicações)
├── assets/
│   ├── css/                    # tokens / layout / components
│   └── js/                     # data, core, ui, quiz, keyboard, boot
├── tools/os-guide/             # gerador de guia em .docx
│   ├── theme.js, primitives.js, tables.js, diagrams.js
│   └── content/chapter-NN-*.js
├── tests/smoke/                # smoke tests (Node puro)
├── arquivo/so/                 # material de SO (slides, testes antigos, guia em .md)
├── ARCHITECTURE.md             # arquitetura e como contribuir
└── package.json, .gitignore
```

## Atalhos de teclado (na app)

- `1` `2` `3` `4` — selecciona opção A/B/C/D
- `←` `→` — pergunta anterior / seguinte
- `S` — skip (igual a `→`)
- `R` — refazer (apagar respostas dentro do filtro de tópico actual)
