# pc_efeitos.rpy
# Efeitos fora do jogo (papel de parede), só com permissão do jogador.
# - O jogador escolhe na primeira vez que começa o mod.
# - O papel de parede original é guardado e volta sozinho na próxima vez
#   que o mod for aberto. Também dá para desfazer pelo label restaurar_pc.
# - Só funciona no Windows; em outros sistemas não faz nada.

default persistent.permite_pc = None
default persistent.wallpaper_original = None

init python:
    import os

    def _spi_disponivel():
        if not renpy.windows:
            return False
        try:
            import ctypes
            return hasattr(ctypes, "windll")
        except Exception:
            return False

    def pegar_wallpaper():
        try:
            import ctypes
            buf = ctypes.create_unicode_buffer(512)
            # SPI_GETDESKWALLPAPER = 0x0073
            ctypes.windll.user32.SystemParametersInfoW(0x0073, 512, buf, 0)
            return buf.value
        except Exception:
            return None

    def definir_wallpaper(caminho):
        try:
            import ctypes
            try:
                caminho = unicode(caminho)
            except NameError:
                pass
            # SPI_SETDESKWALLPAPER = 20; SPIF_UPDATEINIFILE | SPIF_SENDCHANGE = 3
            return bool(ctypes.windll.user32.SystemParametersInfoW(20, 0, caminho, 3))
        except Exception:
            return False

    def trocar_wallpaper_pela_tela():
        """Troca o papel de parede pelo hxppy thxughts.png (ou por um print da tela)."""
        if not persistent.permite_pc or not _spi_disponivel():
            return
        try:
            # Usa o "hxppy thxughts.png" que o próprio DDLC deixa na pasta do jogo.
            # Se ele não existir, usa um print da tela naquele momento.
            destino = os.path.join(config.basedir, "hxppy thxughts.png")
            if not os.path.exists(destino):
                destino = os.path.join(config.savedir, "lembranca.png")
                renpy.screenshot(destino)
            if persistent.wallpaper_original is None:
                persistent.wallpaper_original = pegar_wallpaper() or ""
                renpy.save_persistent()
            definir_wallpaper(destino)
        except Exception:
            pass

    def restaurar_wallpaper():
        if persistent.wallpaper_original is None or not _spi_disponivel():
            return
        try:
            if _e_nosso(pegar_wallpaper()):
                definir_wallpaper(persistent.wallpaper_original)
        except Exception:
            pass
        persistent.wallpaper_original = None
        renpy.save_persistent()

# Toda vez que o mod abre, devolve o papel de parede original, se tiver um guardado.
init 999 python:
    restaurar_wallpaper()


# Aviso e escolha do jogador, antes da história começar.
label perguntar_pc:
    if persistent.permite_pc is not None:
        return
    if not _spi_disponivel():
        $ persistent.permite_pc = False
        return

    $ quick_menu = False
    scene black
    "{b}Warning{/b}"
    "This mod can also make changes to your computer: it can swap your wallpaper for an image from one of these scenes, and create and open a text file with your username in it."
    "Your original wallpaper is saved, and it comes back by itself the next time you open the mod."
    "If you don't want this, choose not to allow it. The story stays the same."
    menu:
        "Do you allow changes to your computer?"
        "Allow":
            $ persistent.permite_pc = True
        "Don't allow":
            $ persistent.permite_pc = False
    $ renpy.save_persistent()
    $ quick_menu = True
    return


# --- Janela "fugindo" pela tela (estilo pop-up) ---------------------------------
# Tira o jogo da tela cheia por alguns segundos e faz a janela pular pela tela.
# Fica tudo dentro da janela do jogo; no fim, volta como estava.

