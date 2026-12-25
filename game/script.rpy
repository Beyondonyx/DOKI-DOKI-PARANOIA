# script.rpy
# Ponto de entrada do mod. Por enquanto roda só a abertura e um fim provisório.

# O mod acaba no velório por enquanto. Troque para False para voltar o resto
# (casa, clube, caderno, pesadelo e terapia), que continua guardado nos arquivos.
define mod_ate_velorio = True

label start:

    $ anticheat = persistent.anticheat
    $ chapter = 0
    $ _dismiss_pause = config.developer

    $ s_name = "Sayori"
    $ m_name = "Monika"
    $ n_name = "Natsuki"
    $ y_name = "Yuri"

    $ quick_menu = True
    $ style.say_dialogue = style.normal
    $ in_sayori_kill = None
    $ allow_skipping = True
    $ config.allow_skipping = True

    if mod_teste:
        $ _preferences.skip_unseen = True
    $ restore_all_characters()
    $ titulo_normal()

    # O pesadelo fechou o jogo da última vez: agora ele acorda, e vem a terapia.
    if persistent.mod_terapia and not mod_ate_velorio:
        call terapia
        $ quick_menu = False
        scene black
        show expression Text(T(u"{size=72}THE END{/size}\n\n{size=24}(for now){/size}", u"{size=72}FIM{/size}\n\n{size=24}(provisório){/size}"), style="centered_text") as text at truecenter
        with Dissolve(1.0)
        $ renpy.pause(4.0)
        $ persistent.mod_terapia = False
        $ persistent.mod_voltas += 1
        $ renpy.save_persistent()
        return

    call aviso_conteudo
    call perguntar_pc
    call perguntar_arquivos
    call perguntar_janelas

    $ comeco_direto = False
    if persistent.mod_terminou or mod_teste:
        menu:
            "Where do you want to start?"
            "From the beginning":
                pass
            "Straight to the new days (day 3)":
                $ comeco_direto = "semana"
            "Straight to the festival":
                $ comeco_direto = True

label dev_rumo:
    # a aba Dev do celular volta pra ca quando pula de dia (dev.rpy)
    $ dev_fundo = renpy.call_stack_depth()
    if not comeco_direto:
        call ato_um
    elif comeco_direto == "semana":
        call ato_um_da_semana

    $ s_name = "Sayori"
    $ m_name = "Monika"
    $ n_name = "Natsuki"
    $ y_name = "Yuri"
    $ titulo_normal()
    $ dia = ULTIMO_DIA
    $ tem_celular = False
    if comeco_direto is not True and salva():
        # Ela abre a porta. O mod para aqui por enquanto, no caminho do festival.
        call ela_abre
        $ quick_menu = False
        show expression Text(T(u"{size=72}THE END{/size}\n\n{size=24}(for now){/size}", u"{size=72}FIM{/size}\n\n{size=24}(provisório){/size}"), style="centered_text") as text at truecenter
        with Dissolve(1.0)
        $ renpy.pause(4.0)
        $ persistent.mod_terminou = True
        $ persistent.mod_voltas += 1
        $ renpy.save_persistent()
        return
    call abertura
    call fim_provisorio

    return


# Tela de fim provisória, até o resto do mod existir.
label fim_provisorio:
    $ quick_menu = False
    stop music
    stop sound
    scene black
    $ renpy.pause(3.0, hard=True)

    # Os dias seguintes: o hábito, a caixa postal.
    call habito

    if mod_ate_velorio:
        $ quick_menu = False
        stop music
        scene black
        show expression Text(T(u"{size=72}THE END{/size}\n\n{size=24}(for now){/size}", u"{size=72}FIM{/size}\n\n{size=24}(provisório){/size}"), style="centered_text") as text at truecenter
        with Dissolve(1.0)
        $ renpy.pause(4.0)
        $ persistent.mod_terminou = True
        $ persistent.mod_voltas += 1
        $ renpy.save_persistent()
        return

    # Ele acorda. O caderno dela.
    scene bg bedroom with Dissolve(2.0)
    window auto
    $ quick_menu = True
    "Eu acordo no susto."
    "Sete e quarenta e um. De novo."
    "O lençol está encharcado e eu estou batendo os dentes. O quarto está abafado. O frio é meu."
    "O caderno dela está na minha mesa. A mãe dela deixou na nossa caixa de correio, num envelope sem bilhete."
    "Eu demorei uma semana pra abrir."
    "Eu esperava uma coisa bonita. Um poema. Uma coisa que explicasse."
    "É uma lista."
    window hide(None)
    $ quick_menu = False

    # O poema dela, quebrando.
    call poema_quebrado

    # A pergunta. Só um "Não" no meio de vários "Sim".
    $ set_titulo(player if player else "...")
    play music hb
    window auto
    menu:
        "Você poderia ter chegado antes?"
        "Sim":
            pass
        "Sim":
            pass
        "Sim":
            pass
        "Não":
            # A culpa dele não aceita outra resposta. Quem responde a isso é a terapia.
            stop music
            play sound "sfx/s_kill_glitch1.ogg"
            show screen tear(30, 0.05, 0.05, 0, 60)
            $ renpy.pause(0.3, hard=True)
            hide screen tear
            $ style.say_dialogue = style.edited
            "{cps=8}Tem certeza?{/cps}"
            $ style.say_dialogue = style.normal
            play music hb
            menu:
                "Você poderia ter chegado antes?"
                "Sim":
                    pass
                "Sim":
                    pass
                "Sim":
                    pass
                "Sim":
                    pass
                "Sim":
                    pass
                "Sim":
                    pass
                "Sim":
                    pass
        "Sim":
            pass
        "Sim":
            pass

    # A culpa responde por ele; depois, outra pessoa entra na conversa.
    stop music
    window hide(None)
    scene black
    $ renpy.pause(1.2, hard=True)
    $ style.say_dialogue = style.edited
    window auto
    "{cps=6}Eu sei.{/cps}{w=1.0}{nw}"
    "{cps=10}E se eu tivesse acordado?{/cps}{w=1.2}{nw}"
    $ style.say_dialogue = style.normal
    window hide(None)

    # O dia em que ele chegou a tempo. Termina fechando o jogo (pesadelo.rpy).
    call e_se
    return
