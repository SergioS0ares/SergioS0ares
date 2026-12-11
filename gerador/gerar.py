"""Gera as imagens de img/ e os arquivos README.md e README.en.md.

Uso:
  python gerador/gerar.py                    busca os dados no GitHub (precisa de GITHUB_TOKEN)
  python gerador/gerar.py --dados dados.json usa dados já processados (para testar sem rede)
  python gerador/gerar.py --hora 21          força a hora do céu (0-23)
"""

import argparse
import datetime
import json
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import cenas  # noqa: E402
import dados as D  # noqa: E402
from coleta import FUSO, coletar  # noqa: E402

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PASTAS = ('pt', 'en')


def gravar(caminho, texto):
    caminho.parent.mkdir(parents=True, exist_ok=True)
    if caminho.exists() and caminho.read_text(encoding='utf-8') == texto:
        return False
    caminho.write_text(texto, encoding='utf-8', newline='\n')
    return True


def imagens(l, info, ceu):
    p = PASTAS[l]
    saida = {
        'topo': cenas.topo(l, ceu, info['repos_publicos']),
        'ficha': cenas.ficha(l, info['repos_publicos'], info['desde']),
        'inventario': cenas.inventario(l),
        'redstone': cenas.redstone(l),
        'mesa': cenas.mesa(l),
        'mina': cenas.mina(l),
        'atividade': cenas.atividade(l, info),
        'linguagens': cenas.linguagens(l, info),
        'caverna': cenas.caverna(l),
        'botao-linkedin': cenas.botao('linkedin', 'LinkedIn'),
        'botao-email': cenas.botao('email', 'E-mail'),
        'botao-portfolio': cenas.botao('portfolio', ('Portfólio', 'Portfolio')[l]),
        'botao-idioma': cenas.botao('idioma', ('English', 'Português')[l]),
    }
    for i, f in enumerate(D.FAIXAS):
        saida[f'faixa-{f[0]}'] = cenas.faixa(i, l)
    for p_ in D.PROJETOS + D.FACULDADE + D.CODIGO_ABERTO:
        saida[f'cartao-{p_["id"]}'] = cenas.cartao(p_, l)
    mudou = 0
    for nome, conteudo in saida.items():
        mudou += gravar(RAIZ / 'img' / p / f'{nome}.svg', conteudo)
    return mudou


def _alt(texto):
    return texto.replace('"', "'").replace('**', '')


