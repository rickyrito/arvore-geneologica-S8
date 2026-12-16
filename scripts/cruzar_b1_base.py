"""Cruzamento das pessoas confirmadas do B1 (1692–1705) com a base do blogue (`dados.js`).

Só lista candidatos, com a evidência a favor e contra de cada um; não funde nem liga nada
(ARCHITECTURE §3.1.4). Aplica as regras de ligação do CONTEXT §4: o nome próprio tem de coincidir,
datas incompatíveis bloqueiam, ninguém casa antes dos 12 anos nem depois de morto, irmãos não são
a mesma pessoa. A base só tem casamentos de 1624–1690 (pessoas vindas de fora e noivos de
Alfaiates) e a partir de 1730, por isso o cruzamento faz-se a três níveis:

  criança — criança batizada no B1 ↔ pessoa da base filha de um casal com os mesmos nomes;
  casal   — pais (batismo), nubentes (casamento) ou falecido e cônjuge (óbito) do B1 ↔ casal da base;
  pessoa  — falecido ou nubente do B1 ↔ pessoa da base com o mesmo nome casada até 1705.

O grau sai das regras abaixo, salvo quando há decisão explícita em DECISOES, com o motivo.
`--check` verifica se `dados/cruzamento_b1_base.csv` está atualizado sem o escrever.
"""
import argparse
import csv
import io
import json
import re
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / 'scripts'))
from gerar_assentos_s8 import normalizar  # noqa: E402

LIVRO = RAIZ / 'fontes/S8/transcricoes/B1-1692-1705.json'
SAIDA = RAIZ / 'dados/cruzamento_b1_base.csv'
NOME, SEXO, NASC, BAPT, OBITO, COD, FAMC, FAMS = range(8)
FONTES = 10
HUSB, WIFE, MARR, NOTA, CHIL = range(5)
PARTICULAS = {'de', 'da', 'do', 'dos', 'das', 'e'}
# Formas femininas e grafias de apelidos que valem como o mesmo apelido para procurar candidatos.
APELIDOS = {'lourenca': 'lourenco', 'mansa': 'manso', 'manca': 'manso', 'segura': 'seguro'}
GRAUS = ('provável', 'possível', 'fraco', 'rejeitado')
COLUNAS = ('grau', 'nivel', 'assentos_s8', 'pessoa_s8', 'data_s8', 'indices_base', 'pessoa_base', 'nucleo_base',
           'fontes_base', 'a_favor', 'contra', 'decisao')

