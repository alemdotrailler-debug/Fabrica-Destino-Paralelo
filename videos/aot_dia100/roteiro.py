"""Renasci em Attack on Titan e Sobrevivi do Dia 1 ao Dia 100 Fora das Muralhas — formato DIA 1 AO DIA 100 (15–20 min).
Herói ORIGINAL ("você"), aliados e titã originais; nenhum personagem protegido desenhado nos prompts."""
SLUG = "aot_dia100"
FORMATO = "dia100"
TITULO = "Renasci em Attack on Titan e Sobrevivi do Dia 1 ao Dia 100 Fora das Muralhas"
TITULOS = [
    "Renasci em Attack on Titan e Sobrevivi do Dia 1 ao Dia 100 Fora das Muralhas",   # desafio + número + lugar proibido
    "Deixado Fora das Muralhas: Do Dia 1 ao Dia 100 em Attack on Titan",              # situação extrema + série
    "100 Dias Sozinho Fora das Muralhas em Attack on Titan. Só 3 Regras",              # número + regra secreta
]
PROTAG = ("cute chibi anime boy with spiky black hair, big amber eyes, green hooded cape over a brown jacket "
          "with leather belts and straps")
VILAO = ("an original gigantic lanky humanoid giant with a huge frozen grin, tiny round eyes, messy pale hair, "
         "grey skin, no clothes, cartoon proportions")
VOZ = "pm_alex"
VELOCIDADE = 0.95
TAGS = ["attack on titan", "dia 1 ao dia 100", "100 dias", "e se você", "renasci em attack on titan",
        "fora das muralhas", "shingeki no kyojin", "tropa de exploração", "titãs", "sobrevivência",
        "história alternativa", "anime", "anime e se", "destino paralelo", "história completa"]
COMENTARIO = ("Você sobreviveria 100 dias fora das muralhas? Qual das 3 regras você quebraria primeiro? 👇 "
              "E diga em qual anime você quer o próximo Dia 1 ao Dia 100!")
DESCRICAO = dict(
    gancho="Cinco e quarenta da manhã. Você acorda com a boca cheia de terra, fora das muralhas. "
           "A formação foi embora. E você ficou para trás.",
    resumo="VOCÊ é o cadete que cuidava dos cavalos da Tropa de Exploração. Sem cavalo, com o gás quase no fim e um só "
           "sinalizador, você tem que sobreviver 100 dias no território perdido. Três regras escritas no cabo da lâmina. "
           "E toda madrugada, às três e dez, um sino toca três vezes numa vila onde não mora ninguém.",
    pergunta="💬 Você sobreviveria 100 dias fora das muralhas? Conta nos comentários o que faria diferente.",
    proximo="Demon Slayer: Preso na Montanha da Seleção Final da Noite 1 à Noite 100",
    hashtags=["#AttackOnTitan", "#100dias", "#EseVocê"],
)

