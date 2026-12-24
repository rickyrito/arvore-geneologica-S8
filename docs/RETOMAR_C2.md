# Casamentos C2 — leitura concluída

Atualizado em 14/12/2026. Comunicar em português.

Este livro é o segundo registo de casamentos do Souto na Torre do Tombo e continua o [C1](RETOMAR_C1.md). O catálogo dá 1786 a 1822. Cada imagem mostra uma página dupla.

- referência `PT/TT/PRQ/PSBG34/002/C2`, com 102 imagens de página dupla (5769×4794);
- transcrição em `fontes/S8/transcricoes/C2-1786-1822.json`;
- IDs no formato `S8-C2-mNNNN-{e,d}-NN` (`e` é a página esquerda e `d` a direita);
- imagens no repositório irmão `arvore-geneologica-S8`, em `fontes/S8/RegistosDeCasamentos/PT-TT-PRQ-PSBG34-002-C2/` (ficheiros `PT-ADLSB-PRQ-PSBG34-002-C2_mNNNN.jpg`).

## Estado e retoma

**Lido:** o livro inteiro, de `m0001` a `m0102`, de 27/05/1785 a 07/01/1822, de 12 a 14/12/2026.

- **Lote 1** (`m0001` a `m0012`): 27 entradas, 23 confirmadas e 4 pendentes; entraram 138 pessoas e 69 núcleos.
- **Lote 2** (`m0013` a `m0024`): 34 entradas, 24 confirmadas e 10 pendentes; entraram 140 pessoas e 70 núcleos.
- **Lote 3** (`m0025` a `m0036`): 32 entradas, 24 confirmadas e 8 pendentes; entraram 143 pessoas e 72 núcleos.
- **Lote 4** (`m0037` a `m0048`): 39 entradas, 31 confirmadas e 8 pendentes; entraram 178 pessoas e 89 núcleos.
- **Lote 5** (`m0049` a `m0060`): 43 entradas, 31 confirmadas e 12 pendentes; entraram 145 pessoas e 73 núcleos.
- **Lote 6** (`m0061` a `m0072`): 33 entradas, 23 confirmadas e 10 pendentes; entraram 122 pessoas e 61 núcleos.
- **Lote 7** (`m0073` a `m0084`): 44 entradas, 35 confirmadas e 9 pendentes; entraram 180 pessoas e 90 núcleos.
- **Lote 8** (`m0085` a `m0096`): 44 entradas, 39 confirmadas e 5 pendentes; entraram 200 pessoas e 101 núcleos.
- **Lote 9** (`m0097` a `m0102`, fim do livro): 23 entradas, 20 confirmadas e 3 pendentes; o pendente `m0090-d-01` do lote 8 passou a confirmado; entraram 124 pessoas e 63 núcleos.
- **Resultado:** 319 entradas, 251 confirmadas e 68 pendentes.
- **Entram no suplemento:** 1370 pessoas e 688 núcleos.
- A leitura é visual, sem OCR. Cada página foi lida em quartos sem redução e com recortes ampliados nos nomes e nas datas difíceis.

**Próximo passo:** o C2 está lido. O livro seguinte de casamentos é o C00001 (1822–…), já lido. Seguem-se os óbitos (`fontes/S8/RegistosDeObitos`).

- Os três últimos termos do livro são de 07/01/1822 (`m0101` direita) e partilham as testemunhas («destes três termos»); o fundo da página está rasgado. Na margem de baixo de `m0101` esquerda, uma nota diz que o livro está findo e que os termos seguintes se lançam no livro novo.
- `m0102` esquerda é o termo de encerramento e `m0102` direita a contracapa.
- Os scripts de trabalho estão em `/Users/ricardorito/dev/leitura-c1-trabalho`, fora do repositório:
  - `build_tc2.py`, com os termos e as notas de página do lote 1, que importa os do lote 2 de `tc2_lote2.py`, os do lote 3 de `tc2_lote3.py`, os do lote 4 de `tc2_lote4.py`, os do lote 5 de `tc2_lote5.py`, os do lote 6 de `tc2_lote6.py`, os do lote 7 de `tc2_lote7.py`, os do lote 8 de `tc2_lote8.py` e os do lote 9 de `tc2_lote9.py`;
  - `cas_lib.py`, que tem o parâmetro `hoje` para a data de revisão; o C1 mantém a sua. Em `build_tc2.py`, os termos dos lotes 1–3 guardam a nota de revisão de 12/12/2026, os dos lotes 4 e 5 a de 13/12/2026, os dos lotes 6 a 8 a de 14/12/2026, e `HOJE` (14/12/2026) vale para o lote 9; numa revisão, fixar também a data do lote 9;
  - `c1_lib.py`;
  - `recc.py C2 quartos N`, `crop.py C2 M nome x0 y0 x1 y1 [escala]` e `cropeq.py` (os mesmos argumentos, com equalização, para a tinta desbotada);
  - `verificar_cas.js C2 C2-1786-1822.json`;
  - `s8grep.py` e `casal.py`, que procuram casais exatos no S8 e no C1, e `busca_pm.py "regexPai" "regexMãe"`, que lista todos os pares pai × mãe das transcrições S8 (correr no repositório).
- As leituras estão em `c2_lote1_notas.md`, `c2_lote2_notas.md`, `c2_lote3_notas.md`, `c2_lote4_notas.md`, `c2_lote5_notas.md`, `c2_lote6_notas.md`, `c2_lote7_notas.md`, `c2_lote8_notas.md` e `c2_lote9_notas.md`. Não guardar scripts no scratchpad do /tmp.
- Desde `m0002`, as páginas trazem a tarja «Páginas manchadas».
- Fazer lotes de cerca de uma dúzia de imagens. Em cada lote, atualizar esta página, a linha do README, os totais e a versão de `dados_s8.js` no `index.html`.

Seguem-se as regras do [C1](RETOMAR_C1.md), com as diferenças abaixo. Não repetir os confirmados.

## O livro

- `m0001` é a capa. `m0002` esquerda não tem página escrita.
- `m0002` direita é o termo de abertura, de «P[inhel]? 10 de Dezembro de 1784», assinado «Ferrão».
- `m0102` esquerda é o termo de encerramento, da mesma data: «Tem este Livro cem [meias?] folhas que todas vão numeradas por mim, Rubricadas com o meu Signal de Ferrão … Pinhel 10 de Dezembro de 1784», assinado «Estanislau Saraiva Ferrão», e «Rubrica — 300». Abaixo, uma nota de pagamento de 1811?, assinada «Brito». `m0102` direita é a contracapa.
  - O texto diz primeiro que o livro é para a freguesia de «Lageosa?».
  - Uma declaração a seguir, também assinada «Ferrão», diz que é para a freguesia do Souto e para os casamentos («batizados digo Casam.tos»).
- As folhas têm a rubrica «Ferrão» no canto da página direita. `m0006` direita é a folha numerada 3, `m0024` direita a 23, `m0035` direita a 34, `m0048` direita a 47, `m0060` direita a 59, `m0072` direita a 71, `m0084` direita a 83, `m0096` direita a 95 e `m0100` direita a 99; o encerramento diz «cem» folhas. `m0015`, `m0025`, `m0035`, `m0055` e `m0065` direitas têm o carimbo da Torre do Tombo.
- `m0063` está em branco nas duas páginas, só com «Branca» (a direita é a folha 62).
- No fundo de `m0046` esquerda há um termo começado e riscado com traços verticais, sem nomes legíveis: fica só na nota de página.
- **Intervalo:** o primeiro casamento é de 27/05/1785, antes do catálogo («Aos vinte e sete dias do mes de maio de mil setecentos outenta e seis digo outenta e cinco»). Seguem-se outros cinco de 1785. Por isso a transcrição usa `intervalo_corrigido` de 1785-05-27 a 1822-12-31; o registo do catálogo não muda.
- **Notas de visita:**
  - «Foi visto em [vi]zita? 4 de Junho de 1786», rubricada «Ferrão» (`m0006` direita);
  - «Visto em visita de 2? de Junho de 1788», com a rubrica do visitador (`m0011` direita);
  - «Visto em vezita de 31 de Maio de 1791», com a rubrica do visitador («Torre»?) (`m0019` esquerda);
  - «… Nave 7 de Junho de 1814», com rubrica (`m0087` direita);
  - «Visto em Visita de 3 de Junho de 1817», com a rubrica «Alm.da» (`m0095` esquerda).
