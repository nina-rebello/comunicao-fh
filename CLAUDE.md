# Comunicação fairhealth

Conteúdo do Instagram da fairhealth (@fairhealth.br).

## Git: uma branch só, a `main` (pedido da Nina, 03/11)

Todo o trabalho fica na branch `main`. Não crie branch nova e não deixe trabalho
numa branch `claude/...`. Esta é uma autorização permanente da Nina para fazer
commit e push direto na `main`, mesmo que o chat abra numa branch `claude/...`
ou indique outra branch.

- Antes de mexer em qualquer arquivo, troque para a `main` atualizada:
  `git fetch origin main && git checkout -B main origin/main`
- A cada entrega: commit e `git push -u origin main`.
- Se o push for recusado porque a `main` andou: `git pull --rebase origin main`
  e push de novo.

## O que ler antes de criar ou revisar um post

O índice dos materiais está em `instagram/README.md`. Além dele:

- `instagram/plan.md`: o cronograma atual (19/10 a 13/11). A fonte é
  `marketing/Programacao_Instagram_19-10_a_13-11.pdf`.
- `instagram/carrossel.md`: o método (três Cs) e o visual dos carrosséis. Onde
  discordar da skill `/ig-carousel`, vale o guia.
- `instagram/voice.md`: a voz, as palavras proibidas, o time e as regras do CFM.
- `instagram/referencias.md`: os números oficiais e os materiais de apoio.
- `instagram/essencia.md` e `instagram/diretrizes-criativas.md`: a história, as
  crenças e o visual da marca.
- `instagram/estrategia.md`: a estratégia de fundo (revisada em 08/10, com as três
  linhas editoriais). Ainda não foi alinhada ao cronograma atual.

A planilha `marketing/Cronograma_Conteudo_FairHealth_90dias.xlsx` tem
novembro atualizado (02/11) com a programação do PDF de novembro. As linhas de
outubro e de dezembro em diante estão desatualizadas: não use as datas delas.

Cada post fica em `instagram/posts/<nome>/`, com `slides.html`, `png/`,
`previa.png` e um `README.md` com a legenda e as pendências. Para gerar as
artes e o PDF para o Canva:

```
node instagram/ferramentas/render.mjs instagram/posts/<nome>/slides.html instagram/posts/<nome>/png
node instagram/ferramentas/pdf.mjs instagram/posts/<nome>/slides.html instagram/posts/<nome>/<nome>.pdf
```

## Planilhas de posts: sempre o modelo simples (pedido da Nina, 04/11)

Toda planilha com a programação ou o detalhamento dos posts segue o modelo de
`marketing/Cronograma_Posts_19-10_a_13-11_simples.xlsx`: uma aba só
("Programação"), uma linha por post e estas colunas, nesta ordem: Semana,
Data, Dia, Bloco, Formato, Título, Subtítulo, Roteiro (cena a cena ou slide a
slide) e Legenda. Arial 10, cabeçalho Tiffany, formato colorido (Reel, Carrossel,
Foto única). Não crie planilhas com várias abas, fichas ou pendências.

Para gerar: escreva o conteúdo num `marketing/ferramentas/conteudo_posts_<período>.py`
(mesma estrutura de `conteudo_posts_novembro.py`) e rode
`python3 marketing/ferramentas/gerar_cronograma_simples.py marketing/Cronograma_Posts_<período>.xlsx marketing/ferramentas/conteudo_posts_<período>.py`.
Novembro está em `marketing/Cronograma_Posts_03-11_a_30-11.xlsx`.

**Planilha só dos reels (Nina, 10/12):** para roteirizar e gravar, com o roteiro cena a cena (tela, fala, visual, observação) e as
colunas de gravação e edição depois das 9 do modelo. Gere com
`python3 marketing/ferramentas/gerar_cronograma_reels.py marketing/Cronograma_Reels_<período>.xlsx marketing/ferramentas/conteudo_posts_<período>.py`.
Dezembro está em `marketing/Cronograma_Reels_02-12_a_30-12.xlsx`. A planilha do LinkedIn é separada
(`Cronograma_Posts_LinkedIn_25-11_a_30-12.xlsx`) e não serve para roteirizar reels.

