"""Baixa os ícones do inventário para gerador/icones/. Rode de novo só quando trocar algum item.

Fontes e licenças: skillicons.dev (MIT), Simple Icons (CC0), Lobe Icons (MIT), Devicon (MIT).
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from dados import BAU, NA_MAO  # noqa: E402

PASTA = pathlib.Path(__file__).resolve().parent / 'icones'
BASE = {
    'sk': 'https://skillicons.dev/icons?i=',
    'sim': 'https://cdn.simpleicons.org/',
    'lobe': 'https://cdn.jsdelivr.net/npm/@lobehub/icons-static-svg@latest/icons/',
    'dev': 'https://cdn.jsdelivr.net/gh/devicons/devicon/icons/',
}


def arquivo(item):
    nome = item['ref'].replace('/', '-').replace('.svg', '')
    return PASTA / f"{item['fonte']}-{nome}.svg"


def main():
    import urllib.request
    PASTA.mkdir(exist_ok=True)
    for item in NA_MAO + BAU:
        if item['fonte'] == 'des':
            continue
        destino = arquivo(item)
        if destino.exists():
            continue
        url = BASE[item['fonte']] + item['ref']
        req = urllib.request.Request(url, headers={'User-Agent': 'perfil-gerador'})
        with urllib.request.urlopen(req, timeout=30) as resp:
            dado = resp.read()
        if b'<svg' not in dado[:400] or len(dado) < 300:
            raise SystemExit(f'ícone vazio ou inválido: {url}')
        destino.write_bytes(dado)
        print('ok', destino.name, len(dado))


if __name__ == '__main__':
    main()
