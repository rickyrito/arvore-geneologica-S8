# Casamentos C1 — leitura em curso

Atualizado em 12/12/2026. Comunicar em português.

Este livro é o primeiro registo de casamentos do Souto que se conserva, na Torre do Tombo. O catálogo dá 1728 a 1785. Cada imagem mostra uma página dupla.

- referência `PT/TT/PRQ/PSBG34/002/C1`, com 151 imagens de página dupla (6247×4781);
- transcrição em `fontes/S8/transcricoes/C1-1728-1785.json`;
- IDs no formato `S8-C1-mNNNN-{e,d}-NN` (`e` é a página esquerda e `d` a direita);
- imagens no repositório irmão `arvore-geneologica-S8`, em `fontes/S8/RegistosDeCasamentos/PT-TT-PRQ-PSBG34-002-C1/` (ficheiros `PT-ADLSB-PRQ-PSBG34-002-C1_mNNNN.jpg`).

## Estado e retoma

**Lido:** de `m0001` a `m0036` inclusive, de 02/05/1728 a novembro de 1741, em 11 e 12/12/2026.

- A leitura é visual, sem OCR. Cada página foi lida em quartos sem redução e com recortes ampliados nos nomes difíceis.
- **Resultado:** 93 entradas, 72 confirmadas e 21 pendentes.
- **Entram no suplemento:** 428 pessoas e 214 núcleos.

**Próximo passo:** continuar em `m0037`.

- O último termo lido, de 28/11 (`m0036` direita, folha 37), acaba na própria página.
- Desde setembro de 1738, as páginas do cura Escobar têm dois ou três termos cada.
- Os scripts de trabalho (`build_tc1.py` com os termos, `cas_lib.py`, `c1_lib.py`, `recc.py`, `verificar_cas.js`, `s8grep.py`) estão em `/Users/ricardorito/dev/leitura-c1-trabalho`, fora do repositório. Não os guardar no scratchpad do /tmp: foi apagado a 12/12/2026 e os scripts tiveram de ser reconstruídos a partir dos transcritos.
- A partir de `m0021`, as páginas trazem a tarja «Tinta transpassada»: a tinta do verso atravessa o papel e obriga a recortes ampliados.
- Fazer lotes de cerca de uma dúzia de imagens. Em cada lote, atualizar esta página, a linha do README, os totais e a versão de `dados_s8.js` no `index.html`.

Seguem-se as regras dos livros [00001](RETOMAR_C00001.md) a [00053](RETOMAR_C00053.md), com as diferenças abaixo. Não repetir os confirmados.

## O livro

| Imagem | Conteúdo |
|---|---|
| `m0001` | Capa, sem termos |
| `m0002` | À esquerda, a guarda («C1 Sabugal Soito»). À direita, o termo de abertura de 1727, assinado «… da Silva de Vinagra»?, com o carimbo da Torre do Tombo |
| `m0003` em diante | Termos, sem numeração |

**Vistos e capítulos de visita (ficam nas notas de página):**

- `m0003` esquerda: 18/05/1728.
- `m0004` esquerda: «18 de junho de 1729»?
- `m0006` esquerda: capítulo de visita do Souto, 24 de junho de 1730, sobre a forma dos assentos (o pároco, os contraentes e as testemunhas devem assinar; os assentos em falta devem ser lançados).
- `m0007` esquerda: maio de 1731.
- `m0010` esquerda: 25/05/1732.
- `m0012` direita: 27/05/1733.
- `m0014` direita: 31/05/1734 (assinatura «Teyxa»?).
- `m0024` esquerda: «em Souto», 25/04/1736 (assinatura «Tavares»?).
- `m0029` esquerda: «Mayo 28 de 1737», assinado «Garcez».
- `m0033` esquerda: «Vi em Souto 23 de Abril de 1739».

**Folhas:** a numeração salta da folha 29 (`m0030` direita, em branco) para a 32 (`m0031` direita), e não há termos entre 17/09/1737 e setembro de 1738. Também não há termos entre 25/02/1740 e 15/09/1740.

## Mãos

