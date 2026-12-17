# 5 perguntas para o RH levar ao planejamento de 2027 (D13, Instagram 28/12)

Carrossel de 7 slides. Texto e legenda em `marketing/ferramentas/conteudo_posts_dezembro.py` (id D13); a legenda também
em `legenda.txt`.

## Status

- **Aprovado pela Nina em 17/12** (texto, capa e design, com os slides 2 e 3 na v2). PNGs finais em `png/`.
- **Texto v3 aprovado pela Nina em 16/12.** As 5 perguntas: Escuta, Tempo, Rotina, Prevenção e NR-01, cada uma com as
  etiquetas "No Escritório do Cuidado". Escuta e Tempo entraram no lugar de Adesão e Perto, que a Nina não entendeu
  (Adesão era vaga e podia soar como crítica ao plano de saúde; Perto era uma pergunta de sim ou não).
- Da v1 de dezembro saíram "Dados" (indicadores anonimizados: regra de 15/12, não entregamos relatório para o RH),
  "Medição" (o "o que o RH recebe" por outra porta) e os números -28% de absenteísmo (HBR, 2022) e -22% de custos
  (SHRM, 2023), sem o estudo original.
- **Capa A aprovada em 16/12** ("5 perguntas" grande, só texto, brilho Tiffany). A B (lista de checagem) ficou em `capas.html`.
- **Design v1 em aprovação (16/12):** `slides.html`, `png/`, `previa.png`. Um elemento desenhado por pergunta: balão (Escuta),
  relógio (Tempo), os 7 pilares com os 4 do texto no marca-texto (Rotina, fundo com brilho Tiffany), o número grande
  (Prevenção) e a citação da norma com "NR-01" grande em Tiffany (NR-01). Etiquetas "No Escritório do Cuidado" em pílula.
- **Design v2 dos slides 2 e 3 (17/12),** pedido da Nina ("quero algo mais sofisticado"): o balão e o relógio tinham cara
  de ícone pronto. Escuta virou uma lista tipográfica entre filetes, com as quatro palavras cada vez mais claras (o que
  não aparece no exame). Tempo virou um esquema do dia de trabalho, de ENTRADA a SAÍDA: fora da empresa, o atendimento
  vem com a ida e a volta hachuradas; dentro da empresa, só o atendimento. É um esquema, sem horas: as larguras não
  medem tempo real. Barras com textura: `python3 instagram/posts/perguntas-2027/barras.py`.
- Legenda: caption.py só com o aviso falso de "sem chamada"; ig-human 52,8 (REVIEW pelo VOICE, como nos outros).

## Fontes

- Afastamentos: Ministério da Previdência Social, nota na Agência Gov (jan/2026): 546.254 benefícios por incapacidade
  temporária concedidos pelo INSS por transtornos mentais e comportamentais em 2025. Conta benefícios, não pessoas.
  Conferido no post de 18/11 (`instagram/posts/nr01-afastamentos/README.md`).
- NR-01: itens 1.5.3.1.4 e 1.5.3.2, Portaria MTE nº 1.419/2024, em vigor desde 26/05/2026 (Portaria MTE nº 765/2025),
  conferido no PDF oficial em 04/11. Nos posts, "apoio na prevenção de riscos psicossociais", sem prometer conformidade.

## Pendências

- Revisão do Dr. Ronald.
- Resposta automática da palavra CUIDADO funcionando.
