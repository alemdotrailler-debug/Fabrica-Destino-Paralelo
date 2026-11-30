"""Demon Slayer: preso na montanha da Seleção Final da Noite 1 à Noite 100 — formato DIA 100 (15–20 min).
Segue REGRAS.md (trailer, primeiro minuto rápido, Shorts de 30–40 s).
Herói, aliado, corvo e demônio ORIGINAIS; nenhum personagem protegido desenhado nos prompts."""
SLUG = "ds_noite100"
FORMATO = "dia100"
TITULO = "Sobrevivi 100 Noites PRESO na Seleção Final de Demon Slayer (Só 3 Regras)"
TITULOS = [
    "Sobrevivi 100 Noites PRESO na Seleção Final de Demon Slayer (Só 3 Regras)",
    "Fiquei Preso na Montanha dos Demônios por 100 Noites em Demon Slayer",
    "A Seleção Final Acabou… e Eu Fiquei Para Trás (100 Noites em Demon Slayer)",
]
PROTAG = ("cute chibi anime boy with spiky black hair, big amber eyes, green hooded cape over a dark navy uniform, "
          "a katana at his waist")
VILAO = ("an original tall pale demon covered in stitched patches of cloth, long needle fingers, wide stitched grin, "
         "glowing red eyes, cartoon proportions")
VOZ = "pm_alex"
VELOCIDADE = 0.95
TAGS = ["demon slayer", "kimetsu no yaiba", "seleção final", "100 noites", "dia 1 ao dia 100", "e se você",
        "caçador de onis", "glicínias", "respiração da água", "sobrevivência", "história alternativa", "anime",
        "anime e se", "destino paralelo", "história completa"]
COMENTARIO = ("Você sobreviveria 100 noites na montanha dos demônios? Qual das 3 regras você quebraria primeiro? 👇 "
              "E diga em qual anime você quer o próximo Dia 1 ao Dia 100!")
DESCRICAO = dict(
    gancho="Seis e quarenta da tarde. O sol está indo embora, a Seleção Final acabou, e você ainda está do lado errado "
           "das glicínias.",
    resumo="VOCÊ é o candidato que chegou atrasado ao portão no último amanhecer. O portão fechou. Agora você tem uma "
           "espada sem cor, um corvo que fala pouco e 100 noites numa montanha cheia de demônios. Três regras escritas "
           "na bainha. E toda meia-noite, alguém toca uma flauta no alto da montanha, e os demônios param de caçar.",
    pergunta="💬 Você sobreviveria 100 noites na montanha dos demônios? Conta nos comentários o que faria diferente.",
    proximo="O próximo Dia 1 ao Dia 100 você escolhe nos comentários!",
    hashtags=["#DemonSlayer", "#100noites", "#EseVocê"],
)

