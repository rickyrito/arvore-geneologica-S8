# Casamentos C1 — leitura concluída

Atualizado em 12/12/2026. Comunicar em português.

Este livro é o primeiro registo de casamentos do Souto que se conserva, na Torre do Tombo. O catálogo dá 1728 a 1785. Cada imagem mostra uma página dupla.

- referência `PT/TT/PRQ/PSBG34/002/C1`, com 151 imagens de página dupla (6247×4781);
- transcrição em `fontes/S8/transcricoes/C1-1728-1785.json`;
- IDs no formato `S8-C1-mNNNN-{e,d}-NN` (`e` é a página esquerda e `d` a direita);
- imagens no repositório irmão `arvore-geneologica-S8`, em `fontes/S8/RegistosDeCasamentos/PT-TT-PRQ-PSBG34-002-C1/` (ficheiros `PT-ADLSB-PRQ-PSBG34-002-C1_mNNNN.jpg`).

## Estado e retoma

**Lido:** o livro inteiro, de `m0001` a `m0151`, de 02/05/1728 a 25/04/1785, em 11 e 12/12/2026.

- A leitura é visual, sem OCR. Cada página foi lida em quartos sem redução e com recortes ampliados nos nomes difíceis.
- **Resultado:** 405 entradas, 324 confirmadas e 81 pendentes.
- **Entram no suplemento:** 1939 pessoas e 970 núcleos.

**Próximo passo:** o C1 está lido. Segue-se o C2 (`PT-TT-PRQ-PSBG34-002-C2`, 1786–1822, 102 imagens de página dupla, no mesmo repositório irmão), com uma página de retoma própria: [RETOMAR_C2](RETOMAR_C2.md).

- O último termo do livro, de 20/04/1785 (`m0151` esquerda; Manuel da Fonseca × Luzia Fernandes, «No mesmo dia» do termo de `m0150` direita), acaba na própria página, e o resto dela está em branco. O termo mais tardio é o de 25/04/1785 (`m0150` esquerda), escrito antes do de 20/04/1785. `m0151` direita é o termo de encerramento.
- Desde novembro de 1748 escreve o cura Hipólito Tavares («O Cura Hippolito Tavares»), com um ou dois termos por página e margens com os nomes dos noivos.
- Nos lados em que o termo anterior acaba no alto da página, o termo seguinte é a ordem 1 desse lado. Contar só os termos que começam no lado; a nota de margem do termo de 09/06/1747 está em `m0051` esquerda, mas o termo começa em `m0050` direita.
- Os scripts de trabalho (`build_tc1.py` com os termos, `cas_lib.py`, `c1_lib.py`, `recc.py`, `crop.py`, `verificar_cas.js`, `s8grep.py`) estão em `/Users/ricardorito/dev/leitura-c1-trabalho`, fora do repositório. Não os guardar no scratchpad do /tmp: foi apagado a 12/12/2026 e os scripts tiveram de ser reconstruídos a partir dos transcritos.
- A partir de `m0021`, as páginas trazem a tarja «Tinta transpassada»: a tinta do verso atravessa o papel e obriga a recortes ampliados.
- Fazer lotes de cerca de uma dúzia de imagens. Em cada lote, atualizar esta página, a linha do README, os totais e a versão de `dados_s8.js` no `index.html`.

Seguem-se as regras dos livros [00001](RETOMAR_C00001.md) a [00053](RETOMAR_C00053.md), com as diferenças abaixo. Não repetir os confirmados.

## O livro

| Imagem | Conteúdo |
|---|---|
| `m0001` | Capa, sem termos |
| `m0002` | À esquerda, a guarda («C1 Sabugal Soito»). À direita, o termo de abertura de 1727, assinado «… da Silva de Vinagra»?, com o carimbo da Torre do Tombo |
| `m0003` a `m0151` esquerda | Termos, sem numeração |
| `m0151` direita | Termo de encerramento: «Tem este livro cento e sincoenta e duas meyas folhas de papel com a ultima do encerramento», numeradas e rubricadas «Vinagra», de «… de Feveiro de 727», assinado «M.el da Silva de Vinagra»?, com um carimbo de arquivo |

**Vistos e capítulos de visita (ficam nas notas de página):**

- `m0003` esquerda: 18/05/1728.
- `m0004` esquerda: «18 de junho de 1729»?
- `m0006` esquerda: capítulo de visita do Souto, 24 de junho de 1730, sobre a forma dos assentos (o pároco, os contraentes e as testemunhas devem assinar; os assentos em falta devem ser lançados).
- `m0007` esquerda: maio de 1731.
- `m0010` esquerda: 25/05/1732.
- `m0012` direita: 27/05/1733.
- `m0014` direita: 31/05/1734 (assinatura «Teyxa»?).
- `m0024` esquerda: «em Souto», 25/04/1736 (assinatura «Tavares»?).
- `m0029` esquerda: «Mayo 28 de 1737», assinado «Garcez».
- `m0033` esquerda: «Vi em Souto 23 de Abril de 1739».
- `m0045` esquerda: «… em vizitaçam [no] Souto, 31 de Mayo de 1745», com uma assinatura por ler.
- `m0053` direita: «Visto em visita», Souto, 23 de maio de 1748 (assinatura «Souza»?).
- `m0057` direita: «Visto em v.ao Souto e …», 18 de … de 1752, entre termos de 1750 e 1751.
- `m0067` esquerda: «Visto em visita», Souto, 14 de junho de 1753 (assinatura «Crasto»?).
- `m0077` direita: «V… em v.am …», 30 de julho de 1757, com uma rubrica; o termo de 15/06/1757 vem escrito depois dele.
- `m0087` esquerda: «Visto em v.am Souto 25 de Mayo de 1760», assinado «Monteyro»; o termo de 23/07/1760 vem escrito depois dele.
- `m0098` direita: «Visto em v.am Soutto 18? de Junho de 1764».
- `m0108` direita: «Visto em Cor.am? Souto 14 de Mayo de 1768».

**Folhas:** a numeração salta da folha 29 (`m0030` direita, em branco) para a 32 (`m0031` direita), e não há termos entre 17/09/1737 e setembro de 1738. Também não há termos entre 25/02/1740 e 15/09/1740, entre 04/02/1742 e 13/08/1742, entre 16/12/1743 e 18/10/1744, entre 20/11/1746 e 09/06/1747, entre 25/05/1748 e 03/11/1748, entre 10/05/1751 e 20/09/1751, entre 07/08/1753 e 30/11/1753, entre 26/02/1754 e 27/07/1754, entre 27/07/1754 e 20/01/1755, entre 22/10/1755 e 26/02/1756, entre 01/03/1756 e 25/07/1756, entre 22/01/1757 e 02/05/1757, entre 02/08/1758 e 21/11/1758, entre 26/02/1759 e 15/07/1759, entre 27/08/1759 e 23/07/1760, entre 29/09/1760 e 12/07/1761, entre 22/11/1761 e 20/04/1762, entre 15/08/1762 e 17/01/1763, entre 21/07/1764 e 13/02/1765, entre 27/01/1766 e 14/04/1766, entre 20/10/1766 e 09/02/1767, entre 26/11/1767 e 19/04/1768, entre 22/09/1768 e 08/04/1769, entre 19/09/1769 e 05/03/1770, entre outubro de 1770 e 29/06/1771, entre 14/11/1772 e 27/07/1773, entre 21/09/1773 e 15/01/1774, entre 13/07/1774 e 10/01/1775, entre 08/10/1775 e 15/02/1776, entre 20/07/1776 e 13/11/1776, entre 09/07/1777 e 22/10/1777, entre 03/03/1778 e 06/05/1778, entre 08/08/1778 e janeiro de 1779, entre 20/02/1779 e 14/06/1779, entre 18/08/1779 e janeiro de 1780, entre 10/07/1780 e 14/10/1780, entre 04/11/1780 e 23/06/1781, entre 24/06/1781 e 21/11/1781, entre 05/02/1782 e 16/05/1782, entre 03/10/1782 e 09/01/1783, entre 03/03/1783 e 14/06/1783, entre 21/07/1783 e 18/11/1783, entre 29/11/1783 e 25/01/1784, entre 27/04/1784 e junho de 1784, entre 31/07/1784 e outubro de 1784, nem entre 27/11/1784 e 20/04/1785. De 1761 a 1768 há ainda intervalos de dois a três meses, ditos nas notas de página. Em `m0047` direita há o começo riscado de um termo de 1746, com a nota «Risquei em tempo».

