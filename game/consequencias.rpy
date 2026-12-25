# consequencias.rpy
# Opcoes armadilha, datas de checagem, ser visto com outra e a manha do festival.

default fora = []            # quem esta longe do clube por uns dias
default quebrou = []         # quem passou por isso (fica valendo ate o fim)
default armadilhas = {"sayori": 0, "natsuki": 0, "yuri": 0, "monika": 0}
default seguidas = {"sayori": 0, "natsuki": 0, "yuri": 0, "monika": 0}
default ruim_amanha = None
default saidas = []          # (dia, quem) dos passeios
default testemunha = None
default flagra = None        # {"viu", "com", "dia", "namoro", "fase"}
default flagrado = False

init -1 python:
    # Capitulos em lugar publico: so neles alguem pode ver.
    PUBLICO = {
        ("sayori", 4): u"pegar o trem", ("sayori", 6): u"ir ao parque",
        ("natsuki", 3): u"ir a um sebo no centro", ("natsuki", 4): u"ir ao shopping", ("natsuki", 6): u"ir ao centro", ("natsuki", 8): u"ir ao shopping",
        ("yuri", 4): u"pegar o trem", ("yuri", 6): u"ir ao café", ("yuri", 8): u"ir ao karaokê", ("yuri", 9): u"ir a uma feira de livros",
        ("monika", 3): u"ir ao centro", ("monika", 4): u"ir ao shopping", ("monika", 6): u"ir ao cinema"}

    RECADO = {
        "sayori": u"Sayori, no grupo: hoje eu sou escrava das compras da minha mãe!! rezem por mim",
        "natsuki": u"Natsuki, no grupo: vou dar uma volta. sozinha. antes que alguém pergunte",
        "yuri": u"Yuri, no grupo: Hoje vou ler fora de casa. Em algum lugar com barulho de gente.",
        "monika": u"Monika, no grupo: tenho que resolver umas coisas na rua! volto de noite"}

    # Cenas que so funcionam com outra menina por perto
    PRECISA = {("yuri", 1): ("natsuki",), ("natsuki", 2): ("yuri",), ("sayori", 1): ("monika",), ("sayori", 3): ("natsuki", "yuri"), ("monika", 2): ("natsuki", "yuri")}

    def perto_demais():
        return [g for g in MENINAS if store.rom[g] >= 50 and g not in store.fora]

    def sorteia_testemunha():
        """Feito quando a tarde comeca, antes de escolher. A chance cresce com os passeios recentes."""
        store.testemunha = None
        l = perto_demais()
        if len(l) < 2 or store.flagrado:
            return
        recentes = {}
        for d, g in store.saidas:
            if store.dia - d <= 3:
                recentes[g] = recentes.get(g, 0) + 1
        g = renpy.random.choice(l)
        outras = sum(n for q, n in recentes.items() if q != g)
        if renpy.random.random() < min(0.85, 0.25 + 0.15 * outras):
            store.testemunha = g

    def quem_armadilha():
        """A menina pior de verdade, se estiver abaixo de 45 e ainda houver cena."""
        l = [g for g in MENINAS if store.san[g] < 45 and store.armadilhas[g] < 3 and g not in store.fora
             and not any(q in store.fora for q in PRECISA.get((g, store.armadilhas[g] + 1), ()))]
        return min(l, key=lambda g: store.san[g]) if l else None

    def caiu(g):
        """Escolheu a opcao que parece carinho."""
        erra(g)

    def escapou(g):
        store.seguidas[g] = 0

    def termina_namoro(g):
        if g in store.namoro:
            store.namoro.remove(g)

    def salva():
        """Quem estava bem, sem depender so de voce, e com gente em volta."""
        return not ja_era("sayori") and store.san["sayori"] >= 60 and store.arm["sayori"] < 45 and len(store.rede) >= 4


# =============================================================================
# Antes da tarde livre: o que ficou de ontem, a armadilha e a pista
# =============================================================================
label pesa_hoje:
    # So em dia de aula: estas cenas acontecem na escola.
    if casual or dia >= 19:
        return
    if ruim_amanha is not None and ruim_amanha not in fora:
        $ _r = ruim_amanha
        $ ruim_amanha = None
        call expression ("ruim_" + _r)
    elif dia >= 6:
        $ _q = quem_armadilha()
        if _q is not None:
            $ armadilhas[_q] += 1
            call expression ("trap_" + _q + "_" + str(armadilhas[_q]))
    return

label antes_da_tarde:
    call pesa_hoje
    $ sorteia_testemunha()
    if testemunha is not None:
        if casual:
            $ _recado = RECADO[testemunha]
            "{i}[_recado]{/i}"
        else:
            call expression ("pista_" + testemunha)
    return

label pista_sayori:
    show sayori 4b at t11
    s "Hoje eu não posso! Minha mãe quer que eu ajude com umas compras. Vai ser compra, compra, compra."
    hide sayori with Dissolve(0.3)
    return

label pista_natsuki:
    show natsuki 1c at t11
    n "Tô saindo mais cedo. Vou dar uma volta por aí. Sozinha. Antes que alguém pergunte."
    hide natsuki with Dissolve(0.3)
    return

