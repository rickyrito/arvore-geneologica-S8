#!/usr/bin/env python3
"""Aplica à base do blogue as correções de `dados/correcoes_base.json`.

Os primeiros passos da cadeia já não existem, por isso a base não se pode voltar a gerar.
`dados/base_blogue.json.gz` guarda-a como saiu da cadeia; este passo parte sempre dela, aplica
os casos pela ordem do ficheiro e escreve `dados.js` e `familia_soito.ged`. Com `--check` só
verifica. Pessoas e núcleos novos entram no fim, para os índices existentes não mudarem.
"""
import argparse
import gzip
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
BASE = RAIZ / 'dados/base_blogue.json.gz'
CORRECOES = RAIZ / 'dados/correcoes_base.json'
NOME, SEXO, NASC, BAPT, OBITO, COD, FAMC, FAMS, FAMILIA, REFS, FONTES = range(11)
HUSB, WIFE, MARR, NOTA, CHIL = range(5)
CAMPOS = {'nome': NOME, 'nascimento': NASC, 'batismo': BAPT, 'óbito': OBITO}
MESES = 'JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()


class Corretor:
    """Aplica os passos; cada um confirma primeiro que a base está como a correção a descreve."""

    def __init__(self, base):
        self.p, self.f = base['p'], base['f']
        self.pessoas, self.nucleos, self.tocadas = {}, {}, set()

    def pessoa(self, ref):
        return self.pessoas[ref] if isinstance(ref, str) else ref

    def nucleo(self, ref):
        return self.nucleos[ref] if isinstance(ref, str) else ref

    def criar(self, nome, sexo='', chave=None):
        self.p.append([nome, sexo, '', '', '', '', -1, [], 'Assentos paroquiais', [], []])
        i = len(self.p) - 1
        if chave:
            assert chave not in self.pessoas, f'pessoa repetida: {chave}'
            self.pessoas[chave] = i
        self.tocadas.add(i)
        return i

    def unir(self, chave, marido, mulher, data=''):
        self.f.append([marido, mulher, data, '', []])
        self.nucleos[chave] = j = len(self.f) - 1
        for i in (marido, mulher):
            if i >= 0:
                self.p[i][FAMS].append(j)
                self.tocadas.add(i)

    def mudar_fontes(self, de, para, fontes):
        for fonte in fontes:
            self.p[de][FONTES].remove(fonte)
            if fonte not in self.p[para][FONTES]:
                self.p[para][FONTES].append(fonte)

    def mudar_casamento(self, j, de, para):
        f = self.f[j]
        assert (f[HUSB] == de) != (f[WIFE] == de), f'núcleo {j}: a ficha {de} não é um dos cônjuges'
        f[HUSB if f[HUSB] == de else WIFE] = para
        self.p[de][FAMS].remove(j)
        self.p[para][FAMS].append(j)
        self.tocadas |= {de, para}

    def dar_pais(self, i, j, no_lugar_de=None):
        """Põe a pessoa como filha do núcleo j e tira-a dos filhos do núcleo que deixa."""
        antigo, filhos = self.p[i][FAMC], self.f[j][CHIL]
        assert antigo != j, f'a pessoa {i} já é filha do núcleo {j}'
        assert i not in self.f[j][:2], f'a pessoa {i} seria filha de si mesma'
        if antigo >= 0 and i in self.f[antigo][CHIL]:
            self.f[antigo][CHIL].remove(i)
        if no_lugar_de in filhos and self.p[no_lugar_de][FAMC] != j:
            filhos[filhos.index(no_lugar_de)] = i
        elif i not in filhos:
            filhos.append(i)
        self.p[i][FAMC] = j
        self.tocadas.add(i)

    def mudar_conjuges(self, j, antes, depois):
        """Troca o casal do núcleo; quem o tinha e não fica deixa de o ter entre os casamentos."""
        f = self.f[j]
        assert f[:2] == antes, f'núcleo {j}: os cônjuges são {f[:2]}'
        f[:2] = depois
        for i, q in enumerate(self.p):
            if j in q[FAMS] and i not in depois:
                q[FAMS].remove(j)
                self.tocadas.add(i)
        for i in depois:
            if i >= 0:
                if j not in self.p[i][FAMS]:
                    self.p[i][FAMS].append(j)
                self.tocadas.add(i)

    def passo(self, x):
        acao = x['acao']
        if acao == 'casal':
            self.unir(x['nucleo'], self.criar(x['marido']), self.criar(x['mulher']) if x['mulher'] else -1)
        elif acao == 'unir':
            self.unir(x['nucleo'], self.pessoa(x['marido']), self.pessoa(x['mulher']), x['data'])
        elif acao == 'separar':
            i = self.criar(x['nome'], x['sexo'], x['pessoa'])
            for j in x['nucleos']:
                self.mudar_casamento(j, x['de'], i)
            self.mudar_fontes(x['de'], i, x['fontes'])
            if x['pais'] is not None:
                self.dar_pais(i, self.nucleo(x['pais']), x['de'])
        elif acao == 'pessoa':
            i = self.criar(x['nome'], x['sexo'], x['pessoa'])
            if x['pais'] is not None:
                self.dar_pais(i, self.nucleo(x['pais']), x.get('no_lugar_de'))
        elif acao == 'fontes':
            self.mudar_fontes(x['de'], self.pessoa(x['para']), x['fontes'])
            self.tocadas |= {x['de'], self.pessoa(x['para'])}
        elif acao == 'pais':
            self.dar_pais(self.pessoa(x['pessoa']), self.nucleo(x['nucleo']))
        elif acao == 'tirar_filho':
            i = x['pessoa']
            self.f[x['nucleo']][CHIL].remove(i)
            if self.p[i][FAMC] == x['nucleo']:
                self.p[i][FAMC] = -1
            self.tocadas.add(i)
        elif acao == 'casamento':
            de, para = x['de'], self.pessoa(x['para'])
            self.mudar_casamento(x['nucleo'], de, para)
            self.mudar_fontes(de, para, x['fontes'])
        elif acao == 'conjuge':
            i, f, lado = self.pessoa(x['pessoa']), self.f[x['nucleo']], HUSB if x['lado'] == 'marido' else WIFE
            assert f[lado] < 0 and x['nucleo'] in self.p[i][FAMS], f"núcleo {x['nucleo']}: lugar ocupado"
            f[lado] = i
            self.tocadas.add(i)
        elif acao == 'conjuges':
            self.mudar_conjuges(x['nucleo'], *([self.pessoa(i) for i in x[k]] for k in ('antes', 'depois')))
        elif acao == 'valor':
            i, campo = self.pessoa(x['pessoa']), CAMPOS[x['campo']]
            assert self.p[i][campo] == x['antes'], f"{x['campo']} da ficha {i}"
            self.p[i][campo] = x['depois']
            self.tocadas.add(i)
        elif acao == 'data_casamento':
            f = self.f[x['nucleo']]
            assert f[MARR] == x['antes'], f"data do núcleo {x['nucleo']}"
            f[MARR] = x['depois']
            self.tocadas |= {i for i in f[:2] if i >= 0}
        elif acao == 'repetido':
            # O lugar fica vazio, sem cônjuges, para os índices seguintes não mudarem; a nota passa para o outro.
            j, f, outro = x['nucleo'], self.f[x['nucleo']], self.f[x['igual_a']]
            assert set(f[:2]) == set(outro[:2]) and not f[CHIL], f"núcleo {j}: não é igual ao {x['igual_a']}"
            assert f[MARR] in ('', outro[MARR]), f"núcleo {j}: a data não é a do {x['igual_a']}"
            if f[NOTA] not in outro[NOTA]:
                outro[NOTA] = '; '.join(filter(None, (outro[NOTA], f[NOTA])))
            for i in f[:2]:
                if i >= 0:
                    self.p[i][FAMS].remove(j)
                    self.tocadas.add(i)
            self.f[j] = [-1, -1, '', '', []]
        elif acao == 'data':
            de, para, campo = x['de'], self.pessoa(x['para']), CAMPOS[x['campo']]
            assert self.p[de][campo] == x['data'] and not self.p[para][campo], f"{x['campo']} da ficha {de}"
            self.p[de][campo], self.p[para][campo] = '', x['data']
            self.mudar_fontes(de, para, x['fontes'])
            self.tocadas |= {de, para}
        else:
            raise ValueError(f'ação desconhecida: {acao}')


