# B1: revisão dirigida por ano, em curso

Atualizado em 05/12/2026. Comunicar em português. Livro `PT/TT/PRQ/PSBG34/001/B1` (1692–1705), 132 imagens de microfilme com duas páginas cada (`esquerda`/`direita`). Transcrição `fontes/S8/transcricoes/B1-1692-1705.json`; IDs `S8-B1-mNNNN-e|d-NN`. Imagens em `fontes/S8/RegistosDeNascimentos/PT-TT-PRQ-PSBG34-001-B1/`, padrão `PT-ADLSB-PRQ-PSBG34-001-B1_m0004.jpg`.

## Estado

O B1 tem 965 entradas: **222 confirmadas e 743 pendentes**. Divide-se em batismos (m0003 direita a m0064 esquerda), óbitos (m0064 direita a m0113 esquerda) e casamentos (m0114 direita a m0131 esquerda).

A leitura de 12/11/2026 foi rápida: 722 pendentes ficaram com uma de quatro dúvidas genéricas. A avaliação de 05/12/2026 mostrou que muitos assentos se leem com ampliação e que há confirmados errados. Por isso, a revisão dirigida relê **todos** os assentos de cada ano, confirmados e pendentes.

Ordem acordada:

1. Batismos, ano a ano, de 1692 a 1705.
2. Óbitos de pessoas com nome.
3. Casamentos.

Os óbitos de crianças sem nome próprio («faleceu uma criança de menor idade, filha de …», cerca de 195) ficam pendentes. O motivo passa a ser «criança sem nome próprio no assento», depois de conferido no original. O modelo de dados não muda (decisão do utilizador, opção A).

**Retomar nos batismos de 1694, a partir de m0010 esquerda, 1.** Este assento são santos óleos «no mesmo dia mes era ut supra»: confirmar a que assento remete antes de o atribuir a 1693 ou 1694.

## Regras da revisão

- Leitura visual da página e de recortes ampliados com contraste, sem OCR. O corpo prevalece sobre a margem.
- Confirmar só com nome, sexo, pai, mãe e data de batismo legíveis no corpo. Apelido parcialmente ilegível, numeral sob tinta transpassada ou mancha e nome abreviado de leitura dupla mantêm o assento pendente, com a dúvida concreta.
- «No mesmo dia mes era ut supra» só confirma se o assento de referência estiver confirmado (`data_por_remissao`).
- Santos óleos após batismo de necessidade sem data ficam pendentes.
- Confirmado que não corresponde ao original é corrigido; se o campo essencial não se fixar, volta a pendente. A versão anterior fica em `leitura_anterior` e o assento inteiro em `revisoes[].assentos_anteriores`.
- Escrivão de 1692–1693: vigário António Baeça de Azevedo. O s longo de «Setembro» foi lido como «dezembro» na primeira leitura. Abreviaturas frequentes: «Fran.co» Francisco, «D.os» Domingos, «Mz» Martins, «Glz» Gonçalves. Escreve «sinco» por cinco e «quatro» com um traçado parecido com «quoado».

## Resultados por ano

| Ano | Imagens | Assentos | Promovidos | Corrigidos | Despromovidos | Confirmados/pendentes no fim |
|---|---|---:|---:|---:|---:|---|
| 1692 | m0003 d – m0006 e | 22 | 3 | 5 | 2 | 8/14 |
| 1693 | m0006 e – m0009 d | 27 | 9 | 7 | 1 | 17/10 |

### 1692

- **Promovidos:**
  - m0004 e-04: Maria, 16/09/1692, filha de Bartolomeu Nabais e Inês Antunes.
  - m0004 d-03: António, 28/09/1692, filho de António Afonso e Ana Lopes.
  - m0005 e-01: Maria, 09/10/1692, filha de João Lopes e Maria Lourença, batizada por outro sacerdote com licença do vigário.
- **Corrigidos:**
  - m0004 d-01: Isabel, 23/09 e não 26/12, filha de Francisco e não de João Lopes.
  - m0004 d-02: Manuel, 23/09, por remissão.
  - m0004 d-04: Manuel, 30/09 e não 30/12, filho de Marcos e não de Manuel Nunes.
  - m0005 e-02: Isabel, 11/10 e não 20/11.
  - m0006 e-01: João, filho de Domingos Afonso e Catarina Fernandes, e não de Pedro Nunes e Francisca Fernandes.
