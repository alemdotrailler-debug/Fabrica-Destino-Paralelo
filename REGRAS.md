# Regras do canal Destino Paralelo (guardadas na nuvem)

Atualizado em 30/11/2026. Este arquivo é a fonte oficial: qualquer chat novo do Claude deve ler este arquivo,
`ESTILO.md` e `MODELO_DIA100.py` antes de escrever roteiro, título ou miniatura do canal.

## 1. Formato principal: "Do Dia 1 ao Dia 100" (desde 30/11/2026)
Modelado do canal Sobrevivente Palito (354 mil views e 1,5 mil inscritos em 16 dias; vídeos "Preso em X do Dia 1 ao Dia 100").
- Vídeo de **15 a 20 min** (2.200 a 3.000 palavras narradas), 10 a 14 blocos de dia, saltando dias.
- Narração em 2ª pessoa ("você"), herói original de capa verde, anime chibi (ver `ESTILO.md`).
- 3 regras ditas e mostradas no começo (`{REGRA:n|TEXTO}`), que voltam no fim (a regra nº 1 é quebrada de propósito).
- Mistério plantado cedo e resolvido só perto do dia 100. Bordão: "Você anota mesmo assim."
- Dica real a cada ~1,5 min com `{DICA}` ("Aqui vai o que ninguém te conta...").
- Viradas nos dias 25, 50 e 75 (`tipo="virada"`): "A maioria acha X. Não é." + prévia + `{RESUMO}` "Se você chegou agora...".
- Aliado que você ganha (e pode perder), vilão que volta, companheiro animal.
- Final em círculo: a frase do 1º minuto volta com outro sentido. Fecho: "Uma escolha. Mil consequências."
- Série: mesma fórmula de título em todos, só troca o anime/lugar. Frequência ideal: o mais perto possível de 1 longo por dia.

## 2. Ajustes de retenção (vindos dos dados do próprio canal, 30/11/2026)
Dados (vidIQ / YouTube Studio, out–nov/2026): ~93% das visualizações vêm dos Shorts; os longos antigos tiveram 0 a 108 views.
No único longo com dados (Hinata), restavam 43% do público aos ~25 s, 33% aos ~40 s e 21% aos ~1 min 30 s.
Shorts: retenção média de 31% a 40% (baixa). Melhores Shorts falam direto com "você" + desafio
(Hinata 3 anos 883 views; Death Note "único jeito" 650; Sukuna 10 segundos 608; "Escreveria o nome do L?" 518).

Por isso, regras obrigatórias:
1. **Primeiros 15 s do longo**: situação + perigo + promessa numa frase só (ex.: "Você tem 100 dias. E ninguém vai voltar.").
2. **Abertura tipo trailer**: o vídeo começa com 3 a 5 linhas de uma cena forte do final (bloco `tipo="trailer"`, sem dia),
   termina numa pergunta, e só então entra o "DIA 1".
3. **Primeiro minuto rápido**: imagem nova a cada 3–4 s (toda linha com imagem própria, sem `+`) até ~1 min.
   Depois disso, 1 imagem nova a cada 2 linhas (~8–10 s) para caber na cota.
4. **Shorts de 30 a 40 s** (≈ 75–100 palavras), começando já no conflito (sem frase de apresentação), título em pergunta
   ou desafio direto ao "você", link do longo na descrição.
5. Depois de cada longo publicado, conferir a retenção em 48–72 h (vidIQ `audience_retention`) e anotar aqui o que mudou.

## 3. Títulos e miniaturas
- Aplicar os 16 gatilhos do PDF "O Segredo dos Títulos Impulsáveis" (pedir o PDF ao usuário se não estiver no chat).
- Gatilhos já usados com sucesso: número (100 dias), desafio pessoal ("Sobrevivi"), lugar proibido em MAIÚSCULAS (FORA),
  regra/segredo ("Só 3 Regras"), frase em aberto na miniatura ("NINGUÉM VOLTOU...").
- Testar 3–4 títulos no vidIQ (`vidiq_score_title`) e usar o de maior nota (Attack on Titan: 94).
- Miniatura: "DIA 100" enorme, herói ferido/irritado na frente e a ameaça sorrindo atrás; a miniatura não repete o título.

## 4. Fontes de imagem (ordem automática da fábrica)
Cloudflare (~70/dia, volta 21h de Brasília) → Hugging Face (~10/dia, volta 24 h após o 1º uso) → Free.ai (~30/dia)
→ Pollinations (conta grátis, sem marca d'água; gerou 86 imagens seguidas em 30/11) → NVIDIA (1.000 créditos de reserva)
→ Modal (só com cartão). Imagens ficam guardadas em `cache_img/`; vídeo incompleto entra em `pendentes.txt` e a fábrica
continua sozinha às 12h e às 21h30.
Secrets no GitHub: CF_ACCOUNT_ID, CF_API_TOKEN, HF_TOKEN, POLLINATIONS_TOKEN, FREEAI_API_KEY, NVIDIA_API_KEY,
MODAL_TOKEN_ID, MODAL_TOKEN_SECRET.

## 5. Publicação
- Sempre **público**, direto. No Destino Paralelo os horários são de **Brasília**.
- Publicar pelo vidIQ conectado à conta **patodonald2029@gmail.com** (canal @destinopararlelo, UCKQ1g613xEr9do42g4o4bzA).
  Conferir o canal antes de publicar; nunca publicar no Crónicas del Pergamino nem no canalpixeloculto.
- vidIQ grátis: 3 envios ao YouTube por dia (renova à 0h do Pacífico = 5h de Brasília).
- Shorts sempre com o link do longo na descrição; depois de públicos, ligar o "Vídeo relacionado" no app do YouTube.
- Fixar o comentário com pergunta (está em `saida/<nome>/info.json`, campo comentario_fixado).

## 6. Vídeos publicados
| Data | Vídeo | Link |
|---|---|---|
| 30/11/2026 | Sobrevivi 100 Dias FORA das Muralhas em Attack on Titan (Só 3 Regras) | https://www.youtube.com/watch?v=idddhy7-jcQ |
| 30/11/2026 16:00 | Short: Você Sobreviveria ao Dia 1 Fora das Muralhas? | https://www.youtube.com/watch?v=7j1qCE_geNk |
| 30/11/2026 19:00 | Short: O Sino Que Toca às 3h10 Num Lugar Onde Ninguém Mora | https://www.youtube.com/watch?v=ZX0bZjs8Rik |
| pendente | Short 3: Dia 100: Você Quebraria a Única Regra Que Te Manteve Vivo? | `saida/aot_dia100/short_3.json` |
