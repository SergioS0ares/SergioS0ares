"""Quebra um bloco da mina coletiva a partir da issue que disparou o workflow mina.yml.

Os dados da issue chegam por variáveis de ambiente (TITULO, AUTOR, AUTOR_TIPO, NUMERO), nunca
colados no texto do workflow. A resposta da issue vai para o arquivo RESPOSTA e o motivo de
fechamento ('completed' ou 'not planned') para o arquivo MOTIVO.

Rodar de novo para a mesma issue não quebra outro bloco: o número dela fica guardado no estado.
"""

import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import dados as D  # noqa: E402
import gerar  # noqa: E402
import mina as M  # noqa: E402

PERFIL = D.LINKS['perfil']


def responder(texto, motivo):
    pathlib.Path(os.environ.get('RESPOSTA', 'resposta.md')).write_text(texto + '\n', encoding='utf-8')
    pathlib.Path(os.environ.get('MOTIVO', 'motivo.txt')).write_text(motivo, encoding='utf-8')
    print(motivo, '·', texto)


def main():
    titulo = os.environ.get('TITULO', '')
    autor = os.environ.get('AUTOR', '')
    tipo = os.environ.get('AUTOR_TIPO', 'User')
    numero = int(os.environ.get('NUMERO', '0') or 0)

    pedido = M.ler_titulo(titulo)
    l = pedido[0] if pedido else (1 if titulo.strip().lower().startswith('mine') else 0)
    t = lambda par: par[l]  # noqa: E731

    if tipo != 'User' or not M.LOGIN.match(autor) or numero <= 0:
        responder(t(('Só contas de pessoas mineram por aqui.', 'Only personal accounts can mine here.')), 'not planned')
        return
    if not pedido:
        responder(t((f'Não entendi o pedido. Para minerar, abra {PERFIL} e clique numa coluna da mina: o título precisa ser '
                     f'`mina: minerar coluna N`, com N de 1 a {M.COLUNAS}.',
                     f"I couldn't read that request. To mine, open {PERFIL} and click a column of the mine: the title must be "
                     f'`mine: dig column N`, with N from 1 to {M.COLUNAS}.')), 'not planned')
        return

    estado = M.carregar()
    r = M.minerar(estado, pedido[1], autor, numero)
    if r['resultado'] == 'repetida':
        responder(t(('Esta issue já quebrou o bloco dela.', 'This issue already broke its block.')), 'completed')
        return
    if r['resultado'] == 'coluna_vazia':
        n = r['coluna'] + 1
        responder(t((f'A coluna {n} já foi toda minerada. Volte em {PERFIL} e escolha outra.',
                     f'Column {n} is already mined out. Go back to {PERFIL} and pick another one.')), 'not planned')
        return

    M.salvar(estado)
    gerar.imagens_mina(estado)
    gerar.gravar(gerar.RAIZ / 'README.md', gerar.readme(0))
    gerar.gravar(gerar.RAIZ / 'README.en.md', gerar.readme(1))

    n, camada = r['coluna'] + 1, M.CAMADA[r['linha']][l]
    if r['item']:
        achado = t((f'achou **{M.NOMES[r["item"]][0]}**', f'found **{M.NOMES[r["item"]][1]}**'))
    else:
        achado = t(('não achou nada dessa vez', 'found nothing this time'))
    texto = t((f'@{autor}, você quebrou {camada} na coluna {n} e {achado}.',
               f'@{autor}, you broke {camada} in column {n} and {achado}.'))
    if r['mundo_novo'] and r['item'] == 'diamante':
        texto += t((f' O diamante encerra o mundo: a mina recomeçou como mundo {r["mundo"]}, e o seu nome ficou no placar.',
                    f' The diamond ends the world: the mine restarted as world {r["mundo"]}, and your name is on the scoreboard.'))
    elif r['mundo_novo']:
        texto += t((f' Era o último bloco: a mina recomeçou como mundo {r["mundo"]}.',
                    f' That was the last block: the mine restarted as world {r["mundo"]}.'))
    texto += t((f'\n\nO perfil já mostra o bloco quebrado: {PERFIL} (se ainda aparecer inteiro, recarregue a página).',
                f'\n\nThe profile already shows the broken block: {PERFIL} (if it still looks whole, reload the page).'))
    responder(texto, 'completed')


if __name__ == '__main__':
    main()
