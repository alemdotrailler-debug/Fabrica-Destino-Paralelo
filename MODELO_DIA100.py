"""MODELO do formato "DO DIA 1 AO DIA 100" (copiar para videos/<nome>/roteiro.py e preencher).

Inspirado no canal Sobrevivente Palito (analisado em 30/11/2026: 354 mil views e 1,5 mil inscritos em 16 dias,
melhor vídeo "Preso num Motorhome do Dia 1 ao Dia 100" com 114 mil). Adaptado ao Destino Paralelo:
anime, "você" em 2ª pessoa, herói original, dilemas de escolha, virada no final.

DURAÇÃO: 15 a 20 min = 2.200 a 3.000 palavras narradas (140-150 palavras por minuto).
  Divisão sugerida: abertura/Dia 1 ~3 min | Dias 2-24 ~3 min | virada 25 ~1 min | Dias 26-49 ~3 min | virada 50 ~1 min |
  Dias 51-74 ~3 min | virada 75 ~1 min | Dias 76-100 + final ~3 min. Cerca de 10 a 14 blocos de dia, saltando dias.

ANTES DE ESCREVER: ler REGRAS.md seções 2 e 2b (por que o roteiro do Palito prende + checklist).
ESTRUTURA (ver também REGRAS.md, seção 2 — ajustes de retenção):
  0. TRAILER (bloco tipo="trailer", capitulo="Abertura", sem dia): 3 a 5 linhas de uma cena forte do final + pergunta.
     Primeiros 15 s = situação + perigo + promessa. Até ~1 min, TODA linha com imagem própria (imagem nova a cada 3-4 s).
  1. ABERTURA (DIA 1, hora exata): sensações, quem "você" é (com profissão/papel e nomes de pessoas próximas),
     como você chegou ali. Lista do que você tem ("Cinco objetos e uma lata de sardinha...").
     As 3 REGRAS ditas em voz alta e mostradas com {REGRA:n|texto}. Elas voltam o vídeo inteiro.
  2. MISTÉRIO plantado cedo (uma luz, um diário, um nome) que só se explica perto do dia 100.
     Bordão quando aparece uma pista: "Você anota mesmo assim."
  3. DIAS: cada bloco = um dia + hora ("DIA 11", hora="16h40"). Dentro dele, um dilema = a "escolha" do canal:
     "O que pode dar errado é simples..." -> você decide -> consequência.
  4. DICA REAL a cada ~1,5 min (8 a 12 no vídeo) com {DICA}: "Aqui vai o que ninguém te conta..." / "Essa é a parte que quase ninguém pensa..."
     (regras e fatos do próprio anime: como os titãs caçam, como o chakra funciona etc.).
  5. VIRADAS nos dias 25, 50 e 75 (bloco tipo="virada", ~40-60 s cada), sempre com 3 partes curtas:
     "A maioria das pessoas acha que X. Não é." + prévia "Antes do dia 50, você vai..." +
     {RESUMO} "Se você chegou agora, aqui está onde você está..." (segura quem entra no meio pelo sugerido).
  6. EMOÇÃO: um aliado que você ganha (e pode perder), um vilão que volta, um bicho/companheiro.
  7. FINAL EM CÍRCULO: a frase do primeiro minuto volta com outro sentido; a regra nº 1 é quebrada de propósito,
     o mistério se resolve e a última cena repete a primeira imagem. Fecho: "Uma escolha. Mil consequências."

MARCAÇÕES (além de {NUM}, {BOOM}, {FLASH}):
  {REGRA:1|NUNCA SAIA DA MURALHA À NOITE}  cartão da regra na tela (não é narrado: escreva a regra na fala também)
  {DICA}    selo "O QUE NINGUÉM TE CONTA"      {RESUMO}  selo "SE VOCÊ CHEGOU AGORA"
  depois de '||':  descrição = imagem nova  |  +  = continua a imagem anterior  |  =N = reaproveita a imagem N do longo
  fx do bloco (animação por cima da imagem): brasas, faiscas, cinzas, poeira, neve, chuva, bolhas, folhas

SHORTS: 30 a 40 s (75-100 palavras), começando no conflito, título em pergunta/desafio ao "você".
ECONOMIA DE IMAGENS: depois do primeiro minuto, 1 imagem nova a cada 2 linhas ("+" na outra):
  ~1 imagem a cada 8-10 s => vídeo de 15-20 min ~ 100 a 130 imagens ~ 2 dias de cota. A fábrica guarda o que já fez
  (cache_img/) e continua sozinha às 21h30 até completar. Shorts com "=N" não gastam cota.
"""
SLUG = "aot_dia100"
FORMATO = "dia100"
TITULO = "Renasci em Attack on Titan e Sobrevivi do Dia 1 ao Dia 100 Fora das Muralhas"
TITULOS = [TITULO,
           "Preso Fora das Muralhas do Dia 1 ao Dia 100 em Attack on Titan",
           "Renasci Como Soldado em Attack on Titan: Sobrevivi do Dia 1 ao Dia 100?"]