- **Datas claras fora de ordem**, confirmadas com nota:
  - 27/07/1787 (`m0007-e-02`), o primeiro termo de Dias, escrito antes do de 06/08/1786;
  - 11/08/1787 (`m0010-d-02`), depois do de 12/08/1787;
  - 09/01/1789 (`m0012-d-02`), depois do de 02/07/1789. Pode ser janeiro de 1790 com o ano escrito por hábito, mas fica a data escrita;
  - 04/02/1791 (`m0017-d-01`) e 19/02/1791 (`m0018-e-01`), escritos depois do de 26/02/1791;
  - 02/05/1791 (`m0019-e-01`), escrito depois do de 07/05/1791 e da visita de 31/05/1791;
  - 19/03/1792 (`m0022-d-01`), escrito depois do de 19/05/1792;
  - 02/01/1800 (`m0044-d-02`), escrito depois do de 30/01/1800;
  - 07/08/1803 (`m0050-d-01`), escrito na metade livre de `m0050` direita, antes dos de fevereiro a maio de 1803 de `m0051`.
- O termo de 20/05/1790 (`m0013-e-01`, pendente pelo Furriel) está antes dos de janeiro de 1790 da página direita.

## Batismos escritos no livro de casamentos

Em `m0008` e no alto de `m0009` esquerda, o cura Dias escreveu por engano cinco batismos de agosto de 1786. A seguir escreveu: «Houve engano nestes sinco assentos antecedentes», rubricado «Bapt.a Dias». Os batismos ficam só nas notas de página, sem criar assentos nem ligações. Não se cruzam com a base.

| Onde | Data | Batismo | No B3 |
|---|---|---|---|
| `m0008` esquerda | 15/08/1786 | José, filho de Manuel Gonçalves de Ambrósio e de Isabel de Oliveira | não aparece (verificação rápida por data) |
| `m0008` esquerda | 15/08/1786 | Angélica, filha de João Gonçalves Correia e de Maria Fernandes | não aparece |
| `m0008` direita | 22/08/1786 | José, filho de Manuel Gonçalves «d'Ançam»? e de Isabel Martins | não aparece |
| `m0008` direita | 07/08/1786 | [nome em branco], filho de Manuel Gonçalves Correia e de Ana Martins, batizado pelo R.do Bernardo Martins | corresponde a `S8-B3-m0007-d-01` (Ana, filha de Manuel Gonçalves Correia e de Maria Martins) |
| `m0009` esquerda | 16/08/1786 | Maria, filha de José Gonçalves de Ambrósio e de Isabel Martins «da Dorja»? | não aparece |

Os quatro que não aparecem no B3 só existem neste livro. Se um dia se quiser integrá-los como batismos, terá de ser uma decisão explícita do utilizador.

## Mãos

- **Cura Hipólito Tavares** («O Cura Hippolyto Tavares»), como no fim do C1, até 21/06/1786 (`m0007-e-01`).
  - Abrevia «M.i» (Martins) e «G.l» (Gonçalves).
  - O seu «ç» e o seu «c» parecem um «l»: «Rulo» = Ruço, «Lulos» = Lucas, «Carrilo» = Carrilho.
  - Escreve «Sogrado» por Sagrado. Por isso «L.co Sogrado» é Lourenço Logrado, mas o complemento fica fora do campo.
- **Cura José Baptista Dias** («O Cura Joze Bapt.a Dias», com o «z» como um «r» e rubrica), desde 06/08/1786.
  - O seu primeiro termo no livro é o de 27/07/1787, escrito em `m0007` esquerda.
  - A fórmula é «nesta Igreja matriz do lugar do Soutto, na minha presença e de grande parte deste povo, feitas as proclamas na forma do Sagrado Concílio Tridentino e Constituição deste Bispado».
  - Chama «padrinhos» às testemunhas, que costumam ser dois casais.
  - Abrevia «M.iz», «Gon.ces» e «Fr.z», e escreve os apelidos por extenso. Também escreve os batismos do B3 destes anos.
  - O seu último termo é o de 19/06/1790 (`m0014-e-01`).
- **Cura José Bernardo de Aguiar e Silva** («O Cura José Bernardo de Ag.ar e Silva»), desde 11/07/1790 (`m0014-e-02`).
  - Escreve o «h» como um «l»: «fillo», «Penla» = Penha, «Jullo» = Julho.
  - Abrevia «G.lz» (Gonçalves) e escreve «Nossa Senhora da Conceição Riba Côa» ou «em cima Coa», «Bispado de Pinhel».
  - Na margem dá os nubentes, a data e a rubrica «Ag.ar e S.a». Indica a hora do casamento e diz se é primeiro, segundo ou terceiro matrimónio.
  - Chama «padrinhos» ou «testemunhas» às testemunhas. Tem emendas com «digo» e rubrica as emendas na margem com «Ag.ar».
  - Na sua ausência casaram o R.do Bernardo de Carvalho (`m0018-e-01`) e o R.do Bernardo Dias (`m0023-d-01`).
  - O seu último termo é o de 10/06/1793 (`m0025-e-01`).
- **Cura António Lopes** («O Cura Antonio Lopes S…», com rubrica; o apelido final não se lê com segurança), de 04/09/1793 (`m0025-d-01`) a 04/03/1794 (`m0028-e-01`).
  - A fórmula é «se receberão in facie Ecclesiae na minha presença, e de muita gente desta freguesia, avendo primeiro toque de sinos, banhos corridos, alcançado licença do ordinario de Pinhel».
  - Diz se os nubentes são solteiros ou viúvos e separa «padrinhos» de «testemunhas». Escreve «Sima Coa» e «treȝ».
