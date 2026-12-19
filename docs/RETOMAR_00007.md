# Livro 00007 — leitura integral concluída

Atualizado em 08/12/2026. Comunicar em português. Batismos do Soito de 1880, referência `PT/ADGRD/PRQ/PSBG33/001/00007`, com 62 imagens. Transcrição `fontes/S8/transcricoes/N00007-1880.json`; IDs `S8-N00007-…`. As imagens estão no repositório irmão `arvore-geneologica-S8`, em `fontes/S8/RegistosDeNascimentos/PT-ADGRD-PRQ-PSBG33-001-00007/`. Têm resolução baixa (cerca de 960 × 1500) e não há cópia melhor.

## Estado e retoma

A leitura integral de 08/12/2026 leu no original os 66 termos, com a página inteira e recortes ampliados, sem OCR. Não havia leitura anterior. Resultado: **66 entradas, 63 batismos confirmados e 3 pendentes**. Todos os confirmados têm nascimento expresso. A integração acrescentou **188 pessoas e 63 núcleos** ao suplemento S8 (o n.º 13 tem pai incógnito e não cria pessoa paterna).

A imagem `m0001` é a capa e `m0002` o verso, com uma folha de guarda rasgada. `m0003` tem o rosto («Soito», «1880», «Duplicado», «Baptizados») e o termo de abertura do arcipreste, de 31/12/1879. `m0004`–`m0006` estão em branco. O primeiro assento começa em `m0007`. O último, n.º 66, começa e acaba em `m0058`. `m0059` tem o visto do arcipreste, de Janeiro de 1881, e `m0060` está em branco. `m0061` contém o termo de encerramento e `m0062` é a contracapa. Os termos repartidos entre imagens contam uma única vez.

Os 3 pendentes só avançam com nova evidência. Não repetir os confirmados.

## A letra do vigário

O escrivão é o vigário Manuel Nunes Garcia, o mesmo dos livros 00004 a 00006, e valem as regras descritas na [revisão do 00005](RETOMAR_00005.md) e na [leitura do 00006](RETOMAR_00006.md):

- o z escrito como r: «Barbora» (Barbosa), «guinre» (quinze), «derasete» (dezassete), «Felirarda» (Felizarda);
- o F e o P maiúsculos semelhantes a T: «Telipe» (Filipe), «Terrador» (Ferrador), «Tarriel» (Farriel), «Tereira» (Pereira);
- o A e o N maiúsculos com a mesma forma, semelhante a «et»: «etunes» (Nunes), «etabaes» (Nabais), «etabeiro» (Nabeiro), «etarciso» (Narciso), «etico lau» (Nicolau);
- o C maiúsculo semelhante a G: «Garreia» (Correia).

«Antunes» lê-se só com o «-ntunes» completo; a forma curta é Nunes.

## Pendentes

| N.º | Imagem | Motivo |
|---|---|---|
| 20 | m0021 | José: suprimento, lançado em 23/04/1880, de um batismo de 15/11/1852. |
| 33 | m0030–m0031 | Isabel: o apelido do pai, Manuel Martins, lê-se «Tarriel» no corpo e «Farriel» na margem; o mesmo casal aparece como «Manuel Martins Furriel» no N00002 (m0602) e no N00004 (m0012). Resolver esta família com o n.º 43 do N00006. |
| 43 | m0039 | Isabel: o nome próprio da mãe, «…aria Martins da Teresa», não se lê nesta resolução, no corpo nem na margem («Maria»? «Rosária»?). O N00005 (m0037) tem Manuel Lopes e «Rozaria Martins da Tereza» com os mesmos avós; não se fixa o nome por analogia. |

## Decisões a notar

