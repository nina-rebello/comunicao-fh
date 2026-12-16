# Por que as pessoas pedem demissão? (D15, carrossel, 21/12)

Substitui o D09 ("O que o RH recebe do Escritório do Cuidado?"), descartado em 15/12. Era o carrossel guardado de novembro
(N13), reescrito com a sondagem do Ministério do Trabalho. Texto slide a slide e pendências em
`marketing/ferramentas/conteudo_posts_dezembro.py` (D15). Legenda em `legenda.txt`.

## Status

- Texto v4 e legenda aprovados (15/12); no slide 2 saiu "os mais citados" (Nina).
- Capa (15/12): duas opções sem foto em `capas.html` (prévia `capas-previa.jpg`), no padrão do carrossel de 11/11 que a
  Nina sugeriu (fundo creme com brilho Tiffany, título grande, marca-texto com textura), em Onest. A: só texto. B: texto e
  4 pessoas, 1 em Tiffany (quase 1 em cada 4). Marca-textos gerados por `gerar.py`. Fundos e pessoas reaproveitados de
  `../estilo-de-vida/fotos/`.
  - v4 (pedido da Nina): foco no que a fairhealth entrega. Os dados ficam em 2 slides (o recorde, os motivos e os 23% de
    adoecimento pelo estresse); a virada é "salário e proposta de fora não se resolvem com cuidado de saúde; o estresse e o
    adoecimento, sim"; os slides 4 a 6 mostram o Escritório do Cuidado: o que é e quem atende, a proximidade (sem marcar
    horário fora, sem deslocamento, sem perder horas de trabalho; prova de retorno da indústria química, a mesma do D14) e
    o plano de cada pessoa. O Gallup saiu.
- A legenda passou pelo `caption.py` (só o aviso falso de "sem chamada") e pelo `detect.py` da ig-human (só o aviso das 5 hashtags).

## Fontes (lidas no original em 15/12; a Nina pediu estudos muito bem embasados)

1. **Sondagem do MTE**, "os motivos dos desligamentos a pedido no período novembro 2023 a abril de 2024", agosto de 2024
   (nota no gov.br de 12/08/2024 e PDF de 26 páginas).
   - Convite pela Carteira de Trabalho Digital ao universo de 3,77 milhões de pedidos de demissão; 70.963 respostas, das
     quais 53.692 reconheceram o pedido. Resposta voluntária (não é amostra probabilística), sem margem de erro. O próprio
     MTE mostra que a amostra se parece com o universo em sexo e raça, com diferenças em UF, idade e escolaridade.
   - Os percentuais somam mais de 100% (a pessoa pôde indicar mais de um motivo; o PDF não diz isso com essas palavras).
   - Motivos: 36,5% outro emprego em vista; 32,5% baixo salário; 24,7% trabalho não reconhecido; 24,5% problemas éticos
     com a forma de trabalho da empresa; 16,2% problemas com a chefia imediata; 15,7% falta de flexibilidade na jornada
     (e 15,7% sem outros benefícios monetários, que o MTE não destacou).
   - Motivos adicionais: 23,0% adoecimento mental provocado pelo estresse do trabalho (mulheres 29%, homens 18%;
     18 a 24 anos 26%); 8,2% adoecimento físico provocado pelo trabalho.
   - Atenção: a nota fala em coleta de 10 a 21 de junho; o PDF, de 10 a 21 de julho de 2024. O post não cita a data da coleta.
2. **Novo Caged, nota técnica da FIEMG** (Gerência de Economia, abril de 2026): 9,2 milhões de pedidos de demissão em
   2025, o maior nível da série do Novo Caged, iniciada em 2020; cerca de 36% dos desligamentos. Confere com a nota do MTE
   para 2023 (7,4 milhões, 34%).
3. **Gallup**, "42% of Employee Turnover Is Preventable but Often Ignored" (Corey Tatel e Ben Wigert, 09/07/2024): 717
   pessoas nos EUA que pediram demissão no último ano, de 8 a 20/11/2023, ±5 p.p. 45% dizem que nem o gestor nem outro
   líder conversou com elas, por iniciativa própria, sobre satisfação, desempenho ou futuro na empresa nos três meses antes
   da saída. Também: 42% dizem que a saída podia ter sido evitada; 36% não falaram com ninguém antes de decidir.

## Cuidados do texto

- Sem promessa: o post não diz que o Escritório do Cuidado reduz pedidos de demissão.
- Sem a frase do relatório para o RH (regra de 15/12).
- O dado do Gallup (EUA) saiu na v4; fica registrado acima como fonte lida.
- NR-01 ficou de fora (estava na versão de novembro); fica para outro post.

## Pendências

- Resposta automática da palavra CUIDADO funcionando até 21/12.
- Fotos de atendimento dentro da empresa para os slides 4 a 6.

## Design v1 (16/12): aprovado pela Nina em 16/12

Para postar: `png/s01.png` a `s07.png`, nesta ordem, e `legenda.txt`. Falta a resposta automática da palavra CUIDADO funcionando até 21/12.

Capa B aprovada pela Nina em 16/12. Slides 2 a 7 no padrão do carrossel de 11/11 (`slides.html`, `png/`, `previa.png`), só
com Onest (sem Instrument Serif nas anotações):

| Slide | Como é |
| --- | --- |
| 1 | Capa B: título com "demissão?" no marca-texto, 4 silhuetas (3 cinza, 1 Tiffany), "Quase 1 em cada 4..." |
| 2 | Papel. "9,2 milhões" grande, "recorde da série do Novo Caged." no marca-texto, os 53.692 e as três barras em cinza (não são de saúde), percentual à esquerda. |
| 3 | Papel. "23%" grande, barras em Tiffany na mesma escala do slide 2 (23% e 29% entre as mulheres), "Do estresse e do adoecimento, a empresa pode cuidar." no marca-texto (16/12: sem a frase do salário, pedido da Nina). |
| 4 | Papel. "Escritório do Cuidado", lista tipográfica de quem atende com a chave "em plantões alternados", presença semanal ou quinzenal. |
| 5 | Papel. "O cuidado onde a pessoa trabalha.", "sem" + marcar horário fora, se deslocar e perder horas de trabalho riscados, "49 de 51" com 51 pontos (2 em cinza). |
| 6 | Brilho Tiffany embaixo (fundo-3). A pergunta em destaque, o Plano Individual do Cuidado, bioimpedância, smartwatch e 4 meses; o Escritório complementa o plano de saúde e a medicina do trabalho. |
| 7 | Brilho Tiffany (fundo-1). "Comente CUIDADO" e o selo com o logo. |

Barras: `barras.py` (escala única, 19,4 px por ponto percentual). Marca-textos: `gerar.py`. Sem fotos: os slides 4 a 6
ficaram tipográficos, como os de 11/11; se a Nina quiser fotos de atendimento, ainda falta a licença.
