"""Cruzamento de todas as pessoas confirmadas do S8 (1692–1911) com a base do blogue (`dados.js`).

Só lista candidatos, com a evidência; não funde nem liga nada (ARCHITECTURE §3.1.4 e §3.1.17). Três passos:

  1. assento — o mesmo casamento, óbito ou batismo nos dois lados: a mesma data e nomes compatíveis;
  2. casal   — pais de um batismo do S8 ↔ núcleo da base com os mesmos nomes e cronologia possível;
  3. criança — criança batizada no S8 ↔ filho(a) com o mesmo nome próprio num núcleo aceite no passo 2.

`--check` verifica se `dados/cruzamento_s8_base.csv` está atualizado sem o escrever.
"""
import argparse
import csv
import io
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / 'scripts'))
from cruzar_b1_base import canon as canon_b1  # noqa: E402
from cruzar_b1_base import (NOME, SEXO, NASC, BAPT, OBITO, FAMC, FAMS, FONTES, HUSB, WIFE, MARR, CHIL,  # noqa: E402
                            anos, carregar_base, casamentos_base, compara, dt, fmt)

SAIDA = RAIZ / 'dados/cruzamento_s8_base.csv'
GRAUS = ('mesmo assento', 'provável', 'possível', 'fraco')
COLUNAS = ('grau', 'nivel', 'assentos_s8', 'papel_s8', 'pessoa_s8', 'data_s8', 'indices_base', 'pessoa_base',
           'nucleo_base', 'a_favor', 'contra')


def canon(nome):
    """A chave do cruzamento do B1, com «Helena» e «Elena» iguais."""
    return ' '.join('elena' if t == 'helena' else t for t in canon_b1(nome).split())


def proprio(c):
    return c.split()[0] if c else ''


def nomes(a, b):
    """'igual', 'variante', 'apelido' (nome próprio e um apelido em comum), 'próprio' (só o nome próprio) ou None."""
    if not a or not b or proprio(a) != proprio(b):
        return None
    return compara(a, b) or ('apelido' if set(a.split()[1:]) & set(b.split()[1:]) else 'próprio')


def carregar_s8():
    out = []
    for f in sorted((RAIZ / 'fontes/S8/transcricoes').glob('*.json')):
        for a in json.loads(f.read_text(encoding='utf-8'))['assentos']:
            if a['estado'] == 'confirmado':
                out.append(a)
    return out


def grau_assento(rs):
    """Grau de um assento com a mesma data, pelas comparações dos nomes que os dois lados têm."""
    if all(r in ('igual', 'variante') for r in rs):
        return 'mesmo assento'
    if all(r in ('igual', 'variante', 'apelido') for r in rs) or (len(rs) > 1 and 'igual' in rs and None not in rs):
        return 'provável'
    return 'possível'