## Mãos

| Período | Mão |
|---|---|
| 1728 | Vigário Silvério Pereira de Carvalho, letra clara |
| 1729 a agosto de 1731 | Cura Francisco Nabais, letra difícil |
| Agosto de 1731 a 1732 | Cura Francisco Fernandes, letra clara. Abre com o título «Livro de Casamentos» |
| Dezembro de 1732 a 1737 | Cura Manuel Pereira de Almeida. Nabais escreve ainda dois termos de 1736 (`m0026` direita, `m0027` esquerda) |
| Setembro de 1737 | Cura Francisco Barbosa |
| Setembro de 1738 a fevereiro de 1742 | Cura Manuel da Fonseca Escobar, que assina «P.e Cura M.el da Fon.ca EsCobar» |
| Agosto de 1742 a dezembro de 1743 | Cura Paulo Antunes Monteiro, que assina «Cura Paulo Ant.s Mont.ro» e escreve «em presença da maior parte do povo» |
| Outubro de 1744 a junho de 1745 | Cura Francisco Nabais, de novo («P.e Fran.co Nabais», «Cura Fran.co Nabais») |
| Agosto de 1745 a maio de 1748 | Cura Domingos Luís («Cura Dom.os Luiz»). Em 02/11/1745 celebra, com licença dele, o padre Manuel da Fonseca |
| Novembro de 1748 a abril de 1785 (fim do livro) | Cura Hipólito Tavares («O Cura Hippolito Tavares»). Fórmula «feitas as diligências na forma do Sagrado Concílio Tridentino e Constituição deste Bispado, celebraram o Sacramento do Matrimónio». O fim do termo de 02/08/1758, no alto de `m0084` esquerda, é de outro punho («de que fes este termo», «Joam», «estavam», «naturaes»), com a assinatura de Tavares noutro rasgo |

- Quando Fernandes está doente, Nabais celebra com a licença dele. O padre António Segura também celebra com licença do cura.
- Em 27/08/1759 (`m0086-d-01`) celebra o reverendo António Pires, «com licença do Parrocho, e por estar enfermo»; o termo é escrito e assinado por Tavares. O mesmo padre assiste em 27/07/1769 (`m0110-d-02`, «que com licença do Parocho assistiu») e em 1775 (`m0119-d-02`, `m0120-e-01`, `m0120-d-01`, «na presença do R.do Antonio Pires de minha licença») em 22/10/1777 (`m0127-e-02`, «de presença do R.do Antonio Pires, com licença minha») e em 21/09/1782 (`m0140-d-01`, «na presença do Reverendo António Pires de minha licença»); os termos são sempre escritos e assinados por Tavares. Em `m0132` esquerda há uma nota de visitação de 1779 («Visto em visitação …», assinada «Sylva»?), e em `m0138` esquerda outra, «Visto em Visita de 26 de Junho de 1782», com rubrica.
- Em 26/03/1784 (`m0145-d-02`), Tavares lança de novo o casamento de Modesto Nunes e Maria Dias, já lançado a 14/06/1783 (`m0142-d-01`), agora «com licença do Superior» e com «padrinhos», como numa revalidação.
- Almeida escreve depois dos pais do noivo «… e casou com …», que parece «e Calhar», «Calvo» ou «labra». É fórmula, não é nome.
- **Formas de Almeida:**

  | Escrito | Leitura |
  |---|---|
  | J parecido com ſ («ſoam», «deſulho», «ſunho») | João, julho, junho |
  | «Ca tro», «Coatro» | quatro |
  | «Sinko» | cinco |
  | «Seij» | seis |
  | «ſete» | sete |
  | «ouito» | oito |
  | «Dezaseij» | dezasseis |
  | «vinte e Sam», «vinte e Sum» | vinte e um: a mesma palavra em três termos (`m0016` esquerda e os dois de `m0020`), com a inicial parecida com S; em `m0016` só o 21 cabe entre os termos vizinhos |
  | «Amna» | Ana (por isso «Mari Anna» na margem de `m0019` esquerda é Mariana) |
  | «Treb» | por resolver: 3 ou 13 (ver pendentes) |
  | z escrito como l ou y («quinle», «dole», «dle») | quinze, doze, doze |
  | «Ilena» | Helena |
  | «e Lalwu», «Cobra Com» | «e casou com» |

- **Formas de Escobar:**

  | Escrito | Leitura |
  |---|---|
  | «Fon.ca», parecido com «Ahnd» ou «Fnd» | Fonseca (a assinatura do cura ajuda a reconhecer) |
  | «dezeouto» | dezoito |
  | «noue», «Catro» | nove, quatro |
  | «tr» com forma de V («eVinta») | trinta |
  | «d» inicial parecido com f («fe mil», «decembro») | de, dezembro |
  | s longo parecido com t ou l («Manſa», «Paſcoa») | Mansa (não Manta), Páscoa (não «Pelaga») |
  | «Iz.ª» | Isabel |
  | «R.iz», «Ruiz» | Rodrigues |
  | «Vas» | Vaz |

  Escobar omite às vezes o nome próprio da mãe da noiva («e de sua mulher Fernandes»): o termo fica pendente.