init python:
    def _janela_hwnd():
        try:
            import ctypes
            return ctypes.windll.user32.GetForegroundWindow()
        except Exception:
            return None

    def janela_fugindo(duracao=2.0, passo=0.07):
        if not _spi_disponivel():
            return
        import ctypes, random
        user32 = ctypes.windll.user32

        estava_tela_cheia = _preferences.fullscreen
        if estava_tela_cheia:
            _preferences.fullscreen = False
            renpy.pause(0.35, hard=True)

        hwnd = _janela_hwnd()
        if not hwnd:
            _preferences.fullscreen = estava_tela_cheia
            return

        class RECT(ctypes.Structure):
            _fields_ = [("left", ctypes.c_long), ("top", ctypes.c_long),
                        ("right", ctypes.c_long), ("bottom", ctypes.c_long)]

        r = RECT()
        user32.GetWindowRect(hwnd, ctypes.byref(r))
        larg = r.right - r.left
        alt = r.bottom - r.top
        tela_l = user32.GetSystemMetrics(0)
        tela_a = user32.GetSystemMetrics(1)
        max_x = max(0, tela_l - larg)
        max_y = max(0, tela_a - alt)

        # SWP_NOSIZE | SWP_NOZORDER | SWP_NOACTIVATE
        flags = 0x0001 | 0x0004 | 0x0010
        tempo = 0.0
        try:
            while tempo < duracao:
                if random.random() < 0.6:
                    # salto grande para outro canto da tela
                    x = random.randint(0, max_x)
                    y = random.randint(0, max_y)
                else:
                    # tremida perto de onde está
                    x = min(max_x, max(0, r.left + random.randint(-60, 60)))
                    y = min(max_y, max(0, r.top + random.randint(-40, 40)))
                user32.SetWindowPos(hwnd, 0, x, y, 0, 0, flags)
                renpy.pause(passo, hard=True)
                tempo += passo
        finally:
            user32.SetWindowPos(hwnd, 0, r.left, r.top, 0, 0, flags)
            if estava_tela_cheia:
                _preferences.fullscreen = True
                renpy.pause(0.3, hard=True)


# --- Janela fugindo contínua (enquanto a cena roda) ------------------------------
# fuga_comecar() tira da tela cheia; a transform fuga_tick fica mexendo a janela
# a cada 0.07s enquanto estiver na tela; fuga_parar() devolve e põe em tela cheia.

