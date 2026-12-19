# Livro 00003 — revisão dirigida concluída até ao fim

Atualizado em 30/11/2026. Comunicar em português. Livro `PT-ADGRD-PRQ-PSBG33-001-00003`, catálogo 11/01/1870–31/12/1876, 454 imagens. Repositório `/Users/ricardorito/dev/arvore-geneologica-leve`, branch `main`. Transcrição `fontes/S8/transcricoes/N00003-1870-1876.json`; IDs `S8-N00003-…`.

## Estado e continuação

Inventário m0001–m0454 completo: **477 entradas, 385 confirmadas e 92 pendentes** (305 e 172 antes das regras dos santos óleos e do pai incógnito). Leitura inicial e revisão dirigida chegaram ao fim do livro, incluindo o n.º 81 de 1876 e continuação em m0448. Isto não resolve as 151 dúvidas restantes (172 antes das regras dos santos óleos e do pai incógnito). Não repetir confirmados nem casos pendentes já revistos sem nova evidência. Não abrir outro livro sem orientação.

**Regra dos santos óleos (06/12/2026).** Um termo que só regista os santos óleos a uma criança batizada antes em casa, sem o dia desse batismo, confirma-se com a data dos óleos (`data_santos_oleos`), se ela e os campos essenciais forem legíveis; o batismo fica «antes de» essa data, também no GEDCOM (`BEF`), e a data dos óleos não se copia para o batismo. A promoção usou a leitura revista anterior, sem nova leitura do original. Confirmaram-se 15 termos, todos com nascimento expresso: m0011-e-01, m0026-e-02, m0038-e-01, m0097-e-01, m0107-e-01, m0136-e-01, m0142-e-01, m0171-e-01, m0171-e-02, m0229-e-01, m0229-e-02, m0240-e-02, m0245-e-01, m0250-e-01 e m0256-e-01. Os outros termos de santos óleos continuam pendentes pelas outras dúvidas que têm.

**Regra do pai incógnito (06/12/2026).** Um batismo com pai declarado incógnito, ou não declarado num filho natural, confirma-se só com a mãe (`pai_incognito`), sem criar pessoa paterna, se a criança, o sexo, a mãe e a data forem legíveis. Os expostos sem pais continuam pendentes. Confirmaram-se m0123-e-01 e m0327-e-01 (Piedade, filhas de Maria Moreira, 1871 e 1874, sem fusão), m0224-e-01 (Isabel, filha de Ana Nunes), m0273-e-01 (Hipólito, filho de Isabel Nunes de Marcos), m0363-e-01 (José Augusto, filho de Maria Nunes, santos óleos a 21/11/1875) e m0397-e-01 (José, filho de Isabel Dias, viúva). Continuam pendentes m0201-e-01, m0235-e-01 e m0328-e-01, por outros nomes ou datas inseguros.

Resultados por ano, confirmados/pendentes: **1870 38/27; 1871 38/23; 1872 36/25; 1873 35/23; 1874 58/26; 1875 39/28; 1876 61/20**. Entradas anuais: 65, 61, 61, 58, 84, 67, 81. São documentos; o n.º 16 de 1875 contém duas crianças. Revisão dirigida total: **475 documentos, 303 promoções e 172 pendentes**, além de dois confirmados iniciais. Histórico integral em `revisoes`; não repetir aqui os detalhes anteriores.

Em 1876: 81 documentos reconferidos visualmente em ampliação, m0373–m0448; quatro lotes de 20/20/20/21, com 15/13/17/16 promoções. Acrescentadas **183 pessoas, 61 núcleos e 61 nascimentos expressos**. Preservados 81 snapshots integrais, 244 confirmados anteriores e 396 entradas fora do ano.

## Resultados e dúvidas de 1876

Nomes conforme o corpo, sem acrescentar apelidos marginais. Correções de exemplo: n.º 7 pai José Nunes do Gabriel; n.º 8 Mariana, nascimento 27/02; n.º 17 nascimento 24/05; n.º 49 mãe Rosária Martins; n.º 67 mãe Mariana Gomes; n.º 70 batismo 26/11, nascimento 13/11 (quebra tre/ze); n.º 73 José Joaquim Agostinho; n.º 74 Isabel da Trindade; n.º 77 mãe Isabel Antunes Alfaiata; n.º 78 pai José Martins Viegas, sem António acrescentado. N.º 47 Bernardo: batismo doméstico expresso em 26/08 pela parteira Luísa de Amaral e óleos em 03/09; eventos distinguidos.

Pendentes, com dúvidas específicas no JSON:

