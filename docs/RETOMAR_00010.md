# Livro 00010 — leitura integral concluída

Atualizado em 08/12/2026; correção de 19/12/2026 no n.º 39. Comunicar em português. Batismos do Soito de 1883, referência `PT/ADGRD/PRQ/PSBG33/001/00010`, com 62 imagens. Transcrição `fontes/S8/transcricoes/N00010-1883.json`; IDs `S8-N00010-…`. As imagens estão no repositório irmão `arvore-geneologica-S8`, em `fontes/S8/RegistosDeNascimentos/PT-ADGRD-PRQ-PSBG33-001-00010/`. Têm resolução baixa (cerca de 940 × 1500) e não há cópia melhor.

## Estado e retoma

A leitura integral de 08/12/2026 leu no original os 71 termos, com a página inteira e recortes ampliados, sem OCR. Não havia leitura anterior. Resultado: **71 entradas, 67 batismos confirmados e 4 pendentes**. Um confirmado fica sem nascimento (n.º 50): o dia está emendado. A integração acrescentou **201 pessoas e 67 núcleos** ao suplemento S8 (todos os confirmados têm pai e mãe).

As imagens `m0001`–`m0006` são a capa, a guarda, uma página com «1883», páginas em branco e o rosto com o termo de abertura do pároco (`m0005`, Soito, 1 de Janeiro de 1883, «em virtude do artigo 9.º das instrucções de 4 de Novembro de 1882»). O primeiro assento começa em `m0007`. O último, n.º 71, acaba em `m0053`, com o visto do arcipreste («Vistos e conf. Estão regulares», 22 de Janeiro de 1884). `m0054`–`m0057` e `m0059`–`m0060` estão em branco. `m0058` tem o termo de encerramento do pároco («trinta e duas folhas rubricadas com o appellido de Garcia», 1 de Janeiro de 1883). `m0061` é a guarda e `m0062` a contracapa. Os termos repartidos entre imagens contam uma única vez. A `ordem` conta só os inícios novos de cada página.

Os pendentes só avançam com nova evidência ou com uma decisão de conjunto (ver abaixo). Não repetir os confirmados.

## Intervalo do catálogo corrigido

O registo do catálogo (`registo.json`) dá este livro como indo de 1883-12-02 a 1883-12-31. É um engano: o termo de abertura e o de encerramento são de 01/01/1883, o primeiro batismo é de 02/01/1883 e o último termo de 31/12/1883. Com o intervalo do catálogo, o gerador recusava todos os batismos de Janeiro a Novembro.

O registo do catálogo não se editou (o RETOMAR do B4 pede que não se altere o catálogo para forçar integrações). Em vez disso, a transcrição declara `intervalo_corrigido` (01/01/1883 a 31/12/1883) com o motivo, e o gerador valida as datas nesse intervalo. É a regra 13 do [ARCHITECTURE](ARCHITECTURE.md), criada com este livro, com teste de regressão e commit próprio. Os suprimentos de batismos antigos continuam pendentes.

## A letra do vigário

O escrivão é o vigário Manuel Nunes Garcia, o mesmo dos livros 00004 a 00009. Valem as regras descritas na [revisão do 00005](RETOMAR_00005.md) e nas leituras do [00006](RETOMAR_00006.md) ao [00009](RETOMAR_00009.md):

- o z escrito como r: «dore» (doze), «onre» (onze), «quinre» (quinze), «quatorre» (catorze), «deroito» (dezoito), «deracete» (dezassete);
- o F e o P maiúsculos semelhantes a T: «Fojeiro» é Fogeiro; «Farriel/Torriel» continua em dúvida;
- o A e o N maiúsculos semelhantes a «et»: «etunes» (Nunes), «etabaes» (Nabais), «etheves» (Neves), «etricolau» (Nicolau);
- o Q maiúsculo semelhante a L: «Luitéria» (Quitéria);
- novo neste livro: **«etepto» é «Nepto», a grafia de neto** que o vigário usa sempre em «nepto paterno». No n.º 25 é o apelido do pai e do avô paterno (José Antunes Neto, filho de João Antunes Neto), como no N00008 (n.º 18).

«Antunes» lê-se só com o «-ntunes» completo; a forma curta é Nunes.

## Celebrantes e diocese