- **Formas de Monteiro (1742–43):** «Septe», «Coarenta»; «Illena» é Helena e «Mança» é Mansa.
- **Formas de Nabais (1744–45):** «dezoitto», «coatro», «sinco», «corenta»; «se desobrigou a quaresma proxima passada».
- **Formas de Domingos Luís (desde 1745):** «filho de outro» quer dizer filho de um pai com o mesmo nome (`m0048-e-02`). O dia «dezee»? de `m0048-e-01` fica por resolver (dez? doze?). «Dezouto» é dezoito (`m0050-e-01`, `m0052-e-01`), «oeeto» é oito (`m0049-e-01`), «coatto» é quatro e «outto» é oito (`m0053-e-01`).
- **Formas de Tavares (desde 1748):**

  | Escrito | Leitura |
  |---|---|
  | «ç» parecido com l («Calador») | Caçador, como lê o S8 |
  | «h» escrito l («fillo», «Jullo», «Sancles», «grenclo», «Moucla», «Penla», «Farinla», «Pinleira») | filho, julho, Sanches, Grencho, Moucha, Penha, Farinha, Pinheira (`m0114-d-01`, `m0118-d-01`; o B2 tem Brízida, filha de António Martins e Josefa Pinheira) |
  | «nh» escrito nl («Junlo», «minla», «canloto») | junho, minha, Canhoto |
  | «outo», «outto» | oito |
  | «dés», «des» | dez |
  | «coatro» | quatro |
  | «noue», «dezanoue» | nove, dezanove |
  | s final descendente, parecido com ʒ («diaʒ») | s |
  | s alto, parecido com h («Ma-/Manso», «Bri[ſ]da») | Manso, Brízida |
  | «Elena» | Helena |
  | «Anm» | Ana |
  | «Uas», «Vas», «Uaos», «Uos» | Vaz (`m0111-e-01`, com o batismo B2 de Maria, filha de Manuel Vaz e Catarina Gonçalves; `m0118-e-01`) |
  | «Corruia» | Correia: o cura escreve «Correia» por extenso em `m0130-d-01`, e o S8 tem o casal Francisco Rodrigues e Maria Correia (`m0126-e-01`, `m0132-e-01`; também `m0128-e-02`) |
  | «Uara», «Clara» depois de Fernandes | Claro: Francisco Fernandes Claro e Maria Gonçalves (`m0129-e-02`, batismo S8 de 1751) |
  | «Barbora», «Ilena», «latorze», «de?gito» | Bárbara, Helena, catorze, dezoito (`m0123-e-01`, `m0123-e-02`, `m0126-e-02`, `m0132-d-01`; também `m0142-d-01`, `m0143-d-02`) |
  | «qunte», «quinte», «quinre» (q com descendente) | quinze, não vinte (`m0137-d-02`, `m0138-d-01`, `m0141-d-01`); vinte começa por um v simples |
  | «delosseis», «delaseis», «derraseis» | dezasseis (`m0134-d-01`, `m0136-d-02`, `m0140-e-02`) |
  | «loatro», «loobro» | coatro, quatro (`m0134-d-02`, `m0138-e-01`) |
  | «Afonho» (ſ alto parecido com h) | Afonso: Estêvão Carrilho e Isabel Afonso, casal do S8 (`m0140-e-01`); Sebastião Afonso (`m0140-d-02`) |
  | «Fron-/bislo Lourenlo» | Francisca Lourença (`m0143-d-01`, a mãe pela fórmula «e de») |
  | «Fran-/lino» | Francisco: Luís Francisco, de Penamacor (`m0141-d-01`, com o batismo B3 de 1788, que o escreve por extenso) |
  | «Deontão», «de ontão»; «Gultoria», «quiteria» | de Antão; Quitéria: Domingos Gonçalves de Antão e Quitéria Gonçalves, casal do S8 (B2), escrito pelo cura em `m0139-d-01`. Por isso `m0119-d-02` passou a confirmado no lote de `m0133` a `m0144` |
  | «gorcia» | Garcia (`m0149-d-02`, `m0150-e-01`; «Pedro gar-/cia» por extenso em `m0150-d-01`) |
  | «M.i», «Mii» | Martins, o «M.ns» deste cura: «Agostinho M.i» e «Dom.os M.i Monsa» = Domingos Martins Manso, casal do S8 com Ana Afonso (`m0150-e-01`) |
  | «Fr.co» com o F em laço, parecido com «Pdo» | Francisco (`m0147-e-01`, `m0151-e-01`; o mesmo cura escreve Francisco Fernandes Farinha e Isabel Jorge Barroso em `m0147-e-02`) |
  | «aaril», «obril» | abril (`m0146-d-01`, `m0150-d-01`) |
  | «Lucia» | Luzia (`m0145-e-02`, `m0147-e-01`, `m0147-e-02`, `m0148-d-02`, `m0151-e-01`) |
  | «deamarcos», «de amarcos» | de Marcos (`m0149-d-02`, `m0150-d-01`); o S8 tem Manuel Lopes Marques e Isabel Nunes (B2) |
  | «Antunch» | Antunes (`m0149-d-01`, com o casal Manuel Antunes e Maria Fernandes no S8) |
  | «Jullo» (dois l altos), «Junlo» (um só) | julho, junho |
  | «doſe», «dole», «catorze», «De[za]seis», «trese» | doze, doze, catorze, dezasseis, treze |
  | «seſenta», «Seſenta» (s longo) | sessenta |
  | «Sohenta», «Secenta» (s alto parecido com h ou c) | sessenta (`m0110-e-01`, entre termos de 1768 e 1769). O «Secenta e dois» de `m0114-d-02`, entre termos de 1771 e 1772, é um ano trocado e deixa o termo pendente |
  | «dolonoue», «morço» | dezanove, março (`m0111-e-01`, `m0111-d-02`) |
  | «vello» depois de um nome | o velho; fica só na nota (`m0109-d-01`, `m0112-e-01`) |
  | «Angera» | Ângela |
  | «Baltesar» | Baltasar |
  | c parecido com l («Lolleiro», «Loulleiro», «Eſcolaſtica», «Corleeiro», «Nilulao», «Nlliſoo») | Louceiro, Escolástica, Corceiro (`m0109-e-01`), Nicolau (`m0111-e-01`, `m0118-d-02`, `m0124-e-01`); «Cololor» é Caçador (`m0130-d-01`, com o casal S8 João Martins Caçador e Francisca Lourença) |
  | lh escrito ll e a fechado como o («Ramolloso», «Corrillo», «Carrillo», «torriſlo») | Ramalhoso (`m0101-d-01`), Carrilho (`m0103-d-02`, `m0106-d-02`, `m0107-e-01`, `m0108-d-01`) |
  | lh escrito ll e a fechado como o («de Coruallo») | de Carvalho (`m0096-e-01`, no corpo e na margem; o B2 tem Manuel de Carvalho e Maria João). As testemunhas «Manuel Pereira de L…» e «João Gracia de Corrucho» de `m0094` direita são «de Carvalho». Também «delorvallo» e «de Car-/vallo» (`m0118-d-02`; `m0120-d-01`, João Gracia de Carvalho, como o S8) |
  | R inicial em laço, parecido com N («Roſa») | Rosa: José Manso e Rosa Martins em `m0118-d-01`, legível em `m0119-d-01` e no B2 (1750, 1756) |
  | a e o finais iguais («Mario»), e o a fechado em «Monſa», «Monſo» | Maria. «Monſa» e «Monſo» leem-se Mansa e Manso quando o cura escreve o mesmo casal por extenso noutro termo ou o S8 o tem: Isabel Mansa (`m0111-d-02`, e por isso `m0086-e-01`, promovido no lote de `m0109` a `m0120`), Domingos Manso (`m0112-d-01`), José Manso e Luísa Martins Mansa (`m0118-d-01`, `m0119-d-01`). Com o a claro («Manſo», «Manſa») não há dúvida: José Manso (`m0124-d-01`) e Maria Mansa, mãe de José Fernandes da Mansa (`m0130-e-01`). «Ma[n]ſo» (`m0094-d-01`) continua por resolver: nenhum casal o apoia |
  | S alto e F iguais («de ?eitas», «de ?iqueira», «de ?eixas») | por resolver: Freitas ou Seitas, Sequeira ou Figueira (`m0090-d-01`) |
  | P alto, parecido com ff («Pires») | P; a inicial de «?alos» (`m0069`, `m0070`) não é igual e fica por resolver (Galos? Palos?). Resolve-se quando o S8 tem o casal exato: Brízida Galos, mulher de Domingos Gonçalves de Oliveira (`m0124-e-01`). Fica por resolver em `m0125-d-01` (Maria «?alos») e em `m0131-e-01` (António «?olos», com os dois casais no S8) |
  | P com laço, como em «Padre» (`m0097` direita) | P: no corpo de «José Rodrigues Pais» (`m0099-d-01`), onde a margem tem o P claro. Com isso, o pai da noiva de `m0078-e-02` («Manoel ?ais») lê-se Pais, e o termo passou a confirmado no lote de `m0097` a `m0108`. Em `m0089-d-01` («João ?ais») a inicial é um traço só, sem laço, e o termo continua pendente |

  Ficam por resolver o dia de `m0060-d-01` («2[8]?to», com «to» sobrescrito) e o de `m0066-e-01` («deis»: dois? dez?).

## Regras próprias deste livro

