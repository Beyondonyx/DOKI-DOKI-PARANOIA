# escolhas.rpy
# As quatro escolhas grandes do jogo original, agora com as quatro meninas em todas.

# ===== G1 (dia 2): a briga dos poemas. A opcao nova e a Monika. =====================
# escurece em volta dela na hora da resposta, sem apagar a tela
image penumbra = "#1a0818a6"

label ch1_end_monika:
    $ ch1_choice = "monika"
    stop music fadeout 1.0
    mc "Monika. You're the president. You decide."
    show monika 1d zorder 3 at f31
    show yuri zorder 2 at t32
    show natsuki zorder 2 at t33
    m "Me? Really?"
    mc "If I say anything at all, I lose half the club on my second day."
    show natsuki 1g at t33
    show yuri 1g at t32
    m 1c "..."
    m 2i "Okay. You're both right, and you were both rude. Natsuki, simple isn't the opposite of deep, and you know that, so you don't have to yell."
    m "Yuri, \"cute\" was mean. And you know that, too."
    show natsuki 1s at t33
    show yuri 1v at t32
    play music t8 fadein 1.0
    y "...I'm sorry."
    n "Me too. A little."
    show monika 1o at t31
    "It worked. She smiled at everyone. I was the only one close enough to see that her hand was shaking on the back of the chair."
    return

label g1_conta(g):
    if g == "natsuki":
        $ mexe("natsuki", r=7, s=2)
        $ mexe("yuri", r=-3, s=-4, a=5)
        $ lembra("natsuki", T(u"You took her side in the poem fight", u"Você ficou do lado dela na briga dos poemas"))
    elif g == "yuri":
        $ mexe("yuri", r=7, s=2)
        $ mexe("natsuki", r=-3, s=-3, a=5)
        $ lembra("yuri", T(u"You took her side in the poem fight", u"Você ficou do lado dela na briga dos poemas"))
    elif g == "sayori":
        $ mexe("sayori", r=5, s=-3, a=7)
        $ lembra("sayori", T(u"You asked for help and she fixed it", u"Você pediu socorro e ela resolveu"))
    else:
        $ mexe("monika", r=5, s=-3, a=7)
        $ lembra("monika", T(u"You made the president decide", u"Você mandou a presidente decidir"))
    return


