"""Regras da mina coletiva. O estado fica em dados/mina.json e muda a cada issue de mineração."""

import json
import pathlib
import random
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
ARQUIVO = RAIZ / 'dados' / 'mina.json'
COLUNAS, LINHAS = 12, 4

# título da issue: "mina: minerar coluna 5" ou "mine: dig column 5"
TITULO = re.compile(r'^\s*(mina|mine)\s*:\s*(minerar|dig)\s+(coluna|column)\s+(\d{1,2})\s*$', re.IGNORECASE)
LOGIN = re.compile(r'^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})$')

# o que cada camada pode soltar: (limite do sorteio, item); acima do último limite, diamante
CHANCES = [
    [],  # grama e terra: nada
    [(.50, None), (.80, 'carvao'), (.95, 'ferro'), (1.0, 'ouro')],
    [(.40, None), (.65, 'carvao'), (.85, 'ferro'), (.97, 'ouro'), (1.0, 'diamante')],
    [(.30, None), (.45, 'carvao'), (.70, 'ferro'), (.88, 'ouro'), (1.0, 'diamante')],
]

NOMES = {'carvao': ('carvão', 'coal'), 'ferro': ('ferro', 'iron'), 'ouro': ('ouro', 'gold'), 'diamante': ('diamante', 'diamond')}
CAMADA = (('terra', 'dirt'), ('pedra', 'stone'), ('pedra', 'stone'), ('ardósia', 'deepslate'))


def novo():
    return {'mundo': 1, 'minerados': 0, 'diamantes': 0, 'blocos': {}, 'mineradores': {},
            'ultimo': None, 'ultimo_diamante': None, 'issues': []}


def carregar():
    if ARQUIVO.exists():
        return json.loads(ARQUIVO.read_text(encoding='utf-8'))
    return novo()


def salvar(estado):
    ARQUIVO.parent.mkdir(parents=True, exist_ok=True)
    ARQUIVO.write_text(json.dumps(estado, ensure_ascii=False, indent=1, sort_keys=True) + '\n', encoding='utf-8', newline='\n')


def versao(estado):
    """Muda a cada bloco quebrado: vai na URL das imagens para o GitHub não mostrar a mina antiga do cache."""
    return f'{estado["mundo"]}-{estado["minerados"]}'


def minerado(estado, linha, coluna):
    return f'{linha}-{coluna}' in estado['blocos']


def item_em(estado, linha, coluna):
    return estado['blocos'].get(f'{linha}-{coluna}')


def _sorteio(linha, semente):
    v = random.Random(semente).random()
    for limite, item in CHANCES[linha]:
        if v < limite:
            return item
    return None


def ler_titulo(titulo):
    """Devolve (idioma, coluna 0-11) ou None se o título não for um pedido de mineração válido."""
    m = TITULO.match(titulo or '')
    if not m:
        return None
    coluna = int(m.group(4))
    if not 1 <= coluna <= COLUNAS:
        return None
    return (0 if m.group(1).lower() == 'mina' else 1), coluna - 1


def minerar(estado, coluna, login, issue):
    """Quebra o bloco de cima da coluna. Devolve um dicionário com o que aconteceu."""
    if issue in estado['issues']:
        return {'resultado': 'repetida'}
    linha = next((lr for lr in range(LINHAS) if not minerado(estado, lr, coluna)), None)
    if linha is None:
        return {'resultado': 'coluna_vazia', 'coluna': coluna}
    item = _sorteio(linha, f'{estado["mundo"]}-{linha}-{coluna}-{issue}')
    estado['blocos'][f'{linha}-{coluna}'] = item or ''
    estado['minerados'] += 1
    estado['mineradores'][login] = estado['mineradores'].get(login, 0) + 1
    estado['ultimo'] = {'login': login, 'linha': linha, 'coluna': coluna, 'item': item, 'mundo': estado['mundo']}
    estado['issues'] = (estado['issues'] + [issue])[-200:]
    mundo_novo = False
    if item == 'diamante':
        estado['diamantes'] += 1
        estado['ultimo_diamante'] = {'login': login, 'mundo': estado['mundo']}
        mundo_novo = True
    elif len(estado['blocos']) == COLUNAS * LINHAS:
        mundo_novo = True
    if mundo_novo:
        estado['mundo'] += 1
        estado['blocos'] = {}
    return {'resultado': 'ok', 'linha': linha, 'coluna': coluna, 'item': item, 'mundo_novo': mundo_novo, 'mundo': estado['mundo']}


def top(estado, n=3):
    return sorted(estado['mineradores'].items(), key=lambda kv: (-kv[1], kv[0].lower()))[:n]
