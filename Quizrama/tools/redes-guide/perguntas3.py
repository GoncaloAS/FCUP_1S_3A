#!/usr/bin/env python3
"""
Quiz de Redes, 3.º teste (redes3.html), em modo HISTÓRIA: Camada de Rede depois da fragmentação
(endereçamento, DHCP, NAT, ICMP, IPv6, encaminhamento) e Camada de Ligação de Dados.

Ao contrário dos quizzes dos testes 1 e 2 (tópicos), aqui as perguntas são uma linha contínua: cada
pergunta parte do ponto onde a anterior acabou, e a correção da certa ENSINA a matéria (em linguagem
simples). Quem faz as perguntas todas pela ordem e lê as correções percorre a matéria inteira, pela
ordem dos slides, sem precisar do resumo. As de desenvolvimento usam a resolução do SOLUCOES_Redes.md.

Regras de sempre: posição da certa sorteada e equilibrada; a certa não é a opção mais comprida em mais
de 30% das perguntas; sem "todas/nenhuma das anteriores". Os textos escrevem-se em markdown (pandoc).

Gera: assets/js/data/questions-redes3/*.js, output-redes3.js, os <script> do redes3.html e
guia_redes_teste3.pdf (a mesma história, para ler de seguida). Corre no fim do perguntas2.py.
"""
import json, random, re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REDES = ROOT.parent / "Redes"
OUT = ROOT / "assets" / "js" / "data" / "questions-redes3"
FIG = ROOT / "assets" / "guia-redes"
GUIA = "guia_redes_teste1.html"   # o guia HTML tem o resumo cumulativo todo (as âncoras do "lê a teoria")
html_guia = (ROOT / GUIA).read_text()
TITULO = {i: re.sub(r"<[^>]+>", "", t).strip() for i, t in re.findall(r'<h[1-3] id="([^"]+)"[^>]*>(.*?)</h[1-3]>', html_guia, re.S)}
SOL = (REDES / ".fonte" / "SOLUCOES_Redes.md").read_text()

S = {
 "end": "endereços-sub-redes-e-máscaras", "sub": "subnetting-e-sub-redes-de-comprimento-variável",
 "lpm": "reenvio-o-encaixe-do-prefixo-mais-longo-passo-a-passo", "dhcp": "obter-endereços-dhcp-e-blocos-hierárquicos",
 "nat": "nat", "icmp": "icmp", "ipv6": "ipv6", "grafos": "grafos-custos-e-classificação",
 "dijkstra": "link-state-algoritmo-de-dijkstra", "dv": "distance-vector-bellman-ford", "as": "sistemas-autónomos",
 "rip": "intra-as-rip-e-ospf", "bgp": "inter-as-bgp", "bcast": "encaminhamento-para-difusão-broadcast",
 "lig": "serviços-da-camada-de-ligação", "erros": "deteção-e-correção-de-erros",
 "mac0": "ligações-de-difusão-e-o-protocolo-ideal", "tdma": "partição-do-canal-tdma-e-fdma",
 "aloha": "acesso-aleatório-aloha-e-csma", "turnos": "por-turnos-polling-e-passagem-de-testemunho",
 "arp": "endereços-mac-e-arp", "eth": "ethernet", "sw": "comutadores-e-vlans", "wifi": "redes-sem-fios-e-802.11",
}
for k, v in S.items():
    assert v in TITULO, f"secção {k} ({v}) não existe no guia"

def chk(a, b): assert abs(a - b) <= 1e-6 * max(1, abs(b)), (a, b)

# ── contas verificadas (as respostas numéricas das perguntas) ──
import ipaddress as ipa
def rede(ip, n): return str(ipa.ip_network(f"{ip}/{n}", strict=False))
assert rede("192.168.8.0", 22) == "192.168.8.0/22" and str(ipa.ip_network("192.168.8.0/22").broadcast_address) == "192.168.11.255"
assert ipa.ip_network("192.168.8.0/22").num_addresses - 2 == 1022
assert str(ipa.ip_network("0.0.0.0/23").netmask) == "255.255.254.0"
assert format(223, "08b") == "11011111"
assert ipa.ip_address("172.20.5.1").is_private and not ipa.ip_network("172.16.0.0/12").overlaps(ipa.ip_network("172.32.0.0/16"))
assert 50 + 1 + 2 == 53 and 2 ** 6 == 64
TAB = [("192.168.5.20", 32, "192.168.10.7"), ("192.168.1.0", 25, "192.168.10.5"), ("192.168.10.0", 24, "0.0.0.0"),
       ("192.168.0.0", 23, "192.168.10.7"), ("192.168.18.0", 23, "0.0.0.0"), ("192.168.64.0", 18, "192.168.10.5"),
       ("10.0.0.0", 8, "0.0.0.0"), ("127.0.0.0", 8, "0.0.0.0"), ("0.0.0.0", 0, "192.168.10.20")]
def salto(d):
    for p, n, g in TAB:
        if ipa.ip_address(d) in ipa.ip_network(f"{p}/{n}"): return g
assert salto("192.168.1.234") == "192.168.10.7" and salto("10.0.3.5") == "0.0.0.0"
assert 16 + 2 * 3 == 22   # Organização 3 de 200.23.16.0/20
def crc(D, G):
    r = len(G) - 1; x = int(D, 2) << r; g = int(G, 2)
    for i in range(x.bit_length() - 1, r - 1, -1):
        if x >> i & 1: x ^= g << (i - r)
    return format(x, f"0{r}b")
assert crc("101110", "1001") == "011"
chk((3 / 4) ** 3, 0.421875)
chk(2500 / 2e8 * 2 * 10e6, 250)
chk(3.5 * 512 * 10e-9, 17.92e-6)
chk(1 / (1 + 5 * 12.5 / 1200), 0.9504950495)
assert 2412 + 5 * (6 - 1) == 2437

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
    """Pergunta de desenvolvimento: resolução tirada do SOLUCOES_Redes.md (### num, alíneas #### (x))."""
    return dict(tipo="aberta", id=qid, sec=sec, num=num, alineas=alineas, texto=enunciado, lembrar=lembrar)

# ═══════════════════════ 1 · Um endereço para o portátil ═══════════════════════
cap("01-enderecos", "1 · Um endereço para o portátil",
 r"Chegas à faculdade e ligas o portátil. Antes de enviar seja o que for, ele precisa de um endereço IP. Este capítulo explica o que é esse endereço e como se lê.", [
 Q("H01", "end", r"O portátil tem uma placa Wi-Fi e uma placa de rede por cabo, e ligas as duas. Quantos endereços IP pode ter?",
   r"dois: um endereço por interface", [r"um só: o endereço identifica a máquina", r"nenhum: só os routers têm endereço IP", r"dois, e passa a reenviar pacotes entre as redes"],
   r"""Um endereço IP identifica uma **interface**, não uma máquina. Uma interface é a ligação de um aparelho a uma ligação física (uma placa de rede). Cada interface tem o seu endereço.

- Um *router* liga várias redes, por isso tem várias interfaces e vários endereços.
- Um terminal também pode ter várias (o teu portátil, com cabo e Wi-Fi). Mas **não reenvia** pacotes de uma para a outra: isso é trabalho de *router*.

Um endereço IPv4 tem **32 bits**. Escreve-se byte a byte, em decimal, separado por pontos: `223.1.1.1`.""",
   [r"O IP não identifica a máquina: identifica cada interface. Duas placas ligadas = dois endereços.",
    r"Os terminais também têm endereço IP; sem ele não podiam ser origem nem destino de um datagrama.",
    r"Ter duas interfaces não faz do portátil um router: um terminal não reenvia pacotes entre elas."],
   r"um endereço IP por interface (32 bits)."),
 Q("H02", "end", r"O teu endereço é `223.1.1.1`. Para o *router* trabalhar com ele, tem de o ver em binário. Como fica o primeiro byte, 223?",
   r"`11011111`", [r"`11011101`", r"`11101111`", r"`11011110`"],
   r"""Cada byte tem 8 bits, que valem (da esquerda para a direita) 128, 64, 32, 16, 8, 4, 2, 1. Para converter, tira o maior valor que cabe e repete:

$223 = 128 + 64 + 16 + 8 + 4 + 2 + 1$. Falta só o 32, por isso o 3.º bit é 0: `11011111`.

O endereço todo é `11011111 00000001 00000001 00000001`. É assim que o *router* o vê: as contas das próximas perguntas (máscaras, prefixos) fazem-se bit a bit.""",
   [r"`11011101` = 221: falta o 2.", r"`11101111` = 239: tem o 32 e falta o 16.", r"`11011110` = 222: falta o 1."],
   r"bits valem 128 64 32 16 8 4 2 1."),
 Q("H03", "end", r"O endereço divide-se em duas partes: os bits da esquerda (**prefixo**) e os da direita (**parte de máquina**). Que têm em comum as interfaces da mesma **sub-rede**?",
   r"o mesmo prefixo, e falam sem passar por um router", [r"a mesma parte de máquina, em routers diferentes", r"o mesmo endereço, partilhado por todas elas", r"o mesmo router, mesmo com prefixos diferentes"],
   r"""Uma **sub-rede** é um conjunto de interfaces com o **mesmo prefixo**. Essas interfaces comunicam **diretamente**, sem precisar de um *router* no meio.

- **Prefixo** (bits mais significativos): diz qual é a sub-rede.
- **Parte de máquina** (*host*, os restantes): distingue as interfaces dentro da sub-rede.

Escreve-se `223.1.1.0/24`: o `/24` diz que os primeiros 24 bits são o prefixo e os últimos 8 a parte de máquina. Todas as interfaces `223.1.1.x` estão nesta sub-rede.""",
   [r"Ao contrário: é o prefixo que é comum; a parte de máquina é o que as distingue.",
    r"Cada interface tem o seu endereço; duas iguais na mesma rede seriam um conflito.",
    r"Interfaces com prefixos diferentes estão em sub-redes diferentes, mesmo que liguem ao mesmo router."],
   r"sub-rede = mesmo prefixo = falam sem router."),
 Q("H04", "end", r"Na rede da faculdade há três *routers* ligados em triângulo, e cada um tem uma LAN com computadores. Quantas sub-redes há?",
   r"6", [r"3", r"4", r"9"],
   r"""Receita para contar sub-redes: **separa cada interface** do aparelho a que pertence. Ficam "ilhas" de interfaces ligadas entre si; cada ilha é uma sub-rede.

- As 3 LANs: 3 sub-redes.
- As 3 ligações entre *routers* (cada lado do triângulo): cada uma liga duas interfaces de *routers* diferentes, por isso também é uma ilha. Mais 3.

Total: **6**. O erro habitual é esquecer as ligações *router*–*router* (nos slides são `223.1.7.0/24`, `223.1.8.0/24` e `223.1.9.0/24`).""",
   [r"Só as LANs: faltam as 3 ligações entre routers, que também são sub-redes.",
    r"Não há uma sub-rede para o conjunto dos routers: cada ligação entre dois routers é uma sub-rede.",
    r"Os routers não formam sub-redes por si: são as ilhas de interfaces que contam (3 + 3)."],
   r"conta as ilhas, ligações router–router incluídas."),
 Q("H05", "end", r"O teu prefixo também se pode dar por uma **máscara**: 32 bits com $n$ uns à esquerda e zeros no resto. Qual é a máscara de um /23?",
   r"`255.255.254.0`", [r"`255.255.255.0`", r"`255.255.252.0`", r"`255.255.255.254`"],
   r"""Um /23 tem 23 uns: 8 + 8 + 7. Os dois primeiros bytes são 255. O terceiro tem 7 uns e um zero: `11111110` = 254. O último é 0. Máscara: `255.255.254.0`.

Valores de um byte com uns à esquerda: 128, 192, 224, 240, 248, 252, 254, 255 (1 a 8 uns).

**Para que serve:** o **endereço da sub-rede** é qualquer endereço dela **AND** a máscara, bit a bit. Os zeros da máscara "tapam" (mascaram) a parte de máquina e fica só o prefixo. É a conta que o *router* faz para decidir para onde envia cada pacote (capítulo 3).""",
   [r"`255.255.255.0` é /24 (24 uns).", r"`255.255.252.0` é /22: o 3.º byte `11111100` só tem 6 uns.", r"`255.255.255.254` é /31: tem 31 uns."],
   r"/n = n uns; rede = endereço AND máscara."),
 Q("H06", "end", r"Numa sub-rede, o endereço mais alto (parte de máquina toda a 1) é o **broadcast dirigido**: chega a todas as máquinas dela. Qual é o de `192.168.8.0/22`?",
   r"`192.168.11.255`", [r"`192.168.8.255`", r"`192.168.12.255`", r"`192.168.11.254`"],
   r"""Pões a parte de máquina toda a 1. Isso é fazer **prefixo OR máscara invertida**.

1. Máscara /22: `255.255.252.0`. Invertida: `0.0.3.255` (o 3.º byte `11111100` invertido é `00000011` = 3).
2. Prefixo OR invertida: 3.º byte `00001000` (8) OR `00000011` = `00001011` = 11; 4.º byte 0 OR 255 = 255.
3. *Broadcast*: `192.168.11.255`.

Atalho em decimal: $255.255.255.255 - \text{máscara} + \text{prefixo}$, byte a byte: $0.0.3.255 + 192.168.8.0 = 192.168.11.255$.

A sub-rede vai de `192.168.8.0` a `192.168.11.255`: um /22 tem 4 vezes o tamanho de um /24.""",
   [r"Seria o broadcast de 192.168.8.0/24. Um /22 abrange 4 terceiros bytes: 8, 9, 10 e 11.",
    r"192.168.12.0 já é de outra sub-rede /22 (a seguinte).",
    r"Esse é o último endereço que se pode dar a uma máquina, não o broadcast."],
   r"broadcast = prefixo OR máscara invertida."),
 Q("H07", "end", r"Então, quantas máquinas (interfaces) pode ter a sub-rede `192.168.8.0/22`?",
   r"1022", [r"1024", r"1023", r"254"],
   r"""A parte de máquina tem $32 - 22 = 10$ bits: $2^{10} = 1024$ endereços. Dois estão **reservados** e não se dão a nenhuma interface:

- o **endereço da sub-rede** (parte de máquina a 0, aqui `192.168.8.0`). É reservado por razões históricas: sistemas antigos usavam-no como *broadcast*;
- o **broadcast dirigido** (parte de máquina a 1, `192.168.11.255`).

Sobram $2^{10} - 2 = 1022$. Regra geral: **num /n há $2^{32-n} - 2$ endereços atribuíveis.**""",
   [r"1024 é o total de endereços; dois deles estão reservados.", r"Só tira um: falta o endereço da própria sub-rede.", r"254 é o de um /24 (8 bits de máquina); aqui são 10."],
   r"atribuíveis = 2^(32−n) − 2."),
 Q("H08", "end", r"Antigamente não havia /n à escolha: o prefixo dependia da **classe** do endereço, dada pelos primeiros bits. Que classe era `150.1.2.3`?",
   r"B", [r"A", r"C", r"D"],
   r"""150 em binário começa por `10`. As classes:

| classe | começa por | prefixo | gama |
|:--|:--|:--|:--|
| A | `0` | /8 | 0 a 127 |
| B | `10` | /16 | 128 a 191 |
| C | `110` | /24 | 192 a 223 |
| D | `1110` | *multicast* | 224 a 239 |
| E | `1111` | reservada | 240 a 255 |

150 está entre 128 e 191: classe **B**, prefixo /16. Hoje usa-se o **CIDR** (*Classless Inter-Domain Routing*): o prefixo `a.b.c.d/n` tem qualquer comprimento, e as classes só sobrevivem nos nomes ("uma classe C" = um /24).""",
   [r"A classe A só vai até 127 (primeiro bit 0).", r"A classe C começa em 192 (primeiros bits 110).", r"A classe D (224 a 239) é para multicast."],
   r"A 0–127, B 128–191, C 192–223."),
 Q("H09", "end", r"Em casa, o teu portátil recebe endereços como `192.168.1.23`. São endereços **privados**: nunca circulam na Internet pública. Qual destes também é privado?",
   r"`172.20.5.1`", [r"`172.32.0.1`", r"`192.169.1.1`", r"`11.0.0.1`"],
   r"""Os blocos privados são três (mais um de autoconfiguração):

- `10.0.0.0/8` (10.x.x.x);
- `172.16.0.0/12` (de 172.**16** a 172.**31**);
- `192.168.0.0/16` (192.168.x.x);
- `169.254.0.0/16`, só para autoconfiguração.

`172.20.5.1` está no bloco `172.16/12`. Como nunca saem para a Internet, qualquer rede os pode usar (mil casas podem ter todas `192.168.1.x`) sem gastar endereços públicos e sem conflitos. Para falarem com a Internet, precisam de um NAT (capítulo 5).

Outros endereços especiais: `127.0.0.0/8` é o ***loopback*** (a própria máquina), e `0.0.0.0` como origem quer dizer "ainda não tenho endereço" (capítulo 4).""",
   [r"O bloco 172.16/12 acaba em 172.31; 172.32 já é público.", r"O bloco privado é 192.168/16; 192.169 é público.", r"O bloco privado é 10/8; 11.x é público."],
   r"privados: 10/8, 172.16–31, 192.168/16."),
])