label pista_yuri:
    show yuri 1f at t11
    y "Eu pensei em ler fora de casa hoje. Em algum lugar com barulho de gente. É um experimento."
    hide yuri with Dissolve(0.3)
    return

label pista_monika:
    show monika 2a at t11
    m "Hoje eu tenho que resolver umas coisas na rua. Vocês fecham a sala? Obrigada!"
    hide monika with Dissolve(0.3)
    return


# ----- Coisa ruim rapida: o dia seguinte de duas armadilhas seguidas -----------------
label ruim_sayori:
    $ mexe("sayori", s=-6)
    "A cadeira da Sayori está vazia. Ela mandou um \"já volto!!\" às dez da manhã."
    "São três e meia."
    "Quando ela aparece, diz que dormiu no banco do pátio e que o sol estava muito bom. Choveu o dia inteiro."
    return

label ruim_natsuki:
    $ mexe("natsuki", s=-6)
    show natsuki 1f at t11
    "A Natsuki bate a porta do armário com tanta força que três livros caem. Ninguém tinha dito nada."
    n "O que foi? Tá todo mundo olhando o quê?"
    "Ela sai. A mochila dela fica. Ela volta vinte minutos depois pra buscar, sem olhar pra ninguém."
    hide natsuki with Dissolve(0.3)
    return

label ruim_yuri:
    $ mexe("yuri", s=-6)
    show yuri 1v at t11
    "A Yuri levanta no meio de uma frase. Não da frase dela, da minha. Diz \"com licença\" e vai embora."
    "O chá fica na mesa. Ninguém tem coragem de tomar nem de jogar fora."
    hide yuri with Dissolve(0.3)
    return

label ruim_monika:
    $ mexe("monika", s=-6)
    show monika 1a at t11
    m "Certo! Então a... a..."
    "Ela está olhando pra Sayori. Dá pra ver ela procurando o nome."
    m 1j "A nossa vice-presidente! Vai ficar com os cartazes."
    "Todo mundo ri. Ela ri mais alto. Por baixo da mesa ela está apertando a própria caneta com as duas mãos."
    hide monika with Dissolve(0.3)
    return


# =============================================================================
# As armadilhas. A opcao que pesa e sempre a mais bonita da lista.
# =============================================================================
label trap_sayori_1:
    show sayori 1y at t11
    s "Hoje é nós dois de novo, né? Igual ontem. Eu até recusei a Monika."
    menu:
        "Ela está com olheira. Ela diz que é sombra."
        "\"Claro. Só nós dois.\"":
            $ mexe("sayori", r=6, s=-3, a=9)
            $ caiu("sayori")
            s 1q "Eba!"
            "Ela sorri até eu virar as costas. Eu vejo no reflexo da janela."
        "\"Hoje descansa. A Monika leva o caderno aí, e eu ligo de noite.\"":
            $ mexe("sayori", r=-1, s=7, a=-6)
            $ avisa_rede("mon_sayori")
            $ escapou("sayori")
            s 1g "Mas eu tô ótima..."
            s 1k "...Tá. Um cochilo. Pequeno."
            "De noite ela atende no primeiro toque. A Monika ainda está lá. Elas estão discutindo sobre qual sabor de sorvete é o pior."
        "\"Depois a gente vê.\"":
            $ mexe("sayori", s=-3)
            s 1q "Tá! Depois!"
    hide sayori with Dissolve(0.3)
    return

label trap_sayori_2:
    show sayori 1l at t11
    s "Se alguém perguntar, eu vim na primeira aula hoje. Tá? É que eu perdi a hora. De novo. Não conta pra minha mãe."
    menu:
        "É a terceira vez nesta semana."
        "\"Prometo. Fica entre a gente.\"":
            $ mexe("sayori", r=6, s=-4, a=9)
            $ caiu("sayori")
            show sayori 1y at t11
            s "Você é o melhor."
            "Eu me sinto o melhor por umas duas horas."
        "\"Eu não vou espalhar. Mas eu quero que você conte pra ela, e eu vou junto.\"":
            $ mexe("sayori", r=-4, s=8, a=-7)
            $ avisa_rede("sayori_mae")
            $ escapou("sayori")
            s 1i "Eu confiei em você!"
            mc "Eu sei. Por isso eu vou junto."
            "Ela passa a tarde sem falar comigo. Às seis ela para na frente do meu portão e fica esperando, de braço cruzado. A gente vai."
        "\"Você precisa dormir mais cedo.\"":
            $ mexe("sayori", s=-2)
            s 1l "Sim, senhor!"
    hide sayori with Dissolve(0.3)
    return

label trap_sayori_3:
    show sayori 1q at t11
    s "As meninas marcaram de sair, mas eu falei que não ia. Prefiro ficar com você. Com você eu não preciso fazer força."
    menu:
        "Ela já guardou as coisas."
        "\"Que bom. Eu também prefiro.\"":
            $ mexe("sayori", r=7, s=-4, a=10)
            $ caiu("sayori")
            show sayori 1y at t11
            "Ela se encosta no meu braço. Do outro lado do corredor a Natsuki está segurando a porta aberta pra ela. Depois solta."
        "\"Vamos com elas. Eu sento do seu lado.\"":
            $ mexe("sayori", r=1, s=7, a=-7)
            $ avisa_rede("todas_sayori")
            $ escapou("sayori")
            s 1b "E se eu ficar quieta?"
            mc "Aí você fica quieta. Do meu lado."
            "Ela ficou quieta uns quinze minutos. A Yuri também. No fim elas estavam quietas juntas, dividindo uma batata frita."
        "\"Vai com elas, eu tenho coisa pra fazer.\"":
            $ mexe("sayori", s=-5, a=-2)
            s 1q "Tá bom! Boa coisa pra fazer!"
            "Ela não foi."
    hide sayori with Dissolve(0.3)
    return

