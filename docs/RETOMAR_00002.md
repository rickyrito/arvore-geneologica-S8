# Livro 00002: revisão dirigida concluída em 1860; retomar em 1861

Atualizado em 03/12/2026. Comunicar em português. `PT-ADGRD-PRQ-PSBG33-001-00002`, catálogo 08/01/1860–13/12/1869, 652 imagens. Transcrição: `fontes/S8/transcricoes/N00002-1860-1869.json`; IDs `S8-N00002-…`.

## Estado

Inventário m0001–m0652 completo: **502 entradas, 30 confirmadas e 472 pendentes**. A revisão dirigida de 03/12/2026 percorreu todo o ano de 1860 (n.os 1–39, m0007–m0057): **27 promoções e 9 pendentes** com leitura e dúvidas atualizadas, além dos três confirmados de 29/11 (m0009–m0011). Os 36 objetos alterados têm snapshots integrais em `revisoes[1]`. Todos os 30 confirmados têm nascimento expresso, com frase de evidência. m0057 fecha 1860 com o visto de correição.

**Retomar em 1861, a partir de m0058.** Entradas pendentes por ano: 1861 40; 1862 61; 1863 41; 1864 66; 1865 46; 1866 56; 1867 39; 1868 63; 1869 51.

## Pendentes de 1860 (9), com dúvidas específicas no JSON

- **Nomes inseguros ou sobrescritos:** m0007-e-01 (nome da mãe «Filirar/Felira da Gomes» não fixado), m0008-e-01 (pai José Antunes Grigó?/Grijó?), m0037-e-01 (nome próprio da mãe reescrito), m0043-e-01 (nome «João» escrito sobre outra palavra; pai Modesto Nunes Dias).
- **Santos óleos após batismo doméstico sem data:** m0024-e-01, m0027-e-01, m0030-e-01.
- **Suprimento fora do catálogo:** m0019-e-01 (batismo de 30/11/1837, lavrado em 02/05/1860).
- **Assento sem efeito:** m0050-e-01 (n.º 35, Isabel, filha de Bernardo Antunes e Maria Luís) foi declarado sem efeito à margem e retificado pelo **n.º 62 de 1861**. Ao rever 1861, confirmar a criança só por esse novo assento.

## Critérios e grafias deste escrivão

- Leitura visual da página e de recortes ampliados, **sem OCR**. A margem não prevalece sobre o corpo; no n.º 34, a margem diz novembro e o corpo dezembro, e prevalece o corpo.
- João António Monteiro escreve z e s como r: «trer/trez» = três; «trere» = treze; «derasseis» = dezasseis; «deroito» = dezoito; «Var» = Vaz; «Jerus» = Jesus; «Dorembro» = Dezembro. «Pirerª» = Pereira (comparado com «Pire/ra» em 00001 m0086), distinto de «Piris» = Pires. «Calado», com l alto, distingue-se de «carado» = casado.
- Retoques a tinta escura que só reforçam a palavra original («mas|culino», «femi|nino», vogais de «filho legítimo») não impedem a confirmação quando nome e sexo concordam. Nomes sobrescritos sobre outra palavra ficam pendentes.
- Ofícios ligados ao nome sem vírgula (almocreve, jornaleiro) ficam na nota; não entram no nome do pai. Gatteiro/Gatteira é apelido: normalizado Gateiro no campo do pai e conservado como escrito nas notas.
- Correções relevantes face à primeira leitura:
  - n.º 31: Narciso, filho de José Soares e Ana Fernandes; a primeira leitura dava Maria.
  - n.º 34: pais Bernardo Pereira e Isabel Garcia; José Garcia é o celebrante, não o pai.
  - n.º 37: José Luís, filho de Manuel Nunes e Maria Martins.
  - n.º 38: pai Bernardo Vaz.
  - Vários dias de nascimento retificados em ampliação: n.os 7, 8, 19, 23, 25, 27, 29, 31, 33, 36 e 38.
- Homónimos e famílias aparentadas não fundidos. Exemplos: Diamantino Rodrigues e Maria Martins André são avós nos n.os 27 e 28; Manuel Nunes e Ângela Gonçalves aparecem nos n.os 28 e 37.

## Casos que exigem atenção nos anos seguintes

- m0239: termo de visita com emendas relativas a 1863; reconferir antes de confirmar esse ano.
- m0272–m0273: Cândida e Francisco Manuel, mesmos pais aparentes; não fundir nem declarar gémeos sem prova.
- m0284–m0285: Bernardo e Manuel Martins, declaração de gémeos; batismo doméstico e óleos separados, leitura ainda pendente.
- m0347: Maria Filismina; nascimento em Aldeia da Ponte e batismo no Soito, naturalidades parentais a reconferir.
- m0406–m0407, m0444, m0555 e m0641: suprimentos de batismos anteriores ao intervalo do catálogo (1836, 1833, 1837, 1834 e 1832, hipóteses). Não usar a data de redação como data de batismo.
- m0529: ano do nascimento provisoriamente lido 1867, cerimónia de 1868; não corrigir pela sequência.
- m0534/m0536: José Aires/Ana Garcia Aires, mesma filiação e nascimento aparentes; relação ainda não confirmada.
- m0540: vários averbamentos posteriores; não criar eventos sem leitura integral.
- m0573–m0596: folhas em branco; m0597 encerramento de 1868, m0599 abertura de 1869. m0647 fecha o n.º 51 e contém visto de 22/05/1870; m0648 termo de folhas; m0649–m0652 guardas/contracapa.

## Validação deste lote

Gerador e `--check` coerentes; 11 testes OK; design sem violações/avisos; `git diff --check` limpo. Verificação node contra HEAD:
- base 22 207/9253 intacta;
- 8680 pessoas S8 anteriores iguais por fonte;
- famílias recíprocas;
- amostras de novos confirmados com nascimento e batismo;
- pendentes não integrados;
- carregamento duplo idempotente.

Totais dos sete livros: **5392 entradas, 2975 confirmadas e 2417 pendentes**. Suplemento **8761 pessoas/2914 núcleos**. Aplicação **30 968 pessoas/12 167 famílias**. Cache **78**.

Originais só de consulta: `/Users/ricardorito/dev/arvore-geneologica-S8/fontes/S8/RegistosDeNascimentos/PT-ADGRD-PRQ-PSBG33-001-00002/`. Não copiar imagens para o repositório. Só confirmados entram na árvore.
