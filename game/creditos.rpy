# creditos.rpy
# O aviso de IA na abertura e a tela de creditos do menu principal. Os textos de licenca inteiros ficam em CREDITOS_DO_MOD.txt.

default persistent.aviso_ia = True

init -1 python:
    AVISO_IA = (u"Parts of this mod were made with the help of AI,\nsuch as programming and asset organization.", u"Partes deste mod foram feitas com ajuda de IA,\ncomo a programação e a organização dos assets.")

init python:
    # (titulo en, titulo pt, [(o que e en, o que e pt, nome, texto extra, link)])
    CREDITOS = [
        (u"The original game", u"O jogo original", [
            (u"Characters, art and music", u"Personagens, arte e músicas", u"Doki Doki Literature Club, by Team Salvato", (u"This is a fan mod, not affiliated with Team Salvato.", u"Este é um mod de fã, sem ligação com a Team Salvato."), u"https://ddlc.moe"),
        ]),
        (u"They ask for credit", u"Pedem crédito", [
            (u"Mod base", u"Base do mod", u"This mod was made possible by bronya_rand's DDLC Mod Template 2.0", None, u"https://github.com/Bronya-Rand/DDLCModTemplate2.0"),
            (u"Extra expressions", u"Expressões extras", u"Mood Posing Tool", (u"This project uses code and/or assets from the Mood Posing Tool, developed by members of the Doki Doki Rewind/Replay team (Chronos, Yagamirai, and Terra).  The assets from the MPT may not be redistributed in any form.  More information concerning the MPT - including downloads and documentation - can be found at this link: https://github.com/chronoshag/DDLCMPT",) * 2, u"https://github.com/chronoshag/DDLCMPT"),
            (u"Interface sounds", u"Sons da interface", u"Cute & Cozy UI Sound Effects, by Case Portman Audio", None, u"https://caseportman.itch.io/cute-cozy-ui-sfx-free-sample-pack"),
            (u"Minigame and reaction icons", u"Ícones dos minijogos e reações", u"Fluent Emoji, Copyright (c) Microsoft Corporation", (u"MIT License. Colors and outlines were changed.", u"Licença MIT. Cores e contornos foram alterados."), u"https://github.com/microsoft/fluentui-emoji"),
            (u"Fonts", u"Fontes", u"LINE Seed JP (LY Corporation), Anton (The Anton Project Authors), Nothing You Could Do (Kimberly Geswein)", (u"SIL Open Font License 1.1", u"Licença SIL Open Font 1.1"), u"https://openfontlicense.org"),
        ]),
        (u"Backgrounds", u"Cenários", [
            (u"Downtown, train, lake, library, beach, infirmary", u"Centro, trem, lago, biblioteca, praia, enfermaria", u"Kimagure After", None, u"https://gakaisozai.seesaa.net"),
            (u"Café, mall, bookstore, karaoke", u"Café, shopping, livraria, karaokê", u"Minchirie", None, u"https://min-chi.material.jp"),
            (u"Shops", u"Lojas", u"Tainara-P", None, u"https://tainara-p.itch.io/shopping-visual-novel-backgrounds-free"),
            (u"Funeral hall", u"Salão do velório", u"Tsukiyo no Catharsis (dmkn)", None, u"https://dmkn.booth.pm"),
            (u"Some backgrounds and the mom (temporary)", u"Alguns cenários e a mãe (provisórios)", u"Doki Doki Blue Skies team", None, None),
        ]),
        (u"Sounds and music", u"Sons e músicas", [
            (u"Interface", u"Interface", u"Kawaii UI Sounds, by Walrus Sound Queen", None, u"https://walrussoundqueen.itch.io"),
            (u"Music in Sayori's room", u"Música do quarto da Sayori", u"“they're hiding in plain sight. can't you see?”, by Crossing Bridges (edited)", None, None),
            (u"Music in Yuri's scenes", u"Música das cenas da Yuri", u"“Eary no copyright music” (edited)", (u"We're still looking for the author.", u"Ainda estamos procurando o autor."), None),
            (u"Crying, siren and scream", u"Choro, sirene e grito", u"Danko Ledesma Music, SoundEffectsFactory, KenziRB", None, None),
            (u"Lock", u"Fechadura", u"Joseph Sardin, BigSoundBank", None, u"https://bigsoundbank.com/lock-and-big-key-s0378.html"),
            (u"Heartbeat, music box, cabinet, blanket, chime, drone, paper, sewing", u"Coração, caixinha de música, armário, coberta, sininho, zumbido, papel, costura", u"PollyannaMedia, Garuda1982, florianreichelt, vovere, ZenithInfinitiveStudios, Resaural, andresix, WavJunction.com, dynamique (Freesound)", None, u"https://freesound.org"),
            (u"Rain, doors and effects", u"Chuva, portas e efeitos", u"rubberduck, qubodup, Ylmir (OpenGameArt)", None, u"https://opengameart.org"),
            (u"Doorbell", u"Campainha", u"Chosic", None, u"https://www.chosic.com/download-audio/54572/"),
        ]),
        (u"Other free art", u"Outras artes grátis", [
            (u"Hearts and star", u"Corações e estrela", u"Cartoon UI Pack, by Chequered Ink", None, u"https://ci.itch.io/cartoon-ui-pack"),
        ]),
        (u"Artificial intelligence", u"Inteligência artificial", [
            (u"AI use", u"Uso de IA", (AVISO_IA[0].replace(u"\n", u" "), AVISO_IA[1].replace(u"\n", u" ")), None, None),
        ]),
    ]

