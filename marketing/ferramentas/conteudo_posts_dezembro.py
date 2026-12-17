# 15/12 (Nina): o D09 (o que o RH recebe) foi descartado; o 21/12 fica com o carrossel guardado sobre pedido de demissão (D15).
# Detalhamento dos 12 posts de dezembro de 2026 (02/12 a 30/12; reels sempre na quarta, desde 23/11), usado por gerar_cronograma_simples.py (modelo padrão).
# 14/12 (Nina): o reel do sono (D04) não saiu em 09/12 e entra na quarta, 16/12. Os reels seguintes andam uma quarta: o corte 2 do
# podcast (P02) vai para 23/12, o vídeo "Janeiro está aí" (D10) para 30/12, e o corte 3 (P03) foi para o banco de janeiro. Carrosséis iguais.
# 10/12 (Nina): o carrossel "Cuidado na rotina" (D14) entra em 11/12; o carrossel "O número do dia" (D05) foi para o banco de janeiro
# (marketing/ferramentas/banco_janeiro.py). O LinkedIn de segunda não tem post novo: adapta o principal post do Instagram.
# 23/11 (Nina): os carrosséis e as fotos voltam à versão de antes do Seminário Mirix; só os reels mudam, intercalando o
# podcast (cortes do vídeo do Seminário Internacional Mirix: S01 em 02/12, P02, P03) e os vídeos da Dra. Marília (D04, D10).
# O reel "Dezembro chegou" (D00) foi publicado em 30/11 (está em conteudo_posts_novembro.py).
# Base: as inspirações que a Nina mandou em 18/11 (instagram/inspiracoes-dezembro.md), o ritmo de novembro
# (conteudo_posts_novembro.py), instagram/carrossel-de-tendencia.md (sleepmaxxing guardado para dezembro),
# instagram/voice.md, instagram/referencias.md (site da fairjob, programa de 4 meses) e o CLAUDE.md.
# Regras: "fairhealth" em minúsculas, sem travessão, 5 hashtags começando por #fairhealth, número só com fonte
# (sem fonte conferida, o roteiro sai com {{número + fonte}}), sem promessa clínica, sem preço, sem diagnóstico gratuito,
# comunicação B2B, carrossel de 5 a 8 slides sem numeração, uma chamada só, MEV dentro do Escritório do Cuidado,
# bioimpedância e smartwatch sempre que falar de atendimento ou medição, programa de 4 meses.
import datetime as dt

D = lambda d: dt.date(2026, 12, d)
REEL, CARR, FOTO = 'Reel', 'Carrossel', 'Foto única'
VIS = 'Direção visual'
ESP_REEL = 'Reel 9:16 (1080 × 1920), 30 a 45 s, texto na tela desde o 1º quadro, legendas sempre. Capa 4:5 para a grade.'

