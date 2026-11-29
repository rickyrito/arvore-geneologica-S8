# Retomar o livro 00002 em m0013 (n.º 6)

Atualizado em 29/11/2026. Comunicar em português. Livro `PT-ADGRD-PRQ-PSBG33-001-00002`, catálogo 08/01/1860–13/12/1869, 652 imagens. Transcrição `fontes/S8/transcricoes/N00002-1860-1869.json`, IDs `S8-N00002-…`. Repositório `/Users/ricardorito/dev/arvore-geneologica-leve`, branch `main`, base deste lote `179ea118`.

## Estado e próxima imagem

Leitura inicial de m0001–m0012: cinco entradas, três confirmadas e duas pendentes. Faltam 640 imagens por percorrer. **Continuar em m0013, n.º 6**; m0012 encerra o n.º 5, sem novo início.

m0001 capa; m0002–m0004 guardas; m0005 abertura de livro de duplicados de batismos, datada de 1 de janeiro de 1860; m0006 verso em branco. m0007 inicia o primeiro assento. Páginas únicas: lado esquerda por convenção técnica. `ordem` só conta novos inícios; continuações não criam entradas. O facto de o volume se declarar duplicado não autoriza fundir identidades com outros livros.

- m0007-e-01 Maria Teresa, batismo 08/01/1860, hipótese nascimento 29/12/1859, Bernardo Gomes/Felicidade de Jesus? Pendente: reconferir nome materno; nascimento só no texto provisório. Continua m0008.
- m0008-e-01 Manuel, batismo 19/02/1860, hipótese nascimento 09/02/1860, José Antunes Gigo Ferrador?/Isabel Gonçalves. Pendente: reconferir complemento paterno. Continua m0009.
- m0009-e-01 Manuel, confirmado: batismo 19/02/1860, nascimento expresso 12/02/1860; Manuel Martins/Maria Antónia Vaz. Continua m0010.
- m0010-e-01 Maria, confirmada: batismo 19/02/1860, nascimento expresso 13/02/1860; José Lourenço de Inês Ferrador/Maria Clara. Continua m0011.
- m0011-e-01 João, confirmado: batismo 05/03/1860, nascimento expresso 25/02/1860; José Fernandes Farinha Sapateiro/Luísa Antunes. Continua m0012.

Três confirmados reconferidos em recortes ampliados, sem OCR; evidência textual do nascimento guardada em `evidencia_nascimento`. Não inferidos apelidos das crianças, nascimentos a partir de idades ou identidades entre assentos. Primeiras hipóteses conservadas no histórico.

## Livros anteriores e validação

00001 tem leitura inicial completa das 98 imagens: 215 entradas, 23 confirmadas/192 pendentes; revisão sistemática por concluir (ver `docs/RETOMAR_00001.md`). B1–B4 permanecem com 4198 entradas, 2473 confirmadas/1725 pendentes. A retoma dos casos difíceis de B4 continua em m0040-e-01.

Conjunto dos seis livros: 4418 entradas, 2499 confirmadas/1919 pendentes; suplemento 7333 pessoas/2438 núcleos. Aplicação 29 540 pessoas/11 691 famílias, cache versão 64.

Originais só de consulta: `/Users/ricardorito/dev/arvore-geneologica-S8/fontes/S8/RegistosDeNascimentos/PT-ADGRD-PRQ-PSBG33-001-00002/`.

Após cada lote: gerar dados/GEDCOM/relatório, executar gerador `--check`, os 11 testes existentes, validador de design e `git diff --check`; preservar prefixos/índices anteriores, dados base e outros livros; conferir reciprocidade das famílias do suplemento e carregamento duplo. Atualizar totais, commit e push; acompanhar GitHub Pages.

Validação deste lote em 29/11/2026: gerador e `--check` passaram; 11 testes existentes OK; validador de design sem violações/avisos; `git diff --check` limpo. Verificados primeiros 24 objetos do 00001 intactos, B1–B4/base/catálogo sem alterações, prefixo anterior da aplicação preservado, famílias do suplemento com índices recíprocos e carregamento duplo idempotente. Três nascimentos do 00002 têm evidência explícita; nenhum nascimento inferido no 00001.