- **Cura Alexandre Vaz Rodrigues**, de julho de 1794 (`m0028-d-01`) a 25/06/1814 (`m0088-e-01`). Escreve também os batismos do B3 destes anos.
  - No lote 3 a assinatura leu-se «O Cura Alex.e Fr.co Roiz». Desde `m0038`/`m0039` lê-se com clareza «O Cura Alex.e Var Roiz», e por extenso «O Cura Alex.e Var Rodrigues» (`m0041-d-01`, `m0048-e-02`): é Vaz, como no S8 B4 («O Cura Alex.e Vaz»). É a mesma mão.
  - Letra grossa e irregular, com tinta borrada. Faz o «z» como um «l»: «dole» = doze, «dilasete» = dezassete, «deloito» = dezoito, «trele» = treze, «Jolé» = José, «Rola» = Roza, «Luila» = Luiza, «Var» = Vaz.
  - Faz também o «ç» como um «l» («Calador» = Caçador), e ainda «onle» = onze, «Delembro» = Dezembro, «Loceiro» = Louceiro; escreve «treʃ», «douʃ»/«doiʃ», «oto»/«outo».
  - Às vezes faz o «P» como um «C»: «Cacheco» = Pacheco (`m0053-e-01`).
  - Em `m0056` esquerda assina por extenso «Alex.e Vaz Rodriguez».
  - No lote 6 lê-se ainda «Rolaria»/«Rlaria» = Rozaria, «delajete» = dezassete, «delasseis» = dezasseis, «Lusia» = Luzia, «Rulo» = Ruço, «Carvilho»/«Corrilho» = Carrilho, «Gracia» = Garcia e «Marcoz» = Marcos.
  - Em julho e agosto de 1809 os termos dizem que as dispensas de consanguinidade são dadas pelo bispo de Pinhel, D. Bernardo Beltrão («Dom Bernardo Beltram»), «por nam haver recurso a Curia Romana» nem Núncio no Reino, por causa da invasão dos franceses (`m0069-d-01` a `m0072-d-01`). Nesses dias há vários casamentos seguidos: dois a 22/07, um a 28/07, cinco a 29/07 e um a 05/08.
  - No lote 7 lê-se ainda «doij» = dois, «delaseis» = dezasseis, «Oleecera» = Oliveira, «Thiadora» = Teodora, «Theotonio» = Teotónio, «Seguera» = Segura, «Balena» = Balona, «Coreira» = Pereira (o «P» como um «C»), «Monsa» = Manso e «Roelo»/«Rello» = Claro.
  - Desde 1812 os casamentos celebram-se quase sempre na Capela de São Modesto, e desde novembro de 1812 vários termos (e margens) dizem que os noivos tiveram licença do Magistrado. Com a licença do cura casaram ali o Reverendo … Reitor do Vale (`m0080-e-02`), o muito Reverendo António de Proença?, de São João (`m0081-e-02`), e o Padre Joaquim Afonso?, de Alfaiates (`m0084-d-01`).
  - As dispensas do bispo de Pinhel continuam em `m0073-e-01` e `m0074-e-01` (agosto a novembro de 1809).
  - Escreve «garlia»/«Guarlia» por Garcia e «coatto» por quatro.
  - Com a sua licença casaram o capelão José Lages, da Nave (`m0040-d-01`), um Reverendo António … (`m0043-e-02`), o Reverendo Francisco Gomes Moreira, da Aldeia da Ponte (`m0044-e-01`, termo escrito a 6 de setembro), o Reverendo Bernardo Dias, cura de Valdespinho (`m0053-d-01`), e o Reitor Joaquim José César Monteiro (`m0054-e-01`).
  - Fecha com «e para constar fiz este termo que assino dia mez era ut supra» e às vezes omite o ano no corpo (`m0034-d-01`).
  - No lote 8 lê-se ainda «Dole» = doze, «Clonte» (vinte e …?, `m0086-d-02`), «Balam» = Balão e «Carvilho» = Carrilho.
- **Cura Joaquim Afonso** («O Cura Joaq.m Affonso», com rubrica), natural de Alfaiates, de 26/11/1814 (`m0088-e-02`) a 16/01/1819 (`m0098-d-01`). É o padre Joaquim Afonso do S8 B4 `m0087-e-02` e o que casou em `m0084-d-01`.
  - Letra mais clara. Faz o «c» como um «l»: «Selelebrarão», «linlo»/«Cinto» = cinco, «Gralia»/«Garlia» = Gracia = Garcia, «Lulas» = Lucas, «Milaella» = Micaela, «Pazloa» = Páscoa, «Guentaira» = Quinteira.
  - Até fevereiro de 1815 os casamentos são ainda na Capela de São Modesto; desde 25/02/1815 (`m0089-e-02`) são na Igreja Matriz. Um, de 17/12/1814, é na Misericórdia (`m0088-d-02`).
  - Indica as dispensas na margem («dispensarão em 4.º grao de consanguinidade») e às vezes no corpo (dispensa da proclamação do Advento em `m0094-e-02`).
  - A 28/11/1816 casa José António Arménio, solteiro, natural do Reino de Nápoles («Cortello de Maratia»?, bispado de «Solerno»?), com Maria Joaquina de Almeida, viúva de António Ribeiro, do bispado de Viseu; o bispo de Pinhel dispensou-os das diligências (`m0094-e-01`). Os nomes leem-se com clareza e o termo fica confirmado.
  - O próprio cura e a irmã, Eufémia Afonso (lida «Eufrásia?» no lote 8 e corrigida no lote 9), são testemunhas em `m0092-d-02` e `m0095-d-01`; já fora de funções, «o Reverendo Joaquim Afonso, da Vila de Alfaiates, e sua irmã Eufémia, solteira» testemunham em `m0099-e-02` (20/05/1820).
- **Cura João Baptista Gonçalves** («O Cura João Bap.ta Gon.z», por extenso «O Cura João Baptista Gonçalves»), desde 21/08/1819 (`m0098-d-02`) até ao fim do livro.
  - Começa «depois de feitas as diligências … recomendadas pelo Concílio Tridentino, Constituição e Pastorais do Ex.mo Prelado» e diz que assistiu «uma grande parte desta povoação por toque de sinos»; casa na Igreja Matriz (no primeiro termo, «Igreja Paroquial»).
  - Faz o «c» como um «l» e o «s» como um «t»: «Gralia»/«Garlia» = Garcia, «Rulo» = Ruço, «Manta» = Mansa; escreve «Preira» por Pereira.
  - Em `m0100-e-01` assiste Josefa Caetana, «sobrinha do actual cura».
  - Em `m0101` direita escreve três termos do mesmo dia, 07/01/1822, com as testemunhas só no último.

## Regras próprias deste livro

- **Batismos escritos por engano:** ficam só nas notas de página (ver acima).
- **Padrinhos de Dias e de Aguiar e Silva:** são testemunhas. Ficam só na nota, como as testemunhas do C1.
- **Furriel:** num nubente ou num pai deixa o termo pendente (`m0013-e-01`, `m0013-d-01`, `m0014-e-01`, `m0045-d-02`, `m0046-d-01`, `m0049-d-02`, `m0051-e-01`, `m0054-e-02`, `m0054-d-01`, `m0054-d-02`, `m0058-e-02`); numa testemunha, não (António Martins Forriel em `m0037-e-01` e `m0038-e-02`; Domingos Martins Furriel em `m0060-e-01`; Manuel Martins Furriel em `m0088-e-01`; Ana Martins «Forriela» em `m0088-d-01`). No lote 8 fica pendente pelo Furriel `m0089-d-02` (João Martins «Forriel», pai da noiva) e no lote 9 `m0101-e-01` (Maria Martins «Furriella», mãe da noiva); Manuel Martins «Forriel», testemunha em `m0098-e-01`, não conta.
- **Margem e corpo:**
  - quando a margem diverge de um corpo claro, fica o nome do corpo, com nota: Luísa Antunes, e não «Luiza Nunes» (`m0020-e-01`); Maria Lourença, e não «Maria Gra-» (`m0024-d-02`);
  - quando o dia, o mês ou o ano do corpo e da margem divergem, o termo fica pendente (`m0015-d-01`, `m0021-d-01`);
  - quando o corpo omite um nubente e só a margem o nomeia, o termo fica pendente, como no C1 `m0063-d-01` (`m0023-e-01`);
  - Maria Dias no corpo e «M.a Pires» na margem: fica Maria Dias (`m0030-d-02`);
  - «Cosmina?» Jorge num corpo pouco claro e «Anna Jorge» na margem: o termo fica pendente (`m0055-e-01`);
  - Quitéria «Carvalha» no corpo e «Carv.o» na margem: fica Carvalha (`m0064-e-01`);
  - «José / Nunes» no corpo e «José / Ant.es» na margem: fica José Nunes (`m0070-d-01`);
  - «Antoni…» cortado no fim da linha do corpo e «Andre» na margem: o termo fica pendente (`m0068-d-02`);
  - os pais da noiva só na margem («f.a de Joam Esteves e de M.a Jorge»), num corpo que não os nomeia: ficam nos campos, com nota (`m0067-d-02`);
  - «Luiza / Seguera» no corpo e «Luiza da Fonseca» na margem: fica Luísa Segura, que o S8 B3 e o C00001 apoiam na mãe Rosária Segura (`m0080-d-02`);
  - «Joam Martins» no corpo, que repete o noivo do termo anterior do mesmo dia, e «M.el Miz» na margem: o termo fica pendente (`m0081-d-02`);
  - uma declaração na margem («Declaro q o Pai da contraente se chama … digo … Rodriguez») que corrige um pai já ilegível no corpo: o termo fica pendente (`m0073-e-01`);
  - um borrão sobre o apelido da noiva no corpo («Luiza Mar[…]»), esclarecido na margem («… que he Luiza Miz», com rubrica): fica Luísa Martins, confirmado (`m0088-e-01`).