# ═══════════════════════ 2 · Dividir um bloco ═══════════════════════
cap("02-subnetting", "2 · Dividir um bloco de endereços",
 r"Agora és o administrador. Tens um bloco de endereços e várias LANs para numerar. Como o divides?", [
 Q("H10", "sub", r"Tens `192.228.17.0/24` e queres **4 sub-redes iguais**. Que prefixos ficam?",
   r"/26: `.0`, `.64`, `.128` e `.192`", [r"/28: `.0`, `.16`, `.32` e `.48`", r"/26: `.0`, `.63`, `.127` e `.191`", r"/25: `.0`, `.64`, `.128` e `.192`"],
   r"""Para dividir um /n em $2^k$ partes, **"roubas" $k$ bits à parte de máquina** e passas a ter um /(n+k). Para 4 = $2^2$ partes, roubas 2 bits: /26.

Os 2 bits roubados são os primeiros do último byte: `00`, `01`, `10`, `11`. Isso dá `.0` (`00000000`), `.64` (`01000000`), `.128` (`10000000`) e `.192` (`11000000`). Cada sub-rede tem 64 endereços.

Do mesmo modo: 2 × /25 (`.0`, `.128`) ou 8 × /27 (`.0`, `.32`, `.64`, ..., `.224`).""",
   [r"/28 dá 16 sub-redes de 16 endereços; essas são as 4 primeiras, e sobrava quase tudo.",
    r"Esses são os broadcasts das sub-redes anteriores; as sub-redes começam em .0, .64, .128 e .192.",
    r"Um /25 só dá 2 sub-redes (de 128 endereços)."],
   r"k bits roubados → 2^k sub-redes /(n+k)."),
 Q("H11", "sub", r"As sub-redes não têm de ter todas o mesmo tamanho (sub-redes de **comprimento variável**). Qual destas divisões de `192.228.17.0/24` para 3 LANs é válida?",
   r"`.0/25`, `.128/26` e `.192/26`", [r"`.0/26`, `.32/26` e `.128/25`", r"`.0/25`, `.64/26` e `.128/26`", r"`.0/25`, `.128/25` e `.192/26`"],
   r"""Duas regras: **cada bloco de $2^k$ endereços começa num múltiplo de $2^k$**, e os blocos **não se sobrepõem**.

- `.0/25` vai de .0 a .127.
- `.128/26` vai de .128 a .191 (128 é múltiplo de 64).
- `.192/26` vai de .192 a .255.

Cobrem o /24 sem buracos nem sobreposições. É o exemplo dos slides: partiu-se em duas metades, uma para a LAN 1, e a outra partiu-se outra vez em duas. Poupa endereços (cada LAN leva o que precisa). O custo: mais sub-redes, menos endereços em cada uma.""",
   [r"32 não é múltiplo de 64: um /26 não pode começar em .32.",
    r".64/26 (.64 a .127) está dentro de .0/25 (.0 a .127): sobrepõem-se.",
    r".192/26 está dentro de .128/25 (.128 a .255): sobrepõem-se."],
   r"bloco 2^k começa num múltiplo de 2^k; sem sobreposições."),
 Q("H12", "sub", r"Uma LAN tem **50 computadores** e liga a um *router*. Qual é o bloco mais pequeno que serve?",
   r"/26 (64 endereços)", [r"/27 (32 endereços)", r"/25 (128 endereços)", r"/24 (256 endereços)"],
   r"""Receita para cada rede:

1. Conta: máquinas + interfaces de *router* + 2 reservados = $50 + 1 + 2 = 53$.
2. Arredonda para cima até uma potência de 2: **64** = $2^6$.
3. 6 bits de máquina: prefixo $32 - 6 = $ **/26**.

Com várias redes: **ordena-as da maior para a menor e dá-lhes blocos seguidos**, desde o início do bloco que tens. Assim cada uma começa automaticamente num múltiplo do seu tamanho.""",
   [r"32 endereços não chegam para 53.", r"128 chega, mas desperdiça; o mais pequeno que serve é 64.", r"256 chega, mas é 4 vezes o necessário."],
   r"máquinas + routers + 2 → potência de 2."),
 Q("H13", "sub", r"Na receita, porque se atribuem os blocos **da maior rede para a menor**?",
   r"assim cada bloco calha num múltiplo do seu tamanho", [r"assim as redes maiores ficam com os endereços mais baixos, que são mais rápidos", r"porque o DHCP só funciona com as redes grandes no início do bloco", r"porque o router lê a tabela pela ordem dos endereços"],
   r"""Um bloco de 64 tem de começar em 0, 64, 128 ou 192. Se pusesses primeiro um bloco de 32 (de .0 a .31), o seguinte de 64 já não podia começar em .32: tinha de saltar para .64 e perdias .32 a .63.

Do maior para o menor, cada bloco começa onde o anterior acabou, e esse ponto é sempre múltiplo do tamanho seguinte (porque os tamanhos anteriores são múltiplos dele). Não se perdem endereços pelo caminho.""",
   [r"Todos os endereços são igualmente rápidos; a ordem é só para os blocos encaixarem.",
    r"O DHCP não depende da ordem das sub-redes no bloco.",
    r"O router procura pelo prefixo mais longo, não pela ordem dos endereços."],
   r"do maior para o menor = blocos alinhados, sem buracos."),
 Q("H14", "sub", r"Falta numerar a **ligação entre dois routers**. Qual é o prefixo mais longo (o bloco mais pequeno) que serve?",
   r"/30", [r"/31", r"/32", r"/29"],
   r"""A ligação tem 2 interfaces. Com a receita: $2 + 2$ reservados $= 4$ endereços, ou seja 2 bits de máquina: **/30**.

É também a resposta da Ficha 9: numa sub-rede de acesso múltiplo, a parte de máquina tem de ter **pelo menos 2 bits**. Com 1 bit só havia 2 endereços, e os dois seriam reservados (rede e *broadcast*).""",
   [r"Um /31 tem 2 endereços, e os dois seriam reservados (rede e broadcast).", r"Um /32 é uma só máquina: serve para rotas, não para uma ligação.", r"Um /29 (8 endereços) também serve, mas não é o mais pequeno."],
   r"ligação entre 2 routers = /30."),
 A("D-F92a", "sub", "F9.2", ["(a)"],
   r"**Ficha 9, Ex. 2a.** Uma empresa tem 4 departamentos: A com 10 máquinas, B com 19, C com 71 e D com 37. Tem a rede `193.136.37.0/24` para dividir. Atribui endereços e máscaras às sub-redes.",
   r"máquinas + router + 2 → potência de 2 → da maior para a menor."),
])

# ═══════════════════════ 3 · Para onde vai o pacote? ═══════════════════════
cap("03-prefixo-mais-longo", "3 · Para onde vai o pacote?",
 r"Já tens endereço e já sabes ler prefixos. Envias um pacote. O que faz cada router com ele?", [
 Q("H15", "lpm", r"O *router* tem duas entradas: `200.23.16.0/20` (interface 1) e `200.23.18.0/23` (interface 2). Chega um pacote para `200.23.18.5`. Por onde sai?",
   r"interface 2: o /23 é o prefixo mais longo que encaixa", [r"interface 1: o /20 aparece primeiro e cobre mais", r"pelas duas, porque encaixa nas duas", r"por nenhuma: um destino não pode encaixar em dois prefixos"],
   r"""A tabela não tem uma linha por endereço (há mais de 4 mil milhões). Tem **prefixos**, que agrupam endereços com a mesma saída. Um destino pode caber em vários. Usa-se o **encaixe do prefixo mais longo** (*longest prefix matching*): o mais **específico**.

Aqui: `200.23.18.5` AND /20 = `200.23.16.0` (encaixa), e AND /23 = `200.23.18.0` (encaixa). Ganha o /23, que tem mais bits.

A ideia: o /20 é a regra geral ("tudo o que é 200.23.16 a 200.23.31 vai por 1"), e o /23 é a exceção para uma parte dele.""",
   [r"Não conta a ordem nem o tamanho: ganha o mais específico (mais bits).",
    r"O pacote vai só por uma saída: a do prefixo mais longo.",
    r"Pode, e é normal: é por isso que existe a regra do mais longo."],
   r"vários prefixos encaixam → ganha o mais longo."),
 Q("H16", "lpm", r"Uma implementação simples ordena a tabela por **comprimento de prefixo decrescente** e testa as entradas de cima para baixo. Porquê essa ordem?",
   r"assim, a primeira entrada que encaixa já é a mais longa", [r"assim a rota default fica no topo e é testada primeiro", r"assim, as entradas mais usadas ficam primeiro", r"assim, cada pacote encaixa numa só entrada"],
   r"""Para cada pacote, o *router*:

1. tira o **endereço de destino** do cabeçalho;
2. para cada entrada, faz **destino AND máscara** e compara com o prefixo da entrada;
3. se forem iguais, encaixa: o próximo salto é a ***gateway*** da entrada. Se a *gateway* for `0.0.0.0`, a rede está ligada diretamente, e o próximo salto é o **próprio destino**.

Com a tabela ordenada do /32 para o /0, a primeira que encaixa é a mais longa, e pode parar logo. A rota *default* (/0) fica no fim.""",
   [r"Ao contrário: a default (/0) é a mais curta e fica no fim, para só apanhar o que sobra.",
    r"A ordem é pelo comprimento do prefixo, não pelo uso.",
    r"Um pacote pode encaixar em várias; a ordem só garante que a primeira é a certa."],
   r"ordenar por /n decrescente → 1.º encaixe = o mais longo."),
 Q("H17", "lpm", r"""Esta é a tabela de um *router* Linux (`netstat -nr`):

| Destination | Gateway | Genmask | Flags | Iface |
|:--|:--|:--|:--|:--|
| 192.168.5.20 | 192.168.10.7 | 255.255.255.255 | UGH | eth1 |
| 192.168.1.0 | 192.168.10.5 | 255.255.255.128 | UG | eth1 |
| 192.168.10.0 | 0.0.0.0 | 255.255.255.0 | U | eth1 |
| 192.168.0.0 | 192.168.10.7 | 255.255.254.0 | UG | eth1 |
| 192.168.18.0 | 0.0.0.0 | 255.255.254.0 | U | eth0 |
| 192.168.64.0 | 192.168.10.5 | 255.255.192.0 | UG | eth1 |
| 10.0.0.0 | 0.0.0.0 | 255.0.0.0 | U | ppp0 |
| 127.0.0.0 | 0.0.0.0 | 255.0.0.0 | U | lo |
| 0.0.0.0 | 192.168.10.20 | 0.0.0.0 | UG | eth1 |

Qual é o próximo salto para `192.168.1.234`?""",
   r"`192.168.10.7`", [r"`192.168.10.5`", r"`192.168.1.234`", r"`192.168.10.20`"],
   r"""Destino `192.168.1.234`. Os dois primeiros bytes passam iguais; só mudam o 3.º e o 4.º. Entrada a entrada:

1. Máscara `.255.255`: dá `192.168.1.234` ≠ `192.168.5.20`.
2. Máscara `.255.128`: 4.º byte 234 = `11101010` AND `10000000` = 128. Dá `192.168.1.128` ≠ `192.168.1.0`. **Não encaixa**: esta entrada só cobre .1.0 a .1.127.
3. Máscara `.255.0`: dá `192.168.1.0` ≠ `192.168.10.0`.
4. Máscara `.254.0`: 3.º byte 1 = `00000001` AND `11111110` = 0. Dá `192.168.0.0` = `192.168.0.0`. **Encaixa.**

Próximo salto: a *gateway* da 4.ª entrada, `192.168.10.7`, pela `eth1`.""",
   [r"É a gateway da entrada .1.0/25, mas 234 > 127: essa entrada não encaixa.",
    r"Seria o próximo salto se a gateway fosse 0.0.0.0 (rede direta); aqui é 192.168.10.7.",
    r"A default só se usa se nenhuma outra encaixar; a 4.ª encaixa."],
   r"AND entrada a entrada; cuidado com as máscaras a meio do byte."),
 Q("H18", "lpm", r"Na mesma tabela, para `10.0.3.5` encaixa `10.0.0.0/8`, com *gateway* `0.0.0.0` e interface `ppp0`. Qual é o próximo salto?",
   r"o próprio `10.0.3.5`, pela `ppp0`", [r"o endereço `0.0.0.0`, pela `ppp0`", r"a rota default, `192.168.10.20`", r"o primeiro endereço da rede, `10.0.0.1`"],
   r"""*Gateway* `0.0.0.0` quer dizer **"sem *gateway*"**: a rede está **diretamente ligada** àquela interface. O *router* entrega o pacote ao próprio destino, `10.0.3.5`.

As ***flags*** dizem o mesmo:

- **U**: a rota está ativa (*up*);
- **G**: usa *gateway*. Sem G, a rede é direta;
- **H**: a rota é para uma só máquina (/32, *host*).

As redes diretamente ligadas são as entradas sem G: `192.168.10.0/24` (eth1), `192.168.18.0/23` (eth0), `10.0.0.0/8` (ppp0) e `127.0.0.0/8` (lo).""",
   [r"0.0.0.0 não é um endereço de destino: na coluna gateway quer dizer “ligação direta”.",
    r"A default só entra quando nada encaixa; aqui encaixa o /8.",
    r"O pacote vai para o destino, não para outro endereço da rede."],
   r"gateway 0.0.0.0 = direto: o salto é o destino."),
 Q("H19", "lpm", r"E as duas linhas especiais: `0.0.0.0` com máscara `0.0.0.0`, e `127.0.0.0/8`. Para que servem?",
   r"rota default e interface de loopback", [r"broadcast local e rede privada", r"rota para o router e rota para o DHCP", r"rede ainda sem endereço e broadcast dirigido"],
   r"""- **`0.0.0.0/0` (rota *default*)**: o AND com a máscara `0.0.0.0` dá sempre `0.0.0.0`, por isso **encaixa em tudo**. Mas é o prefixo mais curto (0 bits), por isso só se usa quando **mais nenhuma** encaixa. Envia para a *gateway* `192.168.10.20` tudo o que o *router* não conhece. Um cliente com um só ISP pode ter só esta rota para fora.
- **`127.0.0.0/8` (*loopback*)**: uma interface lógica, `lo`. Programas na mesma máquina falam por TCP/IP através dela, mesmo sem rede (`127.0.0.1`).""",
   [r"O broadcast local é 255.255.255.255 e 127/8 não é um bloco privado.",
    r"Nenhuma das duas é específica do router ou do DHCP.",
    r"0.0.0.0 como origem quer dizer “sem endereço”, mas na tabela com máscara 0 é a default."],
   r"/0 = default (apanha o resto); 127/8 = a própria máquina."),
 A("D-F84c", "lpm", "F8.4", ["(c)", "(b)"],
   r"**Ficha 8, Ex. 4.** Com a tabela da pergunta anterior: (b) escreve em CIDR as redes a que o *router* está diretamente ligado; (c) qual é o próximo salto para `194.117.24.32`, `10.0.3.5`, `192.168.72.4` e `192.168.1.214`?",
   r"AND entrada a entrada, de cima para baixo; gateway 0.0.0.0 = o destino."),
])

