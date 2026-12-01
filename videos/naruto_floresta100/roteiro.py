"""Naruto: preso na Floresta da Morte do Dia 1 ao Dia 100 — formato DIA 100 (15–20 min).
Segue REGRAS.md 2/2b (trailer, primeiro minuto sem nomes, relógio, números, dicas, 3+ mistérios, callbacks).
Herói, aliada, irmão, tanuki e cobra ORIGINAIS; nenhum personagem protegido desenhado nos prompts."""
SLUG = "naruto_floresta100"
FORMATO = "dia100"
TITULO = "Sobrevivi 100 Dias PRESO na Floresta da Morte em Naruto (Só 3 Regras)"
TITULOS = [
    "Sobrevivi 100 Dias PRESO na Floresta da Morte em Naruto (Só 3 Regras)",
    "Fiquei Preso na Floresta da Morte por 100 Dias em Naruto",
    "O Exame Chunin Acabou… e Eu Fiquei PRESO na Floresta (100 Dias em Naruto)",
]
PROTAG = ("cute chibi anime boy with messy brown hair, big green eyes, dark blue ninja outfit, "
          "metal forehead protector with a fish symbol, red string on his wrist")
VILAO = ("a giant white snake with a long pink scar across its face, yellow slit eyes, cartoon proportions")
VOZ = "pm_alex"
VELOCIDADE = 0.95
TAGS = ["naruto", "floresta da morte", "exame chunin", "100 dias", "dia 1 ao dia 100", "e se você",
        "naruto e se", "sobrevivência", "pergaminho do céu", "história alternativa", "anime", "anime e se",
        "destino paralelo", "história completa", "naruto clássico"]
COMENTARIO = ("Você sobreviveria 100 dias na Floresta da Morte? Qual das 3 regras você quebraria primeiro? 👇 "
              "E diga em qual anime você quer o próximo Dia 1 ao Dia 100!")
DESCRICAO = dict(
    gancho="Duas e vinte da tarde. Você acorda molhado na beira de um rio, seis quilômetros longe de onde caiu. "
           "E uma parede roxa está subindo em volta da floresta inteira.",
    resumo="VOCÊ é o genin mais fraco de uma vila pequena que ninguém conhece. No meio do Exame Chunin, a Floresta da "
           "Morte é selada por 100 dias. A única saída: a torre do centro, no dia 100, ao meio-dia. Você tem 4 kunais, "
           "3 papéis explosivos, um pergaminho que não pode abrir e três regras. E toda noite, às 3h10, alguém pisca uma "
           "luz verde no alto da torre.",
    pergunta="💬 Você sobreviveria 100 dias na Floresta da Morte? Conta nos comentários o que faria diferente.",
    proximo="O próximo Dia 1 ao Dia 100 você escolhe nos comentários!",
    hashtags=["#Naruto", "#100dias", "#EseVocê"],
)