# Decisões explícitas: (nível, chave S8, núcleo ou índice da base) -> (grau, motivo).
DECISOES = {
    ('casal', 'luis carrilho + ana goncalves', '5158'): (
        'provável',
        'Casamento de 01/05/1689 na lista de noivos do Soito e de Alfaiates; no B1 (1698) Luís Carrilho é natural da '
        'vila de Alfaiates, Ana Gonçalves deste lugar, e o filho é do primeiro matrimónio de ambos. Na base Ana é filha '
        'de Manuel Gonçalves e Isabel Gonçalves; no B1 (S8-B1-m0116-e-01, 1694) Luís Carrilho é testemunha do '
        'casamento de Maria Gonçalves, filha de pais com esses nomes. Por resolver na base: a pessoa 4162 junta este '
        'Luís Carrilho a um homónimo que casa em 1731 com Maria Dias.'),
    ('casal', 'jose marques + isabel manso', '5149'): (
        'provável',
        'Casamento de 16/01/1688 na lista de pessoas vindas de fora; no B1 (1695) José Marques é natural de S. Miguel, '
        'bispado de Coimbra. «Manca» e «Mansa» são grafias do mesmo apelido. Reserva: o B1 diz que o filho é do '
        'segundo matrimónio da parte dele, e a base não diz se José Marques era viúvo em 1688.'),
    ('casal', 'francisco garcia + catarina fernandes', '5143'): (
        'provável',
        'Casamento de 29/10/1683 na lista de pessoas vindas de fora; no B1 (1694) Francisco Garcia («Gracia») é '
        'natural da vila do Sabugal. Reserva: o B1 diz que o filho é do segundo matrimónio da parte dele, e a base '
        'não diz se Francisco Garcia era viúvo em 1683.'),
    ('casal', 'domingos carvalho + isabel nabais', '1511'): (
        'possível',
        'Só pela filha Maria Dias, que casa em 13/05/1731 com Luís Carrilho como filha de Domingos de Carvalho e '
        'Isabel Nabais. O núcleo da base (genealogia da família Carrilho) junta-lhe Estêvão Carrilho, que no '
        'casamento de 1749 é filho de Luís Carrilho e Maria Dias, e Luís Carrilho, que em 1757 é filho de Luís '
        'Carrilho e Isabel Nabais: mistura gerações.'),
    ('casal', 'francisco martins + maria nunes', '5502'): (
        'fraco',
        'Os filhos deste núcleo casam de 1752 a 1772; explicam-se melhor pelo casal homónimo que casa em 25/11/1731 '
        '(núcleo 5180: Francisco Martins, filho de Pedro Domingues e Ana Martins) do que pelo casal do B1, casado '
        'em 1699.'),
    ('casal', 'francisco lopes + maria martins', '5231'): (
        'fraco',
        'Francisco Lopes, que casa em 1734 como filho de Francisco Lopes e Maria Martins, pode ser filho deste casal; '
        'José (1752) e Maria (1766) são mais provavelmente filhos do casal homónimo que casa em 10/07/1734 '
        '(núcleo 5230), que a base junta a este.'),
    ('pessoa', 'S8-B1-m0079-e-02', '13776'): (
        'possível',
        'José Marques morre em 22/10/1697 e a mulher fica obrigada ao testamento; é o único José Marques adulto do B1, '
        'pai em 1695 com Isabel Manca (casal provável com o de 1688). O termo de óbito não nomeia a mulher.'),
    ('pessoa', 'S8-B1-m0089-e-01', '13797'): (
        'fraco',
        'O marido da falecida chama-se Manuel, como o da base (Manuel de Oliveira), mas o apelido dele está sob tinta '
        'no B1 (a leitura anterior dava Manuel Toucado). Maria Martins é dos nomes mais comuns do livro.'),
    ('pessoa', 'S8-B1-m0076-e-02', '4155'): (
        'rejeitado',
        'O núcleo 1506 é o casamento de 1689 de Luís Carrilho e Ana Gonçalves, lido da genealogia da família Carrilho '
        'com o marido reduzido a «Carrilho». Esta Ana Gonçalves morre em 1697 com filhos adultos, Francisco e Pedro '
        'Lopes; a mulher de Luís Carrilho batiza uma filha em 03/10/1698 (S8-B1-m0029-d-04).'),
    ('pessoa', 'S8-B1-m0076-e-02', '4159'): (
        'rejeitado',
        'O núcleo 1508 é o mesmo casamento de 1689, com o marido reduzido a «Alfaiates». Esta Ana Gonçalves morre em '
        '1697; a mulher de Luís Carrilho batiza uma filha em 03/10/1698 (S8-B1-m0029-d-04).'),
    ('pessoa', 'S8-B1-m0072-d-02', '13797'): (
        'rejeitado',
        'Morre viúva em 1696 e deixa por testamenteiro o filho Francisco. A Maria Martins da base casa em 1689, '
        'filha de João Martins e Domingas Gonçalves, sem viuvez anterior: um filho desse casamento teria no máximo '
        'seis anos.'),
    ('pessoa', 'S8-B1-m0076-e-03', '13735'): (
        'fraco',
        'O B1 diz «mulher de … Antunes»: o nome do marido não se lê, o apelido é Antunes. Na base casa em 1660 com '
        'Domingos Fernandes. Só seria a mesma com um segundo casamento que nenhum assento mostra.'),
    ('pessoa', 'S8-B1-m0098-d-04', '13729'): (
        'fraco',
        'No B1 a mulher é «… Lourença» e ele tinha domicílio em Castela, no bispado de Ciudad Rodrigo; na base casa '
        'em 1656 com Maria Josefa. Só o nome coincide.'),
    ('pessoa', 'S8-B1-m0084-d-02', '13763'): (
        'fraco',
        'No B1 a mulher é Leonor Martins, mãe de João Martins de Amaral, que casa em 1698 (S8-B1-m0121-e-02); na '
        'base Francisco Luís casa em 1683 com Lúcia Álvares. Para ser o mesmo, teria casado com Leonor depois de '
        'enviuvar de Lúcia, e João teria no máximo 14 anos ao casar.'),
    ('pessoa', 'S8-B1-m0089-e-01', '13730'): (
        'fraco',
        'Em 1700 é mulher de um Manuel (apelido sob tinta); na base casa em 1657 com Domingos Vaz. Só seria a mesma '
        'com um segundo casamento que nenhum assento mostra.'),
    ('pessoa', 'S8-B1-m0076-e-02', '13794'): (
        'rejeitado',
        'Esta Ana Gonçalves morre em 1697 com filhos adultos, Francisco e Pedro Lopes; a Ana Gonçalves mulher de Luís '
        'Carrilho batiza uma filha em 03/10/1698 (S8-B1-m0029-d-04).'),
}