# ===== G2 (dia 17): com quem voltar para casa =======================================
label g2_volta:
    show sayori 1a zorder 3 at f43
    s "Não precisa responder, [player]. Hoje vai com quem você quiser!"
    show sayori zorder 2 at t43
    mc "Como assim?"
    show sayori 1q zorder 3 at f43
    s "Ué. A gente faz esse caminho desde sempre. Ele não vai fugir."
    show sayori zorder 2 at t43
    show natsuki 1h at t44
    show yuri 1s at t41
    show monika 1m at t42
    "Ninguém se mexe. A Natsuki confere uma coisa que não existe na mochila. A Yuri lê a capa de um livro que ela já leu. A Monika apaga um quadro limpo."
    menu:
        "Com quem eu vou?"
        "Sayori":
            $ mexe("sayori", r=6, s=3, a=6)
            scene bg residential_day with wipeleft_scene
            show sayori 1y at t11
            s "Você podia ter ido com elas, sabia?"
            mc "Podia."
            s 1d "Eu ia ficar bem."
            "Ela chuta a mesma pedrinha por quatro quarteirões. Quando a pedra cai no bueiro, ela diz \"tchau, amiga\", bem séria."
            s 1q "Mas eu gostei. Tá?"
            $ lembra("sayori", u"A pedrinha de quatro quarteirões")
        "Natsuki":
            $ mexe("natsuki", r=8, s=4)
            $ mexe("sayori", s=-5)
            scene bg residential_day with wipeleft_scene
            show natsuki 1c at t11
            n "Eu ando devagar. Já aviso."
            "Ela não anda devagar. Ela para em toda vitrine, até nas de ferragem."
            mc "Você está enrolando."
            n 1u "Tô. E daí?"
            mc "E daí nada. Olha que martelo bonito."
            show natsuki 1y at t11
            "Ela ri com a testa encostada no vidro."
            $ lembra("natsuki", u"Que martelo bonito")
        "Yuri":
            $ mexe("yuri", r=8, s=4, a=2)
            $ mexe("sayori", s=-5)
            scene bg residential_day with wipeleft_scene
            show yuri 1a at t11
            y "Eu sempre leio andando. Já bati em três postes e num padre."
            mc "Quer que eu guie?"
            y 1u "...Você faria isso?"
            "Ela lê em voz alta. Eu desvio ela dos postes pela manga do casaco. No fim do capítulo a gente já passou duas ruas da casa dela."
            $ lembra("yuri", u"Três postes e um padre")
        "Monika":
            $ mexe("monika", r=8, s=5)
            $ mexe("sayori", s=-5)
            scene bg residential_day with wipeleft_scene
            show monika 1n at t11
            m "Comigo? Sério? Eu ia ficar pra conferir a..."
            mc "Está conferido."
            m 1e "Ninguém nunca me chama. Acho que todo mundo pensa que eu já tenho companhia."
            show monika 1m at t11
            "Ela não fala do festival nenhuma vez. No portão ela percebe isso, e fica olhando pra mim com cara de quem achou dinheiro no bolso."
            $ lembra("monika", u"Todo mundo pensa que ela já tem companhia")
        "\"E se a gente for todo mundo?\"":
            $ mexe("sayori", r=1, s=5, a=-6)
            $ mexe("natsuki", r=1, s=3)
            $ mexe("yuri", r=1, s=3, a=-3)
            $ mexe("monika", r=1, s=3)
            $ avisa_rede("volta")
            scene bg residential_day with wipeleft_scene
            show monika 1k at t41
            show sayori 1r at t42
            show yuri 1d at t43
            show natsuki 1e at t44
            n "A minha casa é pro OUTRO LADO, gente."
            "Ela foi mesmo assim. Demorou uma hora e dez pra andar oito quarteirões."
            $ lembra("sayori", u"Oito quarteirões em uma hora e dez")
    call noite([("yuri", "y6")])
    call fim_dia
    return


# ===== G3 (dia 18): quem voce ajuda no festival ======================================
label g3_festival:
    menu:
        "Está todo mundo olhando pra mim. Com quem eu passo o domingo?"
        "Natsuki, na cozinha":
            $ mexe("natsuki", r=7, s=3)
            $ mexe("yuri", r=-2, s=-3)
            $ mexe("monika", r=-1)
            $ lembra("natsuki", u"Você escolheu ajudar com os bolinhos")
            call ch3_end_natsuki
        "Yuri, nas decorações":
            $ mexe("yuri", r=7, s=3)
            $ mexe("natsuki", r=-2, s=-3)
            $ mexe("monika", r=-1)
            $ lembra("yuri", u"Você escolheu ajudar com as decorações")
            call ch3_end_yuri
        "Monika, nos livretos":
            call g3_monika
        "Sayori, nos cartazes":
            call g3_sayori
    return

label g3_monika:
    $ ch4_scene = "monika"
    $ mexe("monika", r=8, s=4)
    $ mexe("natsuki", r=-2, s=-1)
    $ mexe("yuri", r=-2, s=-2)
    show monika 1n zorder 3 at f32
    m "Eu? Eu estava brincando. Quer dizer, metade."
    show monika zorder 2 at t32
    show natsuki 3e zorder 3 at f31
    n "Você é a que menos precisa de ajuda daqui!"
    show natsuki zorder 2 at t31
    mc "Ela fez quatro páginas de lista e escondeu da gente. Eu acho que é a que mais precisa."
    show natsuki 1k at t31
    show yuri 1e at t33
    "A Natsuki abre a boca e fecha. A Yuri olha pra Monika como se nunca tivesse pensado nisso."
    show monika 1o zorder 3 at f32
    m "São cinco páginas."
    m 1m "Domingo, às duas. Eu levo o grampeador."
    show monika zorder 2 at t32
    $ lembra("monika", u"Você disse em voz alta que ela precisava de ajuda")
    return