# ═══════════════════════ 4 · Pedir um endereço ═══════════════════════
cap("04-dhcp", "4 · Pedir um endereço: DHCP e o bloco do ISP",
 r"Voltamos ao portátil: quem lhe deu o endereço quando o ligaste? E de onde vem o prefixo da faculdade?", [
 Q("H20", "dhcp", r"Ninguém configurou o teu portátil à mão: o endereço veio do **DHCP**. Porque é que o DHCP só “empresta” o endereço por um tempo?",
   r"para reutilizar os endereços de quem já saiu", [r"para o endereço mudar e o portátil ficar mais seguro", r"porque o endereço é pago por hora ao ISP", r"porque o router esquece as rotas ao fim desse tempo"],
   r"""Há duas maneiras de um terminal ter endereço: **à mão** (num ficheiro, no painel do Windows, com o `nmtui` no Linux), ou pelo **DHCP** (*Dynamic Host Configuration Protocol*), que o dá quando o terminal se liga ("*plug-and-play*").

O endereço é **alugado** por um tempo (*lifetime*) e o aluguer pode renovar-se. Assim:

- o endereço só está ocupado enquanto o terminal está ligado, e depois volta para outros;
- serve bem quem entra na rede por pouco tempo (utilizadores móveis).

Além do endereço, o servidor costuma dar a máscara, a *gateway* e o servidor de DNS.""",
   [r"O objetivo do aluguer é reutilizar endereços, não mudar endereços por segurança.",
    r"O aluguer é entre o terminal e o servidor DHCP da rede; não há cobrança por hora.",
    r"O aluguer é do endereço do terminal, não das rotas dos routers."],
   r"DHCP: endereço alugado, renovável, reutilizável."),
 Q("H21", "dhcp", r"Por que ordem vão as 4 mensagens do DHCP?",
   r"discover → offer → request → ACK", [r"request → offer → discover → ACK", r"discover → request → offer → ACK", r"offer → discover → ACK → request"],
   r"""1. ***Discover***: o cliente **difunde** "há algum servidor DHCP?".
2. ***Offer***: um servidor responde "posso dar-te `223.1.2.4`, por 3600 s".
3. ***Request***: o cliente pede esse endereço.
4. ***ACK***: o servidor confirma: o endereço é do cliente.

Todas levam o mesmo ***transaction ID***, para o cliente ligar cada resposta ao seu pedido. O DHCP corre sobre **UDP**: o servidor na porta **67**, o cliente na **68**.""",
   [r"O cliente começa por procurar servidores (discover); só pede depois de ter uma oferta.",
    r"O cliente só pode pedir (request) um endereço que lhe foi oferecido (offer).",
    r"A oferta responde a um discover, e o ACK vem no fim, depois do request."],
   r"discover, offer, request, ACK (UDP 67/68)."),
 Q("H22", "dhcp", r"O *discover* vai num datagrama IP. Que endereços de origem e destino leva?",
   r"origem `0.0.0.0`, destino `255.255.255.255`", [r"origem `255.255.255.255`, destino `0.0.0.0`", r"origem `0.0.0.0`, destino o IP do servidor DHCP", r"origem o IP antigo, destino `127.0.0.1`"],
   r"""- **`0.0.0.0`** só se usa como **origem**: quer dizer "ainda não tenho endereço IP". É mesmo o caso: o cliente está a pedir um.
- **`255.255.255.255`** é o ***broadcast* local**: chega a todos os nós da ligação. O cliente não sabe onde está o servidor, por isso envia para todos.

Com as portas: origem `0.0.0.0:68`, destino `255.255.255.255:67`. O *request* também vai em *broadcast*: pode ter havido várias ofertas, e assim todos os servidores ficam a saber qual foi escolhida.""",
   [r"Trocado: 255.255.255.255 é destino (todos) e 0.0.0.0 é origem (sem endereço).",
    r"O cliente ainda não sabe o IP do servidor: é por isso que difunde.",
    r"127.0.0.1 é a própria máquina; o pedido tem de sair para a rede."],
   r"0.0.0.0 = sem endereço (origem); 255.255.255.255 = todos (destino)."),
 Q("H23", "dhcp", r"E a faculdade, de onde tirou o seu prefixo? Do ISP, que lhe deu um pedaço do seu bloco. O ISP tem `200.23.16.0/20` e dá a cada organização um /23. Qual é o bloco da Organização 3 (contando da 0)?",
   r"`200.23.22.0/23`", [r"`200.23.19.0/23`", r"`200.23.24.0/23`", r"`200.23.22.0/20`"],
   r"""Do /20 para /23 há 3 bits a mais: **8 organizações**, numeradas por esses 3 bits. No 3.º byte, os 4 primeiros bits são do ISP (`0001`) e os 3 seguintes da organização. Cada /23 ocupa 2 valores do 3.º byte.

Organização $k$: 3.º byte $16 + 2k$.

| organização | 0 | 1 | 2 | 3 | ... | 7 |
|:--|:--|:--|:--|:--|:--|:--|
| bloco | 16.0/23 | 18.0/23 | 20.0/23 | **22.0/23** | ... | 30.0/23 |

O prefixo de uma organização é **mais longo** que o do ISP e está dentro dele. Os blocos dos ISPs vêm da **ICANN**, que também gere o DNS.""",
   [r"Somar só 3 esquece que cada /23 ocupa 2 valores do 3.º byte; 19 nem é múltiplo de 2.", r"24 é a Organização 4.", r"O bloco é um /23, não um /20 (esse é o do ISP)."],
   r"organização k = 16 + 2k no 3.º byte."),
 Q("H24", "dhcp", r"O ISP anuncia à Internet só `200.23.16.0/20`, e não os 8 blocos. Mas a Organização 1 mudou para outro ISP, que anuncia `200.23.18.0/23`. Para onde vai um pacote para `200.23.18.9`?",
   r"para o ISP novo: o /23 é mais específico", [r"para o ISP antigo: o /20 foi anunciado primeiro", r"para os dois ISPs, metade do tráfego cada", r"para nenhum, até a Organização 1 mudar de endereços"],
   r"""**Agregação de rotas**: o endereçamento hierárquico deixa o ISP anunciar um só prefixo para todas as organizações ("envia-me tudo o que é `200.23.16.0/20`"). As tabelas da Internet ficam muito mais pequenas.

Quando uma organização muda de ISP sem mudar de endereços, o ISP novo anuncia uma **rota mais específica**, `200.23.18.0/23`. Na Internet, o destino `200.23.18.9` encaixa nos dois anúncios, e o **prefixo mais longo** ganha: vai para o ISP novo. É a mesma regra do capítulo 3.""",
   [r"O que conta é o comprimento do prefixo, não a ordem dos anúncios.", r"O encaixe dá uma só rota, a mais longa.", r"Funciona sem mudar de endereços, precisamente por causa do prefixo mais longo."],
   r"agregar; a exceção mais específica ganha."),
])

# ═══════════════════════ 5 · NAT ═══════════════════════
cap("05-nat", "5 · Um só endereço para a casa toda: NAT",
 r"Em casa, os teus aparelhos têm endereços privados (`192.168.1.x`), que não podem sair para a Internet. Mesmo assim, navegas. Quem resolve isso é o NAT.", [
 Q("H25", "nat", r"A rede de casa é `10.0.0.0/24` e o *router* tem o endereço público `138.76.29.7`. Que endereço de origem vê um servidor na Internet nos pacotes de qualquer aparelho de casa?",
   r"`138.76.29.7`, com portas diferentes", [r"o privado de cada aparelho, `10.0.0.x`", r"`138.76.29.7`, sempre com a mesma porta", r"`10.0.0.0`, o endereço da rede de casa"],
   r"""O **NAT** (*Network Address Translation*) faz a rede de casa parecer, vista de fora, **um só endereço IP**. Todos os datagramas que saem levam a origem `138.76.29.7`. Para os distinguir, cada conexão leva uma **porta de origem diferente**. Lá dentro, os datagramas têm origem ou destino em `10.0.0.0/24`.

Vantagens:

- basta um endereço do ISP, não uma gama;
- os endereços de dentro podem mudar sem avisar ninguém;
- pode mudar-se de ISP sem mexer nos endereços de dentro;
- os aparelhos de dentro não são endereçáveis de fora, o que ajuda na segurança.""",
   [r"Os endereços privados nunca saem: o NAT troca-os pelo público.",
    r"Com a mesma porta, as respostas de várias conexões misturavam-se; é a porta que as separa.",
    r"10.0.0.0 é o endereço da sub-rede, que nem se atribui; e é privado."],
   r"vista de fora, a casa é um IP; as portas separam as conexões."),
 Q("H26", "nat", r"O portátil `10.0.0.1:3345` pede uma página a `128.119.40.186:80`. O NAT traduziu a origem para `138.76.29.7:5001`. Com que destino chega a resposta ao portátil?",
   r"`10.0.0.1:3345`, traduzido pela tabela do NAT", [r"`138.76.29.7:5001`, sem tradução", r"`10.0.0.1:5001`, só com o IP traduzido", r"`128.119.40.186:80`, o próprio servidor"],
   r"""Os quatro passos:

| passo | onde | origem | destino |
|:--|:--|:--|:--|
| 1. o portátil envia | casa | 10.0.0.1:3345 | 128.119.40.186:80 |
| 2. o NAT troca a origem e guarda a tradução | Internet | 138.76.29.7:5001 | 128.119.40.186:80 |
| 3. chega a resposta | Internet | 128.119.40.186:80 | 138.76.29.7:5001 |
| 4. o NAT troca o destino pela tabela | casa | 128.119.40.186:80 | 10.0.0.1:3345 |

A **tabela de NAT** guarda `138.76.29.7, 5001` ↔ `10.0.0.1, 3345`. O NAT só mexe no lado privado: a origem quando sai, o destino quando entra. O servidor nunca muda.""",
   [r"Esse é o destino na Internet (passo 3); o NAT traduz antes de entregar em casa.",
    r"Traduz o IP e a porta (NAT com tradução de portas).",
    r"Esse é o servidor, que é a origem da resposta."],
   r"sai: troca a origem; entra: troca o destino."),
 Q("H27", "nat", r"Quantas conexões em simultâneo aguenta um único endereço público com NAT?",
   r"mais de 60 000, porque as portas têm 16 bits", [r"256, porque o último byte do IP tem 8 bits", r"uma por cada aparelho da rede de casa", r"254, porque dois endereços são reservados"],
   r"""Cada conexão é distinguida pela **porta** do lado público. As portas têm **16 bits**: $2^{16} = 65\,536$ valores. Tirando as que estão reservadas, ficam **mais de 60 000** conexões com um só endereço WAN.""",
   [r"O que se multiplexa são as portas (16 bits), não os bytes do IP.", r"Um aparelho pode ter muitas conexões ao mesmo tempo, cada uma com a sua porta.", r"Os 2 reservados são de uma sub-rede, não têm nada a ver com o NAT."],
   r"portas de 16 bits → >60 000 conexões."),
 Q("H28", "nat", r"Nos slides, o NAT é “controverso”. Qual é uma das críticas?",
   r"o router mexe nas portas, que são de transporte", [r"o router passa a ler o conteúdo das páginas web", r"o NAT obriga cada aparelho a ter um IP público", r"o NAT impede o portátil de usar o DHCP em casa"],
   r"""Três críticas:

1. **Viola as camadas**: um *router* só devia processar até à camada de **rede**, e o NAT reescreve **portas**, que são do **transporte**.
2. **Viola o princípio extremo-a-extremo**: quem escreve aplicações (por exemplo, P2P) tem de contar com ele.
3. A falta de endereços devia resolver-se com o **IPv6** (capítulo 6), não com um remendo.""",
   [r"O NAT só reescreve cabeçalhos IP e de transporte; não lê os dados da aplicação.", r"É ao contrário: com NAT basta um IP público para todos.", r"Em casa, o DHCP do router e o NAT funcionam juntos."],
   r"NAT: viola camadas e extremo-a-extremo."),
 Q("H29", "nat", r"Queres pôr um servidor *web* no portátil de casa, visível da Internet. O que tens de configurar no *router* NAT?",
   r"reencaminhar a porta 80 pública para o portátil", [r"dar ao portátil o endereço público do router", r"desligar o NAT só para a porta 80 do router", r"pedir ao ISP um segundo endereço privado"],
   r"""O problema (**travessia do NAT**): um cliente de fora não pode usar `10.0.0.1` (é local à LAN); só vê `138.76.29.7`. Quando o primeiro pacote **entra**, o NAT não tem entrada na tabela e não sabe a que máquina o dar. Com um cliente dentro é fácil: o primeiro pacote **sai**, e cria a entrada.

Três soluções:

1. **Port forwarding** (estático): "o que chega à porta 80 vai para `10.0.0.1:80`".
2. **UPnP**: o aparelho fala com o *router* (*Internet Gateway Device*), sabe o endereço público e cria ou apaga mapeamentos de portas, automaticamente.
3. ***Relaying*** (ex.: TURN, usado pelo Zoom): o servidor abre uma conexão para um intermediário na Internet; o cliente liga-se ao intermediário, que junta as duas pontas.""",
   [r"O endereço público é do router; dois aparelhos não podem ter o mesmo.",
    r"Sem NAT a porta 80 não chegava a lado nenhum: é preciso dizer para onde vai.",
    r"Endereços privados não precisam do ISP; o problema é o pacote que entra."],
   r"servidor atrás de NAT: port forwarding, UPnP ou relay."),
 A("D-F93", "nat", "F9.3", ["(a)", "(b)", "(e)"],
   r"""**Ficha 9, Ex. 3.** Um computador de casa, atrás de um NAT, envia um pedido HTTP. O pacote foi capturado antes e depois do NAT:

| | IP origem | IP destino | porta origem | porta destino |
|:--|:--|:--|--:|--:|
| na rede doméstica | 192.168.1.23 | 193.136.39.12 | 33516 | 80 |
| na Internet | 89.155.236.7 | 193.136.39.12 | 62318 | 80 |

(a) Que endereços se conseguem saber (computador, interface interna e externa do NAT, servidor)? (b) Que endereços e portas teria a resposta, capturada na Internet e em casa? (e) Dá para ter um segundo servidor *web* noutro computador de casa, visível de fora?""",
   r"o NAT troca só o lado privado; uma porta pública por serviço."),
 A("D-F83e", "nat", "F8.3e", [None],
   r"**Ficha 8, Ex. 3e.** Porque é a fragmentação, em geral, incompatível com o NAT com tradução de portas? Como se podem compatibilizar?",
   r"só o 1.º fragmento leva as portas."),
])

# ═══════════════════════ 6 · ICMP e IPv6 ═══════════════════════
cap("06-icmp-ipv6", "6 · Mensagens de controlo e o IPv6",
 r"Às vezes um pacote não chega. Como é que a rede avisa a origem? E o que vem depois do IPv4?", [
 Q("H30", "icmp", r"Um *router* descarta um datagrama teu e avisa-te com uma mensagem **ICMP**. Como viaja essa mensagem?",
   r"dentro de um datagrama IP, como se fosse dados", [r"num segmento TCP, numa conexão aberta só para avisos", r"numa trama especial, fora da camada de rede", r"num segmento UDP para a porta do teu programa"],
   r"""O **ICMP** (*Internet Control Message Protocol*) serve aos terminais e *routers* para trocarem informação da camada de rede. Relata erros (rede, máquina, porta ou protocolo inatingíveis) e faz o *echo* do `ping`.

Está "por cima" do IP: a mensagem ICMP vai **nos dados de um datagrama IP**. Leva **tipo**, **código** e os **primeiros 8 bytes do datagrama que causou o erro**, para a origem saber qual foi (8 bytes chegam para as portas do transporte).

| tipo | código | significado |
|:--|:--|:--|
| 0 | 0 | *echo reply* (`ping`) |
| 3 | 0 / 1 / 2 / 3 | rede / máquina / protocolo / **porta** inatingível |
| 8 | 0 | *echo request* (`ping`) |
| 11 | 0 | **TTL expirado** |
| 12 | 0 | cabeçalho IP inválido |""",
   [r"O ICMP não usa TCP: vai diretamente dentro do IP.", r"É da camada de rede e vai num datagrama IP; a trama é só da ligação.", r"Não usa UDP: vai diretamente sobre IP."],
   r"ICMP = tipo + código + 8 bytes do culpado, dentro de IP."),
 Q("H31", "icmp", r"O `ping` usa duas destas mensagens. Quais?",
   r"echo request (tipo 8) e echo reply (tipo 0)", [r"TTL expirado (11) e porta inatingível (3)", r"echo request (tipo 0) e echo reply (tipo 8)", r"anúncio (9) e descoberta (10) de router"],
   r"""O `ping` envia ***echo request*** (tipo 8) e espera ***echo reply*** (tipo 0). Cada resposta mostra o número de sequência, o TTL com que chegou e o RTT. No fim: pacotes perdidos e RTT mínimo, médio, máximo e desvio.

`100% packet loss` quer dizer que ninguém respondeu: a máquina não existe, está desligada, ou um *firewall* filtra o ICMP.

Opções: `-b` (necessária para *broadcast*), `-f` (*flood*: sem intervalo; só *root*), `-n` (sem nomes), `-s` (tamanho do pacote).""",
   [r"Essas são as do traceroute (próxima pergunta).", r"Trocados: o pedido é o 8 e a resposta o 0.", r"Essas servem para descobrir routers, não para o ping."],
   r"ping: 8 pede, 0 responde."),
 Q("H32", "icmp", r"O `traceroute` envia segmentos UDP com TTL = 1, 2, 3, ... Cada *router* que põe o TTL a 0 responde com “TTL expirado”. Como é que o `traceroute` sabe que chegou ao **destino**?",
   r"o destino responde “porta inatingível” (3/3)", [r"o destino responde “TTL expirado”, como os routers", r"o destino responde com um echo reply do ping", r"pára sempre ao fim de 30 saltos"],
   r"""Passo a passo:

1. A origem envia segmentos **UDP** para uma **porta aleatória** do destino (é pouco provável que esteja aberta). O 1.º vai com TTL 1, o seguinte com TTL 2, e assim por diante; cada um 3 vezes.
2. Cada *router* decrementa o TTL. O datagrama $n$ chega com TTL 0 ao *router* $n$, que o deita fora e envia **ICMP tipo 11 (TTL expirado)** com o seu endereço. A origem mede o RTT.
3. **Paragem:** o segmento chega ao destino com TTL ainda positivo. A porta está fechada, por isso o destino responde **ICMP tipo 3, código 3 (porta inatingível)**. A origem pára.

Opções aconselhadas: `-n` (sem nomes) e `-N 1` (um segmento de cada vez).""",
   [r"O TTL não chega a 0 no destino: ele recebe o segmento e responde porque a porta está fechada.",
    r"O traceroute envia UDP, não echo request; por isso a resposta não é um echo reply.",
    r"30 é só o limite para quando não há resposta; normalmente pára antes, ao chegar."],
   r"routers: 11 (TTL); destino: 3/3 (porta)."),
 Q("H33", "icmp", r"Num `traceroute`, do salto 5 em diante aparecem alternadamente `193.136.4.37` e `193.136.4.38`, até ao 15. O que se passa?",
   r"um ciclo: cada um julga que o outro é o caminho", [r"os dois routers estão a partilhar a carga do tráfego", r"o destino tem dois endereços e responde com os dois", r"o traceroute repete as respostas porque faz 3 medições"],
   r"""É um **ciclo de encaminhamento**. Para este destino, o `.37` tem como próximo salto o `.38`, e o `.38` tem o `.37`. O pacote anda entre os dois até o TTL acabar: a sonda com TTL ímpar morre num, a com TTL par morre no outro. Nunca chega ao destino.

Causa possível: uma rota mal configurada, ou um algoritmo de encaminhamento ainda a convergir (vais ver no capítulo 8 como isso acontece).

Outro caso: `* * *` em todos os saltos a partir de um ponto. Ninguém responde (nem *routers* nem destino); se o `ping` também falha, a máquina não existe, está desligada, ou há um *firewall*.""",
   [r"Partilhar a carga não faria o pacote voltar para trás: os dois aparecem repetidos porque o pacote anda em círculo.",
    r"Quem responde aqui são routers (TTL expirado), não o destino.",
    r"As 3 medições são por salto e ficam na mesma linha; aqui são saltos diferentes."],
   r"IPs a alternar = ciclo; estrelas = sem resposta."),
 Q("H34", "ipv6", r"O IPv4 tem 32 bits e os endereços esgotaram-se (o NAT é um remendo). O **IPv6** tem endereços de 128 bits e um cabeçalho **fixo de 40 bytes**. Um *router* IPv6 recebe um pacote maior do que a MTU da ligação seguinte. O que faz?",
   r"deita-o fora e envia “Packet Too Big” à origem", [r"fragmenta-o, como no IPv4", r"envia-o mesmo assim; a ligação parte-o em tramas", r"guarda-o até a MTU da ligação aumentar"],
   r"""No IPv6 os ***routers* não fragmentam**: o cabeçalho nem tem campos para isso. Só o **emissor** pode fragmentar (e é desencorajado). O *router* deita o pacote fora e envia à origem um **ICMPv6 “Packet Too Big”**, que diz a MTU. A origem passa a enviar pacotes menores.

O cabeçalho IPv6 (40 bytes): versão, ***traffic class*** (tratamento diferenciado), ***flow label*** (pacotes do mesmo "fluxo"), ***payload length***, ***next header*** (o protocolo de cima, ou um cabeçalho de extensão), ***hop limit***, e os endereços de origem e destino (128 bits cada).

O IPv6 quis também simplificar o processamento nos *routers* e facilitar a QoS.""",
   [r"Isso é o IPv4. No IPv6 os routers não fragmentam.", r"A camada de ligação não parte datagramas: se não cabe, não passa.", r"Um router não guarda pacotes à espera; e a MTU de uma ligação não muda."],
   r"IPv6: só o emissor fragmenta; router → Packet Too Big."),
 Q("H35", "ipv6", r"Que campo do cabeçalho IPv4 **desapareceu** no IPv6?",
   r"o checksum do cabeçalho", [r"o endereço de origem", r"o comprimento dos dados", r"o protocolo de cima"],
   r"""O que mudou face ao IPv4:

- **Sem *checksum***: cada *router* tinha de o recalcular (o TTL muda em cada salto). Tirá-lo poupa tempo; o transporte e a ligação já verificam erros.
- ***Hop limit*** substitui o TTL (conta só saltos).
- As ***options*** passaram a **cabeçalhos de extensão**, encadeados pelo *next header*. Por isso o cabeçalho tem tamanho fixo.
- **Sem campos de fragmentação** (pergunta anterior).
- **ICMPv6**: tipos novos (*Packet Too Big*) e gestão de grupos *multicast* (MLD).""",
   [r"Continua lá, agora com 128 bits.", r"Continua: é o payload length.", r"Continua, com outro nome: next header."],
   r"IPv6: sem checksum, sem fragmentação, extensões no next header."),
 Q("H36", "ipv6", r"Não dá para mudar todos os *routers* para IPv6 no mesmo dia. A, B, E e F falam IPv6; C e D, no meio, só IPv4. B e E fazem um **túnel**. Que cabeçalho IPv4 leva o pacote entre C e D?",
   r"origem B, destino E (as pontas do túnel)", [r"origem A, destino F (as pontas da conversa)", r"origem B, destino C (o vizinho seguinte)", r"não leva cabeçalho IPv4: C e D leem IPv6"],
   r"""Num **túnel**, nas zonas só IPv4, o datagrama IPv6 vai **inteiro nos dados de um datagrama IPv4**.

| ligação | o que viaja |
|:--|:--|
| A → B | IPv6: origem A, destino F |
| B → C → D → E | IPv4 de **B para E**; nos dados, o IPv6 de A para F |
| E → F | IPv6: origem A, destino F |

B encapsula e E desencapsula. Para o IPv6, o túnel é uma "ligação" entre B e E: usa o IPv4 como usaria uma trama de uma ligação (é a Ficha 9, Ex. 4). Hoje usa-se mais o inverso: IPv4 dentro de IPv6.""",
   [r"A e F estão no cabeçalho IPv6, que vai lá dentro; C e D só leem o IPv4.", r"O destino IPv4 é a saída do túnel (E), não o vizinho.", r"C e D só falam IPv4: é por isso que é preciso o túnel."],
   r"túnel: IPv6 nos dados do IPv4, de ponta a ponta do túnel."),
])

