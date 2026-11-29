# Livro 00003 — inventário completo; retomar revisão em m0007-e-02

Atualizado em 29/11/2026. Comunicar em português. `PT-ADGRD-PRQ-PSBG33-001-00003`, catálogo 11/01/1870–31/12/1876, 454 imagens. Transcrição: `fontes/S8/transcricoes/N00003-1870-1876.json`; IDs `S8-N00003-…`. Repositório `/Users/ricardorito/dev/arvore-geneologica-leve`, branch `main`.

## Estado e próxima revisão

Examinadas **todas as 454 imagens**, m0001–m0454: **477 entradas, duas confirmadas e 475 pendentes**. Inventário inicial completo de 1870–1876: 65, 61, 61, 58, 84, 67 e 81 entradas respetivamente. As entradas contam documentos: o n.º 16 de 1875 contém duas crianças. **Próximo trabalho: revisão ampliada dos pendentes, começando por m0007-e-02**, Maria Amália, e depois m0009-e-01, Ana; não repetir confirmados. Não abrir um livro seguinte sem orientação.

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
- 1875: m0342, n.º 16, um assento para João Vas e António José, óleos após batismo doméstico; duas crianças, não fundir. m0339–m0340, n.os 9–10, suprimentos antigos. m0367 fim do n.º 67; m0369 termo; m0371 abertura de 1876.
- 1876: m0391–m0392, n.º 21, suprimento de Isabel Parada, batismo de 1855. m0429, n.º 62, filiação natural com pai e mãe identificados, nomes/localidades por ampliar; não inferir casamento. m0431, n.º 64, nome Manuel António mas sexo feminino no texto: reconferir. m0445, n.º 79, Cândida: 23/12 é data de batismo doméstico, não nascimento expresso. m0447–m0448 fim do n.º 81; m0450 termo de 40 meias folhas; m0449/m0451–m0453 guardas sem assentos; m0454 contracapa.
- Restantes leituras provisórias estão no JSON; não inferir nascimentos, apelidos nem identidades entre assentos.

## Poupança de espaço e contexto

Originais apenas de consulta: `/Users/ricardorito/dev/arvore-geneologica-S8/fontes/S8/RegistosDeNascimentos/PT-ADGRD-PRQ-PSBG33-001-00003/`.

Reutilizar `/tmp/n3-N.jpg` (N inteiro, 1–454) e `/tmp/n3-N-cropS.jpg` (N 7–9, S 0/1), se ainda existirem. Criar apenas os recortes necessários. Não copiar originais nem pré-visualizações para o repositório. Ler este ponto de retoma e o trecho necessário do JSON, sem recarregar todos os livros.

## Integração e verificações

Conjunto dos sete livros: 5392 entradas, 2501 confirmadas/2891 pendentes; suplemento 7339 pessoas/2440 núcleos. Aplicação: 29 546 pessoas/11 693 famílias, cache 65. 00002 tem inventário completo, 502 entradas, três confirmadas/499 pendentes; ver `docs/RETOMAR_00002.md`. B1–B4 e 00001 preservados.

Após cada lote, gerar dados/GEDCOM/relatório; conferir `scripts/gerar_assentos_s8.py --check`, os testes existentes, `scripts/validar_design.py` e `git diff --check`. Preservar os prefixos da aplicação, a base e outros livros; verificar reciprocidade das famílias do suplemento e carregamento duplo. Atualizar este ponto, commit e push, acompanhar Pages.

Validação do inventário completo em 29/11/2026: gerador e `--check` passaram; 11 testes existentes OK; design sem violações ou avisos; imagens contíguas e IDs únicos; prefixos anteriores da aplicação, reciprocidade das famílias e carregamento duplo verificados; `git diff --check` limpo. Os 333 assentos do checkpoint anterior ficaram intactos. Apenas novas leituras pendentes neste lote; sem novas pessoas, famílias, nascimentos estruturados ou fusões.
