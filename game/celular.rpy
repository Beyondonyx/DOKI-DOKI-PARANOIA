# celular.rpy
# Tudo o que acontece no celular: a manhã em casa, a ligação para a Sayori
# (caixa postal), o celular dela tocando no quarto e o hábito dos dias seguintes.

# As mensagens dela daquela manhã estão no label manha_casa, mais abaixo.
define hora_msg_sayori = u"07:41"

default cel_contato = u"Sayori"
default cel_msgs = []
default cel_lig_estado = u""
default cel_ligacoes = 0

define audio.vibrar = "mod_assets/sfx/vibrar.ogg"
define audio.chamando = "<loop 0>mod_assets/sfx/chamando.ogg"
define audio.bipe = "mod_assets/sfx/bipe.ogg"

style cel_txt:
    size 18
    color "#222"
    outlines []

style cel_txt_fino:
    size 17
    color "#222"
    outlines []

style cel_hora:
    size 13
    color "#888"
    outlines []

style cel_titulo:
    size 24
    color "#333"
    outlines []
    bold True

transform cel_entra:
    alpha 0.0 yoffset 40
    easein 0.35 alpha 1.0 yoffset 0

transform cel_pos:
    xpos 448 ypos 24 zoom 0.8

transform lig_pisca:
    alpha 1.0
    linear 0.8 alpha 0.45
    linear 0.8 alpha 1.0
    repeat

transform bolha_entra:
    alpha 0.0 yoffset 12
    easein 0.2 alpha 1.0 yoffset 0

# A conversa e a ligacao no celular novo (visual.rpy).
# cel_msg(lado, texto, hora) poe a mensagem na tela e guarda no historico do celular. lado: "ela", "eu" ou "sis" (aviso no meio)
screen celular_conversa():
    zorder 70
    add ConversaViva.pega(viva_msgs, "cel_conversa")

screen celular_ligacao():
    zorder 70
    add LigacaoViva.pega(viva_msgs, "cel_ligacao")

init 6 python:
    class LigacaoViva(ComMensagens):
        """Ele ligando pra ela: o retrato, o nome e o que ta acontecendo com a chamada."""
        def desenha(self, r):
            dy = (1 - freia(self.t / 0.3)) * 760
            self.ret(r, "#2a0d2499", 0, 0, LARG, ALT)
            self.poe(r, "c6_fundo", 278, 36 + dy, 0, 0)
            self.barrinha(r, 312, 970, 54 + dy)
            chama = store.cel_lig_estado[:3] in (u"Cha", u"Cal")
            for i in range(3):
                # as ondas da chamada, saindo do retrato
                k = (self.t * 0.55 + i / 3.0) % 1.0
                if chama:
                    self.poe(r, "rosto_sayori", 640, 270 + dy, z=2.0 + 1.0 * k, a=0.28 * (1 - k), g=-4)
            self.poe(r, "rosto_sayori", 640, 270 + dy, z=2.0, g=-4 + (math.sin(self.t * 26) * 1.6 if chama and self.t % 1.6 < 0.7 else 0))
            self.esc(r, store.cel_contato, 640, 420 + dy, 46, "#ffffff", 0.5, 0.5, F_TIT)
            a = 0.8 + 0.2 * math.cos(self.t * 3.6) if chama else 1.0
            self.esc(r, store.cel_lig_estado + (u"." * (1 + int(self.t * 2) % 3) if chama else u""), 640, 470 + dy, 24, "#ffb3d1", 0.5, 0.5, a=a)
            self.poe(r, "mod_assets/celular/desligar.png", 640, 590 + dy)
            self.poe(r, "c2_em_pe", 250, 8 + dy, 0, 0)

# Notificações na tela de bloqueio (o celular dela, em cima da mesa).
default cel_notifs = []
screen celular_bloqueio():
    fixed at cel_pos, cel_entra:
        xysize (480, 840)
        add "mod_assets/celular/celular.png"
        add Solid("#1d1b22", xmaximum=400, ymaximum=700) xpos 40 ypos 80
        text u"festival" size 15 color "#ffffff88" xalign 0.5 ypos 120
        text u"08:58" size 64 color "#fff" xalign 0.5 ypos 140
        vbox:
            xpos 56 ypos 260 xsize 368 spacing 8
            for n in cel_notifs[-6:]:
                $ quem, txt = n
                frame at bolha_entra:
                    xfill True
                    background Frame("mod_assets/celular/notificacao.png", 16, 16)
                    padding (12, 8)
                    vbox:
                        text quem size 15 color "#ffb6c8" bold True substitute False
                        text txt size 16 color "#eee" substitute False


