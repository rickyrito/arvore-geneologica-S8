# Casamentos C2 — leitura em curso

Atualizado em 12/12/2026. Comunicar em português.

Este livro é o segundo registo de casamentos do Souto na Torre do Tombo e continua o [C1](RETOMAR_C1.md). O catálogo dá 1786 a 1822. Cada imagem mostra uma página dupla.

- referência `PT/TT/PRQ/PSBG34/002/C2`, com 102 imagens de página dupla (5769×4794);
- transcrição em `fontes/S8/transcricoes/C2-1786-1822.json`;
- IDs no formato `S8-C2-mNNNN-{e,d}-NN` (`e` é a página esquerda e `d` a direita);
- imagens no repositório irmão `arvore-geneologica-S8`, em `fontes/S8/RegistosDeCasamentos/PT-TT-PRQ-PSBG34-002-C2/` (ficheiros `PT-ADLSB-PRQ-PSBG34-002-C2_mNNNN.jpg`).

## Estado e retoma

**Lido:** lote 1, de `m0001` a `m0012`, de 27/05/1785 a 02/07/1789, em 12/12/2026.

- A leitura é visual, sem OCR. Cada página foi lida em quartos sem redução e com recortes ampliados nos nomes e nas datas difíceis.
- **Resultado:** 27 entradas, 23 confirmadas e 4 pendentes.
- **Entram no suplemento:** 138 pessoas e 69 núcleos.

**Próximo passo:** continuar em `m0013`, com o lote 2 (cerca de `m0013` a `m0024`).

- O alto de `m0013` esquerda é o fim do termo de 09/01/1789 (`m0012-d-02`, já lido) e a assinatura de Dias.
- Segue-se o primeiro termo novo, de 20/05/1790 («Aos vinte dias do mez de Maio de mil e sete centos e noventa. Na minha presença…»). A margem diz «Gabriel Vaz e / Bern.da? / M.a Martins»?; ler no lote 2. Os quartos de `m0013` já existem.
- Não há termos entre 02/07/1789 e 20/05/1790, além do de 09/01/1789 escrito fora de ordem.
- Os scripts de trabalho estão em `/Users/ricardorito/dev/leitura-c1-trabalho`, fora do repositório:
  - `build_tc2.py`, com os termos e as notas de página;
  - `cas_lib.py`, que tem agora o parâmetro `hoje` para a data de revisão; o C1 mantém a sua;
  - `c1_lib.py`;
  - `recc.py C2 quartos N` e `crop.py C2 M nome x0 y0 x1 y1 [escala]`;
  - `verificar_cas.js C2 C2-1786-1822.json`;
  - `s8grep.py` e `casal.py`, que procuram casais exatos no S8 e no C1.
- As leituras estão em `c2_lote1_notas.md`. Não guardar scripts no scratchpad do /tmp.
- Desde `m0002`, as páginas trazem a tarja «Páginas manchadas».
- Fazer lotes de cerca de uma dúzia de imagens. Em cada lote, atualizar esta página, a linha do README, os totais e a versão de `dados_s8.js` no `index.html`.

Seguem-se as regras do [C1](RETOMAR_C1.md), com as diferenças abaixo. Não repetir os confirmados.

## O livro

- `m0001` é a capa. `m0002` esquerda não tem página escrita.
- `m0002` direita é o termo de abertura, de «P[inhel]? 10 de Dezembro de 1784», assinado «Ferrão».
  - O texto diz primeiro que o livro é para a freguesia de «Lageosa?».
  - Uma declaração a seguir, também assinada «Ferrão», diz que é para a freguesia do Souto e para os casamentos («batizados digo Casam.tos»).
- As folhas têm a rubrica «Ferrão» no canto da página direita. `m0006` direita é a folha numerada 3.
- **Intervalo:** o primeiro casamento é de 27/05/1785, antes do catálogo («Aos vinte e sete dias do mes de maio de mil setecentos outenta e seis digo outenta e cinco»). Seguem-se outros cinco de 1785. Por isso a transcrição usa `intervalo_corrigido` de 1785-05-27 a 1822-12-31; o registo do catálogo não muda.
- **Notas de visita:**
  - «Foi visto em [vi]zita? 4 de Junho de 1786», rubricada «Ferrão» (`m0006` direita);
  - «Visto em visita de 2? de Junho de 1788», com a rubrica do visitador (`m0011` direita).
