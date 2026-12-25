# intro.rpy
# A abertura do mod: a linha costura um coracao, o olho acorda, a chave desce e abre.
# Nao da pra pular. Liga e desliga em Configuracoes > Intro, ou na Dev > Celular (la tambem da pra ver de novo).

default persistent.intro_nova = True

init 3 python:
    # meio de cada peca no quadro de 1024x1024 da logo
    INTRO_MEIO = {"liso": (520.0, 579.5), "fechado": (520.0, 579.5), "aberto": (520.0, 579.5), "meio": (520.0, 579.5), "arregalado": (520.0, 579.5), "branco_aberto": (512.5, 566.5), "branco_meio": (512.0, 598.0), "branco_arregalado": (512.5, 566.5), "iris": (514.0, 576.0), "furo": (512.0, 578.5), "brilho": (513.5, 574.5), "l0": (120.5, 158.5), "l1": (238.0, 131.0), "l2": (350.0, 150.5), "l3": (430.0, 127.5), "l4": (575.0, 135.0), "l5": (698.0, 161.0), "l6": (809.0, 130.0), "l7": (894.0, 150.5), "papel": (523.5, 845.0), "ponto": (514.5, 515.0)}
    # os pontos da costura: x, y, angulo
    INTRO_PONTOS = [(494.8, 879.1, -144.5), (460.3, 854.8, -145.1), (425.6, 830.6, -145.1), (391.0, 806.3, -144.6), (356.7, 781.6, -143.8), (322.9, 756.3, -142.7), (289.6, 730.3, -141.1), (257.2, 703.2, -139.1), (225.8, 674.8, -136.6), (196.0, 644.9, -133.3), (168.1, 613.2, -129.1), (143.0, 579.3, -123.8), (121.5, 542.9, -117.0), (105.1, 504.1, -108.4), (95.4, 463.1, -98.2), (93.4, 421.0, -87.5), (98.9, 379.2, -77.3), (112.6, 339.4, -64.7), (135.0, 303.8, -50.7), (165.5, 275.0, -36.2), (202.2, 254.5, -22.2), (242.7, 243.1, -9.4), (284.8, 240.7, 2.8), (326.4, 246.9, 14.1), (366.1, 261.1, 25.2), (402.4, 282.5, 35.8), (434.2, 310.2, 46.0), (460.8, 342.9, 55.5), (482.0, 379.3, 63.7), (512.0, 402.2, 0.0), (542.0, 379.3, -63.7), (563.2, 342.9, -55.5), (589.8, 310.2, -46.0), (621.6, 282.5, -35.8), (657.9, 261.1, -25.2), (697.6, 246.9, -14.1), (739.2, 240.7, -2.8), (781.3, 243.1, 9.4), (821.8, 254.5, 22.2), (858.5, 275.0, 36.2), (889.0, 303.8, 50.7), (911.4, 339.4, 64.7), (925.1, 379.2, 77.3), (930.6, 421.0, 87.5), (928.6, 463.1, 98.2), (918.9, 504.1, 108.4), (902.5, 542.9, 117.0), (881.0, 579.3, 123.8), (855.9, 613.2, 129.1), (828.0, 644.9, 133.3), (798.2, 674.8, 136.6), (766.8, 703.2, 139.1), (734.4, 730.3, 141.1), (701.1, 756.3, 142.7), (667.3, 781.6, 143.8), (633.0, 806.3, 144.6), (598.4, 830.6, 145.1), (563.7, 854.8, 145.1), (529.2, 879.1, 144.5)]

    # a chave em 3D, quadro a quadro: o meio de cada quadro contado do bico
    CH_MEIO = [(0.0, -163.0), (5.0, -164.0), (18.5, -166.5), (38.5, -169.5), (63.0, -172.0), (79.5, -173.5), (96.0, -174.0), (123.5, -160.5), (142.0, -149.5), (154.0, -141.5), (161.0, -133.0), (165.5, -126.5), (168.0, -121.5), (168.5, -120.0), (160.0, -113.0), (150.0, -106.5), (139.5, -99.5), (130.5, -93.5), (124.5, -87.0), (120.0, -81.5), (115.0, -76.5), (110.0, -71.0), (104.5, -66.5), (99.0, -61.5), (94.0, -56.0), (89.0, -50.5), (87.0, -49.0), (88.5, -50.5), (90.0, -52.0), (91.0, -54.5), (92.5, -56.5), (93.0, -58.5), (94.0, -60.5), (94.0, -63.0), (94.5, -65.0), (94.0, -65.5), (94.0, -63.5), (93.0, -63.0), (93.0, -61.5), (91.0, -59.5), (89.0, -55.0), (112.0, -81.5), (135.0, -104.5), (150.0, -145.0), (139.0, -143.5), (127.5, -137.0), (119.0, -134.0), (115.0, -105.5), (116.0, -116.5), (118.0, -126.0), (122.5, -119.5), (124.0, -117.0), (124.0, -109.0), (127.0, -107.0), (145.5, -144.5), (154.0, -147.5)]
    CH_VEM, CH_ENTRA, CH_GIRA, CH_SAI, CH_CAI, CH_FIM = 0, 14, 26, 41, 43, 56
    INTRO_PRE = ["mod_assets/intro/%s.png" % _ipx for _ipx in INTRO_MEIO] + ["mod_assets/intro/ch%02d.png" % _ipx for _ipx in range(len(CH_MEIO))]

    class IntroParanoia(Tela):
        Z = 0.66
        FIM = 12.3
        COSE = 2.3      # quanto a costura empurra o resto

        def __init__(self, **kw):
            super(IntroParanoia, self).__init__(**kw)
            self.fecha = None
            self.tocou = False
            self.musica = False

        def peca(self, r, n, z=1.0, a=1.0, g=0.0, dx=0.0, dy=0.0, zx=1.0, zy=1.0):
            """Uma peca da logo no lugar dela. z cresce a partir do meio da peca, self.k e o tamanho da logo inteira."""
            x, y = INTRO_MEIO[n]
            k = self.Z * self.k
            self.poe(r, "mod_assets/intro/" + n + ".png", 640 + (x + dx - 512) * k + self.ox, 366 + (y + dy - 512) * k + self.oy, z=k * z, a=a, g=g, zx=zx, zy=zy, fino=True, menor=False)

        def fundo(self, r, n, a=1.0):
            self.poe(r, "mod_assets/intro/" + n + ".jpg", 640, 360, a=a)

        def chave(self, r, tx, ty, g, l=1.0, z=0.62, a=1.0):
            """tx, ty e a ponta. g e pra onde ela aponta (0 = pra baixo). l encurta quando ela entra na fechadura."""
            q = math.radians(g)
            m = 161 * z * l
            self.poe(r, "mod_assets/intro/chave.png", tx - math.sin(q) * m, ty - math.cos(q) * m, z=0.5 * z, zy=l, g=-g, a=a, fino=True)

        def quadro_chave(self, r, i, x, y, z, g=0.0, a=1.0):
            i = max(0, min(CH_FIM - 1, int(i + 0.5)))
            mx, my = CH_MEIO[i]
            q = math.radians(g)
            self.poe(r, "mod_assets/intro/ch%02d.png" % i, x + (mx * math.cos(q) - my * math.sin(q)) * z, y + (mx * math.sin(q) + my * math.cos(q)) * z, z=z, g=g, a=a, fino=True, menor=False)

        def giro(self, u):
            """Quantos graus a chave ja girou: puxa um tiquinho pra tras, gira de uma vez e assenta."""
            if u < 1.20:
                return -7.0 * _suave((u - 1.08) / 0.12)
            if u < 1.46:
                k = (u - 1.20) / 0.26
                return -7.0 + 102.0 * k ** 1.7
            return 90.0 + 5.0 * math.exp(-(u - 1.46) * 30)

        def abre_chave(self, r, u, x0, y0, g0, z0, fx, fy, z):
            """A chave deita na direcao da fechadura, entra, gira junto com ela e pula fora. u em segundos."""
            if u < 0.62:
                k = _suave(u / 0.56)
                self.quadro_chave(r, CH_VEM + (CH_ENTRA - 1 - CH_VEM) * k, x0 + (fx - x0) * k, y0 + (fy - y0) * k - 46 * math.sin(k * 3.1416), z0 + (z - z0) * k, -g0 * (1 - k))
            elif u < 1.08:
                k = min(1.0, (u - 0.62) / 0.34)
                k = 1.0 - (1.0 - k) ** 2.2
                self.quadro_chave(r, CH_ENTRA - 1 + (CH_GIRA - CH_ENTRA) * k, fx, fy, z)
            elif u < 1.54:
                self.quadro_chave(r, CH_GIRA + (self.giro(u) + 8.0) / 104.0 * (CH_SAI - CH_GIRA - 1), fx, fy, z)
            elif u < 1.60:
                self.quadro_chave(r, CH_SAI + (0 if u < 1.57 else 1), fx, fy, z)
            else:
                d = u - 1.60
                self.quadro_chave(r, CH_CAI + min(1.0, d / 0.42) * (CH_FIM - 1 - CH_CAI), fx + 95 * d, fy + 1750 * d * d - 330 * d, z * (1.0 + 0.7 * d))
            if 1.44 < u < 2.0:
                q = (u - 1.44) / 0.5
                self.poe(r, "mod_assets/intro/luz.png", fx, fy, z=0.20 + 0.75 * freia(min(1.0, q)), a=0.95 * (1.0 - min(1.0, q)), fino=True)

        def linha(self, r, x0, y0, x1, y1):
            n = max(2, int(abs(y1 - y0) / 6))
            for i in range(n):
                k = i / float(n)
                self.ret(r, "#ff9cc4", x0 + (x1 - x0) * k - 1, y0 + (y1 - y0) * k, 3, 7)

        def olho(self, r, tipo, ox=0.0, oy=0.0, pup=1.0, g=0.0, z=1.0, a=1.0):
            """O branco e a iris ficam por tras. O tecido, com o buraco do olho, recorta."""
            ox, oy = ox * 0.86, oy * 0.86
            if tipo != "fechado":
                self.peca(r, "branco_" + tipo, a=a)
                self.peca(r, "iris", dx=ox, dy=oy, z=z, a=a)
                self.peca(r, "furo", dx=ox, dy=oy, z=pup * z, g=g, a=a)
                self.peca(r, "brilho", dx=ox * 0.8 + 43, dy=oy * 0.8 - 50, a=a)
            self.peca(r, tipo, a=a)

        # --- a costura -------------------------------------------------
        def quantos(self, t):
            """Quantos pontos ja foram dados: os primeiros um por um, depois vai pegando ritmo."""
            u = max(0.0, min(1.0, (t - 0.75) / 3.75))
            return len(INTRO_PONTOS) * (0.1 * u + 0.9 * u ** 2.2)

        def caminho(self, n):
            """Lugar e direcao na linha da costura, com n quebrado."""
            u = len(INTRO_PONTOS)
            n = max(0.0, min(u - 1.0, n))
            i = min(u - 2, int(n))
            f = n - i
            x0, y0, g0 = INTRO_PONTOS[i]
            x1, y1, g1 = INTRO_PONTOS[i + 1]
            d = (g1 - g0 + 180) % 360 - 180
            return x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, math.radians(g0 + d * f)

        def camera(self, t):
            """Comeca de pertinho, na ponta do coracao, e abre conforme a agulha anda."""
            p = 1.0 - _suave((t - 1.7) / 2.5)
            x, y = self.caminho(self.quantos(t - 0.12))[:2]
            z = 1.0 + 1.0 * p
            self.k *= z
            k = self.Z * self.k
            self.ox += (512 - x) * k * p + 60 * p
            self.oy += (512 - y) * k * p + 40 * p
            return z

        def fio(self, r, p0, p1, p2, p3, z, a=1.0):
            """Linha de verdade: uma curva feita de pedacinhos torcidos."""
            c = math.hypot(p1[0] - p0[0], p1[1] - p0[1]) + math.hypot(p2[0] - p1[0], p2[1] - p1[1]) + math.hypot(p3[0] - p2[0], p3[1] - p2[1])
            n = max(9, min(46, int(c / (11.0 * z))))
            L = [(p0[0], p0[1])]
            for i in range(1, n + 1):
                k = i / float(n)
                j = 1 - k
                w = (j * j * j, 3 * j * j * k, 3 * j * k * k, k * k * k)
                L.append((sum(w[q] * v[0] for q, v in enumerate((p0, p1, p2, p3))), sum(w[q] * v[1] for q, v in enumerate((p0, p1, p2, p3)))))
            for i in range(n):
                (x, y), (u, v) = L[i], L[i + 1]
                d = math.hypot(u - x, v - y)
                self.poe(r, "mod_assets/intro/fio.png", (x + u) / 2, (y + v) / 2, z=0.78 * z, zx=(d + 4 * z) / (24 * 0.78 * z), g=math.degrees(math.atan2(v - y, u - x)), a=a, fino=True)

        def costura(self, r, t, z):
            k = self.Z * self.k
            tela = lambda x, y: (640 + (x - 512) * k + self.ox, 366 + (y - 512) * k + self.oy)
            u = len(INTRO_PONTOS)
            n = self.quantos(t)
            i = min(u - 1, int(n))
            q = n - int(n) if n < u else 1.0
            lento = 1.0 - _suave((n - 1.5) / 7.0)
            # o risco de giz que ela segue, e os pontos ja dados
            giz = _suave((t - 0.45) / 0.3)
            onda = (t - 4.86) / 0.55 * (u + 8)
            for j, (x, y, g) in enumerate(INTRO_PONTOS):
                x, y = tela(x, y)
                novo = (n - j - 0.45) / (0.35 + 1.2 * (1 - lento))
                if novo <= 0:
                    self.poe(r, "mod_assets/intro/ponto.png", x, y, z=k * 0.55, g=g, a=0.30 * giz, fino=True)
                    continue
                novo = min(1.0, novo)
                b = max(0.0, 1.0 - abs(onda - j) / 7.0) if 0 < onda < u + 8 else 0.0
                # o ponto comeca frouxo e a linha puxa ele pro lugar
                self.poe(r, "mod_assets/intro/ponto.png", x, y - 7 * z * (1 - novo), z=k * (1.0 + 0.55 * b), zx=0.35 + 0.65 * novo, zy=1.0 + 0.5 * (1 - novo), g=g, fino=True)
            # a pontinha solta do comeco, com no
            if t > 1.0 and t < 5.6:
                x, y, g = INTRO_PONTOS[0]
                h = math.radians(g)
                x, y = tela(x - 13 * math.cos(h), y - 13 * math.sin(h))
                f = _suave((t - 1.0) / 0.4)
                b = 5 * math.sin(t * 3.1) * z
                self.fio(r, (x, y), (x + 16 * z * f, y + 3 * z), (x + 8 * z * f + b, y + 26 * z * f), (x + 26 * z * f + b, y + 34 * z * f), z, a=1.0 - _suave((t - 5.0) / 0.5))
            if t < 0.45 or t > 5.2:
                return
            # --- a agulha: mergulha, sai puxando a linha, volta
            some = _suave((t - 4.5) / 0.32)
            x, y, h = self.caminho(i + _suave(q) * (0.35 + 0.65 * (1 - lento)) + 0.5)
            x, y = tela(x, y)
            alto = max(0.0, (math.sin(q * 3.1416) - 0.42 * lento) / (1.0 - 0.42 * lento)) ** (1.0 + 0.3 * lento) if n < u else 1.0
            fora = h - 1.5708
            puxa = alto * (96 * lento + 13) * z
            lado = 0.62 + 0.25 * lento * alto
            hx, hy = math.cos(h) - lado * math.cos(fora), math.sin(h) - lado * math.sin(fora)
            c = math.hypot(hx, hy)
            hx, hy = hx / c, hy / c
            # quando puxa, ela vai pra frente e pra fora
            x += puxa * (0.75 * math.cos(h) + 0.55 * math.cos(fora))
            y += puxa * (0.75 * math.sin(h) + 0.55 * math.sin(fora))
            entra = 1.0 - _suave((t - 0.45) / 0.4)
            x += 330 * entra + 620 * some
            y += -190 * entra - 330 * some
            if some > 0:
                w = _suave(some * 3)
                hx, hy = hx * (1 - w) + 0.88 * w, hy * (1 - w) - 0.47 * w
                c = math.hypot(hx, hy) or 1.0
                hx, hy = hx / c, hy / c
            zn = 0.40 * z
            zx = 0.60 + 0.40 * max(alto, entra, some)
            L = 300 * zn * zx
            ex, ey = x - hx * L * 0.86, y - hy * L * 0.86
            # a linha sai do ultimo ponto, faz barriga e estica
            j = i if q > 0.45 else i - 1
            if j >= 0:
                sx, sy, g = INTRO_PONTOS[j]
                sh = math.radians(g)
                sx, sy = tela(sx + 13 * math.cos(sh), sy + 13 * math.sin(sh))
                d = math.hypot(ex - sx, ey - sy)
                solta = (1.0 - 0.85 * alto) * (1 - some)
                b = (34 + 0.55 * d) * solta + 0.10 * d * (1 - some)
                corta = _suave((t - 4.84) / 0.12)
                if corta < 1:
                    self.fio(r, (sx, sy), (sx + b * math.cos(sh), sy + b * math.sin(sh)), (ex - hx * b * 0.45 + 0.25 * (sx - ex), ey - hy * b * 0.45 + 0.25 * (sy - ey) + 22 * z * solta), (ex, ey), z, a=1.0 - corta)
            g = math.degrees(math.atan2(hy, hx))
            m = 0.5 * L
            al = 4 * z + 20 * z * max(alto * (0.4 + 0.6 * lento), entra, some)
            a = _suave((t - 0.45) / 0.15) * (1.0 - _suave((t - 4.95) / 0.2))
            self.poe(r, "mod_assets/intro/agulha_s.png", x - hx * m + al * 0.5, y - hy * m + al, z=zn, zx=zx, g=180 + g, a=a * 0.8, fino=True)
            self.poe(r, "mod_assets/intro/agulha.png", x - hx * m, y - hy * m, z=zn, zx=zx, g=180 + g, a=a, fino=True)

        def desenha(self, r):
            t = self.t - self.COSE
            if not self.tocou:
                self.tocou = True
                renpy.music.stop(fadeout=0.3)
                renpy.sound.play("mod_assets/intro/intro_velho.ogg" if dev("somintro") == "antigo" else "mod_assets/intro/intro.ogg")
            if t >= 8.0 and not self.musica:
                self.musica = True
                renpy.music.play(config.main_menu_music, loop=True)
            if t >= self.FIM:
                self.acaba()
            # --- tamanho e tremida da logo inteira
            self.k, self.ox, self.oy = 0.90, 0.0, 0.0
            for q, v in ((2.75, 0.030), (3.65, 0.026), (4.55, 0.018), (5.4, 0.018), (6.15, 0.020), (6.8, 0.024)):
                if 0 <= t - q < 0.6:
                    self.k += v * (math.exp(-(t - q) * 13) + 0.6 * (math.exp(-(t - q - 0.21) * 13) if t - q > 0.21 else 0))
            if t >= 7.46:
                self.ox = 7 * math.exp(-(t - 7.46) * 12) * math.sin((t - 7.46) * 75)
            if t >= 8.0:
                q = t - 8.0
                self.k = 1.0 - 0.10 * math.exp(-q * 9) + 0.10 * math.exp(-q * 4.5) * math.sin(q * 16)
            if t >= 8.92:
                self.oy = 9 * math.exp(-(t - 8.92) * 14)
            self.oy += 4 * math.sin(max(0.0, t - 9.2) * 1.7) if t > 9.2 else 0
            zoom = 1.0
            if self.t < 5.2:
                n = self.quantos(self.t)
                if 0 < n < 8:
                    # cada ponto da um puxaozinho no tecido
                    self.k += 0.010 * math.sin(max(0.0, n % 1.0 - 0.5) * 6.28)
                if self.t > 4.5:
                    # a agulha estica a linha, o coracao vai junto, a linha arrebenta e ele volta
                    q = self.t - 4.5
                    e = _suave(q / 0.34) if q < 0.34 else math.exp(-(q - 0.34) * 9) * math.cos((q - 0.34) * 26)
                    self.ox += 13 * e
                    self.oy -= 9 * e
                zoom = self.camera(self.t)
            encara = _suave((t - 10.7) / 0.25) if t < 11.7 else 1.0
            # --- fundo
            self.fundo(r, "escuro")
            if t < 8.0:
                p = 0.30 + 0.10 * math.sin(t * 2.2)
                self.poe(r, "mod_assets/intro/luz.png", 640, 360, z=1.45, a=p * _suave((t - 2.4) / 1.2) * (0.0 if t > 7.55 else 1.0), fino=True)
            else:
                q = t - 8.0
                self.fundo(r, "claro", _suave(q / 0.45))
                self.poe(r, "mod_assets/intro/luz.png", 640, 366, z=1.8, a=0.8 * _suave(q / 0.3), fino=True)
                if q < 0.9:
                    self.poe(r, "mod_assets/intro/anel.png", 640, 330, z=0.3 + 2.6 * freia(q / 0.9), a=1.0 - q / 0.9, fino=True)
                if encara > 0:
                    self.ret(r, "#3a1430" + "%02x" % (int(encara * 8) * 11), 0, 0, LARG, ALT)
            # --- o coracao e o olho
            ap = _suave((t - 2.6) / 0.8)
            if t < 3.45:
                # o tecido cai na mesa e fica esperando a agulha
                q = max(0.0, min(1.0, (self.t - 0.08) / 0.34))
                self.peca(r, "liso", z=1.22 - 0.22 * q * q, a=min(1.0, q * 1.6), g=5 * (1 - q))
            ox = oy = 0.0
            if t < 8.0:
                if t >= 4.2 and t < 6.55:
                    kx, ky = self.onde_chave(t)[:2]
                    d = max(1.0, math.hypot(kx - 640, ky - 394))
                    f = min(1.0, d / 170.0) * _suave((t - 4.2) / 0.35) * (1.0 - _suave((t - 6.2) / 0.3))
                    ox, oy = 62 * f * (kx - 640) / d, 34 * f * (ky - 394) / d
                elif t < 4.2:
                    ox = 40 * math.sin(max(0.0, t - 3.85) * 9) if t > 3.85 else 0
                if t < 3.72 or 7.72 <= t:
                    e = "fechado"
                elif t < 3.86 or t < 4.6 and t > 4.52 or 7.66 <= t:
                    e = "meio"
                else:
                    e = "aberto"
                g = -self.giro(t - 6.0)
                if ap > 0:
                    self.olho(r, e, ox, oy, 1.0, g, a=ap)
            else:
                q = t - 8.0
                pisca = 9.75 <= t < 9.95
                e = "arregalado" if q < 0.30 or encara > 0.3 else (("meio" if t < 9.80 or t > 9.90 else "fechado") if pisca else "aberto")
                if 9.1 < t < 10.6:
                    # olha as letras, uma ponta e a outra
                    ox = 58 * (_suave((t - 9.1) / 0.15) - 2 * _suave((t - 9.95) / 0.12)) * -1 * (1.0 - _suave((t - 10.45) / 0.12))
                    oy = -14 * abs(ox) / 58.0
                self.olho(r, e, ox, oy, (0.7 if q < 0.3 else 1.0) - 0.42 * encara, z=1.0 - 0.10 * encara)
            # --- a costura
            if self.t < 5.7:
                self.costura(r, self.t, zoom)
            else:
                k = self.Z * self.k
                for x, y, g in INTRO_PONTOS:
                    self.poe(r, "mod_assets/intro/ponto.png", 640 + (x - 512) * k + self.ox, 366 + (y - 512) * k + self.oy, z=k, g=g, fino=True)
            # --- a chave
            fx, fy = self.furo_xy()
            if 4.2 <= t < 6.0:
                kx, ky, g, l, lx, ly = self.onde_chave(t)
                self.linha(r, lx, -10, kx - math.sin(math.radians(g)) * 194, ky - math.cos(math.radians(g)) * 194)
                self.chave(r, kx, ky, g, l)
            elif 6.0 <= t < 8.0:
                x0, y0, g0 = self.onde_chave(5.999)[:3]
                self.abre_chave(r, t - 6.0, x0, y0, g0, 0.62, fx, fy, 0.62)
            # --- as letras e o papel
            if t >= 8.0:
                for i in range(8):
                    q = (t - 8.12 - i * 0.075) / 0.42
                    if q <= 0:
                        continue
                    m = mola(min(1.0, q))
                    x, y = INTRO_MEIO["l%d" % i]
                    f = 1.0 - freia(min(1.0, q * 1.5))
                    tr = encara * 5
                    self.peca(r, "l%d" % i, z=0.2 + 0.8 * m, g=(i % 2 * 2 - 1) * 40 * f + 3 * math.sin(t * 2.1 + i) * min(1.0, q / 3), dx=(512 - x) * f + tr * math.sin(t * 61 + i * 9), dy=(500 - y) * f + tr * math.cos(t * 53 + i * 5) - 5 * math.sin(max(0.0, t - 9.3) * 2.6 + i * 0.7) * (1 if t > 9.3 else 0))
                q = (t - 8.78) / 0.14
                if q > 0:
                    q = min(1.0, q)
                    self.peca(r, "papel", z=1.7 - 0.7 * q * q, g=9 * (1 - q), a=min(1.0, q * 2), dx=encara * 4 * math.sin(t * 47))
            # --- o comeco sai do preto e o fim vai pro branco do menu
            if self.t < 0.4:
                self.ret(r, "#000000" + "%02x" % int(255 * (1 - self.t / 0.4)), 0, 0, LARG, ALT)
            if t > 11.55:
                self.ret(r, "#ffffff" + "%02x" % int(255 * _suave((t - 11.55) / 0.6)), 0, 0, LARG, ALT)

        def onde_chave(self, t):
            """Ponta da chave, angulo, comprimento, e de onde a linha pende (None quando solta)."""
            if t < 6.0:
                q = mola(min(1.0, (t - 4.2) / 0.9))
                px = 905 - 60 * _suave((t - 4.6) / 1.2)
                b = 20 * math.exp(-(t - 4.2) * 0.55) * math.sin((t - 4.2) * 4.4)
                y = -240 + 380 * q
                x = px + 70 * math.sin(math.radians(b)) * 2
                h = math.radians(b)
                return x + math.sin(h) * 200, y + math.cos(h) * 200, b, 1.0, px, 0
            x0, y0 = self.onde_chave(5.999)[:2]
            fx, fy = self.furo_xy()
            q = _suave((t - 6.0) / 0.56)
            return x0 + (fx - x0) * q, y0 + (fy - y0) * q, 0.0, 1.0, None, None

        def furo_xy(self):
            """O meio do buraco da fechadura na tela."""
            k = self.Z * self.k
            return 640 + self.ox, 366 + (558 - 512) * k + self.oy

        def acaba(self):
            if self.fecha is None:
                self.fecha = True
                renpy.timeout(0)

        def deu_erro(self):
            self.acaba()

        def event(self, ev, x, y, st):
            if self.fecha:
                return True
            # nao da pra pular: tecla e clique nao fazem nada ate acabar
            if ev.type in (_pg.KEYDOWN, _pg.KEYUP, _pg.MOUSEBUTTONDOWN, _pg.MOUSEBUTTONUP):
                raise renpy.IgnoreEvent()
            return None

