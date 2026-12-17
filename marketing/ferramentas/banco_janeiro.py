# Banco de posts guardados para janeiro de 2027 (Nina, 10/12). Cada post mantém o texto já escrito; falta só definir a data.
# Para usar: copiar o bloco para o conteudo_posts_<mês>.py, dar a data e rodar o gerador de planilha.
# Instagram (ver as constantes REEL, CARR, FOTO, VIS no arquivo de destino) e LinkedIn (TXT, PRIM, DESE, CHAM, COM, TIME, FONTE).
import datetime as dt
D = lambda m, d: dt.date(2027, m, d)
REEL, CARR, FOTO = 'Reel', 'Carrossel', 'Foto única'
TXT = 'Texto'
VIS = 'Direção visual'
ESP_REEL = 'Reel 9:16 (1080 × 1920), 30 a 45 s, texto na tela desde o 1º quadro, legendas sempre. Capa 4:5 para a grade.'
PRIM, DESE, CHAM, COM, TIME, FONTE = ('Primeira linha (antes do "ver mais")', 'Desenvolvimento', 'Chamada (pergunta final)',
                                       'Primeiro comentário (da página, logo depois de publicar)', 'Para o time compartilhar', 'Fontes')
H3 = '#fairhealth #saudecorporativa #gestaodepessoas'

