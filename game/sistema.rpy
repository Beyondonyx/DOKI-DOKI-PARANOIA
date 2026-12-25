# sistema.rpy
# Romance, sanidade, calendario e o celular.

default tem_celular = False
default no_festival = False       # na manha do festival ninguem responde o celular
default dia = 1
default rom = {"sayori": 24, "natsuki": 12, "yuri": 10, "monika": 14}
default san = {"sayori": 44, "natsuki": 56, "yuri": 55, "monika": 58}
# A "armadilha" de cada uma: dependencia, orgulho, isolamento, perfeicao. O jogador nao ve.
default arm = {"sayori": 10, "natsuki": 0, "yuri": 10, "monika": 15}
# Erros graves com cada uma. No segundo, a rota boa dela fecha e nao volta. O jogador nao ve.
default erros = {"sayori": 0, "natsuki": 0, "yuri": 0, "monika": 0}
default dia_erro = {"sayori": 0, "natsuki": 0, "yuri": 0, "monika": 0}
default rede = []
default momentos = {"sayori": [], "natsuki": [], "yuri": [], "monika": []}
default diario = []
default vistos_hoje = []
default livres = {"sayori": 0, "natsuki": 0, "yuri": 0, "monika": 0}
default jogos_vistos = {}
default conversas = {"sayori": [], "natsuki": [], "yuri": [], "monika": [], "grupo": []}
default lidas = {"sayori": 0, "natsuki": 0, "yuri": 0, "monika": 0, "grupo": 0}
default cel_hora = u"15:40"
default hora_vista = (0, "")      # (dia, lugar) da ultima vez que o relogio andou
default nota = 0
default chegou = 0

default viva_quem = "sayori"
default viva_msgs = []
default viva_digita = False
default viva_gaveta = 0
default cel_escolha = -1     # qual resposta ele mandou na ultima conversa (0 = a primeira)
default cel_aba = "inicio"
default cel_foco = "sayori"

