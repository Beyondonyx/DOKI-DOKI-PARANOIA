# invasao.rpy
# O clube chega no quarto, a polícia, e o velório.

define policial = Character("tr(u'Policial')", dynamic=True, what_prefix='"', what_suffix='"', ctc="ctc", ctc_position="fixed")
define mae_sayori = Character("tr(u'M\\xe3e da Sayori')", dynamic=True, who_size=17, what_prefix='"', what_suffix='"', ctc="ctc", ctc_position="fixed")
define tio = Character("tr(u'Homem')", dynamic=True, what_prefix='"', what_suffix='"', ctc="ctc", ctc_position="fixed")
define moca = Character("tr(u'Mulher')", dynamic=True, what_prefix='"', what_suffix='"', ctc="ctc", ctc_position="fixed")

define audio.sirene = "mod_assets/sfx/sirene.ogg"


# Cenario: 月夜のカタルシス・ゲーム素材館 (https://dmkn.booth.pm/)
# A foto no quadro e montada na hora com o sprite do proprio jogo.
init python:
    def salao_com_foto(rosto):
        # velorio de noite: a sala repintada (arte/velorio.py) e o retrato em alta (arte/retrato.py), pra aguentar o zoom
        d = "images/sayori/"
        corpo = im.Composite((960, 960), (0, 0), d + "1l.png", (0, 0), d + "1r.png", (0, 0), d + rosto + ".png")
        foto = im.Scale(im.Crop(corpo, (306, 88, 384, 468)), 640, 780)
        foto = im.MatrixColor(foto, im.matrix.saturation(0.85) * im.matrix.tint(1.0, 0.96, 0.91))
        quadro = im.Composite((860, 1080), (110, 120), "mod_assets/bg/retrato_fundo.png", (110, 120), foto, (0, 0), "mod_assets/bg/retrato_moldura.png")
        return LiveComposite((2560, 1440),
            (0, 0), "mod_assets/bg/salao_noite.png", (1194, 300), Transform(quadro, zoom=0.2), (1170, 476), "mod_assets/bg/retrato_flores.png")

# Ao jogar de novo, a foto está de olhos fechados.
image bg salao = ConditionSwitch(
    "persistent.mod_voltas", salao_com_foto("q"),
    "True", salao_com_foto("a"))

# o chiado de filme bem fraquinho, pra nao sujar o altar
transform grao_leve:
    alpha 0.3

transform salao_aberto:
    xanchor 0.4996 yanchor 0.3083
    xpos 640 ypos 222 zoom 0.5

transform salao_foto:
    xanchor 0.4996 yanchor 0.3083
    xpos 640 ypos 222 zoom 0.5
    ease 4.0 ypos 300 zoom 1.5

transform salao_volta:
    xanchor 0.4996 yanchor 0.3083
    xpos 640 ypos 300 zoom 1.5
    ease 0.6 ypos 222 zoom 0.5

# O quarto como ele enxerga: sem cor, frio.
image bg quarto_frio = im.MatrixColor("images/bg/sayori_bedroom.png",
    im.matrix.saturation(0.25) * im.matrix.tint(0.62, 0.72, 0.95) * im.matrix.brightness(-0.08))

# Luz da viatura entrando pela janela.
image sirene_luz:
    Solid("#c00000")
    alpha 0.0
    linear 0.25 alpha 0.22
    linear 0.25 alpha 0.0
    Solid("#0030c0")
    linear 0.25 alpha 0.22
    linear 0.25 alpha 0.0
    repeat


