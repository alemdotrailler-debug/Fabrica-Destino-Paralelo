"""E se você crescesse dentro da Akatsuki? (Naruto) — vídeo longo.
Imagens: herói ORIGINAL ("você") e figuras genéricas; nada de personagens protegidos nos prompts."""
SLUG = "akatsuki_filho"
TITULO = "E se Você Crescesse Dentro da Akatsuki? A Família de Vilões"
TITULOS = [
    "E se Você Crescesse Dentro da Akatsuki? A Família de Vilões",              # pergunta + curiosidade (recomendado)
    "E se Você Fosse Criado pela Akatsuki? Só Uma Escolha Impede a Guerra",     # promessa + suspense
    "E se a Akatsuki Te Adotasse? Seis Escolhas Para Mudar o Mundo Ninja",      # números + contraste
]
PROTAG = ("cute chibi anime boy with messy short dark brown hair, big amber eyes, dark grey hooded jacket with an "
          "orange stripe, small silver ring pendant")
# Organização ORIGINAL (papel da "Akatsuki" nas imagens): mesmo desenho em todas as cenas.
VILAO = ("an original chibi gang of cloaked figures in long black cloaks with crimson masks and glowing eyes, "
         "tall straw hats, purple ghost fire around their feet")
VOZ = "pm_alex"
VELOCIDADE = 0.95
TAGS = ["e se você", "naruto", "akatsuki", "e se você crescesse dentro da akatsuki", "pain", "nagato", "konan",
        "itachi", "tobi", "história alternativa", "anime", "naruto shippuden", "naruto e se",
        "destino paralelo", "escolhas e consequências", "anime explicado", "e se você fosse"]
COMENTARIO = ("Você seguiria a Akatsuki ou escolheria outro caminho? Conta aqui nos comentários 👇 "
              "E diga qual anime você quer ver no próximo \"E se você...\"")
DESCRICAO = dict(
    gancho="Você cresce dentro da organização mais temida do mundo ninja. Eles te criaram, te ensinaram e te deram um "
           "lar. E agora esperam que você ajude a prender os monstros de cauda.",
    resumo="Neste \"E se você...\" você faz 6 escolhas: aceitar o abrigo da chuva, escolher um mestre, enfrentar a "
           "primeira missão, questionar o sonho de paz pela dor, ouvir o segredo do homem da máscara e decidir o que "
           "dizer antes da batalha final.",
    hashtags=["#Naruto", "#Akatsuki", "#EseVocê"],
)