- **Despromovidos:**
  - m0004 e-03: é Manuel, 05/09, filho de «Sal…zes»? Gonçalves e Catarina Martins, e não Maria, filha de Paulo Gonçalves e Maria Martins. A nota de S8-B1-m0010-d-04 foi ajustada.
  - m0005 d-02: o apelido do pai parece «Jorge» e não «Lopes», sem certeza.
- **Pendentes com motivo concreto:**
  - Nome da criança (m0003 d-01).
  - Numeral do dia (m0003 d-02, m0004 e-02, m0005 d-01).
  - Apelido de um dos pais sob tinta (m0003 d-03, m0005 e-03, d-03, d-04, m0006 e-02, e-03).
  - Remissão a assento pendente (m0004 e-01).
  - Santos óleos após batismo de necessidade (m0005 e-04, Francisco, e não João).

Validação do lote: gerador e `--check` coerentes; 11 testes OK; design sem violações; `git diff --check` limpo. Verificação Node: base intacta, 10 024 pessoas S8 iguais por fonte, +3 −2 assentos, 8 amostras, reciprocidade e carregamento duplo OK.

### 1693

Dos 9 assentos confirmados antes da revisão, só um estava certo (m0008 d-02, Ana, 26/07, filha de João Martins e Isabel Nunes).

- **Promovidos:**
  - m0006 d-03: Isabel, 01/02/1693, filha de António Dias e Isabel Gonçalves (o ano é «noventa e tres»).
  - m0006 d-04: Manuel, 08/02, filho de Manuel Gonçalves Fortes e Inês Martins.
  - m0007 e-03: Ana, 04/04, filha de Domingos de Carvalho e Isabel Nabais.
  - m0007 e-04: Domingos, 24/04, filho de Sebastião Afonso e Maria Lopes.
  - m0008 e-01: António, 05/06, filho de Manuel Fernandes do Vale e Isabel Nunes.
  - m0008 e-02: Ana, 05/06 por remissão, filha de João Duarte e Isabel Gonçalves.
  - m0008 e-03: António, 15/06, filho de Manuel Francisco e Maria Marques.
  - m0008 d-01: Catarina, 19/07, filha de Francisco Lourenço e Catarina Coelho.
  - m0009 d-02: Isabel, 28/10, filha de António Nabais e Maria Martins, batizada pelo cura de Vale de Espinho com licença do vigário.
- **Corrigidos:**
  - m0006 d-01: pai António João, e não António Dias.
  - m0006 d-02: pai António Jorge, e não Manuel Jorge.
  - m0007 e-01: Ana, e não Catarina; mãe Maria Dias, e não Maria Luís.
  - m0007 e-02: mãe Beatriz Pires, e não Beatriz Luís.
  - m0009 e-01: Francisco, e não Dionísio.
  - m0009 d-01: Francisco, 29/09, filho de Manuel Pires, e não Dionísio, 21/09, filho de Manuel Lopes.
  - m0009 d-03: pai Manuel Monteiro, e não Manuel Marcos.
- **Despromovido:** m0006 e-04. O pai é Francisco, e não João, Rodrigues Coelho; o dia (sete ou treze) e o apelido da mãe não se fixam.
- **Pendentes com motivo concreto:**
  - Nome da mãe incompleto (m0007 d-01).
  - Numeral do dia ou nomes sob tinta transpassada (m0007 d-02, m0009 e-03, e-04).
  - Apelido da mãe abreviado ou sob borrão (m0008 d-04, m0009 d-04).
  - Nome próprio do pai abreviado com leitura dupla, Domingos ou José (m0009 e-02).
  - Santos óleos após batismo de necessidade (m0007 d-03, m0008 d-03).

Validação do lote: gerador e `--check` coerentes; 11 testes OK; design sem violações; `git diff --check` limpo. Verificação Node: base intacta, 10 024 pessoas S8 iguais por fonte, +9 −1 assentos, 16 amostras, reciprocidade e carregamento duplo OK.
