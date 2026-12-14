# Cronograma do LinkedIn da fairhealth: 1 post por semana, de 25/11 a 30/12. Quartas até 09/12 (pedido da Nina, 24/11); a partir de 14/12,
# segundas, junto com o carrossel do Instagram (pedido da Nina, 10/12: a quarta fica só de reel).
# 14/12 (Nina): o Instagram trocou a ordem (sono em 18/12, felicidade em 21/12, "O que o RH recebe" no banco de janeiro). Em 28/12 o
# LinkedIn adapta a felicidade (L12); a adaptação do "O que o RH recebe" foi para o banco junto com o carrossel (L13).
# 25/11 (Nina): saiu o post "Entre a medicina do trabalho e o plano de saúde"; não contrapomos o Escritório à medicina do trabalho nem ao plano de saúde.
# Substitui o calendário de quintas do linkedin/README.md. Usado por gerar_cronograma_simples.py (modelo padrão):
#   python3 marketing/ferramentas/gerar_cronograma_simples.py marketing/Cronograma_Posts_LinkedIn_25-11_a_30-12.xlsx marketing/ferramentas/conteudo_posts_linkedin_dezembro.py
# Regras do LinkedIn (linkedin/README.md): a primeira frase se sustenta sozinha antes do "ver mais", link só no primeiro comentário,
# uma chamada por post (pergunta aberta ou convite), 3 hashtags no fim, sem emoji, sem travessão, "colaborador", "fairhealth" em minúsculas.
# Regras da marca (CLAUDE.md): sem diagnóstico gratuito, programa de 4 meses, MEV dentro do Escritório do Cuidado, bioimpedância e
# smartwatch ao falar de atendimento ou medição, número só com fonte, sem promessa clínica, sem preço, comunicação B2B.
import datetime as dt

D = lambda m, d: dt.date(2026, m, d)
TXT = 'Texto'
DOC = 'Documento PDF'
ORIG = 'Origem (post do Instagram)'
PRIM, DESE, CHAM, COM, TIME, FONTE = ('Primeira linha (antes do "ver mais")', 'Desenvolvimento', 'Chamada (pergunta final)',
                                       'Primeiro comentário (da página, logo depois de publicar)', 'Para o time compartilhar', 'Fontes')
H3 = '#fairhealth #saudecorporativa #gestaodepessoas'
# 10/12 (Nina): o LinkedIn de segunda NÃO tem post novo. Toda segunda adapta o principal post do Instagram (o que tiver mais a ver com RH e
# liderança), como documento em PDF (o mesmo carrossel) com a legenda adaptada. Os textos só do LinkedIn que sobraram foram para
# marketing/ferramentas/banco_janeiro.py.