# ===========================================================================
label clube_chega:
    window hide(None)
    scene bg quarto_frio
    show vignette zorder 4
    show grao zorder 6
    with Dissolve(1.0)
    window auto
    $ quick_menu = True

    "Passos na escada."
    m "Sayori? Por que você não veio hoje?"
    n "Eu juro que se os dois estiverem dormindo eu vou..."
    stop music
    show monika 1g at t31
    show yuri 1f at t32
    show natsuki 1m at t33
    $ renpy.pause(1.5, hard=True)
    "Ninguém termina a frase."
    "A Natsuki trouxe uma bandeja coberta com papel-alumínio."
    play sound "sfx/fall2.ogg"
    with vpunch
    show natsuki 1p
    show monika 1g
    "A bandeja cai."
    show natsuki at f33
    n 1p "Não."
    n "Não, não, não, n--{nw}"
    show natsuki vomit at t33
    play sound "sfx/glitch1.ogg"
    "Ela dobra no meio e vomita entre os dedos, no uniforme, no chão, em cima dos próprios sapatos."
    hide natsuki
    with Dissolve(0.4)
    play sound "sfx/run.ogg"
    show yuri 2n
    "Ela sai do quarto tropeçando, com a mão na boca. Dá pra ouvir ela batendo na parede do corredor."
    "Eu penso: a Sayori vai ter que limpar isso."
    show yuri 1p at t32
    "A Yuri não faz som nenhum. A boca dela está aberta e não sai nada."
    "Eu puxo a Sayori pra mais perto."
    mc "Shhh. Fala baixo. Ela está dormindo."
    show monika 1i at t31
    "A Monika olha pra corda. Pra faca do lado do meu joelho. Pra mim."
    "Eu vejo ela juntar as três coisas numa ordem que não é a certa."
    show monika at f31
    m "O que..."
    m 2i "O que você {i}fez{/i}, desgraçado?!"
    show monika at t31
    mc "Ela está com frio. Fecha a porta."
    show monika at f31
    m 1p "Solta ela."
    m 1i "SOLTA ELA! Sai de perto dessa faca! Agora!"
    play music t7g
    play sound "sfx/run.ogg"
    with hpunch
    "Ela vem pra cima de mim."
    "Eu não vejo a Monika. Eu vejo uma mão indo na direção da Sayori."
    show monika at t31
    mc "NÃO ENCOSTA NELA!"
    call rasgo_tela(0.12)
    "Eu me jogo por cima. Eu cubro ela inteira com o meu corpo, o rosto dela no meu pescoço."
    "Está gelado. O rosto dela está gelado como o azulejo do banheiro de madrugada, e eu aperto mais."
    show monika at f31
    m "Yuri! Me ajuda! YURI!"
    show yuri 1n at t32
    with hpunch
    "Quatro mãos. No meu cabelo, na minha gola, no meu braço. Uma unha abre a minha nuca."
    show monika at t31
    show yuri at f32
    y 2v "Solta... solta, por favor, por favor, ela não... ela já não está..."
    show yuri at t32
    mc "VOCÊS ESTÃO MACHUCANDO ELA!"
    play sound "sfx/smack.ogg"
    with vpunch
    show monika 1r
    show yuri 3p
    "O meu cotovelo acerta alguma coisa que estala. Alguém grita. Eu não sei quem. Eu não quero saber."
    mc "SAI! SAI DE CIMA DELA! ELA NÃO CONSEGUE RESPIRAR!"
    show monika 1r at t31
    show monika at hf31
    m "ELA NÃO ESTÁ RESPIRANDO!"
    stop music
    window hide(None)
    $ renpy.pause(2.0, hard=True)
    window auto
    "..."
    "{cps=20}Mentirosa.{/cps}"

    "No corredor a Natsuki está aos prantos, falando com alguém. A voz dela vem em pedaços."
    n "...é a minha amiga... eu não sei, eu não sei se... tem uma faca, tem um menino que não larga ela..."
    n "Manda alguém. Manda todo mundo. Rápido, porra, {i}rápido{/i}..."
    show monika 1o
    show yuri 1v
    "A Monika está sentada no chão com a mão no nariz. Pinga entre os dedos dela. A Yuri segura a manga do meu blazer e não puxa mais. Só segura."
    "A voz dela sai baixa e calma demais. Ela está se esforçando pra ser a racional aqui."
    show monika at t31
    show yuri at f32
    y 1v "Eu estou aqui. Eu não vou tirar ela de você. Eu só estou aqui."
    play sound "sfx/smack.ogg"
    with hpunch
    "Eu empurro ela pra trás."
    show yuri at t32
    mc "NÃO CHEGA PERTO!"
    show yuri 1n at t32

    # --- A sirene ------------------------------------------------------------
    $ renpy.music.set_volume(0.12, channel="sirene")
    play sirene sirene fadein 3.0
    $ renpy.music.set_volume(0.75, delay=14.0, channel="sirene")
    "Aí eu escuto."
    "Longe. Subindo a rua. Aquele som que é sempre pra casa de outra pessoa."
    show sirene_luz zorder 5
    "Eles vêm buscar ela."
    "Vão pôr ela num saco. Vão fechar. Vai ser escuro, e ela dorme com a luz acesa desde os cinco anos."
    show monika 1i at t31
    show monika at f31
    m "Não. Não, não, a faca, YURI, A FACA--{nw}"
    play sound "sfx/slap.ogg"
    show monika 1h
    show yuri 3n
    "Elas chegam ao mesmo tempo que eu. A mão da Yuri fecha no meu pulso. A Monika pega o cabo comigo."
    "Eu sou mais forte. Eu nunca tinha usado isso contra ninguém."
    show monika at t31
    mc "PRA TRÁS!"
    show monika 1g at t31
    show yuri 1o at t33
    mc "O PRÓXIMO QUE ENCOSTAR NELA EU MATO!"
    "A minha voz não é a minha voz."
    show yuri 3p
    show monika 1p
    "A Yuri recua até a parede. Ela me olha do jeito que se olha um bicho."
    "Ela me emprestou um livro na semana passada."
    hide yuri
    hide monika
    with Dissolve(0.6)
    $ renpy.music.set_volume(0.35, delay=2.0, channel="sirene")
    play music hb
    "Botas. Rádio. Dois uniformes azuis enchendo a porta."
    policial "Polícia. Abaixa a faca, garoto."
    mc "SAI DAQUI!"
    policial "Ninguém vai te machucar. Põe a faca no chão."
    mc "Vocês vão levar ela!"
    policial "Qual é o nome dela?"
    mc "NÃO FALA DELA!"
    window hide(None)
    scene black
    show grao zorder 6
    $ renpy.pause(1.0, hard=True)
    window auto
    "Eu não sei quanto tempo isso durou."
    "Eles falam. Eu grito. Eles esperam. Falam de novo, a mesma frase, a mesma voz, como água pingando."
    "O meu braço treme. A perna debaixo dela morreu faz muito tempo. A minha garganta tem gosto de moeda."
    "{cps=25}\"Abaixa a faca.\"{/cps}"
    "{cps=25}\"Abaixa a faca, filho.\"{/cps}"
    "{cps=25}\"Olha pra ela. Ela ia querer isso?\"{/cps}"
    "Eu olho."
    stop music
    $ renpy.music.set_volume(0.12, delay=3.0, channel="sirene")
    "É a primeira vez, no dia inteiro, que eu olho de verdade."
    "Não é a cara de quem dorme. Eu vi ela dormir mil vezes. Ela baba. Ela franze o nariz."
    "Não tem ninguém aqui."
    "Eu passei o dia abraçado num lugar onde ela não está."
    mc "Sayori..."
    mc "{cps=30}Sayori. Sayori, não. Sayori, por favor, eu vim, eu tô aqui, eu VIM--{/cps}"
    scene bg quarto_frio
    show sirene_luz zorder 5
    show grao zorder 6
    mc "{size=+16}SAYORI!{/size}"
    "Rasga alguma coisa na minha garganta. Eu grito o nome dela até virar ar, e depois eu grito o ar."
    "Ela foi sozinha."
    "Ela tem medo de ir sozinha até a loja de conveniência."
    mc "{cps=14}...Eu vou com você.{/cps}"
    mc "{cps=14}Espera. Eu já vou.{/cps}"
    "O policial mais velho vê a minha mão mudar antes de mim."
    play sound "sfx/fall.ogg"
    "Cem quilos me acertam de lado."
    "O meu rosto no piso. Um joelho nas minhas costas. O meu pulso dobrado até os dedos abrirem sozinhos."
    "A faca desliza pra baixo da cama, limpa, e bate num bichinho de pelúcia."
    policial "Peguei. Peguei, tá na mão. Calma. {i}Calma{/i}, filho. Acabou."
    mc "ME SOLTA! ELA TÁ SOZINHA! ME DEIXA IR, ELA TÁ {i}SOZINHA{/i}!"
    "O joelho não sai. A voz dele, no meu ouvido, está tremendo também."
    policial "Eu sei. Eu sei. Mas eu não vou te soltar."
    "Eu vejo de lado, com a bochecha no chão. Dois homens se abaixam. Um lençol branco abre no ar, bem devagar, como se alguém estivesse arrumando a cama."
    "Fica um pé pra fora. A meia dela tem um furo."
    "{cps=16}Alguém cobre o pé dela, por favor.{/cps}"
    "{cps=10}Ela vai ficar com frio.{/cps}"
    stop sirene fadeout 4.0
    hide sirene_luz
    return