- **Lado e ordem:** cada termo fica no lado onde começa, e a ordem conta só os termos que começam nesse lado. Os termos que passam para a página seguinte dizem-no na nota. Há termos lançados fora de ordem (`m0013` esquerda, `m0018` direita, `m0038` direita, os dois de 02/11/1745 em `m0048`, escritos depois de um de janeiro de 1746, o de 05/06/1747 em `m0051` direita, escrito depois dos de 09/06 e 15/06, o de 01/07/1749 em `m0055` esquerda, escrito antes do de 30/06, o de 15/06/1757 em `m0077` direita, escrito depois do visto de 30/07/1757, o de 14/07/1763 em `m0092` direita, escrito depois do de 17/07/1763, e o de 20/04/1785 em `m0150` direita, escrito depois do de 25/04/1785); com a data clara, ficam confirmados e a nota diz-o.
- **Abreviaturas:** «Alz» desenvolve-se em Alves, e «Ioanz», «Ioam» ou «Joas» em Joanes. «Joas» sozinho fica duvidoso.
- **«Joam» em mulheres:** «Maria Joam» lê-se Maria Joanes (`m0015` esquerda, `m0018` direita, `m0024` esquerda), mesmo onde o S8 escreve «Maria João». Nos homens, «Domingos Joam» fica Domingos João.
- **Normalizações com apoio no S8:**

  | Escrito | Normalizado | Apoio no S8 |
  |---|---|---|
  | «Galam», «gaiam» | Gaião | João Martins Gaião |
  | «Balam», «Balham» | Balão | José Gonçalves Balão e Manuel Gonçalves Balão |
  | «Lucar» | Lucas | Domingos Gonçalves Lucas |
  | «Gallos» | Galos | Apelido Galos |
  | «Theadora» | Teodora | Batismos de 1731–32 com os pais Francisco Rodrigues e Teodora Nunes |
  | «Lianor» | Leonor | Forma corrente do S8 |
  | «Rebalo» | Rebelo | José, João e Manuel Lopes Rebelo |
  | «Brizida» | Brízida | José Luís e Brízida Martins (batismos de 1750 e 1754) |
  | «Hieronimo» | Jerónimo | Jerónimo João e Maria Antunes |
  | «Feliza» | Felisa | O S8 escreve Felipa ou Felícia Antunes (mãe de Francisco Manso, `m0048-d-01`) |
  | «Vas», «Vaz», «Vaas» | Vaz | António Vaz, filho de José Vaz e Helena Antunes (`m0046-d-01`); Isabel Vaz, mulher de Francisco Martins Grencho (`m0068-d-01`) |
  | «Bastiam» | Bastião | O S8 chama-lhe Sebastião Martins (`m0049-d-01`); a comparação dos filhos usa Sebastião |
  | «Nabaes», «Navays» | Nabais | Forma corrente do S8 |
  | «carrillo», «Corrillo», «torriſlo» | Carrilho | Corpo e margem de `m0081-e-01`; «Luis Corrillo» e «Carrillo» por extenso em `m0106-d-02` e `m0107-e-01`; o B2 tem o casal Luís Carrilho e Isabel Nabais, com os filhos Miguel (1738) e José (1740) |
  | «Foyos» | Foios | Lugar dos Foios |
  | «gueyona», «gayona», «guayona» | Gaiona | Maria Antónia Martins Gaiona; mulher de João Martins Gaião («gueyão») |
  | «Sogrado», «Sogra-/da» | Sagrado, Sagrada | José Lourenço Sagrado e Luísa Martins Sagrada (`m0109-d-01`) |
  | «Alvres», «Alvre» | Álvares | Forma por extenso; o S8 escreve às vezes Alves (Nicolau Martins e Maria Alves, `m0111-e-01`) |

  A grafia lida fica entre aspas na nota.
- **Alcunhas e apelidos:**
  - «Alferes» fica no campo do nome, como no B2. João Nunes Alferes é pai em quatro termos deste livro (`m0008-d-01`, `m0013-d-01`, `m0021-d-01` e `m0022-e-01`).
  - Os apelidos extra incertos ficam fora do campo e só na nota: «Sigas»? (`m0009-d-02`), «Gidra»? (`m0010-d-02`), «Sagoz»? (`m0015-d-01`), «guenles»? (`m0019-e-01`; o S8 tem Domingos Martins Grande e Catarina Lopes como avós), «de Maceo»? (`m0021-e-01`), «Monte?ra» (`m0034-e-02`, a mãe do noivo), «da Cor-valho»? (`m0035-e-02`, o noivo), «Seixas»? (`m0037-e-03`, o noivo), «Per-/eira»? (`m0039-e-01`), «de Andam»? (`m0046-e-01`, o pai da noiva), «villa» (`m0046-d-01`, a noiva e a mãe; talvez a alcunha Vila) «Louceiro»? (`m0048-e-02`, o pai da noiva), «Grencho»? (`m0050-e-02`, o pai do noivo; o S8 lê Grande ou Grendo), «Pes Louro»? (`m0051-d-02`, a mãe da noiva), «de Páscoa»? (`m0057-d-01` e `m0064-e-01`, o pai da noiva), «Del»? (`m0068-e-01`, o pai da noiva, talvez riscado), «de Antão» (`m0072-e-01`, o pai do noivo), «Monla»? (`m0075-d-01`, a mãe da noiva), «R?im» (`m0079-d-01`, o pai do noivo; Rocim?), «do Sagrado»? e «Sagrada»? (`m0080-e-01`, os pais da noiva), «Ba-/rroso»? (`m0083-e-02`, o pai do noivo) e as formas de Tavares «grenclo» (Grencho; `m0063-d-01`, `m0068-d-01`, `m0070-d-02`, `m0092-e-01`) e «canloto» (Canhoto; `m0068-d-01`).
  - As alcunhas claras ficam no campo: Quinteiro, Vigário e Vigária (`m0051-d-01`), Vinagre (`m0055-e-01`), Jacinto (`m0056-d-01`), Lavrador, Caçador (`m0065-e-01`) e Claro (`m0068-e-02`, como no S8). Também ficam os apelidos escritos no corpo e na margem: Penha (`m0069-d-01`), «de Lima» (`m0069-d-01`, o pai da noiva) e Manso (`m0072-e-02`, com o corpo borrado e a margem clara). No lote de `m0073` a `m0084` ficam também Lucas (Domingos Gonçalves Lucas, forma do S8), Garrido, Balão, Correia, Frade, Dias (Francisco Martins Dias) e Robalo (`m0084-d-02`, no corpo e na margem; José Robalo já casa em 1752). No lote de `m0085` a `m0096` ficam Barroso (`m0087-e-01`, no corpo e na margem), Farinha e Cordeira (`m0091-d-01`), Rebelo (`m0094-e-01`, no corpo e na margem) e «de Páscoa» (`m0092-d-01`, duas vezes no corpo e na margem; em `m0057-d-01` e `m0064-e-01` ficou fora por incerto). No lote de `m0097` a `m0108` ficam Gaiona, «de Páscoa» (`m0099-e-01`), Vigário (`m0101-e-01`, pendente por outra razão), Ramalhoso (`m0101-d-01`), Balão (`m0104-e-01`), Louceiro, «do Reduto» (`m0105-e-01`, duas vezes no corpo), Quinteira e Quinteiro (`m0105-d-01`, `m0107-e-01`), Robalo e Ruço (`m0106-e-01`) e Carrilho. Ficam fora «grenclo» (`m0100-d-01`, o pai da noiva) e «Sograda»? (`m0108-d-01`, o pai da noiva). No lote de `m0109` a `m0120` ficam Sagrado e Sagrada (`m0109-d-01`), «de Páscoa» (`m0110-e-01`), Ruço (`m0113-e-01`), Manso Vaz (`m0114-e-01`), Gaião, Lucas, Ambrósio (`m0117-e-01`), Mansa (`m0119-d-01`, a noiva, no corpo e na margem) e «de Carvalho» (`m0120-d-01`, o pai da noiva, como no S8). Ficam fora «vello» (`m0109-d-01`, `m0112-e-01`), «de mar-/cos» (`m0113-d-02`, a mãe da noiva), «Fer.?» (`m0115-e-02`, o pai da noiva) e «de ?eitos» (`m0115-d-01`); «Deontão» (`m0119-d-02`) lê-se «de Antão» desde o lote de `m0133` a `m0144`. No lote de `m0121` a `m0132` ficam Correia (`m0121-e-01`, o noivo e a mãe), Ambrósio, Rebelo (`m0122-e-01`, a noiva), «de Matos», Pereira e «de Luís» (`m0124-e-01`, com os avós dos batismos B3), «de Oliveira», Manso, Mansa e «da Mansa» (`m0130-e-01`), Claro, «da Correia» (`m0130-d-01`, no corpo e na margem), Caçador, Alfaiate (`m0131-e-02`, como no S8) e «de Carvalho». Ficam fora «Noim»? (`m0121-d-01`, o pai da noiva; Rocim?), «fortes»? (`m0123-e-02`), «Coelha»? (`m0123-d-01`, a noiva), «do Co…»/«da Correia» (`m0128-e-02`, o noivo), «Sog…ito»? (`m0129-e-01`, o pai da noiva; o S8 tem Sapatinho), «Fabiana» (`m0130-e-01`, a noiva, só na margem) e «Tonela»? (`m0131-d-02`, a mãe do noivo). No lote de `m0133` a `m0144` ficam Manso (`m0133-e-02`, `m0136-d-01`), Martins Nunes e Pais (`m0134-e-02`, como o batismo S8), Alfaiate (`m0137-d-01`), Manso Vaz (`m0137-d-02`), «de Matos» (`m0138-d-01`, `m0138-d-02`), «de Carvalho», «de Antão» (`m0139-d-01`, o pai do noivo, como o S8), Garrido (`m0140-e-01`), Claro e Lavrador (`m0140-e-02`), «de Proença» (`m0141-d-01`), Balão (`m0142-e-02`) e Correia (`m0143-e-02`). Ficam fora «do Laro»? e «de Laro»? (`m0136-d-02`, `m0137-e-01`; Lara?), «de guimar[ães]» (`m0137-e-02`, `m0137-d-02`), «de Ostvão»? (`m0138-d-01`, o noivo), «de Gr?tos»? e «Louceiro»? (`m0139-d-01`), «Lela»? (`m0140-e-02`), «de Clara»? (`m0140-d-01`; o S8 B3 chama ao noivo António Fernandes Claro) e «So:groda»? (`m0142-e-01`). No lote de `m0145` a `m0151` ficam Galos (`m0145-e-01`, pela regra do casal exato do S8), Claro e Jacinta (`m0145-d-01`, como o S8), «de Marcos» (`m0146-d-01`, no corpo e na margem; `m0150-d-01`, o noivo e o pai), Farinha e Barroso (`m0147-e-02`), Ambrósio (`m0148-e-01`), Manso (`m0150-e-01`, o pai do noivo) e Farinha (`m0151-e-01`, o pai da noiva). Ficam fora «grenclo» (`m0146-d-01`, a mãe da noiva), «de Lora»? (`m0146-e-01`, pendente), «Nolques»? (`m0146-d-02`, pendente) e a palavra incerta depois de Isabel Esteves («Solhiada»? «solteira»?, `m0149-e-02`).
  - Quando a margem diverge de um corpo claro, fica o nome do corpo, com nota: 09/06/1747 (`m0050-d-02`) e 25/07/1756 (`m0075-e-01`, margem «M.a G.lz» para a noiva Catarina).
  - Quando o termo dá um apelido a mais do que o S8, a comparação dos filhos usa a forma do S8: João Martins de Amaral Gaião (`m0012-e-01`) compara-se como João Martins Gaião.