- **Ano omitido no corpo:** quando o fecho diz «era ut supra», toma-se o ano do termo anterior e o termo fica confirmado, como no C1 `m0032` (`m0034-d-01`, 17/11/1796).
- **Revalidação:** o casamento de Domingos Robalo × Maria Gonçalves de 14/01/1797 (`m0035-e-01`, confirmado) foi repetido em abril de 1797 (`m0035-d-02`), depois da dispensa do impedimento de consanguinidade que tinham ocultado. A repetição fica pendente para não duplicar o casamento, como no C1 `m0145-d-02`.
- **«No mesmo dia» depois de um pendente:** quando o termo anterior fica pendente só pelos nomes e a sua data é clara, o termo «do mesmo dia» fica confirmado com essa data (`m0075-e-02`, `m0077-d-01`), como a regra do C1 para os termos pendentes só pelo Furriel.
- **Casamento repetido:** a 28/05/1808 (`m0069-e-01`) o livro casa outra vez Luís Gonçalves, filho de Manuel Gonçalves Louceiro e de Isabel Gonçalves Quinteira, com Luísa Nunes, que já tinham casado a 03/09/1798 (`m0039-e-02`). O termo não diz viúvos e a mãe da noiva diverge; fica pendente.
- **Termo e batismo do S8 divergentes:** quando o termo dá claramente um pai ou uma mãe diferente do que o batismo do S8 dá como avô ou avó, fica o nome do termo, com nota da divergência: Brízida Nunes, e não Nabais (`m0031-e-01`); Teodora Afonso, e não Gonçalves (`m0031-d-01`); Maria Gonçalves, e não Maria Lourença (`m0030-d-02`); Maria Jorge, e não Páscoa Gonçalves (`m0036-e-01`); Maria Lopes, e não Maria Martins (`m0036-d-01`); Isabel Vaz, e não «[…] de Mattos» (`m0039-d-02`); Caetana Maria, e não Caetana Lopes (`m0040-d-01`); Ana Fernandes, e não Ana Pereira (`m0042-e-01`); Maria Mendes, e não Maria Nunes (`m0042-e-02`); Manuel Fernandes Monteiro e Marcelina Fernandes, e não os avós paternos do S8 B4 `m0078-e-02` (`m0068-e-02`); Luísa Martins para as duas mães, e não os avós do S8 B4 `m0111-e-01` (`m0070-e-01`).
- **Termo e casais do S8 divergentes:** em `m0095-e-02` o corpo escreve claramente «Luiza Nunes» (mãe do noivo) e «Luiza Nabais» (mãe da noiva), e o S8 B3 tem Manuel Fernandes Farinha × Luísa Gonçalves e Manuel Alves × Lúcia Nabais: fica a forma do termo, com nota. Também em `m0099-d-03` (Joaquina Jorge, mãe do noivo; o S8 B3 tem Manuel Gonçalves de Antão × Joaquina Nunes) e em `m0100-d-02` («Manoel Luiz», pai do noivo Manuel Martins Tolda; o S8 B3 tem António Luís Tolda × Luísa Martins).
- **Dois termos do livro divergentes:** a mãe de Manuel Martins André é Catarina Martins no seu termo (`m0051-e-02`, corpo claro) e Catarina Nunes no do irmão Francisco (`m0049-e-01`); cada termo fica com a sua forma, com nota.
- **Complementos duvidosos ou variáveis ficam fora do campo, na nota:**
  - «Sogrado»/Logrado (`m0004-e-01`), que Dias escreve «Logrado» e fica no campo em `m0007-e-02`;
  - «de Lora/Laro/Loro» (`m0004-d-01`);
  - «Manta»? (`m0007-d-01`);
  - «Santo»? (`m0010-e-01`);
  - «Perbura»? (`m0011-d-02`);
  - «de Guimar» (`m0012-e-01`; o S8 B2 escreve de Guiomar);
  - «do lugar da Sord.a»? (`m0011-e-01`);
  - «dos Focos»? (`m0014-e-02`; o S8 B3 chama ao noivo Paulo Nunes Fogeiro);
  - «Balote»?/«Balozo»? (`m0014-d-02`, `m0020-e-01`);
  - «Sapiás»?/«Sopáis»? (`m0027-e-01`), «per Loura» (`m0027-d-01`), «da Lianor»? (`m0028-d-02`), «Bernardo»? (`m0030-e-01`), «Rz»? (`m0030-d-02`), «Meitelo»? e «Caguenita»? (`m0033-d-01`), «Baldeijo»? (`m0034-d-02`), «Quinteira» só da margem (`m0035-e-01`), «Canna Mora»? (`m0036-e-01`) e «Daniel»? (`m0036-d-01`);
  - «dos Santos» só da margem (`m0038-e-01`), «Vugarte»?/«Nogueira»? (`m0039-e-01`), «de Marcos»?, «Camalheiro»? e «de Perloza»? (`m0039-d-02`), «Maytuso»? (`m0040-d-01`), «Miguel» (`m0042-e-01`), «Correia» só da margem (`m0042-d-01`), «Garciona»? (`m0043-e-02`), «Jacenta» (`m0043-d-01`), «Melindo»? (`m0047-e-02`) e «Farinha» só da margem (`m0048-d-01`);
  - «Bando»? só da margem (`m0049-e-02`), «das Esteveiras»? (`m0053-e-01`), «Carapinheira»? só da margem (`m0056-e-01`) e «Santo»? (`m0056-d-01`);
  - «da Ensinça»?/«da Infuca»? (`m0062-e-01`), «Rulo» = Ruço (`m0064-e-02`) e «Lagas»?/«Calças»? (`m0069-e-02`);
  - «de Fontam»? (`m0084-e-01`);
  - «em braçai»?/Ambrósia? (`m0088-e-02`), «Esludeiro» (Escudeiro?) (`m0088-d-02`), «dos Meios»? e «Dona» (`m0088-d-03`), «Sagas» (`m0089-d-01`) e «Morteiro»?/«Marteiro»?, sublinhado (`m0095-e-01`);
  - «Meirinha» só da margem, na noiva de `m0098-d-02` (no corpo fica na mãe dela, Maria Jorge Meirinha), «Grenilho»? (`m0100-e-01`, o pai da noiva), «R.ta»? (`m0101-e-02`, a mãe da noiva) e «Arrendatorte»? (`m0101-e-01`, pendente).