| Período | Mão |
|---|---|
| 1728 | Vigário Silvério Pereira de Carvalho, letra clara |
| 1729 a agosto de 1731 | Cura Francisco Nabais, letra difícil |
| Agosto de 1731 a 1732 | Cura Francisco Fernandes, letra clara. Abre com o título «Livro de Casamentos» |
| Dezembro de 1732 a 1737 | Cura Manuel Pereira de Almeida. Nabais escreve ainda dois termos de 1736 (`m0026` direita, `m0027` esquerda) |
| Setembro de 1737 | Cura Francisco Barbosa |
| Desde setembro de 1738 | Cura Manuel da Fonseca Escobar, que assina «P.e Cura M.el da Fon.ca EsCobar» |

- Quando Fernandes está doente, Nabais celebra com a licença dele. O padre António Segura também celebra com licença do cura.
- Almeida escreve depois dos pais do noivo «… e casou com …», que parece «e Calhar», «Calvo» ou «labra». É fórmula, não é nome.
- **Formas de Almeida:**

  | Escrito | Leitura |
  |---|---|
  | J parecido com ſ («ſoam», «deſulho», «ſunho») | João, julho, junho |
  | «Ca tro», «Coatro» | quatro |
  | «Sinko» | cinco |
  | «Seij» | seis |
  | «ſete» | sete |
  | «ouito» | oito |
  | «Dezaseij» | dezasseis |
  | «vinte e Sam», «vinte e Sum» | vinte e um: a mesma palavra em três termos (`m0016` esquerda e os dois de `m0020`), com a inicial parecida com S; em `m0016` só o 21 cabe entre os termos vizinhos |
  | «Amna» | Ana (por isso «Mari Anna» na margem de `m0019` esquerda é Mariana) |
  | «Treb» | por resolver: 3 ou 13 (ver pendentes) |
  | z escrito como l ou y («quinle», «dole», «dle») | quinze, doze, doze |
  | «Ilena» | Helena |
  | «e Lalwu», «Cobra Com» | «e casou com» |

- **Formas de Escobar:**

  | Escrito | Leitura |
  |---|---|
  | «Fon.ca», parecido com «Ahnd» ou «Fnd» | Fonseca (a assinatura do cura ajuda a reconhecer) |
  | «dezeouto» | dezoito |
  | «noue», «Catro» | nove, quatro |
  | «tr» com forma de V («eVinta») | trinta |
  | «d» inicial parecido com f («fe mil», «decembro») | de, dezembro |
  | s longo parecido com t ou l («Manſa», «Paſcoa») | Mansa (não Manta), Páscoa (não «Pelaga») |
  | «Iz.ª» | Isabel |
  | «R.iz», «Ruiz» | Rodrigues |
  | «Vas» | Vaz |

  Escobar omite às vezes o nome próprio da mãe da noiva («e de sua mulher Fernandes»): o termo fica pendente.

## Regras próprias deste livro

- **Lado e ordem:** cada termo fica no lado onde começa, e a ordem conta só os termos que começam nesse lado. Os termos que passam para a página seguinte dizem-no na nota. Há termos lançados fora de ordem (`m0013` esquerda, `m0018` direita); a nota diz-o.
- **Abreviaturas:** «Alz» desenvolve-se em Alves, e «Ioanz», «Ioam» ou «Joas» em Joanes. «Joas» sozinho fica duvidoso.
- **«Joam» em mulheres:** «Maria Joam» lê-se Maria Joanes (`m0015` esquerda, `m0018` direita, `m0024` esquerda), mesmo onde o S8 escreve «Maria João». Nos homens, «Domingos Joam» fica Domingos João.
- **Normalizações com apoio no S8:**

  | Escrito | Normalizado | Apoio no S8 |
  |---|---|---|
  | «Galam», «gaiam» | Gaião | João Martins Gaião |
  | «Balam», «Balham» | Balão | José Gonçalves Balão e Manuel Gonçalves Balão |
  | «Lucar» | Lucas | Domingos Gonçalves Lucas |
  | «Gallos» | Galos | Apelido Galos |
  | «Theadora» | Teodora | Batismos de 1731–32 com os pais Francisco Rodrigues e Teodora Nunes |
  | «Lianor» | Leonor | Forma corrente do S8 |
  | «Rebalo» | Rebelo | José, João e Manuel Lopes Rebelo |
  | «Brizida» | Brízida | José Luís e Brízida Martins (batismos de 1750 e 1754) |

  A grafia lida fica entre aspas na nota.