style cr_link is mn_texto:
    color "#d9306f"
    hover_color "#7a1c46"
    size 15

screen creditos_mod():
    tag menu
    use mn_base(T(u"Credits", u"Créditos")):
        viewport:
            xpos 365
            ypos 126
            xsize 860
            ysize 540
            mousewheel True
            draggable True

            vbox:
                style "mn_caixa_vbox"
                spacing 10
                xsize 840

                for sec_en, sec_pt, linhas in CREDITOS:
                    null height 4
                    text T(sec_en, sec_pt) style "mn_titulo" size 24 color "#e0407c"
                    for oq_en, oq_pt, quem, extra, link in linhas:
                        hbox:
                            style "mn_caixa_hbox"
                            spacing 20
                            text T(oq_en, oq_pt) style "mn_rotulo" size 15 xsize 210 substitute False
                            vbox:
                                style "mn_caixa_vbox"
                                xsize 590
                                spacing 2
                                text (T(*quem) if isinstance(quem, tuple) else quem) style "mn_texto" xsize 590 substitute False
                                if extra:
                                    text T(*extra) style "mn_texto" size 14 color "#8a5f7a" xsize 590 substitute False
                                if link:
                                    button:
                                        style "mn_area"
                                        action OpenURL(link)
                                        text link style "cr_link" substitute False
                null height 6
                text T(u"The full license texts are in CREDITOS_DO_MOD.txt, in the game folder.", u"Os textos completos das licenças estão em CREDITOS_DO_MOD.txt, na pasta game.") style "mn_texto" size 14 color "#8a5f7a" xsize 820
                null height 20

# o aviso antes da costura: aparece, da tempo de ler e some sozinho
screen aviso_ia():
    zorder 190
    add "mod_assets/intro/escuro.jpg"
    vbox:
        style "mn_caixa_vbox"
        xpos 0.5
        ypos 0.5
        xanchor 0.5
        yanchor 0.5
        spacing 22
        text T(*AVISO_IA) style "mn_texto" font "mod_assets/p/c5_titulo.ttf" size 30 color "#ffe9f3" text_align 0.5 xalign 0.5 line_spacing 8
        text T(u"The credits are in the main menu.", u"Os créditos estão no menu principal.") style "mn_texto" size 19 color "#d99abb" text_align 0.5 xalign 0.5

label aviso_ia:
    scene black
    show screen aviso_ia
    with Dissolve(0.6)
    $ renpy.pause(4.2, hard=True)
    hide screen aviso_ia
    with Dissolve(0.6)
    return
