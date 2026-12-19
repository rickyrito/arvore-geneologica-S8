# Casamentos 00005 — leitura integral concluída

Atualizado em 10/12/2026. Comunicar em português. Duplicado de 1863 do registo de casamentos do Soito, referência `PT/ADGRD/PRQ/PSBG33/002/00005`, com 32 imagens de página única. Transcrição `fontes/S8/transcricoes/C00005-1863.json`; IDs `S8-C00005-mNNNN-e-NN`. As imagens estão no repositório irmão `arvore-geneologica-S8`, em `fontes/S8/RegistosDeCasamentos/PT-ADGRD-PRQ-PSBG33-002-00005/`.

## Estado e retoma

A leitura integral de 10/12/2026 leu no original os 19 termos do livro, com a página inteira e recortes ampliados, sem OCR. Resultado: **19 entradas, 18 casamentos confirmados e 1 pendente** (o n.º 3).

Segue as regras dos livros [00001](RETOMAR_C00001.md) a [00004](RETOMAR_C00004.md): cada confirmado guarda os nubentes, o dia e os pais que o termo nomeia. Idades, estados, ofícios, dispensas, testemunhas e assinaturas ficam na nota, sem pessoas criadas. Entram no suplemento **106 pessoas e 53 núcleos**:

- 36 nubentes e 70 pais (no n.º 1 o vigário escreve «seus pais ignoro» para o noivo, de Alfaiates);
- 18 núcleos de casamento, com data;
- 35 núcleos de pais, sem data.

Não repetir os confirmados.

## O livro

- **Princípio:** `m0001` é a capa («1863 / Soito / Livro dos Casamentos», com a carta de cores) e `m0002` está em branco. `m0003` (folha 1) tem o termo de abertura do arcipreste Manuel Marques da Cunha Galliano (Vila Boa, 6 de janeiro de 1863), ao abrigo do decreto de 2 de abril de 1862, com a ressalva «A emenda diz — Casamentos — Galliano»; `m0004` está em branco.
- **Assentos:** do n.º 1, em `m0005` (12 de janeiro), ao n.º 19, em `m0026`–`m0028` (14 de dezembro de 1863). Todos são do vigário João António Monteiro, com a fórmula curta (sem hora nem avós) e «fiz em duplicado».
- **Fim:**
  - `m0028` (folha 13v) tem o fim do n.º 19 e o visto do arcipreste Galliano (Vila Boa, 24 de maio de 1864). Nota que faltam as naturalidades dos pais nos n.os 1 a 10, que o n.º 1 não diz onde o noivo foi baptizado nem quem foram os pais, e que há emendas não ressalvadas. Conclui que, «com pequenas diferenças», os assentos estão conformes com os do duplicado;
  - `m0029` (folha 14) está rubricada e em branco;
  - `m0030` tem o termo de encerramento: catorze meias folhas, de 6 de janeiro de 1863, «Termos e rubricas — 220 r.»;
  - `m0031`–`m0032` são as capas, em branco.
- **Intervalo:** as datas vão de 12/01/1863 a 14/12/1863, como no catálogo; não há `intervalo_corrigido`.
- **Ordem:** os termos começam quase sempre a meio de uma página. A `ordem` conta só os inícios novos de cada página.

## Leitura

A mão é a do vigário Monteiro: o C maiúsculo parece um l, o c parece um e («Maleata» é **Malcata**), o s/z parece um r («Luira» é Luísa, «Ambrorio» é **Ambrósio**), «nc» parece «ss» e o S maiúsculo parece um L.

Dados de cada termo:

- **n.º 3 (pendente):** Bernardo de Oliveira e Isabel Gonçalves de Matos. A mãe da noiva é «Ana Vaz da Furriella», e o apelido Furriel num progenitor deixa o termo pendente.
- **n.º 5:** os pais do noivo, Manuel Gonçalves de Matos e Ana Vaz, têm os nomes dos pais da noiva do n.º 3, sem «da Furriella». Ficam sem fusão.
- **Irmãos (sem fusão):** os noivos dos n.os 3 e 6 (filhos de Manuel de Oliveira e Luísa Carrilha), dos n.os 8 e 14 (filhos de Manuel Garcia Foigueiro e Maria Malcata) e dos n.os 12 e 15 (filhos de Manuel Lourenço Logrado e Isabel Martins).
- **Homónimos (sem fusão):** as três Maria Pereira dos n.os 1 e 2 (a mãe da noiva do n.º 1, a mãe do noivo e a noiva do n.º 2); o Manuel Carrilho pai da noiva do n.º 10 e o noivo do n.º 13; os dois José Nunes Alfaiate dos n.os 14 e 16.
- **Foigueiro:** o apelido dos n.os 8 e 14 escreve-se «Foigeiro», «Foiguiro» e «Foi-gueiro»; fica **Foigueiro**, com nota (noutros livros é Fogueiro).
- **Alfaiate:** «Alffaiata» num homem (pai da noiva do n.º 14, noivo e pai do n.º 16) fica **Alfaiate**, como no livro 00001; nas mulheres mantém-se Alfaiata.
- **n.º 13:** a mãe da noiva lê-se num recorte «Luira Car-/rilha»: fica **Luísa Carrilha**.
- **n.º 16:** a mãe da noiva escreve-se «Maria Manaz»; fica **Maria Mana**, como no livro 00001.
- **n.º 19:** casamento perante o padre José Nunes, com licença do vigário, que serve de testemunha.

