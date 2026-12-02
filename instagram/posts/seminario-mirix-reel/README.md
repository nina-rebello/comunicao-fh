# 02/12 · Reel "A felicidade no trabalho pode ser medida" (podcast, corte 1)

**01/12:** não saiu em 30/11. O "Dezembro chegou" foi publicado em 30/11 e este reel sai na quarta, 02/12 (Nina, 01/12).
Cronograma: `S01` em `marketing/ferramentas/conteudo_posts_dezembro.py`.

**23/11:** sai na segunda, 30/11, no lugar do carrossel sobre pedido de demissão (guardado). O reel "Dezembro chegou" volta
para quarta, 02/12. 
Os reels de dezembro intercalam os cortes do podcast (este vídeo do Seminário Internacional Mirix) e os vídeos da Dra. Marília
(decisão da Nina, 23/11): 30/11 "Dezembro chegou" (publicado), 02/12 podcast 1, 09/12 Marília, 16/12 podcast 2 (`P02`), 23/12 Marília,
30/12 podcast 3 (`P03`).

Roteiro cena a cena e os minutos dos cortes
conferidos em 23/11. A edição é feita na sessão local (Mac da Nina), com `/editar`: os cortes brutos estão em
`Calude Editing/Vídeos Brutos/Seminario_Mirix_cortes_brutos` (prefixo `S01_`), que a sessão na nuvem não alcança.