# data=None: sem data ainda.
# 17/12 (Nina): o corte 2 do podcast (P02, endividamento) está pronto e entregue; saiu de 23/12, que fica só com as boas festas.
# 17/12 (Nina): o vídeo da Dra. Marília "Janeiro está aí" (D10) também foi para janeiro; o 30/12 fica sem reel.
# 17/12 (Nina): o texto do LinkedIn sobre o Seminário Mirix (L06, de 02/12) também fica guardado para janeiro.
# 17/12 (Nina): o corte do seminário "do Escritório do Paciente ao Escritório do Cuidado" é o corte 3 (P03), editado na sessão local (prévia v01).
INSTAGRAM = [
 dict(id='D05', data=None, semana=2, bloco='8 · Sono e dados', eixo='Produto', fmt=CARR,
  titulo='O número do dia não conta a história toda',
  status='Texto v2 aprovado (10/12: foco na tendência e em "não é vigilância"; "consulta" trocada por "atendimento"); capa em prévia para aprovação',
  resp='Nina',
  sub='Bioimpedância e smartwatch: a tendência ao longo do programa entra no atendimento, e o RH só vê o grupo',
  inspiracao='Referências da Nina (10/12): balança de bioimpedância com o celular ao lado (capa), telas de aplicativo com cartões brancos e linha de tendência, corpo com etiquetas de dados e o atendimento com tablet. Só a estrutura: sem peso na tela, sem números de exemplo, sem azul, roxo ou rosa.',
  cta='Mande este post para quem cuida do time na sua empresa',
  fonte='Site da fairjob (anamnese e medições com tecnologia; Plano Individual do Cuidado; dados anonimizados e agregados para o RH no painel fairdata). Sem número.',
  validar='"O RH não vê a medição de ninguém": consequência de "anonimizados e agregados" (site); a Nina confirma se afirma assim. Direitos da foto da capa (balança, provavelmente gerada por IA): fica fora do repositório e entra no Canva por upload privado.',
  arquivos='Prévia da capa no rascunho da sessão (foto fora do repositório).',
  roteiro=[
   ('Slide 1 · capa', 'O número do dia não conta a história toda.\nO que o atendimento olha é a tendência.', '', 'Foto da balança de bioimpedância com o celular ao lado; no visor da balança, sem peso; na tela do celular, "Tendência · Composição corporal" com uma linha subindo, sem números. Marca-texto Tiffany em "história toda.".', ''),
   ('Slide 2 · um ponto e uma linha', 'Uma medição sozinha mostra um dia.\nA sequência mostra para onde a saúde está indo.', '', 'Dois cartões brancos: "um dia" com um ponto sozinho e "a sequência" com a linha.', 'Funciona sozinho.'),
   ('Slide 3 · bioimpedância', 'Bioimpedância\nMostra a composição corporal no atendimento. É o ponto de partida para acompanhar a evolução de cada pessoa ao longo do programa.', '', 'Silhueta neutra em Tiffany com etiquetas sem números (massa muscular, gordura corporal, água).', 'Sem peso nem números.'),
   ('Slide 4 · smartwatch', 'Smartwatch\nAcompanha a rotina entre um atendimento e outro. Os dados formam uma linha, e não um ponto solto.', '', 'Cartão com a linha das últimas semanas.', ''),
   ('Slide 5 · no atendimento', 'No atendimento, a conversa olha a linha, não o ponto.\nO profissional e a pessoa montam juntos o Plano Individual do Cuidado, pela Medicina do Estilo de Vida, dentro do Escritório do Cuidado.', '', 'Foto de pessoas em atendimento (banco com licença), com o cartão da linha por cima.', ''),
   ('Slide 6 · não é vigilância', 'Nada disso vira vigilância.\nOs dados de cada pessoa ficam no atendimento. O RH não vê a medição de ninguém.', '', '', 'Nina confirma a frase do RH.'),
   ('Slide 7 · o que chega ao RH + chamada', 'A tendência de cada pessoa fica com a equipe de saúde.\nA do grupo chega ao RH: relatórios anonimizados e agregados, no painel fairdata.\nMande este post para quem cuida do time na sua empresa.', '', 'Dois cartões: "cada pessoa" (a linha) e "o grupo" (barras agregadas, etiqueta "anonimizado").', 'Chamada única.'),
   (VIS, 'Carrossel 4:5, 7 slides, creme com o Tiffany em um ou outro slide, cartões brancos com sombra no estilo das telas de aplicativo, uma foto de pessoas (direção de 09/12). Linha de tendência em Tiffany com o último ponto em verde-azulado escuro (#2F6B64).', '', '', ''),
  ],
  legenda='''Uma medição sozinha mostra um dia. O que o atendimento olha é a tendência.

No Escritório do Cuidado, a bioimpedância mostra a composição corporal no atendimento, e o smartwatch acompanha a rotina entre um atendimento e outro. Ao longo do programa, os dados formam uma linha, e não um ponto solto.

No atendimento, o profissional olha essa linha com a pessoa, e os dois montam o Plano Individual do Cuidado, pela Medicina do Estilo de Vida.

Nada disso vira vigilância. Os dados de cada pessoa ficam no atendimento. O que chega ao RH é a tendência do grupo, em relatórios anonimizados e agregados, no painel fairdata.

Mande este post para quem cuida do time na sua empresa.

#fairhealth #saudecorporativa #bioimpedancia #smartwatch #medicinadoestilodevida''',
  palavras='bioimpedância,smartwatch,composição corporal'),
 dict(id='P03', data=None, semana=5, bloco='11 · Virada do ano', eixo='Notícias + Cultura', fmt=REEL,
  titulo='Podcast (corte 3): o cuidado começa pela escuta',
  sub='Terceiro corte do vídeo do Seminário Internacional Mirix, com o Dr. Ronald Maia Filho',
  status='Editado: prévia v03 em 17/12 (P03_mirix, 1min03; cartão do 0:50 só com a frase inteira, digitada letra por letra), para aprovação da Nina. Guardado para janeiro (Nina, 14/12); trechos aprovados em 17/12', resp='Nina (cortes e edição com /editar)',
  espec=ESP_REEL + ' Cortes do vídeo do seminário, recorte vertical em quem fala, nome na tela com o CRM.',
  fio='Era o reel que fechava dezembro; em janeiro, combinar com o primeiro carrossel do mês.',
  visual='Mesmo formato do S01 e do P02: recorte 9:16 em quem fala, capa sobre o vídeo, nome com o CRM, legendas sempre, fundo Tiffany com o logo no fim. Sem telas e vinhetas da Mirix.',
  cta='Mande este reel para quem cuida de gente na sua empresa',
  fonte='Vídeo do seminário (BH Ao Vivo, YouTube y72CI2hTDpg, 29:54): 07:52–08:06, 15:55–16:27, 16:34–16:42, 21:37–21:47.',
  validar='Mesmas autorizações do S01 (BH Ao Vivo, Mirix, Dr. Ronald, e o número do CRM dele na tela). Ficaram fora as falas de desfecho clínico sem fonte (07:30 e 16:43).',
  arquivos='instagram/posts/podcast-p03/ (README e legenda); edição em _CLAUDE/P03_mirix',
  legenda='''Ninguém conta o que importa para quem não confia. Por isso o cuidado na empresa começa pela escuta. Mande este reel para quem cuida de gente na sua empresa.

No Seminário Internacional Mirix, em Belo Horizonte, o Dr. Ronald Maia Filho contou como o Escritório do Paciente, criado para melhorar a experiência do paciente nas instituições de saúde, chegou às empresas com outro nome: Escritório do Cuidado.

A base é o cuidado centrado na pessoa. O atendimento começa pela pergunta "o que é importante para você hoje?" e segue a Medicina do Estilo de Vida, com um plano de cuidado individual para cada colaborador.

No programa da fairhealth, de 4 meses, o time tem médico, psicólogo, assistente social e felicitologista. As medições incluem a bioimpedância e os smartwatches.

#fairhealth #escritoriodocuidado #cuidadocentradonapessoa #saudecorporativa #gestaodepessoas''',
  roteiro=[
   ('0 a 4 s', 'Capa: "Você se abre com quem não confia?"', '"Você vai contar alguma coisa importante para alguém que você não confia? Não vai." (07:52)', 'Recorte 9:16 no Dr. Ronald, título sobre o vídeo.', 'Gancho é a própria pergunta dele.'),
   ('4 a 14 s', 'Nome: Dr. Ronald Maia Filho · Médico · CRM 87401', '"Muitas dessas informações são importantíssimas (...) plano de cuidado individualizado." (07:57)', 'Mesmo recorte, legendas.', ''),
   ('14 a 50 s', 'Legendas com Escritório do Paciente, Escritório do Cuidado, estilo de vida, olho no olho', '"surgiu um projeto que é o Escritório do Paciente (...) cuidado centrado na pessoa." (15:55–16:42)', 'Recorte 9:16 no Dr. Ronald.', 'Corta "e aí, de acordo com a sua pergunta".'),
   ('50 a 60 s', 'Cartão: "Nem sempre o que é importante para você é o que EU acho que é importante."', '"E nem sempre o que é importante para você (...) cada indivíduo tem sua cadeia de valores." (21:37)', 'Cartão creme por 3 s (o original mostra a vinheta da Mirix nos 2 primeiros); depois o recorte.', ''),
   ('60 a 63 s', 'Mande para quem cuida de gente na sua empresa.', '', 'Fundo Tiffany com o logo.', 'Chamada única.'),
  ],
  palavras='Escritório do Cuidado,cuidado centrado na pessoa,plano de cuidado'),
 dict(id='P02', data=None, semana=4, bloco='9 · Esgotamento', eixo='Notícias + Cultura', fmt=REEL,
  titulo='Podcast (corte 2): uma pessoa endividada não está bem',
  sub='Fernando Brancaccio no Seminário Internacional Mirix: bem-estar integral e a escuta do Escritório do Cuidado',
  status='Pronto: aprovado e entregue em 17/12 (P02_mirix final_v02, 1min17). Guardado para outra data (Nina, 17/12): o 23/12 fica só com as boas festas. Tema trocado em 17/12 (Nina): o Butão é métrica, assunto da fairdata, e fica guardado para ela.', resp='Nina (cortes e edição com /editar)',
  espec=ESP_REEL + ' Cortes do vídeo do seminário, recorte vertical no Fernando, nome na tela.',
  fio='Sem data. Em 23/12 viria depois do carrossel de 18/12 (felicidade dos colaboradores).',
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
 dict(id='D10', data=None, semana=5, bloco='10 · Começar', eixo='Produto', fmt=REEL,
  titulo='Janeiro está aí: por onde o cuidado começa na empresa',
  sub='Vídeo da Dra. Marília: conversa, proposta personalizada e implementação, num programa de 4 meses',
  status='Guardado para janeiro (Nina, 17/12): o 30/12 fica sem reel. Vídeo da Marília (reels intercalam o podcast e a Marília, decisão de 23/11). Remarcado de 23/12 para 30/12 (Nina, 14/12): fecha o ano apontando para janeiro', resp='Dra. Marília (gravação) · Nina (edição com /editar)',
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

]

LINKEDIN = [
 dict(id='L11', data=None, semana=4, bloco='Compreensão', fmt=TXT, eixo='Produto',
  titulo='Plano individualizado: o cuidado que cabe na vida de cada colaborador',
  sub='Como o plano nasce da escuta, como é acompanhado e o que o RH enxerga',
  validar='Descrição conforme o site (plano individual por dimensão da MEV, acompanhamento contínuo) e o Instagram de 16/10 e 03/11. O depoimento A1 já foi usado em 03/11; formato dos depoimentos com o Dr. Ronald (CFM) segue pendente. Imagem opcional: a arte do triângulo (plano de cuidado, saúde integral, qualidade de vida) do Instagram de 16/10, refeita em quadrado. Substitui os 7 pilares (Nina, 25/11: preferiu falar do plano individualizado).',
  roteiro=[
   (PRIM, 'Programa de saúde igual para todo mundo costuma durar pouco. O que dura é o plano que cabe na vida de cada pessoa.', '', '', ''),
   (DESE, 'No Escritório do Cuidado, cada colaborador sai do primeiro atendimento com um plano individualizado de cuidado. Ele nasce da escuta (o que importa para você?), é combinado com a pessoa, tem a Medicina do Estilo de Vida como base e cabe na rotina real. O cuidado continua entre um atendimento e outro, com bioimpedância e smartwatch, e o plano é revisto a cada retorno (depoimento A1). Para a empresa: quem tem um plano que cabe na rotina volta, e por isso adesão é o primeiro número a olhar. O RH vê o grupo em indicadores anonimizados, nunca o plano de alguém.', '', '', ''),
   (CHAM, 'O programa de saúde da sua empresa pergunta o que importa para cada pessoa?', '', '', 'Uma chamada só.'),
   (COM, 'Sem link neste post.', '', '', ''),
   (TIME, '"Um plano que não cabe na rotina vira culpa. Um que cabe vira hábito."', '', '', 'Só se o profissional concordar com a frase.'),
   (FONTE, 'Site da fairjob (Plano Individual do Cuidado por dimensão da MEV; acompanhamento contínuo), Instagram de 16/10 e de 03/11, depoimento A1 (instagram/depoimentos.md). Retorno de 96,1% (49 de 51 voltaram 2 vezes ou mais): relatório do Escritório do Cuidado de uma indústria química atendida, 01/01 a 23/11/2026, o mesmo do Instagram de 27/11 e do LinkedIn de 25/11. "Consulta" trocada por "atendimento" (Nina, 09/12).', '', '', ''),
  ],
  legenda='''Programa de saúde igual para todo mundo costuma durar pouco. O que dura é o plano que cabe na vida de cada pessoa.

No Escritório do Cuidado, cada colaborador sai do primeiro atendimento com um plano individualizado de cuidado. Ele nasce da escuta: a conversa começa com uma pergunta, o que importa para você?, e o plano é combinado com a pessoa, e não entregue pronto.

A base é a Medicina do Estilo de Vida, com o cuidado organizado pelos 7 pilares, como sono, alimentação, movimento, estresse e relações. E o plano cabe na rotina real. Pode ser dormir 30 minutos mais cedo ou almoçar longe da mesa. Como disse uma colaboradora atendida: "Não é aquela dieta impossível de fazer. É algo pra vida."

O cuidado não termina no atendimento. A bioimpedância e o smartwatch mostram como foram as últimas semanas, e a cada retorno, ao longo dos 4 meses do programa, o plano é revisto, no caminho rumo à saúde integral e à qualidade de vida.

Para a empresa, a consequência é prática: quem tem um plano que cabe na rotina volta. No relatório de uma indústria química atendida (janeiro a novembro de 2026), 96,1% de quem foi atendido voltou duas vezes ou mais. Por isso, adesão é o primeiro número que olhamos. E o RH enxerga o grupo em indicadores anonimizados, nunca o plano de ninguém.

O programa de saúde da sua empresa pergunta o que importa para cada pessoa?

#fairhealth #saudecorporativa #medicinadoestilodevida'''),
 dict(id='L09', data=None, semana=5, bloco='Confiança', fmt=TXT, eixo='Produto',
  titulo='Como levar o cuidado para a sua empresa em janeiro',
  sub='Conversa, proposta personalizada e implementação, para quem fecha o planejamento de 2027',
  validar='Página de contato do Escritório do Cuidado no ar até 21/12, com UTM do LinkedIn (sem diagnóstico gratuito). Semana do Natal: alcance menor. Só o que está no site: conversa, proposta personalizada, implementação. Sem preço e sem prazo além do que está no site.',
  roteiro=[
   (PRIM, 'Começar a cuidar do seu time em janeiro é mais simples do que parece.', '', '', ''),
   (DESE, 'Três passos: uma conversa para entender o time e o que pesa hoje; uma proposta personalizada, sob medida; implementação, com onboarding e primeiros atendimentos. O programa dura 4 meses: diagnóstico do grupo no 1º mês, Escritório do Cuidado do 1º ao 4º e mensuração dos indicadores no 4º.', '', '', ''),
   (CHAM, 'Se a saúde do time está nos planos de 2027, o link para falar com a gente está no primeiro comentário.', '', '', 'Uma chamada só (convite).'),
   (COM, 'Para conversar com a gente sobre o Escritório do Cuidado na sua empresa: https://www.fairhealth.com.br/?utm_source=linkedin&utm_medium=organico&utm_campaign=post-09 [CONFIRMAR o endereço antes de publicar]', '', '', ''),
   (TIME, '"Se você é de RH e está fechando o planejamento do ano, esse é um bom momento para conversarmos."', '', '', ''),
   (FONTE, 'Executive Summary (conversa, proposta, implementação), site da fairjob e programa de 4 meses (Nina, 13/11).', '', '', ''),
  ],
  legenda='''Começar a cuidar do seu time em janeiro é mais simples do que parece.

Nas últimas semanas, contamos aqui o que é o Escritório do Cuidado, como ele entra na rotina de quem trabalha e o que os números de uma indústria atendida mostram. Para levar isso à sua empresa, são três passos:

1. Uma conversa. Para entender o seu time, a rotina da empresa e o que mais pesa hoje.

2. Proposta personalizada. Um programa sob medida para o seu time.

3. Implementação. Onboarding e primeiros atendimentos, com acompanhamento do RH desde o início.

O programa dura quatro meses: diagnóstico do grupo no primeiro mês, Escritório do Cuidado do primeiro ao quarto mês, com Medicina do Estilo de Vida, bioimpedância e smartwatch, e mensuração dos indicadores no quarto.

Se a saúde do seu time está nos planos de 2027, o link para falar com a gente está no primeiro comentário.

#fairhealth #saudecorporativa #RH'''),

 dict(id='L06', data=None, semana=2, bloco='Atualidade', fmt=TXT, eixo='Notícias + Institucional',
  titulo='Seminário Mirix: a felicidade no trabalho pode ser medida',
  status='Guardado para janeiro (Nina, 17/12). Na programação de dezembro, era o LinkedIn de 02/12. Cópia: o texto original continua em conteudo_posts_linkedin_dezembro.py.',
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

]