label trap_natsuki_1:
    show natsuki 1s at t11
    "No intervalo a Natsuki está lendo a embalagem de um biscoito. Já não tem biscoito. Pelo jeito era o almoço."
    menu:
        "Ela percebe que eu percebi."
        "\"Toma o meu. Coitada, você precisa comer.\"":
            $ mexe("natsuki", r=2, s=-5, a=9)
            $ caiu("natsuki")
            show natsuki 1g at t11
            n "Eu não tô com fome."
            "Ela aceita. Come virada pra parede."
        "Aparecer no clube com \"sobra\" pra cinco pessoas":
            $ mexe("natsuki", r=3, s=7, a=-4)
            $ avisa_rede("sobra")
            $ escapou("natsuki")
            show natsuki 1k at t11
            mc "Minha mãe fez comida pra um batalhão. Alguém me ajuda, por favor."
            "A Natsuki come três pratos e reclama do tempero. É a melhor crítica que a minha mãe já recebeu."
        "Fingir que não viu":
            $ mexe("natsuki", s=-3)
            "Ela dobra a embalagem em oito partes iguais e guarda no bolso."
    hide natsuki with Dissolve(0.3)
    return

label trap_natsuki_2:
    show natsuki 1n at t11
    n "Ei. Se eu precisasse dormir fora hoje. Você conhece algum lugar? Pergunta hipotética."
    menu:
        "Ela está com a mochila grande."
        "\"Vem pra minha casa. Eu não conto pra ninguém.\"":
            $ mexe("natsuki", r=7, s=-2, a=9)
            $ caiu("natsuki")
            n 1q "Ninguém mesmo?"
            "Ela dorme no sofá, de tênis. De manhã o cobertor está dobrado e ela já foi."
        "\"Na Yuri. E a gente liga pra sua tia, pra ela saber onde você está.\"":
            $ mexe("natsuki", r=2, s=8, a=-5)
            $ avisa_rede("tia")
            $ avisa_rede("nat_yuri")
            $ escapou("natsuki")
            n 1c "A Yuri vai querer me ler um livro."
            n 1s "...Tá. Liga. Mas fala você primeiro."
        "\"Por quê, aconteceu alguma coisa?\"":
            $ mexe("natsuki", s=-3, a=4)
            n 1g "Eu falei HIPOTÉTICA."
    hide natsuki with Dissolve(0.3)
    return

label trap_natsuki_3:
    show natsuki 1x at t11
    n "Eu odeio ele. Hoje eu odeio ele. Amanhã passa, e é isso que me dá mais raiva."
    menu:
        "Ela está falando do pai. Ela nunca fala do pai."
        "\"Eu vou lá. Ele vai ter que me ouvir.\"":
            $ mexe("natsuki", r=5, s=-7, a=10)
            $ caiu("natsuki")
            show natsuki 1o at t11
            n "Não! Você não sabe como fica depois!"
            "Eu queria defender ela. Ela passa o resto do dia me convencendo a não fazer nada. Ela, me acalmando."
        "\"Quer falar com a professora? Eu fico na porta.\"":
            $ mexe("natsuki", r=2, s=9, a=-5)
            $ avisa_rede("professora")
            $ escapou("natsuki")
            n 1m "E se ela achar que é frescura?"
            mc "Aí a gente procura outra. Tem uma escola inteira."
            "Ela fica lá dentro uma hora. Sai com um papel dobrado, um telefone anotado e o nariz vermelho."
            n 1h "Ela não achou."
        "\"Eu sinto muito.\"":
            $ mexe("natsuki", r=1, s=1)
            n 1s "É. Eu também."
    hide natsuki with Dissolve(0.3)
    return

label trap_yuri_1:
    "A Yuri não veio ao clube. Ela mandou uma mensagem só pra mim: \"Não estou boa companhia hoje.\""
    menu:
        "É o segundo dia seguido."
        "Ir ver ela sozinho, e contar tudo que aconteceu no clube":
            $ mexe("yuri", r=6, s=-3, a=10)
            $ caiu("yuri")
            show yuri 1u at t11
            y "Assim é melhor. Você me traz o clube, e eu não preciso ir."
            "Parece uma boa ideia. Ela já deixou uma cadeira separada pra amanhã."
        "Levar a Natsuki junto":
            $ mexe("yuri", r=1, s=8, a=-6)
            $ avisa_rede("nat_yuri")
            $ escapou("yuri")
            show yuri 1n at t21
            show natsuki 1e at t22
            n "Você tá doente? Não? Então abre. Eu trouxe sopa e tô com o braço cansado."
            "A Yuri abre. Está de pijama, com o cabelo preso num lápis. A Natsuki olha e não comenta. Pra ela é um esforço enorme."
            hide natsuki
        "Responder \"melhoras!\"":
            $ mexe("yuri", s=-4)
            "\"Obrigada.\" Com ponto final."
    hide yuri with Dissolve(0.3)
    return

