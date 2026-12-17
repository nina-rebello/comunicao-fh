// Programação de janeiro de 2027 (proposta de 17/12/2026, para aprovação da Nina).
// Temas a partir da pesquisa de tendências: marketing/reports/Tendências de janeiro 2027.md.
// Ritmo de dezembro: carrossel na segunda e na sexta, reel na quarta; LinkedIn toda segunda, adaptando o principal post da semana anterior.
// Reels do banco (banco_janeiro.py): D10 (Dra. Marília), P03 (Dr. Ronald), P02 (Fernando). O reel de 27/01 é novo (a gravar).
// d, formato, bloco, tipo, eixo, título curto (calendário), título, descrição, chamada
const POSTS = [
  [4, "carrossel", 1, "P", "Notícias", "Saúde mental não é tarefa para uma pessoa só", "Saúde mental não é tarefa para uma pessoa só",
    "Janeiro Branco 2027: se não é tarefa para uma pessoa só, quem divide o cuidado na empresa? Liderança, RH e o time do Escritório, ao lado do plano e do SESMT", "Mande para quem cuida de gente"],
  [6, "reel", 1, "P", "Produto", "Marília: por onde o cuidado começa", "Janeiro está aí: por onde o cuidado começa na empresa",
    "Vídeo da Dra. Marília (banco de janeiro, D10). Confirmar se foi gravado", "Comente CUIDADO"],
  [8, "carrossel", 1, "P", "Cultura", "Meta de janeiro, hábito de abril", "Meta de janeiro, hábito de abril",
    "Hábito depende de rotina e de acompanhamento, não de força de vontade. O programa de 4 meses começa em janeiro e mede no 4º mês, com bioimpedância e smartwatch", "Comente CUIDADO"],
  [11, "carrossel", 2, "P", "Mercado", "NR-1: o que continua valendo", "NR-1: o que o STF suspendeu e o que continua valendo",
    "A obrigação de gerenciar os riscos psicossociais segue; a punição está em discussão. O cuidado do dia a dia ao lado do SESMT. Conferir a decisão do STF na semana", "Salve para a conversa com a liderança"],
  [13, "reel", 2, "I", "Notícias", "Podcast: o cuidado começa pela escuta", "O cuidado começa pela escuta",
    "Podcast, corte 3: o Dr. Ronald e a passagem do Escritório do Paciente ao Escritório do Cuidado (P03, prévia v01)", "Mande para quem cuida de gente"],
  [15, "carrossel", 2, "P", "Produto", "O número do dia não conta a história toda", "O número do dia não conta a história toda",
    "A bioimpedância e o smartwatch ganham sentido no atendimento, com alguém que lê o dado com a pessoa (D05, reescrito sem relatório nem painel para o RH)", "Salve para levar ao seu time"],
  [18, "carrossel", 3, "P", "Mercado", "Engajado e estressado ao mesmo tempo", "Engajado e estressado ao mesmo tempo",
    "O retrato da Gallup sobre o Brasil (32% engajados, 45% com estresse diário) e o gestor no meio da pressão: o cuidado chega a quem cuida do time", "Mande para quem lidera um time"],
  [20, "reel", 3, "I", "Notícias", "Podcast: uma pessoa endividada não está bem", "Uma pessoa endividada não está bem",
    "Podcast, corte 2: Fernando Brancaccio e a escuta do Escritório do Cuidado (P02, pronto)", "Mande para quem cuida de gente"],
  [22, "carrossel", 3, "P", "Cultura", "A dívida aparece no sono antes do RH", "A dívida aparece no sono antes de aparecer no RH",
    "Dados da Serasa sobre dinheiro, sono e humor, e o papel da escuta e da assistente social no Escritório do Cuidado", "Mande para quem cuida das pessoas"],
  [25, "carrossel", 4, "P", "Cultura", "A semana mudou. O que cabe no tempo que voltou?", "A semana mudou. O que cabe no tempo que voltou?",
    "Primeiro mês cheio da escala 5x2: descanso, sono, movimento e convivência. Sem opinar sobre a lei", "Mande para quem cuida do time"],
  [27, "reel", 4, "P", "Produto", "Antes do 15º dia", "O que acontece antes do 15º dia de afastamento",
    "Reel novo, a gravar com alguém do time de saúde (nome e registro na tela): o que a escuta perto da pessoa percebe antes do afastamento", "Comente CUIDADO"],
  [29, "carrossel", 4, "P", "Notícias", "O que o número do INSS não mostra", "O que o número do INSS não mostra",
    "Vaga reativa: os afastamentos por saúde mental de 2026, se a Previdência divulgar até 28/01; se não, os 546.254 de 2025. O que acontece antes do 15º dia", "Comente CUIDADO"],
];
const LINKEDIN = [
  [4, "documento", "Planejamento", "Mercado", "5 perguntas para o RH (Insta, 28/12)", "5 perguntas para o RH levar ao planejamento de 2027",
    "O carrossel de 28/12 do Instagram, adaptado: documento em PDF e legenda do LinkedIn", "Pergunta: o que entra primeiro no planejamento de 2027?"],
  [11, "documento", "Atualidade", "Notícias", "Não é tarefa para uma pessoa só (Insta, 04/01)", "Saúde mental não é tarefa para uma pessoa só",
    "O carrossel de 04/01 do Instagram, adaptado: quem divide o cuidado na empresa", "Pergunta: quem divide o cuidado na sua empresa?"],
  [18, "documento", "Atualidade", "Mercado", "NR-1: o que continua valendo (Insta, 11/01)", "NR-1: o que o STF suspendeu e o que continua valendo",
    "O carrossel de 11/01 do Instagram, adaptado e conferido com a decisão mais recente do STF", "Pergunta: como a sua empresa olha os riscos psicossociais?"],
  [25, "documento", "Liderança", "Mercado", "Engajado e estressado (Insta, 18/01)", "Engajado e estressado ao mesmo tempo",
    "O carrossel de 18/01 do Instagram, adaptado para a liderança", "Pergunta: quem cuida de quem lidera?"],
];
const DATAS = { 1: "Ano-novo (feriado)", 28: "Provável dado do INSS de 2026", 31: "Dia de combate à hanseníase" };
const SEMANAS = [
  { n: 1, ini: 4, fim: 10, rotulo: "04 a 08/01", desc: "Não é tarefa para uma pessoa só. Abertura do Janeiro Branco com o lema de 2027, o vídeo da Dra. Marília sobre por onde o cuidado começa e a meta de janeiro que vira hábito em 4 meses. O LinkedIn adapta as 5 perguntas de 28/12." },
  { n: 2, ini: 11, fim: 17, rotulo: "11 a 15/01", desc: "O que a norma pede e o que a escuta faz. A NR-1 depois da decisão do STF, o corte 3 do podcast (o cuidado começa pela escuta) e o número do dia que só ganha sentido no atendimento. O LinkedIn adapta o Janeiro Branco." },
  { n: 3, ini: 18, fim: 24, rotulo: "18 a 22/01", desc: "Quem cuida de quem cuida. O retrato do brasileiro engajado e estressado, o corte 2 do podcast sobre dívida e a dívida que aparece no sono antes de chegar ao RH. O LinkedIn adapta a NR-1." },
  { n: 4, ini: 25, fim: 31, rotulo: "25 a 29/01", desc: "Antes do afastamento. O tempo que a nova jornada devolveu, um reel novo sobre o que acontece antes do 15º dia e, na sexta, os afastamentos de 2026 (vaga reativa). O LinkedIn adapta o engajado e estressado." },
];
module.exports = {
  mes: 0, ano: 2027, nomeMes: "Janeiro", periodo: "04/01 a 29/01", sub: "Janeiro Branco  ·  reels na quarta  ·  LinkedIn: segundas",
  gradeInicio: new Date(2027, 0, 4), semanasNaGrade: 4,
  objetivo: "Usar o lema do Janeiro Branco 2027, \"Saúde mental não é tarefa para uma pessoa só\", para mostrar que o cuidado se divide dentro da empresa. Os temas que chegam ao RH em janeiro (NR-1, afastamentos, nova jornada, dívida, gestor estressado e metas de ano novo) levam ao Escritório do Cuidado, ao lado do plano de saúde e do SESMT.",
  POSTS, LINKEDIN, DATAS, SEMANAS,
  painel: { titulo: "Para janeiro", itens: [
    "Aprovar a programação; depois, conteúdo e capa de cada post na ordem de sempre",
    "Reel da Dra. Marília (06/01): confirmar se foi gravado; trocar a Raleway pela Onest",
    "Reel do Dr. Ronald (13/01): aprovar a prévia v01",
    "Reel novo de 27/01: quem do time grava e quando",
    "NR-1 (11/01): conferir a decisão do STF na semana do post",
    "Carrossel do número do dia (15/01): reescrever o slide 7 e a legenda (sem relatório nem painel para o RH)",
    "Afastamentos (29/01): acompanhar a divulgação da Previdência (provável entre 27 e 29/01)",
    "Reserva para fevereiro: custo médico de 2027, canetas (com o chefe médico) e menopausa (março)",
  ] },
};
