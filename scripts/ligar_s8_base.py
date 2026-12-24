"""Liga à árvore os assentos do S8 que a base também transcreve (grau «mesmo assento» do cruzamento).

Liga acontecimentos, não pessoas: o mesmo casamento, batismo ou óbito nos dois lados. As fichas da base e do
S8 continuam separadas e `dados.js` não muda (ARCHITECTURE §3.1.19). Escreve:

  dados/ligacoes_s8_base.csv — todas as correspondências do grau, com o estado `ligado` ou `por rever` e o motivo;
  ligacoes_s8.js             — só as ligadas, para a página.

`--check` verifica se os dois ficheiros estão atualizados sem os escrever.
"""
import argparse
import csv
import difflib
import io
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / 'scripts'))
from cruzar_s8_base import (NOME, NASC, BAPT, OBITO, FAMC, anos, canon, carregar_base, casamentos_base,  # noqa: E402
                            cruzar, dt, proprio)

SAIDA_CSV = RAIZ / 'dados/ligacoes_s8_base.csv'
SAIDA_JS = RAIZ / 'ligacoes_s8.js'
COLUNAS = ('estado', 'assento_s8', 'acontecimento', 'data', 'pessoa_s8', 'indices_base', 'pessoa_base',
           'nucleo_base', 'observacao')
ACONTECIMENTO = {'noivos': 'casamento', 'criança': 'batismo', 'falecido': 'óbito'}
IDADE_TOLERANCIA = 10       # anos: os termos de óbito arredondam a idade
IDADE_CASAR = 11


def pais_da_base(i, P, F):
    """Nomes dos pais na base; um campo pode trazer os dois («Maria Rosa e José Antunes»)."""
    fi = P[i][FAMC]
    if fi < 0:
        return []
    return [canon(n) for x in F[fi][:2] if x >= 0 for n in re.split(r'\s+e\s*(?:de\s+)?(?=[A-ZÁÉÍÓÚÂÊÔ])', P[x][NOME])
            if canon(n)]


def outros_pais(pais_s8, pais_base):
    """Verdadeiro quando os dois lados dão pais e nenhum tem o mesmo nome próprio, tolerando a grafia."""
    pais_s8 = [canon(x) for x in pais_s8 if x]
    if not pais_s8 or not pais_base:
        return False
    return not any(difflib.SequenceMatcher(None, proprio(a), proprio(b)).ratio() >= .75
                   for a in pais_s8 for b in pais_base)


def idade_no_termo(excerto):
    m = re.search(r'\b(\d+) (anos?|m[eê]s(?:es)?|dias?)\b', excerto)
    return None if not m else int(m[1]) if m[2].startswith('ano') else 0


def contradicao_obito(a, p, casamentos):
    """Motivo por que o termo de óbito não pode ser o da pessoa da base, ou ''."""
    morte = dt(a.get('data_obito') or a.get('data_sepultura'))
    idade = idade_no_termo(a.get('excerto', ''))
    nasc = dt(p[NASC]) or dt(p[BAPT])
    if idade is not None and nasc and abs(anos(nasc, morte) - idade) > IDADE_TOLERANCIA:
        return f'o termo dá {idade} anos ao falecido e a base fá-lo nascer em {nasc.year}'
    desde = [anos(d, morte) for d in casamentos]
    if desde and all(x < 0 for x in desde):
        return 'na base só tem casamentos posteriores a este óbito'
    if desde and idade is not None and all(x < 0 or idade - x < IDADE_CASAR for x in desde):
        return f'o termo dá {idade} anos ao falecido, idade que não permite nenhum dos casamentos da base'
    return ''


def datas_iguais(a, p):
    """Quantas datas do mesmo tipo coincidem entre o batismo do S8 e a pessoa da base."""
    return (bool(p[BAPT]) and p[BAPT] in (a.get('data_batismo'), a.get('data_santos_oleos'))) + \
           (bool(p[NASC]) and p[NASC] == a.get('data_nascimento'))