- **Datas claras fora de ordem**, confirmadas com nota:
  - 27/07/1787 (`m0007-e-02`), o primeiro termo de Dias, escrito antes do de 06/08/1786;
  - 11/08/1787 (`m0010-d-02`), depois do de 12/08/1787;
  - 09/01/1789 (`m0012-d-02`), depois do de 02/07/1789. Pode ser janeiro de 1790 com o ano escrito por hábito, mas fica a data escrita.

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

## Regras próprias deste livro

- **Batismos escritos por engano:** ficam só nas notas de página (ver acima).
- **Padrinhos de Dias:** são testemunhas. Ficam só na nota, como as testemunhas do C1.
- **Complementos duvidosos ou variáveis ficam fora do campo, na nota:**
  - «Sogrado»/Logrado (`m0004-e-01`), que Dias escreve «Logrado» e fica no campo em `m0007-e-02`;
  - «de Lora/Laro/Loro» (`m0004-d-01`);
  - «Manta»? (`m0007-d-01`);
  - «Santo»? (`m0010-e-01`);
  - «Perbura»? (`m0011-d-02`);
  - «de Guimar» (`m0012-e-01`; o S8 B2 escreve de Guiomar);
  - «do lugar da Sord.a»? (`m0011-e-01`).
- **Formas escritas que se mantêm:**
  - «Pallos» → Palos, com P claro (`m0007-d-01`), embora o S8 tenha o casal José Galos × Maria Jorge;
  - Balona/Balão (`m0012-d-02`), Sagaz, Robala;
  - Garcia, quando escrito «garcia»/«gorcia»; Gracia, quando escrito «gracia»;
  - Guiomar Afonso (`m0003-e-01`), embora o batismo S8 da noiva dê Guiomar Martins.
- **Corroboração externa:** os casais exatos do S8 ou do C1 decidiram:
  - a mãe da noiva sob mancha em `m0004-d-01`, pelo C1 `m0085-e-01`;
  - a mãe da noiva sob a dobra em `m0005-d-01`, pelo batismo S8 B2 `m0220-d-02`;
  - o pai da noiva em `m0012-e-01`, pelo S8 B2 e pelo batismo B3 `m0033-d`, com os mesmos padrinhos;
  - a noiva e o pai em `m0012-d-02`, pelo S8 B2, pelo C1 e pelo B3 `m0098`.

## Pendentes

| ID | Data | Motivo |
|---|---|---|
| `S8-C2-m0003-d-01` | 13/08/1785 | Manuel Lopes Canhoto × Maria João. O nome da mãe do noivo está sob uma mancha («Joan.a? Cr…? es Pata?») |
| `S8-C2-m0005-e-01` | 12/01/1786 | Hierónimo Pires × Doroteia «G?olos». A inicial do apelido da noiva e do pai (Galos? Palos?) não é segura e o S8 não tem um casal António Galos/Palos × Catarina; o apelido da mãe da noiva não se lê |
| `S8-C2-m0005-e-02` | 14/01/1786 | Domingos Gonçalves de Matos × Isabel Gonçalves Fortes. Os pais da noiva não se leem com segurança («M.el / Jcoõ»?, «M.a Fr.? G.l Fortes») |
| `S8-C2-m0009-d-01` | 10/09/1786 | Manuel Fernandes da Mansa × Maria Fernandes. O nome do pai do noivo («Adre»?, André?) não é seguro |

## Verificação

Em 12/12/2026, com o lote 1, a verificação deu estes resultados:

- **Gerador do suplemento:** `gerar_assentos_s8.py` e `--check` dão 6795 assentos integrados e 2320 pendentes, com 23 547 pessoas e 9028 núcleos no suplemento.
- **Testes e validação:** os testes do gerador passam, e `validar_design.py` dá 0 violações.
- **Conferência do explorador:**
  - as 23 409 pessoas anteriores ficam iguais e entram 138 novas, todas do C2;
  - as famílias passam de 18 212 para 18 281;
  - os 23 confirmados e os seus 92 pais batem com o JSON;
  - a única falha é o aviso de reciprocidade já conhecido (874), que vem da base `dados.js` e é igual antes e depois.