def ano(data):
    m = re.search(r'\d{4}', data or '')
    return int(m[0]) if m else None


def verificar(p, f, pessoas):
    """Coerência das fichas tocadas: ligações nos dois sentidos e datas possíveis."""
    erros = []
    for i in sorted(pessoas):
        q = p[i]
        if q[FAMC] >= 0 and f[q[FAMC]][CHIL].count(i) != 1:
            erros.append(f'{i}: não consta uma vez nos filhos do núcleo {q[FAMC]}')
        for j in q[FAMS]:
            if i not in f[j][:2]:
                erros.append(f'{i}: não é cônjuge do núcleo {j}')
            casou, morreu, nasceu = ano(f[j][MARR]), ano(q[OBITO]), ano(q[NASC]) or ano(q[BAPT])
            if casou and nasceu and casou < nasceu + 12:
                erros.append(f'{i}: nasce em {nasceu} e casa em {casou}')
            if casou and morreu and casou > morreu:
                erros.append(f'{i}: casa em {casou} e morre em {morreu}')
        if len(set(q[FAMS])) != len(q[FAMS]):
            erros.append(f'{i}: núcleo repetido')
    return erros


def aplicar(base, correcoes):
    c = Corretor(base)
    for caso in correcoes['casos']:
        antes, c.tocadas = c.tocadas, set()
        for passo in caso['passos']:
            c.passo(passo)
        prova = f"o termo {caso['s8']}" if 's8' in caso else f"o Saber Soito («{caso['blogue']}»)"
        marca = f"Correção de {caso.get('data', correcoes['data'])}, segundo {prova}: {caso['correcao']}"
        for i in sorted(c.tocadas):
            c.p[i][FONTES].append(marca)
        c.tocadas |= antes
    erros = verificar(c.p, c.f, c.tocadas)
    assert not erros, '\n'.join(erros)
    return c