BLOCOS = [
    # TRAILER: cena forte do final + pergunta (primeiro minuto rápido: toda linha com imagem própria)
    dict(nome=None, titulo=None, capitulo="Abertura", tipo="trailer", humor="epico", fx="brasas",
         local="dark mountain forest at night, purple wisteria trees, red moon", texto="""
Você tem cem noites numa montanha cheia de demônios. E ninguém vai voltar para te buscar. {BOOM} || @H standing alone in a dark forest, many glowing red eyes between the trees
Noite cem. Você está correndo no escuro, fora das glicínias, com um demônio costurado de pele humana logo atrás. || @H running through a night forest, @V chasing far behind, moonlight
Faltam três minutos para o sol nascer. Ou três passos para ele te alcançar. || @V reaching out with long needle fingers, @H running, red sky at the horizon
Para entender como você chegou aqui, a gente precisa voltar para a noite um. || giant hourglass glowing purple, wisteria petals swirling, dramatic light
"""),
    dict(nome="NOITE 1", hora="18h40", titulo="O portão fechado", humor="tenso", fx="folhas",
         local="mountain path at sunset, giant wooden gate covered in purple wisteria flowers", texto="""
Seis e quarenta da tarde. O sol está indo embora, e você ainda está do lado errado das glicínias. || @H running uphill at sunset, purple wisteria gate far ahead
Você vê o portão de madeira lá embaixo, coberto de flores roxas. E vê ele fechar. {BOOM} || huge wooden gate closing, purple wisteria petals falling
Sete noites de Seleção Final. Você sobreviveu às sete. E chegou ao portão um minuto depois do último amanhecer. || @H breathless in front of the closed gate, shocked, golden light fading
Você é o candidato mais novo do ano. Você não é o melhor com a espada. Você é o que não desiste. || @H holding a wooden practice sword in a dojo, determined, warm light
O seu mestre, o velho Tetsu, bate duas vezes no chão com a bengala antes de cada treino e diz: o sol sempre volta. || old master with a cane tapping the floor twice, wooden dojo, morning light
Agora o sol está indo embora. E a montanha inteira começa a respirar. || dark mountain forest at dusk, mist rising, shadows moving between trees
{DICA} Aqui vai o que ninguém te conta. Os demônios desta montanha foram capturados e soltos aqui de propósito. Eles não podem descer, porque as glicínias florescem o ano inteiro em volta deles. || ring of purple wisteria trees around a dark mountain, glowing petals, wide shot
E as glicínias que prendem eles lá dentro agora também prendem você. || +
Você corre de volta para a última árvore de glicínia antes da trilha e senta embaixo dela. || @H sitting under a glowing wisteria tree at night, holding his sword
{REGRA:1|AO PÔR DO SOL, ESTEJA DEBAIXO DAS GLICÍNIAS} Você grava três regras na bainha da espada. Regra número um. Ao pôr do sol, esteja debaixo das glicínias. || @H carving letters on a wooden sword sheath, moonlight
{REGRA:2|ÁGUA E FOGO PRIMEIRO} Regra número dois. Água e fogo primeiro. || +
{REGRA:3|TODA NOITE UMA MARCA} Regra número três. Toda noite uma marca. Porque quem perde a conta, perde o resto. || close-up of tally marks on a sword sheath, purple light
Inventário. Uma espada que ainda não mudou de cor, um cantil pela metade, três bolinhos de arroz e uma pederneira. || inventory on a flat stone: katana with grey blade, half canteen, three rice balls, flint
E, pousado no galho acima de você, um corvo preto com um olho branco, que inclinou a cabeça e disse uma palavra só: fome. || black crow with one white eye on a wisteria branch, tilting its head, night
"""),
    dict(nome="NOITE 2", hora="00h00", titulo="A flauta da meia-noite", humor="calmo", fx="poeira",
         local="night mountain forest, full moon, purple mist", texto="""
Meia-noite. Você acorda com um som que não combina com uma montanha de demônios. Uma flauta. || @H waking up under a wisteria tree, listening, moonlight
Ela toca lá no alto, triste, devagar. E todos os barulhos da floresta param ao mesmo tempo. || distant mountain peak under the moon, thin music notes floating in the air
Nenhum galho estalando, nenhum passo, nenhum rosnado. Os demônios pararam de caçar para ouvir. || +
A flauta toca três minutos e some. Logo depois, os gritos voltam. || @H hugging his sword, eyes wide, red eyes appearing in the dark forest
Você grava um risco na bainha pela noite e, embaixo, um pequeno ponto para a flauta. Você anota mesmo assim. || close-up of a sword sheath with tally marks and a small dot, candle light
"""),
    dict(nome="NOITE 5", hora="06h10", titulo="Água e fogo", humor="calmo", fx="poeira",
         local="mountain stream at sunrise, purple wisteria on the banks", texto="""
Seis e dez da manhã. O sol nasce e a montanha vira outro lugar. Verde, bonita, silenciosa. || sunrise over a green mountain stream, wisteria trees, peaceful
{DICA} Aqui vai o que ninguém te conta. Demônio nenhum aguenta a luz do sol. Por isso o dia é seu, e a noite é deles. || sun rays hitting a dark cave entrance, smoke rising, dramatic contrast
Você enche o cantil no riacho e ferve a água no fogo feito com a pederneira. || @H boiling water in a small pot over a campfire by a stream
O corvo pousa no seu ombro e repete: fome. Você divide o último bolinho de arroz com ele e dá um nome. Kuro. || @H sharing a rice ball with a black crow on his shoulder, smiling
"""),
    dict(nome="NOITE 11", hora="16h50", titulo="A escolha da fome", humor="tenso", fx="folhas",
         local="abandoned mountain shrine at golden hour, long shadows", texto="""
Quatro e cinquenta da tarde. O arroz acabou faz cinco dias. Lá no meio da floresta, sem glicínia nenhuma por perto, tem um santuário abandonado com uma horta velha. || @H looking at an old shrine in the forest from far away, hungry, golden hour
O que pode dar errado é simples. Se escurecer com você lá, a regra número um não te protege mais. || +
Você calcula o tempo pela sombra das árvores. Quarenta minutos para ir, colher e voltar. || @H measuring the shadow of a tree with his hand, serious
Você volta com nabos, gengibre e um pote de ameixa salgada, cinco minutos antes do sol sumir. || @H running back with a cloth bag full of vegetables, sunset behind him
E, no batente do santuário, você viu uma coisa que não sai da sua cabeça. Marcas de unha. Muitas. Em fila. || deep claw marks on an old wooden shrine door, eerie light
"""),
    dict(nome="NOITE 17", hora="23h30", titulo="O Costureiro", humor="tenso", fx="cinzas",
         local="dark forest clearing at night, red moon, torn uniforms hanging from branches", texto="""
Onze e meia da noite. Do alto da sua árvore, você vê ele pela primeira vez. || @H hiding high on a wisteria branch, looking down, red moon
Um demônio alto, branco como cera, com o corpo inteiro coberto de retalhos de pano costurados na pele. {BOOM} || @V standing in a clearing, stitched cloth patches, red moon behind
Os retalhos são pedaços de uniformes. Uniformes de candidatos que não voltaram. || torn dark uniforms hanging from tree branches like flags, night
{DICA} Aqui vai o que ninguém te conta. Um demônio fica mais forte a cada pessoa que devora. Os mais fortes ganham um poder próprio, a arte demoníaca de sangue. || @V glowing red veins, threads floating around his fingers, dark aura
Ele cheira o ar, olha direto para a sua árvore e sorri. Mas não chega perto. As flores queimam o nariz dele. || +
Você chama ele de Costureiro. E pela primeira vez, você tem um inimigo com nome. || @H gripping his sword tightly, fearful eyes, purple petals falling
"""),
    dict(nome="NOITE 21", hora="01h40", titulo="A voz na floresta", humor="tenso", fx="poeira",
         local="pitch dark forest at night, faint purple glow of wisteria, fog", texto="""
Uma e quarenta da madrugada. Da escuridão, além das flores, vem uma voz. Socorro. Alguém me ajuda. || @H sitting up under a wisteria tree, alarmed, staring into dark fog
É voz de menina. Igual à de uma candidata que dividiu a fogueira com você na primeira noite da Seleção. || +
O que pode dar errado é simples. Se ela estiver viva, você precisa ir. Se não estiver, quem está chamando quer que você vá. || @H gripping his sword, torn between staying and running, fog moving
{DICA} Aqui vai o que ninguém te conta. Alguns demônios imitam vozes de pessoas que já devoraram. Eles aprendem o nome, o jeito de falar e até o choro. || shadowy figure in the fog with a human mouth, eerie glow
Você não sai. Você fica embaixo das flores, tapa os ouvidos e conta as respirações até o sol nascer. || @H curled under the wisteria tree covering his ears, petals falling
De manhã, na lama, pegadas enormes param bem na borda das glicínias. E dão a volta. || huge clawed footprints stopping at a line of fallen wisteria petals, morning light
Kuro pousa no seu ombro e diz a segunda palavra que aprendeu. Esperto. || black crow on @H shoulder, sunrise, @H relieved
"""),
    dict(nome=None, titulo=None, capitulo="Se você chegou agora (Noite 25)", tipo="virada", humor="calmo", fx="cinzas",
         local="purple dusk sky over the mountain", texto="""
A maioria das pessoas acha que o primeiro mês numa montanha de demônios é sobre lutar. Não é. É sobre o que falta. Comida, sono e luz. || @H sitting under a wisteria tree at dusk, tired, crow on his shoulder
Antes da noite cinquenta, você vai descobrir quem toca a flauta. E vai descobrir por que o Costureiro não tem pressa. || distant mountain peak with a small glowing hut, purple dusk
{RESUMO} Se você chegou agora, aqui está onde você está. Você perdeu o portão da Seleção Final por um minuto e está preso na montanha dos demônios há vinte e cinco noites. || =13
Você vive debaixo das glicínias, com um corvo chamado Kuro, uma flauta que toca à meia-noite e um demônio costurado que já sabe o seu cheiro. || +
"""),
    dict(nome="NOITE 31", hora="12h00", titulo="A cabana do alto", humor="calmo", fx="poeira",
         local="mountain summit at noon, small wooden hut surrounded by wisteria", texto="""
Meio-dia. De dia, você sobe até o alto da montanha, de onde vem a flauta. || @H climbing a steep rocky trail in bright daylight
Lá em cima, cercada por um anel de glicínias, tem uma cabana de madeira. E na porta, um velho de cabelo branco, sem a perna esquerda, com uma flauta de bambu na mão. || old man with white hair and one leg, sitting at a hut door with a bamboo flute, wisteria around
Ele te olha de cima a baixo e diz: cheguei atrasado ao portão também. Faz quarenta anos. || +
O nome dele é Genzo. Ele foi caçador de demônios, perdeu a perna aqui e nunca desceu. || old man pointing at old scars, sunlight through the window, warm
"""),
    dict(nome="NOITE 38", hora="00h00", titulo="Por que a flauta", humor="calmo", fx="poeira",
         local="inside a wooden hut at midnight, candle light, wisteria outside", texto="""
Meia-noite. Você está do lado do Genzo quando ele toca. E dessa vez você entende. || old man playing a bamboo flute by candle light, @H listening
{DICA} Essa é a parte que quase ninguém pensa. Muitos demônios lembram vagamente de quando eram gente. Uma música da vida passada pode fazer eles pararem, só por um instante. || shadowy demon silhouettes standing still in the forest, tears glowing, moonlight
Genzo toca a música que as mães da vila cantavam para as crianças dormirem. Três minutos por noite, ele dá aos candidatos três minutos de paz. || +
Ele ensina você a respirar do jeito certo. Fundo, até a ponta dos pés. É a base de toda técnica de respiração dos caçadores. || @H breathing deeply with eyes closed, blue water-like aura around him
"""),
    dict(nome="NOITE 46", hora="05h50", titulo="O que o Genzo sabia", humor="tenso", fx="poeira",
         local="hut interior at dawn, old wooden wall full of carved marks", texto="""
Cinco e cinquenta da manhã. Na parede da cabana, o Genzo gravou quarenta anos de marcas. E, a cada cem riscos, um desenho de portão aberto. || wooden wall covered in tally marks and small gate drawings, dawn light
A Seleção Final não acontece uma vez só. Ela volta. E, quando volta, o portão abre de novo. || +
Você conta os riscos depois do último portão. Se a conta estiver certa, a próxima Seleção começa perto da sua noite cem. || @H counting marks with his finger, surprised, sunrise through the window
E o Genzo diz a frase que muda tudo: eu nunca consegui chegar ao portão. Ele fica no lado da floresta onde o Costureiro caça. || old man looking out the window at a dark forest, serious, dawn
"""),
    dict(nome="NOITE 52", hora="15h30", titulo="Mudas de glicínia", humor="calmo", fx="folhas",
         local="mountain slope in afternoon sun, young wisteria plants in the ground", texto="""
Três e meia da tarde. Genzo te mostra um segredo de quarenta anos: as glicínias da cabana foram plantadas por ele, galho por galho. || old man showing a young wisteria cutting in his hand, afternoon sun
{DICA} Essa é a parte que quase ninguém pensa. A glicínia pega de muda. Um galho cortado, enterrado em terra úmida, vira uma planta nova. Devagar, mas vira. || close-up of a wisteria cutting planted in moist soil, small roots, sunlight
Então vocês começam um caminho. Uma muda a cada vinte passos, da cabana em direção ao portão. || @H planting wisteria cuttings along a forest path, old man watching
Se der tempo de florescer, no dia certo você vai poder andar no escuro de flor em flor. || line of small blooming wisteria plants along a path, purple glow, dusk
O Genzo diz que nunca teve ninguém para cavar com ele. E ri, olhando a terra nas suas mãos. || old man laughing, @H with dirty hands, warm golden light
"""),
    dict(nome=None, titulo=None, capitulo="Se você chegou agora (Noite 50)", tipo="virada", humor="tenso", fx="cinzas",
         local="mountain at dusk, red sky", texto="""
A maioria das pessoas acha que o pior numa montanha de demônios é estar sozinho. Não é. O pior é ter alguém para perder. || @H and the old man on the hut porch at dusk, crow between them
Antes da noite setenta e cinco, o Costureiro vai subir a montanha. Uma tempestade vai arrancar metade das glicínias. E a flauta vai parar de tocar. || @V silhouette climbing the mountain under a storm sky, lightning
{RESUMO} Se você chegou agora: cinquenta noites presas na montanha. Um velho caçador chamado Genzo, um corvo chamado Kuro e uma parede que conta até o portão abrir de novo. || =51
"""),
    dict(nome="NOITE 58", hora="14h00", titulo="A espada sem cor", humor="epico", fx="faiscas",
         local="mountain clearing in daylight, training ground, wooden dummies", texto="""
Duas da tarde. Genzo treina você todo dia, enquanto o sol protege os dois. || @H swinging his katana at wooden dummies, old man watching, bright day
{DICA} Aqui vai o que ninguém te conta. Só duas coisas matam um demônio de verdade: a luz do sol, ou um corte no pescoço feito com uma espada forjada para isso. Todo o resto ele regenera. || katana slicing through the air, glowing blade edge, sparks
Num treino, a sua lâmina cinza fica azul por um segundo, como água refletindo o céu. {FLASH} || @H holding a katana whose blade glows blue like water, amazed
Genzo sorri pela primeira vez. Água, ele diz. Respiração da água. Era a minha também. || old man smiling proudly, blue light on his face, sunset
"""),
    dict(nome="NOITE 66", hora="02h20", titulo="A tempestade", humor="tenso", fx="chuva",
         local="mountain in a violent rainstorm at night, lightning, broken wisteria trees", texto="""
Duas e vinte da madrugada. A tempestade arranca as flores de glicínia como se fossem papel. {BOOM} || violent storm ripping purple wisteria petals off trees, lightning
O anel de flores em volta da cabana fica cheio de buracos. E, no clarão de um raio, você vê ele no meio da chuva. {FLASH} || @V standing in the rain near the hut, lightning flash, wide grin
O Costureiro esperou sessenta e seis noites por uma brecha. E a brecha chegou. || +
Genzo acende todas as lamparinas da cabana e pega a espada que não usava fazia quarenta anos. || old man lighting oil lamps and drawing an old katana, storm outside, determined
{DICA} Aqui vai o que ninguém te conta. Fogo e luz de lamparina assustam, mas não matam demônio nenhum. Só ganham tempo até o sol. || oil lamps glowing in a dark hut, shadows of claws on the walls
Vocês dois ficam de costas um para o outro no meio da cabana, contando os minutos até o amanhecer. || @H and the old man back to back with swords drawn, lamp light, storm
Quatro e meia. O telhado range. Cinco horas. Uma linha branca atravessa a janela e corta a lamparina ao meio. {BOOM} || glowing thread slicing an oil lamp in half, sparks, darkness
"""),
    dict(nome="NOITE 67", hora="05h30", titulo="O último nascer do sol", humor="calmo", fx="brasas",
         local="mountain hut at dawn, broken door, golden sunrise", texto="""
Cinco e meia da manhã. O Genzo te empurra para o porão da cabana e fecha a tampa. Leva a flauta, ele diz. E toca para mim. || old man pushing @H into a cellar, closing a trapdoor, candle light
Você escuta a espada dele bater três vezes, como as batidas da bengala do seu mestre. Depois, silêncio. || +
Quando o sol entra pela porta quebrada, o Costureiro sumiu, fugindo da luz. E o Genzo está sentado na varanda, olhando o nascer do sol, com a espada no colo. || old man sitting peacefully on a porch at sunrise, sword on his lap, golden light
Na mão dele, embrulhada num pano, tem uma carta com o seu nome. Diz só: continue cavando o caminho. O sol sempre volta. || old letter in a cloth wrapping on an old man's lap, golden sunrise
É a mesma frase do seu mestre. Você nunca contou essa frase para ele. || +
Ele não acorda mais. Você enterra o Genzo no alto da montanha e, à meia-noite, toca a flauta pela primeira vez. Errado, tremendo, mas toca. || @H playing a bamboo flute next to a small grave on a hilltop at night, crow beside him
"""),
    dict(nome=None, titulo=None, capitulo="Se você chegou agora (Noite 75)", tipo="virada", humor="calmo", fx="cinzas",
         local="hilltop grave at dusk, bamboo flute on a stone", texto="""
A maioria das pessoas acha que o mais difícil é ficar sozinho. Não é. O mais difícil é voltar a ficar sozinho depois de descobrir como é não estar. || @H sitting by a grave at dusk, crow on his shoulder, flute in hand
{RESUMO} Se você chegou agora: setenta e cinco noites na montanha. O Genzo se foi. Sobrou você, o Kuro, uma flauta, uma espada que fica azul e uma parede que diz que o portão abre perto da noite cem. || =86
"""),
    dict(nome="NOITE 80", hora="13h10", titulo="Kuro", humor="tenso", fx="poeira",
         local="forest path in daylight, small blooming wisteria plants, sunbeams", texto="""
Uma e dez da tarde. Metade das mudas morreu na tempestade. A outra metade está florindo. || row of small wisteria plants, some dead and some blooming, sunbeams
Entre a última muda viva e o portão sobram oitocentos metros de floresta sem flor nenhuma. || @H looking down a long dark forest path, worried, midday
{DICA} Aqui vai o que ninguém te conta. Os corvos dos caçadores não são só mensageiros. Eles voam na frente e avisam onde estão os demônios. || black crow flying high above a forest, sharp eye, sunlight
Kuro passa a semana inteira voando aquela trilha, ida e volta, até decorar cada árvore. || +
Na volta de um voo, ele chega com uma pena arrancada e um corte na asa. Você enfaixa a asa com a faixa da sua testa. || @H bandaging a crow's wing with a cloth headband, gentle, warm light
Ele te olha e diz a terceira palavra que aprendeu: junto. || black crow with a bandaged wing looking at @H, emotional, sunset
"""),
    dict(nome="NOITE 90", hora="17h00", titulo="O plano", humor="tenso", fx="poeira",
         local="mountain forest at golden hour, path toward a distant gate", texto="""
Cinco da tarde. Você estuda a trilha até o portão todo dia, com o sol alto. São quarenta minutos correndo. || @H running a forest trail in daylight, timing himself
O que pode dar errado é simples. O portão abre ao amanhecer. Para chegar na hora, você vai ter que sair debaixo das glicínias ainda de noite. || +
Kuro voa na frente e volta: caminho livre. Caminho livre. Ele aprendeu duas palavras novas. || black crow flying over the forest, golden light
Você treina a música da flauta todas as noites, à meia-noite, até não errar mais nenhuma nota. || @H playing a bamboo flute alone on the hut porch at midnight, moonlight
Se o Genzo estava certo, três minutos de música podem valer mais que qualquer espada. || +
E toda noite, na borda das flores, os olhos vermelhos do Costureiro ficam um pouco mais perto. || red glowing eyes at the edge of wisteria flowers in the dark, close
"""),
    dict(nome="NOITE 100", hora="04h20", titulo="Noite 100", humor="epico", fx="brasas",
         local="dark mountain forest before dawn, red horizon, purple wisteria gate far away", texto="""
Noite cem. Quatro e vinte da manhã. Você faz a última marca na bainha. Cem. || close-up of a sword sheath full of tally marks, candle light, before dawn
Regra número um. Ao pôr do sol, esteja debaixo das glicínias. Durante cem noites você obedeceu. || @H standing at the edge of the wisteria ring, looking into the dark forest
Hoje você sai. Você corre no escuro, com o Kuro voando na frente e a flauta presa no cinto. || @H running through a dark forest, crow flying ahead, flute on his belt
As mudas de glicínia passam do seu lado no escuro, uma a cada vinte passos, brilhando roxo como lanternas. || @H running past small glowing wisteria plants in the dark, like lanterns
Uma muda. Outra muda. Outra. E depois da última, só escuro. || +
No meio da trilha, ele aparece. O Costureiro. Ele estava esperando exatamente isso. {BOOM} || @V jumping out of the darkness in front of @H, threads flying, red eyes
As linhas dele cortam as árvores ao redor. Você respira fundo, até a ponta dos pés, como o Genzo ensinou. || @H in a stance, blue water aura, threads cutting trees around him
A sua lâmina fica azul e corta as linhas uma por uma. Mas o pescoço dele está longe demais. || blue glowing katana slicing through glowing threads, sparks
Então você faz a única coisa que ele não espera. Você para, pega a flauta e toca a música da vila. || @H playing a bamboo flute in the middle of a fight, the demon frozen
O Costureiro congela. Por três segundos, os olhos dele parecem de gente. || @V frozen with human-like sad eyes, moonlight
Três segundos bastam. O céu atrás dele fica laranja. O sol nasce. {FLASH} || sunrise light hitting the demon, he starts turning to ash, golden explosion
Ele vira cinza na luz, e as linhas caem no chão como fios de cabelo. || ash and threads drifting in golden sunlight, peaceful
Lá embaixo, o portão de glicínias se abre. E um caçador de uniforme escuro olha para você, surpreso. || huge wooden wisteria gate opening at sunrise, a swordsman in dark uniform looking surprised
Kuro pousa no seu ombro, com a asa ainda enfaixada, e diz as três palavras de uma vez: fome, esperto, junto. || crow with a bandaged wing landing on @H shoulder, sunrise
Você é o candidato do ano passado, ele diz. O seu mestre manda cartas para cá todo mês. || swordsman putting a hand on @H shoulder, sunrise, crow flying above
Você olha para trás uma última vez. No alto da montanha, a cabana do Genzo pega o primeiro sol do dia. || mountain summit with a small hut glowing in the first sunlight
Seis e quarenta da manhã. O sol está nascendo, e desta vez você está do lado certo das glicínias. || @H walking out through the wisteria gate into golden sunrise, smiling, crow on his shoulder
Uma escolha. Mil consequências. Comenta qual das três regras você quebraria primeiro, e em qual anime você quer o próximo Dia 1 ao Dia 100. || @H waving goodbye, giant hourglass glowing in the sky, wisteria petals
"""),
]

