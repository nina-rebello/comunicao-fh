# Banco de posts guardados para janeiro de 2027 (Nina, 10/12). Cada post mantém o texto já escrito; falta só definir a data.
# Para usar: copiar o bloco para o conteudo_posts_<mês>.py, dar a data e rodar o gerador de planilha.
# Instagram (ver as constantes REEL, CARR, FOTO, VIS no arquivo de destino) e LinkedIn (TXT, PRIM, DESE, CHAM, COM, TIME, FONTE).
import datetime as dt
D = lambda m, d: dt.date(2027, m, d)
REEL, CARR, FOTO = 'Reel', 'Carrossel', 'Foto única'
TXT = 'Texto'
DOC = 'Documento PDF'
ORIG = 'Origem (post do Instagram)'
VIS = 'Direção visual'
PRIM, DESE, CHAM, COM, TIME, FONTE = ('Primeira linha (antes do "ver mais")', 'Desenvolvimento', 'Chamada (pergunta final)',
                                       'Primeiro comentário (da página, logo depois de publicar)', 'Para o time compartilhar', 'Fontes')
H3 = '#fairhealth #saudecorporativa #gestaodepessoas'

# data=None: sem data ainda.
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
 dict(id='D09', data=None, semana=4, bloco='10 · Começar', eixo='Produto + Mercado', fmt=CARR,
  titulo='O que o RH recebe do Escritório do Cuidado?',
  sub='Um relatório de indicadores do grupo, anonimizados, sem o nome de ninguém',
  inspiracao='Post do case study (folha de relatório num fichário, com visão geral e três cartões de destaques).',
  cta='Comente CUIDADO (como funciona o Escritório do Cuidado)',
  fonte='Site da fairjob: "relatórios de tendências de saúde, anonimizados e agregados, no painel fairdata"; diagnóstico integrado no 1º mês e mensuração com ciclo de pesquisa fairdata. Programa de 4 meses (Nina, 13/11).',
  validar='O que o relatório do RH mostra de fato (fairdata). Mesma pendência do 04/11: não mostrar indicador que ainda não existe. Todos os números da folha são exemplo e vêm marcados assim.',
  status='Guardado para janeiro (Nina, 14/12: o carrossel do sono entrou no lugar). Texto v2 (14/12) em aprovação: a folha do slide 2 usa as categorias do site (perfil de saúde, risco por área e faixa etária, evolução dos indicadores), sem números; chamada CUIDADO ajustada para "como funciona"',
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

 dict(id='L13', data=None, semana=5, bloco='Confiança', fmt=DOC, eixo='Produto',
  titulo='O que o RH recebe do Escritório do Cuidado',
  sub='O carrossel do Instagram como documento em PDF, com a pergunta sobre os indicadores do grupo',
  origem='Adaptação do carrossel "O que o RH recebe do Escritório do Cuidado?" (Instagram, data a definir), o post da semana de maior interesse para RH e CFO. Documento PDF com os mesmos slides.',
  validar='Guardado com o carrossel D09 (Nina, 14/12). Sai na segunda seguinte ao Instagram. Depende de o carrossel estar pronto e aprovado (hoje só tem o texto rascunho). O que o relatório do RH mostra de fato (fairdata): não mostrar indicador que ainda não existe. Última semana do ano: alcance menor.',
  roteiro=[
   (ORIG, 'Adaptação do carrossel "O que o RH recebe do Escritório do Cuidado?" (Instagram, data a definir), o post da semana de maior interesse para RH e CFO. Documento PDF com os mesmos slides.', '', '', 'LinkedIn não tem post novo: é o principal post do Instagram, adaptado.'),
   (PRIM, 'O RH recebe um relatório do Escritório do Cuidado. Nele não há o nome de ninguém.', '', '', ''),
   (DESE, 'São indicadores do grupo, anonimizados e agregados, no painel fairdata; o que cada pessoa conta fica no atendimento. No programa de 4 meses, o diagnóstico integrado do grupo acontece no 1º mês, o Escritório do Cuidado atende do 1º ao 4º, com MEV, bioimpedância e smartwatch, e no 4º mês os indicadores são medidos de novo. O objetivo é o RH escolher onde agir com base em evidência, e não em suposição.', '', '', ''),
   (CHAM, 'Que indicadores do grupo o RH da sua empresa recebe hoje?', '', '', 'Uma chamada só.'),
   (COM, 'Sem link neste post.', '', '', ''),
   (FONTE, 'Site da fairjob (relatórios anonimizados e agregados, painel fairdata); programa de 4 meses (Nina, 13/11).', '', '', ''),
  ],
  legenda='''O RH recebe um relatório do Escritório do Cuidado. Nele não há o nome de ninguém.

São indicadores do grupo, anonimizados e agregados, no painel fairdata. O que cada pessoa conta fica no atendimento.

No programa de quatro meses, o diagnóstico integrado do grupo acontece no primeiro mês. Do primeiro ao quarto mês, o Escritório do Cuidado atende, com a Medicina do Estilo de Vida, a bioimpedância e o smartwatch. No quarto mês, os indicadores são medidos de novo.

O objetivo é o RH escolher onde agir com base em evidência, e não em suposição.

Que indicadores do grupo o RH da sua empresa recebe hoje?

#fairhealth #saudecorporativa #fairdata'''),
]
