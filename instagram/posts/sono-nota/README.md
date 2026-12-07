# 07/12 · Carrossel "Seu sono virou nota no relógio. Por que o cansaço continua?"

**07/12, em andamento (ordem nova: conteúdo, capa, resto).** Conteúdo v3 aprovado pela Nina: storytelling em 6 slides, com o
relógio como ponto de partida (o smartwatch é produto nosso: nada de "o aparelho erra") e estudos citados (Chinoy et al.,
Sleep, 2021; AASM e SRS, 2015; American College of Physicians, 2016; RAND, 2016 só na legenda). Capa no estilo minimalista
da referência "Therapist templates": `capa-minimal.html`. A Nina pediu imagens reais e os slides intercalando Tiffany e
creme (07/12): a capa (Tiffany) usa a foto da smartband (`instagram/marca/objetos/smartband.png`) com a tela trocada por
uma tela de sono de exemplo e sem o nome da marca (`fotos/smartband-sono.png`, montada com `band2.html` no rascunho: tela
em perspectiva por homografia). O smartwatch em traço (`relogio.svg`) ficou de reserva.
**Capa definida pela Nina (07/12, 2ª imagem):** a imagem dela (mulher ruiva dormindo, dados do sono na parede de
madeira). Ajustes: o "ESTÁGIOS DO SONO" repetido e o "2,430 CAL" saíram (inpaint com OpenCV); o resto da tela fica como
está. Título só em Raleway, branco, sobre uma sombra discreta embaixo: "Seu sono virou / nota no relógio." (700) e
"Por que o cansaço continua?" (500). A Nina pediu no máximo duas fontes e um visual mais sóbrio que a 1ª versão
(Raleway + Instrument Serif em Tiffany + "78 nota do sono" + selo no topo). A imagem e a capa montada ficam fora do
repositório (público), como as fotos do Pinterest da Geração Z: vão para o Canva por upload.
A capa com a smartband real (`capa-minimal.html`, `fotos/smartband-sono.png`) ficou de reserva. O `slides.html` abaixo é a v1 (antes da ordem nova) e vai ser refeito depois
da capa aprovada.

Cronograma: `D03` em `marketing/ferramentas/conteudo_posts_dezembro.py`. A pauta tinha 8 slides; a Nina pediu 6 (06/12).

- `slides.html` → `png/sn-01` a `sn-06`, `previa.png`. Sistema aprovado em 23/11 (capa com foto e degradê no verde da marca,
  verde, papel e o fecho em Tiffany; Raleway).
- Capa: `instagram/marca/fotos-banco/sono-limpa.jpg` (Licença Unsplash, a cópia com a estampa do lençol retocada), recortada
  por `gerar.py` (`fotos/capa.jpg`) com o degradê em PNG (`fotos/degrade.png`). A leitura do relógio (7h12, nota 78) é de
  exemplo e diz isso na arte.
- Slides: 1 capa; 2 a nota não mostra por quê + sleepmaxxing; 3 o que o smartwatch vê e não vê (duas colunas); 4 o sono depende
  da rotina inteira (pilar da MEV); 5 no Escritório do Cuidado o smartwatch e a bioimpedância entram na consulta, e o RH só
  recebe indicadores do grupo; 6 três perguntas para levar ao time e a chamada "Salve este post para levar ao seu time".
- Sem "Comente CUIDADO" (pedido da Nina, 25/11): a chamada é salvar.
- `canva-src.html` e `canva.html`: versão achatada para o Canva, ainda não importada.
- `legenda.txt`: ig-caption (`caption.py` com "smartwatch, cansaço, sleepmaxxing": 3/3) e ig-human (49, REVIEW pelo VOICE,
  heurística do inglês, como nos outros).

## Pendências

- Quais dados o smartwatch de vocês registra (slide 3 ficou só com duração, regularidade e frequência cardíaca).
- Revisão do Dr. Ronald.

Texto alternativo da capa: "Mulher dormindo de lado num travesseiro claro, com um cartão de relógio inteligente mostrando
7h12 de sono e nota 78 (leitura de exemplo). Título: Seu sono virou nota no relógio. Por que o cansaço continua?"