# ═══════════════════════ 7 · Dijkstra ═══════════════════════
cap("07-dijkstra", "7 · Quem preenche as tabelas? O Dijkstra",
 r"No capítulo 3 o router consultava a tabela. Mas quem a escreveu? Um algoritmo de encaminhamento.", [
 Q("H37", "grafos", r"O *router* tem duas tarefas: **encaminhamento** e **reenvio**. Qual é qual?",
   r"encaminhar calcula a tabela; reenviar consulta-a", [r"reenviar calcula a tabela; encaminhar consulta-a", r"as duas calculam a tabela, em routers diferentes", r"encaminhar é para TCP, reenviar é para UDP"],
   r"""- **Encaminhamento** (plano de controlo): um **algoritmo** calcula os caminhos e **preenche a tabela** de cada *router*.
- **Reenvio** (plano de dados): para cada pacote que chega, o *router* **consulta a tabela** com o destino e põe o pacote na saída certa.

Para o algoritmo, a rede é um **grafo** $G = (V, E)$: os nós $V$ são os *routers*, as arestas $E$ são as ligações. Cada ligação tem um **custo** $c(x,y)$: pode ser sempre 1, ou inverso da capacidade, ou crescer com o congestionamento. O algoritmo procura o **caminho de menor custo**.""",
   [r"Trocado: o encaminhamento (algoritmo) escreve a tabela; o reenvio usa-a pacote a pacote.",
    r"Só o encaminhamento calcula; o reenvio só consulta.",
    r"Os dois são da camada de rede e não dependem do transporte."],
   r"encaminhar = escrever a tabela; reenviar = usá-la."),
 Q("H38", "grafos", r"No grafo dos slides: $c(u,v)=2$, $c(u,x)=1$, $c(u,w)=5$, $c(v,x)=2$, $c(v,w)=3$, $c(x,w)=3$, $c(x,y)=1$, $c(w,y)=1$, $c(w,z)=5$, $c(y,z)=2$. Quanto custa o caminho u → v → w → z?",
   r"10", [r"4", r"5", r"8"],
   r"""O **custo de um caminho** é a soma dos custos das ligações: $c(u,v) + c(v,w) + c(w,z) = 2 + 3 + 5 = 10$.

É caro. O de menor custo de u a z é u → x → y → z: $1 + 1 + 2 = 4$. O algoritmo de Dijkstra (a seguir) encontra-o sem ter de experimentar todos.

![](assets/guia-redes/grafo_dijkstra.svg)""",
   [r"4 é o custo do caminho mais curto (u → x → y → z), não deste.", r"5 é só a última ligação, w → z.", r"8 esquece uma das ligações."],
   r"custo do caminho = soma das ligações."),
 Q("H39", "grafos", r"Há duas famílias de algoritmos. Num algoritmo ***link state***, o que sabe cada *router*?",
   r"a topologia toda e o custo de todas as ligações", [r"só os vizinhos e o custo das ligações até eles", r"só o caminho até ao router de fronteira", r"só as rotas que lhe chegam por BGP"],
   r"""| | *link state* (LS) | *distance vector* (DV) |
|:--|:--|:--|
| informação | **global**: todos conhecem a topologia e os custos | **local**: cada um só conhece os vizinhos e o custo até eles |
| como | inunda a rede com os custos; cada um corre o **Dijkstra** | troca estimativas com os vizinhos (**Bellman-Ford**) |

Outra classificação: **estáticos** (as rotas mudam devagar, ex.: quando falha uma ligação) e **dinâmicos** (mudam mais vezes, periodicamente ou com os custos; podem ficar instáveis).""",
   [r"Isso é o distance vector (informação local).", r"Isso é o problema do encaminhamento entre AS (capítulo 9), não o LS.", r"O BGP é entre AS; o LS é dentro de uma rede."],
   r"LS = mapa global + Dijkstra; DV = vizinhos + Bellman-Ford."),
 Q("H40", "dijkstra", r"Dijkstra a partir de u (mesmo grafo). No início, $N' = \{u\}$ e $D(v)=2$, $D(w)=5$, $D(x)=1$, $D(y)=D(z)=\infty$. Entra em $N'$ o nó com menor $D$: x. Quanto passa a valer $D(w)$?",
   r"4, com predecessor x", [r"5, com predecessor u", r"3, com predecessor y", r"6, com predecessor x"],
   r"""O algoritmo (cada nó corre-o para si):

1. $N'$ = nós com caminho mínimo já decidido. Começa só com a origem.
2. $D(v)$ = custo do melhor caminho **já conhecido** até $v$; $p(v)$ = o nó antes de $v$ nesse caminho.
3. Repete: escolhe o nó **fora de $N'$ com menor $D$**, junta-o a $N'$, e para cada vizinho $v$ dele fora de $N'$ faz
   $D(v) = \min(D(v),\ D(w) + c(w,v))$. Se melhorou, $p(v) = w$.

Aqui entra x ($D=1$). Vizinhos de x:

- w: $\min(5,\ 1 + 3) = 4$, **p(w) = x**;
- v: $\min(2,\ 1 + 2) = 2$, fica;
- y: $\min(\infty,\ 1 + 1) = 2$, p(y) = x.""",
   [r"Já não: pelo x custa 1 + 3 = 4 < 5.", r"Esse valor só aparece depois de y entrar (2 + 1 = 3).", r"Somou errado: D(x) + c(x,w) = 1 + 3 = 4."],
   r"entra o menor D; atualiza os vizinhos com min(D(v), D(w)+c)."),
 Q("H41", "dijkstra", r"O Dijkstra continua: entram y (2), v (2), w (3) e z (4). No fim, $p(z) = y$, $p(y) = x$, $p(x) = u$. Que entrada fica na tabela de u para o destino z?",
   r"próximo salto x (caminho u → x → y → z, custo 4)", [r"próximo salto y, o predecessor de z", r"próximo salto z, ligação direta", r"próximo salto w, porque w é vizinho de z e de u ao mesmo tempo"],
   r"""A tabela completa:

| passo | $N'$ | D(v),p | D(w),p | D(x),p | D(y),p | D(z),p |
|:--|:--|:--|:--|:--|:--|:--|
| 0 | u | 2,u | 5,u | **1,u** | ∞ | ∞ |
| 1 | ux | 2,u | 4,x | | **2,x** | ∞ |
| 2 | uxy | **2,u** | 3,y | | | 4,y |
| 3 | uxyv | | **3,y** | | | 4,y |
| 4 | uxyvw | | | | | **4,y** |
| 5 | uxyvwz | | | | | |

**Ler o caminho**: na coluna do destino, o predecessor; depois o predecessor desse; até à origem. z ← y ← x ← u, logo u → x → y → z.

**Tabela de u**: o próximo salto é o **primeiro** nó depois de u. Para z, é x. Resultado: v → v; x, y, w, z → x. É uma árvore, por isso há um só próximo salto por destino.""",
   [r"y é o penúltimo nó; a tabela precisa do primeiro depois de u.", r"u e z não são vizinhos no grafo.", r"w é vizinho de z, mas o caminho mínimo passa por x e y."],
   r"caminho = predecessores de trás para a frente; salto = 1.º nó."),
 Q("H42", "dijkstra", r"Qual é uma **desvantagem** de um protocolo baseado no Dijkstra (*link state*)?",
   r"cada router precisa da topologia toda: muitas mensagens", [r"sofre de contagem até ao infinito quando um custo sobe", r"cada router só conhece os vizinhos e converge devagar", r"um erro num router propaga-se às tabelas dos outros"],
   r"""Custos do *link state*:

- a **inundação** custa $O(nE)$ mensagens ($n$ nós, $E$ ligações);
- o algoritmo é $O(n^2)$, e cada nó guarda o mapa inteiro;
- se o custo depende da carga, as rotas podem **oscilar** (o tráfego foge para o caminho barato, que fica caro, e volta).

Vantagens: converge depressa, não tem contagem até ao infinito, e cada nó calcula só a sua tabela. Um nó avariado só anuncia mal o custo de **uma ligação**. Usa-o o **OSPF** (e o IS-IS).""",
   [r"Isso é um problema do distance vector (capítulo 8).", r"No LS cada nó conhece o mapa todo.", r"No LS, cada nó calcula a sua tabela; os erros propagam-se no DV."],
   r"LS: O(nE) mensagens, O(n²), oscilações."),
 A("D-F101b", "dijkstra", "F10.1", ["(b)", "(c)"],
   r"""**Ficha 10, Ex. 1.** Rede 1 (à esquerda):

![](assets/guia-redes/ficha10_redes.svg)

(b) Com o Dijkstra, calcula os caminhos mais curtos de A para todos os outros (tabela passo a passo e árvore). (c) Calcula a tabela de encaminhamento de A.""",
   r"entra o menor D; caminho pelos predecessores; salto = 1.º nó."),
])

# ═══════════════════════ 8 · Distance vector ═══════════════════════
cap("08-distance-vector", "8 · Só a falar com os vizinhos: distance vector",
 r"E se nenhum router conhecer o mapa todo? Cada um só fala com os vizinhos. É o distance vector.", [
 Q("H43", "dv", r"A **equação de Bellman-Ford**: $d_x(y) = \min_v\{c(x,v) + d_v(y)\}$, com o mínimo sobre os vizinhos $v$ de x. No grafo do capítulo 7, $d_v(z)=5$, $d_x(z)=3$, $d_w(z)=3$. Quanto vale $d_u(z)$, e qual é o próximo salto?",
   r"4, por x", [r"5, por w", r"3, por x", r"7, por v"],
   r"""A ideia: para ir de x a y, vai-se primeiro a um **vizinho** e daí pelo melhor caminho **dele**. Experimenta-se cada vizinho e fica o mais barato.

$d_u(z) = \min\{c(u,v) + d_v(z),\ c(u,x) + d_x(z),\ c(u,w) + d_w(z)\} = \min\{2+5,\ 1+3,\ 5+3\} = \min\{7, 4, 8\} = 4$.

O vizinho que dá o mínimo (x) é o **próximo salto**. Dá o mesmo que o Dijkstra, mas cada nó só precisou dos vetores dos vizinhos.""",
   [r"Por w é 5 + 3 = 8.", r"3 é o custo a partir de x; falta somar c(u,x) = 1.", r"Por v é 2 + 5 = 7, mais do que por x."],
   r"d_x(y) = min sobre vizinhos de (custo até ele + distância dele)."),
 Q("H44", "dv", r"No algoritmo DV, cada nó x guarda o seu **vetor de distâncias** $D_x$ e o último vetor de cada vizinho. Quando envia o seu vetor aos vizinhos?",
   r"quando o vetor muda (e também periodicamente)", [r"só quando um vizinho lhe pede", r"de cada vez que reenvia um pacote", r"uma vez, no arranque, e depois só se um vizinho falhar"],
   r"""O algoritmo em cada nó:

1. espera: ou muda o custo de uma ligação sua, ou chega o vetor de um vizinho;
2. recalcula $D_x(y) \leftarrow \min_v\{c(x,v) + D_v(y)\}$ para cada destino $y$;
3. se o seu vetor **mudou**, envia-o aos vizinhos.

É **iterativo e assíncrono** (cada nó trabalha quando algo muda) e **distribuído** (ninguém tem o mapa). Em condições normais, as estimativas $D_x(y)$ convergem para os custos reais.""",
   [r"Ninguém pede: cada nó avisa quando o seu vetor muda.", r"O vetor é do plano de controlo; o reenvio de pacotes não o envia.", r"Os custos mudam; se nunca mais enviasse, não se adaptava."],
   r"DV: recalcula quando recebe; avisa se mudou."),
 Q("H45", "dv", r"Três nós: $c(x,y)=2$, $c(y,z)=1$, $c(x,z)=7$. No início cada um só conhece as suas ligações: $D_x = [0, 2, 7]$, $D_y = [2, 0, 1]$, $D_z = [7, 1, 0]$. Depois da primeira troca, quanto vale $D_x(z)$?",
   r"3, por y", [r"7, direto", r"8, por z", r"1, por y"],
   r"""x recebe $D_y$ e $D_z$ e calcula, para cada destino, "através de" cada vizinho:

- através de y: $c(x,y) + D_y = 2 + [2, 0, 1] = [4, 2, 3]$;
- através de z: $c(x,z) + D_z = 7 + [7, 1, 0] = [14, 8, 7]$.

Mínimo por destino: $D_x(y) = \min(2, 8) = 2$ e $D_x(z) = \min(3, 7) = 3$, **por y**. O vetor de x mudou ($[0,2,3]$), por isso x avisa os vizinhos.

O mesmo em z: $D_z(x) = \min(7,\ 1+2) = 3$. Na troca seguinte, ninguém melhora nada: **convergiu**. Ir pela ligação direta (7) é pior do que dar a volta por y (3).""",
   [r"A ligação direta custa 7; por y custa 2 + 1 = 3.", r"8 é ir a y através de z (7 + 1).", r"1 é o custo de y a z; falta somar c(x,y) = 2."],
   r"tabela “através de”: custo até ao vizinho + vetor dele."),
 Q("H46", "dv", r"Agora $c(x,y)=4$, $c(y,z)=1$, $c(x,z)=50$. Está convergido: $D_y(x)=4$ (direto), $D_z(x)=5$ (por y). De repente, $c(x,y)$ **sobe** para 60. O que calcula y?",
   r"6, por z: usa o 5 de z, que passava por y", [r"60, pela ligação direta a x", r"51, por z, logo à primeira", r"∞: marca x como inatingível até receber notícias de x"],
   r"""y recalcula com o vetor **antigo** de z: $D_y(x) = \min(60,\ c(y,z) + D_z(x)) = \min(60,\ 1 + 5) = 6$, por z. Só que o caminho de 5 de z **passava por y**! Começa um ciclo:

- z recebe 6: $D_z(x) = \min(50,\ 1 + 6) = 7$;
- y: $\min(60,\ 1 + 7) = 8$; z: 9; y: 10; ... (cada troca soma 2).

Só pára quando z prefere a sua ligação direta (50): z fica com 50 e y com 51. São 44 iterações nos slides. Entretanto, os pacotes para x andam entre y e z (um **ciclo de encaminhamento**, como o do `traceroute` do capítulo 6). É a **contagem até ao infinito**: **as más notícias demoram a chegar**.

As **boas** chegam depressa: se $c(x,y)$ descer de 4 para 1, y fica logo com 1, z com 2, e ao fim de duas trocas acabou.""",
   [r"Seria o certo se y soubesse que o caminho de z passa por si; não sabe.", r"Esse é o valor final, mas só ao fim de muitas trocas.", r"O DV não põe ∞ por si: usa a estimativa (velha) do vizinho."],
   r"más notícias = contagem até ao infinito (ciclo)."),
 Q("H47", "dv", r"Para evitar isto existe o ***poisoned reverse***. Antes da subida, z chegava a x **através de y**. O que diz z a y sobre a sua distância a x?",
   r"que é infinita, para y nunca o usar para chegar a x", [r"o valor verdadeiro, 5, como a todos os vizinhos", r"que é zero, para y ir sempre por ele", r"nada: z deixa de enviar o vetor a y"],
   r"""**Poisoned reverse**: se z chega a x através de y, z diz **a y** (só a y) que $D_z(x) = \infty$. Assim y nunca escolhe z para chegar a x, porque esse caminho voltava a y.

No exemplo (60):

1. y: $\min(60,\ 1 + \infty) = 60$, direto. Avisa z.
2. z: $\min(50,\ 1 + 60) = 50$, direto. Já não usa y, por isso diz a y o valor verdadeiro, 50.
3. y: $\min(60,\ 1 + 50) = 51$, por z. Agora é y que envenena z. Fim, em 3 trocas.

**Não resolve tudo**: só evita ciclos de **dois** nós. Com três ou mais nós em ciclo, a contagem volta (o exercício seguinte).""",
   [r"O valor verdadeiro é o que causa o problema: y julga que pode ir por z.", r"Zero seria mentir no outro sentido e atrair o tráfego.", r"z continua a enviar o vetor; só envenena a entrada de x."],
   r"poisoned reverse: digo ∞ a quem uso como próximo salto."),
 Q("H48", "dv", r"Comparando *link state* e *distance vector*: um *router* avariado anuncia valores errados. Em qual dos dois o erro se espalha pela rede?",
   r"no DV: os outros usam a tabela dele", [r"no LS: todos usam o mapa que ele inunda", r"nos dois por igual: os erros nunca ficam locais", r"em nenhum: os vizinhos detetam e corrigem o erro"],
   r"""| | LS | DV |
|:--|:--|:--|
| mensagens | $O(nE)$, para todos | só entre vizinhos |
| convergência | $O(n^2)$; pode oscilar | variável; ciclos e contagem até ao infinito |
| *router* avariado | anuncia mal o custo de **uma ligação**; cada nó calcula a sua tabela | anuncia mal o custo de **caminhos**; os vizinhos usam a sua tabela e passam o erro adiante |

No DV, o erro **propaga-se**: o vizinho soma-lhe o seu custo, anuncia-o, e assim por diante.""",
   [r"No LS o erro fica numa ligação do mapa; cada nó calcula os seus caminhos.", r"No LS o efeito é limitado; no DV propaga-se.", r"Nenhum dos dois verifica os anúncios dos vizinhos."],
   r"DV: erros propagam-se; LS: ficam na ligação."),
 A("D-F102b", "dv", "F10.2", ["(b)"],
   r"""**Ficha 10, Ex. 2b.** Com o Bellman-Ford, calcula os caminhos mais curtos de A para todos os outros na Rede 2 (à direita). Faz as trocas em rondas: todos enviam, todos recalculam.

![](assets/guia-redes/ficha10_redes.svg)""",
   r"em rondas: D_x(y) = min(c(x,v) + D_v(y)) até nada mudar."),
 A("D-C47", "dv", "C4.7", [None],
   r"**Slides (exercício).** $c(x,y) = c(y,z) = c(x,z) = c(z,w) = 1$; destino w; todos usam *poisoned reverse*. $c(z,w)$ passa a 60. Mostra, em rondas, que a contagem até ao infinito continua.",
   r"poisoned reverse só envenena o vizinho seguinte: ciclos de 3 escapam."),
])