- **Furriel/Forriel:** num nubente ou num pai, deixa o termo pendente; numa testemunha, não pesa.
- **Coincidências com o S8:** as frases «têm como pais um casal …» comparam só os nomes exatos com os batismos e casamentos S8 já lidos, sem fusão. A janela vai de 60 anos antes a 25 depois para os pais, e até 35 anos depois para os filhos do casal.
- **Só na nota:** testemunhas, avós, primeiros cônjuges, impedimentos e naturalidades.
- **Datas por remissão:** «era ut supra» e «em o mesmo dia acima» remetem para o termo anterior; aceitam-se quando esse termo está confirmado (`m0032-e-01`, `m0032-d-02`, `m0034-d-01`, `m0080-d-01`, `m0081-d-01`, `m0095-e-01`); quando está pendente, o termo que remete para ele também fica (`m0069-e-02`). Desde o lote de `m0145` a `m0151`, a remissão aceita-se também quando o termo anterior está pendente só pela regra do Furriel/Forriel e tem a data clara: `m0147-e-02` («No mesmo dia») remete para `m0147-e-01`, pendente só pelo Furriel no pai da noiva, e fica confirmado. Outras remissões do lote: `m0149-e-01`, `m0149-d-02` (pendente por outra razão) e `m0151-e-01`. O dia, o mês ou o ano em falta, ilegíveis ou fora de sequência deixam o termo pendente.
- **Duplicados:** o termo de 14/09/1737 (`m0029-d-01`) repete o casal de 17/09/1737 com o noivo «Baltezar Nunes»; fica pendente e confirma-se o de 17/09, que concorda com o S8. O de 26/03/1784 (`m0145-d-02`) repete, «com licença do Superior» e com padrinhos, o casamento de Modesto Nunes e Maria Dias de 14/06/1783 (`m0142-d-01`), com outra mãe da noiva (Maria Antunes em vez de Maria Nunes); fica pendente e mantém-se confirmado o de 1783.
- **Lugares lidos:**
  - Quadrazais («Cadrazais»), Foios («Fojos»), Malhada Sorda, Vila Mendo, Manteigas, Gouveia, a Nave, Vila Boa («Villaboa») e a vila do Sabugal;
  - a quinta «de Sença Farinha»?, freguesia de Rendo, e a freguesia de «Barros»?, sem certeza;
  - «Teixolo»?, sem certeza;
  - Robleda («Robreda»), no reino de Castela;
  - Espeja («E?peje»), reino de Castela (bispado de Cidade Rodrigo, segundo o S8), Alfaiates, Sortelha, os Badamalos e a freguesia de Santa Maria do Castelo, no Sabugal;
  - «Manzanheira»?, «Pnio»? (bispado de Cidade Rodrigo), «Miosela»? (talvez Miuzela, bispado da Guarda) e «Villeres», reino de França, sem certeza;
  - Belmonte (a «quinta da quaia»?, bispado da Guarda), a cidade de Braga (freguesia de S. «Pedro»?), Ponte de Lima (arcebispado de Braga), «Vidadão»?, o «Teixoso»? e a «Rapoula»? (bispado da Guarda);
  - Vale de Prazeres («Val de Pralerres», bispado da Guarda), «Val de Espinho» (Valdespino?), Aldeia do Bispo, a freguesia das Águas e a da «Moita»? (bispado da Guarda);
  - Navasfrias («Navas Frias», reino de Castela, bispado de Cidade Rodrigo), os Forcalhos («Forca-/llos») e a Nave («Naue»);
  - a freguesia de «Al-/dom»? e a dos «Meios»? (bispado da Guarda), sem certeza;
  - no lote de `m0097` a `m0108`: a vila de Alfaiates (`m0099-d-01`), «Val de Espinho» (`m0100-e-01`, `m0106-d-01`, `m0108-e-01`), os Foios (`m0102-d-01`, `m0108-d-02`), o Seixo do Côa («Seixo de Coa», bispado da Guarda, `m0104-d-01`) e Quadrazais («Coadrazais», `m0105-e-01`, com o sítio «Lotas? do Vendo»; em `m0108-e-01` uma testemunha é das «Ca?as do Vu-/ende»?), sem certeza nos sítios;
  - no lote de `m0109` a `m0120`: a vila de Alfaiates (`m0112-e-01`), Aldeia da Ponte (`m0116-d-01`), «Val de Espinho» (`m0117-d-01`) e a freguesia «do Logioſa»? (Lajeosa?, `m0117-e-02`), sem certeza nesta última;
  - no lote de `m0121` a `m0132`: o Teixoso, bispado da Guarda (`m0122-e-01`), Aldeia da Ponte (`m0122-d-01`) e a Nave («Naue», `m0127-d-01`, `m0132-d-02`);
  - no lote de `m0133` a `m0144`: «Val de Espinha» e «Val de Espinho» (`m0133-e-01`, `m0143-d-02`), Quadrazais («Coadrazais», `m0133-d-01`), a Nave (`m0134-e-01`), São João de «Campos»?, termo de Vila Nova de Cerveira, arcebispado de Braga (`m0135-d-01`, sem certeza no nome da freguesia), o Teixoso, bispado da Guarda (`m0138-e-01`), e a vila de Penamacor (`m0141-d-01`);
  - no lote de `m0145` a `m0151`: «Val de Espinho» («Vol de Espinlo», `m0148-e-01`), Val das Éguas, deste Bispado (`m0149-e-02`), a Nave (`m0149-e-02`) e a freguesia dos Meios, Bispado da Guarda (`m0151-e-01`, agora clara).
- O livro diz «bispado de Lamego» para o Souto.

## Pendentes

