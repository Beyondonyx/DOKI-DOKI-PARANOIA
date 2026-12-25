# dias.rpy
# A semana nova (dias 3 a 16), o sabado antes do festival (19) e o tempo livre.

# O cartao de abertura do dia fica em visual.rpy (CartaoDia).
label abre_dia(fundo="bg residential_day"):
    window hide(None)
    $ quick_menu = False
    $ casual = (dia + 1) % 7 in (0, 6)
    $ roupa = ""
    stop music fadeout 0.9
    scene black with Dissolve(1.0)
    # a musica dos poemas do jogo original: as chibis pulam no ritmo dela
    play music t4
    $ CartaoDia.vivos = None
    show screen cartao_dia(nome_dia(dia), (tu(u"%d days until the festival") % (ULTIMO_DIA - dia)) if dia >= 15 else (tu(u"day %d") % dia))
    with Dissolve(0.5)
    $ renpy.pause(4.7)
    stop music fadeout 1.6
    hide screen cartao_dia
    with Dissolve(0.8)
    if flagra is not None:
        call cobra_flagra
    $ cel_hora = u"15:40"
    $ quick_menu = True
    $ config.scene()
    $ config.show(tuple(fundo.split()))
    with Dissolve(0.8)
    window auto
    return

# Noite no quarto: uma ou mais conversas em sequencia.
label noite(lista):
    stop music fadeout 2.0
    window hide(None)
    scene bg bedroom with Dissolve(0.8)
    play music t8 fadein 2.0
    if dia in CHEGADA and chegou != dia:
        $ chegou = dia
        $ _cheg = CHEGADA[dia]
        window auto
        "[_cheg]"
        window hide(None)
    $ _qm_antes = quick_menu
    $ quick_menu = False
    python:
        for _q, _c in lista:
            conversar(_q, _c)
            renpy.pause(0.6)
    $ quick_menu = True
    window auto
    return

label fim_dia:
    window hide(None)
    $ virar_dia()
    $ casual = False
    scene black with Dissolve(0.8)
    return


# =============================================================================
# Tempo livre: voce escolhe com quem
# =============================================================================
label tempo_livre:
    window auto
    call antes_da_tarde
    if not casual:
        scene bg club_day with Dissolve(0.5)
    # Cada uma aparece com uma situacao do dia. O menu e a resposta a isso.
    $ _of = oferta()
    if casual:
        "Tem mensagem nova. Mais de uma."
        python:
            _zaps = [(NOMES[g], ZAP.get((g, cap_de(g)))) for g in _of]
            _zaps = [z for z in _zaps if z[1]]
        $ _iz = 0
        while _iz < len(_zaps):
            $ _zn = _zaps[_iz][0]
            $ _zt = _zaps[_iz][1]
            "{i}[_zn]: [_zt]{/i}"
            $ _iz += 1
        $ _convite = tr(u"Dá pra ir em um lugar só.")
    else:
        $ _iz = 0
        while _iz < len(_of):
            $ _g = _of[_iz]
            if _g == "monika" and cap_de(_g) == 5:
                hide monika
            else:
                $ config.show((_g, "1a"), at_list=[t11])
                with Dissolve(0.3)
            call expression ("gancho_" + _g + "_" + str(cap_de(_g)))
            $ config.hide(_g)
            with Dissolve(0.25)
            $ _iz += 1
        $ _convite = tr(u"Não dá pra estar em todo lugar.")
    $ _o1 = OPCAO[("sayori", cap_de("sayori"))]
    $ _o2 = OPCAO[("natsuki", cap_de("natsuki"))]
    $ _o3 = OPCAO[("yuri", cap_de("yuri"))]
    $ _o4 = OPCAO[("monika", cap_de("monika"))]
    menu:
        "[_convite]"
        "[_o1]" if "sayori" in _of:
            call livre_com("sayori")
        "[_o2]" if "natsuki" in _of:
            call livre_com("natsuki")
        "[_o3]" if "yuri" in _of:
            call livre_com("yuri")
        "[_o4]" if "monika" in _of:
            call livre_com("monika")
        "Hoje eu vou direto pra casa":
            if casual:
                "Eu respondo todo mundo com uma figurinha e fico em casa. Durmo no sofá, acordo, durmo de novo."
            else:
                "Eu aceno da porta. Ninguém reclama, mas alguém guarda alguma coisa de volta na mochila, devagar."
                "No caminho eu compro um suco e fico no banco da praça até ele acabar. É bom também, de vez em quando."
    return

