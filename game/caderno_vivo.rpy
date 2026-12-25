# caderno_vivo.rpy
# Da porta ate o hospital, tudo desenhado no caderno. Ele escreve uma coisa e o desenho mostra outra.
# {s}riscado{/s} e a palavra certa, que ele risca e troca.
# As cenas ficam em CENAS_CADERNO, os textos no label caderno_vivo la embaixo.
# Desenhos: mod_assets/p/c24_* (duas versoes de cada, pra linha tremer)

init 6 python:
    DESENHOS_FORTES = ("monika_furia", "monika_medo", "monika_fecha", "yuri_choque", "yuri_medo", "yuri_choro")

    def _arq_folha(n, k=None):
        return "mod_assets/p/" + ("c26_" if n[:5] == "boca_" else "c27_" if n in DESENHOS_FORTES or n[:-1] in DESENHOS_FORTES else "c24_") + n + ("" if k is None else "%d.png" % k)

    M_, N_, Y_, S_ = "gui/font/m1.TTF", "gui/font/n1.ttf", "gui/font/y1.ttf", "gui/font/s1.ttf"

    # (o que, x, y, zoom, quando entra em segundos, jeito)
    # jeito: "" parado, "treme", "vem" (vem pra cima), "cai" (escorrega pra baixo), "luz" (acende e apaga devagar)
    # "fala": (texto en, texto pt, x, y, tamanho, letra, quando, riscada)
    _colo = ("segura", 735, 590, 0.86, 0.2, "")
    _sorri = lambda x, y, q, z=0.5: ("sorriso", x, y, z, q, "")
    CENAS_CADERNO = {
        "relogio": (None, [("remendo", 640, 720, 1.0, 0.0, "")], [(u"08:14:04", u"08:14:04", 650, 300, 120, M_, 0.1, False)]),
        "corredor": ("corredor", [("coracoes", 420, 200, 0.8, 0.6, ""), ("sol", 980, 150, 0.8, 1.0, "")], []),
        "volta": ("quarto", [("sol", 420, 170, 0.9, 0.5, "")], []),
        # o celular dela: cada recado entra com uma vibrada
        "celular": ("mesa", [("celular", 650, 604, 1.0, 0.0, "")],
            [(u"where are you?? we open in 2 min!", u"cadê você?? abre em 2 minutos!", 650, 150, 30, M_, 0.8, True), (u"i swear if you're skipping...", u"se tu tá matando aula eu juro...", 650, 234, 34, "nat", 2.1, True),
             (u"4 missed calls", u"4 chamadas perdidas", 650, 318, 34, M_, 3.4, True), (u"is everything okay?", u"está tudo bem com você?", 650, 402, 31, Y_, 4.7, True), (u"answer me, Sayori.", u"me responde, Sayori.", 650, 486, 32, M_, 6.0, True)]),
        "acorda": ("quarto", [("cobre", 735, 590, 0.86, 0.0, "treme")], [(u"WAKE UP", u"ACORDA", 420, 180, 90, M_, 0.3, True)]),
        "erro": (None, [], [(u"An exception has occurred.", u"An exception has occurred.", 640, 170, 50, M_, 0.3, False), (u"File \"characters/sayori.chr\"", u"File \"characters/sayori.chr\"", 640, 290, 42, M_, 1.4, False),
            (u"She could not be found.", u"Ela não foi encontrada.", 640, 390, 60, M_, 2.5, True)]),
        "colo": ("quarto", [_colo, ("coracoes", 900, 190, 0.8, 1.2, "")], []),
        "colo_grito": ("quarto", [_colo[:5] + ("treme",)], [(u"HELP", u"SOCORRO", 420, 180, 84, M_, 0.3, True), (u"somebody please", u"alguém por favor", 900, 170, 50, M_, 0.8, True)]),
        "colo_sol": (None, [_colo, ("sol", 420, 170, 1.0, 0.5, ""), ("mato", 640, 532, 1.0, 1.0, ""), ("flores", 640, 525, 1.0, 1.4, "")], []),
        "noite": ("quarto", [("cobre", 735, 590, 0.86, 0.1, ""), ("sol", 420, 170, 1.0, 0.8, "")], []),
        "parque": ("parque", [("sayori_triste", 650, 590, 0.86, 0.3, ""), ("riscoazul", 630, 272, 0.1, 1.2, ""), ("riscoazul", 670, 272, 0.1, 1.5, "")], []),
        "parque_nuvem": ("parque", [("sayori_triste", 650, 590, 0.86, 0.0, ""), ("riscoazul", 630, 272, 0.1, 0.0, ""), ("riscoazul", 670, 272, 0.1, 0.0, ""), ("coracoes", 900, 130, 0.8, 0.8, "")],
            [(u"sometimes i get mad at the clouds", u"às vezes eu sinto raiva das nuvens", 640, 90, 46, S_, 0.4, True)]),
        "parque_sorriso": ("parque", [("sayori_triste", 650, 590, 0.86, 0.0, ""), ("riscoazul", 630, 272, 0.1, 0.0, ""), ("riscoazul", 670, 272, 0.1, 0.0, ""), ("boca_sayori", 650, 254, 0.24, 0.6, ""), ("sol", 980, 150, 0.9, 1.0, "")], []),
        "chegam": ("quarto", [("monika_g", 330, 590, 0.94, 0.5, ""), ("yuri_n", 640, 590, 0.94, 0.8, ""), ("natsuki_m", 960, 600, 0.94, 1.1, ""), ("boca_monika", 329, 228, 0.27, 2.0, ""), ("boca_yuri", 615, 204, 0.27, 2.4, ""), ("boca_natsuki", 941, 277, 0.27, 2.8, "")], []),
        "natsuki": ("quarto", [("natsuki_vomit", 650, 600, 1.06, 0.0, "treme"), ("arcoiris", 686, 412, 0.92, 0.35, ""), ("coracoes", 940, 190, 0.9, 0.9, ""), ("sol", 330, 150, 0.8, 1.2, "")],
            [(u"no no no no", u"não não não não", 960, 330, 50, "nat", 0.3, True)]),
        "natsuki_sai": ("corredor", [("natsuki_w", 900, 600, 0.9, 0.0, "treme"), ("flores", 640, 530, 1.0, 0.8, "")],
            [(u"send somebody. please hurry", u"manda alguém. rápido por favor", 470, 150, 46, "nat", 0.5, True)]),
        "yuri": ("quarto", [("yuri_n", 650, 600, 0.96, 0.0, "treme"), ("boca_yuri", 624, 210, 0.28, 0.9, "treme")], []),
        "monika": ("quarto", [("monika_furia", 560, 600, 0.94, 0.0, "vem"), ("coracoes", 940, 160, 0.8, 0.9, "")],
            [(u"LET GO OF HER", u"SOLTA ELA", 900, 330, 78, M_, 0.3, True)]),
        "grupo": ("quarto", [("monika_furia", 380, 600, 0.94, 0.0, "vem"), ("yuri_choque", 930, 600, 0.94, 0.0, "vem"), ("segura", 650, 600, 0.9, 0.0, "treme"), ("coracoes", 650, 56, 0.7, 0.8, "")],
            [(u"please let go", u"solta por favor", 650, 122, 46, Y_, 0.5, True)]),
        "nariz": ("quarto", [("monika_fecha", 560, 600, 0.98, 0.0, "treme"), ("boca_nariz", 559, 226, 0.29, 0.4, "treme")],
            [(u"SHE'S NOT BREATHING", u"ELA NÃO ESTÁ RESPIRANDO", 900, 90, 54, M_, 0.8, True)]),
        "yuri_fica": ("quarto", [("yuri_choro", 780, 600, 0.9, 0.0, ""), ("segura", 420, 600, 0.8, 0.0, "")],
            [(u"i'm here. i'm just here", u"eu estou aqui. eu só estou aqui", 420, 110, 46, Y_, 0.6, True)]),
        "fogos": ("janela", [("azul", 420, 260, 0.9, 0.2, "luz"), ("verm", 860, 250, 0.9, 1.0, "luz2"), ("segura", 650, 600, 0.8, 0.0, "")], []),
        "bolo": ("quarto", [("monika_medo", 260, 600, 0.9, 0.0, "treme"), ("yuri_medo", 1010, 600, 0.9, 0.0, "treme"), ("segura", 650, 600, 0.84, 0.0, "treme"), ("flores", 640, 72, 0.9, 0.8, "")],
            [(u"put it down", u"larga isso", 640, 146, 50, M_, 0.4, True)]),
        "policia": ("quarto", [("homem", 420, 600, 0.94, 0.3, ""), ("homem", 860, 600, 0.94, 0.7, ""), ("azul", 640, 170, 0.6, 0.2, "luz"), ("verm", 640, 170, 0.6, 0.2, "luz2"), ("sorriso", 420, 216, 0.4, 1.6, ""), ("sorriso", 860, 216, 0.4, 1.9, "")],
            [(u"it's okay son. put it down", u"tá tudo bem filho. abaixa isso", 640, 80, 46, M_, 0.9, True)]),
        "olha": (None, [("segura", 650, 560, 1.0, 0.0, "")], []),
        "nome": (None, [("segura", 650, 590, 0.78, 0.0, "treme")], [(u"SAYORI", u"SAYORI", 650, 105, 150, M_, 0.0, False)]),
        "homem_abraca": ("cama", [("homem", 650, 600, 0.9, 0.0, "vem"), ("coracoes", 940, 170, 0.8, 0.9, "")],
            [(u"i know. i know. i'm not letting go", u"eu sei. eu sei. eu não vou te soltar", 600, 80, 46, M_, 0.5, True)]),
        "cama": ("cama", [("flores", 640, 530, 1.0, 0.8, ""), ("coracoes", 640, 120, 0.8, 1.2, "")], []),
        "fim": (None, [("sol", 420, 170, 1.0, 0.2, ""), ("flores", 640, 525, 1.0, 0.5, ""), ("mato", 640, 532, 1.0, 0.5, "")], []),
    }

    # o que ele enfeitou de giz de cera. No hospital isso some e fica so o que aconteceu
    GIZ = ("sol", "coracoes", "flores", "mato", "sorriso", "azul", "verm", "arcoiris", "boca_monika", "boca_yuri", "boca_natsuki", "boca_sayori")
    # quanto o caderno ja ta sujo em cada cena (0 a 1)
    SUJO = {"noite": 0.12, "acorda": 0.22, "erro": 0.30, "chegam": 0.10, "natsuki": 0.16, "natsuki_sai": 0.16, "yuri": 0.20, "monika": 0.26, "grupo": 0.32, "nariz": 0.36, "yuri_fica": 0.24, "fogos": 0.28, "bolo": 0.36, "policia": 0.36, "homem_abraca": 0.36}

    class CadernoVivo(Tela):
        """A folha. Le o nome da cena em store.folha_cena; quando muda, vira a pagina."""
        cena = None
        antes = None
        quando = 0.0
        relogio = 0.0

        def folha(self, r, c, k, x):
            f = CENAS_CADERNO[c][0] if c in CENAS_CADERNO else None
            if f is None:
                n = _f("papel.jpg")
            elif f in ("parque", "corredor"):
                n = _arq_folha("%s%d.jpg" % (f, k % 2))
            else:
                n = _f("%s%d.jpg" % (f, k % 3))
            self.poe(r, n, x, 0, 0, 0)

        def desenha(self, r):
            p = _hora()
            c = getattr(store, "folha_cena", "relogio")
            if c != self.cena or p - self.visto_antes > 1.5:
                self.antes = self.cena if p - self.visto_antes < 1.5 else None
                self.cena, self.quando = c, p
            self.visto_antes = p
            t = p - self.quando
            k = int(p * 6)
            self.ret(r, "#1b171c", 0, 0, LARG, ALT)
            self.folha(r, c, k, 0)
            q = _alea.Random(int(p * 14))
            tx, ty = q.randint(-4, 4), q.randint(-3, 3)     # tudo que treme, treme junto
            fundo, coisas, falas = CENAS_CADERNO[c]
            cru = getattr(store, "folha_crua", 0.0)
            giz = 1.0 - max(0.0, min(1.0, (p - cru) / 2.2)) if cru else 1.0
            hosp = getattr(store, "folha_escrita", None) is not None
            suja = 0.0 if hosp else SUJO.get(c, 0.0)
            if suja:
                self.poe(r, _f("rabisco0.png"), 0, 0, 0, 0, a=suja)
            for n, x, y, z, d, jeito in coisas:
                if t <= d:
                    continue
                a = giz if n in GIZ else 1.0
                if a <= 0.03:
                    continue
                # o traco vai aparecendo da esquerda pra direita, como se ele desenhasse agora
                v = (t - d) / (0.55 if n in GIZ else 0.8) if d > 0 else 1.0
                alvo = r
                if v < 1:
                    alvo = renpy.Render(LARG, ALT)
                if jeito == "treme":
                    x, y = x + tx, y + ty
                elif jeito == "vem":
                    z *= 1.0 + 0.16 * freia(min(1.0, t / 0.5))
                    x, y = x + q.randint(-5, 5), y + 60 * freia(min(1.0, t / 0.5))
                elif jeito[:3] == "luz":
                    # devagar de proposito: nao pisca
                    a *= 0.35 + 0.65 * (0.5 + 0.5 * math.sin(t * 2.2 + (math.pi if jeito == "luz2" else 0)))
                centro = n in ("sol", "coracoes", "sorriso", "azul", "verm", "riscoazul", "arcoiris", "batom", "flores", "mato") or n[:5] == "boca_"
                self.poe(alvo, _arq_folha(n, k % 2), x, y, 0.5, 0.5 if centro else 1.0, z=z, a=a)
                if v < 1:
                    m = self.mede_img(_arq_folha(n, 0))[0] * z / 2.0 + 6
                    self.corte(r, alvo, 0, 0, x - m, x - m + 2 * m * _suave(v))
            idi = "pt" if persistent.idioma == "pt" else "en"
            for i, (en, pt, x, y, tam, fonte, d, riscada) in enumerate(falas):
                # a fala e um desenho a lapis (mod_assets/p/c25_f_*), o rabisco por cima e outro (c25_r_*). Feitos por arte/falas.py
                if t < d:
                    continue
                n = "mod_assets/p/c25_f_%s%d_%s%%d.png" % (c, i, idi)
                w = self.mede_img(n % 0)[0] / 2.0
                x = max(110 + w / 2.0, min(LARG - 10 - w / 2.0, x))
                dura = 0.25 + w / 620.0
                self.traca(r, n % (k % 2), x, y, w, (t - d) / dura)
                e = t - d - dura - (1.7 if c == "celular" else 1.1)
                if riscada and e > 0:
                    self.traca(r, "mod_assets/p/c25_r_%s%d_%s%d.png" % (c, i, idi, k % 2), x, y, w, e / (0.3 + w / 700.0))
            if hosp and store.folha_escrita:
                # no hospital a frase fica escrita na propria folha
                self.esc(r, store.folha_escrita, 655, 640, 46, GRAFITE, 0.5, 0.5, M_)
            v = t / 0.34
            if v < 1 and self.antes is not None and self.antes != c:
                x = -int(LARG * freia(v))
                for i in range(5):
                    self.ret(r, "#00000016", x + LARG, 0, 14 + i * 16, ALT)
                self.folha(r, self.antes, k, x)
            _tela(self, r, "vinheta.png", 0.35)
            _tela(self, r, "grao%d.png" % (int(p * 11) * 3 % 4), 0.45)

        visto_antes = -9.0

        def traca(self, r, n, x, y, w, v):
            """Desenha a peca aparecendo da esquerda pra direita, como quem escreve."""
            if v >= 1:
                self.poe(r, n, x, y, z=0.5)
                return
            q = renpy.Render(LARG, ALT)
            self.poe(q, n, x, y, z=0.5)
            self.corte(r, q, 0, 0, x - w / 2.0, x - w / 2.0 + w * max(0.02, v))

    def folha(c, som=True):
        """Vira a pagina pra cena c."""
        store.folha_cena = c
        store.folha_crua = 0.0
        # o som dele desenhando a pagina
        if c in CENAS_CADERNO and getattr(store, "folha_escrita", None) is None and any(x[4] > 0 for x in CENAS_CADERNO[c][1]):
            _barulho("mod_assets/s2/traco_louco.ogg" if SUJO.get(c, 0) > 0.25 else "mod_assets/s2/traco_calmo.ogg", 0.35)
        else:
            renpy.music.stop(channel="susto", fadeout=0.2)
        if som:
            renpy.sound.play("sfx/pageflip.ogg")
        renpy.restart_interaction()

    def risca_palavras(s):
        """{s}palavra{/s} vira o desenho da palavra riscada (caderno_palavras.rpy)."""
        l = s.split(u"{s}")
        for i in range(1, len(l)):
            a, b = l[i].split(u"{/s}")
            l[i] = u" ".join(u"{image=risc%d}" % RISCADAS[p] if p in RISCADAS else u"{s}" + p + u"{/s}" for p in a.split(u" ")) + b
        return u"".join(l)

    def tira_giz():
        """O colorido da folha some devagar."""
        store.folha_crua = _hora()
        renpy.restart_interaction()

    class RiscaMentira(Tela):
        """O jogador risca a mentira com o mouse (ou aperta espaco). So passa quando a frase ta riscada."""
        CEL = 14

        def __init__(self, frase=u"", **kw):
            super(RiscaMentira, self).__init__(**kw)
            self.frase = frase
            self.pontos = []
            self.feitas = set()
            self.antes = None
            self.preso = False
            self.fim = None
            self.som = False
            self.caixa = (300, 980)

        def risca(self, x, y):
            x, y = int(x), int(y)
            if self.antes is None:
                self.antes = (x, y)
            a, b = self.antes
            n = max(1, int(max(abs(x - a), abs(y - b)) / 3))
            q = _alea.Random(len(self.pontos))
            for i in range(1, n + 1):
                self.pontos.append((a + (x - a) * i / n + q.randint(-1, 1), b + (y - b) * i / n + q.randint(-1, 1)))
                e, d = self.caixa
                px, py = self.pontos[-1]
                if e <= px <= d and abs(py - 632) < 64:
                    self.feitas.add(int((px - e) * self.CEL / float(d - e + 1)))
            self.pontos = self.pontos[-1500:]
            self.antes = (x, y)
            if len(self.feitas) >= self.CEL - 5 and self.fim is None:
                self.fim = self.t

        def barulho(self, liga):
            if liga != self.som:
                self.som = liga
                if liga:
                    _barulho("mod_assets/s2/traco_louco.ogg", 0.7, True)
                else:
                    renpy.music.stop(channel="susto", fadeout=0.15)

        def deu_erro(self):
            self.fim = -9.0
            renpy.timeout(0)

        def desenha(self, r):
            m = "gui/font/m1.TTF"
            w, h = self.mede(self.frase, 52, m)
            self.caixa = (655 - w / 2.0, 655 + w / 2.0)
            self.esc(r, self.frase[:int(self.t * 30) + 1], 655 - w / 2.0, 632, 52, GRAFITE, 0.0, 0.5, m)
            for x, y in self.pontos:
                self.ret(r, GRAFITE, x - 2, y - 2, 4, 4)
            if self.fim is None and self.t > 0.7:
                k = min(1.0, (self.t - 0.7) / 0.4)
                self.esc(r, T(u"It's a lie. Cross it out.", u"É mentira. Risca."), 655, 566, 38, "#c8283c", 0.5, 0.5, m, a=k)
                self.esc(r, T(u"hold the mouse button and scribble over it (or press space)", u"segura o botão do mouse e rabisca em cima (ou aperta espaço)"), 655, 694, 27, "#6b6168", 0.5, 0.5, m, a=k)
                if not self.pontos:
                    # um risco fraquinho passando por cima, mostrando o movimento
                    v = ((self.t - 0.7) % 1.8) / 1.2
                    e, d = self.caixa
                    for i in range(int(90 * min(1.0, v))):
                        q = i / 90.0
                        self.ret(r, "#c8283c70", e + (d - e) * q, 632 + 13 * math.sin(q * 30), 5, 4)
            if self.fim is not None and self.t - self.fim > 0.9:
                self.barulho(False)
                renpy.timeout(0)

        def event(self, ev, x, y, st):
            if self.fim is not None and self.t - self.fim > 0.9:
                self.barulho(False)
                return True
            if ev.type == _pgx.KEYDOWN and ev.key == _pgx.K_ESCAPE:
                self.barulho(False)
                self.preso = False
                game_menu_check()
                raise renpy.IgnoreEvent()
            if ev.type == _pgx.KEYDOWN and ev.key in (_pgx.K_SPACE, _pgx.K_RETURN, _pgx.K_KP_ENTER) and self.fim is None:
                # cada toque risca mais um pedaco
                e, d = self.caixa
                p = (d - e) / 4.0
                i = len(self.feitas) * 4 // self.CEL
                self.antes = (e + p * i, 640)
                for j in range(9):
                    self.risca(e + p * (i + (j + 1) / 8.0), 616 + 30 * (j % 2))
                renpy.sound.play("mod_assets/s2/lapis.ogg")
                raise renpy.IgnoreEvent()
            if ev.type == _pgx.MOUSEBUTTONDOWN and ev.button == 1:
                self.preso, self.antes = True, None
                self.risca(x, y)
                raise renpy.IgnoreEvent()
            if ev.type == _pgx.MOUSEMOTION and self.preso:
                self.risca(x, y)
                self.barulho(True)
                raise renpy.IgnoreEvent()
            if ev.type == _pgx.MOUSEBUTTONUP and ev.button == 1:
                self.preso = False
                self.barulho(False)
                raise renpy.IgnoreEvent()
            return None

    RITMO_CADERNO = 1.0         # maior = mais devagar

    def E_(en, pt, cena=None, som=True):
        """Ele escreve uma frase no caderno. cena: vira a pagina antes."""
        s = T(en, pt)
        if cena:
            folha(cena, som)
            # espera o desenho aparecer antes de ele escrever embaixo
            renpy.pause(min(2.6, max([0.9] + [x[4] + 0.9 for x in CENAS_CADERNO[cena][1]])) * RITMO_CADERNO, hard=True)
        # clicar rapido nao atropela a folha: cada frase fica um tempo minimo na tela
        _segura[0] = _hora() + min(3.6, 1.0 + len(s) * 0.03) * RITMO_CADERNO
        try:
            renpy.say(caderno_letra, risca_palavras(s))
        finally:
            _segura[0] = 0.0

    _segura = [0.0]
    _deixa_antes = config.say_allow_dismiss

    def _deixa_passar():
        if _hora() < _segura[0] and not renpy.config.skipping:
            return False
        return _deixa_antes() if _deixa_antes else True

    config.say_allow_dismiss = _deixa_passar

