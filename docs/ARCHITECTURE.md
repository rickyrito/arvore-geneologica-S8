# ARCHITECTURE.md — Árvore Genealógica, Família Rito do Soito

Descreve o que está implementado. Nenhum componente ou script novo introduz padrões fora
daqui sem alterar primeiro este ficheiro.

---

## 1. Natureza do projeto

Não é uma aplicação com servidor. São duas coisas:

1. **Uma cadeia de extração**, em Python, que lê o arquivo do blogue *Saber Soito* e produz
   tabelas e um GEDCOM.
2. **Uma página estática**, um único HTML com um ficheiro de dados ao lado, publicada em
   GitHub Pages e como artefacto privado.

Não há base de dados, nem API, nem build. O estado vive em ficheiros.

---

## 2. Pastas

```
/                     index.html      página (HTML, CSS e JS num só ficheiro)
                      dados.js        dados da árvore, gerados; nunca editados à mão
                      familia_soito.ged        GEDCOM da freguesia
                      familia_rito_soito.ged   GEDCOM só da família Rito
                      README.md
/docs                 DESIGN.md, ARCHITECTURE.md, CONTEXT.md
/dados                CSV gerados: pessoas, casamentos, batismos, óbitos,
                      duplicados, suspeitas, conflitos_registos,
                      acrescentos_aplicados
                      mantidos à mão: acrescentos_carlos.csv, correcoes_base.json
                      base_blogue.json.gz: a base como saiu do passo 13, antes das correções
```

Regra: tudo em `/dados` e `dados.js` é **gerado**. Corrige-se o parser e volta-se a gerar;
não se edita o resultado.

Exceção para correções da base existente: `dados/acrescentos_carlos.csv`. É o ficheiro de entrada da informação que
não vem do blogue — o que o autor da investigação enviou por email e o que se leu em
assentos fotografados. Escreve-se à mão, cada linha leva a sua fonte, e o passo 12 aplica-o.

Segunda exceção, desde 25/12/2026: `dados/correcoes_base.json`. Os programas dos passos 1 a 8 e 13
e o `dados_final.json` já não existem, por isso a base não se pode voltar a gerar. Os erros da
junção de homónimos corrigem-se nesse ficheiro, caso a caso, e o passo 14 aplica-os. `dados.js`
continua a não se editar à mão.

---

## 3. Cadeia de processamento

Ordem fixa. Cada etapa lê ficheiros da anterior e escreve os seus.

| # | Script | Entrada | Saída |
|---|---|---|---|
| 1 | `parse_cas2.py` | arquivo do blogue (JSON) | `casamentos.csv` |
| 2 | `parse_bat2.py` | arquivo do blogue | `batismos.csv` |
| 3 | `parse_obi.py` | arquivo do blogue | `obitos.csv` |
| 4 | `parse_fam2.py` | genealogias com códigos | `pessoas_familias.csv` |
| 5 | `parse_prosa.py` | genealogias em prosa | `familias_prosa.csv` |
| 6 | `merge_base.py` | 4 + base Rito detalhada | `pessoas_soito.csv` |
| 7 | `gerar3.py` | 6 | `dados_completo.json` |
| 8 | `fundir.py` | 7 | `dados_fundido.json`, `duplicados.csv` |
| 9 | `fusao_registos.py` | 8 + 1,2,3,5 | `dados_registos.json`, `conflitos_registos.csv` |
| 10 | `fundir2.py` | 9 | `dados_final.json` (+ duplicados) |
| 11 | `limpar.py` | 10 | `dados_final.json` limpo, `suspeitas.csv` |
| 12 | `aplicar_acrescentos.py` | 11 + `dados/acrescentos_carlos.csv` | `dados_final.json`, `acrescentos_aplicados.csv` |
| 13 | `ged_final.py` | 12 | `familia_soito.ged`, `dados.js` |
| 14 | `corrigir_base.py` | `dados/base_blogue.json.gz` (saída do 13) + `dados/correcoes_base.json` | `dados.js`, `familia_soito.ged` |

O passo 9 liga cada assento à pessoa certa por três regras, e não só pelo nome:

- **Ordem cronológica.** Batismos e óbitos são lidos por data real, não pela ordem do
  ficheiro — um assento só se lê depois dos que o antecedem.
- **Ligação pela filiação.** Antes de criar pessoa nova, procura-se entre os filhos já
  ligados ao casal um com o mesmo nome próprio e datas compatíveis. É o que apanha a
  criança que a genealogia regista com apelido e o assento regista só pelo nome próprio.
- **Óbito de criança liga pela idade.** Com idade declarada («8 meses») e filiação,
  calcula-se a data de nascimento implícita e liga-se ao filho do casal cuja data bate
  dentro da margem (10 dias se a idade vier em dias, 45 se vier em meses, 400 se em anos).

Correr a cadeia inteira é a forma normal de aplicar qualquer correção; não há atalhos por
etapas isoladas, porque as fusões dependem do que veio antes.

---

### 3.1. Leituras diretas dos originais S8

O checkout atual não contém os parsers iniciais nem `ged_final.py`/`dados_final.json`
necessários para executar os treze passos. Não se reconstrói essa base por adivinhação.
As novas leituras têm uma cadeia aditiva independente, sem alterar os resultados do blogue:

1. `fontes/S8/transcricoes/*.json` é entrada manual revista, com livro, imagem, lado,
   posição, excerto, campos essenciais e dúvidas. É a segunda exceção de entrada manual,
   fora de `/dados`. `confirmado` significa leitura dos campos essenciais; não significa
   transcrição diplomática integral nem identidade comprovada com uma pessoa do blogue.
2. `python3 scripts/gerar_assentos_s8.py` valida as entradas e gera `dados_s8.js`,
   `assentos_s8.ged` e `dados/assentos_s8_revisao.json`. `--check` verifica estes resultados
   sem os escrever. Só assentos `confirmado` entram na árvore e no GEDCOM suplementar;
   leituras `pendente` ficam apenas no relatório de revisão.
3. A página carrega `dados.js`, depois `dados_s8.js?v=N` e `ligacoes_s8.js?v=N` (ponto 19), antes do seu próprio script.
   O segundo ficheiro acrescenta pessoas e famílias a `window.ARVORE`, ajustando os índices
   relativos pelo tamanho da base. Não altera pessoas, famílias ou índices anteriores.
   `window.ARVORE.assentosS8` guarda os IDs aplicados e impede aplicação dupla.
4. Não há fusão automática por nome, mesmo para casais. Coincidências com casais da base
   vão para o relatório, sem estabelecer parentesco. Cada pessoa nova tem fonte e papel
   no assento. Não se copia a data de batismo para nascimento nem se atribui apelido ao bebé.
5. `assentos_s8.ged` contém apenas o suplemento de originais, sem substituir o GEDCOM da
   base. Os relatórios anteriores mantêm-se. Quando a cadeia completa voltar a estar
   disponível, a reconciliação terá de ser explícita para evitar duplicar estes assentos.

6. Repetições de fotografias ficam em `imagens_duplicadas` na entrada manual, com
   `imagem`, `repete` (imagem canónica) e `motivo`. Ambas têm de constar do inventário
   e das imagens examinadas. Não se admitem assentos na fotografia repetida, nem
   referências circulares ou a outra repetida. A fotografia alternativa continua
   disponível para apoio de leitura. O relatório gerado conserva esta lista e
   as `notas_pagina`, incluindo continuações e notas de visitação.

7. `tipo` distingue `batismo` (valor por omissão para as entradas anteriores), `obito`
   e `casamento`. Cada confirmação exige excerto e os campos essenciais do evento:
   batismo com criança, sexo, pais (ou só a mãe, com pai incógnito; ponto 12) e `data_batismo`
   ou, num termo de santos óleos, `data_santos_oleos` (ponto 11); óbito com `falecido` (nome e sexo,
   que pode ser vazio quando não explícito) e pelo menos `data_obito` ou `data_sepultura`;
   casamento com `noivo`, `noiva` e `data_casamento`. Todas as datas são explícitas e
   validadas no intervalo do livro, salvo o nascimento explícito e o batismo anterior aos
   santos óleos, descritos abaixo.
   Uma remissão só pode usar um evento confirmado
   do mesmo tipo e com a mesma data; no óbito, a data do termo é a do falecimento ou, num termo
   só com sepultura, a da sepultura, e uma `data_obito` só se obtém de outro `data_obito` (regra
   de 06/12/2026: «no mesmo dia foi sepultado» remete para o dia do termo anterior, mas uma
   sepultura nunca dá a data de um falecimento); num termo de santos óleos, a data do termo é a
   dos óleos.