label livre_com(g):
    $ _n = livres[g]
    $ livres[g] += 1
    $ _cap = proximo_cap(g) if _n >= 2 else 0
    $ _com = g
    $ _casual_antes = casual
    $ _rua = (g, _cap) in PUBLICO
    if _rua and len(perto_demais()) >= 2 and not flagrado:
        $ _onde = PUBLICO[(g, _cap)]
        $ _nome = NOMES[g]
        menu:
            "A [_nome] quer [_onde]. Lá passa todo mundo."
            "Ir com ela":
                pass
            "\"Hoje não. Vamos ficar por aqui.\"":
                $ _cap = 0
                $ _rua = False
                $ mexe(g, r=-1)
    if _cap:
        # A historia dela continua (capitulos.rpy)
        $ feitos[g].append(_cap)
        call expression ("combina_" + g + "_" + str(_cap))
        call expression ("cap_" + g + "_" + str(_cap))
        call expression ("mais_" + g + "_" + str(_cap))
    else:
        # As duas primeiras tardes, e as curtas depois que a historia acaba
        $ _v = _n if _n < 2 else 2 + (_n - 2 - len(feitos[g])) % 3
        if _n < 2:
            call expression ("antes_" + g + "_" + str(_n + 1))
        call expression ("livre_" + g) pass (_v)
        # os dois minijogos dela se alternam
        $ _jogo = MINIJOGOS[g][_v % 2][0]
        call jogar(_jogo, dif(g))
        $ mexe(g, r=2 + nota // 25, s=2 if nota >= 35 else 1, a=4 if g in ("sayori", "monika") else 3)
        call expression ("depois_" + g) pass (_v, nota)
        if _n < 2:
            call expression ("mais_" + g + "_" + str(_n + 1))
    $ casual = _casual_antes
    $ roupa = ""
    if _rua:
        $ saidas.append((dia, g))
        if testemunha is not None and testemunha != g:
            call visto
    $ testemunha = None
    window hide(None)
    scene black with Dissolve(0.8)
    return

# ----- Sayori
label livre_sayori(vez):
    if vez % 2 == 0:
        scene bg parque_tarde with Dissolve(0.8)
        play music t2 fadein 1.0
        if vez == 0:
            show sayori 1x at t11
            s "Aqui! Deita aqui, a grama tá seca!"
            mc "Você me trouxe pra deitar no chão?"
            s 1r "Pra trabalhar. A gente é observador oficial de nuvem."
            show sayori 1a at t11
            "Ela deita sem olhar se tem formiga. Tinha."
        elif vez == 2:
            show sayori 1q at t11
            s "Hoje eu trouxe biscoito. Eram dez."
            mc "Tem três."
            s 1y "O caminho era comprido."
        else:
            show sayori 1d at t11
            s "Você não enjoa de vir aqui comigo?"
            mc "Você enjoa?"
            s 1a "Não. É o melhor pedaço do dia."
    else:
        scene bg residential_day with Dissolve(0.8)
        play music t3 fadein 1.0
        if vez == 1:
            show sayori 4m at t11
            s "A gente tem oito minutos!"
            mc "Pra quê?"
            s 4p "A padaria fecha! A última fornada! CORRE!"
        else:
            show sayori 4x at t11
            s "Aposta corrida até a esquina!"
            mc "Você sempre cai."
            s 4r "Eu sempre {i}quase{/i} caio. É diferente."
    return

label depois_sayori(vez, v):
    if vez % 2 == 0:
        scene bg parque_tarde with Dissolve(0.8)
        if vez == 0:
            show sayori 1a at t11
            s "Sabe o que eu gosto em nuvem? Ela não precisa ser nada. Todo mundo inventa um negócio e ela deixa."
            "Eu respondo que ela pensa demais em vapor de água. Ela ri e me joga grama."
            $ lembra("sayori", u"Observadores oficiais de nuvem")
        elif vez == 2:
            show sayori 1k at t11
            s "Quando a gente tinha nove anos você disse que ia construir uma escada até lá em cima."
            mc "Eu disse?"
            s 1d "Disse. Eu esperei uns dois meses."
            s 1y "Brincadeira! Um mês e meio."
            $ lembra("sayori", u"A escada até as nuvens que você prometeu")
        else:
            show sayori 1a at t11
            "A gente fica até o sol sumir. Nenhum dos dois fala que está na hora."
    else:
        scene bg residential_day with Dissolve(0.8)
        if v >= 60:
            show sayori 4r at t11
            s "CONSEGUIMOS! A gente é muito atleta!"
        else:
            show sayori 4p at t11
            s "Haa... haa... a padaria... a gente perdeu a padaria..."
            mc "Você parou pra fazer carinho num gato."
            s 4y "Ele me chamou."
        $ lembra("sayori", u"Corrida até a esquina")
    return

# ----- Natsuki
label livre_natsuki(vez):
    if vez % 2 == 0:
        scene bg kitchen with Dissolve(0.8)
        play music t6 fadein 1.0
        if vez == 0:
            show natsuki 4c at t11
            n "Lava a mão."
            mc "Eu lavei."
            n 4e "Lava de novo. Eu vi você encostar no cachorro da esquina."
            "A Natsuki na cozinha é outra pessoa. Ela não pede licença pra nada e não derruba uma gota."
        elif vez == 2:
            show natsuki 4d at t11
            n "Hoje você faz e eu mando."
            mc "É o que a gente fez da outra vez."
            n 4y "Então você já tá treinado."
        else:
            show natsuki 1a at t11
            n "Trouxe avental pra você. Tava em promoção, não fica se achando."
            "É rosa. Tem o meu nome bordado, meio torto. Promoção."
    else:
        scene bg club_day with Dissolve(0.8)
        play music t3 fadein 1.0
        if vez == 1:
            show natsuki 4e at t11
            n "Quem foi o monstro que misturou a coleção com os livros de química?"
            mc "Estava assim quando eu cheguei."
            n 4g "Me ajuda a arrumar antes que alguém ache que aqui é depósito."
        else:
            show natsuki 1c at t11
            n "Chegaram mais vinte. Eu troquei com um garoto do segundo ano."
            mc "Trocou pelo quê?"
            n 1y "Pela dignidade dele."
    return

label depois_natsuki(vez, v):
    if vez % 2 == 0:
        scene bg kitchen with Dissolve(0.8)
        if v >= 60:
            show natsuki 1j at t11
            n "Tá. Ficou bom. Não repete isso pra ninguém."
        else:
            show natsuki 1m at t11
            n "Isso aqui é um bolinho ou uma pedra?"
            mc "Uma pedra com cobertura."
            show natsuki 1y at t11
            "Ela morde mesmo assim. E ri de boca cheia."
        if vez == 0:
            show natsuki 1k at t11
            n "Em casa eu não posso fazer barulho de noite. Batedeira faz barulho."
            "Ela diz isso enxugando a tigela que já estava seca."
            menu:
                "Perguntar por quê":
                    $ mexe("natsuki", a=5)
                    show natsuki 1g at t11
                    n "Porque sim. Passa o pano."
                "\"A batedeira daqui é surda.\"":
                    $ mexe("natsuki", r=3, s=3)
                    show natsuki 1y at t11
                    n "Que frase idiota."
                    n 1j "...Quinta eu posso vir de novo?"
            $ lembra("natsuki", u"A primeira fornada")
        elif vez == 2:
            $ lembra("natsuki", u"Você cozinhou, ela mandou")
        else:
            $ lembra("natsuki", u"O avental com o seu nome")
    else:
        scene bg club_day with Dissolve(0.8)
        show natsuki 1c at t11
        if vez == 1:
            n "Sabe por que eu guardo aqui e não em casa?"
            n 1k "Aqui ninguém joga fora."
            "Eu não acho uma resposta à altura. Eu alinho a última lombada. Ela repara."
            $ lembra("natsuki", u"Descobriu por que os mangás moram no clube")
        else:
            n "Pronto. Agora tá em ordem. Se alguém mexer eu vou saber."
            $ lembra("natsuki", u"Estante arrumada")
    return

# ----- Yuri
label livre_yuri(vez):
    scene bg club_day with Dissolve(0.8)
    play music t6 fadein 1.0
    if vez % 2 == 0:
        if vez == 0:
            show yuri 1f at t11
            y "Eu costumo praticar quando a sala esvazia. É mais fácil errar sem plateia."
            mc "Eu posso sair."
            show yuri 2b at t11
            y "Não. Plateia é cinco pessoas. Você é só você."
        elif vez == 2:
            show yuri 1a at t11
            y "Trouxe o papel bom hoje."
            mc "Tem papel ruim?"
            y 1d "O que você usou da última vez."
        else:
            show yuri 1u at t11
            y "Eu pensei em você escolhendo o pincel. No bom sentido. Pinceis têm um bom sentido."
    else:
        if vez == 1:
            show yuri 1b at t11
            y "Quatro minutos. Nem três, nem cinco."
            mc "Você cronometra?"
            y 1c "Eu conto a música que estiver na minha cabeça."
        else:
            show yuri 1a at t11
            y "Hoje você serve e eu julgo."
            mc "Muito?"
            y 1d "Em silêncio. É pior."
    return

label depois_yuri(vez, v):
    scene bg club_day with Dissolve(0.8)
    if vez % 2 == 0:
        if v >= 60:
            show yuri 1c at t11
            y "O seu traço tem calma. Eu não esperava. Desculpe, isso saiu errado."
            y 1d "Eu esperava só um pouco."
        else:
            show yuri 1q at t11
            y "É... expressivo."
            mc "Está horrível."
            y 1d "Está horrível de um jeito que eu gostaria de guardar."
        if vez == 0:
            show yuri 1e at t11
            "Ela puxa a manga até cobrir metade da mão antes de guardar o pincel. Está fazendo calor."
            "Eu penso em comentar. Ela já está falando de papel."
            $ lembra("yuri", u"Plateia é cinco pessoas. Você é só você")
        elif vez == 2:
            $ lembra("yuri", u"Ela guardou o seu kanji horrível")
        else:
            $ lembra("yuri", u"Ela escolheu um pincel pensando em você")
    else:
        if v >= 60:
            show yuri 1b at t11
            y "Perfeito. Eu não teria mudado nada."
        else:
            show yuri 1n at t11
            y "Isto está... quente. Está definitivamente quente."
        if vez == 1:
            show yuri 1a at t11
            y "Eu bebia chá sozinha no almoço. Não é triste, eu gostava."
            y 1s "Mas a xícara de alguém do outro lado da mesa muda a altura do silêncio."
            $ lembra("yuri", u"A segunda xícara")
        else:
            $ lembra("yuri", u"Você serviu e ela julgou em silêncio")
    return

# ----- Monika
label livre_monika(vez):
    if vez % 2 == 0:
        scene bg class_day with Dissolve(0.8)
        play music t3 fadein 1.0
        if vez == 0:
            show monika 1b at t11
            m "O professor me empresta a chave da sala de música até as cinco. Senta aí. Não, do outro lado."
            mc "Eu não sei tocar."
            m 1k "Eu também não sabia, há um ano. Mão direita sua, esquerda minha."
        elif vez == 2:
            show monika 1a at t11
            m "Eu escrevi a sua parte mais fácil."
            mc "Isso é gentil ou é ofensa?"
            m 1k "É realista."
        else:
            show monika 1m at t11
            m "Hoje eu não quero ensaiar. Quero só tocar. Dá pra fazer isso?"
    else:
        scene bg club_day with Dissolve(0.8)
        play music t3 fadein 1.0
        if vez == 1:
            show monika 2b at t11
            m "Eu larguei o clube de debate pra abrir este. Sinto falta de discutir."
            mc "Com quem você discute agora?"
            m 2k "Com você. Começa."
        else:
            show monika 2a at t11
            m "Revanche. Você passou a semana inteira achando que ganhou aquela."
    return

label depois_monika(vez, v):
    if vez % 2 == 0:
        scene bg class_day with Dissolve(0.8)
        if v >= 60:
            show monika 1b at t11
            m "Você viu? No meio a gente parou de contar!"
        else:
            show monika 1l at t11
            m "O meu professor ia chorar. De verdade, ele chora."
        if vez == 0:
            show monika 1e at t11
            m "Sabe o que é estranho? Quando eu toco bem as pessoas dizem \"claro\". Quando eu erro elas se assustam."
            menu:
                "\"É que você é boa em tudo.\"":
                    $ mexe("monika", r=1, a=6)
                    show monika 1j at t11
                    m "É o que dizem."
                "\"Então erra mais na minha frente.\"":
                    $ mexe("monika", r=4, s=3)
                    show monika 1m at t11
                    m "...Tá. Combinado."
            $ lembra("monika", u"Mão direita sua, esquerda dela")
        elif vez == 2:
            $ lembra("monika", u"A parte fácil que ela escreveu pra você")
        else:
            $ lembra("monika", u"Tocaram sem ensaiar")
    else:
        scene bg club_day with Dissolve(0.8)
        if v > 50:
            show monika 2l at t11
            m "Eu deixei você ganhar."
            mc "Deixou?"
            m 2h "Não."
        else:
            show monika 2k at t11
            m "Você argumenta igual a Sayori estaciona a bicicleta."
        $ lembra("monika", u"Debate na sala vazia" if vez == 1 else u"A revanche do debate")
    return


# =============================================================================
# Os dias
# =============================================================================
label semana_nova:
    $ tem_celular = True

    # ----- Dias 3 a 6: em ingles (english_days.rpy)
    if dev_pula > 6:
        $ dia = dev_pula
        $ dev_pula = 0
        jump expression "dev_d%d" % dia
    call dias_em_ingles

    # ----- Dia 7, segunda: corrida de manha e E3, o guarda-chuva
label dev_d7:
    call abre_dia("bg residential_day")
    play music t3 fadein 1.0
    show sayori 4p at t11
    s "ESPERA! ESPERA ESPERA ESPERA!"
    mc "Sayori, a gente entra em seis minutos."
    s 4m "Então por que você tá parado?!"
    call jogar("atrasados", 0.0)
    $ mexe("sayori", r=nota // 34, a=2)
    scene bg corridor with Dissolve(0.8)
    if nota >= 60:
        "A gente entrou junto com o sinal. Ela levantou os braços como quem ganha uma maratona."
    else:
        "O professor nem levantou os olhos. \"Os dois. De novo.\""
    $ lembra("sayori", u"Seis minutos até o sinal")
    scene bg club_day with Dissolve(0.8)
    "De tarde o céu desabou de uma vez."
    call clube_7
    show monika 1l at t41
    show sayori 1l at t42
    show yuri 1q at t43
    show natsuki 1m at t44
    with Dissolve(0.4)
    m "Alguém trouxe guarda-chuva?"
    "Silêncio. Eu tiro o meu da mochila. É pequeno. Cabem duas pessoas, se elas se gostarem um pouco."
    menu:
        "Quem vai embora comigo?"
        "Sayori":
            $ mexe("sayori", r=5, s=1, a=4)
            $ mexe("natsuki", r=-1)
            $ mexe("yuri", r=-1)
            scene bg residential_day with Dissolve(0.8)
            show sayori 1y at t11
            "Ela fica com metade do ombro na chuva e jura que não. Quando eu mudo o guarda-chuva pro lado dela, ela empurra de volta."
            $ lembra("sayori", u"Metade do ombro na chuva")
        "Natsuki":
            $ mexe("natsuki", r=6, s=2)
            $ mexe("sayori", s=-3)
            scene bg residential_day with Dissolve(0.8)
            show natsuki 1h at t11
            n "Segura mais baixo. Eu não tenho dois metros."
            "Na esquina dela ela para. Diz que daqui vai sozinha, e corre. A rua dela é a próxima, não essa."
            $ lembra("natsuki", u"Parou uma esquina antes")
        "Yuri":
            $ mexe("yuri", r=6, s=2)
            $ mexe("sayori", s=-3)
            scene bg residential_day with Dissolve(0.8)
            show yuri 1s at t11
            y "Eu gosto do barulho. É como se o mundo inteiro estivesse lendo em voz baixa."
            $ lembra("yuri", u"O barulho da chuva no guarda-chuva")
        "Monika":
            $ mexe("monika", r=6, s=2)
            $ mexe("sayori", s=-3)
            scene bg residential_day with Dissolve(0.8)
            show monika 1m at t11
            m "O meu laço vai desmontar."
            mc "E daí?"
            show monika 1k at t11
            "Ela solta o cabelo no meio da rua. Fica cinco segundos sem ser presidente de nada."
            $ lembra("monika", u"Soltou o cabelo na chuva")
        "Emprestar o guarda-chuva e correr":
            $ mexe("sayori", s=2)
            $ mexe("natsuki", s=2, r=1)
            $ mexe("yuri", s=2, r=1)
            $ mexe("monika", s=2, r=1)
            show natsuki 1b at t44
            n "Ei! Seu idiota! Você vai ficar doente!"
            "Elas foram as quatro, apertadas embaixo de um guarda-chuva pra duas. Eu ouvi as risadas até a esquina."
            $ avisa_rede("chuva")
    call noite([("monika", "m2"), ("grupo", "grupo2")])
    call fim_dia

    # ----- Dia 8, terca: debate ou estante
label dev_d8:
    call abre_dia("bg residential_day")
    call manha_8
    scene bg club_day with Dissolve(0.8)
    call pesa_hoje
    scene bg club_day with Dissolve(0.5)
    play music t3 fadein 1.0
    show monika 2a at t21
    show natsuki 4e at t22
    with Dissolve(0.4)
    m "[player], finge que você é o vice-diretor. Sem pena. É rapidinho."
    n "Ele vai me ajudar com a estante. Caiu metade, com os livros da caixa junto."
    show monika 2k at t21
    m "Coincidência ela cair bem agora."
    show natsuki 4f at t22
    n "O que você tá insinuando?"
    menu:
        "As duas me olham. Escolhe direito."
        "Debater com a Monika":
            $ mexe("monika", r=5)
            $ mexe("natsuki", r=-2, s=-1)
            call ponte_debate_8
            call jogar("debate", 0.0)
            $ mexe("monika", r=nota // 30)
            scene bg club_day with Dissolve(0.8)
            show monika 2l at t11
            m "De novo. Só mais uma. Não olha assim, eu sei que horas são."
            $ lembra("monika", u"Só mais uma rodada")
        "Arrumar com a Natsuki":
            $ mexe("natsuki", r=5, s=1)
            $ mexe("monika", r=-2)
            call ponte_estante_8
            call jogar("estante", 0.0)
            $ mexe("natsuki", r=nota // 30)
            scene bg club_day with Dissolve(0.8)
            show natsuki 1h at t11
            n "Tá bom, talvez eu tenha encostado na prateleira. Sem querer."
            $ lembra("natsuki", u"Derrubou a estante sem querer")
        "\"Debatam vocês duas. Eu sou o juiz.\"":
            $ mexe("natsuki", r=1, s=3)
            $ mexe("monika", r=1, s=3)
            show natsuki 4y at t22
            n "Tema: mangá é literatura. Pode chorar, presidente."
            show monika 2b at t21
            "Durou quarenta minutos. A Monika perdeu. Ela saiu com dois volumes emprestados e uma cara ótima."
            $ avisa_rede("mon_nat")
    call noite([("sayori", "s3")])
    call fim_dia

    # ----- Dia 9, quarta
label dev_d9:
    call abre_dia("bg residential_day")
    call manha_9
    "A semana entrou no eixo. Chá às três e meia. Briga às quatro. Paz às quatro e dez."
    call tempo_livre
    call noite([("grupo", "grupo3"), ("yuri", "y3")])
    call fim_dia

    # ----- Dia 10, quinta: E6, o poema elogiado
label dev_d10:
    call abre_dia("bg residential_day")
    call manha_10
    scene bg club_day with Dissolve(0.8)
    play music t5 fadein 1.0
    show monika 1b at t41
    show sayori 4a at t42
    show yuri 1h at t43
    show natsuki 4g at t44
    with Dissolve(0.4)
    m "Exercício novo! Eu misturei os poemas, sem nome. O [player] lê os quatro e diz qual ficou com ele."
    "Eu reconheço todas as letras. Elas sabem que eu reconheço."
    menu:
        "Qual ficou comigo?"
        "O da letra redonda, sobre um pote cheio de sol":
            $ mexe("sayori", r=5, s=1, a=2)
            $ mexe("yuri", s=-2)
            show sayori 4s at t42
            s "Quem será que escreveu esse hein? Que pessoa talentosa!"
            $ lembra("sayori", u"O pote cheio de sol")
        "O curto, sobre uma porta que bate":
            $ mexe("natsuki", r=6, s=2)
            $ mexe("yuri", s=-1)
            show natsuki 1n at t44
            n "Quatro linhas. Vai ver a pessoa não tinha tempo."
            $ lembra("natsuki", u"O poema de quatro linhas")
        "O da caneta tinteiro, sobre uma casa":
            $ mexe("yuri", r=6, s=3)
            $ mexe("natsuki", r=-1)
            show yuri 1u at t43
            "Ela não diz nada. Ela alinha a xícara com a borda da mesa três vezes."
            $ lembra("yuri", u"O poema da casa")
        "O que tinha uma palavra riscada com raiva":
            $ mexe("monika", r=6, s=3, a=-3)
            $ mexe("sayori", s=-1)
            show monika 1d at t41
            m "Mas esse tem um erro."
            mc "É por isso."
            $ lembra("monika", u"A palavra riscada")
    call tempo_livre
    call noite([("natsuki", "n3"), ("sayori", "s4")])
    call fim_dia

    # ----- Dia 11, sexta: cha ou fornada, versao dificil
label dev_d11:
    call abre_dia("bg residential_day")
    call manha_11
    scene bg club_day with Dissolve(0.8)
    call pesa_hoje
    scene bg club_day with Dissolve(0.5)
    play music t6 fadein 1.0
    show yuri 1t at t11
    y "Hoje a minha mão não está boa pra caligrafia. Você... se importa de só tomar chá?"
    if san["yuri"] < 45:
        "A xícara bate de leve no pires quando ela levanta. Ela põe a outra mão em cima da primeira."
    menu:
        "Eu tinha dito à Natsuki que passava lá."
        "Ficar para o chá":
            $ mexe("yuri", r=5, s=5, a=4)
            $ mexe("natsuki", r=-2, s=-2)
            call ponte_cha_11
            call jogar("cha", 0.4)
            $ mexe("yuri", s=nota // 25)
            scene bg club_day with Dissolve(0.8)
            show yuri 1c at t11
            y "Obrigada por não perguntar da mão."
            $ lembra("yuri", u"Obrigada por não perguntar da mão")
        "Cumprir o que disse à Natsuki":
            $ mexe("natsuki", r=5, s=3)
            $ mexe("yuri", s=-4)
            show yuri 1i at t11
            y "Então vá. Promessa é promessa."
            call ponte_bolo_11
            call jogar("confeitaria", 0.3)
            $ mexe("natsuki", r=nota // 30)
            $ lembra("natsuki", u"Você cumpriu o combinado")
        "Chamar a Natsuki pra cá":
            $ mexe("yuri", r=1, s=6, a=-4)
            $ mexe("natsuki", r=1, s=3)
            scene bg club_day with Dissolve(0.8)
            show yuri 1b at t21
            show natsuki 1c at t22
            n "Eu trouxe o que sobrou. Tá meio amassado."
            show yuri 1d at t21
            "Três xícaras. A Natsuki pôs açúcar demais, e a Yuri fingiu que não viu por pura amizade."
            $ avisa_rede("nat_yuri")
    call noite([("monika", "m3"), ("natsuki", "n4")])
    call fim_dia

    # ----- Dia 12, sabado: E4, dois ingressos
label dev_d12:
    call abre_dia("bg residential_day")
    play music t2 fadein 1.0
    call praia_clube
    scene bg centro_tarde with Dissolve(0.8)
    play music t2 fadein 1.0
    "De volta na cidade, com areia no sapato, eu ganhei dois ingressos de cinema num sorteio do mercado. Dois. Eu conheço quatro pessoas que vão me perguntar."
    menu:
        "Quem eu chamo?"
        "Sayori: comédia":
            $ mexe("sayori", r=7, s=2, a=5)
            call cinema_antes("sayori")
            show sayori 1bx at t11
            "Ela ri antes das piadas. No meio do filme ela me explica a parte que a gente acabou de ver."
            $ lembra("sayori", u"Riu antes das piadas")
            call cinema_depois("sayori")
        "Natsuki: animação":
            $ mexe("natsuki", r=8, s=3)
            $ mexe("sayori", s=-3)
            call cinema_antes("natsuki")
            show natsuki 1bh at t11
            "Ela disse que era filme de criança. Ela chorou em três cenas e culpou o ar-condicionado em todas."
            $ lembra("natsuki", u"O ar-condicionado do cinema")
            call cinema_depois("natsuki")
        "Yuri: terror":
            $ mexe("yuri", r=8, s=2, a=3)
            $ mexe("sayori", s=-3)
            call cinema_antes("yuri")
            show yuri 1bb at t11
            "Eu pulei quatro vezes. Ela não pulou nenhuma. No escuro ela sussurra, muito animada, por que a segunda morte não faz sentido."
            $ lembra("yuri", u"Você pulou quatro vezes")
            call cinema_depois("yuri")
        "Monika: um filme velho em preto e branco":
            $ mexe("monika", r=8, s=4)
            $ mexe("sayori", s=-3)
            call cinema_antes("monika")
            show monika 1m at t11
            "Ela dormiu aos vinte minutos, com a cabeça quase no meu ombro. Eu não contei. Ela perguntou o final e eu inventei um."
            $ lembra("monika", u"O final que você inventou")
            call cinema_depois("monika")
        "Vender os dois e comprar sorvete para cinco":
            $ mexe("sayori", r=1, s=4, a=-3)
            $ mexe("natsuki", r=1, s=3)
            $ mexe("yuri", r=1, s=3)
            $ mexe("monika", r=1, s=3)
            $ avisa_rede("sorvete")
            "Cinco pessoas num banco pra três. O sorvete da Sayori caiu, e quatro mãos ofereceram o seu ao mesmo tempo."
            $ lembra("sayori", u"Quatro mãos oferecendo sorvete")
    if "sorvete" not in rede:
        call noite([("grupo", "cinema_nao"), ("yuri", "y4")])
    else:
        call noite([("yuri", "y4")])
    call checa_natsuki
    call fim_dia

    # ----- Dia 13, domingo
label dev_d13:
    call abre_dia("bg centro_dia")
    play music t3 fadein 1.0
    call manha_13
    scene bg bedroom with Dissolve(0.8)
    play music t8 fadein 1.0
    if arm["sayori"] > 40:
        "Quando eu abro a janela, a Sayori já está na dela, acenando. Eu fico pensando há quanto tempo."
    else:
        "Da minha janela dá pra ver a da Sayori. A cortina está fechada. Ela deve estar dormindo."
    call tempo_livre
    call noite([("monika", "m4"), ("sayori", "s5")])
    call fim_dia

    # ----- Dia 14, segunda: E5, duas mensagens ao mesmo tempo
label dev_d14:
    call abre_dia("bg residential_day")
    call manha_14
    scene bg club_day with Dissolve(0.8)
    play music t5 fadein 1.0
    if "natsuki" in fora:
        "Segunda de novo. Ninguém sentou na cadeira da Natsuki. A Sayori pôs um biscoito em cima da mesa, na frente dela. Só por pôr."
    else:
        "Segunda de novo. A Yuri e a Natsuki discutem se tomate é fruta. A Monika anota os argumentos. A Sayori come o tomate."
    call clube_14
    call tempo_livre
    window hide(None)
    scene bg bedroom with Dissolve(0.8)
    $ cel_hora = u"20:30"
    play sound "mod_assets/s/recebe.ogg"
    window auto
    "O celular vibra duas vezes, quase juntas. A Natsuki e a Yuri, no mesmo minuto."
    menu:
        "Quem eu respondo primeiro?"
        "Natsuki":
            $ mexe("natsuki", r=2)
            call noite([("natsuki", "n5")])
            $ mexe("yuri", s=-3)
            "Quando eu volto pra conversa da Yuri, a mensagem dela diz: \"Está tudo bem, não era importante.\""
            $ conversas["yuri"].append(["yuri", "txt", tr(u"Está tudo bem, não era importante."), u"21:12"])
        "Yuri":
            $ mexe("yuri", r=2)
            call noite([("yuri", "y5")])
            $ mexe("natsuki", s=-4)
            "Quando eu volto pra conversa da Natsuki só tem um \"esquece\". Ela mandou do mercado, vinte minutos depois de ele fechar."
            $ conversas["natsuki"].append(["natsuki", "txt", u"esquece", u"21:20"])
        "As duas, uma de cada vez":
            call noite([("natsuki", "n5"), ("yuri", "y5")])
    call fim_dia

    # ----- Dia 15, terca
label dev_d15:
    call abre_dia("bg residential_day")
    call manha_15
    scene bg club_day with Dissolve(0.8)
    play music t5 fadein 1.0
    show sayori 1a at t11
    "A Sayori adormeceu em cima do caderno. A Monika põe o próprio casaco nas costas dela sem interromper a frase que estava dizendo."
    hide sayori with Dissolve(0.4)
    call checa_yuri
    if "yuri" in fora:
        call noite([("grupo", "grupo4b"), ("sayori", "s6")])
    else:
        call tempo_livre
        call noite([("grupo", "grupo4"), ("sayori", "s6")])
    call fim_dia

    # ----- Dia 16, quarta: o ultimo livro
label dev_d16:
    call abre_dia("bg residential_day")
    call manha_16
    call cafe_haruko
    scene bg club_day with Dissolve(1.0)
    "A gente volta pra buscar as mochilas. Ninguém combinou nada, e mesmo assim ninguém vai embora."
    show monika 1e at t41
    show sayori 1q at t42
    if "yuri" not in fora:
        show yuri 1c at t43
    if "natsuki" not in fora:
        show natsuki 1j at t44
    with Dissolve(0.6)
    "Cinco cadeiras. Uma mesa que range. A Sayori conta uma história que não chega a lugar nenhum."
    "Eu penso que queria lembrar disso exatamente assim."
    call tempo_livre
    call noite([("natsuki", "n6"), ("monika", "m5")])
    call fim_dia
    return


# ----- Dia 19, sabado antes do festival -------------------------------------------
label sabado_festival:
    call abre_dia("bg club_day")
    $ casual = False
    play music t3 fadein 1.0
    if "monika" in fora:
        call sabado_sem_monika
        call tempo_livre
        call noite([("grupo", "grupo5"), ("sayori", "s7")])
        call fim_dia
        return
    show monika 2a at t41
    show sayori 1a at t42
    show yuri 1f at t43
    show natsuki 4c at t44
    with Dissolve(0.4)
    m "Dois dias. Temos uma mesa chamada \"Livros que voltaram\", uma faixa sem pintar, cem bolinhos imaginários e uma lista que eu não vou mostrar pra não assustar ninguém."
    n 4e "Mostra."
    m 2l "São quatro páginas."
    if len(rede) >= 3:
        y 1b "Então dividimos. Uma página cada um, e a Sayori fica com os cartazes."
        show sayori 1d at t42
        "Não fui eu que falei. Em algum momento da última semana elas aprenderam a fazer isso sozinhas."
    else:
        m 2a "Eu fico com três. Vocês dividem a outra."
        "Ninguém discute. A gente se acostumou com ela carregando tudo."
        $ mexe("monika", s=-3, a=3)
    call tempo_livre
    call noite([("grupo", "grupo5"), ("sayori", "s7")])
    call fim_dia
    return