def cruzar():
    b = carregar_base()
    P, F = b['p'], b['f']
    C = [canon(p[NOME]) for p in P]
    linhas = []

    def junta(grau, nivel, ids, papel, pessoa, data, idx, nucleo, fav, con=()):
        idx = [i for i in idx if i >= 0]
        linhas.append(dict(grau=grau, nivel=nivel, assentos_s8=ids, papel_s8=papel, pessoa_s8=pessoa, data_s8=data,
                           indices_base=', '.join(map(str, idx)), pessoa_base=' e '.join(P[i][NOME] for i in idx),
                           nucleo_base=nucleo, a_favor='; '.join(fav), contra='; '.join(con)))

    def pais_base(i):
        fi = P[i][FAMC]
        if fi < 0:
            return '', ''
        h, w = F[fi][HUSB], F[fi][WIFE]
        fem = {'maria', 'ana', 'isabel', 'luisa', 'catarina', 'leonor', 'rita', 'rosa', 'mariana', 'francisca'}
        if (h >= 0 and (P[h][SEXO] == 'F' or proprio(C[h]) in fem)) or (w >= 0 and P[w][SEXO] == 'M'):
            h, w = w, h                 # núcleos com os cônjuges trocados
        return tuple(C[i] if i >= 0 else '' for i in (h, w))

    fam_data, fam_nomes = defaultdict(set), defaultdict(list)
    for fi, f in enumerate(F):
        if f[HUSB] < 0 or f[WIFE] < 0:
            continue
        if dt(f[MARR]):
            fam_data[dt(f[MARR])].add(fi)
        for h, w in ((f[HUSB], f[WIFE]), (f[WIFE], f[HUSB])):
            if P[h][SEXO] != 'F' and P[w][SEXO] != 'M':
                fam_nomes[proprio(C[h]), proprio(C[w])].append((fi, h, w))
    obitos, nascidos = defaultdict(list), defaultdict(list)
    for i, p in enumerate(P):
        if dt(p[OBITO]):
            obitos[dt(p[OBITO])].append(i)
        for k in (NASC, BAPT):
            if dt(p[k]):
                nascidos[dt(p[k])].append((i, k))

    s8 = carregar_s8()
    ligados = set()                                 # (id do assento, papel) já ligado no passo 1
    ancora = defaultdict(set)                       # núcleo da base -> ids dos casamentos S8 iguais
    # 1. O mesmo assento nos dois lados
    for a in s8:
        t = a.get('tipo', 'batismo')
        if t == 'casamento':
            d = dt(a['data_casamento'])
            m, w = canon(a['noivo']), canon(a['noiva'])
            for fi in sorted(fam_data.get(d, ())):
                f = F[fi]
                melhor = None
                for x, y in ((f[HUSB], f[WIFE]), (f[WIFE], f[HUSB])):
                    r = (nomes(m, C[x]), nomes(w, C[y]))
                    if None not in r:
                        melhor = (x, y, r)
                        break
                if not melhor:
                    continue
                x, y, r = melhor
                fav, con, extra = [f'casamento na mesma data ({fmt(d)})'], [], 0
                for q, i in (('noivo', x), ('noiva', y)):
                    for lado, pb in zip(('pai', 'mae'), pais_base(i)):
                        ps = canon(a.get(f'{lado}_{q}'))
                        if ps and pb:
                            if nomes(ps, pb):
                                extra += 1
                            else:
                                con.append(f'{lado.replace("mae", "mãe")} d{"o" if q == "noivo" else "a"} {q}: S8 '
                                           f'{a[f"{lado}_{q}"]}, base {pb}')
                if extra:
                    fav.append(f'{extra} progenitor(es) com nome compatível')
                g = grau_assento(r)
                if g != 'mesmo assento' and extra >= 2 and not con:
                    g = 'mesmo assento'
                if 'próprio' in r:
                    con.append('apelido diferente num dos nubentes')
                junta(g, 'assento', a['id'], 'noivos', f"{a['noivo']} e {a['noiva']}", fmt(d), (x, y), fi, fav, con)
                if g in GRAUS[:2]:
                    ligados.add(a['id'])
                    ancora[fi].add(a['id'])
        elif t == 'obito':
            d = dt(a.get('data_obito') or a.get('data_sepultura'))
            c = canon(a['falecido']['nome'])
            for i in obitos.get(d, ()):
                r = nomes(c, C[i])
                if not r or (P[i][SEXO] and a['falecido'].get('sexo') and P[i][SEXO] != a['falecido']['sexo']):
                    continue
                so_nome = len(c.split()) < 2 or len(C[i].split()) < 2
                g = 'provável' if so_nome else grau_assento((r,))
                junta(g, 'assento', a['id'], 'falecido', a['falecido']['nome'], fmt(d), (i,), '',
                      [f'óbito na mesma data ({fmt(d)})'], ['só o nome próprio de um dos lados'] if so_nome else
                      ['apelido diferente'] if r == 'próprio' else [])
                if g in GRAUS[:2]:
                    ligados.add(a['id'])
        else:
            c = proprio(canon(a['crianca']['nome']))
            vistos = set()
            for campo in ('data_batismo', 'data_santos_oleos', 'data_nascimento'):
                d = dt(a.get(campo))
                for i, k in nascidos.get(d, ()) if d else ():
                    if i in vistos or proprio(C[i]) != c or (P[i][SEXO] and P[i][SEXO] != a['crianca']['sexo']):
                        continue
                    vistos.add(i)
                    ps, pb = (canon(a.get('pai')), canon(a.get('mae'))), pais_base(i)
                    r = [nomes(x, y) for x, y in zip(ps, pb) if x and y]
                    fav = [f'mesmo nome próprio e a mesma data ({fmt(d)}: {campo[5:].replace("_", " ")} no S8, '
                           f'{"nascimento" if k == NASC else "batismo"} na base)']
                    if r and None not in r and set(r) != {'próprio'}:
                        g = 'mesmo assento'
                        fav.append('pais com nomes compatíveis')
                        con = []
                    elif r and None not in r:
                        g, con = 'possível', ['pais só com o nome próprio igual']
                    elif r and any(r):
                        g = 'possível' if set(r) <= {None, 'próprio'} else 'provável'
                        con = ['um dos pais tem outro nome próprio na base']
                    elif r:
                        g, con = 'fraco', [f'outros pais: S8 {a.get("pai")} e {a.get("mae")}']
                    else:
                        g, con = 'possível', ['a base não dá os pais']
                    junta(g, 'assento', a['id'], 'criança', f"{a['crianca']['nome']}, de {a.get('pai') or '—'} e {a.get('mae') or '—'}", fmt(d), (i,),
                          P[i][FAMC] if P[i][FAMC] >= 0 else '', fav, con)
                    if g in GRAUS[:2]:
                        ligados.add(a['id'])
                        ancora[P[i][FAMC]].add(a['id'])

    # 2. Pais dos batismos ↔ núcleos da base
    casais, cas_s8 = defaultdict(list), defaultdict(list)
    for a in s8:
        t = a.get('tipo', 'batismo')
        if t == 'batismo' and a.get('pai') and a.get('mae'):
            casais[canon(a['pai']), canon(a['mae'])].append((dt(a.get('data_batismo') or a.get('data_santos_oleos')), a))
        elif t == 'casamento':
            cas_s8[canon(a['noivo']), canon(a['noiva'])].append(dt(a['data_casamento']))
    por_batismo = defaultdict(list)                 # id do batismo -> [(núcleo, ...)]
    for (cm, cw), bs in casais.items():
        for fi, h, w in fam_nomes.get((proprio(cm), proprio(cw)), ()):
            r = (compara(cm, C[h]), compara(cw, C[w]))
            if None in r or 'igual' not in r:
                continue
            marr = dt(F[fi][MARR])
            irmaos = [dt(P[i][k]) for i in F[fi][CHIL] for k in (BAPT, NASC) if dt(P[i][k])]
            boda = [x[0] for i in F[fi][CHIL] for x in casamentos_base(P[i], F)]
            for d, a in bs:
                if marr and not 0 <= anos(marr, d) <= 32:
                    continue
                if any(dt(P[x][OBITO]) and dt(P[x][OBITO]) < d and (x == w or anos(dt(P[x][OBITO]), d) > 0.8)
                       for x in (h, w)):
                    continue
                perto = [x for x in irmaos if abs(anos(x, d)) <= 25] or [x for x in boda if 14 <= anos(d, x) <= 60]
                if not marr and not perto:
                    continue
                por_batismo[a['id']].append((fi, h, w, r, marr, bool(perto)))
    texto = {a['id']: canon(a.get('excerto', '') + ' ' + (a.get('nota') or '')) for a in s8}
    aceites, grupos = {}, defaultdict(list)
    for (cm, cw), bs in casais.items():
        for d, a in bs:
            cs = por_batismo.get(a['id'], [])
            if not cs:
                continue
            for fi, h, w, r, marr, perto in cs:
                avos = [x for i in (h, w) for x in pais_base(i) if len(x.split()) > 1]
                n_avos = sum(x in texto[a['id']] for x in avos)
                bodas = {x for x in cas_s8.get((cm, cw), ()) if 0 <= anos(x, d) <= 32}
                homon = len(bodas | ({marr} if marr else set())) > 1
                if a['id'] in ancora.get(fi, ()):
                    g = 'provável'
                elif n_avos >= 2 or (len(cs) == 1 and not homon and marr and (n_avos or r == ('igual', 'igual'))):
                    g = 'provável'
                elif len(cs) <= 2 and not homon:
                    g = 'possível'
                else:
                    g = 'fraco'
                grupos[g, fi, h, w, cm, cw].append((d, a, marr, n_avos, homon, len(cs), perto, r))
                if g != 'fraco':
                    aceites.setdefault(a['id'], []).append((fi, g))
    for (g, fi, h, w, cm, cw), xs in grupos.items():
        xs.sort(key=lambda x: (x[0], x[1]['id']))
        d0, a0, marr, _, _, _, _, r = xs[0]
        fav, con = [], []
        if marr:
            fav.append(f'casamento na base em {fmt(marr)}, antes dos batismos')
        if any(x[6] for x in xs):
            fav.append('filhos na base em datas compatíveis')
        n = max(x[3] for x in xs)
        if n:
            fav.append(f'{n} avô(s) da base nomeado(s) no batismo')
        if 'variante' in r:
            fav.append('nomes com variante (alcunha ou apelido a mais num dos lados)')
        if any(x[4] for x in xs):
            con.append('há mais de um casamento de homónimos na época')
        if any(x[5] > 1 for x in xs):
            con.append('mais de um núcleo da base com nomes compatíveis')
        junta(g, 'casal', ', '.join(x[1]['id'] for x in xs), 'pais', f"{a0['pai']} e {a0['mae']} (filhos: " + ', '.join(
            f"{x[1]['crianca']['nome']} {x[0].year}" for x in xs) + ')', fmt(d0) if d0 == xs[-1][0] else
            f'{fmt(d0)}–{fmt(xs[-1][0])}', (h, w), fi, fav, con)

    # 3. Crianças ↔ filhos dos núcleos aceites
    por_id = {a['id']: a for a in s8}
    homonimos = Counter()
    for i, fs in aceites.items():
        for fi, _ in fs:
            c = canon(por_id[i]['crianca']['nome'])
            homonimos[fi, proprio(c)] += 1
            homonimos[fi, 'todo', c] += 1
    for i, fs in sorted(aceites.items()):
        if i in ligados:
            continue
        a = por_id[i]
        d, c = dt(a.get('data_batismo') or a.get('data_santos_oleos')), proprio(canon(a['crianca']['nome']))
        for fi, g0 in fs:
            irm = [x for x in F[fi][CHIL] if proprio(C[x]) == c]
            for x in irm:
                p = P[x]
                if p[SEXO] and p[SEXO] != a['crianca']['sexo']:
                    continue
                if any(dt(p[k]) and abs((dt(p[k]) - d).days) > 60 for k in (NASC, BAPT)) or \
                        (dt(p[OBITO]) and not 0 <= anos(d, dt(p[OBITO])) <= 105):
                    continue
                cas = casamentos_base(p, F)
                if any(not 12 <= anos(d, y[0]) <= 75 for y in cas):
                    continue
                fav = [f'mesmo nome próprio, filho(a) do mesmo casal ({g0})']
                con = []
                fav += [f'casa em {fmt(y[0])} com {anos(d, y[0]):.0f} anos' for y in cas]
                if dt(p[OBITO]):
                    fav.append(f'morre em {p[OBITO]} com {anos(d, dt(p[OBITO])):.0f} anos')
                ct = canon(a['crianca']['nome'])
                dois = len(ct.split()) > 1 and C[x].startswith(ct) and homonimos[fi, 'todo', ct] == 1 and \
                    sum(C[y].startswith(ct) for y in irm) == 1
                if dois:
                    fav[0] = 'mesmos nomes próprios (' + a['crianca']['nome'] + f'), filho(a) do mesmo casal ({g0})'
                elif homonimos[fi, c] > 1 or len(irm) > 1:
                    con.append('irmãos homónimos: não se escolhe entre eles')
                apel = set((canon(a['pai']) + ' ' + canon(a['mae'])).split())
                if not dois and len(C[x].split()) > 1 and not set(C[x].split()[1:]) & (apel | set(ct.split())):
                    con.append('o resto do nome não é o segundo nome próprio nem um apelido dos pais')
                if not cas and not dt(p[OBITO]):
                    con.append('sem datas na base para confirmar')
                junta('fraco' if len(con) >= 2 else 'possível' if con or g0 != 'provável' or len(fs) > 1 else 'provável',
                      'criança', i, 'criança', f"{a['crianca']['nome']}, de {a['pai']} e {a['mae']}", fmt(d), (x,), fi,
                      fav, con)
    ordem = {'assento': 0, 'casal': 1, 'criança': 2}
    linhas.sort(key=lambda x: (GRAUS.index(x['grau']), ordem[x['nivel']], dt(x['data_s8']), x['assentos_s8'],
                               x['indices_base'], str(x['nucleo_base'])))
    return linhas, s8