- **Formas escritas que se mantêm:**
  - «Pallos» → Palos, com P claro (`m0007-d-01`), embora o S8 tenha o casal José Galos × Maria Jorge;
  - Balona/Balão (`m0012-d-02`), Sagaz, Robala;
  - Garcia, quando escrito «garcia»/«gorcia»; Gracia, quando escrito «gracia»;
  - Guiomar Afonso (`m0003-e-01`), embora o batismo S8 da noiva dê Guiomar Martins;
  - Domingos Gonçalves do Alferes (`m0015-e-01`), embora o C1 escreva Domingos Gonçalves Lucas;
  - Isabel da Sagaz (`m0019-d-01`), que em `m0010-d` é Isabel Sagaz;
  - Teresa Fernandes Clara (`m0022-d-01`), no corpo e na margem;
  - Quitéria Carvalha (`m0064-e-01`) e Isabel Carvalha (`m0070-e-01`), como Luísa Carvalha no lote 5;
  - Maria Robala (`m0073-e-02`, `m0073-d-01`), Bárbara Mansa (`m0077-d-02`), Teresa e Luísa Carvalha (`m0079-e`);
  - Maria Martins Mana e Manuel Martins Mano («Manna», «Manno», `m0097-e-02`), Maria Mansa («Manta», `m0100-d-02`, com «M.a Mansa» na margem), Rosária Segura («Segu-/ra», `m0101-d-03`, como no C00001) e Manuel Martins Tolda (`m0100-d-02`, no corpo e na margem);
  - Maria Mansa (`m0085-e-02`), Ana Robala (`m0085-d-02`), Maria Carrilha (`m0086-e-01`), Maria Pires Robala (`m0088-d-02`), Maria Micaela de Almeida Furtada (`m0088-d-03`), Luísa Carrilha (`m0089-e-02`), Joaquina Carrilha (`m0093-e-01`) e Catarina Martina, mãe do noivo napolitano (`m0094-e-01`).
- **Corroboração externa:** os casais exatos do S8 ou do C1 decidiram:
  - a mãe da noiva sob mancha em `m0004-d-01`, pelo C1 `m0085-e-01`;
  - a mãe da noiva sob a dobra em `m0005-d-01`, pelo batismo S8 B2 `m0220-d-02`;
  - o pai da noiva em `m0012-e-01`, pelo S8 B2 e pelo batismo B3 `m0033-d`, com os mesmos padrinhos;
  - a noiva e o pai em `m0012-d-02`, pelo S8 B2, pelo C1 e pelo B3 `m0098`;
  - o apelido Lavrador do pai da noiva em `m0019-d-02`, pelo casal exato do S8 B2 `m0185` e `m0197`;
  - a mãe da noiva, sob mancha, em `m0016-e-01`, pelo S8 B2 `m0244` e pelo C1 `m0083`;
  - a mãe do noivo («Maria e Nabays»?) e a da noiva («Luiza Mar…a Mansa») em `m0028-d-02`, pelos casais exatos do S8 B2 `m0244`, do C1 `m0083` e do C1 `m0119-d-01`;
  - o pai da noiva («J.e Rz? Dias») em `m0030-d-02`, pelo batismo S8 B3 `m0113-e-01`;
  - a noiva «Elena» em `m0036-e-01`, Helena Gonçalves como no batismo S8 B3 `m0098-e-03`;
  - o pai da noiva («Antunez», que parece «Matteuz») em `m0038-d-01`, pelo batismo S8 B3 `m0109-d-01`;
  - o pai do noivo, sob um borrão, em `m0039-d-02`, pelo casal exato Manuel Nunes × Isabel Vaz (S8 B2 `m0233`, C1 `m0149`, C2 `m0003`);
  - a mãe do noivo, apertada, em `m0041-d-01`, pelo batismo S8 B3 `m0117-e-01`;
  - «Rebello» em `m0041-e-02`, pelo C1 `m0094`;
  - a mãe do noivo («Ayor») em `m0046-e-01`, Maria Jorge pelo S8 B2 `m0248` e pelo C1 `m0082` e `m0140`;
  - a mãe do noivo («Cathna») em `m0046-d-01`, Ana Nabais pelo C2 `m0007` e `m0032` e pelo S8 B4 `m0014-d-02` (o termo fica pendente pelo Furriel);
  - o apelido do noivo e do pai (Antunes?/Nunes?) e a mãe da noiva («Ra-/[mos]») em `m0050-e-01`, pelos casais exatos Manuel Nunes × Rita Martins e Manuel Vaz × Maria Ramos e pelo batismo S8 B4 `m0014-e-01`;
  - o noivo «Cacheco» e o pai «gamido» em `m0053-e-01`, José Nabais Pacheco e Domingos Nabais Garrido pelo batismo S8 B4 `m0013-d-01`;
  - o pai da noiva em `m0057-e-01` («Mig[uel]» começado e logo «Manoel Lopes»), Manuel Lopes pelo batismo S8 B4 `m0021` e pelo S8 B3 `m0010`;
  - «Loceiro» em `m0059-e-01`, Louceiro pelo C00001 `m0027` (Teresa Gonçalves Louceira);
  - «Rolaria» em `m0062-d-01` e «Rlaria» em `m0064-e-01`, Rosária pelo S8 B3 `m0083` e pelo B4 `m0084-e-02` e `m0120-e-03`;
  - «Manoel Carvilho» e «Luila Gonçalves» em `m0065-d-02`, Manuel Carrilho e Luísa Gonçalves pelo termo do irmão (`m0066-d-02`), pelo C1 `m0107-e-01` e pelo C2 `m0047`;
  - o pai do noivo em `m0069-e-02`, meio coberto pela rubrica, Anselmo Nunes pelo batismo S8 B4 `m0117-d-02`, que dá também os avós maternos;
  - «de Marcoz» em `m0069-d-01`, de Marcos pelos casais do S8 B3 `m0013`, `m0039` e `m0063`;
  - «Alfaia-/ta» em `m0072-d-01`, José Nunes Alfaiate pelo C1 `m0137-d-01`, pelo S8 B4 `m0143` e pelo C00001 `m0047`/`m0076`;
  - «Roelo» em `m0079-e-01` e «Rello/Roelo» em `m0084-d-01`, Claro pelo C2 `m0047-e-01` (José Fernandes Claro, filho de Manuel Fernandes Claro e de Ana Nunes, casado com Maria Carrilha);
  - «Mar-/tinho» em `m0079-d-01`, Manuel Martins Martinho × Isabel Fernandes pelo S8 B3 e B4;
  - «Balena» em `m0081-e-01`, Maria Balona pelo S8 B3 (Maria Gonçalves Balona) e pelo C00001;
  - «Seguera» em `m0080-d-02`, Segura pelo S8 B3 e pelo C00001 (Rosária Segura);
  - o noivo e a noiva de `m0082-d-01`, sob manchas de água, José Nunes × Joaquina Garcia pelo batismo S8 B4 `m0103-e-01`, que dá também os quatro avós;
  - «Ant.a Gralia», viúva de Manuel Robalo, em `m0089-e-01`, Antónia Garcia pelo casamento C2 `m0058-d-01`;
  - «Lulas» em `m0092-e-02`, João Gonçalves Lucas × Bárbara Gonçalves pelo S8 B3 e pelo C2;
  - «Balam» em `m0093-d-01`, José Gonçalves Balão × Rosária Martins pelo S8 B3 e pelo C2;
  - «Luiza Gonsalves Guentaira» em `m0094-d-01`, Luísa Gonçalves Quinteira pelo casal exato Manuel Carrilho × Luísa Gonçalves Quinteira do C2 `m0047-e-01` e `m0066-d-02`;
  - a mãe da noiva de `m0090-d-01` («Nadiais»/«Nabais»?, pendente no lote 8), Jerónima Nabais pelo mesmo casal, João Martins × Jerónima «Nab~», naturais de Valdespinho, escrito claramente pelo cura seguinte em `m0100-e-01` (08/11/1820); o termo passou a confirmado no lote 9, como o C1 `m0119-d-02`;
  - «Rulo» em `m0099-d-03`, José Fernandes Ruço × Maria Nunes pelo S8 B4 e pelo C00001;
  - a mãe da noiva de `m0101-e-02` («Maria Lourença R.ta»?), Maria Lourença pelo casal Manuel Dias × Maria Lourença do C2 e do C00001.