BLOCOS = [
    # TRAILER: cena forte do final + pergunta (primeiro minuto rápido, sem nomes da franquia)
    dict(nome=None, titulo=None, capitulo="Abertura", tipo="trailer", humor="epico", fx="folhas",
         local="giant dark forest with enormous trees, a tall stone tower in the distance", texto="""
Você tem cem dias numa floresta onde até as sanguessugas são do tamanho de um cachorro. E ninguém pode entrar para te buscar. {BOOM} || @H alone on a giant tree branch, huge dark forest below, glowing eyes in the shadows
Dia cem. Onze e cinquenta da manhã. Você está correndo no chão, coisa que jurou nunca fazer, com uma cobra branca de doze metros logo atrás. || @H running on a forest floor, @V chasing behind, roots and leaves flying
Faltam dez minutos para a única porta da floresta abrir. E trezentos metros até ela. || tall stone tower with a closed metal door, sunlight, a clock feeling, dramatic
Para entender como você chegou aqui, a gente precisa voltar para o dia um. || giant hourglass glowing green, leaves swirling, dramatic light
"""),
    dict(nome="DIA 1", hora="14h20", titulo="A parede roxa", humor="tenso", fx="folhas",
         local="riverbank inside a giant dark forest, afternoon light", texto="""
Duas e vinte da tarde. Você acorda de bruços na beira de um rio, com a boca cheia de lama e a roupa pesada de água. || @H lying face down on a muddy riverbank, soaked, giant trees around
A última coisa que você lembra é o galho quebrando e a correnteza te levando. Pela posição do sol, você desceu uns seis quilômetros. || @H falling from a broken branch into a fast river, splash
Então você ouve um zumbido. E vê uma parede roxa e transparente subindo atrás das árvores, até o céu. {BOOM} || huge transparent purple barrier rising into the sky behind giant trees
Um falcão desce, larga um papel no seu colo e vai embora. A letra é de um examinador. || hawk dropping a small paper scroll onto @H, surprised face
Barreira fechada por cem dias. A única saída será a porta da torre central, no dia cem, ao meio-dia. Leve o seu pergaminho. || close-up of a paper note with brush writing, wet fingers holding it
Você é o genin mais fraco de uma vila pequena que ninguém conhece. Você erra quase todo jutsu. Só tem uma coisa que você faz melhor que todo mundo. Subir em árvore. || @H climbing a tree fast in a small village, other kids watching, sunny
A sua mãe sempre dizia, amarrando uma linha vermelha no seu pulso: quem sobe alto vê o caminho. || mother tying a red string on a little boy's wrist, warm kitchen light
{DICA} Aqui vai o que ninguém te conta. Essa floresta é a Área de Treinamento quarenta e quatro. Ela tem quarenta e quatro portões em volta, e a torre fica a uns dez quilômetros de qualquer um deles. || map of a round forest with many gates and a tower in the center, old paper style
E agora os quarenta e quatro estão trancados. || +
{REGRA:1|ANTES DO ESCURO, SUBA} Você risca três regras na casca da árvore mais alta que encontra. Regra número um. Antes do escuro, suba. || @H carving words into tree bark with a kunai, sunset light
{REGRA:2|ÁGUA FERVIDA, SEMPRE} Regra número dois. Água fervida, sempre. || +
{REGRA:3|NUNCA ABRA O PERGAMINHO} Regra número três, a regra do próprio exame. Nunca abra o pergaminho antes da torre. || close-up of a sealed white scroll with the kanji for heaven, glowing softly
Inventário. Quatro kunais, uma delas torta. Três papéis explosivos. Dez metros de fio de aço. Um cantil de um litro. E o pergaminho do céu. || inventory on a tree branch: four kunai, three paper tags, steel wire coil, canteen, white scroll
Seis e dez da tarde. Você sobe trinta metros, se amarra no galho com o fio de aço e olha para baixo. A floresta inteira começa a se mexer. || @H tied to a high branch with wire at dusk, looking down at moving shadows
"""),
    dict(nome="DIA 2", hora="03h10", titulo="A luz da torre", humor="calmo", fx="poeira",
         local="giant forest at night from a high branch, moonlight, tower far away", texto="""
Três e dez da manhã. Você acorda porque a floresta ficou quieta de repente. Nenhum inseto, nenhum galho. || @H waking up on a high branch at night, listening, moonlight
Lá longe, no topo da torre, uma luz verde pisca. Uma, duas, três vezes. E apaga. || distant stone tower at night, a small green light blinking at the top window
A barreira está fechada. Ninguém deveria estar lá dentro. || +
Você faz o primeiro risco no tronco, e do lado desenha uma estrelinha verde. Para não esquecer. || close-up of a tree trunk with one tally mark and a small star, moonlight
"""),
    dict(nome="DIA 4", hora="07h30", titulo="Água e fogo", humor="calmo", fx="poeira",
         local="forest river at sunrise, giant roots, mist", texto="""
Sete e meia da manhã. O cantil secou ontem à noite, e a sua língua parece papel. || @H shaking an empty canteen, thirsty, morning mist
No rio, você vê uma sanguessuga do tamanho de um cachorro passando devagar perto da margem. || giant leech swimming in a river near the bank, creepy, cartoon style
{DICA} Aqui vai o que ninguém te conta. Água de rio, por mais limpa que pareça, precisa ferver pelo menos um minuto inteiro, borbulhando forte. É isso que mata o que você não vê. || small metal pot boiling hard over a campfire, steam rising
Você enche o cantil com um galho comprido, longe da margem, e acende o fogo batendo a kunai torta numa pedra. || @H striking a kunai on a stone, sparks falling on dry leaves
Na água fervida, você pesca com o fio de aço e uma minhoca. Cinco peixes até o meio-dia. || @H fishing with a steel wire line, five fish on a stick beside him
"""),
    dict(nome="DIA 9", hora="16h00", titulo="A pele", humor="tenso", fx="folhas",
         local="forest clearing with giant roots, late afternoon", texto="""
Quatro da tarde. No caminho do rio, você tropeça numa coisa branca e mole, comprida como um ônibus. || @H tripping over a long white shed snake skin among giant roots
É pele de cobra. Nove passos de comprimento. E na parte da cabeça, uma fenda reta, como se alguém tivesse cortado aquela cobra com uma espada. || close-up of a shed snake skin with a long straight scar line on the head
Você chama ela de Cicatriz. E reza para nunca ver a dona da pele. || +
{DICA} Aqui vai o que ninguém te conta. Cobra não te acha pelos olhos. Ela sente o cheiro com a língua. Lama e folha amassada no corpo escondem muito do seu cheiro. || @H rubbing mud and crushed leaves on his arms, focused
Naquela noite, você dorme coberto de lama, quarenta metros acima do chão. || @H sleeping covered in mud on a very high branch, moon behind
"""),
    dict(nome="DIA 14", hora="05h40", titulo="O ladrão de peixe", humor="calmo", fx="poeira",
         local="high tree branch with a small food cache, dawn", texto="""
Cinco e quarenta da manhã. Dos cinco peixes que você pendurou no galho ontem, sobraram dois. || @H looking at two fish hanging from a branch, angry, dawn light
Alguém sobe trinta metros, rouba três peixes e não acorda você. Você monta uma armadilha com o fio de aço. || @H setting a steel wire trap on a branch, careful
Na manhã seguinte, o ladrão está pendurado pelo pé. Um tanuki gordo, furioso, com um pedaço de peixe na boca. || small round tanuki hanging upside down from a wire, fish in its mouth, angry face
No pescoço dele tem uma coleira de pano vermelho. Bordado na coleira, um nome. Pon. E o símbolo de uma folha de grama. || close-up of a red cloth collar with the word PON and a grass blade symbol
Tanuki não usa coleira sozinho. Alguém trouxe ele para cá. || +
Você solta o Pon e divide um peixe com ele. Ele não vai embora nunca mais. || @H sharing a fish with a round tanuki on a branch, smiling
"""),
    dict(nome="DIA 20", hora="23h00", titulo="Cicatriz", humor="tenso", fx="cinzas",
         local="giant forest at night, high branches, moonlight", texto="""
Onze da noite. O Pon acorda você mordendo a sua orelha. O galho inteiro está tremendo. || tanuki biting @H ear on a branch at night, @H waking up scared
Lá embaixo, uma cabeça branca do tamanho de uma carroça sobe pelo tronco, enrolando a árvore. Na cara dela, uma cicatriz rosa. {BOOM} || @V climbing up a giant tree trunk at night, scar glowing, yellow eyes
Ela sobe árvore. A regra número um não basta. || +
Você corta o fio de aço, pega o Pon e pula para o galho da árvore vizinha, quatro metros no escuro. || @H jumping between giant trees at night holding a tanuki, moonlight
A cobra vem atrás. Você joga um papel explosivo na boca dela. {FLASH} || paper bomb exploding in front of @V, orange fire, smoke, night
Ela cai vinte metros e some na escuridão. Sobraram dois papéis explosivos. E você sabe que ela vai voltar. || @H panting on a branch, smoke below, tanuki on his head
"""),
    dict(nome=None, titulo=None, capitulo="Se você chegou agora (Dia 25)", tipo="virada", humor="calmo", fx="cinzas",
         local="giant forest at dusk, orange sky through leaves", texto="""
A maioria das pessoas acha que o pior dessa floresta são os bichos gigantes. Não é. É o silêncio das três e dez, quando até eles ficam com medo. || @H sitting on a high branch at dusk, tanuki on his lap, looking at the tower
Antes do dia cinquenta, você vai descobrir quem risca setas nas árvores. E quem acende a luz da torre. || tree trunks with arrows carved in the bark, path into the forest, mysterious
{RESUMO} Se você chegou agora, aqui está onde você está. A Floresta da Morte foi selada no meio do exame e você ficou lá dentro. Faltam setenta e cinco dias para a porta da torre abrir. || =5
Você tem um tanuki chamado Pon, dois papéis explosivos, um pergaminho que não pode abrir, e uma cobra branca que já sabe o seu cheiro. || +
"""),
    dict(nome="DIA 27", hora="10h00", titulo="As setas", humor="tenso", fx="folhas",
         local="giant forest in daylight, sunbeams, tree trunks with carved marks", texto="""
Dez da manhã. Num tronco, você vê uma seta riscada na casca. A seiva ainda está escorrendo. Foi feita hoje. || close-up of a fresh arrow carved in tree bark, sap dripping, sunlight
Cinquenta metros depois, outra seta. Depois outra. Todas apontando para o leste, não para a torre. || @H following carved arrows on giant trees, sunbeams
Você segue dois quilômetros, e as setas param numa árvore oca. Lá dentro tem uma fogueira apagada, ainda morna, e um desenho riscado na madeira. || hollow giant tree with a warm extinguished campfire inside, a drawing on the wood
Duas crianças de mãos dadas e um tanuki. O Pon fica louco. Ele cheira tudo e começa a chorar. || tanuki sniffing a drawing of two kids and a tanuki, crying, emotional
"""),
    dict(nome="DIA 33", hora="12h30", titulo="A fome", humor="tenso", fx="poeira",
         local="forest floor with giant colorful mushrooms, noon", texto="""
Meio-dia e meia. O rio secou num trecho e os peixes sumiram. Você está há três dias comendo raiz. || @H chewing a root, thin and tired, dry riverbed
No chão, cogumelos azuis do tamanho de guarda-chuvas. Lindos. || giant blue mushrooms on a forest floor, beautiful, glowing
{DICA} Aqui vai o que ninguém te conta. Na sobrevivência de verdade, quem não conhece cogumelo não come cogumelo. Um só pode derrubar um adulto, e os mais bonitos costumam ser os piores. || warning sign style illustration of a mushroom with a red X, clean
{DICA} E as pílulas de soldado dos ninjas dão energia para lutar por três dias seguidos. Mas o corpo cobra depois. || small round brown pill glowing in a palm, energy aura
Você tem duas. Você engole uma, sobe na árvore mais alta da floresta e procura ninho de pássaro. Três ovos azuis. || @H on a very high treetop holding three blue eggs, sun behind him
"""),
    dict(nome="DIA 41", hora="18h10", titulo="Aya", humor="calmo", fx="folhas",
         local="giant forest at sunset, golden light, high branches", texto="""
Seis e dez da tarde. Você está subindo para dormir quando uma kunai crava no tronco, a um palmo da sua cara. || kunai stuck in a tree trunk right next to @H face, shocked, sunset
Em cima do galho, uma menina de cabelo verde curto e colete cinza aponta outra kunai para você. || cute chibi anime girl with short green hair and grey vest pointing a kunai from a branch, sunset
O Pon pula no colo dela. E ela larga a kunai. || tanuki jumping into the girl's arms, she drops her kunai, surprised
O nome dela é Aya. Ela é da Vila da Grama. É ela quem risca as setas, para não se perder enquanto procura o irmão. || girl with short green hair carving an arrow in bark, determined
O irmão se chama Sora. O Pon é dele. Ele sumiu no primeiro dia do exame, dentro dessa floresta. || old photo of a smiling boy holding a round tanuki, warm colors
E ela também guarda um pergaminho que nunca abriu. O pergaminho da terra. || girl holding a sealed brown scroll with the kanji for earth, glowing softly
"""),
    dict(nome="DIA 48", hora="03h10", titulo="Três piscadas", humor="calmo", fx="poeira",
         local="high branch at night, tower far away, stars", texto="""
Três e dez da manhã. Você acorda a Aya e aponta. Uma, duas, três piscadas verdes no alto da torre. || @H and the green haired girl on a branch at night looking at a green light on a distant tower
Ela fica branca. Três piscadas era o sinal que o Sora fazia com uma lanterna quando eram pequenos. Quer dizer: estou aqui. || two small kids with a lantern blinking at night, memory, warm glow
Faz quarenta e oito noites que alguém está dizendo estou aqui. E ela estava procurando no lugar errado. || girl crying with a hand on her mouth, green light reflected in her eyes
"""),
    dict(nome=None, titulo=None, capitulo="Se você chegou agora (Dia 50)", tipo="virada", humor="tenso", fx="cinzas",
         local="giant forest at dusk, red sky", texto="""
A maioria das pessoas acha que sobreviver sozinho é o mais difícil. Não é. Sobreviver com alguém é que te faz ter medo de novo. || @H and the green haired girl sitting on a branch at dusk, tanuki between them
Antes do dia setenta e cinco, você vai subir na torre por fora. Uma tempestade vai derrubar a sua árvore. E a Cicatriz vai levar alguém. || @V silhouette under a storm sky, lightning, giant trees bending
{RESUMO} Se você chegou agora: cinquenta dias presos na Floresta da Morte. Você, a Aya, o Pon, dois pergaminhos fechados e uma luz na torre que pode ser o irmão dela. || =64
"""),
    dict(nome="DIA 56", hora="14h00", titulo="Subir sem as mãos", humor="epico", fx="faiscas",
         local="giant tree trunk in daylight, training marks, sunbeams", texto="""
Duas da tarde. A Aya te ensina uma coisa que a sua vila nunca ensinou. Subir na árvore andando, sem as mãos. || girl with short green hair walking vertically up a giant tree trunk, @H amazed below
{DICA} Aqui vai o que ninguém te conta. Esse é um dos primeiros treinos de controle de chakra dos ninjas. Pouco chakra no pé, você cai. Chakra demais, a casca explode. || feet glowing blue on a tree bark, bark cracking, close-up
Ela levou um mês para aprender. Você, o pior aluno da vila, aprende em quatro dias. Porque subir é a única coisa que você sempre soube fazer. || @H running vertically up a giant tree trunk, blue glow on his feet, epic
Lá de cima, você vê a floresta inteira. E entende a frase da sua mãe. || @H on top of a giant tree above the clouds of leaves, tower visible, wind
"""),
    dict(nome="DIA 63", hora="15h30", titulo="A torre", humor="tenso", fx="poeira",
         local="huge stone tower in a clearing, afternoon, no trees around", texto="""
Três e meia da tarde. Vocês chegam à clareira da torre. Trezentos metros de chão aberto, sem uma árvore. || @H and the green haired girl hiding at the edge of a big clearing, tall stone tower ahead
A porta de metal está selada, brilhando roxo. A janela da luz fica quarenta metros acima. || stone tower with a glowing purple sealed metal door, high window
Você corre os trezentos metros e sobe pela parede de pedra andando, com chakra nos pés. {BOOM} || @H running vertically up a stone tower wall, blue glow on his feet
Na janela, um menino magro, com a perna enfaixada e uma lanterna verde no colo. Sora. || thin boy with a bandaged leg sitting by a window with a green lantern, surprised
Ele chegou na torre um minuto antes da barreira fechar, quebrou a perna na escada e ficou preso lá dentro, com comida de exame para cem dias. || storage room with boxes of food and water inside a stone tower, dusty light
Ele joga uma corda e uma bolsa de arroz. Lá embaixo, a Aya chora olhando para a janela. || bag of rice falling on a rope from a tower window, girl crying below, sunset
E do canto da clareira, você vê uma pele branca nova, ainda úmida. A Cicatriz mora aqui embaixo. || fresh white snake skin near a hole at the base of the tower, ominous
"""),
    dict(nome="DIA 66", hora="10h00", titulo="A língua da luz", humor="calmo", fx="poeira",
         local="edge of a forest clearing in the morning, stone tower, warm sun", texto="""
Dez da manhã. Da janela, o Sora vê a clareira inteira. Ele conta tudo o que a cobra faz há sessenta e seis dias. || thin boy with a bandaged leg looking down from a high tower window, notebook in hand
{DICA} Aqui vai o que ninguém te conta. Cobra tem sangue frio. De manhã cedo ela fica lenta e precisa sair para esquentar no sol. É a hora mais segura para passar perto dela. || @V lying lazily on warm rocks in the morning sun, eyes half closed
Vocês combinam um código com a lanterna. Uma piscada, a cobra está dormindo. Duas, a cobra saiu. Três, eu estou aqui. || green lantern blinking from a tower window, three light symbols drawn in the air
Pela primeira vez em sessenta e seis dias, você não é a única pessoa acordada às três e dez. || @H smiling on a branch at night watching a green light, tanuki asleep on his lap
"""),
    dict(nome="DIA 70", hora="22h00", titulo="A tempestade", humor="tenso", fx="chuva",
         local="giant forest at night in a violent storm, lightning, heavy rain", texto="""
Dez da noite. A maior tempestade desde o dia um. O vento entorta árvores de quarenta metros. || giant trees bending in a violent storm at night, lightning
Um raio acerta a árvore de vocês. O galho racha ao meio. {BOOM} || lightning hitting a giant tree, branch splitting, sparks
Vocês caem no chão, no escuro, debaixo da chuva. E no clarão do próximo raio, você vê a cabeça branca. || @H on the muddy ground in rain, @V head lit by lightning behind him
A Aya te empurra para longe e joga o próprio corpo na direção oposta, gritando, para a cobra seguir ela. || girl with short green hair shouting and running into the dark rain, brave
A Cicatriz segue. O Pon pula atrás dela. Os três somem no rio cheio. || dark flooded river in the storm, splash, tanuki tail disappearing
Você grita o nome dela a noite inteira. A tempestade grita mais alto. || @H screaming alone in the rain at night, lightning
"""),
    dict(nome=None, titulo=None, capitulo="Se você chegou agora (Dia 75)", tipo="virada", humor="calmo", fx="cinzas",
         local="riverbank at dusk after a storm, broken branches", texto="""
A maioria das pessoas acha que o mais difícil é ficar sozinho. Não é. O mais difícil é voltar a ficar sozinho depois de descobrir como é não estar. || @H sitting alone on a riverbank at dusk, holding a grey vest
{RESUMO} Se você chegou agora: setenta e cinco dias na floresta. A Aya e o Pon sumiram no rio com o pergaminho da terra. Sobrou você, um papel explosivo, e o Sora preso na torre. || =89
"""),
    dict(nome="DIA 80", hora="09h00", titulo="Três fumaças", humor="tenso", fx="poeira",
         local="river valley in the morning, mist, giant trees", texto="""
Nove da manhã. Você já desceu o rio seis vezes, ida e volta. Achou o colete da Aya preso numa raiz. Mais nada. || @H holding a torn grey vest found on a root by the river, sad, mist
{DICA} Aqui vai o que ninguém te conta. Em qualquer lugar do mundo, três sinais iguais querem dizer socorro. Três fogueiras, três apitos, três fumaças. || three smoke columns rising from a forest, clear sky, signal
Você acende três fogueiras em linha no alto do morro e espera. Uma hora. Duas. || @H lighting three fires in a row on a hilltop, waiting
No fim da tarde, lá no sul, sobem três fumaças finas. Alguém respondeu. || three thin smoke columns rising far to the south at sunset, hope
"""),
    dict(nome="DIA 88", hora="14h00", titulo="O plano", humor="tenso", fx="poeira",
         local="high tree branch with a plan drawn on bark, afternoon", texto="""
Duas da tarde. Você não consegue chegar ao sul. Entre você e as fumaças tem um pântano de três quilômetros. || wide swamp with giant reeds between @H and distant smoke, afternoon
{DICA} Aqui vai o que ninguém te conta. No exame, quem chega na torre com o pergaminho do céu e o da terra e abre os dois juntos invoca um examinador. É assim que se passa. || two scrolls, white heaven and brown earth, opened together in a burst of smoke
Com um só, você não passa. Com um só, a porta abre e você fica do lado de fora. || +
Você risca o plano na casca. Pelo alto das árvores até a clareira. Fio de aço na entrada da toca. A kunai torta como âncora. O último papel explosivo. || plan drawn on tree bark with arrows, wire, a bent kunai and a paper bomb
"""),
    dict(nome="DIA 91", hora="03h10", titulo="A luz apagou", humor="tenso", fx="poeira",
         local="giant forest at night, dark tower far away, no light", texto="""
Três e dez da manhã. Você olha para a torre. Nenhuma piscada. || @H on a branch at night staring at a completely dark tower, worried
Três e onze. Três e quinze. Nada. Na noite seguinte, nada de novo. || +
Na terceira noite, uma piscada só, fraca, quase laranja. O óleo da lanterna do Sora está acabando. Ou ele está. || very weak orange light in a tower window at night, fading
Faltam nove dias. E pela primeira vez, você pensa que talvez não dê tempo. || @H hugging his knees on a branch at night, red string on his wrist, sad
"""),
    dict(nome="DIA 95", hora="06h00", titulo="A volta", humor="calmo", fx="folhas",
         local="giant forest at sunrise, mist, golden light", texto="""
Seis da manhã. Um barulho no seu galho. Você puxa a kunai. || @H holding a kunai on a branch at sunrise, alert
É o Pon. Magro, molhado, com a coleira vermelha rasgada. E atrás dele, mancando, com a perna amarrada num galho, a Aya. || thin wet tanuki on a branch, girl with green hair limping behind with a splinted leg, sunrise
Ela atravessou o pântano em cinco dias. As três fumaças eram dela. || +
Ela abre a mão. O pergaminho da terra, fechado. Ela nunca largou. || close-up of a hand holding a sealed brown scroll, mud on fingers, golden light
"""),
    dict(nome="DIA 100", hora="11h50", titulo="Meio-dia", humor="epico", fx="brasas",
         local="giant forest clearing at noon, stone tower, bright sun", texto="""
Dia cem. Você faz o último risco no tronco. Cem riscos e quarenta e oito estrelinhas verdes. || close-up of a tree trunk full of tally marks and small green stars, morning light
Desde o amanhecer, vocês correm pelo alto das árvores, você com a Aya nas costas e o Pon no ombro. Dez quilômetros. || @H running on high branches carrying the green haired girl on his back, tanuki on his shoulder
Onze e cinquenta. A última árvore. Na frente, trezentos metros de chão aberto até a porta. || @H at the edge of the clearing on the last tree, tower ahead, sun high
Regra número um. Antes do escuro, suba. Durante cem dias você obedeceu. Agora você precisa descer. || @H jumping down from a giant tree to the ground, determined
Você corre. Na metade do caminho, o chão explode. A Cicatriz sai da toca. {BOOM} || @V bursting out of the ground in front of @H, dirt flying, scar glowing
Você pula para trás, passa pela entrada da toca e puxa o fio de aço preso na kunai torta. || @H pulling a steel wire tied to a bent kunai with a red string, wire tightening
O fio enrola no pescoço da cobra e trava na pedra. Ela puxa. A kunai entorta mais. Mas segura. || @V tangled in a glowing steel wire, struggling, sparks
Você cola o último papel explosivo na pedra da toca. {FLASH} || paper bomb exploding at a burrow entrance, rocks falling, orange fire
A toca desaba em cima da cauda dela. A Cicatriz fica presa, gritando. || @V trapped under fallen rocks, hissing, dust cloud
Meio-dia. O roxo da porta some. A porta abre. Você entra com a Aya nas costas, e o Sora está lá dentro, em pé numa muleta. || stone tower door opening at noon, light pouring in, thin boy with a crutch waiting inside
Regra número três. Nunca abra o pergaminho antes da torre. Vocês estão na torre. || @H and the green haired girl holding two scrolls, white and brown, inside a stone hall
Vocês abrem os dois juntos. Uma nuvem de fumaça. E de dentro dela, um examinador de colete verde olha para vocês, surpreso. || burst of smoke from two open scrolls, a ninja examiner in a green vest appearing, surprised
Cem dias, ele diz. Vocês são os únicos que sobraram. Aprovados. || ninja examiner giving a thumbs up, @H and the girl smiling tired, sunlight
Lá de cima da torre, você vê a floresta inteira, os quarenta e quatro portões abrindo e o rio onde tudo começou. Quem sobe alto vê o caminho. || @H on top of the stone tower looking at a giant forest and a river, wind, epic view
No dia um você acordou molhado, na lama, sem saber onde estava. No dia cem, você sabe exatamente onde está. || @H smiling on the tower top, tanuki on his shoulder, red string on his wrist, golden light
Uma escolha. Mil consequências. Comenta qual das três regras você quebraria primeiro, e em qual anime você quer o próximo Dia 1 ao Dia 100. || @H waving goodbye, giant hourglass glowing in the sky, green leaves swirling
"""),
]

