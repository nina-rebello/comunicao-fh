# Detalhamento dos 13 posts de dezembro de 2026 (02/12 a 30/12; reels sempre na quarta, desde 23/11), usado por gerar_cronograma_simples.py (modelo padrão).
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

 dict(id='D04', data=D(9), semana=2, bloco='8 · Sono e dados', eixo='Cultura', fmt=REEL,
  titulo='Acordar toda hora: você dorme, mas não descansa',
  sub='Vídeo da Dra. Marília: por que oito horas na cama nem sempre são oito horas de descanso',
  status='Vídeo da Marília (reels intercalam o podcast e a Marília, decisão de 23/11)', resp='Dra. Marília (gravação) · Nina (edição com /editar)',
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

 dict(id='D05', data=D(11), semana=2, bloco='8 · Sono e dados', eixo='Produto', fmt=CARR,
  titulo='O número do dia não conta a história toda',
  sub='Bioimpedância e smartwatch: a tendência de semanas entra na consulta',
  inspiracao='Imagem da balança com o aplicativo ao lado (tela com composição corporal e gráfico de tendência).',
  cta='Mande este post para quem cuida do time na sua empresa',
  fonte='Site da fairjob (medições com tecnologia, bioimpedância e smartwatch). Sem número. Sem "por 48 horas" (não está no site).',
  validar='Quais dados o smartwatch e a bioimpedância registram de fato. Tela do aplicativo no motion é genérica, sem dados reais e sem peso na tela.',
  roteiro=[
   ('Slide 1 · capa', 'O número do dia não conta a história toda.\nO que a consulta olha é a tendência.', '', '', ''),
   ('Slide 2 · promessa (funciona sozinho)', 'Um número isolado não é diagnóstico.\nO que ajuda a cuidar é ver como ele se move ao longo das semanas.', '', '', ''),
   ('Slide 3 · bioimpedância', 'Bioimpedância\nMostra a composição corporal ao longo do tempo, e não um número solto.', '', '', 'Sem peso na tela.'),
   ('Slide 4 · smartwatch', 'Smartwatch\nAcompanha sono, atividade e frequência cardíaca entre uma consulta e outra.', '', '', 'Confirmar os dados que o aparelho registra.'),
   ('Slide 5 · na consulta', 'Na consulta, a conversa olha as últimas semanas.\nO profissional e a pessoa montam o plano juntos, com base na Medicina do Estilo de Vida, dentro do Escritório do Cuidado.', '', '', ''),
   ('Slide 6 · RH + convite', 'Nada disso vira vigilância. Os dados de cada pessoa ficam no atendimento, e o RH recebe só indicadores do grupo, anonimizados.\nMande este post para quem cuida do time na sua empresa.', '', '', 'Chamada única.'),
   (VIS, 'Carrossel 4:5, 6 slides, fundo creme/papel, Raleway. Capa e slide 3 com a composição da referência (balança e celular com uma linha de tendência), em formas lisas, sem peso na tela e sem dados reais. Linha de tendência em Tiffany e verde-azulado escuro (#2F6B64).', '', '', ''),
  ],
  legenda='''Um número isolado não é diagnóstico. O que a consulta olha é a tendência.

No Escritório do Cuidado, a bioimpedância mostra a composição corporal ao longo do tempo, e o smartwatch acompanha sono, atividade e frequência cardíaca entre uma consulta e outra.

Os dois entram na conversa com o profissional, que olha as últimas semanas e monta o plano com a pessoa, com base na Medicina do Estilo de Vida.

Nada disso vira vigilância. Os dados de cada pessoa ficam no atendimento, e o RH recebe só indicadores do grupo, anonimizados.

Mande este post para quem cuida do time na sua empresa.

#fairhealth #saudecorporativa #bioimpedancia #smartwatch #medicinadoestilodevida''',
  palavras='bioimpedância,smartwatch,composição corporal'),
 dict(id='D06', data=D(14), semana=3, bloco='9 · Esgotamento', eixo='Notícias + Produto', fmt=CARR,
  titulo='3 sinais de esgotamento no trabalho que a OMS descreve',
  sub='O cansaço constante não é fraqueza',
  inspiracao='Posts "Esgotamento emocional" (colagem sobre papel, destaque na palavra) e "Bournout em mulheres multitarefas" ("sinal de burnout e não de fraqueza").',
  cta='Comente CUIDADO (como funciona o Escritório do Cuidado)',
  fonte='OMS, CID-11: burnout como fenômeno ocupacional, resultado de estresse crônico no trabalho que não foi bem gerenciado, com três dimensões (exaustão, distanciamento mental ou cinismo, menor eficácia profissional). Conferir o texto no site da OMS. Guia "Saúde mental: o cuidado no dia a dia" (OMS, APA, IPq-USP). NR-01: gov.br/MTE. CVV 188.',
  validar='Conferir o texto da OMS no original e a redação sobre a NR-01. Revisão do Dr. Ronald ou da psicóloga (sem rótulo de diagnóstico).',
  roteiro=[
   ('Slide 1 · capa', '3 sinais de esgotamento no trabalho que a OMS descreve.\nO cansaço constante não é fraqueza.', '', '', ''),
   ('Slide 2 · contexto', 'A OMS trata o burnout como um fenômeno ligado ao trabalho: estresse crônico que não foi bem gerenciado.\nNão é falta de caráter, e não é fraqueza.', '', '', 'Conferir a redação no original da OMS.'),
   ('Slide 3 · Exaustão', 'Exaustão\nA sensação de que a energia acabou, mesmo depois de descansar.', '', '', ''),
   ('Slide 4 · Distanciamento', 'Distanciamento\nO trabalho passa a pesar mais: a pessoa se afasta, perde o interesse ou fica cética.', '', '', ''),
   ('Slide 5 · Eficácia', 'Menor eficácia\nA sensação de que, por mais que se esforce, o resultado não aparece.', '', '', ''),
   ('Slide 6 · o que o líder pode fazer', 'Rotular não ajuda. Perguntar ajuda: o que está pesando?\nSobrecarga, pouca autonomia e conflito estão entre os fatores de risco psicossocial que a NR-01 trata como de gestão.', '', '', ''),
   ('Slide 7 · produto + convite', 'No Escritório do Cuidado, psicólogo, médico e assistente social escutam e acompanham. O RH recebe só indicadores do grupo, anonimizados.\nQuer ver como funciona na sua empresa? Comente CUIDADO.\nPrecisa de ajuda agora? CVV, 188, 24 horas.', '', '', 'Chamada única; CVV em texto pequeno.'),
   (VIS, 'Fundo de papel creme com textura leve. Título em Raleway 800; a palavra em destaque (exaustão, distanciamento, eficácia) em Instrument Serif itálico, só ela. Marca-texto em Tiffany (#9FC5BD) atrás da palavra, no lugar do azul do post de referência. Colagem em preto e branco de uma pessoa cansada (banco) com o rabisco desenhado em verde-azulado escuro. Sem foto de rosto identificável.', '', '', ''),
  ],
  legenda='''3 sinais de esgotamento no trabalho que a OMS descreve. O cansaço constante não é fraqueza.

A OMS trata o burnout como um fenômeno ligado ao trabalho: estresse crônico que não foi bem gerenciado. Os três sinais que ela descreve são exaustão, distanciamento do trabalho e sensação de menor eficácia.

Para quem lidera, rotular alguém não ajuda. Perguntar o que está pesando ajuda. Sobrecarga, pouca autonomia e conflito estão entre os fatores de risco psicossocial que a NR-01 trata como de gestão, e a saúde mental no trabalho é parte disso.

No Escritório do Cuidado, psicólogo, médico e assistente social escutam e acompanham. O RH recebe só indicadores do grupo, anonimizados.

Se você ou alguém do seu time precisa de ajuda agora, o CVV atende 24 horas pelo 188.

Quer entender como funciona na sua empresa? Comente CUIDADO.

#fairhealth #saudementalnotrabalho #burnout #nr01 #saudecorporativa''',
  palavras='saúde mental no trabalho,burnout,esgotamento'),

 dict(id='D07', data=D(18), semana=3, bloco='9 · Esgotamento', eixo='Cultura + Produto', fmt=CARR,
  titulo='O que influencia a felicidade dos seus colaboradores?',
  sub='Sono, relações, contas e propósito: o que pesa e quem cuida de cada parte',
  inspiracao='Print "O que influencia sua saúde financeira" (controles deslizantes com percentuais) + legenda da Nina: "o que influencia a felicidade de seus colaboradores".',
  cta='Comente CUIDADO (como funciona o Escritório do Cuidado)',
  fonte='{{percentuais dos fatores que mais influenciam a felicidade + pesquisa e ano}}. Candidata: Mapa da Felicidade Real dos Brasileiros 2026 (Renata Rivetti e Instituto Ideia), já usado em 25/11: conferir se traz os fatores. Pilares da MEV: Cartilha do Escritório do Cuidado. Felicitologista: site da fairjob.',
  validar='Os percentuais e a fonte (sem eles, os controles deslizantes não têm posição e o slide 3 não sai). Não repetir os números da Geração Z de 25/11.',
  roteiro=[
   ('Slide 1 · capa', 'O que influencia a felicidade dos seus colaboradores?\nÀs vezes, a resposta está na rotina e não no cargo.', '', '', ''),
   ('Slide 2 · contexto', 'Felicidade no trabalho não é clima de festa. É um conjunto de coisas que a empresa pode enxergar e cuidar.', '', '', ''),
   ('Slide 3 · dado (controles deslizantes)', 'O que mais pesa\nSono e energia · {{%}}\nRelações · {{%}}\nContas em dia · {{%}}\nPropósito · {{%}}\nFonte: {{pesquisa, ano}}', '', '', 'Sem percentuais conferidos, o slide não sai. Os fatores podem mudar conforme a pesquisa.'),
   ('Slide 4 · sono e energia', 'Sono e energia\nSono reparador é um dos sete pilares da Medicina do Estilo de Vida. Quem dorme mal sente o dia inteiro.', '', '', ''),
   ('Slide 5 · relações e propósito', 'Relações e propósito\nSentir que pertence e que o trabalho faz sentido também são pilares da MEV, e é onde a escuta da liderança mais pesa.', '', '', ''),
   ('Slide 6 · contas', 'Contas em dia\nFim de ano aperta a conta de muita gente. No Escritório do Cuidado, o assistente social ajuda a olhar o que pesa fora do trabalho.', '', '', ''),
   ('Slide 7 · produto + convite', 'No Escritório do Cuidado, médico, psicólogo, assistente social e felicitologista cuidam de cada parte. O RH recebe só indicadores do grupo, anonimizados.\nQuer ver como funciona na sua empresa? Comente CUIDADO.', '', '', 'Chamada única.'),
   (VIS, 'Fundo off-white leve. No slide 3, controles deslizantes como no print: linha fina em Tiffany claro, marcador em verde-azulado escuro (um coração só se combinar com a marca; senão, uma bolinha), percentual à direita. Sem verde de outra paleta: o verde do print vira o nosso Tiffany e o verde-azulado escuro (#2F6B64). Um slide pequeno de rosca no fim do slide 3 não é necessário.', '', '', ''),
  ],
  legenda='''O que influencia a felicidade de quem trabalha com você? Sono, relações, contas e propósito entram na conta.

No carrossel, os fatores que mais pesam segundo {{pesquisa + ano}}. Vários são pilares da Medicina do Estilo de Vida: sono reparador, relações sociais, saúde mental e propósito. Outros, como a conta que aperta no fim do ano, pedem a escuta do serviço social.

No Escritório do Cuidado, médico, psicólogo, assistente social e felicitologista cuidam de cada parte, presencial ou remoto, com um plano individual feito com a pessoa. O RH recebe só indicadores do grupo, anonimizados.

Quer ver como funciona na sua empresa? Comente CUIDADO.

#fairhealth #saudecorporativa #felicidadenotrabalho #medicinadoestilodevida #gestaodepessoas''',
  palavras='felicidade de quem trabalha,Medicina do Estilo de Vida,saúde mental'),

 dict(id='P02', data=D(16), semana=3, bloco='9 · Esgotamento', eixo='Notícias + Cultura', fmt=REEL,
  titulo='Podcast (corte 2): o que o Butão ensina sobre felicidade no trabalho',
  sub='Segundo corte do vídeo do Seminário Internacional Mirix, com o Fernando Brancaccio',
  status='Pauta (reels intercalam o podcast e a Marília, decisão de 23/11)', resp='Nina (cortes e edição com /editar)',
  espec=ESP_REEL + ' Cortes do vídeo do seminário, recorte vertical em quem fala, nome na tela.',
  fio='Vem de: 14/12, os sinais de esgotamento. Leva para: 18/12, o que influencia a felicidade dos colaboradores.',
  visual='Mesmo formato do reel de 02/12: recorte 9:16 em quem fala, nome em Tiffany, legendas sempre, fundo Tiffany com o logo no fim. Sem logos da Mirix.',
  cta='Mande este reel para quem cuida de gente na sua empresa',
  fonte='Vídeo do seminário (BH Ao Vivo, YouTube y72CI2hTDpg, 29:54), transcrito palavra por palavra em 23/11. Matéria de 21/11/2026.',
  validar='Escolher os trechos na transcrição sem repetir os do reel de 02/12. Mesmas autorizações do S01 (BH Ao Vivo, Mirix, Fernando). Não usar: burnout de 2012 (08:34–09:02), índice 73,9 (13:13–13:58), telas e vinhetas da Mirix.',
  arquivos='Ainda sem pasta. Sugestão: instagram/posts/podcast-p02/',
  legenda='{{legenda depois de escolher os cortes, com a ig-caption e a ig-human}}',
  roteiro=[
   ('0 a 3 s', '{{frase de gancho do corte}}', '{{trecho com minutos}}', 'Recorte 9:16 em quem fala, nome na tela.', 'Tema sugerido: a Felicidade Interna Bruta do Butão e as 9 dimensões (o Fernando foi estudar a metodologia lá), ligando ao carrossel de 18/12.'),
   ('3 a 30 s', '{{2 ou 3 frases-chave na tela}}', '{{trechos com minutos}}', 'Mesmo recorte, texto na tela.', 'Escolher na transcrição de 23/11.'),
   ('30 a 36 s', 'Mande para quem cuida de gente na sua empresa.', '', 'Fundo Tiffany com o logo.', 'Chamada única.'),
   (VIS, 'Reel 9:16, 30 a 40 s, legendas sempre, áudio limpo a -14 LUFS, como o reel de 02/12.', '', '', ''),
  ],
  palavras='felicidade no trabalho,Felicidade Interna Bruta,Seminário Internacional Mirix'),
 dict(id='D09', data=D(21), semana=4, bloco='10 · Começar', eixo='Produto + Mercado', fmt=CARR,
  titulo='O que o RH recebe do Escritório do Cuidado?',
  sub='Um relatório de indicadores do grupo, anonimizados, sem o nome de ninguém',
  inspiracao='Post do case study (folha de relatório num fichário, com visão geral e três cartões de destaques).',
  cta='Comente CUIDADO (como funciona o Escritório do Cuidado)',
  fonte='Site da fairjob: "relatórios de tendências de saúde, anonimizados e agregados, no painel fairdata"; diagnóstico integrado no 1º mês e mensuração com ciclo de pesquisa fairdata. Programa de 4 meses (Nina, 13/11).',
  validar='O que o relatório do RH mostra de fato (fairdata). Mesma pendência do 04/11: não mostrar indicador que ainda não existe. Todos os números da folha são exemplo e vêm marcados assim.',
  roteiro=[
   ('Slide 1 · capa', 'O que o RH recebe do Escritório do Cuidado?\nIndicadores do grupo. Nunca de uma pessoa.', '', '', ''),
   ('Slide 2 · a folha', 'Exemplo de relatório\nVisão geral do grupo\nTrês destaques: {{indicador 1}} · {{indicador 2}} · {{indicador 3}}\n(dados de exemplo, sem números reais)', '', '', 'Marcar "dados de exemplo" na folha.'),
   ('Slide 3 · o que entra', 'O que entra\nIndicadores de tendência do grupo, anonimizados e agregados, no painel fairdata.', '', '', ''),
   ('Slide 4 · o que não entra', 'O que não entra\nNome, conversa de atendimento e histórico clínico de cada pessoa. O que é conversado fica no atendimento.', '', '', ''),
   ('Slide 5 · a jornada', 'Ao longo do programa de 4 meses\nNo 1º mês, diagnóstico integrado do grupo. Do 1º ao 4º mês, Escritório do Cuidado, com Medicina do Estilo de Vida, bioimpedância e smartwatch. No 4º mês, mensuração dos indicadores.', '', '', ''),
   ('Slide 6 · convite', 'Para que serve: o RH escolhe onde agir com base em evidência, e não em suposição.\nQuer ver um exemplo completo? Comente CUIDADO.', '', '', 'Chamada única.'),
   (VIS, 'Slide 2 é o centro do post: uma folha branca de relatório em perspectiva leve, sobre fundo neutro escuro ou pedra (sem o azul-bebê do post de referência), com visão geral e três cartões de destaque em Tiffany claro. Tudo em Raleway, ícones lineares, rodapé "dados de exemplo". Os demais slides, fundo creme, um bloco por slide.', '', '', ''),
  ],
  legenda='''O RH recebe um relatório do Escritório do Cuidado. Nele não há o nome de ninguém.

São indicadores do grupo, anonimizados e agregados, no painel fairdata. O que cada pessoa conta fica no atendimento.

No programa de quatro meses, o diagnóstico integrado do grupo acontece no primeiro mês. Do primeiro ao quarto mês, o Escritório do Cuidado atende, com a Medicina do Estilo de Vida, a bioimpedância e o smartwatch. No quarto mês, os indicadores são medidos de novo.

O objetivo é o RH escolher onde agir com base em evidência, e não em suposição.

Quer ver um exemplo completo? Comente CUIDADO e enviamos como funciona o Escritório do Cuidado.

#fairhealth #saudecorporativa #fairdata #gestaodepessoas #indicadoresdesaude''',
  palavras='indicadores do grupo,anonimizados,painel fairdata'),

 dict(id='D10', data=D(23), semana=4, bloco='10 · Começar', eixo='Produto', fmt=REEL,
  titulo='Janeiro está aí: por onde o cuidado começa na empresa',
  sub='Vídeo da Dra. Marília: conversa, proposta personalizada e implementação, num programa de 4 meses',
  status='Vídeo da Marília (reels intercalam o podcast e a Marília, decisão de 23/11)', resp='Dra. Marília (gravação) · Nina (edição com /editar)',
  espec=ESP_REEL + ' Dra. Marília para a câmera, num take; título, legendas e logo pelo fluxo /editar.',
  inspiracao='Fechamento do mês no mesmo estilo de motion de 04/11 (fio contínuo com pontos), mais a frase de apoio do post "Corporate wellness" (declaração curta, centralizada).',
  cta='Comente CUIDADO (como funciona o Escritório do Cuidado)',
  fonte='Executive Summary (entrada comercial: conversa, proposta, implementação) e site da fairjob (proposta personalizada, onboarding e primeiros atendimentos). Programa de 4 meses (Nina, 13/11). Sem diagnóstico gratuito, sem preço, sem prazo além do que está no site.',
  validar='A Marília grava: nome e CRM dela na tela (regras do CFM). Nada além do que está no site e em referencias.md. Resposta automática da palavra CUIDADO funcionando até 23/12.',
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

 dict(id='P03', data=D(30), semana=5, bloco='11 · Virada do ano', eixo='Notícias + Cultura', fmt=REEL,
  titulo='Podcast (corte 3): o cuidado começa pela escuta',
  sub='Terceiro corte do vídeo do Seminário Internacional Mirix, com o Dr. Ronald Maia Filho',
  status='Pauta (reels intercalam o podcast e a Marília, decisão de 23/11)', resp='Nina (cortes e edição com /editar)',
  espec=ESP_REEL + ' Cortes do vídeo do seminário, recorte vertical em quem fala, nome na tela.',
  fio='Vem de: 28/12, as 5 perguntas para o planejamento de 2027. Fecha o ano.',
  visual='Mesmo formato do reel de 02/12: recorte 9:16 em quem fala, nome em Tiffany, legendas sempre, fundo Tiffany com o logo no fim. Sem logos da Mirix.',
  cta='Mande este reel para quem cuida de gente na sua empresa',
  fonte='Vídeo do seminário (BH Ao Vivo, YouTube y72CI2hTDpg, 29:54), transcrito palavra por palavra em 23/11. Matéria de 21/11/2026.',
  validar='Escolher os trechos na transcrição sem repetir os do reel de 02/12. Mesmas autorizações do S01 (BH Ao Vivo, Mirix, Dr. Ronald, e o número do CRM dele na tela). Não usar: burnout de 2012 (08:34–09:02), índice 73,9 (13:13–13:58), telas e vinhetas da Mirix.',
  arquivos='Ainda sem pasta. Sugestão: instagram/posts/podcast-p03/',
  legenda='{{legenda depois de escolher os cortes, com a ig-caption e a ig-human}}',
  roteiro=[
   ('0 a 3 s', '{{frase de gancho do corte}}', '{{trecho com minutos}}', 'Recorte 9:16 em quem fala, nome na tela.', 'Tema sugerido: do Escritório do Paciente ao Escritório do Cuidado, e a pergunta "o que importa para você?" no fim de ano.'),
   ('3 a 30 s', '{{2 ou 3 frases-chave na tela}}', '{{trechos com minutos}}', 'Mesmo recorte, texto na tela.', 'Escolher na transcrição de 23/11.'),
   ('30 a 36 s', 'Mande para quem cuida de gente na sua empresa.', '', 'Fundo Tiffany com o logo.', 'Chamada única.'),
   (VIS, 'Reel 9:16, 30 a 40 s, legendas sempre, áudio limpo a -14 LUFS, como o reel de 02/12.', '', '', ''),
  ],
  palavras='o que importa para você,Escritório do Cuidado,decisão compartilhada'),
 dict(id='D13', data=D(28), semana=5, bloco='11 · Virada do ano', eixo='Mercado + Produto', fmt=CARR,
  titulo='5 perguntas para o RH levar ao planejamento de 2027',
  sub='Adesão, dados, prevenção, NR-01 e medição: o que perguntar antes de fechar o programa de saúde',
  inspiracao='Post "Corporate wellness = corporate success" (declaração curta e centralizada) no fechamento, e os números oficiais em destaque, sem a igualdade do post.',
  cta='Comente CUIDADO (como funciona o Escritório do Cuidado)',
  fonte='Números oficiais (referencias.md): menos 28% de absenteísmo (Harvard Business Review, 2022) e menos 22% de custos com saúde (SHRM, 2023). NR-01: gov.br/MTE (mesma conferência do 18/11). Programa de 4 meses (Nina, 13/11).',
  validar='Redação sobre a NR-01 e o PGR conferida no texto do MTE. Revisão do Dr. Ronald.',
  roteiro=[
   ('Slide 1 · capa', '5 perguntas para o RH levar ao planejamento de 2027.\nAntes de fechar o programa de saúde.', '', '', ''),
   ('Slide 2 · Adesão', 'Adesão\nQuantas pessoas usam o programa de saúde hoje? Programa que ninguém usa não chega a quem precisa.', '', '', ''),
   ('Slide 3 · Dados', 'Dados\nO que a empresa sabe sobre a saúde do grupo, sem expor ninguém? Indicadores anonimizados dizem onde agir.', '', '', ''),
   ('Slide 4 · Prevenção', 'Prevenção\nQuem cuida antes do afastamento? Cuidado perto do trabalho, com médico, psicólogo e assistente social, tira a barreira do tempo e do acesso.', '', '', ''),
   ('Slide 5 · NR-01', 'NR-01\nOs riscos psicossociais estão no radar da gestão? A norma pede que sejam gerenciados.', '', '', 'Conferir a redação no texto do MTE.'),
   ('Slide 6 · Medição + convite', 'Medição\nComo saber, no fim, se mudou alguma coisa? No programa de 4 meses, a mensuração acontece no 4º mês.\nOs estudos mostram o que vem quando a empresa cuida antes: menos 28% de absenteísmo (HBR, 2022) e menos 22% de custos com saúde (SHRM, 2023).\nQuer ver como funciona na sua empresa? Comente CUIDADO.', '', '', 'Chamada única. Fonte completa no rodapé.'),
   (VIS, 'Fundo creme/papel, um bloco de texto por slide, a palavra-chave de cada pergunta em Raleway 800 verde-azulado escuro. Slide 6 em Tiffany claro, com os dois números grandes, e a frase de fechamento centralizada e curta, como no post de referência. Sem numeração dos slides e sem slide-resumo.', '', '', ''),
  ],
  legenda='''5 perguntas para o RH levar ao planejamento de 2027, antes de fechar o programa de saúde.

Adesão: quantas pessoas usam o programa de saúde hoje? Dados: o que a empresa sabe sobre a saúde do grupo, sem expor ninguém? Prevenção: quem cuida antes do afastamento? NR-01: os riscos psicossociais estão no radar da gestão? Medição: como saber, no fim, se algo mudou?

Os estudos mostram o que vem quando a empresa cuida antes: menos 28% de absenteísmo (Harvard Business Review, 2022) e menos 22% de custos com saúde (SHRM, 2023).

No programa de quatro meses do Escritório do Cuidado, o diagnóstico vem no primeiro mês e a mensuração dos indicadores, no quarto.

Quer ver como funciona na sua empresa? Comente CUIDADO.

#fairhealth #saudecorporativa #gestaodepessoas #planejamento2027 #medicinadoestilodevida''',
  palavras='planejamento de 2027,programa de saúde,absenteísmo'),
]
POSTS.sort(key=lambda p: p['data'])

PENDENCIAS = [
 ('S01', 'Resolvida em 01/12 (Nina): autorizações de BH Ao Vivo, Mirix, Fernando e Dr. Ronald; CRM do Dr. Ronald na tela: CRM 87401. Reel editado (prévia v01).', 'Nina', 'Resolvida'),
 ('D02, D11', 'Fotos de banco com licença comercial (aérea de duas pessoas em poltronas; perfil olhando para o céu).', 'Nina', 'Aberta'),
 ('D03, D05', 'Quais dados o smartwatch e a bioimpedância registram. Direitos da imagem da capa do sono (da Nina). Revisão do Dr. Ronald no D03 (cita estudos).', 'Dr. Ronald e fairdata', 'Aberta'),
 ('D04, D10', 'Vídeos da Marília: data de gravação, nome e CRM dela na tela (CFM). Revisão do roteiro do sono pelo Dr. Ronald.', 'Dra. Marília, Dr. Ronald e Nina', 'Aberta'),
 ('D06', 'Conferir o texto da OMS (CID-11) sobre burnout e a redação sobre a NR-01. Revisão médica ou da psicóloga.', 'Comunicação e Dr. Ronald', 'Aberta'),
 ('D07', 'Percentuais e fonte dos fatores da felicidade (candidata: Mapa da Felicidade Real, já usado em 25/11).', 'Comunicação', 'Aberta'),
 ('P02, P03', 'Cortes 2 e 3 do podcast: escolher os trechos na transcrição de 23/11 (sem repetir o S01). Mesmas autorizações do S01 e o CRM do Dr. Ronald no corte 3.', 'Nina', 'Aberta'),
 ('D09', 'O que o relatório do RH mostra de fato (fairdata). Não mostrar indicador que ainda não existe.', 'Nina e fairdata', 'Aberta'),
 ('D10', 'Resposta automática da palavra CUIDADO funcionando até 23/12.', 'Comunicação', 'Aberta'),
 ('D13', 'Redação da NR-01 e do PGR conferida no texto do MTE. Revisão do Dr. Ronald.', 'Comunicação e Dr. Ronald', 'Aberta'),
]

DATAS = [
 (D(1), 'Dezembro começa; o corte 1 do podcast sai na quarta, 02/12 (o reel "Dezembro chegou" saiu na segunda, 30/11)'),
 (D(24), 'Véspera de Natal: post leve de agradecimento, sem promoção'),
 (D(25), 'Natal (feriado, sem post)'),
 (D(31), 'Réveillon (sem post, a menos que a Nina queira um agradecimento extra)'),
]
