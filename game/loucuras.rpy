# loucuras.rpy
# Efeitos "malucos" do mod: título da janela, escolha que foge, pular proibido,
# choro que cresce quando o jogador fica parado, relógio real, poema quebrado.

default persistent.mod_terminou = False
default persistent.mod_terapia = False
default persistent.mod_abriu_porta = False
default persistent.mod_cartaz_torto = False
default menu_travado = False
default foge_pos = [640, 330]
default foge_fugas = 0
default foge_desistiu = False
default foge_rastro = []
default foge_tp_t = 0.0
default assombrado = False

init python:
    import time, random, datetime

    # --- 1. Título da janela ---------------------------------------------------
    def set_titulo(t):
        try:
            import pygame_sdl2
            pygame_sdl2.display.set_caption(t)
        except Exception:
            pass

    def titulo_normal():
        set_titulo(config.window_title or config.name)

    # --- 3. Escolha que foge do mouse ------------------------------------------
    def _foge_tick():
        agora = time.time()
        # limpa os rastros antigos
        if store.foge_rastro and agora - store.foge_rastro[0][2] > 0.45:
            store.foge_rastro = [r for r in store.foge_rastro if agora - r[2] <= 0.45]
            renpy.restart_interaction()
        if store.foge_desistiu:
            return
        try:
            mx, my = renpy.get_mouse_pos()
        except Exception:
            return
        x, y = store.foge_pos
        if ((x - mx) ** 2 + (y - my) ** 2) ** 0.5 < 150:
            # teleporta para longe do mouse, deixando um rastro glitchado
            store.foge_rastro = store.foge_rastro + [(x, y, agora)]
            for _ in range(20):
                nx = random.randint(200, 1080)
                ny = random.randint(220, 520)
                if ((nx - mx) ** 2 + (ny - my) ** 2) ** 0.5 > 380:
                    break
            store.foge_pos = [nx, ny]
            store.foge_fugas += 1
            store.foge_tp_t = agora
            renpy.sound.play("sfx/glitch1.ogg" if store.foge_fugas % 2 else "sfx/glitch2.ogg")
            if store.foge_fugas >= 14:
                store.foge_desistiu = True
                renpy.sound.play("sfx/s_kill_glitch1.ogg")
            renpy.restart_interaction()

    # --- 7. Choro que cresce quando o jogador fica parado -----------------------
    _ultimo_clique = [time.time()]

    def _marca_interacao():
        _ultimo_clique[0] = time.time()

    config.interact_callbacks.append(_marca_interacao)

    def _choro_idle_tick():
        parado = time.time() - _ultimo_clique[0]
        vol = 0.55 + min(0.45, max(0.0, (parado - 8.0) / 18.0))
        renpy.music.set_volume(vol, delay=0.8, channel="choro")

    # --- 6. Relógio real --------------------------------------------------------
    def hora_agora():
        return datetime.datetime.now().hour

    def e_madrugada():
        h = hora_agora()
        return h >= 23 or h < 5


# A escolha que foge do mouse agora mora em escolha_pixel.rpy.


# --- 5. Pular proibido --------------------------------------------------------
screen nao_pule():
    key "K_TAB" action Show("aviso_pulo")
    key "K_LCTRL" action Show("aviso_pulo")
    key "K_RCTRL" action Show("aviso_pulo")

screen aviso_pulo():
    zorder 200
    timer 1.6 action Hide("aviso_pulo")
    text T(u"Don't skip her.", u"Não pule ela."):
        xalign 0.5 yalign 0.42
        size 46 color "#fff" outlines [(3, "#000", 0, 0)]
        font "gui/font/F25_Bank_Printer.ttf"
        at aviso_tremor

transform aviso_tremor:
    alpha 0.0
    linear 0.08 alpha 1.0
    block:
        xoffset 6
        pause 0.04
        xoffset -6
        pause 0.04
        repeat


# --- 7. Tela invisível que cuida do choro parado ------------------------------
screen choro_idle():
    timer 1.0 repeat True action Function(_choro_idle_tick)