# ═══════════════════════ 9 · A Internet real ═══════════════════════
cap("09-as-rip-ospf-bgp", "9 · A Internet real: AS, RIP, OSPF, BGP e broadcast",
 r"Até aqui a rede era plana e todos os routers iguais. A Internet tem milhões de destinos e milhares de donos. Como se organiza?", [
 Q("H49", "as", r"Porque não corre um só algoritmo (Dijkstra ou DV) sobre a Internet inteira?",
   r"pela escala, e porque cada dono quer mandar na sua rede", [r"porque o Dijkstra não funciona com mais de 15 saltos", r"porque o IPv4 não permite tabelas com mais de 256 entradas", r"porque os routers de fronteira não falam IP"],
   r"""Duas razões:

- **escala**: com 200 milhões de destinos, as tabelas não cabiam, e o tráfego de encaminhamento entupia as ligações;
- **autonomia**: a Internet é uma rede de redes, e cada administrador quer controlar o encaminhamento na sua.

Solução: os *routers* agrupam-se em **sistemas autónomos (AS)**. Dentro de um AS, todos correm o mesmo protocolo **intra-AS**; AS diferentes podem correr protocolos diferentes. Um ***router* de fronteira** (*gateway*) tem ligação direta a outro AS. Entre AS corre um protocolo **inter-AS**, que diz que destinos se alcançam por cada AS vizinho e espalha essa informação dentro do AS.""",
   [r"O limite de 15 saltos é do RIP, não do Dijkstra.", r"As tabelas não têm esse limite; o problema é o tamanho real da Internet.", r"Os routers de fronteira falam IP como os outros."],
   r"AS = escala + autonomia; intra-AS e inter-AS."),
 Q("H50", "as", r"""![](assets/guia-redes/as_bgp.svg)

O AS1 sabe que x se alcança pelo AS3 (*gateway* 1c) e pelo AS2 (*gateway* 1b). Dentro do AS1: 1d–1a custa 1, 1a–1c custa 2, 1a–1b custa 1. Com a **batata quente**, que *gateway* escolhe 1d?""",
   r"1b (custo 2), com próximo salto 1a", [r"1c (custo 3), com próximo salto 1a", r"1b (custo 2), com próximo salto 1b", r"a do AS com o caminho mais curto até x"],
   r"""**Batata quente** (*hot potato*): livra-te do pacote o mais depressa possível. Escolhe a *gateway* com **menor custo intra-AS**:

1. pelo inter-AS, 1d sabe que x se alcança por 1b e por 1c;
2. pelo intra-AS, calcula: até 1b, 1d–1a–1b = 1 + 1 = **2**; até 1c, 1d–1a–1c = 1 + 2 = 3;
3. escolhe 1b;
4. na tabela, o próximo salto para 1b é **1a**. Instala "x → 1a".

Repara: o próximo salto é sempre um vizinho de 1d (1a), nunca a própria *gateway* se ela não for vizinha.""",
   [r"1c custa 3 > 2; a batata quente fica com a mais próxima.", r"1b não é vizinho de 1d: o próximo salto é 1a.", r"A batata quente só olha para o custo dentro do AS, não para o caminho fora."],
   r"batata quente = gateway mais próxima dentro do AS."),
 Q("H51", "rip", r"Dentro do AS corre, por exemplo, o **RIP**. A tabela de D tem z por B com 7 saltos. A anuncia a D “z: 4”. Como fica a entrada de z em D?",
   r"z por A, com 5 saltos", [r"z por A, com 4 saltos", r"z por B, com 7 saltos", r"z por B, com 5 saltos"],
   r"""O **RIP** (*Routing Information Protocol*) é *distance vector*:

- a métrica é o **número de saltos** (máximo 15; **16 = ∞**);
- os destinos são **sub-redes**, não *routers*;
- os vizinhos trocam anúncios (*Response Message*) a cada **30 s**, com até 25 destinos, sobre **UDP, porta 520**;
- quem gere as tabelas é um processo de aplicação, o **`routed`**;
- um vizinho sem anúncios durante **180 s** é dado como morto e as rotas por ele ficam inválidas. Usa *poisoned reverse* (16).

Aqui: por A, $1 + 4 = 5 < 7$. D muda z para **A, 5 saltos**. (Se o próximo salto atual anunciar um valor **pior**, também se aceita: a rota por ele mudou mesmo.)""",
   [r"Falta somar o salto de D até A: 1 + 4 = 5.", r"5 < 7: a rota por A é melhor e substitui a de B.", r"Os 5 saltos são da rota por A, não por B."],
   r"RIP: saltos, 16 = ∞, 30 s, UDP 520, 180 s."),
 Q("H52", "rip", r"O outro protocolo intra-AS comum é o **OSPF**. Como funciona?",
   r"link state: inunda LSAs e cada router corre o Dijkstra", [r"distance vector: troca vetores com os vizinhos a cada 30 s", r"entre AS: troca rotas por sessões TCP", r"por inundação de pacotes de dados, sem tabelas"],
   r"""O **OSPF** (*Open Shortest Path First*; aberto = domínio público):

- cada *router* gera **LSAs** (*Link State Advertisements*) com as suas ligações e custos;
- os LSAs **inundam** o AS;
- cada *router* constrói o grafo e corre o **Dijkstra**;
- as mensagens vão **diretamente sobre IP** (campo protocolo = **89**), sem TCP nem UDP.

Extras: mensagens **autenticadas**; vários caminhos de **custo igual**; várias métricas por ligação (uma por tipo de serviço); e **OSPF hierárquico**: o AS divide-se em **áreas** e um ***backbone*** (área 0). Os LSAs ficam dentro da área; para outras áreas cada *router* só sabe a direção. *Area border routers* ligam as áreas ao *backbone*; *AS boundary routers* ligam a outros AS.

Lista dos IGP: *link state*: OSPF, IS-IS; *distance vector*: RIP, IGRP, EIGRP.""",
   [r"Isso é o RIP.", r"Isso é o BGP, entre AS.", r"O OSPF inunda os LSAs (informação de controlo), não os pacotes de dados."],
   r"OSPF: LS, Dijkstra, sobre IP (89), áreas."),
 Q("H53", "bgp", r"Entre AS corre o **BGP**. Como trocam informação dois *routers* BGP?",
   r"por sessões TCP semi-permanentes (eBGP e iBGP)", [r"por anúncios UDP a cada 30 segundos", r"por LSAs inundados por toda a Internet", r"por mensagens ICMP de anúncio de router"],
   r"""O **BGP** (*Border Gateway Protocol*) permite a cada AS saber que sub-redes se alcançam pelos vizinhos, espalhar isso dentro do AS, e escolher rotas com base nisso e em **políticas**.

- Os pares BGP falam por **conexões TCP** (porta 179): as **sessões BGP**. **eBGP** é entre AS; **iBGP** é dentro do mesmo AS.
- Mensagens: **OPEN** (abre e autentica), **UPDATE** (anuncia ou retira um caminho), **KEEPALIVE** (mantém a sessão), **NOTIFICATION** (erros; também fecha).
- Uma **rota** é um prefixo mais **atributos**: **AS-PATH** (os AS por onde o anúncio passou; deteta ciclos) e **NEXT-HOP** (o *router* de fronteira do AS vizinho).
- Anunciar um prefixo é um **compromisso**: "eu levo os pacotes para lá".""",
   [r"Isso é o RIP.", r"Isso é o OSPF, dentro de um AS.", r"O ICMP não transporta rotas entre AS."],
   r"BGP: TCP, eBGP/iBGP, rota = prefixo + AS-PATH + NEXT-HOP."),
 Q("H54", "bgp", r"Voltando à figura: pelo AS3, x tem AS-PATH “AS3”; pelo AS2, “AS2 AS3”. Não há preferência local. Que rota escolhe o AS1 com as regras do BGP?",
   r"pelo AS3 (1c): o AS-PATH é mais curto", [r"pelo AS2 (1b): a gateway está mais perto", r"pelo AS2 (1b): o AS-PATH é mais comprido e mais seguro", r"as duas, metade do tráfego cada"],
   r"""Regras de seleção, **por esta ordem**:

1. **preferência local** (decisão política);
2. **AS-PATH mais curto**;
3. **NEXT-HOP mais próximo** (batata quente);
4. outros desempates.

Sem preferência local, a regra 2 decide: “AS3” (1 AS) ganha a “AS2 AS3” (2 AS). A batata quente (pergunta H50) é só a regra 3: só conta se as duas primeiras empatarem.""",
   [r"A batata quente é a regra 3; a 2 (AS-PATH) já decidiu.", r"O BGP prefere o AS-PATH mais curto, não o mais comprido.", r"O BGP escolhe uma rota por prefixo."],
   r"preferência local → AS-PATH → batata quente."),
 Q("H55", "bgp", r"A, B e C são fornecedores; W é cliente de A. A anuncia AW a B. B deve anunciar BAW ao fornecedor C?",
   r"não: nem C nem W são clientes de B", [r"sim: o BGP anuncia todas as rotas a todos", r"sim, porque o AS-PATH BAW é curto", r"não, porque o AS-PATH teria um ciclo"],
   r"""Entre AS, a **política** (os contratos) vem antes do desempenho. B só quer levar tráfego de ou para **si e os seus clientes**. Se anunciasse BAW a C, passaria a transportar de graça tráfego de C para W.

Outro exemplo: X é cliente de B e de C (*dual-homed*). X não anuncia a B a rota para C, para não servir de passagem entre os dois.

Porque são diferentes intra-AS e inter-AS:

| | intra-AS | inter-AS |
|:--|:--|:--|
| política | um só dono: não há | cada um controla quem passa |
| escala | --- | a hierarquia encolhe as tabelas |
| desempenho | é o objetivo | a política vem primeiro |""",
   [r"O BGP deixa filtrar os anúncios; é para isso que servem as políticas.", r"O comprimento não obriga a anunciar; a política decide.", r"BAW não tem AS repetidos: não há ciclo."],
   r"fornecedor só anuncia o que lhe dá negócio."),
 Q("H56", "bcast", r"Último problema da camada de rede: o ***broadcast***, entregar um pacote a **todos** os nós. Com ***reverse path forwarding*** (RPF), quando é que um *router* reenvia o pacote?",
   r"se chegou pela interface do seu caminho mais curto para a origem", [r"sempre, por todas as interfaces menos a de entrada", r"só se for o primeiro router depois da origem", r"se o TTL do pacote ainda for maior do que 1"],
   r"""Duplicar na **origem** (uma cópia por destino) é ineficiente, e a origem teria de conhecer todos. Por isso **duplica-se na rede**:

- **inundação simples** (reenviar tudo a todos): com ciclos, as cópias nunca param, e há uma **tempestade de *broadcast***;
- **inundação controlada**: só se reenvia o que ainda não se viu. Uma forma é guardar os **números de sequência**. A outra é o **RPF**: o pacote veio pela interface do caminho *unicast* mais curto até à origem? Então reenvia por **todas as outras**. Senão, **ignora**. Ainda há cópias inúteis (as ignoradas);
- **árvore de cobertura** (*spanning tree*): constrói-se primeiro uma árvore que liga todos os nós, e só se envia pelas suas ligações. **Ninguém recebe cópias repetidas.** O custo é construir e manter a árvore.""",
   [r"Isso é a inundação simples, que com ciclos gera uma tempestade.", r"O RPF aplica-se em todos os routers.", r"O RPF decide pela interface de chegada, não pelo TTL."],
   r"RPF: aceita só pela interface do caminho para a origem."),
 Q("H87", "bcast", r"Queres uma árvore de cobertura e já tens o Dijkstra. Num triângulo com A--B 2, A--C 2 e B--C 1, juntas os caminhos mais curtos **a partir de A**. Ficas com a árvore de cobertura **mínima**?",
   r"não: esta soma 4 e a mínima soma 3", [r"sim: os caminhos mais curtos dão sempre a soma mínima", r"não: os caminhos do Dijkstra a partir de A formam um ciclo", r"sim: neste triângulo as duas árvores têm custo total 4"],
   r"""O Dijkstra a partir de A escolhe A--B (2) e A--C (2, melhor do que $2+1$ por B). É uma árvore de cobertura, com custo total $2 + 2 = 4$.

A **árvore de cobertura mínima** (MST) é A--B e B--C: custo total $2 + 1 = 3$.

São objetivos diferentes:

- o **Dijkstra** minimiza **cada caminho** a partir da origem, e a árvore muda com a origem;
- a **mínima** minimiza a **soma** das ligações usadas, seja qual for a origem.""",
   [r"Cada caminho é o mais curto, mas a soma das ligações pode não ser.", r"A--B e A--C não fecham ciclo: é uma árvore.", r"A--B com B--C soma 3."],
   r"Dijkstra: cada caminho; MST: a soma."),
 A("D-F111", "bcast", "F11.1", ["(a)", "(b)"],
   r"**Ficha 11, Ex. 1 — Broadcast.** (a) Na inundação, na inundação controlada e na árvore de cobertura: pode um nó receber várias cópias do mesmo pacote? E enviar várias pela mesma ligação de saída? (b) Mostra com um exemplo que a árvore dos caminhos do Dijkstra não é, em geral, a árvore de cobertura mínima, e explica porquê.",
   r"inundação: sim/sim; controlada: sim/não; árvore: não/não."),
])

