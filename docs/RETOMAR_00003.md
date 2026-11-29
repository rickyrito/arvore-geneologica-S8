# Retomar o livro 00003 em m0337

Atualizado em 29/11/2026. Comunicar em português. `PT-ADGRD-PRQ-PSBG33-001-00003`, catálogo 11/01/1870–31/12/1876, 454 imagens. Transcrição: `fontes/S8/transcricoes/N00003-1870-1876.json`; IDs `S8-N00003-…`. Repositório `/Users/ricardorito/dev/arvore-geneologica-leve`, branch `main`.

## Estado e próxima imagem

Examinadas m0001–m0336: **333 entradas, duas confirmadas e 331 pendentes**. Faltam 118 imagens. Inventário inicial de 1870–1874 completo (65, 61, 61, 58 e 84 entradas respetivamente); 1875 iniciado com quatro entradas. **Continuar em m0337**, sem repetir os n.os 1–4 de 1875 em m0335–m0336.

m0001 capa; m0002–m0004 guardas; m0005 abertura de 1870, datada de 01/01/1870; m0006 verso em branco. m0007 inicia o n.º 1. Páginas únicas: lado esquerda por convenção técnica; ordem conta novos inícios, não continuações.

- Confirmados em páginas e recortes ampliados, sem OCR: m0007-e-01, António José, José Jorge/Ana Carrilha, batismo 11/01/1870 e nascimento expresso 04/01/1870; m0008-e-01, Manuel, Manuel Garcia Pereira/Maria Martins, batismo 11/01/1870 e nascimento expresso 06/01/1870. Hipóteses anteriores preservadas em `revisoes`.
- m0007-e-02: Maria Amália, nome materno Isabel Gonçalves Gaviola a reconferir.
- m0009-e-01: Ana, emendas no nome materno e naturalidade; manter pendente.
- m0011-e-01: José Nunes, óleos após batismo doméstico; não equiparar as duas datas.
- m0012-e-01/m0013-e-01: João e Manuel José, filhos de Bernardo Garcia das Tábuas/Maria de Carvalho. m0013 declara expressamente gémeos e menciona os nomes João primeiro/João segundo. Reconferir nomes e cerimónias em ampliação antes de estruturar relações; não fundir os dois.
- m0107/m0108, n.os 23–24 de 1871: Anselmo José e Maria, gémeos, Manuel José Taberna/Isabel Moreira; não fundir.
- m0110, n.º 25 de 1871: suprimento de Domingos Gonçalves Ambrósio, batismo nos primeiros dias de janeiro de 1832, ano a reconferir; m0138, n.º 47: suprimento de Isabel Soares, nascimento provisório 01/03/1849. Não usar 1871 como nascimento.
- m0124, n.º 35 de 1871: óleos com nascimento provisório em 19/06/1865; reconferir intervalo e datas. m0150, n.º 57: assento de novembro intercalado em dezembro.
- m0128, n.º 38: averbamentos marginais de casamento/óbito a ampliar. As filiações naturais e datas de óleos estão assinaladas no JSON.
- 1872: m0196, n.º 35, início riscado/incompleto com remissão para 1885, n.º 41; numeração subsequente emendada, reconferir números sem alterar IDs. m0186 e m0204: suprimentos antigos, datas provisórias no JSON.
- 1873: suprimentos em m0226 (José António Soares), m0249 (Maria Alves) e m0256 (Domingos Martinho); datas anteriores a 1873 por ampliar. m0261 fim do n.º 58 e visto de 1874; m0263 termo de 23 meias folhas, 04/01/1874.
- 1874: m0285, n.º 26, conflito aparente entre data de óleos e nascimento; m0288, n.º 30, mês do batismo a conferir. m0318–m0320, n.os 70–71, extratos de batismos de 1855: não usar 1874 como nascimento. m0328–m0329, n.º 84, nomes marginal e textual diferentes. m0331 termo de encerramento de 34 meias folhas; m0333 abertura de 1875; m0330/m0332/m0334 em branco.
- Restantes leituras provisórias estão no JSON; não inferir nascimentos, apelidos nem identidades entre assentos.

## Poupança de espaço e contexto

Originais apenas de consulta: `/Users/ricardorito/dev/arvore-geneologica-S8/fontes/S8/RegistosDeNascimentos/PT-ADGRD-PRQ-PSBG33-001-00003/`.

Reutilizar `/tmp/n3-N.jpg` (N inteiro, 1–336) e `/tmp/n3-N-cropS.jpg` (N 7–9, S 0/1), se ainda existirem. Criar apenas os recortes necessários. Não copiar originais nem pré-visualizações para o repositório. Ler este ponto de retoma e o trecho necessário do JSON, sem recarregar todos os livros.

## Integração e verificações

Conjunto dos sete livros: 5248 entradas, 2501 confirmadas/2747 pendentes; suplemento 7339 pessoas/2440 núcleos. Aplicação: 29 546 pessoas/11 693 famílias, cache 65. 00002 tem inventário completo, 502 entradas, três confirmadas/499 pendentes; ver `docs/RETOMAR_00002.md`. B1–B4 e 00001 preservados.

Após cada lote, gerar dados/GEDCOM/relatório; conferir `scripts/gerar_assentos_s8.py --check`, os testes existentes, `scripts/validar_design.py` e `git diff --check`. Preservar os prefixos da aplicação, a base e outros livros; verificar reciprocidade das famílias do suplemento e carregamento duplo. Atualizar este ponto, commit e push, acompanhar Pages.

Validação anterior: gerador e `--check`, 11 testes, design e preservação dos dados confirmados passaram. O lote atual acrescenta apenas leituras pendentes. Gerador e `--check` passaram; imagens contíguas, IDs únicos, prefixos anteriores, reciprocidade e carregamento duplo verificados; `git diff --check` limpo.