def canon(nome):
    """Chave de comparação: grafias antigas (Catharina, Joseph, Anna, Izabel, Luiz), sem partículas."""
    n = re.sub(r'[^a-z ]', ' ', normalizar(nome or ''))
    n = n.replace('th', 't').replace('ph', 'f').replace('y', 'i').replace('nn', 'n').replace('ll', 'l')
    n = n.replace('z', 's')
    toks = [t for t in n.split() if t not in PARTICULAS]
    toks = [('jose' if t in ('josef', 'josefe') else t) for t in toks]
    return ' '.join([toks[0]] + [APELIDOS.get(t, t) for t in toks[1:]]) if toks else ''


def compara(a, b):
    """'igual', 'variante' (um nome contém o outro: alcunha ou apelido a mais) ou None."""
    if not a or not b:
        return None
    if a == b:
        return 'igual'
    ta, tb = a.split(), b.split()
    if ta[0] == tb[0] and min(len(ta), len(tb)) >= 2 and (set(ta) <= set(tb) or set(tb) <= set(ta)):
        return 'variante'
    return None


def dt(v):
    m = re.search(r'(\d{2})/(\d{2})/(\d{4})', v or '')
    if not m:
        return None
    try:
        return date(int(m[3]), int(m[2]), int(m[1]))
    except ValueError:      # data impossível na base (ex.: 31/04): não serve de evidência
        return None


def anos(a, b):
    return (b - a).days / 365.25


def fmt(x):
    return x.strftime('%d/%m/%Y')


def carregar_base():
    s = (RAIZ / 'dados.js').read_text(encoding='utf-8')
    return json.loads(s[s.index('{'):].strip().rstrip(';'))


def casamentos_base(p, F):
    """Casamentos da pessoa da base: [(data, fonte)], das fontes e dos núcleos em que é cônjuge."""
    out = {}
    for f in p[FONTES]:
        if f.startswith('Casamento') and dt(f):
            out[dt(f)] = f.split(' — ', 1)[-1].strip()
    for fi in p[FAMS]:
        if dt(F[fi][MARR]) and dt(F[fi][MARR]) not in out:
            out[dt(F[fi][MARR])] = f'núcleo {fi}'
    return sorted(out.items())


def pais_noivos():
    """Pais dos nubentes nos casamentos da base: (data, nome normalizado) -> (pai, mãe)."""
    out = {}
    with open(RAIZ / 'dados/casamentos.csv', encoding='utf-8') as fh:
        for r in csv.DictReader(fh):
            for q in ('noivo', 'noiva'):
                if r[f'pai_{q}'] or r[f'mae_{q}']:
                    out[(r['data'], canon(r[q]))] = (r[f'pai_{q}'], r[f'mae_{q}'])
    return out


CONJUGE = re.compile(r'(?:[Mm]ulher de|[Mm]arido de|o marido é|a mulher é|[Cc]asad[oa] com) '
                     r'([A-ZÁÉÍÓÚ][a-záéíóúâêôãõç]+(?: (?:de |da |do |dos )?[A-ZÁÉÍÓÚ][a-záéíóúâêôãõç]+)+)')
VIUVEZ = re.compile(r'vi[uú]v|casad[oa] que foi|casara antes|segunda vez|primeira vez', re.I)


def conjuge_obito(a):
    """Cônjuge nomeado na nota de um óbito de adulto (nome completo), ou None."""
    m = CONJUGE.search(a.get('nota') or '')
    return m[1] if m else None