init python:
    _fuga = {"hwnd": None, "rect": None, "max": (0, 0), "jogo": None}

    def _tela_pc():
        import ctypes
        u = ctypes.windll.user32
        return u.GetSystemMetrics(0), u.GetSystemMetrics(1)

    def _ret_janela(hwnd):
        import ctypes
        class RECT(ctypes.Structure):
            _fields_ = [("left", ctypes.c_long), ("top", ctypes.c_long),
                        ("right", ctypes.c_long), ("bottom", ctypes.c_long)]
        r = RECT()
        ctypes.windll.user32.GetWindowRect(hwnd, ctypes.byref(r))
        return r.left, r.top, r.right - r.left, r.bottom - r.top

    def fuga_preparar():
        """Nao mexe mais na tela no comeco da cena: quem ta em tela cheia continua em tela cheia de verdade."""
        _fuga["jogo"] = _fuga["hwnd"] = _fuga["antes"] = None

    def fuga_comecar():
        """So agora sai da tela cheia (se tava nela) e encolhe a janela."""
        if not _spi_disponivel():
            return
        try:
            import ctypes
            u = ctypes.windll.user32
            _fuga["cheia"] = bool(_preferences.fullscreen)
            if _preferences.fullscreen:
                _preferences.fullscreen = False
                renpy.pause(0.35, hard=True)
            hwnd = u.GetForegroundWindow()
            # so mexe se a janela da frente for mesmo a do jogo
            dono = ctypes.c_ulong(0)
            u.GetWindowThreadProcessId(hwnd, ctypes.byref(dono))
            if not hwnd or dono.value != ctypes.windll.kernel32.GetCurrentProcessId():
                _fuga["jogo"] = None
                return
            _fuga["jogo"] = hwnd
            _fuga["antes"] = _ret_janela(hwnd)
            tl, ta = _tela_pc()
            # Janela grande: 75% da largura da tela, em 16:9.
            nl = int(tl * 0.75)
            na = int(nl * 9 / 16)
            if na > ta * 0.85:
                na = int(ta * 0.85)
                nl = int(na * 16 / 9)
            nx, ny = (tl - nl) // 2, (ta - na) // 2
            u.SetWindowPos(hwnd, 0, nx, ny, nl, na, 0x0004 | 0x0010)
            _fuga["rect"] = (nx, ny)
            _fuga["max"] = (max(0, tl - nl), max(0, ta - na))
            _fuga["hwnd"] = hwnd
        except Exception:
            _log_erro_mod("fuga_comecar falhou")

    def jogo_na_frente():
        hwnd = _fuga["jogo"]
        if not hwnd:
            return
        try:
            import ctypes
            u = ctypes.windll.user32
            eu = ctypes.windll.kernel32.GetCurrentThreadId()
            outro = u.GetWindowThreadProcessId(u.GetForegroundWindow(), None)
            if outro and outro != eu:
                u.AttachThreadInput(outro, eu, True)
            u.BringWindowToTop(hwnd)
            u.SetForegroundWindow(hwnd)
            if outro and outro != eu:
                u.AttachThreadInput(outro, eu, False)
        except Exception:
            _log_erro_mod("jogo_na_frente falhou")

    # --- Esperar por um ponto da musica, e nao por um tempo solto ---
    _musica = {"t0": 0.0}

    def musica_marca():
        import time
        _musica["t0"] = time.time()

    def ate_musica(alvo):
        """Espera a musica chegar em `alvo` segundos. O que atrasar antes disso e descontado."""
        import time
        for _ in range(200):
            p = None
            try:
                p = renpy.music.get_pos(channel="music")
            except Exception:
                pass
            relogio = time.time() - _musica["t0"]
            # sem posicao, ou com uma posicao absurda, vale o relogio
            if p is None or abs(p - relogio) > 3.0:
                p = relogio
            falta = alvo - p
            if falta <= 0.015:
                return
            renpy.pause(falta if falta < 0.12 else falta - 0.06, hard=True)

    def _fuga_tick(trans, st, at):
        hwnd = _fuga["hwnd"]
        if hwnd:
            try:
                import ctypes, random
                mx, my = _fuga["max"]
                ox, oy = _fuga["rect"]
                if random.random() < 0.6:
                    x, y = random.randint(0, mx), random.randint(0, my)
                else:
                    x = min(mx, max(0, ox + random.randint(-60, 60)))
                    y = min(my, max(0, oy + random.randint(-40, 40)))
                ctypes.windll.user32.SetWindowPos(hwnd, 0, x, y, 0, 0, 0x0001 | 0x0004 | 0x0010)
            except Exception:
                pass
        return 0.07

    def fuga_parar():
        """No escuro: devolve a janela pro lugar e volta pro modo em que o jogador tava."""
        hwnd, _fuga["hwnd"] = _fuga["jogo"], None
        if hwnd and _fuga.get("antes"):
            try:
                import ctypes
                x, y, w, h = _fuga["antes"]
                ctypes.windll.user32.SetWindowPos(hwnd, 0, x, y, w, h, 0x0004 | 0x0010)
            except Exception:
                _log_erro_mod("fuga_parar falhou")
            jogo_na_frente()
        _fuga["jogo"] = _fuga["antes"] = None
        if _fuga.get("cheia") and not _preferences.fullscreen:
            _preferences.fullscreen = True
            renpy.pause(0.3, hard=True)
        _fuga["cheia"] = False

transform fuga_tick:
    function _fuga_tick


# --- Arquivo de texto com o nome do jogador (só com permissão) --------------------

init python:
    def nome_usuario_pc():
        for k in ("USERNAME", "USER", "LOGNAME"):
            v = os.environ.get(k)
            if v:
                try:
                    return v.decode("mbcs") if isinstance(v, bytes) else v
                except Exception:
                    return v
        return "você"

    def _log_erro_mod(msg):
        try:
            import traceback
            with open(os.path.join(config.basedir, "erro_mod.txt"), "a") as f:
                f.write(msg + "\n" + traceback.format_exc() + "\n")
        except Exception:
            pass

    def criar_txt_porque():
        if not persistent.permite_pc or not renpy.windows:
            return
        nome = nome_usuario_pc()
        # A crise de pânico dele, sem vírgula, só as palavras se repetindo e crescendo.
        frases = [T(u"stop", u"para"), T(u"why", u"porque"), T(u"it hurts", u"isso dói"), T(u"i can't breathe", u"eu não consigo respirar"), T(u"help", u"socorro")]
        linhas = [nome, u""]
        k = 0
        for i in range(1, 46):
            partes = []
            for _ in range(i):
                partes.append(frases[k % len(frases)])
                k += 1
            linha = u" ".join(partes)
            if i > 34:
                linha = linha.upper()
            linhas.append(linha)
        linhas.append(u"")
        linhas.append(u"S O C O R R O")
        dados = b"\xef\xbb\xbf" + u"\r\n".join(linhas).encode("utf-8")

        caminho = None
        for pasta in (config.basedir, config.savedir):
            try:
                c = os.path.join(pasta, nome + u".txt")
                f = open(c, "wb")
                f.write(dados)
                f.close()
                caminho = c
                break
            except Exception:
                _log_erro_mod("falha ao escrever txt em %r" % pasta)
        if not caminho:
            return
        try:
            os.startfile(caminho)
        except Exception:
            _log_erro_mod("startfile falhou")
            try:
                import subprocess
                subprocess.Popen(["notepad.exe", caminho])
            except Exception:
                _log_erro_mod("notepad falhou")