- **Alcunhas e apelidos:**
  - «Alferes» fica no campo do nome, como no B2. João Nunes Alferes é pai em quatro termos deste livro (`m0008-d-01`, `m0013-d-01`, `m0021-d-01` e `m0022-e-01`).
  - Os apelidos extra incertos ficam fora do campo e só na nota: «Sigas»? (`m0009-d-02`), «Gidra»? (`m0010-d-02`), «Sagoz»? (`m0015-d-01`), «guenles»? (`m0019-e-01`; o S8 tem Domingos Martins Grande e Catarina Lopes como avós), «de Maceo»? (`m0021-e-01`), «Monte?ra» (`m0034-e-02`, a mãe do noivo) e «da Cor-valho»? (`m0035-e-02`, o noivo).
  - Quando o termo dá um apelido a mais do que o S8, a comparação dos filhos usa a forma do S8: João Martins de Amaral Gaião (`m0012-e-01`) compara-se como João Martins Gaião.
- **Furriel/Forriel:** num nubente ou num pai, deixa o termo pendente; numa testemunha, não pesa.
- **Coincidências com o S8:** as frases «têm como pais um casal …» comparam só os nomes exatos com os batismos e casamentos S8 já lidos, sem fusão. A janela vai de 60 anos antes a 25 depois para os pais, e até 35 anos depois para os filhos do casal.
- **Só na nota:** testemunhas, avós, primeiros cônjuges, impedimentos e naturalidades.
- **Datas por remissão:** «era ut supra» e «em o mesmo dia acima» remetem para o termo anterior; aceitam-se quando esse termo está confirmado (`m0032-e-01`, `m0032-d-02`, `m0034-d-01`). O dia, o mês ou o ano em falta, ilegíveis ou fora de sequência deixam o termo pendente.
- **Duplicados:** o termo de 14/09/1737 (`m0029-d-01`) repete o casal de 17/09/1737 com o noivo «Baltezar Nunes»; fica pendente e confirma-se o de 17/09, que concorda com o S8.
- **Lugares lidos:**
  - Quadrazais («Cadrazais»), Foios («Fojos»), Malhada Sorda, Vila Mendo, Manteigas, Gouveia, a Nave, Vila Boa («Villaboa») e a vila do Sabugal;
  - a quinta «de Sença Farinha»?, freguesia de Rendo, e a freguesia de «Barros»?, sem certeza;
  - «Teixolo»?, sem certeza;
  - Robleda («Robreda»), no reino de Castela.
- O livro diz «bispado de Lamego» para o Souto.

## Pendentes

