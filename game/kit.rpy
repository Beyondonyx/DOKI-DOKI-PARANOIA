# kit.rpy
# A base de desenho do visual novo: tudo que e desenhado na hora (escolhas, celular, minijogos, reacoes) usa esta classe.
# As pecas ficam em mod_assets/p, no dobro do tamanho, para continuarem nitidas em tela cheia.

# "limpo" ou "vidro" (Liquid Glass). Troca em Configuracoes > Interface.
default persistent.interface = "vidro"

init -5 python:
    # o Liquid Glass virou o padrao: troca uma vez so em quem ja tinha aberto o jogo antes
    if persistent.interface_padrao != 2:
        persistent.interface = "vidro"
        persistent.interface_padrao = 2

init -4 python:
    import pygame_sdl2 as _pg
    import math
    from time import time as _hora

    P_DIR = "mod_assets/p/"
    UI = "mod_assets/ui/"
    SOM = "mod_assets/s/"
    # pecas trocadas pelos desenhos dos pacotes (Cartoon UI Pack e Fluent Emoji)
    Q_DIR = "mod_assets/q/"
    NOVOS = set("""ampulheta arvore bulezao caco3 casa_0 casa_1 casa_2 cora cora_b cora_q cora_v cup_cob_creme cup_cob_menta cup_cob_rosa cup_forma cup_massa_baunilha cup_massa_choco cup_massa_morango emo_brilho emo_coracao emo_exclama emo_flor emo_gota emo_interroga emo_lampada emo_nota emo_nuvem emo_raiva emo_sono estrela gatinho lacinho luzinha nota_c0 nota_c1 nota_c2 nota_c3 pao pote_0 pote_1 pote_2 pote_3 top_cereja top_estrela top_gato""".split())
    # LINE Seed: a grossa nos titulos e numeros, a media nos textos
    # as pecas limpas (visual_limpo.rpa) valem no lugar das antigas; sem o arquivo, volta tudo como era
    L_DIR = "mod_assets/limpo/"
    # a interface Liquid Glass (visual_vidro.rpa), escolhida nas configuracoes
    G_DIR = "mod_assets/vidro/"

    def peca(n):
        return G_DIR + n if persistent.interface == "vidro" and renpy.loadable(G_DIR + n) else L_DIR + n if renpy.loadable(L_DIR + n) else P_DIR + n

    F_TXT = "mod_assets/p/c5_texto.ttf"
    F_TIT = "mod_assets/p/c5_titulo.ttf"
    TINTA = "#2a0d24"
    ROSA = "#ff5c9e"
    ROSINHA = "#ffb7d8"
    PALIDO = "#ffe9f3"
    CINZA = "#8b6f84"
    COR_DELA = {"sayori": "#ff7f6b", "natsuki": "#ff5c9e", "yuri": "#8f7ae0", "monika": "#3fb59c"}
    LARG, ALT = 1280, 720
    FUNDOS = {"bolas_c": 0.66667, "bolas_r": 0.66667, "bolas_i": 0.66667, "c6_bolinhas": 0.66667}

    # rostos por humor: 0 normal, 1 feliz, 2 radiante, 3 opa, 4 preocupada, 5 pensando
    HUMOR = {"sayori": "arsmgn", "natsuki": "jdzpmc", "yuri": "adjnvf", "monika": "abklod"}

    def _lg():
        return "pt" if persistent.idioma == "pt" else "en"

    # as letras de mao dos poemas sao bem menores que as outras no mesmo tamanho
    MAO = {"gui/font/s1.ttf": 1.4, "gui/font/y1.ttf": 1.38, "gui/font/m1.TTF": 1.2, "gui/font/n1.ttf": 1.08}

    def _mao(tam, fonte):
        return int(tam * MAO[fonte] + 0.5)

    def _corpo(tam):
        """A LINE Seed e mais larga que as fontes antigas: o mesmo texto cabe no mesmo lugar um pouco menor."""
        return max(11, int(tam * (0.86 if tam >= 18 else 0.92) + 0.5))

    def mola(t):
        """0 -> 1 passando um pouco do ponto e voltando."""
        if t <= 0: return 0.0
        if t >= 1: return 1.0
        return 1.0 + 2.2 * (t - 1) ** 3 + 1.2 * (t - 1) ** 2

    def freia(t):
        t = max(0.0, min(1.0, t))
        return 1.0 - (1.0 - t) ** 3

    def _corpo_dela(g, rosto, casual=False):
        if casual == "v":
            return im.Composite((960, 960), (0, 0), "mod_assets/personagens/verao/" + g + "_1.png", (18, 22) if g == "natsuki" else (0, 0), g + "/" + rosto + ".png")
        b = "b" if casual and g != "monika" else ""
        c = g + "/" + rosto + ".png"
        l = [g + "/1" + b + "l.png", g + "/1" + b + "r.png"]
        l = [c] + l if (g == "yuri" and b) else l + [c]
        a = []
        for q in l:
            a += [(0, 0), q]
        return im.Composite((960, 960), *a)

    def _silhueta(d, cor):
        c = [int(cor[i:i + 2], 16) / 255.0 for i in (1, 3, 5)]
        return im.MatrixColor(d, im.matrix([0, 0, 0, 0, c[0], 0, 0, 0, 0, c[1], 0, 0, 0, 0, c[2], 0, 0, 0, 1, 0]))

    def dev(k):
        """O que ta ligado na aba Dev do celular (dev.rpy). Com mod_teste False nada disso existe."""
        return getattr(persistent, "dev_" + k, None) if getattr(store, "mod_teste", False) else None

    # como abrir o proximo minijogo: "", "segredo" ou "escuro"
    _dev_mini = [""]

    def quer_voltar(ev):
        """Rodinha pra cima (ou PageUp): e o jogador voltando o texto. As telas nao podem engolir isso."""
        return (ev.type in (_pg.MOUSEBUTTONDOWN, _pg.MOUSEBUTTONUP) and ev.button in (4, 5)) or (ev.type in (_pg.KEYDOWN, _pg.KEYUP) and ev.key in (_pg.K_PAGEUP, _pg.K_PAGEDOWN))

    def chama_sem_prender(tela, *a):
        """Mostra a tela sem deixar ponto de volta nela: voltar o texto pula direto pra fala ou escolha de antes."""
        renpy.suspend_rollback(True)
        try:
            return renpy.call_screen(tela, *a)
        finally:
            renpy.suspend_rollback(False)

    class Tela(renpy.Displayable):
        # O jogo recria as telas quando o skip liga ou para, na pausa e nas transicoes. Sem isto a animacao de entrada tocava de novo.
        vivas = ()
        visto = 0.0

        @classmethod
        def pega(cls, fonte, chave, *a):
            """Devolve a mesma tela enquanto ela continua no ar. fonte: o objeto que identifica esta vez."""
            agora = _hora()
            for v in Tela.vivas:
                if v[0] is cls and (v[1] is fonte or (v[2] == chave and agora - v[3].visto < 0.7 and getattr(v[3], "foi", -1) < 0)):
                    return v[3]
            t = cls(*a)
            Tela.vivas = ((cls, fonte, chave, t),) + Tela.vivas[:5]
            return t

        def __init__(self, **kw):
            super(Tela, self).__init__(**kw)
            self._zera()

        def _zera(self):
            self._i = {}
            self._c = {}
            self._esc = 1.0
            self._esc_st = None
            self._t = {}
            self.ult = None
            self.t = 0.0
            self.dt = 0.0
            self.mx = self.my = -99
            self._st = self._at = 0

        # --- pecas ---
        def reduzida(self, n, d, base, z):
            """A copia de 1/2, 1/4 ou 1/8, conforme o tamanho que a peca vai ter na tela de verdade."""
            if self._esc_st != self._st:
                self._esc_st = self._st
                try:
                    self._esc = max(1.0, renpy.get_physical_size()[0] / 1280.0)
                except Exception:
                    self._esc = 1.0
            s = z * base * self._esc
            if s > 0.46 or n in FUNDOS or n[:2] == "f_" or n[-4:] == ".jpg":
                return d, base, n
            f = 2 if s > 0.23 else (4 if s > 0.115 else 8)
            k = n + "@%d" % f
            if k not in self._i:
                c = n if "/" in n else (Q_DIR + n + ".png" if n in NOVOS else peca(n + ".png"))
                self._i[k] = (renpy.displayable(im.FactorScale(c, 1.0 / f)), base * f) if renpy.loadable(c) else (d, base)
            return self._i[k][0], self._i[k][1], k

        def img(self, n):
            if n not in self._i:
                if n in FUNDOS or n[:2] == "f_":
                    self._i[n] = (renpy.displayable(peca(n + ".jpg")), 0.66667)
                elif "/" in n:
                    self._i[n] = (renpy.displayable(n), 1.0)
                else:
                    self._i[n] = (renpy.displayable(Q_DIR + n + ".png" if n in NOVOS else peca(n + ".png")), 0.5)
            return self._i[n]

        def poe(self, r, n, x, y, ax=0.5, ay=0.5, z=1.0, a=1.0, g=0.0, zx=1.0, zy=1.0, fino=False, menor=True):
            """Desenha a peca n. z zoom, a transparencia, g graus (girando, a ancora e sempre o meio)."""
            if a <= 0.03 or z * zx <= 0.01 or z * zy <= 0.01:
                return
            if isinstance(n, tuple):
                d, base = n
            else:
                d, base = self.img(n)
                if menor:
                    d, base, n = self.reduzida(n, d, base, z * max(zx, zy))
            a = int(min(1.0, a) * 20 + 0.5) / 20.0
            # fino: passos bem menores, para o que cresce e encolhe devagar nao andar aos trancos
            p = 250.0 if fino else 50.0
            g = int(g * 4 + 0.5) / 4.0 % 360 if fino else int(round(g)) % 360
            xz = int(z * zx * p + 0.5) / p or 0.02
            yz = int(z * zy * p + 0.5) / p or 0.02
            k = (n if not isinstance(n, tuple) else id(d), a, xz, yz, g)
            t = self._c.get(k)
            if t is None:
                if len(self._c) > 1400:
                    self._c = {}
                kw = {"xzoom": xz * base, "yzoom": yz * base}
                if a < 1.0:
                    kw["alpha"] = a
                if g:
                    kw["rotate"] = g
                    kw["rotate_pad"] = True
                t = self._c[k] = Transform(d, **kw)
            q = renpy.render(t, 2600, 2600, self._st, self._at)
            w, h = q.get_size()
            if g:
                ax = ay = 0.5
            if fino:
                r.subpixel_blit(q, (x - w * ax, y - h * ay))
            else:
                r.blit(q, (int(x - w * ax), int(y - h * ay)))

        def corte(self, r, c, x, y, de, ate):
            """Cola so a fatia de c entre as colunas de e ate."""
            w, h = c.get_size()
            de, ate = max(0, int(de)), min(int(w), int(ate))
            if ate <= de:
                return
            q = renpy.Render(ate - de, h)
            q.clipping = True
            q.blit(c, (-de, 0))
            r.blit(q, (int(x) + de, int(y)))

        def ret(self, r, cor, x, y, w, h):
            if w < 1 or h < 1:
                return
            k = ("cor", cor)
            if k not in self._i:
                self._i[k] = Solid(cor)
            r.blit(renpy.render(self._i[k], int(w), int(h), self._st, self._at), (int(x), int(y)))

        def quadro(self, r, n, x, y, w, h, b=12, by=None):
            """Peca esticada sem deformar a borda. As pecas sao 2x; a borda b e em pixels da tela."""
            if n in ("caixa", "caixa_r"):
                b = max(b, 14)          # a sombra tem que ficar inteira na borda, senao estica
            k = ("qd", n, b, by, int(w), int(h))
            if k not in self._c:
                if len(self._c) > 1400:
                    self._c = {}
                f = Frame(peca(n + ".png"), b * 2, (by if by is not None else b) * 2)
                self._c[k] = Transform(Fixed(f, xysize=(int(w) * 2, int(h) * 2)), zoom=0.5)
            r.blit(renpy.render(self._c[k], 2600, 2600, self._st, self._at), (int(x), int(y)))

        def fita(self, r, cor, x, y, w, h=44, ax=0.0):
            """Faixa inclinada: cor ink, rosa ou branca; h 44, 56 ou 72."""
            self.quadro(r, ("fita_%s_%d" if cor == "ink" else "c4_fita_%s_%d") % (cor, h), x - w * ax, y, w, h, 34, h // 2 - 1)

        def esc(self, r, s, x, y, tam=22, cor=TINTA, ax=0.0, ay=0.0, fonte=None, larg=None, g=0, borda=None, a=1.0, junta=0.0):
            """Escreve e devolve (largura, altura)."""
            tam = _mao(tam, fonte) if fonte in MAO else _corpo(tam)
            k = (s, tam, cor, fonte, larg, g, borda, int(a * 10), junta)
            t = self._t.get(k)
            if t is None:
                if len(self._t) > 260:
                    self._t = {}
                kw = {}
                if larg:
                    kw["xmaximum"] = larg
                if borda:
                    kw["outlines"] = [(borda[1], borda[0], 0, 0)]
                else:
                    kw["outlines"] = []
                t = Text(s, size=tam, color=cor, font=fonte or F_TXT, substitute=False, text_align=junta, **kw)
                if g or a < 0.99:
                    q = {}
                    if g:
                        q["rotate"] = g
                        q["rotate_pad"] = True
                    if a < 0.99:
                        q["alpha"] = int(a * 10) / 10.0
                    t = Transform(t, **q)
                self._t[k] = t
            q = renpy.render(t, larg or LARG, ALT, self._st, self._at)
            w, h = q.get_size()
            if g:
                ax = ay = 0.5
            r.blit(q, (int(x - w * ax), int(y - h * ay)))
            return w, h

        def mede(self, s, tam=22, fonte=None, larg=None):
            """Tamanho de um texto, sem desenhar."""
            tam = _mao(tam, fonte) if fonte in MAO else _corpo(tam)
            k = ("mede", s, tam, fonte, larg)
            v = self._t.get(k)
            if v is None:
                kw = {"xmaximum": larg} if larg else {}
                q = renpy.render(Text(s, size=tam, font=fonte or F_TXT, substitute=False, outlines=[], **kw), larg or 3000, ALT, self._st, self._at)
                v = self._t[k] = tuple(q.get_size())
            return v

        def mede_img(self, n):
            d, b = self.img(n)
            w, h = renpy.render(d, 3000, 3000, self._st, self._at).get_size()
            return int(w * b), int(h * b)

        def numero(self, r, n, x, y, z=1.0, ax=0.5, a=1.0):
            """Numero grande com contorno."""
            s = str(int(n))
            p = 46 * z
            x0 = x - p * len(s) * ax + p / 2
            for i, c in enumerate(s):
                self.poe(r, "c10_d" + c, x0 + i * p, y + (3 if i % 2 else -3) * z, z=z, a=a)

        def bolas(self, r, n, vel=16.0):
            """Fundo liso, parado."""
            self.poe(r, n, 0, 0, 0, 0)

        def dela(self, r, g, humor, x, y, z=0.8, sombra=None, dx=16, dy=8, a=1.0):
            """O sprite do jogo (960x960), com a silhueta colorida atras."""
            cs = "v" if getattr(store, "roupa", "") == "verao" else bool(getattr(store, "casual", False))
            f = HUMOR[g][humor]
            k = ("ela", g, f, cs)
            if k not in self._i:
                self._i[k] = (_corpo_dela(g, f, cs), 1.0)
            if sombra:
                s = ("som", g, f, cs, sombra)
                if s not in self._i:
                    self._i[s] = (_silhueta(_corpo_dela(g, f, cs), sombra), 1.0)
                self.poe(r, self._i[s], x + dx * 0.6, y + dy * 0.6, 0.5, 0.0, z=z, a=a * 0.3)
            self.poe(r, self._i[k], x, y, 0.5, 0.0, z=z, a=a)

        def dentro(self, x, y, c):
            return c[0] <= x <= c[0] + c[2] and c[1] <= y <= c[1] + c[3]

        # --- motor ---
        def desenha(self, r):
            pass

        def deu_erro(self):
            pass

        def render(self, width, height, st, at):
            self.visto = _hora()
            self._st, self._at = st, at
            if persistent.interface != getattr(self, "_ui", None):
                # trocou o estilo: esquece as pecas guardadas
                self._ui = persistent.interface
                self._i = {}
                self._c = {}
            if self.ult is None or st < self.ult:
                self.ult = st
            self.dt = max(0.0, min(0.05, st - self.ult))
            self.ult = st
            self.t += self.dt
            r = renpy.Render(LARG, ALT)
            try:
                self.desenha(r)
            except Exception:
                _log_erro_mod("erro desenhando " + self.__class__.__name__)
                self.deu_erro()
                return renpy.Render(LARG, ALT)
            if not self.quieto():
                renpy.redraw(self, 0)
            return r

        def quieto(self):
            return False

        def visit(self):
            return []

        def __reduce__(self):
            return (self.__class__, ())