# --- Minimizar a janela do jogo -------------------------------------------------
init python:
    def minimizar_janela():
        if not _spi_disponivel():
            return
        try:
            import ctypes
            hwnd = ctypes.windll.user32.GetForegroundWindow()
            if hwnd:
                ctypes.windll.user32.ShowWindow(hwnd, 6)  # SW_MINIMIZE
        except Exception:
            _log_erro_mod("minimizar falhou")


# --- Aviso de conteúdo e apoio (antes de tudo) -------------------------------

screen aviso_conteudo():
    add Solid("#000")
    vbox:
        xalign 0.5 ypos 46 xmaximum 1000 spacing 22
        text T(u"CONTENT WARNING", u"AVISO DE CONTEÚDO") size 58 kerning 2 color "#e5202b" xalign 0.5 font "mod_assets/p/c30_aviso.ttf"
        text T(u"This mod contains scenes of suicide, death, a knife threat, intent to self-harm, grief and psychological distress, shown in a realistic and intense way. It also has strong visual and sound effects, such as flashing lights and loud noises.", u"Este mod contém cenas de suicídio, morte, ameaça com faca, intenção de se ferir, luto e sofrimento psicológico, mostradas de forma realista e intensa. Ele também tem efeitos visuais e sonoros fortes, como luzes piscando e sons altos."):
            size 24 color "#ddd" text_align 0.5 xalign 0.5
        text T(u"All characters in this story are at least 18 years old.", u"Todos os personagens desta história têm 18 anos ou mais."):
            size 24 color "#ddd" text_align 0.5 xalign 0.5
        text T(u"If you're going through a hard time, or have ever thought about ending your life, you are not alone.", u"Se você está passando por um momento difícil ou já pensou em tirar a própria vida, você não está sozinho."):
            size 24 color "#fff" text_align 0.5 xalign 0.5
        text T(u"Find a free helpline in your country at {b}findahelpline.com{/b}\nUS: call or text {b}988{/b}   Brazil: call {b}188{/b} (CVV)", u"No Brasil, o CVV (Centro de Valorização da Vida) atende de graça, 24 horas, de forma sigilosa:\nligue {b}188{/b} ou converse pelo chat em {b}cvv.org.br{/b}"):
            size 26 color "#ffdbe5" text_align 0.5 xalign 0.5
        text T(u"In an emergency, call your local emergency number.", u"Fora do Brasil, procure o serviço de apoio emocional do seu país. Em caso de emergência, ligue para o serviço de emergência local."):
            size 20 color "#aaa" text_align 0.5 xalign 0.5
    text T(u"click to continue", u"clique para continuar") size 18 color "#666" xalign 0.5 ypos 680

label aviso_conteudo:
    $ quick_menu = False
    scene black
    show screen aviso_conteudo
    with Dissolve(1.0)
    $ renpy.pause(2.0, hard=True)
    $ renpy.pause()
    hide screen aviso_conteudo
    with Dissolve(0.5)
    menu:
        "I understand that this mod has heavy content. Do you want to continue?"
        "Continue":
            pass
        "Back to the menu":
            $ renpy.full_restart()
    menu:
        "Are you sure? Later on, some scenes show suicide directly. If you're not doing well right now, it's okay to stop here."
        "Yes, I want to continue":
            pass
        "No, I want to stop":
            $ renpy.full_restart()
    $ quick_menu = True     # senao os botoes de baixo ficavam sumidos nos dias 1 e 2
    return