8. Um óbito cria uma pessoa independente: apenas `data_obito` ocupa a data de óbito
   da ficha. `data_sepultura` conserva-se na fonte, evidência e evento GEDCOM `BURI`,
   sem inferir a morte ou o nascimento. Um casamento cria dois nubentes e um núcleo
   com data, sem filhos inferidos; os pais dos nubentes só se criam quando o termo os
   nomeia (ponto 14). Outros parentes apenas mencionados nos excertos (avós, cônjuges
   anteriores, testemunhas) não geram ligações. Mantém-se a ausência de fusão automática.
   No GEDCOM, cada pessoa e casamento apontam para a fonte do respetivo assento,
   independentemente do número de pessoas criadas. O relatório inclui totais por tipo.

9. Um batismo pode incluir `data_nascimento` apenas com `evidencia_nascimento` explícita
   no original. A data tem de ser válida e não posterior ao batismo; pode anteceder
   o intervalo do livro. É guardada no campo de nascimento e no evento GEDCOM `BIRT`,
   separadamente de `BAPM`. Não se calcula por idade nem se copia do batismo.
10. Os caminhos relativos das imagens nas evidências, relatório e GEDCOM usam sempre
    separadores `/` (POSIX), também quando o gerador corre em Windows. A geração
    deve produzir os mesmos ficheiros em ambos os sistemas.
11. Regra dos santos óleos (06/12/2026). Um termo que só regista a imposição dos santos óleos
    a uma criança batizada antes em casa, por necessidade ou perigo de vida, confirma-se com
    `data_santos_oleos` quando essa data e os campos essenciais são legíveis. Sem `data_batismo`,
    o batismo fica «antes de» essa data: na página, `~ antes de DD-MM-AAAA`; no GEDCOM, `BAPM`
    com `DATE BEF` e um `EVEN` de tipo «Santos óleos» com a data exata. Se o termo também datar
    o batismo, guarda-se `data_batismo`, que não pode ser posterior aos óleos e pode anteceder o
    intervalo do livro, porque o termo se lança no dia dos óleos. O nascimento explícito não pode
    ser posterior ao batismo, nem aos óleos quando o batismo não tem dia. A data dos óleos nunca
    se copia para `data_batismo`.
12. Regra do pai incógnito (06/12/2026). Um batismo com pai declarado incógnito, ou não
    declarado num filho natural, confirma-se com `pai_incognito: true` e sem `pai`, quando a
    criança, o sexo, a mãe e a data são legíveis. Não se cria pessoa paterna: o núcleo tem só a
    mãe (marido `-1` na página, `FAM` sem `HUSB` no GEDCOM) e não entra nas coincidências de
    casais com a base. Os expostos sem pais continuam pendentes.
13. Regra do intervalo corrigido (08/12/2026). O `registo.json` do livro é a cópia do catálogo e
    não se edita. Quando o intervalo do catálogo está comprovadamente errado (no livro 00010, o
    catálogo começa em 1883-12-02, mas o termo de abertura é de 01/01/1883 e o primeiro batismo de
    02/01/1883), a entrada manual declara `intervalo_corrigido` com `data_inicial`, `data_final`
    (ISO) e `motivo`, e as datas passam a ser validadas nesse intervalo. Sem motivo, com datas
    inválidas ou invertidas, ou com campos a mais, a entrada é recusada. O relatório lista as
    correções em `intervalos_corrigidos`. A regra não serve para integrar suprimentos ou certidões
    anteriores ao livro: o intervalo corrigido acompanha os termos do próprio ano, que continuam
    a ser a única prova.
