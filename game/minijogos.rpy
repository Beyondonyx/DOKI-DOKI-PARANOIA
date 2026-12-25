# minijogos.rpy
# Os oito minijogos, refeitos do zero. Todos devolvem uma nota de 0 a 100.
# O desenho e as contas da tela ficam em kit.rpy; as pecas, em mod_assets/p.

init -2 python:
    C_TXT = TINTA
    C_CLARO = CINZA
    C_ROSA = ROSA

    class Mini(Tela):
        """Base: abertura, contagem, jogo, fim e resultado, com protecao contra erro."""
        nome = ""
        titulo = u""
        regras = []             # (tecla ou None, ingles, portugues, icone); *assim* fica em destaque
        menina = "sayori"
        fundo = "bolas_c"
        tempo = 60.0
        total = 20              # quantos acertos perfeitos dao 100

        DIZ = {
            "sayori": ([(u"Yaaay!", u"Ebaaa!"), (u"Did you see that?!", u"Você viu isso?!"), (u"Again, again!", u"De novo, de novo!"), (u"You're so good at this!", u"Você é muito bom nisso!")],
                       [(u"Oopsie!", u"Opa!"), (u"So close!", u"Foi quase!"), (u"Ehehe... again?", u"Ehehe... de novo?")]),
            "natsuki": ([(u"Nice!", u"Boa!"), (u"Okay, that was good.", u"Tá, essa foi boa."), (u"Hah! Easy!", u"Há! Fácil!"), (u"Not bad, dummy.", u"Nada mal, bobão.")],
                        [(u"HEY!", u"EI!"), (u"Pay attention!", u"Presta atenção!"), (u"What was THAT?", u"O que foi ISSO?")]),
            "yuri": ([(u"Very good.", u"Muito bom."), (u"So careful...", u"Que cuidado..."), (u"Just like that.", u"Bem assim."), (u"That was lovely.", u"Ficou lindo.")],
                     [(u"Ah...", u"Ah..."), (u"Take your time.", u"Vai com calma."), (u"I-It's all right.", u"T-Tudo bem.")]),
            "monika": ([(u"That's it!", u"Isso!"), (u"Perfect!", u"Perfeito!"), (u"Ahaha, nice!", u"Ahaha, boa!"), (u"You're a natural.", u"Você leva jeito.")],
                       [(u"Ouch!", u"Ai!"), (u"So close!", u"Quase!"), (u"Breathe, okay?", u"Respira, tá?")])}
        FINAL = {
            "sayori": [(u"WOW! You're amazing!!", u"UAU! Você é incrível!!"), (u"That was so much fun!", u"Foi muito divertido!"), (u"We did okay, right?", u"A gente foi bem, né?"), (u"Ehehe... at least we laughed!", u"Ehehe... pelo menos a gente riu!")],
            "natsuki": [(u"Okay, WOW. That was awesome!", u"Tá, UAU. Foi demais!"), (u"See? I'm a great teacher.", u"Viu? Eu ensino bem."), (u"It's... fine. I guess.", u"Ficou... ok. Eu acho."), (u"We never speak of this.", u"A gente nunca fala disso.")],
            "yuri": [(u"That was beautiful...", u"Isso foi lindo..."), (u"You have a gentle touch.", u"Você tem jeito pra isso."), (u"I-I enjoyed it a lot.", u"E-Eu gostei bastante."), (u"There's no rush. Really.", u"Não tem pressa. De verdade.")],
            "monika": [(u"I'm honestly impressed!", u"Eu fiquei impressionada!"), (u"We make a good team!", u"A gente é uma boa dupla!"), (u"Not bad at all!", u"Nada mal!"), (u"Ahaha! Let's call it practice.", u"Ahaha! Digamos que foi treino.")]}

        def __init__(self, dificil=0.0, **kw):
            super(Mini, self).__init__(**kw)
            self.dificil = max(0.0, min(1.0, dificil))
            self.fase = "abre"
            self.tf = 0.0           # tempo dentro da fase
            self.tj = 0.0           # tempo de jogo
            self.nota = 0
            self.pts = 0.0
            self.seguidos = self.erros = self.bons = 0
            self.baixo = False
            self.teclas = set()
            self.pops = []          # palavras que pulam: [peca, x, y, idade, tamanho]
            self.cacos = []
            self.tremor = 0.0
            self.humor, self.humor_t = 0, 0.0
            self.dito, self.dito_t = u"", 0.0
            self.fecha = None
            self.sobre = False
            # o segredo: aparece no meio do jogo, sem avisar. Nem toda partida tem (e quem ja viu nao ve de novo)
            self.segredo = self.nome not in store.reparou and renpy.random.random() < 0.75
            self.mom = None         # [falas, qual, tempo]: o jogo para e ela fala
            self.viu_t = 0.0
            self.reparou = False
            self.fila_fala = []     # falas em sequencia sem parar o jogo
            k = nivel_estranho()
            quer, _dev_mini[0] = _dev_mini[0], ""
            ch = dev("chance")
            if ch or quer:
                self.segredo = quer == "segredo" or (not quer and ch == "sempre" and self.nome not in store.reparou)
            self.raro = k > 0 and store.dia >= 4 and renpy.random.random() < 0.06 + 0.07 * k
            self.titulo_mau = renpy.random.uniform(1.6, 3.4) if k >= 2 and renpy.random.random() < 0.12 + 0.12 * k else None
            self.tarja_em = renpy.random.uniform(6, 24) if k >= 2 and renpy.random.random() < 0.12 + 0.12 * k else None
            if ch or quer:
                q = ch == "sempre" and not quer
                self.raro, self.titulo_mau, self.tarja_em = q, renpy.random.uniform(1.6, 3.4) if q else None, renpy.random.uniform(6, 24) if q else None
            # o outro lado do jogo (escuro.rpy)
            self.esc_e = None
            self.esc_t = 0.0
            self.esc_em = None
            self.foi_esc = False
            self.sem_nota = False       # o lado escuro acabou a partida: nota ?
            self.carregou = False
            self.mau = False
            if k >= 2 and self.nome in store.reparou and self.nome not in store.lado_visto and renpy.random.random() < 0.85:
                self.esc_em = renpy.random.uniform(12, 20)
            if ch or quer:
                self.esc_em = 2.0 if quer == "escuro" else (renpy.random.uniform(12, 20) if ch == "sempre" and not quer and self.nome in store.reparou else None)
            self.dev_curto = quer == "escuro"
            self.preparar()

        # --- cada jogo escreve o seu ---
        def preparar(self): pass
        def passo(self, dt): pass
        def cena(self, r): pass
        def clique(self, x, y): pass
        def solta(self, x, y): pass
        def tecla(self, k): pass
        def tecla_solta(self, k): pass
        def comecou(self): pass
        def acabou(self): pass
        def dados(self): return []

        # --- o segredo ---
        def repara(self, falas, para=True, humor=4):
            """Ele reparou em alguma coisa. O jogo para (ou nao) e ela fala."""
            if self.nome not in store.reparou:
                store.reparou.append(self.nome)
            self.segredo = False
            self.reparou = True
            self.pops = []
            if dev("chance") == "sempre" or dev("chance") is None and nivel_estranho() >= 2 and self.nome not in store.lado_visto and renpy.random.random() < 0.7:
                self.esc_em = self.tj + renpy.random.uniform(7, 11)
            self.mau = nivel_estranho() >= 2
            falas = [T(a, b) for a, b in (SEGREDO_MAU[self.nome] if self.mau else falas)]
            if self.mau and para:
                _sustos.mudo = True
                renpy.music.set_volume(0.12, delay=0.6, channel="music")
            if para:
                self.mom = [falas, 0, 0.0, humor]
                self.baixo = False
                self.teclas.clear()
                renpy.sound.play(SOM + "volta.ogg")
            else:
                self.fila_fala = falas
                self.dito_t = 0.0

        # --- o outro lado ---
        def abre_lado(self):
            self.esc_em = None
            try:
                for k in list(self.teclas):
                    self.tecla_solta(k)
                if self.baixo:
                    self.solta(self.mx, self.my)
            except Exception:
                _log_erro_mod("erro soltando o minijogo")
            self.teclas.clear()
            self.baixo = False
            self.pops = []
            self.fila_fala = []
            self.dito_t = 0.0
            self.esc_e, self.esc_t = {}, 0.0
            _sustos.mudo = True         # se ele sair no meio, a proxima fala devolve a musica
            musica_lado(self.nome)
            renpy.music.set_volume(0.0, delay=0.15, channel="music")

        def fecha_lado(self):
            self.esc_e = None
            self.foi_esc = True
            lado_carrega(self.nome, False)
            musica_lado()
            if self.nome not in store.lado_visto:
                store.lado_visto.append(self.nome)
            renpy.music.stop(channel="susto")
            _sustos.volta_som()
            if dev("volta") != "volta":
                # depois do lado escuro nao tem volta: vai direto pro resultado
                self.sem_nota = True
                self.nota = 70          # pra historia, vale uma nota do meio
                self.fase = "nota"
                self.tf = 0.0
                self.mom = None
                self.tarja_em = None
                self.acabou()
                self.reage(4, 99)
            elif self.fase == "jogo":
                self.fala(T(*VOLTOU[self.menina]), 2.6)
                self.reage(1, 2.0)

        def anda_lado(self, r, dt):
            self.esc_t += dt
            try:
                if LADO[self.nome](self, r, self.esc_t, self.esc_e):
                    self.fecha_lado()
            except Exception:
                _log_erro_mod("erro no outro lado de " + self.nome)
                self.fecha_lado()

        def passa_mom(self):
            m = self.mom
            if m[2] < 0.5:
                return
            m[1] += 1
            m[2] = 0.0
            if m[1] >= len(m[0]):
                self.mom = None
                self.viu_t = 3.2
                if self.mau:
                    _sustos.volta_som()
                self.mx, self.my = -99, -99
                renpy.sound.play(SOM + "abre.ogg")

        def momento(self, r):
            """Tudo escurece: so ela e a frase."""
            falas, i, t, h = self.mom
            if self.mau:
                momento_mau(self, r, falas, i, t)
                return
            q = min(1.0, t / 0.4) if i == 0 else 1.0
            self.ret(r, "#2a0d24" + "%02x" % int(int(q * 10) / 10.0 * 0xd8), 0, 0, LARG, ALT)
            self.dela(r, self.menina, h, 640, 40, 0.86, a=q)
            self.ret(r, "#2a0d24cc", 0, 520, LARG, 200)
            s = falas[i]
            self.esc(r, s[:max(1, int(t * 34))], 640 - self.mede(s, 30, F_TXT, 1000)[0] / 2.0, 566, 30, "#ffffff", 0.0, 0.0, F_TXT, larg=1000)
            if t > 0.8 + len(s) / 34.0:
                self.poe(r, "cora", 640, 676 + 4 * math.sin(self.t * 5), z=0.4)

        def aviso_viu(self, r):
            if self.viu_t > 0:
                y = 640 + 120 * (1 - freia((3.2 - self.viu_t) / 0.3)) + 120 * (1 - min(1.0, self.viu_t / 0.3))
                s = T(u"You noticed something.", u"Você reparou numa coisa.")
                w = self.mede(s, 21, F_TIT)[0] + 110
                self.fita(r, "ink", 640, y, w, 44, 0.5)
                self.poe(r, "c11_app_reparei", 640 - w / 2 + 34, y + 20, z=0.7)
                self.esc(r, s, 658, y + 19, 21, "#ffffff", 0.5, 0.5, F_TIT)

        # --- respostas do jogo ---
        def som(self, n):
            renpy.sound.play(SOM + n + ".ogg")

        def fala(self, s, t=1.7):
            self.dito, self.dito_t = s, t

        def reage(self, h, t=1.3):
            self.humor, self.humor_t = h, t

        def julga(self, q, x, y):
            """q: 0 errou, 1 bom, 2 otimo, 3 perfeito."""
            self.pops = [p for p in self.pops if p[3] > 0.25 or abs(p[1] - x) > 60]
            self.pops.append(["c10_p_" + ("erro", "bom", "otimo", "perfeito")[q] + "_" + _lg(), x, y, 0.0, self.tam_pop])
            if q == 0:
                self.erros += 1
                self.seguidos = 0
                self.tremor = 0.28
                self.som("erro")
                self.reage(3)
                self.reclama(1)
            else:
                self.pts += (0.0, 0.55, 0.8, 1.0)[q]
                self.bons += 1
                self.seguidos += 1
                self.som("certo" if q > 1 else "pop")
                self.solta_cacos(x, y, 5 + q * 4)
                self.reage(2 if q == 3 else 1)
                if self.seguidos % 6 == 0:
                    self.fala(T(*renpy.random.choice(self.DIZ[self.menina][0])), 2.0)
                else:
                    self.reclama(0)
            self.nota = int(max(0, min(100, 100.0 * self.pts / self.total)))

        def reclama(self, q):
            """Ela sempre responde ao que ele fez. So nao fala por cima dela mesma nem repete a ultima."""
            if self.dito_t > 0 or self.fila_fala or self.t - getattr(self, "_falou", -9) < 2.4:
                return
            l = [f for f in self.DIZ[self.menina][q] if f is not getattr(self, "_ult", None)] or self.DIZ[self.menina][q]
            self._ult = renpy.random.choice(l)
            self._falou = self.t
            self.fala(T(*self._ult))

        def solta_cacos(self, x, y, n=12):
            if len(self.cacos) > 90:
                return
            for i in range(n):
                a = 6.283 * i / n + renpy.random.uniform(-0.3, 0.3)
                v = renpy.random.uniform(140, 420)
                self.cacos.append([x, y, math.cos(a) * v, math.sin(a) * v - 120, renpy.random.uniform(0.5, 0.95),
                    renpy.random.choice(("caco", "caco2", "caco3", "caco3")), renpy.random.randint(0, 3) * 90])

        def termina(self, palavra="fim"):
            if self.fase == "jogo":
                self.fase = "fim"
                self.tf = 0.0
                self.palavra = palavra
                self.nota = int(max(0, min(100, self.nota)))
                self.som("fim")
                self.acabou()

        def nivel(self):
            return 0 if self.nota >= 88 else (1 if self.nota >= 68 else (2 if self.nota >= 40 else 3))

        # --- pecas da tela ---
        def garota(self, r, x, y=70, z=0.8, a=1.0):
            pulo = 0
            if self.humor in (1, 2) and self.humor_t > 0.7:
                pulo = abs(math.sin(self.humor_t * 11.0)) * 16
            y += math.sin(self.t * 1.8) * 3 - pulo
            if self.humor == 3 and self.humor_t > 0.8:
                x += math.sin(self.t * 46) * 9 * (self.humor_t - 0.8) / 0.5      # leva um susto quando erra
            self.dela(r, self.menina, self.humor if self.humor_t > 0 else 0, x, y, z, COR_DELA[self.menina], a=a)
            if self.fase == "jogo" and self.tarja_em is not None and self.tarja_em <= self.tj < self.tarja_em + 0.5:
                b, c, w, h = OLHOS[self.menina]
                tarja(self, r, x + (b - 480) * z, y + c * z, w * z, h * z, self.tj - self.tarja_em)

        def balao(self, r, x, y, ax=0.5):
            if self.dito and self.dito_t > 0:
                k = mola(min(1.0, (1.9 - min(1.9, self.dito_t)) / 0.2)) if self.dito_t > 1.4 else 1.0
                w = 54 + 12.5 * len(self.dito)
                x = max(12, min(LARG - w - 12, x - w * ax))
                self.quadro(r, "fala", x, y - 8 * k, w, 74, 17, 24)
                self.esc(r, self.dito, x + w / 2 - 3, y + 31 - 8 * k, 22, TINTA, 0.5, 0.5, F_TIT)

        def hud(self, r):
            if self.tempo:
                v = max(0.0, 1.0 - self.tj / self.tempo)
                self.fita(r, "ink", 480, 8, 330, 44)
                self.ret(r, "#5a2c4d", 512, 22, 262, 14)
                self.ret(r, ROSA if v > 0.25 or int(self.t * 6) % 2 else "#ffffff", 512, 22, 262 * v, 14)
                self.poe(r, "cora", 504, 29, z=0.62 + (0.1 * abs(math.sin(self.t * 7)) if v < 0.25 else 0))

        tam_pop = 1.0

        # --- motor ---
        def desenha(self, r0):
            dt = self.dt
            if self.esc_e is not None:
                self.anda_lado(r0, dt)
                return
            if self.dev_curto and self.nome == "piano" and self.fase == "jogo" and self.tj > 2.0:
                self.termina()
            # no piano a musica nao pode parar: o outro lado vem depois da ultima nota
            if self.esc_em is not None and not self.mom and (self.fase == "jogo" and self.tj >= self.esc_em and self.nome != "piano" or self.nome == "piano" and self.fase == "fim" and self.tf > 1.4):
                self.abre_lado()
            if self.esc_em is not None and not self.carregou and self.fase != "abre":
                self.carregou = True
                lado_carrega(self.nome)
            self.tf += dt
            self.humor_t = max(0.0, self.humor_t - dt)
            self.dito_t = max(0.0, self.dito_t - dt)
            self.tremor = max(0.0, self.tremor - dt)
            self.viu_t = max(0.0, self.viu_t - dt)
            if self.fila_fala and self.dito_t <= 0:
                self.fala(self.fila_fala.pop(0), 2.7)
            for p in self.pops:
                p[3] += dt
            self.pops = [p for p in self.pops if p[3] < 0.85]
            for c in self.cacos:
                c[0] += c[2] * dt
                c[1] += c[3] * dt
                c[3] += 900 * dt
                c[4] -= dt
            self.cacos = [c for c in self.cacos if c[4] > 0]
            if self.fase == "conta" and self.tf > 1.0:
                self.fase = "jogo"
                self.tf = 0.0
                self.comecou()
            elif self.fase == "jogo" and self.mom:
                self.mom[2] += dt
            elif self.fase == "jogo":
                self.tj += dt
                self.passo(dt)
                if self.fase == "jogo" and self.tempo and self.tj >= self.tempo:
                    self.termina("acabou")
            elif self.fase == "fim" and self.tf > 1.5:
                self.fase = "nota"
                self.tf = 0.0
                self.reage((2, 1, 0, 3)[self.nivel()], 99)
            if self.fase == "abre":
                self.abertura(r0)
                return
            if self.fase == "nota":
                self.resultado(r0)
                return
            r = renpy.Render(LARG, ALT)
            self.cena(r)
            self.hud(r)
            for c in self.cacos:
                self.poe(r, c[5], c[0], c[1], a=min(1.0, c[4] * 2.5), g=c[6])
            for p in self.pops:
                k = mola(min(1.0, p[3] / 0.16))
                self.poe(r, p[0], p[1], p[2] - 26 * freia(p[3] / 0.6), z=k * p[4], a=min(1.0, (0.85 - p[3]) * 5))
            q = self.tremor * 34
            r0.blit(r, (int(math.sin(self.t * 70) * q), int(math.cos(self.t * 57) * q * 0.6)))
            self.aviso_viu(r0)
            if self.mom:
                self.momento(r0)
            if self.fase == "conta":
                k = mola(min(1.0, self.tf / 0.22)) * (1.0 + 0.5 * max(0.0, self.tf - 0.75) / 0.25)
                self.ret(r0, "#2a0d2466", 0, 0, LARG, ALT)
                self.poe(r0, "faixa", 640 - (1 - freia(self.tf / 0.3)) * 1400, 360)
                self.poe(r0, "c10_p_ja_" + _lg(), 640, 362, z=k * 0.95, a=min(1.0, (1.05 - self.tf) * 5))
            elif self.fase == "fim":
                self.ret(r0, "#2a0d2477", 0, 0, LARG, ALT)
                self.poe(r0, "faixa", 640 + (1 - freia(self.tf / 0.3)) * 1400, 360)
                self.poe(r0, "c10_p_" + self.palavra + "_" + _lg(), 640, 362, z=mola(min(1.0, self.tf / 0.3)))

        def abertura(self, r):
            if dev("abre") == "antigo":
                self.abertura_antiga(r)
                return
            t = self.tf
            if not getattr(self, "_abriu", False):
                self._abriu = True
                renpy.sound.play(SOM + "comeca.ogg")
            g = self.menina
            self.poe(r, "mod_assets/p/c33_f_%s.jpg" % self.nome, 640, 360, z=1.02 + 0.02 * freia(t / 6.0), fino=True)
            self.dela(r, g, 1, 238 - (1 - freia(t / 0.45)) * 500, 44 + 4 * math.sin(t * 1.6), 1.0, COR_DELA[g], 18, 8)
            # o nome do jogo e de quem joga
            q = freia((t - 0.10) / 0.35)
            mau = self.titulo_mau is not None and self.titulo_mau <= t < self.titulo_mau + 0.12
            x = 476 + (1 - q) * 300
            self.esc(r, T(u"with %s", u"com a %s") % NOMES[g], x + 2, 40, 23, "#ffe3ee", 0.0, 0.5, F_TIT, a=q)
            if mau:
                self.poe(r, "c12_t_" + self.nome + "_" + _lg(), 740, 104, z=0.9)
            else:
                s = T(*_TIT[self.nome])
                self.esc(r, s, x + 3, 104, 78, "#2a0d2499", 0.0, 0.5, F_TIT, a=q)
                self.esc(r, s, x, 99, 78, "#ffffff", 0.0, 0.5, F_TIT, a=q)
            v = store.jogos_vistos.get(self.nome)
            if v is not None and q > 0.9:
                self.poe(r, "c30_nota_q" if v < 0 else "c10_nota_" + ("S" if v >= 88 else ("A" if v >= 68 else ("B" if v >= 40 else "C"))), 1192, 92, z=0.42 * mola(min(1.0, max(0.0, (t - 0.5) / 0.3))))
            # quatro cartoes com um pedaco do jogo de verdade
            for i, (k, en, pt, ic) in enumerate(self.regras):
                q = freia((t - 0.22 - i * 0.09) / 0.3)
                if q <= 0:
                    continue
                cx, cy = 658 + (i % 2) * 394, 256 + (i // 2) * 190 + (1 - q) * 90
                self.poe(r, "c33_carta", cx, cy, a=q)
                if q < 0.6:
                    continue
                f = "c33_%s_%d" % (self.nome, i)
                if self.nome == "debate" and i in (1, 3):
                    f += "_" + _lg()
                self.poe(r, f, cx - 104, cy - 6, z=1.0)
                self.poe(r, "c33_num_" + g, cx - 176, cy - 80, z=1.0)
                self.esc(r, u"%d" % (i + 1), cx - 176, cy - 82, 18, "#ffffff", 0.5, 0.5, F_TIT)
                y = cy - 6
                if k:
                    k = T(u"SPACE", u"ESPAÇO") if k == u"SPACE" else k
                    w = 54 if len(k) < 3 else 112
                    self.quadro(r, "tecla_g", cx - 14, cy - 80, w, 48, 16)
                    self.esc(r, k, cx - 14 + w / 2.0, cy - 60, 20 if len(k) < 6 else 17, TINTA, 0.5, 0.5, F_TIT)
                    y += 24
                self.rico_linhas(r, T(en, pt), cx - 14, y, 20, 196, 116 if k else 150)
            self.botao(r, 1050, 646, T(u"Let's go!", u"Bora!"), t > 0.5)
            # carrega os rostos dela agora, um por vez, para o jogo nao engasgar depois
            for i in range(6):
                if t > 0.6 + i * 0.12:
                    self.dela(r, g, i, -2600, 0, 0.8, COR_DELA[g])

        def rico_linhas(self, r, s, x, y, tam, larg, alt):
            """Texto em varias linhas com os *destaques* na cor dela. y e o meio do bloco."""
            p = []
            for i, q in enumerate(s.split(u"*")):
                for w in q.split():
                    # pontuacao solta gruda na palavra de antes
                    cola = bool(p) and q[:1] != u" " and w == q.split()[0] and not (i and s.split(u"*")[i - 1][-1:] == u" ")
                    p.append((w, i % 2, cola))
            while True:
                esp = tam * 0.27
                l, at, lw = [], [], 0.0
                for w, d, cola in p:
                    a = self.mede(w, tam, F_TIT if d else F_TXT)[0]
                    e = 0 if cola or not at else esp
                    if at and lw + e + a > larg and not cola:
                        l.append(at)
                        at, lw, e = [], 0.0, 0
                    at.append((w, d, lw + e))
                    lw += e + a
                l.append(at)
                h = tam * 1.28
                if len(l) * h <= alt or tam <= 14:
                    break
                tam -= 1
            y0 = y - len(l) * h / 2.0 + h / 2.0
            for i, at in enumerate(l):
                for w, d, dx in at:
                    self.esc(r, w, x + dx, y0 + i * h, tam, self.FORTE[self.menina] if d else TINTA, 0.0, 0.5, F_TIT if d else F_TXT)

        def abertura_antiga(self, r):
            t = self.tf
            if not getattr(self, "_abriu", False):
                self._abriu = True
                renpy.sound.play(SOM + "comeca.ogg")
            self.bolas(r, "c6_bolinhas")
            e = freia(t / 0.35)
            self.poe(r, "faixa", 640 - (1 - e) * 900, 560, z=1.2)
            self.dela(r, self.menina, 1, 250 - (1 - freia(t / 0.45)) * 500, 30, 0.98, COR_DELA[self.menina], 26, 12)
            mau = self.titulo_mau is not None and self.titulo_mau <= t < self.titulo_mau + 0.12
            self.poe(r, ("c12_t_" if mau else "c10_t_") + self.nome + "_" + _lg(), 850, 120, z=mola(min(1.0, (t - 0.12) / 0.3)))
            for i, (k, en, pt, ic) in enumerate(self.regras):
                q = freia((t - 0.25 - i * 0.1) / 0.3)
                if q <= 0:
                    continue
                x, y = 462 + (1 - q) * 800, 206 + i * 88
                self.quadro(r, "c4_carta_" + self.menina, x, y, 764, 80, 108, 39)
                z = mola(min(1.0, max(0.0, (t - 0.45 - i * 0.1) / 0.25)))
                self.poe(r, "c4_i_" + ic, x + 47, y + 35 - 2 * abs(math.sin(t * 3 + i)), z=0.95 * z)
                tx = x + 112
                if k:
                    k = T(u"SPACE", u"ESPAÇO") if k == u"SPACE" else k
                    w = 58 if len(k) < 3 else 118
                    self.quadro(r, "tecla_g", tx, y + 9, w, 56, 16)
                    self.esc(r, k, tx + w / 2.0, y + 33, 22 if len(k) < 6 else 18, TINTA, 0.5, 0.5, F_TIT)
                    tx += w + 14
                self.rico(r, T(en, pt), tx, y + 34, 22, x + 716 - tx)
            self.botao(r, 1040, 640, T(u"Let's go!", u"Bora!"), t > 0.5)
            # carrega os rostos dela agora, um por vez, para o jogo nao engasgar depois
            for i in range(6):
                if t > 0.6 + i * 0.12:
                    self.dela(r, self.menina, i, -2600, 0, 0.8, COR_DELA[self.menina])

        def rico(self, r, s, x, y, tam, larg):
            """Uma linha de texto com os *destaques* na cor dela. Diminui se nao couber."""
            p = []
            for i, q in enumerate(s.split(u"*")):
                if q:
                    p.append((q.strip(), i % 2, q[:1] == u" ", q[-1:] == u" "))
            while True:
                esp = tam * 0.27
                w = [self.mede(q[0], tam, F_TIT if q[1] else F_TXT)[0] if q[0] else 0 for q in p]
                e = [esp if i and (q[2] or p[i - 1][3]) else 0 for i, q in enumerate(p)]
                if sum(w) + sum(e) <= larg or tam <= 15:
                    break
                tam -= 1
            for q, a, b in zip(p, w, e):
                x += b
                if q[0]:
                    self.esc(r, q[0], x, y, tam, self.FORTE[self.menina] if q[1] else TINTA, 0.0, 0.5, F_TIT if q[1] else F_TXT)
                x += a

        FORTE = {"sayori": "#d94a35", "natsuki": "#dc2f78", "yuri": "#6a53c4", "monika": "#1f8a75"}

        def botao(self, r, x, y, s, mostra=True):
            w = 270
            self.bt = (x - w / 2, y - 36, w, 72)
            if not mostra:
                return
            em = self.dentro(self.mx, self.my, self.bt)
            if em and not self.sobre:
                renpy.sound.play(SOM + "passa.ogg")
            self.sobre = em
            y -= 3 * abs(math.sin(self.t * 3)) if not em else 5
            if em:
                self.poe(r, "estrela", x - 116, y, z=0.86, g=int(self.t * 60) % 360)
            self.quadro(r, "c4_bt_h" if em else "c4_bt", x - w / 2, y - 39, w, 80, 108, 39)
            self.esc(r, s, x - 2, y - 5, 31, ROSA if em else "#ffffff", 0.5, 0.5, F_TIT)

        def resultado(self, r):
            t = self.tf
            n = 3 if self.sem_nota else self.nivel()
            self.bolas(r, "c6_bolinhas" if n < 3 else "c10_bolinhas_i")
            self.poe(r, "faixa", 640, 560, z=1.2)
            self.dela(r, self.menina, (2, 1, 0, 4)[n], 1040 + (1 - freia(t / 0.4)) * 500, 30, 0.98, COR_DELA[self.menina], 26, 12)
            self.poe(r, "c10_t_" + self.nome + "_" + _lg(), 420, 88, z=0.8)
            # o selo: a renda gira devagar e a nota carimba em cima
            q = mola(min(1.0, max(0.0, (t - 0.2) / 0.35)))
            self.poe(r, "c4_renda", 226, 316, z=0.94 * q, g=int(t * 9) % 360)
            if t > 0.5:
                k = 1.0 + 1.4 * max(0.0, 1.0 - (t - 0.5) / 0.16)
                self.poe(r, "c30_nota_q" if self.sem_nota else "c10_nota_" + "SABC"[n], 228, 318, z=0.94 * k)
                if not getattr(self, "_bateu", False):
                    self._bateu = True
                    self.som("certo" if n < 3 else "erro")
            for i in range(3):
                q = mola(min(1.0, max(0.0, (t - 0.75 - i * 0.16) / 0.25)))
                self.poe(r, "estrela" if i < 3 - n else "c4_estrela_v", 146 + i * 80, 508 + (10 if i == 1 else 0), z=0.44 * q, g=(-10, 0, 10)[i])
            d = [(T(u"Score", u"Nota"), u"%d" % int(self.nota * min(1.0, t / 0.8)), "trophy")] + self.dados() if not self.sem_nota else [(T(u"Score", u"Nota"), u"?", "trophy")]
            y0 = 324 - len(d[:4]) * 44
            for i, (a, b, ic) in enumerate(d[:4]):
                q = freia((t - 0.15 - i * 0.1) / 0.3)
                x, y = 440 - (1 - q) * 900, y0 + i * 88
                self.quadro(r, "c4_carta_" + self.menina, x, y, 408, 80, 108, 39)
                self.poe(r, "c4_i_" + ic, x + 47, y + 35, z=0.95)
                self.esc(r, a, x + 110, y + 34, 22, TINTA, 0.0, 0.5)
                self.esc(r, b, x + 358, y + 33, 32 if i == 0 else 28, self.FORTE[self.menina] if i == 0 else TINTA, 1.0, 0.5, F_TIT)
            if t > 0.8:
                s = T(*(FINAL_PIOR[self.menina] if self.foi_esc else FINAL_RARO[self.menina] if self.raro else self.FINAL[self.menina][n]))
                w = self.mede(s, 23, F_TIT)[0] + 66
                z = mola(min(1.0, (t - 0.8) / 0.2))
                self.cresce(r, "c2_op", 838 - w, 508, w, 66, 34, 26, z)
                if z > 0.85:
                    self.esc(r, s, 838 - w / 2.0 - 9, 536, 23, TINTA, 0.5, 0.5, F_TIT)
            if self.reparou and t > 1.1:
                k = freia((t - 1.1) / 0.3)
                self.fita(r, "rosa", 640, 610 + 140 * (1 - k), 450, 44, 0.5)
                self.poe(r, "c11_app_reparei", 452, 630 + 140 * (1 - k), z=0.74)
                self.esc(r, T(u"New on your phone: Little things", u"Novo no celular: Reparei"), 660, 629 + 140 * (1 - k), 19, "#ffffff", 0.5, 0.5, F_TIT)
            self.botao(r, 228, 640, T(u"Continue", u"Continuar"), t > 0.9)

        def cresce(self, r, n, x, y, w, h, b, by, k):
            """Um balao abrindo a partir da pontinha da direita."""
            a, c = max(b * 2 + 4, w * k), max(by * 2 + 2, h * k)
            self.quadro(r, n, x + w - a, y + (h - c) / 2, a, c, b, by)

        def deu_erro(self):
            self.fecha = 50
            renpy.timeout(0)

        def event(self, ev, x, y, st):
            if self.fecha is not None:
                return self.fecha
            if quer_voltar(ev):
                return None
            if ev.type in (_pg.MOUSEMOTION, _pg.MOUSEBUTTONDOWN, _pg.MOUSEBUTTONUP):
                self.mx, self.my = x, y
            if ev.type == _pg.KEYDOWN and ev.key == _pg.K_ESCAPE:
                self.teclas.clear()
                self.baixo = False
                game_menu_check()
                raise renpy.IgnoreEvent()
            aperta = (ev.type == _pg.MOUSEBUTTONDOWN and ev.button == 1)
            meu = ev.type in (_pg.KEYDOWN, _pg.KEYUP, _pg.MOUSEBUTTONDOWN, _pg.MOUSEBUTTONUP)
            if self.esc_e is not None:
                if ev.type in (_pg.KEYDOWN, _pg.MOUSEBUTTONDOWN):
                    self.esc_e["mexeu"] = True
            elif self.fase in ("abre", "nota"):
                ok = (aperta and self.dentro(x, y, getattr(self, "bt", (0, 0, 0, 0)))) or (ev.type == _pg.KEYDOWN and ev.key in (_pg.K_RETURN, _pg.K_KP_ENTER))
                if ok and self.fase == "abre" and self.tf > 0.4:
                    self.fase = "conta"
                    self.tf = 0.0
                    self.som("pop")
                elif ok and self.fase == "nota" and self.tf > 0.8:
                    return self.nota
            elif self.fase == "jogo" and self.mom:
                if aperta or (ev.type == _pg.KEYDOWN and ev.key in (_pg.K_SPACE, _pg.K_RETURN, _pg.K_KP_ENTER)):
                    self.passa_mom()
            elif self.fase == "jogo":
                try:
                    if aperta:
                        self.baixo = True
                        self.clique(x, y)
                    elif ev.type == _pg.MOUSEBUTTONUP and ev.button == 1:
                        self.baixo = False
                        self.solta(x, y)
                    elif ev.type == _pg.KEYDOWN and ev.key not in self.teclas:
                        self.teclas.add(ev.key)
                        self.tecla(ev.key)
                    elif ev.type == _pg.KEYUP:
                        self.teclas.discard(ev.key)
                        self.tecla_solta(ev.key)
                except Exception:
                    _log_erro_mod("erro no minijogo " + self.__class__.__name__)
                    return 50
            if meu:
                raise renpy.IgnoreEvent()
            return None

        # Salvar no meio guarda so qual jogo era. Ao carregar, ele recomeca.
        def __reduce__(self):
            return (self.__class__, (self.dificil,))


    # =====================================================================
    # Natsuki 1: Doce correria. Encher, assar e enfeitar, um golpe de cada vez.
    # =====================================================================
    class Confeitaria(Mini):
        nome = "confeitaria"
        titulo = T(u"Sweet Rush", u"Doce Correria")
        menina = "natsuki"
        tempo = 95.0
        QTD = 5
        total = 19.0
        regras = [(u"SPACE", u"Hold to fill the cup. Let go *right on the line!*", u"Segura pra encher a forminha. Solta *bem na linha!*", "cupcake"),
                  (u"SPACE", u"In the oven, stop the needle on the *golden part.*", u"No forno, para o ponteiro na *parte dourada.*", "fire"),
                  (u"1 2 3", u"Then the *frosting* and the *topping* from the order.", u"Depois a *cobertura* e o *enfeite* que tão no pedido.", "cherries"),
                  (None, u"Keep an eye on the order. She *changes her mind!*", u"Fica de olho no pedido. Ela *muda de ideia!*", "eyes")]
        MASSAS = ("baunilha", "choco", "morango")
        COBS = ("creme", "rosa", "menta")
        TOPS = ("cereja", "estrela", "gato")

        def preparar(self):
            self.n = 0
            self.prontos = []
            self.treme = 0.0
            self.ronca = None       # o cupcake na frente dela
            self.novo()

        def novo(self):
            c = renpy.random.choice
            self.ped = (c(self.MASSAS), c(self.COBS), c(self.TOPS))
            self.et = "massa"
            self.te = 0.0
            self.cheio = 0.0
            self.alvo = renpy.random.uniform(0.55, 0.9)
            self.enche = False
            self.ang = 0.0
            self.tem_cob = self.tem_top = None
            self.entra = 0.0
            self.muda = renpy.random.choice(("cob", "top")) if self.n in (1, 3, 4) else None

        def vai(self, e):
            self.et = e
            self.te = 0.0

        def aperta(self):
            if self.entra < 0.3:
                return
            if self.et == "massa" and not self.enche:
                self.enche = True
            elif self.et == "forno" and self.te > 0.25:
                e = abs(self.ang - 104)
                q = 3 if e < 9 else (2 if e < 20 else (1 if e < 38 else 0))
                self.julga(q, 520, 180)
                self.parado = self.ang
                self.vai("sai")

        def largou(self):
            if self.et == "massa" and self.enche:
                self.enche = False
                e = abs(self.cheio - self.alvo)
                if self.cheio < 0.12:
                    return
                self.julga(3 if e < 0.045 else (2 if e < 0.1 else (1 if e < 0.2 else 0)), 520, 300)
                self.vai("espera")

        def pega(self, i):
            if self.te < 0.15:
                return
            if self.et == "cob":
                self.tem_cob = self.COBS[i]
                self.julga((3 if self.te < 1.6 else 2) if self.tem_cob == self.ped[1] else 0, 520, 250)
                self.vai("top")
            elif self.et == "top":
                self.tem_top = self.TOPS[i]
                self.julga((3 if self.te < 1.6 else 2) if self.tem_top == self.ped[2] else 0, 520, 190)
                self.vai("voa")

        def troca(self):
            """No meio do enfeite ela muda o pedido."""
            i = 1 if self.muda == "cob" else 2
            l = self.COBS if i == 1 else self.TOPS
            p = list(self.ped)
            p[i] = renpy.random.choice([q for q in l if q != p[i]])
            self.ped = tuple(p)
            self.muda = None
            self.te = 0.0
            self.treme = 0.7
            self.som("pop")
            self.reage(3, 1.0)
            self.fala(T(*renpy.random.choice(((u"Wait. No. THAT one!", u"Pera. Não. AQUELE!"), (u"Changed my mind!", u"Mudei de ideia!"), (u"Forget what I said!", u"Esquece o que eu falei!")))), 1.6)

        def passo(self, dt):
            self.te += dt
            self.entra += dt
            self.treme = max(0.0, self.treme - dt)
            if self.et == self.muda and self.te > 0.6:
                self.troca()
            if self.segredo and self.n >= 2 and self.ronca is None and self.et == "massa":
                self.ronca = 0.0
            if self.ronca is not None:
                self.ronca += dt
                if self.ronca > 11 and self.ronca - dt <= 11:
                    self.segredo = False
            if self.et == "massa" and self.enche:
                self.cheio += dt * (0.55 + 0.22 * self.n / 4.0 + 0.4 * self.dificil) * (0.6 + self.cheio)
                if self.cheio > 1.12:
                    self.enche = False
                    self.julga(0, 520, 300)
                    self.vai("espera")
            elif self.et == "espera" and self.te > 0.45:
                self.vai("forno")
            elif self.et == "forno":
                v = 1.35 + 0.22 * self.n + 0.9 * self.dificil
                self.ang = 90 - 88 * math.cos(self.te * v)
            elif self.et == "sai" and self.te > 0.55:
                self.vai("cob")
            elif self.et == "voa" and self.te > 0.6:
                self.prontos.append((self.ped[0], self.tem_cob, self.tem_top))
                self.n += 1
                if self.n >= self.QTD:
                    # sobra de tempo vale um pouco
                    self.nota = min(100, self.nota + max(0, int((self.tempo - self.tj) / 12)))
                    self.termina()
                else:
                    self.novo()

        def tecla(self, k):
            if k in (_pg.K_SPACE, _pg.K_RETURN):
                self.aperta()
            for i, q in enumerate((_pg.K_1, _pg.K_2, _pg.K_3)):
                if k == q:
                    self.pega(i)

        def tecla_solta(self, k):
            if k in (_pg.K_SPACE, _pg.K_RETURN):
                self.largou()

        def clique(self, x, y):
            if self.ronca is not None and self.ronca < 11 and not self.reparou and self.dentro(x, y, (830, 440, 130, 130)):
                # da um dos cupcakes prontos pra ela
                self.pts = max(0.0, self.pts - 0.5)
                self.prontos = self.prontos[:-1]
                self.repara([(u"What? I'm not hungry. That was the oven.", u"Quê? Eu não tô com fome. Isso foi o forno."), (u"...", u"..."),
                             (u"I just skipped lunch. And breakfast. It's not a big deal.", u"Eu só pulei o almoço. E o café. Não é nada demais."), (u"...Is it okay if I eat the whole thing?", u"...Posso comer ele inteiro?")], humor=4)
                self.ronca = 99
                return
            if self.et in ("cob", "top"):
                for i in range(3):
                    if self.dentro(x, y, (300 + i * 150, 570, 140, 140)):
                        self.pega(i)
            else:
                self.aperta()

        def solta(self, x, y):
            self.largou()

        def dados(self):
            return [(T(u"Cupcakes", u"Cupcakes"), u"%d" % self.n, "cupcake"), (T(u"Mistakes", u"Erros"), u"%d" % self.erros, "cross_mark")]

        def pc(self, n):
            """As pecas novas (c32), ou as antigas se a Dev pedir."""
            if dev("natsuki") == "antigo":
                return n
            return "c32_" + (n[4:] if n[:4] == "cup_" else n)

        def olha(self, h):
            if self.humor_t <= 0.2 and self.mom is None:
                self.humor, self.humor_t = h, 0.2

        def acompanha(self):
            """Ela acompanha tudo: a massa subindo, o ponteiro, a mao dele escolhendo."""
            if self.et == "massa" and self.enche:
                d = self.alvo - self.cheio
                self.olha(3 if d < -0.05 else (1 if d < 0.16 else 0))
            elif self.et == "forno":
                self.olha(1 if abs(self.ang - 104) < 24 else (4 if self.ang > 142 else 5))
            elif self.et in ("cob", "top"):
                self.olha(4 if self.te > 2.6 else 5)

        def bolo(self, r, m, c, e, x, y, z=1.0, sobe=1.0, massa=True):
            """x, y: meio da base."""
            t = y - 143 * z
            if massa:
                self.poe(r, self.pc("cup_massa_" + m), x, t + (1 - sobe) * 66 * z, z=z, zx=0.76 + 0.24 * sobe)
            self.poe(r, self.pc("cup_forma"), x, t, z=z)
            if massa and sobe > 0.97:
                self.poe(r, self.pc("cup_massa_" + m), x, t, z=z)
            if c:
                self.poe(r, self.pc("cup_cob_" + c), x, t - 12 * z, z=z)
            if e:
                self.poe(r, self.pc("top_" + e), x, t - 134 * z, z=z * 0.9)

        def cena(self, r):
            self.poe(r, "f_cozinha", 0, 0, 0, 0)
            self.acompanha()
            self.garota(r, 1050, 60, 0.86)
            self.poe(r, self.pc("balcao"), 0, 554, 0, 0)
            if self.ronca is not None and self.ronca < 11 and self.prontos:
                p = self.prontos[-1]
                a = min(1.0, self.ronca / 0.6, (11 - self.ronca) / 0.6)
                if a > 0.5:
                    self.bolo(r, p[0], p[1], p[2], 895, 556, 0.5)
                if self.ronca % 3.0 < 1.1:
                    k = self.ronca % 3.0
                    self.esc(r, T(u"grrrumble", u"rrronc"), 1010 + 3 * math.sin(self.t * 40), 500 - k * 14, 21, CINZA, 0.5, 0.5, F_TIT, g=-8, a=1.0 - max(0.0, k - 0.6) * 2)
            # pedido
            k = mola(min(1.0, self.entra / 0.25))
            tx = 9 * math.sin(self.t * 55) * self.treme
            self.quadro(r, "caixa_r" if self.treme > 0 else "caixa", 44 + tx, 86 - (1 - k) * 200, 210, 268, 8)
            
            some = self.n >= 3 and self.et in ("cob", "top") and self.te > 1.1 and self.dificil > 0.3
            if some:
                self.esc(r, u"?", 146, 220, 120, ROSINHA, 0.5, 0.5, F_TIT)
            else:
                self.bolo(r, self.ped[0], self.ped[1], self.ped[2], 144 + tx, 340 - (1 - k) * 200, 0.74)
            self.fita(r, "rosa", 146, 74 - (1 - k) * 200, 190, 44, 0.5)
            self.esc(r, T(u"ORDER", u"PEDIDO"), 144, 93 - (1 - k) * 200, 21, "#ffffff", 0.5, 0.5, F_TIT)
            for i in range(self.QTD):
                self.poe(r, "cora" if i < self.n else "cora_v", 62 + i * 42, 380, z=0.55)
            # palco
            x = 520 - (1 - freia(self.entra / 0.3)) * 500
            if self.et == "voa":
                q = freia(self.te / 0.5)
                self.bolo(r, self.ped[0], self.tem_cob, self.tem_top, 520 - 460 * q + 0, 548 - 260 * math.sin(q * 3.14) + 60 * q, 1.0 - 0.6 * q)
            elif self.et in ("massa", "espera"):
                s = min(1.0, self.cheio)
                self.poe(r, self.pc("tigela_" + self.ped[0]), x + 150, 330 + (6 * math.sin(self.t * 30) if self.enche else 0), z=1.1, g=-34 if self.enche else 0)
                if self.enche:
                    self.ret(r, {"baunilha": "#f7d48c", "choco": "#a8694a", "morango": "#ff9fb8"}[self.ped[0]], x + 60, 370, 16, 110)
                self.bolo(r, self.ped[0], None, None, x, 548, 1.0, s)
                self.poe(r, "linha_m" if dev("natsuki") == "antigo" else "c31_linha", x, 548 - 143 - 38 + (1 - self.alvo) * 66 - 0, z=1.0)
            elif self.et in ("forno", "sai"):
                self.poe(r, self.pc("forno"), 520, 420, z=1.0)
                self.bolo(r, self.ped[0], None, None, 520, 536, 0.62)
                self.poe(r, self.pc("medidor"), 520, 210, z=1.15)
                a = self.ang if self.et == "forno" else self.parado
                self.poe(r, self.pc("agulha"), 520, 293, z=1.15, g=a - 90)
            else:
                self.bolo(r, self.ped[0], self.tem_cob, self.tem_top, 520, 548)
                for i in range(3):
                    bx = 370 + i * 150
                    em = self.dentro(self.mx, self.my, (bx - 70, 570, 140, 140))
                    self.quadro(r, "caixa_r" if em else "caixa", bx - 62, 578 - (6 if em else 0), 128, 128, 8)
                    p = ("saco_" + self.COBS[i]) if self.et == "cob" else ("top_" + self.TOPS[i])
                    self.poe(r, self.pc(p), bx, 640 - (6 if em else 0), z=0.92)
                    self.poe(r, "tecla", bx - 54, 584, z=0.6)
                    self.esc(r, u"%d" % (i + 1), bx - 54, 581, 18, TINTA, 0.5, 0.5, F_TIT)
            dica = {"massa": T(u"Hold... and let go on the line!", u"Segura... e solta na linha!"), "forno": T(u"Stop on the gold!", u"Para no dourado!"),
                    "cob": T(u"Which frosting?", u"Qual cobertura?"), "top": T(u"Which topping?", u"Qual enfeite?")}.get(self.et)
            if dica and self.et in ("massa", "forno"):
                self.fita(r, "ink", 520, 628, 460, 56, 0.5)
                self.esc(r, dica, 520, 652, 24, "#ffffff", 0.5, 0.5, F_TIT)
            elif dica:
                self.fita(r, "ink", 520, 66, 320, 44, 0.5)
                self.esc(r, dica, 520, 85, 21, "#ffffff", 0.5, 0.5, F_TIT)
            self.balao(r, 930, 80, 0.7)


    # =====================================================================
    # Natsuki 2: Estante maluca. Arrasta os volumes ate ficar tudo na ordem.
    # =====================================================================
    class Estante(Mini):
        nome = "estante"
        titulo = T(u"Shelf Chaos", u"Estante Maluca")
        menina = "natsuki"
        tempo = 80.0
        NIVEIS = ((1, 5), (1, 6), (2, 7), (2, 8), (3, 9))
        total = 5.0
        regras = [(None, u"Somebody mixed up all her manga. She's *NOT* happy.", u"Alguém misturou os mangás dela. Ela *NÃO* tá feliz.", "books"),
                  (None, u"*Drag* the volumes and put them in order: *1, 2, 3...*", u"*Arrasta* os volumes e põe na ordem: *1, 2, 3...*", "backhand_index_pointing_up"),
                  (None, u"Two series? Follow the order *on the sign.*", u"Duas séries? Segue a ordem *da plaquinha.*", "placard"),
                  (None, u"A *cat* got in. *Click it* before it messes up the shelf!", u"Entrou um *gato*. *Clica nele* antes de ele bagunçar tudo!", "backhand_index_pointing_up")]

        def preparar(self):
            self.n = 0
            self.gato = None        # [x, alvo, estado, tempo]
            self.espantou = 0
            self.monta()

        def monta(self):
            self.gato = None
            self.gato_em = renpy.random.uniform(2.2, 4.0) if self.n in (1, 2, 4) else None
            s, q = self.NIVEIS[self.n]
            cores = [0, 1, 2, 3, 4]
            renpy.random.shuffle(cores)
            self.series = cores[:s]
            certos = []
            resto = q
            for i, c in enumerate(self.series):
                k = resto // (s - i)
                resto -= k
                certos += [(c, v + 1) for v in range(k)]
            self.certo = certos
            l = list(certos)
            while sum(1 for a, b in zip(l, certos) if a == b) > max(0, q // 4 - 1):
                renpy.random.shuffle(l)
            self.l = l
            self.pos = dict((b, 0.0) for b in l)
            self.pega = None
            self.te = 0.0
            self.feito = None
            for i, b in enumerate(l):
                self.pos[b] = self.lugar(i) + 900

        def lugar(self, i):
            return 778 - (len(self.l) - 1) * 48 + i * 96

        def qual(self, x):
            return max(0, min(len(self.l) - 1, int(round((x - self.lugar(0)) / 96.0))))

        def anda_gato(self, dt):
            if self.gato is None:
                if self.gato_em is not None and self.te > self.gato_em and self.feito is None:
                    self.gato_em = None
                    self.gato = [1340.0, self.lugar(renpy.random.randint(1, len(self.l) - 1)) - 48, "vem", 0.0]
                    self.fala(T(u"Not the cat again!", u"O gato de novo não!"))
                return
            g = self.gato
            g[3] += dt
            if g[2] == "vem":
                g[0] -= (150 + 60 * self.dificil) * dt
                if g[0] <= g[1]:
                    g[2], g[3] = "mexe", 0.0
            elif g[2] == "mexe" and g[3] > 0.7:
                g[2], g[3] = "sai", 0.0
                if self.feito is None:
                    i = max(0, min(len(self.l) - 2, self.qual(g[1] - 48)))
                    if self.pega not in (self.l[i], self.l[i + 1]):
                        self.l[i], self.l[i + 1] = self.l[i + 1], self.l[i]
                        if self.l == self.certo:
                            self.l[i], self.l[i + 1] = self.l[i + 1], self.l[i]
                        else:
                            self.som("erro")
                            self.tremor = 0.2
                            self.reage(3)
            elif g[2] in ("sai", "foge"):
                g[0] += (420 if g[2] == "foge" else -210) * dt
                if not -150 < g[0] < 1450:
                    self.gato = None

        def clique(self, x, y):
            g = self.gato
            if g and g[2] in ("vem", "mexe") and abs(x - g[0]) < 74 and 128 < y < 270:
                g[2], g[3] = "foge", 0.0
                self.espantou += 1
                self.pts += 0.15
                self.som("certo")
                self.solta_cacos(g[0], 200, 8)
                self.fala(T(u"Bye bye kitty!", u"Tchau tchau gatinho!"))
                return
            if self.segredo and self.n >= 1 and self.dentro(x, y, (1090, 590, 170, 80)):
                self.repara([(u"Hey. Not that one.", u"Ei. Esse não."), (u"...It has my name on every page. So what?", u"...Tem meu nome em toda página. E daí?"),
                             (u"Nobody throws a book away if it has somebody's name on it.", u"Ninguém joga fora um livro que tem o nome de alguém."), (u"That's the theory anyway.", u"Essa é a teoria pelo menos.")], humor=4)
                return
            if self.feito is None and 200 < y < 540:
                for i, b in enumerate(self.l):
                    if abs(self.pos[b] - x) < 46:
                        self.pega = b
                        self.dx = self.pos[b] - x
                        self.som("pop")

        def solta(self, x, y):
            if self.pega:
                self.pega = None
                self.som("linha")
                if self.l == self.certo:
                    self.feito = 0.0
                    par = 6.0 + 2.6 * len(self.l) - 2.0 * self.dificil
                    self.julga(3 if self.te < par else (2 if self.te < par * 1.6 else 1), 778, 360)

        def passo(self, dt):
            self.te += dt
            self.anda_gato(dt)
            if self.pega and self.feito is None:
                self.pos[self.pega] = max(360, min(1200, self.mx + self.dx))
                i, j = self.l.index(self.pega), self.qual(self.pos[self.pega])
                if i != j:
                    self.l.insert(j, self.l.pop(i))
            for i, b in enumerate(self.l):
                if b != self.pega:
                    self.pos[b] += (self.lugar(i) - self.pos[b]) * min(1.0, dt * 14)
            if self.feito is not None:
                self.feito += dt
                if self.feito > 0.9:
                    self.n += 1
                    if self.n >= len(self.NIVEIS):
                        self.termina()
                    else:
                        self.monta()

        def dados(self):
            return [(T(u"Shelves", u"Estantes"), u"%d" % self.n, "books"), (T(u"Cats shooed", u"Gatos expulsos"), u"%d" % self.espantou, "wind_face")]

        def cena(self, r):
            self.poe(r, "f_estante", 0, 0, 0, 0)
            self.garota(r, 168, 90, 0.86)
            # plaquinha com a ordem
            self.fita(r, "ink", 778, 76, 470, 56, 0.5)
            x = 610
            conta = {}
            for c, v in self.certo:
                conta[c] = v
            for i, c in enumerate(self.series):
                self.ret(r, ("#ff5c9e", "#8f7ae0", "#3fb59c", "#ffb52e", "#5aa9e6")[c], x - 14, 84, 26, 32)
                self.esc(r, u"1 - %d" % conta[c], x + 22, 99, 24, "#ffffff", 0.0, 0.5, F_TIT)
                x += 128
            for i in sorted(range(len(self.l)), key=lambda q: self.l[q] == self.pega):
                b = self.l[i]
                x, y, z, g = self.pos[b], 386, 1.0, 0
                if b == self.pega:
                    y, z, g = 362, 1.1, 4
                elif self.feito is not None:
                    y -= 40 * math.sin(max(0.0, min(1.0, self.feito * 3 - i * 0.18)) * 3.14)
                self.poe(r, "livro_%d" % b[0], x, y, z=z, g=g)
                self.esc(r, u"%d" % b[1], x - 2 + (5 if g else 0), y - 7 * z, int(40 * z), TINTA, 0.5, 0.5, F_TIT)
                if self.feito is None and b != self.pega and self.certo[i] == b:
                    self.poe(r, "cora", x - 2, 552, z=0.42)
            for i in range(len(self.NIVEIS)):
                self.poe(r, "cora" if i < self.n else "cora_v", 640 + i * 68, 640, z=0.85)
            if (self.segredo or self.reparou) and self.n >= 1:
                # um volume deitado, longe dos outros
                self.poe(r, "livro_3", 1174, 634, z=0.62, g=93)
                self.esc(r, u"natsuki", 1172, 633, 15, "#7a4a10", 0.5, 0.5, F_TIT, g=3)
            if self.gato:
                g = self.gato
                if g[2] == "foge":
                    self.poe(r, "gatinho", g[0], 200 - 60 * abs(math.sin(g[3] * 9)), z=0.98, zx=1.0)
                else:
                    self.poe(r, "gatinho", g[0], 206 - (0 if g[2] == "mexe" else 7 * abs(math.sin(self.t * 9))), z=0.98, g=(8 * math.sin(self.t * 22) if g[2] == "mexe" else 0))
            self.balao(r, 200, 66)


    # =====================================================================
    # Yuri 1: Tinta e calma. Um pincel de verdade: rapido demais ele falha.
    # =====================================================================
    class Pincel(Mini):
        nome = "pincel"
        titulo = T(u"Ink & Breath", u"Tinta e Calma")
        menina = "yuri"
        tempo = None
        regras = [(None, u"*Hold* the mouse and draw over the *lilac stroke.*", u"*Segura* o mouse e desenha por cima do *traço lilás.*", "paintbrush"),
                  (None, u"Start at the heart when the circle gets *small.*", u"Começa no coração quando o círculo ficar *pequeno.*", "pink_heart"),
                  (None, u"Go *slowly.* If you rush, the brush runs dry.", u"Vai *devagar.* Se correr, o pincel fica seco.", "turtle"),
                  (None, u"Then *let go* and see how it turned out.", u"Aí é só *soltar* e ver como ficou.", "sparkles")]
        X, Y, Z = 332, 98, 4.55

        def preparar(self):
            f = [k for k in KANJIS if len(KANJIS[k][1]) <= 5]
            d = [k for k in KANJIS if 5 < len(KANJIS[k][1]) <= 8]
            renpy.random.shuffle(f)
            renpy.random.shuffle(d)
            self.lista = [f[0], f[1], d[0]]
            self.total = float(sum(len(KANJIS[k][1]) for k in self.lista)) * 0.96
            self.n = 0
            self.abre_kanji()

        def abre_kanji(self):
            self.k = self.lista[self.n]
            self.tr = [self.liso([(self.X + a * self.Z, self.Y + b * self.Z) for a, b in t]) for t in KANJIS[self.k][1]]
            self.i = 0
            self.tinta = []         # o que ja secou no papel: (x, y, zoom, peca)
            self.meu = []           # o traco de agora: (x, y, zoom)
            self.tent = 0
            self.pinta = False
            self.espera = 0.0
            self.guia = 0.0
            self.sumindo = []
            self.vel = 0.0
            self.calma = False

        def liso(self, p, passo=7.0):
            """Pontos a cada 7 pixels."""
            o = [p[0]]
            falta = passo
            for a, b in zip(p, p[1:]):
                d = math.hypot(b[0] - a[0], b[1] - a[1])
                u = falta
                while u <= d:
                    o.append((a[0] + (b[0] - a[0]) * u / d, a[1] + (b[1] - a[1]) * u / d))
                    u += passo
                falta = u - d
            o.append(p[-1])
            return o

        def clique(self, x, y):
            if self.i < len(self.tr) and not self.espera:
                a, b = self.tr[self.i][0]
                if self.segredo and self.n >= 1 and self.dentro(x, y, self.CANTO) and math.hypot(a - x, b - y) > 40:
                    self.canto()
                    return
                if math.hypot(a - x, b - y) < 62:
                    self.pinta = True
                    self.calma = self.ar() < 0.45
                    self.meu = [(x, y, 0.40)]
                    self.rapido = 0.0
                    self.vel = 0.0

        CANTO = (560, 578, 280, 84)

        def ar(self):
            """A respiracao dela: 1 cheio, 0 vazio. Quatro segundos."""
            return 0.5 + 0.5 * math.sin(self.t * 1.5708)

        def canto(self):
            self.repara([(u"Ah. You weren't supposed to look there.", u"Ah. Não era pra olhar aí."), (u"It's just practice. For when I have to talk to people.", u"É só um ensaio. Pra quando eu tenho que falar com as pessoas."),
                         (u"I know how it starts. I never know how it goes on.", u"Eu sei como começa. Nunca sei como continua."), (u"...With you I forget to practice.", u"...Contigo eu esqueço de ensaiar.")], humor=4)

        def solta(self, x, y):
            if self.pinta:
                self.pinta = False
                if len(self.meu) < 4:
                    self.meu = []
                    return
                self.avalia()

        def avalia(self):
            alvo = self.tr[self.i]
            m = self.meu
            soma = 0.0
            for i in range(24):
                a, b = alvo[int(i * (len(alvo) - 1) / 23.0)]
                soma += min(math.hypot(a - q[0], b - q[1]) for q in m)
            e = soma / 24.0
            fim = math.hypot(alvo[-1][0] - m[-1][0], alvo[-1][1] - m[-1][1])
            # quem dispara para longe do traco tambem perde
            fora = sum(min(math.hypot(a - q[0], b - q[1]) for a, b in alvo[::2]) for q in m[::3]) / max(1, len(m[::3]))
            e = max(e, fora * 0.9)
            q = 3 if e < 10 and fim < 34 else (2 if e < 17 and fim < 52 else (1 if e < 28 and fim < 80 else 0))
            if q > 1 and self.rapido > 0.5:
                q -= 1
                self.fala(T(u"Slowly... breathe.", u"Devagar... respira."))
            if q in (1, 2) and self.calma:
                q += 1
                self.fala(T(*renpy.random.choice(((u"You were breathing with me...", u"Você tava respirando comigo..."), (u"Just like that. Out...", u"Bem assim. Solta o ar...")))))
            x, y = alvo[len(alvo) // 2]
            if q == 0:
                self.tent += 1
                self.sumindo = [(a, b, c) for a, b, c in m]
                self.t_some = 0.6
                self.julga(0, x, y - 30)
                if self.tent >= 2:
                    # ela mostra como se faz e o jogo segue
                    self.tinta += [(a, b, 0.42, "tinta_o") for a, b, c in self.alisa([(u, v, 0.42) for u, v in alvo])]
                    self.passa_traco()
            else:
                self.julga(q, x, y - 30)
                # o traco se acomoda um pouco na forma certa
                k = len(alvo) - 1.0
                L = []
                for j, (a, b, c) in enumerate(m):
                    u, v = alvo[int(round(j * k / max(1, len(m) - 1)))]
                    L.append((a * 0.45 + u * 0.55, b * 0.45 + v * 0.55, c))
                self.tinta += [(a, b, c, "tinta_a") for a, b, c in self.alisa(L)]
                self.passa_traco()
            self.meu = []

        def alisa(self, L):
            """Tira os degraus do traco e poe os pontos de 6 em 6 pixels, pra beirada ficar lisa."""
            for _p in range(4):
                L = [L[0]] + [tuple((L[i - 1][q] + 2.0 * L[i][q] + L[i + 1][q]) / 4.0 for q in (0, 1, 2)) for i in range(1, len(L) - 1)] + L[-1:]
            o = L[:1]
            falta = 6.0
            for i in range(1, len(L)):
                p, q = L[i - 1], L[i]
                d = math.hypot(q[0] - p[0], q[1] - p[1])
                x = falta
                while x <= d:
                    o.append(tuple(p[w] + (q[w] - p[w]) * x / d for w in (0, 1, 2)))
                    x += 6.0
                falta = x - d
            return o + L[-1:]

        def passa_traco(self):
            self.i += 1
            self.tent = 0
            self.guia = 0.0
            if self.i >= len(self.tr):
                self.espera = 1.7
                self.som("pronto")

        def passo(self, dt):
            self.guia += dt
            if self.sumindo:
                self.t_some -= dt
                if self.t_some <= 0:
                    self.sumindo = []
            if self.pinta:
                a, b, c = self.meu[-1]
                d = math.hypot(self.mx - a, self.my - b)
                v = d / max(dt, 0.001)
                self.vel += (v - self.vel) * 0.25
                lim = 620 - 200 * self.dificil
                if self.vel > lim:
                    self.rapido += dt
                n = int(d / 6)
                z = max(0.17, min(0.46, 0.48 - self.vel / 2600.0))
                for i in range(1, n + 1):
                    if len(self.meu) < 340:
                        c += (z - c) * 0.3
                        self.meu.append((a + (self.mx - a) * i / float(n), b + (self.my - b) * i / float(n), c))
            if self.espera:
                self.espera -= dt
                if self.espera <= 0:
                    self.espera = 0.0
                    self.n += 1
                    if self.n >= len(self.lista):
                        self.termina()
                    else:
                        self.abre_kanji()

        def dados(self):
            return [(T(u"Strokes", u"Traços"), u"%d" % self.bons, "paintbrush"), (T(u"Redone", u"Refeitos"), u"%d" % self.erros, "counterclockwise_arrows_button")]

        def cena(self, r):
            self.poe(r, "f_pincel", 0, 0, 0, 0)
            self.garota(r, 1082, 56, 0.9)
            self.poe(r, "tinteiro", 150, 330, z=0.9)
            self.quadro(r, "caixa", 36, 70, 220, 150, 8)
            self.esc(r, u"%d / %d" % (self.n + 1, len(self.lista)), 142, 92, 22, ROSA, 0.5, 0.0, F_TIT)
            nome = tu(KANJIS[self.k][0])
            self.esc(r, nome if self.espera else u"?", 142, 160, 38, TINTA, 0.5, 0.5, F_TIT)
            if not self.espera:
                # a forma inteira, bem clarinha, e o traco da vez
                for t in self.tr[self.i + 1:]:
                    for a, b in t[::2]:
                        self.poe(r, "tinta_g", a, b, z=0.34, a=0.5)
            for a, b, z, p in self.tinta:
                self.poe(r, p, a, b, z=z)
            if self.i < len(self.tr) and not self.espera:
                t = self.tr[self.i]
                for a, b in t:
                    self.poe(r, "tinta_g", a, b, z=0.56)
                a, b = t[min(len(t) - 1, int((self.guia * 0.8 % 1.25) * len(t)))]
                if (self.segredo or self.reparou) and self.n >= 1:
                    s = T(u"Good morning. How are you? I'm fine.", u"Bom dia. Tudo bem? Tudo.")
                    for i in range(3):
                        w = self.esc(r, s, 578, 590 + i * 22, 14, "#8b6f84", a=0.75)[0]
                        self.ret(r, "#8b6f8499", 576, 598 + i * 22, w + 4, 2)
                if not self.pinta:
                    self.poe(r, "c11_disco", t[0][0], t[0][1], z=0.22 + 0.42 * self.ar(), a=0.95 if self.ar() < 0.45 else 0.6)
                    self.poe(r, "tinta_o", a, b, z=0.26)
                    self.poe(r, "cora", t[0][0], t[0][1], z=0.62 + 0.08 * math.sin(self.t * 6))
            for a, b, z in self.sumindo:
                self.poe(r, "tinta_r", a, b, z=z, a=self.t_some / 0.6)
            for a, b, z in self.meu:
                self.poe(r, "tinta_a", a, b, z=z)
            # calma: a barra enche quando ela diria "devagar"
            self.fita(r, "ink", 36, 440, 220, 56)
            v = min(1.0, self.vel / (620.0 - 200 * self.dificil)) if self.pinta else 0.0
            self.ret(r, "#5a2c4d", 66, 458, 150, 16)
            self.ret(r, "#b8a7f5" if v < 0.75 else ROSA, 66, 458, 150 * v, 16)
            self.esc(r, T(u"speed", u"pressa"), 142, 500, 18, TINTA, 0.5, 0.0)
            if 290 < self.mx < 890:
                self.poe(r, "pincelzao", self.mx + 44, self.my - 138, z=0.92, g=18)
            self.balao(r, 1040, 40)


    # =====================================================================
    # Yuri 2: Hora do cha. Escolher, servir e esperar.
    # =====================================================================
    class Cha(Mini):
        nome = "cha"
        titulo = T(u"Tea Time", u"Hora do Chá")
        menina = "yuri"
        tempo = None
        total = 9.5
        regras = [(None, u"She gives you a *hint.* Pick the right leaves.", u"Ela dá uma *dica.* Escolhe as folhas certas.", "herb"),
                  (u"SPACE", u"Hold to pour. *Stop on the line:* it speeds up!", u"Segura pra servir. *Para na linha:* vai acelerando!", "teapot"),
                  (u"SPACE", u"The hourglass disappears. *Count in your head!*", u"A ampulheta some. *Conta de cabeça!*", "hourglass_not_done"),
                  (None, u"*Three cups.* The last one is a *mix* of two leaves.", u"*Três xícaras.* A última é uma *mistura* de duas folhas.", "teacup_without_handle")]
        FOLHAS = [
            (u"Green", u"Verde", "#b9d873", [(u"Something fresh... like grass after the rain.", u"Um bem fresquinho... que lembra grama depois da chuva."), (u"The lightest one. The leaves never had time to darken.", u"O mais leve. As folhas nem tiveram tempo de escurecer.")]),
            (u"Oolong", u"Oolong", "#dfa35c", [(u"The one halfway between green and black.", u"Aquele que fica no meio do caminho entre o verde e o preto."), (u"The brown one, a little toasted. It isn't the strongest.", u"O marronzinho, meio tostado. Não é o mais forte.")]),
            (u"Black", u"Preto", "#a8512f", [(u"The strongest one, please. For reading until late.", u"O mais forte, por favor. Pra ler até tarde."), (u"The one people usually drink with milk.", u"Aquele que o pessoal costuma tomar com leite.")]),
            (u"Jasmine", u"Jasmim", "#f3dc93", [(u"The one that smells like flowers.", u"Aquele que tem cheiro de flor."), (u"There are little white petals in it...", u"Tem umas pétalas branquinhas no meio...")])]

        CURTA = [(u"the one like wet grass", u"o que lembra grama molhada"), (u"the toasted brown one", u"o marronzinho tostado"), (u"the strongest one", u"o mais forte de todos"), (u"the one that smells like flowers", u"o que tem cheiro de flor")]

        def preparar(self):
            self.n = 0
            self.pedidos = [0, 1, 2, 3]
            renpy.random.shuffle(self.pedidos)
            self.conta_t = 0.0
            self.nova()

        def nova(self):
            self.f = self.pedidos[self.n]
            self.dica = T(*renpy.random.choice(self.FOLHAS[self.f][3]))
            self.falta = [self.f]
            if self.n == 2:
                # a ultima e uma mistura: duas folhas
                b = self.pedidos[3]
                self.falta.append(b)
                self.dica = T(u"Can we mix two today? I want %s and %s.", u"Dá pra misturar dois hoje? Eu queria %s e %s.") % (T(*self.CURTA[self.f]), T(*self.CURTA[b]))
            self.potes = [0, 1, 2, 3]
            renpy.random.shuffle(self.potes)
            self.et = "folha"
            self.te = 0.0
            self.nivel_c = 0.0
            self.fluxo = 0.0
            self.alvo = renpy.random.uniform(0.6, 0.88)
            self.serve = False
            self.pos_servida = False
            self.seg = renpy.random.choice(((3, 4), (4, 5), (5, 6))[self.n])
            self.dif_t = None

        def vai(self, e):
            self.et = e
            self.te = 0.0

        def escolhe(self, i):
            if self.et != "folha" or self.te < 0.3 or i > 3:
                return
            if self.potes[i] in self.falta:
                self.falta.remove(self.potes[i])
                self.potes[i] = -1
                self.julga(3 if self.te < 9 else 2, 520, 300)
                if not self.falta:
                    self.vai("serve")
            else:
                self.julga(0, 280 + i * 160, 430)
                self.potes[i] = -1
                self.pts -= 0.25

        def aperta(self):
            if self.et == "serve" and not self.pos_servida and self.te > 0.3:
                self.serve = True
            elif self.et == "conta" and self.te > 1.0:
                self.dif_t = self.te - self.seg
                e = abs(self.dif_t)
                self.julga(3 if e < 0.35 else (2 if e < 0.7 else (1 if e < 1.3 else 0)), 500, 250)
                self.vai("pronto")

        def largou(self):
            if self.serve:
                self.serve = False
                if self.nivel_c < 0.08:
                    return
                self.pos_servida = True
                e = abs(self.nivel_c - self.alvo)
                self.julga(3 if e < 0.035 else (2 if e < 0.08 else (1 if e < 0.16 else 0)), 500, 290)
                self.vai("calma")

        def passo(self, dt):
            self.te += dt
            if self.serve:
                self.fluxo = min(1.0, self.fluxo + dt * (0.42 + 0.3 * self.dificil))
                self.nivel_c += dt * (0.10 + 0.62 * self.fluxo)
                if self.nivel_c > 1.03:
                    self.serve = False
                    self.pos_servida = True
                    self.julga(0, 500, 290)
                    self.vai("calma")
            elif self.et == "calma" and self.te > 0.8:
                self.vai("conta")
            elif self.et == "conta" and self.te > self.seg + 4:
                self.aperta()
            elif self.et == "pronto" and self.te > 1.8:
                self.n += 1
                if self.n >= 3:
                    self.termina()
                else:
                    self.nova()

        def tecla(self, k):
            if k in (_pg.K_SPACE, _pg.K_RETURN):
                self.aperta()
            for i, q in enumerate((_pg.K_1, _pg.K_2, _pg.K_3, _pg.K_4)):
                if k == q:
                    self.escolhe(i)

        def tecla_solta(self, k):
            if k in (_pg.K_SPACE, _pg.K_RETURN):
                self.largou()

        def clique(self, x, y):
            if self.et == "folha":
                for i in range(4):
                    if self.dentro(x, y, (210 + i * 160, 350, 150, 230)):
                        self.escolhe(i)
            elif self.segredo and self.n >= 1 and self.et == "conta" and x > 860:
                self.repara([(u"Hm? Oh. I wasn't counting the tea.", u"Hm? Ah. Eu não tava contando o chá."), (u"In for four. Hold it. Out for four.", u"Puxa em quatro. Segura. Solta em quatro."),
                             (u"I do it when there are too many people. Or when there's one and it matters.", u"Eu faço isso quando tem gente demais. Ou quando tem uma pessoa só e ela importa."), (u"...You can go back to the tea now.", u"...Pode voltar pro chá agora.")], humor=5)
            else:
                self.aperta()

        def solta(self, x, y):
            self.largou()

        def dados(self):
            return [(T(u"Cups", u"Xícaras"), u"%d" % self.n, "teacup_without_handle"), (T(u"Mistakes", u"Erros"), u"%d" % self.erros, "cross_mark")]

        # a menina acompanha tudo: olha o cha subir, se assusta quando passa da linha, conta junto
        def olha(self, h):
            if self.humor_t <= 0.2 and self.mom is None:
                self.humor, self.humor_t = h, 0.2

        def acompanha(self):
            if self.serve:
                d = self.alvo - self.nivel_c
                self.olha(3 if d < -0.05 else (1 if d < 0.16 else 0))
            elif self.et == "conta":
                self.olha(5)
            elif self.et == "calma":
                self.olha(1)
            elif self.et == "folha":
                if any(self.potes[i] >= 0 and self.dentro(self.mx, self.my, (210 + i * 160, 350, 150, 230)) for i in range(4)):
                    self.olha(5)

        CHA_COR = [("#8fb04e", "#c5dd8b"), ("#a8662b", "#e3a65f"), ("#64250f", "#b5603a"), ("#c9a74f", "#f0dc98")]

        def mescla(self, a, b, k):
            return "#" + "".join("%02x" % int(int(a[q:q + 2], 16) * (1 - k) + int(b[q:q + 2], 16) * k) for q in (1, 3, 5)) + "ee"

        def cena(self, r):
            if dev("cha") == "antigo":
                self.cena_antiga(r)
                return
            self.poe(r, "f_cha", 0, 0, 0, 0)
            self.acompanha()
            self.garota(r, 1060, 50, 0.9)
            for i in range(3):
                self.poe(r, "cora" if i < self.n else "cora_v", 60 + i * 56, 110, z=0.8)
            if self.et == "folha":
                self.quadro(r, "fala", 190, 150, 690, 130, 17, 24)
                # errou a folha: ela fala na hora, depois repete a dica
                fala = self.dito if self.dito and self.dito_t > 0 else self.dica
                self.esc(r, fala, 535, 202, 27, TINTA, 0.5, 0.5, F_TIT, larg=610, junta=0.5)
                for i in range(4):
                    p = self.potes[i]
                    if p < 0:
                        continue
                    x = 285 + i * 160
                    em = self.dentro(self.mx, self.my, (x - 75, 350, 150, 230))
                    z = 1.1 if em else 1.02
                    y = 594 - 97 * z - (10 if em else 0)
                    self.poe(r, "c31_pote_%d" % p, x, y, z=z)
                    self.esc(r, T(*self.FOLHAS[p][:2]), x, y + 34 * z, 21 if em else 19, "#d13f86" if em else "#4a3566", 0.5, 0.5, F_TIT)
                    self.poe(r, "tecla", x, y - 122 * z, z=0.62)
                    self.esc(r, u"%d" % (i + 1), x, y - 122 * z - 3, 18, TINTA, 0.5, 0.5, F_TIT)
            else:
                cx, base = 470, 544
                a, b = self.CHA_COR[self.f]
                self.poe(r, "c31_copo_tras", cx + 5, base - 93)
                if self.et in ("serve", "calma"):
                    lw = 7 + 11 * self.fluxo
                # o cha, em fatias que seguem a curva do vidro, mais escuro no fundo
                h = int(196 * min(1.0, self.nivel_c))
                w = 74
                for q in range(0, h, 4):
                    k = q / 196.0
                    w = 74 + 136 * (1 - (1 - k) ** 2.2)
                    self.ret(r, self.mescla(a, b, k), cx - w / 2 + 2, base - q - 4, w - 4, 4)
                if self.serve:
                    y0 = 262
                    self.ret(r, b, cx - 30 - lw / 2, y0, lw, base - h - y0)
                    self.ret(r, "#ffffff88", cx - 30 - lw / 4, y0, max(2, lw / 5), base - h - y0)
                if h:
                    self.poe(r, "c31_tona_%d" % self.f, cx, base - h, z=w / 214.0 * (1.0 + (0.02 * math.sin(self.t * 22) if self.serve else 0)), fino=True)
                self.poe(r, "c31_copo", cx + 5, base - 93)
                if self.et in ("serve", "calma"):
                    self.poe(r, "c31_linha", cx, base - 196 * self.alvo)
                    if self.serve:
                        self.poe(r, "c31_bule", cx - 30 + 131, 205, z=0.9, g=-38)
                    else:
                        self.poe(r, "c31_bule", cx + 130, 176 + 4 * math.sin(self.t * 2), z=0.9, g=-10)
                if self.et in ("conta", "pronto"):
                    for i in range(3):
                        self.poe(r, "c31_vapor", cx - 56 + i * 56, 262 - 10 * math.sin(self.t * 1.4 + i), z=0.9 + 0.15 * (i == 1), a=0.55 + 0.35 * math.sin(self.t * 1.5 + i * 2))
                    a = 1.0 if self.et == "pronto" else max(0.0, 1.6 - self.te)
                    self.poe(r, "c31_ampulheta", 180, 496, z=1.05, a=min(1.0, a))
                    if self.et == "conta" and self.te > 1.6:
                        self.esc(r, u"...", 180, 480, 70, "#ffffff", 0.5, 0.5, F_TIT)
                if self.segredo and self.n >= 1 and self.et == "conta" and self.te > 0.8:
                    k = self.te % 4.0
                    c = T((u"in...", u"two...", u"three...", u"four...")[int(k)], (u"puxa...", u"dois...", u"três...", u"quatro...")[int(k)])
                    self.esc(r, c, 850, 236 - 16 * (k % 1.0), 28, "#8f7ae0", 0.5, 0.5, F_TIT, a=1.0 - 0.7 * (k % 1.0))
                s = {"serve": T(u"Hold to pour. Stop on the line.", u"Segura pra servir. Para na linha."), "calma": T(u"Now we wait.", u"Agora a gente espera."),
                     "conta": T(u"Press after exactly %d seconds", u"Aperta quando der %d segundos") % self.seg,
                     "pronto": (T(u"You counted %s s", u"Você contou %s s") % ((u"%.1f" % (self.seg + self.dif_t)).replace(u".", T(u".", u",")))) if self.dif_t is not None else u""}[self.et]
                self.fita(r, "ink", 480, 632, 560, 56, 0.5)
                self.esc(r, s, 480, 656, 25, "#ffffff", 0.5, 0.5, F_TIT)
                self.balao(r, 1000, 70)

        def cena_antiga(self, r):
            self.poe(r, "f_cha", 0, 0, 0, 0)
            self.garota(r, 1060, 50, 0.9)
            for i in range(3):
                self.poe(r, "cora" if i < self.n else "cora_v", 60 + i * 56, 110, z=0.8)
            if self.et == "folha":
                self.quadro(r, "fala", 190, 150, 690, 130, 17, 24)
                self.esc(r, self.dica, 535, 202, 27, TINTA, 0.5, 0.5, F_TIT, larg=610, junta=0.5)
                for i in range(4):
                    p = self.potes[i]
                    x = 285 + i * 160
                    em = p >= 0 and self.dentro(self.mx, self.my, (x - 75, 350, 150, 230))
                    if p < 0:
                        continue
                    y = 505 - (16 if em else 0)
                    self.poe(r, "pote_%d" % p, x, y, z=1.2)
                    self.fita(r, "rosa" if em else "ink", x, 602, 156, 44, 0.5)
                    self.esc(r, T(*self.FOLHAS[p][:2]), x, 621, 21, "#ffffff", 0.5, 0.5, F_TIT)
                    self.poe(r, "tecla", x - 60, y - 74, z=0.62)
                    self.esc(r, u"%d" % (i + 1), x - 60, y - 77, 18, TINTA, 0.5, 0.5, F_TIT)
            else:
                cx, cy = 480, 440
                cor = self.FOLHAS[self.f][2]
                # o cha dentro do copo, em fatias que seguem a curva do vidro
                h = int(196 * min(1.0, self.nivel_c))
                for q in range(0, h, 4):
                    k = q / 196.0
                    w = 74 + 136 * (1 - (1 - k) ** 2.2)
                    self.ret(r, cor, cx - 10 - w / 2, cy + 104 - q - 4, w, 4)
                if h:
                    self.ret(r, "#ffffff66", cx - 10 - w / 2, cy + 104 - h, w, 4)
                if self.serve:
                    lw = 8 + 14 * self.fluxo
                    self.ret(r, cor, cx - 40 - lw / 2, 250, lw, cy + 104 - h - 250)
                self.poe(r, "copo", cx, cy, z=1.0)
                if self.et in ("serve", "calma"):
                    self.poe(r, "linha_m", cx - 10, cy + 104 - 196 * self.alvo, z=1.05)
                    self.poe(r, "bulezao", cx + 68, 212, z=0.95, g=-38 if self.serve else -12)
                if self.et in ("conta", "pronto"):
                    for i in range(3):
                        self.poe(r, "vapor", cx - 60 + i * 54, 268 - 10 * math.sin(self.t * 2 + i), z=0.8, a=0.5 + 0.4 * math.sin(self.t * 1.7 + i * 2))
                    a = 1.0 if self.et == "pronto" else max(0.0, 1.6 - self.te)
                    self.poe(r, "ampulheta", 190, 420, z=1.1, a=min(1.0, a))
                    if self.et == "conta" and self.te > 1.6:
                        self.esc(r, u"...", 190, 420, 70, "#8f7ae0", 0.5, 0.5, F_TIT)
                if self.segredo and self.n >= 1 and self.et == "conta" and self.te > 0.8:
                    k = self.te % 4.0
                    c = T((u"in...", u"two...", u"three...", u"four...")[int(k)], (u"puxa...", u"dois...", u"três...", u"quatro...")[int(k)])
                    self.esc(r, c, 850, 236 - 16 * (k % 1.0), 28, "#8f7ae0", 0.5, 0.5, F_TIT, a=1.0 - 0.7 * (k % 1.0))
                s = {"serve": T(u"Hold to pour. Stop on the line.", u"Segura pra servir. Para na linha."), "calma": T(u"Now we wait.", u"Agora a gente espera."),
                     "conta": T(u"Press after exactly %d seconds", u"Aperta quando der %d segundos") % self.seg,
                     "pronto": (T(u"You counted %s s", u"Você contou %s s") % ((u"%.1f" % (self.seg + self.dif_t)).replace(u".", T(u".", u",")))) if self.dif_t is not None else u""}[self.et]
                self.fita(r, "ink", 480, 632, 560, 56, 0.5)
                self.esc(r, s, 480, 656, 25, "#ffffff", 0.5, 0.5, F_TIT)
            if self.et != "folha":
                self.balao(r, 1000, 70)


    # =====================================================================
    # Sayori 1: Caca-nuvem. Ela grita o que viu, voce acha antes de sumir.
    # =====================================================================
    class Nuvens(Mini):
        nome = "nuvens"
        titulo = T(u"Cloud Hunt", u"Caça-Nuvem")
        menina = "sayori"
        tempo = 60.0
        total = 17.0
        regras = [(None, u"Sayori says *what she's looking for* up there.", u"A Sayori fala *o que ela tá procurando* lá em cima.", "eyes"),
                  (None, u"*Click* the cloud with that shape before it floats away.", u"*Clica* na nuvem com esse formato antes de ela ir embora.", "cloud"),
                  (None, u"Some hide behind others. *Wave the mouse* to blow them off!", u"Umas se escondem. *Balança o mouse* em cima pra soprar!", "wind_face"),
                  (None, u"The *golden star* is fast and worth a lot. Watch out for the *wind!*", u"A *estrela dourada* é rápida e vale muito. E cuidado com o *vento!*", "star")]
        F = [("coelho", u"a bunny", u"um coelho"), ("peixe", u"a fish", u"um peixe"), ("coracao", u"a heart", u"um coração"), ("barco", u"a boat", u"um barco"),
             ("gato", u"a cat", u"um gato"), ("estrela", u"a star", u"uma estrela"), ("guarda", u"an umbrella", u"um guarda-chuva"), ("baleia", u"a whale", u"uma baleia"),
             ("xicara", u"a teacup", u"uma xícara"), ("aviao", u"an airplane", u"um avião"), ("cogumelo", u"a mushroom", u"um cogumelo"), ("bone", u"a bone", u"um osso")]

        def preparar(self):
            self.nuv = []           # [forma, x, y, vel, zoom, idade, tampa, pego]
            self.fotos = []
            self.alvo = None
            self.ta = 0.0
            self.cria_t = 0.0
            self.ux = self.uy = None
            self.lado = 1.0         # -1 quando o vento vira
            self.ouro = None        # [x, y, idade]
            self.ouros = [renpy.random.uniform(9, 15), renpy.random.uniform(36, 46)]
            self.vento_em = renpy.random.uniform(22, 27)
            self.cinza = None
            self.cinza_em = renpy.random.uniform(16, 32)
            for i in range(5):
                self.cria(renpy.random.uniform(420, 1200))
            self.pede()

        def cria(self, x=None, forma=None):
            usadas = [n[0] for n in self.nuv]
            livres_f = [i for i in range(len(self.F)) if i not in usadas]
            if forma is None:
                forma = renpy.random.choice(livres_f or [0])
            linhas = [130, 230, 330, 430]
            cheias = [n[2] for n in self.nuv if n[1] > 1000]
            y = renpy.random.choice([l for l in linhas if l not in cheias] or linhas)
            v = renpy.random.uniform(46, 78) * (1 + 0.012 * self.tj + 0.5 * self.dificil)
            tampa = [0.0, 0.0, 1.0] if renpy.random.random() < 0.34 else None
            self.nuv.append([forma, x if x is not None else 1420, y, v, renpy.random.uniform(0.78, 1.0), 0.0, tampa, None])

        def pede(self):
            o = [n for n in self.nuv if n[7] is None and 430 < n[1] < 1220 and n[0] != self.alvo]
            if o:
                self.alvo = renpy.random.choice(o)[0]
                self.ta = 0.0
                self.reage(1, 0.5)

        def passo(self, dt):
            self.ta += dt
            self.cria_t += dt
            v = -1.0 if self.vento_em < self.tj < self.vento_em + 7 else 1.0
            if v != self.lado and self.tj > 1:
                self.lado = v
                if v < 0:
                    self.fala(T(u"WHOA the wind turned!", u"EITA o vento virou!"), 2.0)
            if self.ouros and self.tj > self.ouros[0]:
                self.ouros.pop(0)
                self.ouro = [1380.0, renpy.random.choice((170, 280, 390)), 0.0]
            if self.ouro:
                o = self.ouro
                o[2] += dt
                o[0] -= (300 + 80 * self.dificil) * dt
                if int(o[2] * 14) != int((o[2] - dt) * 14):
                    self.cacos.append([o[0] + 30, o[1] + renpy.random.uniform(-20, 20), 60, -30, 0.5, "caco3", 0])
                if o[0] < 300:
                    self.ouro = None
            if self.segredo and self.cinza is None and self.tj > self.cinza_em:
                self.cinza = 0.0
            if self.cinza is not None:
                self.cinza += dt
                if self.cinza > 12:
                    self.segredo = False
            # vento do mouse
            if self.ux is not None:
                d = math.hypot(self.mx - self.ux, self.my - self.uy)
                if d > 5:
                    for n in self.nuv:
                        if n[6] and math.hypot(self.mx - n[1], self.my - n[2]) < 130:
                            n[6][2] -= d / 520.0
                            n[6][0] += (self.mx - self.ux) * 0.5
                            n[6][1] += (self.my - self.uy) * 0.4
                            if n[6][2] <= 0:
                                n[6] = None
                                self.som("pop")
            self.ux, self.uy = self.mx, self.my
            for n in self.nuv:
                n[5] += dt
                if n[7] is None:
                    n[1] -= n[3] * dt * (self.lado if self.lado > 0 else -1.4)
                else:
                    n[7] += dt
            if [1 for n in self.nuv if n[7] is None and n[1] <= 300 and n[0] == self.alvo]:
                self.alvo = None
            self.nuv = [n for n in self.nuv if 300 < n[1] < 1460 and (n[7] is None or n[7] < 0.5)]
            if len(self.nuv) < 7 and self.cria_t > 0.85:
                self.cria_t = 0.0
                self.cria(312.0 if self.lado < 0 else None)
            if self.alvo is None or not [n for n in self.nuv if n[0] == self.alvo and n[7] is None]:
                self.pede()

        def clique(self, x, y):
            if self.cinza is not None and self.cinza < 12 and not self.reparou and math.hypot(x - 330, y - 250) < 80:
                self.repara([(u"Oh. Not that one silly!", u"Ah. Essa não bobo!"), (u"It's not a shape. It's just always there.", u"Ela não é nada. Só fica ali."),
                             (u"Some days it's small and I can't even see it.", u"Tem dia que ela é pequena e eu nem vejo."), (u"And some days it's the whole sky. Ehehe.", u"E tem dia que ela é o céu inteiro. Ehehe."), (u"Come on! There's still time!", u"Vai! Ainda dá tempo!")], humor=4)
                return
            if self.ouro and math.hypot(x - self.ouro[0], y - self.ouro[1]) < 90:
                self.pts += 1.0
                self.solta_cacos(self.ouro[0], self.ouro[1], 26)
                self.julga(3, self.ouro[0], self.ouro[1] - 30)
                self.ouro = None
                return
            perto = [(math.hypot(x - n[1], (y - n[2]) * 1.15), n) for n in self.nuv if n[7] is None]
            perto = sorted([p for p in perto if p[0] < 104], key=lambda p: p[0])
            if not perto:
                return
            n = perto[0][1]
            if n[0] == self.alvo:
                n[7] = 0.0
                n[6] = None
                self.fotos = (self.fotos + [n[0]])[-5:]
                self.julga(3 if self.ta < 2.6 else (2 if self.ta < 4.5 else 1), n[1], n[2] - 30)
                self.alvo = None
                self.pede()
            else:
                self.julga(0, n[1], n[2] - 20)

        def dados(self):
            return [(T(u"Clouds", u"Nuvens"), u"%d" % self.bons, "cloud"), (T(u"Wrong ones", u"Erradas"), u"%d" % self.erros, "cross_mark")]

        def cena(self, r):
            self.poe(r, "f_ceu", 0, 0, 0, 0)
            for n in self.nuv:
                f = self.F[n[0]][0]
                y = n[2] + math.sin(n[5] * 1.4 + n[0]) * 7
                if n[7] is not None:
                    q = freia(n[7] / 0.45)
                    self.poe(r, "nuv_" + f, n[1], y, z=n[4] * (1 + 0.35 * q), a=1 - q)
                    self.poe(r, "carinha", n[1], y, z=0.9 * (1 + 0.35 * q), a=1 - q)
                else:
                    self.poe(r, "nuv_" + f, n[1], y, z=n[4], a=min(1.0, (n[1] - 290) / 90.0))
                    if n[6]:
                        self.poe(r, "nuv_solta1", n[1] + n[6][0] - 26, y + n[6][1] + 14, z=0.95, a=0.35 + 0.65 * n[6][2])
                        self.poe(r, "nuv_solta2", n[1] + n[6][0] * 1.4 + 40, y + n[6][1] - 26, z=0.85, a=0.35 + 0.65 * n[6][2])
            if self.ouro:
                o = self.ouro
                self.poe(r, "estrela", o[0], o[1] + 12 * math.sin(o[2] * 7), z=1.15, g=int(o[2] * 160) % 360)
            self.garota(r, 168, 120, 0.82)
            if self.cinza is not None and (self.cinza < 12 or self.reparou):
                self.poe(r, "c11_nuvem", 330 + 5 * math.sin(self.t * 0.9), 262 + 4 * math.sin(self.t * 1.3), z=0.78, a=min(1.0, self.cinza / 1.6) if self.cinza < 11 or self.reparou else 12 - self.cinza)
            if self.lado < 0:
                for i in range(6):
                    x = 300 + (self.t * 900 + i * 230) % 1100
                    self.ret(r, "#ffffff88", x, 130 + i * 74, 120, 3)
            if self.alvo is not None:
                f = self.F[self.alvo]
                k = mola(min(1.0, self.ta / 0.22))
                self.quadro(r, "fala", 30, 18, 330, 150, 17, 24)
                self.poe(r, "nuv_%s_s" % f[0], 104, 82, z=1.05 * k)
                self.esc(r, T(u"I see", u"Tô vendo"), 172, 46, 20, CINZA)
                self.esc(r, T(f[1], f[2]) + u"!", 172, 68, 25, ROSA, fonte=F_TIT, larg=172)
            for i, q in enumerate(self.fotos):
                x = 470 + i * 118
                self.poe(r, "polaroid", x, 640, z=0.72, g=(-6, 4, -3, 6, -4)[i])
                self.poe(r, "nuv_" + self.F[q][0], x, 628, z=0.36)


    # =====================================================================
    # Sayori 2: Atrasados! Corrida de lado, em pixel art (320x180 ampliado 4x).
    # =====================================================================
    PX_DIR = "mod_assets/px/"

    class Atrasados(Mini):
        nome = "atrasados"
        titulo = T(u"We're Late!", u"Atrasados!")
        menina = "sayori"
        tempo = 42.0
        total = 100.0
        regras = [(u"SPACE", u"*Jump* over whatever's in the way.", u"*Pula* o que estiver no caminho.", "person_running"),
                  (None, u"The *golden bread* makes you run through everything!", u"Com o *pão dourado* tu atravessa tudo correndo!", "star"),
                  (u"S", u"*Duck* under the yellow signs.", u"*Abaixa* nas placas amarelas.", "construction"),
                  (None, u"Grab the *bread* to speed up and *pass her!*", u"Pega o *pão* pra correr mais e *passa ela!*", "bread")]
        EU_X = 72               # onde voce fica na tela
        CHAO = 168              # linha dos pes
        # meia largura e altura do que machuca (menor que o desenho, de proposito)
        CORPO = {"poca": (10, 5), "gato": (6, 12), "cone": (4, 14), "lixo": (6, 20)}

        def preparar(self):
            self.chove = getattr(store, "dia", 0) == 3
            self.clima = "_c" if self.chove else "_s"
            self.dist = 0.0
            self.v = 120.0
            self.alt = 0.0
            self.vy = 0.0
            self.segura = False
            self.pediu = 0.0        # pulo apertado um pouquinho antes de cair
            self.abaixa = 0.0
            self.baixado = False
            self.coisas = []        # {n, x, usado, vx, vy, y}
            self.paes_l = []        # [x, altura, pego]
            self.enfeites = []      # [peca, x]
            self.casas = []         # [peca, x]
            self.efeitos = []       # [peca, quadros, x, y, idade, anda]
            self.prox = 210.0
            self.prox_enf = 60.0
            self.n_ob = 0
            self.dicas = {"pula": 2, "abaixa": 2}
            self.paes = self.vistos = self.caidas = 0
            self.tonto = 0.0
            self.salvo = 0.0
            self.gas = 0.0
            self.ela_x = float(self.EU_X + 74)
            self.casa_x = None
            self.ouro = None        # [x, altura]
            self.ouros = [renpy.random.uniform(8, 12), renpy.random.uniform(27, 31)]
            self.turbo = 0.0
            self.parou = None       # {x, t, espera}: ela para no meio da rua
            self.parou_em = renpy.random.uniform(17, 23)
            self.nota = 72
            self.pe = 0.0
            x = -20
            while x < 360:
                x = self.poe_casa(x)

        def poe_casa(self, x):
            n = renpy.random.choice(("casa_0", "casa_1", "casa_2", "casa_3", "arvore", "arvore"))
            if self.casas and self.casas[-1][0] == n:
                n = "arvore" if n != "arvore" else renpy.random.choice(("casa_0", "casa_1", "casa_2", "casa_3"))
            self.casas.append([n, float(x)])
            return x + {"casa_0": 100, "casa_1": 88, "casa_2": 112, "casa_3": 92, "arvore": 62}[n] + renpy.random.randint(0, 8)

        # --- comandos ---
        def quer_pular(self):
            self.pediu = 0.13
            self.segura = True

        def tecla(self, k):
            if k in (_pg.K_SPACE, _pg.K_UP, _pg.K_w):
                self.quer_pular()
            elif k in (_pg.K_DOWN, _pg.K_s):
                self.baixado = True
                self.abaixa = 0.4

        def tecla_solta(self, k):
            if k in (_pg.K_SPACE, _pg.K_UP, _pg.K_w):
                self.segura = False
            elif k in (_pg.K_DOWN, _pg.K_s):
                self.baixado = False

        def clique(self, x, y):
            if y > 500:
                self.baixado = True
                self.abaixa = 0.4
            else:
                self.quer_pular()

        def solta(self, x, y):
            self.segura = self.baixado = False

        # --- o que aparece na rua ---
        def inventa(self):
            self.n_ob += 1
            r = renpy.random.random()
            x = 350.0
            if self.n_ob in (3, 6) or (self.n_ob > 6 and r < 0.26):
                self.coisas.append({"n": "barreira", "x": x, "usado": False, "vx": 0.0, "vy": 0.0, "y": 0.0})
                paes = [(x - 9, 14), (x + 9, 14)]
            elif self.n_ob > 3 and r > 0.88:
                paes = [(x + i * 17, 20) for i in range(-2, 3)]
            else:
                n = "poca" if self.n_ob == 1 else renpy.random.choice(("poca", "gato", "cone", "lixo") if self.n_ob > 4 else ("poca", "gato", "cone"))
                self.coisas.append({"n": n, "x": x, "usado": False, "vx": 0.0, "vy": 0.0, "y": 0.0})
                paes = [(x - 27, 46), (x, 60), (x + 27, 46)] if renpy.random.random() < 0.7 else [(x + 62, 20), (x + 79, 20)]
            self.paes_l += [[a, b, False] for a, b in paes]
            self.prox = self.v * renpy.random.uniform(1.45, 1.95) * (1.0 - 0.18 * self.dificil)

        def bateu(self, c):
            self.caidas += 1
            self.erros += 1
            self.salvo = 1.3
            self.tonto = 0.55
            self.tremor = 0.16
            c["usado"] = True
            if c["n"] == "poca":
                self.som("poca")
                self.efeitos.append(["respingo", 3, c["x"], self.CHAO + 2, 0.0, True])
            else:
                self.som("erro")
                if c["n"] != "barreira":
                    c["vx"], c["vy"] = 150.0, 170.0
            if self.dito_t <= 0:
                self.fala(T(*renpy.random.choice(self.DIZ["sayori"][1])), 1.6)

        def passo(self, dt):
            for k in ("tonto", "salvo", "gas", "pediu", "abaixa"):
                setattr(self, k, max(0.0, getattr(self, k) - dt))
            self.turbo = max(0.0, self.turbo - dt)
            alvo = 118.0 + self.tj * 1.5 + 26.0 * self.dificil + (14.0 if self.gas > 0 else 0.0) + (75.0 if self.turbo > 0 else 0.0)
            if self.segredo and self.parou is None and self.tj > self.parou_em and self.turbo <= 0:
                self.parou = {"x": self.ela_x, "t": 0.0, "espera": 0.0}
                self.coisas = [c for c in self.coisas if c["x"] < self.EU_X + 12]
                self.prox = max(self.prox, 420.0)
                self.fala(T(u"go ahead! i'll catch up!", u"vai na frente! já te alcanço!"), 3.0)
            if self.parou:
                p = self.parou
                p["t"] += dt
                self.prox = max(self.prox, 160.0)
                alvo = 62.0
                if self.baixado and p["x"] > -20 and self.alt <= 0:
                    # ele esperou
                    alvo = 0.0
                    self.v = max(0.0, self.v - 260.0 * dt)
                    p["espera"] += dt
                    if p["espera"] > 0.9:
                        self.parou = {}
                        self.repara([(u"Huh? Why'd you stop? You were winning!", u"Ué? Por que tu parou? Tu tava ganhando!"), (u"My legs do this sometimes. They get really heavy and I just wait.", u"Minhas pernas fazem isso às vezes. Ficam pesadas e eu só espero."),
                                     (u"Usually everybody's already gone when it's over.", u"Normalmente quando passa já foi todo mundo embora."), (u"...Okay! It's over! On three! THREE!", u"...Tá! Passou! No três! TRÊS!")], humor=4)
                        self.baixado = False
                        self.ela_x = max(20.0, p["x"])
                        self.v = 90.0
                elif p["t"] > 5.0:
                    self.parou = {}
                    self.segredo = False
                    self.ela_x = -40.0
                    self.fala(T(u"i'm back! hehe!", u"voltei! hehe!"), 2.0)
            self.v += ((alvo * 0.45 if self.tonto > 0 else alvo) - self.v) * min(1.0, dt * 6)
            anda = self.v * dt
            if self.parou:
                self.parou["x"] -= anda
            if self.ouros and self.tj > self.ouros[0] and not self.parou:
                self.ouros.pop(0)
                self.ouro = [345.0, renpy.random.choice((22, 52))]
            if self.ouro:
                self.ouro[0] -= anda
                if abs(self.ouro[0] - self.EU_X) < 18 and abs(self.ouro[1] - self.alt - (16 if self.agachado() else 27)) < 20:
                    self.ouro = None
                    self.turbo = 3.2
                    self.som("comeca")
                    self.fala(T(u"NO FAIR!!", u"NÃO VALE!!"), 1.8)
                elif self.ouro[0] < -20:
                    self.ouro = None
            if self.turbo > 0 and int(self.t * 12) != int((self.t - dt) * 12):
                self.efeitos.append(["brilho", 3, self.EU_X - 12, self.CHAO - 8 - self.alt - renpy.random.randint(0, 34), 0.0, True])
            self.dist += anda
            self.pe += anda
            # pulo
            embaixo = [c for c in self.coisas if c["n"] == "barreira" and not c["usado"] and abs(c["x"] - self.EU_X) < 30]
            if self.pediu > 0 and self.alt <= 0 and not (self.agachado() and embaixo):
                self.pediu = 0.0
                self.abaixa = 0.0
                self.vy = 214.0
                self.alt = 0.01
                self.som("pulo")
                self.efeitos.append(["poeira", 3, self.EU_X - 8, self.CHAO, 0.0, True])
            if self.alt > 0:
                self.vy -= (520.0 if self.segura and self.vy > 0 else (1500.0 if self.baixado else 900.0)) * dt
                self.alt += self.vy * dt
                if self.alt <= 0:
                    self.alt = self.vy = 0.0
                    self.efeitos.append(["poeira", 3, self.EU_X - 2, self.CHAO, 0.0, True])
            if embaixo and self.abaixa > 0:
                self.abaixa = max(self.abaixa, 0.08)      # nao levanta no meio da placa
            # a rua anda
            for c in self.coisas:
                c["x"] += c["vx"] * dt - anda
                if c["vy"] or c["y"] > 0:
                    c["vy"] -= 620.0 * dt
                    c["y"] += c["vy"] * dt
            for p in self.paes_l:
                p[0] -= anda
            for l in (self.enfeites, self.casas):
                for q in l:
                    q[1] -= anda * (1.0 if l is self.enfeites else 0.5)
            for q in self.efeitos:
                q[4] += dt
                if q[5]:
                    q[2] -= anda
            self.coisas = [c for c in self.coisas if -60 < c["x"] < 420 and c["y"] > -80]
            self.paes_l = [p for p in self.paes_l if p[0] > -20 and not p[2]]
            self.enfeites = [q for q in self.enfeites if q[1] > -50]
            self.casas = [q for q in self.casas if q[1] > -130]
            self.efeitos = [q for q in self.efeitos if q[4] < q[1] * 0.09]
            u = self.casas[-1]
            if u[1] < 260:
                self.poe_casa(u[1] + {"casa_0": 100, "casa_1": 88, "casa_2": 112, "casa_3": 92, "arvore": 62}[u[0]])
            falta = self.tempo - self.tj
            self.prox_enf -= anda
            if self.prox_enf <= 0 and falta > 3.6:
                self.prox_enf = renpy.random.uniform(120, 220)
                self.enfeites.append([renpy.random.choice(("poste", "poste", "correio")), 345.0])
            if self.casa_x is not None:
                self.casa_x -= anda
            elif falta < 2.7 and self.chove:
                self.casa_x = 150.0 + self.v * falta
            self.prox -= anda
            if self.prox <= 0 and falta > 3.2:
                self.inventa()
            # encostou?
            baixo = self.agachado()
            for c in self.coisas:
                if c["usado"] or c["vy"]:
                    continue
                d = abs(c["x"] - self.EU_X)
                if c["n"] == "barreira":
                    ruim = d < 13 and not baixo
                else:
                    l, h = self.CORPO[c["n"]]
                    ruim = d < 6 + l and self.alt < h
                if ruim and self.turbo > 0:
                    # com o pao dourado tudo sai voando
                    c["usado"] = True
                    c["vx"], c["vy"] = 210.0, 230.0
                    self.som("pop")
                elif ruim and self.salvo <= 0:
                    self.bateu(c)
                elif c["x"] < self.EU_X - 34:
                    c["usado"] = True
            for p in self.paes_l:
                meio = self.alt + (16 if baixo else 27)
                if abs(p[0] - self.EU_X) < 17 and abs(p[1] - meio) < (15 if baixo else 18):
                    p[2] = True
                    self.paes += 1
                    self.vistos += 1
                    self.gas = 0.7
                    self.som("certo")
                    self.efeitos.append(["brilho", 3, p[0], self.CHAO - p[1] + 6, 0.0, False])
                    if self.paes % 9 == 0:
                        self.fala(T(*renpy.random.choice(self.DIZ["sayori"][0])), 1.8)
                elif p[0] < self.EU_X - 18 and len(p) == 3:
                    p.append(True)
                    self.vistos += 1
            q = (self.paes + 2.0) / (self.vistos + 3.0)
            self.nota = int(max(0, min(100, 66 + 38 * q - 9 * self.caidas)))
            # ela: comeca na frente, e no fim quem foi bem passa
            p = min(1.0, 1.7 * self.tj / self.tempo)
            lado = (60 - self.nota) * 2.1 * p + 74 * (1.0 - p)
            alvo = self.EU_X + max(-50, min(180, lado))
            if abs(alvo - self.EU_X) < 22:
                alvo = self.EU_X + (22 if lado >= 0 else -30)
            if self.parou:
                self.ela_x = self.parou["x"]
            else:
                self.ela_x += (alvo - self.ela_x) * min(1.0, dt * 1.1)

        def agachado(self):
            return self.alt <= 0 and (self.baixado or self.abaixa > 0)

        def acabou(self):
            self.nota = max(self.nota, 1)
            self.fala(T(u"You're so fast!", u"Você é muito rápido!") if self.nota >= 60 else T(u"I WOOOON!", u"GANHEEEI!"), 3.0)

        def dados(self):
            return [(T(u"Bread", u"Pães"), u"%d" % self.paes, "bread"), (T(u"Stumbles", u"Tropeços"), u"%d" % self.caidas, "collision")]

        # --- desenho: tudo em pixels de 320x180 ---
        def px(self, r, n, x, y, ax=0.0, ay=0.0):
            d = self._i.get(("px", n))
            if d is None:
                d = self._i[("px", n)] = renpy.displayable(PX_DIR + n + ".png")
            q = renpy.render(d, 2600, 2600, self._st, self._at)
            w, h = q.get_size()
            r.blit(q, (int(math.floor(x - w * ax / 4.0 + 0.5)) * 4, int(math.floor(y - h * ay / 4.0 + 0.5)) * 4))

        def caixa(self, r, n, x, y, w, h):
            k = ("pxc", n, int(w), int(h))
            if k not in self._c:
                self._c[k] = Frame(PX_DIR + n + ".png", 16, 16)
            r.blit(renpy.render(self._c[k], int(w) * 4, int(h) * 4, self._st, self._at), (int(x) * 4, int(y) * 4))

        def numero(self, r, n, x, y):
            for i, c in enumerate(u"%d" % n):
                self.px(r, "n_" + c, x + i * 6, y)

        def cena(self, r):
            c = self.clima
            para = self.fase in ("conta", "fim")
            self.px(r, "ceu" + c, 0, 0)
            x = -((self.dist * 0.06 + self.t * 2) % 320)
            for i in (0, 1):
                self.px(r, "nuvens" + c, x + i * 320, 2)
            x = -((self.dist * 0.2) % 320)
            for i in (0, 1):
                self.px(r, "longe" + c, x + i * 320, 48)
            for n, x in self.casas:
                if x < 325:
                    self.px(r, n + c, x, 118, 0.0, 1.0)
            x = -(self.dist % 160)
            for i in range(3):
                self.px(r, "chao" + c, x + i * 160, 104)
            for n, x in self.enfeites:
                self.px(r, n + c, x, 150, 0.5, 1.0)
            if self.casa_x is not None:
                self.px(r, "chegada" + c, self.casa_x, 150, 0.5, 1.0)
            quadro = int(self.t * 5) % 2
            for q in self.coisas:
                if q["n"] == "barreira":
                    self.px(r, "barreira", q["x"], self.CHAO + 1, 0.5, 1.0)
            self.ela(r, para)
            for q in self.coisas:
                if q["n"] != "barreira":
                    n = q["n"] + ("_%d" % quadro if q["n"] in ("poca", "gato") else "")
                    self.px(r, n, q["x"], self.CHAO + (5 if q["n"] == "poca" else 2) - q["y"], 0.5, 1.0)
            for i, p in enumerate(self.paes_l):
                self.px(r, "pao", p[0], self.CHAO - p[1] + 2 * math.sin(self.t * 5 + p[0] * 0.04), 0.5, 0.5)
            if self.ouro:
                self.px(r, "pao_ouro", self.ouro[0], self.CHAO - self.ouro[1] + 4 * math.sin(self.t * 6), 0.5, 0.5)
            if self.ela_x < self.EU_X:
                self.fala_dela(r)
            # voce
            if self.salvo <= 0 or int(self.t * 14) % 2 or self.tonto > 0:
                if self.tonto > 0:
                    n = "mc_x"
                elif self.alt > 0:
                    n = "mc_p"
                elif self.agachado():
                    n = "mc_a"
                elif para or self.v < 12:
                    n = "mc_p" if self.fase == "fim" and self.nota >= 60 else "mc_s"
                else:
                    n = "mc_%d" % (int(self.pe / 9.0) % 6)
                pulinho = abs(math.sin(self.t * 5 + 1)) * 7 if self.fase == "fim" and self.nota >= 60 else 0
                self.px(r, n, self.EU_X, self.CHAO + 1 - self.alt - pulinho, 0.5, 1.0)
            for n, t, x, y, id_, a in self.efeitos:
                self.px(r, "%s_%d" % (n, min(t - 1, int(id_ / 0.09))), x, y, 0.5, 0.5 if n == "brilho" else 1.0)
            if self.chove:
                self.px(r, "chuva_%d" % (int(self.t * 14) % 3), 0, 0)
            if self.ela_x >= self.EU_X:
                self.fala_dela(r)
            self.ajuda(r)

        def ela(self, r, para):
            x = self.ela_x
            y = abs(math.sin(self.t * 5)) * 7 if para else 0
            n = "ela_pula" if para else "ela_corre_%d" % (int(self.pe / 9.0 + 2) % 6)
            if self.parou:
                self.px(r, "ela_corre_0", x, self.CHAO - 5, 0.5, 1.0)
                if self.parou["t"] > 0.5 and x > 0 and not self.baixado:
                    self.caixa(r, "tecla", self.EU_X - 9, self.CHAO - 84 + int(self.t * 5) % 2, 18, 16)
                    self.esc(r, u"S", self.EU_X * 4, (self.CHAO - 84) * 4 + 28 + 4 * (int(self.t * 5) % 2), 22, TINTA, 0.5, 0.5, F_TIT)
                return
            for q in self.coisas:
                d = q["x"] - x
                if q["n"] == "barreira" and abs(d) < 26:
                    n, y = "ela_agacha", 0
                elif q["n"] != "barreira" and not q["vy"] and q["y"] == 0 and abs(d) < 30:
                    n, y = "ela_pula", 34 * math.cos(d / 30.0 * 1.5708)
            self.px(r, n, x, self.CHAO - 5 - y, 0.5, 1.0)

        def fala_dela(self, r):
            x = self.ela_x
            if self.dito and self.dito_t > 0:
                w = int(self.mede(self.dito, 22, F_TIT)[0] / 4.0) + 12
                bx = max(4, min(316 - w, x - w / 2))
                if x > self.EU_X + 12:
                    bx = max(bx, min(self.EU_X + 19, x - 10))
                by = max(22, self.CHAO - 80)
                self.caixa(r, "caixa", bx, by, w, 15)
                self.px(r, "ponta", max(bx + 4, min(bx + w - 13, x - 4)), by + 13)
                self.esc(r, self.dito, (int(bx) + w / 2.0) * 4, (by + 7) * 4, 22, TINTA, 0.5, 0.5, F_TIT)

        def ajuda(self, r):
            """Mostra a tecla certa nos primeiros obstaculos."""
            for q in self.coisas:
                k = "abaixa" if q["n"] == "barreira" else "pula"
                if q.get("dica") is None:
                    q["dica"] = self.dicas[k] > 0
                    self.dicas[k] -= 1
                d = q["x"] - self.EU_X
                if q["dica"] and not q["usado"] and 4 < d < 175:
                    s = u"S" if k == "abaixa" else T(u"SPACE", u"ESPAÇO")
                    w = 18 if k == "abaixa" else 38
                    aperta = 1 if int(self.t * 5) % 2 else 0
                    y = (62 if k == "abaixa" else 96) + aperta
                    self.caixa(r, "tecla", q["x"] - w / 2, y, w, 16 - aperta)
                    self.esc(r, s, int(q["x"] - w / 2) * 4 + w * 2, y * 4 + 28, 22, TINTA, 0.5, 0.5, F_TIT)
                    break

        def hud(self, r):
            # a corrida: as cabecinhas indo pra casa
            self.caixa(r, "caixa", 74, 4, 172, 16)
            self.ret(r, ROSINHA, 344, 48, 584, 8)
            v = min(1.0, self.tj / self.tempo)
            self.ret(r, ROSA, 344, 48, int(146 * v) * 4, 8)
            self.px(r, "casinha", 234, 12, 0.5, 0.5)
            x = 86 + 138 * v
            self.px(r, "cab_ela", max(84, min(230, x + (self.ela_x - self.EU_X) * 0.22)), 11, 0.5, 0.5)
            self.px(r, "cab_mc", x, 13, 0.5, 0.5)
            self.caixa(r, "caixa", 268, 4, 46, 16)
            self.px(r, "pao", 278, 12, 0.5, 0.5)
            self.px(r, "n_x", 289, 9)
            self.numero(r, self.paes, 297, 9)


    # =====================================================================
    # Monika 1: Quatro maos. As notas saem dela e voam ate os quatro alvos.
    # =====================================================================
    class Piano(Mini):
        nome = "piano"
        titulo = T(u"Four Hands", u"Quatro Mãos")
        menina = "monika"
        tempo = None
        regras = [(u"D F", u"The two targets *on the left.*", u"Os dois alvos *da esquerda.*", "musical_note"),
                  (u"J K", u"The two targets *on the right.*", u"Os dois alvos *da direita.*", "musical_notes"),
                  (None, u"Press when the heart *fits inside* the target.", u"Aperta quando o coração *encaixar* no alvo.", "bullseye"),
                  (None, u"Notes with a ribbon: *hold the key* until the ribbon runs out.", u"Nota com fita: *segura a tecla* até a fita acabar.", "musical_keyboard")]
        MUS = "bgm/5_monika.ogg"
        ALVOS = [(212, 420), (330, 220), (950, 220), (1068, 420)]
        VOO = 1.25
        tam_pop = 0.62

        def preparar(self):
            self.notas = [[t, k, 0, 0.0, 0] for t, k in PARTITURA]
            # algumas viram longas: [hora, tecla, estado, duracao, segurando (1) ou completa (2)]
            u = -9
            for i, n in enumerate(self.notas):
                p = [q[0] for q in self.notas[i + 1:] if q[1] == n[1]]
                f = p[0] - n[0] if p else 9.0
                if f > 1.45 and n[0] - u > 2.6:
                    n[3] = min(1.1, f - 0.5)
                    u = n[0]
            self.presa = [None] * 4
            self.pulsos = []
            self.longas = 0
            self.cinza = None
            self.total = len(self.notas) * 0.9
            self.pos = -2.0
            self.acesa = [0.0] * 4
            self.batida = 0.0

        def comecou(self):
            renpy.music.play(self.MUS, channel="music", loop=False)
            self.pos = 0.0

        def acabou(self):
            renpy.music.stop(channel="music", fadeout=2.0)

        def passo(self, dt):
            self.pos += dt
            p = renpy.music.get_pos(channel="music")
            if p is not None and abs(p - self.pos) < 3:
                self.pos += (p - self.pos) * 0.25
            self.batida = max(0.0, self.batida - dt)
            for p in self.pulsos:
                p[1] += dt
            self.pulsos = [p for p in self.pulsos if p[1] < 0.42]
            for i in range(4):
                self.acesa[i] = max(0.0, self.acesa[i] - dt)
            for i, n in enumerate(self.presa):
                if n is not None:
                    self.acesa[i] = 0.1
                    if self.pos >= n[0] + n[3]:
                        n[4] = 2
                        self.presa[i] = None
                        self.longas += 1
                        self.pts += 0.5
                        self.nota = int(max(0, min(100, 100.0 * self.pts / self.total)))
                        self.pulsos.append([i, 0.0])
                        self.reage(2)
            if self.segredo and self.cinza is None and self.pos > 24:
                self.cinza = 0.0
            if self.cinza is not None:
                self.cinza += dt
                if self.cinza > 10:
                    self.segredo = False
            for n in self.notas:
                if n[2] == 0 and self.pos > n[0] + 0.19:
                    n[2] = -1
                    x, y = self.ALVOS[n[1]]
                    self.erros += 1
                    self.seguidos = 0
                    self.reage(3, 0.6)
                    self.pops.append(["c10_p_erro_" + _lg(), x, y - 78, 0.0, 0.62])
            if self.pos > self.notas[-1][0] + 1.6:
                self.termina()

        def toca(self, k):
            self.acesa[k] = 0.13
            m = [n for n in self.notas if n[2] == 0 and n[1] == k and abs(n[0] - self.pos) < 0.19]
            if m:
                n = m[0]
                e = abs(n[0] - self.pos)
                n[2] = 1
                if n[3]:
                    n[4] = 1
                    self.presa[k] = n
                else:
                    self.pulsos.append([k, 0.0])
                self.batida = 0.14
                x, y = self.ALVOS[k]
                self.julga(3 if e < 0.06 else (2 if e < 0.115 else 1), x, y - 78)

        def solta_cacos(self, x, y, n=12):
            """Aqui o coracao so pulsa, nada estoura."""

        def voo(self, k, u):
            """A curva da nota: sai do meio (u=0), abre e cai no alvo (u=1)."""
            x, y = self.ALVOS[k]
            return 640 + (x - 640) * u, 400 + (y - 400) * u - 90 * math.sin(max(0.0, min(1.0, u)) * 3.1416)

        def fita_longa(self, r, k, u0, u1, a=1.0):
            """Uma fita lisa do coracao ate o fim da nota. Vai afinando pro meio da tela."""
            u0, u1 = max(0.0, u0), min(1.0, u1)
            if u1 - u0 < 0.015:
                return
            n = 14
            L = [self.voo(k, u0 + (u1 - u0) * i / float(n)) for i in range(n + 1)]
            for nome, mais in (("c35_fita_b", 7.0), ("c35_fita_%d" % k, 0.0)):
                for i in range(n):
                    (x, y), (p, q) = L[i], L[i + 1]
                    w = 6.0 + 15.0 * (u0 + (u1 - u0) * (i + 0.5) / n) + mais
                    d = math.hypot(p - x, q - y) + w * 0.8
                    self.poe(r, nome, (x + p) / 2.0, (y + q) / 2.0, z=1.0, zx=d / 60.0, zy=w / 15.0, g=math.degrees(math.atan2(q - y, p - x)), a=a, fino=True, menor=False)

        def som(self, n):
            # a musica e o som deste jogo
            if n not in ("certo", "pop", "erro"):
                renpy.sound.play(SOM + n + ".ogg")

        def larga(self, i):
            n = self.presa[i]
            if n is not None:
                n[4] = 0
                self.presa[i] = None

        def tecla(self, k):
            for i, t in enumerate((_pg.K_d, _pg.K_f, _pg.K_j, _pg.K_k)):
                if k == t:
                    self.toca(i)

        def tecla_solta(self, k):
            for i, t in enumerate((_pg.K_d, _pg.K_f, _pg.K_j, _pg.K_k)):
                if k == t:
                    self.larga(i)

        def solta(self, x, y):
            for i in range(4):
                self.larga(i)

        def onde_cinza(self):
            c = self.cinza
            return 640 + 150 * math.sin(c * 0.8), 300 - 46 * math.sin(c * 1.7)

        def clique(self, x, y):
            if self.cinza is not None and self.cinza < 10 and not self.reparou:
                a, b = self.onde_cinza()
                if math.hypot(a - x, b - y) < 64:
                    self.solta_cacos(a, b, 10)
                    self.repara([(u"You caught that one?", u"Você pegou essa?"), (u"It's wrong. I played it on purpose.", u"Ela tá errada. Eu toquei de propósito."), (u"I wanted to see if anybody would notice.", u"Eu queria ver se alguém ia notar."), (u"Nobody ever does. Ahaha! Keep going!", u"Ninguém nunca nota. Ahaha! Continua!")], para=False)
                    return
            for i, (a, b) in enumerate(self.ALVOS):
                if math.hypot(a - x, b - y) < 80:
                    self.toca(i)

        def dados(self):
            return [(T(u"Notes", u"Notas"), u"%d/%d" % (self.bons, len(self.notas)), "musical_notes"), (T(u"Held notes", u"Longas"), u"%d" % self.longas, "sparkles"), (T(u"Missed", u"Perdidas"), u"%d" % self.erros, "cross_mark")]

        def cena(self, r):
            self.poe(r, "f_piano", 0, 0, 0, 0)
            self.garota(r, 640, 88 - 60 * self.batida, 0.78)
            self.poe(r, "teclado", 640, 664, z=1.0)
            for i, (x, y) in enumerate(self.ALVOS):
                on = self.acesa[i] > 0
                self.poe(r, ("alvo_on_%d" if on else "alvo_%d") % i, x, y, z=1.12 if on else 1.0)
                self.poe(r, "tecla", x, y + 86, z=0.86)
                self.esc(r, u"DFJK"[i], x, y + 82, 25, TINTA, 0.5, 0.5, F_TIT)
            for t, k, s, dur, preso in self.notas:
                f = (t - self.pos) / self.VOO
                if dur and s >= 0 and preso != 2 and not (s == 1 and preso == 0):
                    # a fita da nota longa
                    self.fita_longa(r, k, 1.0 - (t + dur - self.pos) / self.VOO, 1.0 - max(0.0, f))
                    if preso == 1:
                        # segurando: o coracao fica no alvo, batendo devagar, enquanto a fita entra nele
                        x, y = self.ALVOS[k]
                        self.poe(r, "nota_c%d" % k, x, y, z=1.05 + 0.10 * math.sin(self.t * 11), fino=True)
                if s == 1 or f > 1.0 or f < -0.16:
                    continue
                x, y = self.ALVOS[k]
                u = 1.0 - f
                # curva: sai do meio, abre e cai no alvo
                px = 640 + (x - 640) * u
                py = 400 + (y - 400) * u - 90 * math.sin(max(0.0, min(1.0, u)) * 3.14)
                self.poe(r, "nota_c%d" % k, px, py, z=0.35 + 0.7 * min(1.0, u), a=min(1.0, u * 5) if s == 0 else 0.35)
                if s == 0 and 0 < f < 0.6:
                    self.poe(r, "anel", x, y, z=0.5 + 1.1 * f, a=0.9 - f)
            for k, q in self.pulsos:
                # acertou: o coracao encaixa no alvo, da uma pulsada e some
                q = q / 0.42
                x, y = self.ALVOS[k]
                self.poe(r, "nota_c%d" % k, x, y, z=1.05 + 0.34 * math.sin(min(1.0, q * 1.5) * 3.1416), a=1.0 - _suave((q - 0.62) / 0.38), fino=True)
            if self.cinza is not None and self.cinza < 10 and not self.reparou:
                a, b = self.onde_cinza()
                self.poe(r, "c11_cinza", a, b, z=0.8 + 0.05 * math.sin(self.t * 4), a=min(1.0, self.cinza, 10 - self.cinza), g=12 * math.sin(self.cinza * 1.3))
            v = self.pos / self.notas[-1][0]
            self.ret(r, "#00000055", 340, 590, 600, 8)
            self.ret(r, ROSA, 340, 590, 600 * max(0.0, min(1.0, v)), 8)
            self.poe(r, "cora", 340 + 600 * max(0.0, min(1.0, v)), 594, z=0.5)
            self.balao(r, 640, 486)


    # =====================================================================
    # Monika 2: Eu discordo! Achar a resposta que derruba o argumento dela.
    # =====================================================================
    class Debate(Mini):
        nome = "debate"
        titulo = T(u"I Disagree!", u"Eu Discordo!")
        menina = "monika"
        tempo = None
        QTD = 7
        total = 7.4
        ESPECIAL = ((u"If I stop everything falls apart.", u"Se eu parar tudo desmorona."),
                    [(u"It won't fall apart.", u"Não vai desmoronar."), (u"Then don't stop!", u"Então não para!"), (u"You should sleep more.", u"Você devia dormir mais.")])
        regras = [(None, u"Monika says something that sounds right... *but isn't.*", u"A Monika fala uma coisa que parece certa... *mas não é.*", "speech_balloon"),
                  (u"1 2 3", u"Pick the answer that *really knocks it down.*", u"Escolhe a resposta que *derruba mesmo* o argumento.", "light_bulb"),
                  (None, u"Just agreeing or changing the subject *doesn't count!*", u"Só concordar ou mudar de assunto *não vale!*", "thinking_face"),
                  (u"SPACE", u"At the end it's tug of war. *Mash it!*", u"No fim é cabo de guerra. *Aperta sem parar!*", "collision")]
        # (fala dela, [resposta certa, erradas...]) em ingles e portugues
        FALAS = [
            ((u"If a poem doesn't rhyme, it isn't a poem.", u"Se um poema não rima, ele não é um poema."),
             [(u"Haiku don't rhyme, and they're poems.", u"Haicai não rima e é poema."), (u"Rhyming is really hard, though.", u"Mas rimar é bem difícil."), (u"I like poems that rhyme.", u"Eu gosto de poema que rima.")]),
            ((u"Manga is just pictures. There's nothing to read.", u"Mangá é só desenho. Não tem nada pra ler."),
             [(u"Then who writes all those lines?", u"Então quem escreve aquelas falas todas?"), (u"The drawings are really pretty.", u"Os desenhos são muito bonitos."), (u"Natsuki's going to kill you.", u"A Natsuki vai te matar.")]),
            ((u"A long book is always better than a short one.", u"Livro comprido é sempre melhor que livro curto."),
             [(u"So a phone book beats any story?", u"Então lista telefônica ganha de todos?"), (u"Long books take forever.", u"Livro comprido demora muito."), (u"Yuri would love that.", u"A Yuri ia adorar isso.")]),
            ((u"Nobody came to our booth last year, so nobody likes poetry.", u"Ninguém foi no estande ano passado, então ninguém gosta de poesia."),
             [(u"There wasn't a booth last year!", u"Ano passado nem tinha estande!"), (u"That's kind of sad.", u"Isso é meio triste."), (u"We should bring cupcakes.", u"A gente devia levar cupcake.")]),
            ((u"I never see you writing, so you never write.", u"Eu nunca vejo você escrever, então você nunca escreve."),
             [(u"I write at night, at home.", u"Eu escrevo de noite, em casa."), (u"Writing makes me sleepy.", u"Escrever me dá sono."), (u"You write a lot, huh?", u"Você escreve bastante, né?")]),
            ((u"If we plan everything, nothing can go wrong.", u"Se a gente planejar tudo, nada dá errado."),
             [(u"What if it rains that day?", u"E se chover no dia?"), (u"I love your color-coded lists.", u"Adoro as suas listas coloridas."), (u"Planning is boring.", u"Planejar é chato.")]),
            ((u"Everyone's going to the drama club, so it must be the best.", u"Todo mundo vai no clube de teatro, então ele é o melhor."),
             [(u"Being full doesn't mean being good.", u"Estar cheio não quer dizer ser bom."), (u"I can't act at all.", u"Eu não sei atuar."), (u"Are the costumes nice?", u"As fantasias são legais?")]),
            ((u"You like Sayori's poem, so you don't like Yuri's.", u"Você gostou do poema da Sayori, então não gostou do da Yuri."),
             [(u"I can like both.", u"Eu posso gostar dos dois."), (u"Sayori's was short.", u"O da Sayori era curtinho."), (u"Please don't tell Yuri.", u"Não conta pra Yuri, por favor.")]),
            ((u"Sad stories only make people sad.", u"História triste só deixa a gente triste."),
             [(u"Some make you feel less alone.", u"Tem umas que fazem companhia."), (u"I cried at a movie once.", u"Eu já chorei num filme."), (u"I prefer comedies.", u"Eu prefiro comédia.")]),
            ((u"It worked once, so it'll always work.", u"Deu certo uma vez, então vai dar certo sempre."),
             [(u"Once could've just been luck.", u"Uma vez pode ter sido sorte."), (u"It was a great day!", u"Foi um dia ótimo!"), (u"Let's do it again.", u"Vamos fazer de novo.")]),
            ((u"If it's in a book, it's true.", u"Se tá num livro, é verdade."),
             [(u"Then dragons are real.", u"Então dragão existe."), (u"Books smell nice.", u"Livro tem cheiro bom."), (u"Which book was it?", u"Que livro era?")])]

        def preparar(self):
            self.l = list(range(len(self.FALAS)))
            renpy.random.shuffle(self.l)
            self.n = 0
            self.corda = 0.0
            self.corda_v = 0.0
            self.puxa = None        # o cabo de guerra do fim: segundos que passaram
            self.esp = False
            self.nova()

        def nova(self):
            f, ops = self.FALAS[self.l[self.n]]
            # uma das falas nao e brincadeira. Responder certo nao mostra nada: tem que ficar quieto
            self.esp = self.segredo and self.n == 4
            if self.esp:
                f, ops = self.ESPECIAL
            self.frase = T(*f)
            self.ops = [(T(*o), i == 0) for i, o in enumerate(ops)]
            renpy.random.shuffle(self.ops)
            self.lim = 13.0 - 0.7 * self.n - 3.0 * self.dificil
            self.te = 0.0
            self.foi = None

        def escolhe(self, i):
            if self.foi is not None or self.te < 0.5 or self.fase != "jogo":
                return
            self.foi = i
            if self.esp:
                self.segredo = False
                if i < 0:
                    self.ts = 0.6
                    self.pts += 0.8
                    self.repara([(u"...You're not going to argue?", u"...Você não vai discordar?"), (u"This is the part where you argue.", u"Essa é a parte que você discorda."),
                                 (u"...", u"..."), (u"I don't really know what to do when nobody asks me for anything.", u"Eu não sei muito bem o que fazer quando ninguém me pede nada."), (u"Ahaha! Next one!", u"Ahaha! Próxima!")], humor=4)
                    return
            ok = i >= 0 and self.ops[i][1]
            if ok:
                q = 3 if self.te < self.lim * 0.45 else (2 if self.te < self.lim * 0.75 else 1)
                self.julga(q, 330, 300)
                self.reage(3, 1.6)
                self.corda = min(1.0, self.corda + 0.25)
            else:
                self.julga(0, 330, 300)
                self.reage(1, 1.6)
                self.corda = max(-1.0, self.corda - 0.25)
            self.ts = 0.0

        def puxou(self):
            if self.puxa is not None and self.puxa < 5.0:
                self.corda = min(1.0, self.corda + 0.062)
                self.tremor = 0.06
                self.som("pop")

        def passo(self, dt):
            if self.puxa is not None:
                self.puxa += dt
                self.corda = max(-1.0, self.corda - (0.27 + 0.03 * self.puxa + 0.1 * self.dificil) * dt)
                self.corda_v += (self.corda - self.corda_v) * min(1.0, dt * 12)
                if self.puxa > 5.0 or abs(self.corda) >= 1.0:
                    if self.corda > 0:
                        self.julga(3, 420, 200)
                    else:
                        self.julga(1, 420, 200)
                        self.fala(T(u"I win this one!", u"Essa eu ganhei!"), 2.0)
                    self.termina()
                return
            self.te += dt
            self.corda_v += (self.corda - self.corda_v) * min(1.0, dt * 6)
            if self.foi is None:
                if self.te > self.lim:
                    self.escolhe(-1)
            else:
                self.ts += dt
                if self.ts > 1.5:
                    self.n += 1
                    if self.n >= self.QTD:
                        self.puxa = 0.0
                        self.corda *= 0.4
                        self.som("comeca")
                    else:
                        self.nova()

        def tecla(self, k):
            if self.puxa is not None:
                if k in (_pg.K_SPACE, _pg.K_RETURN):
                    self.puxou()
                return
            for i, q in enumerate((_pg.K_1, _pg.K_2, _pg.K_3)):
                if k == q:
                    self.escolhe(i)

        def onde(self, i):
            return (36 + i * -8, 372 + i * 100, 560, 92)

        def clique(self, x, y):
            if self.puxa is not None:
                self.puxou()
                return
            for i in range(3):
                if self.dentro(x, y, self.onde(i)):
                    self.escolhe(i)

        def dados(self):
            return [(T(u"Arguments won", u"Argumentos"), u"%d/%d" % (self.bons, self.QTD), "light_bulb")]

        def cena(self, r):
            self.poe(r, "f_debate", 0, 0, 0, 0)
            self.garota(r, 962, 40, 0.98)
            # cabo de guerra
            self.poe(r, "corda", 420, 52, z=1.0)
            m = 420 + self.corda_v * 300
            self.ret(r, "#ffffff", 78, 42, max(1, m - 78), 20)
            self.ret(r, COR_DELA["monika"], m, 42, max(1, 762 - m), 20)
            self.poe(r, "cora", m, 52, z=0.8)
            self.esc(r, T(u"YOU", u"VOCÊ"), 80, 82, 22, "#ffffff", fonte=F_TIT)
            self.esc(r, u"MONIKA", 716, 82, 22, COR_DELA["monika"], 1.0, 0.0, F_TIT)
            if self.puxa is not None:
                k = mola(min(1.0, self.puxa / 0.25))
                self.poe(r, "tira_fala", 420, 210, z=0.92 * k)
                self.esc(r, T(u"PULL!", u"PUXA!"), 424, 206, 54, ROSA, 0.5, 0.5, F_TIT)
                a = 6 if int(self.t * 9) % 2 else 0
                self.quadro(r, "tecla_g", 250, 420 + a, 330, 110, 16)
                self.esc(r, T(u"SPACE", u"ESPAÇO"), 415, 470 + a, 46, TINTA, 0.5, 0.5, F_TIT)
                self.ret(r, "#5a2c4d", 166, 580, 500, 14)
                self.ret(r, ROSA, 166, 580, 500 * max(0.0, 1.0 - self.puxa / 5.0), 14)
                return
            q = freia(self.te / 0.3)
            x = 420 + (1 - q) * 1300
            self.poe(r, "tira_fala", x, 210, z=0.92)
            self.esc(r, self.frase, x + 4, 206, 29, TINTA, 0.5, 0.5, F_TIT, larg=700, junta=0.5)
            v = max(0.0, 1.0 - self.te / self.lim) if self.foi is None else 0.0
            self.ret(r, "#5a2c4d", 56, 306, 520, 10)
            self.ret(r, ROSA if v > 0.3 else "#ffb52e", 56, 306, 520 * v, 10)
            for i, (s, certo) in enumerate(self.ops):
                q = freia((self.te - 0.18 - i * 0.09) / 0.25)
                a, b, w, h = self.onde(i)
                a -= (1 - q) * 700
                em = self.foi is None and self.dentro(self.mx, self.my, (a, b, w, h))
                marca = self.foi is not None and (certo or i == self.foi)
                if em:
                    a += 18
                self.poe(r, "tira_op_h" if em or (marca and certo) else "tira_op", a + w / 2, b + h / 2, a=1.0 if self.foi is None or marca else 0.4)
                self.poe(r, "tecla", a + 58, b + 40, z=0.8)
                self.esc(r, u"%d" % (i + 1), a + 58, b + 37, 23, TINTA, 0.5, 0.5, F_TIT)
                self.esc(r, s, a + 92, b + 38, 21, "#ffffff" if em or (marca and certo) else TINTA, 0.0, 0.5, F_TIT, larg=420)
                if marca:
                    self.poe(r, "cora" if certo else "cora_q", a + w - 20, b + 14, z=0.8)
            self.esc(r, u"%d / %d" % (min(self.n + 1, self.QTD), self.QTD), 1236, 676, 30, "#ffffff", 1.0, 0.5, F_TIT)


    MINIJOGOS = {
        "natsuki": [("confeitaria", Confeitaria), ("estante", Estante)],
        "yuri": [("pincel", Pincel), ("cha", Cha)],
        "sayori": [("nuvens", Nuvens), ("atrasados", Atrasados)],
        "monika": [("piano", Piano), ("debate", Debate)],
    }
    MINI_POR_NOME = dict((_nm, c) for l in MINIJOGOS.values() for _nm, c in l)
    # o nome no idioma de agora (o jogador pode trocar no meio)
    _TIT = {"confeitaria": (u"Sweet Rush", u"Doce Correria"), "estante": (u"Shelf Chaos", u"Estante Maluca"), "pincel": (u"Ink & Breath", u"Tinta e Calma"), "cha": (u"Tea Time", u"Hora do Chá"),
            "nuvens": (u"Cloud Hunt", u"Caça-Nuvem"), "atrasados": (u"We're Late!", u"Atrasados!"), "piano": (u"Four Hands", u"Quatro Mãos"), "debate": (u"I Disagree!", u"Eu Discordo!")}
    MINI_TITULO = dict((_nm, _TIT[_nm][0]) for _nm in _TIT)


screen tela_minijogo(jogo):
    modal True
    zorder 60
    add jogo


default ultimo_mj = 0
default mj_livre = False        # treino pelo celular: joga sempre

label jogar(nome, dificil=0.0):
    # Minigame so de vez em quando: depois de um, os dois dias seguintes ficam sem.
    if not mj_livre and dia >= 7 and dia - ultimo_mj < 3:
        $ nota = 70
        return
    if not mj_livre:
        $ ultimo_mj = dia
    window hide(None)
    $ _musica_antes = renpy.music.get_playing()
    $ _qm_antes = quick_menu
    $ quick_menu = False
    python:
        try:
            _mj = MINI_POR_NOME[nome](dificil)
        except Exception:
            _log_erro_mod("erro criando minijogo")
            _mj = None
    $ nota = 50
    if _mj is not None:
        $ nota = chama_sem_prender("tela_minijogo", _mj)
        if not isinstance(nota, int):
            $ nota = 50
    if _mj is not None and _mj.sem_nota:
        # sem nota nao vira recorde (-1 = so jogou com o lado escuro)
        $ jogos_vistos.setdefault(nome, -1)
    else:
        $ jogos_vistos[nome] = max(nota, jogos_vistos.get(nome, 0))
    $ _mj = None
    if renpy.music.get_playing() != _musica_antes and _musica_antes:
        $ renpy.music.play(_musica_antes, fadein=1.0)
    $ quick_menu = _qm_antes
    window auto
    return