- N.os 3, 9, 25, 32, 34, 35, 45, 50, 53 e 72: grafias ou complementos de nomes inseguros.
- N.os 5, 11 e 39: óleos sem data exata do batismo doméstico. N.º 79 Cândida: óleos 25/12, numeral do dia do batismo doméstico por reconferir; nascimento não expresso. A leitura inicial 23/12 não foi elevada a certeza.
- N.º 18: dia/mês do nascimento inseguros. N.º 75: numeral do nascimento em novembro por reconferir.
- N.º 21: suprimento de Isabel, lavrado em 28/06/1876, relativo a batismo de 05/10/1855, fora do catálogo.
- N.º 27: pai incógnito, mãe Isabel Dias, viúva; sem casal fictício.
- N.º 62: filha natural Maria José, mãe Maria José Leitão; último complemento paterno por esclarecer, incluindo assinatura. Sem inferir casamento.
- N.º 64: corpo escreve Manuel António e sexo feminino; divergência conservada sem atribuir sexo por suposição.

## Regras e marcos para evitar repetição

Leitura visual ampliada, **sem OCR**. Não inferir nomes, nascimentos ou identidades; não fundir pessoas nem pais entre assentos. Conservar anos fora da sequência e contradições. Santos óleos não equivalem à data do batismo doméstico; desde 06/12/2026 confirmam-se com `data_santos_oleos`, sem preencher a data de batismo. Suprimentos anteriores ao catálogo e casos sem dados essenciais seguros permanecem pendentes. Avós, padrinhos, naturalidades e averbamentos não ficam confirmados pela confirmação dos campos essenciais; menções adicionais não reconferidas continuam provisórias e conservadas na leitura inicial.

Páginas únicas, lado esquerda por convenção técnica. Ordem conta novos inícios; continuações não duplicadas. 1870: m0005 abertura, m0007 primeiro assento; gémeos João/Manuel José m0012/m0013 separados, João confirmado e Manuel José pendente por óleos. 1871: gémeos Anselmo/Maria m0107/m0108 separados; suprimentos m0110/m0138 e óleos/ano divergente m0124 pendentes. 1872: repetição do n.º 39; m0196 início riscado e incompleto com remissão para 1885 n.º 41, sem alterar IDs. 1873 revisão até m0261. 1874 revisão até m0329, termo m0331. 1875 abertura m0333; n.º 16 m0342 conjunto de João Vas/António José pendente; suprimentos m0339–m0340; fim n.º 67 m0367, termo m0369. 1876 abertura m0371, fim n.º 81 m0447–m0448 e visto de 1877, termo m0450.

## Recursos e poupança

Originais só de consulta: `/Users/ricardorito/dev/arvore-geneologica-S8/fontes/S8/RegistosDeNascimentos/PT-ADGRD-PRQ-PSBG33-001-00003/`.

Reutilizar `/tmp/n3-N.jpg` (N 1–454) e `/tmp/n3-N-revS.jpg` (N 8, 10–70, 81–157, 169–215, 219–261, 267–329, 335–367 e **373–448**, S 0/1), se existirem. Criar só recortes necessários; não copiar imagens para o repositório. Helpers temporários de 1876 `/tmp/rever1876_prefix.py` e `/tmp/1876-a.txt` a `/tmp/1876-d.txt` já executados: não repetir. Ler só este ponto e o trecho necessário do JSON. As hipóteses e snapshots anteriores ficam no histórico existente.

## Integração, validação e publicação

Sete livros: **5392 entradas, 2804 confirmadas e 2588 pendentes**. Suplemento: **8248 pessoas/2743 núcleos**. Aplicação: **30 455 pessoas/11 996 famílias**; cache **76**. Base 22 207/9253; B1–B4, 00001 e 00002 preservados.

Lote de 1876 validado: gerador e `--check` coerentes; 11 testes existentes OK; design sem violações/avisos; `git diff --check` limpo; 81 snapshots exatos, 396 entradas externas e 244 confirmados anteriores intactos; integridade dos dados anteriores, reciprocidade das famílias e carregamento duplo OK. Helper `/tmp/verificar_revisao_n3.js` compara com HEAD; ajustar contagens em eventual novo lote. Gerador beneficia de `functools.lru_cache(maxsize=None)` aplicado a `normalizar` num lançador temporário, sem alterar o código do projeto.

Publicação autorizada explicitamente em 29/11/2026 para `rickyrito/arvore-geneologica-S8`, seguida das instruções de continuar: após validar, commit/push sem repetir autorização. Acompanhar Pages. Última publicação confirmada antes deste lote: commit **5b948a69**, revisão de 1875, Pages **46398995129** concluído com sucesso. O estado de publicação de 1876 deve ser conferido no Git/Pages e na resposta final desta continuação.

## Revisão dos pendentes (19/12/2026)