14. Regra dos pais dos nubentes (09/12/2026). Um casamento confirmado pode trazer `pai_noivo`,
    `mae_noivo`, `pai_noiva` e `mae_noiva`, cada um só quando o termo o nomeia e o nome é legível;
    um progenitor não nomeado (por exemplo, num nubente viúvo) omite-se, nunca fica vazio. Cada
    nubente com pais nomeados é filho de um núcleo próprio, sem data, com o casal ou só o progenitor
    nomeado (o outro lado fica `-1` na página e sem `HUSB`/`WIFE` no GEDCOM). Um nome de progenitor
    inseguro deixa o termo pendente, como nos batismos. Avós, idades, naturalidades, profissões e
    testemunhas ficam no excerto e na nota, sem pessoas criadas. Os casais do casamento (nubentes e
    pais de cada um, quando ambos nomeados) entram nas coincidências com a base, marcados com `casal`,
    sem fusão. Estes campos não são aceites noutros tipos de assento.
15. Regra dos suprimentos (15/12/2026). Um batismo lançado tarde num livro, por ordem escrita
    (por exemplo, «Escrevi este assento por mandado do […] Provisor deste Bispado»), pode ter
    `data_batismo` anterior ao intervalo do livro, se trouxer `suprimento`: o texto da ordem citado
    do termo. Nunca pode ser posterior ao fim do livro. Os campos essenciais têm de ser legíveis
    como em qualquer batismo, e o batismo não pode estar já registado noutro livro: uma cópia
    tardia de um termo existente continua a ser despromovida, com a dúvida a apontar o original.
    O GEDCOM junta à fonte uma nota «Suprimento: …». O campo só é aceite num batismo com
    `data_batismo`; vazio, noutro tipo de assento ou só com santos óleos, o termo é recusado.
    Primeiro caso: S8-B4-m0073-d-02, batismo de 15/01/1786 lançado no B4 por mandado do Provisor.
16. Cruzamento com a base (16/12/2026). `python3 scripts/cruzar_b1_base.py` compara as pessoas
    confirmadas do B1 com `dados.js` e escreve `dados/cruzamento_b1_base.csv`; `--check` verifica-o
    sem o escrever. Só lista candidatos, cada um com a evidência a favor e contra: não liga nem
    funde nada, e a árvore não muda (ponto 4). Há três níveis: criança batizada ↔ filho de um
    casal da base com os mesmos nomes; casal do B1 (pais, nubentes, ou falecido e cônjuge
    nomeado) ↔ núcleo da base; falecido ou nubente ↔ pessoa da base casada até 1705. Os nomes
    comparam-se com as grafias antigas reduzidas (Catharina, Joseph, Anna, Izabel; Lourença e
    Lourenço; Mança e Mansa); um nome com alcunha ou apelido a mais conta como variante e fica
    anotado. Cada candidato tem um grau: `provável` (pelo menos dois factos independentes além
    dos nomes), `possível` (nomes e cronologia compatíveis, sem mais nada que confirme), `fraco`
    (só o nome, cônjuge diferente, idade alta ao casar ou três ou mais núcleos plausíveis) ou
    `rejeitado` (contradição: casamento noutra data, outros pais, óbito antes de um assento
    posterior do casal, mais de 60 anos de distância). Os graus saem das regras do script, salvo
    as decisões explícitas em `DECISOES`, cada uma com o motivo, que fica na coluna `decisao`.
    Coincidências só de nome sem datas comparáveis na base, ou só com datas de outra época, não
    chegam a ser candidatos e são apenas contadas. Aplicar um candidato à árvore exigirá um
    mecanismo explícito, ainda por fazer.