label trap_yuri_2:
    show yuri 1v at t11
    y "Quando você sai, eu fico contando até você voltar. É um pouco bobo. Eu só consigo respirar direito quando você está perto."
    menu:
        "Ela está segurando a ponta da minha manga."
        "\"Então eu não saio de perto.\"":
            $ mexe("yuri", r=8, s=-4, a=11)
            $ caiu("yuri")
            show yuri 1u at t11
            "Ela solta o ar. Eu também. E percebo que não posso mais ir ao banheiro sem avisar."
        "\"Hoje eu tô aqui. E amanhã a gente conversa com a enfermeira.\"":
            $ mexe("yuri", r=0, s=9, a=-6)
            $ avisa_rede("enfermeira")
            $ escapou("yuri")
            y 1e "Você acha que é tão sério assim?"
            mc "Eu acho que você merece mais do que eu contando até cem."
            y 1s "...A que horas ela chega?"
        "\"Pensa em outra coisa.\"":
            $ mexe("yuri", r=-1, s=-5)
            y 1q "Sim. Claro. É verdade."
    hide yuri with Dissolve(0.3)
    return

label trap_yuri_3:
    show yuri 1t at t11
    y "Isto é o meu diário. Ninguém nunca leu. Eu quero que você leia inteiro. Aí você vai saber tudo, e eu não vou precisar explicar."
    menu:
        "A capa tem marca de unha."
        "Aceitar e ler tudo":
            $ mexe("yuri", r=8, s=-5, a=10)
            $ caiu("yuri")
            "Eu leio até as três da manhã. No dia seguinte ela me olha procurando a pessoa de ontem. Eu tento ser ela."
        "\"Lê pra mim a parte que você quiser.\"":
            $ mexe("yuri", r=4, s=8, a=-4)
            $ escapou("yuri")
            show yuri 1u at t11
            "Ela folheia por muito tempo. Escolhe meia página, sobre um cachorro que ela viu no metrô. Fecha."
            y "Era essa que eu queria que você soubesse."
        "\"Eu não sei se eu devia.\"":
            $ mexe("yuri", r=-2, s=-2)
            y 1v "Não. Você tem razão. Esqueça."
    hide yuri with Dissolve(0.3)
    return

label trap_monika_1:
    show monika 1a at t11
    m "Bom dia! Você viu a planilha? Eu mandei às duas. Da tarde! Quer dizer. Da manhã."
    menu:
        "Tem onze abas."
        "Fazer tudo por ela e não contar":
            $ mexe("monika", r=4, s=-3, a=9)
            $ caiu("monika")
            "Eu termino tudo em três horas. Ela agradece, e à noite me manda uma planilha nova. Com quatorze abas."
        "\"Vai dormir. Isso só vence na sexta.\"":
            $ mexe("monika", r=2, s=8, a=-6)
            $ escapou("monika")
            m 1n "Mas eu já estou na..."
            mc "Eu tranquei a planilha. Eu troquei a senha."
            m 1k "Você O QUÊ?"
            "Ela dorme no metrô. Passa quatro estações da dela."
        "\"Ficou muito boa!\"":
            $ mexe("monika", r=1, s=-3, a=4)
            m 1j "Obrigada!"
    hide monika with Dissolve(0.3)
    return

label trap_monika_2:
    show monika 1b at t11
    m "Então a gente põe os livros naquela... aquela coisa. Onde fica livro."
    "Ela sorri, esperando a palavra chegar. A palavra é \"estante\"."
    menu:
        "Ninguém mais notou."
        "\"Nossa, nem parece cansada. Você está ótima.\"":
            $ mexe("monika", r=4, s=-5, a=10)
            $ caiu("monika")
            m 1j "Que bom!"
            "Ela se endireita. Eu acabei de dar mais um motivo pra ela não sentar."
        "\"Senta. O que dá pra cortar dessa lista?\"":
            $ mexe("monika", r=2, s=8, a=-7)
            $ avisa_rede("mon_folga")
            $ escapou("monika")
            m 1c "Nada. Tudo é importante."
            mc "\"Conferir a conferência.\""
            m 1l "...Essa dá."
            "A gente corta sete itens. As outras três chegam e, sem combinar, cada uma pega mais dois."
        "Dizer a palavra e seguir":
            $ mexe("monika", s=-2)
            mc "Estante."
            m 1a "Isso! Estante."
    hide monika with Dissolve(0.3)
    return

