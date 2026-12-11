"""Peças de desenho em pixel: sorteio com semente, fonte 5x7 e grade de pixels em SVG."""

MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"


def esc(texto):
    return str(texto).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def rng(semente):
    """mulberry32, o mesmo sorteio do rascunho: a mesma semente desenha o mesmo mundo."""
    estado = [semente & 0xFFFFFFFF]

    def imul(a, b):
        return (a * b) & 0xFFFFFFFF

    def proximo():
        estado[0] = (estado[0] + 0x6D2B79F5) & 0xFFFFFFFF
        s = estado[0]
        t = imul(s ^ (s >> 15), 1 | s)
        t = ((t + imul(t ^ (t >> 7), 61 | t)) & 0xFFFFFFFF) ^ t
        return ((t ^ (t >> 14)) & 0xFFFFFFFF) / 4294967296

    return proximo


_G = {
    'A': '01110 10001 10001 11111 10001 10001 10001', 'B': '11110 10001 10001 11110 10001 10001 11110',
    'C': '01110 10001 10000 10000 10000 10001 01110', 'D': '11110 10001 10001 10001 10001 10001 11110',
    'E': '11111 10000 10000 11110 10000 10000 11111', 'F': '11111 10000 10000 11110 10000 10000 10000',
    'G': '01110 10001 10000 10111 10001 10001 01111', 'H': '10001 10001 10001 11111 10001 10001 10001',
    'I': '01110 00100 00100 00100 00100 00100 01110', 'J': '00111 00010 00010 00010 00010 10010 01100',
    'K': '10001 10010 10100 11000 10100 10010 10001', 'L': '10000 10000 10000 10000 10000 10000 11111',
    'M': '10001 11011 10101 10101 10001 10001 10001', 'N': '10001 10001 11001 10101 10011 10001 10001',
    'O': '01110 10001 10001 10001 10001 10001 01110', 'P': '11110 10001 10001 11110 10000 10000 10000',
    'Q': '01110 10001 10001 10001 10101 10010 01101', 'R': '11110 10001 10001 11110 10100 10010 10001',
    'S': '01111 10000 10000 01110 00001 00001 11110', 'T': '11111 00100 00100 00100 00100 00100 00100',
    'U': '10001 10001 10001 10001 10001 10001 01110', 'V': '10001 10001 10001 10001 10001 01010 00100',
    'W': '10001 10001 10001 10101 10101 10101 01010', 'X': '10001 10001 01010 00100 01010 10001 10001',
    'Y': '10001 10001 01010 00100 00100 00100 00100', 'Z': '11111 00001 00010 00100 01000 10000 11111',
    '0': '01110 10001 10011 10101 11001 10001 01110', '1': '00100 01100 00100 00100 00100 00100 01110',
    '2': '01110 10001 00001 00010 00100 01000 11111', '3': '11110 00001 00001 01110 00001 00001 11110',
    '4': '00010 00110 01010 10010 11111 00010 00010', '5': '11111 10000 11110 00001 00001 10001 01110',
    '6': '00110 01000 10000 11110 10001 10001 01110', '7': '11111 00001 00010 00100 01000 01000 01000',
    '8': '01110 10001 10001 01110 10001 10001 01110', '9': '01110 10001 10001 01111 00001 00010 01100',
    '-': '00000 00000 00000 11111 00000 00000 00000', '?': '01110 10001 00001 00110 00100 00000 00100',
}
FONTE = {' ': ['000'] * 8}
for _k, _v in _G.items():
    FONTE[_k] = ['00000'] + _v.split(' ')
for _acento, _base in (('É', 'E'), ('Á', 'A'), ('Ó', 'O'), ('Í', 'I'), ('Ú', 'U')):
    FONTE[_acento] = ['00010'] + _G[_base].split(' ')


def largura_texto(texto, s):
    return sum(len(FONTE.get(c, FONTE[' '])[0]) + 1 for c in texto) * s + s


def texto_pixel(texto, s, cor, sombra=None, x0=0, y0=0):
    """Texto na fonte de pixel como <g> de retângulos, com sombra opcional."""
    rects, x = [], 0
    for c in texto:
        g = FONTE.get(c, FONTE[' '])
        for r in range(8):
            for col, bit in enumerate(g[r]):
                if bit == '1':
                    rects.append(f'<rect x="{(x + col) * s}" y="{r * s}" width="{s}" height="{s}"/>')
        x += len(g[0]) + 1
    corpo = ''.join(rects)
    saida = ''
    if sombra:
        saida += f'<g fill="{sombra}" transform="translate({x0 + s},{y0 + s})">{corpo}</g>'
    saida += f'<g fill="{cor}" transform="translate({x0},{y0})">{corpo}</g>'
    return saida


def grade(linhas, paleta, s, x0=0, y0=0):
    """Desenho em pixel a partir de linhas de caracteres; '.' ou letra fora da paleta fica vazio."""
    out = []
    for y, linha in enumerate(linhas):
        for x, ch in enumerate(linha):
            cor = paleta.get(ch)
            if cor:
                out.append(f'<rect x="{x0 + x * s}" y="{y0 + y * s}" width="{s}" height="{s}" fill="{cor}"/>')
    return ''.join(out)


def svg(largura, altura, corpo, extra='', defs=''):
    d = f'<defs>{defs}</defs>' if defs else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{largura}" height="{altura}" '
            f'viewBox="0 0 {largura} {altura}" shape-rendering="crispEdges"{extra}>{d}{corpo}</svg>')


def quebra(texto, maximo):
    """Quebra em linhas de até `maximo` caracteres (fonte monoespaçada)."""
    linhas, atual = [], ''
    for palavra in texto.split():
        teste = (atual + ' ' + palavra).strip()
        if len(teste) <= maximo:
            atual = teste
        else:
            if atual:
                linhas.append(atual)
            atual = palavra
    if atual:
        linhas.append(atual)
    return linhas