17. Cruzamento de todo o S8 com a base (23/12/2026). `python3 scripts/cruzar_s8_base.py` compara
    os assentos confirmados de todos os livros com `dados.js` e escreve
    `dados/cruzamento_s8_base.csv`; `--check` verifica-o sem o escrever. Também só lista candidatos:
    não liga nem funde nada. São três passos: `assento` (o mesmo casamento, óbito ou batismo nos
    dois lados, com a mesma data e nomes compatíveis), `casal` (pais de batismos do S8 ↔ núcleo da
    base, com a cronologia e os avós nomeados no termo) e `criança` (criança batizada ↔ filho com o
    mesmo nome próprio num casal aceite). Graus: `mesmo assento` (mesma data, nomes compatíveis e,
    quando os dois lados dão os pais, pais compatíveis), `provável`, `possível` e `fraco`. Um óbito
    em que um dos lados só dá o nome próprio nunca passa de `provável`; irmãos homónimos nunca
    passam de `possível`, salvo quando o segundo nome próprio os distingue. O mesmo assento pode ter
    mais de uma linha quando a base repete o casal em vários núcleos. Só o grau `mesmo assento` está
    ligado à árvore (ponto 19).

18. Livros mistos (24/12/2026). O M1 (1615–1659) e o M2 (1659–1692) têm transcrição própria, com
    batismos, óbitos e casamentos no mesmo ficheiro, separados por `tipo`. O M3 é o mesmo livro do B1,
    noutra digitalização: não tem transcrição, para não contar duas vezes os mesmos assentos, e as
    leituras feitas nele estão no B1, com a imagem do M3 em `nota_revisao` e no excerto.
19. Ligação do S8 à árvore (24/12/2026). `python3 scripts/ligar_s8_base.py` liga as correspondências
    do grau `mesmo assento` do ponto 17, e só essas; `--check` verifica sem escrever. Liga
    acontecimentos, não pessoas: o mesmo casamento, batismo ou óbito nos dois lados. Nada se funde,
    `dados.js` não muda e o GEDCOM não leva as ligações. A razão é que há fichas da base que juntam
    pessoas diferentes (a 5968, José Martins, tinha casamentos de 1751 a 1881; ver o ponto 21):
    ligar a pessoa daria essa junção por certa. Escreve `dados/ligacoes_s8_base.csv`, com todas as correspondências do
    grau, e `ligacoes_s8.js`, só com as ligadas, para a página. Regras:
    - Fica `por rever`, sem ligação, o óbito em que a idade do termo dista mais de 10 anos do
      nascimento na base ou não permite nenhum dos casamentos dela, e o batismo que cai numa pessoa
      da base a que outro batismo do S8 acerta em mais datas. A coluna `observacao` diz o motivo.
    - Um casamento em que a base dá outros pais a um dos noivos liga-se, porque a data e os dois
      nomes são os mesmos, mas a ficha avisa.
    - Se a base repete o assento em várias fichas ou núcleos, liga-se a todos.
    Na página, a ligação aparece em «Assentos», nas duas fichas. `ligacoes_s8.js` guarda o número de
    pessoas da base com que foi gerado: se `dados.js` mudar de tamanho, a página ignora as ligações
    até se correr outra vez o script. Correr depois de `gerar_assentos_s8.py`.
20. Comparação com as transcrições do blogue (24/12/2026). Os termos que o Carlos também transcreveu
    (`casamentos.csv`, `batismos.csv` e `obitos.csv`) foram comparados campo a campo com o S8. As
    diferenças que os outros termos do mesmo casal não resolviam foram vistas de novo na imagem
    original. Corrigiram-se 23 assentos do S8 (B3, B4, C1, C2 e O2), com a leitura anterior na nota e
    em `revisoes`. A comparação mostrou também que quase todos os casamentos em que a base dá outros
    pais vêm da junção de homónimos na base, e não de erro do blogue nem do S8. Lista em
    `docs/RETOMAR_<livro>.md`.
