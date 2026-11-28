# Retomar o livro 00001 em m0013 (n.º 25)

Resumo de 28/11/2026. Comunicar em português. Livro `PT-ADGRD-PRQ-PSBG33-001-00001`, catálogo de 02/01/1856 a 01/01/1860, com 98 imagens. **Leitura inicial concluída apenas de m0001 a m0012.** As restantes 86 imagens ainda não estão inventariadas; m0013 foi apenas antevista, sem transcrição neste lote. Não declarar o livro fechado.

## Estado

Repositório `/Users/ricardorito/dev/arvore-geneologica-leve`, branch `main`. Base deste lote: `470d2913`; localizar a entrega pela mensagem «Inicia livro 00001 de batismos até m0012».

Transcrição: `fontes/S8/transcricoes/N00001-1856-1860.json`. O prefixo técnico N00001 distingue os IDs; o nome do livro continua a ser a referência arquivística 00001. O nome do ficheiro ordena este lote depois de B1–B4, preservando os índices anteriores do suplemento.

- 12 imagens percorridas; m0001 é a abertura, m0002 é verso em branco.
- 24 entradas inventariadas (n.os originais 1–24), 15 confirmadas e 9 pendentes.
- Páginas únicas: lado esquerda usado por convenção técnica. `ordem` conta apenas novos inícios na imagem; `numero_original` conserva a numeração do livro. Continuações não criam outra entrada.
- B1–B4 mantêm as 4198 entradas, 2473 confirmadas e 1725 pendentes. No conjunto com 00001: 4222 entradas, 2488 confirmadas e 1734 pendentes; suplemento com 7300 pessoas e 2427 núcleos.
- Base: 22 207 pessoas e 9253 famílias. Aplicação: 29 507 pessoas e 11 680 famílias, dados S8 versão 63.

## Próxima leitura

Começar por **m0013, n.º 25, Isabel**. Inventariar os novos inícios e consultar as continuações. A antevisão de m0013 mostrou ainda os n.os 26 e 27, este último continuando para a imagem seguinte; não os tratar como já transcritos. Não retomar B4 por engano: o ponto de regresso aos casos difíceis desse livro continua em m0040-e-01.

Imagens originais, só de consulta:
`/Users/ricardorito/dev/arvore-geneologica-S8/fontes/S8/RegistosDeNascimentos/PT-ADGRD-PRQ-PSBG33-001-00001/PT-ADGRD-PRQ-PSBG33-001-00001_m0013.jpg`.

## Cuidados do primeiro lote

- Leitura visual sem OCR; páginas e recortes ampliados com contraste. Não é transcrição diplomática integral. Leituras iniciais guardadas nos objetos; inventário anterior à reconferência em `revisoes[0].assentos_anteriores`.
- Confirmada Maria m0003-e-01, 02/01/1856, Paulino Robalo/Luísa Marques. A abertura não declara dia de nascimento; esse campo fica vazio.
- m0003-e-02 Manuel: apelido paterno Barboza repartido entre linhas, normalizado Barbosa, António Barbosa/Maria Nunes. m0004-e-01 Maria: a ampliação lê Manuel Martins/Maria Nunes; João da primeira hipótese paterna não se sustenta no corpo.
- m0005-e-01 Manuel António, 31/01/1856, José da Fonseca/Maria Gonçalves: Manuel entrelinhado antes de António. Manuel Gonçalves Pereira é celebrante. m0011-e-01 é Maria Luísa, 06/04/1856, José Manso Rito/Maria Nunes; a primeira hipótese Luísa foi completada após leitura do corpo, sem ligação a outra família Rito.
- Termo n.º 5, m0004-e-02, reúne as gémeas Catarina e Luísa, com santos óleos em 20/01/1856 e batismo prévio em casa sem dia seguro. Há emenda e perda material; conservar uma entrada pendente, sem desdobramento automático. Continuação m0005 consultada.
- Outros óleos sem data própria segura do batismo: m0006-e-03 Maria, m0007-e-03 Maria e m0009-e-02 Efigénia. Em m0007-e-03, batizei digo pus os santos óleos; filiação na continuação m0008 favorece Lourenço Soares/Ana Nunes, corrigindo Gomes da primeira hipótese. Efigénia é de Maria Moreira solteira e pai incógnito: não criar pai fictício.
- m0009-e-01 Maria abre com trinta e um de março de mil oitocentos e cinquenta e quatro, entre termos de 1856. Não converter quatro em seis nem alterar o catálogo para integrar. Complementos parentais ainda inseguros.
- Nomes pendentes: m0007-e-01 Maria da Conceição, complemento materno depois de Maria do (Ferro/Torres); m0010-e-01 Maria, alcance da emenda paterna antes de Santos; m0011-e-02 nome da criança com rasura entre Maria e Ascenção/Ascensão; m0012-e-01 Manuel, complemento paterno Mercinda/Merinda. Não omitir complementos para confirmar.
- m0010-e-01 (24/03/1856) está depois de m0009-e-03 (16/04/1856). Não harmonizar a cronologia pela ordem das imagens. Não há novas datas de nascimento neste lote.

## Validação e entrega

Executar gerador, `--check`, os testes existentes, validador de design e `git diff --check`. Verificar que B1–B4 e a base estão intactos e que pessoas, famílias e IDs anteriores mantêm os seus índices; novos dados apenas acrescentados. Confirmar datas de batismo separadas de nascimento, índices recíprocos e proteção de carregamento duplo. Atualizar totais, fazer commit e push e conferir publicação.

Entrega de 28/11/2026: gerador e `--check` concluídos (2488 integrados, 1734 pendentes, 7300 pessoas e 2427 núcleos). Passaram os 11 testes existentes, validador de design e `git diff --check`. Verificados inventário n.os 1–24, ausência de nascimentos inferidos, base/catálogo/B1–B4 intactos, preservação integral do prefixo anterior da aplicação e do relatório, índices recíprocos do suplemento, proteção contra carregamento duplo e fichas Maria/Maria Luísa com nascimento vazio e batismo próprio.
