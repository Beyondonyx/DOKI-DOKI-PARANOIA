# menus_novos.rpy
# Menu principal, pausa, salvar, configuracoes e historico no estilo novo. Usa as mesmas pecas da Interface (limpa ou Liquid Glass).
# Liga e desliga em Configuracoes > Menus (ou na aba Dev do celular). Desligado, voltam os menus originais do DDLC.

default persistent.menu_novo = True

# o jogo abre em tela cheia, a nao ser que a pessoa tenha escolhido Janela nas configuracoes
default persistent.tela_cheia = True
init python:
    if persistent.tela_cheia is not False:
        _preferences.fullscreen = True

# o logo Doki Doki Paranoia no menu principal (desligado, volta o logo do modelo de mods)
default persistent.logo_paranoia = True
init -5 python:
    # a logo do Paranoia virou o padrao: troca uma vez so em quem ja tinha aberto o jogo antes
    if persistent.logo_padrao != 1:
        persistent.logo_paranoia = True
        persistent.logo_padrao = 1


init -1 python:
    def menu_bonito():
        """Os menus novos estao valendo? Na parte pesada da historia, nao."""
        return persistent.menu_novo is not False and not getattr(store, "visual_sobrio", False) and not persistent.ghost_menu

    def sobrio():
        """Caixa de fala, escolhas e botoes do DDLC original."""
        return bool(getattr(store, "visual_sobrio", False)) or persistent.interface == "ddlc"

    def mnp(n):
        """Uma peca do menu, no estilo que estiver escolhido."""
        return ConditionSwitch("persistent.interface == 'vidro'", Transform("mod_assets/vidro/" + n + ".png", zoom=0.5), "True", Transform("mod_assets/limpo/" + n + ".png", zoom=0.5))

    def mnb(n):
        """Peca que estica (barra e caixa de aviso)."""
        b = 40 if n == "mn_dialogo" else 6
        c = 0 if n != "mn_dialogo" else 40
        return ConditionSwitch("persistent.interface == 'vidro'", Frame("mod_assets/vidro/" + n + ".png", b, c), "True", Frame("mod_assets/limpo/" + n + ".png", b, c))

image mn_fundo = ConditionSwitch("persistent.interface == 'vidro'", Transform("mod_assets/vidro/c6_bolinhas.jpg", zoom=0.66667), "True", Transform("mod_assets/limpo/c6_bolinhas.jpg", zoom=0.66667))

transform mn_chega(d=0.0):
    alpha 0.0 xoffset -30
    pause d
    easeout 0.25 alpha 1.0 xoffset 0

transform mn_chega_titulo:
    alpha 0.0
    pause 1.6
    linear 0.5 alpha 1.0


# o olho do logo pisca: devagar, e de vez em quando duas vezes seguidas
image logo_paranoia:
    "mod_assets/logo/m_aberto.png"
    4.2
    "mod_assets/logo/m_meio.png"
    0.05
    "mod_assets/logo/m_fechado.png"
    0.12
    "mod_assets/logo/m_meio.png"
    0.06
    "mod_assets/logo/m_aberto.png"
    4.6
    "mod_assets/logo/m_meio.png"
    0.05
    "mod_assets/logo/m_fechado.png"
    0.10
    "mod_assets/logo/m_meio.png"
    0.05
    "mod_assets/logo/m_aberto.png"
    0.22
    "mod_assets/logo/m_meio.png"
    0.05
    "mod_assets/logo/m_fechado.png"
    0.13
    "mod_assets/logo/m_meio.png"
    0.07
    repeat

image menu_logo_lado:
    subpixel True
    "mod_assets/DDLCModTemplateLogo.png"
    xcenter 165
    ycenter 158
    zoom 0.52
    menu_logo_move

image menu_logo_paranoia:
    subpixel True
    "logo_paranoia"
    xcenter 165
    ycenter 160
    zoom 0.54
    menu_logo_move

image menu_logo_paranoia_ddlc:
    subpixel True
    "logo_paranoia"
    xcenter 215
    ycenter 160
    zoom 0.58
    menu_logo_move


# a caixinha do botao cresce quando o mouse passa e fica grande enquanto ele esta em cima
default persistent.menu_pula = True

