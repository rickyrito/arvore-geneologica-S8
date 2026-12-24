# Mistos M1 — leitura integral concluída

Atualizado em 23/12/2026. Comunicar em português.

- **Livro:** registos mistos do Souto (batismos, óbitos e casamentos) de 1615 a 1659, referência `PT/TT/PRQ/PSBG34/004/M1`, microfilme da Torre do Tombo com 144 imagens de página dupla. É o livro mais antigo do S8.
- **Transcrição:** `fontes/S8/transcricoes/M1-1615-1659.json`, com IDs `S8-M1-mNNNN-e-NN` (página esquerda) e `S8-M1-mNNNN-d-NN` (página direita).
- **Imagens:** `fontes/S8/RegistosMistos/PT-TT-PRQ-PSBG34-004-M1/` (ficheiros `PT-ADLSB-PRQ-PSBG34-004-M1_mNNNN.jpg`). Estão no histórico do repositório, mas não neste checkout; ver «Onde estão as imagens».

## Estado

Lidas todas as imagens, m0001 a m0144: **1230 entradas, 1064 confirmadas e 166 pendentes.**

| Secção | Imagens | Entradas | Confirmadas | Pendentes |
|---|---|---:|---:|---:|
| Batismos (1624–1659) | m0002 direita a m0064 esquerda | 525 | 436 | 89 |
| Óbitos (1615–1659) | m0065 a m0118 esquerda | 504 | 445 | 59 |
| Casamentos (1615–1659) | m0118 direita a m0144 | 201 | 183 | 18 |

**Leitura concluída.** Não repetir os confirmados.

## Os três livros mistos

- **M1 (1615–1659):** este.
- **M2 (1659–1692):** continua o M1 e está lido ([RETOMAR_M2](RETOMAR_M2.md)). As notas finais do M1 remetem para o «livro novo».
- **M3 (1692–1705):** é o mesmo livro do B1, digitalizado página a página. Não tem transcrição própria: serviu para reler o B1 em 23/12/2026 ([RETOMAR_B1](RETOMAR_B1.md)).

## Regras aplicadas

As regras são as do B1, da [ARCHITECTURE](ARCHITECTURE.md), §3.1 e §7–8, e do [O1](RETOMAR_O1.md). Neste livro contam sobretudo estas:

- **Mãe ou pai sem nome completo:** se o termo não dá o nome da mãe, ou só dá o nome próprio de um dos pais, o batismo fica pendente. Os noivos só com o nome próprio também.
- **Mortos sem nome:** «a mulher de…», «uma filha de…» ficam pendentes.
- **Ano que falta:** muitos termos só dizem o dia e o mês. O ano toma-se dos termos vizinhos, e a nota di-lo.
- **Data que não concorda com as vizinhas:** fica como está escrita, com nota. Em três termos de fim de dezembro (m0046, m0054 e m0082), o ano pode estar contado a partir do Natal.
- **Repetições:** o casamento de António Martins com Catarina Vaz e o de Francisco Esteves com Inês Pires estão lançados duas vezes, com datas diferentes; confirma-se um termo de cada.
- **Lado e ordem:** cada termo fica no lado onde começa, e a `ordem` conta só os termos que começam nesse lado.

## O livro

- **Folhas trocadas e perdidas:** os termos não seguem sempre a ordem das datas. Nos batismos não há termos confirmados de 1626, 1628 e 1633. A numeração salta de 88 para 90 entre a m0050 e a m0051, onde podem faltar os batismos de abril e maio de 1654.
- **Fotografias repetidas:** m0005 = m0004, m0061 = m0060, m0075 = m0074 e m0103 = m0102.
- **Termos riscados:** ficam só nas notas de página e não entram nos assentos.

## Leitura

Mãos dos curas, por ordem: Bartolomeu Pires (1615–1620), Cristóvão Pacheco Pereira (1620–1622), Clemente Correia (1622, ano em que morreu), António da Fonseca (1622–1624), Gabriel Simões (1624–1625), José Mendes (1625–1626), Tomé João (1627–1632), António Monteiro de Vide (1632–1635), Domingos Gomes (1635–1638), Simão da Costa (1638–1641 e 1649–1651), Manuel Ferreira (1641–1648), Manuel Gomes (1651–1652), João da Mota (1652–1656) e Domingos de Faria (1656–1659).

- **Abreviaturas:** «frz» Fernandes, «frco» Francisco, «glz» Gonçalves, «miz» ou «mrz» Martins, «piz» Pires, «roiz» Rodrigues, «alz» Álvares, «a.o» Afonso, «l.co» Lourenço, «cna» Catarina, «lianor» Leonor, «D.o» Diogo, «d.os» Domingos, «J.mo» Jerónimo.
- **Manuel Ferreira:** o v parece um p («pente» é vinte, «paz» é Vaz).
- **Bartolomeu Pires:** o 7 parece um ʒ e o t parece um z.
- **Tomé João:** escreve «Zuõ» por João; «he» tanto é «é» como «e».

## Onde estão as imagens

A pasta irmã `arvore-geneologica-S8`, citada nos outros documentos RETOMAR, deixou de existir em 23/12/2026. As imagens continuam no histórico deste repositório. Para extrair um livro sem mexer no checkout:

```sh
git archive HEAD fontes/S8/RegistosMistos/PT-TT-PRQ-PSBG34-004-M1 | tar -x -C <pasta de trabalho>
```