def ligar(linhas, s8, P, F):
    por_id = {a['id']: a for a in s8}
    mesmas = [x for x in linhas if x['grau'] == 'mesmo assento']
    batismos = defaultdict(list)
    for x in mesmas:
        if x['papel_s8'] == 'criança':
            batismos[x['indices_base']].append(datas_iguais(por_id[x['assentos_s8']], P[int(x['indices_base'])]))
    fichas = Counter(x['assentos_s8'] for x in mesmas)
    out = []
    for x in mesmas:
        a, idx = por_id[x['assentos_s8']], [int(i) for i in x['indices_base'].split(', ')]
        motivo, obs, divergem = '', [], []
        if x['papel_s8'] == 'noivos':
            divergem = [q for q, i in zip(('noivo', 'noiva'), idx)
                        if outros_pais((a.get('pai_' + q), a.get('mae_' + q)), pais_da_base(i, P, F))]
            obs += [f'a base dá outros pais {"ao noivo" if q == "noivo" else "à noiva"}' for q in divergem]
        elif x['papel_s8'] == 'falecido':
            motivo = contradicao_obito(a, P[idx[0]], [c[0] for c in casamentos_base(P[idx[0]], F)])
        else:
            pontos = batismos[x['indices_base']]
            meu = datas_iguais(a, P[idx[0]])
            if len(pontos) > 1 and (meu < max(pontos) or pontos.count(meu) > 1):
                motivo = 'a mesma pessoa da base corresponde a mais de um batismo do S8' + \
                         (' e o outro acerta em mais datas' if meu < max(pontos) else '')
        if fichas[x['assentos_s8']] > 1:
            obs.append(f'o mesmo assento está em {fichas[x["assentos_s8"]]} fichas ou núcleos da base')
        out.append(dict(estado='por rever' if motivo else 'ligado', assento_s8=x['assentos_s8'],
                        acontecimento=ACONTECIMENTO[x['papel_s8']], data=x['data_s8'], pessoa_s8=x['pessoa_s8'],
                        indices_base=x['indices_base'], pessoa_base=x['pessoa_base'], nucleo_base=x['nucleo_base'],
                        observacao='; '.join(([motivo] if motivo else []) + obs), _idx=idx, _divergem=divergem))
    return out


def gerar_js(ligacoes, n_base):
    """[id do S8, papel no S8, índice na base, 1 se os pais divergem], por pessoa."""
    pares, vistos = [], set()
    for x in ligacoes:
        if x['estado'] != 'ligado':
            continue
        papeis = {'casamento': ('noivo', 'noiva'), 'batismo': ('criança',), 'óbito': ('falecido',)}[x['acontecimento']]
        for papel, i in zip(papeis, x['_idx']):
            if (x['assento_s8'], papel, i) not in vistos:
                vistos.add((x['assento_s8'], papel, i))
                pares.append([x['assento_s8'], papel, i, int(papel in x['_divergem'])])
    return ('// Gerado por scripts/ligar_s8_base.py; não editar.\n'
            '(function(){\n'
            "  if (!window.ARVORE) throw new Error('Carregar dados.js antes de ligacoes_s8.js.');\n"
            '  window.ARVORE.ligacoesS8 = {base:' + str(n_base) + ',l:' +
            json.dumps(pares, ensure_ascii=False, separators=(',', ':')) + '};\n'
            '})();\n')


def gerar_csv(ligacoes):
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=COLUNAS, lineterminator='\n', extrasaction='ignore')
    w.writeheader()
    w.writerows(sorted(ligacoes, key=lambda x: x['estado'] == 'ligado'))    # os casos por rever à cabeça
    return out.getvalue()


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--check', action='store_true', help='verifica sem escrever')
    args = ap.parse_args()
    base = carregar_base()
    ligacoes = ligar(*cruzar(), base['p'], base['f'])
    for caminho, texto in ((SAIDA_CSV, gerar_csv(ligacoes)), (SAIDA_JS, gerar_js(ligacoes, len(base['p'])))):
        if not args.check:
            caminho.write_text(texto, encoding='utf-8')
        elif not caminho.exists() or caminho.read_text(encoding='utf-8') != texto:
            raise SystemExit(f'{caminho.relative_to(RAIZ)} desatualizado: correr scripts/ligar_s8_base.py')
    if args.check:
        print('Ligações do S8 à árvore coerentes.')
        return
    lig = [x for x in ligacoes if x['estado'] == 'ligado']
    print(f'{len(ligacoes)} correspondências do grau «mesmo assento»: {len(lig)} ligadas, {len(ligacoes) - len(lig)} por rever')
    for t in ACONTECIMENTO.values():
        xs = [x for x in lig if x['acontecimento'] == t]
        print(f'  {t}: {len({x["assento_s8"] for x in xs})} assentos do S8, '
              f'{len({i for x in xs for i in x["_idx"]})} pessoas da base')
    print(f'  assentos do S8 ligados: {len({x["assento_s8"] for x in lig})}; '
          f'pessoas da base ligadas: {len({i for x in lig for i in x["_idx"]})}; '
          f'casamentos em que a base dá outros pais a um dos noivos: '
          f'{len({x["assento_s8"] for x in lig if x["_divergem"]})}; '
          f'assentos em várias fichas da base: {len({x["assento_s8"] for x in lig if "fichas ou núcleos" in x["observacao"]})}')


if __name__ == '__main__':
    main()