def casais_b1(conf):
    casais = {}

    def casal(m, f, nomes):
        k = (canon(m), canon(f))
        return casais.setdefault(k, dict(nomes=nomes, filhos=[], casamento=[], obitos=[]))

    for a in conf:
        t = a.get('tipo', 'batismo')
        if t == 'batismo' and a.get('pai'):
            c = casal(a['pai'], a['mae'], (a['pai'], a['mae']))
            c['filhos'].append(dict(id=a['id'], nome=a['crianca']['nome'], sexo=a['crianca']['sexo'],
                                    data=dt(a.get('data_batismo') or a.get('data_santos_oleos'))))
        elif t == 'casamento':
            casal(a['noivo'], a['noiva'], (a['noivo'], a['noiva']))['casamento'].append(
                dict(id=a['id'], data=dt(a['data_casamento'])))
        elif t == 'obito':
            nm, cj = a['falecido']['nome'], conjuge_obito(a)
            if len(nm.split()) < 2 or not cj:
                continue
            m, f = (nm, cj) if a['falecido']['sexo'] == 'M' else (cj, nm)
            casal(m, f, (m, f))['obitos'].append(dict(id=a['id'], quem=nm,
                                                       data=dt(a.get('data_obito') or a.get('data_sepultura'))))
    return casais