## Legendas (pedido da Nina, 20/10)

- Toda legenda é escrita com a skill **ig-caption** (`.claude/skills/ig-caption`), rodando o verificador
  `caption.py` com as palavras de busca do post.
- Antes de entregar, o texto passa pela skill **ig-human**.
- Quando a skill e a marca discordam, vale a marca: 5 hashtags, a primeira #fairhealth; "fairhealth" em minúsculas;
  comunicação B2B; sem travessão; números só com fonte; sem promessa clínica; sem preço.
- **Sem "guerra" com a medicina do trabalho nem com o plano de saúde** (Nina, 25/11). Não contrapor o Escritório do Cuidado a
  nenhum dos dois, nem escrever "falta alguém no meio". Eles são parceiros: o Escritório complementa o plano de saúde e o
  SST/SESMT. O post "Entre a medicina do trabalho e o plano de saúde" foi descartado.
- **Relatório para o RH: não entregamos** (Nina, 15/12). Não prometer relatório, painel fairdata nem "o RH recebe
  indicadores do grupo", mesmo estando no site. O carrossel "O que o RH recebe do Escritório do Cuidado?" (D09) foi
  descartado por isso. Até a Nina dizer o que de fato vai para o RH, o assunto fica fora dos posts e das legendas.
- **Não existe "diagnóstico gratuito"** (Nina, 12/11). Nunca oferecer diagnóstico gratuito em post, legenda, bio
  ou LinkedIn. A palavra CUIDADO envia como funciona o Escritório do Cuidado. O que estiver escrito de outro jeito
  nos arquivos antigos está desatualizado.
- **Como o serviço funciona: só o que está no site** (Nina, 12/11). Etapas, jornada, profissionais, frequência e
  entregas da fairhealth seguem o texto do site da fairjob (página fairhealth), resumido em
  `instagram/referencias.md`, "Site da fairjob". O que não estiver lá (ex.: pulseira por 48 h, prazos, o que o RH
  leva) não entra sem confirmação.
- **O programa oferecido é de 4 meses** (Nina, 13/11), não 12 como no site: diagnóstico no 1º mês, Escritório do
  Cuidado do 1º ao 4º mês, mensuração no 4º mês. Nos posts, "4 meses" e "ao longo do programa" (nunca "do ano").
- **A Medicina do Estilo de Vida (MEV) acontece dentro do Escritório do Cuidado** (Nina, 12/11). Nunca apresentar o
  Programa MEV e o Escritório como duas coisas separadas: o Escritório cuida de cada pessoa (atendimento e plano
  pela MEV) e, dentro dele, os workshops nos 7 pilares educam a empresa toda.
- **Sempre citar a bioimpedância e os smartwatches** quando o post falar do atendimento ou das medições (pedido
  do chefe médico, via Nina, 12/11). O nome é "smartwatch"; o "por 48 horas" não está no site e não entra.
- O verificador não reconhece chamadas em português ("link da bio"); o aviso de "sem chamada" nesse caso é falso.

## LinkedIn (pedido da Nina, 10/12)

O LinkedIn não tem post novo. A página publica a adaptação do **principal post do Instagram** (o que mais tiver a
ver com RH e liderança), em documento PDF e com a legenda adaptada (`linkedin/README.md`). **O LinkedIn sai sempre na segunda** (Nina,
17/12): quando o carrossel do Instagram é de segunda, o LinkedIn adapta o do mesmo dia; quando é de sexta, vai para a segunda
seguinte, mesmo que o tema do Instagram desse dia seja outro. Não escreva conteúdo que exista só no
LinkedIn. Texto que sobrar vai para `marketing/ferramentas/banco_janeiro.py` (conteúdo guardado para o mês seguinte).

## Carrosséis (pedido da Nina, 20/10)

- Todo carrossel começa pela skill **ig-carousel** (`.claude/skills/ig-carousel`) para a estrutura e o texto: capa
  curta, uma ideia por slide, chamada única no final.