- `legenda.txt`: a do cronograma, conferida em 23/11 com ig-caption (`caption.py` com "felicidade no trabalho, Seminário
  Internacional Mirix, indicadores": 3/3 termos; o aviso de "sem chamada" é o falso positivo de "Mande") e ig-human
  (`detect.py` 56,8, REVIEW pelo VOICE, como nos outros posts).

## Edição (01/12)

- Montagem de 6 trechos (34,8 s de fala + 2,8 s de fechamento), editada com `/editar` no Mac: projeto
  `Calude Editing/_CLAUDE/S01_mirix/` (montagem em `montagem/montar.sh`), prévia em `Vídeos Prontos/S01_mirix/v01/`.
- Fora da montagem: "total e falava," no começo do trecho a e "Com o gestor, com a marca, é exatamente isso." no trecho e.
- Tela com o logo MIRIX atrás do Dr. Ronald: desfocada (máscara de pessoa do macOS), ele fica nítido. O "MIRIX" no
  microfone do Fernando fica (Nina, 01/12).
- Na tela: "Dr. Ronald Maia Filho · CRM 87401" (só CRM, sem estado; Nina, 01/12). Áudio original, sem tratamento.

## v02 (01/12, Nina)

- Sem animações ("muito poluído"): só a legenda e os nomes, com o CRM do Dr. Ronald. Sem desfoque: a marca Mirix
  pode aparecer. Tirada a repetição de "estratégia que" (o Dr. Ronald repete a palavra depois de uma pausa).
- Prévia em `Vídeos Prontos/S01_mirix/v02/` (33,4 s). A v01 (com animações e desfoque) fica em `motion/versoes/` e
  `montagem/versoes/`.
- Legenda nova: a fairhealth no seminário e um dos temas (felicidade no trabalho medida), em vez dos trechos picados.
  caption.py: 3/3 termos, primeira linha com 116 caracteres; o aviso de "sem chamada" é o falso positivo de "Mande".
  ig-human 55,8 (REVIEW pelo VOICE, como nos outros posts em português).

## v03 (01/12, Nina)

- "Todas as falas estão cortadas": remontado direto do vídeo inteiro do seminário, não mais dos trechinhos de 1 a 8 s.
  Cada fala vai do começo ao fim do raciocínio (1min38):
  Fernando 23:30–24:02 (engenharia, Deming, "não se melhora aquilo que não se mede", "é tudo humano com humano");
  Fernando 26:36–26:59 ("pessoa com opinião" até "E onde eu entro nisso?");
  Dr. Ronald 20:58–21:30 ("o que importa para você" até "decisão compartilhada", antes da vinheta da Mirix);
  Fernando 10:14–10:28 (pertencimento, "Não é eu contra você. É nós juntos.").
  Saíram "Às vezes uma conversa resolve" (fora de contexto) e os cortes no meio das frases.
- Nomes com a apresentação do seminário: "Fernando Brancaccio · Especialista em neurociência e métricas de bem-estar"
  e "Dr. Ronald Maia Filho · Médico · CRM 87401". A apresentadora diz "médico pediatra", mas anunciar especialidade
  pede o RQE (CFM); sem o RQE, fica "Médico".
- Imagem: uma geração a menos de compressão (sai do vídeo original), redução leve de ruído e nitidez (hqdn3d + cas).
  O limite é o vídeo do YouTube (1080p a 1,7 Mbps), recortado em 9:16.

## v04 (01/12, Nina): o Reel 1, sobre cuidado

- A v03 era sobre métrica, assunto da fairdata. O corte 1 passa a ser o Reel 1 de 23/11 ("O que importa para você"),
  refeito do vídeo original com a fala corrida: Dr. Ronald 02:42–03:34 (o nome da doença, o pai médico de família,
  "Às vezes uma conversa resolve") e 20:58–21:30 (a pergunta "o que importa para você?" até "decisão compartilhada").
  1min22, só o Dr. Ronald, nome com "Médico · CRM 87401" no começo. Na legenda, escondidos o "desnecessários"
  repetido e um "argumentar" que a transcrição inventou.
- Legenda do post nova, sobre cuidado centrado na pessoa (caption.py: 3/3 termos, primeira linha com 104
  caracteres; ig-human 52,3, REVIEW pelo VOICE). Título no cronograma: "O que importa para você".
- A v03 (métrica, com o Fernando) fica guardada em `montagem/versoes/montar_v03.sh` e pode virar post da fairdata.

## v05 (01/12, Nina: "corte esses aah")

- Cortadas as hesitações do Dr. Ronald: "ahn" depois de "me formei", "que o... ééé... que" antes de "você
  encontrava", "ah" antes de "profissionais", o "Eu..." que fica no ar antes do "Desumaniza, né?", o "né" depois de
  "formação", o "desnecessários" repetido e o "Eee" arrastado no começo do segundo trecho e antes de "Hoje em dia,
  não". 1min12. Cada emenda tem 20 ms de fade no áudio só para não estalar; o volume e o som não mudam.
- São cortes no meio do mesmo plano (jump cut): a imagem dá um pequeno salto em cada um.

## v06 (01/12, Nina): capa e fechamento

- Capa como na v01, com o título "O que importa para você?" e a pílula Tiffany em "importa" (pulso em 0,9 s). A
  legenda palavra a palavra começa quando a capa sai (2,3 s).
- Nome "Dr. Ronald Maia Filho · Médico · CRM 87401" logo depois da capa.
- Fechamento como na v01: o Tiffany abre em círculo, logo, "Mande para quem cuida de gente na sua empresa",
  @FAIRHEALTH.BR e "Trechos: BH Ao Vivo · Seminário Internacional Mirix". Para caber, o vídeo ganhou 2,8 s de quadro
  parado e silêncio no fim (1min15).

## v07 (02/12, Nina): título mais informativo

- Capa: "A pergunta / que muda / o cuidado", em três linhas, com a pílula Tiffany em "muda". Diz o assunto e deixa a
  curiosidade que a fala do Dr. Ronald responde ("o que importa para você?"). Título no cronograma atualizado.
- O resto é igual à v06 (legendas, nome, fechamento, áudio original).

## Pendências

- Resolvidas em 01/12 (Nina): autorização de BH Ao Vivo e da Mirix e ok de Fernando e Dr. Ronald ("já temos
  autorização"); CRM do Dr. Ronald: 87401.
- Fora do reel: burnout de 2012 (08:34–09:02), índice 73,9 (13:13–13:58), telas e vinhetas da Mirix.

## Entrega (02/12)

- Aprovada a v07. Final em `Vídeos Prontos/S01_mirix/final_v07/` (2251 frames, 1080x1920, 30 fps, áudio original,
  -23,6 LUFS medido e não ajustado), com a legenda.txt. Sem câmera e sem efeitos sonoros.
