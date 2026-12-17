// Programação de janeiro de 2027 (proposta de 17/12/2026, para aprovação da Nina).
// Temas a partir da pesquisa de tendências: marketing/reports/Tendências de janeiro 2027.md.
// 17/12 (Nina): quarta é da Dra. Marília (13, 20 e 27/01); o podcast vai para a segunda (18 e 25/01) e para 06/01, quando ela está de férias.
// Os temas de carrossel que saíram da segunda viraram vídeos da Marília (13 e 20/01). LinkedIn sempre na segunda (Nina, 17/12): no mesmo dia quando o carrossel do Instagram é de segunda; o carrossel de sexta vai para a segunda seguinte.
// d, formato, bloco, tipo, eixo, título curto (calendário), título, descrição, chamada
const POSTS = [
  [4, "carrossel", 1, "P", "Notícias", "Saúde mental não é tarefa para uma pessoa só", "Saúde mental não é tarefa para uma pessoa só",
    "Janeiro Branco 2027: se não é tarefa para uma pessoa só, quem divide o cuidado na empresa? Liderança, RH e o time do Escritório, ao lado do plano e do SESMT", "Mande para quem cuida de gente"],
  [6, "reel", 1, "I", "Notícias", "Podcast: o cuidado começa pela escuta", "O cuidado começa pela escuta",
    "Podcast, corte 3: o Dr. Ronald e a passagem do Escritório do Paciente ao Escritório do Cuidado (P03, pronto: final_v03). A Dra. Marília está de férias", "Mande para quem cuida de gente"],
  [8, "carrossel", 1, "P", "Cultura", "Meta de janeiro, hábito de abril", "Meta de janeiro, hábito de abril",
    "Hábito depende de rotina e de acompanhamento, não de força de vontade. O programa de 4 meses começa em janeiro e mede no 4º mês, com bioimpedância e smartwatch", "Comente CUIDADO"],
  [11, "carrossel", 2, "P", "Mercado", "NR-1: o que continua valendo", "NR-1: o que o STF suspendeu e o que continua valendo",
    "A obrigação de gerenciar os riscos psicossociais segue; a punição está em discussão. O cuidado do dia a dia ao lado do SESMT. Conferir a decisão do STF na semana", "Salve para a conversa com a liderança"],
  [13, "reel", 2, "P", "Cultura", "Marília: o tempo que a semana devolveu", "A semana mudou. O que cabe no tempo que voltou?",
    "Vídeo da Dra. Marília (era carrossel): primeiro mês da escala 5x2 e o que o tempo livre pode virar em descanso, sono, movimento e convivência. Sem opinar sobre a lei", "Mande para quem cuida do time"],
  [15, "carrossel", 2, "P", "Produto", "O número do dia não conta a história toda", "O número do dia não conta a história toda",
    "A bioimpedância e o smartwatch ganham sentido no atendimento, com alguém que lê o dado com a pessoa (D05, reescrito sem relatório nem painel para o RH)", "Salve para levar ao seu time"],
  [18, "reel", 3, "I", "Notícias", "Podcast: uma pessoa endividada não está bem", "Uma pessoa endividada não está bem",
    "Podcast, corte 2: Fernando Brancaccio e a escuta do Escritório do Cuidado (P02, pronto)", "Mande para quem cuida de gente"],
  [20, "reel", 3, "P", "Cultura", "Marília: a dívida tira o sono", "A dívida aparece no sono antes de aparecer no RH",
    "Vídeo da Dra. Marília (era carrossel): dinheiro, sono e humor, com os dados da Serasa, e a escuta do Escritório do Cuidado. Continua o podcast de segunda", "Mande para quem cuida das pessoas"],
  [22, "carrossel", 3, "P", "Mercado", "Engajado e estressado ao mesmo tempo", "Engajado e estressado ao mesmo tempo",
    "O retrato da Gallup sobre o Brasil (32% engajados, 45% com estresse diário) e o gestor no meio da pressão: o cuidado chega a quem cuida do time", "Mande para quem lidera um time"],
  [25, "reel", 4, "I", "Notícias", "Podcast: terceiro vídeo (a definir)", "Podcast: terceiro vídeo (a definir)",
    "Terceiro vídeo do podcast. No banco só há os cortes 2 e 3 (P02 e P03): confirmar com a Nina qual é o terceiro", "Mande para quem cuida de gente"],
  [27, "reel", 4, "P", "Produto", "Marília: o que vem antes do afastamento", "O afastamento não começa no dia do atestado",
    "Vídeo da Dra. Marília: os sinais que aparecem semanas antes e o que a escuta perto da pessoa percebe a tempo. Prepara a sexta, com os números do INSS", "Comente CUIDADO"],
  [29, "carrossel", 4, "P", "Notícias", "O que o número do INSS não mostra", "O que o número do INSS não mostra",
    "Vaga reativa: os afastamentos por saúde mental de 2026, se a Previdência divulgar até 28/01; se não, os 546.254 de 2025. O que acontece antes do 15º dia", "Comente CUIDADO"],
];
const LINKEDIN = [
  [4, "documento", "Atualidade", "Notícias", "Não é tarefa para uma pessoa só", "Saúde mental não é tarefa para uma pessoa só",
    "O carrossel do Instagram do mesmo dia, adaptado: quem divide o cuidado na empresa", "Pergunta: quem divide o cuidado na sua empresa?"],
  [11, "documento", "Atualidade", "Mercado", "NR-1: o que continua valendo", "NR-1: o que o STF suspendeu e o que continua valendo",
    "O carrossel do Instagram do mesmo dia, adaptado e conferido com a decisão mais recente do STF", "Pergunta: como a sua empresa olha os riscos psicossociais?"],
  [18, "documento", "Compreensão", "Produto", "O número do dia (Insta, 15/01)", "O número do dia não conta a história toda",
    "O carrossel de sexta, 15/01, adaptado: a bioimpedância e o smartwatch lidos no atendimento, com a pessoa", "Pergunta: quem lê os dados de saúde com a pessoa?"],
  [25, "documento", "Liderança", "Mercado", "Engajado e estressado (Insta, 22/01)", "Engajado e estressado ao mesmo tempo",
    "O carrossel de sexta, 22/01, adaptado para a liderança", "Pergunta: quem cuida de quem lidera?"],
];
const DATAS = { 1: "Ano-novo (feriado)", 28: "Provável dado do INSS de 2026", 31: "Dia de combate à hanseníase" };
const SEMANAS = [
  { n: 1, ini: 4, fim: 10, rotulo: "04 a 08/01", desc: "Não é tarefa para uma pessoa só. Abertura do Janeiro Branco com o lema de 2027, o corte 3 do podcast na quarta (a Dra. Marília está de férias) e a meta de janeiro que vira hábito em 4 meses. O LinkedIn adapta o Janeiro Branco no mesmo dia." },
  { n: 2, ini: 11, fim: 17, rotulo: "11 a 15/01", desc: "O que a norma pede e o que o tempo permite. A NR-1 depois da decisão do STF, a Dra. Marília sobre o tempo que a nova jornada devolveu e o número do dia que só ganha sentido no atendimento. O LinkedIn adapta a NR-1 no mesmo dia." },
  { n: 3, ini: 18, fim: 24, rotulo: "18 a 22/01", desc: "Dívida e pressão. O corte 2 do podcast na segunda, a Dra. Marília sobre a dívida que tira o sono na quarta e o retrato do brasileiro engajado e estressado na sexta. O LinkedIn de segunda adapta o número do dia (sexta, 15/01)." },
  { n: 4, ini: 25, fim: 31, rotulo: "25 a 29/01", desc: "Antes do afastamento. O terceiro vídeo do podcast na segunda, a Dra. Marília sobre o afastamento que não começa no dia do atestado e, na sexta, os afastamentos de 2026 (vaga reativa). O LinkedIn de segunda adapta o engajado e estressado (sexta, 22/01); o número do INSS vai para o LinkedIn de segunda, 01/02." },
];
module.exports = {
  mes: 0, ano: 2027, nomeMes: "Janeiro", periodo: "04/01 a 29/01", sub: "Marília na quarta  ·  LinkedIn: segundas",
  gradeInicio: new Date(2027, 0, 4), semanasNaGrade: 4,
  objetivo: "Usar o lema do Janeiro Branco 2027, \"Saúde mental não é tarefa para uma pessoa só\", para mostrar que o cuidado se divide dentro da empresa. Os temas que chegam ao RH em janeiro (NR-1, afastamentos, nova jornada, dívida, gestor estressado e metas de ano novo) levam ao Escritório do Cuidado, ao lado do plano de saúde e do SESMT.",
  POSTS, LINKEDIN, DATAS, SEMANAS,
  painel: { titulo: "Para janeiro", itens: [
    "Aprovar a programação; depois, conteúdo e capa de cada post na ordem de sempre",
    "Podcast: confirmar qual é o terceiro vídeo (25/01); no banco há o corte 3 (06/01) e o corte 2 (18/01)",
    "LinkedIn toda segunda (04, 11, 18 e 25/01 e 01/02, com o número do INSS): quem publica e quem compartilha até 9:00",
    "Dra. Marília: roteiros de 13, 20 e 27/01 e as datas de gravação (ela está de férias no começo do mês)",
    "NR-1 (11/01): conferir a decisão do STF na semana do post",
    "Carrossel do número do dia (15/01): reescrever o slide 7 e a legenda (sem relatório nem painel para o RH)",
    "Afastamentos (29/01): acompanhar a divulgação da Previdência (provável entre 27 e 29/01)",
    "Reserva: vídeo \"Janeiro está aí\" (D10), custo médico de 2027, canetas (com o chefe médico) e menopausa (março)",
  ] },
};