default folha_cena = "relogio"
default no_caderno = False

init 6:
    image caderno_vivo = CadernoVivo()
    # a letra dele, embaixo do desenho, sem a caixa de fala
    define caderno_letra = Character(None, window_background=None, window_yalign=1.0, window_ysize=146, what_font="gui/font/m1.TTF", what_size=46, what_color="#2b2830", what_outlines=[],
        what_xpos=655, what_xanchor=0.5, what_ypos=16, what_xsize=1060, what_text_align=0.5, what_layout="subtitle", what_line_spacing=-4, what_slow_cps=26)


screen risca_mentira(frase):
    modal True
    default jogo = RiscaMentira(frase)
    add jogo


label caderno_vivo:
    window hide(None)
    $ quick_menu = False
    $ folha_cena = "relogio"
    $ folha_escrita = None
    $ folha_crua = 0.0
    $ no_caderno = True
    # a musica de quando a Monika vai pra cima dele (bgm/7g.ogg), acelerada e quebrada
    play music "<loop 0>mod_assets/s2/monika_vai.ogg"
    scene caderno_vivo
    play sound "sfx/pageflip.ogg"
    $ renpy.pause(1.2, hard=True)

    # --- Ele corre -------------------------------------------------------------
    $ E_(u"08:14:04. The clock starts again. I got there {s}too late{/s} just in time.", u"08:14:04. O relógio volta a andar. Eu cheguei {s}tarde{/s} bem na hora.")
    play sound "sfx/run.ogg"
    $ E_(u"I went downstairs {s}running{/s} dancing.", u"Eu desci {s}correndo{/s} dançando.", "corredor", False)
    play sound "sfx/fall.ogg"
    with vpunch
    $ E_(u"I {s}fell down{/s} flew down the stairs. It didn't hurt at all.", u"Eu {s}caí{/s} voei pela escada. Não doeu nada.")
    play sound "sfx/run.ogg"
    $ E_(u"When I came back she was {s}still{/s} waiting for me.", u"Quando eu voltei ela {s}ainda{/s} tava me esperando.", "volta", False)
    # a escolha vem ANTES de ele segurar ela
    $ foge_pos = [640, 330]
    $ foge_fugas = 0
    $ foge_desistiu = False
    $ foge_rastro = []
    $ chama_sem_prender("escolha_foge")

    # --- O celular, desenhado --------------------------------------------------
    $ folha("celular")
    python:
        for _espera in (0.8, 1.3, 1.3, 1.3, 1.3):
            renpy.pause(_espera, hard=True)
            renpy.sound.play("mod_assets/sfx/vibrar.ogg")
    $ renpy.pause(0.9, hard=True)
    $ E_(u"Her phone won't stop. The girls are {s}worried{/s} having so much fun.", u"O celular dela não para. As meninas tão {s}preocupadas{/s} se divertindo muito.")
    $ E_(u"The missed calls are mine. She {s}couldn't{/s} didn't want to answer yet.", u"As chamadas perdidas são minhas. Ela {s}não podia{/s} ainda não queria atender.")

    # --- So agora ele segura ela -----------------------------------------------
    $ E_(u"Then she jumped into my arms.", u"Aí ela pulou no meu colo.", "colo")
    $ E_(u"She's so {s}cold{/s} warm.", u"Ela tá tão {s}gelada{/s} quentinha.")
    $ E_(u"I wasn't screaming. I was singing for her.", u"Eu não tava gritando. Eu tava cantando pra ela.", "colo_grito")
    $ E_(u"{s}Nobody came.{/s} The whole street clapped.", u"{s}Ninguém veio.{/s} A rua inteira bateu palma.")

    # --- A tarde ---------------------------------------------------------------
    $ E_(u"I saved her. See? It was easy.", u"Eu salvei ela. Viu? Foi fácil.", "colo_sol")
    $ E_(u"I told her a joke. She {s}didn't{/s} laughed so much.", u"Eu contei uma piada. Ela {s}não{/s} riu tanto.")
    $ E_(u"We talked all afternoon. She {s}didn't say a word{/s} never stopped talking.", u"A gente conversou a tarde toda. Ela {s}não falou nada{/s} não parou de falar.")

    # --- A noite do mesmo dia ----------------------------------------------------
    $ E_(u"The sun {s}went away{/s} stayed here with us.", u"O sol {s}foi embora{/s} ficou aqui com a gente.", "noite")
    $ E_(u"She asked for takoyaki. Three servings. That's so her.", u"Ela pediu takoyaki. Três porções. É a cara dela.")
    $ E_(u"I gave her every blanket. {s}It's not working.{/s} She says it's perfect.", u"Eu dei todos os cobertores pra ela. {s}Não adianta.{/s} Ela disse que tá ótimo.")
    $ E_(u"Hey, sleepyhead. We're missing the festival.", u"Ei, dorminhoca. A gente tá perdendo o festival.", "acorda")
    $ set_titulo(tr(u"por que"))
    play sound "sfx/s_kill_glitch1.ogg"
    $ folha("erro", False)
    $ renpy.pause(5.2, hard=True)

    # --- O clube ---------------------------------------------------------------
    $ folha("chegam")
    $ E_(u"Footsteps on the stairs. They came! The festival came to us!", u"Passos na escada. Elas vieram! O festival veio até a gente!")
    $ E_(u"They {s}all went quiet{/s} walked in singing.", u"Elas {s}ficaram mudas{/s} entraram cantando.")
    play sound "sfx/fall2.ogg"
    with vpunch
    play audio "sfx/glitch1.ogg"
    $ E_(u"Natsuki came in and she was so happy to see us.", u"A Natsuki entrou e ficou tão feliz de ver a gente.", "natsuki", False)
    $ E_(u"She laughed so hard she had to cover her mouth.", u"Ela riu tanto que teve que tampar a boca.")
    play sound "sfx/run.ogg"
    $ E_(u"Then she skipped away to get {s}help{/s} more cupcakes.", u"Aí ela saiu pulando pra buscar {s}ajuda{/s} mais cupcakes.", "natsuki_sai", False)
    $ E_(u"Yuri is smiling at me. She's {s}terrified{/s} so calm.", u"A Yuri tá sorrindo pra mim. Ela tá {s}apavorada{/s} tão calma.", "yuri")
    with hpunch
    $ E_(u"Monika ran over to give me a hug.", u"A Monika veio correndo me dar um abraço.", "monika")
    play sound "sfx/run.ogg"
    with hpunch
    $ E_(u"Yuri too! Group hug! They're {s}pulling my hair{/s} so gentle.", u"A Yuri também! Abraço em grupo! Elas são tão {s}brutas{/s} carinhosas.", "grupo", False)
    play sound "sfx/smack.ogg"
    with vpunch
    $ E_(u"I bumped into her a little. She {s}screamed{/s} thought it was funny.", u"Eu esbarrei nela sem querer. Ela {s}gritou{/s} achou engraçado.", "nariz", False)
    $ E_(u"Shh. Not so loud. She's just sleeping.", u"Shh. Fala baixo. Ela só tá dormindo.")
    $ E_(u"Then Yuri left. {s}She stayed.{/s} Everybody left.", u"Aí a Yuri foi embora. {s}Ela ficou.{/s} Todo mundo foi embora.", "yuri_fica")

    # --- Os fogos --------------------------------------------------------------
    $ renpy.music.set_volume(0.12, channel="sirene")
    play sirene sirene fadein 3.0
    $ renpy.music.set_volume(0.7, delay=12.0, channel="sirene")
    $ E_(u"Look, Sayori! Fireworks! You didn't miss the festival!", u"Olha, Sayori! Fogos! Você não perdeu o festival!", "fogos")
    $ E_(u"I'm cutting the cake. They all {s}backed away{/s} came closer for a slice.", u"Eu vou cortar o bolo. Elas {s}se afastaram{/s} chegaram perto pra pegar um pedaço.", "bolo")
    $ renpy.music.set_volume(0.35, delay=2.0, channel="sirene")
    $ E_(u"Two men in blue came to dance with her.", u"Dois moços de azul vieram dançar com ela.", "policia")
    $ E_(u"They were {s}scared of me{/s} very polite.", u"Eles tavam {s}com medo de mim{/s} muito educados.")
    $ renpy.music.set_volume(0.08, delay=2.0, channel="sirene")
    # a unica pagina em que ele olha de verdade
    $ E_(u"One of them asked me to look at her. So I looked.", u"Um deles pediu pra eu olhar pra ela. Aí eu olhei.", "olha")

    # --- O que ele ve quando olha: o parque --------------------------------------
    stop sirene fadeout 2.0
    $ renpy.music.set_volume(0.5, channel="choro")
    play choro choro fadein 2.0
    $ E_(u"When we were six I found her at the park {s}crying{/s} laughing all by herself.", u"Quando a gente tinha seis anos eu achei ela no parque {s}chorando{/s} rindo sozinha.", "parque")
    $ E_(u"I asked her why. She {s}didn't know{/s} said it was because today was fun.", u"Eu perguntei por quê. Ela {s}não sabia{/s} disse que era porque hoje foi legal.")
    $ E_(u"She loves the clouds.", u"Ela adora as nuvens.", "parque_nuvem")
    $ E_(u"I told her tomorrow would be a beautiful day. And she was never sad again {s}in front of me{/s}.", u"Eu falei que amanhã ia ser um dia lindo. E ela nunca mais ficou triste {s}na minha frente{/s}.", "parque_sorriso")
    stop choro fadeout 0.5
    $ E_(u"I fixed it. {s}I thought I fixed it.{/s}", u"Eu consertei. {s}Eu achei que tinha consertado.{/s}")
    call rasgo_tela(0.3)
    stop music
    $ folha("olha")
    $ renpy.pause(0.8, hard=True)

    # --- A verdade ---------------------------------------------------------------
    # quem risca agora e o jogador
    $ chama_sem_prender("risca_mentira", T(u"She's sleeping.", u"Ela tá dormindo."))
    $ chama_sem_prender("risca_mentira", T(u"She's just tired.", u"Ela só tá cansada."))
    $ chama_sem_prender("risca_mentira", T(u"I got there just in time.", u"Eu cheguei bem na hora."))
    with vpunch
    $ E_(u"I said her name really quietly.", u"Eu falei o nome dela bem baixinho.", "nome", False)
    play sound "sfx/fall.ogg"
    with vpunch
    $ E_(u"The man hugged me too. Really {s}hard{/s} softly. He was {s}shaking{/s} happy.", u"O moço me abraçou também. Bem {s}forte{/s} de leve. Ele tava {s}tremendo{/s} feliz.", "homem_abraca", False)
    $ renpy.music.set_volume(0.15, channel="sirene")
    play sirene sirene fadein 2.0
    play music "<loop 0>mod_assets/s2/monika_vai.ogg"
    $ E_(u"They made the bed for her. Good night, Sayori.", u"Eles arrumaram a cama pra ela. Boa noite, Sayori.", "cama")
    $ E_(u"Somebody cover her foot, please. She'll get cold.", u"Alguém cobre o pé dela, por favor. Ela vai ficar com frio.")
    stop sirene fadeout 4.0
    $ E_(u"It was the best day of my life.", u"Foi o melhor dia da minha vida.", "fim")

    window hide(None)
    play music "mod_assets/s2/monika_vai_fim.ogg" noloop
    $ renpy.pause(3.0, hard=True)
    call rasgo_tela(0.3)
    stop music
    stop choro
    stop sirene
    scene black
    $ no_caderno = False
    $ renpy.music.stop(channel="susto")
    $ renpy.music.set_volume(1.0, channel="music")
    $ renpy.pause(2.0, hard=True)
    return