BLOCOS = [
    dict(nome="GANCHO", titulo=None, capitulo="O órfão da chuva", humor="tenso",
         local="endless rain city at night, grey towers, purple lightning", texto="""
Imagine crescer dentro da organização mais temida do mundo ninja. || @H small and alone in the rain, dark city towers behind
Sem amigos, sem família, só uma capa preta e uma promessa de paz. || @H wearing a huge black cloak that drags on the floor, rain
Eles são ladrões de monstros, assassinos e traidores procurados em todas as nações. {BOOM} || line of cloaked figures with crimson masks standing on towers, lightning
Mas, para você, eles são a única família que você já teve. || @H sitting at a table with the cloaked figures, warm lamp light
O líder diz que quer a paz, e que o caminho é a dor. || tall figure with glowing ringed eyes looking at the rain, dramatic
Só que existe um segredo escondido atrás desse plano, e ele pode destruir tudo. || shadow figure wearing a spiral mask in the dark, glowing eye
Você está prestes a descobrir quem realmente puxa os fios dessa organização. {FLASH} || @H shocked, hidden puppet strings glowing in the sky
Faça as escolhas certas, ou o mundo ninja inteiro paga o preço. || @H determined portrait, giant glowing red moon behind
Cada passo que você der daqui para frente vai ecoar em todas as nações ninja, sem exceção. || @H walking on a rooftop, ripples of light spreading over the villages below
Este é o Destino Paralelo. Prepare-se para a sua primeira escolha. || dark swirling portal, purple and red energy, @H silhouette
"""),
    dict(nome="ESCOLHA 1", titulo="O ABRIGO", humor="tenso",
         local="ruined rainy village street, dark clouds, puddles", texto="""
Você tem cinco anos. Chove sem parar, e a sua aldeia virou ruína. || wide shot, burning ruined village in heavy rain, @H tiny in the street
Os soldados passaram por aqui, e você é o único que sobrou. || @H hugging his knees among broken houses, grey sky
Então, no meio da fumaça, três silhuetas encapuzadas caminham na sua direção. || three cloaked silhouettes walking through smoke, glowing eyes
Um homem de cabelo laranja, uma mulher de papel azul e um ruivo cansado. || original chibi orange-haired leader, blue-haired paper woman, tired red-haired man, rain
Eles não pedem nada. Só estendem a mão e oferecem um prato de comida quente. || a hand offering a bowl of steaming food, warm light in the rain
Você tem duas opções: aceitar o abrigo ou fugir para a floresta. || @H between two paths, a warm light and a dark forest
Se fugir, o mais provável é morrer de frio antes do amanhecer. || @H shivering alone in a dark forest, cold blue mist
Se ficar, você entra para o grupo mais perigoso que existe. || cloaked organization silhouettes under a giant red moon
Você olha para a comida, depois para os olhos cansados daquele líder. || close-up of tired eyes with glowing ringed pupils, rain
Ele não parece um monstro. Parece alguém que também perdeu tudo. || sad leader looking at the rain, soft light
Você aceita o prato e senta ao lado deles. {BOOM} || @H eating happily next to the cloaked trio, warm orange glow
Naquela noite, a Akatsuki ganha um novo membro, e o mundo ninja ainda não sabe. || old broken sign in rain, flickering lantern, organization hideout door opening
Os dias passam, e você aprende a cozinhar, a lutar e a ficar em silêncio quando precisa. || @H cooking in a hideout kitchen, tired cloaked members laughing, warm lamp
Aos poucos, aquele grupo de criminosos vira algo muito parecido com uma casa. || @H sharing a meal with the cloaked organization, warm light, paper lanterns
Mas a mulher de papel percebe uma coisa que você ainda não entendeu. || blue-haired paper woman watching @H quietly, paper flowers floating
Você é o único que pergunta por que eles escolheram a dor como caminho. || @H curious, pointing a question mark, serious faces around
Ninguém responde, e esse silêncio vai pesar nos próximos anos. || dark room silence, glowing eyes in shadows
"""),
    dict(nome="ESCOLHA 2", titulo="O MESTRE", humor="epico",
         local="training ground inside a cave, torches, stone pillars", texto="""
Dez anos depois, você já sabe lutar, mas ainda precisa de um mestre. || @H teenager training in a cave, torches, stone pillars
Dentro da Akatsuki, cada mestre ensina um tipo de poder bem diferente. || wide shot, row of cloaked masters showing different powers, sparks
Um ensina fogo e artes de marionete, e quer transformar tudo em arte explosiva. || original chibi cloaked puppeteer with wooden puppet, bright explosions
Outro é um imortal sádico, que luta por um ritual sangrento. || cloaked fighter with a huge scythe, dark red circle on the ground
Mas o terceiro é o mais perigoso, porque ele é o mais gentil. || calm cloaked swordsman with sad eyes, crimson moon behind
Ele fala baixo, carrega um peso enorme e esconde um sacrifício que ninguém imagina. || close-up of a calm face with glowing red eyes, dark tears
Você escolhe o gentil, e o treino começa debaixo de uma lua vermelha. {BOOM} || @H training with the calm cloaked swordsman, crimson moon, sparks
Ele ensina a lutar sem odiar, e a vencer sem destruir. || @H blocking a strike calmly, wind, falling leaves
Mas, entre um treino e outro, você nota algo estranho nos olhos dele. || extreme close-up of tired glowing eyes, veins, dramatic light
Ele tosse sangue e esconde a mão atrás da capa. || cloaked man hiding a bloody hand, @H watching shocked
Você pergunta se ele está doente, e ele responde com um sorriso triste. || sad smile of the cloaked man, soft golden light
Ele diz que existe uma verdade sobre a organização que você ainda não pode saber. || @H listening seriously, big question mark glowing above
Antes de morrer, ele quer que você guarde uma coisa: desconfie de quem usa máscara. || cloaked man placing a hand on @H shoulder, shadow mask behind them
Você promete, sem saber que essa promessa vai salvar milhões de vidas. {FLASH} || @H serious promise, glowing necklace, light burst
O mestre fecha os olhos, sorri e desaparece na neblina, deixando o seu anel no seu bolso. || cloaked swordsman fading into mist, silver ring glowing in @H hand
Você carrega esse anel por anos, como quem carrega um mapa para uma verdade enterrada. || @H looking at the silver ring in the moonlight, determined
"""),
    dict(nome="ESCOLHA 3", titulo="A PRIMEIRA MISSÃO", humor="tenso",
         local="desert fortress at night, sand storm, cliffs", texto="""
Aos dezessete anos, você recebe a primeira missão de verdade. || @H holding a scroll, serious, mission room, red lanterns
A Akatsuki quer capturar um monstro de cauda que vive em um vilarejo do deserto. || giant sand monster silhouette over a desert village, red moon
Você chega à fortaleza de areia no meio de uma tempestade. || wide shot, sandstorm, fortress on cliffs, @H small in front
No centro da sala, preso por correntes, há um garoto de olhos vazios. || chibi boy with dark circles under his eyes bound by chains, glowing sand
Ele é o hospedeiro do monstro, e a organização vai arrancar o poder dele à força. || huge ritual statue with glowing hands, boy in chains
Sem o monstro, o garoto morre. Todo mundo sabe disso, e ninguém diz. || @H realizing the truth, shocked eyes, red energy swirling
Os seus companheiros esperam a sua palavra para começar o ritual. || cloaked organization members waiting around a ritual circle
Você tem duas opções: obedecer ou desligar o ritual. || @H hand over a glowing red switch, two paths
Se obedecer, a missão está cumprida e você ganha o respeito de todos. || cloaked members applauding @H, red banners
Se desobedecer, você vira inimigo da única família que já teve. || cloaked members turning against @H, glowing weapons
Mas o garoto acorda, olha nos seus olhos e sussurra: eu só queria um amigo. || close-up of the boy with tears and glowing sand, soft light
Você pensa na promessa ao mestre e quebra a primeira regra da organização. {BOOM} || @H cutting the chains with a glowing kunai, sand exploding
Você tira o garoto da sala e foge pelo deserto debaixo de uma tempestade. || @H carrying the boy through the sandstorm, glowing eyes behind them
Atrás de você, um olhar frio acompanha tudo e sorri atrás da máscara. || spiral masked figure watching from a cliff, one glowing eye
Você corre sem olhar para trás, porque sabe que cada passo é uma traição e uma esperança. || @H running through sand dunes, boy on his back, storm behind
Quando a tempestade acalma, o garoto abre os olhos e pergunta o seu nome pela primeira vez. || boy waking up in @H arms, sunrise over the desert, soft golden light
"""),
    dict(nome="ESCOLHA 4", titulo="A PAZ PELA DOR", humor="epico",
         local="giant rain tower interior, dark steel, glowing rain", texto="""
Você volta para a base com o garoto, pronto para ser punido. || @H and the boy entering a huge steel tower hall, rain dripping
O líder te espera em cima da torre, de braços cruzados e olhos fundos. || tall leader with glowing ringed eyes on top of the rain tower, dramatic
Ele diz que a paz só existe se todos sentirem a mesma dor. || leader raising a hand, glowing red rings, lightning
Que o mundo precisa de um medo tão grande que ninguém ouse lutar de novo. || giant dark cloud with a shadowy fist, ninja villages below
É por isso que vocês capturam os monstros, e por isso que vocês matam. || glowing monsters trapped in a giant ritual statue, purple fire
Você respira fundo e faz a pergunta que ninguém nunca ousou fazer. || @H raising his hand, brave, tower, wind
Quem decidiu que o caminho certo era esse, e quem prometeu que ele funciona? || big glowing question mark above the tower, wind
O silêncio cai sobre a torre, e a mulher de papel dá um passo à frente. || blue-haired paper woman stepping forward, paper flowers, rain
Ela diz que concorda com você, e que já pensou nisso muitas noites. || paper woman with sad smile, rain window, soft light
Os dois olham para o líder, que parece estar em silêncio pela primeira vez. || leader staring at the rain, glowing rings fading
Você pergunta se um sonho de paz construído com sangue pode mesmo ser paz. || @H serious portrait, rain, stained glass
Ele não responde, mas os olhos dele tremem por dentro. {FLASH} || close-up of trembling glowing eyes, tears, flash of light
É a primeira vez que um líder da Akatsuki duvida do próprio plano. || cracks spreading across a giant glowing ritual statue, light leaking
E é exatamente aí que a sombra dá o próximo passo. || spiral masked shadow behind the leader, glowing eye
Naquela noite, você não consegue dormir, porque sente que alguém está contando os seus passos. || @H awake in bed, shadow of a mask on the wall, moonlight
E a verdade é que alguém está mesmo, e esse alguém nunca dorme. || spiral masked eye opening in the dark, purple glow
"""),
    dict(nome="ESCOLHA 5", titulo="O HOMEM DA MÁSCARA", humor="tenso",
         local="dark underground hall, huge statue, purple mist", texto="""
Você descobre que existe um terceiro líder, muito mais perigoso do que os outros. || @H discovering a hidden door, dark hall, purple mist
Ele usa uma máscara em espiral, e ninguém sabe o nome verdadeiro dele. || spiral masked figure in the dark, one glowing eye, cold light
Todos acham que ele é um simples colaborador, mas é ele quem decide tudo. || spiral masked figure moving chess pieces, puppet strings glowing
Escondido na sombra, ele usa a dor do líder para executar um plano maior. || shadow hands manipulating the leader like a puppet, red strings
O verdadeiro objetivo dele é prender a humanidade inteira em um sonho eterno. || giant glowing moon casting hypnotic spirals over the world
Ele aparece na sua frente e oferece um acordo com a voz de um velho amigo. || spiral masked figure offering a hand, @H in the dark
Ele diz que você pode ter o mundo que sempre quis, sem dor, sem perda, sem guerra. || illusion world, rainbow clouds, @H tempted
Mas o preço é entregar o poder dos monstros e cooperar com o plano dele. || glowing monsters chained to a giant statue, @H hand outstretched
Você lembra do mestre que cuspiu sangue e do aviso: desconfie de quem usa máscara. || memory of the calm swordsman, glowing red eyes, soft light
Você recusa a oferta, e ele sorri com uma calma que gela a alma. {BOOM} || @H refusing, defiant, black wind, shockwave
Ele diz que você já fez sua escolha, e que vai se arrepender. || masked figure turning away, red moonlight
Mas, antes de ir embora, você sussurra para a mulher de papel o que descobriu. || @H whispering to the blue-haired paper woman, paper flowers swirl
Ela fecha os olhos e entende: o inimigo estava dentro da casa o tempo todo. || paper woman realizing, wide eyes, paper birds flying
Ela promete ficar ao seu lado, e os dois começam um plano em segredo. || @H and the paper woman shaking hands, determined, rain window
Durante meses, vocês dois juntam provas, sempre em silêncio, sempre em lugares diferentes. || @H and the paper woman exchanging a folded paper note in the rain
No fundo, vocês sabem que a hora do confronto está chegando, e ela não vai esperar. || dark clouds gathering over the rain tower, lightning, wide shot
"""),
    dict(nome="ESCOLHA 6", titulo="ANTES DA BATALHA", humor="epico",
         local="ruined town square, giant craters, glowing sky, orange light", texto="""
Meses depois, o líder ataca uma aldeia para provar o poder da organização. || huge cloaked leader floating over a burning village, glowing rings
Uma criança de olhos azuis e cabelo amarelo corre na direção dele. || original chibi boy with spiky light-brown hair running, teal jacket, wind
Ele é o garoto-monstro mais teimoso que o mundo ninja já viu. || chibi boy with spiky light-brown hair and a glowing orange energy cloak, determined face
O líder o encara em silêncio, e você aparece entre os dois. {FLASH} || @H stepping between the two, light burst, wide shot
Você não luta. Você abre os braços e pede que os dois escutem. || @H with arms open, calm, wind, broken buildings
O garoto de cabelo amarelo grita que ele matou o mestre dele e destruiu a aldeia. || light-brown-haired boy shouting with tears, orange glow
O líder responde que também perdeu os amigos e que a dor é a única verdade. || leader answering, rain falling on the destroyed village
Você olha para os dois e diz uma frase simples: vocês estão sofrendo pelo mesmo motivo. || @H calm portrait, soft golden light, silence
A guerra, a dor e a vingança nunca terminaram porque ninguém quis ouvir o outro. || ninja villages in a circle with broken weapons, golden sky
Silêncio. As gotas de chuva param no ar por um instante. || raindrops frozen in the air, golden light, calm
O líder baixa a mão, e os olhos dele brilham como os de uma criança. || leader lowering his hand, tears glowing, soft light
Ele conta a verdade sobre o homem da máscara na frente de todos. {BOOM} || leader pointing at a spiral masked shadow in the sky, shock wave
O garoto de cabelo amarelo abaixa os punhos e ouve até o fim. || light-brown-haired boy listening, orange glow fading, wind
No fim, os dois lados juntam forças contra o verdadeiro inimigo, e a guerra muda de rumo. || both sides standing together facing a giant masked shadow, sunrise
Pela primeira vez em muitos anos, a chuva para de cair sobre a vila da dor. || rain stopping over the tower city, golden sunbeams breaking through clouds
E o mundo ninja descobre que a maior arma contra o ódio nunca foi o poder, e sim a conversa. || villagers looking up at the golden sky, wide shot, hopeful
"""),
    dict(nome="FECHAMENTO", titulo=None, capitulo="O desfecho", humor="calmo",
         local="sunrise over ruined village, hopeful golden light", texto="""
E quem está de pé no fim? Você, entre dois mundos que nunca se escutaram. || @H looking at the sunrise, calm, wide shot
A Akatsuki não ficou conhecida pela dor. Ficou conhecida pela escolha de recomeçar. || cloaked organization silhouettes under golden dawn, wide shot
Esse é o único jeito de vencer o plano do homem da máscara: ouvir antes de lutar. || @H gentle smile, golden light, close-up
Porque quem escuta o inimigo, às vezes descobre que ele nunca foi o inimigo. || two opposing silhouettes shaking hands, sunrise
Agora me conta nos comentários: você seguiria a Akatsuki ou fugiria para a floresta? || @H between two paths, question mark glowing
Se gostou, deixe o seu like, se inscreva no Destino Paralelo e ative o sininho. || @H smiling and waving, cheerful, golden sparkles
Em breve, uma nova escolha vai mudar o destino de outro anime. || swirling portal with different colorful anime worlds
Uma escolha. Mil consequências. Até a próxima. || @H smiling, waving goodbye, bright sunrise
"""),
]

THUMBS = [
    dict(linha1="E SE VOCÊ CRESCESSE NA", titulo="AKATSUKI?", etiqueta="A FAMÍLIA DE VILÕES", lado="esq",
         prompt="@H portrait close-up, huge shiny eyes, serious face, face filling the frame, cloaked organization silhouettes with crimson masks behind, giant red moon, vivid orange and purple explosion background"),
    dict(linha1="VOCÊ FOI ADOTADO PELOS", titulo="VILÕES", etiqueta="6 ESCOLHAS", lado="dir", inclinar=-0.08,
         prompt="@H portrait close-up, glowing amber eyes, determined smirk, face filling the frame, cloaked figures with glowing eyes behind, purple and red lightning background"),
]
THUMB_CANDIDATOS = 4
THUMB_ESCOLHA = {"A": 1, "B": 0}