POSTS = [
 dict(id='L06', data=D(12, 2), semana=2, bloco='Atualidade', fmt=TXT, eixo='Notícias + Institucional',
  titulo='Seminário Mirix: a felicidade no trabalho pode ser medida',
  sub='O que Fernando Brancaccio e Dr. Ronald Maia Filho apresentaram em Belo Horizonte, com a matéria do BH Ao Vivo',
  validar='Ok de Fernando e Dr. Ronald para o texto. Autorização da Mirix para citar o seminário. Conferir as 9 dimensões da Felicidade Interna Bruta na fonte original. Sem os 73,9 pontos da Clínica Mirix (dado de terceiro) e sem a história de burnout do Fernando. Combina com o reel do podcast (Instagram, 30/11 e 16/12).',
  roteiro=[
   (PRIM, 'Felicidade no trabalho não é sorte nem clima de festa. Dá para medir e dá para agir.', '', '', ''),
   (DESE, 'No Seminário Internacional Mirix (Belo Horizonte, 5 de novembro), Fernando Brancaccio mostrou como a percepção das pessoas vira indicador e o indicador vira decisão, com um questionário anônimo inspirado na Felicidade Interna Bruta do Butão (9 dimensões). O Dr. Ronald Maia Filho mostrou o outro lado: o cuidado começa por entender o que importa para a pessoa. Para o RH, a conclusão prática é medir o que importa e cuidar com a pessoa no centro, com indicadores do grupo, anonimizados, no lugar de opinião.', '', '', ''),
   (CHAM, 'Na sua empresa, a felicidade do time é medida ou só presumida?', '', '', 'Uma chamada só.'),
   (COM, 'Matéria completa do BH Ao Vivo (21/11/2026): https://bhaovivo.com.br/saude/mirix/especialistas-apresentam-metodologia-que-mede-a-felicidade/', '', '', 'Sem UTM (link de terceiro).'),
   (TIME, 'Fernando: "Percepção vira indicador, indicador vira decisão. Foi isso que levei ao seminário." Dr. Ronald: "Às vezes uma conversa resolve."', '', '', 'Conferir as frases com eles antes.'),
   (FONTE, 'BH Ao Vivo, 21/11/2026, sobre o Seminário Internacional Mirix (05/11/2026). Falas e conceitos parafraseados da matéria.', '', '', ''),
  ],
  legenda='''Felicidade no trabalho não é sorte nem clima de festa. Dá para medir e dá para agir.

No Seminário Internacional Mirix, em Belo Horizonte, no dia 5 de novembro, o Fernando Brancaccio e o Dr. Ronald Maia Filho apresentaram dois lados do mesmo caminho.

O Fernando mostrou como a percepção das pessoas pode virar indicador, e o indicador, decisão. A metodologia se inspira na Felicidade Interna Bruta do Butão, que olha o bem-estar além da renda, em nove dimensões, e inspirou um questionário anônimo para o ambiente corporativo. Ele não pergunta só se a pessoa está satisfeita com a empresa: procura saúde emocional, relações, condições financeiras, segurança e qualidade da gestão.

O Dr. Ronald mostrou o outro lado: o cuidado começa por entender o que importa para a pessoa, em vez de decidir sozinho o que é melhor para ela. É a pergunta que abre cada atendimento no Escritório do Cuidado, onde o plano é feito com a pessoa, pela Medicina do Estilo de Vida, com bioimpedância e smartwatch na rotina.

Para o RH, a conclusão prática é a mesma: medir o que importa e cuidar com a pessoa no centro. Indicadores do grupo, anonimizados, no lugar de opinião.

A matéria completa do BH Ao Vivo está no primeiro comentário.

Na sua empresa, a felicidade do time é medida ou só presumida?

#fairhealth #felicidadenotrabalho #gestaodepessoas'''),

 dict(id='L07', data=D(12, 9), semana=3, bloco='Compreensão', fmt=TXT, eixo='Produto',
  titulo='Como o cuidado entra na rotina sem atrapalhar o trabalho',
  sub='Tudo acontece no atendimento: a escuta, o plano e o acompanhamento, num programa de 4 meses',
  validar='Descrição conforme o site (jornada em 4 passos) e o programa de 4 meses (Nina, 13/11). Se o carrossel "Como funciona o cuidado na prática" (Instagram, 03/11) for refeito em quadrado, pode ir como documento em PDF.',
  roteiro=[
   (PRIM, 'Como o cuidado entra na rotina de uma empresa sem atrapalhar o trabalho?', '', '', ''),
   (DESE, 'Tudo acontece no atendimento (Nina, 10/12: a escuta e o acompanhamento fazem parte dele, não são etapas separadas): dentro da empresa ou a distância, presença semanal ou quinzenal conforme o porte, plantões alternados de médico, psicólogo, assistente social e felicitologista. Começa pela escuta (o que importa para você?), gera o plano individual pela Medicina do Estilo de Vida e segue com o acompanhamento a cada retorno, com bioimpedância no atendimento e smartwatch entre um atendimento e outro. No programa de 4 meses: diagnóstico do grupo no 1º mês, mensuração no 4º. O RH recebe só indicadores do grupo, anonimizados.', '', '', ''),
   (CHAM, 'O que mais dificulta o cuidado com a saúde no dia a dia da sua empresa?', '', '', 'Uma chamada só.'),
   (COM, 'Sem link neste post.', '', '', ''),
   (TIME, '"Tudo acontece no atendimento, e ele começa por ouvir."', '', '', ''),
   (FONTE, 'Site da fairjob (página fairhealth) e referencias.md. Sem números.', '', '', ''),
  ],
  legenda='''Como o cuidado entra na rotina de uma empresa sem atrapalhar o trabalho?

No Escritório do Cuidado, tudo acontece no atendimento: dentro da empresa ou a distância, com presença semanal ou quinzenal, conforme o porte da empresa. Médico, psicólogo, assistente social e felicitologista atendem em plantões alternados.

O atendimento começa pela escuta. Rotina, trabalho, o que pesa. E a pergunta que guia tudo: o que importa para você?

Dali sai um plano individual, feito com a pessoa, com base nos 7 pilares da Medicina do Estilo de Vida, como sono, alimentação, movimento, estresse e relações.

E o acompanhamento segue a cada retorno. A bioimpedância entra no atendimento, e o smartwatch mostra como foram as semanas entre um atendimento e outro.

No programa de 4 meses, isso começa por um diagnóstico do grupo no 1º mês e termina com a mensuração dos indicadores no 4º. O RH acompanha o que muda no grupo, com indicadores anonimizados. Nenhum dado individual sai do atendimento.

Para a empresa, o cuidado passa a acontecer no meio da rotina, e não apesar dela.

O que mais dificulta o cuidado com a saúde no dia a dia da sua empresa?

#fairhealth #saudecorporativa #RH
'''),

 dict(id='L08', data=D(11, 25), semana=1, bloco='Confiança', fmt='Foto única', eixo='Cases',
  titulo='O primeiro resultado é adesão: como ler o relatório do Escritório do Cuidado',
  sub='A arte do relatório (post do Instagram de 27/11) com o texto para o CFO e o RH: indústria química atendida, janeiro a novembro de 2026',
  validar='Os sócios liberam os dados de cliente (decisão de 30/10); o nome Chemitec fica de fora ("uma indústria química atendida"), como no Instagram de 27/11. Mesma base do relatório conferido pela Nina em 23/11. Passou para 25/11 a pedido da Nina (24/11), trocando de data com o L05.',
  roteiro=[
   ('Imagem', 'A arte do relatório do Instagram de 27/11 (1080 × 1350): linkedin/posts/relatorio-case/relatorio-linkedin.png', '', '', 'A mesma do Instagram.'),
   (PRIM, 'Programa de bem-estar que ninguém usa é custo, não cuidado. Por isso, o primeiro número que o CFO e o RH deveriam olhar é a adesão.', '', '', ''),
   (DESE, 'Relatório de uma indústria química atendida (01/01 a 23/11/2026, indicadores baseados no modelo Quintuple Aim, IHI), número a número: 92,7% de adesão (51 de 55 ativos); 96,1% de retorno (49 de 51), "vir uma vez pode ser curiosidade, voltar é sinal de que o cuidado fez sentido"; 210 atendimentos, mais de 4 por pessoa; 94,3% presenciais; médico, psicólogo, felicitologista e assistente social, bioimpedância e 48 smartwatches. O RH recebe só indicadores do grupo.', '', '', ''),
   (CHAM, 'Na sua empresa, qual indicador mostra hoje se o programa de saúde está sendo usado?', '', '', 'Uma chamada só.'),
   (COM, 'Sem link neste post.', '', '', ''),
   (TIME, '"Voltar é o número de que mais me orgulho este ano."', '', '', ''),
   (FONTE, 'Relatório do Escritório do Cuidado de uma indústria química atendida, 01/01 a 23/11/2026 (indicadores baseados no modelo Quintuple Aim, IHI). Sempre agregado; sem gênero (veio vazio).', '', '', ''),
  ],
  legenda='''Programa de bem-estar que ninguém usa é custo, não cuidado. Por isso, o primeiro número que o CFO e o RH deveriam olhar é a adesão.

Este é o relatório do Escritório do Cuidado de uma indústria química que atendemos, de janeiro a novembro de 2026, com indicadores baseados no modelo Quintuple Aim, do Institute for Healthcare Improvement. E o que cada número diz para quem decide:

→ 92,7% de adesão: 51 de 55 colaboradores ativos foram atendidos. O cuidado chegou a quase todo o time.
→ 96,1% de retorno: 49 das 51 pessoas voltaram para dois ou mais atendimentos. Vir uma vez pode ser curiosidade. Voltar é sinal de que o cuidado fez sentido.
→ 210 atendimentos, mais de quatro por pessoa. Uso contínuo, mês a mês, e não um evento isolado.
→ 94,3% presenciais, dentro da empresa. Tempo e acesso deixam de ser barreira.
→ Médico, psicólogo, felicitologista e assistente social no mesmo lugar, com bioimpedância nas consultas e 48 smartwatches acompanhando a rotina.

Tudo isso chega ao RH como indicador do grupo, agregado e anonimizado. Nunca o que cada pessoa contou no atendimento.

Na sua empresa, qual indicador mostra hoje se o programa de saúde está sendo usado?

#fairhealth #saudecorporativa #gestaodepessoas'''),

 dict(id='L11', data=D(12, 14), semana=3, bloco='Compreensão', fmt=DOC, eixo='Produto',
  titulo='Como o cuidado entra na rotina sem atrapalhar o trabalho',
  sub='O carrossel do Instagram de 11/12 como documento em PDF, com a legenda adaptada para o LinkedIn',
  origem='Adaptação do carrossel "Cuidado na rotina" (Instagram, 11/12). Documento PDF: os mesmos 6 slides 4:5 (instagram/posts/cuidado-na-rotina/), título do documento "Como o cuidado entra na rotina sem atrapalhar o trabalho".',
  validar='Aprovação do carrossel do Instagram (Nina). Gerar o PDF com instagram/ferramentas/pdf.mjs. O texto de 09/12 (L07) já falou do tema: a legenda de 14/12 é nova e curta, e o documento traz o visual. Dados de cliente liberados pelos sócios.',
  roteiro=[
   (ORIG, 'Adaptação do carrossel "Cuidado na rotina" (Instagram, 11/12). Documento PDF: os mesmos 6 slides 4:5 (instagram/posts/cuidado-na-rotina/), título do documento "Como o cuidado entra na rotina sem atrapalhar o trabalho".', '', '', 'LinkedIn não tem post novo: é o principal post do Instagram, adaptado.'),
   (PRIM, 'O cuidado que dura é o que entra na rotina da empresa sem atrapalhar o trabalho.', '', '', ''),
   (DESE, 'Tudo acontece no atendimento: dentro da empresa ou a distância, com presença semanal ou quinzenal e médico, psicólogo, assistente social e felicitologista em plantões alternados. Começa pela escuta (o que importa para você?), vira um plano individual pela MEV, e a cada retorno o acompanhamento segue, com bioimpedância no atendimento e smartwatch entre um atendimento e outro. Programa de 4 meses; o RH recebe indicadores anonimizados. Prova: 96,1% de retorno numa indústria química atendida.', '', '', ''),
   (CHAM, 'O que mais dificulta o cuidado com a saúde no dia a dia da sua empresa?', '', '', 'Uma chamada só.'),
   (COM, 'Sem link neste post.', '', '', ''),
   (FONTE, 'Site da fairjob; programa de 4 meses (Nina, 13/11); relatório de uma indústria química atendida, 01/01 a 23/11/2026.', '', '', ''),
  ],
  legenda='''O cuidado que dura é o que entra na rotina da empresa sem atrapalhar o trabalho.

No Escritório do Cuidado, tudo acontece no atendimento: dentro da empresa ou a distância, com presença semanal ou quinzenal. Médico, psicólogo, assistente social e felicitologista atendem em plantões alternados.

Ele começa pela escuta e pela pergunta que guia tudo: o que importa para você? Dali sai um plano individual, feito com a pessoa, com base nos 7 pilares da Medicina do Estilo de Vida. A cada retorno o acompanhamento continua, com a bioimpedância no atendimento e o smartwatch mostrando as semanas entre um atendimento e outro.

No programa de 4 meses, o diagnóstico do grupo vem no 1º mês e a mensuração dos indicadores, no 4º. O RH acompanha o grupo em indicadores anonimizados, e nenhum dado individual sai do atendimento.

Numa indústria química atendida, 96,1% das pessoas atendidas voltaram para dois ou mais atendimentos (49 de 51, relatório do Escritório do Cuidado, 01/01 a 23/11/2026).

O que mais dificulta o cuidado com a saúde no dia a dia da sua empresa?

#fairhealth #saudecorporativa #escritoriodocuidado'''),
 dict(id='L10', data=D(12, 21), semana=4, bloco='Atualidade', fmt=DOC, eixo='Notícias + Produto',
  titulo='O cansaço constante não é fraqueza: 3 sinais de esgotamento que a OMS descreve',
  sub='O carrossel do Instagram de 14/12 como documento em PDF, com o olhar do gestor',
  origem='Adaptação do carrossel "3 sinais de esgotamento no trabalho que a OMS descreve" (Instagram, 14/12), o post da semana mais ligado a RH e liderança. Documento PDF com os mesmos slides.',
  validar='Aprovação do carrossel do Instagram (texto v2, 10/12). Texto da OMS (CID-11) e da NR-01 conferidos nos originais. Revisão do Dr. Ronald ou da psicóloga (sem rótulo de diagnóstico). Semana do Natal: alcance menor.',
  roteiro=[
   (ORIG, 'Adaptação do carrossel "3 sinais de esgotamento no trabalho que a OMS descreve" (Instagram, 14/12), o post da semana mais ligado a RH e liderança. Documento PDF com os mesmos slides.', '', '', 'LinkedIn não tem post novo: é o principal post do Instagram, adaptado.'),
   (PRIM, 'O cansaço constante não é fraqueza. A OMS descreve 3 sinais de esgotamento ligados ao trabalho.', '', '', ''),
   (DESE, 'A CID-11 trata o burnout como fenômeno ocupacional (estresse crônico no trabalho que não foi bem gerenciado), com três sinais: exaustão, distância mental do trabalho e eficácia profissional reduzida. Rotular não ajuda; perguntar o que está pesando ajuda. Sobrecarga, pouco controle e conflitos entram nos fatores de risco psicossocial da NR-01. O Escritório do Cuidado escuta e acompanha, ao lado do SST e do plano de saúde; o RH recebe só indicadores do grupo. CVV 188.', '', '', ''),
   (CHAM, 'Na sua empresa, o gestor sabe o que fazer ao perceber esses sinais?', '', '', 'Uma chamada só.'),
   (COM, 'Sem link neste post.', '', '', ''),
   (FONTE, 'OMS, CID-11 (burnout como fenômeno ocupacional); NR-01 (gov.br/MTE); CVV 188.', '', '', ''),
  ],
  legenda='''O cansaço constante não é fraqueza. A OMS descreve 3 sinais de esgotamento ligados ao trabalho.

Na CID-11, a Organização Mundial da Saúde trata o burnout como um fenômeno ocupacional: o resultado de estresse crônico no trabalho que não foi bem gerenciado. Os três sinais são a exaustão, a distância mental do trabalho (com negativismo ou cinismo) e a eficácia profissional reduzida.

Para quem lidera, rotular alguém não ajuda. Perguntar o que está pesando ajuda. Sobrecarga, pouco controle sobre o próprio trabalho e conflitos estão entre os fatores de risco psicossocial que a NR-01 inclui no gerenciamento de riscos da empresa. A saúde mental no trabalho entra nessa conta.

No Escritório do Cuidado, psicólogo, médico e assistente social escutam e acompanham cada pessoa, com bioimpedância e smartwatch no atendimento, ao lado do SST e do plano de saúde. O RH recebe só indicadores do grupo, anonimizados.

Se você ou alguém do seu time precisa de ajuda agora, o CVV atende 24 horas pelo 188.

Na sua empresa, o gestor sabe o que fazer ao perceber esses sinais?

#fairhealth #saudementalnotrabalho #gestaodepessoas'''),
 dict(id='L12', data=D(12, 28), semana=5, bloco='Compreensão', fmt=DOC, eixo='Cultura + Produto',
  titulo='O que influencia a felicidade dos colaboradores',
  sub='O carrossel do Instagram de 21/12 como documento em PDF, com a pergunta para o RH',
  origem='Adaptação do carrossel "O que influencia a felicidade dos seus colaboradores?" (Instagram, 21/12), o post da semana mais ligado a RH e liderança. Documento PDF com os mesmos slides (instagram/posts/felicidade-colaboradores/).',
  validar='Aprovação do carrossel do Instagram (desenhado, em aprovação). Entrou no lugar do "O que o RH recebe", que foi para o banco de janeiro (Nina, 14/12). Última semana do ano: alcance menor.',
  roteiro=[
   (ORIG, 'Adaptação do carrossel "O que influencia a felicidade dos seus colaboradores?" (Instagram, 21/12), o post da semana mais ligado a RH e liderança. Documento PDF com os mesmos slides.', '', '', 'LinkedIn não tem post novo: é o principal post do Instagram, adaptado.'),
   (PRIM, 'O que influencia a felicidade dos colaboradores? Muitas vezes, a resposta está na rotina, e não no cargo.', '', '', ''),
   (DESE, 'Felicidade no trabalho não é clima de festa: sono, relações, sentido do trabalho e a conta que aperta no fim do ano. Vários desses pontos estão entre os 7 pilares da MEV; as finanças pedem a escuta do serviço social. No Escritório do Cuidado, médico, psicólogo, assistente social e felicitologista cuidam de cada parte, com bioimpedância e smartwatch no atendimento, ao longo dos 4 meses do programa. O RH recebe só indicadores do grupo.', '', '', ''),
   (CHAM, 'Na sua empresa, qual desses pontos o RH já consegue enxergar?', '', '', 'Uma chamada só.'),
   (COM, 'Sem link neste post.', '', '', ''),
   (FONTE, 'Site da fairjob (equipe do Escritório do Cuidado, 7 pilares da MEV, dados anonimizados para o RH); programa de 4 meses (Nina, 13/11).', '', '', ''),
  ],
  legenda='''O que influencia a felicidade dos colaboradores? Muitas vezes, a resposta está na rotina, e não no cargo.

Felicidade no trabalho não é clima de festa. É um conjunto de coisas que a empresa pode enxergar e cuidar: o sono, as relações, o sentido do trabalho e até a conta que aperta no fim do ano.

Vários desses pontos estão entre os 7 pilares da Medicina do Estilo de Vida, como o sono reparador, os relacionamentos e o propósito. Outros, como as finanças em casa, pedem a escuta do serviço social.

No Escritório do Cuidado, médico, psicólogo, assistente social e felicitologista cuidam de cada parte, com bioimpedância e smartwatch no atendimento e um plano individual feito com a pessoa ao longo dos 4 meses do programa. O RH recebe só indicadores do grupo, anonimizados.

Na sua empresa, qual desses pontos o RH já consegue enxergar?

#fairhealth #felicidadenotrabalho #gestaodepessoas'''),
]
POSTS.sort(key=lambda p: p['data'])