transform mn_pula:
    subpixel True
    xalign 0.5
    yalign 0.5
    on show, idle, selected_idle, insensitive:
        easeout 0.12 zoom 1.0
    on hover, selected_hover:
        easeout 0.14 zoom 1.08

transform mn_parado:
    xalign 0.5
    yalign 0.5
    zoom 1.0

init python:
    def mn_salto():
        return mn_parado if persistent.menu_pula is False else mn_pula


# --- estilos ---
# as caixas tem estilo proprio pra nao herdar a posicao do menu original (main_menu_vbox)
style mn_caixa_vbox is vbox:
    xanchor 0.0
    yanchor 0.0
    xoffset 0
    yoffset 0

style mn_caixa_hbox is hbox:
    xanchor 0.0
    yanchor 0.0
    xoffset 0
    yoffset 0

style mn_texto is default:
    font "mod_assets/p/c5_texto.ttf"
    size 17
    color "#2a0d24"
    outlines []

style mn_ajuda is mn_texto:
    font "mod_assets/p/c5_titulo.ttf"
    size 15
    color "#ffffff"
    outlines [(3, "#2a0d24", 0, 0)]
    xalign 0.985
    yalign 0.985

style mn_titulo is mn_texto:
    font "mod_assets/p/c5_titulo.ttf"
    size 38

style mn_rotulo is mn_texto:
    font "mod_assets/p/c5_titulo.ttf"
    size 17

style mn_nav is default:
    xsize 250
    ysize 56
    padding (0, 0, 0, 0)
    background mnp("mn_nav")
    hover_background mnp("mn_nav_h")
    selected_background mnp("mn_nav_s")
    selected_hover_background mnp("mn_nav_s")
    insensitive_background mnp("mn_nav_s")
    hover_sound gui.hover_sound
    activate_sound gui.activate_sound

style mn_nav_text is default:
    font "mod_assets/p/c5_titulo.ttf"
    size 19
    color "#2a0d24"
    hover_color "#ffffff"
    selected_color "#ffffff"
    selected_hover_color "#ffffff"
    insensitive_color "#ffffff"
    outlines []
    xalign 0.5
    yalign 0.44
    text_align 0.5

style mn_chip is mn_nav:
    xsize 190
    ysize 46
    background mnp("mn_chip")
    hover_background mnp("mn_chip_h")
    selected_background mnp("mn_chip_s")
    selected_hover_background mnp("mn_chip_s")
    insensitive_background mnp("mn_chip")

style mn_chip_text is mn_nav_text:
    size 16
    hover_color "#d9306f"
    selected_color "#ffffff"
    selected_hover_color "#ffffff"
    insensitive_color "#c79bb3"

style mn_pag is mn_nav:
    xsize 46
    ysize 46
    background mnp("mn_pag")
    hover_background mnp("mn_pag_h")
    selected_background mnp("mn_pag_s")
    selected_hover_background mnp("mn_pag_s")
    insensitive_background mnp("mn_pag")

style mn_pag_text is mn_chip_text

style mn_lingua is mn_chip:
    xsize 123
    background None
    hover_background None
    selected_background None
    selected_hover_background None

style mn_lingua_text is mn_chip_text:
    selected_color "#e0407c"
    selected_hover_color "#e0407c"

# o botao de verdade e a area parada; a caixinha cresce la dentro
style mn_area is default:
    padding (0, 0, 0, 0)
    background None
    hover_sound gui.hover_sound
    activate_sound gui.activate_sound

style mn_nav_area is mn_area:
    xsize 250
    ysize 56

style mn_chip_area is mn_area:
    xsize 190
    ysize 46

style mn_pag_area is mn_area:
    xsize 46
    ysize 46

style mn_lingua_area is mn_area:
    xsize 123
    ysize 46

style mn_slot is mn_nav:
    xsize 276
    ysize 206
    background mnp("mn_slot")
    hover_background mnp("mn_slot_h")
    selected_background mnp("mn_slot")
    selected_hover_background mnp("mn_slot_h")
    insensitive_background mnp("mn_slot")