label trap_monika_3:
    "Eu abro a porta da sala de música. A Monika está sentada no chão, atrás do piano, com o rosto molhado."
    show monika 1o at t11
    m "Fecha. Fecha, por favor. Não conta pra ninguém que você me viu assim."
    menu:
        "Ela já está se arrumando."
        "\"Seu segredo morre comigo.\"":
            $ mexe("monika", r=6, s=-4, a=11)
            $ caiu("monika")
            m 1m "Obrigada."
            "Em quatro minutos ela está perfeita. Eu cronometrei sem querer."
        "\"Eu não conto que você chorou. Eu conto que você precisa de ajuda.\"":
            $ mexe("monika", r=1, s=9, a=-8)
            $ avisa_rede("mon_folga")
            $ escapou("monika")
            m 1i "Isso é a mesma coisa."
            mc "Não é. Uma é sua. A outra é nossa."
            "Ela passa a manga no nariz, uma coisa muito pouco presidencial."
            m 1g "...Fala pra Yuri primeiro. Ela não vai fazer barulho."
        "Sentar no chão com ela":
            $ mexe("monika", r=3, s=4)
            "A gente fica ali. O piano, por baixo, é cheio de poeira e tem um chiclete de umas três gerações."
    hide monika with Dissolve(0.3)
    return


# =============================================================================
# As datas de checagem
# =============================================================================
label checa_natsuki:
    if san["natsuki"] >= 40 and not ja_era("natsuki"):
        return
    $ fora.append("natsuki")
    $ quebrou.append("natsuki")
    scene bg bedroom with Dissolve(0.8)
    stop music fadeout 2.0
    $ renpy.pause(1.0)
    play sound "mod_assets/s/recebe.ogg"
    "Onze e quarenta da noite. O grupo."
    "{i}Yuri: Alguém sabe onde a Natsuki está? A tia dela ligou para a escola, e a escola ligou para a Monika.{/i}"
    "{i}Monika: ela saiu de casa às seis. sem o celular{/i}"
    play music t9 fadein 2.0
    scene bg centro_noite with Dissolve(0.8)
    show monika 1i at t31
    show sayori 1g at t32
    show yuri 1e at t33
    with Dissolve(0.4)
    m "Yuri, o parque. Sayori, a estação. Eu fico com a tia dela no telefone. [player], os lugares que só você conhece."
    if feitos["natsuki"]:
        "Eu vou ao sebo. Fechado. Ao relojoeiro. Só tem o gato."
    else:
        "Eu fico parado na calçada. Eu não conheço nenhum lugar que ela gosta. Eu nunca perguntei."
    scene black with Dissolve(1.0)
    $ renpy.pause(0.8)
    scene bg biblioteca_dia with Dissolve(1.2)
    "Sete da manhã. Foi o zelador. Ela estava na biblioteca nova, no meio das caixas, dormindo com a cabeça na mochila."
    show natsuki 1s at t11
    n "Eu só queria um lugar quieto."
    "Ela diz isso pra tia, que atravessou duas cidades de pijama. Pra gente ela não diz nada."
    if rom["natsuki"] >= 50:
        n 1m "Eu ia te ligar. Aí eu achei que você ia fazer aquela cara."
    "Ela vai passar uns dias na casa da tia. Os mangás ficam. Ela pediu pra ninguém mexer."
    $ san["natsuki"] = 38
    $ lembra("natsuki", u"A biblioteca nova, sete da manhã")
    window hide(None)
    scene black with Dissolve(1.0)
    return

label checa_yuri:
    if san["yuri"] >= 40 and not ja_era("yuri"):
        return
    $ fora.append("yuri")
    $ quebrou.append("yuri")
    scene bg corridor with Dissolve(0.8)
    stop music fadeout 2.0
    "Tem gente demais na frente da enfermaria. A porta está fechada."
    play music t9 fadein 2.0
    show monika 1i at t22
    if "natsuki" in fora:
        show sayori 1g at t21
        s "O que aconteceu? Alguém fala o que aconteceu?"
    else:
        show natsuki 1m at t21
        n "O que aconteceu? Alguém fala o que aconteceu?"
    m "A tia dela está vindo de outra cidade. Vão levar ela pro hospital. A enfermeira disse que ela está acordada, e que está falando."
    mc "Falando o quê?"
    m 1g "Pediu desculpa pelo chá. Ela tinha deixado a chaleira ligada."
    "Quando a porta abre ela passa do lado da enfermeira, com um cobertor nos ombros. Ela vê a gente. Levanta a mão, só um pouco."
    if rom["yuri"] >= 50:
        "Ela olha pra mim por último. Eu queria ter perguntado antes. Eu tinha visto. Eu fiquei esperando ficar mais claro."
    scene bg club_day with Dissolve(1.0)
    "Ninguém guarda a cadeira dela. A xícara está no lugar, com o livro em cima. A Sayori lava a xícara. Põe de volta no mesmo lugar."
    $ san["yuri"] = 38
    $ lembra("yuri", u"Ela levantou a mão, só um pouco")
    window hide(None)
    scene black with Dissolve(1.0)
    return

