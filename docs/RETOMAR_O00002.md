# Óbitos 00002 — leitura em curso

Atualizado em 14/12/2026. Comunicar em português.

- **Livro:** registo de óbitos do Soito de 1860 a 1863, referência `PT/ADGRD/PRQ/PSBG33/003/00002`, com 176 imagens de página única (catálogo: 08/01/1860 a 07/12/1863).
- **Transcrição:** `fontes/S8/transcricoes/O00002-1860-1863.json`, com IDs `S8-O00002-mNNNN-e-NN`.
- **Imagens:** no repositório irmão `arvore-geneologica-S8`, em `fontes/S8/RegistosDeObitos/PT-ADGRD-PRQ-PSBG33-003-00002/`.

## Estado e retoma

A leitura visual, termo a termo, faz-se com a página inteira e recortes ampliados, sem OCR. Vai em lotes de cerca de 12 imagens.

- **Lote 1 (m0001–m0016, 14/12/2026):** n.os 1 a 19 de 1860, de 08/01 a 23/07. São 19 óbitos, todos confirmados.

**Resultado até m0016:** 19 entradas, 19 confirmadas e nenhuma pendente. Entram no suplemento 19 pessoas, sem núcleos.

**Retomar na m0017.** O n.º 19 começa no fundo da m0016 e acaba no alto da m0017; já está lido e não se repete. Na m0017 começa o n.º 20, de 4 de agosto de 1860.

## Regras aplicadas

As regras são as do B1 e as da [ARCHITECTURE](ARCHITECTURE.md), §7–8.

- **Confirmação:** um termo só se confirma com nome, sexo e data do óbito legíveis no corpo.
- **Pessoa criada:** cada óbito confirmado cria só a pessoa falecida (nome, sexo e data do óbito), sem núcleo.
- **Excerto e nota:** pais, cônjuge, avós, idade, casa, testamento e filhos ficam no excerto normalizado e na nota. Os parentes citados não criam ligações.
- **Nome próprio:** basta quando o corpo só dá esse nome, como nas crianças.
- **Crianças sem nome próprio:** o termo fica pendente com «Criança sem nome próprio no assento.», como no B1.
- **Ofício e apelidos incertos:** a fórmula põe o ofício logo a seguir ao nome («Gabriel Gonçalves, jornaleiro», «Manoel Carrilho Lavrador»). O ofício e os apelidos incertos ficam fora do nome e vão para a nota.
- **Dúvidas:** nome, sexo ou data duvidosos deixam o termo pendente, com as dúvidas concretas.

## O livro

- **Princípio:**
  - `m0001` é a capa;
  - `m0002` é o verso da capa;
  - `m0003` (folha 1) tem o termo de abertura do arcipreste Manuel Marques da Cunha Galliano (Villa Boa, 1.º de janeiro de 1860), com o título «1860 / Soito / Falecidos / Despachado»;
  - `m0004` está em branco.
- **Folhas:** as folhas ímpares têm a rubrica «N Galliano» no canto superior direito (m0005 = folha 2, m0007 = 3, …, m0015 = 7).
- **Assentos:** todos são do presbítero João António Monteiro, em fórmula fixa. Na margem vem «N.º / Dia / Mez / Anno». O corpo dá a hora, a casa com número e a rua (primeira, segunda ou terceira) e depois «falleceu NOME, ofício, de idade de …». Segue-se o estado (filho legítimo de …, casado com …, viúvo que ficou de …), os avós (ou «ignora-se»), o testamento, os filhos e os sacramentos. Fecha com a sepultura no cemitério público, «lavrei este assento em duplicado que assignei. Era ut supra».
- **Ordem:** cada termo fica na imagem onde começa, e a `ordem` conta só os termos que começam nessa imagem. O número da margem às vezes está na imagem seguinte (n.os 9, 12 e 19).

## Leitura

A mão é a do vigário Monteiro, a mesma dos [casamentos 00002](RETOMAR_C00002.md):

- o «Esc» e o C maiúsculo saem como um «Cl»/«l»: «Clodeiro» é **Escudeiro**, como prova o C00001 m0071-e-02 (1843), que casa Manuel Fernandes Escudeiro, filho de José Fernandes Escudeiro, com Ana Maria, filha de Domingos Nunes Dias e Francisca Martins;
- o F maiúsculo parece um T;
- o c parece um e, e o «ei» parece um u: «teeduira» é **tecedeira**;
- o z parece um r: «Luira» é Luísa.

Casos deste lote:

- **n.os 1 e 4:** na casa 302 da rua terceira morrem o João, de um ano (08/01), e o pai, Manuel (05/02), casado com Ana Maria. O corpo do n.º 4 diz «Manoel Ferreiro», com o ofício no lugar do apelido. Fica «Manuel»; a nota identifica-o com o Manuel Fernandes Escudeiro do C00001.
- **n.º 5:** Maria Nunes de Marcos, viúva de Domingos Vaz, lavrador. Ao nome segue-se «Lavrador», e o fecho termina «de Lavrador», talvez uma ressalva. «Nunes de Marcos» é apelido corrente no Soito.
- **n.º 8:** escrito «Lianor», normalizado Leonor. Morreu de acidente repentino, sem sacramentos.
- **n.os 9 e 11:** a Justina Fernandes, solteira, e o João, de dois meses, neto de Paulo Fernandes e Maria Vaz, são tia e sobrinho.
- **n.º 10:** Luísa Nunes, tecedeira, casada com Domingos Dias.

## Verificação

`node verificar_obi.js O00002 O00002-1860-1863.json` (pasta de trabalho `~/dev/leitura-c1-trabalho`) compara o `dados_s8.js` com a versão anterior e confere:

- cada confirmado é uma pessoa com o nome, o sexo e a data do óbito, sem famílias e com a evidência «falecido»;
- os pendentes ficam fora da árvore;
- as outras pessoas não mudam.

No lote 1 entraram 19 pessoas novas, todas do O00002, e o número de famílias não mudou (18 900). O único erro é a reciprocidade 874, que já existia na base `dados.js`.