POSTS = [
 dict(id='S01', data=D(2), semana=1, bloco='7 · Causas', eixo='Notícias + Institucional', fmt=REEL,
  titulo='A pergunta que muda o cuidado',
  status='Entregue em 02/12 (final_v07: o Reel 1, sobre cuidado, capa "A pergunta que muda o cuidado", 1min15); sai em 02/12', resp='Nina (edição com /editar)',
  fio='Vem de: 30/11, o reel "Dezembro chegou" (publicado). Leva para: 04/12, a foto "Todo mundo precisa de alguém por perto".',
  arquivos='instagram/posts/seminario-mirix-reel/ (legenda.txt, README). Montado direto do vídeo inteiro do seminário (Calude Editing/Vídeos Brutos, YTDown...FELICIDADE...mp4), script em _CLAUDE/S01_mirix/montagem/montar.sh.',
  sub='Corte do Seminário Internacional Mirix com o Dr. Ronald Maia Filho: cuidado centrado na pessoa',
  inspiracao='Cortes do vídeo de 30 min do seminário (YouTube, BH Ao Vivo).',
  cta='Mande este reel para quem cuida de gente na sua empresa',
  fonte='Vídeo do seminário (BH Ao Vivo, YouTube y72CI2hTDpg, 29:54), transcrito palavra por palavra em 23/11. Minutos conferidos no vídeo: "Às vezes uma conversa resolve" em 03:27,9 (Dr. Ronald, conferir ouvindo) e "Não é eu contra você. É nós juntos" em 10:25,1 (Fernando). Cortes brutos em Calude Editing/Vídeos Brutos/Seminario_Mirix_cortes_brutos (prefixo S01_). Matéria de 21/11/2026.',
  validar='Autorizações (BH Ao Vivo, Mirix, Fernando, Dr. Ronald) e CRM 87401: resolvidos em 01/12 (Nina). Não usar: burnout de 2012, índice 73,9.',
  roteiro=[
   ('0 a 43 s', 'Dr. Ronald Maia Filho · Médico · CRM 87401 (na tela, no começo)', 'Dr. Ronald (02:42 a 03:34 do seminário): "Logo que me formei, eu percebi (...) profissionais da saúde chamando o paciente pelo nome da doença. Aquela pneumonia do leito 2 (...) Isso me incomodava." Leandro: "Desumaniza, né?" "Desumaniza. (...) Fui fazer medicina inspirado no meu pai, que era médico de família (...) com a malinha, nas casas das famílias. Você entra no âmago da família (...) Às vezes uma conversa resolve. Ou pelo menos a conversa não pode ser desprezada."', 'Recorte 9:16 no Dr. Ronald (4 s do plano aberto, com o Leandro), só legenda.', ''),
   ('43 a 72 s', '', 'Dr. Ronald (20:58 a 21:30): "Tanto no Escritório do Paciente como no Escritório do Cuidado, nós fazemos uma pergunta, tanto para o paciente como para o colaborador: o que importa para você? Esse é o cerne do cuidado centrado na pessoa. E por muito tempo a gente decidiu pelas pessoas. Hoje em dia, não. Cada vez mais a gente usa uma estratégia que se chama decisão compartilhada."', 'Recorte 9:16 no Dr. Ronald; a tela da Mirix aparece ao fundo. Para antes da vinheta da Mirix (21:30).', 'Tirada a repetição de "estratégia que".'),
   (VIS, 'Reel 9:16, 1min15. Capa "A pergunta que muda o cuidado" (pílula Tiffany em "muda") (v07), nome com o CRM, legenda palavra a palavra e cartão de fechamento Tiffany com a logo, "Mande para quem cuida de gente na sua empresa", @fairhealth.br e o crédito (BH Ao Vivo, Seminário Internacional Mirix). Direto do vídeo original, sem as hesitações ("ahn", "ééé", "né", o "Eu..." no ar e o "desnecessários" repetido) (v05). Áudio original.', '', '', ''),
  ],
  legenda='''A fairhealth esteve no Seminário Internacional Mirix, em BH. Um dos temas: o cuidado centrado na pessoa.

No dia 5 de novembro, o Dr. Ronald Maia Filho (CRM 87401), do nosso time, contou de onde vem esse olhar. Recém-formado, ele via profissionais chamando o paciente pelo nome da doença. O pai, médico de família, tinha ensinado outra coisa: entrar na casa, conhecer a família, conversar.

Esse olhar está no Escritório do Paciente, nos hospitais, e no Escritório do Cuidado, nas empresas. Nos dois, a conversa começa pela mesma pergunta, feita ao paciente e ao colaborador: o que importa para você?

Trechos do vídeo do BH Ao Vivo.

Mande este reel para quem cuida de gente na sua empresa.

#fairhealth #saudecorporativa #cuidadocentradonapessoa #escritoriodocuidado #bemestarnotrabalho''',
  palavras='cuidado centrado na pessoa,Escritório do Cuidado,Seminário Internacional Mirix'),
 dict(id='D02', data=D(4), semana=1, bloco='7 · Causas', eixo='Produto', fmt=FOTO,
  titulo='Todo mundo precisa de alguém por perto',
  sub='Escuta, clareza e um plano possível, dentro da empresa',
  inspiracao='Estética da referência da Arketype (estúdio de interiores): linha de texto pequena no alto, ilustração em traço no meio e texto corrido embaixo (Nina, 04/12). O desenho da referência não entra: a ilustração é nossa.',
  status='Arte para aprovação (04/12)',
  arquivos='instagram/posts/alguem-por-perto/ (slides.html, ilustracao.svg, png/, previa.png, legenda.txt, canva.html, README)',
  cta='Mande esta imagem para quem cuida das pessoas na sua empresa',
  fonte='Sem número. Descrição do Escritório do Cuidado conforme o site da fairjob (referencias.md).',
  validar='Ilustração nossa (sem direitos de terceiros). Nenhum colaborador atendido.',
  roteiro=[
   ('Imagem única 4:5', 'fairhealth · Escritório do Cuidado · @fairhealth.br (linha no alto)\nIlustração: duas pessoas em poltronas, frente a frente, com a mesinha e a planta no meio\nTodo mundo precisa de alguém por perto. No trabalho também.\nAlguém para escutar sem pressa, ajudar a enxergar com clareza o que pesa e montar um plano que caiba na rotina.\nÉ isso que o Escritório do Cuidado leva para dentro da empresa: médico, psicólogo e assistente social, presencial ou remoto, e um plano individual de cuidado com base na Medicina do Estilo de Vida, com bioimpedância e smartwatch para acompanhar a rotina.\nEscuta · Clareza · Plano (linha no rodapé)', '', '', ''),
   (VIS, 'Fundo papel quente (#F7F3EC), traço e texto no verde escuro da marca, poltronas em Tiffany. Só Raleway. Ilustração nossa, em traço, na estética da referência (sem o desenho dela).', '', '', ''),
  ],
  legenda='''Todo mundo precisa de alguém por perto. No trabalho também.

Alguém para escutar sem pressa, ajudar a enxergar com clareza o que pesa e montar um plano que caiba na rotina.

É isso que o Escritório do Cuidado leva para dentro da empresa: médico, psicólogo e assistente social, presencial ou remoto, e um plano individual de cuidado com base na Medicina do Estilo de Vida, com bioimpedância e smartwatch para acompanhar a rotina.

Mande esta imagem para quem cuida das pessoas na sua empresa.

#fairhealth #saudecorporativa #escritoriodocuidado #cuidadocentradonapessoa #gestaodepessoas''',
  palavras='Escritório do Cuidado,Medicina do Estilo de Vida,dentro da empresa'),

 dict(id='D03', data=D(7), semana=2, bloco='8 · Sono e dados', eixo='Cultura + Produto', fmt=CARR,
  titulo='Seu sono virou nota no relógio. Por que o cansaço continua?',
  sub='O relógio é o ponto de partida; a causa aparece no cuidado',
  inspiracao='Capa: imagem da Nina no estilo do post "Responsible.fit" (dados de sono sobrepostos a quem dorme). Slides: referência "Therapist templates" (minimalista, creme e Tiffany). Pauta sleepmaxxing em carrossel-de-tendencia.md.',
  status='Capa aprovada (07/12); carrossel completo (v3) no Canva, design DAHdEJnbKoA, para a revisão final da Nina',
  arquivos='instagram/posts/sono-nota/ (slides.html, png/sn-01 a sn-06, previa.png, legenda.txt, README). A imagem da capa fica fora do repositório.',
  cta='Salve este post para levar ao seu time (sem "Comente CUIDADO", pedido da Nina de 25/11)',
  fonte='Chinoy et al., Sleep, 2021 (sete aparelhos de consumo: sensibilidade para o sono de 0,93 ou mais, a maioria igual ou melhor que a actigrafia; na vigília acertam menos); AASM e Sleep Research Society, 2015 (7 horas ou mais); American College of Physicians, 2016 (terapia cognitivo-comportamental para insônia crônica); RAND, 2016 (só na legenda). Sem dado de cliente.',
  validar='Revisão do Dr. Ronald (o post cita estudos médicos). Quais dados o smartwatch de vocês registra. Direitos da imagem da capa (da Nina).',
  roteiro=[
   ('Slide 1 · capa', 'Seu sono virou nota no relógio.\nPor que o cansaço continua?', '', 'Imagem da Nina (mulher dormindo, dados do sono na parede, sem o "ESTÁGIOS DO SONO" repetido e sem o "2,430 CAL"), sombra embaixo, título só em Raleway branco.', ''),
   ('Slide 2', 'A nota mostra como você dormiu. Não mostra por quê.\nO sleepmaxxing viralizou: suplementos e rotinas de vinte passos atrás da nota perfeita. Muita coisa sem comprovação.', '', 'Creme, só texto.', ''),
   ('Slide 3', 'O relógio é um bom ponto de partida.\nNum estudo com sete modelos, a maioria dos aparelhos de pulso reconheceu o sono tão bem quanto o equipamento usado em pesquisas. Noite após noite, o padrão aparece.\nFonte: Chinoy et al., Sleep, 2021.', '', 'Tiffany, com a foto da smartband e a tela do sono (8h12, nota 86).', 'Sem citar a polissonografia: a fairhealth não faz nem pede o exame (Nina, 07/12). No estudo, os aparelhos acertam bem o sono e menos a vigília.'),
   ('Slide 4', 'Mas o número sozinho não mostra a causa.\nHorário · luz · cafeína · estresse · dor · turno · a cabeça que não desliga\nO dado mostra o padrão. A causa aparece na conversa.', '', 'Creme, lista em duas colunas.', ''),
   ('Slide 5', 'A resposta está na rotina e no cuidado.\n7h: adultos precisam de 7 horas ou mais por noite, com regularidade.\n1º: para a insônia crônica, o primeiro tratamento recomendado é a terapia cognitivo-comportamental.\nFontes: AASM e Sleep Research Society, 2015; American College of Physicians, 2016.', '', 'Tiffany, dois números grandes.', ''),
   ('Slide 6', 'No Escritório do Cuidado, o dado e o cuidado andam juntos.\nO smartwatch acompanha a rotina entre as consultas e a bioimpedância entra no atendimento. A causa define quem cuida: médico, psicólogo ou assistente social. O RH recebe só indicadores do grupo, anonimizados.\nSalve este post para levar ao seu time.', '', 'Creme, foto da sala do Escritório do Cuidado e o logo.', 'Chamada única.'),
   (VIS, '6 slides (Nina, 06/12). Padrão do carrossel de 18/11 (NR-01): @fairhealth.br, rótulos em caixa-alta, marca-texto com textura, cartões claros, fundos com granulado intercalando creme e Tiffany, selo no fim; imagens reais; só Raleway.', '', '', ''),
  ],
  legenda='''Seu sono virou nota no relógio. Por que o cansaço continua?

A nota mostra como você dormiu. Ela não mostra por quê. E o sleepmaxxing virou moda, com suplementos e rotinas de vinte passos atrás da nota perfeita, muita coisa sem comprovação.

O dado do relógio é um bom ponto de partida. Num estudo com sete modelos, a maioria dos aparelhos de pulso reconheceu o sono tão bem quanto o equipamento usado em pesquisas (Sleep, 2021). Noite após noite, o padrão aparece. O que o número sozinho não diz é a causa: horário, luz, cafeína, estresse, dor, turno ou a cabeça que não desliga.

A ciência aponta para a rotina e para o cuidado. Adultos precisam de 7 horas ou mais por noite, com regularidade (AASM e SRS, 2015). Para a insônia crônica, o primeiro tratamento recomendado é a terapia cognitivo-comportamental (American College of Physicians, 2016). Para a empresa, o custo aparece na produtividade: nos Estados Unidos, o sono insuficiente custa até US$ 411 bilhões por ano (RAND, 2016).

No Escritório do Cuidado, o dado e o cuidado andam juntos. O smartwatch acompanha a rotina entre as consultas, a bioimpedância entra no atendimento, e a causa define quem cuida: médico, psicólogo ou assistente social. O RH recebe só indicadores do grupo, anonimizados.

Salve este post para levar ao seu time.

#fairhealth #saudecorporativa #sono #smartwatch #medicinadoestilodevida''',
  palavras='smartwatch,cansaço,sleepmaxxing'),

 dict(id='D04', data=D(16), semana=3, bloco='8 · Sono e dados', eixo='Cultura', fmt=REEL,
  titulo='Acordar toda hora: você dorme, mas não descansa',
  sub='Vídeo da Dra. Marília: por que oito horas na cama nem sempre são oito horas de descanso',
  status='Não saiu em 09/12; remarcado para quarta, 16/12 (Nina, 14/12). Entregue em 14/12 (IMG_2448, final_v04 em Onest, com nome e CRM da Dra. Marília, 1min07), capa "Por que você acorda cansado?"; legenda nova em instagram/posts/sono-acordar-cansado', resp='Dra. Marília (gravação) · Nina (edição com /editar)',
  espec=ESP_REEL + ' Dra. Marília para a câmera, num take; título, legendas e logo pelo fluxo /editar.',
  inspiracao='Post do médico do sono (tipografia grande em duas camadas sobre foto de quem acorda cansado). O gancho foi reescrito, não copiado.',
  cta='Mande este reel para quem cuida do time na sua empresa',
  fonte='Sono reparador como pilar da MEV (Cartilha). A explicação sobre sono interrompido é conteúdo educativo geral e precisa da revisão médica antes de gravar.',
  validar='Revisão do roteiro pelo Dr. Ronald (sono interrompido, sinais de procurar um profissional). A Marília grava: nome e CRM dela na tela (regras do CFM). Data de gravação.',
  roteiro=[
   ('0 a 3 s', 'Acordar toda hora: você dorme, mas não descansa.', 'Acordar toda hora é diferente de dormir pouco: você dorme, mas não descansa.', 'Plano médio, olhar na câmera. Texto em duas camadas: a primeira frase pequena, "NÃO DESCANSA." enorme, em branco.', 'Gancho.'),
   ('3 a 12 s', 'Oito horas na cama não são oito horas de descanso.', 'Dá para passar oito horas na cama e acordar cansado. Quando o sono é interrompido várias vezes, ele deixa de ser contínuo, e o corpo descansa menos.', 'Plano mais fechado.', 'Validar a frase com o médico.'),
   ('12 a 22 s', 'Horário · luz · cafeína · estresse · dor · turno', 'O que interrompe a noite varia: horário, luz, cafeína, estresse, dor, turno de trabalho. Sono reparador é um dos sete pilares da Medicina do Estilo de Vida, e é por aí que o cuidado começa.', 'As seis palavras entram uma a uma na tela, em Tiffany.', ''),
   ('22 a 32 s', 'Escritório do Cuidado: o profissional olha a causa. O smartwatch mostra a rotina.', 'No Escritório do Cuidado, o médico e o psicólogo olham a causa com a pessoa. E o smartwatch mostra como foi a rotina entre uma consulta e outra, para a conversa partir de fatos.', 'Corte para o motion do relógio (sem dados reais).', ''),
   ('32 a 38 s', 'Cansaço constante pede um profissional de saúde.', 'Se o cansaço é constante, procure um profissional de saúde. E, se você cuida de um time, mande este reel para quem precisa ouvir isso.', 'Volta ao plano médio. Logo no fim.', 'Chamada única.'),
   (VIS, 'Reel 9:16, 35 a 40 s, para a câmera, legendas sempre. Cena em tons neutros e quentes (cabeceira, luz de abajur) ou o consultório do Escritório. Tipografia grande em Raleway 800 como no post de referência; fundo de destaque só Tiffany ou neutro. Capa 4:5 com a frase do gancho.', '', '', ''),
  ],
  legenda='''Acordar toda hora é diferente de dormir pouco. Mande este reel para quem cuida do time na sua empresa.

Dormir oito horas e acordar cansado acontece, e o motivo costuma estar na noite picada: o sono interrompido várias vezes descansa menos do que o contínuo.

Horário, luz, cafeína, estresse, dor e turno entram na conta. O sono reparador é um dos sete pilares da Medicina do Estilo de Vida e um bom ponto de partida para o cuidado.

No Escritório do Cuidado, o médico e o psicólogo olham a causa com a pessoa, e o smartwatch ajuda a ver como foi a rotina entre uma consulta e outra.

Se o cansaço é constante, vale procurar um profissional de saúde.

#fairhealth #saudecorporativa #sonoreparador #medicinadoestilodevida #gestaodepessoas''',
  palavras='sono reparador,acordar cansado,sono interrompido'),

 dict(id='D14', data=D(11), semana=2, bloco='8 · Cuidado na rotina', eixo='Produto', fmt=CARR,
  titulo='Como o cuidado entra na rotina sem atrapalhar o trabalho',
  sub='O atendimento dentro da empresa: a escuta, o plano individual, o acompanhamento e o programa de 4 meses',
  status='Carrossel pronto (v3, 10/12) para aprovação; entra no dia 11/12 (Nina, 10/12). A versão do LinkedIn sai na segunda, 14/12',
  resp='Nina (fotos e aprovação)', espec='Carrossel 4:5 (1080 × 1350), 6 slides; o mesmo arquivo vira o documento PDF do LinkedIn.',
  inspiracao='Versão Instagram do texto do LinkedIn de 09/12 (L07), condensada em 6 slides. Substitui o carrossel "O número do dia não conta a história toda", que foi para o banco de janeiro.',
  cta='Mande este post para quem cuida do time na sua empresa',
  fonte='Site da fairjob (jornada, plantões, presença semanal ou quinzenal) e programa de 4 meses (Nina, 13/11). Prova: relatório do Escritório do Cuidado de uma indústria química atendida, 01/01 a 23/11/2026: 96,1% de retorno (49 de 51 pessoas atendidas).',
  validar='Aprovação da Nina; fotos escolhidas por ela (fora do repositório). Dados de cliente liberados pelos sócios. Detalhes em instagram/posts/cuidado-na-rotina/README.md.',
  arquivos='instagram/posts/cuidado-na-rotina/ (slides.html, png/, previa.png)',
  roteiro=[
   ('Slide 1 · capa', 'Como o cuidado entra na rotina sem atrapalhar o trabalho.\nTudo acontece no atendimento.', '', 'Foto de fundo inteira: colaborador sendo atendido dentro da empresa, no meio do expediente.', ''),
   ('Slide 2 · onde e com quem', 'Dentro da empresa ou a distância.\nPresença semanal ou quinzenal, conforme o porte da empresa.\nQuem atende: médico, psicólogo, assistente social, felicitologista.\nEm plantões alternados.', '', 'Fundo Tiffany, só texto, lista com fios.', ''),
   ('Slide 3 · a escuta e o plano', 'O atendimento começa pela escuta.\nRotina, trabalho, o que pesa. E a pergunta que guia tudo: o que importa para você?\nDali sai um plano individual, feito com a pessoa, com base nos 7 pilares da Medicina do Estilo de Vida.', '', 'Foto: duas pessoas conversando, o rosto de quem ouve.', ''),
   ('Slide 4 · o acompanhamento', 'O acompanhamento segue a cada retorno.\nA bioimpedância entra no atendimento.\nO smartwatch mostra as semanas entre um atendimento e outro.', '', 'Texto e foto vertical lado a lado (smartwatch no pulso ou bioimpedância no atendimento).', ''),
   ('Slide 5 · o programa e o RH', 'Um programa de 4 meses.\nDiagnóstico no 1º mês, Escritório do Cuidado do 1º ao 4º, mensuração no 4º.\nO RH acompanha o grupo em indicadores anonimizados. Nenhum dado individual sai do atendimento.', '', 'Fundo creme, régua dos 4 meses com a barra do Escritório em Tiffany.', ''),
   ('Slide 6 · a prova e a chamada', 'Numa indústria química atendida: 96,1% das pessoas atendidas voltaram para dois ou mais atendimentos. 49 de 51 pessoas atendidas.\nFonte: relatório do Escritório do Cuidado, 01/01 a 23/11/2026.\nMande este post para quem cuida do time na sua empresa.', '', '', 'Chamada única.'),
  ],
  legenda='''Como o cuidado com a saúde dos colaboradores entra na rotina da empresa sem atrapalhar o trabalho?

No Escritório do Cuidado, tudo acontece no atendimento. Ele acontece dentro da empresa ou a distância, com presença semanal ou quinzenal, conforme o porte. Médico, psicólogo, assistente social e felicitologista atendem em plantões alternados.

O atendimento começa pela escuta: rotina, trabalho, o que pesa. E pela pergunta que guia tudo: o que importa para você?

Dali sai um plano individual, feito com a pessoa, com base nos 7 pilares da Medicina do Estilo de Vida. A cada retorno, o acompanhamento continua. A bioimpedância entra no atendimento, e o smartwatch mostra as semanas entre um atendimento e outro.

No programa de 4 meses, o diagnóstico do grupo vem no 1º mês e a mensuração dos indicadores, no 4º. O RH acompanha o grupo com indicadores anonimizados. Nenhum dado individual sai do atendimento.

Numa indústria química atendida, 96,1% das pessoas atendidas voltaram para dois ou mais atendimentos (49 de 51, relatório do Escritório do Cuidado, 01/01 a 23/11/2026).

Mande este post para quem cuida do time na sua empresa.

#fairhealth #saudecorporativa #escritoriodocuidado #medicinadoestilodevida #gestaodepessoas''',
  palavras='saúde dos colaboradores,Escritório do Cuidado,atendimento'),
 dict(id='D06', data=D(14), semana=3, bloco='9 · Esgotamento', eixo='Notícias + Produto', fmt=CARR,
  titulo='3 sinais de esgotamento no trabalho que a OMS descreve',
  status='Conteúdo e capa aprovados (10/12); carrossel desenhado em instagram/posts/sinais-esgotamento (5 slides: os três sinais numa lista só, pedido de 10/12), em aprovação. Falta a licença da foto da capa e a revisão clínica dos slides 2 e 3',
  resp='Nina',
  sub='O cansaço constante não é fraqueza',
  inspiracao='Posts "Esgotamento emocional" e "Bournout em mulheres multitarefas" ("sinal de burnout e não de fraqueza"). Da colagem, fica só a ideia do destaque na palavra: a direção de 09/12 pede slides mais simples e foto de pessoa.',
  cta='Salve este post para a próxima conversa com a liderança',
  fonte='OMS, "Burn-out an occupational phenomenon: International Classification of Diseases" (28/05/2019; CID-11, QD85): síndrome resultante de estresse crônico no trabalho que não foi gerenciado com sucesso; três dimensões: energia esgotada ou exaustão, mais distância mental do trabalho (negativismo ou cinismo) e eficácia profissional reduzida; fenômeno ocupacional, não classificado como condição médica. NR-01: Portaria MTE 1.419/2024 (capítulo 1.5, fatores psicossociais no gerenciamento de riscos ocupacionais) e Guia de informações sobre os Fatores de Riscos Psicossociais Relacionados ao Trabalho (MTE, Brasília, 2025), p. 8, "Listagem exemplificativa": excesso de demandas no trabalho (sobrecarga); baixo controle no trabalho/falta de autonomia; "más relacionamentos no local de trabalho" (assim no guia). Conferido no PDF do gov.br em 10/12. CVV 188.',
  validar='Chamada: o calendário de 10/12 diz "Comente CUIDADO", o texto usa salvar (a resposta automática da palavra CUIDADO só fica pronta até 23/12, e comentar num post de esgotamento expõe a pessoa). Revisão do Dr. Ronald ou da psicóloga (sem rótulo de diagnóstico). Sem promessa de conformidade com a NR-01.',
  roteiro=[
   ('Slide 1 · capa', '3 sinais de esgotamento no trabalho que a OMS descreve.\nO cansaço constante não é fraqueza.', '', 'Foto de pessoa (banco com licença), sem rosto identificável.', ''),
   ('Slide 2 · contexto', 'Na CID-11, a OMS trata o burnout como um fenômeno ocupacional: estresse crônico no trabalho que não foi bem gerenciado.\nNão é falta de caráter, e não é fraqueza.', '', '', 'Funciona sozinho.'),
   ('Slide 3 · os três sinais', 'Os 3 sinais\nExaustão: a sensação de energia esgotada.\nDistância do trabalho: mais distância mental do trabalho, ou negativismo e cinismo em relação a ele.\nEficácia reduzida: a pessoa passa a render menos no trabalho.', '', '', 'Texto da OMS (eficácia profissional reduzida). Os três numa lista só (pedido da Nina, 10/12).'),
   ('Slide 4 · o que a liderança pode fazer', 'Rotular não ajuda. Perguntar ajuda: o que está pesando?\nExcesso de demandas, pouco controle sobre o próprio trabalho e maus relacionamentos estão entre os fatores de risco psicossocial do guia do Ministério do Trabalho para a NR-01.', '', '', 'Conferido no guia do MTE (2025), p. 8, listagem exemplificativa.'),
   ('Slide 5 · Escritório do Cuidado + chamada', 'No Escritório do Cuidado, psicólogo, médico e assistente social escutam e acompanham cada pessoa, com bioimpedância e smartwatch no atendimento. O RH recebe só indicadores do grupo, anonimizados.\nSalve este post para a próxima conversa com a liderança.\nPrecisa de ajuda agora? CVV, 188, 24 horas.', '', '', 'Chamada única; CVV em texto pequeno.'),
   (VIS, 'Carrossel 4:5, 5 slides, simples e focado na informação (direção de 09/12): creme, título em negrito, uma palavra-chave por slide no marca-texto Tiffany, uma foto de pessoa (banco com licença, sem rosto identificável). Sem colagem e sem rabisco.', '', '', ''),
  ],
  legenda='''O cansaço constante não é fraqueza. A OMS descreve 3 sinais de esgotamento ligados ao trabalho.

Na CID-11, a Organização Mundial da Saúde trata o burnout como um fenômeno ocupacional: o resultado de estresse crônico no trabalho que não foi bem gerenciado. Os três sinais são a exaustão, a distância mental do trabalho (com negativismo ou cinismo) e a eficácia profissional reduzida.

Para quem lidera, rotular alguém não ajuda. Perguntar o que está pesando ajuda. Excesso de demandas, pouco controle sobre o próprio trabalho e maus relacionamentos estão entre os fatores de risco psicossocial que o guia do Ministério do Trabalho para a NR-01 lista. A saúde mental no trabalho entra nessa conta.

No Escritório do Cuidado, psicólogo, médico e assistente social escutam e acompanham cada pessoa, com bioimpedância e smartwatch no atendimento, ao lado do SST e do plano de saúde. O RH recebe só indicadores do grupo, anonimizados.

Se você ou alguém do seu time precisa de ajuda agora, o CVV atende 24 horas pelo 188.

Salve este post para a próxima conversa com a liderança.

#fairhealth #saudementalnotrabalho #burnout #nr01 #saudecorporativa''',
  palavras='burnout,esgotamento,saúde mental'),
 dict(id='D07', data=D(18), semana=3, bloco='9 · Esgotamento', eixo='Cultura + Produto', fmt=CARR,
  titulo='O que influencia a felicidade dos seus colaboradores?',
  status='16/12 (Nina): capa trocada pela foto do grupo (Stocksy 4485998, licença a comprar; a prévia tem marca-d\'água) e, pela regra de 15/12, saiu do slide 6 e da legenda "O RH recebe só indicadores do grupo, anonimizados.". Texto v5 aprovado (14/12); design aprovado (14/12) e editado pela Nina no Figma, onde está a versão final (fotos novas na capa e no slide 5, a confirmar a licença) em instagram/posts/felicidade-colaboradores, em aprovação. Texto v5: da pesquisa ficaram só os fatores em que a fairhealth atua (ter com quem contar, ansiedade e estresse, sono e energia), cada um ligado a quem cuida no Escritório (retorno da Nina: salário, flexibilidade e liderança saem, não são o nosso produto). Capa A aprovada (10/12) continua; o design dos slides 2 a 6 muda depois da aprovação do texto',
  resp='Nina',
  sub='Sono, relações, propósito e contas: o que pesa e quem cuida de cada parte',
  inspiracao='Print "O que influencia sua saúde financeira" + legenda da Nina: "o que influencia a felicidade de seus colaboradores". Os controles deslizantes saíram: sem percentuais com fonte, ficariam sem posição.',
  cta='Mande este post para quem cuida das pessoas na sua empresa',
  fonte='Mapa da Felicidade Real do Brasil 2026, Reconnect (Renata Rivetti) e Instituto Ideia: 1.500 entrevistas telefônicas, 20/02 a 01/03/2026, margem de 2,5 p.p. (relatório em PDF: 89% felizes e 33% ansiedade, 29% estresse, p. 9 e 37; 12,8% sem ter com quem contar, p. 36). Harvard Study of Adult Development (Harvard Gazette, 11/04/2017). Palmer et al., Psychological Bulletin (APA), 21/12/2023, DOI 10.1037/bul0000410. Equipe do Escritório: site da fairjob. Detalhes em instagram/referencias.md',
  validar='Se aparecer uma pesquisa com os fatores e os percentuais (com fonte), o slide dos controles deslizantes pode voltar.',
  roteiro=[
   ('Slide 1 · capa', 'O que influencia a felicidade dos seus colaboradores?\nMuitas vezes, a resposta está na rotina, e não no cargo.', '', 'Foto de pessoas no trabalho (banco com licença).', ''),
   ('Slide 2 · contexto', 'Felicidade no trabalho não é clima de festa.\nÉ o que sustenta a rotina: ter com quem contar, a cabeça leve, o sono e a energia. Coisas que a empresa pode enxergar e cuidar.', '', '', 'Funciona sozinho.'),
   ('Slide 3 · ter com quem contar', 'Ter com quem contar\nNo estudo de Harvard que acompanha vidas desde 1938, as relações próximas, mais do que dinheiro ou fama, são o que mantém as pessoas felizes.\nCartão: 12,8% dos brasileiros dizem não ter com quem contar.\nNo Escritório do Cuidado: psicólogo e assistente social, com escuta e acompanhamento.\nRodapé: Mapa da Felicidade Real do Brasil 2026; Harvard Study of Adult Development (Harvard Gazette, 2017).', '', '', 'Relações sociais: pilar da MEV.'),
   ('Slide 4 · ansiedade e estresse', 'Ansiedade e estresse\n89% dos brasileiros se dizem felizes. Mesmo assim, 33% apontam a ansiedade como a emoção mais frequente do dia a dia, e 29%, o estresse.\nNo Escritório do Cuidado: psicólogo e médico; saúde mental e estresse é um dos 7 pilares da MEV.\nRodapé: Mapa da Felicidade Real do Brasil 2026 (Reconnect e Instituto Ideia).', '', '', ''),
   ('Slide 5 · sono e energia', 'Sono e energia\nPerder sono, mesmo uma ou duas horas, reduz emoções como alegria e satisfação e aumenta a ansiedade.\nNo Escritório do Cuidado: médico e Medicina do Estilo de Vida, com smartwatch e bioimpedância no atendimento.\nRodapé: Palmer et al., Psychological Bulletin (APA), 2023: revisão de 154 estudos.', '', '', ''),
   ('Slide 6 · Escritório do Cuidado + chamada', 'Cada um desses pontos tem quem cuide, dentro da empresa.\nNo Escritório do Cuidado, médico, psicólogo, assistente social e felicitologista acompanham cada pessoa pela Medicina do Estilo de Vida, com bioimpedância e smartwatch no atendimento, ao longo dos 4 meses do programa.\nMande este post para quem cuida das pessoas na sua empresa.', '', '', 'Chamada única.'),
   (VIS, 'Carrossel 4:5, 6 slides: capa A aprovada (foto); slide 2 em Tiffany; slides 3 a 5 em cartões brancos, cada um com uma etiqueta "No Escritório do Cuidado" embaixo (o fio que junta os pontos) e a fonte em rodapé pequeno; slide 6 com o Escritório e a chamada.', '', '', ''),
  ],
  legenda='''O que influencia a felicidade dos seus colaboradores? Muitas vezes, a resposta está na rotina, e não no cargo.

Felicidade no trabalho não é clima de festa. No Mapa da Felicidade Real do Brasil 2026, 89% dos brasileiros se dizem felizes, e essa felicidade convive com a ansiedade, apontada por 33% como a emoção mais frequente do dia a dia, e com o estresse (29%).

Ter com quem contar pesa: 12,8% dizem não ter com quem contar. O estudo de Harvard que acompanha vidas desde 1938 aponta as relações próximas, mais do que dinheiro ou fama, como o que mantém as pessoas felizes.

O sono também. Uma revisão de 154 estudos, publicada pela Associação Americana de Psicologia, mostrou que perder sono reduz emoções como alegria e satisfação e aumenta a ansiedade.

São pontos que a empresa pode enxergar e cuidar. No Escritório do Cuidado, médico, psicólogo, assistente social e felicitologista acompanham cada pessoa pela Medicina do Estilo de Vida, com bioimpedância e smartwatch no atendimento, ao longo dos 4 meses do programa.

Mande este post para quem cuida das pessoas na sua empresa.

#fairhealth #felicidadenotrabalho #saudecorporativa #gestaodepessoas #medicinadoestilodevida''',
  palavras='felicidade no trabalho,Medicina do Estilo de Vida,colaboradores'),
 dict(id='P02', data=D(23), semana=4, bloco='9 · Esgotamento', eixo='Notícias + Cultura', fmt=REEL,
  titulo='Podcast (corte 2): uma pessoa endividada não está bem',
  sub='Fernando Brancaccio no Seminário Internacional Mirix: bem-estar integral e a escuta do Escritório do Cuidado',
  status='Prévia v02 em 17/12 (P02_mirix, 1min17; abertura em cartão encurtada para 2,9 s). Tema trocado em 17/12 (Nina): o Butão é métrica, assunto da fairdata, e fica guardado para ela.', resp='Nina (cortes e edição com /editar)',
  espec=ESP_REEL + ' Cortes do vídeo do seminário, recorte vertical no Fernando, nome na tela.',
  fio='Vem de: 18/12, o que influencia a felicidade dos colaboradores. Leva para: 24/12, as boas festas.',
  visual='Gancho em cartão creme (a imagem original do trecho é a vinheta da Mirix), depois recorte 9:16 no Fernando, nome sem caixa, legendas em Onest, fundo Tiffany com o logo no fim. Sem logos da Mirix na tela.',
  cta='Mande este reel para quem cuida de gente na sua empresa',
  fonte='Vídeo do seminário (BH Ao Vivo, YouTube y72CI2hTDpg), trechos 17:35–17:38, 18:04–19:10 e 29:13–29:22.',
  validar='Mesmas autorizações do S01 (BH Ao Vivo, Mirix, Fernando). Nutricionista: o Fernando cita como encaminhamento; o site não lista nutricionista no time (cortar a frase se a Nina preferir).',
  arquivos='instagram/posts/podcast-p02/ (legenda); edição em _CLAUDE/P02_mirix (montagem/montar.sh).',
  legenda='''Uma pessoa endividada pode estar com a saúde em dia e, ainda assim, não estar bem. Mande este reel para quem cuida de gente na sua empresa.

No Seminário Internacional Mirix, em Belo Horizonte, Fernando Brancaccio falou de bem-estar integral: físico, mental, social e financeiro. A pergunta não é quanto a pessoa ganha. É se o endividamento está causando sofrimento.

No Escritório do Cuidado, essa escuta vira encaminhamento. Quem fala de dívida chega ao serviço social para renegociar. O time tem médico, psicólogo e assistente social, e as medições do programa incluem a bioimpedância e os smartwatches.

Cada colaborador recebe a atenção que o problema dele pede, inclusive o que não aparece em exame.

#fairhealth #bemestarintegral #saudefinanceira #saudecorporativa #gestaodepessoas''',
  roteiro=[
   ('0 a 3 s', 'Uma pessoa endividada não está bem.', '17:35–17:38', 'Cartão creme com a frase e a assinatura do Fernando; só a voz.', 'A imagem original é a vinheta da Mirix.'),
   ('8 a 26 s', 'Padrão de vida: o endividamento está causando sofrimento?', '18:04–18:25', 'Fernando, nome na tela.', '"Uma das preocupações de uma medicina integral."'),
   ('26 a 70 s', 'Escritório do Cuidado: escutar, "eu quero te ver bem", encaminhar ao serviço social.', '18:25–19:10', 'Fernando, legendas.', '"Mas principalmente para cada indivíduo."'),
   ('70 a 79 s', 'Felicidade é fazer cada pessoa se sentir um pouquinho melhor.', '29:13–29:22', 'Fernando, legendas.', 'Fechamento da fala.'),
   ('79 a 82 s', 'Mande para quem cuida de gente na sua empresa.', '', 'Fundo Tiffany com o logo e o crédito dos trechos.', 'Chamada única.'),
  ],
  palavras='bem-estar integral,endividamento,Escritório do Cuidado'),
 dict(id='D15', data=D(21), semana=4, bloco='10 · Começar', eixo='Mercado + Produto', fmt=CARR,
  titulo='Por que as pessoas pedem demissão?',
  sub='O que 53.692 pessoas que pediram demissão contaram ao Ministério do Trabalho, e o que costuma faltar antes da saída',
  inspiracao='Print "Por que as contas atrasam?" (barras horizontais com o percentual à esquerda) e a legenda da Nina "por que as pessoas se demitem?" (inspirações de 18/11).',
  cta='Comente CUIDADO (como funciona o Escritório do Cuidado)',
  fonte=('Prova de adesão: relatório do Escritório do Cuidado de uma indústria química atendida, 01/01 a 23/11/2026, 96,1% de retorno (49 de 51), a mesma do D14. Sondagem MTE "os motivos dos desligamentos a pedido no período novembro 2023 a abril de 2024" (agosto de 2024; PDF no gov.br, lido em 15/12): '
         'respostas voluntárias pela Carteira de Trabalho Digital, 70.963 questionários, 53.692 reconheceram o pedido de demissão; sem margem de erro; '
         'percentuais somam mais de 100%; motivos 36,5% outro emprego em vista, 32,5% baixo salário, 24,7% trabalho não reconhecido, 24,5% problemas éticos, '
         '16,2% chefia imediata, 15,7% flexibilidade da jornada; motivos adicionais: 23,0% adoecimento mental provocado pelo estresse do trabalho '
         '(mulheres 29%, homens 18%). Novo Caged em nota técnica da FIEMG (abril de 2026, PDF lido em 15/12): 9,2 milhões de pedidos de demissão em 2025, '
         'maior nível da série iniciada em 2020, cerca de 36% dos desligamentos (a nota do MTE dá 7,4 milhões e 34% em 2023, igual ao gráfico da FIEMG). '
         'Gallup, "42% of Employee Turnover Is Preventable but Often Ignored" (Tatel e Wigert, 09/07/2024, lido em 15/12): 717 pessoas nos EUA que pediram '
         'demissão no último ano, 8 a 20/11/2023, ±5 p.p.; 45% dizem que nem o gestor nem outro líder conversou por iniciativa própria sobre satisfação, '
         'desempenho ou futuro nos três meses antes da saída.'),
  validar='Sem promessa: o post não diz que o Escritório do Cuidado reduz pedidos de demissão. Sem NR-01 (fica para outro post).',
  status='Aprovado pela Nina em 16/12 (texto, capa B e design; no slide 3 ficou só "Do estresse e do adoecimento, a empresa pode cuidar."). PNGs em instagram/posts/pedido-de-demissao/png/. Antes: design v1 em aprovação (16/12): capa B aprovada (16/12) e slides 2 a 7 no padrão do carrossel de 11/11, sem foto (instagram/posts/pedido-de-demissao/). Antes: capa em aprovação (15/12), duas opções sem foto, no padrão do carrossel de 11/11 (instagram/posts/pedido-de-demissao/capas.html). Texto v4 aprovado (15/12), sem "os mais citados" no slide 2: foco no que a fairhealth entrega (pedido da Nina: o que entregamos, por que somos a solução, a proximidade que tira o atrito de marcar horário, se deslocar e perder trabalho, o cuidado com cada pessoa); o Gallup saiu. Era o carrossel guardado de novembro (N13), reescrito com a sondagem do MTE e sem a frase do relatório para o RH; substitui o D09, descartado em 15/12',
  roteiro=[
   ('Slide 1 · capa', 'Por que as pessoas pedem demissão?\nQuase 1 em cada 4 apontou o adoecimento pelo estresse do trabalho.', '', '', 'Capa depois do texto aprovado.'),
   ('Slide 2 · os dados', '9,2 milhões de pedidos de demissão em 2025, recorde da série do Novo Caged.\nO Ministério do Trabalho perguntou o motivo a 53.692 pessoas que pediram demissão.\nOutro emprego em vista · 36,5%\nSalário baixo · 32,5%\nTrabalho não reconhecido · 24,7%\nFontes: Novo Caged, em nota técnica da FIEMG (abril de 2026); sondagem do MTE (agosto de 2024), respondida de forma voluntária pela Carteira de Trabalho Digital. Os percentuais somam mais de 100%.', '', '', 'Barras com os três motivos mais citados.'),
   ('Slide 3 · a saúde', '23%\ncitaram também o adoecimento mental provocado pelo estresse do trabalho. Entre as mulheres, 29%.\nDo estresse e do adoecimento, a empresa pode cuidar.\nFonte: a mesma sondagem do MTE, na pergunta sobre motivos adicionais.', '', '', 'A virada do post: daqui em diante, só o que a fairhealth entrega.'),
   ('Slide 4 · o que entregamos', 'Escritório do Cuidado\nAtendimento médico e psicológico dentro da empresa.\nMédico, psicólogo, assistente social e felicitologista, em plantões alternados, com presença semanal ou quinzenal, conforme o porte.', '', '', 'Texto do site.'),
   ('Slide 5 · perto', 'O cuidado onde a pessoa trabalha.\nSem marcar horário fora, sem se deslocar, sem perder horas de trabalho.\nNuma indústria química atendida, 49 de 51 pessoas voltaram para dois ou mais atendimentos (96,1%).\nFonte: relatório do Escritório do Cuidado, janeiro a novembro de 2026.', '', '', 'Mesma prova do D14 (11/12), dados liberados pelos sócios.'),
   ('Slide 6 · cada pessoa', 'Um plano para cada pessoa.\nA primeira pergunta é: o que é importante para você hoje? A equipe escuta, acolhe e monta com a pessoa o Plano Individual do Cuidado, pela Medicina do Estilo de Vida. A bioimpedância e o smartwatch acompanham a evolução ao longo dos 4 meses do programa, com encaminhamento quando é preciso.\nO Escritório complementa o plano de saúde e a medicina do trabalho da empresa.', '', '', ''),
   ('Slide 7 · chamada', 'Comente CUIDADO e enviamos como funciona o Escritório do Cuidado.', '', '', 'Chamada única, com o logo.'),
   (VIS, 'Carrossel 4:5, 7 slides, no sistema do D07 (Onest, creme, Tiffany em um ou outro slide). Os dados ficam nos slides 2 e 3; os slides 4 a 6 são o produto, com fotos de atendimento dentro da empresa (banco com licença). Barras horizontais com o percentual à esquerda, a maior em verde-azulado escuro (#2F6B64) e as outras em Tiffany. Números grandes no estilo numero, com a fonte embaixo.', '', '', ''),
  ],
  legenda='''Por que as pessoas fazem o pedido de demissão? Quase 1 em cada 4 apontou o adoecimento pelo estresse do trabalho.

Em 2025, foram 9,2 milhões de pedidos de demissão no Brasil, recorde da série do Novo Caged. O Ministério do Trabalho perguntou o motivo a 53.692 pessoas que pediram demissão. Os mais citados foram outro emprego em vista (36,5%), salário baixo (32,5%) e trabalho não reconhecido (24,7%). Perguntadas sobre outros motivos, 23% apontaram o adoecimento mental provocado pelo estresse do trabalho. Entre as mulheres, 29%.

Do estresse e do adoecimento, a empresa pode cuidar. É aí que a fairhealth entra.

O Escritório do Cuidado leva o atendimento médico e psicológico para dentro da empresa. Médico, psicólogo, assistente social e felicitologista atendem em plantões alternados, com presença semanal ou quinzenal, conforme o porte.

Com o cuidado onde a pessoa trabalha, ela é atendida sem marcar horário fora, sem se deslocar e sem perder horas de trabalho. E volta. Numa indústria química atendida, 49 de 51 pessoas voltaram para dois ou mais atendimentos (96,1%, relatório do Escritório do Cuidado, janeiro a novembro de 2026).

A primeira pergunta é: o que é importante para você hoje? A equipe escuta, acolhe e monta com cada pessoa o Plano Individual do Cuidado, pela Medicina do Estilo de Vida. A bioimpedância e o smartwatch acompanham a evolução ao longo dos 4 meses do programa, com encaminhamento quando é preciso. O Escritório complementa o plano de saúde e a medicina do trabalho da empresa.

Comente CUIDADO e enviamos como funciona o Escritório do Cuidado.

Fontes: sondagem do Ministério do Trabalho e Emprego (agosto de 2024); Novo Caged, em nota técnica da FIEMG (abril de 2026).

#fairhealth #saudecorporativa #escritoriodocuidado #saudemental #gestaodepessoas''',
  palavras='pedido de demissão,Escritório do Cuidado,dentro da empresa'),

 dict(id='D10', data=D(30), semana=5, bloco='10 · Começar', eixo='Produto', fmt=REEL,
  titulo='Janeiro está aí: por onde o cuidado começa na empresa',
  sub='Vídeo da Dra. Marília: conversa, proposta personalizada e implementação, num programa de 4 meses',
  status='Vídeo da Marília (reels intercalam o podcast e a Marília, decisão de 23/11). Remarcado de 23/12 para 30/12 (Nina, 14/12): fecha o ano apontando para janeiro', resp='Dra. Marília (gravação) · Nina (edição com /editar)',
  espec=ESP_REEL + ' Dra. Marília para a câmera, num take; título, legendas e logo pelo fluxo /editar.',
  inspiracao='Fechamento do mês no mesmo estilo de motion de 04/11 (fio contínuo com pontos), mais a frase de apoio do post "Corporate wellness" (declaração curta, centralizada).',
  cta='Comente CUIDADO (como funciona o Escritório do Cuidado)',
  fonte='Executive Summary (entrada comercial: conversa, proposta, implementação) e site da fairjob (proposta personalizada, onboarding e primeiros atendimentos). Programa de 4 meses (Nina, 13/11). Sem diagnóstico gratuito, sem preço, sem prazo além do que está no site.',
  validar='A Marília grava: nome e CRM dela na tela (regras do CFM). Nada além do que está no site e em referencias.md. Resposta automática da palavra CUIDADO funcionando até 21/12 (o carrossel D09 já usa a palavra).',
  roteiro=[
   ('0 a 3 s', 'Janeiro está aí. Por onde o cuidado começa?', 'Janeiro está aí. Por onde o cuidado começa na sua empresa?', 'Dra. Marília para a câmera, título na tela.', 'Gancho.'),
   ('3 a 12 s', 'Uma conversa · uma proposta personalizada · implementação', 'Começa com uma conversa com o time. Depois vem uma proposta personalizada, sob medida para a empresa. E a implementação, com onboarding e os primeiros atendimentos.', 'Os três passos entram na tela, um por vez.', 'Texto do site.'),
   ('12 a 24 s', 'Programa de 4 meses\nDiagnóstico no 1º mês · Escritório do Cuidado do 1º ao 4º · Mensuração no 4º', 'O programa dura quatro meses: diagnóstico no primeiro mês, o Escritório do Cuidado do primeiro ao quarto, com Medicina do Estilo de Vida, bioimpedância e smartwatch, e a mensuração no quarto mês.', 'Linha do tempo de 4 marcos no rodapé.', ''),
   ('24 a 30 s', 'Comente CUIDADO e enviamos como funciona.', 'Comente CUIDADO e a gente envia como funciona.', 'Logo no fim.', 'Chamada única.'),
   (VIS, 'Reel 9:16, 25 a 30 s, Dra. Marília para a câmera, legendas sempre; título, textos de apoio e logo pelo fluxo /editar. Raleway, o Tiffany nos destaques.', '', '', ''),
  ],
  legenda='''Janeiro está aí. Começar o cuidado na empresa tem três passos. Comente CUIDADO e enviamos como funciona.

Primeiro, uma conversa com o time. Depois, uma proposta personalizada, sob medida para a realidade da empresa. Em seguida, a implementação, com onboarding e os primeiros atendimentos do Escritório do Cuidado.

O programa dura quatro meses: diagnóstico integrado da população no primeiro mês, Escritório do Cuidado do primeiro ao quarto mês, com Medicina do Estilo de Vida, bioimpedância e smartwatch, e mensuração dos indicadores no quarto mês.

#fairhealth #saudecorporativa #escritoriodocuidado #medicinadoestilodevida #gestaodepessoas''',
  palavras='proposta personalizada,Escritório do Cuidado,programa dura quatro meses'),

 dict(id='D11', data=D(24), semana=4, bloco='10 · Começar', eixo='Institucional', fmt=FOTO,
  titulo='Boas festas do time fairhealth',
  sub='Uma pausa de fim de ano para quem cuida de gente',
  inspiracao='Post "Your health impacts how you feel" (rosto de perfil olhando para o céu, frase curta no alto) e a simplicidade do "Corporate wellness".',
  cta='Sem chamada (post de agradecimento)',
  fonte='Sem número.',
  validar='Foto de banco com licença comercial (pessoa de perfil olhando para cima, céu limpo, sem rosto identificável de colaborador atendido). Sem promoção.',
  roteiro=[
   ('Imagem única 4:5', 'Boas festas.\nQue a pausa de fim de ano chegue para todo mundo que cuida de gente.\nTime fairhealth', '', '', 'Sem preço, sem promoção.'),
   (VIS, 'Foto de perfil olhando para o céu (como no post de referência), com o céu em tons claros ou do entardecer; evitar o azul escuro do post, usar céu claro ou neutro. Texto curto no alto em Raleway, assinatura pequena em verde-azulado escuro. Logo fairhealth no canto.', '', '', ''),
  ],
  legenda='''Boas festas do time fairhealth. Que a pausa de fim de ano chegue para todo mundo que cuida de gente.

Obrigado a cada RH, líder e profissional de saúde que cuidou de pessoas em 2026. Voltamos em janeiro com o mesmo cuidado.

#fairhealth #boasfestas #saudecorporativa #gestaodepessoas #cuidado''',
  palavras='boas festas,fim de ano,cuida de gente'),

 dict(id='D13', data=D(28), semana=5, bloco='11 · Virada do ano', eixo='Mercado + Produto', fmt=CARR,
  titulo='5 perguntas para o RH levar ao planejamento de 2027',
  sub='Escuta, tempo, rotina, prevenção e NR-01: o que perguntar antes de fechar o programa de saúde',
  inspiracao='Post "Corporate wellness = corporate success" (declaração curta e centralizada) no fechamento. Padrão visual do carrossel de 21/12 (D15), que segue o de 11/11.',
  cta='Comente CUIDADO (como funciona o Escritório do Cuidado)',
  fonte='Afastamentos: Ministério da Previdência Social, nota na Agência Gov (jan/2026), 546.254 benefícios por incapacidade temporária concedidos pelo INSS por transtornos mentais e comportamentais em 2025 (conferido no post de 18/11; conta benefícios, não pessoas). NR-01: itens 1.5.3.1.4 e 1.5.3.2, Portaria MTE nº 1.419/2024, em vigor desde 26/05/2026 (Portaria MTE nº 765/2025), conferido no PDF oficial em 04/11. Programa de 4 meses (Nina, 13/11).',
  validar='Texto v2 (16/12): saíram "Dados" (indicadores anonimizados, regra de 15/12 do relatório para o RH), "Medição" (é o "o que o RH recebe" por outra porta) e os números -28% de absenteísmo (HBR, 2022) e -22% de custos (SHRM, 2023), sem o estudo original e contestados por ensaios randomizados (Song e Baicker, JAMA, 2019). NR-01 como "apoio na prevenção de riscos psicossociais", sem prometer conformidade (voice.md). Revisão do Dr. Ronald.',
  status='Aprovado pela Nina em 17/12 (texto v3, capa A e design; slides 2 e 3 na v2: lista tipográfica e esquema do dia de trabalho). PNGs em instagram/posts/perguntas-2027/png/. Antes: texto v3 aprovado pela Nina em 16/12 (Escuta e Tempo no lugar de Adesão e Perto, que ela não entendeu: Adesão era vaga e podia soar como crítica ao plano de saúde; Perto era uma pergunta de sim ou não). Capa A aprovada (16/12); design v1 dos 7 slides (16/12) e v2 dos slides 2 e 3, mais sofisticados (17/12), em aprovação (instagram/posts/perguntas-2027/).',
  roteiro=[
   ('Slide 1 · capa', '5 perguntas para o RH levar ao planejamento de 2027\nAntes de fechar o programa de saúde da empresa.', '', '', ''),
   ('Slide 2 · Escuta', 'Os colaboradores têm com quem falar sobre o que pesa?\nEstresse, sono, dinheiro, família: o que pesa na saúde nem sempre aparece num exame.\nNo Escritório do Cuidado: psicólogo · assistente social · escuta individual', '', '', ''),
   ('Slide 3 · Tempo', 'Quantas horas de trabalho custa um atendimento de saúde?\nQuando cuidar exige marcar horário fora e se deslocar, o cuidado fica para depois.\nNo Escritório do Cuidado: dentro da empresa · presença semanal ou quinzenal', '', '', ''),
   ('Slide 4 · Rotina', 'O programa cuida só da doença ou também da rotina?\nSono, estresse, alimentação e movimento pesam na saúde e no trabalho.\nNo Escritório do Cuidado: Medicina do Estilo de Vida · 7 pilares · bioimpedância · smartwatch', '', '', ''),
   ('Slide 5 · Prevenção', 'Quem cuida antes do afastamento?\n546.254 benefícios por incapacidade temporária por transtornos mentais e comportamentais em 2025.\nFonte: Ministério da Previdência Social (janeiro de 2026).\nNo Escritório do Cuidado: médico · encaminhamento quando é preciso', '', '', ''),
   ('Slide 6 · NR-01', 'Os riscos psicossociais estão no plano da gestão?\nDesde maio de 2026, a NR-01 pede que a empresa identifique e gerencie esses riscos, junto com os outros riscos ocupacionais.\nFonte: NR-01, Portaria MTE nº 1.419/2024.\nNo Escritório do Cuidado: apoio na prevenção de riscos psicossociais', '', '', 'Sem prometer conformidade.'),
   ('Slide 7 · chamada', 'Comente CUIDADO e enviamos como funciona o Escritório do Cuidado.', '', '', 'Chamada única, com o logo.'),
   (VIS, 'Padrão do D15 (21/12), que segue o carrossel de 11/11: Onest, creme e papel com granulado, rótulo em caixa alta com a palavra da pergunta (ESCUTA, TEMPO...), a pergunta grande com o marca-texto Tiffany texturizado e, embaixo, as etiquetas "No Escritório do Cuidado" como no D07. Sem numeração dos slides.', '', '', ''),
  ],
  legenda='''5 perguntas para o RH levar ao planejamento de 2027, antes de fechar o programa de saúde da empresa.

Escuta: os colaboradores têm com quem falar sobre o que pesa? Estresse, sono, dinheiro, família: o que pesa na saúde nem sempre aparece num exame.

Tempo: quantas horas de trabalho custa um atendimento de saúde? Quando cuidar exige marcar horário fora e se deslocar, o cuidado fica para depois.

Rotina: o programa cuida só da doença ou também do sono, do estresse, da alimentação e do movimento?

Prevenção: quem cuida antes do afastamento? Em 2025, o INSS concedeu 546.254 benefícios por incapacidade temporária por transtornos mentais e comportamentais.

NR-01: os riscos psicossociais estão no plano da gestão? Desde maio de 2026, a norma pede que a empresa identifique e gerencie esses riscos, junto com os outros riscos ocupacionais.

No Escritório do Cuidado, médico, psicólogo, assistente social e felicitologista atendem dentro da empresa. Cada pessoa tem um plano pela Medicina do Estilo de Vida, com bioimpedância e smartwatch ao longo dos 4 meses do programa.

Comente CUIDADO e enviamos como funciona o Escritório do Cuidado.

Fontes: Ministério da Previdência Social (janeiro de 2026); NR-01, Portaria MTE nº 1.419/2024.

#fairhealth #saudecorporativa #gestaodepessoas #nr01 #planejamento2027''',
  palavras='planejamento de 2027,programa de saúde,NR-01'),
]
POSTS.sort(key=lambda p: p['data'])