# ═══════════════════════ 10 · Descer à ligação ═══════════════════════
cap("10-ligacao-erros", "10 · Descer à ligação: serviços e erros",
 r"A camada de rede escolhe o caminho de router em router. Mas quem leva o pacote de um router ao seguinte, por um fio ou pelo ar? A camada de ligação de dados.", [
 Q("H57", "lig", r"O teu datagrama vai do portátil (Wi-Fi) ao *router*, daí por Ethernet a outro *router*, e assim por diante. O que acontece à **trama** em cada ligação?",
   r"cada ligação faz a sua trama, com o datagrama lá dentro", [r"a mesma trama vai da origem ao destino sem mudar", r"a trama só existe na primeira e na última ligação", r"cada router junta a sua trama à anterior, uma dentro da outra"],
   r"""Vocabulário: terminais e *routers* são **nós**; os canais entre nós adjacentes são **ligações** (com fios, sem fios, LANs). A unidade de dados é a **trama**, que **encapsula o datagrama**. A camada de ligação leva tramas **entre nós adjacentes**.

Em cada ligação, o nó recebe a trama, tira o datagrama, e o seguinte põe-no numa trama **nova**, do protocolo da ligação seguinte (Ethernet numa, 802.11 noutra). Protocolos diferentes dão serviços diferentes: uma ligação pode ser fiável e outra não.

Onde se faz: em **todos os nós**, na **placa de rede** (o controlador), que implementa a ligação e a física, em *hardware*, *firmware* e *software*, e liga ao barramento do sistema.""",
   [r"A trama só vale numa ligação: é refeita em cada salto.", r"Todas as ligações do caminho usam tramas.", r"O router tira a trama antiga; não as empilha."],
   r"trama nova em cada ligação; o datagrama vai dentro."),
 Q("H58", "lig", r"Um dos serviços possíveis é a **fiabilidade** (confirmações e retransmissões, ARQ). Onde é que ela costuma existir na camada de ligação?",
   r"nas ligações sem fios, onde há muitos erros", [r"na fibra ótica, onde os erros são raros", r"em todas as ligações, porque o IP precisa", r"em nenhuma: a fiabilidade é só do TCP"],
   r"""Serviços que a camada de ligação **pode** dar:

- **encapsulamento** (cabeçalho e, às vezes, um ***trailer*** no fim);
- **delineação de tramas** (*framing*): saber onde começa uma trama (um padrão de sincronização, com *escape* se aparecer nos dados);
- **controlo de fluxo** entre nós adjacentes;
- **deteção de erros** (com **CRC**) e **correção** sem retransmitir;
- **fiabilidade** (ARQ): rara em meios com poucos erros (fibra, algum par entrançado); muito usada **sem fios**;
- **controlo de acesso ao meio** (quem transmite num canal partilhado), *full* ou *half duplex*;
- **endereçamento** com **endereços MAC**, diferentes em cada ligação.""",
   [r"Com poucos erros, confirmar cada trama é desperdício.", r"O IP é de melhor esforço: não exige ligações fiáveis.", r"A ligação pode ser fiável, e é-o muitas vezes sem fios."],
   r"ARQ na ligação = sem fios (muitos erros)."),
 Q("H59", "erros", r"Para detetar erros, o emissor junta bits de redundância. Com **um bit de paridade par**, o que se consegue?",
   r"detetar um erro num bit, mas não saber qual", [r"detetar e corrigir um erro num bit", r"detetar todos os erros, de qualquer tamanho", r"corrigir dois erros, mas não detetar três"],
   r"""O emissor junta aos dados $D$ os bits **EDC** (*Error Detection and Correction*). O recetor verifica se batem com os dados. **Nunca é 100 % fiável**, mas um EDC maior deteta melhor.

- **Um bit de paridade**: põe-se a 0 ou 1 para o número de uns ser par (paridade par) ou ímpar. Se um bit trocar, a paridade falha: deteta. Mas não diz **qual**, por isso não corrige. Dois bits trocados passam.
- **Paridade bidimensional**: os dados em matriz, com paridade em cada linha e cada coluna. Um bit errado faz falhar **uma linha e uma coluna**: o erro está no cruzamento, e corrige-se invertendo-o.""",
   [r"Corrigir exige saber a posição; um bit só não a dá. A bidimensional sim.", r"Dois bits trocados mantêm a paridade e passam.", r"Um bit de paridade não corrige nada."],
   r"1 bit: deteta; 2D: deteta e corrige 1 bit."),
 Q("H60", "erros", r"Paridade par bidimensional. Recebes `1011 1` / `0100 0` / `1100 0` / `0011 0` / `0010 1` (a última coluna e a última linha são paridade). A linha 2 e a coluna 3 falham. O que fazes?",
   r"inverto o 3.º bit da linha 2: fica `0110 0`", [r"inverto o bit de paridade da linha 2", r"descarto: dois testes a falhar são dois erros", r"inverto o 2.º bit da linha 3"],
   r"""Contas: linha 2, `0100 0`, tem **1** um (ímpar): falha. Coluna 3, de cima para baixo, $1 + 0 + 0 + 1 + 1 = 3$: falha. As outras linhas e colunas têm um número par.

Um erro num bit faz falhar **a sua linha e a sua coluna**. O bit errado está no **cruzamento**: linha 2, coluna 3. Chegou `0`; invertes para `1`. A linha 2 fica `0110 0` e tudo bate.""",
   [r"Se fosse o bit de paridade da linha, só a linha falhava, não a coluna 3.", r"Uma linha e uma coluna a falhar é o sinal de UM erro, no cruzamento.", r"Trocaste linha com coluna: é a linha 2, coluna 3."],
   r"linha e coluna que falham → cruzamento."),
 Q("H88", "erros", r"Outra trama, a mesma paridade bidimensional. Agora falham **duas linhas** (2 e 4) e **duas colunas** (2 e 4). Trocaram-se dois bits. Consegues corrigir?",
   r"não: há dois pares de bits que dão estas falhas", [r"sim: inverto os quatro bits dos cruzamentos", r"sim: inverto o bit (2,2) e o bit (4,4), que são os da diagonal", r"não: com dois erros nem se deteta que houve erro"],
   r"""Os dois erros podem estar em (2,2) e (4,4), **ou** em (2,4) e (4,2). As falhas são iguais, por isso não sabes qual par inverter: **deteta, mas não corrige**.

É assim com quaisquer dois bits errados. Se estiverem na mesma linha, a linha bate certo e só falham as colunas: não sabes a linha.

E se trocarem os **quatro** cantos do retângulo? Cada linha e cada coluna tem duas trocas, tudo bate certo, e o erro **passa sem ser detetado**.""",
   [r"Só dois estão errados; inverter os quatro estraga os outros dois.", r"Também podiam ser (2,4) e (4,2).", r"Deteta-se: há linhas e colunas a falhar."],
   r"2D: 1 erro corrige; 2 só deteta; 4 em retângulo passam."),
 Q("H61", "erros", r"A Ethernet não usa paridade: usa **CRC**. Com $D$ = `101110` e gerador $G$ = `1001`, quais são os bits de CRC?",
   r"`011`", [r"`110`", r"`0011`", r"`101`"],
   r"""**CRC**: emissor e recetor conhecem um gerador $G$ de $r+1$ bits. O emissor escolhe $r$ bits $R$ para que $D$ seguido de $R$ seja **divisível por $G$** (em módulo 2, onde somar e subtrair é **XOR**, sem transportes). Daí: **$R$ = resto de dividir $D$ seguido de $r$ zeros por $G$**.

Aqui $r = 3$. Divide-se `101110000` por `1001`, sempre que o bit da esquerda é 1:

1. `1011` XOR `1001` = `0010` → desce o 1: `0101`
2. começa por 0: desce o 0: `1010`
3. `1010` XOR `1001` = `0011` → desce o 0: `0110`
4. começa por 0: desce o 0: `1100`
5. `1100` XOR `1001` = `0101` → desce o 0: `1010`
6. `1010` XOR `1001` = `0011`

Resto: **`011`**. Envia-se `101110011`. O recetor divide tudo por $G$: resto 0 = sem erros detetados.""",
   [r"110 é o resto ao contrário.", r"O CRC tem r = 3 bits (um a menos que G).", r"101 é o início dos dados, não o resto."],
   r"R = resto de D·2^r / G, com XOR."),
 Q("H62", "erros", r"Que erros o CRC deteta **sempre**, e porque vai no **fim** da trama?",
   r"rajadas até r bits; vai no fim porque se calcula a transmitir", [r"todos os erros; vai no fim por ser o campo maior", r"só erros de 1 bit; vai no fim por convenção", r"rajadas até r+1 bits; vai no fim para o router o tirar"],
   r"""O CRC deteta **todos os erros em rajada até $r$ bits seguidos** (e muitos outros). É fácil de fazer em ***hardware***, com ***shift registers*** e um XOR por cada termo não nulo do polinómio (menos o de grau mais alto). Usa-se na Ethernet, no 802.11 e no ATM.

Como o *hardware* o calcula **à medida que a trama sai**, só o tem pronto no fim: por isso vai como ***trailer***. O recetor faz o mesmo à chegada: se no fim os registos ficarem a zero, não houve erro.""",
   [r"Nenhum código deteta todos os erros.", r"Deteta bastante mais do que erros de 1 bit.", r"O limite garantido é r bits; e o CRC é verificado no recetor, não tirado pelo router."],
   r"CRC: rajadas ≤ r; trailer, feito em hardware."),
 A("D-C51", "erros", "C5.1", ["(a)", "(b)", "(c)"],
   r"**Treino — CRC.** $D$ = `1101011011`, $G$ = `10011`. (a) Calcula o CRC pela divisão longa. (b) Que bits se enviam? Verifica que o recetor obtém resto 0. (c) O 5.º bit (da esquerda) chega trocado: o recetor deteta o erro?",
   r"r zeros, XOR com G onde houver 1; resto ≠ 0 = erro."),
 A("D-F112", "erros", "F11.2", ["(a)", "(c)", "(d)", "(f)", "(g)", "(h)", "(i)"],
   r"**Ficha 11, Ex. 2 — Detetar erros.** Pacote `1010101010101011`. (a) Bit de paridade par. (c) Que padrões de erro deteta um bit de paridade? (d) Bits EDC da paridade par bidimensional, com o menor EDC possível. (f) Introduz dois erros: deteta-os e mostra que não os corriges. (g) Mostra que é assim com quaisquer dois bits. (h) Introduz um erro que não se deteta. (i) CRC com o gerador $x^4+x+1$ (`10011`).",
   r"matriz quadrada = menor EDC; CRC com r = 4."),
])

# ═══════════════════════ 11 · Acesso múltiplo ═══════════════════════
cap("11-acesso-multiplo", "11 · Partilhar o meio: acesso múltiplo",
 r"No Wi-Fi da sala, dezenas de portáteis partilham o mesmo ar. Se dois falam ao mesmo tempo, ninguém se entende. Quem fala quando?", [
 Q("H63", "mac0", r"Num canal de **difusão** (meio partilhado), há **colisão** quando um nó recebe dois sinais ao mesmo tempo. Qual é a grande dificuldade de um protocolo de acesso múltiplo?",
   r"coordenar usando o próprio canal que se partilha", [r"os nós não têm endereço para se identificarem", r"só funciona com dois nós de cada vez", r"precisa de um canal extra só para coordenar"],
   r"""Ligações **ponto-a-ponto** (uma linha dedicada, Ethernet comutada) não têm este problema. As de **difusão** (Ethernet antiga num cabo, 802.11, satélite) sim.

Um **protocolo de acesso múltiplo** (MAC) é um algoritmo **distribuído** que decide quem transmite. A dificuldade: a coordenação tem de passar **pelo próprio canal**; não há outro canal para isso.

O **ideal**, num canal de $R$ bps:

1. um nó sozinho transmite a $R$;
2. com $M$ nós, cada um tem em média $R/M$;
3. totalmente descentralizado (sem coordenador, sem relógios sincronizados);
4. simples.

Três classes: **partição do canal**, **acesso aleatório** e **por turnos**.""",
   [r"Os nós têm endereços MAC; o problema é decidir quem fala.", r"Os protocolos servem para muitos nós.", r"É precisamente o que NÃO há: a coordenação usa o mesmo canal."],
   r"MAC: decidir quem fala, sem canal à parte."),
 Q("H64", "tdma", r"**TDMA**: cada uma de 6 estações tem uma *slot* fixa em cada ronda. Só 3 têm dados para enviar. Que fração da capacidade se usa?",
   r"metade: as slots das outras 3 ficam vazias", [r"toda: as 3 ativas usam as slots livres", r"um terço: cada ativa usa 1/3", r"um sexto: só uma transmite por ronda"],
   r"""**Partição do canal**:

- **TDMA** (*time division multiple access*): o tempo divide-se em **rondas**, cada estação tem uma *slot* fixa. As *slots* sem dados **desperdiçam-se**; exige relógios sincronizados.
- **FDMA** (*frequency division*): o espectro divide-se em **bandas**, uma fixa por estação. Uma banda sem uso desperdiça-se.

Aqui: 3 das 6 *slots* têm dados, **50 %**. É justo e eficiente com **carga alta**, mas mau com carga baixa: um nó sozinho só tem $1/N$.

*Multiple access* quer dizer **vários nós** a transmitir; no TDM e no FDM (capítulo 1 do resumo) era **um só nó** com vários fluxos.""",
   [r"No TDMA cada slot é de uma estação; ninguém usa a dos outros.", r"Cada estação usa 1/6 (a sua slot); as 3 juntas, 1/2.", r"Em cada ronda há 6 slots, e 3 levam dados."],
   r"TDMA/FDMA: pedaço fixo, desperdiçado se vazio."),
 Q("H65", "aloha", r"**Slotted ALOHA**: com uma colisão, cada nó retransmite em cada *slot* seguinte com probabilidade $p$. Com $N$ nós sempre com dados, a eficiência é $E(p) = Np(1-p)^{N-1}$. Com $N = 4$ e o melhor $p$, quanto vale?",
   r"≈ 0,42, com p = 1/4", [r"≈ 0,37, com p = 1/4", r"≈ 0,18, com p = 1/7", r"1, com p = 1"],
   r"""**Acesso aleatório**: quem quer transmitir, transmite à taxa total $R$, sem combinar nada. Se dois o fazem, colidem e tentam outra vez mais tarde.

**Slotted ALOHA**: tempo em *slots* do tamanho de uma trama, nós sincronizados, só se começa no início de uma *slot*. Trama nova → envia na próxima *slot*. Colisão → em cada *slot* seguinte, retransmite com probabilidade $p$.

**Eficiência** = fração de *slots* com sucesso. Um nó tem sucesso se transmite e os outros não: $p(1-p)^{N-1}$; algum nó: $Np(1-p)^{N-1}$. A derivada anula-se em $p^* = 1/N$, e $E(p^*) = (1 - 1/N)^{N-1}$.

Com $N = 4$: $(3/4)^3 = 27/64 \approx 0{,}42$. Para $N \to \infty$: $\to 1/e \approx$ **0,37**. Com muitos nós, no melhor caso só 37 % das *slots* são úteis.""",
   [r"0,37 é o limite para muitos nós; com 4 dá (3/4)³ ≈ 0,42.", r"Esses são os valores do ALOHA puro.", r"Com p = 1 todos transmitem sempre e colidem sempre: eficiência 0."],
   r"slotted: p* = 1/N, E → 1/e ≈ 0,37."),
 Q("H66", "aloha", r"No **ALOHA puro** (sem *slots*), uma trama transmite-se logo que aparece. A eficiência máxima cai para $1/(2e) \approx 0{,}18$. Porquê?",
   r"uma trama colide com outras que comecem até uma trama antes ou depois", [r"porque os nós transmitem a metade da taxa", r"porque cada colisão obriga a esperar duas slots antes de retransmitir a trama", r"porque sem slots os nós deixam de ouvir o canal"],
   r"""Sem *slots*, uma trama que começa em $t_0$ colide com qualquer outra que comece em $[t_0 - 1,\ t_0 + 1]$: as de antes apanham-lhe o início, as de depois o fim. A janela de perigo é **o dobro**.

Contas: sucesso de um nó $= p(1-p)^{N-1}(1-p)^{N-1} = p(1-p)^{2(N-1)}$. $E = Np(1-p)^{2(N-1)}$, máximo em $p^* = 1/(2N-1)$, e $E \to 1/(2e) \approx 0{,}18$. **Metade** do *slotted*. Em troca, é mais simples: não precisa de relógios sincronizados.""",
   [r"Transmitem à taxa total; o problema é a janela de colisão.", r"No ALOHA puro nem há slots.", r"No ALOHA (puro ou slotted) nunca se ouve o canal; isso é o CSMA."],
   r"puro: janela de colisão dupla → 1/(2e) ≈ 0,18."),
 Q("H67", "aloha", r"O **CSMA** escuta antes de transmitir: só transmite se o canal estiver livre. Mesmo assim há colisões. Porquê?",
   r"o sinal demora a chegar: dois nós podem não se ouvir a tempo", [r"porque os nós escutam só de vez em quando", r"porque o router reserva o canal livre para os seus próprios anúncios", r"porque o CSMA não verifica o CRC das tramas"],
   r"""**CSMA** (*Carrier Sense Multiple Access*): canal livre → transmite a trama inteira; ocupado → adia.

Por causa do **atraso de propagação**, um nó pode começar a transmitir quando o sinal de outro **ainda não lhe chegou**: julga o canal livre. As duas colidem, e perde-se **todo o tempo de transmissão** das tramas. A distância e a velocidade de propagação influem na probabilidade de colisão.

**CSMA/CD** (*Collision Detection*): deteta a colisão depressa e **aborta**, desperdiçando menos. Detetar é **fácil com fios** (mede-se o sinal, compara-se o enviado com o recebido) e **difícil sem fios** (o sinal recebido é muito mais fraco do que o próprio).""",
   [r"Escutam antes de cada transmissão; o problema é o atraso.", r"O router não ocupa o canal à toa.", r"O CRC deteta erros de bits; não evita colisões."],
   r"CSMA colide por causa da propagação; CD aborta cedo."),
 Q("H68", "aloha", r"No CSMA/CD há um **tamanho mínimo de trama**: $d_{trans} > 2\,d_{prop,max}$. Numa LAN a 10 Mbps com 2,5 km entre os nós mais afastados (propagação a $2\times10^8$ m/s), qual é a trama mínima?",
   r"250 bits", [r"125 bits", r"500 bits", r"25 bits"],
   r"""Porquê o 2: no pior caso, A transmite; o sinal chega ao fim da rede ($d_{prop}$); um nó lá começa a transmitir mesmo antes; a colisão tem de **voltar** até A ($d_{prop}$). Se a trama de A já tiver acabado, **A não vê a colisão** (mas ela aconteceu). Por isso A tem de estar ainda a transmitir: $d_{trans} > 2\,d_{prop}$.

Contas:

1. $d_{prop} = 2500 / (2\times10^8) = 12{,}5$ µs.
2. $d_{trans} > 25$ µs.
3. $L = d_{trans} \times R > 25\times10^{-6} \times 10^7 = 250$ bits.

A Ethernet usa **512 bits** (64 bytes), com folga.""",
   [r"Esqueceu o 2 (ida e volta).", r"Usou 4 vezes a propagação.", r"Errou uma potência de 10."],
   r"trama mínima: L/R > 2·d_prop."),
 Q("H89", "aloha", r"E se a trama for curta demais? A e B estão nas pontas do cabo, à distância de um atraso $\tau$, e C está no meio. Os dois começam em $t=0$, com tramas que duram um pouco **menos** do que $\tau$. O que acontece?",
   r"colidem em C, e nem A nem B dão por isso", [r"não colidem, porque as tramas são curtas demais para se cruzarem", r"colidem em C, e os dois detetam a colisão em $2\tau$", r"colidem em A e em B, mas C recebe bem as duas tramas"],
   r"""O sinal de B chega a A em $\tau$, quando A **já acabou** de transmitir. Para A, a trama correu bem. Com B é igual. Mas em C os dois sinais sobrepõem-se: a colisão existe, e **ninguém a deteta nem retransmite**.

É por isso que a trama tem de durar mais de $2\tau$.

Daqui sai também a eficiência. Só os primeiros $2\tau$ de cada trama correm risco de colisão:

- **tramas maiores** → parte segura maior → mais eficiência;
- **propagação maior** → mais tempo em risco → menos eficiência.""",
   [r"Os sinais cruzam-se no meio, onde está C.", r"Em $2\tau$ já ninguém está a transmitir.", r"É ao contrário: a colisão é em C."],
   r"trama < 2τ: pode haver colisão invisível."),
 A("D-F113", "aloha", "F11.3", ["(a)", "(b)", "(c)", "(d)"],
   r"**Ficha 11, Ex. 3 — CSMA/CD.** Segmento com A numa ponta, B na outra e C no meio; o atraso entre A e B é $\tau$. (a) Dá instantes e durações em que A e B colidem em C sem se aperceberem. (b) No pior caso, quanto tempo passa desde que um nó começa a transmitir até detetar uma colisão? (c) Com mais nós em qualquer ponto do segmento, qual é a menor duração de trama que garante a deteção? (d) Porque cresce a eficiência com o tamanho das tramas e diminui com a propagação?",
   r"pior caso 2τ; trama > 2τ."),
 Q("H69", "turnos", r"Terceira classe: **por turnos** (*polling* e passagem de testemunho). Que problema têm as duas?",
   r"overhead, latência e um ponto único de falha", [r"colisões frequentes com carga alta", r"um nó sozinho só consegue 1/N da capacidade", r"precisam de relógios sincronizados em todos os nós"],
   r"""| classe | carga alta | carga baixa |
|:--|:--|:--|
| partição | eficiente e justa | má: um nó sozinho só tem $1/N$ |
| aleatório | colisões | ótima: um nó usa tudo |
| por turnos | quer o melhor dos dois mundos | |

- ***Polling***: um **mestre** convida cada **escravo**, à vez (bom para escravos simples). Problemas: *overhead*, latência, e se o **mestre** falha, tudo pára.
- **Testemunho** (*token*): uma mensagem de controlo passa de nó em nó; só quem a tem transmite. Problemas: *overhead*, latência, e se o **testemunho** se perde, tudo pára.

Exemplos: partição: TDMA, FDMA, CDMA; aleatório: ALOHA, CSMA, **CSMA/CD (Ethernet)**, **CSMA/CA (802.11)**; turnos: Bluetooth, FDDI, Token Ring.""",
   [r"Nos turnos só um transmite de cada vez: não há colisões.", r"Isso é da partição do canal (TDMA/FDMA).", r"Isso é do TDMA e do slotted ALOHA."],
   r"turnos: overhead, latência, ponto único de falha."),
])