style mn_barra is slider:
    xsize 380
    ysize 28
    left_bar mnb("mn_cheio")
    right_bar mnb("mn_trilho")
    thumb "mod_assets/limpo/mn_bola.png"
    thumb_offset 14


# --- a coluna da esquerda ---
screen mn_navega(topo=150, junto=4):
    vbox:
        style "mn_caixa_vbox"
        xpos 40
        ypos topo
        spacing junto

        if main_menu:
            button:
                style "mn_nav_area"
                action Show(screen="name_input", message=tr("What's your name?"), ok_action=Function(FinishEnterName))
                frame at mn_salto():
                    style "mn_nav"
                    text tr("New Game") style "mn_nav_text"
        else:
            button:
                style "mn_nav_area"
                action [ShowMenu("history"), SensitiveIf(renpy.get_screen("history") == None)]
                frame at mn_salto():
                    style "mn_nav"
                    text tr("History") style "mn_nav_text"
            button:
                style "mn_nav_area"
                action [ShowMenu("save"), SensitiveIf(renpy.get_screen("save") == None)]
                frame at mn_salto():
                    style "mn_nav"
                    text tr("Save Game") style "mn_nav_text"

        button:
            style "mn_nav_area"
            action [ShowMenu("load"), SensitiveIf(renpy.get_screen("load") == None)]
            frame at mn_salto():
                style "mn_nav"
                text tr("Load Game") style "mn_nav_text"
        button:
            style "mn_nav_area"
            action [ShowMenu("preferences"), SensitiveIf(renpy.get_screen("preferences") == None)]
            frame at mn_salto():
                style "mn_nav"
                text tr("Settings") style "mn_nav_text"

        if _in_replay:
            button:
                style "mn_nav_area"
                action EndReplay(confirm=True)
                frame at mn_salto():
                    style "mn_nav"
                    text tr("End Replay") style "mn_nav_text"
        elif not main_menu:
            button:
                style "mn_nav_area"
                action (MainMenu() if persistent.playthrough != 3 else NullAction())
                frame at mn_salto():
                    style "mn_nav"
                    text tr("Main Menu") style "mn_nav_text"

        if main_menu:
            button:
                style "mn_nav_area"
                action [ShowMenu("creditos_mod"), SensitiveIf(renpy.get_screen("creditos_mod") == None)]
                frame at mn_salto():
                    style "mn_nav"
                    text T(u"Credits", u"Créditos") style "mn_nav_text"

        if renpy.variant("pc"):
            button:
                style "mn_nav_area"
                action [Help("README.html"), Show(screen="dialog", message=tr("The help file has been opened in your browser."), ok_action=Hide("dialog"))]
                frame at mn_salto():
                    style "mn_nav"
                    text tr("Help") style "mn_nav_text"
            button:
                style "mn_nav_area"
                action Quit(confirm=not main_menu)
                frame at mn_salto():
                    style "mn_nav"
                    text tr("Quit") style "mn_nav_text"


# --- a base das telas de pausa: fundo, coluna, titulo e o painel ---
screen mn_base(titulo):
    if not main_menu:
        key "mouseup_3" action Return()

    add "mn_fundo"
    add mnp("mn_lado") xpos 15 ypos 20
    text titulo style "mn_titulo" xpos 352 ypos 38
    add mnp("mn_painel") xpos 335 ypos 104

    use mn_navega(topo=60)

    button:
        style "mn_nav_area" xpos 40 ypos 610
        action Return()
        frame at mn_salto():
            style "mn_nav"
            text tr("Return") style "mn_nav_text"

    transclude

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