- **Santos óleos:** os n.os 1, 6, 14, 22, 26, 40, 60, 62 e 65 são termos de santos óleos. Confirmam-se com a data do batismo em casa ou pelo vigário e com a data dos óleos.
- **N.os 9 e 10:** Isabel Maria e Maria são gémeas, filhas de Manuel Martins da Josefa e Bárbara Correia.
- **N.º 13:** Piedade é filha natural de pai incógnito e de Maria Martins Moreira; não se cria pessoa paterna.
- **N.º 66:** Joaquim é filho natural de Manuel Gonçalves Garrido e de Quitéria Antunes. O corpo diz «filho natural» e não diz «recebidos»; o vigário nomeia os dois pais. Confirma-se com pai e mãe, como no n.º 60 do N00006.
- **N.os 40 e 50:** o dia «derasete» lê-se dezassete (z do vigário).
- **N.º 65:** o nome escreve-se «Maria Neves» no corpo e na margem. Conserva-se como está escrito.
- **Ruço:** «Russo» normaliza-se para Ruço nas famílias Fernandes Ruço e Lourenço Ruço (n.os 6, 11, 37 e 45), com a forma escrita na nota.
- **Homónimos que não se fundem:**
  - José Antunes, nos n.os 1 e 57 (com mulheres e pais diferentes).
  - José Lourenço da Inês, nos n.os 16 e 38.
  - Bernardo Lourenço da Inês, nos n.os 45 (casado com Cândida Lourença Ruça) e 65 (casado com Maria Dias).
- **Coincidências com livros anteriores, anotadas sem fusão:** n.º 19 (o N00005, m0032, dá a mãe «Isabel Pereira» onde aqui está «Isabel Roballa»), n.º 44 (o N00005, m0012, dá «Mariana Esteves»), n.os 60, 61, 62, 63, 64 e 65 (mesmos casais, avós e por vezes padrinhos no N00003 a N00006).
- **Normalizações**, com a forma escrita guardada na nota: Lianor → Leonor, Piadade → Piedade, Izabel → Isabel, Catherina → Catarina, Lourenço → Lourença no apelido de mulheres (n.º 60, «Rita Lourenço»). Mantêm-se como escritos «Roballa», «Carrilha» e «Lourença Lograda».
- **Averbamentos:** os averbamentos marginais posteriores (casamentos, dissoluções, óbitos, cédulas, transcrições) não criam eventos.

## Validação e totais

- **Gerador e testes:** gerador e `--check` coerentes; 19 testes OK; design sem violações nem avisos; `git diff --check` limpo.
- **Verificação Node** contra o `dados_s8.js` anterior:
  - Base e S8 anterior intactos, com 10 297 pessoas S8 iguais por fonte.
  - Os 63 assentos novos têm nome, sexo, nascimento, batismo e pais conferidos.
  - Os 3 pendentes ficam fora da árvore.
  - A reciprocidade e o carregamento duplo estão OK.

Totais dos onze livros: **5662 entradas, 3573 confirmadas e 2089 pendentes**. Suplemento: **10 485 pessoas e 3487 núcleos**. Aplicação: **32 692 pessoas e 12 740 famílias**.

## Revisão dos pendentes (19/12/2026)

Com autorização do utilizador («podes promover, no entanto tiramos as dúvidas com o ti carlos»). Cada pendente foi revisto a partir da leitura e das dúvidas da leitura integral, com a página e recortes ampliados onde foi preciso, sem OCR. Os nomes duvidosos foram comparados com os batismos, casamentos e óbitos do S8 da mesma família. Promove-se quando os nomes e a data se leem e o nome duvidoso tem apoio no S8; quando o corpo e o S8 divergem, vale o corpo, salvo lapso evidente, e a dúvida vai para o Carlos. As datas que não se leem, os duplicados e os nomes sem apoio ficam pendentes. As leituras que dependem de comparação ficam na nota de cada termo e na lista de perguntas ao Carlos (`~/dev/leitura-c1-trabalho/perguntas_carlos.xlsx`). Decisões em `~/dev/leitura-c1-trabalho/rev_npq_dec.py`.

Promovidos 2: n.º 20 (José, 15/11/1852; suprimento), n.º 33 (Isabel, 25/07/1880; Furriel). Fica pendente: n.º 43 (nome próprio da mãe ilegível). Os apelidos «Furriel» seguem os batismos promovidos do N00003 e «Corracha» fica no nome quando o corpo o escreve; a pergunta de conjunto vai para o Carlos.

Estado depois da revisão: **65 confirmadas e 1 pendentes**.