| ID | Data | Motivo |
|---|---|---|
| `S8-C1-m0004-d-01` | 03/09/1729 | Manuel Lourenço × Maria Antunes. Os pais da noiva não se leem: pai «…stião Luís»?, mãe «Sillena»? Antunes |
| `S8-C1-m0005-e-01` | 22/01/1730 | Diogo Nunes × Catarina Pires. O apelido do pai da noiva («Portiz»/«Pestiz»?) é ilegível |
| `S8-C1-m0005-e-02` | 06/02/1730 | Manuel Gonçalves «Balam» × Maria Pires. Não se leem o pai do noivo nem o apelido da mãe («Seram»?) |
| `S8-C1-m0009-e-01` | «31/11/1731» | António Gracia × Maria Gonçalves. A data é impossível, e a mãe da noiva vem escrita «Joas»? |
| `S8-C1-m0010-d-01` | 26/06/1732 | Manuel Lopes de Amaral × Isabel Marques. O apelido da mãe do noivo («Coderola»?) é ilegível |
| `S8-C1-m0012-d-01` | 06/08/1733 | Domingos Jorge × Guiomar Lopes. O pai da noiva é «Manoel Nunes Furriel», e a regra Furriel/Forriel deixa-o pendente |
| `S8-C1-m0014-e-01` | 04/02/1734 | Manuel Nunes × Maria Martins de Amaral. O pai do noivo é «Manoel Nunes Furriel» (regra Furriel/Forriel) |
| `S8-C1-m0023-e-01` | «Treb» de abril de 1736 | Lourenço Nabais × Maria Nabais. O dia pode ser 3 ou 13 e não tem a forma do «trez» da fórmula do mesmo termo; vem entre os termos de 07/04 e 16/04/1736 |
| `S8-C1-m0025-e-01` | 10/07/1736 | António Luís × Domingas Gonçalves. Os apelidos dos pais do noivo («Mejrellas»?, «Mejra»?) não são seguros, e os batismos do B2 dão-nos de outras formas |
| `S8-C1-m0029-d-01` | 14/09/1737 | «Baltezar Nunes» × Maria Nunes. Duplica o termo de 17/09/1737 (`m0030-e-01`, Baltasar Martins) |
| `S8-C1-m0029-d-02` | 15/09/1737 | Sebastião «?allos» × Maria Jorge. O mês falta no corpo (o cura declara-o depois), e a inicial do apelido (Galos? Palos?) não é segura, como no S8 |
| `S8-C1-m0031-d-01` | 18/09/1738 | Francisco Martins × Ana Lourença. O ano está escrito «mil e sete centos e outo», sem «trinta» |
| `S8-C1-m0032-e-02` | janeiro de 1739 | Jorge Gonçalves × Maria Pires. O dia («dela»?) não se lê |
| `S8-C1-m0033-e-01` | abril de 1739 | Francisco Antunes × Ana Afonso. O dia está sob uma mancha de tinta («-is»: dois ou seis) |
| `S8-C1-m0033-d-02` | 25/02/1740 | Manuel Jorge × Maria Rodrigues. O apelido da mãe da noiva («de Castro»?) não é seguro, e o termo diz «pai incógnito» onde um batismo do S8 dá avós maternos Manuel Fernandes e Antónia Rodrigues |
| `S8-C1-m0034-e-01` | 15/09/1740 | José de Paiva × Isabel Marques. O nome próprio do pai da noiva está sob uma mancha |
| `S8-C1-m0034-d-02` | 09/01/1741 | Roque Candeiro × Rosa Antunes. Há uma palavra por ler no nome da mãe do noivo («Antonia … Jacenta»), e o S8 chama ao marido de Rosa Antunes «Roque Monteiro» |
| `S8-C1-m0036-e-02` | «22 de decembro» de 1741 | Manuel Pereira Claro × Catarina Mansa. O mês está fora de sequência (entre 21/10 e 27/10/1741), e o pai da noiva («Manso»?) diverge do S8 (André Afonso) |
| `S8-C1-m0036-e-03` | 27/10/1741 | Sebastião Rodrigues × Catarina Alves. O termo omite o nome próprio da mãe da noiva («e de sua mulher Fernandes»; o S8 dá Ana Fernandes) |
| `S8-C1-m0036-d-01` | 17/11/1741 | Manuel Pereira × Helena Fernandes. O nome da mãe da noiva está quase apagado («Tereza»?; o S8 dá Teresa João) |
| `S8-C1-m0036-d-02` | 28/11, ano «quarenta» | Domingos Martins Manso × Ana Afonso. O ano está escrito «quarenta» depois de termos de 1741, e o nome próprio da mãe da noiva não é seguro (o S8 dá Isabel Esteves) |

## Verificação

Em 12/12/2026, a verificação deu estes resultados:

- **Gerador do suplemento:** `gerar_assentos_s8.py` e `--check` dão 6520 assentos integrados e 2256 pendentes, com 21 898 pessoas e 8203 núcleos no suplemento.
- **Testes e validação:** os testes do gerador passam, e `validar_design.py` dá 0 violações.
- **Conferência do explorador:**
  - as 21 756 pessoas anteriores ficam iguais e entram 142 novas, todas do C1;
  - as famílias passam de 17 385 para 17 456;
  - os 72 confirmados e os seus 284 pais batem com o JSON;
  - a única falha é o aviso de reciprocidade já conhecido (874).
