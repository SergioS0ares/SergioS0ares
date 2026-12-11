"""Dados do GitHub usados nas imagens: repositórios, linguagens e contribuições.

`coletar(token)` busca tudo pela API (no GitHub Actions, com o GITHUB_TOKEN).
`processar(...)` só faz as contas, para dar para testar sem rede.
"""

import datetime
import json


from dados import IGNORAR_LINGUAGENS, IGNORAR_REPOS, USUARIO

FUSO = datetime.timezone(datetime.timedelta(hours=-3), "Brasília")  # sem horário de verão desde 2019
NIVEIS = {'NONE': 0, 'FIRST_QUARTILE': 1, 'SECOND_QUARTILE': 2, 'THIRD_QUARTILE': 3, 'FOURTH_QUARTILE': 4}

CONSULTA = '''query($login: String!, $de: DateTime, $ate: DateTime) {
  user(login: $login) {
    contributionsCollection(from: $de, to: $ate) {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount contributionLevel weekday } }
      }
    }
  }
}'''


def _pedir(url, token, corpo=None):
    import urllib.request
    cabecalhos = {'Authorization': f'Bearer {token}', 'User-Agent': 'perfil-gerador', 'Accept': 'application/vnd.github+json'}
    dado = None
    if corpo is not None:
        dado = json.dumps(corpo).encode()
        cabecalhos['Content-Type'] = 'application/json'
    req = urllib.request.Request(url, data=dado, headers=cabecalhos)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read())


def _calendario(token, de=None, ate=None):
    variaveis = {'login': USUARIO, 'de': de, 'ate': ate}
    r = _pedir('https://api.github.com/graphql', token, {'query': CONSULTA, 'variables': variaveis})
    if 'errors' in r:
        raise RuntimeError(r['errors'])
    return r['data']['user']['contributionsCollection']['contributionCalendar']


def coletar(token):
    usuario = _pedir(f'https://api.github.com/users/{USUARIO}', token)
    repos, pagina = [], 1
    while True:
        lote = _pedir(f'https://api.github.com/users/{USUARIO}/repos?type=owner&per_page=100&page={pagina}', token)
        repos += lote
        if len(lote) < 100:
            break
        pagina += 1
    linguagens = {}
    for r in repos:
        if r['fork'] or r['private'] or r['name'] in IGNORAR_REPOS:
            continue
        linguagens[r['name']] = _pedir(r['languages_url'], token)
    ano_atual = _calendario(token)
    criado = datetime.datetime.fromisoformat(usuario['created_at'].replace('Z', '+00:00'))
    historico, inicio = [], criado
    agora = datetime.datetime.now(datetime.timezone.utc)
    while inicio < agora:
        fim = min(inicio + datetime.timedelta(days=365), agora)
        historico.append(_calendario(token, inicio.isoformat(), fim.isoformat()))
        inicio = fim
    return processar(usuario, linguagens, ano_atual, historico)


def _dias(calendario):
    return [d for w in calendario['weeks'] for d in w['contributionDays']]


def processar(usuario, linguagens_por_repo, ano_atual, historico, hoje=None):
    soma = {}
    for langs in linguagens_por_repo.values():
        for nome, n in langs.items():
            if nome in IGNORAR_LINGUAGENS:
                continue
            soma[nome] = soma.get(nome, 0) + n
    por_dia = {}
    for cal in historico:
        for d in _dias(cal):
            por_dia[d['date']] = d['contributionCount']
    hoje = hoje or datetime.datetime.now(FUSO).date()
    datas = sorted(por_dia)
    maior = seq = 0
    anterior = None
    for data in datas:
        dia = datetime.date.fromisoformat(data)
        if por_dia[data] > 0:
            seq = seq + 1 if anterior and (dia - anterior).days == 1 and por_dia[anterior.isoformat()] > 0 else 1
            maior = max(maior, seq)
        anterior = dia
    atual = 0
    dia = hoje if por_dia.get(hoje.isoformat(), 0) > 0 else hoje - datetime.timedelta(days=1)
    while por_dia.get(dia.isoformat(), 0) > 0:
        atual += 1
        dia -= datetime.timedelta(days=1)
    semanas = [[{'data': d['date'], 'n': d['contributionCount'], 'nivel': NIVEIS.get(d['contributionLevel'], 0), 'dia': d['weekday']}
                for d in w['contributionDays']] for w in ano_atual['weeks']]
    return {
        'repos_publicos': usuario['public_repos'],
        'desde': int(usuario['created_at'][:4]),
        'linguagens': dict(sorted(soma.items(), key=lambda kv: -kv[1])),
        'semanas': semanas,
        'total_ano': ano_atual['totalContributions'],
        'total_geral': sum(por_dia.values()),
        'seq_atual': atual,
        'seq_maior': maior,
    }