# Descartados (fora da planilha: só POSTS é lido pelo gerador).
# D09, 15/12 (Nina): "não entregamos isso" (o relatório para o RH). Substituído pelo D15 (pedido de demissão).
DESCARTADOS = [
 dict(id='D09', data=D(21), semana=4, bloco='10 · Começar', eixo='Produto + Mercado', fmt=CARR,
  titulo='O que o RH recebe do Escritório do Cuidado?',
  sub='Um relatório de indicadores do grupo, anonimizados, sem o nome de ninguém',
  inspiracao='Post do case study (folha de relatório num fichário, com visão geral e três cartões de destaques).',
  cta='Comente CUIDADO (como funciona o Escritório do Cuidado)',
  fonte='Site da fairjob: "relatórios de tendências de saúde, anonimizados e agregados, no painel fairdata"; diagnóstico integrado no 1º mês e mensuração com ciclo de pesquisa fairdata. Programa de 4 meses (Nina, 13/11).',
  validar='O que o relatório do RH mostra de fato (fairdata). Mesma pendência do 04/11: não mostrar indicador que ainda não existe. Todos os números da folha são exemplo e vêm marcados assim.',
  status='DESCARTADO (Nina, 15/12): "não entregamos isso" (o relatório para o RH). O 21/12 vai receber um tema guardado, a escolher. Ficou registrado: capa C aprovada e design v1 em instagram/posts/o-que-o-rh-recebe. Texto v2 (14/12): a folha do slide 2 usa as categorias do site (perfil de saúde, risco por área e faixa etária, evolução dos indicadores), sem números; chamada CUIDADO ajustada para "como funciona"',
  roteiro=[
   ('Slide 1 · capa', 'O que o RH recebe do Escritório do Cuidado?\nIndicadores do grupo. Nunca de uma pessoa.', '', '', ''),
   ('Slide 2 · a folha', 'Exemplo de relatório\nVisão geral do grupo\nPerfil de saúde do grupo · Risco por área e faixa etária · Evolução dos indicadores\nIlustração, sem dados reais.', '', '', 'Só as categorias do site, sem números (nada de indicador que ainda não existe).'),
   ('Slide 3 · o que entra', 'O que entra\nTendências de saúde do grupo, anonimizadas e agregadas, no painel fairdata.', '', '', ''),
   ('Slide 4 · o que não entra', 'O que não entra\nO nome, o que foi conversado no atendimento e o histórico de cada pessoa. Isso fica com quem atende.', '', '', 'Confirmar com a equipe clínica.'),
   ('Slide 5 · a jornada', 'Ao longo do programa de 4 meses\nNo 1º mês, diagnóstico integrado do grupo. Do 1º ao 4º mês, Escritório do Cuidado, com Medicina do Estilo de Vida, bioimpedância e smartwatch. No 4º mês, mensuração dos indicadores.', '', '', ''),
   ('Slide 6 · convite', 'Com isso, o RH escolhe onde agir com base em evidência, e não em suposição.\nComente CUIDADO e enviamos como funciona o Escritório do Cuidado.', '', '', 'Chamada única.'),
   (VIS, 'Slide 2 é o centro do post: uma folha branca de relatório em perspectiva leve, sobre fundo neutro escuro ou pedra (sem o azul-bebê do post de referência), com visão geral e três cartões de destaque em Tiffany claro. Onest (design system), ícones lineares, rodapé "Ilustração, sem dados reais". Os demais slides, fundo creme, um bloco por slide.', '', '', ''),
  ],
  legenda='''O que o RH recebe do Escritório do Cuidado? Indicadores do grupo, anonimizados. Nunca o nome de ninguém.

Os relatórios mostram tendências de saúde do grupo, anonimizadas e agregadas, no painel fairdata. O que cada pessoa conta fica no atendimento.

No programa de 4 meses, o diagnóstico integrado do grupo acontece no 1º mês. Do 1º ao 4º mês, o Escritório do Cuidado atende cada pessoa com a Medicina do Estilo de Vida, a bioimpedância e o smartwatch. No 4º mês, os indicadores são medidos de novo.

Com isso, o RH escolhe onde agir com base em evidência, e não em suposição.

Comente CUIDADO e enviamos como funciona o Escritório do Cuidado.

#fairhealth #saudecorporativa #fairdata #gestaodepessoas #indicadoresdesaude''',
  palavras='indicadores do grupo,anonimizados,painel fairdata'),

]