BLOCOS = [
    dict(nome="DIA 1", hora="05h40", titulo="Deixado para trás", humor="tenso", fx="poeira",
         local="misty grass field at dawn outside a gigantic stone wall far away, pink and grey sky", texto="""
Cinco e quarenta da manhã. Você acorda com a boca cheia de terra e o rosto molhado de orvalho. || @H waking up face down in wet grass at dawn, mist
Não é o frio que te acorda. É o silêncio. Nenhum cavalo, nenhuma voz, nenhuma ordem gritada. || +
Você se senta. A sua capa verde está rasgada no ombro, e as tiras do equipamento ainda estão presas nas suas pernas. || @H sitting up in the grass, torn green cape, worried
Lá longe, no horizonte, uma linha cinza corta o céu inteiro. A muralha. Pequena desse jeito, ela fica a dias de distância. || tiny grey giant wall on the far horizon, huge empty field, @H small silhouette
Você é o cadete mais novo da Tropa de Exploração. Você não luta na frente. Você cuida dos cavalos. || @H brushing a brown horse in a stable, warm morning light
Escova, ferradura, água no balde. E todo dia, antes de sair, o Sargento Brann bate duas vezes no cabo da espada e diz: hoje todo mundo volta. || stern bearded sergeant tapping his sword hilt twice, soldiers in green capes behind
Ontem, ninguém voltou com você. A névoa veio rápida, alguém gritou titã, e o seu cavalo empinou. {BOOM} || horse rearing in thick fog, giant shadow in the mist, @H falling
Você lembra do chão chegando. Depois disso, só escuro. || +
Você grita o nome do Brann. Grita o nome da Mila, a médica. Grita o nome do Teo, o cozinheiro. O vento leva tudo embora. || @H shouting with hands around mouth, empty field, wind
Seis e meia. O sol sobe e mostra o tamanho do problema. Você está no território que a humanidade perdeu anos atrás. || sunrise over abandoned farmland, broken fences, ruined houses
{DICA} Aqui vai o que ninguém te conta. Um titã não precisa de fome para comer gente. Ele não come para viver. Ele come porque sente você. || huge grinning giant silhouette crouching over a field, sunlight
E tem uma coisa que todo soldado aprende no primeiro dia: eles quase não se mexem no escuro. Titã depende do sol. || +
Você pega a lâmina e grava três frases no cabo de madeira, letra pequena e funda. || @H carving tiny letters on a wooden sword handle with a knife
{REGRA:1|NUNCA FIQUE NO CHÃO ENQUANTO HOUVER SOL} Regra número um. Nunca fique no chão enquanto houver sol. || +
{REGRA:2|ÁGUA PRIMEIRO, SEMPRE} Regra número dois. Água primeiro, sempre. || @H holding an empty water canteen upside down, dry lips
{REGRA:3|TODO DIA UMA MARCA} Regra número três. Todo dia uma marca. Porque quem perde a conta perde o resto. || +
Inventário. Duas lâminas, um equipamento de manobra com o gás quase no fim, uma pistola sinalizadora com um único cartucho vermelho, um cantil vazio e meio pão duro. || inventory laid on a flat stone: two blades, gas canister, flare gun with one red cartridge, empty canteen, hard bread
É isso que você tem contra o resto da sua vida. || +
"""),
    dict(nome="DIA 2", hora="11h20", titulo="A árvore gigante", humor="tenso", fx="folhas",
         local="forest of colossal trees taller than buildings, sun rays", texto="""
Onze e vinte. Você anda pela beira de uma floresta de árvores tão grandes que o tronco parece uma parede. || @H walking small among colossal tree trunks, sun rays
{DICA} Aqui vai o que ninguém te conta. A Tropa usa essas florestas como abrigo. Titã é alto, mas é desajeitado. Ele não consegue subir num tronco desses. || giant failing to climb a colossal tree, scratching the bark, comic
Você gasta um único disparo de gás para subir até o primeiro galho, a {NUM:20|METROS} do chão. || @H flying up with grappling hooks and gas burst to a huge branch
O ponteiro do cilindro desce quase até o fim. Agora, cada disparo vale mais que comida. || close-up of a gas pressure gauge almost empty, red zone
Lá de cima, você vê um riacho brilhando entre as árvores, e uma colina com uma vila abandonada e uma torre de sino. || view from a high branch: stream, hill with an abandoned village and a bell tower
Regra número dois. Água primeiro. Você desce só quando a sombra das árvores cobre o chão inteiro. || +
"""),
    dict(nome="DIA 3", hora="03h10", titulo="O sino da colina", humor="calmo", fx="poeira",
         local="night forest, full moon, blue light", texto="""
Três e dez da madrugada. Você acorda no galho, amarrado pelo cinto ao tronco, e escuta. || @H sleeping tied to a huge branch at night, moonlight, eyes opening
Lá na colina, um sino toca. Uma vez. Duas vezes. Três vezes. E para. || distant bell tower on a hill under the moon, sound waves
Ninguém mora naquela vila há anos. Você sabe disso. Todo mundo sabe disso. || +
Você grava um risco no cabo da lâmina para o dia, e embaixo, um pontinho para o sino. Você anota mesmo assim. || close-up of a sword handle with tally marks and a small dot, moonlight
"""),
    dict(nome="DIA 9", hora="14h00", titulo="A vila abandonada", humor="tenso", fx="cinzas",
         local="abandoned medieval village, broken roofs, overgrown streets, bright afternoon", texto="""
Catorze horas. A água do riacho te manteve vivo, fervida num capacete velho que você achou na trilha. || @H boiling water in an old helmet over a small fire, forest
{DICA} Essa é a parte que quase ninguém pensa. Água de rio parece limpa e mesmo assim deixa você doente. Ferver por pelo menos um minuto é o que salva. || +
Mas a fome está ganhando. Então você decide ir até a vila da colina, pelos telhados, sem pisar no chão. || @H jumping between broken rooftops of an abandoned village
Regra número um. Você pula de telhado em telhado, de muro em muro, como um gato. || +
Na igreja da praça, a porta está aberta. Lá dentro, num porão, uma caixa de lata com um caderno de capa de couro. || dusty church cellar, tin box with a leather notebook, candle light
Na primeira página: Diário de Konrad, Tropa de Exploração. Ele também foi deixado para trás. || +
Ele escreveu sobre a água, sobre os telhados, sobre a saudade de uma filha chamada Ada. || old handwritten diary pages, drawings of rooftops and a river
E no meio do diário, uma frase sublinhada duas vezes: Não suba na torre de dia. || close-up of an underlined sentence in the diary, dramatic light
"""),
    dict(nome="DIA 17", hora="06h10", titulo="O Sorridente", humor="tenso", fx="poeira",
         local="abandoned village square at sunrise, long shadows", texto="""
Seis e dez. Você está num telhado quando o chão treme. Não é um tremor. É um passo. {BOOM} || @H crouching on a rooftop, shocked, dust rising from the street
Entre as casas aparece um titã magro, de pernas compridas, com um sorriso congelado de orelha a orelha. || @V walking between houses, huge frozen grin, sunrise
Ele não anda como os outros. Ele para, gira a cabeça e corre de lado, sem motivo nenhum. || @V running sideways in a strange pose, dust, abandoned street
{DICA} Aqui vai o que ninguém te conta. Esse é um anormal. Titã comum vai direto no humano mais perto. O anormal ignora todo padrão. É por isso que ele mata quem acha que sabe o que vem. || +
Você fica parado como pedra. Ele passa a três casas de distância, cheira o ar e vai embora. || @H frozen still on a roof, the grinning giant passing in the background
Você chama ele de Sorridente. E pela primeira vez, você tem um inimigo com nome. || +
"""),
    dict(nome="DIA 21", hora="17h30", titulo="A escolha da fome", humor="tenso", fx="poeira",
         local="open farmland at golden hour, old barn far away, long shadows", texto="""
Cinco e meia da tarde. Faz três dias que você só come raiz e casca de árvore. As suas mãos tremem quando você segura a lâmina. || @H weak and hungry on a rooftop, trembling hands, golden hour
Lá embaixo, a quatrocentos metros, tem um celeiro velho. E você ouviu uma galinha cacarejar lá dentro. || old barn in an open field at golden hour, chickens near the door
O que pode dar errado é simples. São quatrocentos metros de campo aberto, sem uma árvore, sem um telhado. Você estaria no chão. || +
Regra número um. Você pode esperar mais um dia e ficar mais fraco. Ou pode usar o que o primeiro dia te ensinou. || @H thinking, two paths drawn in the sky: barn and rooftop
Você espera o último pedaço de sol sumir atrás da colina. Titã fica lento quando a luz vai embora. Aí você corre. || @H running across a field at dusk, sun disappearing behind a hill
Você volta com seis ovos dentro da capa e uma galinha debaixo do braço, rindo sozinho como criança. || @H laughing on a roof holding a chicken and eggs, dusk
"""),
    dict(nome=None, titulo=None, capitulo="Se você chegou agora (Dia 25)", tipo="virada", humor="calmo", fx="cinzas",
         local="purple dusk sky over abandoned village", texto="""
A maioria das pessoas acha que o primeiro mês fora das muralhas é sobre os titãs. Não é. É sobre o que falta. Água, comida, gás. || @H sitting on a church roof at dusk, looking at the horizon
O segundo mês é sobre o que aparece. Antes do dia cinquenta, você vai descobrir quem anda deixando pegadas na lama. || small muddy footprints next to big boot prints, dusk
Vai descobrir o que o Konrad sabia sobre aquela torre. E vai aprender que o sino não toca à toa. || +
{RESUMO} Se você chegou agora, aqui está onde você está. Você é o cadete dos cavalos, deixado fora das muralhas há vinte e cinco dias. || @H standing on a rooftop, wind in the cape, abandoned village below
Você vive nos telhados de uma vila abandonada, com um sino que toca às três e dez, o diário de um soldado chamado Konrad e um titã anormal que sorri. || +
"""),
    dict(nome="DIA 31", hora="05h50", titulo="As pegadas e a cachorra", humor="calmo", fx="poeira",
         local="muddy village street at dawn, mist", texto="""
Cinco e cinquenta. Na lama da rua, pegadas de pés pequenos. E do lado delas, quatro patas. || small footprints and dog paw prints in mud, dawn mist
Na noite seguinte, você deixa meio pão em cima do poço e se esconde. || +
Primeiro aparece uma cachorra preta, magra, com um lenço vermelho no pescoço. Depois, uma mulher de cabelo branco preso e um martelo de ferreiro na mão. || thin black dog with a red scarf, old woman with white hair and a blacksmith hammer, night
Ela levanta o martelo como uma espada. Quantos vocês são? Só eu, você diz. Sou da Tropa. Fiquei para trás. || old woman raising a hammer, @H with hands up, moonlight
Ela olha para a sua capa verde por muito tempo. Depois abaixa o martelo um palmo. Eu sou a Edda. Essa é a Pólvora. || +
"""),
    dict(nome="DIA 38", hora="13h30", titulo="Edda", humor="calmo", fx="brasas",
         local="hidden underground forge under a ruined house, warm fire light", texto="""
Uma e meia da tarde. A Edda mora num porão embaixo da antiga ferraria, onde a luz do fogo não sai para a rua. || old woman working at a hidden underground forge, sparks, warm light
Ela ficou para trás quando a muralha caiu. Faz cinco anos. Ninguém veio buscar. || +
{DICA} Essa é a parte que quase ninguém pensa. Titã ignora bicho. Cavalo, cachorro, galinha, ele passa reto. Ele só caça gente. Por isso a Pólvora anda na rua de dia e vocês não. || black dog walking calmly past a giant's huge foot
A Pólvora volta todo dia com coelho, ovo de passarinho, uma batata do campo. Ela é a única de vocês que pode pisar no chão. || black dog carrying a rabbit in its mouth, sunny ruined street
Vocês três jantam em silêncio, e pela primeira vez em trinta e oito dias, você ri de alguma coisa. || @H and the old woman eating by the forge fire, the dog sleeping, cozy
"""),
    dict(nome="DIA 46", hora="04h40", titulo="O que o Konrad sabia", humor="tenso", fx="poeira",
         local="inside an old bell tower before dawn, gears and ropes, blue light", texto="""
Quatro e quarenta. Antes do sol nascer, você sobe na torre. De noite, como o Konrad mandou. || @H climbing a dark wooden staircase inside a bell tower
No topo, não tem fantasma nenhum. Tem um relógio. Engrenagens velhas, um peso de pedra e uma corda presa no sino. || huge old clock gears and a stone counterweight attached to a bell rope
O Konrad consertou o relógio da torre. Ele está atrasado, e por isso bate às três e dez. || +
Na parede, a lápis, o Konrad anotou datas. Ao lado de cada uma: Formação passou pela colina. Sinal verde. || pencil dates written on a wooden wall, small green smoke drawings
{DICA} Aqui vai o que ninguém te conta. A Tropa conversa com fumaça. Vermelho é titã à vista. Verde é a direção da formação. Preto é anormal. || three colored smoke signals in the sky: red, green, black
As expedições passam pela colina a cada três meses, mais ou menos. E a última anotação é de dez dias antes da sua queda. || +
Você faz a conta duas vezes. Se a rota se repetir, a formação passa por aqui perto do seu dia {NUM:100|} || @H counting tally marks on the sword handle, shocked, dawn light
O sino nunca foi uma ameaça. Era um calendário. E ele estava contando até o seu resgate. || +
"""),
    dict(nome=None, titulo=None, capitulo="Se você chegou agora (Dia 50)", tipo="virada", humor="tenso", fx="cinzas",
         local="abandoned village at dusk, red sky", texto="""
A maioria das pessoas acha que o pior fora das muralhas é estar sozinho. Não é. O pior é ter algo a perder. || @H and the old woman on a roof at dusk, the dog between them
Antes do dia setenta e cinco, você vai ver o Sorridente voltar. Vai enfrentar uma tempestade que derruba metade da vila. E vai perder alguém que nenhuma regra protege. || grinning giant silhouette against a red sky, storm clouds
{RESUMO} Se você chegou agora, aqui está onde você está. Cinquenta dias fora das muralhas. Uma ferreira chamada Edda, uma cachorra chamada Pólvora e um relógio que conta até o dia cem. || =56
Você tem um só cartucho vermelho. E vai precisar dele na hora certa. || flare gun with one red cartridge on a table, candle light
"""),
    dict(nome="DIA 58", hora="15h00", titulo="A tempestade", humor="tenso", fx="chuva",
         local="abandoned village in a violent rainstorm, dark clouds, lightning", texto="""
Três da tarde. O céu fica verde escuro e o vento arranca telhas como folhas. || violent storm over the village, roof tiles flying, lightning
Metade dos telhados que você usava como estrada desaba. O caminho até o riacho some. || @H on a collapsing roof in the rain, determined
Vocês enchem tudo de água da chuva. Barris, panelas, o capacete velho. {DICA} Água da chuva é a mais limpa que existe fora das muralhas. Mas descarte os primeiros minutos, que lavam a sujeira do telhado. || old woman and @H filling barrels with rain water, rain
E no meio da chuva, um clarão mostra a silhueta dele na praça. O Sorridente está parado, olhando direto para a ferraria. {FLASH} || @V standing in the rain staring at the forge, lightning flash
"""),
    dict(nome="DIA 64", hora="07h30", titulo="Ficar ou fugir", humor="tenso", fx="poeira",
         local="ruined village after a storm, wet roofs, morning light", texto="""
Sete e meia. A tempestade levou a metade da vila, e o Sorridente agora passa pela praça todo dia. || ruined wet village in the morning, giant footprints in the mud
A Edda abre um mapa velho em cima da bigorna. Cinco noites de caminhada até a muralha, ela diz. A gente anda no escuro e dorme nas árvores de dia. || old woman pointing at an old map on an anvil, candle light
{DICA} Aqui vai o que ninguém te conta. Andar de noite parece a solução perfeita. Mas no escuro você não vê buraco, rio, nem o anormal que resolveu acordar cedo. || dark field at night, tiny lantern, huge shape barely visible
O que pode dar errado é simples. Se vocês saírem, perdem a torre, a água e o único calendário que aponta para o resgate. || +
Você olha para as marcas no cabo da lâmina. Sessenta e quatro. Faltam trinta e seis. || close-up of tally marks on a sword handle, morning light
A gente fica, você diz. O Konrad contou os dias por um motivo. A Edda dobra o mapa devagar e concorda com a cabeça. || @H and the old woman shaking hands over a folded map, forge light
"""),
    dict(nome="DIA 72", hora="05h40", titulo="O último nascer do sol", humor="calmo", fx="brasas",
         local="ruined village at sunrise, golden light, smoke", texto="""
Cinco e quarenta. A mesma hora em que você acordou no campo setenta e um dias atrás. || sunrise over the ruined village, golden light
O Sorridente arranca o telhado da ferraria antes de o sol nascer por inteiro. Ele não devia se mexer ainda. Mas é um anormal. {BOOM} || @V tearing off the roof of the forge, sparks, dawn
A Edda empurra você para o túnel do porão e fecha o alçapão. Leva a Pólvora, ela diz. E usa o meu martelo. || old woman pushing @H into a tunnel, closing a trapdoor, fire light
Você escuta o martelo bater três vezes no ferro, como o sino. Depois, silêncio. || +
Quando o sol cobre tudo, o Sorridente foi embora. Você acha a Edda nos escombros, sorrindo, com a mão ainda fechada no cabo do martelo. || @H kneeling in ruins at sunrise, the black dog beside him, sad, warm light
Você enterra a Edda no alto da colina, ao lado da torre. A Pólvora deita em cima da terra e não sai mais dali. || small grave with stones on a hill beside a bell tower, black dog lying on it
"""),
    dict(nome=None, titulo=None, capitulo="Se você chegou agora (Dia 75)", tipo="virada", humor="calmo", fx="cinzas",
         local="hilltop at dusk, bell tower silhouette", texto="""
A maioria das pessoas acha que o mais difícil é ficar sozinho. Não é. O mais difícil é voltar a ficar sozinho depois de descobrir como é não estar. || @H sitting by the grave at dusk, black dog, bell tower behind
{RESUMO} Se você chegou agora: setenta e cinco dias fora das muralhas. A Edda se foi. Sobrou você, a Pólvora, um martelo, um cartucho vermelho e um relógio que conta até o dia cem. || =91
Antes do dia cem, você vai fazer a conta mais importante da sua vida. E vai ter que quebrar a regra número um. || +
"""),
    dict(nome="DIA 88", hora="09h00", titulo="O último gás", humor="tenso", fx="poeira",
         local="abandoned village workshop, morning light", texto="""
Nove da manhã. Você abre o cilindro do equipamento de manobra. Sobrou gás para um disparo. Talvez dois. || close-up of an almost empty gas canister, worried @H
O sinal vermelho significa titã à vista. É exatamente o sinal que faz a formação inteira olhar para você. || flare gun loaded with a red cartridge
Mas um disparo de sinalizador também chama todo titã por perto. Inclusive ele. || +
Então você prepara o plano como a Edda prepararia. Uma corda do sino até o telhado mais alto, e o martelo pendurado no peso do relógio. || @H tying a rope from the bell tower to a high roof, determined
Se o Sorridente vier, o sino vai tocar fora de hora. E você vai saber. || +
O que pode dar errado é simples. Se você disparar cedo demais, a formação ainda não está olhando. Se disparar tarde demais, ela já passou. || @H looking at the horizon from the bell tower, flare gun in hand
Um tiro. Uma chance. Você treina todo dia o caminho da torre até o chão, de olhos fechados. || @H practicing a jump route on rooftops, eyes closed, morning
"""),
    dict(nome="DIA 100", hora="05h40", titulo="Dia 100", humor="epico", fx="brasas",
         local="green hills at sunrise, giant wall far on the horizon, golden sky", texto="""
Dia cem. Cinco e quarenta da manhã. Você faz o último risco no cabo da lâmina. Cem. || close-up of a sword handle full of tally marks, sunrise light
Às sete, no horizonte, uma fumaça verde sobe no céu. Depois outra. A formação. {FLASH} || green smoke signals rising on the horizon, sunrise, cavalry dust
Eles vão passar pelo vale, longe demais para te ver de cima de um telhado. || tiny cavalry formation crossing a far valley
E é aí que o sino toca. Fora de hora. Uma, duas, três vezes. {BOOM} || bell tower ringing violently, rope shaking
O Sorridente está na praça, olhando para cima, para você. || @V in the square looking up with its huge grin
Regra número um. Nunca fique no chão enquanto houver sol. Durante cem dias você obedeceu. || @H on the top of the bell tower, wind, determined
Mas a formação não vai subir a colina para buscar um cadete que todo mundo acha que morreu. Se você quer voltar, é você que tem que ir até ela. || +
Hoje você desce. Você dispara o cartucho vermelho, e uma coluna de fumaça sobe reta no céu da manhã. || red smoke flare shooting into the morning sky
Você salta da torre, gasta o último gás e cai correndo no chão, com a Pólvora do seu lado. || @H jumping from the tower with grappling hooks, black dog running below
A sua sombra e a do Sorridente correm juntas pelo campo. Ele está a três passos. Dois. || @H running across a field, giant grinning shadow over him
Uma lâmina corta o ar por cima de você. Um soldado de capa verde passa voando e acerta a nuca do titã. Vapor branco cobre tudo. {BOOM} || flying soldier in green cape slashing the nape of the giant, white steam explosion
Uma mão te puxa para cima de um cavalo. É o Sargento Brann. Ele bate duas vezes no cabo da espada. || stern bearded sergeant pulling @H onto a galloping horse, steam behind
Hoje todo mundo volta, ele diz. A Pólvora corre do lado, latindo. || horse galloping toward the distant wall, black dog running beside, sunrise
Lá atrás, no alto da colina, o relógio do Konrad bate a hora certa pela primeira vez em anos. || bell tower on the hill at sunrise, birds flying
O muro te deixou do lado de fora. E foi você que achou o caminho de volta. || @H smiling on horseback, giant wall growing closer, golden light
Uma escolha. Mil consequências. Comenta qual das três regras você quebraria primeiro. E diz em qual anime você quer o próximo Dia 1 ao Dia 100. || @H waving goodbye, giant hourglass glowing in the sky
"""),
]