# Lembrança dela no colo, quase transparente, piscando por cima da tela.
transform lembranca_pisca:
    truecenter
    alpha 0.35
    pause 0.08
    alpha 0.0
    pause 0.06
    alpha 0.45
    pause 0.10
    alpha 0.0
    pause 0.05
    alpha 0.30
    pause 0.10
    alpha 0.0


# ===========================================================================
# O velório. Todo mundo tenta. Ele não deixa.
# ===========================================================================
label velorio:
    scene black
    show vignette zorder 4
    show grao zorder 6
    "Me deixam sair do hospital por três horas. A minha mãe assina um papel."
    "O velório é de noite, com a rua inteira de preto."
    "Ela odiava cores mortas."
    scene bg salao at salao_aberto
    show vignette zorder 4
    show grao zorder 6 at grao_leve
    with Dissolve(1.5)
    "Tem incenso. Ela nunca gostou de cheiro forte..."
    "Um padre recitando uma coisa que eu não entendo. Uma foto dela enorme no meio das flores brancas."
    show bg salao at salao_foto
    "É a foto da escola. Ela odiava essa foto. Ela disse que parecia que estava segurando um espirro."
    show bg salao at salao_volta
    "Eu rio."
    "Sai alto. O padre erra uma sílaba."
    "As pessoas viram. Aí elas veem quem é, e o rosto delas amolece."
    moca "É o amigo dela. Foi ele que achou. Coitadinho..."

    # "Coitadinho" vira "coitadinha" por um instante, com a lembrança piscando.
    "Coitadinho.{w=0.9}{nw}"
    show cg_colo as lembranca zorder 5 at lembranca_pisca
    play sound "sfx/glitch1.ogg"
    "Coitadinh{color=#c00000}a{/color}.{fast}{w=0.45}{nw}"
    play sound "sfx/glitch2.ogg"
    hide lembranca
    "Coitadinho.{fast}"
    "Eu continuo rindo."

    show natsuki 1g at t33
    show yuri 2_triste at t32
    show monika 1c_triste at t31
    with Dissolve(0.6)
    "Elas estão de uniforme. A Monika tem um curativo no nariz."
    "Fui eu?{w=0.6}{nw}"
    call rasgo_tela(0.15)
    $ style.say_dialogue = style.edited
    "{cps=30}Fui eu.{/cps}{w=0.7}{nw}"
    $ style.say_dialogue = style.normal

    show yuri at f32
    show yuri 2_medo
    y "[player]... está tu-tudo bem?"
    show yuri 2_medo at t32
    mc "Gaguejando como sempre, Yuri? Hahahahaha!"
    show yuri 2_choque at t32
    show monika 1c_medo at t31
    show natsuki at f33
    n 4e "Para com isso, seu babaca!"
    n 4f "Por que você agiu daquele jeito idiota?!"
    show natsuki 4g at t33
    show yuri 2_medo
    mc "Calma, senão você vai acabar vomitando em mim também."
    show natsuki 5s at t33
    "O rosto dela fecha."
    show monika 2c_brava at f31
    m "Escuta aqui."
    show monika 1c_choro
    m "Eu entendo o que você está passando. Eu entendo. Mas você precisa se acalmar."
    show yuri 2_choro
    m "A família dela está aqui, e todos nós estamos abalados. Nós também éramos amigos dela."
    show monika 1c_triste at t31
    mc "Éramos?"
    show monika 1c_medo at f31
    m "Como assim?"
    play music t7g
    show monika 1c_choque at t31
    show natsuki 5m at t33
    show yuri 2_choque at t32
    with vpunch
    mc "VOCÊS NÃO SÃO PORRA NENHUMA DELA!"
    show monika 1c_brava at f31
    m "..."
    show monika 1c_choque at t31
    mc "VOCÊ NÃO SABE DE NADA, DESGRAÇADA! VOCÊ FICOU MAIS PREOCUPADA COM O FESTIVAL DO QUE COM O BEM-ESTAR DELA!"
    show monika 2c_choro at t31
    mc "Presidente do clube? NÃO ME FAÇA RIR! Você via ela todo dia! TODO DIA!"
    mc "Eu te perguntei mil vezes se você achava que tinha algo errado! E o que foi que você achou que era, hein? Que ela só dormiu demais?!"
    show monika 1c_fecha at t31
    show natsuki 4g at t33
    show yuri 2_brava at f32
    y "Chega, [player]. Por favor, não fica assim."
    show yuri 2_triste
    y "Todos nós enfrentamos coisas difíceis, e ainda assim precisamos uns dos outros. Eu mesma só entendi isso há pouco tempo."
    show yuri 2_choro
    y "Você está jogando fora o que te resta."
    show yuri 2_choro at t32
    show natsuki 1p
    mc "E você, com a cara enfiada naquele livro! Sabe de alguma coisa?!"
    stop music
    show monika 1c_choque at t31
    show natsuki 1m at t33
    show yuri 1_furia at hf32
    with vpunch
    y "CHEGA!"
    $ renpy.pause(0.8, hard=True)
    play music t7g
    show yuri 1_furia
    y "Você acha que é o único que perdeu ela?!"
    show yuri 2_brava
    y "Vai ficar fingindo loucura pra se fazer de apaixonado e desolado?"
    show natsuki 4g
    show yuri 1_grito
    y "A gente está tentando te ajudar mesmo depois de você pôr uma faca na nossa cara!"
    show monika 2c_grito at t31
    show yuri 1_choro at t32
    show natsuki at f33
    n 4e "A gente tentou te ajudar, seu merda!"
    n 4f "A Monika nem prestou queixa! Ela mentiu pra polícia por você!"
    show yuri 2_fecha
    show monika 1c_fecha
    n 1p "Vai se foder! Ela era minha amiga também!"
    show yuri 1_choro at t32
    n 1x "{i}Minha também!{/i}"
    show natsuki 1w at t33
    "Ela está chorando de raiva. Nem tenta limpar o rosto."
    show monika 1c_choro at t31
    $ renpy.pause(1.2, hard=True)
    hide natsuki
    hide yuri
    hide monika
    with Dissolve(0.5)
    tio "Tirem esse moleque daqui."
    moca "Que falta de respeito. Na frente do caixão da menina."
    tio "Se gostava tanto dela, onde é que estava?"
    call rasgo_tela(0.1)
    "Isso entra. Isso entra até o cabo."
    "E eu subo num banquinho de almofada, com os joelhos moles, e abro os braços pra sala inteira."
    mc "Respeito? RESPEITO?"
    mc "Quem aqui sabia que ela não levantava da cama? Levanta a mão!"
    mc "Quem sabia que ela não era religiosa? Levanta a mão! Quem sabia que ela odiava incenso? Levanta a mão!"
    mc "Quem ficou o dia inteiro segurando o que restava dela? LEVANTA A MÃO!"
    mc "Quem já perguntou por que ela chegava atrasada TODO SANTO DIA? Vocês riam! Todo mundo ria! \"Ai, a Sayori, que cabecinha de vento\"!"
    mc "Você, tio! Você deu parabéns no aniversário dela? Qual era a cor preferida dela? QUAL ERA A COR?"
    "Ninguém responde."
    mc "Vocês vieram chorar por uma foto! Vocês não conheciam ela! Ninguém aqui..."
    mc "Ninguém aqui viu nada, e todo mundo..."
    stop music fadeout 3.0
    "Alguém para na minha frente."
    "Ela é pequena. Tem o mesmo cabelo. O mesmo jeito de virar a cabeça de lado."
    mae_sayori "Desce daí, meu bem."
    mc "A senhora devia mandar eles embora! Eles não..."
    mae_sayori "Desce."
    mc "Eu estou {i}defendendo{/i} ela!"
    mae_sayori "Eu sei que você acha que está."
    mae_sayori "É a última noite que eu tenho com a minha filha."
    "Os olhos dela estão vermelhos. Não tem mais nada lá dentro pra sair."
    mae_sayori "Vai embora. Por favor."
    mc "Mas eu..."
    mae_sayori "Por favor."
    mc "Eu que achei ela. Eu fiquei com ela o tempo todo. Eu não soltei. Eu não..."
    mae_sayori "Por favor. Por favor, vai embora."
    "Ela se curva. Na minha frente. Uma mãe, no velório da própria filha, se curva até o chão pra me pedir isso."
    window hide(None)
    $ renpy.pause(2.5, hard=True)
    window auto
    "Eu desço."
    "Eu ajeito a almofada. Não sei por quê. Eu ajeito a almofada."
    "As pessoas abrem caminho. Ninguém me toca."
    "Eu passo pela foto e não olho."
    "Na porta eu lembro que não acendi o incenso dela."
    "{cps=16}Eu não volto.{/cps}"
    window hide(None)
    scene black with Dissolve(2.0)
    $ renpy.pause(1.5, hard=True)
    return