Pedido do utilizador: «sim, começa pelo N00003 e continua a revir tudo» e, sobre as dúvidas, «podes promover, no entanto tiramos as dúvidas com o ti carlos». Cada pendente foi visto na página inteira, com régua, e em recortes ampliados, sem OCR. O apelido ou nome duvidoso foi comparado com a mesma palavra noutros pontos do termo (avós, margem, padrinhos) e com os casamentos e batismos do S8 dos mesmos pais e avós. O vigário João António Monteiro faz o F como T, o z como r e o R de Robalo com um laço; daí as leituras Faísca/Torzeiro (Fogeiro), Rabata/Rabelo (Robalo), Tairéu/Juriel (Furriel) e das Tábuas (da Nabais). As leituras que dependem dessa comparação ficam na lista de perguntas ao Carlos, em `~/dev/leitura-c1-trabalho/perguntas_carlos.xlsx`, e na nota de cada termo.

- 1870: os 24 pendentes promovidos. Apelidos lidos na comparação com os avós, a margem e os casamentos do S8: Fogeiro («Foiguiro», «Foigeiro»; n.os 13, 30, 45 e a mãe do n.º 61), Robalo/Robala (n.os 16, 19, 35, 48, 51 e 64), Furriel (n.os 55 e 62), Martelo (n.os 44 e 51), Fazenda (n.º 41), da Florência (n.º 14), Alfaiata (n.º 31), Escolástica (n.º 63). Leituras anteriores corrigidas: n.º 24, mãe Ana Nunes (não Catarina); n.º 51, pais Modesto Gonçalves Martelo e Maria Robala (não Manuel Gonçalves de Matos); n.º 58, mãe Maria Fernandes Clara (não Maria Tomás dos Santos), da família Vaz Lavrador; n.º 35, margem «Rosalina Robala». Santos óleos (n.os 7, 18, 24 e 39) e pai incógnito (n.º 24) pelas regras de 06/12/2026; n.º 52 sem data de nascimento (mês emendado). Confirmados corrigidos: n.os 2 e 6, «da Nabais» e não «das Tábuas» (avô António Garcia da Nabais), e o n.º 6 batizado a 11/01, não 12/01.
- 1871: 16 dos 18 pendentes promovidos. Apelidos lidos na comparação com os avós, a margem e o S8: Corceiro (n.os 2 e 29), Furriel/Furriela (n.os 4, 57 e 59), Robalo/Robala (n.os 8, 20 e 38), da Luzia (n.º 31), Fogeiro (n.º 60), Arménio (n.º 58). Leituras anteriores corrigidas: n.º 20, pai José Martins Nicolau (não Mateus); n.º 39, Abílio de Nazaré (não Abílio Adrião); n.º 55, batismo a 12/11 (não 10/12), sem nascimento (dia emendado); n.º 57, pai José Soares (não Manuel); n.º 59, nascimento a 15/12. Ficam pendentes os suprimentos sem dia dos n.os 25 e 47. Confirmados corrigidos: n.º 12, pai Manuel Garcia da Nabais; n.º 44, pai só Joaquim Garcia (o corpo diz «da Nabais», os avós são Fogeiro); n.º 56, pai Bernardo Robalo e batismo a 24/11, não 24/12; n.º 61, mãe Maria Robala.
- 1872: 20 dos 24 pendentes promovidos. Apelidos lidos na comparação com os avós, a margem e o S8: Fogeiro (n.os 10, 20 e 39-bis), da Nabais (n.os 8 e 29), Garrida (n.os 14 e 29), Furriel (n.os 49 e 51), Corceiro (n.º 41), Martelo (n.º 58), Alfaiata (n.º 38), Manso Rito (n.º 27). N.º 8 filha natural; n.º 40 de pai incógnito; n.º 45 suprimento do batismo de 1847. Ficam pendentes o n.º 22 (suprimento sem dia), o n.º 35 (riscado, remete para o livro de 1884) e o n.º 57 (o termo diz «sexo masculino» de uma Luísa); o n.º 44 volta a pendente (nome incerto). Confirmados corrigidos (23), muitos com o z desta mão lido como r: n.os 1, 9, 24 e 25 (casais do S8); n.º 3, pais Manuel Carvalho e Isabel Nunes, nascimento a 11/01; n.º 4, mãe Maria Gomes e santos óleos a 12/02; n.º 15, pai Manuel Manso Rito; n.º 17, batismo a 10/04; n.º 18, mãe Luísa Garcia Pereira; n.º 19, pai José Nunes (não José Marcos); n.º 36, nascimento a 11/08; n.º 43, mãe Ana Martins Ferrador; n.os 46, 47, 50, 52 e 54, pais; n.os 53 e 54, batismo a 17/12; n.º 55, mãe Rosa Robala; n.º 56, Rosária (não Brazina); n.º 59, mãe Maria Martins Vaz; n.os 48 e 60, hora do nascimento.

Estado depois da revisão: **385 confirmadas e 92 pendentes**.