21. Correção da base (25 e 26/12/2026). `python3 scripts/corrigir_base.py` aplica os 377 casos de
    `dados/correcoes_base.json`. Os 65 de 25/12 são 54 casamentos em que a base dava outros pais a um
    dos noivos ou o punha na ficha de um homónimo, 9 óbitos postos num homónimo, 1 batismo com o ano
    errado e 1 nome mal escrito. Os 312 de 26/12 vêm da revisão das fichas com datas impossíveis ou
    muito improváveis para uma só pessoa (ver o fim deste ponto). Parte sempre de
    `dados/base_blogue.json.gz`, por isso corre as vezes que forem precisas; `--check` verifica sem
    escrever. Regras:
    - Se a ficha é só daquela pessoa, muda-se a ligação aos pais. Se junta várias, a do caso passa a
      pessoa própria, com o casamento, os filhos e a fonte. Vão com ela os outros casamentos que os
      termos mostram ser da mesma pessoa (viúvo da noiva anterior e os mesmos pais).
    - Os pais são o casal que a base já tem com esses nomes; só se criou casal novo quando não o havia
      (39 casais).
    - Pessoas e núcleos novos entram no fim, para os índices existentes não mudarem: a base passou de
      22 207 para 22 488 pessoas e de 9253 para 9293 núcleos. Casos novos vão para o fim do ficheiro.
    - Cada passo confirma que a base está como o caso a descreve e para se não estiver.
    - As fichas mudadas levam em «Assentos» a data, o termo e o que se corrigiu. Em 154 casos o
      termo do S8 está pendente, não foi encontrado ou é posterior a 1911: a prova é a transcrição ou
      a genealogia do blogue, no campo `blogue`, e a ficha di-lo. A data da correção é a do ficheiro
      ou, se o caso a tiver, a do campo `data`.
    - Além de separar e de mudar pais, casamentos e datas, há passos para trocar o casal de um núcleo
      (`conjuges`), tirar uma pessoa dos filhos de um casal (`tirar_filho`) e juntar um núcleo repetido
      ao que fica (`repetido`, só com o mesmo casal e a mesma data ou sem data; a nota passa).
    - Depois de aplicar, o script para se alguma ficha corrigida casar depois de morrer ou antes dos
      12 anos.
    - Um núcleo repetido fica vazio, sem cônjuges, como já havia dois na base (741 e 1613);
      apagá-lo mudaria os índices dos seguintes.
    - A ficha 5968 ficou só com o pai de Modesto (batizado em 1904). Os sete casamentos que juntava
      passaram para cinco pessoas novas e para duas fichas que já existiam (16922 e 5253).
    - Dois casos repõem ligações que o passo 11 tinha tirado por causa do erro (núcleos 1435 e 2321);
      as linhas ficam em `suspeitas.csv`, que é a saída desse passo.
    A contagem de 25/12/2026 dava 218 fichas com datas impossíveis ou muito improváveis: casar depois de
    morrer ou antes dos 12 anos, casamentos com mais de 50 anos entre si, morrer antes de nascer ou com
    mais de 105 anos, ou ter filhos longe da data do casamento. Corrigiram-se 215. Ficam três:
    - 2317, Luís Carlos Martins Pereira: o blogue dá-lhe o óbito em 1957 e o casamento em 1988, e nada
      diz qual está errado;
    - 3931, José Aires Nunes Meirinho: casou em 1891 e outra vez em 1947; as datas estão certas;
    - 17038, José Paradas: o filho nasceu por volta de 1854 e os pais casaram em 1859. Vem do email de
      Carlos e fica como está.
    A base ainda tem outros erros da extração, que esta contagem não apanha: pessoas com nome de mês ou
    de terra («Novembro», «Junho») e filhos sem data própria que casam cedo demais para os pais que têm.
    Depois de correr, correr também `gerar_assentos_s8.py`, os dois cruzamentos e `ligar_s8_base.py`,
    e subir o `?v=N`.

O filtro «Assentos originais S8» permite consultar este suplemento. As fontes incluem uma
ligação ao livro no arquivo. A versão `?v=N` de `dados_s8.js` e a de `ligacoes_s8.js` sobem
quando os ficheiros mudam.


## 4. Contratos de dados

### CSV
Cabeçalho na primeira linha, UTF-8, vírgula, nomes de coluna em minúsculas sem acentos nas
tabelas geradas (`pai_noivo`, `mae_noiva`, `avos_paternos`). Datas em `DD/MM/AAAA` nos CSV —
a apresentação em `DD-MM-AAAA` é só da página. Data aproximada: `c.AAAA`.