# ═══════════════════════ 12 · MAC e ARP ═══════════════════════
cap("12-mac-arp", "12 · Endereços MAC e ARP",
 r"Na ligação, a trama tem de dizer a que vizinho se destina. O endereço IP não serve para isso: é preciso um endereço da própria ligação.", [
 Q("H70", "arp", r"O IP leva o datagrama até à sub-rede de destino. O **endereço MAC** leva a trama até à interface vizinha. Porque é que o MAC é “portável” e o IP não?",
   r"o MAC é plano e fixo na placa; o IP depende da sub-rede", [r"o MAC é hierárquico e o IP é plano", r"o MAC tem 32 bits e o IP tem 48", r"o MAC é dado pelo DHCP e o IP pelo fabricante"],
   r"""O **endereço MAC** (físico) tem **48 bits** na maioria das LANs, em hexadecimal: `1A-2F-BB-76-09-AD`. Está gravado na ROM da placa (em geral pode mudar-se por *software*). **Cada interface tem um MAC único**: o IEEE coordena, e cada fabricante compra uma parte do espaço. O de difusão é `FF-FF-FF-FF-FF-FF`.

Analogia: o MAC é o **número do Cartão de Cidadão** (vai contigo para todo o lado: **plano, portável**); o IP é a **morada** (muda quando mudas de casa: **hierárquico**, depende da sub-rede).""",
   [r"É ao contrário: o IP é hierárquico (prefixo + máquina) e o MAC plano.", r"Trocado: o IP tem 32 bits e o MAC 48.", r"Trocado: o MAC vem do fabricante e o IP pode vir do DHCP."],
   r"MAC = cartão de cidadão; IP = morada."),
 Q("H71", "arp", r"O portátil sabe o IP de B (na mesma LAN), mas não o MAC. Usa o **ARP**. Como?",
   r"difunde o pedido; B responde só ao portátil", [r"pergunta ao servidor DHCP, que guarda os MAC", r"envia o pedido diretamente para o MAC de B", r"B anuncia o seu MAC periodicamente a todos"],
   r"""**ARP** (*Address Resolution Protocol*): dado o IP de um nó **na mesma LAN**, descobre o MAC.

1. A **difunde** um pedido ARP com o IP de B (MAC de destino `FF-FF-FF-FF-FF-FF`). Todos o recebem.
2. B responde **só a A** (*unicast*), com o seu MAC. Sabe o de A porque vinha no pedido.
3. A guarda na **tabela de ARP**: `<IP; MAC; TTL>`. O TTL faz a entrada **expirar** se não for refrescada (se a máquina mudar de placa, a tradução velha desaparece).

É *plug-and-play*: a tabela enche-se sozinha.""",
   [r"O DHCP dá endereços IP; não resolve MAC.", r"Se A soubesse o MAC de B, não precisava de perguntar.", r"Ninguém anuncia: pergunta-se quando é preciso."],
   r"ARP: pedido em difusão, resposta unicast, cache com TTL."),
 Q("H72", "arp", r"""![](assets/guia-redes/lan_arp.svg)

A envia um datagrama para B, que está **noutra LAN**, através de R. Que MAC de destino põe A na trama?""",
   r"o da interface de R na LAN 1, `E6-E9-00-17-BB-4B`", [r"o de B, `49-BD-D2-C7-56-2A`", r"o de difusão, `FF-FF-FF-FF-FF-FF`", r"o da interface de R na LAN 2, `1A-23-F9-CD-06-9B`"],
   r"""Passo a passo:

1. A faz o datagrama: IP origem `111.111.111.111`, IP destino `222.222.222.222`.
2. Pela tabela de encaminhamento, o próximo salto é a *gateway* `111.111.111.110` (R).
3. Por ARP, A descobre o MAC **dessa interface** de R: `E6-E9-00-17-BB-4B`.
4. A envia a trama: MAC origem `74-29-9C-E8-FF-55`, MAC destino `E6-E9-00-17-BB-4B`.
5. R tira o datagrama, vê que é para B, e que B está ligado diretamente.
6. Por ARP na LAN 2, R descobre o MAC de B, e envia uma trama nova: origem `1A-23-F9-CD-06-9B`, destino `49-BD-D2-C7-56-2A`.

R tem **duas tabelas de ARP**, uma por LAN. A nunca pergunta o MAC de B: o ARP **não sai da LAN**.""",
   [r"B não está na LAN de A: a trama só chega até ao vizinho, R.", r"Difusão é só para o pedido ARP, não para os dados.", r"Essa interface de R está na LAN 2; A não a alcança."],
   r"MAC de destino = o do próximo salto."),
 Q("H73", "arp", r"Ao longo do caminho de A até B, o que muda e o que se mantém?",
   r"os IP mantêm-se; os MAC mudam em cada salto", [r"os MAC mantêm-se; os IP mudam em cada salto", r"mudam os dois em cada salto", r"mantêm-se os dois do princípio ao fim"],
   r"""**Os endereços IP mantêm-se; os MAC mudam em cada salto.**

- O IP é da **camada de rede**, que entrega ao **destino final**: tem de ficar igual.
- O MAC é da **camada de ligação**, que entrega entre máquinas **adjacentes**: só vale numa ligação.

| ligação | IP | MAC |
|:--|:--|:--|
| A → R | 111.111.111.111 → 222.222.222.222 | 74-29-...-55 → E6-E9-...-4B |
| R → B | 111.111.111.111 → 222.222.222.222 | 1A-23-...-9B → 49-BD-...-2A |

(Exceção que já conheces: o NAT, capítulo 5, mexe nos IP de propósito.)""",
   [r"Trocado.", r"Os IP ficam iguais (sem NAT).", r"Os MAC são de cada ligação: mudam."],
   r"IP de ponta a ponta; MAC salto a salto."),
])

# ═══════════════════════ 13 · Ethernet e comutadores ═══════════════════════
cap("13-ethernet-comutadores", "13 · Ethernet e comutadores",
 r"Na LAN com fios da faculdade corre a Ethernet. Como é a trama, como resolve as colisões, e o que faz a caixa (comutador) onde ligas o cabo?", [
 Q("H74", "eth", r"Na trama Ethernet, os dados ocupam **46 a 1500 bytes**. Porquê um mínimo de 46?",
   r"para a trama ter pelo menos 64 bytes, a mínima do CSMA/CD", [r"porque um cabeçalho IP tem 46 bytes", r"para o preâmbulo ter espaço para sincronizar", r"porque o CRC de 32 bits só funciona com 46 bytes de dados ou mais"],
   r"""A trama (bytes):

| preâmbulo | SFD | destino | origem | tipo | dados | CRC |
|:--|:--|:--|:--|:--|:--|:--|
| 7 | 1 | 6 | 6 | 2 | 46–1500 | 4 |

- **Preâmbulo**: 7 bytes `10101010` e o SFD `10101011`. Sincroniza o relógio do recetor; o último 1 diz "a trama começa já".
- **Endereços** MAC: se o destino é o meu MAC ou o de difusão, passo à camada de rede; senão, ignoro.
- **Tipo**: o protocolo de cima (normalmente IP).
- **CRC** no fim (calculado a transmitir); com erro, a trama é descartada.

Mínimo: $6 + 6 + 2 + 46 + 4 = 64$ bytes $= 512$ bits: é a trama mínima do CSMA/CD (capítulo 11).""",
   [r"O cabeçalho IP tem 20 bytes (sem opções).", r"O preâmbulo tem os seus 8 bytes, à parte dos dados.", r"O CRC funciona com qualquer tamanho."],
   r"trama mínima 64 B = 512 bits (CSMA/CD)."),
 Q("H75", "eth", r"Uma trama Ethernet chega com erro e é descartada. Quem recupera a perda?",
   r"o TCP, se a aplicação o usar; a Ethernet não confirma", [r"a placa de rede, que pede a retransmissão", r"o comutador, que guarda uma cópia da trama e a volta a enviar", r"o router, com uma mensagem ICMP"],
   r"""A Ethernet é **sem conexões** (não há *handshake* entre as placas) e **não fiável** (a placa recetora não envia confirmações, nem positivas nem negativas).

O fluxo de datagramas que chega à camada de rede pode ter "buracos". Com **TCP**, os buracos recuperam-se (retransmissão). Sem TCP (ex.: UDP), a aplicação recebe os dados com buracos.

O protocolo MAC da Ethernet é o **CSMA/CD**.""",
   [r"A Ethernet não tem ACKs nem retransmissões.", r"O comutador não guarda cópias para retransmitir.", r"O router não sabe de perdas na LAN, e o ICMP não retransmite."],
   r"Ethernet: sem ACKs; perdas → TCP."),
 Q("H76", "eth", r"No CSMA/CD da Ethernet, depois de uma colisão, o nó envia um sinal de empastelamento e faz ***backoff* exponencial**. Depois da **3.ª colisão** da mesma trama, de onde escolhe $K$, e quanto espera?",
   r"K de {0, …, 7}; espera K × 512 tempos de bit", [r"K de {0, …, 3}; espera K × 512 tempos de bit", r"K de {0, 1, 2}; espera K × 64 tempos de bit", r"K de {0, …, 7}; espera K × 512 bytes"],
   r"""O algoritmo:

1. Canal livre? Transmite. Ocupado? Espera até ficar livre.
2. Se acabar sem colisão, terminou.
3. Se deteta colisão: **aborta** e envia **48 bits de empastelamento** (*jamming*), para todos darem pela colisão.
4. ***Backoff***: depois da $m$-ésima colisão, escolhe $K$ ao acaso em $\{0, 1, \dots, 2^m - 1\}$ (com $m$ no máximo 10) e espera $K \times 512$ tempos de bit. Volta a 1.

Com $m = 3$: $K \in \{0, \dots, 7\}$. A 100 Mbps um bit dura 10 ns, e 512 bits 5,12 µs: espera até 35,84 µs, em média $3{,}5 \times 5{,}12 = 17{,}92$ µs.

O *backoff* adapta-se à carga: mais colisões, esperas maiores. A 10 Mbps, com $K = 1023$, espera ≈ 52 ms.""",
   [r"{0, …, 3} é depois da 2.ª colisão.", r"O intervalo é 2^m − 1 = 7, e a unidade são 512 tempos de bit.", r"A unidade são 512 tempos de bit (uma slot), não 512 bytes."],
   r"m-ésima colisão: K ∈ {0..2^m−1}, × 512 tempos de bit."),
 Q("H77", "eth", r"Dois nós colidem pela **primeira vez**. Qual é a probabilidade de voltarem a colidir na tentativa seguinte?",
   r"1/2", [r"1/4", r"1/8", r"0"],
   r"""Depois da 1.ª colisão, cada um escolhe $K \in \{0, 1\}$. Os 4 casos igualmente prováveis: (0,0), (0,1), (1,0), (1,1). Colidem se escolherem o **mesmo** $K$: 2 casos em 4, **1/2**.

Se colidirem, passam a $\{0,1,2,3\}$: a probabilidade de escolherem o mesmo cai para 1/4. É assim que o *backoff* os vai separando.

**Eficiência do CSMA/CD**: $1/(1 + 5\,t_{prop}/t_{trans})$. Tende para 1 com distâncias curtas ou tramas longas. Ex.: 10 Mbps, $t_{prop} = 12{,}5$ µs: tramas de 1500 B dão ≈ 0,95; de 64 B, ≈ 0,45. É melhor do que o ALOHA, e simples e barato: foi por isso que a Ethernet ganhou.""",
   [r"1/4 é a probabilidade de os dois escolherem 0 (um só caso).", r"1/8 seria depois da 3.ª colisão, e só para um valor.", r"Podem escolher o mesmo K."],
   r"1.ª colisão: K ∈ {0,1} → 1/2 de voltar a colidir."),
 Q("H78", "sw", r"Antes havia **hubs**; hoje há **comutadores** (*switches*). Qual é a diferença?",
   r"o hub repete bits para todos; o comutador reenvia tramas só para onde vão", [r"o hub lê os endereços IP; o comutador lê os MAC", r"o hub tem um domínio de colisão por porta; o comutador um só", r"o hub separa domínios de difusão; o comutador não"],
   r"""- **Hub** (concentrador): repetidor "estúpido" da **camada física**. O que entra por uma porta sai por todas, ao mesmo débito, sem *buffers*. Todos os nós ligados podem colidir: **um só domínio de colisão** (um barramento lógico). As colisões detetam-nas as placas.
- **Comutador**: da **camada de ligação**. **Armazena e reenvia** tramas, **seletivamente**, pelo MAC de destino. Cada porta é um **domínio de colisão** próprio, e cada ligação é *full duplex*, sem colisões: A→A' e B→B' ao mesmo tempo. Mas há **um só domínio de difusão** (uma trama de difusão vai para todas as portas). É **transparente** e *plug-and-play*.

Topologia: antes, barramento num cabo coaxial; depois, estrela com *hub*; hoje, estrela com comutador.""",
   [r"Nenhum dos dois olha para IP (isso é o router).", r"Trocado: o hub junta tudo num domínio; o comutador separa por porta.", r"Nenhum dos dois separa difusões; só o router."],
   r"hub = 1 domínio de colisão; switch = 1 por porta; difusão até ao router."),
 Q("H79", "sw", r"Um comutador de 4 portas tem a tabela vazia. A (porta 1) envia uma trama a D (porta 4). O que faz?",
   r"aprende (A, porta 1) e envia pelas portas 2, 3 e 4", [r"aprende (D, porta 4) e envia só pela porta 4, onde está o D", r"descarta a trama, porque não conhece D", r"aprende (A, porta 1) e envia só pela porta 4"],
   r"""**Auto-aprendizagem**: quando chega uma trama, o comutador aprende onde está o **emissor**: guarda (MAC de **origem**, porta de entrada, TTL).

**Filtragem e reenvio**:

1. regista a porta do emissor;
2. procura o MAC de **destino** na tabela;
3. se está, e na **mesma porta** por onde a trama chegou: **descarta** (filtra); noutra porta: **reenvia só por ela**;
4. se não está: **inunda** (todas as portas menos a de entrada).

Aqui: aprende (A, 1); D é desconhecido, inunda por 2, 3 e 4. Quando D responder, aprende (D, 4) e envia só pela porta 1. Com vários comutadores ligados, é igual: a tabela pode ter muitas entradas para a mesma porta.""",
   [r"Aprende o emissor (A), não o destino; D ainda não enviou nada.", r"Não conhecer o destino leva a inundar, não a descartar.", r"Ainda não sabe que D está na porta 4."],
   r"aprende a origem; destino desconhecido → inunda."),
 Q("H80", "sw", r"Um *router* R liga ao comutador S1 (com H1, H2, H3) e ao comutador S2 (com H4 e um *hub* onde estão H5, H6, H7). Quantos domínios de colisão e de difusão há?",
   r"7 de colisão e 2 de difusão", [r"9 de colisão e 1 de difusão", r"2 de colisão e 7 de difusão", r"7 de colisão e 1 de difusão"],
   r"""**Colisão**: cada porta de comutador ou de *router* é um domínio; o *hub* junta tudo o que tem num só.

R–S1, S1–H1, S1–H2, S1–H3, R–S2, S2–H4, e S2–*hub* (com H5, H6, H7): **7**.

**Difusão**: comutadores e *hubs* deixam passar a difusão; o *router* não. Lado de S1 e lado de S2: **2** (e 2 sub-redes IP).

Comutadores vs *routers*: ambos *store-and-forward*. O *router* é da camada de rede (tabelas de encaminhamento, algoritmos de encaminhamento); o comutador é da ligação (tabela de comutação, aprendizagem e filtragem).""",
   [r"O hub junta H5, H6 e H7 num só domínio de colisão; e o router separa a difusão em 2.", r"Trocado.", r"O router corta a difusão: são 2."],
   r"colisão: 1 por porta (hub = 1); difusão: até ao router."),
 Q("H81", "sw", r"Um só comutador pode fazer de várias LANs separadas: são as **VLAN**. Como sabe o comutador do outro lado de um cabo *trunk* a que VLAN pertence uma trama?",
   r"a trama leva uma tag 802.1Q com o ID da VLAN", [r"pelo endereço IP de destino da trama", r"cada VLAN tem o seu próprio cabo trunk", r"pelo MAC de origem, que é diferente em cada VLAN"],
   r"""Uma **VLAN** é um comutador "lógico": um comutador físico simula vários, isolados. Cada VLAN é **um domínio de difusão**.

- Portas em **modo acesso**: pertencem a uma VLAN; as tramas vão normais.
- Portas em **modo *trunk***: ligam comutadores e levam várias VLANs. Cada trama leva uma ***tag* 802.1Q** de 4 bytes, entre o MAC de origem e o tipo: tipo `0x8100`, prioridade (3 bits), DEI (1 bit) e **VLAN ID** (12 bits: **4096** VLANs). Por isso, no *trunk*, os dados vão de 42 a 1500 bytes.

Uma difusão da VLAN 10 sai só pelas portas de acesso da VLAN 10 e pelos *trunks* que a levam.""",
   [r"O comutador não lê IP.", r"Um trunk leva muitas VLANs no mesmo cabo; é para isso que serve a tag.", r"O MAC é da placa; não diz a VLAN."],
   r"trunk: tag 802.1Q (0x8100, ID de 12 bits)."),
 A("D-C510", "sw", "C5.10", ["(a)"],
   r"**Treino — auto-aprendizagem.** Um comutador de 4 portas, tabela vazia: A na porta 1, B na 2, C na 3, D na 4. Chegam, por esta ordem: A → D, D → A, B → A, C → D, A → B. Para cada trama, diz o que o comutador aprende e por que portas a envia.",
   r"aprende a origem; conhecido → essa porta; desconhecido → inunda."),
])