| ID | Data | Motivo |
|---|---|---|
| `S8-C1-m0005-e-01` | 22/01/1730 | Diogo Nunes × Catarina Pires. O apelido do pai da noiva («Portiz»/«Pestiz»?) é ilegível |
| `S8-C1-m0009-e-01` | «31/11/1731» | António Gracia × Maria Gonçalves. A data é impossível, e a mãe da noiva vem escrita «Joas»? |
| `S8-C1-m0010-d-01` | 26/06/1732 | Manuel Lopes de Amaral × Isabel Marques. O apelido da mãe do noivo («Coderola»?) é ilegível |
| `S8-C1-m0012-d-01` | 06/08/1733 | Domingos Jorge × Guiomar Lopes. O pai da noiva é «Manoel Nunes Furriel», e a regra Furriel/Forriel deixa-o pendente |
| `S8-C1-m0014-e-01` | 04/02/1734 | Manuel Nunes × Maria Martins de Amaral. O pai do noivo é «Manoel Nunes Furriel» (regra Furriel/Forriel) |
| `S8-C1-m0023-e-01` | «Treb» de abril de 1736 | Lourenço Nabais × Maria Nabais. O dia pode ser 3 ou 13 e não tem a forma do «trez» da fórmula do mesmo termo; vem entre os termos de 07/04 e 16/04/1736 |
| `S8-C1-m0025-e-01` | 10/07/1736 | António Luís × Domingas Gonçalves. Os apelidos dos pais do noivo («Mejrellas»?, «Mejra»?) não são seguros, e os batismos do B2 dão-nos de outras formas |
| `S8-C1-m0029-d-01` | 14/09/1737 | «Baltezar Nunes» × Maria Nunes. Duplica o termo de 17/09/1737 (`m0030-e-01`, Baltasar Martins) |
| `S8-C1-m0029-d-02` | 15/09/1737 | Sebastião «?allos» × Maria Jorge. O mês falta no corpo (o cura declara-o depois), e a inicial do apelido (Galos? Palos?) não é segura, como no S8 |
| `S8-C1-m0031-d-01` | 18/09/1738 | Francisco Martins × Ana Lourença. O ano está escrito «mil e sete centos e outo», sem «trinta» |
| `S8-C1-m0032-e-02` | janeiro de 1739 | Jorge Gonçalves × Maria Pires. O dia («dela»?) não se lê |
| `S8-C1-m0033-e-01` | abril de 1739 | Francisco Antunes × Ana Afonso. O dia está sob uma mancha de tinta («-is»: dois ou seis) |
| `S8-C1-m0033-d-02` | 25/02/1740 | Manuel Jorge × Maria Rodrigues. O apelido da mãe da noiva («de Castro»?) não é seguro, e o termo diz «pai incógnito» onde um batismo do S8 dá avós maternos Manuel Fernandes e Antónia Rodrigues |
| `S8-C1-m0034-d-02` | 09/01/1741 | Roque Candeiro × Rosa Antunes. Há uma palavra por ler no nome da mãe do noivo («Antonia … Jacenta»), e o S8 chama ao marido de Rosa Antunes «Roque Monteiro» |
| `S8-C1-m0036-e-02` | «22 de decembro» de 1741 | Manuel Pereira Claro × Catarina Mansa. O mês está fora de sequência (entre 21/10 e 27/10/1741), e o pai da noiva («Manso»?) diverge do S8 (André Afonso) |
| `S8-C1-m0036-d-02` | 28/11, ano «quarenta» | Domingos Martins Manso × Ana Afonso. O ano está escrito «quarenta» depois de termos de 1741, e o nome próprio da mãe da noiva não é seguro (o S8 dá Isabel Esteves) |
| `S8-C1-m0037-e-01` | 30/11/1741 | Manuel Martins × «Barela»? Fernandes. O nome próprio da noiva não é seguro (o S8 lê «Bar-/bera»? ou «Be-/vera»?) |
| `S8-C1-m0037-e-02` | 30/11/1741 | Batista de «Souta»? × Maria Gonçalves. O apelido do noivo e os nomes dos pais dele não se leem com segurança |
| `S8-C1-m0039-d-01` | fevereiro de 1743 | Manuel Gonçalves (Balão) × Ana Nabais. O dia («vinte e c…») não é seguro |
| `S8-C1-m0041-d-01` | 16/12/1743 | José Nunes × Maria Afonso. O pai do noivo é «Manuel Nunes Furriel» (regra Furriel/Forriel) |
| `S8-C1-m0043-d-01` | 01/03/1745 | Tomás Antunes × Maria Antunes. O apelido do pai do noivo («Grigos»?) não é seguro |
| `S8-C1-m0048-e-01` | janeiro de 1746 | João de Proença × Maria Nunes. O dia («dezee»?) não é seguro |
| `S8-C1-m0049-d-02` | 28/07/1746 | Manuel Lourenço × Ana Fernandes. O apelido da mãe da noiva («Carullo»? «Barulho»?) não é seguro; o S8 dá Maria Galos ou «Palos» |
| `S8-C1-m0052-d-02` | 12/02/1748 | Domingos Gonçalves de Oliveira × Brízida Galos. A mãe do noivo lê-se Maria «Fereira»? ou «Tereza»?; o S8 dá Maria Teresa de Frias |
| `S8-C1-m0053-e-02` | 29/03/1748 | João de Carvalho × Maria Afonso. O apelido da mãe da noiva («Mena»? «Menis»?) não é seguro; o S8 dá Juliana Mendes |
| `S8-C1-m0053-d-02` | 03/11/1748 | Manuel de Carvalho × Ana Nunes. O nome próprio do pai da noiva está borrado («Dom…»?); o S8 dá Francisco João |
| `S8-C1-m0060-d-01` | novembro de 1751 | António Vaz × Maria Martins. O dia («2[8]?to») não é seguro |
| `S8-C1-m0062-e-01` | 13/02/1752 | Manuel Nunes × «Esc[r]a»? Antunes. O nome da noiva está abreviado no corpo e na margem (Escolástica?); o S8 não a tem |
| `S8-C1-m0066-e-01` | novembro de 1752 | Sebastião Afonso × Maria Gonçalves. O dia («deis») pode ser dois ou dez |
| `S8-C1-m0069-e-01` | 03/02/1754 | Manuel Nunes × Catarina Jorge. A inicial do apelido da mãe do noivo («?alos»: Galos? Palos?) não é segura |
| `S8-C1-m0069-e-02` | 03/02/1754 | Manuel Lopes × Isabel Nunes. A data remete para o termo anterior, pendente, cujo dia («tres») tem um borrão |
| `S8-C1-m0070-e-01` | 27/07/1754 | Sebastião «?alos» × Ana Gonçalves. A inicial do apelido do noivo e do pai não é segura, como em `m0029-d-02` |
| `S8-C1-m0070-d-01` | 20/01/1755 | Manuel Lopes × Catarina Nunes. Um borrão cobre a inicial do apelido da mãe da noiva («?alos») |
| `S8-C1-m0072-d-01` | 08/06/1755 | António Lourenço Quinteiro × Ana Antunes. O apelido do pai da noiva («Joze ?leuas»: Alves? Lucas?) não é seguro; o S8 casa Helena Antunes com Gabriel Alves |
| `S8-C1-m0078-e-01` | 05/07/1757 | Manuel Nunes × Isabel Vaz. A mãe do noivo está escrita «Anna Fonso» (Afonso sem o A?), e o apelido da mãe da noiva («Seq?ira») não é seguro; um batismo do S8 de 1758 dá Isabel Lourença |
| `S8-C1-m0087-d-01` | 17/09/1760 | António Gracia × Ana Marques. O nome próprio do pai do noivo («Bem…» Dias: Bento?) não é seguro; o C1 tem Francisco Dias e Maria Gracia como pais de dois Manuéis |
| `S8-C1-m0089-d-01` | 20/04/1762 | António Martins × Ana Nunes. O apelido do pai da noiva («João ?ais»: Pais? Góis?) não é seguro: a inicial é um traço só, sem o laço do P que dá Pais em `m0078-e-02` e `m0099-d-01` |
| `S8-C1-m0090-d-01` | 15/08/1762 | Manuel Ferreira × Ângela Gonçalves «de ?eitas». O S alto e o F confundem-se: Freitas ou Seitas, e a mãe da noiva «de ?iqueira» (Sequeira? Figueira?) |
| `S8-C1-m0091-e-01` | 17/01/1763 | Domingos Nunes × Maria Mendes. O apelido da mãe da noiva («Maria Lag?ena») não é seguro; em 1757 António Manso Frade aparece casado com Maria Lourença |
| `S8-C1-m0094-d-01` | 09/01/1764 | Manuel Fernandes Farinha × Maria João. O apelido da mãe da noiva («Maria Ma[n]ſo»: Mansa? Manso?) não é seguro; ao contrário de `m0086-e-01`, nenhum casal Domingos João e Maria Mansa o apoia |
| `S8-C1-m0101-e-01` | 29/10/1765 | João Gonçalves Vigário × Isabel Gonçalves. O apelido da mãe do noivo («Maria rronius lo», com o N de laço) é provavelmente Nunes, mas as letras não o dão com segurança, e o «lo» fica por explicar |
| `S8-C1-m0101-d-02` | 19/01/1766 | João Fernandes × Maria Gonçalves. A mãe do noivo está escrita numa só palavra, «Arnaas» ou «Annaes», sem nome próprio nem apelido seguros |
| `S8-C1-m0108-e-01` | 19/04/1768 | Manuel Afonso × Maria Martins. A mãe do noivo é «Iu-/lana» Gonçalves (Juliana? Luciana?) e a mãe da noiva «Mo?a» Nunes (Maria? Marta?); o B2 tem um casal Baltasar Martins e Maria Nunes, com uma filha Maria, nos anos 1740 |
| `S8-C1-m0110-d-01` | 25/04/1769 | António Lourenço Quinteiro × Inácia Gonçalves. As mães vêm escritas «Maria Dona» e «Anna goga», e os termos de 1747, 1748 e 1755 dão Maria Afonso e Ana Nunes |
| `S8-C1-m0113-d-01` | outubro de 1770 | «Tomás»? Teotónio Pires × Rita Nunes. O dia está sob traços cruzados («Aos s?es»), e o nome próprio do noivo («Monas») não é seguro |
| `S8-C1-m0114-d-02` | 21/01, ano «Secenta e dois» | Francisco Martins × Luísa Fernandes. O ano escrito é 1762, entre termos de 1771 e 1772 |
| `S8-C1-m0115-d-01` | 14/11/1772 | Domingos Gonçalves Lucas × Ana Gonçalves. O nome próprio da mãe da noiva está sob borrões |
| `S8-C1-m0117-d-01` | 13/07/1774 | Gregório João × «Nata»? Nabais. A mãe da noiva vem escrita «Jorge Nabais», o nome do pai, e o nome próprio da noiva não é seguro (margem «M.ta»?) |
| `S8-C1-m0122-d-01` | 06/07/1776 | Domingos de Carvalho × Felícia Fernandes. O apelido da mãe do noivo («Isabel Cor[ſ]la»: Coelha? Correia?) não tem apoio no S8 |
| `S8-C1-m0125-e-02` | 10/02/1777 | Manuel Martins × Maria Martins. A mãe da noiva lê-se Ana «A?enso» (Afonso?), e o S8 não tem um casal Domingos Martins e Ana Afonso |
| `S8-C1-m0125-d-01` | 24/04/1777 | Manuel Nunes Alfaiate × Maria Martins. A inicial do apelido da mãe do noivo (Maria «?alos»: Galos? Palos?) não é segura |
| `S8-C1-m0127-e-02` | 22/10/1777 | Manuel João × Maria Gonçalves. Os apelidos do noivo e da mãe («De Fontele»?, «De Fon?ea»: da Fonseca?) não são seguros |
| `S8-C1-m0127-d-01` | 29/11/1777 | José Gonçalves Sagos × «?uzia» Martins. O nome próprio da noiva (Luzia?) e o apelido da mãe do noivo («A?onso») ficam sob tinta repassada |
| `S8-C1-m0128-d-01` | 03/03/1778 | João Gracia × Paula Nunes. O pai do noivo («João Galeiro»?) e o apelido «dos Barros»? do noivo não são seguros |
| `S8-C1-m0131-e-01` | janeiro de 1779 | Pascoal Pires × Ana Pereira. O dia está borrado («vinte e ?um»), e a inicial do pai da noiva (António «?olos»: Galos? Palos?) não é segura; o S8 tem os dois casais |
| `S8-C1-m0132-d-02` | janeiro de 1780 | Manuel Martins «Rei»? × Brízida Martins. O dia («vcie»: sete? onze?) e o apelido do noivo não são seguros |
| `S8-C1-m0133-e-01` | fevereiro de 1780 | António Gonçalves × Maria «Polos»/«Dolos». O dia («?eis») e a inicial do apelido da noiva e do pai (Galos? Palos?; o S8 tem os dois casais) não são seguros, e o pai do noivo lê-se Manuel «de Marcos»? |
| `S8-C1-m0133-d-01` | 06/07/1780 | Manuel Gonçalves × Paula Gonçalves. Os apelidos dos pais do noivo, de Quadrazais (Manuel «Aronso»?, Maria «Campos»?), estão sob tinta repassada |
| `S8-C1-m0134-e-01` | 10/07/1780 | António Viegas × Maria Lourença. O apelido da mãe do noivo, da Nave (Isabel «A?ues»: Alves?), está sob tinta repassada |
| `S8-C1-m0135-e-01` | 23/06/1781 | António Martins «do Furriel» × Luísa Robalo. Furriel no noivo (regra Furriel/Forriel) |
| `S8-C1-m0135-d-01` | 24/06/1781 | João Martins × Maria Martins. Os pais do noivo, do termo de Vila Nova de Cerveira, não se leem com segurança (Domingos Martins «Vicito»?, «Mor?lina» Fernandes) |
| `S8-C1-m0136-e-01` | dezembro de 1781 | José Garcia × Maria Rodrigues, com dispensa do Bispo. O dia («vele»: sete?) não é seguro |
| `S8-C1-m0143-d-02` | 18/11/1783 | António Gonçalves × Rosária Rodrigues. O pai do noivo lê-se «M.el de-/morcos»? (Manuel de Marcos?), como em `m0133-e-01`; o S8 não tem o casal |
| `S8-C1-m0145-d-02` | 26/03/1784 | Modesto Nunes × Maria Dias. Repete, «com licença do Superior», o casamento de 14/06/1783 (`m0142-d-01`), com a mãe da noiva Maria Antunes em vez de Maria Nunes |
| `S8-C1-m0146-e-01` | 27/03/1784 | Manuel Martins × Isabel Pereira. O pai do noivo é «Manuel Martins do Feriel» (regra Furriel/Forriel) |
| `S8-C1-m0146-d-02` | junho de 1784 | José Carrilho × Quitéria Nunes. O dia está sob um borrão («vinte e tres»? «vinte e seis»?), e o apelido da mãe do noivo («Nolques»?) não é seguro; o S8 tem Estêvão Carrilho e Isabel Afonso |
| `S8-C1-m0147-e-01` | 04/07/1784 | Manuel Nunes × Luzia Martins. O pai da noiva é «Francisco Martins do Furriel» (regra Furriel/Forriel) |
| `S8-C1-m0148-d-01` | outubro de 1784 | Manuel Gonçalves «de Luís» × ?. O corpo não nomeia a noiva e a margem está incompleta; o dia («dous»?) não é seguro |
| `S8-C1-m0149-d-02` | 27/11/1784 | Manuel Lopes de Marcos × Maria Garcia. O apelido da mãe da noiva («M.a ?fio») não se lê; o S8 tem Manuel Garcia e Maria Gonçalves (B3) |