label checa_monika:
    if san["monika"] >= 40 and not ja_era("monika"):
        return
    $ fora.append("monika")
    $ quebrou.append("monika")
    scene bg club_day with Dissolve(0.8)
    stop music fadeout 2.0
    show monika 2a at t11
    m "E faltam só os guardanapos. São duzentos, em pacotes de cinquenta, então são..."
    "Ela para. Fica olhando pro quadro."
    m 1n "São..."
    show monika 1o at t11
    "Eu vejo a caneta cair antes dela."
    hide monika with Dissolve(0.2)
    play sound "sfx/fall.ogg"
    play music t9 fadein 2.0
    show natsuki 1o at t31
    show sayori 1m at t32
    show yuri 1n at t33
    n "MONIKA!"
    scene bg enfermaria with Dissolve(1.0)
    "Exaustão. A enfermeira pergunta quando foi a última vez que ela dormiu uma noite inteira. Nós quatro nos olhamos, e nenhum sabe."
    show yuri 1v at t21
    show natsuki 1s at t22
    y "Eu achei que ela gostasse de fazer tudo."
    n "Eu também. Ela falava que gostava."
    "A pasta dela ficou comigo. São nove páginas. A última linha da última página é \"descansar\", e está sem data."
    $ san["monika"] = 38
    $ lembra("monika", u"\"Descansar\", sem data")
    window hide(None)
    scene black with Dissolve(1.0)
    return


# ----- Quem volta ------------------------------------------------------------------
label voltas:
    if not fora:
        return
    scene bg corridor with Dissolve(0.8)
    play music t8 fadein 1.0
    if "natsuki" in fora:
        show natsuki 1c at t11
        "De manhã a Natsuki está encostada no armário dela, com uma mochila que eu não conheço e uma tia de braço cruzado do lado."
        n "Nem uma palavra. Se alguém me abraçar eu mordo."
        "A Sayori abraça. A Natsuki não morde."
        hide natsuki with Dissolve(0.3)
    if "yuri" in fora:
        show yuri 1a at t11
        "A Yuri voltou. Está mais devagar, com uma pulseira de papel que ela esqueceu de tirar. Ela tem consulta às terças, agora. Ela conta isso pra gente como quem mostra um livro."
        y "Eu não quero que fique esquisito. Mas se ficar um pouco, tudo bem."
        hide yuri with Dissolve(0.3)
    $ fora = []
    scene black with Dissolve(0.8)
    return

label volta_monika:
    if "monika" not in fora:
        return
    $ fora = []
    scene bg bedroom with Dissolve(0.8)
    play sound "mod_assets/s/recebe.ogg"
    "{i}Monika: fui liberada! com uma condição: não posso carregar nada mais pesado que um lápis{/i}"
    "{i}Natsuki: eu vou revistar a sua bolsa{/i}"
    "{i}Monika: ...me dá dez minutos{/i}"
    scene black with Dissolve(0.8)
    return

label sabado_sem_monika:
    show sayori 1a at t31
    show yuri 1f at t32
    show natsuki 4c at t33
    with Dissolve(0.4)
    "A pasta da Monika está aberta na mesa. Nove páginas. Ninguém senta na cadeira dela."
    n "\"Item quarenta e um: sorrir na porta.\" Ela ANOTOU isso."
    y 1v "Ela anotava o que tinha medo de esquecer."
    show sayori 1d at t31
    s "Então a gente faz metade, e avisa ela que ficou ótimo."
    n 4e "Não. A gente faz metade e avisa que fez metade."
    "A Yuri risca o item quarenta e um. Com régua."
    return


# =============================================================================
# Ser visto
# =============================================================================
label visto:
    # testemunha viu voce com a menina _com
    $ _viu = testemunha
    $ testemunha = None
    $ flagrado = True
    $ flagra = {"viu": _viu, "com": _com, "dia": dia, "namoro": bool(namoro), "fase": 0}
    stop music fadeout 1.5
    call expression ("visto_" + _viu)
    call expression ("com_" + _com)
    if namoro:
        $ mexe(_viu, r=-30, s=-16)
        $ mexe(_com, r=-14, s=-8)
    else:
        $ mexe(_viu, r=-14, s=-8)
        $ mexe(_com, r=-6, s=-3)
    $ lembra(_viu, tr(u"Ela viu você com a ") + NOMES[_com])
    window hide(None)
    scene black with Dissolve(1.0)
    return

label visto_sayori:
    scene bg centro_tarde with Dissolve(0.8)
    show sayori 1x at t11
    "Alguém acena do outro lado da rua. Com a mão bem alta. Com a sacola de compras e tudo."
    s "Oi, gente! Que legal! Eu já tava indo!"
    "Ela não estava indo. Ela tinha acabado de chegar. Dá pra ver, porque o sorvete dela ainda está inteiro."
    s 1q "Tchau! Divirtam-se! Tchau!"
    hide sayori with Dissolve(0.6)
    "Ela acena mais uma vez na esquina. O sorvete está em cima do muro, em pé, começando a derreter."
    return

label visto_natsuki:
    scene bg centro_tarde with Dissolve(0.8)
    show natsuki 1o at t11
    n "Ah, não. Não, não, não."
    "A Natsuki atravessa a rua inteira pra chegar até a gente. Um carro buzina. Ela buzina de volta, com a boca."
    n 1f "Você me falou que tava OCUPADO."
    "Ela não está mais olhando pra mim. Está olhando pra quem está do meu lado."
    n 1x "Ele falou que tava ocupado. Só pra você saber com quem você tá."
    hide natsuki with Dissolve(0.4)
    return

