# Casamentos 00006 — leitura integral concluída

Atualizado em 10/12/2026. Comunicar em português. Registo de casamentos do Soito de 1864, referência `PT/ADGRD/PRQ/PSBG33/002/00006`, com 14 imagens de página única. Transcrição `fontes/S8/transcricoes/C00006-1864.json`; IDs `S8-C00006-mNNNN-e-NN`. As imagens estão no repositório irmão `arvore-geneologica-S8`, em `fontes/S8/RegistosDeCasamentos/PT-ADGRD-PRQ-PSBG33-002-00006/`.

## Estado e retoma

A leitura integral de 10/12/2026 leu no original os 6 termos do livro, com a página inteira e recortes ampliados, sem OCR. Resultado: **6 entradas, 6 casamentos confirmados e nenhum pendente**.

Segue as regras dos livros [00001](RETOMAR_C00001.md) a [00005](RETOMAR_C00005.md). Entram no suplemento **36 pessoas e 18 núcleos**: 12 nubentes, 24 pais, 6 núcleos de casamento com data e 12 núcleos de pais sem data. Não repetir os confirmados.

## O livro

- **Princípio:** `m0001` (folha 1) tem o título «Soito 1864 / Casamentos», a carta de cores e o termo de abertura do arcipreste Manuel Marques da Cunha Galliano (Vila Boa, 24 de janeiro de 1864); `m0002` está em branco.
- **Assentos:** do n.º 1, em `m0003` (3 de fevereiro), ao n.º 6, em `m0009`–`m0011` (12 de setembro de 1864). Os três primeiros são do mesmo dia. Todos são assinados pelo vigário João António Monteiro, sem hora nem avós; ao contrário de 1863, dão a naturalidade dos pais. Cada termo diz «lavrei em duplicado este assento».
- **Fim:**
  - `m0011` (folha 6) tem o fim do n.º 6 e o visto do arcipreste Galliano (Vila Boa, 20 de maio de 1865): no n.º 1 falta o lugar do falecimento do primeiro marido da noiva, e no n.º 3 o concelho e a diocese da nubente; no mais, os assentos estão conformes com o decreto de 2 de abril de 1862 e com o duplicado;
  - `m0012` tem o termo de encerramento: seis meias folhas, de 24 de janeiro de 1864, «Termos e rubricas — 140 r.»;
  - `m0013` está rubricada «7 / Galliano» e em branco, embora o encerramento conte seis meias folhas; `m0014` está em branco.
- **Intervalo:** as datas vão de 03/02/1864 a 12/09/1864, como no catálogo; não há `intervalo_corrigido`.

## Leitura

A mão segue as particularidades do vigário Monteiro: «loreeiro» é **Corceiro** (o C maiúsculo parece um l e o c parece um e), «Ambrorio» é **Ambrósio**, «Luira» é Luísa e «Quadraraes» é **Quadrazais**.

- **n.os 1 e 2:** as testemunhas do n.º 1 são Manuel Martins Corceiro, solteiro, e Manuel Manso Lucas, casado: o noivo e o pai da noiva do n.º 2, casados no mesmo dia.
- **n.º 3:** a mãe da noiva, **Maria Pires**, é natural da Quinta do Ourendo, freguesia de Quadrazais.
- **n.º 5:** a noiva escreve-se «Martella»: fica **Maria Gonçalves Martela**, forma feminina mantida; a mãe escreve-se «Luira d'Amaral» e fica **Luísa de Amaral**. O termo não diz o estado do noivo.
- **n.º 6:** a testemunha Domingos Nunes Dias, viúvo, tem o nome do pai do noivo; fica sem fusão.

## Comparação com o blog

O blog (`dados/casamentos.csv`) tem as 6 linhas de 1864, com os mesmos nubentes, pais, idades e testemunhas. As diferenças são:

- no n.º 3, o blog deixa em branco a mãe da noiva, que o original dá como **Maria Pires**;
- no n.º 5, o blog escreve Martelo para a noiva; o termo escreve **Martela** («Martella»), que se mantém.

## Validação e totais

- **Gerador e testes:** gerador e `--check` coerentes; 22 testes OK; design sem violações nem avisos.
- **Verificação Node** contra o `dados_s8.js` anterior:
  - as 18 200 pessoas S8 anteriores estão iguais;
  - entraram +6 assentos, +36 pessoas e +18 núcleos, todos com IDs `S8-C00006-…`;
  - os 6 confirmados foram conferidos com nubentes, data, núcleo do casamento e os 24 pais;
  - o único erro de reciprocidade (874) já existia antes deste livro.
- **Relatório:** os casamentos confirmados do S8 passam de 325 a 331; os pendentes ficam em 84. Entram 18 coincidências de nomes com a base, sem fusão: 4 de nubentes, 9 de pais do noivo e 5 de pais da noiva.

Totais dos quarenta e oito livros: **8117 entradas, 5903 confirmadas e 2214 pendentes**. Suplemento: **18 236 pessoas e 6368 núcleos**. Aplicação: **40 443 pessoas, 15 621 famílias e 5903 assentos S8**.