PENDENCIAS = [
 ('S01', 'Resolvida em 01/12 (Nina): autorizações de BH Ao Vivo, Mirix, Fernando e Dr. Ronald; CRM do Dr. Ronald na tela: CRM 87401. Reel editado (prévia v01).', 'Nina', 'Resolvida'),
 ('D02, D11', 'Fotos de banco com licença comercial (aérea de duas pessoas em poltronas; perfil olhando para o céu).', 'Nina', 'Aberta'),
 ('D03, D05', 'Quais dados o smartwatch e a bioimpedância registram. Direitos da imagem da capa do sono (da Nina). Revisão do Dr. Ronald no D03 (cita estudos).', 'Dr. Ronald e fairdata', 'Aberta'),
 ('D04, D10', 'Vídeos da Marília: data de gravação, nome e CRM dela na tela (CFM). Revisão do roteiro do sono pelo Dr. Ronald.', 'Dra. Marília, Dr. Ronald e Nina', 'Aberta'),
 ('D06', 'Texto da OMS conferido (10/12). Falta conferir os fatores no Guia do MTE e a revisão médica ou da psicóloga.', 'Comunicação e Dr. Ronald', 'Aberta'),
 ('D07', 'Texto v4 (14/12): números do Mapa da Felicidade 2026 conferidos no relatório original. A pesquisa da SalaryFits (dívidas) ficou de fora: sem o release original.', 'Comunicação', 'Aberta'),
 ('P02, P03', 'Cortes 2 e 3 do podcast: escolher os trechos na transcrição de 23/11 (sem repetir o S01). Mesmas autorizações do S01 e o CRM do Dr. Ronald no corte 3.', 'Nina', 'Aberta'),
 ('D15', 'Fotos de atendimento dentro da empresa para os slides 4 a 6 (banco com licença ou da Nina).', 'Nina', 'Aberta'),
 ('D15, D10', 'Resposta automática da palavra CUIDADO funcionando até 21/12 (D15; o D10 passou para 30/12).', 'Comunicação', 'Aberta'),
 ('D13', 'Redação da NR-01 e do PGR conferida no texto do MTE. Revisão do Dr. Ronald.', 'Comunicação e Dr. Ronald', 'Aberta'),
]

DATAS = [
 (D(1), 'Dezembro começa; o corte 1 do podcast sai na quarta, 02/12 (o reel "Dezembro chegou" saiu na segunda, 30/11)'),
 (D(24), 'Véspera de Natal: post leve de agradecimento, sem promoção'),
 (D(25), 'Natal (feriado, sem post)'),
 (D(31), 'Réveillon (sem post, a menos que a Nina queira um agradecimento extra)'),
]