## Comparação com o blog

O blog (`dados/casamentos.csv`) tem as 19 linhas de 1863, com os mesmos nubentes, pais e idades. As diferenças são só de grafia, e a leitura final é sempre a do livro:

- **Lourenço** → **Lourença** (noiva do n.º 1), **Carrilho** → **Carrilha** (noiva do n.º 10 e mãe da noiva do n.º 13), **Sancho** → **Sancha**, **Monteiro** → **Monteira** e **Russo** → **Ruço/Ruça**: mantêm-se as formas escritas;
- **Foijeiro** → **Foigueiro**;
- **Ilário** → **Hilário**;
- no n.º 10, o blog omite a mãe do noivo, **Maria Garcia**, que está no original.

## Validação e totais

- **Gerador e testes:** gerador e `--check` coerentes; 22 testes OK; design sem violações nem avisos.
- **Verificação Node** contra o `dados_s8.js` anterior:
  - as 18 094 pessoas S8 anteriores estão iguais;
  - entraram +18 assentos, +106 pessoas e +53 núcleos, todos com IDs `S8-C00005-…`;
  - os 18 confirmados foram conferidos com nubentes, data, núcleo do casamento e os 70 pais nomeados;
  - o único erro de reciprocidade (874) já existia antes deste livro.
- **Relatório:** os casamentos confirmados do S8 passam de 307 a 325, e os pendentes de 83 a 84. Entram 46 coincidências de nomes com a base, sem fusão: 13 de nubentes, 15 de pais do noivo e 18 de pais da noiva.

Totais dos quarenta e sete livros: **8111 entradas, 5897 confirmadas e 2214 pendentes**. Suplemento: **18 200 pessoas e 6350 núcleos**. Aplicação: **40 407 pessoas, 15 603 famílias e 5897 assentos S8**.

## Revisão dos pendentes (19/12/2026)

Com autorização do utilizador («podes promover, no entanto tiramos as dúvidas com o ti carlos»). Cada pendente foi revisto a partir da leitura e das dúvidas da leitura integral, com a página e recortes ampliados onde foi preciso, sem OCR. Os nomes duvidosos foram comparados com os batismos, casamentos e óbitos do S8 da mesma família. Promove-se quando os nomes e a data se leem e o nome duvidoso tem apoio no S8; quando o corpo e o S8 divergem, vale o corpo, salvo lapso evidente, e a dúvida vai para o Carlos. As datas que não se leem, os duplicados e os nomes sem apoio ficam pendentes. As leituras que dependem de comparação ficam na nota de cada termo e na lista de perguntas ao Carlos (`~/dev/leitura-c1-trabalho/perguntas_carlos.xlsx`). Decisões em `~/dev/leitura-c1-trabalho/rev_cpq_dec.py`.

Nenhum promovido: o n.º 3 é da família Furriel e fica pendente à espera da decisão de conjunto sobre o apelido (pergunta na folha «Apelidos» da lista do Carlos).

Estado depois da revisão: **18 confirmadas e 1 pendentes**.

## Casamentos Furriel (19/12/2026)

Por decisão do utilizador («promove os casamentos Furriel como nos batismos»), os termos que ficaram pendentes só pelo apelido da família (Furriel, Furriela, do Furriel, Vaz da Furriela; escrito Turiel, Tarriel, Farriel, Forriel, Feriel, Furiel) foram promovidos, com o apelido normalizado como nos batismos promovidos (a forma feminina Furriela fica quando o termo a escreve). As outras regras mantêm-se: datas fora da ordem do livro e progenitores só com o nome próprio ficam pendentes, e os complementos inseguros ficam fora do nome, na nota. As dúvidas vão para a lista de perguntas ao Carlos (`~/dev/leitura-c1-trabalho/perguntas_carlos.xlsx`). Decisões em `~/dev/leitura-c1-trabalho/rev_furriel_cas_dec.py`.

Promovido o n.º 3 (31/01/1863), casamento de Bernardo de Oliveira com Isabel Gonçalves de Matos.

Estado depois da revisão: **19 confirmadas e 0 pendentes**.