THUMBS = [
    dict(prompt="@H angry and determined with a dirty scratched cheek, holding a kunai, "
                "@V with a scar rising right behind him, giant dark forest, purple barrier in the sky",
         linha1="NINGUÉM ENTRA...", titulo="DIA\n100", etiqueta="SÓ 3 REGRAS"),
    dict(prompt="@H shocked on a giant tree branch at night, a green light blinking on a distant tower, glowing eyes below",
         linha1="QUEM ESTÁ NA TORRE?", titulo="DIA\n100", etiqueta="1 LUZ"),
]
THUMB_CANDIDATOS = 4

# Shorts de 30–40 s (75–100 palavras), começando no conflito; "=N" usa as imagens do longo (não gasta cota).
SHORTS = [
    dict(titulo="A Floresta da Morte Foi Selada Com Você Dentro 😱 #shorts", texto="""
No meio do exame, uma parede roxa sobe em volta da floresta inteira. Com você dentro. {BOOM} || =7
Um falcão traz o aviso. Cem dias. A única saída é a torre do centro, no dia cem, ao meio-dia. || =9
Você é o genin mais fraco da sua vila. Só sabe fazer uma coisa bem: subir em árvore. || =10
Então a regra número um vira: antes do escuro, suba. || =14
Até a noite em que uma cobra branca de doze metros sobe atrás de você. {BOOM} || =40
Você aguentaria cem dias? A história completa está no canal. || =18
"""),
    dict(titulo="Quem Pisca a Luz da Torre às 3h10? #shorts", texto="""
Três e dez da manhã. A floresta inteira fica em silêncio. || =19
No alto da torre trancada, uma luz verde pisca três vezes. || =20
Ninguém deveria estar lá dentro. A barreira fechou faz quarenta e oito dias. || =64
Mas a menina do seu lado começa a chorar. Três piscadas era o sinal do irmão dela. Quer dizer: estou aqui. || =65
Você sobe a torre por fora, andando na parede. || =76
E na janela está ele. A história completa está no canal. || =77
"""),
    dict(titulo="Você Abriria o Pergaminho Antes da Torre? #shorts", texto="""
Dia cem. Onze e cinquenta. Faltam trezentos metros até a única porta da floresta. || =111
Você desce da árvore pela primeira vez em cem dias. E o chão explode. {BOOM} || =113
A cobra branca sai da toca. Você puxa o fio de aço preso na sua kunai torta. || =114
O último papel explosivo. {FLASH} || =116
Meio-dia. A porta abre. || =118
Você abre os dois pergaminhos juntos, como manda o exame. E um examinador sai da fumaça. || =120
Aprovado. Você teria aguentado cem dias? A história completa está no canal. || =121
"""),
]
