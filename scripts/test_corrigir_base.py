from collections import Counter
import copy
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corrigir_base as cb  # noqa: E402


def pessoa(nome, famc=-1, fams=(), obito='', fontes=()):
    return [nome, '', '', '', obito, '', famc, list(fams), 'Assentos paroquiais', [], list(fontes)]


def base():
    """José (2) junta dois homens: o do núcleo 1 é filho do 0; o do núcleo 2 é filho do 3."""
    return {'p': [pessoa('Pai Um', fams=[0]), pessoa('Mãe Um', fams=[0]),
                  pessoa('José', 0, [1, 2], '01/01/1790', ['Casamento A', 'Casamento B', 'Óbito C']),
                  pessoa('Ana', fams=[1]), pessoa('Rita', fams=[2]),
                  pessoa('Pai Dois', fams=[3]), pessoa('Mãe Dois', fams=[3])],
            'f': [[0, 1, '', '', [2]], [2, 3, '01/01/1750', '', []], [2, 4, '01/01/1780', '', []],
                  [5, 6, '', '', [2]]]}


def corrigir(*passos):
    return cb.aplicar(base(), {'data': '25/12/2026', 'casos': [
        {'caso': 1, 's8': 'S8-X', 'correcao': 'Correção.', 'passos': list(passos)}]})


SEPARAR = {'acao': 'separar', 'pessoa': 'N', 'nome': 'José', 'sexo': '', 'de': 2, 'nucleos': [2],
           'fontes': ['Casamento B'], 'pais': 3}


class CorrigirBase(unittest.TestCase):
    def test_separar_leva_o_casamento_a_fonte_e_os_pais(self):
        c = corrigir(SEPARAR)
        self.assertEqual((c.p[7][cb.FAMC], c.p[7][cb.FAMS]), (3, [2]))
        self.assertEqual(c.f[2][:2], [7, 4])
        self.assertEqual(c.f[3][cb.CHIL], [7])
        self.assertEqual((c.p[2][cb.FAMC], c.p[2][cb.FAMS], c.f[0][cb.CHIL]), (0, [1], [2]))
        self.assertIn('Casamento B', c.p[7][cb.FONTES])
        self.assertNotIn('Casamento B', c.p[2][cb.FONTES])
        self.assertTrue(all('S8-X' in c.p[i][cb.FONTES][-1] for i in (2, 7)))

    def test_mudar_de_pais_tira_dos_filhos_do_casal_antigo(self):
        c = corrigir({'acao': 'pais', 'pessoa': 2, 'nucleo': 3})
        self.assertEqual((c.p[2][cb.FAMC], c.f[0][cb.CHIL], c.f[3][cb.CHIL]), (3, [], [2]))

    def test_mudar_o_obito(self):
        c = corrigir({'acao': 'pessoa', 'pessoa': 'N', 'nome': 'José', 'sexo': '', 'pais': 3},
                     {'acao': 'data', 'campo': 'óbito', 'de': 2, 'para': 'N', 'data': '01/01/1790',
                      'fontes': ['Óbito C']})
        self.assertEqual((c.p[2][cb.OBITO], c.p[7][cb.OBITO]), ('', '01/01/1790'))

    def test_casamento_que_faltava(self):
        c = corrigir({'acao': 'casal', 'nucleo': 'F', 'marido': 'Pai Três', 'mulher': ''},
                     {'acao': 'pessoa', 'pessoa': 'N', 'nome': 'José', 'sexo': '', 'pais': 'F'},
                     {'acao': 'pessoa', 'pessoa': 'M', 'nome': 'Eva', 'sexo': '', 'pais': 3, 'no_lugar_de': 2},
                     {'acao': 'unir', 'nucleo': 'G', 'marido': 'N', 'mulher': 'M', 'data': '02/02/1785'},
                     {'acao': 'fontes', 'de': 2, 'para': 'N', 'fontes': ['Casamento B']})
        self.assertEqual(c.f[4], [7, -1, '', '', [8]])
        self.assertEqual(c.f[5], [8, 9, '02/02/1785', '', []])
        self.assertEqual((c.f[3][cb.CHIL], c.p[2][cb.FAMC]), ([9], 0))
        self.assertIn('Casamento B', c.p[8][cb.FONTES])

    def test_mudar_um_valor_so_a_partir_do_que_esta(self):
        c = corrigir({'acao': 'valor', 'pessoa': 2, 'campo': 'óbito', 'antes': '01/01/1790', 'depois': '01/01/1800'})
        self.assertEqual(c.p[2][cb.OBITO], '01/01/1800')

    def test_casamento_repetido_e_data_errada(self):
        juntar = {'acao': 'conjuge', 'nucleo': 4, 'pessoa': 3, 'lado': 'mulher'}
        b = base()
        b['f'].append([2, -1, '', '', []])
        b['p'][2][cb.FAMS].append(4)
        b['p'][3][cb.FAMS].append(4)
        c = cb.aplicar(b, {'data': '25/12/2026', 'casos': [{'caso': 1, 's8': 'S8-X', 'correcao': 'C.', 'passos': [
            juntar, {'acao': 'repetido', 'nucleo': 4, 'igual_a': 1},
            {'acao': 'data_casamento', 'nucleo': 1, 'antes': '01/01/1750', 'depois': '01/01/1751'}]}]})
        self.assertEqual((c.f[4], c.f[1][cb.MARR]), ([-1, -1, '', '', []], '01/01/1751'))
        self.assertEqual((c.p[2][cb.FAMS], c.p[3][cb.FAMS]), ([1, 2], [1]))
        with self.assertRaises(AssertionError):
            corrigir({'acao': 'repetido', 'nucleo': 2, 'igual_a': 1})

    def test_recusa_o_que_nao_bate_com_a_base(self):
        for passo in ({**SEPARAR, 'nucleos': [0]}, {'acao': 'pais', 'pessoa': 2, 'nucleo': 0},
                      {'acao': 'pais', 'pessoa': 2, 'nucleo': 1},
                      {'acao': 'data', 'campo': 'óbito', 'de': 2, 'para': 3, 'data': '02/01/1790', 'fontes': []},
                      {'acao': 'conjuge', 'nucleo': 1, 'pessoa': 2, 'lado': 'marido'}):
            with self.assertRaises(AssertionError):
                corrigir(passo)

    def test_recusa_casamento_depois_do_obito(self):
        q = base()
        q['p'][2][cb.OBITO] = '01/01/1760'
        with self.assertRaises(AssertionError):
            cb.aplicar(q, {'data': '', 'casos': [{'caso': 1, 's8': '', 'correcao': '', 'passos': [
                {'acao': 'pais', 'pessoa': 2, 'nucleo': 3}]}]})


