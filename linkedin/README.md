# LinkedIn: página fairhealth · 1 post por semana, sempre na segunda, adaptado do Instagram

Os textos prontos ficam em `posts.md`. A voz é a mesma do Instagram
(`instagram/voice.md`): calma, segura, acolhedora, sem emoji e sem travessão.
Sempre "colaborador", nunca "funcionário".

## O caminho

O LinkedIn segue o mesmo caminho do cronograma do Instagram
(`marketing/Cronograma_Detalhado_19-10_a_13-11.pdf`), um passo por semana:

1. **Reconhecimento:** quem somos e por que existimos.
2. **Relevância:** por que a empresa precisa olhar para isso. O cuidado
   costuma chegar tarde.
3. **Compreensão:** como a FairHealth transforma isso em cuidado real.
4. **Confiança:** resultados e um caminho claro para o RH.

**O que muda em relação ao Instagram:** aqui o assunto é sempre **a empresa,
o trabalho e o dia a dia de quem trabalha**. É bem-estar corporativo visto de
dentro do expediente: a reunião que não para, a consulta que nunca cabe na
agenda, o cansaço que vira rotina, o gestor que não sabe como ajudar. Nada de
dica de saúde genérica. Cada post responde: o que isso tem a ver com a
empresa?

Quem lê: RH, líderes, gestores e quem vive o dia a dia de uma empresa.

## Dia, horário e formato

- **Segunda, 8:00 (Brasília), a partir de 14/12** (pedido da Nina, 10/12), no mesmo dia do carrossel do Instagram. A quarta fica só de reel. Antes: quinta até 19/11 e quarta de 25/11 a 09/12. O horário segue o de antes e pode ser ajustado.
- **Formatos:** texto, na maior parte, e documento em PDF quando já existe um
  carrossel pronto (exportado com `instagram/ferramentas/pdf.mjs`).

## Regras do LinkedIn (diferentes do Instagram)

1. **A primeira linha é tudo.** O LinkedIn corta o texto depois de umas
   2 linhas ("...ver mais"). A primeira frase precisa se sustentar sozinha.
2. **Link nunca no texto.** Post com link externo alcança menos. O link vai
   no **primeiro comentário**, feito pela página logo depois de publicar.
3. **Não existe "Comente CUIDADO".** A chamada é uma pergunta aberta sobre o
   dia a dia de trabalho ou, no último post do caminho, o convite para o
   diagnóstico com o link no comentário.
4. **3 hashtags**, no fim.
5. **Uma chamada por post.**

## A primeira hora decide o alcance

Post de página alcança pouco sozinho. Toda segunda:

- **8:00** a página publica (e comenta o link, quando houver).
- **Até 9:00** pelo menos 3 pessoas do time compartilham **com um comentário
  próprio**. Cada post traz uma sugestão de frase.
- **No mesmo dia** a página responde todos os comentários.
- Quem comentar e for de RH ou liderança recebe **mensagem pessoal** de alguém
  do time, começando pela conversa do post. Nunca proposta fria.

## Regra de conteúdo (Nina, 10/12): o LinkedIn não tem post novo

O LinkedIn não é uma produção à parte. **Toda segunda a página publica a adaptação do principal post do Instagram**
(Nina, 17/12: se o carrossel é de segunda, no mesmo dia; se é de sexta, na segunda seguinte, mesmo que o Instagram desse dia
tenha outro tema) (o que tiver
mais a ver com RH e liderança, normalmente o carrossel da semana), como **documento em PDF** (os mesmos slides 4:5, gerados com
`instagram/ferramentas/pdf.mjs`) e com a legenda adaptada às regras abaixo: primeira frase que se sustenta sozinha, uma pergunta
aberta no fim, 3 hashtags e sem link no texto. Sem post próprio, sem tema que só exista no LinkedIn.

## Calendário (quarta de 25/11 a 09/12; segunda a partir de 14/12, 8:00)

Textos, roteiro e pendências: `marketing/ferramentas/conteudo_posts_linkedin_dezembro.py` e a planilha
`marketing/Cronograma_Posts_LinkedIn_25-11_a_30-12.xlsx`. O que sobrou de texto só do LinkedIn está em
`marketing/ferramentas/banco_janeiro.py`.

| Data | Post (adaptação do Instagram) | Formato |
| --- | --- | --- |
| qua 25/11 | O primeiro resultado é adesão: o relatório do Escritório do Cuidado (indústria química atendida) | Imagem + texto |
| qua 02/12 | Seminário Mirix: a felicidade no trabalho pode ser medida | Texto (matéria no primeiro comentário) |
| qua 09/12 | Como o cuidado entra na rotina sem atrapalhar o trabalho | Texto |
| **seg 14/12** | Como o cuidado entra na rotina (carrossel do Instagram de 11/12). Não foi ao ar no dia; versão de 16/12 sem a frase do RH em `posts/cuidado-na-rotina/` | Documento PDF |
| **seg 21/12** | O cansaço constante não é fraqueza (carrossel do Instagram de 14/12; versão de 17/12 sem a frase do RH, em `linkedin/posts/sinais-esgotamento/`) | Documento PDF |
| **seg 28/12** | 5 perguntas para o RH levar ao planejamento de 2027 (carrossel do Instagram do mesmo dia) | Documento PDF |
| **seg 04/01** | Saúde mental não é tarefa para uma pessoa só (Instagram do mesmo dia) | Documento PDF |
| **seg 11/01** | NR-1: o que o STF suspendeu e o que continua valendo (Instagram do mesmo dia) | Documento PDF |
| **seg 18/01** | O número do dia não conta a história toda (Instagram de sexta, 15/01) | Documento PDF |
| **seg 25/01** | Engajado e estressado ao mesmo tempo (Instagram de sexta, 22/01) | Documento PDF |
| **seg 01/02** | O que o número do INSS não mostra (Instagram de sexta, 29/01) | Documento PDF |

Histórico (quintas): 1 (29/10) Apresentando a fairhealth; 2 (12/11) O colaborador no centro; 3 (12/11) O cuidado não cabe
na agenda; 4 (19/11) Prevenção também é investimento. Em janeiro entram os textos guardados e novos temas, sempre a partir
do Instagram.

## Antes de começar

- [ ] Página da FairHealth no LinkedIn com logo, capa e site.
- [ ] Definir quem do time compartilha toda quinta (mínimo 3 pessoas).
- [ ] Dr. Ronald valida a história de 2009 (post 2) e o texto do post 5.
- [ ] Página de contato do Escritório do Cuidado no ar até 17/12 (o diagnóstico gratuito não existe), com UTM do LinkedIn
      (`?utm_source=linkedin&utm_medium=organico&utm_campaign=post-NN`).

## Como medir

Uma linha por post, 7 dias depois de publicar: impressões, comentários
(separando os de RH e liderança), compartilhamentos, cliques no link e
conversas iniciadas por mensagem. A pergunta que importa: **gera conversa com
quem decide na empresa?**