- **Corroboração que não basta:** nos pendentes `m0020-d-01` e `m0023-e-01`, o B3 (`m0062`, `m0099`) tem o casal, mas o termo deixa por ler um nome ou omite a noiva no corpo; fica registado nas dúvidas e na leitura parcial. Em `m0048-e-02`, o B4 `m0004-e-01` dá a um Bernardo Nunes os pais Manuel Nunes Alfaiate e Maria Gonçalves, mas o nome do pai no termo não se lê. Em `m0051-d-01`, o batismo S8 B4 `m0018-d-02` tem o casal e os avós, mas a mãe do noivo não se lê nem lá nem no termo. Em `m0052-e-03`, o S8 B4 `m0036` e as testemunhas de `m0059-d-01` («Domingos Correia e sua mulher Quitéria Martins») apontam para Correia, mas o mês («Dezembro», entre junho e agosto de 1803) é duvidoso. Em `m0071-d-01`, o batismo S8 B4 `m0054-d-03` confirma o noivo Manuel Pereira e a noiva Maria Luís, mas o apelido da mãe da noiva não se lê. Em `m0081-e-02`, o termo `m0082-e-01` confirma o pai do noivo (Manuel Nunes Martinho × Páscoa Gomes), mas o dia do mês não se lê. Em `m0086-d-02`, o casal José Nunes (do) Baltasar × Maria Paula está no S8 B4 `m0104-e-02`, no C00001 `m0061-e-02` e no C00002 `m0009-e-01`, mas o dia do mês não se lê. Em `m0091-e-02`, o S8 B4 e o C00001 têm o casal Domingos Luís × Maria Lourença, mas a mãe do noivo não se lê.

## Pendentes

