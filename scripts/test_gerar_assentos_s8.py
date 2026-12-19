"""Regressões da cadeia aditiva S8, com livros e nomes de teste temporários."""
import copy
import importlib.util
import json
from pathlib import Path, PureWindowsPath
import shutil
import subprocess
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location('s8', Path(__file__).with_name('gerar_assentos_s8.py'))
s8 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(s8)


class AssentosS8Test(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.raiz = Path(self.tmp.name)
        (self.raiz / 'fontes/S8/transcricoes').mkdir(parents=True)
        (self.raiz / 'fontes/S8/livro').mkdir()
        self.livro = dict(referencia='LIVRO-TESTE', data_inicial='1692-01-01',
                          data_final='1705-12-31', origem='https://digitarq.arquivos.pt/teste',
                          imagens=[dict(name=f'teste_m{n:04}.jpg') for n in range(1, 7)])
        (self.raiz / 'fontes/S8/livro/registo.json').write_text(json.dumps(self.livro))
        self.assentos = []
        for n in range(1, 6):
            self.assentos.append(dict(id=f'T-{n}', imagem=f'm{n:04}', lado='esquerda', ordem=1,
                                      estado='confirmado', duvidas=[], excerto='Excerto de teste.'))
        self.assentos[0].update(crianca=dict(nome='Bebé', sexo='F'), pai='Pai Teste',
                                mae='Mãe Teste', data_batismo='02/01/1692')
        self.assentos[1].update(tipo='obito', falecido=dict(nome='Sepultada', sexo='F'),
                                data_sepultura='03/01/1692')
        self.assentos[2].update(tipo='casamento', noivo='Noivo Teste', noiva='Noiva Teste',
                                data_casamento='04/01/1692')
        self.assentos[3].update(tipo='obito', falecido=dict(nome='Falecido', sexo=''),
                                data_obito='05/01/1692', data_sepultura='06/01/1692')
        self.assentos[4].update(tipo='casamento', estado='pendente', duvidas=['Nome ilegível.'])
        self.lote = dict(schema=1, livro='fontes/S8/livro/registo.json', assentos=self.assentos,
                         imagens_examinadas=[f'm{n:04}' for n in range(1, 7)])
        (self.raiz / 'dados.js').write_text('window.ARVORE = {"p":[],"f":[]};')

    def ler(self):
        (self.raiz / 'fontes/S8/transcricoes/teste.json').write_text(json.dumps(self.lote))
        return s8.ler(self.raiz)

    def test_eventos_e_campos_nao_inferidos(self):
        suplemento, aplicados, pendentes = s8.construir(self.ler())
        self.assertEqual((len(suplemento['p']), len(suplemento['f'])), (7, 2))
        self.assertEqual([a['id'] for a in pendentes], ['T-5'])
        self.assertEqual([a['familia'] for a in aplicados], [0, -1, 1, -1])
        self.assertTrue(all(p[2] == '' for p in suplemento['p']))
        self.assertEqual(suplemento['p'][3][3:8], ['', '', '', -1, []])
        self.assertEqual(suplemento['p'][3][11][0]['data_sepultura'], '03/01/1692')
        self.assertIn('sepultura 03/01/1692', suplemento['p'][3][10][0])
        self.assertEqual(suplemento['p'][6][4], '05/01/1692')
        self.assertEqual(suplemento['f'][1], [4, 5, '04/01/1692',
                         'Casamento identificado no original S8; filiações e ligação '
                         'às famílias da base por confirmar.', []])

    def test_caminhos_de_imagem_portaveis_entre_sistemas(self):
        registos = self.ler()
        windows = [(a, livro, PureWindowsPath(imagem.as_posix()))
                   for a, livro, imagem in registos]
        esperado = s8.construir(registos)
        obtido = s8.construir(windows)
        self.assertEqual(obtido, esperado)  # Pessoas, aplicados e pendentes.
        suplemento, aplicados, pendentes = obtido
        self.assertEqual(pendentes[0]['ficheiro_imagem'], 'fontes/S8/livro/teste_m0005.jpg')
        ged = s8.gerar_gedcom(suplemento, aplicados)
        self.assertEqual(ged, s8.gerar_gedcom(*esperado[:2]))
        self.assertIn('1 NOTE Imagem: fontes/S8/livro/teste_m0001.jpg', ged)

    def test_gedcom_eventos_e_fontes_com_tamanhos_diferentes(self):
        suplemento, aplicados, _ = s8.construir(self.ler())
        ged = s8.gerar_gedcom(suplemento, aplicados)
        blocos = {b.split('\n', 1)[0]: b for b in ged.split('\n0 ')}
        sepultada = blocos['@I4@ INDI']
        self.assertIn('1 BURI\n2 DATE 3 JAN 1692', sepultada)
        self.assertNotIn('1 DEAT', sepultada)
        self.assertIn('1 SOUR @S2@', sepultada)
        self.assertIn('1 SOUR @S3@', blocos['@I5@ INDI'])
        falecido = blocos['@I7@ INDI']
        self.assertIn('1 DEAT\n2 DATE 5 JAN 1692', falecido)
        self.assertIn('1 BURI\n2 DATE 6 JAN 1692', falecido)
        self.assertIn('1 SOUR @S4@', falecido)
        self.assertNotIn('1 SEX', falecido)
        self.assertIn('1 MARR\n2 DATE 4 JAN 1692\n2 SOUR @S3@', blocos['@F2@ FAM'])
        self.assertNotIn('1 BIRT', ged)
        self.assertNotIn('T-5', ged)

    def test_gedcom_preserva_notas_longas_e_quebras(self):
        texto = 'çã ' * 180 + '\nSegunda linha.'
        self.assentos[2]['excerto'] = texto
        suplemento, aplicados, _ = s8.construir(self.ler())
        ged = s8.gerar_gedcom(suplemento, aplicados)
        fonte = ged.split('0 @S3@ SOUR\n')[1].split('0 @S4@ SOUR')[0]
        notas = fonte.split('1 NOTE ')
        excerto = notas[-1].splitlines()
        reconstruido = excerto[0]
        for linha in excerto[1:]:
            if linha.startswith('2 CONC '):
                reconstruido += linha[7:]
            elif linha.startswith('2 CONT '):
                reconstruido += '\n' + linha[7:]
        self.assertEqual(reconstruido, texto)
        self.assertTrue(all(len(l.encode('utf-8')) <= 248 for l in ged.splitlines()))

    def test_nascimento_explicito_separado_do_batismo(self):
        self.assentos[0].update(data_nascimento='31/12/1691',
                                evidencia_nascimento='O texto indica o nascimento em 31 de dezembro de 1691.')
        suplemento, aplicados, _ = s8.construir(self.ler())
        self.assertEqual(suplemento['p'][0][2:4], ['31/12/1691', '02/01/1692'])
        self.assertEqual([p[2] for p in suplemento['p'][1:]], [''] * 6)
        ged = s8.gerar_gedcom(suplemento, aplicados)
        self.assertIn('1 BIRT\n2 DATE 31 DEC 1691\n2 SOUR @S1@', ged)
        self.assertIn('1 BAPM\n2 DATE 2 JAN 1692', ged)
        self.assertEqual(ged.count('1 BIRT'), 1)
        self.assertIn(self.assentos[0]['evidencia_nascimento'], ged)

    def test_nascimento_sem_prova_ou_incompativel_rejeitado(self):
        original = copy.deepcopy(self.assentos[0])
        for alteracao in [dict(data_nascimento='01/01/1692'),
                          dict(data_nascimento='03/01/1692', evidencia_nascimento='Texto explícito.'),
                          dict(data_nascimento='31/02/1691', evidencia_nascimento='Texto explícito.')]:
            with self.subTest(alteracao=alteracao):
                self.assentos[0] = dict(original, **alteracao)
                with self.assertRaises(ValueError):
                    self.ler()
        self.assentos[0] = original
        self.assentos[1].update(data_nascimento='01/01/1692', evidencia_nascimento='Texto explícito.')
        with self.assertRaises(ValueError):
            self.ler()

    def test_santos_oleos_datam_batismo_em_casa_como_anterior(self):
        self.assentos[0].pop('data_batismo')
        self.assentos[0].update(data_santos_oleos='05/01/1692', data_nascimento='01/01/1692',
                                evidencia_nascimento='Nasceu no primeiro de janeiro.')
        suplemento, aplicados, _ = s8.construir(self.ler())
        self.assertEqual(suplemento['p'][0][2:4], ['01/01/1692', 'antes de 05/01/1692'])
        self.assertEqual([p[3] for p in suplemento['p'][1:3]], ['', ''])
        self.assertIn('Batismo em casa sem dia indicado; santos óleos 05/01/1692', suplemento['p'][0][10][0])
        ged = s8.gerar_gedcom(suplemento, aplicados)
        crianca = ged.split('0 @I1@ INDI\n')[1].split('\n0 ')[0]
        self.assertIn('1 BAPM\n2 DATE BEF 5 JAN 1692', crianca)
        self.assertIn('1 EVEN\n2 TYPE Santos óleos\n2 DATE 5 JAN 1692', crianca)
        self.assertEqual(ged.count('2 TYPE Santos óleos'), 1)
        self.assertIn('santos óleos 05/01/1692.', ged)

    def test_santos_oleos_depois_de_batismo_com_dia(self):
        self.assentos[0].update(data_santos_oleos='05/01/1692')
        suplemento, aplicados, _ = s8.construir(self.ler())
        self.assertEqual(suplemento['p'][0][3], '02/01/1692')
        ged = s8.gerar_gedcom(suplemento, aplicados)
        self.assertIn('1 BAPM\n2 DATE 2 JAN 1692', ged)
        self.assertIn('1 EVEN\n2 TYPE Santos óleos\n2 DATE 5 JAN 1692', ged)

    def test_batismo_em_casa_anterior_ao_livro_lancado_nos_santos_oleos(self):
        self.assentos[0].update(data_batismo='29/12/1691', data_santos_oleos='05/01/1692')
        suplemento, aplicados, _ = s8.construir(self.ler())
        self.assertEqual(suplemento['p'][0][3], '29/12/1691')
        self.assentos[0].pop('data_santos_oleos')
        with self.assertRaises(ValueError):
            self.ler()

    def test_santos_oleos_incoerentes_rejeitados(self):
        original = copy.deepcopy(self.assentos[0])
        sem_batismo = {k: v for k, v in original.items() if k != 'data_batismo'}
        casos = [dict(original, data_santos_oleos='01/01/1692'),
                 dict(sem_batismo, data_santos_oleos='05/01/1800'),
                 dict(sem_batismo, data_santos_oleos='5/1/1692'),
                 dict(sem_batismo, data_santos_oleos='05/01/1692', data_nascimento='06/01/1692',
                      evidencia_nascimento='Texto explícito.'),
                 sem_batismo]
        for caso in casos:
            with self.subTest(caso=caso):
                self.assentos[0] = caso
                with self.assertRaises(ValueError):
                    self.ler()
        self.assentos[0] = original
        self.assentos[1].update(data_santos_oleos='03/01/1692')
        with self.assertRaises(ValueError):
            self.ler()

    def test_remissao_ao_dia_dos_santos_oleos(self):
        self.assentos[0].pop('data_batismo')
        self.assentos[0]['data_santos_oleos'] = '05/01/1692'
        self.assentos[4].update(tipo='batismo', estado='confirmado', duvidas=[],
                                crianca=dict(nome='Outro', sexo='M'), pai='Pai Dois',
                                mae='Mãe Dois', data_batismo='05/01/1692', data_por_remissao='T-1')
        self.assertEqual(len(self.ler()), 5)
        self.assentos[4]['data_batismo'] = '04/01/1692'
        with self.assertRaises(ValueError):
            self.ler()

    def test_suprimento_de_batismo_anterior_ao_livro(self):
        self.assentos[0].update(data_batismo='15/01/1686')
        with self.assertRaises(ValueError):
            self.ler()
        self.assentos[0]['suprimento'] = 'Escrevi este assento por mandado do Provisor.'
        suplemento, aplicados, _ = s8.construir(self.ler())
        self.assertEqual(suplemento['p'][0][3], '15/01/1686')
        ged = s8.gerar_gedcom(suplemento, aplicados)
        self.assertIn('1 BAPM\n2 DATE 15 JAN 1686', ged)
        self.assertIn('1 NOTE Suprimento: Escrevi este assento por mandado do Provisor.', ged)

    def test_suprimento_com_santos_oleos_anteriores_ao_livro(self):
        self.assentos[0].update(data_batismo='15/01/1686', data_santos_oleos='28/01/1686')
        with self.assertRaises(ValueError):
            self.ler()
        self.assentos[0]['suprimento'] = 'Lancei este assento por ordem do Bispo.'
        suplemento, _, _ = s8.construir(self.ler())
        self.assertEqual(suplemento['p'][0][3], '15/01/1686')

    def test_suprimento_incoerente_rejeitado(self):
        original = copy.deepcopy(self.assentos[0])
        casos = [dict(original, suprimento=''), dict(original, suprimento=True),
                 dict(original, data_batismo='15/01/1706', suprimento='Por mandado do Provisor.'),
                 dict({k: v for k, v in original.items() if k != 'data_batismo'},
                      data_santos_oleos='05/01/1692', suprimento='Por mandado do Provisor.')]
        for caso in casos:
            with self.subTest(caso=caso):
                self.assentos[0] = caso
                with self.assertRaises(ValueError):
                    self.ler()
        self.assentos[0] = original
        self.assentos[1]['suprimento'] = 'Por mandado do Provisor.'
        with self.assertRaises(ValueError):
            self.ler()

    def test_pai_incognito_so_com_mae(self):
        self.assentos[0].pop('pai')
        self.assentos[0]['pai_incognito'] = True
        suplemento, aplicados, _ = s8.construir(self.ler())
        self.assertEqual([p[0] for p in suplemento['p'][:2]], ['Bebé', 'Mãe Teste'])
        self.assertEqual(suplemento['f'][0][:2], [-1, 1])
        self.assertEqual(suplemento['f'][0][4], [0])
        self.assertIn('pai declarado incógnito', suplemento['f'][0][3])
        self.assertIn('Pai declarado incógnito no assento', suplemento['p'][0][10][0])
        ged = s8.gerar_gedcom(suplemento, aplicados)
        familia = ged.split('0 @F1@ FAM\n')[1].split('\n0 ')[0]
        self.assertNotIn('HUSB', familia)
        self.assertIn('1 WIFE @I2@\n1 CHIL @I1@', familia)
        resultados, relatorio = s8.gerar(self.raiz)
        self.assertEqual(relatorio['coincidencias_nao_fundidas'], [])

    def test_pai_incognito_incoerente_rejeitado(self):
        original = copy.deepcopy(self.assentos[0])
        sem_pai = {k: v for k, v in original.items() if k != 'pai'}
        for caso in [dict(original, pai_incognito=True), dict(sem_pai, pai_incognito=False),
                     dict(sem_pai, pai_incognito='sim'), sem_pai]:
            with self.subTest(caso=caso):
                self.assentos[0] = caso
                with self.assertRaises(ValueError):
                    self.ler()
        self.assentos[0] = original
        self.assentos[1]['pai_incognito'] = True
        with self.assertRaises(ValueError):
            self.ler()

    def test_casamento_liga_nubentes_aos_pais_nomeados(self):
        self.assentos[2].update(pai_noivo='Pai Noivo', mae_noivo='Mãe Noivo', mae_noiva='Mãe Noiva')
        suplemento, aplicados, _ = s8.construir(self.ler())
        p, f = suplemento['p'], suplemento['f']
        self.assertEqual([x[0] for x in p[4:9]],
                         ['Noivo Teste', 'Noiva Teste', 'Pai Noivo', 'Mãe Noivo', 'Mãe Noiva'])
        self.assertEqual([a['familia'] for a in aplicados], [0, -1, 1, -1])
        self.assertEqual(f[1][:3] + f[1][4:], [4, 5, '04/01/1692', []])
        self.assertIn('pais dos nubentes como no termo', f[1][3])
        self.assertEqual(f[2][:3] + f[2][4:], [6, 7, '', [4]])
        self.assertIn('Pais do noivo identificados no casamento', f[2][3])
        self.assertEqual(f[3][:3] + f[3][4:], [-1, 8, '', [5]])
        self.assertIn('Mãe da noiva identificada no casamento; o outro progenitor', f[3][3])
        self.assertEqual([(x[6], x[7]) for x in p[4:9]], [(2, [1]), (3, [1]), (-1, [2]), (-1, [2]), (-1, [3])])
        self.assertEqual([x[11][0]['papel'] for x in p[6:9]], ['pai do noivo', 'mãe do noivo', 'mãe da noiva'])
        self.assertTrue(all(x[2:5] == ['', '', ''] for x in p[4:9]))  # Nenhuma data inferida.
        for i, x in enumerate(p):
            if x[6] >= 0:
                self.assertIn(i, f[x[6]][4])
            self.assertTrue(all(i in f[fi][:2] for fi in x[7]))
        ged = s8.gerar_gedcom(suplemento, aplicados)
        blocos = {b.split('\n', 1)[0]: b for b in ged.split('\n0 ')}
        self.assertIn('1 FAMC @F3@\n1 FAMS @F2@', blocos['@I5@ INDI'])
        self.assertIn('2 NOTE Papel: mãe da noiva', blocos['@I9@ INDI'])
        self.assertEqual(blocos['@F4@ FAM'].split('\n')[1:3], ['1 WIFE @I9@', '1 CHIL @I6@'])
        self.assertNotIn('MARR', blocos['@F3@ FAM'])
        base = {'p': [['Noivo Teste', 'M'], ['Noiva Teste', 'F'], ['Pai Noivo', 'M'], ['Mae Noivo', 'F']],
                'f': [[0, 1, '', '', []], [2, 3, '', '', []]]}
        (self.raiz / 'dados.js').write_text('window.ARVORE = ' + json.dumps(base) + ';')
        _, relatorio = s8.gerar(self.raiz)
        self.assertEqual([(c['assento'], c['casal'], c['familia_base'])
                          for c in relatorio['coincidencias_nao_fundidas']],
                         [('T-3', 'nubentes', 0), ('T-3', 'pais do noivo', 1)])

    def test_pais_dos_nubentes_ilegiveis_ou_fora_do_casamento_rejeitados(self):
        original = copy.deepcopy(self.assentos[2])
        for caso in [dict(pai_noivo=''), dict(mae_noiva='Maria [?]'), dict(pai_noiva=None)]:
            with self.subTest(caso=caso):
                self.assentos[2] = dict(original, **caso)
                with self.assertRaises(ValueError):
                    self.ler()
        self.assentos[2] = original
        self.assentos[0]['mae_noivo'] = 'Mãe Fora'
        with self.assertRaises(ValueError):
            self.ler()

    def test_datas_invalidas_e_tipo_desconhecido(self):
        casos = [dict(data_sepultura='03/01/1800'), dict(data_sepultura='31/02/1692'),
                 dict(data_sepultura='03/01/1692', data_obito='04/01/1692'),
                 dict(data_sepultura=''), dict(tipo='outro'), dict(data_batismo='03/01/1692')]
        original = copy.deepcopy(self.assentos[1])
        for alteracao in casos:
            with self.subTest(alteracao=alteracao):
                self.assentos[1] = dict(original, **alteracao)
                with self.assertRaises(ValueError):
                    self.ler()
        self.assentos[1] = original
        self.assentos[4]['tipo'] = 'outro'
        with self.assertRaises(ValueError):
            self.ler()

    def test_intervalo_do_catalogo_corrigido_so_com_motivo(self):
        self.livro.update(data_inicial='1692-12-02')
        (self.raiz / 'fontes/S8/livro/registo.json').write_text(json.dumps(self.livro))
        with self.assertRaises(ValueError):
            self.ler()  # O catálogo errado continua a barrar as datas fora dele.
        correcao = dict(data_inicial='1692-01-01', data_final='1705-12-31',
                        motivo='Primeiro termo do livro a 02/01/1692; catálogo com o mês trocado.')
        for errada in [dict(correcao, motivo=' '), dict(correcao, data_final='1691-12-31'),
                       dict(correcao, data_inicial='31/12/1691'), dict(correcao, extra=1),
                       {k: v for k, v in correcao.items() if k != 'motivo'}]:
            with self.subTest(errada=errada):
                self.lote['intervalo_corrigido'] = errada
                with self.assertRaises(ValueError):
                    self.ler()
        self.lote['intervalo_corrigido'] = correcao
        registos = self.ler()
        self.assertEqual({livro['data_inicial'] for _, livro, _ in registos}, {'1692-01-01'})
        self.assertEqual(json.loads((self.raiz / 'fontes/S8/livro/registo.json').read_text())['data_inicial'],
                         '1692-12-02')  # O registo do catálogo não se altera.
        _, relatorio = s8.gerar(self.raiz)
        self.assertEqual(relatorio['intervalos_corrigidos'],
                         [dict(correcao, livro='fontes/S8/livro/registo.json')])

    def test_remissao_so_para_data_confirmada_do_mesmo_evento(self):
        self.assentos[3].update(data_por_remissao='T-1', data_obito='02/01/1692')
        with self.assertRaises(ValueError):
            self.ler()
        self.assentos[3].update(data_por_remissao='T-2', data_obito='03/01/1692')
        with self.assertRaises(ValueError):  # Sepultura não prova a data do óbito.
            self.ler()
        self.assentos[3].pop('data_por_remissao')
        self.assentos[4].update(estado='confirmado', duvidas=[], noivo='Outro Noivo',
                                noiva='Outra Noiva', data_casamento='04/01/1692',
                                data_por_remissao='T-3')
        self.assertEqual(len(self.ler()), 5)
        self.assentos[4]['data_por_remissao'] = 'inexistente'
        with self.assertRaises(ValueError):
            self.ler()

    def test_sepultura_no_mesmo_dia_de_um_termo_de_obito(self):
        # «No mesmo dia foi sepultada»: só sepultura, no dia do termo de referência.
        self.assentos[4].update(tipo='obito', estado='confirmado', duvidas=[],
                                falecido=dict(nome='Sepultada no Mesmo Dia', sexo='F'),
                                data_sepultura='05/01/1692', data_por_remissao='T-4')
        _, aplicados, _ = s8.construir(self.ler())
        self.assertIn('T-5', [a['id'] for a in aplicados])
        self.assentos[4]['data_por_remissao'] = 'T-2'  # termo só com sepultura, a 03/01
        with self.assertRaises(ValueError):
            self.ler()
        self.assentos[4]['data_sepultura'] = '03/01/1692'
        self.assertEqual(len(self.ler()), 5)
        self.assentos[4]['data_sepultura'] = '06/01/1692'  # sepultura de T-4, não o dia do termo
        self.assentos[4]['data_por_remissao'] = 'T-4'
        with self.assertRaises(ValueError):
            self.ler()

    def test_fotografia_repetida_nao_gera_assentos(self):
        self.lote['imagens_duplicadas'] = [dict(imagem='m0006', repete='m0001', motivo='Teste')]
        self.assertEqual(len(self.ler()), 5)
        self.assentos[4]['imagem'] = 'm0006'
        with self.assertRaises(ValueError):
            self.ler()
        self.lote['imagens_duplicadas'].append(dict(imagem='m0001', repete='m0006', motivo='Ciclo'))
        with self.assertRaises(ValueError):
            self.ler()

    def test_relatorio_conta_tipos_sem_pedir_pais_aos_obitos(self):
        self.ler()
        resultados, relatorio = s8.gerar(self.raiz)
        self.assertEqual(relatorio['por_tipo'], dict(batismo=dict(confirmados=1, pendentes=0),
                          obito=dict(confirmados=2, pendentes=0), casamento=dict(confirmados=1, pendentes=1)))
        self.assertEqual(relatorio['coincidencias_nao_fundidas'], [])
        self.assertEqual(set(resultados), {'dados_s8.js', 'assentos_s8.ged', 'dados/assentos_s8_revisao.json'})

    @unittest.skipUnless(shutil.which('node'), 'Node necessário para executar o suplemento JS')
    def test_js_preserva_base_indices_e_aplicacao_unica(self):
        suplemento, aplicados, _ = s8.construir(self.ler())
        js = s8.gerar_js(suplemento, [a['id'] for a in aplicados])
        verificacao = r'''
const assert = require('node:assert/strict');
global.window = {ARVORE: {p: [['Base']], f: [[-1, -1, '', '', []]]}};
const base = JSON.stringify(window.ARVORE);
const js = INPUT;
eval(js);
const D = window.ARVORE;
assert.equal(D.p.length, 8); assert.equal(D.f.length, 3);
assert.equal(JSON.stringify({p: D.p.slice(0,1), f: D.f.slice(0,1)}), base);
D.p.slice(1).forEach((p,j) => {
  const i=j+1;
  if(p[6]>=0) assert.ok(D.f[p[6]][4].includes(i));
  p[7].forEach(fi => assert.ok(D.f[fi][0]===i || D.f[fi][1]===i));
});
D.f.slice(1).forEach((f,j) => {
  const fi=j+1;
  [f[0], f[1]].filter(i => i >= 0).forEach(i => assert.ok(D.p[i][7].includes(fi)));
  f[4].forEach(i => assert.equal(D.p[i][6], fi));
});
const antes = JSON.stringify(D); eval(js); assert.equal(JSON.stringify(D), antes);
'''.replace('INPUT', json.dumps(js))
        subprocess.run(['node'], input=verificacao, text=True, check=True, capture_output=True)


if __name__ == '__main__':
    unittest.main()