THUMBS = [
    dict(prompt="@H angry and determined with a dirty bloodied cheek, holding two blades, giant grinning humanoid giant "
                "behind a ruined village, orange sunrise",
         linha1="FORA DAS MURALHAS", titulo="DIA 100", etiqueta="SÓ 3 REGRAS"),
    dict(prompt="@H shocked holding a flare gun with red smoke, giant stone wall on the horizon, grinning giant shadow",
         linha1="DEIXADO PARA TRÁS", titulo="DIA 100", etiqueta="1 SINALIZADOR", lado="dir"),
]
THUMB_CANDIDATOS = 4

# Shorts cortados do longo; "=N" = imagem N do vídeo longo (não gasta cota). Números conferidos em cenas.txt.
SHORTS = [
    dict(titulo="Você Sobreviveria ao Dia 1 Fora das Muralhas? 😱 #shorts", texto="""
Cinco e quarenta da manhã. Você acorda com a boca cheia de terra, fora das muralhas. || =1
A formação foi embora. O seu cavalo sumiu na névoa. E ninguém voltou para te buscar. {BOOM} || =7
Lá longe, a muralha é só uma linha cinza no horizonte. Dias de distância. || =4
Você tem duas lâminas, quase nada de gás e um único sinalizador vermelho. || =17
Então você grava três regras no cabo da lâmina. Regra número um. Nunca fique no chão enquanto houver sol. || =13
Porque titã depende do sol. E você vai precisar de cem dias de sorte. || =11
Você sobreviveria? A história completa está no canal. || =3
"""),
    dict(titulo="O Sino Que Toca às 3h10 Num Lugar Onde Ninguém Mora #shorts", texto="""
Três e dez da madrugada. Você está fora das muralhas, amarrado num galho, e escuta. || =25
Numa vila abandonada há cinco anos, um sino toca. Uma vez. Duas. Três. E para. || =26
Toda noite. Sempre às três e dez. || =28
No diário de um soldado deixado para trás, uma frase sublinhada: não suba na torre de dia. || =36
Quando você finalmente sobe, não tem fantasma nenhum. Tem um relógio. E na parede, as datas em que a Tropa passou por ali. || =65
O sino nunca foi uma ameaça. Era um calendário. E ele estava contando até o seu resgate. {FLASH} || =67
Quer saber o que acontece no dia cem? O vídeo completo está no canal. || =68
"""),
    dict(titulo="Dia 100: Você Quebraria a Única Regra Que Te Manteve Vivo? #shorts", texto="""
Dia cem fora das muralhas. Durante cem dias, você obedeceu uma regra: nunca ficar no chão enquanto houver sol. || =102
Às sete da manhã, a fumaça verde da formação aparece no horizonte. Longe demais para te ver. || =103
E o sino toca fora de hora. O titã que sorri está na praça, olhando para você. {BOOM} || =106
Você dispara o último sinalizador. E desce. || =109
O titã corre atrás de você pelo campo. Três passos. Dois. || =111
Uma lâmina corta o ar. Vapor branco cobre tudo. {BOOM} || =112
Hoje todo mundo volta. A história completa, do dia um ao dia cem, está no canal. || =113
"""),
]