label visto_yuri:
    scene bg cafe_tarde with Dissolve(0.8)
    "A gente para num café antes de voltar. Na mesa atrás da nossa tem um bule ainda quente e uma cadeira fora do lugar."
    "Tem um livro esquecido. Eu conheço o marcador."
    "Na margem da página aberta, a lápis, bem apertado: \"Eu ia te perguntar uma coisa. Já vi a resposta.\""
    "Eu olho pela janela. Ela já está na outra calçada, andando depressa, sem o casaco. O casaco também ficou."
    return

label visto_monika:
    scene bg cafe_tarde with Dissolve(0.8)
    show monika 1a at t11
    m "Que coincidência! Posso sentar?"
    "Ela senta. Pede um chá. Pergunta como foi o passeio, elogia o lugar, ri na hora certa. São seis minutos inteiros."
    "Quando o chá chega, ela não toma."
    m 1i "Não, imagina. Fiquem. Eu só queria saber até que horas ia a mentira."
    "Ela deixa o dinheiro exato na mesa. Alinha as moedas."
    hide monika with Dissolve(0.5)
    return

label com_sayori:
    show sayori 1g at t11
    s "Ela gosta de você."
    mc "Sayori..."
    s 1l "Tudo bem! Eu só tô falando. Eu devia ter percebido, eu que sou boba."
    "Ela pede desculpa. Ela. Pra mim."
    return

label com_natsuki:
    show natsuki 1m at t11
    n "Que que foi isso?"
    mc "Eu posso explicar."
    n 1g "Então você PRECISA explicar. Que ótimo."
    "Ela vai na frente. Um quarteirão inteiro na frente."
    return

label com_yuri:
    show yuri 1v at t11
    y "Eu fui... um segredo?"
    "Eu demoro pra responder. Ela é a única pessoa que eu conheço que escuta uma demora."
    y 1i "Entendi."
    return

label com_monika:
    show monika 1c at t11
    m "Ela sabia de mim?"
    mc "Não."
    m 1i "Eu também não sabia dela. Então tem uma pessoa só aqui que sabia de tudo."
    return


# ----- O dia seguinte -----------------------------------------------------------------
label cobra_flagra:
    if flagra is None or flagra["dia"] >= dia:
        return
    $ _viu = flagra["viu"]
    $ _com = flagra["com"]
    $ _nv = NOMES[_viu]
    $ _nc = NOMES[_com]
    scene bg club_day with Dissolve(0.8)
    if flagra["fase"] == 1:
        # Ele mentiu ontem. Elas compararam.
        play music t7 fadein 1.0
        "Dois celulares na mesa, um do lado do outro. O da [_nv] e o da [_nc]. As duas conversas abertas no mesmo horário."
        "Elas leram em voz alta. Uma linha cada uma. A Sayori saiu da sala na metade. Eu fiquei até o fim."
        $ mexe(_viu, r=-25, s=-9)
        $ mexe(_com, r=-25, s=-9)
        $ termina_namoro(_viu)
        $ termina_namoro(_com)
        $ flagra = None
        window hide(None)
        scene black with Dissolve(0.8)
        return
    play music t9 fadein 1.0
    "Todo mundo já sabe. Dá pra ver porque ninguém está olhando pra mim."
    "A [_nv] está de um lado da mesa. A [_nc] está do outro. Eu tenho uma frase, talvez duas."
    menu:
        "A sala inteira está esperando."
        "Contar a verdade, na frente das duas":
            $ mexe(_viu, r=-6, s=5)
            $ mexe(_com, r=-6, s=5)
            "Eu conto. Fica feio. Fica mais feio em voz alta do que na minha cabeça. Quando eu acabo, ninguém grita."
            menu:
                "Falta a parte mais importante."
                "\"Eu quero ficar com a [_nv].\"":
                    $ mexe(_viu, r=14, s=4)
                    $ mexe(_com, r=-14, s=-5)
                    $ termina_namoro(_com)
                    "A [_nc] pega a mochila. Na porta ela diz \"obrigada por falar\", e parece verdade. Dói do mesmo jeito."
                "\"Eu quero ficar com a [_nc].\"":
                    $ mexe(_com, r=14, s=4)
                    $ mexe(_viu, r=-12, s=-5)
                    $ termina_namoro(_viu)
                    "A [_nv] assente devagar, várias vezes. Pergunta se pode ir embora mais cedo hoje. Não é pra mim que ela pergunta."
                "\"Com nenhuma. Eu preciso ser gente primeiro.\"":
                    $ mexe(_viu, r=-6, s=3)
                    $ mexe(_com, r=-6, s=3)
                    $ termina_namoro(_viu)
                    $ termina_namoro(_com)
                    "Alguém solta o ar. Não sei qual das duas. Talvez eu."
            $ flagra = None
        "\"Não é o que parece.\"":
            $ mexe(_viu, r=3)
            $ mexe(_com, r=3)
            "Funciona. Eu sou bom nisso. Elas querem acreditar, e eu uso isso."
            "Do outro lado da sala alguém guarda o celular bem devagar. Pode não ter nada a ver."
            $ flagra["fase"] = 1
            $ flagra["dia"] = dia
        "\"A [_nc] que insistiu.\"":
            $ mexe(_viu, r=8, s=2)
            $ mexe(_com, r=-24, s=-18)
            $ termina_namoro(_com)
            "A [_nc] abre a boca. Fecha. Fica me olhando como se eu tivesse trocado de rosto."
            "A [_nv] acredita. Eu ganhei. Ninguém senta perto da [_nc] o resto da tarde."
            $ flagra = None
        "Não dizer nada":
            $ mexe(_viu, r=-12, s=-6)
            $ mexe(_com, r=-12, s=-6)
            python:
                for _g in MENINAS:
                    if _g not in (_viu, _com):
                        mexe(_g, r=-4, s=-2)
            "O relógio da parede faz barulho. Alguém diz \"legal\", e não quer dizer legal."
            "Elas organizam a tarde inteira falando em volta de mim, como se eu fosse um móvel."
            $ flagra = None
    window hide(None)
    scene black with Dissolve(0.8)
    return