def resumo(linhas, s8):
    print(f'{len(s8)} assentos confirmados do S8; {len(linhas)} linhas')
    for nv in ('assento', 'casal', 'criança'):
        xs = [x for x in linhas if x['nivel'] == nv]
        print(f'  {nv}: {len(xs)} —', ', '.join(f'{g} {sum(x["grau"] == g for x in xs)}' for g in GRAUS))
    idx = {i for x in linhas if x['grau'] in GRAUS[:2] for i in x['indices_base'].split(', ')}
    print(f'  pessoas da base com ligação segura (mesmo assento ou provável): {len(idx)}')
    tipo = {a['id']: a.get('tipo', 'batismo') for a in s8}
    for t in ('batismo', 'casamento', 'obito'):
        princ = [x for x in linhas if x['nivel'] != 'casal' and tipo[x['assentos_s8']] == t]
        ids = {x['assentos_s8'] for x in princ if x['grau'] in GRAUS[:2]}
        pos = {x['assentos_s8'] for x in princ if x['grau'] == 'possível'} - ids
        tot = sum(v == t for v in tipo.values())
        print(f'  {t}: {tot} assentos; {len(ids)} já na base (mesmo assento ou provável), {len(pos)} possíveis, '
              f'{tot - len(ids) - len(pos)} sem correspondência')


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--check', action='store_true', help='verifica sem escrever')
    args = ap.parse_args()
    linhas, s8 = cruzar()
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=COLUNAS, lineterminator='\n')
    w.writeheader()
    w.writerows(linhas)
    if args.check:
        if not SAIDA.exists() or SAIDA.read_text(encoding='utf-8') != out.getvalue():
            raise SystemExit(f'{SAIDA.relative_to(RAIZ)} desatualizado: correr scripts/cruzar_s8_base.py')
        print('Cruzamento do S8 coerente.')
        return
    SAIDA.write_text(out.getvalue(), encoding='utf-8')
    resumo(linhas, s8)


if __name__ == '__main__':
    main()