| ID | Data | Motivo |
|---|---|---|
| `S8-C2-m0003-d-01` | 13/08/1785 | Manuel Lopes Canhoto × Maria João. O nome da mãe do noivo está sob uma mancha («Joan.a? Cr…? es Pata?») |
| `S8-C2-m0005-e-01` | 12/01/1786 | Hierónimo Pires × Doroteia «G?olos». A inicial do apelido da noiva e do pai (Galos? Palos?) não é segura e o S8 não tem um casal António Galos/Palos × Catarina; o apelido da mãe da noiva não se lê |
| `S8-C2-m0009-d-01` | 10/09/1786 | Manuel Fernandes da Mansa × Maria Fernandes. O nome do pai do noivo («Adre»?, André?) não é seguro |
| `S8-C2-m0013-e-01` | 20/05/1790 | Gabriel Vaz × Maria Martins. O pai da noiva é Manuel Martins Furriel |
| `S8-C2-m0013-d-01` | 10/01/1790 | João Martins Furriel × Luísa Nabais. O noivo e o pai são Furriel |
| `S8-C2-m0014-e-01` | 19/06/1790 | Sebastião Gonçalves Ambrósio × Maria Martins. O pai da noiva é José Martins do Furriel |
| `S8-C2-m0015-d-01` | 03/11/1790 ou 1791 | Domingos Martins × Maria Luís. O corpo diz 1791 e a margem 1790 |
| `S8-C2-m0016-d-01` | 15/11/1790 | Manuel Fernandes Claro × Maria Nunes. A mãe do noivo foi emendada para «Maria Nunes», e o S8 B2 e o C1 dão Maria Martins |
| `S8-C2-m0020-d-01` | 05/09/1791 | Francisco Rodrigues × Bernarda Gonçalves. O nome próprio do pai do noivo está sob uma mancha (José, pelo B3 `m0062`?) e o da mãe («Ilaroza»?) não se lê |
| `S8-C2-m0021-d-01` | 22/01 ou 22/02/1792 | José Antunes × Quitéria Gracia. O corpo diz fevereiro e a margem janeiro |
| `S8-C2-m0024-e-01` | 15/09/1792 | Manuel Manso × Ana Nunes. O apelido do pai da noiva («N…hes») e o nome da mãe («Maria Igres»?) não são seguros |
| `S8-C2-m0024-d-01` | 02/03/1793 | Domingos Martins do Reduto × Catarina Esteves. A mãe do noivo está emendada e borrada («Maria M…»?), e o C1 `m0105-e-01` dá Catarina Fernandes |
| `S8-C2-m0026-d-01` | 23/10/1793 | Manuel Gonçalves Balão × Francisca Fernandes. O pai do noivo tem o nome do padrinho (Manuel Gonçalves Correia) e a mãe foi emendada com «digo»; o C1 `m0104-e-01` dá José Gonçalves Balão e Maria Afonso |
| `S8-C2-m0028-d-01` | 07 ou 17/07/1794 | José Francisco × Maria Robalo. O corpo diz «sette» e o fecho «1?»; o pai do noivo (António Gonçalves, sem mãe) diverge do B3 `m0078-e-02` (Pedro André e Ana Francisca) |
| `S8-C2-m0029-e-01` | 04/10/1794 | Manuel Fernandes Claro × Luísa Nunes. O nome do pai do noivo está sob uma mancha e os pais da noiva não se leem com segurança |
| `S8-C2-m0029-d-01` | 03/02/1795 | Manuel Lopes de Amaral × Angélica Martins. A noiva foi emendada de Maria Fernandes, mas os pais ficaram Manuel Fernandes e Maria Nunes; o B3 `m0093-e-01` dá outros pais |
| `S8-C2-m0029-d-02` | maio de 1795 | José Marques × Luísa Gonçalves. O dia («treȝ») está escrito por cima de outra palavra, com outra na entrelinha |
| `S8-C2-m0032-d-01` | 29/05/1796 | Luís Martins × Bernarda Nabais. A mãe do noivo («Anna de Matta»?) não é segura e o B3 dá outras leituras |
| `S8-C2-m0033-e-01` | julho de 1796 | Luís Lourenço × Luísa Martins. O dia não se lê («seteȝ»?) |
| `S8-C2-m0035-d-02` | abril de 1797 | Domingos Robalo × Maria Gonçalves. Revalidação, depois da dispensa, do casamento de 14/01/1797 (`m0035-e-01`); o dia está emendado |
| `S8-C2-m0044-d-01` | 30/01/1800 | João Lopes × Ana Gonçalves. As mães dos dois noivos não se leem sob a tinta transpassada; a naturalidade e a nota marginal são incertas |
| `S8-C2-m0045-e-01` | 15/02/1800 | João Rodrigues × Maria Nunes. O nome do pai da noiva («Breabonte»? Boaventura?) não é seguro |
| `S8-C2-m0045-d-02` | 24/02/1800 | Manuel Martins × Maria Gonçalves. O pai do noivo é António Martins Furriel |
| `S8-C2-m0046-d-01` | 29/06/1800 | José Martins × Maria Martins. O pai da noiva é Francisco Martins Furriel |
| `S8-C2-m0047-d-02` | 18/10/1800 | Manuel Fernandes × Maria Afonso, de Vila Boa. O nome da mãe da noiva (Matilde? Natália? … de Negros?) não é seguro |
| `S8-C2-m0048-e-01` | janeiro de 1801 | José Fernandes × Isabel Antunes. O dia está sob um borrão («dele…te», provável 17); a mãe do noivo, Ana Garcia, não tem casal no S8 |
| `S8-C2-m0048-e-02` | 14/02/1801 | Bernardo Nunes × Maria Nabais. O nome do pai do noivo («Marco[s]? … nez») não é seguro |
| `S8-C2-m0048-d-02` | 20/05/1801 | José Rodrigues Penha × Maria Afonso Pereira. O nome da mãe da noiva não é seguro |
| `S8-C2-m0049-d-02` | 05/06/1802 | Manuel Nunes × Ana Martins. O pai da noiva é António Martins Furriel |
| `S8-C2-m0051-e-01` | 16/02/1803 | Manuel Nabais × Maria Martins. O pai da noiva é João Martins Furriel (o apelido parece riscado no corpo) |
| `S8-C2-m0051-d-01` | 21/05/1803 | Francisco Martins Viegas × Ângela Nunes. O nome da mãe do noivo («Di-/[?] Maria Afonso [Figueiredo?]») não é seguro |
| `S8-C2-m0052-e-03` | «07/12/1803» | Domingos C.ra?/P.ra? × Quitéria Martins. O mês («Dezembro») está fora de ordem, entre junho e agosto de 1803; o apelido abreviado do noivo e do pai e os das mães são incertos |
| `S8-C2-m0053-d-02` | 28/01/1804 | Manuel [José?] × Maria Gonçalves. O segundo nome do noivo, o apelido da mãe do noivo e o nome do pai da noiva não se leem; sem corroboração |
| `S8-C2-m0054-e-02` | 07/08/1804 | Manuel Martins Furriel × Ana Nabais. O noivo e o pai são Furriel |
| `S8-C2-m0054-d-01` | 08/08/1804 | António Martins × Ana Martins. O pai da noiva é Manuel Martins Furriel |
| `S8-C2-m0054-d-02` | 07/10/1804 | José Gonçalves de Ambrósio × Maria Martins. O pai da noiva é António Martins Furriel |
| `S8-C2-m0055-e-01` | 03/11/1804 | António Martins × Ana? Jorge. A noiva é «Cosmina?» no corpo e «Anna» na margem |
| `S8-C2-m0056-d-02` | 13/05/1805 | Manuel Lourenço × Maria das Neves, do Bispado da Guarda. Os pais da noiva («Paulo Ca-/simiro?» e «Rita Neves?») não se leem com segurança |
| `S8-C2-m0058-e-02` | 13/01/1806 | Domingos Martins Furriel × Maria Martins. O noivo e o pai são Furriel |
| `S8-C2-m0064-d-01` | 04/07/1807 | Luís Lourenço × Eufémia Garcia. Os nomes dos pais da noiva («Fran.co?»/«Frontyl?» Garcia e Maria «Velhy?»/«Neves?») não são seguros |
| `S8-C2-m0065-e-01` | 1807 | «António?/Tomé?» Gonçalves × Maria Gonçalves. A data e o noivo estão sob mancha |
| `S8-C2-m0065-d-01` | 1807 | Noivos sob mancha forte («… Nabais e Catarina?…»); data, nomes e pais ilegíveis |
| `S8-C2-m0066-d-01` | outubro de 1807 | Gabriel Rodrigues × Rita Martins, viúvos. O dia («delajete», 17?) está sob mancha |
| `S8-C2-m0067-e-01` | 1807 ou 1808 | Manuel Martins × Ana Gonçalves. Sem dia nem mês legíveis; o apelido do pai da noiva não se lê |
| `S8-C2-m0067-d-01` | 16/01?/1808 | António Antunes × Jacinta Fernandes. O mês não é seguro; o apelido do noivo e a mãe dele não se leem |
| `S8-C2-m0068-d-01` | 14/05/1808 | Manuel Garcia × Rosária Robalo. O apelido da mãe da noiva («Iſteves»: Esteves? Vieira?) não é seguro e não há corroboração |
| `S8-C2-m0068-d-02` | 14/05/1808 | «António?/André?» Luís × Maria Nunes. O nome próprio do noivo é «Antoni…» no corpo e «Andre» na margem |
| `S8-C2-m0069-e-01` | 28/05/1808 | Luís Gonçalves Louceiro × Luísa Nunes. O casal já casou a 03/09/1798 (`m0039-e-02`); o termo não diz viúvos |
| `S8-C2-m0071-d-01` | 29/07/1809 | Manuel Pereira × Maria Luís. O apelido da mãe da noiva («Ma-/sra») não se lê |
| `S8-C2-m0073-e-01` | 31/08/1809 | Paulo Lourenço × Maria Gonçalves. O pai da noiva não se lê no corpo, e uma declaração na margem dá outro nome, também ilegível |
| `S8-C2-m0075-e-01` | 20/01/1810 | Manuel Carrilho × Luísa Esteves. Um borrão cobre o pai do noivo e o nome próprio do pai da noiva não se lê |
| `S8-C2-m0076-d-01` | 02/08/1810 | José Martins × Maria Gonçalves. O complemento do pai do noivo («de queir…») e o apelido do pai da noiva («d. Rola») não se leem |
| `S8-C2-m0077-e-02` | 06/10/1810 | Manuel Vaz × Luísa Dias. O apelido da mãe do noivo está emendado («da Ne…») |
| `S8-C2-m0080-e-02` | 22/06/1812 | José António, do Vale × Francisca Rodrigues. O nome do pai da noiva («João …ri Al…») e a naturalidade dela não se leem |
| `S8-C2-m0081-e-02` | janeiro de 1813 | Luís Nunes × Maria Martins. O dia do mês não se lê, junto a um rasgão |
| `S8-C2-m0081-d-02` | 18/01/1813 | João? ou Manuel? Martins × Vitória Gonçalves. O corpo repete «João», o noivo do termo anterior do mesmo dia, e a margem diz «Manuel» |
| `S8-C2-m0082-e-01` | 06?/02/1813 | Domingos Nunes × Maria Nabais. O apelido do pai da noiva («…xa-/val») não se lê e o dia está desbotado |
| `S8-C2-m0084-e-02` | 27/09/1813 | Manuel Nunes × Ana Fernandes. O apelido da mãe da noiva («Gilva»/«Silva») não é seguro |
| `S8-C2-m0086-d-02` | maio de 1814 | José Balão × Maria Paula. O dia não se lê («Vinte e Clonte»; provável 25, porque o termo seguinte é de 26/05/1814) |
| `S8-C2-m0087-d-01` | 06/06/1814 | José … (Vaz?), viúvo, de Alfaiates × Luísa Jorge. O nome e os apelidos do noivo não se leem; a nota marginal de licença fica por ler |
| `S8-C2-m0089-d-02` | 11/05/1815 | André Soares × Maria José. O pai da noiva é João Martins Forriel; o apelido da mãe da noiva não se lê |
| `S8-C2-m0101-e-01` | 22/10/1821? | Manuel de Matos × Ana Garcia. A mãe da noiva é Maria Martins «Furriella»; uma mancha de tinta tapa parte do dia e do mês |
| `S8-C2-m0101-e-03` | 28/11/1821 | Domingos Martins × Luzia Nunes. O nome do pai do noivo fica num canto rasgado («M.el Fern…/…noel Martins») |

## Verificação

Em 14/12/2026, com o lote 9 (fim do livro), a verificação deu estes resultados:

- **Gerador do suplemento:** `gerar_assentos_s8.py` e `--check` dão 7023 assentos integrados e 2384 pendentes, com 24 779 pessoas e 9647 núcleos no suplemento.
- **Testes e validação:** os testes do gerador passam, e `validar_design.py` dá 0 violações.
- **Conferência do explorador:**
  - das 24 655 pessoas anteriores, 24 649 ficam iguais e entram 124 novas, todas do C2; as seis que mudam são as de `m0095-d-01`, só pela nota (Eufémia);
  - as famílias passam de 18 837 para 18 900;
  - os 251 confirmados e os seus 868 pais batem com o JSON;
  - dos 296 assentos dos lotes 1–8, 294 ficam iguais no JSON; mudam de propósito `m0090-d-01` (pendente → confirmado) e `m0095-d-01` (nota);
  - além das seis pessoas de `m0095-d-01`, a única falha é o aviso de reciprocidade já conhecido (874), que vem da base `dados.js` e é igual antes e depois.

## Revisão dos pendentes (19/12/2026)

Com autorização do utilizador («podes promover, no entanto tiramos as dúvidas com o ti carlos»). Cada pendente foi visto na página inteira, com régua, e em recortes ampliados, sem OCR. Cada palavra duvidosa foi comparada com a mesma palavra noutros termos da mesma mão e, nos nomes, com os batismos e casamentos do S8 da mesma família. Promove-se quando os noivos e a data se leem no corpo e os pais duvidosos têm apoio no S8 (batismos dos filhos do casal, com os avós); quando o corpo e o S8 divergem, vale o corpo e a dúvida vai para o Carlos. As datas que não se leem, os duplicados e os termos da família Furriel ficam pendentes. As leituras que dependem de comparação ficam na nota de cada termo e na lista de perguntas ao Carlos (`~/dev/leitura-c1-trabalho/perguntas_carlos.xlsx`). Decisões em `~/dev/leitura-c1-trabalho/rev_c2_dec.py`, aplicadas por `aplicar_rev_c2.py`.

- 1785–1795 (m0003–m0029): 2 dos 19 pendentes promovidos. Os pais da noiva de 14/01/1786, mal escritos, são Manuel João e Maria Gonçalves, como nos batismos dos netos; a noiva de 16/06/1792, que o corpo esquece, é Maria Martins, pela margem, sem pais nos campos. Ficam pendentes a mancha na mãe do noivo de 1785, o «G?olos» de 1786, o pai «Adre» da Mansa (José da Mansa no S8), os três termos com Furriel, o ano e o mês que divergem entre o corpo e a margem, as mães emendadas ou borradas, o pai do noivo de 1793 escrito com o nome do padrinho, a noiva emendada de 1795 e os dias emendados.
- 1796–1804 (m0032–m0054): nenhum dos 18 pendentes promovido. Ficam a mãe «Anna de Matta», o dia «seteȝ», a repetição do casamento de Domingos Robalo depois da dispensa, a tinta transpassada de 1800, os pais sem leitura («Breabonte», «Marco[s]? …nez», «da Felisa», «Di… Maria Afonso»), o dia borrado de 1801, o mês «Delembro» fora de ordem com o apelido Correia ou Pereira, e seis termos com Furriel.
- 1804–1821 (m0054–m0101): 3 dos 31 pendentes promovidos. A mãe do noivo de 11/11/1804 lê-se Marta Pereira (o batismo de 1816 dá Maria Pereira; vale o corpo); a de 16/09/1815, escrita «Ma-/no Pereira», é Maria Pereira, como em quatro batismos dos netos; o pai da noiva de 11/09/1819 é José da Rosa, como no batismo de 1820. Ficam as manchas e rasgões de 1807–1813, os noivos que divergem entre o corpo e a margem («Cosmina» ou Ana, «Antoni…» ou André, João ou Manuel), o casamento repetido de Luís Gonçalves Louceiro, as mães sem leitura ou com o S8 dividido («Ma-/sra», «Gilva», «Iſteves», «da Ne…»), o dia «Vinte e Clonte» e os termos com Furriel.

Estado depois da revisão: **256 confirmadas e 63 pendentes**.

## Casamentos Furriel (19/12/2026)

Por decisão do utilizador («promove os casamentos Furriel como nos batismos»), os termos que ficaram pendentes só pelo apelido da família (Furriel, Furriela, do Furriel, Vaz da Furriela; escrito Turiel, Tarriel, Farriel, Forriel, Feriel, Furiel) foram promovidos, com o apelido normalizado como nos batismos promovidos (a forma feminina Furriela fica quando o termo a escreve). As outras regras mantêm-se: datas fora da ordem do livro e progenitores só com o nome próprio ficam pendentes, e os complementos inseguros ficam fora do nome, na nota. As dúvidas vão para a lista de perguntas ao Carlos (`~/dev/leitura-c1-trabalho/perguntas_carlos.xlsx`). Decisões em `~/dev/leitura-c1-trabalho/rev_furriel_cas_dec.py`.

11 dos 13 termos com Furriel promovidos: 10/01/1790, João Martins Furriel com Luísa Nabais; 19/06/1790, Sebastião Gonçalves Ambrósio com Maria Martins; 24/02/1800, Manuel Martins com Maria Gonçalves; 29/06/1800, José Martins com Maria Martins; 05/06/1802, Manuel Nunes com Ana Martins; 16/02/1803, Manuel Nabais com Maria Martins; 07/08/1804, Manuel Martins Furriel com Ana Nabais; 08/08/1804, António Martins com Ana Martins; 07/10/1804, José Gonçalves de Ambrósio com Maria Martins; 13/01/1806, Domingos Martins Furriel com Maria Martins; 22/10/1821, Manuel de Matos com Ana Garcia. Fica pendente o de 20/05/1790, com a data fora da ordem do livro. Fica pendente o de 11/05/1815, com a mãe da noiva só com o nome próprio.

Estado depois da revisão: **267 confirmadas e 52 pendentes**.

## Comparação com as transcrições do Carlos (24/12/2026)

Os termos que o Carlos, autor do blogue Saber Soito, também transcreveu foram comparados com o S8, campo a campo. As diferenças que os outros termos do mesmo casal não resolviam foram vistas de novo na imagem original, sem OCR. Corrige-se só o que o original mostra; quando ele confirma o S8, nada muda. Decisões em `~/dev/leitura-c1-trabalho/rev_carlos_dec.py`.

Corrigidos 10: 21/06/1786 (m0007-e-01), pai da noiva José Nunes, não José Álvares; 17/11/1796 (m0034-d-01), mãe do noivo Helena Fernandes, não Clara Fernandes; 07/01/1797 (m0034-d-02), pai da noiva Manuel Pires, não Manuel Nunes; 27/10/1798 (m0041-e-01), pai do noivo Diogo Martins, não Tomé Martins; 28/04/1799 (m0042-d-01), noivo José Carrilho, não José Carvalho, pai do noivo José Carrilho, não José Carvalho, mãe da noiva Ana Martins, não Joana Martins; 23/06/1800 (m0046-e-01), mãe do noivo Maria Vaz, não Maria Jorge; 16/02/1803 (m0051-e-01), pai da noiva José Martins Furriel, não João Martins; 13/06/1807 (m0064-e-01), noiva Quitéria Carrilha, não Quitéria Carvalha, pai da noiva Miguel Carrilho, não Miguel Carvalho; 24/10/1807 (m0066-d-02), mãe da noiva Luísa Fernandes, não Maria Fernandes; 23/09/1815 (m0091-d-01), mãe da noiva Ana Garcia, não Antónia Garcia.

No segundo lote do mesmo dia corrigiu-se mais um: 21/02/1792 (m0021-d-02), pai do noivo Matias Pires, não Mateus Pires, como no batismo de 21/01/1793 (B3 m0070-e-01).

Estado depois da revisão: **267 confirmadas e 52 pendentes**.