init python:
    def texto_corrompido(palavras=28):
        return u" ".join(glitchtext(renpy.random.randint(2, 8)) for _ in range(palavras))

    def cel_msg(lado, texto, hora=u""):
        texto = tr(texto)
        m = [{"ela": "sayori"}.get(lado, lado), "sis" if lado == "sis" else "txt", texto, hora]
        store.viva_msgs.append(m)
        store.conversas["sayori"].append(m)
        store.lidas["sayori"] = len(store.conversas["sayori"])
        if hora:
            renpy.sound.play("mod_assets/s/%s.ogg" % ("envia" if lado == "eu" else "recebe"))
        renpy.restart_interaction()

    def nova_conversa():
        store.viva_quem = "sayori"
        store.viva_msgs = []
        store.viva_digita = False
        store.viva_gaveta = 0


# ===========================================================================
# A manhã em casa: ele acorda, lê a mensagem, liga, cai na caixa postal.
# ===========================================================================
label manha_casa:
    $ quick_menu = True
    scene black
    $ renpy.pause(1.0, hard=True)
    play sound vibrar
    $ renpy.pause(1.6, hard=True)
    $ cel_hora = u"08:42"
    scene bg bedroom with dissolve_scene_full
    "Eu acordo com o braço formigando e ainda usando o uniforme da escola."
    "Ontem a gente ficou até tarde fazendo os preparativos pro festival. Eu estava tão exausto que só caí na cama e apaguei."
    "Oito e quarenta e dois."
    "O festival é às nove..."
    "Bem, agora não tem o que fazer. Vou atrasar um pouco."
    "Pensando bem, como será que a Sayori está? Se eu já acordei tarde por causa de ontem, imagina ela..."
    "Pego o celular e vejo várias notificações perdidas. Com os olhos ainda embaçados, eu penso que é a Monika reclamando da minha demora."
    "Mas, pra minha surpresa, são mensagens da Sayori."
    "Geralmente ela prefere me ligar. Ou simplesmente invadir a minha casa..."

    # Conversa: a noite de ontem, boba e carinhosa. Depois, as mensagens de hoje.
    window hide(None)
    $ quick_menu = False
    $ cel_contato = u"Sayori"
    $ nova_conversa()
    show screen celular_conversa
    $ cel_msg("sis", u"Ontem")
    $ renpy.pause(0.4)
    $ cel_msg("ela", u"hoje foi TÃO cansativo... acho que a Monika quer matar a gente de exaustão em segredo ;-;", u"22:10")
    $ renpy.pause(3.4)
    $ cel_msg("ela", u"só aguentei até o fim por causa daqueles takoyakis :D", u"22:12")
    $ renpy.pause(2.5)
    $ cel_msg("ela", u"a gente tinha que sair assim mais vezes", u"22:12")
    $ renpy.pause(2.2)
    $ cel_msg("ela", u"sei lá, quando eu tô contigo parece que nada perde a graça ehehe~", u"22:13")
    $ renpy.pause(2.8)
    $ cel_msg("eu", u"onde você me meteu sayori, esse clube ainda vai me matar kkkkk", u"22:15")
    $ renpy.pause(2.7)
    $ cel_msg("eu", u"e você só quer passar mais tempo comigo pra ficar mendigando comida -_-", u"22:15")
    $ renpy.pause(3.0)
    $ cel_msg("ela", u"EI!! é mentira!! ...tá, só um pouquinho verdade", u"22:16")
    $ renpy.pause(2.4)
    $ cel_msg("ela", u"brincadeira bobinho, tô só te provocando hahaha", u"22:16")
    $ renpy.pause(2.4)
    $ cel_msg("ela", u"mas eu gosto mesmo de passar tempo com você", u"22:18")
    $ renpy.pause(2.3)
    $ cel_msg("ela", (player or u"ei") + u"?", u"22:31")
    $ renpy.pause(1.2)
    $ cel_msg("ela", u"você dormiu né!! tem que aprender a dar tchau antes de dormir seu bobão >:(", u"22:40")
    $ renpy.pause(3.1)
    $ cel_msg("ela", u"boa noite dorminhoco :)", u"22:41")
    $ renpy.pause(1.8)
    $ cel_msg("sis", u"Hoje")
    $ renpy.pause(0.8, hard=True)
    $ cel_msg("ela", (player or u"ei") + tr(u" tá acordado?"), u"07:41")
    $ renpy.pause(1.2, hard=True)
    $ cel_msg("ela", u"eu preciso muito de você agora", u"07:43")
    $ renpy.pause(1.2, hard=True)
    $ cel_msg("ela", u"é urgente :(", u"07:43")
    $ renpy.pause(1.4, hard=True)
    $ cel_msg("ela", u"por favor vem", u"07:52")
    $ renpy.pause()
    hide screen celular_conversa
    window auto
    $ quick_menu = True

    "Eu acabo dando risada."
    "Da última vez que a Sayori me chamou com urgência, uma barata tinha entrado no quarto dela."
    "Eu lembro de sair de pijama e chinelo pra chegar lá e ser uma mini barata. Já morta."
    "Mas valeu a pena só de ver a carinha assustada dela..."
    "Só que, daquela vez, ela falou de um jeito muito mais cômico."
    "E ela anda meio estranha..."
    "Será que..."

    # Ligação. A caixa postal dela.
    $ cel_ligacoes = 0
