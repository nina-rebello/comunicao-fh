// Programação de dezembro de 2026. Reels sempre na quarta (desde 23/11), intercalando o podcast do Seminário Mirix e os vídeos da Dra. Marília (23/11).
// O reel "Dezembro chegou" saiu em 30/11 (novembro); 02/12 é o corte 1 do podcast. Ordem e datas iguais a ferramentas/conteudo_posts_dezembro.py.
// 17/12: novo corte do seminário em 30/12 (do Escritório do Paciente ao Escritório do Cuidado).
// 17/12: atualizado com as mudanças de 14, 15 e 17/12 (sono em 16/12, pedido de demissão em 21/12, boas festas em 23/12, Marília e cortes 2 e 3 do podcast em janeiro).
// d, formato, bloco, tipo, eixo, título curto (calendário), título, descrição, chamada
const POSTS = [
  [2, "reel", 7, "I", "Notícias", "Podcast: a pergunta que muda o cuidado", "A pergunta que muda o cuidado",
    "Podcast, corte 1: o Dr. Ronald Maia Filho no Seminário Mirix e o cuidado centrado na pessoa", "Mande para quem cuida de gente"],
  [4, "foto", 7, "P", "Produto", "Todo mundo precisa de alguém por perto", "Todo mundo precisa de alguém por perto",
    "Escuta, clareza e um plano possível, dentro da empresa", "Mande para quem cuida das pessoas"],
  [7, "carrossel", 8, "P", "Cultura", "Seu sono virou nota no relógio", "Seu sono virou nota no relógio. Por que o cansaço continua?",
    "O relógio é o ponto de partida; a causa aparece no cuidado", "Salve para levar ao seu time"],
  [11, "carrossel", 8, "P", "Produto", "Como o cuidado entra na rotina", "Como o cuidado entra na rotina sem atrapalhar o trabalho",
    "O atendimento dentro da empresa: a escuta, o plano individual, o acompanhamento e o programa de 4 meses", "Mande para quem cuida do time"],
  [14, "carrossel", 9, "P", "Notícias", "3 sinais de esgotamento que a OMS descreve", "3 sinais de esgotamento no trabalho que a OMS descreve",
    "O cansaço constante não é fraqueza. O que o líder pode fazer e onde pedir ajuda", "Salve para a conversa com a liderança"],
  [16, "reel", 8, "P", "Cultura", "Marília: acordar toda hora", "Acordar toda hora: você dorme, mas não descansa",
    "Vídeo da Dra. Marília: por que oito horas na cama nem sempre são oito horas de descanso", "Mande para quem cuida do time"],
  [18, "carrossel", 9, "P", "Cultura", "O que influencia a felicidade dos colaboradores?", "O que influencia a felicidade dos seus colaboradores?",
    "Sono, relações, propósito e contas: o que pesa e quem cuida de cada parte", "Mande para quem cuida das pessoas"],
  [21, "carrossel", 10, "P", "Mercado", "Por que as pessoas pedem demissão?", "Por que as pessoas pedem demissão?",
    "O que 53.692 pessoas que pediram demissão contaram ao Ministério do Trabalho, e o que a empresa pode cuidar", "Comente CUIDADO"],
  [23, "foto", 10, "I", "Institucional", "Boas festas do time fair", "Boas festas do time fair",
    "Uma pausa de fim de ano para quem cuida de gente. Sem promoção", "nenhuma (post de agradecimento)"],
  [28, "carrossel", 11, "P", "Mercado", "5 perguntas para o RH levar ao planejamento de 2027", "5 perguntas para o RH levar ao planejamento de 2027",
    "Escuta, tempo, rotina, prevenção e NR-01: o que perguntar antes de fechar o programa de saúde", "Comente CUIDADO"],
  [30, "reel", 11, "I", "Institucional", "Do Escritório do Paciente ao Escritório do Cuidado", "Do Escritório do Paciente ao Escritório do Cuidado",
    "Podcast: corte do Seminário Mirix sobre a passagem do Escritório do Paciente ao Escritório do Cuidado (em edição)", "Mande para quem cuida de gente"],
];
const LINKEDIN = [
  [2, "texto", "Atualidade", "Notícias", "Seminário Mirix: a felicidade pode ser medida", "Seminário Mirix: a felicidade no trabalho pode ser medida",
    "O que Fernando Brancaccio e Dr. Ronald Maia Filho apresentaram em Belo Horizonte, com a matéria do BH Ao Vivo no primeiro comentário", "Pergunta: a felicidade do time é medida ou só presumida?"],
  [9, "texto", "Compreensão", "Produto", "Como o cuidado entra na rotina", "Como o cuidado entra na rotina sem atrapalhar o trabalho",
    "Escuta, atendimento, plano e acompanhamento, num programa de 4 meses", "Pergunta: o que mais dificulta o cuidado na sua empresa?"],
  [14, "documento", "Compreensão", "Produto", "Cuidado na rotina (carrossel do Insta, 11/12)", "Como o cuidado entra na rotina sem atrapalhar o trabalho",
    "O carrossel de 11/12 do Instagram, adaptado: documento em PDF e legenda do LinkedIn", "Pergunta: o que mais dificulta o cuidado na sua empresa?"],
  [21, "documento", "Atualidade", "Notícias", "O cansaço constante não é fraqueza", "O cansaço constante não é fraqueza: 3 sinais de esgotamento que a OMS descreve",
    "O carrossel de 14/12 do Instagram, adaptado: documento em PDF e o olhar do gestor", "Pergunta: o gestor sabe o que fazer ao ver esses sinais?"],
  [28, "documento", "Confiança", "Produto", "A definir", "A definir",
    "O principal post do Instagram da semana de 21/12, adaptado em documento PDF", "A definir"],
];
const DATAS = { 1: "Dezembro começa", 24: "Véspera de Natal", 25: "Natal (feriado)", 31: "Réveillon" };
const SEMANAS = [
  { n: 1, ini: 1, fim: 6, rotulo: "02 a 04/12", desc: "Causas. Depois do \"Dezembro chegou\" (segunda, 30/11), o primeiro corte do podcast do Seminário Mirix na quarta, com a pergunta que muda o cuidado; e todo mundo precisa de alguém por perto." },
  { n: 2, ini: 7, fim: 11, rotulo: "07 a 11/12", desc: "Sono e cuidado na rotina. A nota do relógio e, na sexta, como o cuidado entra na rotina da empresa. O vídeo da Dra. Marília sobre o sono passou para 16/12. O LinkedIn de 14/12 adapta o carrossel de sexta." },
  { n: 3, ini: 14, fim: 18, rotulo: "14 a 18/12", desc: "Esgotamento, sono e felicidade. O que a OMS descreve, o sono que não descansa (vídeo da Dra. Marília) e o que influencia a felicidade dos colaboradores. O LinkedIn de segunda adapta o carrossel do cuidado na rotina." },
  { n: 4, ini: 21, fim: 25, rotulo: "21 a 23/12", desc: "Começar. Por que as pessoas pedem demissão e, na quarta, as boas festas do time fair. O LinkedIn de segunda adapta o carrossel do esgotamento. Quinta, 24/12, sem post; sexta, 25/12, é feriado." },
  { n: 5, ini: 28, fim: 31, rotulo: "28 a 30/12", desc: "Virada do ano. O RH leva 5 perguntas para o planejamento de 2027 e, na quarta, um corte do Seminário Mirix conta a passagem do Escritório do Paciente ao Escritório do Cuidado. O vídeo da Dra. Marília e os cortes 2 e 3 do podcast ficaram para janeiro. O LinkedIn de segunda está a definir." },
];
module.exports = {
  mes: 11, nomeMes: "Dezembro", periodo: "02/12 a 30/12", sub: "Instagram: reels na quarta  ·  LinkedIn: segundas",
  gradeInicio: new Date(2026, 10, 30), semanasNaGrade: 5,
  objetivo: "Fechar o ano mostrando o cuidado por trás dos temas que o RH já tem na cabeça: a saída de pessoas, o sono, o esgotamento e a felicidade. Cada tema leva ao Escritório do Cuidado, e o ano termina com as perguntas que o RH leva para o planejamento de 2027 e com a história do Escritório do Cuidado. No LinkedIn, toda segunda, sem post novo: o principal post do Instagram da semana, adaptado em documento PDF.",
  POSTS, LINKEDIN, DATAS, SEMANAS,
  painel: { titulo: "Para o fim de dezembro", itens: [
    "Até 21/12: resposta automática da palavra CUIDADO (o carrossel de 21/12 usa a palavra)",
    "Boas festas (23/12): escolher a arte e reescrever a legenda",
    "LinkedIn de 28/12: escolher o post do Instagram que vai ser adaptado",
    "Até 29/12: corte do seminário (do Escritório do Paciente ao Escritório do Cuidado) editado, com legenda",
    "Licenças das fotos: capa do esgotamento (14/12) e foto do grupo da Stocksy (18/12)",
    "Revisão do Dr. Ronald: esgotamento (14/12) e 5 perguntas (28/12)",
    "Janeiro (banco): vídeo da Dra. Marília \"Janeiro está aí\" e os cortes 2 (endividamento, pronto) e 3 do podcast",
    "Toda segunda: quem publica o LinkedIn (página fairhealth ou perfil FairJob) e quem compartilha até 9:00",
  ] },
};