## Verificação

Em 12/12/2026, a verificação deu estes resultados:

- **Gerador do suplemento:** `gerar_assentos_s8.py` e `--check` dão 6772 assentos integrados e 2316 pendentes, com 23 409 pessoas e 8959 núcleos no suplemento.
- **Testes e validação:** os testes do gerador passam, e `validar_design.py` dá 0 violações.
- **Conferência do explorador:**
  - as 23 325 pessoas anteriores ficam iguais e entram 84 novas, todas do C1;
  - as famílias passam de 18 170 para 18 212;
  - os 324 confirmados e os seus 1291 pais batem com o JSON;
  - a única falha é o aviso de reciprocidade já conhecido (874).

## Revisão dos pendentes (19/12/2026)

Com autorização do utilizador («podes promover, no entanto tiramos as dúvidas com o ti carlos»). Cada pendente foi visto na página inteira, com régua, e em recortes ampliados, sem OCR. Cada palavra duvidosa foi comparada com a mesma palavra noutros termos da mesma mão e, nos nomes, com os batismos e casamentos do S8 da mesma família. Promove-se quando os noivos e a data se leem no corpo e os pais duvidosos têm apoio no S8 (batismos dos filhos do casal, com os avós); quando o corpo e o S8 divergem, vale o corpo e a dúvida vai para o Carlos. As datas que não se leem, os duplicados e os termos da família Furriel ficam pendentes. As leituras que dependem de comparação ficam na nota de cada termo e na lista de perguntas ao Carlos (`~/dev/leitura-c1-trabalho/perguntas_carlos.xlsx`). Decisões em `~/dev/leitura-c1-trabalho/rev_c1_dec.py`, aplicadas por `aplicar_rev_c1.py`.