THUMBS = [
    dict(prompt="@H angry and determined with a dirty scratched cheek, holding a katana with a blue glowing blade, "
                "@V grinning right behind him, dark forest with purple wisteria, red moon",
         linha1="NINGUÉM VOLTOU...", titulo="NOITE\n100", etiqueta="SÓ 3 REGRAS"),
    dict(prompt="@H shocked holding a bamboo flute, glowing red eyes in the dark forest behind him, purple wisteria petals",
         linha1="PRESO COM ELES...", titulo="NOITE\n100", etiqueta="1 FLAUTA"),
]
THUMB_CANDIDATOS = 4

# Shorts de 30–40 s (75–100 palavras), começando no conflito; "=N" usa as imagens do longo (não gasta cota).
SHORTS = [
    dict(titulo="Você Perdeu o Portão por 1 Minuto. E Agora? 😱 #shorts", texto="""
O portão da Seleção Final fecha na sua frente. Por um minuto. {BOOM} || =6
Agora você está preso numa montanha cheia de demônios. Por cem noites. || =1
Só uma coisa te protege: as flores de glicínia. Demônio nenhum chega perto delas. || =11
Então você grava a regra número um na bainha da espada. Ao pôr do sol, esteja debaixo das glicínias. || =14
E o corvo pousado no galho diz uma palavra só: fome. || =18
Você aguentaria cem noites? A história completa está no canal. || =13
"""),
    dict(titulo="Por Que os Demônios Param Quando a Flauta Toca? #shorts", texto="""
Meia-noite. Numa montanha cheia de demônios, alguém toca uma flauta. || =19
E todos os demônios param de caçar. Ao mesmo tempo. || =20
Muitos demônios lembram vagamente de quando eram gente. || =55
Uma música da vida passada faz eles pararem. Só por três minutos. || =56
Quem toca é um velho caçador que chegou atrasado ao portão. Faz quarenta anos. || =51
Três minutos que, na noite cem, valem uma vida. A história completa está no canal. || =109
"""),
    dict(titulo="Você Sairia das Flores Para Chegar ao Portão? #shorts", texto="""
Noite cem. O portão abre ao amanhecer, e você está do lado errado da montanha. || =101
Para chegar, você precisa sair das glicínias ainda no escuro. {BOOM} || =103
E o demônio costurado estava esperando exatamente isso. || =106
Você toca a flauta. Ele congela. Três segundos. || =109
O sol nasce atrás dele. {FLASH} || =111
Ele vira cinza, e o portão de glicínias se abre na sua frente. || =113
Você teria coragem de sair das flores? A história completa está no canal. || =117
"""),
]
