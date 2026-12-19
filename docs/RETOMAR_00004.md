# Livro 00004 — revisão integral concluída

Atualizado em 05/12/2026. Comunicar em português. Batismos do Soito de 1877, referência `PT/ADGRD/PRQ/PSBG33/001/00004`. O catálogo cobre 04/01/1877 a 29/12/1877 e reúne 38 imagens. Transcrição `fontes/S8/transcricoes/N00004-1877.json`; IDs `S8-N00004-…`. [Catálogo e originais no Digitarq](https://digitarq.arquivos.pt/documentDetails/60b7925108d0417395f17dac5d4b1d7e) · [Originais no repositório](../fontes/S8/RegistosDeNascimentos/PT-ADGRD-PRQ-PSBG33-001-00004)

## Estado e retoma

A revisão integral de 05/12/2026 releu no original os 62 assentos, com a página inteira e recortes ampliados, sem OCR. Resultado: **62 entradas, 55 batismos confirmados e 7 pendentes**. Dos confirmados, 54 têm nascimento expresso. Com a regra dos santos óleos de 06/12/2026, o livro fica com **56 confirmados (55 com nascimento expresso) e 6 pendentes**. A integração acrescentou **165 pessoas e 55 núcleos** ao suplemento S8.

**Regra dos santos óleos (06/12/2026).** Um termo que só regista os santos óleos a uma criança batizada antes em casa, sem o dia desse batismo, confirma-se com a data dos óleos (`data_santos_oleos`), se ela e os campos essenciais forem legíveis; o batismo fica «antes de» essa data, também no GEDCOM (`BEF`), e a data dos óleos não se copia para o batismo. A promoção usou a leitura revista anterior, sem nova leitura do original. Confirma-se o n.º 4 (m0008-e-02, Isabel da Piedade, filha de Manuel Garcia de Carvalho e Maria Antónia Gomes): os santos óleos (13/01/1877) caem no livro, e o batismo pelo reverendo João Antunes, a 29/12/1876, anterior ao catálogo, guarda-se com a data própria. A exposta Maria dos Anjos continua pendente, sem pais.

As imagens `m0001`–`m0006` contêm a capa, o termo de abertura e páginas pautadas em branco. O primeiro assento começa em `m0007`. O último, n.º 62, começa em `m0033` e termina em `m0034`, onde está também o visto do arcipreste, de 1878. `m0035` contém o termo de encerramento e `m0036`–`m0038` não contêm assentos. Os termos repartidos entre imagens contam uma única vez.

Os 7 pendentes só avançam com nova evidência, por exemplo o duplicado do livro ou outra fonte. Não repetir os confirmados.

## Revisão de 05/12/2026

O escrivão é o vigário Manuel Nunes Garcia. Escreve z como r («Ambrorio», «onre», «dore», «quinre», «dezacete», «dezaceis»). O N maiúsculo parece «et» ou «Ca» (Nunes, Nabeiro, Nicolau) e o F parece T. O corpo prevalece sobre a margem.

### Pendentes

| N.º | Imagem | Motivo |
|---|---|---|
| 4 | m0008 | Isabel da Piedade: santos óleos em 13/01/1877. O batismo, pelo reverendo João Antunes em 29/12/1876, é anterior ao catálogo. |
| sem número (entre 4 e 6) | m0008–m0009 | Maria dos Anjos, exposta na roda do Sabugal: santos óleos em 20/01/1877, batismo no Sabugal em 03/09/1876, sem pais. |
| 6 | m0009 | Maria do Carmo: apelido da mãe escrito «Jarus» na margem e no corpo, com a inicial do corpo emendada. Não se normaliza para Jesus. |
| 9 | m0010–m0011 | Eufémia Gomes: batismo de 02/05/1850 lançado em 05/02/1877 por autorização do vigário-geral. |
| 35 | m0022 | Manuel: «de Meirinho», no nome do pai, está escrito sobre outras letras, sem ressalva. |
| 45 | m0026 | Isabel: um traço atravessa «Garcia da Nabais» no nome da mãe; a margem diz só «Maria Garcia». |
| 56 | m0031 | Maria: o dia do batismo, «nove», está escrito sobre outra palavra, sem ressalva. |

### Decisões a notar

- N.º 46 (Manuel António, m0026–m0027): confirmado sem data de nascimento. O corpo diz «vinte e oito do dicto mez e anno», o que, com o batismo a 01/10/1877, poria o nascimento depois do batismo.
- N.º 19: mantêm-se «Caciano» e «Himídio», escritos assim na margem e no corpo. Himídio Nunes é avô paterno neste assento e avô materno nos n.os 28 e 44.
- N.º 18: o traço sobre «Loura» é a perna do f da linha de cima, não uma emenda.
- N.º 60: «Fojeira» (margem e corpo) normalizou-se em 08/12/2026 como **Fogeira**, a grafia atual do apelido e a do B3 e do B4, sem a igualar a Foiqueira. Os avós maternos, Paulo Nunes «Fojeiro» e Luísa Antunes, são o casal Paulo Nunes Fogeiro e Luísa Antunes do B4 (1838 e 1842). Ver [a decisão sobre Fogeiro](RETOMAR_00009.md#tolda-e-fogeiro-decisão-de-08122026).
- Normalizações, com a forma escrita guardada na nota: Lianor → Leonor, Ambrozio → Ambrósio, Barbora → Bárbara, Forriel → Furriel, Piadade → Piedade, Affaiata → Alfaiata, Felipe → Filipe.
- Averbamentos marginais posteriores (casamentos, óbitos, cédulas, «Morto») não criam eventos. Os homónimos não se fundem, por exemplo os pais Manuel Nunes de Marcos dos n.os 38 e 62 ou a Eufémia Gomes do n.º 9 e a mãe do n.º 55.

### Validação e totais

Gerador e `--check` coerentes; 11 testes OK; design sem violações nem avisos; `git diff --check` limpo. Verificação Node contra o `dados_s8.js` anterior: base e S8 anterior intactos (9880 pessoas S8 iguais por fonte). Os 55 assentos novos têm nome, batismo, nascimento e pais conferidos, os 7 pendentes ficam fora da árvore, e a reciprocidade e o carregamento duplo estão OK.

Totais dos oito livros: **5454 entradas, 3403 confirmadas e 2051 pendentes**. Suplemento **10 045 pessoas/3342 núcleos**. Aplicação **32 252 pessoas/12 595 famílias**.

## Inventário preliminar (01/12/2026)

A primeira leitura visual percorreu as 38 imagens e está guardada em `leitura_anterior` em cada assento da transcrição. Inventariou 62 assentos, dos quais 59 referem batismos de 1877. Em 60 leu datas de nascimento completas; uma requeria esclarecimento (n.º 46) e num caso não está indicada (Maria dos Anjos, entre os n.os 4 e 6). A revisão de 05/12/2026 prevalece sobre esta tabela.

### Assentos do inventário

| N.º no livro | Nome | Nascimento | Batismo | Imagem | Observação |
|---:|---|---|---|---|---|
| 1 | Luísa | 31/12/1876 | 04/01/1877 | m0007 |  |
| 2 | João | 01/01/1877 | 07/01/1877 | m0007 |  |
| 3 | Carolina Augusta | 06/01/1877 | 13/01/1877 | m0008 | «Segunda deste nome». |
| 4 | Isabel da Piedade | 19/12/1876 | 29/12/1876 | m0008 | Santos óleos em 13/01/1877. |
| entre 4 e 6 | Maria dos Anjos | — | 03/09/1876 | m0008–m0009 | Exposta na roda do Sabugal. Santos óleos em 20/01/1877. Sem número visível. |
| 6 | Maria do Carmo | 04/01/1877 | 20/01/1877 | m0009 |  |
| 7 | Manuel | 05/01/1877 | 21/01/1877 | m0009–m0010 |  |
| 8 | Narciso | 26/01/1877 | 28/01/1877 | m0010 |  |
| 9 | Eufémia Gomes | 24/04/1850 | 02/05/1850 | m0010–m0011 | Assento lançado em 05/02/1877 por autorização do vigário-geral. |
| 10 | José | 07/02/1877 | 12/02/1877 | m0011 |  |
| 11 | António José | 09/02/1877 | 12/02/1877 | m0011 |  |
| 12 | José Augusto | 15/02/1877 | 18/02/1877 | m0011–m0012 |  |
| 13 | Manuel | 15/02/1877 | 20/02/1877 | m0012 |  |
| 14 | José | 13/02/1877 | 20/02/1877 | m0012–m0013 | «Segundo deste nome». |
| 15 | João | 20/02/1877 | 04/03/1877 | m0013 |  |
| 16 | Manuel | 05/03/1877 | 11/03/1877 | m0013–m0014 |  |
| 17 | Maria | 20/03/1877 | 01/04/1877 | m0014 |  |
| 18 | Lourenço | 24/03/1877 | 01/04/1877 | m0014–m0015 |  |
| 19 | Caciano | 24/03/1877 | 01/04/1877 | m0015 | Grafia do nome por reconferir. |
| 20 | José | 29/03/1877 | 03/04/1877 | m0015 |  |
| 21 | José | 04/04/1877 | 08/04/1877 | m0016 |  |
| 22 | Isabel Maria | 31/03/1877 | 08/04/1877 | m0016 |  |
| 23 | Isabel | 17/04/1877 | 22/04/1877 | m0016–m0017 |  |
| 24 | Piedade | 15/04/1877 | 22/04/1877 | m0017 |  |
| 25 | Ana | 04/05/1877 | 06/05/1877 | m0017–m0018 |  |
| 26 | José | 05/05/1877 | 13/05/1877 | m0018 |  |
| 27 | José da Ascensão | 10/05/1877 | 16/05/1877 | m0018–m0019 |  |
| 28 | Maria dos Anjos | 14/05/1877 | 21/05/1877 | m0019 |  |
| 29 | José Maria | 24/05/1877 | 27/05/1877 | m0019 |  |
| 30 | Maria | 29/05/1877 | 04/06/1877 | m0019–m0020 |  |
| 31 | Maria | 28/05/1877 | 04/06/1877 | m0020 |  |
| 32 | Isabel | 02/06/1877 | 10/06/1877 | m0020–m0021 |  |
| 33 | António José | 14/06/1877 | 24/06/1877 | m0021 |  |
| 34 | José | 05/07/1877 | 15/07/1877 | m0021 |  |
| 35 | Manuel | 28/07/1877 | 05/08/1877 | m0022 |  |
| 36 | Maria dos Anjos | 07/08/1877 | 15/08/1877 | m0022 |  |
| 37 | Maria da Conceição | 11/08/1877 | 19/08/1877 | m0022–m0023 | «Primeira deste nome». |
| 38 | Esperança | 12/08/1877 | 25/08/1877 | m0023 |  |
| 39 | Narciso | 17/08/1877 | 26/08/1877 | m0023–m0024 |  |
| 40 | Maria Augusta | 17/08/1877 | 26/08/1877 | m0024 |  |
| 41 | Benedita | 02/09/1877 | 05/09/1877 | m0024–m0025 |  |
| 42 | Maria | 09/09/1877 | 30/09/1877 | m0025 |  |
| 43 | Maria Augusta | 24/09/1877 | 30/09/1877 | m0025–m0026 |  |
| 44 | Maria dos Anjos | 23/09/1877 | 30/09/1877 | m0026 |  |
| 45 | Isabel | 21/09/1877 | 30/09/1877 | m0026 |  |
| 46 | Manuel António | Dia 28, mês por confirmar | 01/10/1877 | m0026–m0027 | O texto diz «vinte oito do dicto mez e anno», mas a remissão para outubro colocaria o nascimento depois do batismo. Reconferir no original ou no duplicado. |
| 47 | Rosária | 17/09/1877 | 01/10/1877 | m0027 |  |
| 48 | Manuel | 30/09/1877 | 14/10/1877 | m0027–m0028 |  |
| 49 | Narciso Augusto | 05/10/1877 | 14/10/1877 | m0028 |  |
| 50 | José | 12/10/1877 | 18/10/1877 | m0028–m0029 |  |
| 51 | Ana | 13/10/1877 | 21/10/1877 | m0029 |  |
| 52 | Maria da Luz | 24/10/1877 | 01/11/1877 | m0029 |  |
| 53 | Maria José | 08/11/1877 | 18/11/1877 | m0029–m0030 | «Primeira deste nome». |
| 54 | Maria | 20/11/1877 | 30/11/1877 | m0030 |  |
| 55 | António José | 21/11/1877 | 02/12/1877 | m0030–m0031 |  |
| 56 | Maria | 06/12/1877 | 09/12/1877 | m0031 |  |
| 57 | Manuel António | 04/12/1877 | 09/12/1877 | m0031–m0032 |  |
| 58 | Bernardo | 25/11/1877 | 16/12/1877 | m0032 | «Segundo deste nome». |
| 59 | Júlio | 02/12/1877 | 25/12/1877 | m0032–m0033 |  |
| 60 | Luísa | 07/12/1877 | 25/12/1877 | m0033 |  |
| 61 | Manuel António | 17/12/1877 | 26/12/1877 | m0033 | |
| 62 | Isabel Maria | 19/12/1877 | 29/12/1877 | m0033–m0034 | Último assento do livro. |

## Revisão dos pendentes (19/12/2026)

Com autorização do utilizador («podes promover, no entanto tiramos as dúvidas com o ti carlos»). Cada pendente foi revisto a partir da leitura e das dúvidas da leitura integral, com a página e recortes ampliados onde foi preciso, sem OCR. Os nomes duvidosos foram comparados com os batismos, casamentos e óbitos do S8 da mesma família. Promove-se quando os nomes e a data se leem e o nome duvidoso tem apoio no S8; quando o corpo e o S8 divergem, vale o corpo, salvo lapso evidente, e a dúvida vai para o Carlos. As datas que não se leem, os duplicados e os nomes sem apoio ficam pendentes. As leituras que dependem de comparação ficam na nota de cada termo e na lista de perguntas ao Carlos (`~/dev/leitura-c1-trabalho/perguntas_carlos.xlsx`). Decisões em `~/dev/leitura-c1-trabalho/rev_npq_dec.py`.

Promovidos 5: n.º 6 (Maria do Carmo, 20/01/1877), n.º 9 (Eufémia, 02/05/1850; suprimento), n.º 35 (Manuel, 05/08/1877), n.º 45 (Isabel, 30/09/1877), n.º 56 (Maria, 09/12/1877). Fica pendente: termo sem número (exposta sem pais).

Estado depois da revisão: **61 confirmadas e 1 pendentes**.