- 1765–1784 (m0101–m0149): 1 dos 30 pendentes promovido, o que fecha a revisão do C1. A noiva de 21/09/1773, escrita «Palos» ou «Pasos», é Brízida Galos, filha de António Galos e de Ana Pereira, o casal exato do batismo dela de 1749 no B2. Ficam pendentes os dias borrados, riscados ou sem leitura («s?es», «vinte e» borrado, «vcie», «?eis», «vele», o borrão de 1784, «dous»), o ano «Secenta e dois» entre termos de 1771 e 1772, as mães sem nome ou com o nome do pai repetido, os apelidos sem leitura segura («N?nes lo», «Arnaas», «Mo?a», «Maria Dona» e «Anna goga», «de ?eitos», «Cor[ſ]la», «A?enso», «?alos», «De Fon?ea», «A?onso», «Galeiro», «Aronso», «A?ues», «Vicito», «de Marcos», «Nolques», «?fio»), a noiva «?uzia» (Luzia ou Luísa?), a repetição do casamento de Modesto Nunes, o termo sem noiva e os três com Furriel ou Feriel.
- 1743–1764 (m0041–m0094): 5 dos 26 pendentes promovidos. O casal de 19/02/1746 confirma-se sem filiação, que o termo não dá; a mãe do noivo de 1747, escrita com o nome próprio do pai, é Isabel Pires, como nos batismos e no casamento de Brízida Galos; a mãe da noiva de 1748 é Josefa Pinheira, como no batismo da filha; a noiva de 1751, tapada por uma mancha de água, é Maria Esteves, filha de João Esteves, pela margem e pelo batismo de 1757; a de 07/06/1752, mal escrita no corpo, é Mariana Martins, pela margem. Fica pendente o casamento de 20/01/1755, cuja noiva o termo e o batismo de 1755 dão como filha de João Jorge e Maria Galos, casal que só casou em novembro de 1746. Ficam também os dias «dezee», «2[8]?to» e «deis», o «tres» borrado de 1754 e o termo do mesmo dia, os apelidos sem leitura segura («Grigos», «Garullos», «Fereira», «Mena», «?leuas», «Seq?ira», «?ais», «de ?eitas», «Sagoena», «Ma[n]ſo»), o nome «Bem…» e a noiva «Esc[r]a», o «?alos» de Sebastião e o termo com Furriel.
- 1729–1742 (m0004–m0039): 6 dos 25 pendentes promovidos, com os pais lidos de novo e comparados com os batismos do B2 dos filhos de cada casal. Os pais da noiva de 1729 são Gabriel Álvares e «Illena» (Helena) Antunes, não «…stião Luís» e «Sillena»; o Manuel Gonçalves Balão de 1730 é «filho de outro» (do mesmo nome) e de Maria «Joam» (Joanes); o noivo de 27/10/1741 é Fabião Rodrigues («Fabiam», no corpo e na margem), não Sebastião, e a mãe da noiva, só «Fernandes» no termo, é Ana Fernandes; o pai da noiva de 1740, tapado por uma mancha, é João Marques; a mãe da noiva de 17/11/1741 é Teresa; o pai do noivo de 1742 lê-se João Lopes. Onde o termo e os batismos divergem (Domingas ou Isabel Segura, Catarina Pires ou Lourença, Simão Esteves ou Nunes, Teresa Fernandes ou João, João ou José Lopes), vale o termo e a dúvida vai para o Carlos. Ficam pendentes as datas impossíveis, ambíguas, tapadas ou fora de sequência («31 de novembro», «Treb», «della», «outo» sem «trinta», «decembro», «quarenta», «vinte e cinco» emendado, a mancha de m0033-e-01), os pais sem apoio («portiz», «Coderola», «Mejrellas», «de Castro», «Antonia … Jacenta», «Souta») e a noiva «Barela», o duplicado de 1737, o «?allos» de Sebastião e os dois termos com Furriel.

Estado depois da revisão: **336 confirmadas e 69 pendentes**.

## Casamentos Furriel (19/12/2026)

Por decisão do utilizador («promove os casamentos Furriel como nos batismos»), os termos que ficaram pendentes só pelo apelido da família (Furriel, Furriela, do Furriel, Vaz da Furriela; escrito Turiel, Tarriel, Farriel, Forriel, Feriel, Furiel) foram promovidos, com o apelido normalizado como nos batismos promovidos (a forma feminina Furriela fica quando o termo a escreve). As outras regras mantêm-se: datas fora da ordem do livro e progenitores só com o nome próprio ficam pendentes, e os complementos inseguros ficam fora do nome, na nota. As dúvidas vão para a lista de perguntas ao Carlos (`~/dev/leitura-c1-trabalho/perguntas_carlos.xlsx`). Decisões em `~/dev/leitura-c1-trabalho/rev_furriel_cas_dec.py`.

Promovidos os 6 termos com Furriel: 06/08/1733, Domingos Jorge com Guiomar Lopes; 04/02/1734, Manuel Nunes com Maria Martins de Amaral; 16/12/1743, José Nunes com Maria Afonso; 23/06/1781, António Martins do Furriel com Luísa Robalo; 27/03/1784, Manuel Martins com Isabel Pereira; 04/07/1784, Manuel Nunes com Luzia Martins.

Estado depois da revisão: **342 confirmadas e 63 pendentes**.

## Comparação com as transcrições do Carlos (24/12/2026)

Os termos que o Carlos, autor do blogue Saber Soito, também transcreveu foram comparados com o S8, campo a campo. As diferenças que os outros termos do mesmo casal não resolviam foram vistas de novo na imagem original, sem OCR. Corrige-se só o que o original mostra; quando ele confirma o S8, nada muda. Decisões em `~/dev/leitura-c1-trabalho/rev_carlos_dec.py`.

Corrigidos 10: 19/08/1731 (m0007-d-02), pai da noiva Antão Afonso, não António Afonso; 06/07/1735 (m0019-d-01), pai do noivo Antão Afonso, não António Afonso; 09/02/1739 (m0032-d-01), mãe da noiva Maria Afonso, não Maria Antunes; 10/09/1739 (m0033-d-01), mãe do noivo Domingas Nunes, não Isabel Nunes; 09/06/1747 (m0050-d-02), pai da noiva Domingos Gonçalves, não Domingos Álvares; 30/06/1749 (m0055-d-01), mãe da noiva Ana Nunes, não Ana Nabais; 02/05/1751 (m0059-e-01), pai do noivo Simão de Carvalho, não João de Carvalho; 09/09/1767 (m0106-d-02), mãe da noiva Isabel Nabais, não Josefa Nabais; 21/05/1775 (m0119-e-01), mãe da noiva Maria André, não Maria Álvares; 29/11/1783 (m0144-d-01), pai do noivo Francisco Lourenço, não António Lourenço.

Estado depois da revisão: **342 confirmadas e 63 pendentes**.