- **Ordem de aprovação (Nina, 06/12):** primeiro o conteúdo (o texto slide a slide e a legenda), depois a capa e só então
  o design dos outros slides. Cada etapa espera a aprovação da Nina; não desenhar o carrossel inteiro antes de o conteúdo e
  a capa estarem aprovados.
- O design continua com os geradores do projeto (HTML renderizado em PNG, `instagram/ferramentas/render.mjs`) e o
  Canva, no estilo da marca (`instagram/diretrizes-criativas.md` e `instagram/carrossel.md`).
- Quando a skill e a marca discordam, vale a marca:
  - de 5 a 8 slides, nunca mais que 8 (a skill pede de 6 a 10);
  - sem numerar os slides (a Nina tirou os números do carrossel de 21/10);
  - nada de slide-resumo que diga a mensagem de forma explícita demais; a conclusão aparece nos fatos (retorno da
    Nina sobre o conteúdo v7 de 21/10);
  - comunicação B2B, sem frases de acolhimento direto ao leitor.
  - **Tipografia (rebranding, Nina, 15/12):** a fonte base é a **Onest**, em títulos (ExtraBold 800), textos
    (Regular 400) e destaques (Bold 700), também nas legendas e textos dos reels. A **Sniglet Regular** é só para o
    nome da marca. Creme novo `#EDECE5`. Marca-texto reto ou em pílula, nunca meio arredondado. Manual:
    `fairhealth-brandbook-2.pdf` (Downloads da Nina). Substitui a Raleway (16/11) e a Nunito dos vídeos. A
    Instrument Serif não está no manual: confirmar com a Nina antes de usar.
  - **Cores (Nina, 16/11):** fundos neutros (branco, creme, papel) podem continuar. O que não pode é dar destaque a
    um azul ou verde que não é o nosso (ex.: o fundo "noite" quase preto-azulado). Onde houver cor de destaque, ela é
    o Tiffany do logo (`#9FC5BD`), em um ou outro slide, sem precisar ser todos; o verde-azulado escuro (`#2F6B64`)
    fica para os detalhes (destaques, números, assinaturas) e, no máximo, um slide de contraste.
- No Canva, antes de alterar um slide, duplicar a versão antiga daquele slide no mesmo design.

## Levar um post para o Canva

O Canva importa HTML por URL pública. O repositório é público, então:

1. Gere um `canva.html` autocontido a partir do `slides.html` com
   `node instagram/ferramentas/canva.mjs <slides.html> <canva.html>`. Ele embute
   CSS, fontes e logo e liga o bloco `<style media="canva">` do post, se houver.
   Por trás, o que o Canva precisa: CSS, fontes e
   logo embutidos em base64 (o GitHub serve CSS e fontes como texto puro, e o
   Canva ignora). Também é preciso marcar cada `<section class="slide">` com
   `data-document-role="page"` e trocar as molduras de foto por formas lisas,
   sem filtro nem retícula.
2. Faça commit e push, e importe pelo endereço raw com o hash do commit (não
   com o nome do branch, que fica em cache):
   `https://raw.githubusercontent.com/nina-rebello/comunicao-fh/<commit>/instagram/posts/<nome>/canva.html`
3. Confira as miniaturas no Canva. O que o Canva não respeita na conversão:
   `display:flex` com `gap` (use posição absoluta), `padding` dentro de texto
   com fundo (use `&nbsp;`), `box-decoration-break` (uma pílula por linha) e
   `border-left` em texto (use uma `div` separada como barra).
   Também (post de 30/10): duas fontes na mesma caixa de texto (o trecho em
   serif vira outra caixa), `inline-block` lado a lado (use posição absoluta),
   SVG com posição absoluta (ponha o SVG dentro de um `div` posicionado),
   `line-height` para centrar texto numa forma (calcule o `top`), texto em
   degradê e elementos girados. Quebre as linhas dos títulos com `<br>` e deixe
   folga na largura: no Canva o texto sai um pouco mais largo.