# =============================================================================
# A manha do festival, quando ela abre a porta
# =============================================================================
label ela_abre:
    $ quick_menu = True
    $ casual = False
    scene bg bedroom with Dissolve(1.5)
    stop music
    $ renpy.pause(1.0)
    window auto
    "Sete e dezesseis. O meu celular está cheio de mensagem."
    "Nenhuma é da Sayori."
    play sound "mod_assets/s/recebe.ogg"
    $ renpy.pause(0.8)
    "Não. Tem uma, das quatro e meia da manhã. É uma foto do céu, quase preto. Sem legenda."
    if "nuvem_sem_legenda" in rede:
        "A gente tinha combinado o que isso queria dizer."
    "Eu estou na rua antes de terminar de calçar o tênis."
    scene bg house with wipeleft_scene
    play sound "sfx/run.ogg"
    "A luz da cozinha está acesa."
    "Eu bato. Eu bato de novo. Eu já estou com a mão na maçaneta quando ela gira sozinha."
    play music t8 fadein 3.0
    show sayori 1k at t11
    "Ela está de pijama por baixo do casaco. O cabelo é um ninho. O laço está na mão."
    s "...Oi."
    mc "Oi."
    if "sayori_mae" in rede:
        mae_sayori "Quem é? É ele? Manda entrar, tem café!"
        s 1d "Eu acordei ela. Às quatro. Eu falei que tava ruim. Ela ficou sentada comigo na escada."
    elif "mon_sayori" in rede:
        "Atrás dela, no sofá, a Monika está dormindo sentada, com a pasta no colo e um cobertor de ursinho."
        s 1d "Eu mandei a foto pra ela também. Ela veio de TÁXI. De pantufa."
    else:
        "No celular dela, em cima do sapateiro, o grupo do clube está aberto. As últimas mensagens são de quinze minutos atrás. Tem gente acordada desde as cinco."
        s 1d "Eu mandei pra todo mundo. Eu nunca tinha mandado pra todo mundo."
    "Eu não sei o que dizer. Eu abraço ela. Ela é quente, está com cheiro de torrada, e pesa inteira no meu ombro."
    show sayori 1t at t11
    s "Hoje não é um dia bom."
    mc "Eu sei."
    s "Amanhã talvez também não seja."
    mc "Tá."
    s 1u "E tem o festival. E eu tenho que estar feliz no festival."
    mc "Não tem, não."
    show sayori 1d at t11
    "Ela pensa nisso. Pensa de verdade, com a testa franzida, como se fosse conta de dividir."
    s "A gente pode chegar atrasado?"
    mc "A gente sempre chega atrasado."
    s 1q "...É. A gente é bom nisso."
    scene bg residential_day with wipeleft_scene
    play music t2 fadein 2.0
    "São oito e quarenta. A mãe dela já marcou com alguém pra quarta-feira. A Sayori come a torrada andando, e eu carrego a mochila das duas mãos dela."
    show sayori 1a at t11
    "Na esquina tem gente esperando."
    show sayori 1a at t41
    if "monika" in quebrou:
        show monika 1e at t42
        m "Eu não estou carregando nada! Olha! Só o lápis!"
    else:
        show monika 1m at t42
        m "O festival pode começar sem a gente. Eu pus isso na lista. No topo."
    if "yuri" in quebrou:
        show yuri 1a at t43
        y "Eu trouxe chá. É de camomila. A minha médica aprovou, e eu também."
    else:
        show yuri 1s at t43
        y "Eu trouxe seis xícaras. Eu não sabia quem viria."
    if "natsuki" in quebrou:
        show natsuki 1h at t44
        n "Minha tia deu carona. Ela está ali. Não olha. OLHA NÃO, ela vai acenar."
    else:
        show natsuki 1h at t44
        n "Fiz um a mais. Tem cobertura de nuvem. Ficou parecendo uma ovelha. Cala a boca."
    show sayori 1u at t41
    "A Sayori olha pra uma, pra outra, pra mim. A torrada dela está tremendo."
    s "Vocês vieram todo mundo."
    show natsuki 1j at t44
    n "Claro que a gente veio. Você ia fazer falta em cinco minutos."
    "Oito e cinquenta. O sinal já tocou faz tempo. Ninguém corre."
    window hide(None)
    stop music fadeout 4.0
    scene black with Dissolve(3.0)
    $ renpy.pause(1.0)
    return