# --- 8. O caderno da Sayori quebrando ------------------------------------------
# A folha do jogo tem 800x720: fica centralizada, com o texto dentro da margem.
image poema_folha = im.Composite((1280, 720), (240, 0), "images/bg/poem.jpg")

style poema_sayori:
    font "gui/font/s1.ttf"
    size 46
    outlines []
    color "#000"
    line_spacing 6

init python:
    CADERNO = [
        u"COISAS DO FESTIVAL",
        u"colar os cartazes (ele endireita)",
        u"devolver o mangá da Natsuki!!",
        u"pedir desculpa da xícara pra Yuri",
        u"comprar fita, acabou a fita",
        u"takoyaki (ele paga hehe)",
        u"falar com ele",
    ]

    # Itens que ela riscou (o mangá, o takoyaki e o último ficaram sem riscar).
    CADERNO_FEITO = (1, 3, 4)
    CADERNO_RISCADO = [(u"{s}" + l + u"{/s}") if i in CADERNO_FEITO else l for i, l in enumerate(CADERNO)]

    def caderno_mostrar(linhas):
        renpy.show("poema", what=Text(u"\n".join(linhas), style="poema_sayori", xmaximum=640, substitute=False),
            at_list=[Position(xpos=320, xanchor=0.0, ypos=64, yanchor=0.0)], zorder=2)

    def caderno_estragado(chance):
        """Troca parte das palavras da lista por "porque"."""
        out = []
        for l in CADERNO:
            ws = []
            for w in l.split():
                if renpy.random.random() < chance:
                    w = u"{color=#9a0000}porque{/color}"
                ws.append(w)
            out.append(u" ".join(ws[:5]))
        return out

label poema_quebrado:
    $ quick_menu = False
    window hide(None)
    scene black
    show poema_folha
    $ caderno_mostrar(CADERNO_RISCADO[:1])
    with Dissolve(1.5)
    play music t2g3
    $ renpy.pause(1.0, hard=True)
    python:
        for i in range(2, len(CADERNO) + 1):
            caderno_mostrar(CADERNO_RISCADO[:i])
            renpy.pause(0.9, hard=True)
    $ renpy.pause(0.8, hard=True)
    window auto
    $ quick_menu = True
    "Três coisas estão riscadas."
    "O mangá não está. O takoyaki não está."
    "A última também não."
    "Eu viro a folha. Olho contra a luz. Passo o dedo pra ver se tem marca de caneta que falhou."
    "Não tem mais nada. Falar com ele. Só isso."
    "{cps=20}Falar o quê?{/cps}"
    window hide(None)
    $ quick_menu = False

    show poema_folha at tremor_fraco
    python:
        for i, chance in enumerate((0.15, 0.35, 0.6, 0.85, 1.0, 1.0)):
            caderno_mostrar(caderno_estragado(chance))
            renpy.sound.play("sfx/glitch1.ogg" if i % 2 == 0 else "sfx/glitch2.ogg")
            renpy.pause(max(0.12, 0.8 - i * 0.14), hard=True)

    show screen tear(30, 0.05, 0.05, 0, 60)
    play sound "sfx/s_kill_glitch1.ogg"
    $ renpy.pause(0.3, hard=True)
    hide screen tear
    stop music
    scene black
    $ renpy.pause(1.0, hard=True)
    return


# =============================================================================
# Minijogo: parkour nas palavras do poema da Sayori
# O texto vem do poema da própria Sayori no jogo (poem_s1, de poems.rpy).
# O protagonista (pixel art) sobe pulando nas palavras até alcançar a Sayori
# (adesivo chibi oficial do DDLC), que está chorando lá em cima.
# =============================================================================

style poema_parkour:
    font "gui/font/s1.ttf"
    size 34
    color "#2a2a2a"
    outlines []

style poema_parkour_sombra:
    font "gui/font/s1.ttf"
    size 34
    color "#00000030"
    outlines []

style poema_parkour_ruim:
    font "gui/font/s1.ttf"
    size 34
    color "#9a0000"
    outlines []