def cruzar():
    b = carregar_base()
    P, F = b['p'], b['f']
    j = json.loads(LIVRO.read_text(encoding='utf-8'))
    conf = [a for a in j['assentos'] if a['estado'] == 'confirmado']
    pais = pais_noivos()

    casais_base = defaultdict(list)     # (próprio do marido, próprio da mulher) -> [(núcleo, marido, mulher)]
    for fi, f in enumerate(F):
        if f[HUSB] < 0 or f[WIFE] < 0:
            continue
        h, w = P[f[HUSB]], P[f[WIFE]]
        if h[SEXO] == 'F' or w[SEXO] == 'M' or canon(h[NOME]).split()[:1] in (['maria'], ['ana'], ['catarina'], ['isabel']):
            h, w = w, h                 # núcleos com os cônjuges trocados (ex.: 5125, 5126, 5142)
        ch, cw = canon(h[NOME]), canon(w[NOME])
        if ch and cw:
            casais_base[(ch.split()[0], cw.split()[0])].append((fi, ch, cw))
    por_nome = defaultdict(list)
    for i, p in enumerate(P):
        por_nome[canon(p[NOME])].append(i)

    linhas, omitidos = [], 0
    casais = casais_b1(conf)
    casal_eventos = {}                  # núcleo da base -> datas do B1 do casal que lhe corresponde
    for (cm, cf), c in sorted(casais.items()):
        datas = [x['data'] for k in ('filhos', 'casamento', 'obitos') for x in c[k]]
        ini, fim = min(datas), max(datas)
        # Janela para os casamentos dos filhos: depois do casamento do B1 (+12 anos) ou, sem ele, até 45 anos antes
        # do primeiro assento (filhos nascidos antes de 1692); até 60 anos depois do último assento.
        lo = (min(x['data'] for x in c['casamento']).year + 12) if c['casamento'] else ini.year - 45
        hi, epoca = fim.year + 60, fim.year + 70
        ids = [x['id'] for k in ('casamento', 'filhos', 'obitos') for x in c[k]]
        homon = defaultdict(list)
        for x in c['filhos']:
            homon[canon(x['nome'])].append(x['id'])
        desc = f'{c["nomes"][0]} e {c["nomes"][1]}'
        if c['filhos']:
            desc += ' (filhos no B1: ' + ', '.join(f'{x["nome"]} {x["data"].year}' for x in c['filhos']) + ')'
        nucleos = [(fi, compara(cm, bh), compara(cf, bw)) for fi, bh, bw in casais_base.get((cm.split()[0], cf.split()[0]), [])]
        nucleos = [(fi, ch, cw) for fi, ch, cw in nucleos if ch and cw and 'igual' in (ch, cw)]
        for fi, ch, cw in nucleos:
            f = F[fi]
            fav, con, duro, outra = [], [], False, []
            if ch == 'variante' or cw == 'variante':
                fav.append('nomes com variante (alcunha ou apelido a mais num dos lados)')
            marr = dt(f[MARR])
            if marr and marr.year > epoca:
                outra.append(marr.year)
            elif marr:
                if c['casamento'] and all(x['data'] != marr for x in c['casamento']):
                    con.append(f'o B1 regista o casamento deste casal em {fmt(c["casamento"][0]["data"])}; a base, '
                               f'em {fmt(marr)}: são casais diferentes com os mesmos nomes')
                    duro = True
                elif marr > ini:
                    con.append(f'casamento na base ({fmt(marr)}) depois do primeiro assento do B1 ({fmt(ini)})')
                    duro = True
                elif anos(marr, ini) > 45:
                    con.append(f'casamento na base ({fmt(marr)}) mais de 45 anos antes do B1')
                    duro = True
                else:
                    fav.append(f'casamento na base em {fmt(marr)}, antes do primeiro assento do B1 ({fmt(ini)})')
            dentro, fora, filhos_txt, criancas = [], [], [], []
            for ci in f[CHIL]:
                pc = P[ci]
                cas = casamentos_base(pc, F)
                filhos_txt.append(f'{pc[NOME]} [{ci}] ({", ".join(fmt(x[0]) for x in cas) or "sem casamento"})')
                for x in cas:
                    y = x[0].year
                    (dentro if lo <= y <= hi else outra if y > epoca else fora).append(y)
                for x in c['filhos']:
                    if canon(x['nome']).split()[0] != canon(pc[NOME]).split()[0]:
                        continue
                    if pc[SEXO] and x['sexo'] and pc[SEXO] != x['sexo']:
                        continue
                    evs = [e[0] for e in cas] + [dt(pc[k]) for k in (NASC, BAPT, OBITO) if dt(pc[k])]
                    if not evs or min(evs).year > x['data'].year + 70:
                        omitidos += 1   # homónimo de outra época: nem chega a ser candidato
                        continue
                    bons, maus, idades = [], [], []
                    for dc, fonte in cas:
                        idade = anos(x['data'], dc)
                        if 12 <= idade <= 70:
                            bons.append(f'casa em {fmt(dc)} com {idade:.0f} anos ({fonte})')
                            idades.append(idade)
                        else:
                            maus.append(f'o casamento de {fmt(dc)} ({fonte}) é impossível para quem foi batizado em '
                                        f'{fmt(x["data"])}: a base junta-lhe um homónimo de outra época')
                    for rot, k in (('nascimento', NASC), ('batismo', BAPT)):
                        if dt(pc[k]) and abs((dt(pc[k]) - x['data']).days) > 31:
                            maus.append(f'{rot} na base ({pc[k]}) longe do batismo do B1')
                            bons = []
                    if dt(pc[OBITO]) and dt(pc[OBITO]) < x['data']:
                        maus.append(f'óbito na base ({pc[OBITO]}) antes do batismo do B1')
                        bons = []
                    irm = [i for i in homon[canon(x['nome'])] if i != x['id']]
                    if irm:
                        maus.append(f'irmão(ã) homónimo(a) no B1 ({", ".join(irm)}): não se escolhe entre eles')
                    idade_min = min(idades) if bons else 0
                    if idade_min > 45:
                        maus.append(f'idade alta ao casar ({idade_min:.0f} anos)')
                    if bons and not irm:
                        maus.append('o B1 só cobre 1692–1705: um irmão homónimo nascido depois, por morte deste, '
                                    'também podia ser o noivo')
                    grau = ('rejeitado' if not bons else 'fraco' if irm or idade_min > 45 else 'possível')
                    criancas.append(dict(
                        nivel='criança', assentos_s8=x['id'], chave=x['id'], ref=str(ci),
                        pessoa_s8=f'{x["nome"]}, de {c["nomes"][0]} e {c["nomes"][1]}', data_s8=fmt(x['data']),
                        indices_base=str(ci), pessoa_base=pc[NOME], nucleo_base=str(fi),
                        fontes_base='; '.join(pc[FONTES][:4]),
                        a_favor='; '.join(['mesmo nome próprio e sexo; pais com os mesmos nomes'] + bons),
                        contra='; '.join(maus), grau=grau))
            if not dentro and not fora and not fav[1 if fav and fav[0].startswith('nomes') else 0:] and not con and not criancas:
                omitidos += 1           # sem datas comparáveis na base, ou só de outras épocas
                continue
            linhas.extend(criancas)
            casal_eventos.setdefault(fi, []).extend(datas)
            if dentro:
                fav.append(f'filhos na base a casar em {min(dentro)}–{max(dentro)}, compatível com o casal do B1 '
                           f'({ini.year}–{fim.year})')
            if fora:
                con.append(f'filhos na base a casar em {", ".join(map(str, sorted(set(fora))))}, fora do possível '
                           f'para este casal ({lo}–{hi})')
            if outra:
                con.append(f'o núcleo da base junta-lhe um casal homónimo de outra época (datas de '
                           f'{", ".join(map(str, sorted(set(outra))))})')
            if dentro and max(dentro) - min(dentro) > 35:
                con.append(f'casamentos dos filhos espalhados por {max(dentro) - min(dentro)} anos: '
                           'pode juntar mais de um casal homónimo')
            bom_marr = any(x.startswith('casamento na base em') for x in fav)
            if duro and not dentro:
                grau = 'rejeitado'
            elif duro:
                grau = 'fraco'
            elif bom_marr or (dentro and not fora and max(dentro) - min(dentro) <= 35):
                grau = 'possível'
            elif dentro:
                grau = 'fraco'
            else:
                grau = 'rejeitado'
            linhas.append(dict(
                nivel='casal', assentos_s8=', '.join(ids), chave=f'{cm} + {cf}', ref=str(fi), pessoa_s8=desc,
                data_s8=fmt(ini) if ini == fim else f'{fmt(ini)}–{fmt(fim)}',
                indices_base=f'{f[HUSB]}, {f[WIFE]}', pessoa_base=f'{P[f[HUSB]][NOME]} e {P[f[WIFE]][NOME]}',
                nucleo_base=str(fi), fontes_base='filhos: ' + '; '.join(filhos_txt) if filhos_txt else
                '; '.join(P[f[HUSB]][FONTES][:2]), a_favor='; '.join(fav), contra='; '.join(con), grau=grau))

    # Um casal do B1 com mais de um núcleo plausível na base: a escolha fica por fazer.
    por_casal = defaultdict(list)
    for x in linhas:
        if x['nivel'] == 'casal' and x['grau'] != 'rejeitado':
            por_casal[x['chave']].append(x)
    for xs in por_casal.values():
        for x in xs:
            outros = [y['nucleo_base'] for y in xs if y is not x]
            if outros:
                x['contra'] = '; '.join(filter(None, [x['contra'], 'outro(s) núcleo(s) da base com nomes compatíveis: '
                                                      + ', '.join(outros)]))
            if len(outros) >= 2 and x['grau'] == 'possível':
                x['grau'] = 'fraco'     # três ou mais casais homónimos plausíveis: nomes demasiado comuns

    # Pessoas: falecidos e nubentes do B1 ↔ pessoas da base com o mesmo nome e casamento até 1705.
    for a in conf:
        t = a.get('tipo', 'batismo')
        if t == 'obito':
            gente = [(a['falecido']['nome'], dt(a.get('data_obito') or a.get('data_sepultura')), 'falecido',
                      conjuge_obito(a))]
        elif t == 'casamento':
            gente = [(a['noivo'], dt(a['data_casamento']), 'noivo', a['noiva']),
                     (a['noiva'], dt(a['data_casamento']), 'noiva', a['noivo'])]
        else:
            continue
        texto = canon(re.sub(r'[\[\]]', '', a['excerto']))
        viuvez = bool(VIUVEZ.search(a['excerto'] + ' ' + (a.get('nota') or '')))
        for nm, d0, papel, cj in gente:
            if len(nm.split()) < 2:
                continue
            for i in por_nome.get(canon(nm), []):
                p = P[i]
                cas = casamentos_base(p, F)
                if not cas or cas[0][0].year > 1705:
                    continue
                fav, con, duro = [], [], False
                for dc, fonte in cas:
                    if dc.year > 1705:
                        if papel == 'falecido' and dc > d0:
                            con.append(f'casamento em {fmt(dc)} ({fonte}), depois do óbito: a base junta-lhe um '
                                       'homónimo de outra época')
                        continue
                    if papel == 'falecido' and dc > d0:
                        con.append(f'casa em {fmt(dc)}, depois do óbito do B1')
                        duro = True
                    elif anos(dc, d0) > 60:
                        con.append(f'casou em {fmt(dc)} ({fonte}), {anos(dc, d0):.0f} anos antes')
                        duro = True
                    else:
                        fav.append(f'casou em {fmt(dc)} ({fonte})')
                    pn = pais.get((fmt(dc), canon(nm)))
                    if papel != 'falecido' and pn and pn[0]:
                        if canon(pn[0]) and canon(pn[0]) not in texto:
                            con.append(f'na base é filho(a) de {pn[0]} e {pn[1]}; o termo do B1 nomeia outros pais')
                            duro = True
                conj = [P[F[fi][HUSB] if F[fi][WIFE] == i else F[fi][WIFE]][NOME] for fi in p[FAMS]
                        if dt(F[fi][MARR]) and dt(F[fi][MARR]).year <= 1705]
                if cj and conj:
                    if any(compara(canon(cj), canon(x)) for x in conj):
                        fav.append(f'cônjuge com o mesmo nome ({cj})')
                    else:
                        con.append(f'cônjuge no B1: {cj}; na base: {", ".join(conj)}')
                        if papel != 'falecido' and not viuvez:
                            duro = True
                elif conj:
                    fav.append(f'cônjuge na base: {", ".join(conj)} (o B1 não o nomeia)')
                if papel != 'falecido' and not viuvez and cas[0][0] < d0 and not any('o B1 nomeia' in x for x in con):
                    con.append('o termo do B1 não indica viuvez; na base já tinha casado antes')
                    duro = True
                if papel == 'falecido':
                    for fi in p[FAMS]:
                        depois = [x for x in casal_eventos.get(fi, []) if x > d0]
                        if depois:
                            con.append(f'o casal da base (núcleo {fi}) aparece no B1 em {fmt(min(depois))}, depois '
                                       'deste óbito')
                            duro = True
                linhas.append(dict(
                    nivel='pessoa', assentos_s8=a['id'], chave=a['id'], ref=str(i), pessoa_s8=f'{nm} ({papel})',
                    data_s8=fmt(d0), indices_base=str(i), pessoa_base=p[NOME],
                    nucleo_base=', '.join(map(str, p[FAMS])), fontes_base='; '.join(p[FONTES][:3]),
                    a_favor='; '.join(fav), contra='; '.join(con),
                    grau='rejeitado' if duro else ('possível' if cj and not con else 'fraco')))

    for x in linhas:
        dec = DECISOES.get((x['nivel'], x['chave'], x['ref']))
        x['decisao'] = dec[1] if dec else ''
        if dec:
            x['grau'] = dec[0]
    ordem_nivel = {'criança': 0, 'casal': 1, 'pessoa': 2}
    linhas.sort(key=lambda x: (GRAUS.index(x['grau']), ordem_nivel[x['nivel']],
                               dt(x['data_s8']), x['assentos_s8'], x['indices_base']))
    usadas = {(x['nivel'], x['chave'], x['ref']) for x in linhas}
    sobra = set(DECISOES) - usadas
    if sobra:
        raise SystemExit(f'Decisões sem candidato correspondente: {sorted(sobra)}')
    return linhas, omitidos


def csv_texto(linhas):
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=COLUNAS, extrasaction='ignore', lineterminator='\n')
    w.writeheader()
    w.writerows(linhas)
    return out.getvalue()


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--check', action='store_true', help='verifica sem escrever')
    args = ap.parse_args()
    linhas, omitidos = cruzar()
    texto = csv_texto(linhas)
    if args.check:
        if not SAIDA.exists() or SAIDA.read_text(encoding='utf-8') != texto:
            raise SystemExit(f'{SAIDA.relative_to(RAIZ)} desatualizado: correr scripts/cruzar_b1_base.py')
        print('Cruzamento do B1 coerente.')
        return
    SAIDA.write_text(texto, encoding='utf-8')
    for nv in ('criança', 'casal', 'pessoa'):
        xs = [x for x in linhas if x['nivel'] == nv]
        print(f'{nv}: {len(xs)} candidatos —', ', '.join(f'{g} {sum(x["grau"] == g for x in xs)}' for g in GRAUS))
    print(f'omitidas {omitidos} coincidências só de nome sem datas comparáveis na base (ou só de outras épocas)')


if __name__ == '__main__':
    main()