label g3_sayori:
    $ ch4_scene = "sayori"
    $ help_sayori = True
    $ mexe("sayori", r=7, s=3, a=6)
    $ mexe("natsuki", r=-2, s=-1)
    $ mexe("yuri", r=-2, s=-2)
    mc "A Sayori. Ela foi embora mais cedo e ninguém perguntou o que ela queria fazer."
    show monika 1d zorder 3 at f32
    m "Ela ficou com os cartazes. Ela disse que dava conta sozinha."
    show monika zorder 2 at t32
    show natsuki 1m zorder 3 at f31
    n "Ela falou isso olhando pro chão."
    show natsuki zorder 2 at t31
    show yuri 1v zorder 3 at f33
    y "Então vá. Nós três nos viramos."
    show yuri zorder 2 at t33
    "Eu mando a mensagem ali mesmo. \"Domingo, na minha casa. Traz canetinha.\""
    "Ela responde em dois segundos com onze carinhas. Eu conto. Onze."
    $ lembra("sayori", u"Domingo, na sua casa. Traz canetinha")
    return


# ===== Domingo (dia 20) com a Monika ================================================
label ch4_exclusive_monika:
    scene bg bedroom with wipeleft_scene
    play music t3 fadein 1.0
    show monika 1a at t11
    m "Trouxe o grampeador, a régua, duas canetas reserva e um lanche, caso você seja o tipo de pessoa que esquece de comer."
    mc "Você veio de uniforme num domingo."
    m 1l "Eu fui à escola de manhã pegar papel. E aí já estava vestida."
    "São cem livretos. Dobrar, alinhar, grampear, empilhar. Ela faz três enquanto eu faço um."
    m 2c "Esse ficou torto."
    mc "Um milímetro."
    m 2h "Torto é torto."
    menu:
        "Ela estende a mão pra refazer."
        "Deixar ela refazer":
            $ mexe("monika", r=1, a=6)
            "Ela tira o grampo com a unha. Refaz. Alinha com a pilha. Refaz o de baixo também, que era dela e estava certo."
        "Entortar mais um de propósito":
            $ mexe("monika", r=5, s=5, a=-5)
            show monika 1d at t11
            m "O que você está fazendo?"
            mc "Edição de colecionador. Só existem dois."
            show monika 1k at t11
            "Ela olha pro livreto. Olha pra mim. Pega o próximo da pilha e grampeia de cabeça pra baixo."
            m "Três."
            $ lembra("monika", u"Edição de colecionador, três exemplares")
        "\"Quem vai reparar?\"":
            $ mexe("monika", r=2, s=1)
            m 1o "Eu vou."
            "Ela diz isso sem drama nenhum, como quem diz as horas."
    "Lá pelo livreto sessenta ela larga o grampeador e flexiona os dedos."
    m 1m "Pausa. Debate rápido, valendo quem termina a pilha?"
    call jogar("debate", 0.2)
    $ mexe("monika", r=2 + nota // 25)
    scene bg bedroom with Dissolve(0.8)
    play music t8 fadein 1.0
    show monika 1e at t11
    if nota > 50:
        m "Tá. Eu termino. Mas eu vou reclamar."
    else:
        m "Ganhei. Dobra."
    m 1a "Sabe, quando eu comecei o clube eu achei que ia ficar falando sozinha numa sala. Eu tinha um discurso pronto pra isso."
    mc "Pra falar sozinha?"
    m 1m "Era um bom discurso."
    "O último livreto cai na pilha. São quase seis horas. Ela não levanta."
    menu:
        "O silêncio fica diferente."
        "\"Fica mais um pouco.\"":
            $ mexe("monika", r=6, s=3)
            show monika 1n at t11
            m "..."
            m 1e "Eu ia dizer que preciso conferir uma coisa. Mas eu não preciso conferir nada."
            "O ombro dela encosta no meu. Nenhum dos dois comenta."
            $ lembra("monika", u"Ela não precisava conferir nada")
        "\"Eu te levo até a esquina.\"":
            $ mexe("monika", r=3, s=2)
            m 1j "Cavalheiro. Anotado na ata."
            $ lembra("monika", u"Anotado na ata")
    scene bg residential_day with wipeleft_scene
    show monika 1a at t22
    show sayori 1ba at t21
    s "Oi, gente!"
    show monika 1d at t22
    m "Sayori? Você não disse que ia descansar?"
    show sayori 1bq at t21
    s "Descansei! Agora eu tô passeando!"
    show monika 1i at t22
    "A Monika demora um segundo a mais do que o normal pra sorrir de volta."
    m 1a "Então até amanhã, vocês dois. Sete e meia. Eu vou estar lá às seis."
    show monika at lhide
    hide monika
    return


# ===== Domingo (dia 20) com a Sayori ================================================
label ch4_domingo_sayori:
    stop music fadeout 2.0
    scene bg residential_day with dissolve_scene_full
    play music t2 fadein 1.0
    "Domingo. Ela chega quarenta minutos depois do combinado, abraçada num rolo de cartolina maior que ela."
    show sayori 1bx at t11
    s "Desculpa! A cartolina venta!"
    scene bg bedroom with wipeleft_scene
    show sayori 1ba at t11
    "A gente forra o chão com jornal. Ela deita de barriga e desenha. Eu preencho as letras. Todo cartaz ganha uma nuvem no canto, e toda nuvem ganha uma cara."
    mc "Essa está brava."
    s 1by "Ela tá com fome."
    menu:
        "Ela mesma ainda não tocou no lanche."
        "\"E você, está com fome?\"":
            $ mexe("sayori", r=1, s=2)
            s 1bd "Eu? Não, eu comi antes de vir."
            "O estômago dela responde outra coisa. Ela ri alto demais."
        "Dividir o meu sem dizer nada":
            $ mexe("sayori", r=3, s=3)
            "Eu ponho metade do meu do lado da canetinha azul. Ela come sem perceber que está comendo."
        "\"Desenha mais rápido, boba.\"":
            $ mexe("sayori", r=1, s=-1)
            s 1bl "Sim, chefe!"
    s 1ba "Vamos ver uma de verdade? Só cinco minutos! Pra referência!"
    call jogar("nuvens", 0.35)
    $ mexe("sayori", r=2 + nota // 30, s=2, a=3)
    scene bg bedroom with Dissolve(0.8)
    play music t10 fadein 2.0
    show sayori 1bk at t11
    "Quando a gente volta, ela fica parada na frente dos cartazes prontos."
    s "Ficaram bonitos, né."
    s 1bd "Engraçado. Eu fico esperando a hora que a parte boa chega. Aí eu percebo que era isso. Que eu já tô nela."
    mc "E isso é ruim?"
    s 1bt "É que não encosta. Fica tudo do outro lado de um vidro. Você, o festival, a cartolina."
    "Ela diz isso com a voz de quem comenta o tempo. A canetinha está sem tampa na mão dela, manchando a palma."
    s 1bu "Eu gosto de você. De um jeito que me dá medo. Pronto, falei. Era pra ser uma coisa boa de falar."
    mc "Sayori..."
    show penumbra as black zorder 4 with dissolve_cg
    menu:
        mc "Sayori..."
        "Eu te amo.":
            $ sayori_confess = True
            $ mexe("sayori", r=10, a=8, grave=False)
            hide black with dissolve_cg
            call ch4_end_yes
        "Você sempre vai ser a minha melhor amiga.":
            $ sayori_confess = False
            $ mexe("sayori", r=2, s=-5)
            hide black with dissolve_cg
            call ch4_end_no
    return


# ===== G4 (noite do dia 20): a ultima hora antes do festival =========================
label g4_noite:
    window hide(None)
    scene black with dissolve_scene_full
    $ renpy.pause(0.8)
    $ cel_hora = u"19:02"
    play sound "mod_assets/s/recebe.ogg"
    window auto
    "Sete da noite. O grupo do clube apita."
    "{i}Monika: emergência. sobraram onze cartazes. quem consegue vir pra escola?{/i}"
    "{i}Sayori: EU{/i}"
    "{i}Natsuki: se tiver comida{/i}"
    "{i}Yuri: Estou a caminho.{/i}"
    scene bg corridor with dissolve_scene_half
    play music t3 fadein 1.0
    show monika 1l at t41
    show sayori 4x at t42
    show yuri 1b at t43
    show natsuki 4c at t44
    with Dissolve(0.6)
    "Onze cartazes viraram duas horas. A Sayori cola torto, eu endireito. A Yuri segura a fita com os dentes. A Natsuki dá ordens em cima de uma cadeira."
    "A Monika paga takoyaki pra todo mundo na barraquinha da esquina. Sentados na calçada, a gente parece um clube que existe há dez anos."
    show sayori 4s at t42
    s "Esse aqui tá pelando! Esse também! TODOS estão pelando!"
    show natsuki 4y at t44
    n "Então PARA DE COMER!"
    show monika 1e at t41
    m "Tá. Todo mundo pra casa. Amanhã é o dia."
    show natsuki 1h at t44
    show yuri 1s at t43
    show sayori 4a at t42
    menu:
        "Os últimos minutos do dia. Quem eu acompanho?"
        "Sayori":
            $ mexe("sayori", r=6, s=3, a=6)
            scene bg house with wipeleft_scene
            show sayori 1d at t11
            s "Hoje foi muito bom."
            mc "Amanhã vai ser melhor."
            s 1a "..."
            s 1q "Boa noite, [player]."
            "Ela acena da porta. A luz do quarto dela acende. Da minha janela dá pra ver."
            $ lembra("sayori", u"A última hora antes do festival")
        "Natsuki":
            $ mexe("natsuki", r=8, s=4)
            $ mexe("sayori", s=-4)
            scene bg residential_day with wipeleft_scene
            show natsuki 1c at t11
            n "Pode ir até o portão hoje. Só hoje."
            "É a primeira vez que ela não para uma esquina antes. A casa está escura. Ela confere isso antes de sorrir."
            show natsuki 1j at t11
            n "Não se atrasa amanhã. Eu fiz um diferente pra você. Não é maior. É só diferente."
            $ lembra("natsuki", u"A última hora antes do festival")
        "Yuri":
            $ mexe("yuri", r=8, s=4)
            $ mexe("sayori", s=-4)
            scene bg residential_day with wipeleft_scene
            show yuri 1a at t11
            y "Amanhã eu vou ler em voz alta na frente de desconhecidos. Eu ensaiei a parte de respirar."
            mc "E como é?"
            y 1u "Entra. Sai. A parte difícil é lembrar das duas."
            "Na porta ela me devolve a minha manga, que estava segurando desde a escola. Ela pede desculpa pra manga."
            $ lembra("yuri", u"A última hora antes do festival")
        "Monika":
            $ mexe("monika", r=8, s=4)
            $ mexe("sayori", s=-4)
            scene bg residential_day with wipeleft_scene
            show monika 1e at t11
            m "Eu fico repassando a lista na cabeça e não falta nada. Isso nunca aconteceu."
            mc "Assusta?"
            m 1l "Muito."
            "Ela anda na beirada da calçada, com os braços abertos, igual criança. Quando vê que eu vi, ela não para."
            $ lembra("monika", u"A última hora antes do festival")
    window hide(None)
    scene bg bedroom with Dissolve(1.0)
    stop music fadeout 3.0
    window auto
    if len(conversas["sayori"]) > 3:
        "Antes de dormir eu procuro a nuvem do dia na conversa da Sayori."
        "Hoje não veio."
        "Já escureceu. Deve ser por isso."
    "Eu deito com o celular na mão, no meio de uma resposta."
    window hide(None)
    scene black with Dissolve(1.5)
    $ virar_dia()
    $ renpy.pause(1.0)
    return