### `dados.js`
Um único `window.ARVORE = {p: [...], f: [...]}`. Arrays posicionais, para o ficheiro ser
pequeno. **A ordem dos campos é contrato**; acrescentam-se campos no fim, nunca no meio.

Pessoa `p[i]`:

| índice | campo |
|---|---|
| 0 | nome |
| 1 | sexo (`M`, `F` ou vazio) |
| 2 | nascimento |
| 3 | batismo |
| 4 | óbito |
| 5 | código do blogue |
| 6 | índice da família onde é filho (`-1` se nenhuma) |
| 7 | índices das famílias onde é cônjuge |
| 8 | família (apelido) |
| 9 | referências cruzadas noutras genealogias |
| 10 | fontes (assentos onde aparece) |
| 11 | evidências opcionais dos originais: lista de objetos com `id`, `origem`, `url`, `imagem`, `lado`, `ordem` e `papel` |

Família `f[j]`: `[marido, mulher, data_casamento, nota, [filhos]]`, com `-1` para ausente.

### GEDCOM
5.5.1, UTF-8, `LINEAGE-LINKED`. Família e código do blogue vão em `NOTE`, não em etiquetas
próprias, para manter a compatibilidade com Gramps e MyHeritage.

---

## 5. Página

- Um só ficheiro `index.html`: `<title>`, `<meta>`, `<style>`, marcação e `<script>`.
- **Sem dependências externas** além das fontes do Google Fonts. Sem framework, sem bundler.
- JavaScript em ES5, sem módulos, dentro de uma IIFE. Sem estado global além de `window.ARVORE`.
- Os dados entram por `<script src="dados.js?v=N">`. **O `?v=N` sobe sempre que `dados.js`
  muda** — sem isso o GitHub Pages serve a versão antiga da cache.
- Construção do DOM por `document.createElement` e `textContent`. Não se usa `innerHTML` com
  dados: os nomes vêm de transcrições e podem conter qualquer coisa.
- Funções de apresentação: `fmt(data)` aplica a notação do DESIGN.md; `vida(i)` compõe
  `* nascimento † óbito`; `botaoPessoa(i)` é a única forma de mostrar uma pessoa clicável.

---

## 6. Publicação

Dois destinos, a partir dos mesmos ficheiros:

1. **GitHub Pages** — `index.html` + `dados.js` + `dados_s8.js` + `ligacoes_s8.js` na raiz do repositório, ramo `main`.
   Público, com `<meta name="robots" content="noindex,nofollow">`.
   O build Jekyll usa `_config.yml` para excluir `fontes/` da publicação: as fotografias
   ficam no Git e são consultadas através das ligações ao arquivo; não são necessárias
   ao explorador. Evita-se enviar dezenas de GiB de fontes para o artefacto Pages.
2. **Artefacto privado** — a mesma página, com os mesmos dados, incluindo o suplemento S8.

A Drive guarda cópias de arquivo (GEDCOM, CSV, arquivo do blogue), não serve a página.

Depois de publicar confirma-se a versão em linha antes de dar por feito: a página tem de
responder com o `?v=N` novo e com os totais esperados.

---

## 7. Qualidade

Nenhuma correção de dados se faz à mão no resultado. O caminho é sempre: apertar uma regra
no parser ou na fusão, correr a cadeia, comparar totais e verificar na página publicada um
caso concreto conhecido.

Três relatórios acompanham cada geração e não devem desaparecer:
`duplicados.csv` (pares analisados e se foram fundidos), `suspeitas.csv` (ligações removidas
por serem impossíveis) e `conflitos_registos.csv` (divergências entre genealogia e assento).

`scripts/validar_design.py` confere `index.html` contra o `DESIGN.md`: cores literais fora dos
tokens, raios acima de 2px, sombras, tokens não definidos no bloco claro e notação das datas.
Corre-se antes de publicar.

A cadeia S8 verifica também datas dentro do intervalo do livro, IDs de assento únicos,
campos legíveis sem marcas de dúvida, índices recíprocos e separação de leituras pendentes.