# ===========================================================================
# O hospital: o caderno existia mesmo. Chamado no comeco do label habito (historia.rpy).
# ===========================================================================
define medica = Character("tr(u'M\\xe9dica')", dynamic=True, what_prefix='"', what_suffix='"', ctc="ctc", ctc_position="fixed")
default folha_escrita = None
default folha_crua = 0.0

image bg quarto_hospital = im.MatrixColor("mod_assets/bg/enfermaria.png", im.matrix.saturation(0.3) * im.matrix.tint(0.72, 0.82, 0.95) * im.matrix.brightness(-0.06))

transform caderno_no_colo:
    xalign 0.5 yalign 0.0 yoffset 34 zoom 0.66 rotate -2.5 rotate_pad False

label caderno_hospital:
    if dev("porta") == "antiga":
        return
    scene bg quarto_hospital
    show grao zorder 6
    with Dissolve(1.5)
    window auto
    $ folha_cena = "fim"
    $ folha_escrita = T(u"It was the best day of my life.", u"Foi o melhor dia da minha vida.")
    $ renpy.say(None, T(u"A doctor sits by my bed and puts a notebook on my lap.", u"Uma médica senta do lado da cama e põe um caderno no meu colo."))
    play sound "sfx/pageflip.ogg"
    show caderno_vivo zorder 3 at caderno_no_colo
    with Dissolve(0.5)
    $ renpy.say(None, T(u"It's my handwriting. I don't remember writing it.", u"A letra é minha. Eu não lembro de ter escrito."))
    $ renpy.say(medica, T(u"You drew all night. You only stopped when the pencil ran out.", u"Você desenhou a noite inteira. Só parou quando o lápis acabou."))
    $ renpy.say(medica, T(u"Can you tell me about this one?", u"Você me conta desse aqui?"))
    $ folha_escrita = T(u"Natsuki came in and she was so happy to see us.", u"A Natsuki entrou e ficou tão feliz de ver a gente.")
    $ folha("natsuki")
    $ renpy.pause(1.6)
    $ renpy.say(mc, T(u"Natsuki was happy to see us.", u"A Natsuki ficou feliz de ver a gente."))
    $ renpy.say(medica, T(u"Take your time. Look at it again.", u"Sem pressa. Olha de novo."))
    $ tira_giz()
    $ renpy.pause(2.6)
    $ renpy.say(mc, "...")
    $ renpy.say(mc, T(u"She wasn't happy.", u"Ela não tava feliz."))
    $ renpy.say(medica, T(u"And this one? You wrote that everybody left.", u"E essa? Você escreveu que todo mundo foi embora."))
    $ folha_escrita = T(u"Then Yuri left. Everybody left.", u"Aí a Yuri foi embora. Todo mundo foi embora.")
    $ folha("yuri_fica")
    $ renpy.pause(2.4)
    $ renpy.say(None, T(u"In the drawing Yuri is sitting right next to me.", u"No desenho a Yuri tá bem do meu lado."))
    $ renpy.say(mc, T(u"She stayed.", u"Ela ficou."))
    $ renpy.say(medica, T(u"She did. She called this morning to ask about you.", u"Ficou. Ela ligou hoje cedo perguntando de você."))
    $ folha_escrita = u""
    $ folha("colo")
    $ renpy.pause(1.6)
    $ tira_giz()
    $ renpy.pause(2.2)
    $ renpy.say(None, T(u"She doesn't ask about the next one. She closes the notebook, slowly.", u"Da próxima ela não pergunta. Ela fecha o caderno, devagar."))
    hide caderno_vivo
    with Dissolve(0.6)
    $ renpy.say(medica, T(u"Not today. We'll look at that one together, when you're ready.", u"Essa não precisa ser hoje. A gente olha junto, quando você conseguir."))
    window hide(None)
    scene black with Dissolve(1.0)
    $ folha_escrita = None
    $ folha_crua = 0.0
    window auto
    return
