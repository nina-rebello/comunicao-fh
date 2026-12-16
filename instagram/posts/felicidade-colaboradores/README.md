# O que influencia a felicidade dos seus colaboradores? (D07)

Instagram, sexta 18/12, carrossel de 6 slides. O texto e a legenda estão em
`marketing/ferramentas/conteudo_posts_dezembro.py` (id D07).

## Status

- Texto v5 aprovado pela Nina em 14/12 (só os fatores em que a fairhealth atua, com estudo e fonte). As versões
  anteriores (v2 de 10/12, v3 e v4 de 14/12) estão no histórico do git.
- Capa A aprovada em 10/12 (`sorriso2.jpg`, foto inteira no fundo, "felicidade" grifada no Tiffany).
- Slides 2 a 6 redesenhados com o texto v5 em 14/12, em várias rodadas com a Nina: 2 e 6 ficaram como na v5; o 3
  ficou minimalista; o 4 e o 5 voltaram à versão com cartões, pictograma e foto inteira, um pouco mais delicados, conferidos
  com o design system. Na v5f (14/12) o 3 segue o padrão do 4 (a Nina achou muito diferente) e o 5 tem fundo Tiffany
  para intercalar com o 2. Em aprovação (`slides.html`, `png/`, `previa.png`). Legenda v5
  conferida com o caption.py (só o aviso falso de "sem chamada") e o humanize.py (só o aviso das 5 hashtags).

## 16/12: capa nova e slide 6 sem a frase do RH

- **Capa:** a Nina trocou a foto pela do grupo (quatro colegas em volta de um notebook, a moça de listras no centro). É uma
  prévia do Stocksy (foto 4485998, Studio Firma), com marca-d'água na lateral esquerda e só 736 px de largura: **para postar,
  comprar a licença no Stocksy e trocar pelo arquivo limpo** (mesmo enquadramento: `object-fit:cover`, `object-position:50% 100%`).
  A foto fica fora do repositório; o `slides.html` segue com a foto do banco.
- **Slide 6 e legenda:** saiu "O RH recebe só indicadores do grupo, anonimizados." (regra de 15/12, CLAUDE.md). No slide, o fio
  e a chamada subiram 60 px. O `canva.html` e o `canva-src.html` são da versão de 14/12 e ainda têm a frase: não importar.
- Entrega para postar: slides 2 a 5 exportados do Figma (versão da Nina), 1 e 6 daqui; fora do repositório.

## Opções de capa

| Opção | Foto (banco Unsplash, `fotos-banco/`) |
| --- | --- |
| A | `sorriso2.jpg`: colaboradora sorrindo na cadeira do escritório. Sugerida. |
| B | `maos-time.jpg`: mãos do time juntas sobre a mesa, sem rosto. |
| C | `sorriso1.jpg`: colaboradora sorrindo no escritório. |

As fotos são ilustrativas: nunca apresentar como time, cliente ou colaborador atendido.

## Design dos slides (v5, 14/12)

Texto v5 aprovado pela Nina em 14/12: da pesquisa sobre o que influencia a felicidade (Mapa da Felicidade Real do
Brasil 2026, Harvard, APA; ver `instagram/referencias.md`) ficaram só os fatores em que a fairhealth atua, cada um
ligado a quem cuida no Escritório do Cuidado.