PROTAG = "cute chibi anime boy with spiky black hair, big amber eyes, green hooded cape over a brown jacket with belts"
VILAO = "an original gigantic grinning humanoid giant with glowing amber eyes, dark silhouette"
VOZ = "pm_alex"
VELOCIDADE = 0.95
TAGS = ["dia 1 ao dia 100", "100 dias", "história completa", "attack on titan", "e se você", "sobrevivência",
        "história alternativa", "anime", "destino paralelo"]
COMENTARIO = "Você sobreviveria 100 dias fora das muralhas? Conta o que você faria diferente 👇"
DESCRICAO = dict(
    gancho="Cinco e quarenta da manhã. Você acorda do lado de fora da muralha, e o portão está fechado.",
    resumo="VOCÊ é um soldado recém-formado deixado para trás. Água, abrigo, fogo, titãs que caçam de dia e "
           "uma luz que pisca no alto da floresta toda noite. Três regras. Cem dias.",
    pergunta="💬 Você sobreviveria 100 dias? Conta nos comentários o que faria diferente.",
    hashtags=["#100dias", "#AttackOnTitan", "#historiacompleta"],
)

BLOCOS = [
    dict(nome="DIA 1", hora="05h40", titulo="O portão fechado", humor="tenso", fx="poeira",
         local="outside a giant stone wall at dawn, misty forest", texto="""
Cinco e quarenta da manhã. Você acorda com a boca cheia de terra. || @H waking up face down in the grass, giant wall behind, dawn
O portão da muralha está fechado. E você está do lado de fora. {BOOM} || +
{REGRA:1|NUNCA FIQUE NO CHÃO DEPOIS DO PÔR DO SOL} Você escreve a primeira regra na casca de uma árvore. Nunca fique no chão depois do pôr do sol. || @H carving letters on a tree trunk with a knife
{DICA} Aqui vai o que ninguém te conta. Titã não caça no escuro. Ele precisa de sol. || +
"""),
    # ... DIA 4, DIA 11, DIA 15, DIA 21 ...
    dict(nome=None, titulo=None, capitulo="Se você chegou agora (Dia 25)", tipo="virada", humor="calmo", fx="cinzas",
         local="forest at dusk, purple sky", texto="""
A maioria das pessoas acha que o primeiro mês é o mais difícil. Não é. || @H sitting on a high branch at dusk, wall far away
Antes do dia cinquenta, você vai descobrir quem anda roubando a sua comida. || +
{RESUMO} Se você chegou agora, aqui está onde você está. || =1
"""),
    # ... DIA 26 ... DIA 100 (final em círculo)
]

THUMBS = [
    dict(prompt="@H angry and determined, bloodied cheek, giant stone wall and grinning giant behind, forest",
         linha1="FORA DAS MURALHAS", titulo="DIA 100", etiqueta="100 DIAS SEM VOLTAR"),
    dict(prompt="@H shocked, holding a lantern at night, glowing eyes in the dark forest",
         linha1="RENASCI EM ATTACK ON TITAN", titulo="DIA 100", etiqueta="SOZINHO NA FLORESTA"),
]
THUMB_CANDIDATOS = 4

# Shorts: cortar as viradas (dias 25, 50, 75) e o final. Com "=N" usam as imagens do longo (não gastam cota).
SHORTS = [
    dict(titulo="Você sobreviveria ao Dia 1 fora das muralhas? #shorts", texto="""
Cinco e quarenta da manhã. Você acorda do lado de fora da muralha. || =1
O portão está fechado. {BOOM} || =2
"""),
]
