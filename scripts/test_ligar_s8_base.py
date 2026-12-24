"""Regressões das ligações do S8 à árvore, com pessoas de teste."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ligar_s8_base as lig  # noqa: E402


def pessoa(nome, nasc='', bapt='', obito='', famc=-1, fams=()):
    return [nome, '', nasc, bapt, obito, '', famc, list(fams), '', [], []]


def linha(ident, papel, idx, data, grau='mesmo assento', nucleo=''):
    return dict(grau=grau, nivel='assento', assentos_s8=ident, papel_s8=papel, pessoa_s8='X', data_s8=data,
                indices_base=idx, pessoa_base='X', nucleo_base=nucleo, a_favor='', contra='')


class LigarTest(unittest.TestCase):
    def test_so_o_grau_mesmo_assento(self):
        P = [pessoa('Ana Vaz', obito='02/01/1900')]
        s8 = [dict(id='O1', tipo='obito', data_obito='02/01/1900', excerto='de 60 anos')]
        linhas = [linha('O1', 'falecido', '0', '02/01/1900', g) for g in ('provável', 'possível', 'fraco')]
        self.assertEqual(lig.ligar(linhas, s8, P, []), [])
        self.assertEqual([x['estado'] for x in lig.ligar([linha('O1', 'falecido', '0', '02/01/1900')], s8, P, [])], ['ligado'])

    def test_obito_com_idade_impossivel_fica_por_rever(self):
        a = dict(data_obito='29/08/1900', excerto='jornaleiro, de 22 anos, solteiro')
        self.assertIn('1818', lig.contradicao_obito(a, pessoa('B', bapt='15/05/1818'), []))
        self.assertEqual(lig.contradicao_obito(a, pessoa('B', bapt='15/05/1875'), []), '')
        self.assertEqual(lig.contradicao_obito(a, pessoa('B'), []), '')
        d = lig.dt
        self.assertTrue(lig.contradicao_obito(a, pessoa('B'), [d('01/01/1880')]))
        self.assertTrue(lig.contradicao_obito(a, pessoa('B'), [d('01/01/1905')]))
        # Um casamento possível chega: a base pode juntar outros à mesma ficha.
        self.assertEqual(lig.contradicao_obito(a, pessoa('B'), [d('01/01/1850'), d('01/01/1898')]), '')

    def test_idade_em_meses(self):
        self.assertEqual(lig.idade_no_termo('de 17 meses, natural'), 0)
        self.assertEqual(lig.idade_no_termo('com 44 anos'), 44)
        self.assertIsNone(lig.idade_no_termo('casado'))

    def test_dois_batismos_para_a_mesma_pessoa(self):
        P = [pessoa('Isabel', nasc='28/06/1874', bapt='05/07/1874')]
        s8 = [dict(id='N1', data_nascimento='23/06/1874', data_batismo='28/06/1874'),
              dict(id='N2', data_nascimento='28/06/1874', data_batismo='05/07/1874')]
        r = lig.ligar([linha('N1', 'criança', '0', '28/06/1874'), linha('N2', 'criança', '0', '05/07/1874')], s8, P, [])
        self.assertEqual([(x['assento_s8'], x['estado']) for x in r], [('N1', 'por rever'), ('N2', 'ligado')])

    def test_casamento_com_outros_pais_liga_e_avisa(self):
        P = [pessoa('José Martins', famc=1), pessoa('Ana Gil', famc=2), pessoa('Domingos Martins'),
             pessoa('Maria Rosa e José Gil')]
        F = [[0, 1, '01/01/1800', '', []], [2, -1, '', '', [0]], [3, -1, '', '', [1]]]
        s8 = [dict(id='C1', tipo='casamento', pai_noivo='Manuel Martins', mae_noivo='Catarina Nunes', pai_noiva='José Gil')]
        r = lig.ligar([linha('C1', 'noivos', '0, 1', '01/01/1800', nucleo=0)], s8, P, F)
        self.assertEqual((r[0]['estado'], r[0]['_divergem']), ('ligado', ['noivo']))
        js = lig.gerar_js(r, 4)
        self.assertIn('[["C1","noivo",0,1],["C1","noiva",1,0]]', js)
        self.assertNotIn('_idx', lig.gerar_csv(r))

    def test_ficha_repetida_na_base_liga_a_todas(self):
        P = [pessoa('Ana', bapt='01/01/1880'), pessoa('Ana', bapt='01/01/1880')]
        s8 = [dict(id='N1', data_batismo='01/01/1880')]
        r = lig.ligar([linha('N1', 'criança', '0', '01/01/1880'), linha('N1', 'criança', '1', '01/01/1880')], s8, P, [])
        self.assertEqual([x['estado'] for x in r], ['ligado', 'ligado'])
        self.assertIn('2 fichas', r[0]['observacao'])

    @unittest.skipUnless(shutil.which('node'), 'Node necessário')
    def test_dados_publicados_resolvem_nos_dois_lados(self):
        """Cada ligação publicada aponta para uma pessoa da base e para uma pessoa do S8."""
        js = r'''
const fs = require('fs'), assert = require('node:assert/strict');
global.window = {};
for (const f of ['dados.js', 'dados_s8.js', 'ligacoes_s8.js']) (0, eval)(fs.readFileSync(RAIZ + '/' + f, 'utf8'));
const D = window.ARVORE, L = D.ligacoesS8, m = new Set();
assert.ok(D.p[L.base][11]); assert.ok(!D.p[L.base - 1][11]);
D.p.slice(L.base).forEach(p => m.add(p[11][0].id + '|' + p[11][0].papel));
L.l.forEach(x => { assert.ok(m.has(x[0] + '|' + x[1]), x[0]); assert.ok(x[2] >= 0 && x[2] < L.base); });
'''.replace('RAIZ', json.dumps(str(lig.RAIZ)))
        subprocess.run(['node'], input=js, text=True, check=True, capture_output=True)


if __name__ == '__main__':
    unittest.main()