def readme(l):
    p = PASTAS[l]
    t = lambda par: par[l]  # noqa: E731

    def img(nome, alt, largura=None, altura=None):
        tam = (f' width="{largura}"' if largura else '') + (f' height="{altura}"' if altura else '')
        return f'<img src="img/{p}/{nome}.svg"{tam} alt="{_alt(alt)}">'

    def faixa(chave):
        f = next(x for x in D.FAIXAS if x[0] == chave)
        return f'<p align="center">{img("faixa-" + chave, (f[1], f[2])[l].capitalize(), "100%")}</p>'

    def cartoes(lista):
        partes = []
        for c in lista:
            alt = f'{c["nome"][l]}: {c["txt"][l]}'
            figura = img(f'cartao-{c["id"]}', alt, cenas.CARTAO_W)
            partes.append(f'<a href="{D.gh(c["repo"])}">{figura}</a>' if c.get('repo') else figura)
        return '<p align="center">\n' + '\n'.join(partes) + '\n</p>'

    L = []
    L.append('<!-- Gerado por gerador/gerar.py. Para mudar um texto, edite gerador/dados.py. -->')
    L.append(f'<p align="center">{img("topo", "Sérgio Soares, " + t(D.CARGO), "100%")}</p>')
    idioma = (D.LINKS['readme_en'], D.LINKS['perfil'])[l]
    L.append('<p align="center">\n'
             f'<a href="{D.LINKS["linkedin"]}">{img("botao-linkedin", "LinkedIn", altura=36)}</a>\n'
             f'<a href="{D.LINKS["email"]}">{img("botao-email", "E-mail", altura=36)}</a>\n'
             f'<a href="{D.LINKS["portfolio"]}">{img("botao-portfolio", t(("Portfólio", "Portfolio")), altura=36)}</a>\n'
             f'<a href="{idioma}">{img("botao-idioma", t(("English", "Português")), altura=36)}</a>\n'
             '</p>')

    L.append(faixa('ficha'))
    stats = '; '.join(f'{a[l]}: {b[l]}' for a, b in D.FICHA_STATS)
    L.append(f'<p align="center">{img("ficha", t(("Ficha do jogador. ", "Player sheet. ")) + stats, 220)}</p>')
    L += D.HISTORIA[l]

    L.append(faixa('modo'))
    L.append(t(D.MODO_CAP))
    for titulo, sub, corpo in D.MODOS:
        L.append(f'<details>\n<summary><b>{titulo[l]}</b> · {sub[l]}</summary>\n<br>\n\n{corpo[l]}\n\n</details>')

    L.append(faixa('projetos'))
    L.append(cartoes(D.PROJETOS))

    L.append(faixa('faculdade'))
    L.append(t(D.FACULDADE_CAP))
    L.append(cartoes(D.FACULDADE))

    L.append(faixa('aberto'))
    L.append(cartoes(D.CODIGO_ABERTO))
    mais = [f'**{t(("Mais no baú", "More in the chest"))}**', '']
    for nome, desc, repos in D.MAIS_NO_BAU:
        links = ' · '.join(f'[{r}]({D.gh(r)})' for r in repos)
        mais.append(f'- **{nome[l]}** · {desc[l]} · {links}')
    L.append('\n'.join(mais))

    L.append(faixa('inventario'))
    L.append(t(D.INVENTARIO_CAP))
    L.append(f'<p align="center">{img("inventario", t(("Inventário com as tecnologias que eu uso", "Inventory with the technologies I use")))}</p>')
    grupos = {}
    juntar = {'API': 'APIs', 'teste': 'teste e automação', 'testing': 'testing and automation',
              'linguagem': 'linguagens', 'language': 'languages', 'ferramenta': 'ferramentas', 'tool': 'tools'}
    for it in D.BAU:
        cat = it['cat'][l].split(' · ')[0]
        nome = it['nome'] if isinstance(it['nome'], str) else it['nome'][l]
        grupos.setdefault(juntar.get(cat, cat), []).append(nome)
    lista = [f'- **{t(("Na mão", "Hotbar"))}:** ' + ', '.join(i['nome'] for i in D.NA_MAO)]
    lista += [f'- **{cat[0].upper() + cat[1:]}:** ' + ', '.join(nomes) for cat, nomes in grupos.items()]
    L.append(f'<details>\n<summary>{t(("Ver os nomes dos itens", "See the item names"))}</summary>\n<br>\n\n' + '\n'.join(lista) + '\n\n</details>')

    L.append(faixa('trabalho'))
    L.append(t(D.TRABALHO_CAP))
    L.append(f'<p align="center">{img("redstone", t(("Fluxo em BPMN: chegou demanda, entender, modelar, implementar, testar em homologação, aprovado? Se sim, publicar; se não, ajustar e voltar.", "BPMN workflow: request arrives, understand, model, build, test on staging, approved? If yes, release; if not, fix and loop back.")), "100%")}</p>')
    L += D.DMN_TEXTO[l]
    L.append(f'<p align="center">{img("mesa", t(("Tabela DMN como mesa de trabalho: muda sempre e o negócio mantém, vai para DMN; muda e a TI mantém, vai para configuração; não muda, fica no código.", "DMN table as a crafting table: changes often and the business owns it, goes to DMN; IT owns it, goes to configuration; rarely changes, stays in code.")), 340)}</p>')

    L.append(faixa('mina'))
    L.append(t(D.MINA_CAP))
    contador = (f'https://komarev.com/ghpvc/?username={D.USUARIO}&label={t(D.CONTADOR_ROTULO)}&color=7cd64a&style=flat-square')
    L.append(f'<p align="center">{img("mina", t(("Mina de blocos sendo minerada", "A block mine being mined")))}</p>')
    L.append(f'<p align="center"><img src="{contador}" alt="{t(("Contador de visitas", "Visit counter"))}"></p>')

    L.append(faixa('atividade'))
    L.append(t(('Cada quadrado é um dia do último ano: quanto mais contribuições, mais raro o minério.',
                'Each square is a day of the last year: the more contributions, the rarer the ore.')))
    L.append(f'<p align="center">{img("atividade", t(("Calendário de contribuições do último ano", "Contribution calendar for the last year")), "100%")}</p>')

    L.append(faixa('linguagens'))
    L.append(t(D.LINGUAGENS_CAP))
    L.append(f'<p align="center">{img("linguagens", t(("Linguagens mais usadas nos repositórios públicos", "Most used languages in public repositories")), "100%")}</p>')

    L.append(f'<p align="center">{img("caverna", t(("O ferrão fincado na terra, no fundo da caverna", "The nail stuck in the dirt at the bottom of the cave")), "100%")}</p>')
    return '\n\n'.join(L) + '\n'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dados')
    ap.add_argument('--hora', type=int)
    a = ap.parse_args()
    if a.dados:
        info = json.loads(pathlib.Path(a.dados).read_text(encoding='utf-8'))
    else:
        token = os.environ.get('GITHUB_TOKEN')
        if not token:
            raise SystemExit('defina GITHUB_TOKEN ou use --dados')
        info = coletar(token)
    hora = a.hora if a.hora is not None else datetime.datetime.now(FUSO).hour
    ceu = cenas.periodo(hora)
    mudou = sum(imagens(l, info, ceu) for l in (0, 1))
    mudou += gravar(RAIZ / 'README.md', readme(0))
    mudou += gravar(RAIZ / 'README.en.md', readme(1))
    print(f'céu: {ceu} · arquivos alterados: {mudou}')


if __name__ == '__main__':
    main()