label manha_ligar:
    $ cel_ligacoes += 1
    window hide(None)
    $ quick_menu = False
    $ cel_lig_estado = tr(u"Chamando")
    show screen celular_ligacao
    play sound chamando
    $ renpy.pause(4.5 if cel_ligacoes == 1 else 2.5, hard=True)
    stop sound
    $ cel_lig_estado = tr(u"Caixa postal")
    $ renpy.pause(0.6, hard=True)
    window auto
    $ quick_menu = True
    "{i}\"Oi! Você ligou pra Sayori!\"{/i}"
    "{i}\"Eu provavelmente tô dormindo, ou perdi o celular de novo, ehehe~\"{/i}"
    "{i}\"Deixa um recado que eu te ligo depois!\"{/i}"
    $ style.say_dialogue = style.normal
    play sound bipe
    hide screen celular_ligacao
    if cel_ligacoes == 1:
        mc "Oi, sou eu. Acabei de ver. Tá tudo bem aí? Me liga."
    elif cel_ligacoes == 2:
        mc "Eu de novo. Se for barata eu vou ficar bravo, hein. ...Atende."
    elif cel_ligacoes == 3:
        mc "Eu não vou ficar bravo. Pode ser barata. Por favor, seja barata."
    if cel_ligacoes < 4:
        menu:
            "Ligar de novo":
                jump manha_ligar
            "Correr até a casa dela":
                pass

    # As mensagens que ele manda antes de sair (vão aparecer no celular dela depois).
    window hide(None)
    $ quick_menu = False
    $ cel_hora = u"08:44"
    show screen celular_conversa
    $ cel_msg("eu", u"sayori me responde, tá tudo bem?", u"08:44")
    $ renpy.pause(0.9, hard=True)
    $ cel_msg("eu", u"se for uma barata de novo, quem vai levar chinelada é tu", u"08:44")
    $ renpy.pause(0.9, hard=True)
    $ cel_msg("eu", u"tô indo aí", u"08:45")
    $ renpy.pause(1.6)
    hide screen celular_conversa
    window auto
    $ quick_menu = True

    stop music
    scene bg residential_day with wipeleft_scene
    play sound "sfx/run.ogg"
    "Por favor que seja uma barata. Será que aconteceu alguma coisa mesmo?"
    "Só de pensar nisso eu pulo da cama e saio correndo pra casa da Sayori."
    "Sem mochila. Com o uniforme todo amassado. Descalço."
    return


# ===========================================================================
# O celular dela, em cima da mesa. O relógio marca 08:58: a "noite" é da cabeça dele.
# ===========================================================================
label celular_dela:
    window hide(None)
    $ quick_menu = False
    $ cel_notifs = []
    show screen celular_bloqueio
    $ renpy.pause(0.8, hard=True)
    python:
        for quem, txt in [
            (u"Monika", u"Cadê você?? Abre em dois minutos!"),
            (u"Natsuki", u"se você tá matando aula pra namorar com aquele trouxa eu juro!"),
            (persistent.playername or u"Você", u"4 chamadas perdidas"),
            (u"Yuri", u"Desculpe incomodar. Está tudo bem com você?"),
            (u"Monika", u"Me responde logo, Sayori."),
        ]:
            renpy.sound.play("mod_assets/sfx/vibrar.ogg")
            store.cel_notifs.append((quem, txt))
            renpy.restart_interaction()
            renpy.pause(1.3, hard=True)
    $ renpy.pause()
    hide screen celular_bloqueio
    window auto
    $ quick_menu = True
    return