init -1 python:
    MENINAS = ["sayori", "natsuki", "yuri", "monika"]
    NOMES = {"sayori": u"Sayori", "natsuki": u"Natsuki", "yuri": u"Yuri", "monika": u"Monika", "grupo": u"Literature Club"}
    CORES = {"sayori": "#ff8f86", "natsuki": "#f06c9b", "yuri": "#8f7ae0", "monika": "#3f9d8b", "grupo": "#f06c9b"}
    SEMANA = [u"Sunday", u"Monday", u"Tuesday", u"Wednesday", u"Thursday", u"Friday", u"Saturday"]
    ULTIMO_DIA = 21

    def nome_dia(n):
        return tu(SEMANA[(n + 1) % 7])

    def lim(v):
        return max(0, min(100, v))

    def ja_era(g):
        return store.erros[g] >= 2

    def erra(g):
        """Um erro grave por dia, no maximo. O primeiro deixa um aviso no dia seguinte."""
        if store.dia_erro[g] == store.dia:
            return
        store.dia_erro[g] = store.dia
        store.erros[g] += 1
        if store.erros[g] == 1:
            store.ruim_amanha = g

    def mexe(g, r=0, s=0, a=0, grave=None):
        """Muda romance, sanidade e armadilha. A armadilha pesa na sanidade: subir ja custa, e cheia ela come o que era bom."""
        store.rom[g] = lim(store.rom[g] + r)
        if s > 0 and store.arm[g] > 70:
            s = s // 4
        elif s > 0 and store.arm[g] > 45:
            s = s // 2
        if a > 0:
            s -= a // 2 if a >= 8 else a // 3
        store.san[g] = lim(store.san[g] + s)
        # a armadilha enche devagar (metade); quem decide e a conta de erros graves
        store.arm[g] = lim(store.arm[g] + ((a + 1) // 2 if a > 0 else a))
        if grave or (grave is None and a >= 8):
            erra(g)
        if g not in store.vistos_hoje:
            store.vistos_hoje.append(g)
        # o rostinho dela com os coracoes (visual.rpy)
        gostou(g, r)

    def lembra(g, texto):
        texto = tr(texto)
        store.momentos[g].append((store.dia, texto))
        store.diario.append((store.dia, g, texto))

    def avisa_rede(chave):
        if chave not in store.rede:
            store.rede.append(chave)

    def san_mostrada(g):
        # O celular so sabe o que ela deixa ver.
        if g == "sayori":
            return max(store.san[g], 84 + (store.dia * 7) % 9)
        return store.san[g]

    def virar_dia():
        """Fecha o dia: quem ficou sozinha sente, e a armadilha pesa."""
        for g in MENINAS:
            # depender de uma pessoa so cansa todo dia, com ou sem ela por perto
            store.san[g] = lim(store.san[g] - store.arm[g] // 18)
            if g not in store.vistos_hoje:
                p = 4 if store.arm[g] > 50 else 2
                # quem tem mais gente em volta aguenta melhor um dia sozinha
                store.san[g] = lim(store.san[g] - max(0, p - len(store.rede) // 2))
                store.arm[g] = lim(store.arm[g] - 2)
        # as tres tambem gastam bateria todo dia; carinho repoe, sorte nao
        if store.dia >= 7:
            for g in ("natsuki", "yuri", "monika"):
                store.san[g] = lim(store.san[g] - (2 if g == "natsuki" else 1))
        # nenhuma escolha cura a Sayori: o que segura e ter gente por perto, todo dia
        if store.dia >= 8:
            store.san["sayori"] = lim(store.san["sayori"] + (2 if len(store.rede) >= 5 else (1 if len(store.rede) >= 4 else -3)))
        store.vistos_hoje = []
        store.dia += 1

    STATUS = {
        "sayori": [u"scrambled eggs are life", u"the sun's so pretty today!!", u"smiling :)", u"everything's great!! :) :) :)"],
        "natsuki": [u"don't call me. text me", u"vol. 12 came in!!!", u"busy", u"."],
        "yuri": [u"\"The house was breathing.\"", u"Reading.", u"Reading", u""],
        "monika": [u"Literature Club, room 3-B", u"Practicing!", u"I'll reply when I can.", u"Everything's under control."]}

    def status(g):
        if g not in store.san:
            return T(u"at work", u"no trabalho")
        if store.dia >= 4 and cai("status_" + g, 14):
            return T(*STATUS_RARO[g])
        v = store.san[g]
        i = 1 if v >= 75 else (0 if v >= 50 else (2 if v >= 28 else 3))
        return tu(STATUS[g][i])

    def rotulo_rom(v):
        for l, t in ((15, u"Acquaintances"), (32, u"Classmates"), (52, u"Friends"), (72, u"Really close"), (90, u"There's something there"), (101, u"Somebody just has to say it")):
            if v < l:
                return tu(t)

    def rotulo_san(v):
        for l, t in ((20, u"Almost out of battery"), (40, u"Draining fast"), (60, u"Tired"), (80, u"Doing okay"), (101, u"Fully charged")):
            if v < l:
                return tu(t)

    def cor_bat(v):
        return "barra_verde" if v >= 55 else ("barra_amarela" if v >= 28 else "barra_vermelha")

    _avs = {}
    def avatar(g, t=58):
        # Fotos prontas no dobro do tamanho: continuam nitidas em tela cheia.
        t = min((34, 46, 58, 74, 112), key=lambda q: abs(q - t))
        return Transform(UI + "av_" + g + "_" + str(t) + ".png", zoom=0.5)

    def coracao_cheio(v):
        """Coracao que enche de baixo para cima."""
        h = int(112 * (0.04 + 0.92 * int(v / 4.0) * 4 / 100.0))
        h = max(1, min(112, h))
        return im.Composite((120, 112), (0, 0), UI + "coracao_v.png", (0, 112 - h), im.Crop(UI + "coracao.png", (0, 112 - h, 120, h)))

    def bateria_cheia(v):
        h = max(4, int(83 * int(v / 4.0) * 4 / 100.0))
        return im.Composite((66, 110), (0, 0), UI + "bat.png", (10, 100 - h), im.Scale(UI + cor_bat(v) + ".png", 46, h))

    def novas(g):
        return max(0, len(store.conversas[g]) - store.lidas[g])

    def novas_todas():
        return sum(novas(g) for g in store.conversas)

    def abre_conversa(g):
        store.cel_foco = g
        store.cel_aba = "thread"
        store.lidas[g] = len(store.conversas[g])
        renpy.restart_interaction()

    def ir_aba(a):
        store.cel_aba = a
        renpy.restart_interaction()

    def treinar(n):
        renpy.call_in_new_context("jogar_treino", n)

    # ----- Conversas escritas como roteiro ---------------------------------------
    # s: n: y: m: fala de cada uma     eu: fala dele
    # ~ 2     "digitando..." por 2 segundos e desiste
    # x       apaga a ultima mensagem dela
    # foto 1  manda a foto de nuvem 1       audio 0:42   manda um audio
    # . 1.5   espera                        h 02:10      muda a hora
    # ? 9     pergunta com 9 segundos para responder
    #   > balao | o que sai de verdade (= repete) | efeitos | resposta // resposta
    #   - efeitos | o que ela faz se ele so visualizar
    # Efeitos: r+3 s-2 a+4 (de quem fala) ou r+3@n; n:chave (rede); m:texto (lembranca)
    LETRA = {"s": "sayori", "n": "natsuki", "y": "yuri", "m": "monika", "eu": "eu"}

    def le_roteiro(txt):
        out = []
        perg = None
        for l in txt.split(u"\n"):
            l = l.strip().replace(u":|", u":\x01")
            if not l:
                continue
            if l.startswith(u">") and perg is not None:
                # a carinha :| nao pode ser confundida com o separador
                p = [q.strip().replace(u"\x01", u"|") for q in l[1:].split(u"|")]
                while len(p) < 4:
                    p.append(u"")
                perg[2].append((p[0], p[0] if p[1] in (u"=", u"") else p[1], p[2], [q.strip() for q in p[3].split(u"//") if q.strip()]))
                continue
            if l.startswith(u"-") and perg is not None:
                p = [q.strip() for q in l[1:].split(u"|")]
                perg[3] = (p[0], [q.strip() for q in (p[1] if len(p) > 1 else u"").split(u"//") if q.strip()])
                continue
            perg = None
            if l.startswith(u"?"):
                perg = ["?", float(l[1:].strip() or 10), [], (u"r-2 s-2", [])]
                out.append(perg)
            else:
                out.append(l)
        return out

    def _efeito(txt, g):
        for p in txt.split(u" m:")[0].split():
            if p.startswith(u"n:"):
                avisa_rede(p[2:])
                continue
            if p.startswith(u"m:"):
                continue
            alvo = g
            if u"@" in p:
                p, q = p.split(u"@")
                alvo = LETRA[q]
            if alvo in store.rom:
                mexe(alvo, **{str(p[0]): int(p[1:])})
        if u"m:" in txt:
            lembra(g if g in store.rom else "sayori", txt.split(u"m:", 1)[1].strip())

    def _mais_um_min():
        h, m = [int(q) for q in store.cel_hora.split(u":")]
        m += 1
        store.cel_hora = u"%02d:%02d" % ((h + m // 60) % 24, m % 60)

    def _poe_msg(lado, tipo, valor):
        m = [lado, tipo, valor, store.cel_hora]
        store.conversas[store.viva_quem].append(m)
        store.viva_msgs.append(m)
        renpy.restart_interaction()

    def _linha_viva(l):
        if l[0] == u"~":
            store.viva_digita = True
            renpy.restart_interaction()
            renpy.pause(float(l[1:].strip() or 1.5))
            store.viva_digita = False
            renpy.restart_interaction()
            renpy.pause(0.9)
            return
        if l == u"x":
            for m in reversed(store.viva_msgs):
                if m[0] != "eu" and m[1] == "txt":
                    m[1], m[2] = "apagada", tu(u"message deleted")
                    break
            renpy.restart_interaction()
            renpy.pause(0.9)
            return
        if l[0] == u"*":
            renpy.pause(0.6)
            _poe_msg("sis", "sis", l[1:].strip())
            renpy.pause(1.8)
            return
        if l[0] == u".":
            renpy.pause(float(l[1:].strip() or 1.0))
            return
        if l.startswith(u"h "):
            store.cel_hora = l[2:].strip()
            return
        dono = store.viva_quem if store.viva_quem != "grupo" else "monika"
        if l.startswith(u"foto ") or l.startswith(u"audio "):
            t, v = l.split(u" ", 1)
            renpy.pause(0.8)
            renpy.sound.play(SOM + "recebe.ogg")
            _poe_msg(dono, str(t), v)
            if t == u"audio":
                renpy.pause(0.6)
                renpy.music.play("<from 24 to 34>bgm/5_monika.ogg", channel="music", loop=False, fadein=0.5, fadeout=0.5)
                renpy.pause(4.0)
            else:
                renpy.pause(1.0)
            return
        q, t = l.split(u":", 1)
        quem, t = LETRA[q.strip()], t.strip().replace(u"[player]", store.player or tu(u"you"))
        if quem == "eu":
            renpy.sound.play(SOM + "envia.ogg")
            _poe_msg("eu", "txt", t)
            _mais_um_min()
            renpy.pause(0.5)
        else:
            store.viva_digita = quem
            renpy.restart_interaction()
            renpy.pause(min(2.2, 0.55 + len(t) * 0.022))
            store.viva_digita = False
            renpy.sound.play(SOM + "recebe.ogg")
            _poe_msg(quem, "txt", t)
            renpy.pause(min(1.7, 0.45 + len(t) * 0.016))

    _viva = {"tela": None}      # a conversa que esta na tela agora (visual.rpy)

    def conversar(quem, chave):
        """Mostra uma conversa no celular, com os baloes para escolher."""
        store.cel_escolha = -1
        store.viva_quem = quem
        store.viva_msgs = list(store.conversas[quem][-3:])
        store.viva_digita = False
        store.cel_foco = quem
        _viva["tela"] = ConversaViva()
        renpy.sound.play(SOM + "notifica.ogg")
        renpy.show_screen("conversa_viva")
        renpy.pause(0.5)
        for p in le_roteiro((HISTORIAS_PT if persistent.idioma == "pt" else HISTORIAS_EN).get(chave) or HISTORIAS[chave]):
            if not isinstance(p, list):
                _linha_viva(p)
                continue
            store.viva_gaveta = alt_gaveta([o[0] for o in p[2]])
            renpy.restart_interaction()
            i = renpy.call_screen("baloes", ops=[o[0] for o in p[2]], tempo=p[1], alt=store.viva_gaveta)
            store.viva_gaveta = 0
            if i is None or i is True or i < 0:
                _poe_msg("sis", "sis", tu(u"seen"))
                ef, resp = p[3]
                _efeito(ef, quem)
                renpy.pause(1.4)
            else:
                store.cel_escolha = i
                b, sai, ef, resp = p[2][i]
                renpy.sound.play(SOM + "envia.ogg")
                _poe_msg("eu", "txt", sai.replace(u"[player]", store.player or tu(u"you")))
                _mais_um_min()
                _efeito(ef, quem)
                renpy.pause(0.7)
            for l in resp:
                _linha_viva(l)
        store.lidas[quem] = len(store.conversas[quem])
        store.viva_gaveta = alt_gaveta([], 0)
        renpy.restart_interaction()
        renpy.call_screen("fecha_conversa")
        store.viva_gaveta = 0
        renpy.sound.play(SOM + "fecha.ogg")
        renpy.hide_screen("conversa_viva")


# =============================================================================
# Telas
# =============================================================================
style ap_t:
    font "mod_assets/p/c5_texto.ttf"
    size 16
    color "#4a3b47"
    outlines []
    line_spacing 1

style ap_p is ap_t:
    size 14
    color "#9b8794"

style ap_h is ap_t:
    font "mod_assets/p/c5_titulo.ttf"
    size 20

style ap_b is ap_t:
    font "mod_assets/p/c5_titulo.ttf"
    size 17
    color "#ffffff"

transform ap_sobe:
    on show:
        yoffset 60 alpha 0.0
        easein 0.28 yoffset 0 alpha 1.0
    on hide:
        easeout 0.18 yoffset 40 alpha 0.0

transform ap_msg:
    alpha 0.0 yoffset 10
    easein 0.16 alpha 1.0 yoffset 0

transform ap_opcao(t=0.0):
    alpha 0.0 xoffset 40
    pause t
    easein 0.22 alpha 1.0 xoffset 0

transform ap_gaveta:
    alpha 0.0 yoffset 50
    easein 0.22 alpha 1.0 yoffset 0

transform ap_pisca(t=0.0):
    alpha 0.3
    pause t
    block:
        linear 0.35 alpha 1.0
        linear 0.35 alpha 0.3
        pause 0.3
        repeat

transform ap_tempo(t):
    xzoom 1.0
    linear t xzoom 0.0

# As telas do celular ficam em visual.rpy.

label jogar_treino(qual):
    $ mj_livre = True
    call jogar(qual)
    $ mj_livre = False
    return
