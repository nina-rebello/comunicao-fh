// Programação de dezembro de 2026. Reels sempre na quarta (desde 23/11), intercalando o podcast do Seminário Mirix e os vídeos da Dra. Marília (23/11).
// O reel "Dezembro chegou" saiu em 30/11 (novembro); 02/12 é o corte 1 do podcast. Ordem e datas iguais a ferramentas/conteudo_posts_dezembro.py.
// d, formato, bloco, tipo, eixo, título curto (calendário), título, descrição, chamada
const POSTS = [
  [2, "reel", 7, "I", "Notícias", "Podcast: a felicidade no trabalho pode ser medida", "A felicidade no trabalho pode ser medida",
    "Podcast, corte 1: trechos do Seminário Mirix com Fernando Brancaccio e Dr. Ronald Maia Filho", "Mande para quem cuida de gente"],
  [4, "foto", 7, "P", "Produto", "Todo mundo precisa de alguém por perto", "Todo mundo precisa de alguém por perto",
    "Escuta, clareza e um plano possível, dentro da empresa", "Mande para quem cuida das pessoas"],
  [7, "carrossel", 8, "P", "Cultura", "Seu sono virou nota no relógio", "Seu sono virou nota no relógio. Por que o cansaço continua?",
    "O que o smartwatch mostra, o que ele não mostra e onde o cuidado começa", "Comente CUIDADO"],
  [9, "reel", 8, "P", "Cultura", "Marília: acordar toda hora", "Acordar toda hora: você dorme, mas não descansa",
    "Vídeo da Dra. Marília: por que oito horas na cama nem sempre são oito horas de descanso", "Mande para quem cuida do time"],
  [11, "carrossel", 8, "P", "Produto", "Como o cuidado entra na rotina", "Como o cuidado entra na rotina sem atrapalhar o trabalho",
    "O atendimento dentro da empresa: a escuta, o plano individual, o acompanhamento e o programa de 4 meses", "Mande para quem cuida do time"],
  [14, "carrossel", 9, "P", "Notícias", "3 sinais de esgotamento que a OMS descreve", "3 sinais de esgotamento no trabalho que a OMS descreve",
    "O cansaço constante não é fraqueza. O que o líder pode fazer e onde pedir ajuda", "Comente CUIDADO"],
  [16, "reel", 9, "I", "Notícias", "Podcast: o que o Butão ensina", "O que o Butão ensina sobre felicidade no trabalho",
    "Podcast, corte 2: o Fernando Brancaccio e a Felicidade Interna Bruta (trechos a escolher)", "Mande para quem cuida de gente"],
  [18, "carrossel", 9, "P", "Cultura", "O que influencia a felicidade dos colaboradores?", "O que influencia a felicidade dos seus colaboradores?",
    "Sono, relações, contas e propósito: o que pesa e quem cuida de cada parte", "Comente CUIDADO"],
  [21, "carrossel", 10, "P", "Produto", "O que o RH recebe do Escritório do Cuidado?", "O que o RH recebe do Escritório do Cuidado?",
    "Um relatório de indicadores do grupo, anonimizados, sem o nome de ninguém", "Comente CUIDADO"],
  [23, "reel", 10, "P", "Produto", "Marília: por onde o cuidado começa", "Janeiro está aí: por onde o cuidado começa na empresa",
    "Vídeo da Dra. Marília: conversa, proposta personalizada e implementação, num programa de 4 meses", "Comente CUIDADO"],
  [24, "foto", 10, "I", "Institucional", "Boas festas do time fairhealth", "Boas festas do time fairhealth",
    "Uma pausa de fim de ano para quem cuida de gente. Sem promoção", "nenhuma (post de agradecimento)"],
  [28, "carrossel", 11, "P", "Mercado", "5 perguntas para o RH levar ao planejamento de 2027", "5 perguntas para o RH levar ao planejamento de 2027",
    "Adesão, dados, prevenção, NR-01 e medição: o que perguntar antes de fechar o programa de saúde", "Comente CUIDADO"],
  [30, "reel", 11, "I", "Institucional", "Podcast: o cuidado começa pela escuta", "O cuidado começa pela escuta",
    "Podcast, corte 3: o Dr. Ronald Maia Filho e a pergunta \"o que importa para você?\" (trechos a escolher)", "Mande para quem cuida de gente"],
];
const LINKEDIN = [
  [2, "texto", "Atualidade", "Notícias", "Seminário Mirix: a felicidade pode ser medida", "Seminário Mirix: a felicidade no trabalho pode ser medida",
    "O que Fernando Brancaccio e Dr. Ronald Maia Filho apresentaram em Belo Horizonte, com a matéria do BH Ao Vivo no primeiro comentário", "Pergunta: a felicidade do time é medida ou só presumida?"],
  [9, "texto", "Compreensão", "Produto", "Como o cuidado entra na rotina", "Como o cuidado entra na rotina sem atrapalhar o trabalho",
    "Escuta, atendimento, plano e acompanhamento, num programa de 4 meses", "Pergunta: o que mais dificulta o cuidado na sua empresa?"],
  [14, "documento", "Compreensão", "Produto", "Cuidado na rotina (carrossel do Insta, 11/12)", "Como o cuidado entra na rotina sem atrapalhar o trabalho",
    "O carrossel de 11/12 do Instagram, adaptado: documento em PDF e legenda do LinkedIn", "Pergunta: o que mais dificulta o cuidado na sua empresa?"],
  [21, "documento", "Atualidade", "Notícias", "Esgotamento e a OMS (carrossel do Insta, 14/12)", "O cansaço constante não é fraqueza: 3 sinais de esgotamento que a OMS descreve",
    "O carrossel de 14/12 do Instagram, adaptado: documento em PDF e o olhar do gestor", "Pergunta: o gestor sabe o que fazer ao ver esses sinais?"],
  [28, "documento", "Confiança", "Produto", "O que o RH recebe (carrossel do Insta, 21/12)", "O que o RH recebe do Escritório do Cuidado",
    "O carrossel de 21/12 do Instagram, adaptado: documento em PDF e a pergunta sobre os indicadores do grupo", "Pergunta: que indicadores do grupo o RH recebe hoje?"],
];
const DATAS = { 1: "Dezembro começa", 24: "Véspera de Natal", 25: "Natal (feriado)", 31: "Réveillon" };
const SEMANAS = [
  { n: 1, ini: 1, fim: 6, rotulo: "02 a 04/12", desc: "Causas. Depois do \"Dezembro chegou\" (segunda, 30/11), o primeiro corte do podcast do Seminário Mirix na quarta; e todo mundo precisa de alguém por perto." },
  { n: 2, ini: 7, fim: 11, rotulo: "07 a 11/12", desc: "Sono e cuidado na rotina. A nota do relógio, o sono que não descansa (vídeo da Dra. Marília) e, na sexta, como o cuidado entra na rotina da empresa. O LinkedIn de 14/12 adapta esse carrossel." },
  { n: 3, ini: 14, fim: 18, rotulo: "14 a 18/12", desc: "Esgotamento e felicidade. O que a OMS descreve, o que o Butão ensina sobre felicidade (podcast, corte 2) e o que pesa na vida de quem trabalha. O LinkedIn de segunda adapta o carrossel do cuidado na rotina." },
  { n: 4, ini: 21, fim: 25, rotulo: "21 a 24/12", desc: "Começar. O que o RH recebe, como o programa de 4 meses começa (vídeo da Dra. Marília) e uma pausa de fim de ano. O LinkedIn de segunda adapta o carrossel do esgotamento. Sexta, 25/12, é feriado." },
  { n: 5, ini: 28, fim: 31, rotulo: "28 a 30/12", desc: "Virada do ano. O RH leva 5 perguntas para o planejamento de 2027 e o Dr. Ronald fecha o ano com a pergunta que abre cada atendimento (podcast, corte 3). O LinkedIn de segunda adapta o carrossel do relatório do RH." },
];
module.exports = {
  mes: 11, nomeMes: "Dezembro", periodo: "02/12 a 30/12", sub: "Instagram: reels na quarta  ·  LinkedIn: segundas",
  gradeInicio: new Date(2026, 10, 30), semanasNaGrade: 5,
  objetivo: "Fechar o ano mostrando o cuidado por trás dos temas que o RH já tem na cabeça: a saída de pessoas, o sono, os dados, o esgotamento e a felicidade. Cada tema leva ao Escritório do Cuidado e ao que o RH recebe, indicadores do grupo e anonimizados. Terminamos com como o programa de 4 meses começa, enquanto o RH planeja 2027. No LinkedIn, toda segunda, sem post novo: o principal post do Instagram da semana, adaptado em documento PDF.",
  POSTS, LINKEDIN, DATAS, SEMANAS,
  painel: { titulo: "Para dezembro funcionar", itens: [
    "Até 11/12: aprovação e fotos do carrossel Cuidado na rotina (Nina)",
    "Até 14/12: texto da OMS e da NR-01 conferidos nos originais; PDFs do LinkedIn (14, 21 e 28/12) a partir dos carrosséis",
    "Datas de gravação dos vídeos da Dra. Marília (09/12 e 23/12), com nome e CRM na tela",
    "Até 16/12: trechos dos cortes 2 e 3 do podcast escolhidos na transcrição, com o CRM do Dr. Ronald na tela",
    "Até 18/12: percentuais da felicidade com fonte, ou o texto sem eles",
    "Até 21/12: carrossel do relatório do RH pronto (o LinkedIn de 28/12 depende dele); dados de cliente liberados",
    "Até 23/12: resposta automática da palavra CUIDADO",
    "Toda segunda: quem publica o LinkedIn (página fairhealth ou perfil FairJob) e quem compartilha até 9:00",
  ] },
};