- **Presbítero Félix Gonçalves Neves («etheves»):** batiza com licença do vigário, que lavra e assina o assento, nos n.os 28, 30, 32, 61, 62 e 63.
- **Presbítero António Filipe de Gusmão?, pároco da Aldeia da Ponte:** batiza o n.º 31, com licença do vigário.
- Os outros batismos são do vigário. Todo o ano diz «Diocese da Guarda».
- **Padrinho vigário:** o próprio vigário é padrinho nos n.os 6, 24, 34, 42 e 65 («O Padrinho e Vigário»).
- **Assinaturas em falta:** o n.º 13 acaba em «Era ut supra» sem a assinatura do vigário; o n.º 57 tem só «O Vigário», sem o nome.

## Pendentes

| N.º | Imagem | Motivo |
|---|---|---|
| 37 | m0029 | Suprimento de 21/08/1883 de Mariana dos Santos, batizada a 05/07/1863 (pai natural de Quintela da Lapa). |
| 40 | m0031 | Suprimento de 31/08/1883 de João Gomes de Carvalho, batizado a 20/01/1856. |
| 70 | m0051 | Suprimento de 26/12/1883, por provisão do governador do bispado de 17/12/1883, de José Rodrigues, nascido a 02/10/1860 e batizado a 07/10/1860. |
| 71 | m0052 | Santos óleos de José (31/12/1883), filho de Manuel Gonçalves Garrido e Isabel Martins «Farriel/Ferriel» (margem «Torriel»), neta de Manuel Martins e Leonor Garcia. O n.º 6 tem o mesmo casal, com a mãe só «Izabel Martins». |

O n.º 71 é da família Furriel/Farriel que ficou pendente no N00006 (n.º 43), no N00007 (n.º 33) e no N00009 (n.º 78). O N00001 (n.º 38) e o N00002 (n.º 16) confirmaram os mesmos avós com «Furriel». Pode confirmar-se se se decidir a leitura do apelido em todos os livros, como se fez com Tolda e Fogeiro. Dois dados ajudam: no n.º 29 o padrinho Manuel Vaz da Furriela assina «Manoel Vas da Furriella» com um F claro, e no N00007 (n.º 44) lê-se «Farriel» com F nítido.

## Decisões a notar

- **N.º 1:** o corpo diz «Aos dois dias do mez de Dezembro» de 1883, mas é lapso por Janeiro: o livro abre a 1 de Janeiro, o n.º 2 é de 14 de Janeiro, a criança nasceu a 21/12/1882, e no alto da página uma nota a lápis diz «Janeiro». O batismo lança-se a 02/01/1883.
- **N.º 25 (Neto):** na primeira leitura o apelido ficou entre «Rito?» e «Pinto?». O corpo tem «etepto», que é «Nepto». O N00008 (n.º 18) tem o mesmo casal, os mesmos avós e os mesmos padrinhos por procuração (Joaquim Fernandes Jorge e Capitolina Amélia Jorge, de quem a criança tem o nome). Confirmado. O N00006 (n.º 29) tem na margem uma alcunha lida «Colepto?», que pode ser a mesma palavra; não se mexeu.
- **Santos óleos:** os n.os 10, 18, 56 e 68 confirmam-se com o batismo em casa e a data dos óleos. O n.º 71 é também de santos óleos, mas está pendente pelo apelido.
- **Gémeos:** os n.os 33 e 34 (José Augusto e Teodora, filhos de José Dias e Luísa Garcia) são assentos separados.
- **Nascimento omitido:** n.º 50, com o dia emendado no corpo (parece «tres»). No n.º 54 o «dois» está riscado e seguido de «doze»; a emenda é clara e lê-se 12/10.
- **Nabais:** o vigário escreve «da etabaes». Normaliza-se «da Nabais», como no N00002 e no N00004 a N00008. O N00009 normalizou «dos Nabais»; uniformizar fica para uma revisão de conjunto.
- **Homónimos que não se fundem:**
  - Manuel Garcia de Carvalho (n.os 26 e 61, com mulheres diferentes).
  - José Martins da Teresa (n.os 45 e 64, com mulheres e pais diferentes).
  - José Antunes (n.os 35, 62 e 69, com mulheres diferentes).
  - Manuel Gonçalves Garrido (n.º 18, casado com Quitéria Antunes, e n.os 6 e 71, casado com Isabel Martins).