| Slide | Como é (v5f) |
| --- | --- |
| 1 | Capa A (aprovada em 10/12): foto inteira no fundo, degradê verde embaixo, título branco com "felicidade" grifada. |
| 2 | Fundo Tiffany, só texto (como na v5): "clima de festa." grifado em verde-profundo, fio e "É o que sustenta a rotina: ter com quem contar, a cabeça leve, o sono e a energia. Coisas que a empresa pode enxergar e cuidar." |
| 3 | No padrão do 4: "Ter com / quem contar" com o grifo e duas pessoas no canto, a frase do estudo de Harvard como contexto, um cartão de dado branco com 12,8% e a GradeDePontos (12 em Tiffany, o 13º com 80%), tags "No Escritório do Cuidado". A ordem do texto v5 inverteu: Harvard antes, o dado depois. |
| 4 | Pictograma em degradê pequeno no canto, "89% se dizem felizes. Mesmo assim:" e dois cartões de dado brancos (33% ansiedade, 29% estresse); tags psicólogo, médico, saúde mental (um dos 7 pilares da MEV). |
| 5 | Fundo Tiffany (intercala com o 2): foto `sono-limpa.jpg` inteira no alto com degradê para o Tiffany, "Sono" grifado em verde-profundo, o dado da APA e as tags em contorno (médico, Medicina do Estilo de Vida, smartwatch, bioimpedância). |
| 6 | Como na v5: "Cada um desses pontos tem quem cuide, dentro da empresa." com o grifo, o texto do Escritório do Cuidado (equipe, MEV, bioimpedância e smartwatch, 4 meses), (a frase do RH saiu em 16/12) e a chamada com o logo. |
## Canva (14/12)

- Gerado com `python3 instagram/posts/felicidade-colaboradores/canva.py` (fotos recortadas, degradês e sombras em
  `canva/`; `canva-src.html` achatado; `canva.html` autocontido, 590 KB). Tudo editável: textos em caixas de texto;
  pílulas, marca-textos, cartões, fios e os 100 pontos da grade em formas; pictogramas em SVG; fotos trocáveis.
- No Canva: design "18/12 · O que influencia a felicidade dos seus colaboradores (carrossel, v2)", id `DAHdvKpebqA`,
  importado do commit `18015f9`: https://www.canva.com/d/hl91qklEwg9b64o (edição). As 6 páginas em 1080 × 1350.
  A primeira importação (`DAHdvEd1Dt4`, sem o "v2") tinha o texto das tags encostado no alto e pode ser apagada.
- **Fonte:** o Canva não reconheceu a Onest e pôs outra fonte sem serifa no lugar (o "fairhealth" em Sniglet veio
  certo). No plano gratuito não dá para subir fonte própria. Falta a Nina conferir se a Onest aparece no seletor de
  fontes do Canva dela; os PNGs para postar (`png/`) saem daqui, já com a Onest.

## Figma (14/12)

- A Nina preferiu o Figma ao Canva, porque o Figma tem a Onest. Arquivo "fairhealth · Instagram 18/12 · Felicidade
  dos colaboradores", na conta dela (plano Starter): https://www.figma.com/design/wZOuIPQpPYNliytANfeAHI
  (6 frames de 1080 × 1350, um por slide). Slides 3 e 5 conferidos por captura: Onest, sombra do cartão, grade,
  pictograma, foto, degradê e tags em contorno vieram certos.
- Como foi: o `slides.html` com as fotos recortadas de `canva/` (o `src` antes do `class`), embutido com
  `instagram/ferramentas/canva.mjs` num HTML autocontido, enviado com a ferramenta `html_to_figma` do Figma
  (seletor `section.slide`). No Figma não precisa achatar: sombras, degradês, flex e SVG entram como estão.
- **Versão final da Nina (14/12):** ela editou no Figma, e essa é a versão que vale. Mudanças: foto nova na capa
  (mulher sorrindo, camisa listrada) e no slide 5 (mulher dormindo, cabelo ruivo); no slide 2, fio mais fino; no slide 3,
  sem o cartão branco e sem o pictograma (12,8% e a grade direto no creme). O título "Sono e energia" do slide 5 ficou
  fora do quadro no Figma (camada solta na página): exportando só o quadro, ele some.
- Os PNGs finais foram exportados do Figma (`download_assets`, 1080 × 1350) e ficam fora do repositório, porque a
  origem e a licença das duas fotos novas não estão confirmadas. O `slides.html` e o `png/` daqui seguem com as fotos
  do banco (versão aprovada antes da edição).
- No plano Starter, o Figma limita a 20 leituras por mês (capturas e consultas); criar arquivo e enviar não contam.
