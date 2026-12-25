# praia.rpy
# Dia 12, de manha: o clube inteiro na praia.
label praia_clube:
    scene bg trem_dia with Dissolve(0.8)
    play music t3 fadein 1.0
    "\"Taro, segundo A. Barraca três, praia.\" A Monika leu a ficha em voz alta e a Sayori já estava com a boia na cintura."
    $ roupa = "verao"
    scene bg praia with Dissolve(1.0)
    show monika 1b zorder 3 at t41
    show sayori 1x zorder 2 at t42
    show yuri 1f zorder 3 at t43
    show natsuki 1c zorder 3 at t44
    with Dissolve(0.5)
    s "MAR! Gente! É o MAR! Ele tá no mesmo lugar!"
    n 1e "Ela falou isso do trem também. Ela falou \"olha, o trem\"."
    m 1k "Uma hora. Livro primeiro, depois praia. Está na pauta."
    s 1r "Tá na pauta, praia!"
    show yuri 1u zorder 3 at t43
    "A Yuri está de casaquinho fechado até o pulso. Ela diz que queima fácil. A Natsuki estende o protetor pra ela sem perguntar mais nada."
    scene bg praia with Dissolve(0.8)
    "A barraca três vende raspadinha. O dono tem um chapéu de palha e o nome bordado no avental: Taro."
    show monika 1a at t21
    show natsuki 1c at t22
    m "O senhor pegou um livro emprestado. Faz... um tempinho."
    alguem "Olha só. Eu disse que devolvia na segunda."
    n 1y "O senhor não disse qual."
    "Ele ri. Folheia. Para numa página que tem areia, areia de verdade, de vinte anos atrás."
    alguem "Vocês são quantos?"
    m 1b "Cinco."
    "Ele olha pra água. A Sayori está tentando ensinar uma onda a esperar a vez dela. Ele conta a gente, um por um, mexendo só o dedo."
    alguem "Cinco é bom. Cinco dá trabalho."
    alguem "Se um dia der quatro, vai lá e pergunta. Não fica achando que é chato perguntar."
    show monika 1c at t21
    "Ele faz cinco raspadinhas e não deixa a gente pagar. Escreve alguma coisa no livro e devolve pra Monika. \"Pra próxima turma.\""
    scene bg praia with Dissolve(0.8)
    play music t2 fadein 1.0
    show monika 1a zorder 3 at t41
    show sayori 1a zorder 2 at t42
    show yuri 1a zorder 3 at t43
    show natsuki 1a zorder 3 at t44
    with Dissolve(0.4)
    menu:
        "Ainda dá pra ficar quarenta minutos. Com quem?"
        "Sayori, na beira da água":
            $ mexe("sayori", r=5, s=3, a=4)
            scene bg praia with Dissolve(0.5)
            show sayori 1x at t11
            s "Quem chegar por último na pedra é feio!"
            call jogar("atrasados", 0.1)
            scene bg praia with Dissolve(0.8)
            show sayori 1q at t11
            "Ela me dá uma concha quebrada e fala que é pra eu ouvir. Não dá pra ouvir nada. \"Então\", ela diz, \"tá calmo lá dentro\"."
            $ lembra("sayori", u"Uma concha onde não dá pra ouvir nada")
        "Natsuki, e o castelo que não é um castelo":
            $ mexe("natsuki", r=6, s=4)
            scene bg praia with Dissolve(0.5)
            show natsuki 1h at t11
            n "Não é um castelo. É um bolo de três andares. Castelo é coisa de criança."
            "Eu ajudo com o glacê, que é areia molhada. Quando a onda leva o primeiro andar, ela não fica brava."
            n 1j "Bolo é pra acabar mesmo."
            $ lembra("natsuki", u"Um bolo de areia de três andares")
        "Yuri, embaixo do guarda-sol":
            $ mexe("yuri", r=6, s=4)
            scene bg praia with Dissolve(0.5)
            show yuri 1a at t11
            y "Eu trouxe um livro sobre um naufrágio. Eu percebi no trem que talvez não fosse o ideal."
            "Ela lê mesmo assim. Uma criança senta perto pra ouvir. Depois outra. No capítulo da tempestade são seis."
            show yuri 1u at t11
            "Ela só percebe a plateia quando fecha o livro. Fica vermelha até o pescoço, e não foge."
            $ lembra("yuri", u"Seis crianças e um naufrágio")
        "Monika, que está contando as mochilas":
            $ mexe("monika", r=6, s=4)
            scene bg praia with Dissolve(0.5)
            show monika 1a at t11
            m "Cinco mochilas. Cinco toalhas. Nove chinelos."
            mc "Nove."
            m 1n "Nove."
            "A gente procura o décimo por vinte minutos. Está no pé dela. Ela estava com um só, o tempo todo."
            show monika 1k at t11
            "Ela senta na areia de tanto rir. Não levanta mais, e não conta mais nada."
            $ lembra("monika", u"O décimo chinelo")
        "\"Todo mundo na água. Agora.\"":
            $ mexe("sayori", r=1, s=4, a=-4)
            $ mexe("natsuki", r=1, s=3)
            $ mexe("yuri", r=1, s=3, a=-3)
            $ mexe("monika", r=1, s=3)
            $ avisa_rede("praia")
            show sayori 1r zorder 2 at t42
            "Só até o joelho. A Natsuki jura que alguma coisa encostou nela. Era a Sayori."
            "A Monika fica por último na beira, olhando o relógio. Aí ela tira o relógio."
            $ lembra("sayori", u"Até o joelho, todo mundo")
    scene bg trem_tarde with Dissolve(1.0)
    play music t8 fadein 1.0
    "Na volta a cabeça da Natsuki cai no ombro da Yuri. A Yuri está acordada, e não se mexe por sete estações."
    "Eu abro o livro do Taro. Na última página, com caneta nova: \"Atrasado. Desculpa, Shun.\""
    "Eu não sei quem é Shun."
    $ roupa = ""
    scene black with Dissolve(0.8)
    return
