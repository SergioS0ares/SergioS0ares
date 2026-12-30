"""Cada função devolve um SVG pronto. `l` é 0 para português e 1 para inglês."""

import math
import pathlib
import re

from pixel import MONO, SANS, esc, grade, largura_texto, quebra, quebra_rica, rng, svg, texto_pixel, texto_rico
import dados as D
import mina as M

PASTA = pathlib.Path(__file__).resolve().parent


def _embutir(pronto, x, y, w=None, h=None):
    """Põe um SVG já gerado dentro de outro, em (x, y), opcionalmente redimensionado para w x h."""
    raiz = re.match(r'<svg [^>]*>', pronto).group(0)
    W, H = (float(v) for v in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', raiz).groups())
    w, h = w or W, h or H
    return f'<svg x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" viewBox="0 0 {W:g} {H:g}">{pronto[len(raiz):-6]}</svg>'

# ---------------------------------------------------------------- faixas

CAMADAS = [
    dict(base='#7a4f2c', sp=['#6b4426', '#8a5a33'], topo='#5fa83a', ore=[]),
    dict(base='#7a4f2c', sp=['#6b4426', '#7d7d7d'], topo=None, ore=[('#7d7d7d', .18)]),
    dict(base='#7d7d7d', sp=['#6a6a6a', '#8f8f8f'], topo=None, ore=[('#2b2b2b', .07), ('#d8af93', .05), ('#f5c542', .02)]),
    dict(base='#4a4a55', sp=['#3d3d47', '#5a5a66'], topo=None, ore=[('#5fe3e0', .03), ('#3f63c9', .04), ('#c0392b', .04)]),
]


def faixa(indice, l):
    _, pt, en, y_nivel, c = D.FAIXAS[indice]
    cam, r, s, o = CAMADAS[c], rng(100 + indice), 12, []
    for x in range(0, 900, s):
        for y in range(0, 48, s):
            o.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{cam["base"]}"/>')
            for k in range(3):
                o.append(f'<rect x="{x + math.floor(r() * 4) * 3}" y="{y + math.floor(r() * 4) * 3}" width="3" height="3" fill="{cam["sp"][k % 2]}"/>')
            for cor, chance in cam['ore']:
                if r() < chance:
                    o.append(f'<rect x="{x + 3}" y="{y + 3}" width="3" height="3" fill="{cor}"/><rect x="{x + 6}" y="{y + 6}" width="3" height="3" fill="{cor}"/>')
            if cam['topo'] and y == 0:
                o.append(f'<rect x="{x}" y="0" width="{s}" height="4" fill="{cam["topo"]}"/>')
                if r() < .5:
                    o.append(f'<rect x="{x + 3}" y="4" width="3" height="3" fill="{cam["topo"]}"/>')
    titulo = (pt, en)[l]
    w = largura_texto(titulo, 3)
    o.append(f'<rect x="4" y="4" width="{w + 14}" height="40" fill="#0a0810" fill-opacity=".55"/>')
    o.append(texto_pixel(titulo, 3, '#ffffff', '#1b1b22', 10, 8))
    nivel = f'Y {y_nivel}'
    wy = largura_texto(nivel, 2)
    o.append(f'<rect x="{900 - 10 - wy - 12}" y="11" width="{wy + 12}" height="25" fill="#0a0810" fill-opacity=".55"/>')
    o.append(texto_pixel(nivel, 2, '#e0b040', '#1b1b22', 900 - 10 - wy - 6, 13))
    return svg(900, 48, ''.join(o))


# ---------------------------------------------------------------- topo

CEUS = {
    'manha': ['#3f8fd8', '#8fcdf5', '#d9f2ff'],
    'tarde': ['#2b1b4a', '#6b3f8f', '#f08a6b'],
    'noite': ['#060918', '#121a3a', '#2a2350'],
}
SOL = ['.yyyyyy.', 'yyyyyyyy', 'yyyYYyyy', 'yyYYYYyy', 'yyYYYYyy', 'yyyYYyyy', 'yyyyyyyy', '.yyyyyy.']
LUA = ['.mmmmmm.', 'mmmmmmmm', 'mmcmmmmm', 'mmmmmcmm', 'mmmmmmmm', 'mcmmmmmm', 'mmmmmcmm', '.mmmmmm.']
NUVEM = ['...wwww.....', '..wwwwwww...', '.wwwwwwwwww.', 'wwwwwwwwwwww']
COR_NUVEM = {'manha': '#ffffff', 'tarde': '#f7c6c0', 'noite': '#2b3058'}


def periodo(hora):
    if 5 <= hora < 12:
        return 'manha'
    if 12 <= hora < 18:
        return 'tarde'
    return 'noite'


def topo(l, ceu, repos):
    W, H = 900, 220
    c1, c2, c3 = CEUS[ceu]
    defs = (f'<linearGradient id="ceu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
            f'<stop offset="{.48 if ceu == "tarde" else .62}" stop-color="{c2}"/><stop offset="1" stop-color="{c3}"/></linearGradient>'
            '<pattern id="xp" width="20" height="10" patternUnits="userSpaceOnUse"><rect width="18" height="10" fill="#7cd64a"/>'
            '<rect x="18" width="2" height="10" fill="#5fa83a"/></pattern>'
            '<style>@keyframes tw{0%,100%{opacity:.15}50%{opacity:1}}.st{animation:tw 3s ease-in-out infinite}'
            '@keyframes vai{from{transform:translateX(430px);opacity:0}10%{opacity:.85}90%{opacity:.85}to{transform:translateX(900px);opacity:0}}'
            '.nv{animation:vai linear infinite;opacity:0}</style>')
    o = [f'<rect width="{W}" height="{H}" fill="url(#ceu)"/>']
    rs = rng(21)
    estrelas = []
    for _ in range(46):
        x, y, atraso = rs() * W, rs() * H * .62, rs() * 3
        estrelas.append(f'<rect class="st" x="{x:.1f}" y="{y:.1f}" width="3" height="3" fill="#fff" style="animation-delay:-{atraso:.2f}s"/>')
    if ceu == 'noite':
        o += estrelas
    if ceu == 'manha':
        o.append(grade(SOL, {'y': '#ffe066', 'Y': '#fff6b8'}, 5, W - 110 - 40, 26))
    elif ceu == 'tarde':
        o.append(grade(SOL, {'y': '#ff9a4d', 'Y': '#ffd08a'}, 6, W - 210 - 48, 104))
    else:
        o.append(grade(LUA, {'m': '#e6e6ef', 'c': '#b9b9c8'}, 5, W - 120 - 40, 24))
    for topo_n, dur, atraso in ((18, 60, 0), (44, 85, -30), (8, 110, -70)):
        o.append(f'<g class="nv" style="animation-duration:{dur}s;animation-delay:{atraso}s">'
                 f'{grade(NUVEM, {"w": COR_NUVEM[ceu]}, 6, 0, topo_n)}</g>')
    # morros com a jukebox e as notas
    r, s, jx = rng(7), 18, 720
    for x in range(0, W, s):
        extra = 0 if x == jx else math.floor(r() * 2)
        top = H - s * (2 + extra)
        k = 0
        for y in range(top, H, s):
            cor = '#5fa83a' if k == 0 else ('#7a4f2c' if k < 2 else '#6b6b74')
            o.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{cor}"/>')
            if k == 0:
                o.append(f'<rect x="{x}" y="{y + s - 5}" width="{s}" height="5" fill="#3f7d27"/>')
            if k >= 1 and r() < .22:
                o.append(f'<rect x="{x + 6}" y="{y + 6}" width="5" height="5" fill="#e8c35a"/>')
            k += 1
    jy = H - s * 3
    o.append(f'<g transform="translate({jx},{jy})"><rect width="18" height="18" fill="#6b4428"/><rect width="18" height="3" fill="#3b2516"/>'
             '<rect x="4" y="6" width="10" height="3" fill="#1d120b"/><rect y="15" width="18" height="3" fill="#4f321d"/>'
             '<rect width="3" height="18" fill="#4f321d"/><rect x="15" width="3" height="18" fill="#4f321d"/></g>')
    nota = ['00110', '00111', '00101', '00100', '01100', '11100', '11000']
    rects = ''.join(f'<rect x="{xx * 2}" y="{yy * 2}" width="2" height="2"/>' for yy, row in enumerate(nota) for xx in range(5) if row[xx] == '1')
    for n, cor in enumerate(['#7cd64a', '#ff79c6', '#8be9fd', '#e0b040']):
        dx = jx + 4 + (6 if n % 2 else -4)
        dx2 = dx + (10 if n % 2 else -8)
        o.append(f'<g fill="{cor}" opacity="0"><g>{rects}</g>'
                 f'<animateTransform attributeName="transform" type="translate" values="{dx},{jy - 12};{dx2},{jy - 72}" dur="3.2s" begin="{n * .8}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.15;.7;1" dur="3.2s" begin="{n * .8}s" repeatCount="indefinite"/></g>')
    if ceu == 'noite':
        o.append(f'<rect y="{H - 70}" width="{W}" height="70" fill="#080c28" fill-opacity=".42"/>')
    # nome, cargo e barra de XP; no céu claro da manhã, uma placa escura segura o contraste
    if ceu == 'manha':
        o.append('<rect x="20" y="79" width="424" height="68" fill="#140a28" fill-opacity=".38"/>')
    o.append(texto_pixel('SÉRGIO SOARES', 5, '#ffffff', '#3b2a55', 26, 24))
    cargo = esc(D.CARGO[l])
    o.append(f'<g font-family="{MONO}" font-size="13"><text x="30" y="97" fill="#140a28" fill-opacity=".55">{cargo}</text>'
             f'<text x="28" y="95" fill="#fff3e0">{cargo}</text></g>')
    xp = esc((f'Nv. {repos} · repositórios públicos', f'Lv. {repos} · public repositories')[l])
    o.append(f'<g font-family="{MONO}" font-size="12"><text x="30" y="122" fill="#1b1b22">{xp}</text><text x="28" y="120" fill="#9dff6a">{xp}</text></g>')
    o.append('<rect x="28" y="126" width="300" height="14" fill="#1b1b22"/>'
             '<rect x="30" y="128" height="10" width="183" fill="url(#xp)">'
             '<animate attributeName="width" values="118;225;118" keyTimes="0;.5;1" calcMode="spline" keySplines=".2 .7 .4 1;.6 0 .8 .3" dur="6s" repeatCount="indefinite"/></rect>')
    return svg(W, H, ''.join(o), defs=defs)


# ---------------------------------------------------------------- botões

BOTAO_ICONE = {
    'linkedin': (['.kkkkkkkk.', 'kbbbbbbbbk', 'kbwwbbbbbk', 'kbbbbbbbbk', 'kbwwbwwwbk', 'kbwwbwbwwk', 'kbwwbwbwwk', 'kbwwbwbwwk', 'kbbbbbbbbk', '.kkkkkkkk.'],
                 {'k': '#1b1b22', 'b': '#0a66c2', 'w': '#ffffff'}),
    'email': (['..........', 'kkkkkkkkkk', 'kkwwwwwwkk', 'kwkwwwwkwk', 'kwwkwwkwwk', 'kwwwkkwwwk', 'kwwwwwwwwk', 'kwwwwwwwwk', 'kkkkkkkkkk', '..........'],
              {'k': '#1b1b22', 'w': '#f4efe2'}),
    'portfolio': (['kkkkkkkkkk', 'kffffffffk', 'kfssssyyfk', 'kfssssyyfk', 'kfssssssfk', 'kfssgsssfk', 'kfsgggssfk', 'kfggggggfk', 'kffffffffk', 'kkkkkkkkkk'],
                  {'k': '#1b1b22', 'f': '#a8763e', 's': '#8fcdf5', 'y': '#ffe066', 'g': '#5fa83a'}),
    'idioma': (['...kkkk...', '.kkoogokk.', '.koggggok.', 'kooggggook', 'koooggoook', 'koooooggok', 'kogooogggk', '.kogooggk.', '.kkooookk.', '...kkkk...'],
               {'k': '#1b1b22', 'o': '#4a8fd9', 'g': '#5fa83a'}),
}


def botao(chave, rotulo):
    linhas, pal = BOTAO_ICONE[chave]
    texto_w = len(rotulo) * 7.8
    W = max(130, math.ceil(20 + 9 + texto_w + 28))
    H = 36
    x_ic = (W - (20 + 9 + texto_w)) / 2
    sombra = {k: '#3f3f3f' for k in pal}
    o = [f'<rect width="{W}" height="{H}" fill="#000"/><rect x="2" y="2" width="{W - 4}" height="{H - 4}" fill="#7a7a7a"/>',
         f'<rect x="2" y="2" width="{W - 4}" height="2" fill="#aaa"/><rect x="2" y="2" width="2" height="{H - 4}" fill="#aaa"/>',
         f'<rect x="2" y="{H - 5}" width="{W - 4}" height="3" fill="#555"/><rect x="{W - 4}" y="2" width="2" height="{H - 4}" fill="#555"/>',
         grade(linhas, sombra, 2, round(x_ic) + 1, 9), grade(linhas, pal, 2, round(x_ic), 8),
         f'<g font-family="{MONO}" font-size="13"><text x="{x_ic + 31:.1f}" y="24" fill="#3f3f3f">{esc(rotulo)}</text>'
         f'<text x="{x_ic + 29:.1f}" y="22" fill="#fff">{esc(rotulo)}</text></g>']
    return svg(W, H, ''.join(o))


# ---------------------------------------------------------------- ficha

def _avatar():
    linhas = (PASTA / 'avatar.txt').read_text(encoding='utf-8').split('\n')
    return [ln.split() for ln in linhas if ln.strip()]


def ficha(l, repos, desde):
    W, pad = 220, 12
    stats = [((a[l]), (b[l])) for a, b in D.FICHA_STATS]
    stats.append((('no GitHub desde', 'on GitHub since')[l], f'{desde} · ' + (f'{repos} repositórios', f'{repos} repositories')[l]))
    o = []
    y = 12
    o.append(f'<rect x="{(W - 126) // 2}" y="{y}" width="126" height="126" fill="#111"/>')
    px = _avatar()
    lado = 120 / len(px)
    x0 = (W - 120) / 2
    for yy, linha in enumerate(px):
        for xx, cor in enumerate(linha):
            o.append(f'<rect x="{x0 + xx * lado:.2f}" y="{y + 3 + yy * lado:.2f}" width="{lado + .05:.2f}" height="{lado + .05:.2f}" fill="#{cor}"/>')
    y += 126 + 14
    texto = []
    for rotulo, valor in stats:
        texto.append(f'<text x="{pad}" y="{y + 8}" font-size="10" fill="#f4efe2" fill-opacity=".75" letter-spacing=".6">{esc(rotulo.upper())}</text>')
        y += 12
        for linha in quebra(valor, 27):
            y += 15
            texto.append(f'<text x="{pad}" y="{y - 3}" font-size="11.5" fill="#cfcad8">{esc(linha)}</text>')
        y += 10
    H = y + 4
    fundo = (f'<rect width="{W}" height="{H}" fill="#3a3a44"/><rect width="{W}" height="3" fill="#5a5a66"/><rect width="3" height="{H}" fill="#5a5a66"/>'
             f'<rect y="{H - 3}" width="{W}" height="3" fill="#1c1c22"/><rect x="{W - 3}" width="3" height="{H}" fill="#1c1c22"/>')
    return svg(W, H, fundo + ''.join(o) + f'<g font-family="{MONO}">{"".join(texto)}</g>')


def ficha_lado(l, repos, desde):
    """A ficha que fica à esquerda do texto: folga de 14 px em cima para alinhar com a primeira linha."""
    f = ficha(l, repos, desde)
    W, H = (int(v) for v in re.search(r'viewBox="0 0 (\d+) (\d+)"', f).groups())
    return svg(W, H + 14, _embutir(f, 0, 14))


def ficha_celular(l, repos, desde):
    """No celular a faixa e a ficha viram uma imagem só, com a ficha centralizada embaixo da faixa."""
    W = 420
    hf = 48 * W / 900
    f = ficha(l, repos, desde)
    fw, fh = (int(v) for v in re.search(r'viewBox="0 0 (\d+) (\d+)"', f).groups())
    return svg(W, math.ceil(hf + 14 + fh), _embutir(faixa(0, l), 0, 0, W, hf) + _embutir(f, (W - fw) / 2, hf + 14))


# ---------------------------------------------------------------- cartões

ICONES = {
    'tavola': ['............', '.....kk.....', '....kwyk....', '..kkyyyykk..', '.kwyyyyyyyk.', '.kwyyyyyyyk.', 'kwyyyyyyyyyk', 'kyyyyyyyyyyk', 'kkkkkkkkkkkk', 'kbbbbbbbbbbk', '.kkkkkkkkkk.', '............', {'k': '#1b1b22', 'w': '#ffffff', 'y': '#c9ccd6', 'b': '#8a5a33'}],
    'alinhave': ['.kkkkkkk....', '.kwwwwwkk...', '.kwllllwwk..', '.kwwwwwwwwk.', '.kwllllllwk.', '.kwwwwwwwwk.', '.kwlllllwwk.', '.kwwwwwwwwk.', '.kwtwtwtwwk.', '.kwwwwwwwwk.', '.kkkkkkkkkk.', '............', {'k': '#1b1b22', 'w': '#f4efe2', 'l': '#8c8c99', 't': '#e0456b'}],
    'jukebox': ['....kkkk....', '..kkkkkkkk..', '.kkgkkkkgkk.', '.kgkkkkkkgk.', 'kkkkkcckkkkk', 'kkkkcwwckkkk', 'kkkkcwwckkkk', 'kkkkkcckkkkk', '.kgkkkkkkgk.', '.kkgkkkkgkk.', '..kkkkkkkk..', '....kkkk....', {'k': '#1b1b22', 'g': '#55556a', 'c': '#3fb37f', 'w': '#f4efe2'}],
    'macarola': ['.kkkkkkkkk..', '.kbbbbbbbk..', '..krrrrrk...', '..krRrRrk...', '..krrrrrk...', '..kRrRrRk...', '..krrrrrkr..', '..krRrRrk.r.', '..krrrrrk..r', '.kbbbbbbbk.r', '.kkkkkkkkk..', '............', {'k': '#1b1b22', 'b': '#a8763e', 'r': '#e0456b', 'R': '#a8304f'}],
    'kineo': ['kkkkk..kkkkk', 'kpppk..kqqqk', 'kpppk..kqqqk', 'kpppk..kqqqk', 'kkkkk..kkkkk', '............', '............', 'kkkkk..kkkkk', 'keeek..kpppk', 'keeek..kpppk', 'keeek..kpppk', 'kkkkk..kkkkk', {'k': '#1b1b22', 'p': '#5fa83a', 'q': '#4a8fd9', 'e': '#e0b040'}],
    'lock': ['....kkkk....', '...kssssk...', '..ks....sk..', '..ks....sk..', '.kkkkkkkkkk.', '.kyyyyyyyyk.', '.kyyyhhyyyk.', '.kyyyhhyyyk.', '.kyyyyhyyyk.', '.kyyyyyyyyk.', '.kkkkkkkkkk.', '............', {'k': '#1b1b22', 's': '#c9ccd6', 'y': '#e0b040', 'h': '#1b1b22'}],
    'velha': ['x.xkoook....', '.x.ko.ok....', 'x.xkoook....', 'kkkkkkkkkkk.', '...kx.xkooo.', '...k.x.ko.o.', '...kx.xkooo.', 'kkkkkkkkkkk.', 'oook...kx.x.', 'o.ok...k.x..', 'oook...kx.x.', '............', {'k': '#c9ccd6', 'x': '#e0456b', 'o': '#4a8fd9'}],
    'arvore': ['.....gg.....', '.....gg.....', '....l..l....', '...l....l...', '..gg....gg..', '..gg....gg..', '.l..l.......', 'gg..gg......', 'gg..gg......', '............', '............', '............', {'g': '#7cd64a', 'l': '#c9ccd6'}],
    'grafico': ['............', '.k.......gg.', '.k.......gg.', '.k....yy.gg.', '.k....yy.gg.', '.k.rr.yy.gg.', '.k.rr.yy.gg.', '.k.rr.yy.gg.', '.k.rr.yy.gg.', '.kkkkkkkkkkk', '............', '............', {'k': '#c9ccd6', 'r': '#e0456b', 'y': '#e0b040', 'g': '#3fb37f'}],
    'pangolim': ['............', '............', '....kkkkk...', '..kkbBbBbkk.', '.kbBbBbBbBbk', 'kbBbBbBbBbBk', 'kkbBbBbBbBkk', '.kkkkkkkkkkb', 'kekk.k..k.kb', '.kkk.k..k..k', '............', '............', {'k': '#1b1b22', 'b': '#a8763e', 'B': '#7a4f2c', 'e': '#f4efe2'}],
    'carrinho': ['............', 'kk..........', '.kkkkkkkkkk.', '.krrrrrrrrk.', '.krrrrrrrk..', '..krrrrrrk..', '..kkkkkkkk..', '...k....k...', '..kkk..kkk..', '..kkk..kkk..', '............', '............', {'k': '#1b1b22', 'r': '#e0456b'}],
    'marmita': ['............', '..kkkkkkkk..', '.kssssssssk.', 'kkkkkkkkkkkk', 'kwwwwwwwwwwk', 'kwyyywgggwwk', 'kwyyywgggwwk', 'kwwwwwwwwwwk', 'kwbbbbbbbbwk', 'kwwwwwwwwwwk', '.kkkkkkkkkk.', '............', {'k': '#1b1b22', 's': '#c9ccd6', 'w': '#e6e6ef', 'y': '#f5c542', 'g': '#5fa83a', 'b': '#7a4f2c'}],
    'moeda': ['....kkkk....', '..kkggggkk..', '.kggGGGGggk.', '.kgGggggGgk.', 'kgGgg$$ggGgk', 'kgGg$gg$gGgk', 'kgGg$gggGggk', 'kgGgg$$gGggk', '.kgGggggGgk.', '.kggGGGGggk.', '..kkggggkk..', '....kkkk....', {'k': '#1b1b22', 'g': '#3fb37f', 'G': '#7be0a8', '$': '#1b1b22'}],
    'tesoura': ['.kk......kk.', 'kwwk....kwwk', 'kwwk....kwwk', '.kkk...kkk..', '...kk.kk....', '....kkk.....', '....kkk.....', '...ksksk....', '..ks...sk...', '.ks.....sk..', 'ks.......sk.', 'k.........k.', {'k': '#1b1b22', 'w': '#e0456b', 's': '#c9ccd6'}],
    'rosto': ['...kkkkkk...', '..kssssssk..', '.kssssssssk.', '.ksbkssbksk.', '.kssssssssk.', '.ksssccsssk.', '.kssssssssk.', '.kssrrrrssk.', '..kssssssk..', '...kkkkkk...', '............', '.gg......gg.', {'k': '#1b1b22', 's': '#e8c39e', 'b': '#1b1b22', 'c': '#c99a72', 'r': '#a8304f', 'g': '#7cd64a'}],
    'olho': ['............', '....kkkk....', '..kkwwwwkk..', '.kwwwkkwwwk.', 'kwwwkbbkwwwk', 'kwwwkbbkwwwk', '.kwwwkkwwwk.', '..kkwwwwkk..', '....kkkk....', 'gg........gg', 'g..........g', '............', {'k': '#1b1b22', 'w': '#f4efe2', 'b': '#4a8fd9', 'g': '#7cd64a'}],
    'carro': ['............', '............', '...kkkkkk...', '..kwwkwwwk..', '.kwwwkwwwwk.', 'kkkkkkkkkkkk', 'krrrrrrrrrrk', 'krrrrrrrrryk', 'kkkkkkkkkkkk', '..kgk..kgk..', '..kkk..kkk..', '............', {'k': '#1b1b22', 'w': '#8be9fd', 'r': '#3f63c9', 'y': '#ffe066', 'g': '#c9ccd6'}],
    'calc': ['.kkkkkkkkkk.', '.kssssssssk.', '.ksggggggsk.', '.ksggggggsk.', '.kssssssssk.', '.ksbsbsbssk.', '.kssssssssk.', '.ksbsbsbssk.', '.kssssssssk.', '.ksbsbsossk.', '.kssssssssk.', '.kkkkkkkkkk.', {'k': '#1b1b22', 's': '#55556a', 'g': '#7cd64a', 'b': '#c9ccd6', 'o': '#e0b040'}],
    'lupa': ['....kkkk....', '...kwwwwk...', '..kwllllwk..', '..kwwwwwwk..', '..kwllllwk..', '..kwwwwwwk..', '...kwwwwkh..', '....kkkk.hh.', '..........hh', '...........h', '............', '............', {'k': '#1b1b22', 'w': '#f4efe2', 'l': '#8c8c99', 'h': '#a8763e'}],
    'balao': ['.kkkkkkkkkk.', 'kwwwwwwwwwwk', 'kwkkwwkkwwwk', 'kwwwwwwwwwwk', 'kwkkkkwkkwwk', 'kwwwwwwwwwwk', '.kkkwwkkkkk.', '...kwk......', '...kk.......', '............', '............', '............', {'k': '#1b1b22', 'w': '#bd93f9'}],
    'palco': ['kkkkkkkkkkkk', 'krrkrrrrkrrk', 'krk......krk', 'krk..ss..krk', 'kk...ss...kk', 'k...bbbb...k', 'k...bbbb...k', 'k....bb....k', 'k....pp....k', 'kwwwwwwwwwwk', 'kmmmmmmmmmmk', 'kkkkkkkkkkkk', {'k': '#1b1b22', 'r': '#e0456b', 's': '#e8c39e', 'b': '#4a8fd9', 'p': '#3f63c9', 'w': '#a8763e', 'm': '#7a4f2c'}],
    'mobs': ['............', '..kkkkkkkk..', '..kssssssk..', '..kseSSesk..', '..kssSSssk..', 'kkksssssskkk', 'kskkkkkkkksk', 'kskssgsssksk', 'kskssggssksk', 'kkksssgsskkk', '..kskkkksk..', '..kkk..kkk..', {'k': '#1b1b22', 's': '#c9ccd6', 'S': '#8c8c99', 'e': '#e0456b', 'g': '#5fa83a'}],
    'pato': ['....kkkk....', '....krrk....', '..kkkkkkkk..', '....kyyk....', '...kykyyk...', '.ooyyyyyk...', '...kyyyk...k', '..kyyyykkkyk', '..kyyYYYyyyk', '..kyyyYYyyk.', '...kkkkkkk..', '....o..o....', {'k': '#1b1b22', 'r': '#e0456b', 'y': '#f5c542', 'Y': '#c99a2a', 'o': '#fc5d0d'}],
    'janela': ['............', 'kkkkkkkkkkkk', 'krygsssssskk', 'kkkkkkkkkkkk', 'kwwwwwwwwwwk', 'kwppwlllllwk', 'kwppwlllwwwk', 'kwwwwwwwwwwk', 'kwbbwggwyywk', 'kwbbwggwyywk', 'kwwwwwwwwwwk', 'kkkkkkkkkkkk', {'k': '#1b1b22', 'r': '#e0456b', 'y': '#e0b040', 'g': '#3fb37f', 's': '#55556a', 'w': '#f4efe2', 'p': '#bd93f9', 'l': '#8c8c99', 'b': '#4a8fd9'}],
    'lista': ['..kkkkkkkk..', '.kwwwwwwwwk.', '.kwwwwwgwwk.', '.kwgwgwllwk.', '.kwwgwwwwwk.', '.kwwwwwgwwk.', '.kwgwgwllwk.', '.kwwgwwwwwk.', '.kwkkwwwwwk.', '.kwkkwlllwk.', '.kwwwwwwwwk.', '..kkkkkkkk..', {'k': '#1b1b22', 'w': '#f4efe2', 'g': '#3fb37f', 'l': '#8c8c99'}],
    'pecas': ['............', '.kkkkkkkkkk.', '.krrrkbbbbk.', '.krrrrkbbbk.', '.krrrkbbbbk.', '.krrrkbbbbk.', '.kkgkkkkykk.', '.kggggkyyyk.', '.kgggkyyyyk.', '.kggggkyyyk.', '.kkkkkkkkkk.', '............', {'k': '#1b1b22', 'r': '#e0456b', 'b': '#4a8fd9', 'g': '#3fb37f', 'y': '#e0b040'}],
}
_PAL16 = ['#ffffff', '#0D4372', '#E65100', '#2E7D32', '#C62828', '#6A1B9A', '#F9A825', '#00838F', '#AD1457', '#5D4037', '#616161', '#9E9D24', '#283593', '#00695C', '#7B1F2E', '#1A237E']
ICONES['paleta'] = [''.join('abcdefghijklmnop'[(y // 3) * 4 + x // 3] for x in range(12)) for y in range(12)] + [dict(zip('abcdefghijklmnop', _PAL16))]

CARTAO_W, CARTAO_H = 264, 176
SELO_COR = {None: '#e0b040', 'verde': '#7cd64a', 'azul': '#8be9fd'}


def cartao(p, l):
    W, H = CARTAO_W, CARTAO_H
    lock = p.get('lock')
    defs, o = '', []
    if lock:
        defs = ('<pattern id="lista" width="11.3" height="11.3" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
                '<rect width="5.65" height="11.3" fill="#2e2e37"/><rect x="5.65" width="5.65" height="11.3" fill="#34343e"/></pattern>'
                '<linearGradient id="brilho" x1="0" y1="0" x2="1" y2=".35"><stop offset=".3" stop-color="#be8cff" stop-opacity="0"/>'
                '<stop offset=".5" stop-color="#be8cff" stop-opacity=".35"/><stop offset=".7" stop-color="#be8cff" stop-opacity="0"/></linearGradient>'
                '<filter id="luz" x="-2" y="-2" width="5" height="5"><feGaussianBlur stdDeviation="2"/></filter>')
        o.append(f'<rect width="{W}" height="{H}" fill="url(#lista)"/>')
    else:
        o.append(f'<rect width="{W}" height="{H}" fill="#3a3a44"/>')
    o.append(f'<rect width="{W}" height="3" fill="#5a5a66"/><rect width="3" height="{H}" fill="#5a5a66"/>'
             f'<rect y="{H - 3}" width="{W}" height="3" fill="#1c1c22"/><rect x="{W - 3}" width="3" height="{H}" fill="#1c1c22"/>')
    ic = ICONES[p['id']]
    o.append(f'<svg x="12" y="12" width="38" height="38" viewBox="0 0 12 12">{grade(ic[:12], ic[12], 1)}</svg>')
    if p.get('selo'):
        (txt, cor) = p['selo']
        rotulo = txt[l].format(a=p.get('ano', ''))
        w = len(rotulo) * 5.75 + 12
        o.append(f'<rect x="{W - 10 - w:.1f}" y="10" width="{w:.1f}" height="16" fill="{SELO_COR[cor]}"/>'
                 f'<text x="{W - 10 - w + 6:.1f}" y="21.5" font-size="9.5" fill="#1b1b22">{esc(rotulo)}</text>')
    tinta, tinta2 = ('#f4efe2', '#cfcad8')
    o.append(f'<text x="12" y="70" font-size="14" font-weight="700" fill="{tinta}">{esc(p["nome"][l])}</text>')
    for i, linha in enumerate(quebra(p['txt'][l], 34)[:5]):
        o.append(f'<text x="12" y="{88 + i * 14}" font-size="11.5" fill="{tinta2}">{esc(linha)}</text>')
    o.append(f'<text x="12" y="{H - 13}" font-size="10" fill="{tinta}" fill-opacity=".8">{esc(p["tags"])}</text>')
    if lock:
        o.append(f'<rect x="{-W}" width="{W}" height="{H}" fill="url(#brilho)">'
                 f'<animateTransform attributeName="transform" type="translate" from="0 0" to="{2 * W} 0" dur="2.8s" repeatCount="indefinite"/></rect>')
        rm = rng(4)
        for _ in range(7):
            x = 8 + rm() * (W - 16)
            dur = 3 + rm() * 3
            atraso = rm() * 4
            for camada in ('<rect width="5" height="5" x="-1" y="-1" fill="#b78cff" filter="url(#luz)"/>', '<rect width="3" height="3" fill="#d6c4ff"/>'):
                o.append(f'<g opacity="0">{camada}'
                         f'<animateTransform attributeName="transform" type="translate" values="{x:.1f} {H + 6};{x:.1f} {H - 134}" dur="{dur:.1f}s" begin="-{atraso:.1f}s" repeatCount="indefinite"/>'
                         f'<animate attributeName="opacity" values="0;1;0" keyTimes="0;.2;1" dur="{dur:.1f}s" begin="-{atraso:.1f}s" repeatCount="indefinite"/></g>')
    return svg(W, H, f'<g font-family="{MONO}">{"".join(o)}</g>', defs=defs)


# ---------------------------------------------------------------- inventário

DESENHO = {
    'bpmn': ('0 0 24 24', '<g fill="none" stroke-width="1.8"><circle cx="4" cy="12" r="2.6" stroke="#7cd64a"/><path d="M6.6 12h2.4" stroke="#fff"/><rect x="9" y="9" width="6" height="6" rx="1" stroke="#fff"/><path d="M15 12h2" stroke="#fff"/><path d="M20 9l3 3-3 3-3-3z" stroke="#fc5d0d"/></g>'),
    'dmn': ('0 0 24 24', '<g fill="none" stroke="#fff" stroke-width="1.6"><rect x="2.5" y="4" width="19" height="16"/><path d="M2.5 9h19M8 4v16M15 4v16"/><rect x="2.5" y="4" width="19" height="5" fill="#fc5d0d" stroke="none" opacity=".85"/></g>'),
    'sql': ('0 0 24 24', '<g fill="none" stroke="#8be9fd" stroke-width="1.8"><ellipse cx="12" cy="5.5" rx="7.5" ry="2.8"/><path d="M4.5 5.5v13c0 1.5 3.4 2.8 7.5 2.8s7.5-1.3 7.5-2.8v-13M4.5 12c0 1.5 3.4 2.8 7.5 2.8s7.5-1.3 7.5-2.8"/></g>'),
    'bpmnjs': ('0 0 24 24', '<g fill="none" stroke-width="1.8"><rect x="2.5" y="8" width="8" height="8" rx="1.5" stroke="#52b415"/><path d="M10.5 12h4" stroke="#fff"/></g><text x="13.5" y="16" font-size="9" font-weight="700" fill="#f7df1e">JS</text>'),
    'fila': ('0 0 24 24', '<g fill="none" stroke-width="1.8"><rect x="2" y="7" width="5" height="10" rx="1" stroke="#e0456b"/><rect x="9" y="7" width="5" height="10" rx="1" stroke="#e0456b"/><path d="M16 12h6M19 9l3 3-3 3" stroke="#fff"/></g>'),
    'mockito': ('0 0 24 24', '<path d="M7 3h10l-1.5 18h-7z" fill="#7cb342"/><path d="M7.4 8h9.2l-.3 3.5H7.7z" fill="#c5e1a5"/><path d="M14 8l4-6" stroke="#fff" stroke-width="1.6"/>'),
    'email': ('0 0 24 24', '<g fill="none" stroke="#51a9e3" stroke-width="1.8"><rect x="2.5" y="5" width="19" height="14" rx="1.5"/><path d="M3 6l9 7 9-7"/></g>'),
    'recaptcha': ('0 0 24 24', '<g fill="none" stroke-width="2"><rect x="4" y="4" width="16" height="16" rx="2" stroke="#9aa0a6"/><path d="M8 12.5l3 3 5.5-6" stroke="#4285f4"/></g>'),
    'imagem': ('0 0 24 24', '<rect x="3" y="5" width="18" height="14" rx="2" fill="#2f3b52" stroke="#9fc3ff" stroke-width="2"/><circle cx="9" cy="10" r="2" fill="#ffd36b"/><path d="M5 17l5-5 3 3 2-2 4 4z" fill="#7fd6a0"/>'),
}


def _icone_embutido(item, n, x, y, lado):
    """Abre o SVG do ícone e o devolve como <svg> aninhado, com ids renomeados para não colidir."""
    nome = item['ref'].replace('/', '-').replace('.svg', '')
    bruto = (PASTA / 'icones' / f"{item['fonte']}-{nome}.svg").read_text(encoding='utf-8')
    bruto = re.sub(r'<\?xml[^>]*\?>|<!DOCTYPE[^>]*>|<title>.*?</title>', '', bruto, flags=re.S).strip()
    m = re.match(r'<svg\b([^>]*)>(.*)</svg>\s*$', bruto, flags=re.S)
    if not m:
        raise SystemExit(f'ícone sem <svg>: {nome}')
    attrs, corpo = m.group(1), m.group(2)
    vb = re.search(r'viewBox="([^"]+)"', attrs)
    fill = re.search(r'\bfill="([^"]+)"', attrs)
    prefixo = f'i{n}-'
    corpo = re.sub(r'\bid="([^"]+)"', lambda k: f'id="{prefixo}{k.group(1)}"', corpo)
    corpo = re.sub(r'url\(#([^)]+)\)', lambda k: f'url(#{prefixo}{k.group(1)})', corpo)
    corpo = re.sub(r'(xlink:href|href)="#([^"]+)"', lambda k: f'{k.group(1)}="#{prefixo}{k.group(2)}"', corpo)
    extra = f' fill="{fill.group(1)}"' if fill else ''
    filtro = ' filter="url(#inverte)"' if item['inv'] else ''
    return (f'<svg x="{x}" y="{y}" width="{lado}" height="{lado}" viewBox="{vb.group(1) if vb else "0 0 24 24"}"{extra}{filtro} '
            f'xmlns:xlink="http://www.w3.org/1999/xlink">{corpo}</svg>')


def inventario(l):
    COL, S, P = 9, 52, 12
    W = P * 2 + COL * S + 6
    o = []
    defs = ('<filter id="inverte" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="-1 0 0 0 1 0 -1 0 0 1 0 0 -1 0 1 0 0 0 1 0"/></filter>'
            '<style>@keyframes mao{0%,100%{opacity:.25}50%{opacity:1}}.mao{animation:mao 2.6s ease-in-out infinite}</style>')
    contador = [0]

    def slot(item, x, y, mao=False):
        contador[0] += 1
        s = [f'<rect x="{x}" y="{y}" width="{S}" height="{S}" fill="#8b8b8b"/>',
             f'<rect x="{x}" y="{y}" width="{S}" height="2" fill="#373737"/><rect x="{x}" y="{y}" width="2" height="{S}" fill="#373737"/>',
             f'<rect x="{x}" y="{y + S - 2}" width="{S}" height="2" fill="#fff"/><rect x="{x + S - 2}" y="{y}" width="2" height="{S}" fill="#fff"/>']
        ix, iy = x + 9, y + 9
        if item['fonte'] == 'sk':
            s.append(_icone_embutido(item, contador[0], ix, iy, 34))
        else:
            s.append(f'<rect x="{ix}" y="{iy}" width="34" height="34" rx="7" fill="#242938" shape-rendering="auto"/>')
            if item['fonte'] == 'des':
                vb, corpo = DESENHO[item['ref']]
                s.append(f'<svg x="{ix + 6}" y="{iy + 6}" width="22" height="22" viewBox="{vb}" shape-rendering="auto">{corpo}</svg>')
            else:
                s.append(_icone_embutido(item, contador[0], ix + 6.5, iy + 6.5, 21))
        if mao:
            s.append(f'<rect class="mao" x="{x + 1}" y="{y + 1}" width="{S - 2}" height="{S - 2}" fill="none" stroke="#fff" stroke-width="2"/>')
        return ''.join(s)

    y = 3 + P
    o.append(f'<text x="{3 + P + 2}" y="{y + 12}" font-size="12" fill="#3f3f3f">{esc(("Baú duplo", "Large chest")[l])}</text>')
    y += 18
    for i, item in enumerate(D.BAU):
        o.append(slot(item, 3 + P + (i % COL) * S, y + (i // COL) * S))
    y += math.ceil(len(D.BAU) / COL) * S + 12
    o.append(f'<text x="{3 + P + 2}" y="{y + 12}" font-size="12" fill="#3f3f3f">{esc(("Na mão", "Hotbar")[l])}</text>')
    y += 18
    for i, item in enumerate(D.NA_MAO):
        o.append(slot(item, 3 + P + i * S, y, mao=True))
    y += S + 14 + 3
    H = y
    fundo = (f'<rect width="{W}" height="{H}" fill="#000"/><rect x="3" y="3" width="{W - 6}" height="{H - 6}" fill="#c6c6c6"/>'
             f'<rect x="3" y="3" width="{W - 6}" height="3" fill="#fff"/><rect x="3" y="3" width="3" height="{H - 6}" fill="#fff"/>'
             f'<rect x="3" y="{H - 6}" width="{W - 6}" height="3" fill="#555"/><rect x="{W - 6}" y="3" width="3" height="{H - 6}" fill="#555"/>')
    return svg(W, H, fundo + f'<g font-family="{MONO}">{"".join(o)}</g>', defs=defs)


# ---------------------------------------------------------------- como eu trabalho

def _redstone_corpo(l):
    """O desenho do fluxo sem o painel em volta: devolve (corpo, defs), em 900x250."""
    o = []
    defs = '<filter id="brilho" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>'
    fios = ['M56 110H82', 'M182 110H210', 'M310 110H328', 'M372 110H392', 'M492 110H520', 'M620 110H643', 'M687 110H712', 'M812 110H834', 'M665 132V200H622', 'M522 200H350V132']
    for d in fios:
        o.append(f'<path d="{d}" fill="none" stroke="#3a0808" stroke-width="7"/><path d="{d}" fill="none" stroke="#6e1010" stroke-width="3"/>')
    pulso = 'M40 110H665V200H350V110H850'
    anim = '<animate attributeName="stroke-dashoffset" from="0" to="-1620" dur="9s" repeatCount="indefinite"/>'
    o.append(f'<path d="{pulso}" fill="none" stroke="#ff2d2d" stroke-width="9" opacity=".55" filter="url(#brilho)" stroke-dasharray="70 2000">{anim}</path>')
    o.append(f'<path d="{pulso}" fill="none" stroke="#ff5a4a" stroke-width="4" stroke-dasharray="70 2000">{anim}</path>')

    def seta(x, y, d):
        if d == 'r':
            p = f'{x - 7} {y - 5},{x} {y},{x - 7} {y + 5}'
        elif d == 'l':
            p = f'{x + 7} {y - 5},{x} {y},{x + 7} {y + 5}'
        else:
            p = f'{x - 5} {y + 7},{x} {y},{x + 5} {y + 7}'
        return f'<polygon points="{p}" fill="#b3261e"/>'

    for x, y, d in ((82, 110, 'r'), (210, 110, 'r'), (328, 110, 'r'), (392, 110, 'r'), (520, 110, 'r'), (643, 110, 'r'), (712, 110, 'r'), (834, 110, 'r'), (622, 200, 'l'), (350, 132, 'u')):
        o.append(seta(x, y, d))
    o.append('<path d="M658 150 672 142" stroke="#e8e0f0" stroke-width="2.5"/>')

    def tarefa(x, y, w, cor, t1, t2):
        s = [f'<rect x="{x}" y="{y - 25}" width="{w}" height="50" fill="#2b2733" stroke="#0b0a0e" stroke-width="3"/>',
             f'<rect x="{x + 3}" y="{y - 22}" width="{w - 6}" height="6" fill="{cor}"/>']
        for k in range(0, w - 6, 12):
            s.append(f'<rect x="{x + 3 + k}" y="{y - 22}" width="4" height="3" fill="#fff" fill-opacity=".25"/>')
        s.append(f'<rect x="{x + 2}" y="{y - 23}" width="{w - 4}" height="46" fill="none" stroke="#4a4458" stroke-width="1"/>')
        s.append(f'<text x="{x + w / 2}" y="{y + 3}" fill="#f4efe2" font-size="11.5" text-anchor="middle">{esc(t1[l])}</text>')
        s.append(f'<text x="{x + w / 2}" y="{y + 17}" fill="#bdb6cc" font-size="10" text-anchor="middle">{esc(t2[l])}</text>')
        return ''.join(s)

    o.append(tarefa(84, 110, 98, '#8a5a33', ('Entender', 'Understand'), ('com o negócio', 'with the business')))
    o.append(tarefa(212, 110, 98, '#b8945f', ('Modelar', 'Model'), ('BPMN e DMN', 'BPMN and DMN')))
    o.append(tarefa(394, 110, 98, '#7d7d7d', ('Implementar', 'Build'), ('Java·Groovy·Python', 'Java·Groovy·Python')))
    o.append(tarefa(522, 110, 98, '#5fe3e0', ('Testar em', 'Test on'), ('homologação', 'staging')))
    o.append(tarefa(714, 110, 98, '#7cd64a', ('Publicar', 'Release'), ('em produção', 'to production')))
    o.append(tarefa(522, 200, 98, '#c0392b', ('Ajustar', 'Fix'), ('o que voltou', 'what came back')))

    def losango(cx, cy):
        return (f'<path d="M{cx} {cy - 22} {cx + 22} {cy} {cx} {cy + 22} {cx - 22} {cy}z" fill="#6f6f78" stroke="#0b0a0e" stroke-width="3" shape-rendering="auto"/>'
                f'<path d="M{cx - 7} {cy - 7}L{cx + 7} {cy + 7}M{cx + 7} {cy - 7}L{cx - 7} {cy + 7}" stroke="#ff4a3a" stroke-width="3"/>')

    o.append(losango(350, 110) + losango(665, 110))
    o.append('<circle cx="40" cy="110" r="16" fill="#2b2733" stroke="#f4efe2" stroke-width="2.5" shape-rendering="auto"/><rect x="31" y="113" width="18" height="6" fill="#7d7d7d"/>'
             '<path d="M40 114 47 99" stroke="#8a5a33" stroke-width="3"/><rect x="45" y="96" width="4" height="4" fill="#3a0808"/>')
    kt = 'keyTimes="0;.955;.96;1" dur="9s" repeatCount="indefinite"'
    o.append(f'<circle cx="852" cy="110" r="17" fill="#2b2733" stroke="#f4efe2" stroke-width="5" shape-rendering="auto"/>'
             f'<rect x="843" y="101" width="18" height="18" fill="#4a3018"><animate attributeName="fill" values="#4a3018;#4a3018;#ffd27a;#ffd27a" {kt}/></rect>'
             f'<rect x="846" y="104" width="4" height="4" fill="#6b4a28"><animate attributeName="fill" values="#6b4a28;#6b4a28;#fff6d0;#fff6d0" {kt}/></rect>'
             f'<circle cx="852" cy="110" r="26" fill="#ffd27a" opacity="0" filter="url(#brilho)"><animate attributeName="opacity" values="0;0;.6;.3" {kt}/></circle>')
    rot = [((40, 146), ('chegou', 'request')), ((40, 159), ('demanda', 'arrives')), ((852, 146), ('em', 'live in')), ((852, 159), ('produção', 'production')),
           ((665, 80), ('aprovado?', 'approved?'))]
    for (x, y), t in rot:
        o.append(f'<text x="{x}" y="{y}" fill="#f4efe2" font-size="11.5" text-anchor="middle">{esc(t[l])}</text>')
    o.append(f'<text x="700" y="100" fill="#f4efe2" font-size="10.5" text-anchor="middle">{("sim", "yes")[l]}</text>')
    o.append(f'<text x="680" y="176" fill="#f4efe2" font-size="10.5">{("não", "no")[l]}</text>')
    return f'<g font-family="{MONO}">{"".join(o)}</g>', defs


def redstone(l):
    W, H = 900, 250
    corpo, defs = _redstone_corpo(l)
    return svg(W, H, _painel(W, H) + corpo, defs=defs)


def _pix(linhas, pal, s, x=0, y=0):
    return grade(linhas, pal, s, x, y)


MESA_ICONES = {
    'sim': (['........', '......gg', '.....gg.', 'g...gg..', 'gg.gg...', '.ggg....', '..g.....', '........'], {'g': '#5fa83a'}, 4),
    'nao': (['........', '.r....r.', '..r..r..', '...rr...', '...rr...', '..r..r..', '.r....r.', '........'], {'r': '#c0392b'}, 4),
    'qualquer': (['........', '........', '........', '.kk.kk..', '.kk.kk..', '........', '........', '........'], {'k': '#555'}, 4),
    'negocio': (['........', '..kkkk..', '.k....k.', 'kkkkkkkk', 'kbbbbbbk', 'kbbyybbk', 'kbbbbbbk', 'kkkkkkkk'], {'k': '#2b1a0f', 'b': '#8a5a33', 'y': '#e0b040'}, 4),
    'ti': (['kkkkkkkk', 'kbbbbbbk', 'kbgbbbbk', 'kbbbgbbk', 'kbbbbbbk', 'kkkkkkkk', '...kk...', '.kkkkkk.'], {'k': '#2b2b33', 'b': '#3f63c9', 'g': '#7cd64a'}, 4),
    'dmn': (['kkkkkkkk', 'koookook', 'kkkkkkkk', 'kwwkwwwk', 'kkkkkkkk', 'kwwkwwwk', 'kkkkkkkk', '........'], {'k': '#2b2b33', 'o': '#fc5d0d', 'w': '#f4efe2'}, 5),
    'config': (['...kk...', '.k.kk.k.', '..kkkk..', 'kkk..kkk', 'kkk..kkk', '..kkkk..', '.k.kk.k.', '...kk...'], {'k': '#6e6e78'}, 5),
    'codigo': (['........', '.k....k.', 'k......k', 'k..gg..k', 'k..gg..k', 'k......k', '.k....k.', '........'], {'k': '#2b2b33', 'g': '#7cd64a'}, 5),
}
REGRAS = [[('sim', ('sim', 'yes')), ('negocio', ('negócio', 'business')), ('dmn', ('tabela DMN no Camunda', 'DMN table on Camunda'))],
          [('sim', ('sim', 'yes')), ('ti', ('TI', 'IT')), ('config', ('configuração', 'configuration'))],
          [('nao', ('não', 'no')), ('qualquer', ('-', '-')), ('codigo', ('código, com teste', 'code, with tests'))]]


def mesa(l):
    W, H = 340, 182
    o = [f'<rect width="{W}" height="{H}" fill="#000"/><rect x="3" y="3" width="{W - 6}" height="{H - 6}" fill="#c6c6c6"/>'
         f'<rect x="3" y="3" width="{W - 6}" height="3" fill="#fff"/><rect x="3" y="3" width="3" height="{H - 6}" fill="#fff"/>'
         f'<rect x="3" y="{H - 6}" width="{W - 6}" height="3" fill="#555"/><rect x="{W - 6}" y="3" width="3" height="{H - 6}" fill="#555"/>']
    o.append(f'<text x="17" y="24" font-size="12" fill="#3f3f3f">{esc(("Mesa de trabalho · onde fica a regra?", "Crafting table · where does the rule live?")[l])}</text>'
             f'<text x="{W - 17}" y="24" font-size="12" fill="#3f3f3f" text-anchor="end">U</text>')

    def slotq(x, y, s):
        return (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="#8b8b8b"/><rect x="{x}" y="{y}" width="{s}" height="2" fill="#373737"/>'
                f'<rect x="{x}" y="{y}" width="2" height="{s}" fill="#373737"/><rect x="{x}" y="{y + s - 2}" width="{s}" height="2" fill="#fff"/>'
                f'<rect x="{x + s - 2}" y="{y}" width="2" height="{s}" fill="#fff"/>')

    cols = [55, 147, 286]
    perg = [('muda sempre?', 'changes often?'), ('quem mantém?', 'who owns it?'), ('decisão', 'decision')]
    for cx, p in zip(cols, perg):
        o.append(f'<text x="{cx}" y="46" font-size="10.5" fill="#3f3f3f" text-anchor="middle">{esc(p[l])}</text>')
    o.append(slotq(cols[0] - 26, 54, 52) + slotq(cols[1] - 26, 54, 52) + slotq(cols[2] - 32, 52, 64))
    o.append(_pix(['..k.....', '..kk....', 'kkkkk...', 'kkkkkk..', 'kkkkk...', '..kk....', '..k.....'], {'k': '#8b8b8b'}, 4, 202, 66))
    n = len(REGRAS)
    for i, regra in enumerate(REGRAS):
        if i == 0:
            vals, kts = '1;0', f'0;{1 / n:.4f}'
        elif i == n - 1:
            vals, kts = '0;1', f'0;{i / n:.4f}'
        else:
            vals, kts = '0;1;0', f'0;{i / n:.4f};{(i + 1) / n:.4f}'
        g = []
        for k, (ico, rot) in enumerate(regra):
            linhas, pal, s = MESA_ICONES[ico]
            lado = len(linhas[0]) * s
            cx = cols[k]
            topo_slot, tam = (54, 52) if k < 2 else (52, 64)
            g.append(_pix(linhas, pal, s, cx - lado / 2, topo_slot + (tam - lado) / 2))
            for j, linha in enumerate(quebra(rot[l], 13)):
                g.append(f'<text x="{cx}" y="{132 + j * 13}" font-size="10.5" font-weight="700" fill="#2a2a2a" text-anchor="middle">{esc(linha)}</text>')
        for j in range(n):
            bx = W / 2 - (n * 22 + (n - 1) * 6) / 2 + j * 28
            liga = j == i
            g.append(f'<rect x="{bx:.0f}" y="152" width="22" height="18" fill="{"#7cd64a" if liga else "#8b8b8b"}"/>'
                     f'<rect x="{bx:.0f}" y="152" width="22" height="2" fill="#373737"/><rect x="{bx:.0f}" y="168" width="22" height="2" fill="#fff"/>'
                     f'<text x="{bx + 11:.0f}" y="165" font-size="11" fill="{"#111" if liga else "#fff"}" text-anchor="middle">{j + 1}</text>')
        o.append(f'<g opacity="{1 if i == 0 else 0}">{"".join(g)}'
                 f'<animate attributeName="opacity" values="{vals}" keyTimes="{kts}" calcMode="discrete" dur="{2.6 * n:.1f}s" repeatCount="indefinite"/></g>')
    return svg(W, H, f'<g font-family="{MONO}">{"".join(o)}</g>')


# ---------------------------------------------------------------- mina

ITEM = {
    'carvao': (['..kk....', '.kkkk.k.', 'kkKkkkk.', '.kkkkKk.', '..kkkk..', '.kk.kk..', '........', '........'], {'k': '#3d3d42', 'K': '#7a7a82'}),
    'ferro': (['........', '..ffff..', '.fFffff.', '.ffffFf.', '.fffff..', '..fff...', '........', '........'], {'f': '#d8af93', 'F': '#f3d9c6'}),
    'ouro': (['........', '..oooo..', '.oOoooo.', '.ooooOo.', '.ooooo..', '..ooo...', '........', '........'], {'o': '#f5c542', 'O': '#fff1a8'}),
    'diamante': (['..dddd..', '.dDdddd.', 'dddddddd', '.dddddd.', '..dddd..', '...dd...', '........', '........'], {'d': '#5fe3e0', 'D': '#d6fffe'}),
}
MINA_B = 44
MINA_COL_W, MINA_COL_H = MINA_B, M.LINHAS * MINA_B + 6


def _bloco_mina(linha, r):
    if linha == 0:
        base, sp = '#7a4f2c', ['#6b4426', '#8a5a33']
    elif linha < 3:
        base, sp = '#7d7d7d', ['#6a6a6a', '#8f8f8f']
    else:
        base, sp = '#4a4a55', ['#3d3d47', '#5a5a66']
    s = [f'<rect width="8" height="8" fill="{base}"/>']
    for i in range(9):
        s.append(f'<rect x="{math.floor(r() * 8)}" y="{math.floor(r() * 8)}" width="1" height="1" fill="{sp[i % 2]}"/>')
    if linha == 0:
        s.append('<rect width="8" height="2" fill="#5fa83a"/><rect y="2" width="1" height="1" fill="#5fa83a"/>'
                 '<rect x="3" y="2" width="1" height="1" fill="#5fa83a"/><rect x="6" y="2" width="1" height="1" fill="#5fa83a"/>')
    # borda de cada bloco: luz em cima e à esquerda, sombra embaixo e à direita
    s.append('<rect width="8" height=".25" fill="#fff" fill-opacity=".12"/><rect width=".25" height="8" fill="#fff" fill-opacity=".12"/>'
             '<rect y="7.75" width="8" height=".25" fill="#000" fill-opacity=".3"/><rect x="7.75" width=".25" height="8" fill="#000" fill-opacity=".3"/>')
    return ''.join(s)


def mina_coluna(estado, c):
    """Uma coluna da mina (o README junta as 12 lado a lado, cada uma com o seu link de mineração)."""
    B, W, H = MINA_B, MINA_COL_W, MINA_COL_H
    o = [f'<rect width="{W}" height="{H}" fill="#111"/>']
    ultimo = estado.get('ultimo') or {}
    for lr in range(M.LINHAS):
        y = 3 + lr * B
        r = rng(estado['mundo'] * 1000 + lr * 100 + c)
        if not M.minerado(estado, lr, c):
            o.append(f'<svg y="{y}" width="{B}" height="{B}" viewBox="0 0 8 8">{_bloco_mina(lr, r)}</svg>')
            continue
        o.append(f'<rect y="{y}" width="{B}" height="{B}" fill="#1a1720"/>')
        for _ in range(4):
            o.append(f'<rect x="{math.floor(r() * 8) * 5 + 2}" y="{y + math.floor(r() * 8) * 5 + 2}" width="3" height="3" fill="#24202c"/>')
        nome = M.item_em(estado, lr, c)
        if nome:
            linhas, pal = ITEM[nome]
            atraso = (c * .37 + lr * .21) % 1.6
            o.append(f'<g>{grade(linhas, pal, 3, 10, y + 10)}'
                     f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="1.6s" begin="-{atraso:.2f}s" repeatCount="indefinite"/></g>')
        if ultimo.get('mundo') == estado['mundo'] and ultimo.get('linha') == lr and ultimo.get('coluna') == c:
            # o bloco que acabou de ser quebrado solta umas faíscas
            for k, (fx, fy) in enumerate(((8, 30), (30, 26), (18, 36), (34, 34))):
                o.append(f'<rect x="{fx}" y="{y + fy}" width="3" height="3" fill="#f4efe2" opacity="0">'
                         f'<animate attributeName="opacity" values="0;.9;0" dur="2.4s" begin="{k * .5:.1f}s" repeatCount="indefinite"/>'
                         f'<animate attributeName="y" values="{y + fy};{y + fy - 14}" dur="2.4s" begin="{k * .5:.1f}s" repeatCount="indefinite"/></rect>')
    o.append(f'<rect width="{W}" height="3" fill="#111"/><rect y="{H - 3}" width="{W}" height="3" fill="#111"/>')
    if c == 0:
        o.append(f'<rect width="3" height="{H}" fill="#111"/>')
    if c == M.COLUNAS - 1:
        o.append(f'<rect x="{W - 3}" width="3" height="{H}" fill="#111"/>')
    return svg(W, H, ''.join(o))


def mina_placar(estado, l, largo=True):
    """Contadores e mineradores, embaixo da mina. A versão estreita quebra os selos e o texto em mais linhas."""
    W = M.COLUNAS * MINA_B if largo else 340
    selos = [(('blocos minerados', 'blocks mined')[l], estado['minerados'], '#7cd64a'),
             (('diamantes', 'diamonds')[l], estado['diamantes'], '#5fe3e0'),
             (('mundo nº', 'world #')[l], estado['mundo'], '#e0b040')]
    cw = 7.2  # largura de um caractere da fonte mono em 12px
    larguras = [(len(r) * cw + 16, len(str(n)) * cw + 16) for r, n, _ in selos]
    # selos em linhas que cabem na largura
    filas, fila, w = [], [], 0
    for k, (a, b) in enumerate(larguras):
        if fila and w + 8 + a + b > W - 20:
            filas.append(fila)
            fila, w = [], 0
        w += (8 if fila else 0) + a + b
        fila.append(k)
    filas.append(fila)
    o = []
    for f_i, fila in enumerate(filas):
        total = sum(larguras[k][0] + larguras[k][1] for k in fila) + 8 * (len(fila) - 1)
        x, y = (W - total) / 2, 10 + f_i * 28
        for k in fila:
            (rot, num, cor), (a, b) = selos[k], larguras[k]
            o.append(f'<rect x="{x:.1f}" y="{y}" width="{a:.1f}" height="22" fill="#3a3a44"/><rect x="{x + a:.1f}" y="{y}" width="{b:.1f}" height="22" fill="{cor}"/>'
                     f'<text x="{x + 8:.1f}" y="{y + 15}" font-family="{MONO}" font-size="12" fill="#fff">{esc(rot)}</text>'
                     f'<text x="{x + a + 8:.1f}" y="{y + 15}" font-family="{MONO}" font-size="12" fill="#111">{num}</text>')
            x += a + b + 8
    y_txt = 10 + len(filas) * 28 + 14
    linhas = []
    melhores = M.top(estado)
    if melhores:
        nomes = ' · '.join(f'@{esc(n)} ({q})' for n, q in melhores)
        linhas.append(f'{("Top mineradores", "Top miners")[l]}: {nomes}')
    else:
        linhas.append(('Ninguém minerou ainda: a primeira picareta é sua.', 'Nobody has mined yet: the first pickaxe is yours.')[l])
    u = estado.get('ultimo')
    if u:
        achou = (f'achou {M.NOMES[u["item"]][0]}' if u['item'] else f'quebrou {M.CAMADA[u["linha"]][0]}',
                 f'found {M.NOMES[u["item"]][1]}' if u['item'] else f'broke {M.CAMADA[u["linha"]][1]}')[l]
        linhas.append((f'Último bloco: @{esc(u["login"])} {achou} na coluna {u["coluna"] + 1}',
                       f'Last block: @{esc(u["login"])} {achou} in column {u["coluna"] + 1}')[l])
    d = estado.get('ultimo_diamante')
    if d:
        linhas.append((f'Último diamante: @{esc(d["login"])}, no mundo {d["mundo"]}', f'Last diamond: @{esc(d["login"])}, in world {d["mundo"]}')[l])
    quebradas = []
    for i, t in enumerate(linhas):
        for pedaco in quebra_rica(t, W - 24, 12.5):
            quebradas.append((' '.join(''.join(x for x, _ in pal) for pal in pedaco), i == 0))
    H = y_txt + (len(quebradas) - 1) * 18 + 14
    fundo = (f'<rect width="{W}" height="{H}" fill="#1b1820"/><rect width="{W}" height="3" fill="#3b3446"/><rect width="3" height="{H}" fill="#3b3446"/>'
             f'<rect y="{H - 3}" width="{W}" height="3" fill="#0b0a0e"/><rect x="{W - 3}" width="3" height="{H}" fill="#0b0a0e"/>')
    for i, (t, primeira) in enumerate(quebradas):
        o.append(f'<text x="{W / 2}" y="{y_txt + i * 18}" font-family="{SANS}" font-size="12.5" fill="{"#f4efe2" if primeira else "#b5aec4"}" text-anchor="middle">{t}</text>')
    return svg(W, H, fundo + ''.join(o))


# ---------------------------------------------------------------- modos de jogo, mais no baú e regras

def modo(titulo, sub, largo):
    """Botão cinza de um modo de jogo; vai dentro do <summary>. A versão estreita põe o subtítulo embaixo."""
    W, H = (860, 40) if largo else (420, 54)
    o = [f'<rect width="{W}" height="{H}" fill="#000"/><rect x="2" y="2" width="{W - 4}" height="{H - 4}" fill="#7a7a7a"/>',
         f'<rect x="2" y="2" width="{W - 4}" height="2" fill="#aaa"/><rect x="2" y="2" width="2" height="{H - 4}" fill="#aaa"/>',
         f'<rect x="2" y="{H - 5}" width="{W - 4}" height="3" fill="#555"/><rect x="{W - 4}" y="2" width="2" height="{H - 4}" fill="#555"/>']

    def txt(x, y, t, tam, ancora='start', op=1):
        return (f'<text x="{x + 2}" y="{y + 2}" font-size="{tam}" fill="#3f3f3f" text-anchor="{ancora}" opacity="{op}">{esc(t)}</text>'
                f'<text x="{x}" y="{y}" font-size="{tam}" fill="#fff" text-anchor="{ancora}" opacity="{op}">{esc(t)}</text>')

    if largo:
        o.append(txt(16, 25, titulo, 14) + txt(W - 16, 25, sub, 12, 'end', .88))
    else:
        o.append(txt(14, 23, titulo, 14) + txt(14, 42, sub, 11.5, 'start', .88))
    return svg(W, H, f'<g font-family="{MONO}">{"".join(o)}</g>')


def mais_no_bau(l, largo):
    """Painel com os repositórios menores, em duas colunas (ou uma, na versão estreita)."""
    W = 800 if largo else 420
    cols = 2 if largo else 1
    pad, gap, tam, ent = 14, 26, 13, 19
    col_w = (W - 2 * pad - gap * (cols - 1)) / cols
    itens = [f'**{nome[l]}** · {desc[l]}' for nome, desc, _ in D.MAIS_NO_BAU]
    por_coluna = math.ceil(len(itens) / cols)
    blocos, alturas = [], []
    for k in range(cols):
        y, g = 0, []
        for item in itens[k * por_coluna:(k + 1) * por_coluna]:
            linhas = quebra_rica(item, col_w - 18, tam)
            g.append((y, linhas))
            y += len(linhas) * ent + 6
        blocos.append(g)
        alturas.append(y)
    y0 = 44
    H = y0 + max(alturas) + 8
    o = [f'<rect width="{W}" height="{H}" fill="#23202c"/><rect width="{W}" height="3" fill="#5a5a66"/><rect width="3" height="{H}" fill="#5a5a66"/>'
         f'<rect y="{H - 3}" width="{W}" height="3" fill="#1c1c22"/><rect x="{W - 3}" width="3" height="{H}" fill="#1c1c22"/>',
         f'<text x="{pad}" y="26" font-family="{MONO}" font-size="12" font-weight="700" fill="#f4efe2">{esc(("Mais no baú", "More in the chest")[l])}</text>']
    for k, g in enumerate(blocos):
        x = pad + k * (col_w + gap)
        for y, linhas in g:
            o.append(f'<rect x="{x + 4}" y="{y0 + y - 7}" width="4" height="4" fill="#b5aec4"/>')
            o.append(texto_rico(linhas, x + 18, y0 + y, tam, ent, '#b5aec4', '#e6edf3'))
    return svg(W, H, f'<g font-family="{SANS}">{"".join(o)}</g>')


def _texto_regras(l, largura, x, y, tam=13, ent=20):
    """Os dois parágrafos sobre DMN; devolve (svg, altura)."""
    o, h = [], 0
    for i, par in enumerate(D.DMN_TEXTO[l]):
        linhas = quebra_rica(par, largura, tam)
        o.append(texto_rico(linhas, x, y + h, tam, ent, '#d9d3e6', '#ffffff'))
        h += len(linhas) * ent + (10 if i < len(D.DMN_TEXTO[l]) - 1 else 0)
    return f'<g font-family="{SANS}">{"".join(o)}</g>', h - ent + tam


def _mesa_em(l, x, y):
    return mesa(l).replace('<svg ', f'<svg x="{x}" y="{y}" ', 1)


def trabalho(l):
    """Painel de "Como eu trabalho" no computador: o fluxo em cima, o texto das regras e a mesa embaixo, lado a lado."""
    W, MW, MH = 900, 340, 182
    corpo, defs = _redstone_corpo(l)
    topo_regras = 244
    tx, tw = 26, W - 26 - MW - 26 - 24
    texto, th = _texto_regras(l, tw, tx, 0)
    H = topo_regras + MH + 20
    ty = topo_regras + (MH - th) / 2 + 13
    texto = texto.replace('<g ', f'<g transform="translate(0 {ty:.1f})" ', 1)
    return svg(W, H, _painel(W, H) + corpo + texto + _mesa_em(l, W - 26 - MW, topo_regras), defs=defs)


def trabalho_estreito(l):
    """No celular e no tablet: o fluxo em cima e, embaixo, o texto das regras e a mesa, empilhados."""
    W, MW, MH = 420, 340, 182
    corpo, defs = _redstone_corpo(l)
    hr = 250 * W / 900
    fluxo = f'<svg y="0" width="{W}" height="{hr:.1f}" viewBox="0 20 900 230">{corpo}</svg>'
    topo = hr + 8
    texto, th = _texto_regras(l, W - 36, 18, 0, tam=13.5, ent=21)
    texto = texto.replace('<g ', f'<g transform="translate(0 {topo + 14:.1f})" ', 1)
    H = topo + 14 + th + 18 + MH + 16
    return svg(W, math.ceil(H), _painel(W, math.ceil(H)) + fluxo + texto + _mesa_em(l, (W - MW) / 2, topo + 14 + th + 18), defs=defs)


def vazio():
    return '<svg xmlns="http://www.w3.org/2000/svg" width="1" height="1" viewBox="0 0 1 1"/>'


# ---------------------------------------------------------------- atividade

MESES = (['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'],
         ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])


def _painel(W, H):
    return (f'<rect width="{W}" height="{H}" fill="#1b1820"/><rect width="{W}" height="3" fill="#3b3446"/><rect width="3" height="{H}" fill="#3b3446"/>'
            f'<rect y="{H - 3}" width="{W}" height="3" fill="#0b0a0e"/><rect x="{W - 3}" width="3" height="{H}" fill="#0b0a0e"/>')


def _numero(n, l):
    s = f'{n:,}'
    return s.replace(',', '.') if l == 0 else s


def atividade(l, d):
    W = 800
    ox, oy, cs, gap = 30, 58, 12, 2
    ry = oy + 7 * (cs + gap) + 24
    H = ry + 40
    o = [_painel(W, H)]
    st = [(_numero(d['total_ano'], l), ('contribuições no último ano', 'contributions in the last year')[l]),
          (str(d['seq_atual']), ('sequência atual (dias)', 'current streak (days)')[l]),
          (str(d['seq_maior']), ('maior sequência (dias)', 'longest streak (days)')[l])]
    partes = []
    for num, rot in st:
        partes.append(f'<tspan font-weight="700" fill="#ffffff">{esc(num)}</tspan><tspan fill="#b5aec4"> {esc(rot)}</tspan>')
    sep = '<tspan fill="#5a5466">   ·   </tspan>'
    o.append(f'<text x="{W / 2}" y="28" font-size="12.5" text-anchor="middle" xml:space="preserve">{sep.join(partes)}</text>')
    niv = [None, ('#7d7d7d', None), ('#7d7d7d', '#2b2b2b'), ('#7d7d7d', '#d8af93'), ('#7d7d7d', '#5fe3e0')]
    mes_anterior = None
    for w, semana in enumerate(d['semanas']):
        for dia in semana:
            x, y = ox + w * (cs + gap), oy + dia['dia'] * (cs + gap)
            mes = int(dia['data'][5:7])
            if dia['dia'] == 0 or w == 0:
                if mes != mes_anterior and int(dia['data'][8:10]) <= 7:
                    o.append(f'<text x="{x}" y="{oy - 8}" font-size="9.5" fill="#8f88a0">{MESES[l][mes - 1]}</text>')
                    mes_anterior = mes
            lv = dia['nivel']
            if lv == 0:
                o.append(f'<rect x="{x}" y="{y}" width="{cs}" height="{cs}" fill="#2a2733"/>')
                continue
            o.append(f'<rect x="{x}" y="{y}" width="{cs}" height="{cs}" fill="{niv[lv][0]}"/><rect x="{x + 2}" y="{y + 2}" width="2" height="2" fill="#959595"/>')
            if niv[lv][1]:
                o.append(f'<rect x="{x + 3}" y="{y + 6}" width="3" height="3" fill="{niv[lv][1]}"/><rect x="{x + 7}" y="{y + 3}" width="3" height="3" fill="{niv[lv][1]}"/>')
    for t in range(6, W - 6, 9):
        o.append(f'<rect x="{t}" y="{ry - 1}" width="4" height="7" fill="#6b4428"/>')
    o.append(f'<rect x="6" y="{ry}" width="{W - 12}" height="2" fill="#9a9aa4"/><rect x="6" y="{ry + 4}" width="{W - 12}" height="2" fill="#9a9aa4"/>')
    o.append(f'<g><rect x="0" y="{ry - 16}" width="26" height="13" fill="#6e6e78"/><rect x="2" y="{ry - 14}" width="22" height="3" fill="#4b4b55"/>'
             f'<rect x="0" y="{ry - 16}" width="26" height="2" fill="#9a9aa4"/><rect x="4" y="{ry - 3}" width="5" height="5" fill="#2b2b33"/>'
             f'<rect x="17" y="{ry - 3}" width="5" height="5" fill="#2b2b33"/><rect x="9" y="{ry - 20}" width="8" height="5" fill="#5fe3e0"/>'
             f'<animateTransform attributeName="transform" type="translate" from="-30 0" to="{W + 10} 0" dur="16s" repeatCount="indefinite"/></g>')
    # legenda
    lx, ly = W - 30, ry + 16
    leg = [('#2a2733', None), ('#7d7d7d', None), ('#7d7d7d', '#2b2b2b'), ('#7d7d7d', '#d8af93'), ('#7d7d7d', '#5fe3e0')]
    o.append(f'<text x="{lx - 5 * 14 - 6}" y="{ly + 9}" font-size="9.5" fill="#8f88a0" text-anchor="end">{("menos", "less")[l]}</text>')
    for i, (base, ore) in enumerate(leg):
        x = lx - (5 - i) * 14
        o.append(f'<rect x="{x}" y="{ly}" width="10" height="10" fill="{base}"/>')
        if ore:
            o.append(f'<rect x="{x + 3}" y="{ly + 3}" width="4" height="4" fill="{ore}"/>')
    o.append(f'<text x="{lx + 2}" y="{ly + 9}" font-size="9.5" fill="#8f88a0">{("mais", "more")[l]}</text>')
    return svg(W, H, f'<g font-family="{MONO}">{"".join(o)}</g>')


# ---------------------------------------------------------------- linguagens

CORES_LING = {
    'Java': '#b07219', 'TypeScript': '#3178c6', 'HTML': '#e34c26', 'Python': '#3572A5', 'SCSS': '#c6538c', 'JavaScript': '#f1e05a',
    'CSS': '#663399', 'C': '#555555', 'C++': '#f34b7d', 'Cython': '#fedf5b', 'Fortran': '#4d41b1', 'Kotlin': '#A97BFF', 'Go': '#00ADD8',
    'Groovy': '#4298b8', 'Vue': '#41b883', 'Dart': '#00B4AB', 'PHP': '#4F5D95', 'C#': '#178600', 'Jupyter Notebook': '#DA5B0B', 'Less': '#1d365d',
}


def linguagens(l, d):
    langs = d['linguagens']
    total = sum(langs.values()) or 1
    itens = list(langs.items())
    mostrar = itens[:8]
    if len(itens) > 8:
        mostrar = itens[:7] + [(('outras', 'others')[l], sum(v for _, v in itens[7:]))]
    W = 800
    linhas = math.ceil(len(mostrar) / 2)
    H = 98 + (linhas - 1) * 28 + 24
    o = [_painel(W, H)]
    n = len(itens)
    o.append(f'<text x="22" y="30" font-size="13" fill="#f4efe2"><tspan font-weight="700">{n}</tspan> '
             f'{esc(("linguagens nos repositórios públicos", "languages in public repositories")[l])}</text>')
    o.append(f'<text x="{W - 22}" y="30" font-size="11" fill="#8f88a0" text-anchor="end">{esc(("por quantidade de código", "by amount of code")[l])}</text>')
    # barra de blocos: cada bloco vale 2%
    N, bw, x0, y0 = 50, 15, 25, 46
    cotas = [(nome, v / total * N) for nome, v in mostrar]
    inteiros = [[nome, math.floor(c)] for nome, c in cotas]
    resto = N - sum(i[1] for i in inteiros)
    for idx in sorted(range(len(cotas)), key=lambda k: -(cotas[k][1] - math.floor(cotas[k][1])))[:resto]:
        inteiros[idx][1] += 1
    x = x0
    for nome, qtd in inteiros:
        cor = CORES_LING.get(nome, '#8b8b8b')
        for _ in range(qtd):
            o.append(f'<rect x="{x}" y="{y0}" width="{bw}" height="{bw}" fill="{cor}"/><rect x="{x}" y="{y0}" width="{bw}" height="2" fill="#fff" fill-opacity=".28"/>'
                     f'<rect x="{x}" y="{y0 + bw - 2}" width="{bw}" height="2" fill="#000" fill-opacity=".3"/><rect x="{x + 3}" y="{y0 + 4}" width="3" height="3" fill="#fff" fill-opacity=".22"/>')
            x += bw
    o.append(f'<rect x="{x0 - 2}" y="{y0 - 2}" width="{N * bw + 4}" height="{bw + 4}" fill="none" stroke="#0b0a0e" stroke-width="2"/>')
    col_w = (W - 50) / 2
    for i, (nome, v) in enumerate(mostrar):
        cx = 25 + (i % 2) * col_w
        cy = 98 + (i // 2) * 28
        cor = CORES_LING.get(nome, '#8b8b8b')
        pct = v / total * 100
        txt_pct = (f'{pct:.1f}%'.replace('.', ',') if l == 0 else f'{pct:.1f}%')
        o.append(f'<rect x="{cx}" y="{cy - 12}" width="14" height="14" fill="{cor}"/><rect x="{cx}" y="{cy - 12}" width="14" height="2" fill="#fff" fill-opacity=".28"/>')
        o.append(f'<text x="{cx + 24}" y="{cy}" font-size="13" fill="#f4efe2">{esc(nome)}</text>')
        o.append(f'<text x="{cx + col_w - 30}" y="{cy}" font-size="12" fill="#b5aec4" text-anchor="end">{txt_pct}</text>')
    return svg(W, H, f'<g font-family="{MONO}">{"".join(o)}</g>')


# ---------------------------------------------------------------- caverna com o ferrão

def caverna(l):
    W, H = 900, 300
    r = rng(12)
    pontos, x = [], 0
    while x < W:
        w = 18 + math.floor(r() * 3) * 9
        h = 8 + math.floor(r() * 3) * 8
        pontos += [(x, h), (x + w, h)]
        x += w
    pontos += [(x, H), (0, H)]
    o = [f'<polygon points="{" ".join(f"{a},{b}" for a, b in pontos)}" fill="#07070d"/>']
    # ferrão: cabo curto com amarração e pomo pequeno, guarda fina e lâmina longa em triângulo
    W2, C, HW, N = 17, 8, 4, 62
    SPR = ['.......kkk.......', '......kPPpk......', '......kPppk......', '.......kkk.......',
           '......kgGgk......', '......kggGk......', '......kGggk......', '......kgGgk......', '......kggGk......', '......kGggk......',
           '..kkkkkkkkkkkkk..', '.kSSSSSSSSSSSSSk.', '..kssssssssssskk.']
    F = [list(linha) for linha in SPR]

    def v(b):
        return HW * (1 - b / (N - 1))

    def larg(b):
        return max(0, round(v(b)))

    for b in range(N):
        he = larg(b)
        hd = max(0, round(v(b) - 0.5))
        lam = ['.'] * W2
        for q in range(C - he, C + hd + 1):
            lam[q] = 'D' if (hd > 0 and q == C + hd) else ('M' if (q == C - 1 and he >= 3) else 'L')
        lam[C - he - 1] = 'k'
        lam[C + hd + 1] = 'k'
        if b == 11:
            lam[C + hd + 1] = '.'
            lam[C + hd] = 'k'
        if b == 27:
            lam[C - he - 1] = '.'
            lam[C - he] = 'k'
        F.append(lam)
    pal = {'k': '#0b0b12', 'P': '#efe9da', 'p': '#a39c8a', 'G': '#b9a58e', 'g': '#4e3d33', 'S': '#e8eaf2', 's': '#9a9eb2', 'L': '#f4f5fb', 'M': '#dfe2ec', 'D': '#9599ae'}
    s, cx, chao, enterrado = 3, W // 2, 244, 12
    fw = W2 * s
    y0 = chao + enterrado * s - len(F) * s
    defs = '<filter id="bl" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="18"/></filter>'
    for cor_i, cor in enumerate(['#dbe6ff', '#a9c4ff', '#ffffff', '#bfe9ff']):
        defs += f'<radialGradient id="m{cor_i}"><stop offset="0" stop-color="{cor}" stop-opacity=".9"/><stop offset="1" stop-color="{cor}" stop-opacity="0"/></radialGradient>'
    o.append(f'<ellipse cx="{cx}" cy="{y0 + 100}" rx="80" ry="115" fill="#8fb8ff" opacity=".14" filter="url(#bl)"/>')
    o.append(grade([''.join(row) for row in F], pal, s, cx - fw // 2, y0))
    hw_chao = larg(len(F) - enterrado - len(SPR))
    base, cores = H, ['#3d2a1c', '#4f3524', '#5e3f2a']
    for bx in range(0, W, 12):
        dd = abs(bx + 6 - cx)
        tp = chao if dd < 96 else chao + 12 if dd < 156 else chao + 24 if dd < 216 else chao + 36 if dd < 300 else chao + 48
        for by in range(tp, base, 12):
            o.append(f'<rect x="{bx}" y="{by}" width="12" height="12" fill="{cores[math.floor(r() * 3)]}"/>')
        o.append(f'<rect x="{bx}" y="{tp}" width="12" height="2" fill="#6b4a30"/>')
        if dd > 60 and r() < .35:
            o.append(f'<rect x="{bx + 4}" y="{tp - 4}" width="3" height="4" fill="#3f6b3a"/>')
        if dd > 60 and r() < .12:
            o.append(f'<rect x="{bx + 5}" y="{tp + 5}" width="3" height="3" fill="#7fd6ff" opacity=".8"/>')
    esq = cx - fw // 2 + (C - hw_chao - 1) * s
    dir_ = cx - fw // 2 + (C + hw_chao + 2) * s
    escuro = '#160e09'
    o.append(f'<rect x="{esq + s}" y="{chao - 14}" width="{dir_ - esq - 2 * s}" height="14" fill="#4f3524" opacity=".45"/>')
    for a, b in ((1, -4), (3, -9), (5, -3), (2, -12), (6, -7)):
        o.append(f'<rect x="{esq + a * s}" y="{chao + b}" width="3" height="3" fill="#5e3f2a"/>')
    o.append(f'<rect x="{esq - 6}" y="{chao}" width="{dir_ - esq + 12}" height="6" fill="{escuro}"/>')
    o.append(f'<rect x="{esq - 2}" y="{chao + 6}" width="{dir_ - esq + 4}" height="4" fill="{escuro}" opacity=".6"/>')
    for a, b, c in ((-14, 7, 6), (-22, 10, 6), (-30, 9, 4)):
        o.append(f'<rect x="{esq + a}" y="{chao + b}" width="{c}" height="3" fill="{escuro}"/>')
    for a, b, c in ((8, 7, 6), (16, 10, 6), (26, 9, 4)):
        o.append(f'<rect x="{dir_ + a}" y="{chao + b}" width="{c}" height="3" fill="{escuro}"/>')
    o.append(f'<rect x="{cx - 2}" y="{chao + 10}" width="3" height="8" fill="{escuro}" opacity=".75"/><rect x="{cx + 1}" y="{chao + 18}" width="3" height="5" fill="{escuro}" opacity=".6"/>')
    for tx, ty, tw, th in ((esq - 24, chao - 6, 20, 6), (esq - 16, chao - 10, 12, 4), (esq - 34, chao - 3, 10, 3),
                           (dir_ + 4, chao - 6, 20, 6), (dir_ + 4, chao - 10, 12, 4), (dir_ + 24, chao - 3, 10, 3)):
        o.append(f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" fill="#6b4a30"/><rect x="{tx}" y="{ty}" width="{tw}" height="2" fill="#8a6442"/>')
    for i in range(30):
        sz = 2 + r() * 4
        x = r() * W
        dur = 5 + r() * 6
        atraso = r() * 8
        o.append(f'<g opacity="0"><circle r="{sz * 2.5:.1f}" fill="url(#m{i % 4})" shape-rendering="auto"/><circle r="{sz / 2:.1f}" fill="#fff" shape-rendering="auto"/>'
                 f'<animateTransform attributeName="transform" type="translate" values="{x:.1f} {H + 8};{x:.1f} {8}" dur="{dur:.1f}s" begin="-{atraso:.1f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="0;1;.9;0" keyTimes="0;.15;.85;1" dur="{dur:.1f}s" begin="-{atraso:.1f}s" repeatCount="indefinite"/></g>')
    fim = ('Y -64 · fim do mundo · atualizado de hora em hora', 'Y -64 · end of the world · updated hourly')[l]
    o.append(f'<g font-family="{MONO}" font-size="12" text-anchor="middle"><text x="{W / 2 + 1}" y="{H - 9}" fill="#000">{esc(fim)}</text>'
             f'<text x="{W / 2}" y="{H - 10}" fill="#b9c8ea">{esc(fim)}</text></g>')
    return svg(W, H, ''.join(o), defs=defs)