class BaseReal(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.antes = cb.ler_base()
        cls.correcoes = json.loads(cb.CORRECOES.read_text(encoding='utf-8'))
        cls.c = cb.aplicar(copy.deepcopy(cls.antes), cls.correcoes)

    def passos(self, acao):
        return [x for c in self.correcoes['casos'] for x in c['passos'] if x['acao'] == acao]

    def test_so_mudam_as_fichas_dos_casos(self):
        mudadas = {i for i, q in enumerate(self.antes['p']) if q != self.c.p[i]}
        self.assertLessEqual(mudadas, self.c.tocadas)
        nomes = {x['pessoa']: (x['antes'], x['depois']) for x in self.passos('valor') if x['campo'] == 'nome'}
        self.assertEqual(nomes, {i: (a[cb.NOME], b[cb.NOME]) for i, (a, b) in enumerate(zip(self.antes['p'], self.c.p))
                                 if a[cb.NOME] != b[cb.NOME]})

    def test_nenhum_acontecimento_se_perde(self):
        def datas(p):
            return Counter(q[k] for q in p for k in (cb.NASC, cb.BAPT, cb.OBITO) if q[k])
        valores = [x for x in self.passos('valor') if x['campo'] != 'nome']
        self.assertEqual(datas(self.antes['p']) + Counter(x['depois'] for x in valores),
                         datas(self.c.p) + Counter(x['antes'] for x in valores))
        nucleos = [f[2:4] for f in self.antes['f']]
        for x in self.passos('data_casamento'):
            self.assertEqual(nucleos[x['nucleo']][0], x['antes'])
            nucleos[x['nucleo']][0] = x['depois']
        for x in self.passos('repetido'):
            self.assertEqual(nucleos[x['nucleo']][1], '')
            nucleos[x['nucleo']] = ['', '']
        self.assertEqual(nucleos, [f[2:4] for f in self.c.f[:len(nucleos)]])

    def test_cada_caso_tem_um_so_termo(self):
        casos = self.correcoes['casos']
        self.assertEqual(len({(x.get('s8', x['caso']), x['ficha']) for x in casos}), len(casos))
        self.assertTrue(all('s8' in x or 'blogue' in x for x in casos))
        self.assertEqual([x['caso'] for x in casos], list(range(1, len(casos) + 1)))


if __name__ == '__main__':
    unittest.main()