# --- configuracoes ---
screen mn_opcoes():
    use mn_base(tr("Settings")):

        vbox:
            style "mn_caixa_vbox"
            xpos 372
            ypos 120
            spacing 0

            if renpy.variant("pc"):
                text tr("Display") style "mn_rotulo"
                hbox:
                    style "mn_caixa_hbox"
                    spacing 4
                    button:
                        style "mn_chip_area"
                        action [Preference("display", "window"), SetField(persistent, "tela_cheia", False), SelectedIf(not _preferences.fullscreen)]
                        frame at mn_salto():
                            style "mn_chip"
                            text tr("Window") style "mn_chip_text"
                    button:
                        style "mn_chip_area"
                        action [Preference("display", "fullscreen"), SetField(persistent, "tela_cheia", True), SelectedIf(_preferences.fullscreen)]
                        frame at mn_salto():
                            style "mn_chip"
                            text tr("Fullscreen") style "mn_chip_text"
                null height 8

            text tr("Language") style "mn_rotulo"
            hbox:
                style "mn_caixa_hbox"
                spacing 4
                button:
                    style "mn_chip_area"
                    action SetField(persistent, "idioma", "en")
                    frame at mn_salto():
                        style "mn_chip"
                        text u"English" style "mn_chip_text"
                button:
                    style "mn_chip_area"
                    action EscolhePt()
                    frame at mn_salto():
                        style "mn_chip"
                        text u"Português" style "mn_chip_text"
            null height 8

            text T(u"Menus", u"Menus") style "mn_rotulo"
            hbox:
                style "mn_caixa_hbox"
                spacing 4
                button:
                    style "mn_chip_area"
                    action SetField(persistent, "menu_novo", True)
                    frame at mn_salto():
                        style "mn_chip"
                        text T(u"New", u"Novos") style "mn_chip_text"
                button:
                    style "mn_chip_area"
                    action SetField(persistent, "menu_novo", False)
                    frame at mn_salto():
                        style "mn_chip"
                        text T(u"Original", u"Originais") style "mn_chip_text"
            null height 8

            text tr("Choices") style "mn_rotulo"
            hbox:
                style "mn_caixa_hbox"
                spacing 4
                button:
                    style "mn_chip_area"
                    action SetField(persistent, "escolha_efeito", "coracao")
                    frame at mn_salto():
                        style "mn_chip"
                        text tr("Heart") style "mn_chip_text"
                button:
                    style "mn_chip_area"
                    action SetField(persistent, "escolha_efeito", "vidro")
                    frame at mn_salto():
                        style "mn_chip"
                        text T(u"Breaking glass", u"Vidro quebrando") style "mn_chip_text"
            null height 8

            text tr("Scares") style "mn_rotulo"
            hbox:
                style "mn_caixa_hbox"
                spacing 4
                button:
                    style "mn_chip_area"
                    action SetField(persistent, "sustos", True)
                    frame at mn_salto():
                        style "mn_chip"
                        text tr("On") style "mn_chip_text"
                button:
                    style "mn_chip_area"
                    action SetField(persistent, "sustos", False)
                    frame at mn_salto():
                        style "mn_chip"
                        text tr("Off") style "mn_chip_text"
            null height 8

            text T(u"Menu logo", u"Logo do menu") style "mn_rotulo"
            hbox:
                style "mn_caixa_hbox"
                spacing 4
                button:
                    style "mn_chip_area"
                    action SetField(persistent, "logo_paranoia", True)
                    frame at mn_salto():
                        style "mn_chip"
                        text u"Paranoia" style "mn_chip_text"
                button:
                    style "mn_chip_area"
                    action SetField(persistent, "logo_paranoia", False)
                    frame at mn_salto():
                        style "mn_chip"
                        text T(u"Default", u"Padrão") style "mn_chip_text"
            null height 8

            text T(u"Skip (turns on and off)", u"Pular (liga e desliga)") style "mn_rotulo"
            hbox:
                style "mn_caixa_hbox"
                spacing 4
                button:
                    style "mn_chip_area"
                    action Preference("skip", "toggle")
                    frame at mn_salto():
                        style "mn_chip"
                        text tr("Unseen Text") style "mn_chip_text"
                button:
                    style "mn_chip_area"
                    action Preference("after choices", "toggle")
                    frame at mn_salto():
                        style "mn_chip"
                        text tr("After Choices") style "mn_chip_text" size 14

        vbox:
            style "mn_caixa_vbox"
            xpos 812
            ypos 120
            spacing 0

            text tr("Interface") style "mn_rotulo"
            hbox:
                style "mn_caixa_hbox"
                spacing 4
                button:
                    style "mn_chip_area"
                    action SetField(persistent, "interface", "limpo")
                    frame at mn_salto():
                        style "mn_chip"
                        text tr("Clean") style "mn_chip_text"
                button:
                    style "mn_chip_area"
                    action SetField(persistent, "interface", "vidro")
                    frame at mn_salto():
                        style "mn_chip"
                        text u"Liquid Glass" style "mn_chip_text"
            button:
                style "mn_chip_area"
                action SetField(persistent, "interface", "ddlc")
                frame at mn_salto():
                    style "mn_chip"
                    text T(u"DDLC original", u"Original do DDLC") style "mn_chip_text"
            null height 8

            text tr("Text Speed") style "mn_rotulo"
            bar value FieldValue(_preferences, "text_cps", range=180, max_is_zero=False, style="slider", offset=20) style "mn_barra"
            null height 8

            text tr("Auto-Forward Time") style "mn_rotulo"
            bar value Preference("auto-forward time") style "mn_barra"
            null height 8

            text tr("Music Volume") style "mn_rotulo"
            bar value Preference("music volume") style "mn_barra"
            null height 8

            text tr("Sound Volume") style "mn_rotulo"
            bar value Preference("sound volume") style "mn_barra"
            null height 8

            text T(u"Buttons grow", u"Botões aumentam") style "mn_rotulo"
            hbox:
                style "mn_caixa_hbox"
                spacing 4
                button:
                    style "mn_chip_area"
                    action SetField(persistent, "menu_pula", True)
                    frame at mn_salto():
                        style "mn_chip"
                        text tr("On") style "mn_chip_text"
                button:
                    style "mn_chip_area"
                    action SetField(persistent, "menu_pula", False)
                    frame at mn_salto():
                        style "mn_chip"
                        text tr("Off") style "mn_chip_text"
            null height 8

            hbox:
                style "mn_caixa_hbox"
                spacing 4
                button:
                    style "mn_chip_area"
                    action Preference("all mute", "toggle")
                    frame at mn_salto():
                        style "mn_chip"
                        text tr("Mute All") style "mn_chip_text"
                button:
                    # a abertura do coracao quando o jogo abre
                    style "mn_chip_area"
                    action ToggleField(persistent, "intro_nova", True, False)
                    frame at mn_salto():
                        style "mn_chip"
                        text u"Intro" style "mn_chip_text"

        text "v[config.version]" style "mn_texto" size 13 color "#a5819a" xalign 0.985 ypos 60