def data_gedcom(s):
    m = re.fullmatch(r'(\d\d?)/(\d\d?)/(\d{4})', s)
    if m:
        return f'{int(m[1])} {MESES[int(m[2]) - 1]} {m[3]}'
    m = re.fullmatch(r'(c\.)?\s*(\d{4})', s)
    return ('ABT ' if m[1] else '') + m[2] if m else ''


def gedcom(p, f):
    """O mesmo formato do passo 13 da cadeia: até 6 fontes por pessoa e nomes sem parênteses."""
    linhas = ['0 HEAD', '1 SOUR Blogue Saber Soito', '1 GEDC', '2 VERS 5.5.1', '2 FORM LINEAGE-LINKED',
              '1 CHAR UTF-8', '1 FILE soito.ged']
    for i, q in enumerate(p, 1):
        nomes = re.sub(r'\([^)]*\)', ' ', q[NOME]).split()
        linhas += [f'0 @I{i}@ INDI', '1 NAME ' + ' '.join(nomes[:-1] + [f'/{nomes[-1]}/'] if nomes else ['//'])]
        if q[SEXO]:
            linhas.append('1 SEX ' + q[SEXO])
        for marca, campo in (('BIRT', NASC), ('BAPM', BAPT), ('DEAT', OBITO)):
            if q[campo] and data_gedcom(q[campo]):
                linhas += ['1 ' + marca, '2 DATE ' + data_gedcom(q[campo])]
        nota = ['Família ' + q[FAMILIA] + (' — código ' + q[COD] if q[COD] else '')] if q[FAMILIA] else []
        if len(q[REFS]) > 1:
            nota.append('Também em: ' + '; '.join(q[REFS]))
        if q[FONTES]:
            nota.append('Fontes: ' + '; '.join(q[FONTES][:6]))
        if nota:
            linhas.append('1 NOTE ' + ' | '.join(nota))
        if q[FAMC] >= 0:
            linhas.append(f'1 FAMC @F{q[FAMC] + 1}@')
        linhas += [f'1 FAMS @F{j + 1}@' for j in q[FAMS]]
    for j, n in enumerate(f, 1):
        linhas.append(f'0 @F{j}@ FAM')
        linhas += [f'1 {m} @I{n[k] + 1}@' for m, k in (('HUSB', HUSB), ('WIFE', WIFE)) if n[k] >= 0]
        if n[MARR] and data_gedcom(n[MARR]):
            linhas += ['1 MARR', '2 DATE ' + data_gedcom(n[MARR])]
        if n[NOTA]:
            linhas.append('1 NOTE ' + n[NOTA])
        linhas += [f'1 CHIL @I{c + 1}@' for c in n[CHIL]]
    return '\n'.join(linhas + ['0 TRLR']) + '\n'


def ler_base():
    return json.loads(gzip.decompress(BASE.read_bytes()))


def gerar():
    base = ler_base()
    antes = len(base['p']), len(base['f'])
    c = aplicar(base, json.loads(CORRECOES.read_text(encoding='utf-8')))
    js = 'window.ARVORE=' + json.dumps({'p': c.p, 'f': c.f}, ensure_ascii=False, separators=(',', ':')) + ';'
    return {'dados.js': js, 'familia_soito.ged': gedcom(c.p, c.f)}, c, antes


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--check', action='store_true', help='verifica sem escrever')
    check = ap.parse_args().check
    saidas, c, (np, nf) = gerar()
    for nome, texto in saidas.items():
        destino = RAIZ / nome
        if not check:
            destino.write_text(texto, encoding='utf-8')
        elif destino.read_text(encoding='utf-8') != texto:
            raise SystemExit(f'{nome} não corresponde às correções: correr scripts/corrigir_base.py')
    print(f'Base: {len(c.p)} pessoas (+{len(c.p) - np}) e {len(c.f)} núcleos (+{len(c.f) - nf}); '
          f'{len(c.tocadas)} fichas corrigidas.')


if __name__ == '__main__':
    main()