style poema_parkour_titulo:
    font "gui/font/s1.ttf"
    size 52
    color "#5a3a3a"
    outlines []

style parkour_dica:
    font "gui/font/F25_Bank_Printer.ttf"
    size 20
    color "#fff"
    outlines [(2, "#000", 0, 0)]

init python:
    import pygame_sdl2 as _pg
    import math

    PARKOUR_RESERVA = [
        u"Amanhã eu acordo cedo", u"e o sol vai estar lá fora", u"eu vou correr pela rua",
        u"com o laço meio torto", u"e alguém vai me esperar", u"na esquina de sempre",
        u"e vai ficar tudo bem",
    ]

    def _linhas_poema_sayori(max_chars=30, max_linhas=16):
        """Pega as linhas do poema da Sayori que já está no jogo e quebra as longas."""
        try:
            bruto = poem_s1.text
        except Exception:
            return list(PARKOUR_RESERVA), u""
        linhas = []
        for l in bruto.split("\n"):
            l = l.strip()
            if not l:
                continue
            atual = u""
            for w in l.split():
                if atual and len(atual) + 1 + len(w) > max_chars:
                    linhas.append(atual)
                    atual = w
                else:
                    atual = (atual + u" " + w) if atual else w
            if atual:
                linhas.append(atual)
        if len(linhas) < 4:
            return list(PARKOUR_RESERVA), u""
        try:
            titulo = poem_s1.title
        except Exception:
            titulo = u""
        return linhas[:max_linhas], titulo

    class _Palavra(object):
        def __init__(self, texto, fragil_):
            self.texto = texto
            self.fragil = fragil_
            self.txt = Text(texto, style="poema_parkour", substitute=False)
            self.sombra = Text(texto, style="poema_parkour_sombra", substitute=False)
            self.txt_ruim = Text(u"porque", style="poema_parkour_ruim")
            self.x = 0
            self.y = 0
            self.w = 10
            self.h = 34
            self.estado = "ok"      # ok, tremendo, caiu
            self.t_estado = 0.0
            self.chao = False

    class _Particula(object):
        def __init__(self, x, y, vx, vy, vida, cor, tam):
            self.x, self.y, self.vx, self.vy = x, y, vx, vy
            self.vida = self.vida0 = vida
            self.cor = cor
            self.tam = tam

    class Parkour(renpy.Displayable):
        GRAV = 2250.0
        PULO = -990.0
        VEL = 360.0
        LINHA_GAP = 100
        DESLOC = 120          # zigue-zague das linhas em volta do centro
        GAP_PALAVRA = 34
        MARGEM_PE = 22        # tolerância para pousar na beirada

        def __init__(self, **kw):
            super(Parkour, self).__init__(**kw)
            self.linhas, self.titulo = _linhas_poema_sayori()
            self.palavras = None
            self.particulas = []
            self.poeira = [(renpy.random.randint(0, 1280), renpy.random.randint(0, 720), renpy.random.random()) for _ in range(40)]
            self.mundo_h = 720
            self.px, self.py = 200.0, 0.0
            self.vx = self.vy = 0.0
            self.no_chao = False
            self.t_ar = 0.0
            self.olha_esq = False
            self.cam = 0.0
            self.tremor = 0.0
            self.ultimo_st = None
            self.teclas = set()
            self.pedido_pulo = False
            self.checkpoint = None
            self.chao_atual = None
            self.fim = False
            self.t_fim = 0.0
            self.saiu = False
            self.t_total = 0.0
            self.quedas = 0

            sp = "mod_assets/parkour/"
            self.lagrima_y = 70
            def par(nome):
                return [renpy.displayable(sp + nome), renpy.displayable(im.Flip(sp + nome, horizontal=True))]
            self.f_parado = par("mc3_parado.png")
            self.f_corre = [par("mc3_corre%d.png" % i) for i in range(6)]
            self.f_pulo = par("mc3_pulo.png")
            # Sprite próprio: ponha sayori_chora1.png e sayori_chora2.png em
            # mod_assets/parkour/ (PNG transparente, uns 90x110) que o jogo usa sozinho.
            if renpy.loadable(sp + "sayori_chora1.png"):
                q1 = sp + "sayori_chora1.png"
                q2 = sp + "sayori_chora2.png"
                if not renpy.loadable(q2):
                    q2 = q1
                self.sayori = [renpy.displayable(q1), renpy.displayable(q2)]
            else:
                # Sprite oficial dela chorando, reduzido a 44x44 e ampliado sem
                # suavizar: vira pixel art na hora, a partir da imagem do jogo.
                def pixelar(rosto):
                    d = "images/sayori/"
                    corpo = im.Composite((960, 960), (0, 0), d + "1l.png", (0, 0), d + "1r.png", (0, 0), d + rosto + ".png")
                    busto = im.Crop(corpo, (290, 96, 420, 420))
                    return renpy.displayable(im.Scale(im.Scale(busto, 44, 44), 132, 132, bilinear=False))
                self.sayori = [pixelar("v"), pixelar("w")]
                self.lagrima_y = 66
            self.papel = renpy.displayable(im.Scale("images/bg/poem.jpg", 1280, 720))
            self.vinheta = renpy.displayable("images/bg/vignette.png")
            self.ponto = Solid("#000")
            self.txt_titulo = Text(self.titulo, style="poema_parkour_titulo", substitute=False) if self.titulo else None
            self.dica = Text(u"SETAS ou A D para andar   ·   ESPAÇO para pular", style="parkour_dica")
            self.dica2 = Text(u"Alcance a Sayori.", style="parkour_dica")
            self.dica_sair = Text(u"ENTER para desistir", style="parkour_dica")
            self.cores = {}

        def _cor(self, c):
            if c not in self.cores:
                self.cores[c] = Solid(c)
            return self.cores[c]

        def _montar(self, st, at):
            n = len(self.linhas)
            self.mundo_h = n * self.LINHA_GAP + 520
            base = self.mundo_h - 160
            self.palavras = []
            inicio_fragil = int(n * 0.55)
            for i, linha in enumerate(self.linhas):
                y = base - i * self.LINHA_GAP
                ws = []
                for j, palavra in enumerate(linha.split()):
                    fragil = (i >= inicio_fragil) and ((i + j) % 4 == 1) and i < n - 1
                    p = _Palavra(palavra, fragil)
                    w, h = renpy.render(p.txt, 1280, 720, st, at).get_size()
                    p.w, p.h = int(w), int(h)
                    ws.append(p)
                total = sum(p.w for p in ws) + self.GAP_PALAVRA * (len(ws) - 1)
                cx = 640 + (-self.DESLOC if i % 2 == 0 else self.DESLOC)
                x = int(cx - total / 2.0)
                x = max(60, min(1220 - total, x))
                for p in ws:
                    p.x, p.y = x, y
                    x += p.w + self.GAP_PALAVRA
                self.palavras.extend(ws)
            chao = _Palavra(u"", False)
            chao.x, chao.y, chao.w, chao.h = 0, self.mundo_h - 60, 1280, 60
            chao.chao = True
            self.palavras.append(chao)
            self.topo_y = base - (n - 1) * self.LINHA_GAP
            self.px, self.py = 640.0 - self.DESLOC, float(chao.y)
            self.checkpoint = (self.px, self.py)
            self.cam = self.mundo_h - 720.0
            # a Sayori fica numa plataforma própria, acima da última linha
            self.alvo = (640.0, self.topo_y - self.LINHA_GAP)
            nuvem = _Palavra(u"", False)
            nuvem.x, nuvem.y, nuvem.w, nuvem.h = 470, int(self.alvo[1]), 340, 20
            nuvem.chao = True
            self.plataforma_sayori = nuvem
            self.palavras.append(nuvem)

        def _soltar_poeira(self, x, y, n=8, cor="#00000060"):
            for _ in range(n):
                self.particulas.append(_Particula(x, y, renpy.random.uniform(-120, 120), renpy.random.uniform(-160, -40),
                                                  renpy.random.uniform(0.25, 0.5), cor, renpy.random.randint(3, 6)))

        def _atualizar(self, dt):
            self.t_total += dt
            esq = (_pg.K_LEFT in self.teclas) or (_pg.K_a in self.teclas)
            dir_ = (_pg.K_RIGHT in self.teclas) or (_pg.K_d in self.teclas)
            alvo_vx = (dir_ - esq) * self.VEL
            self.vx += (alvo_vx - self.vx) * min(1.0, dt * (16.0 if self.no_chao else 9.0))
            if esq and not dir_:
                self.olha_esq = True
            elif dir_ and not esq:
                self.olha_esq = False

            self.t_ar = 0.0 if self.no_chao else self.t_ar + dt
            if self.pedido_pulo and (self.no_chao or self.t_ar < 0.12):
                self.vy = self.PULO
                self.no_chao = False
                self.t_ar = 1.0
                self._soltar_poeira(self.px, self.py, 5)
            self.pedido_pulo = False

            # pulo mais baixo se soltar o botão cedo
            segurando = any(k in self.teclas for k in (_pg.K_SPACE, _pg.K_UP, _pg.K_w, _pg.K_z))
            grav = self.GRAV * (1.0 if (segurando or self.vy > 0) else 1.8)
            self.vy = min(1300.0, self.vy + grav * dt)
            antes_y = self.py
            self.px = max(28.0, min(1252.0, self.px + self.vx * dt))
            self.py += self.vy * dt

            estava_no_chao = self.no_chao
            self.no_chao = False
            if self.vy >= 0:
                for p in self.palavras:
                    if p.estado == "caiu":
                        continue
                    topo = p.y + (0 if p.chao else 8)
                    if antes_y <= topo + 2 and self.py >= topo and p.x - self.MARGEM_PE <= self.px <= p.x + p.w + self.MARGEM_PE:
                        self.py = topo
                        if not estava_no_chao and self.vy > 500:
                            self._soltar_poeira(self.px, topo, 7)
                        self.vy = 0.0
                        self.no_chao = True
                        if self.chao_atual is not p:
                            self.chao_atual = p
                            if p.fragil and p.estado == "ok":
                                p.estado = "tremendo"
                                p.t_estado = 0.0
                            elif not p.fragil:
                                self.checkpoint = (min(max(self.px, p.x + 10), p.x + p.w - 10), topo)
                        break
            if not self.no_chao:
                self.chao_atual = None

            for p in self.palavras:
                if p.estado == "tremendo":
                    p.t_estado += dt
                    if p.t_estado > 1.1:
                        p.estado = "caiu"
                        p.t_estado = 0.0
                        self.tremor = 0.25
                        renpy.sound.play("sfx/glitch1.ogg")
                        for _ in range(14):
                            self.particulas.append(_Particula(p.x + renpy.random.uniform(0, p.w), p.y - 12,
                                                              renpy.random.uniform(-60, 60), renpy.random.uniform(-40, 120),
                                                              renpy.random.uniform(0.4, 0.8), "#9a0000", renpy.random.randint(3, 5)))
                elif p.estado == "caiu":
                    p.t_estado += dt
                    if p.t_estado > 2.2:
                        p.estado = "ok"

            if self.py > self.cam + 720 + 160:
                self.px, self.py = self.checkpoint
                self.vx = self.vy = 0.0
                self.quedas += 1
                self.tremor = 0.3
                renpy.sound.play("sfx/s_kill_glitch1.ogg")

            alvo_cam = max(0.0, min(self.mundo_h - 720.0, self.py - 460.0))
            self.cam += (alvo_cam - self.cam) * min(1.0, dt * 5.0)

            # choro da Sayori fica mais alto conforme ele se aproxima
            dist = abs(self.py - self.alvo[1])
            vol = max(0.08, min(1.0, 1.0 - dist / float(self.mundo_h)))
            renpy.music.set_volume(vol, delay=0.2, channel="choro")

            # lágrimas caindo da Sayori
            if renpy.random.random() < dt * 9:
                ax, ay = self.alvo
                lado = renpy.random.choice((-1, 1))
                self.particulas.append(_Particula(ax + lado * 18, ay - self.lagrima_y, lado * renpy.random.uniform(10, 50), renpy.random.uniform(-80, 0),
                                                  1.0, "#7fb6ff", 5))

            ax, ay = self.alvo
            if abs(self.px - ax) < 80 and abs(self.py - ay) < 30:
                self.fim = True
                self.t_fim = 0.0

        def _atualizar_particulas(self, dt):
            vivas = []
            for q in self.particulas:
                q.vida -= dt
                if q.vida <= 0:
                    continue
                q.vy += 900 * dt
                q.x += q.vx * dt
                q.y += q.vy * dt
                vivas.append(q)
            self.particulas = vivas[-250:]

        def render(self, width, height, st, at):
            try:
                return self._render(width, height, st, at)
            except Exception:
                # Se der algum erro no minijogo, registra e pula ele, sem travar o jogo.
                _log_erro_mod("erro no parkour")
                self.fim = True
                self.saiu = True
                renpy.timeout(0)
                return renpy.Render(1280, 720)

        def _render(self, width, height, st, at):
            if self.palavras is None:
                self._montar(st, at)
            if self.ultimo_st is None:
                self.ultimo_st = st
            dt = max(0.0, min(0.05, st - self.ultimo_st))
            self.ultimo_st = st
            if not self.fim:
                self._atualizar(dt)
            else:
                self.t_fim += dt
            self._atualizar_particulas(dt)
            self.tremor = max(0.0, self.tremor - dt)

            r = renpy.Render(1280, 720)
            cam = int(self.cam)
            tx = ty = 0
            if self.tremor > 0:
                tx = renpy.random.randint(-6, 6)
                ty = renpy.random.randint(-4, 4)

            papel = renpy.render(self.papel, 1280, 720, st, at)
            y0 = -(cam % 720) + ty
            r.blit(papel, (tx, y0))
            r.blit(papel, (tx, y0 + 720))

            # título do poema lá no topo
            if self.txt_titulo is not None:
                tr = renpy.render(self.txt_titulo, 1280, 720, st, at)
                tw, th = tr.get_size()
                r.blit(tr, (int(640 - tw / 2) + tx, int(self.alvo[1] - 260 - cam) + ty))

            # plataforma da Sayori (uma linha de lápis)
            pl = self.plataforma_sayori
            linha = renpy.render(self._cor("#5a3a3a"), pl.w, 3, st, at)
            r.blit(linha, (pl.x + tx, pl.y - cam + ty))

            for p in self.palavras:
                if p.chao or p.estado == "caiu":
                    continue
                sy = p.y - cam - p.h + 14 + ty
                if sy < -60 or sy > 760:
                    continue
                ox = tx
                d = p.txt
                if p.estado == "tremendo":
                    ox += renpy.random.randint(-3, 3)
                    if p.t_estado > 0.5:
                        d = p.txt_ruim
                elif p.fragil:
                    ox += int(math.sin(st * 6 + p.x) * 1.5)
                r.blit(renpy.render(p.sombra, 1280, 720, st, at), (p.x + ox + 3, sy + 3))
                r.blit(renpy.render(d, 1280, 720, st, at), (p.x + ox, sy))

            # Sayori chorando
            ax, ay = self.alvo
            s = self.sayori[int(st * 1.5) % 2]
            sr = renpy.render(s, 1280, 720, st, at)
            sw, sh = sr.get_size()
            soluco = int(abs(math.sin(st * 7)) * 4)
            r.blit(sr, (int(ax - sw / 2) + tx, int(ay - cam - sh + soluco) + ty))

            # protagonista
            lado = 1 if self.olha_esq else 0
            if not self.no_chao:
                f = self.f_pulo[lado]
            elif abs(self.vx) > 40:
                f = self.f_corre[int(st * 13) % 6][lado]
            else:
                f = self.f_parado[lado]
            fr = renpy.render(f, 1280, 720, st, at)
            fw, fh = fr.get_size()
            r.blit(fr, (int(self.px - fw / 2) + tx, int(self.py - cam - fh + 4) + ty))

            # partículas
            for q in self.particulas:
                a = max(0.0, q.vida / q.vida0)
                pr = renpy.render(Transform(self._cor(q.cor), alpha=a), q.tam, q.tam, st, at)
                r.blit(pr, (int(q.x) + tx, int(q.y - cam) + ty))

            # poeira de luz flutuando
            for (dx, dy, k) in self.poeira:
                yy = (dy - st * (10 + 20 * k)) % 720
                xx = dx + math.sin(st * (0.5 + k) + dy) * 12
                pr = renpy.render(Transform(self._cor("#ffffff"), alpha=0.25 + 0.3 * k), 3, 3, st, at)
                r.blit(pr, (int(xx), int(yy)))

            r.blit(renpy.render(self.vinheta, 1280, 720, st, at), (0, 0))

            # barra de progresso na direita
            prog = 1.0 - max(0.0, min(1.0, (self.py - self.alvo[1]) / float(self.mundo_h - 60 - self.alvo[1])))
            r.blit(renpy.render(self._cor("#00000055"), 6, 400, st, at), (1250, 160))
            r.blit(renpy.render(self._cor("#ff9ab3"), 6, max(1, int(400 * prog)), st, at), (1250, 160 + int(400 * (1 - prog))))

            if self.t_total < 8.0:
                r.blit(renpy.render(self.dica, 1280, 720, st, at), (36, 20))
                r.blit(renpy.render(self.dica2, 1280, 720, st, at), (36, 48))
            if self.t_total > 90.0 or self.quedas >= 8:
                r.blit(renpy.render(self.dica_sair, 1280, 720, st, at), (36, 680))

            # chegou: corte seco para o preto
            if self.fim:
                r.blit(renpy.render(self._cor("#000000"), 1280, 720, st, at), (0, 0))
                if not self.saiu:
                    self.saiu = True
                    renpy.timeout(0)
            renpy.redraw(self, 0)
            return r

        def event(self, ev, x, y, st):
            if self.saiu:
                return True
            if quer_voltar(ev):
                return None
            if ev.type == _pg.KEYDOWN and ev.key == _pg.K_ESCAPE:
                self.teclas.clear()
                game_menu_check()
                raise renpy.IgnoreEvent()
            if ev.type == _pg.KEYDOWN:
                self.teclas.add(ev.key)
                if ev.key in (_pg.K_SPACE, _pg.K_UP, _pg.K_w, _pg.K_z):
                    self.pedido_pulo = True
                if ev.key in (_pg.K_RETURN, _pg.K_KP_ENTER) and (self.t_total > 90.0 or self.quedas >= 8):
                    self.fim = True
                raise renpy.IgnoreEvent()
            elif ev.type == _pg.KEYUP:
                self.teclas.discard(ev.key)
                raise renpy.IgnoreEvent()
            return None

        def visit(self):
            out = [self.papel, self.vinheta, self.dica, self.dica2, self.dica_sair] + self.sayori + self.f_parado + self.f_pulo
            for par_ in self.f_corre:
                out += par_
            return out

screen parkour_poema(pk):
    modal True
    add pk

label minijogo_parkour:
    $ quick_menu = False
    window hide(None)
    scene black
    with Dissolve(0.8)
    play music t4 fadein 2.0
    $ renpy.music.set_volume(0.1, channel="choro")
    play choro choro
    python:
        try:
            _pk = Parkour()
        except Exception:
            _log_erro_mod("erro criando o parkour")
            _pk = None
    if _pk is not None:
        $ chama_sem_prender("parkour_poema", _pk)
    # Corte seco: tudo para de uma vez e fica preto.
    stop choro
    stop music
    stop sound
    scene black
    $ renpy.pause(2.0, hard=True)
    return