# ═══════════════════════ 14 · Sem fios ═══════════════════════
cap("14-sem-fios", "14 · Sem fios: 802.11",
 r"Último salto da história: o teu portátil no Wi-Fi. O ar é um meio partilhado difícil.", [
 Q("H82", "wifi", r"Porque é a comunicação sem fios mais difícil, mesmo ponto-a-ponto?",
   r"sinal fraco, interferências e reflexões com atrasos", [r"porque os terminais sem fios estão sempre em movimento", r"porque o ar não deixa passar tramas maiores do que 64 bytes", r"porque cada AP só aceita um terminal de cada vez"],
   r"""Componentes: **terminais** (fixos ou móveis: **sem fios não é o mesmo que mobilidade**), **estações-base** (pontos de acesso, torres de telemóvel) ligadas à rede com fios, e a **ligação sem fios**.

Diferenças face aos fios:

- **sinal mais fraco**: atenua-se com o quadrado da distância;
- **interferência**: outros aparelhos na mesma frequência, motores, micro-ondas;
- **propagação multi-caminho**: reflexões em objetos e no chão chegam com atrasos ligeiramente diferentes.

Taxas e alcances: Bluetooth 2 Mbps (10–30 m); 802.11b 11 Mbps, g 54 Mbps, n 600 Mbps, ac 3,5 Gbps, ax 14 Gbps; 4G e 5G a longa distância (5–20 km).""",
   [r"Sem fios ≠ mobilidade: um terminal sem fios pode estar parado.", r"O tamanho das tramas não é o problema do meio.", r"Um AP serve muitos terminais."],
   r"sem fios: atenuação, interferência, multi-caminho."),
 Q("H83", "wifi", r"A e C estão ao alcance do AP B, mas uma parede impede-os de se ouvirem. Este é o problema do **terminal escondido**. O que acontece com CSMA?",
   r"A e C julgam o canal livre e colidem em B", [r"A e C ouvem-se através de B e esperam", r"B reenvia a trama de A para C", r"as tramas de A e C colidem na parede"],
   r"""**Terminal escondido**: A e B ouvem-se, B e C ouvem-se, mas A e C **não**. Quando C transmite para B, A escuta, não ouve nada, e transmite também. As tramas colidem **em B**, e nem A nem C dão por isso.

O mesmo acontece por **atenuação**, sem parede: A e C estão demasiado longe um do outro.

Por isso o 802.11 **não deteta colisões**: seria difícil (o sinal próprio abafa o que se recebe) e, aqui, impossível (a colisão é em B). Em vez disso **evita-as**: **CSMA/CA** (*Collision Avoidance*).""",
   [r"B não repete os sinais de um para o outro.", r"O AP não reenvia tramas entre terminais por causa disto.", r"A colisão é onde os dois sinais se juntam: no recetor B."],
   r"terminal escondido: colisão no AP que ninguém ouve."),
 Q("H84", "wifi", r"No **CSMA/CA** do 802.11, o recetor envia um **ACK** depois de receber cada trama. Porque é preciso aqui e não na Ethernet?",
   r"sem deteção de colisões, o emissor não sabe se a trama chegou", [r"porque o 802.11 não tem CRC nas tramas", r"porque o ACK serve para o AP aprender o MAC de cada terminal", r"porque o TCP não funciona sem fios"],
   r"""O CSMA/CA:

**Emissor**

1. Canal livre durante **DIFS** → transmite a trama inteira (sem deteção de colisão).
2. Canal ocupado → escolhe um **tempo aleatório**; o contador **só desconta com o canal livre**; ao chegar a 0, transmite.
3. Sem ACK → **aumenta exponencialmente** o intervalo do tempo aleatório e volta a 2.

**Recetor**: trama bem recebida → **ACK** depois de **SIFS** (mais curto que o DIFS, para o ACK passar à frente).

Como não deteta colisões, o ACK é a única forma de o emissor saber que correu bem. E sem fios os erros são muito mais frequentes (fiabilidade na ligação, capítulo 10).""",
   [r"O 802.11 tem CRC; o ACK é por causa das colisões e dos erros.", r"O ACK confirma a trama; não é para aprender MAC.", r"O TCP funciona sem fios; o ACK é da camada de ligação."],
   r"CSMA/CA: DIFS, backoff só com canal livre, ACK após SIFS."),
 Q("H90", "wifi", r"Vê o contador a funcionar. DIFS = 2 e dados = 6. O canal fica livre em $t = 8$. S2 tem *backoff* 4 e S3 tem *backoff* 6. Quando transmite **S3** (sem contar os ACK)?",
   r"em 24", [r"em 16", r"em 22", r"em 28"],
   r"""![](assets/guia-redes/csma_ca.svg)

Em cima na figura:

1. S2 e S3 esperam DIFS: $8 + 2 = 10$. Começam a contar.
2. S2 chega a 0 em $10 + 4 = 14$ e transmite até $14 + 6 = 20$. S3 gastou 4 e **pára em 2**.
3. S3 espera **outra vez DIFS** ($20 + 2 = 22$) e conta só os **2 que faltavam**: $22 + 2 = 24$.

Não há novo sorteio: quem já esperou fica mais perto da sua vez.

Em baixo, com ACK: depois dos dados, o AP espera **SIFS** e responde. Os outros só começam o DIFS quando o ACK acaba.""",
   [r"Esqueceu que S2 ocupa o canal a partir de 14.", r"Falta contar os 2 de backoff que sobraram.", r"Recomeçou o backoff do 6; só faltavam 2."],
   r"o backoff pára com o canal ocupado e retoma onde ficou."),
 Q("H85", "wifi", r"Para tramas longas, o emissor pode **reservar o canal** com RTS/CTS. Como fica C (escondido de A) a saber que deve esperar?",
   r"ouve o CTS que o AP difunde", [r"ouve o RTS que A envia", r"recebe um ACK do AP", r"não fica a saber: RTS/CTS não ajuda com terminais escondidos"],
   r"""1. A envia um **RTS** (*request to send*) curto ao AP, com CSMA. Os RTS podem colidir, mas são curtos.
2. O AP **difunde** um **CTS** (*clear to send*) com a duração da reserva. **Todos** ouvem o AP, incluindo C.
3. Os outros **adiam** durante essa duração, como se ouvissem o canal ocupado.
4. A envia os dados; o AP responde ACK.

As colisões passam a ser só entre tramas de reserva, curtas. É a solução para o terminal escondido: C não ouve A, mas ouve o AP.""",
   [r"C não ouve A (é esse o problema).", r"O ACK vem no fim; não serve para reservar.", r"Ajuda, precisamente porque o CTS vem do AP, que todos ouvem."],
   r"RTS ao AP; CTS do AP para todos."),
 Q("H86", "wifi", r"No 802.11b, o canal $n$ tem frequência central $2412 + 5(n-1)$ MHz e ocupa 22 MHz. Três APs vizinhos: que canais lhes dás para não se sobreporem?",
   r"1, 6 e 11", [r"1, 2 e 3", r"1, 3 e 5", r"6, 7 e 8"],
   r"""Os centros dos canais distam só **5 MHz**, mas cada canal ocupa **22 MHz**: canais próximos sobrepõem-se e interferem. Para não se sobreporem, os centros têm de distar mais de 22 MHz, ou seja **pelo menos 5 canais** (25 MHz).

Escolha clássica: **1, 6 e 11** (2412, 2437 e 2462 MHz). Na Europa há os canais 1 a 13 (EUA 1 a 11, Japão 1 a 14), por isso também servem 2, 7, 12 ou 3, 8, 13. No 802.11g/n com 20 MHz: 1, 5, 9 e 13.

Modos do 802.11: **infra-estruturado** (pelo AP) ou ***ad-hoc*** (diretamente). Um ***Basic Service Set*** (BSS, a "célula") tem os terminais e, com infra-estrutura, o AP.""",
   [r"Distam 5 MHz: sobrepõem-se quase por completo.", r"Distam 10 MHz < 22: sobrepõem-se.", r"Seguidos: sobrepõem-se."],
   r"802.11b: 1, 6, 11 (5 canais de distância)."),
])

# ═══════════════════════ gerar ═══════════════════════
ITENS = [it for _, _, _, its in CAPITULOS for it in its]
ids = [it["id"] for it in ITENS]
assert len(ids) == len(set(ids)), "id repetido"

# figura da Ficha 10 (as caixas pratica não entram no guia HTML, por isso o build.py não a converte)
for stem in ["ficha10_redes", "grafo_dijkstra", "as_bgp", "lan_arp", "csma_ca"]:
    pdf, svg = REDES / "figuras" / f"{stem}.pdf", FIG / f"{stem}.svg"
    if not svg.exists() or svg.stat().st_mtime < pdf.stat().st_mtime:
        subprocess.run(["pdftocairo", "-svg", str(pdf), str(svg)], check=True)

def bloco_sol(num):
    m = re.search(rf"^### {re.escape(num)} ---.*?\n(.*?)(?=^### |^## |\Z)", SOL, re.S | re.M)
    assert m, f"{num} não está no SOLUCOES_Redes.md"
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
pos = [i % 4 for i in range(len(mcs))]
random.Random(20261202).shuffle(pos)
POS = {it["id"]: p for it, p in zip(mcs, pos)}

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
    var = f"Q_R3_C{k}"
    body = ",\n".join("  " + json.dumps(e, ensure_ascii=False) for e in entries)
    (OUT / f"{slug}.js").write_text(
        f"/**\n * Quiz-história — {titulo} (Redes de Comunicação, 3.º teste).\n"
        f" * GERADO por tools/redes-guide/perguntas3.py — edita lá, não aqui.\n"
        f" * Esquema: [topic, id, questionHtml, [4 options] | null, correctIdx | -1, explanationHtml, hintHtml]\n */\n"
        f"/* eslint-disable */\nconst {var} = [\n{body},\n];\n")
    variaveis.append(var); ficheiros.append(slug)

(ROOT / "output-redes3.js").write_text(
    "/* GERADO por tools/redes-guide/perguntas3.py: o quiz-história do 3.º teste, pela ordem da história. */\n"
    f"const ALL = [{', '.join('...' + v for v in variaveis)}];\n")
pagina = ROOT / "redes3.html"
h = pagina.read_text()
tags = "\n".join(f'<script src="assets/js/data/questions-redes3/{f}.js"></script>' for f in ficheiros)
h = re.sub(r'(?:<script src="assets/js/data/questions-redes3/[^"]+"></script>\n)+', tags + "\n", h)
pagina.write_text(h)

# ── a mesma história em PDF, para ler de seguida (guia do 3.º teste) ──
def para_pdf(md):
    return re.sub(r"assets/guia-redes/([\w-]+)\.svg", r"figuras/\1.pdf", md).replace("⊕", "XOR")

doc = ["---", 'title: "Redes de Comunicação --- 3.º teste: a matéria como uma história"',
       'subtitle: "Camada de Rede depois da fragmentação e Camada de Ligação de Dados"', "---", "",
       r"""Este guia é o quiz do 3.º teste escrito de seguida. Cada pergunta começa onde a anterior acabou. Depois de cada pergunta vem a resposta certa e a explicação, que ensina o que é preciso para a pergunta seguinte. Lido do princípio ao fim, percorre a matéria toda pela ordem das aulas.

| palavra | quer dizer sempre |
|:--|:--|
| interface | a ligação de um aparelho a uma ligação física; tem um IP |
| prefixo | os bits da esquerda do endereço, que dizem a sub-rede |
| sub-rede | interfaces com o mesmo prefixo, que falam sem router |
| próximo salto | o router vizinho a quem se entrega o pacote |
| trama | a unidade da camada de ligação; leva um datagrama |
| nó | um terminal ou um router |
| colisão | dois sinais ao mesmo tempo no mesmo recetor |
"""]
n = 0
for slug, titulo, abertura, its in CAPITULOS:
    doc += [f"## {titulo}", "", f"*{abertura}*", ""]
    for it in its:
        n += 1
        if it["tipo"] == "mc":
            doc += [f"**{n}.** {it['texto']}", "", f"**Resposta:** {it['certa']}.", "", it["porque"], "",
                    f"*Para lembrar:* {it['lembrar']}", ""]
        else:
            doc += [f"**{n}. Exercício de desenvolvimento.** {it['texto']}", "", "**Resolução.**", "",
                    it["resolucao"], "", f"*Para lembrar:* {it['lembrar']}", ""]
fonte_pdf = para_pdf("\n".join(doc))

TPL = REDES.parent / "_shared" / "template"
tmpd = Path(tempfile.mkdtemp())
(tmpd / "guia.md").write_text(fonte_pdf)
subprocess.run(["pandoc", str(tmpd / "guia.md"), "-f", "markdown-implicit_figures", "-s",
                "-H", str(TPL / "preamble-v2.tex"),
                "--lua-filter", str(TPL / "div-envs.lua"), "--lua-filter", str(TPL / "auto-align.lua"),
                "-V", "lang=pt-PT", "-M", "estilo=v2", "-V", "fontsize=10pt",
                "-V", "geometry:left=2.2cm,right=2.2cm,top=2.1cm,bottom=2.3cm,headsep=14pt",
                "-V", "mainfont=Charter", "-V", "sansfont=Avenir Next", "-V", "mathfont=STIX Two Math",
                "--toc", "--toc-depth=2", "-o", str(tmpd / "guia.tex")], check=True, cwd=str(REDES))
r = subprocess.run(["tectonic", "-Z", f"search-path={REDES}", "--keep-logs", "--outdir", str(tmpd), str(tmpd / "guia.tex")],
                   capture_output=True, text=True)
if r.returncode != 0:
    sys.exit("Erro no PDF guia_redes_teste3.pdf:\n" + r.stderr[-2000:])
log = (tmpd / "guia.log").read_text(errors="replace")
for aviso in sorted(set(re.findall(r"Missing character.*|Overfull \\hbox \((?:[2-9]\d|\d{3,})\..*", log))):
    print(f"AVISO (guia_redes_teste3.pdf): {aviso}")
shutil.copy(tmpd / "guia.pdf", ROOT / "guia_redes_teste3.pdf")
shutil.rmtree(tmpd)
print("guia_redes_teste3.pdf gerado")