screen intro_paranoia(tela):
    zorder 200
    modal True
    add tela

label intro_do_mod:
    scene black
    $ renpy.start_predict(*INTRO_PRE, **{})
    $ _tela_intro = IntroParanoia()
    call screen intro_paranoia(_tela_intro)
    $ renpy.sound.stop(fadeout=0.2)
    if not _tela_intro.musica:
        $ renpy.music.play(config.main_menu_music, loop=True)
    $ renpy.stop_predict(*INTRO_PRE)
    $ _tela_intro = None
    scene white
    return

# pela Dev, no meio do jogo
label ver_intro:
    $ _mus_antes = renpy.music.get_playing()
    call intro_do_mod
    if _mus_antes:
        $ renpy.music.play(_mus_antes, fadein=1.0)
    else:
        $ renpy.music.stop(fadeout=0.5)
    return

# =====================================================================
# O segredo do menu: a chavinha pendurada no canto abre o coracao do logo
# =====================================================================
init 3 python:
    renpy.music.register_channel("ninar", mixer="music", loop=True)
    SAYORI_MEIO = {"dentro": (512.0, 569.0), "coberta": (512.5, 841.5), "sayori_dorme": (511.5, 616.5), "moldura": (520.5, 579.5)}
    ABA_MEIO = {"abe00": (350.5, 568.5), "abd00": (674.5, 568.5), "abe01": (354.5, 573.5), "abd01": (681.5, 573.5), "abe02": (352.0, 582.5), "abd02": (689.0, 582.0), "abe03": (343.0, 587.5), "abd03": (697.0, 587.5), "abe04": (331.5, 591.5), "abd04": (708.5, 591.5), "abe05": (317.0, 595.5), "abd05": (723.5, 595.0), "abe06": (299.5, 598.0), "abd06": (741.0, 598.0), "abe07": (280.0, 600.0), "abd07": (761.0, 600.0), "abe08": (258.5, 600.5), "abd08": (781.5, 600.0), "abe09": (236.5, 599.0), "abd09": (804.0, 598.5), "abe10": (215.0, 601.0), "abd10": (825.0, 600.0), "abe11": (198.0, 607.0), "abd11": (842.5, 607.0), "abe12": (171.0, 610.0), "abd12": (869.5, 610.0), "abe13": (150.5, 609.5), "abd13": (890.0, 609.0), "abe14": (132.0, 609.0), "abd14": (909.0, 609.0), "abe15": (114.5, 609.0), "abd15": (926.0, 608.5), "abe16": (99.0, 608.0), "abd16": (942.0, 608.0), "abe17": (85.0, 607.5), "abd17": (955.5, 607.5), "abe18": (72.5, 606.5), "abd18": (968.0, 606.5), "abe19": (61.5, 605.5), "abd19": (979.0, 605.5), "abe20": (52.5, 604.5), "abd20": (988.5, 604.0), "abe21": (44.5, 603.0), "abd21": (996.5, 602.5), "abe22": (36.5, 601.5), "abd22": (1004.0, 601.0), "abe23": (29.0, 598.5), "abd23": (1012.0, 598.5), "abe24": (23.0, 596.0), "abd24": (1017.5, 596.0), "abe25": (20.0, 593.5), "abd25": (1020.5, 593.0)}
    ABAS = 26
    INTRO_MEIO.update(SAYORI_MEIO)
    INTRO_MEIO.update(ABA_MEIO)
    ABRE_PRE = ["mod_assets/intro/%s.png" % _ipx for _ipx in sorted(ABA_MEIO) + ["dentro", "coberta", "sayori_dorme", "moldura"]] + INTRO_PRE[-len(CH_MEIO):]
    SONHOS = [(u"...five more minutes...", u"...só mais cinco minutinhos..."), (u"...no... that's MY cookie...", u"...não... esse biscoito é MEU..."), (u"mmh... wait for me...", u"mmh... me espera..."),
              (u"...the bread is flying...", u"...o pão tá voando..."), (u"zzz... hi... zzz", u"zzz... oi... zzz")]

    class MenuChave(IntroParanoia):
        """Um objeto so, com o logo pequeno, a chave e o coracao aberto."""
        CASA = (1236, 92)       # onde a ponta da chavinha descansa
        LOGO = (165, 160)
        ZL = 0.27

        def __init__(self, **kw):
            super(MenuChave, self).__init__(**kw)
            self.fase = "quieta"
            self.pega = None
            self.px, self.py = self.CASA
            self.vx = 0.0
            self.q = 0.0
            self.sonho = None
            self.sonho_t = 0.0
            self.nsonho = 0
            self.nina = False

        def zera_menu(self):
            self.fase, self.pega, self.q, self.sonho, self.sonho_t = "quieta", None, 0.0, None, 0.0
            self.px, self.py = self.CASA
            if self.nina:
                self.ninar(False)

        def vai(self, f):
            self.fase, self.q = f, 0.0

        def ninar(self, liga):
            """A musica do menu abaixa e a caixinha de musica toca enquanto o coracao ta aberto."""
            self.nina = liga
            if liga:
                renpy.music.set_volume(0.0, delay=0.8, channel="music")
                renpy.music.play("mod_assets/intro/ninar.ogg", channel="ninar", loop=True, fadein=1.2)
            else:
                renpy.music.stop(channel="ninar", fadeout=0.7)
                renpy.music.set_volume(1.0, delay=1.2, channel="music")

        def tempo(self, q):
            """O relogio da chave, no passo do som do menu."""
            return q * 1.24 if q < 0.5 else 0.62 + (q - 0.5) * 0.8936

        def aba(self, q):
            """Em que quadro as abas estao: abrem, passam um pouco e assentam."""
            d = ABAS - 4
            if self.fase == "abrindo":
                return d * _suave((q - 0.10) / 0.85) + 3 * math.sin(3.1416 * max(0.0, min(1.0, (q - 0.70) / 0.50)))
            if self.fase == "fechando":
                return d * (1.0 - _suave(q / 0.5))
            return d

        def ligada(self):
            return persistent.chave_menu is not False and persistent.logo_paranoia is True and not persistent.ghost_menu

        def desenha(self, r):
            if self._st < 0.05:
                self.zera_menu()
            if not self.ligada() or self._st < 2.6:
                return
            self.LOGO, self.ZL = ((165, 160), 0.27) if menu_bonito() else ((215, 160), 0.29)
            self.q += self.dt
            q = self.q
            if self.fase == "quieta":
                if self.pega is None:
                    # volta pro canto com uma molinha
                    x, y = self.CASA
                    self.px += (x - self.px) * min(1.0, self.dt * 9)
                    self.py += (y - self.py) * min(1.0, self.dt * 9)
                b = 7 * math.sin(self.t * 1.7) if self.pega is None else max(-28.0, min(28.0, self.vx * 0.05))
                self.vx *= max(0.0, 1.0 - self.dt * 7)
                perto = math.hypot(self.px - self.LOGO[0], self.py - self.LOGO[1]) < 130
                em = self.pega is not None or math.hypot(self.mx - self.CASA[0], self.my - self.CASA[1] + 34) < 46
                z = 0.30 if not em else 0.36
                h = math.radians(b)
                if self.pega is None:
                    self.linha(r, self.CASA[0], -10, self.px - math.sin(h) * 312 * z, self.py - math.cos(h) * 312 * z)
                if perto and self.pega is not None:
                    self.poe(r, "mod_assets/intro/luz.png", self.LOGO[0], self.LOGO[1], z=0.55 + 0.04 * math.sin(self.t * 7), a=0.75, fino=True)
                self.chave(r, self.px, self.py, b, 1.0, z, a=1.0 if em else 0.85)
                return
            # --- daqui pra baixo o coracao ta grande no meio da tela
            abre = {"encaixa": 0.0, "abrindo": _suave((q - 0.15) / 1.0), "aberta": 1.0, "fechando": 1.0 - _suave(q / 0.5)}[self.fase]
            if self.fase == "encaixa":
                g = _suave((q - 0.30) / 0.65)
            elif self.fase == "fechando":
                g = 1.0 - _suave((q - 0.55) / 0.55)
            else:
                g = 1.0
            self.k = (self.ZL + (0.66 - self.ZL) * g) / 0.66
            self.ox, self.oy = (self.LOGO[0] - 640) * (1 - g), (self.LOGO[1] - 366) * (1 - g)
            self.fundo(r, "escuro", 0.95 * g)
            if g > 0.1:
                self.poe(r, "mod_assets/intro/luz.png", 640 + self.ox, 366 + self.oy, z=1.7 * g, a=0.35 + 0.35 * abre, fino=True)
            if abre > 0:
                ar = math.sin(self.t * 1.9)
                self.peca(r, "dentro")
                self.peca(r, "sayori_dorme", dy=-3 - 3 * ar, g=0.8 * math.sin(self.t * 0.95))
                self.peca(r, "coberta", dy=-4 * (1 + ar))
                self.peca(r, "moldura")
                # as abas do tecido dobram pra fora e ficam abertas
                n = max(0, min(ABAS - 1, int(self.aba(q) + 0.5)))
                self.peca(r, "abe%02d" % n)
                self.peca(r, "abd%02d" % n)
            else:
                e = "fechado" if self.fase != "encaixa" or q > 1.70 else ("meio" if q > 1.64 else "aberto")
                self.olho(r, e, g=-self.giro(self.tempo(q)) if self.fase == "encaixa" else 0.0)
                k = self.Z * self.k
                for x, y, h in INTRO_PONTOS:
                    self.poe(r, "mod_assets/intro/ponto.png", 640 + (x - 512) * k + self.ox, 366 + (y - 512) * k + self.oy, z=k, g=h, fino=True)
            for i in range(8):
                self.peca(r, "l%d" % i, dy=-4 * math.sin(self.t * 2 + i * 0.7) * g)
            # o papel descola e cai quando abre, pra nao tapar o rosto dela
            self.peca(r, "papel", dy=190 * abre * abre, g=-14 * abre, a=1.0 - _suave((abre - 0.35) / 0.6))
            if self.fase == "encaixa":
                fx, fy = self.furo_xy()
                self.abre_chave(r, self.tempo(q), self.x0, self.y0, 0.0, 0.36, fx, fy, 0.62)
                if q > 2.0:
                    renpy.sound.play("mod_assets/intro/abre.ogg")
                    self.ninar(True)
                    self.vai("abrindo")
            elif self.fase == "abrindo" and q > 1.2:
                persistent.achou_sayori = True
                self.vai("aberta")
            elif self.fase == "fechando" and q > 1.1:
                self.zera_menu()
            if self.fase == "aberta":
                # os z subindo
                for i in range(3):
                    k = (self.t * 0.32 + i / 3.0) % 1.0
                    self.esc(r, u"z", 742 + 70 * k + 10 * math.sin(k * 7), 372 - 130 * k, int(22 + 22 * k), "#ffe9f3", 0.5, 0.5, F_TIT, a=min(1.0, k * 5) * (1.0 - k))
                if self.sonho and self.sonho_t > 0:
                    self.sonho_t -= self.dt
                    s = T(*self.sonho)
                    w = self.mede(s, 23, F_TIT)[0] + 66
                    self.quadro(r, "fala", 640 - w / 2.0, 566, w, 74, 17, 24)
                    self.esc(r, s, 637, 597, 23, TINTA, 0.5, 0.5, F_TIT)
                self.esc(r, T(u"shh... click outside to close", u"shh... clica fora pra fechar"), 640, 696, 17, "#ffd7e6", 0.5, 0.5, F_TIT, a=min(1.0, q))

        def deu_erro(self):
            self.zera_menu()

        def event(self, ev, x, y, st):
            if not self.ligada() or st < 2.6:
                return None
            if ev.type in (_pg.MOUSEMOTION, _pg.MOUSEBUTTONDOWN, _pg.MOUSEBUTTONUP):
                dx = x - self.mx
                self.mx, self.my = x, y
                if self.fase == "quieta" and self.pega is not None and ev.type == _pg.MOUSEMOTION:
                    self.px, self.py = x + self.pega[0], y + self.pega[1]
                    self.vx = self.vx * 0.7 + dx * 12
                    raise renpy.IgnoreEvent()
            if self.fase == "quieta":
                if ev.type == _pg.MOUSEBUTTONDOWN and ev.button == 1 and abs(x - self.CASA[0]) < 34 and -10 < y < self.CASA[1] + 18:
                    self.pega = (self.px - x, self.py - y)
                    renpy.start_predict(*ABRE_PRE)
                    renpy.sound.play("mod_assets/intro/tilinta.ogg")
                    raise renpy.IgnoreEvent()
                if ev.type == _pg.MOUSEBUTTONUP and ev.button == 1 and self.pega is not None:
                    self.pega = None
                    if math.hypot(self.px - self.LOGO[0], self.py - self.LOGO[1]) < 130 or math.hypot(x - self.LOGO[0], y - self.LOGO[1]) < 120:
                        self.x0, self.y0 = self.px, self.py
                        self.vai("encaixa")
                        renpy.sound.play("mod_assets/intro/chave.ogg")
                    raise renpy.IgnoreEvent()
                return None
            if ev.type == _pg.MOUSEBUTTONDOWN and ev.button == 1 and self.fase == "aberta" or ev.type == _pg.KEYDOWN and ev.key == _pg.K_ESCAPE and self.fase == "aberta":
                if ev.type == _pg.MOUSEBUTTONDOWN and math.hypot(x - 640, y - 450) < 150:
                    self.sonho = SONHOS[self.nsonho % len(SONHOS)]
                    self.nsonho += 1
                    self.sonho_t = 2.6
                    renpy.sound.play("mod_assets/intro/coberta_som.ogg")
                elif ev.type == _pg.KEYDOWN or math.hypot((x - 640) / 1.1, y - 380) > 270:
                    renpy.sound.play("mod_assets/intro/fecha.ogg")
                    self.ninar(False)
                    self.vai("fechando")
            if ev.type in (_pg.KEYDOWN, _pg.KEYUP, _pg.MOUSEBUTTONDOWN, _pg.MOUSEBUTTONUP, _pg.MOUSEMOTION):
                raise renpy.IgnoreEvent()
            return None

    _menu_chave = MenuChave()

default persistent.chave_menu = True
default persistent.achou_sayori = False
