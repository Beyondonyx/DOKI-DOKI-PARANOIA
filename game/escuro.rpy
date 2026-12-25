# escuro.rpy
# O outro lado de cada minijogo. So do dia 5 em diante, so depois que ele ja reparou no segredo daquele jogo, e uma vez por partida.
# O jogo para, a musica some, o jogo dela vira outra coisa por uns dez segundos, e volta como se nada tivesse acontecido.
#
# Cada cena recebe (tela, r, t, e): t e o tempo dentro dela, e guarda o que ela precisar. Devolve True quando acabou.

default lado_visto = []         # os minijogos em que ele ja viu o outro lado

init 1 python:
    PRETO = "#0c0510"

    def _so_uma(e, k):
        if k in e:
            return False
        e[k] = True
        return True

    def _barulho(n, vol=0.5, loop=False):
        if renpy.loadable(n):
            renpy.music.set_volume(vol, channel="susto")
            renpy.music.play(n, channel="susto", loop=loop)

    # a letra de cada uma, a mesma dos poemas
    LETRA_MAO = {"sayori": ("gui/font/s1.ttf", 46), "natsuki": ("gui/font/n1.ttf", 42), "yuri": ("gui/font/y1.ttf", 46), "monika": ("gui/font/m1.TTF", 44)}

    def _recorta_c(n):
        return "mod_assets/p/c19_" + n

    def _tela(tela, r, n, a=1.0, x=0, y=0, z=1.0):
        """Uma imagem de tela inteira (1280x720), a partir do meio."""
        tela.poe(r, _recorta_c(n), 640 + x, 360 + y, 0.5, 0.5, z=z, a=a, fino=z != 1.0)

    def _mulher(tela, r, n, x, y, z=1.0, a=1.0):
        """O sprite ja na luz da cena, com a roupa que ela ta usando hoje."""
        tela.poe(r, _recorta_c(n + ("_b" if getattr(store, "casual", False) else "") + ".png"), x, y, 0.5, 0.0, z=z, a=a, fino=True)

    def _anda(tela, r, n, a, vel, t, y=0, larg=1920):
        """Uma camada que passa sem fim pro lado."""
        x = -(t * vel) % larg
        for k in (-1, 0):
            tela.poe(r, _recorta_c(n), x + k * larg, y, 0, 0, a=a)

    def _filme(tela, r, t, vin=1.0):
        """Por cima de tudo: as bordas escuras e o grao de filme."""
        _tela(tela, r, "vinheta.png", vin)
        _tela(tela, r, "grao%d.png" % (int(t * 11) * 3 % 4))

    # a musica de cada lado: a do proprio jogo estragada, ou a que o Davi mandou (Yuri). Os engasgos ja vem nos tempos das cenas
    def musica_lado(nome=None):
        try:
            if nome is None:
                renpy.music.stop(channel="lado", fadeout=0.4)
            else:
                renpy.music.set_volume({"pincel": 0.85, "cha": 0.85}.get(nome, 0.6), channel="lado")
                renpy.music.play("mod_assets/s2/" + nome + ".ogg", channel="lado", loop=False)
        except Exception:
            _log_erro_mod("erro na musica do lado escuro")

    def _frase(tela, r, s, t, y=340, tam=None, cor="#e9e2ea"):
        """Uma frase no meio, na letra dela, aparecendo aos poucos."""
        if t > 0:
            f, k = LETRA_MAO[tela.menina]
            if persistent.idioma == "pt" and tela.menina == "natsuki":
                f = "gui/font/m1.TTF"       # a letra dela nao tem acento
            k = tam or k
            n = int(t * 24) + 1
            tela.esc(r, s[:n], 640 - tela.mede(s, k, f)[0] / 2.0, y + (1 if int(t * 5) % 2 else 0), k, cor, 0.0, 0.5, f)

    def _escurece(tela, r, k):
        k = max(0.0, min(1.0, k))
        if k > 0.02:
            tela.ret(r, PRETO + "%02x" % min(255, int(k * 32) * 8), 0, 0, LARG, ALT)

    def _fim(tela, r, t, l):
        """A tela preta do final, com as frases: [(quando, frase)]"""
        tela.ret(r, "#08050b", 0, 0, LARG, ALT)
        for i, (q, s) in enumerate(l):
            _frase(tela, r, s, t - q, 360 if len(l) == 1 else (318 if len(l) == 2 else 284) + i * 76)
        _filme(tela, r, t, 0.8)

    def _suave(k):
        k = max(0.0, min(1.0, k))
        return k * k * (3 - 2 * k)

    # --- Sayori: a neblina. A ultima coisa que da pra ver e o laco ---
    # As cenas da Sayori refeitas. As antigas continuam na Dev > Historia
    def _c34(n):
        return "mod_assets/p/c34_" + n

    def _tela4(tela, r, n, a=1.0, z=1.0, y=0):
        tela.poe(r, _c34(n), 640, 360 + y, 0.5, 0.5, z=z, a=a, fino=z != 1.0 or y != 0)

    def _say(tela, r, n, x, y, z=1.0, a=1.0, casa=False):
        tela.poe(r, _c34(n + ("_b" if not casa and getattr(store, "casual", False) else "") + ".png"), x, y, 0.5, 0.0, z=z, a=a, fino=True)

    def _nevoa(tela, r, n, a, vel, t):
        x = -(t * vel) % 1920
        for k in (-1, 0):
            tela.poe(r, _c34(n), x + k * 1920, 0, 0, 0, a=a)

    def lado_nuvens(tela, r, t, e):
        if dev("sayori") == "antigo":
            return lado_nuvens_antigo(tela, r, t, e)
        if t > 13.2 and e.get("pego") is None:
            return ato_nuvens(tela, r, t - 13.2, e)
        if _so_uma(e, "som"):
            _barulho("mod_assets/sfx/zumbido.ogg", 0.3, True)
        if t >= 9.0:
            if _so_uma(e, "cala"):
                renpy.music.stop(channel="susto")
            _fim(tela, r, t, [(9.6, T(u"She was waving the whole time.", u"Ela tava acenando o tempo todo."))])
            return False
        # o fim de tarde esfria, a neblina passa na frente dela, e so o laco continua vermelho
        frio = _suave((t - 1.2) / 2.4)
        _tela4(tela, r, "lago_sol.jpg", z=1.04 + 0.006 * t)
        _tela4(tela, r, "lago_frio.jpg", frio, z=1.04 + 0.006 * t)
        _nevoa(tela, r, "nevoa0.png", 0.75 * _suave((t - 1.6) / 2.4), 26, t + 9)
        x, y, z = 640, 74 + 10 * _suave(t / 8.0), 0.98 - 0.012 * t
        some = 1.0 - _suave((t - 4.6) / 2.0)
        _say(tela, r, "lago_sol_say", x, y, z)
        _say(tela, r, "lago_frio_say", x, y, z, frio)
        _nevoa(tela, r, "nevoa1.png", 0.9 * _suave((t - 2.8) / 2.6), 48, t + 30)
        _tela4(tela, r, "neblina.jpg", 0.96 * (1.0 - some))
        _nevoa(tela, r, "nevoa2.png", 0.9 * _suave((t - 3.8) / 2.6), 80, t + 50)
        tela.poe(r, _recorta_c("laco.png"), x, y, 0.5, 0.0, z=z, a=_suave((t - 3.4) / 1.2) * (1.0 - _suave((t - 7.8) / 1.0)), fino=True)
        if t > 2.0:
            h = int(t * 980) % 720
            for q in (h - 720, h):
                tela.poe(r, _recorta_c("chuva.png"), 0, q, 0, 0, a=0.6 * _suave((t - 2.0) / 2.0))
        _filme(tela, r, t, 0.8)
        s = T(u"Find: the sun", u"Acha: o sol") if t < 3.0 else T(u"Find: Sayori", u"Acha: a Sayori")
        tela.esc(r, s, 641, 63, 40, "#1a1020", 0.5, 0.5, "gui/font/s1.ttf", a=0.6)
        tela.esc(r, s, 640, 61, 40, "#fff6ea", 0.5, 0.5, "gui/font/s1.ttf")
        _escurece(tela, r, max(1.0 - t / 0.5, (t - 7.9) / 1.1))
        return False

    def lado_nuvens_antigo(tela, r, t, e):
        if t > 13.2 and e.get("pego") is None:
            return ato_nuvens(tela, r, t - 13.2, e)
        if _so_uma(e, "som"):
            _barulho("mod_assets/sfx/zumbido.ogg", 0.3, True)
        if t < 9.0:
            _tela(tela, r, "lago.jpg", z=1.04 + 0.008 * t)
            k = _suave(t / 8.0)
            z = 0.78 - 0.36 * k
            x, y = 560 - 120 * k, 40 + 215 * k
            _mulher(tela, r, "sayori_nevoa", x, y, z, 1.0 - _suave((t - 4.4) / 2.6))
            _anda(tela, r, "nevoa0.png", 0.35 + 0.65 * _suave(t / 3.5), 26, t + 9)
            _anda(tela, r, "nevoa1.png", _suave((t - 1.8) / 3.6), 44, t + 30)
            _tela(tela, r, "neblina.jpg", 0.80 * _suave((t - 3.4) / 3.6))
            _anda(tela, r, "nevoa2.png", _suave((t - 3.6) / 3.0), 70, t + 50)
            # so o laco atravessa a neblina
            tela.poe(r, _recorta_c("laco.png"), x, y, 0.5, 0.0, z=z, a=0.9 * _suave((t - 3.8) / 1.5) * (1.0 - _suave((t - 7.6) / 1.2)), fino=True)
            if t > 2.2:
                h = int(t * 980) % 720
                a = 0.6 * _suave((t - 2.2) / 2.0)
                for q in (h - 720, h):
                    tela.poe(r, _recorta_c("chuva.png"), 0, q, 0, 0, a=a)
            _filme(tela, r, t)
            s = T(u"Find: the sun", u"Acha: o sol") if t < 3.0 else T(u"Find: Sayori", u"Acha: a Sayori")
            tela.esc(r, s, 640, 60, 32, "#2b2a33" if t < 4.2 else "#d8d6e0", 0.5, 0.5, "gui/font/s1.ttf")
            _escurece(tela, r, (t - 7.8) / 1.2)
            return False
        if _so_uma(e, "cala"):
            renpy.music.stop(channel="susto")
        _fim(tela, r, t, [(9.6, T(u"She was waving the whole time.", u"Ela tava acenando o tempo todo."))])
        return False

    # --- Sayori: o corredor. As luzes apagam e ela vai ficando la no fundo ---
    def lado_atrasados(tela, r, t, e):
        if dev("sayori") == "antigo":
            return lado_atrasados_antigo(tela, r, t, e)
        if t > 14.4 and e.get("pego") is None:
            return ato_atrasados(tela, r, t - 14.4, e)
        if _so_uma(e, "som"):
            _barulho("sfx/run.ogg", 0.6, True)
        if t >= 9.2:
            if _so_uma(e, "cala"):
                renpy.music.stop(channel="susto")
            _fim(tela, r, t, [(9.6, T(u"You got there on time.", u"Tu chegou na hora.")), (11.4, T(u"Nobody asked where she was.", u"Ninguém perguntou dela."))])
            return False
        # ele continua andando pra frente e ela vai ficando. A cada luz que apaga, o rosto dela muda
        k = _suave(t / 8.4)
        pulo = 5 * abs(math.sin(t * 7.0)) * (1 - 0.6 * k)
        z = 1.05 + 0.035 * t
        azul, noite = _suave((t - 2.6) / 0.25), _suave((t - 4.9) / 0.25)
        fim = _suave((t - 7.0) / 0.3)
        _tela4(tela, r, "cor_sol.jpg", 1.0, z, pulo)
        _tela4(tela, r, "cor_azul.jpg", azul, z, pulo)
        _tela4(tela, r, "cor_noite.jpg", noite, z, pulo)
        for q in (2.6, 4.9, 7.0):
            if t > q and _so_uma(e, "l%s" % q):
                renpy.sound.play(SOM + "clica.ogg")
        x, y, zz = 560 - 300 * k, 60 + 60 * k + pulo * 1.4, 1.02
        if noite < 1.0:
            _say(tela, r, "cor_sol_say", x, y, zz)
            _say(tela, r, "cor_azul_say", x, y, zz, azul)
        if noite > 0:
            _say(tela, r, "cor_noite_say", x, y, zz, noite)
        _tela(tela, r, "vinheta.png", 0.5 * noite)
        _escurece(tela, r, 0.62 * fim)
        tela.poe(r, _c32("base.png"), 0, 540, 0, 0)
        _filme(tela, r, t, 0.8)
        l = [(0.0, u"go ahead! i'll catch up!", u"vai na frente! já te alcanço!"), (2.6, u"go ahead! i'll catch up", u"vai na frente! já te alcanço"), (4.9, u"go ahead", u"vai na frente"), (7.0, u"go", u"vai")]
        i = len([c for c in l if c[0] <= t]) - 1
        tela.esc(r, T(l[i][1], l[i][2]), 640, 676, (50, 44, 38, 32)[i], "#f4ecf2", 0.5, 0.5, "gui/font/s1.ttf", a=(1.0, 0.95, 0.85, 0.75)[i])
        _escurece(tela, r, max(1.0 - t / 0.5, (t - 8.4) / 0.8))
        return False

    def lado_atrasados_antigo(tela, r, t, e):
        if t > 14.4 and e.get("pego") is None:
            return ato_atrasados(tela, r, t - 14.4, e)
        if _so_uma(e, "som"):
            _barulho("sfx/run.ogg", 0.6, True)
        if t < 9.2:
            k = _suave(t / 8.4)
            pulo = 5 * abs(math.sin(t * 9.0)) * (1 - 0.4 * k)
            _tela(tela, r, "corredor.jpg", y=pulo, z=1.05 + 0.02 * t)
            z = 0.80 * (1 - k) ** 1.5 + 0.035
            _mulher(tela, r, "sayori_noite", 690 - 70 * (1 - k), 352 - 330 * z + pulo, z)
            # apaga em tres vezes
            esc = 0.0
            for q, v in ((2.6, 0.38), (4.9, 0.34), (7.0, 0.28)):
                if t > q and not (q + 0.10 < t < q + 0.17):
                    esc += v
                    if _so_uma(e, "l%s" % q):
                        renpy.sound.play(SOM + "clica.ogg")
            _tela(tela, r, "corredor_fim.jpg", min(0.95, esc), y=pulo, z=1.05 + 0.02 * t)
            if esc > 0.6:
                _mulher(tela, r, "sayori_noite", 690 - 70 * (1 - k), 352 - 330 * z + pulo, z, 0.55)
            _filme(tela, r, t)
            l = [(0.0, u"go ahead! i'll catch up!", u"vai na frente! já te alcanço!"), (2.6, u"go ahead! i'll catch up", u"vai na frente! já te alcanço"), (4.9, u"go ahead", u"vai na frente"), (7.0, u"go", u"vai")]
            i = len([c for c in l if c[0] <= t]) - 1
            tela.esc(r, T(l[i][1], l[i][2]), 640, 620, (46, 38, 30, 22)[i], "#dfe3f5", 0.5, 0.5, "gui/font/s1.ttf", a=(1.0, 0.9, 0.7, 0.6)[i])
            _escurece(tela, r, (t - 8.2) / 1.0)
            return False
        if _so_uma(e, "cala"):
            renpy.music.stop(channel="susto")
        _fim(tela, r, t, [(9.6, T(u"You got there on time.", u"Tu chegou na hora.")), (11.4, T(u"Nobody asked where she was.", u"Ninguém perguntou dela."))])
        return False

    # --- Natsuki: a cozinha. Aqui ele tem que ficar parado de verdade ---
    # As cenas da Natsuki refeitas. As antigas continuam na Dev > Historia
    def _c32(n):
        return "mod_assets/p/c32_" + n

    def _tela3(tela, r, n, a=1.0, z=1.0):
        tela.poe(r, _c32(n), 640, 360, 0.5, 0.5, z=z, a=a, fino=z != 1.0)

    def _nat(tela, r, n, x, y, z=1.0, a=1.0):
        tela.poe(r, _c32(n + ("_b" if getattr(store, "casual", False) else "") + ".png"), x, y, 0.5, 0.0, z=z, a=a, fino=True)

    def _ele(tela, r, x, y, z, a=1.0, sombra=False):
        tela.poe(r, _c32("ele_sombra.png" if sombra else "ele.png"), x, y, 0.5, 0.0, z=z, a=a, fino=True)

    def _poeira(tela, r, t, a):
        y = (t * 9) % 720
        for q in (y - 720, y):
            tela.poe(r, _c32("po.png"), 0, q, 0, 0, a=a)

    def _cozinha(tela, r, t, luz, ele, face, bolo=True, treme=0.0, x_ele=0):
        """A cozinha: o fundo, ele na porta, ela perto da camera e o tampo da mesa na frente."""
        z = 1.03 + 0.0015 * t
        _tela3(tela, r, "cozinha.jpg", z=z)
        _tela3(tela, r, "cozinha_luz.jpg", luz, z=z)
        if luz > 0.1:
            _poeira(tela, r, t, 0.5 * luz)
        if ele > 0:
            _ele(tela, r, 1100 + x_ele, 128, 0.78, ele)
        x = 375 + treme
        if luz < 1.0:
            _nat(tela, r, face if face != "nat_fecha" else "nat_noite", x, 66)
        if luz > 0:
            _nat(tela, r, "nat_luz" if face != "nat_fecha" else "nat_fecha", x, 66, 1.0, luz)
        tela.poe(r, _c32("mesa.png"), 0, 596, 0, 0)
        if bolo:
            tela.poe(r, _c32("bolo_noite.png"), 700, 640, 0.5, 1.0, z=0.44, fino=True)
            tela.poe(r, _c32("bolo_luz.png"), 700, 640, 0.5, 1.0, z=0.44, a=luz, fino=True)
        _filme(tela, r, t, 0.75)

    def lado_confeitaria(tela, r, t, e):
        if dev("natsuki") == "antigo":
            return lado_confeitaria_antigo(tela, r, t, e)
        if t > 12.4 and e.get("pego") is None:
            return ato_confeitaria(tela, r, t - 12.4, e)
        if _so_uma(e, "som"):
            _barulho("sfx/closet-open.ogg", 0.7)
            e["p"] = None
            e["anda"] = 0.0
        pego = e.get("pego")
        if pego is not None:
            q = t - pego
            _fim(tela, r, q, [(1.0, T(u"he heard that.", u"ele ouviu.")), (2.8, T(u"stay here. he's only mad at me.", u"fica aqui. ele só tá bravo comigo.")), (6.6, T(u"...it got quiet. quiet is worse.", u"...ficou quieto. quieto é pior."))])
            return q > 10.6
        p = (tela.mx, tela.my)
        if e["p"] is not None and 3.0 < t < 8.4:
            e["anda"] += math.hypot(p[0] - e["p"][0], p[1] - e["p"][1])
        e["p"] = p
        if 3.0 < t < 8.4 and (e["anda"] > 70 or e.get("mexeu")):
            e["pego"] = t
            musica_lado()
            _barulho("sfx/closet-close.ogg", 1.0)
            return False
        e["mexeu"] = False
        luz = _suave((t - 1.5) / 1.4) * (1.0 - _suave((t - 8.6) / 0.4))
        k = _suave((t - 3.2) / 2.0)
        # ele entra andando, para na porta e fica olhando. Ela fecha o olho
        treme = math.sin(t * 38) * 1.6 if 3.4 < t < 8.6 else 0
        _cozinha(tela, r, t, luz, luz if t > 3.2 else 0.0, "nat_fecha" if 4.7 < t < 8.8 else "nat_noite", treme=treme, x_ele=330 * (1 - k))
        if t < 1.6:
            _frase(tela, r, T(u"shh.", u"shh."), t - 0.4, 676)
        elif t < 9.4:
            _frase(tela, r, T(u"don't move.", u"não te mexe."), t - 1.7, 676)
        else:
            _frase(tela, r, T(u"...okay. he went to bed.", u"...tá. ele foi dormir."), t - 9.4, 676)
        return False

    def lado_confeitaria_antigo(tela, r, t, e):
        if t > 12.4 and e.get("pego") is None:
            return ato_confeitaria(tela, r, t - 12.4, e)
        if _so_uma(e, "som"):
            _barulho("sfx/closet-open.ogg", 0.7)
            e["p"] = None
            e["anda"] = 0.0
        pego = e.get("pego")
        if pego is not None:
            q = t - pego
            _fim(tela, r, q, [(1.0, T(u"he heard that.", u"ele ouviu.")), (2.8, T(u"stay here. he's only mad at me.", u"fica aqui. ele só tá bravo comigo.")), (6.6, T(u"...it got quiet. quiet is worse.", u"...ficou quieto. quieto é pior."))])
            return q > 10.6
        p = (tela.mx, tela.my)
        if e["p"] is not None and 3.0 < t < 8.4:
            e["anda"] += math.hypot(p[0] - e["p"][0], p[1] - e["p"][1])
        e["p"] = p
        if 3.0 < t < 8.4 and (e["anda"] > 70 or e.get("mexeu")):
            e["pego"] = t
            musica_lado()
            _barulho("sfx/closet-close.ogg", 1.0)
            return False
        e["mexeu"] = False
        luz = _suave((t - 1.5) / 1.4) * (1.0 - _suave((t - 8.6) / 0.4))
        _tela(tela, r, "cozinha.jpg")
        _tela(tela, r, "cozinha_luz.jpg", luz)
        # a sombra dele entra, para, e fica olhando
        s = _suave((t - 3.2) / 2.2)
        if t < 9.0 and s > 0:
            tela.poe(r, _recorta_c("sombra.png"), 1620 - 510 * s + 3 * math.sin(t * 1.3), 52 + 3 * math.sin(t * 2.1), 0.5, 0.0, z=0.88, a=luz * 0.95, fino=True)
        treme = math.sin(t * 38) * 1.6 if 3.4 < t < 8.6 else 0
        _mulher(tela, r, "natsuki_noite", 330 + treme, 150, 0.86)
        _mulher(tela, r, "natsuki_luz", 330 + treme, 150, 0.86, luz * (1 - 0.55 * s))
        _filme(tela, r, t)
        if t < 1.6:
            _frase(tela, r, T(u"shh.", u"shh."), t - 0.4, 640)
        elif t < 9.4:
            _frase(tela, r, T(u"don't move.", u"não te mexe."), t - 1.7, 640)
        else:
            _frase(tela, r, T(u"...okay. he went to bed.", u"...tá. ele foi dormir."), t - 9.4, 640)
        return False

    # --- Natsuki: a estante ---
    LIVROS = [(150, 160), (218, 177), (276, 201), (349, 161), (420, 187), (475, 162), (525, 190), (583, 182), (651, 177), (718, 180), (788, 206), (853, 183), (905, 209), (959, 180), (1017, 207)]

    LIVROS2 = [(112, 174), (182, 173), (252, 161), (321, 143), (378, 143), (454, 154), (530, 202), (607, 156), (682, 132), (758, 116), (833, 162), (899, 162), (964, 142), (1020, 182), (1087, 153)]

    def lado_estante(tela, r, t, e):
        if dev("natsuki") == "antigo":
            return lado_estante_antigo(tela, r, t, e)
        if t > 14.8 and e.get("pego") is None:
            return ato_estante(tela, r, t - 14.8, e)
        if t < 9.6:
            _tela3(tela, r, "estante.jpg")
            ordem = (2, 12, 5, 0, 9, 14, 3, 8, 11, 1, 13, 4, 10, 6)
            for i, (x, y) in enumerate(LIVROS2):
                some = 8.5 if i == 7 else 1.0 + 0.44 * ordem.index(i)
                q = (t - some) / 0.26
                if q < 1:
                    # alguem puxa pra cima e leva
                    s = max(0.0, q)
                    dx = math.sin(t * 40) * 1.4 if i == 7 and 7.4 < t < 8.5 else 0
                    tela.poe(r, _c32("liv%02d.png" % i), x + dx, y - 70 * s * s, 0.0, 0.0, a=1.0 - s, fino=0 < s or dx != 0)
                if q > 0 and _so_uma(e, "b%d" % i):
                    _barulho("sfx/pageflip.ogg", 0.9)
            # a sombra dele vem chegando por cima da estante, ate cobrir o dela
            k = _suave((t - 0.6) / 8.0)
            _ele(tela, r, 1330 - 660 * k + 12 * math.sin(t * 2.6), 40 - 90 * k, 1.05 + 0.75 * k, 0.45 + 0.35 * k, True)
            _poeira(tela, r, t, 0.35)
            _filme(tela, r, t, 0.8)
            _escurece(tela, r, max(1.0 - t / 0.5, (t - 9.0) / 0.6))
            return False
        _fim(tela, r, t, [(10.0, T(u"he found the last one.", u"ele achou o último.")), (11.8, T(u"it's fine. i know them by heart.", u"tudo bem. eu sei de cor."))])
        return False

    def lado_estante_antigo(tela, r, t, e):
        if t > 14.8 and e.get("pego") is None:
            return ato_estante(tela, r, t - 14.8, e)
        if t < 9.6:
            _tela(tela, r, "estante.jpg")
            ordem = (2, 12, 5, 0, 9, 14, 3, 8, 11, 1, 13, 4, 10, 6)
            for i, (x, y) in enumerate(LIVROS):
                some = 8.5 if i == 7 else 1.0 + 0.44 * ordem.index(i)
                q = (t - some) / 0.22
                if q < 1:
                    # alguem puxa pra cima e leva
                    s = max(0.0, q)
                    tela.poe(r, _recorta_c("liv%02d.png" % i), x + 28, y - 46 * s * s, 0.0, 0.0, a=1.0 - s, fino=0 < s)
                if q > 0 and _so_uma(e, "b%d" % i):
                    _barulho("sfx/pageflip.ogg", 0.9)
            # a luz vai fechando nela
            _tela(tela, r, "vinheta.png", _suave((t - 2.0) / 5.0))
            _filme(tela, r, t)
            _escurece(tela, r, (t - 9.0) / 0.6)
            return False
        _fim(tela, r, t, [(10.0, T(u"he found the last one.", u"ele achou o último.")), (11.8, T(u"it's fine. i know them by heart.", u"tudo bem. eu sei de cor."))])
        return False

    # --- Yuri: o papel, na letra dela, ate a tinta tomar conta ---
    def lado_pincel(tela, r, t, e):
        if t > 14.8 and e.get("pego") is None:
            return ato_pincel(tela, r, t - 14.8, e)
        if _so_uma(e, "som"):
            q = _alea.Random(11)
            e["m"] = [(q.uniform(60, 1220), q.uniform(40, 680), q.uniform(0, 1.9), q.randint(0, 2), q.randint(0, 359)) for i in range(17)]
        if t < 9.0:
            _tela(tela, r, "papel.jpg")
            a, b, c = T(u"Good morning. How are you? I'm fine.", u"Bom dia. Tudo bem? Tudo."), T(u"I'm fine. I'm fine. I'm fine. I'm fine.", u"Tudo. Tudo. Tudo. Tudo. Tudo. Tudo."), T(u"don't look at me don't look at me", u"não olha pra mim não olha pra mim")
            f = "gui/font/y1.ttf"
            for i in range(16):
                q = t - 0.3 - 5.0 * (i / 16.0) ** 0.62
                if q <= 0:
                    continue
                s = a if i < 5 else (b if i < 10 else c)
                tam = 27 + (i * 7 % 5) + (4 if i > 9 else 0)
                x, y = 70 + (i * 61 % 90), 44 + i * 43
                k = max(1, int(1120 / tela.mede(s + u"  ", tam, f)[0]))
                s = u"   ".join([s] * k)
                tela.esc(r, s[:int(q * (40 + i * 14)) + 1], x, y, tam, "#2a1f3d", 0.0, 0.5, f, a=0.92)
            for i, (x, y, em, n, g) in enumerate(e["m"]):
                q = (t - 5.2 - em) / 1.5
                if q > 0:
                    tela.poe(r, _recorta_c("tinta%d.png" % n), x, y, z=1.15 * freia(q), g=g, fino=True)
            _filme(tela, r, t, 0.8)
            _escurece(tela, r, (t - 7.8) / 1.0)
            return False
        if _so_uma(e, "cala"):
            renpy.music.stop(channel="susto")
        _fim(tela, r, t, [(9.4, T(u"I practiced for nine hours.", u"Eu ensaiei nove horas.")), (11.4, T(u"You said hi and I forgot how to talk.", u"Tu falou oi e eu esqueci como se fala."))])
        return False

    # --- Yuri: o cha ---
    SOMBRAS = ("sayori", "natsuki", "monika")      # quem ta olhando pra Yuri

    def _sombra(tela, r, g, x, y, z, a):
        tela.poe(r, "mod_assets/p/c30_sombra_" + g + ".png", x, y, 0.5, 0.0, z=z, a=a, fino=True)

    def lado_cha(tela, r, t, e):
        if t > 14.4 and e.get("pego") is None:
            return ato_cha(tela, r, t - 14.4, e)
        if t < 8.6:
            bate = max(0.0, math.sin(t * (3.0 + t * 0.5))) ** 6
            z = 1.04 + 0.018 * t + 0.012 * bate
            _tela(tela, r, "clube.jpg", z=z)
            # primeiro os de tras, depois ela, depois os da frente
            for fila in (0, 1):
                if fila:
                    _mulher(tela, r, "yuri_cha", 640 + (math.sin(t * 34) * 1.4 if t > 4 else 0), 74, 0.86 + 0.012 * t)
                for i in range(14):
                    if (i >= 6) != bool(fila):
                        continue
                    q = _suave((t - 0.5 - i * 0.40) / 1.8)
                    if q <= 0:
                        continue
                    l = -1 if i % 2 else 1
                    if fila and i > 9:
                        continue
                    if fila:
                        x, y, zz = 640 + l * (640 - (i - 6) // 2 * 105 + 220 * (1 - q) - 12 * t), 250 - (i * 37 % 60), 0.98
                    else:
                        x, y, zz = 640 + l * (190 + i // 2 * 165 + 60 * (1 - q)), 170 + (i * 29 % 40), 0.72
                    # as tres do clube, sempre as mesmas, cada vez mais
                    _sombra(tela, r, SOMBRAS[(i + (i // 3 if not fila else 1)) % 3], x, y + (0 if fila else -40), zz + (0.12 if fila else 0.10), q * (1.0 if fila else 0.95))
            _filme(tela, r, t)
            _tela(tela, r, "vinheta.png", 0.35 + 0.65 * bate)
            n = int(1 + t) if t < 3.0 else int(4 + (t - 3.0) ** 3 * 5)
            f = "gui/font/y1.ttf"
            tela.esc(r, u"%d" % n, 640, 60, 60, "#efe6ff", 0.5, 0.5, f)
            l = [(210, 170, u"is she always like that", u"ela é sempre assim"), (1060, 150, u"don't look now", u"não olha agora"), (250, 330, u"she's talking to herself", u"ela tá falando sozinha"),
                 (1040, 350, u"who invited her", u"quem chamou ela"), (180, 500, u"so weird", u"que estranha"), (1090, 540, u"she's counting", u"ela tá contando"), (640, 640, u"she can hear us", u"ela tá ouvindo a gente")]
            for i, (x, y, a, b) in enumerate(l):
                q = t - 2.0 - i * 0.7
                if q > 0:
                    tela.esc(r, T(a, b), x + 3 * math.sin(t * 1.7 + i), y, 32 + i, "#d5c2f2", 0.5, 0.5, f, a=min(0.9, q * 1.6))
            _escurece(tela, r, (t - 7.8) / 0.8)
            return False
        if _so_uma(e, "cala"):
            renpy.music.stop(channel="susto")
        _fim(tela, r, t, [(9.2, T(u"Nobody had said a word.", u"Ninguém tinha falado nada.")), (11.2, T(u"She never stopped hearing it.", u"Ela nunca parou de ouvir."))])
        return False

    # --- Monika: a noite inteira na sala, ate amanhecer ---
    TOMADAS = [(1, u"22:10"), (2, u"22:14"), (9, u"22:51"), (27, u"23:58"), (64, u"01:30"), (118, u"02:47"), (203, u"04:05"), (311, u"05:16"), (412, u"05:58")]

    # a cena nova: ela percebe que ta dentro de um jogo. A antiga (as tentativas) continua na Dev > Historia
    def lado_piano(tela, r, t, e):
        if dev("piano") == "antigo":
            return lado_piano_antigo(tela, r, t, e)
        if t > 14.8 and e.get("pego") is None:
            return ato_piano(tela, r, t - 14.8, e)
        if t >= 9.6:
            if _so_uma(e, "cala"):
                renpy.music.stop(channel="susto")
            _fim(tela, r, t, [(10.0, T(u"It's a game.", u"É um jogo.")), (11.8, T(u"And somebody's playing.", u"E tem alguém jogando."))])
            return False
        # a sala encolhe ate virar um desenho pendurado no preto
        k = _suave((t - 6.0) / 1.5)
        tela.ret(r, "#050308", 0, 0, LARG, ALT)
        z = 1.03 - 0.70 * k
        x, y = 640 + 350 * k, 360 - 130 * k
        if k > 0:
            w, h = 1280 * z + 8, 720 * z + 8
            tela.ret(r, "#8f8aa8", x - w / 2, y - h / 2, w, h)
        tela.poe(r, _recorta_c("sala_noite.jpg"), x, y, 0.5, 0.5, z=z, fino=True)
        if t > 6.0 and _so_uma(e, "encolhe"):
            _barulho("sfx/glitch2.ogg", 0.3)
        # os alvos do minijogo continuam ali, apertando sozinhos
        a = _suave((t - 0.3) / 0.6) * (1.0 - _suave((t - 3.0) / 0.5))
        if a > 0:
            for i, (ax, ay) in enumerate(tela.ALVOS):
                on = t > 0.9 and int(t * 5) * 3 % 4 == i
                tela.poe(r, ("alvo_on_%d" if on else "alvo_%d") % i, ax, ay, z=1.08 if on else 1.0, a=a)
                tela.poe(r, "tecla", ax, ay + 86, z=0.86, a=a)
                tela.esc(r, u"DFJK"[i], ax, ay + 82, 25, TINTA, 0.5, 0.5, F_TIT, a=a)
        if t < 5.9:
            _mulher(tela, r, "monika_noite", 640, 60, 0.86)
        else:
            _mulher2(tela, r, "monika_oca", 640 - 180 * k, 60, 0.86 + 0.03 * k)
        # a nota dela, em cima da cabeca
        n = _suave((t - 3.4) / 0.5) * (1.0 - _suave((t - 6.0) / 0.4))
        if n > 0:
            if _so_uma(e, "nota"):
                renpy.sound.play(SOM + "pop.ogg")
            v = int(tela.nota) if t < 4.9 else renpy.random.randint(10, 99)
            tela.esc(r, T(u"SCORE %d", u"NOTA %d") % v, 640, 38, 40, "#ffffff", 0.5, 0.5, F_TIT, a=n)
        _filme(tela, r, t)
        _falas(tela, r, t, [(0.9, 3.2, T(u"Who's pressing these?", u"Quem tá apertando isso?")), (3.8, 6.0, T(u"There's a number over my head.", u"Tem um número em cima da minha cabeça.")), (7.0, 9.3, T(u"The room is just a picture.", u"A sala é só um desenho."))], 664)
        _escurece(tela, r, max(1.0 - t / 0.5, (t - 9.1) / 0.5))
        return False

    def lado_piano_antigo(tela, r, t, e):
        if t > 14.8 and e.get("pego") is None:
            return ato_piano(tela, r, t - 14.8, e)
        if t < 9.6:
            i = min(len(TOMADAS) - 1, int(t / 1.0))
            q = t - i
            if _so_uma(e, "t%d" % i):
                _barulho("sfx/glitch%d.ogg" % (1 + i % 3), 0.10 + 0.03 * i)
            dia = _suave((t - 5.6) / 3.0)
            _tela(tela, r, "sala_noite.jpg", z=1.03)
            _tela(tela, r, "sala_dia.jpg", dia, z=1.03)
            # as vezes anteriores continuam ali
            for j in range(min(5, i), 0, -1):
                for l in (-1, 1):
                    _mulher(tela, r, "monika_noite", 640 + l * j * 118, 66 + j * 4, 0.84 - 0.012 * j, (0.50 - 0.08 * j) * (1 - 0.5 * dia))
            _mulher(tela, r, "monika_noite", 640, 60, 0.86)
            _mulher(tela, r, "monika_dia", 640, 60, 0.86, dia)
            _filme(tela, r, t)
            f = "gui/font/m1.TTF"
            tela.esc(r, T(u"Take %d", u"Tentativa %d") % TOMADAS[i][0], 640, 52, 46, "#f1edf7", 0.5, 0.5, f)
            tela.esc(r, TOMADAS[i][1], 1130, 52, 34, "#f1edf7", 0.5, 0.5, f, a=0.8)
            tela.esc(r, T(u"Again. From the top.", u"De novo. Do começo."), 640, 655, 38, "#f1edf7", 0.5, 0.5, f, a=min(1.0, 0.3 + q * 2))
            # cada tentativa comeca com um corte
            if q < 0.12 and i:
                _escurece(tela, r, 1.0 - q / 0.12)
            _escurece(tela, r, (t - 9.0) / 0.6)
            return False
        if _so_uma(e, "cala"):
            renpy.music.stop(channel="susto")
        _fim(tela, r, t, [(10.0, T(u"Perfect.", u"Perfeito.")), (11.8, T(u"There was nobody left to hear it.", u"Não tinha mais ninguém pra ouvir."))])
        return False

    # --- Monika: o debate. Os bilhetes de todo mundo, na letra de cada um ---
    PEDIDOS = [(u"can you do this?", u"você faz isso?"), (u"is it ready?", u"tá pronto?"), (u"you're so good at this!", u"você é tão boa nisso!"), (u"Monika!", u"Monika!"),
               (u"it's easy for you", u"pra você é fácil"), (u"where's the list?", u"cadê a lista?"), (u"just one more thing", u"só mais uma coisa"), (u"Monika?", u"Monika?"),
               (u"you never get tired", u"você nunca cansa"), (u"smile!", u"sorri!"), (u"can you stay late?", u"pode ficar até tarde?"), (u"counting on you", u"a gente conta com você"),
               (u"don't stop", u"não para"), (u"Monika", u"Monika"), (u"don't stop", u"não para"), (u"don't stop", u"não para"), (u"don't stop", u"não para"), (u"don't stop", u"não para")]

    def lado_debate(tela, r, t, e):
        if t > 13.4 and e.get("pego") is None:
            return ato_debate(tela, r, t - 13.4, e)
        if t < 9.0:
            _tela(tela, r, "clube_morno.jpg", z=1.03 + 0.008 * t)
            _mulher(tela, r, "monika_ok", 640, 64, 0.88)
            q = _alea.Random(21)
            fs = ("gui/font/s1.ttf", "gui/font/n1.ttf" if persistent.idioma != "pt" else "gui/font/s1.ttf", "gui/font/y1.ttf")
            for i in range(46):
                a = T(*PEDIDOS[i if i < 18 else 12 + i % 6])
                k = min(1.0, i / 26.0)
                x, y, g = q.uniform(130 + 260 * k, 1150 - 260 * k), q.uniform(70, 660), q.randint(-13, 13)
                if i < 12:
                    x = (170 if i % 2 else 1110) + q.uniform(-30, 60) * (1 if i % 2 else -1)      # os primeiros nos lados, longe do rosto
                    y = 100 + (i // 2) * 104
                em = 0.6 + 7.0 * (i / 45.0) ** 0.62
                if t < em:
                    continue
                if _so_uma(e, "p%d" % i) and i % 2 == 0:
                    renpy.sound.play("sfx/pageflip.ogg")
                s = min(1.0, (t - em) / 0.14)
                tela.poe(r, _recorta_c("bilhete%d.png" % (i * 3 % 4)), x, y, z=1.0 + 0.35 * (1 - s), a=0.4 + 0.6 * s, g=g)
                if s >= 1.0:
                    f = fs[i % 3]
                    tam = 33 if len(a) < 16 else 24
                    tela.esc(r, a, x, y, tam, "#3a2b33", 0.5, 0.5, f, g=g or 1)
            _filme(tela, r, t)
            _escurece(tela, r, (t - 8.4) / 0.6)
            return False
        _fim(tela, r, t, [(9.8, T(u"Can I stop now?", u"Eu já posso parar?"))])
        return False

    # =====================================================================
    # O segundo ato de cada cena: o que tem por tras
    # =====================================================================
    def _d(n):
        return "mod_assets/p/c20_" + n

    def _tela2(tela, r, n, a=1.0, z=1.0, y=0):
        tela.poe(r, _d(n), 640, 360 + y, 0.5, 0.5, z=z, a=a, fino=z != 1.0)

    def _mulher2(tela, r, n, x, y, z=1.0, a=1.0):
        tela.poe(r, _d(n + ("_b" if getattr(store, "casual", False) else "") + ".png"), x, y, 0.5, 0.0, z=z, a=a, fino=True)

    def _falas(tela, r, q, l, y=630):
        """Uma frase de cada vez: [(comeca, some, texto)]"""
        for de, ate, s in l:
            if de < q < ate:
                _frase(tela, r, s, q - de, y)

    def _alegre(tela, r, s, x, y):
        """Um balao rosa normal no meio daquilo tudo."""
        w = tela.mede(s, 25, F_TIT)[0] + 70
        tela.quadro(r, "fala", x - w / 2.0, y - 37, w, 74, 17, 24)
        tela.esc(r, s, x - 3, y - 6, 25, TINTA, 0.5, 0.5, F_TIT)

    # Sayori: o dia inteiro sem conseguir levantar
    def ato_nuvens(tela, r, q, e):
        if dev("sayori") == "antigo":
            return ato_nuvens_antigo(tela, r, q, e)
        # a luz da janela anda o dia inteiro. Ela nao sai do lugar
        de = (0, 3.6, 6.8, 10.0)
        i = len([d for d in de if d <= q]) - 1
        k = _suave((q - de[i]) / 1.0)
        fundos, elas = ("q07.jpg", "q10.jpg", "q15.jpg", "q21.jpg"), ("say07", "say10", "say15", "say21")
        x, y, z = 380, 64 + 2 * math.sin(q * 1.5), 1.0
        if i:
            _tela4(tela, r, fundos[i - 1], z=1.03)
        _tela4(tela, r, fundos[i], k if i else 1.0, z=1.03)
        cel = q > 13.0
        if cel:
            if _so_uma(e, "cel"):
                renpy.sound.play(SOM + "recebe.ogg")
            c = _suave((q - 13.0) / 0.2)
            _tela4(tela, r, "q21c.jpg", c, z=1.03)
        # a troca do rosto e um corte no meio da passagem da luz
        _say(tela, r, elas[i - 1] if i and k < 0.5 else elas[i], x, y, z, casa=True)
        if cel:
            _say(tela, r, "say21d" if q > 15.0 else "say21c", x, y, z, c, casa=True)
        _poeira(tela, r, q, (0.15, 0.4, 0.5, 0.05)[i])
        tela.poe(r, _c32("base.png"), 0, 540, 0, 0)
        _filme(tela, r, q, 0.7)
        tela.esc(r, (u"07:00", u"10:40", u"15:15", u"21:50")[i], 1130, 76, 58, "#fff8f0", 0.5, 0.5, "gui/font/s1.ttf")
        _falas(tela, r, q, [(0.8, 3.4, T(u"get up.", u"levanta.")), (4.2, 6.6, T(u"it's just a shirt. put on the shirt.", u"é só uma camiseta. bota a camiseta.")),
                            (7.4, 9.8, T(u"everybody else can do it.", u"todo mundo consegue.")), (10.6, 12.8, T(u"what is wrong with you.", u"qual é o teu problema."))], 676)
        if q > 15.0:
            if _so_uma(e, "manda"):
                renpy.sound.play(SOM + "envia.ogg")
            _alegre(tela, r, T(u"sorry!! i overslept!! ehehe!!", u"desculpa!! perdi a hora!! ehehe!!"), 850, 420)
        _escurece(tela, r, max(1.0 - q / 0.8, (q - 17.8) / 0.6))
        return q > 18.6

    def ato_nuvens_antigo(tela, r, q, e):
        i = 0 if q < 3.6 else (1 if q < 6.8 else (2 if q < 10.0 else 3))
        de = (0, 3.6, 6.8, 10.0)[i]
        if i:
            _tela2(tela, r, "quarto%d.jpg" % (i - 1), z=1.05)
        _tela2(tela, r, "quarto%d.jpg" % i, _suave((q - de) / 0.9), z=1.05)
        if q > 13.0:
            if _so_uma(e, "cel"):
                renpy.sound.play(SOM + "recebe.ogg")
            _tela2(tela, r, "quarto4.jpg", _suave((q - 13.0) / 0.2), z=1.05)
        _filme(tela, r, q)
        tela.esc(r, (u"07:00", u"10:40", u"15:15", u"21:50")[i], 1120, 70, 40, "#e9e2ea", 0.5, 0.5, "gui/font/s1.ttf")
        _falas(tela, r, q, [(0.8, 3.4, T(u"get up.", u"levanta.")), (4.2, 6.6, T(u"it's just a shirt. put on the shirt.", u"é só uma camiseta. bota a camiseta.")),
                            (7.4, 9.8, T(u"everybody else can do it.", u"todo mundo consegue.")), (10.6, 12.8, T(u"what is wrong with you.", u"qual é o teu problema."))])
        if q > 15.0:
            if _so_uma(e, "manda"):
                renpy.sound.play(SOM + "envia.ogg")
            _alegre(tela, r, T(u"sorry!! i overslept!! ehehe!!", u"desculpa!! perdi a hora!! ehehe!!"), 700, 600)
        _escurece(tela, r, max(1.0 - q / 0.8, (q - 17.8) / 0.6))
        return q > 18.6

    # Sayori: o sorriso, quando ela acha que ninguem ta olhando
    def ato_atrasados(tela, r, q, e):
        if dev("sayori") == "antigo":
            return ato_atrasados_antigo(tela, r, q, e)
        # sorrindo, o corredor e quente. Quando ela para, a cor vai embora junto
        para = 4.6 < q < 11.4
        frio = _suave((q - 4.6) / 0.35) * (1.0 if q < 11.4 else 0.0)
        zf = 1.12 + 0.006 * q
        _tela4(tela, r, "cor_sol.jpg", z=zf)
        _tela4(tela, r, "cor_noite.jpg", frio * 0.9, z=zf)
        z = 1.10 + 0.014 * q
        x, y = 640, 34 - 5 * q
        if para:
            _say(tela, r, "cor_noite_say", x, y, z)
            _say(tela, r, "cor_azul_say" if q < 4.75 else "cor_noite_say", x, y, z)
        else:
            _say(tela, r, "cor_sol_say", x, y, z)
        _tela(tela, r, "vinheta.png", 0.35 + 0.5 * frio)
        tela.poe(r, _c32("base.png"), 0, 540, 0, 0)
        _filme(tela, r, q, 0.6)
        _falas(tela, r, q, [(1.0, 4.4, T(u"she checks if anybody's looking.", u"ela vê se tem alguém olhando.")), (5.6, 8.0, T(u"nobody is.", u"não tem.")), (8.4, 11.2, T(u"so she can stop now.", u"então ela já pode parar."))], 676)
        if q > 11.4:
            if _so_uma(e, "viu"):
                _barulho("sfx/glitch1.ogg", 0.35)
            if q > 11.9:
                _alegre(tela, r, T(u"OH!! hi!! how long have you been there!!", u"AH!! oi!! faz tempo que tu tá aí!!"), 640, 630)
        _escurece(tela, r, max(1.0 - q / 0.8, (q - 14.6) / 0.5))
        return q > 15.4

    def ato_atrasados_antigo(tela, r, q, e):
        para = 4.6 < q < 11.4
        _tela(tela, r, "corredor.jpg", z=1.35)
        _tela(tela, r, "corredor_fim.jpg", 0.45 if not para else 0.8, z=1.35)
        z = 1.05 + 0.012 * q
        (_mulher2)(tela, r, "sayori_para" if para else "sayori_ri", 640, 30 - 10 * q * 0.4, z)
        _filme(tela, r, q)
        _tela(tela, r, "vinheta.png", 0.9 if para else 0.3)
        _falas(tela, r, q, [(1.0, 4.4, T(u"she checks if anybody's looking.", u"ela vê se tem alguém olhando.")), (5.6, 8.0, T(u"nobody is.", u"não tem.")), (8.4, 11.2, T(u"so she can stop now.", u"então ela já pode parar."))], 650)
        if q > 11.4:
            if _so_uma(e, "viu"):
                _barulho("sfx/glitch1.ogg", 0.35)
            if q > 11.9:
                _alegre(tela, r, T(u"OH!! hi!! how long have you been there!!", u"AH!! oi!! faz tempo que tu tá aí!!"), 640, 620)
        _escurece(tela, r, max(1.0 - q / 0.8, (q - 14.6) / 0.5))
        return q > 15.4

    # Natsuki: as regras da casa
    def ato_confeitaria(tela, r, q, e):
        if dev("natsuki") == "antigo":
            return ato_confeitaria_antigo(tela, r, q, e)
        if q > 12.4:
            # quando a luz volta o cupcake ja sumiu, e ele ta mais perto
            if _so_uma(e, "volta"):
                _barulho("sfx/closet-open.ogg", 0.9)
            _cozinha(tela, r, q, _suave((q - 12.4) / 0.35), 0.0, "nat_noite" if q < 13.1 else "nat_fecha", False, math.sin(q * 38) * 1.8)
            if q > 13.0:
                _ele(tela, r, 960, 20, 1.12, _suave((q - 13.0) / 0.2))
        else:
            _cozinha(tela, r, q, 0.0, 0.0, "nat_triste" if q > 3.8 else "nat_noite", q < 10.2)
        tela.poe(r, _c32("base.png"), 0, 540, 0, 0)
        _falas(tela, r, q, [(0.4, 3.6, T(u"he counts everything. eggs. slices. minutes.", u"ele conta tudo. ovo. fatia. minuto.")), (4.0, 7.4, T(u"if i don't show up one day don't text me.", u"se um dia eu não aparecer não me manda mensagem.")),
                            (7.8, 9.8, T(u"he reads it.", u"ele lê.")), (10.2, 12.4, T(u"it's fine. i know how to be quiet.", u"tudo bem. eu sei ficar quieta."))], 676)
        if q > 13.9:
            if _so_uma(e, "corta"):
                _barulho("sfx/closet-close.ogg", 1.0)
            tela.ret(r, "#000000", 0, 0, LARG, ALT)
        return q > 16.2

    def ato_confeitaria_antigo(tela, r, q, e):
        _tela(tela, r, "cozinha.jpg")
        x = 330 + (math.sin(q * 38) * 1.8 if q > 12.4 else 0)
        _mulher(tela, r, "natsuki_noite", x, 150, 0.86)
        if q > 12.4:
            if _so_uma(e, "volta"):
                _barulho("sfx/closet-open.ogg", 0.9)
            k = _suave((q - 12.4) / 0.35)
            _tela(tela, r, "cozinha_luz.jpg", k)
            _mulher(tela, r, "natsuki_luz", x, 150, 0.86, k)
            tela.poe(r, _recorta_c("sombra.png"), 1110, 52, 0.5, 0.0, z=0.88, a=_suave((q - 13.0) / 0.2) * 0.96, fino=True)
        _filme(tela, r, q)
        _falas(tela, r, q, [(0.4, 3.6, T(u"he counts everything. eggs. slices. minutes.", u"ele conta tudo. ovo. fatia. minuto.")), (4.0, 7.4, T(u"if i don't show up one day don't text me.", u"se um dia eu não aparecer não me manda mensagem.")),
                            (7.8, 9.8, T(u"he reads it.", u"ele lê.")), (10.2, 12.4, T(u"it's fine. i know how to be quiet.", u"tudo bem. eu sei ficar quieta."))])
        if q > 13.9:
            if _so_uma(e, "corta"):
                _barulho("sfx/closet-close.ogg", 1.0)
            tela.ret(r, "#000000", 0, 0, LARG, ALT)
        return q > 16.2

    # Natsuki: dentro do armario
    def ato_estante(tela, r, q, e):
        if dev("natsuki") == "antigo":
            return ato_estante_antigo(tela, r, q, e)
        _tela3(tela, r, "quarto_nat.jpg", z=1.04)
        # ele passa, volta, e para bem na frente
        if q < 7.4:
            x = -300 + 1900 * _suave((q - 1.6) / 4.4)
        else:
            x = 1600 - 1130 * _suave((q - 7.4) / 1.6) - 900 * _suave((q - 12.4) / 1.8)
        anda = 1.6 < q < 6.0 or 7.4 < q < 9.0 or 12.4 < q < 14.2
        _ele(tela, r, x, -14 + (5 * abs(math.sin(q * 4.6)) if anda else 0), 1.2)
        _tela3(tela, r, "ripas.png")
        # ela, do lado de dentro, com a luz das ripas no rosto. Quando ele tapa a luz, ela some no escuro
        fecha = 8.4 < q < 13.2
        f = "nat_arm_x" if fecha else "nat_arm"
        tr = math.sin(q * 38) * 1.3 if fecha else 0
        tapa = max(_suave(1.6 * max(0.0, 1.0 - abs(x - 930) / 420.0)), 0.7 * _suave((q - 8.2) / 0.8) * (1.0 - _suave((q - 12.6) / 0.9)))
        _nat(tela, r, f + "_0", 930 + tr, -10, 1.15)
        _nat(tela, r, f, 930 + tr, -10, 1.15, 1.0 - 0.85 * tapa)
        if 9.0 < q < 12.4:
            if _so_uma(e, "bate"):
                _barulho("mod_assets/sfx/zumbido.ogg", 0.7)
        elif q >= 12.4 and _so_uma(e, "para"):
            renpy.music.stop(channel="susto", fadeout=0.8)
        tela.poe(r, _c32("base.png"), 0, 540, 0, 0)
        _filme(tela, r, q, 0.8)
        _falas(tela, r, q, [(0.6, 4.0, T(u"this is the spot where he doesn't look.", u"aqui é o lugar onde ele não procura.")), (4.4, 7.4, T(u"i used to fit better.", u"antes eu cabia melhor.")), (14.0, 16.6, T(u"...don't cry. he hears that too.", u"...não chora. ele escuta isso também."))], 676)
        _escurece(tela, r, max(1.0 - q / 0.8, (q - 16.8) / 0.6))
        return q > 17.6

    def ato_estante_antigo(tela, r, q, e):
        _tela2(tela, r, "quarto_nat.jpg", z=1.04)
        # ele passa, volta, e para bem na frente
        if q < 7.4:
            x = -300 + 1900 * _suave((q - 1.6) / 4.4)
        else:
            x = 1600 - 960 * _suave((q - 7.4) / 1.6) + 1100 * _suave((q - 12.4) / 1.8)
        tela.poe(r, _recorta_c("sombra.png"), x, 10 + 5 * abs(math.sin(q * 4.2)), 0.5, 0.0, z=1.16, a=0.97, fino=True)
        _tela2(tela, r, "ripas.png", z=1.01, y=2.5 * math.sin(q * 2.4))
        if 9.0 < q < 12.4:
            if _so_uma(e, "bate"):
                _barulho("mod_assets/sfx/zumbido.ogg", 0.7)
        elif q >= 12.4 and _so_uma(e, "para"):
            renpy.music.stop(channel="susto", fadeout=0.8)
        _filme(tela, r, q)
        _falas(tela, r, q, [(0.6, 4.0, T(u"this is the spot where he doesn't look.", u"aqui é o lugar onde ele não procura.")), (4.4, 7.4, T(u"i used to fit better.", u"antes eu cabia melhor.")), (14.0, 16.6, T(u"...don't cry. he hears that too.", u"...não chora. ele escuta isso também."))])
        _escurece(tela, r, max(1.0 - q / 0.8, (q - 16.8) / 0.6))
        return q > 17.6

    # Yuri: a porta trancada. Ele tem que bater, e continuar batendo
    def ato_pincel(tela, r, q, e):
        if _so_uma(e, "porta"):
            e["n"], e["em"], e["mexeu"] = 0, 0.0, False
        n, d = e["n"], q - e["em"]
        if e.get("mexeu"):
            e["mexeu"] = False
            if n < 4 and d > (1.0 if n == 0 else 2.0) and not e.get("foi"):
                e["n"], e["em"] = n + 1, q
                n, d = n + 1, 0.0
                renpy.sound.play("sfx/closet-close.ogg")
        if n < 4 and d > 9.0 and not e.get("foi"):
            e["foi"] = q
            musica_lado()
        if e.get("foi"):
            d = q - e["foi"]
            _fim(tela, r, d, [(0.8, T(u"You left.", u"Tu foi embora.")), (2.6, T(u"I heard you leave.", u"Eu ouvi tu indo."))])
            return d > 6.0
        treme = 3 * math.exp(-d * 9) * math.sin(d * 70) if n else 0
        _tela2(tela, r, "porta.jpg", z=1.0 + 0.03 * n, y=treme)
        if n >= 4:
            if d > 2.0 and _so_uma(e, "abre"):
                musica_lado()
                _barulho("sfx/closet-open.ogg", 0.7)
            k = _suave((d - 2.0) / 1.4)
            _tela2(tela, r, "porta_abre.jpg", k, z=1.12)
            _mulher2(tela, r, "yuri_porta", 640, 120, 0.80, _suave((d - 2.6) / 1.2))
        _filme(tela, r, q)
        if n == 0 and q > 0.8:
            tela.esc(r, T(u"click to knock", u"clica pra bater na porta"), 640, 684, 20, "#8d8399", 0.5, 0.5, F_TXT, a=0.6 + 0.3 * math.sin(q * 3))
        l = [None, T(u"Occupied.", u"Tem gente."), T(u"I'm fine. I'll be out in a minute.", u"Eu tô bem. Já vou sair."), T(u"...Why are you still there?", u"...Por que tu ainda tá aí?"), None]
        if n and l[n]:
            _frase(tela, r, l[n], d - 0.7, 684)
        if n == 1 and d > 3.6 or n in (2, 3) and d > 4.6:
            tela.esc(r, T(u"knock again?", u"bater de novo?"), 640, 40, 20, "#8d8399", 0.5, 0.5, F_TXT, a=0.6)
        if n >= 4:
            _falas(tela, r, d, [(4.2, 7.4, T(u"Nobody ever knocks twice.", u"Ninguém nunca bate duas vezes.")), (7.8, 11.4, T(u"Please don't ask about my sleeves.", u"Por favor não pergunta das minhas mangas.")), (11.8, 15.0, T(u"Just stay here a minute.", u"Só fica aqui um minuto."))], 660)
            _escurece(tela, r, (d - 14.8) / 0.8)
        return n >= 4 and d > 15.8

    # Yuri: o dia mais quente do ano
    def ato_cha(tela, r, q, e):
        _tela(tela, r, "clube.jpg", z=1.05 + 0.006 * q)
        olha = 4.6 < q < 8.6
        if olha:
            if _so_uma(e, "olha"):
                _barulho("sfx/glitch2.ogg", 0.35)
            for i in range(6):
                if i < 3:
                    _sombra(tela, r, SOMBRAS[i], (290, 990, 110)[i] if i < 2 else 1190, (130, 175, 80)[i], 0.86, 0.97)
        _mulher2(tela, r, "yuri_porta" if olha else "yuri_clara", 640 + (math.sin(q * 36) * 1.6 if olha else 0), 74, 0.88 + 0.006 * q)
        _filme(tela, r, q)
        _falas(tela, r, q, [(0.8, 4.2, T(u"It's the hottest day of the year.", u"É o dia mais quente do ano.")), (4.8, 8.4, T(u"Somebody asked why I'm in long sleeves.", u"Alguém perguntou por que eu tô de manga comprida.")),
                            (9.0, 12.4, T(u"I laughed. I had practiced the laugh.", u"Eu ri. Eu tinha ensaiado a risada.")), (12.8, 16.0, T(u"You didn't laugh. You were looking at me.", u"Tu não riu. Tu tava olhando pra mim."))])
        _escurece(tela, r, max(1.0 - q / 0.8, (q - 15.8) / 0.6))
        return q > 16.8

    # Monika: as cadeiras
    def ato_piano(tela, r, q, e):
        _tela(tela, r, "sala_noite.jpg", z=1.04)
        apaga = 6.6 < q < 7.8
        if q < 6.6:
            for i, x in enumerate((250, 420, 1010)):
                if dev("piano") == "antigo":
                    tela.poe(r, _recorta_c("gente%d.png" % i), x, 250, 0.5, 0.0, z=0.52, a=0.97, fino=True)
                else:
                    # as sombras sao elas tres
                    tela.poe(r, "mod_assets/p/c30_sombra_" + ("yuri", "sayori", "natsuki")[i] + ".png", (190, 400, 960)[i], 215, 0.5, 0.0, z=0.62, a=0.97, fino=True)
        if q > 9.2 and _so_uma(e, "perto"):
            _barulho("mod_assets/sfx/zumbido.ogg", 0.5, True)
        # quando a luz volta ela ta mais perto. E mais perto
        z, y = (0.80, 80) if q < 6.6 else ((1.15, 20) if q < 11.0 else (1.9, -210))
        _mulher2(tela, r, "monika_oca", 640, y, z) if q < 11.0 else _mulher(tela, r, "monika_noite", 640, y, z)
        _filme(tela, r, q)
        _falas(tela, r, q, [(0.8, 3.8, T(u"They stop moving when I leave the room.", u"Elas param de se mexer quando eu saio da sala.")), (4.2, 6.6, T(u"I checked.", u"Eu conferi.")),
                            (8.2, 10.8, T(u"You don't though.", u"Você não para.")), (11.8, 15.0, T(u"You're always right there.", u"Você tá sempre bem aí."))], 664)
        if apaga or 10.85 < q < 11.35:
            if _so_uma(e, "ap%d" % int(q > 9)):
                renpy.sound.play(SOM + "clica.ogg")
            tela.ret(r, "#000000", 0, 0, LARG, ALT)
        if q > 15.4:
            if _so_uma(e, "cala2"):
                renpy.music.stop(channel="susto")
            tela.ret(r, "#000000", 0, 0, LARG, ALT)
        _escurece(tela, r, 1.0 - q / 0.8)
        return q > 16.2

    # Monika: quanto tempo demoraram pra notar
    def ato_debate(tela, r, q, e):
        _tela(tela, r, "clube_morno.jpg", z=1.10 - 0.004 * q)
        for i, (x, y, g) in enumerate(((180, 660, -9), (420, 700, 6), (900, 690, -4), (1130, 650, 11), (660, 716, 3))):
            tela.poe(r, _recorta_c("bilhete%d.png" % (i % 4)), x, y, z=0.9, zy=0.5, g=g, a=0.85)
        _filme(tela, r, q)
        _falas(tela, r, q, [(1.0, 4.2, T(u"She stopped coming on Monday.", u"Ela parou de vir na segunda.")), (4.6, 8.0, T(u"They noticed on Thursday.", u"Notaram na quinta."))], 330)
        if q > 8.6:
            if _so_uma(e, "bilhete"):
                _barulho("sfx/pageflip.ogg", 0.9)
            tela.poe(r, _recorta_c("bilhete0.png"), 640, 340, z=2.9, g=-3)
            s = T(u"who's doing the list now?", u"quem vai fazer a lista agora?")
            tela.esc(r, s[:int((q - 9.2) * 18) + 1] if q > 9.2 else u" ", 640 - tela.mede(s, 58, "gui/font/s1.ttf")[0] / 2.0, 340, 58, "#3a2b33", 0.0, 0.5, "gui/font/s1.ttf")
        _escurece(tela, r, max(1.0 - q / 0.8, (q - 13.0) / 0.6))
        return q > 14.0

    # =====================================================================
    # Os segredos do dia 5 em diante: outra conversa, outra luz
    # =====================================================================
    SEGREDO_MAU = {
        "nuvens": [(u"Oh. You clicked it.", u"Ah. Tu clicou nela."), (u"Some days I wake up and it's already in the room.", u"Tem dia que eu acordo e ela já tá dentro do quarto."), (u"I can hear everybody having fun. It's like being underwater.", u"Eu escuto todo mundo se divertindo. É que nem tá debaixo d'água."), (u"So I smile really big. Then nobody has to look up.", u"Aí eu dou um sorrisão. Assim ninguém precisa olhar pra cima.")],
        "atrasados": [(u"You stopped? Nobody stops.", u"Tu parou? Ninguém para."), (u"I'm not tired from running. I was already tired when I woke up.", u"Eu não cansei de correr. Eu já acordei cansada."), (u"I set four alarms. I hear all of them.", u"Eu boto quatro alarmes. Eu escuto todos."), (u"Don't tell anybody okay? Come on! THREE!", u"Não conta pra ninguém tá? Vamos! TRÊS!")],
        "confeitaria": [(u"It was the oven.", u"Foi o forno."), (u"...There's a lock on the pantry at home. He keeps the key.", u"...Lá em casa a despensa tem cadeado. A chave fica com ele."), (u"He says it's so I learn.", u"Ele fala que é pra eu aprender."), (u"Can I take one home? I'm good at hiding things.", u"Posso levar um? Eu sou boa em esconder coisa.")],
        "estante": [(u"DON'T TOUCH THAT ONE!", u"NÃO MEXE NESSE!"), (u"...Sorry. I hate it when people yell.", u"...Desculpa. Eu odeio quando gritam."), (u"He ripped up the others in front of me. One page at a time.", u"Ele rasgou os outros na minha frente. Uma página de cada vez."), (u"So this one lives here. He can't come in here.", u"Então esse mora aqui. Aqui ele não entra.")],
        "pincel": [(u"Please don't read that corner.", u"Por favor não lê esse canto."), (u"I write it until my hands stop shaking.", u"Eu escrevo até a mão parar de tremer."), (u"I keep my sleeves down so nobody asks. Then I'm sad that nobody asked.", u"Eu fico de manga comprida pra ninguém perguntar. Aí eu fico triste que ninguém perguntou."), (u"...You looked anyway.", u"...Tu olhou mesmo assim.")],
        "cha": [(u"I wasn't counting the tea.", u"Eu não tava contando o chá."), (u"Everybody thinks I'm calm. I'm just holding very still.", u"Todo mundo acha que eu sou calma. Eu só tô parada com muita força."), (u"If they saw me when I'm alone nobody would sit here.", u"Se me vissem quando eu tô sozinha ninguém sentava aqui."), (u"...You're still sitting.", u"...Tu continua sentado.")],
        "piano": [(u"You heard that?", u"Você ouviu?"), (u"I played it wrong on purpose. Nobody turned around.", u"Eu errei de propósito. Ninguém virou."), (u"Sometimes I think they only move when I'm looking.", u"Às vezes eu acho que eles só se mexem quando eu tô olhando."), (u"Ahaha! Keep going!", u"Ahaha! Continua!")],
        "debate": [(u"...You're not going to argue?", u"...Você não vai discordar?"), (u"When nobody needs anything from me I don't know who's sitting here.", u"Quando ninguém precisa de nada eu não sei quem tá sentada aqui."), (u"I smile and there's nobody behind it. I checked.", u"Eu sorrio e não tem ninguém atrás. Eu conferi."), (u"Ahaha! Next one!", u"Ahaha! Próxima!")]}
    ROSTO_MAU = {"sayori": ("c20_sayori_ri", "c20_sayori_para"), "natsuki": ("c19_natsuki_noite", "c19_natsuki_noite"), "yuri": ("c19_yuri_cha", "c20_yuri_porta"), "monika": ("c19_monika_noite", "c20_monika_oca")}

    def momento_mau(tela, r, falas, i, t):
        """O fundo some devagar, a luz cai, e o rosto dela muda na segunda fala."""
        k = min(1.0, t / 0.6) if i == 0 else 1.0
        _escurece(tela, r, k)
        a, b = ROSTO_MAU[tela.menina]
        f = ("_b" if getattr(store, "casual", False) else "") + ".png"
        z = 0.92 + 0.05 * i + 0.006 * min(t, 8)
        tela.poe(r, "mod_assets/p/" + (a if i == 0 or i == len(falas) - 1 and tela.menina in ("sayori", "monika") else b) + f, 640, 46 - 14 * i, 0.5, 0.0, z=z, a=k, fino=True)
        tela.ret(r, "#08050bb0", 0, 566, LARG, 154)
        _filme(tela, r, tela.t)
        s = falas[i]
        g = "gui/font/m1.TTF" if persistent.idioma == "pt" and tela.menina == "natsuki" else LETRA_MAO[tela.menina][0]
        n = 38
        while tela.mede(s, n, g)[0] > 1200 and n > 22:
            n -= 2
        tela.esc(r, s[:int(t * 28) + 1], 640 - tela.mede(s, n, g)[0] / 2.0, 640, n, "#e9e2ea", 0.0, 0.5, g)

    # o que cada cena usa: carrega antes, pra nao engasgar quando ela entra
    PEGA = {"nuvens": "lago.jpg neblina.jpg nevoa0.png nevoa1.png nevoa2.png chuva.png laco.png sayori_nevoa*", "atrasados": "corredor.jpg corredor_fim.jpg sayori_noite*",
            "confeitaria": "cozinha.jpg cozinha_luz.jpg sombra.png natsuki_noite* natsuki_luz*", "estante": "estante.jpg", "pincel": "papel.jpg tinta0.png tinta1.png tinta2.png",
            "cha": "clube.jpg yuri_cha*", "piano": "gente0.png gente1.png gente2.png sala_noite.jpg sala_dia.jpg monika_noite* monika_dia*", "debate": "clube_morno.jpg bilhete0.png bilhete1.png bilhete2.png bilhete3.png monika_ok*"}

    PEGA2 = {"nuvens": "quarto0.jpg quarto1.jpg quarto2.jpg quarto3.jpg quarto4.jpg", "atrasados": "sayori_ri* sayori_para*", "estante": "quarto_nat.jpg ripas.png", "pincel": "porta.jpg porta_abre.jpg yuri_porta*",
             "cha": "yuri_porta* yuri_clara*", "piano": "monika_oca*"}

    def lado_carrega(nome, liga=True):
        r = "_b.png" if getattr(store, "casual", False) else ".png"
        l = [_recorta_c(q.replace("*", r)) for q in (PEGA[nome] + " vinheta.png grao0.png grao1.png grao2.png grao3.png").split()]
        if nome == "estante":
            l += [_recorta_c("liv%02d.png" % i) for i in range(15)] + [_recorta_c("sombra.png")]
        l += [_d(q.replace("*", r)) for q in PEGA2.get(nome, "").split()]
        if nome == "nuvens":
            l += [_c34(q.replace("*", r)) for q in "lago_sol.jpg lago_frio.jpg neblina.jpg nevoa0.png nevoa1.png nevoa2.png lago_sol_say* lago_frio_say* q07.jpg q10.jpg q15.jpg q21.jpg q21c.jpg say07.png say10.png say15.png say21.png say21c.png say21d.png".split()] + [_c32("base.png"), _c32("po.png")]
        if nome == "atrasados":
            l += [_c34(q.replace("*", r)) for q in "cor_sol.jpg cor_azul.jpg cor_noite.jpg cor_sol_say* cor_azul_say* cor_noite_say*".split()] + [_c32("base.png")]
        if nome == "confeitaria":
            l += [_c32(q.replace("*", r)) for q in "cozinha.jpg cozinha_luz.jpg po.png ele.png mesa.png base.png bolo_noite.png bolo_luz.png nat_noite* nat_luz* nat_fecha* nat_triste*".split()]
        if nome == "estante":
            l += [_c32(q.replace("*", r)) for q in "estante.jpg po.png ele.png ele_sombra.png quarto_nat.jpg ripas.png base.png nat_arm* nat_arm_0* nat_arm_x* nat_arm_x_0*".split()] + [_c32("liv%02d.png" % i) for i in range(15)]
        if nome in ("piano", "cha"):
            l += ["mod_assets/p/c30_sombra_%s.png" % g for g in ("sayori", "natsuki", "yuri", "monika")]
        try:
            (renpy.start_predict if liga else renpy.stop_predict)(*l)
        except Exception:
            pass

    LADO = {"nuvens": lado_nuvens, "atrasados": lado_atrasados, "confeitaria": lado_confeitaria, "estante": lado_estante,
            "pincel": lado_pincel, "cha": lado_cha, "piano": lado_piano, "debate": lado_debate}

    # a primeira coisa que ela fala quando volta, como se nada tivesse acontecido
    VOLTOU = {"sayori": (u"Hm? What's with that face? Ehehe!", u"Hm? Que cara é essa? Ehehe!"), "natsuki": (u"What are you staring at? Come on!", u"Tá olhando o quê? Vai!"),
              "yuri": (u"Is something wrong?", u"Aconteceu alguma coisa?"), "monika": (u"You spaced out for a second! Ahaha!", u"Você viajou por um segundo! Ahaha!")}
    FINAL_PIOR = {"sayori": (u"You're still here? That's nice.", u"Tu ainda tá aqui? Que bom."), "natsuki": (u"You didn't hear anything. Okay?", u"Tu não ouviu nada. Tá?"),
                  "yuri": (u"How much of that did you see?", u"Quanto daquilo tu viu?"), "monika": (u"Again?", u"De novo?")}
    # o que muda na aba Reparei depois
    REPAROS_LADO = {
        "nuvens": (u"The gray cloud covered everything. She was still waving.", u"A nuvem cinza cobriu tudo. Ela continuava acenando."),
        "atrasados": (u"She fell behind and nobody turned around.", u"Ela ficou pra trás e ninguém olhou."),
        "confeitaria": (u"She held her breath until he walked past.", u"Ela prendeu a respiração até ele passar."),
        "estante": (u"There's nothing left on her shelf.", u"Não sobrou nada na estante dela."),
        "pincel": (u"The page is black. There's a good morning under it.", u"A folha tá preta. Tem um bom dia embaixo."),
        "cha": (u"Nobody was talking about her. She heard it anyway.", u"Ninguém tava falando dela. Ela ouviu mesmo assim."),
        "piano": (u"She found her own score. Then she looked for whoever was playing.", u"Ela achou a própria nota. Aí procurou quem tava jogando."),
        "debate": (u"She asked if she could stop. Nobody answered.", u"Ela perguntou se podia parar. Ninguém respondeu.")}

init 6 python:
    renpy.music.register_channel("lado", mixer="music", loop=False)