# --- salvar e carregar ---
screen mn_saves(titulo):
    use mn_base(titulo):

        grid 3 2:
            xpos 367
            ypos 124
            spacing 10

            for i in range(6):
                $ slot = i + 1

                button:
                    style "mn_slot"
                    action FileActionMod(slot)

                    fixed:
                        add FileScreenshot(slot) xpos 10 ypos 11
                        text FileTime(slot, format=tr("{#file_time}%A, %B %d %Y, %H:%M"), empty=tr("empty slot")) style "mn_texto" size 14 xalign 0.5 ypos 163
                        key "save_delete" action FileDelete(slot)

        hbox:
            style "mn_caixa_hbox"
            xpos 367
            ypos 588
            spacing 4

            text T(u"Page", u"Página") style "mn_rotulo" yalign 0.4
            null width 12

            for page in range(1, 10):
                button:
                    style "mn_pag_area"
                    action FilePage(page)
                    frame at mn_salto():
                        style "mn_pag"
                        text "[page]" style "mn_pag_text"

        text T(u"Delete removes a save.", u"Delete apaga um save.") style "mn_texto" size 13 color "#a5819a" xpos 370 ypos 645


# --- historico ---
screen mn_historico():
    use mn_base(tr("History")):

        viewport:
            xpos 365
            ypos 126
            xsize 850
            ysize 540
            mousewheel True
            draggable True
            yinitial 1.0

            vbox:
                style "mn_caixa_vbox"
                spacing 14
                xsize 830

                for h in _history_list:
                    $ what = filter_text_tags(h.what, allow=set([]))
                    hbox:
                        style "mn_caixa_hbox"
                        spacing 18
                        text (h.who or u"") style "mn_rotulo" color "#e0407c" xsize 130 text_align 1.0 substitute False
                        text what style "mn_texto" xsize 670 substitute False

                if not _history_list:
                    text tr("The dialogue history is empty.") style "mn_texto"