- **Irmãos pelos avós, anotados sem ligar pessoas:**
  - Filhos de Bernardo Garcia Pereira e Luísa Luís: José Garcia Pereira (n.º 48), Bernardo Garcia Pereira (n.º 58) e Maria Garcia Pereira (n.º 59).
  - Filhos de Manuel Gomes e Maria Gonçalves: Maria Gomes (n.º 49), Maria Antónia Gomes (n.º 61), Luísa Gomes (n.º 62) e Ana Gomes (n.º 64).
  - Filhos de Bernardo Robalo e Maria Nunes Dias: Bernardo Robalo Nunes (n.º 55) e Maria Roballa (n.º 68).
  - Filhos de Bernardo Pereira e Isabel Garcia: João Pereira Garcia (n.º 50) e Maria Pereira (n.º 55).
- **Coincidências com livros anteriores:** muitos casais repetem-se nos livros N00004 a N00009, com os mesmos avós (por exemplo, o n.º 61 no N00004, N00005, N00007 e N00009; o n.º 67 no N00006 e N00009). Estão anotadas na nota de cada assento, sem fusão.
- **Normalizações**, com a forma escrita guardada na nota: Fojeiro → Fogeiro, Nepto → Neto, Izabel → Isabel, Lianor → Leonor, Luitéria → Quitéria, Piadade → Piedade, Josepha → Josefa, Roballo → Robalo (homens), Eliza → Elisa. Mantêm-se como escritos «Roballa», «Carrilha» e «Mansa».
- **Averbamentos:** os averbamentos marginais posteriores (casamentos, óbitos, cotas «foi passada cédula em …») não criam eventos nem ligam pessoas.

## Correção de 19/12/2026

Na revisão dos pendentes dos óbitos ADGRD, ao procurar o batismo da Ana do óbito `S8-O00023-m0017-e-01`, reviu-se o n.º 39 (`S8-N00010-m0030-e-02`, Ana, nascida a 22/08/1883). A mãe estava lida como Quitéria Nunes («Luitéria etunes»), mas o corpo diz «e Catherina etunes» e a margem «Cathe / rina etunes». Os avós são Manuel José Gonçalves Filipe e Maria Lopes, e Emídio Nunes e Maria Luís, os do casamento dos pais (`S8-C00018-m0005-e-02`). A mãe passa a Catarina Nunes. A regra do Q parecido a L continua válida nos outros termos do livro.

## Validação e totais

- **Gerador e testes:** gerador e `--check` coerentes; 20 testes OK (com o novo teste do intervalo corrigido); design sem violações nem avisos; `git diff --check` limpo.
- **Verificação Node da leitura** contra o `dados_s8.js` anterior: base e S8 anterior intactos (10 940 pessoas S8 iguais por fonte); os 67 assentos novos conferidos (nome, sexo, nascimento, batismo e pais); pendentes fora da árvore; reciprocidade e carregamento duplo OK.

Totais dos catorze livros: **5889 entradas, 3792 confirmadas e 2097 pendentes**. Suplemento: **11 141 pessoas e 3706 núcleos**. Aplicação: **33 348 pessoas e 12 959 famílias**.

## Revisão dos pendentes (19/12/2026)

Com autorização do utilizador («podes promover, no entanto tiramos as dúvidas com o ti carlos»). Cada pendente foi revisto a partir da leitura e das dúvidas da leitura integral, com a página e recortes ampliados onde foi preciso, sem OCR. Os nomes duvidosos foram comparados com os batismos, casamentos e óbitos do S8 da mesma família. Promove-se quando os nomes e a data se leem e o nome duvidoso tem apoio no S8; quando o corpo e o S8 divergem, vale o corpo, salvo lapso evidente, e a dúvida vai para o Carlos. As datas que não se leem, os duplicados e os nomes sem apoio ficam pendentes. As leituras que dependem de comparação ficam na nota de cada termo e na lista de perguntas ao Carlos (`~/dev/leitura-c1-trabalho/perguntas_carlos.xlsx`). Decisões em `~/dev/leitura-c1-trabalho/rev_npq_dec.py`.

Promovidos 4: n.º 37 (Mariana, 05/07/1863; suprimento), n.º 40 (João, 20/01/1856; suprimento), n.º 70 (José, 07/10/1860; suprimento), n.º 71 (José, 17/12/1883; Furriel). Os apelidos «Furriel» seguem os batismos promovidos do N00003 e «Corracha» fica no nome quando o corpo o escreve; a pergunta de conjunto vai para o Carlos.

Estado depois da revisão: **71 confirmadas e 0 pendentes**.
