# 07/12 · Carrossel "Seu sono virou nota no relógio. Por que o cansaço continua?"

**Remarcado para sexta, 18/12 (Nina, 14/12):** não saiu em 07/12. Falta a revisão final da Nina no Canva (`DAHdEJnbKoA`).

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
A capa com a smartband real (`capa-minimal.html`) ficou de reserva.

**Slides 2 a 6, v3 (07/12, prévia para aprovação):** a Nina pediu para manter o padrão dos posts passados. O `slides.html`
segue o carrossel de 18/11 (`nr01-afastamentos`): @fairhealth.br no alto, rótulos em caixa-alta, títulos em Raleway 800 no
verde-escuro, marca-texto com textura nas frases-chave (Tiffany no creme, branco no Tiffany), cartões claros com sombra,
etiquetas, seta à mão, fundos com granulado (copiados de 18/11) intercalando creme e Tiffany, a foto da sala no alto do
slide 6 e o selo da marca no fim. Imagens reais: a smartband com a tela do sono (`fotos/smartband-sono.png`, 8h12 e nota 86,
como a capa) e a sala do Escritório do Cuidado (`fotos/sn-06-foto.jpg`, de `instagram/marca/espaco/`). Só Raleway.
`gerar.py` refaz fundos, foto, degradês em PNG e marca-textos. A v2 minimalista (sem textura) fica no histórico do git.

**Slide 3 reescrito (07/12):** a fairhealth não faz nem pede polissonografia (Nina), e o estudo citado (Chinoy et al.,
Sleep, 2021) mostra que os aparelhos acertam bem o sono (sensibilidade de 0,93 ou mais) e menos a vigília (especificidade
de 0,18 a 0,54); a maioria foi igual ou melhor que a actigrafia. Texto novo: "Num estudo com sete modelos, a maioria dos
aparelhos de pulso reconheceu o sono tão bem quanto o equipamento usado em pesquisas. Noite após noite, o padrão aparece."
A legenda mudou no mesmo trecho.

No `slides.html`, o slide 1 tem um quadro no lugar da imagem da Nina (fora do repositório); a prévia enviada à Nina usou a
capa real. `legenda.txt`: ig-caption 3/3 com "smartwatch, cansaço, sleepmaxxing"; ig-human 55, REVIEW pelo VOICE
(heurística do inglês). Cronograma: `D03` em `marketing/ferramentas/conteudo_posts_dezembro.py`.

- Slides: 1 capa; 2 a nota não mostra por quê e o sleepmaxxing (cartão); 3 o relógio é um bom ponto de partida (smartband;
  Chinoy et al., 2021); 4 o número sozinho não mostra a causa (etiquetas: horário, luz, cafeína, estresse, dor, turno, a
  cabeça que não desliga); 5 a resposta está na rotina e no cuidado (cartões 7h, AASM e SRS, 2015, e 1º, terapia
  cognitivo-comportamental para a insônia crônica, ACP, 2016); 6 no Escritório do Cuidado (foto), smartwatch,
  bioimpedância, quem cuida, o RH só com indicadores do grupo, a chamada "Salve este post para levar ao seu time" e o selo.
- Sem "Comente CUIDADO" (pedido da Nina, 25/11): a chamada é salvar.
- **Capa no tom Tiffany (07/12, aprovada):** a imagem da Nina passou por uma correção de cor (no rascunho, fora do
  repositório): só os tons frios (parede, edredom, travesseiro, barras da tela) vão para a paleta da marca pela luminância
  (#1F3A36, #2F6B64, #6FA79E, #9FC5BD, #E4F2EF, com 60% da cor), a pele e o cabelo ficam, e a foto clareia (gama 0,62).
  A sombra do título passou para o verde-escuro #1F3A36 (`fotos/sombra-capa.png`).
- **Canva (07/12):** `canva-src.html` (achatado com `instagram/ferramentas/achatar.mjs` e `canva-vagas.json`) e
  `canva.html` (autocontido). As sombras dos cartões e a seta viraram PNG (`gerar.py`), os rótulos estão em caixa-alta no
  próprio texto e o fundo de cada slide vai como imagem no fundo. O slide 1 vai com um quadro liso
  (`fotos-canva/vaga-sn-01.png`); a imagem da capa sobe para o Canva por upload privado e entra no lugar dele.
  Para regerar: `python3 instagram/posts/sono-nota/gerar.py`, `render.mjs` e depois
  `python3 instagram/posts/sono-nota/gerar.py canva` (cópias leves em `fotos-canva/`, achatar e `canva.mjs`; o
  `canva.html` fica com 2,5 MB, abaixo do limite de 10 MB do Canva).
- **No Canva (07/12):** design "07/12 · Seu sono virou nota no relógio (carrossel)", id `DAHdEJnbKoA`,
  importado do commit `9022daa`: https://www.canva.com/d/QZfwPMZZ9KfilsB (edição). A capa no tom Tiffany entrou por
  upload privado no lugar do quadro da página 1. As 6 miniaturas conferidas: marcações, chips, cartões com sombra, seta e
  selo vieram certos.

## Pendências

- Revisão do Dr. Ronald (o post cita estudos médicos).
- Quais dados o smartwatch de vocês registra.
- Direitos da imagem da capa (da Nina).

Texto alternativo da capa: "Mulher dormindo de lado sob um edredom claro; na parede, dados do sono: 8h12m, estágios do sono
e recuperação 86. Título: Seu sono virou nota no relógio. Por que o cansaço continua?"
