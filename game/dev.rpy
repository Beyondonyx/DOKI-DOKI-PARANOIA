# dev.rpy
# A aba Dev do celular. So aparece com mod_teste True (ato1.rpy): no lancamento, troca pra False e ela some com tudo que ligou.

default dev_pula = 0            # o dia pra onde ele ta pulando
default dev_fundo = 0           # quantas chamadas tinha antes da historia comecar

init 2 python:
    DEV_PAGS = [(u"Games", u"Jogos"), (u"Chances", u"Chances"), (u"Girls", u"Meninas"), (u"Phone", u"Celular"), (u"Story", u"História")]
    _dev_pag = [0]
    _dev_msg = [u"", 0.0]
    DEV_OPCOES = ("porta", "chance", "nivel", "resposta", "vacuo", "perto", "volta", "piano", "cha", "natsuki", "sayori", "situ", "abre", "somintro")
    DEV_SUSTOS = [("tarja", u"Eye bar", u"Tarja"), ("cor", u"Gray", u"Sem cor"), ("some", u"Vanish", u"Some"), ("vazia", u"No face", u"Sem rosto"), ("fatia", u"Sliced", u"Fatiada"),
                  ("assina", u"Her own", u"O dela"), ("sombra", u"Shadow", u"Sombra"), ("todas", u"All girls", u"Todas"), ("palavra", u"Words", u"Palavra"), ("sala", u"Empty room", u"Sala vazia")]

    def _dev_diz(en, pt):
        _dev_msg[0], _dev_msg[1] = T(en, pt), 2.6
        renpy.sound.play(SOM + "clica.ogg")

    def _dev_liga(k, v):
        def f():
            setattr(persistent, "dev_" + k, v)
            _dev_diz(u"Saved.", u"Salvo.")
        return f

    def _dev_faz(fn, en, pt):
        def f():
            fn()
            _dev_diz(en, pt)
        return f

    # --- jogos ---
    def _dev_libera():
        for nm in MINI_POR_NOME:
            store.jogos_vistos.setdefault(nm, 0)

    def _dev_tranca():
        store.jogos_vistos = {}

    def _dev_repara():
        store.reparou = [q[0] for q in REPAROS]

    def _dev_repara_mau():
        _dev_repara()
        store.lado_visto = [q[0] for q in REPAROS]

    def _dev_esquece():
        store.reparou = []
        store.lado_visto = []

    def _dev_joga(nm, como):
        def f():
            _dev_mini[0] = como
            renpy.call_in_new_context("jogar_treino", nm)
        return f

    # --- meninas ---
    def _dev_muda(onde, g, v):
        def f():
            d = getattr(store, onde)
            d[g] = lim(d[g] + v)
            renpy.sound.play(SOM + "clica.ogg")
        return f

    # (amor, sanidade, armadilha)
    DEV_HUMOR = [((u"Normal", u"Normal"), (35, 60, 10)), ((u"In love", u"Amor"), (75, 75, 10)), ((u"Jealous", u"Ciúme"), (75, 42, 40)), ((u"Bad day", u"Mal"), (35, 36, 40)), ((u"Crisis", u"Crise"), (35, 12, 80)), ((u"Cold", u"Fria"), (5, 60, 10))]

    def _dev_humor(q):
        def f():
            for g in MENINAS:
                store.rom[g], store.san[g], store.arm[g] = q
        return f

    # --- celular ---
    def _dev_tempo():
        """Como se ele tivesse ficado longe um tempo: chega tudo que tava atrasado."""
        for d in store.depois.values():
            d[1] = -999
        for g in store.do_lado:
            store.saiu[g] = [0, 0]
        vida_do_celular()

    def _dev_chama():
        store.chamou = {}
        store.pendente = {}
        vida_do_celular(True)

    def _dev_assuntos():
        store.papos_vistos = []
        store.papos_dia = {}

    def _dev_conversas():
        _tela_cel.despeja_todos()
        for g in list(store.conversas):
            store.conversas[g] = []
            store.lidas[g] = 0
        for k in ("pendente", "chamou", "depois", "visto", "do_lado", "ja_do_lado", "ignorada"):
            setattr(store, k, {})

    # --- historia ---
    def _dev_susto(ef):
        def f():
            if not _sustos.elas():
                _dev_diz(u"There has to be a girl on screen.", u"Precisa ter uma menina na tela.")
                return
            _tela_cel.fecha()
            _sustos.ef = None
            _sustos.pend, _sustos.espera = ef, 0.9
            if not renpy.get_screen("sustos"):
                renpy.show_screen("sustos")
            renpy.redraw(_sustos, 0)
        return f

    def _dev_dia(n):
        def f():
            _tela_cel.fecha()
            store.dev_pula = n
            renpy.jump("dev_vai")
        return f

    def _dev_limpa_pc():
        limpa_arquivos()
        volta_wallpaper()

    def _dev_perm():
        persistent.permite_pc = persistent.permite_arquivos = persistent.permite_janelas = None

    def _dev_zera():
        for k in DEV_OPCOES:
            setattr(persistent, "dev_" + k, None)

    # =====================================================================
    # O desenho
    # =====================================================================
    def _dev_bt(self, r, chave, x, y, w, s, f, liga=False, h=40, tam=18):
        em = self.zona("dev" + chave, x, y, w, h, f)
        self.ret(r, TINTA, x + 3, y + 3, w, h)
        self.ret(r, TINTA, x, y, w, h)
        self.ret(r, ROSA if liga else (ROSINHA if em else "#ffffff"), x + 2, y + 2, w - 4, h - 4)
        self.esc(r, s, x + w / 2.0, y + h / 2.0 - 1, tam, "#ffffff" if liga else TINTA, 0.5, 0.5, F_TIT)

    def _dev_linha(self, r, y, en, pt, k, ops, w=112):
        """Uma opcao: o nome em cima e os botoes embaixo."""
        self.esc(r, T(en, pt), 492, y, 18, TINTA, fonte=F_TIT)
        for i, (v, a, b) in enumerate(ops):
            _dev_bt(self, r, k + u"%d" % i, 492 + i * (w + 10), y + 28, w, T(a, b), _dev_liga(k, v), dev(k) == v)

    def _dev_fila(self, r, y, l, w, pre):
        for i, (s, f) in enumerate(l):
            _dev_bt(self, r, pre + u"%d" % i, 492 + i * (w + 10), y, w, s, f)

    def _dev_jogos(self, r):
        _dev_fila(self, r, 172, [(T(u"Unlock all", u"Liberar todos"), _dev_faz(_dev_libera, u"All minigames unlocked.", u"Todos os minijogos liberados.")), (T(u"Lock all", u"Trancar todos"), _dev_faz(_dev_tranca, u"All minigames locked.", u"Todos os minijogos trancados."))], 171, "a")
        _dev_fila(self, r, 222, [(T(u"Little things: all", u"Reparei: tudo"), _dev_faz(_dev_repara, u"All 8 secrets found.", u"Os 8 segredos achados.")), (T(u"All, dark notes", u"Tudo, notas ruins"), _dev_faz(_dev_repara_mau, u"All 8, with the dark notes.", u"Os 8, com as notas ruins.")), (T(u"Reset secrets", u"Zerar segredos"), _dev_faz(_dev_esquece, u"Secrets reset.", u"Segredos zerados."))], 230, "b")
        i = 0
        for g in MENINAS:
            for j in range(2):
                nm = MINIJOGOS[g][j][0]
                y = 280 + i * 49
                self.poe(r, "rosto_" + g, 512, y + 18, z=0.48)
                self.esc(r, T(*_TIT[nm]), 542, y + 18, 19, TINTA, 0.0, 0.5, F_TIT)
                for q, (c, a, b) in enumerate((("", u"Play", u"Jogar"), ("segredo", u"Secret", u"Segredo"), ("escuro", u"Dark side", u"Lado escuro"))):
                    _dev_bt(self, r, nm + c, 812 + q * 133, y, 125, T(a, b), _dev_joga(nm, c))
                i += 1

    def _dev_chances(self, r):
        _dev_linha(self, r, 172, u"Strange changes (secrets, scares, glitches, backgrounds)", u"Alterações estranhas (segredos, sustos, bugs, fundos)", "chance", [(None, u"Normal", u"Normal"), ("sempre", u"100%", u"100%"), ("nunca", u"Never", u"Nunca")], 150)
        _dev_linha(self, r, 262, u"How strange the game is", u"Quão estranho o jogo tá", "nivel", [(None, u"By day", u"Pelo dia")] + [(n, u"%d" % n, u"%d" % n) for n in range(6)], 92)
        self.esc(r, (T(u"Right now: level %d", u"Agora: nível %d")) % nivel_estranho(), 492, 344, 16, CINZA)
        self.esc(r, T(u"Scares in the game settings", u"Sustos nas opções do jogo"), 492, 380, 18, TINTA, fonte=F_TIT)
        for i, (v, a, b) in enumerate(((True, u"On", u"Ligados"), (False, u"Off", u"Desligados"))):
            _dev_bt(self, r, "su%d" % i, 492 + i * 160, 408, 150, T(a, b), _dev_faz(lambda v=v: setattr(persistent, "sustos", v), u"Saved.", u"Salvo."), (persistent.sustos is not False) == v)
        self.esc(r, T(u"After the dark side", u"Depois do lado escuro"), 830, 380, 18, TINTA, fonte=F_TIT)
        for i, (v, a, b) in enumerate(((None, u"Ends (?)", u"Acaba (?)"), ("volta", u"Keeps going", u"Continua"))):
            _dev_bt(self, r, "vo%d" % i, 830 + i * 160, 408, 150, T(a, b), _dev_liga("volta", v), dev("volta") == v)
        self.esc(r, T(u"Start screens", u"Tela de antes"), 830, 344, 15, TINTA, 0.0, 0.5, F_TIT)
        for i, (v, a, b) in enumerate(((None, u"New", u"Nova"), ("antigo", u"Old", u"Antiga"))):
            _dev_bt(self, r, "ab%d" % i, 960 + i * 96, 328, 88, T(a, b), _dev_liga("abre", v), dev("abre") == v, 32)
        self.esc(r, T(u"Scare me now (needs a girl on screen)", u"Dar um susto agora (precisa ter uma menina na tela)"), 492, 472, 18, TINTA, fonte=F_TIT)
        for i, (ef, a, b) in enumerate(DEV_SUSTOS):
            _dev_bt(self, r, "s" + ef, 492 + (i % 5) * 144, 502 + (i // 5) * 50, 136, T(a, b), _dev_susto(ef))

    def _dev_meninas(self, r):
        for j, (a, b) in enumerate(((u"Love", u"Amor"), (u"Sanity", u"Sanidade"), (u"Trap", u"Armadilha"))):
            self.esc(r, T(a, b), 748 + j * 178, 176, 18, TINTA, 0.5, 0.0, F_TIT)
        for i, g in enumerate(MENINAS):
            y = 208 + i * 82
            self.poe(r, "rosto_" + g, 520, y + 26, z=0.78)
            self.esc(r, tu(NOMES[g]), 562, y + 2, 21, COR_DELA[g], fonte=F_TIT)
            t = {"frio": (u"cold", u"fria"), "normal": (u"normal", u"normal"), "amor": (u"in love", u"amor"), "ruim": (u"bad day", u"mal"), "crise": (u"crisis", u"crise"), "ciume": (u"jealous", u"ciúme")}[tom(g)]
            self.esc(r, T(*t), 562, y + 30, 15, CINZA)
            for j, k in enumerate(("rom", "san", "arm")):
                x = 668 + j * 178
                _dev_bt(self, r, k + "m" + g, x, y + 5, 42, u"-", _dev_muda(k, g, -10))
                self.esc(r, u"%d" % getattr(store, k)[g], x + 80, y + 24, 23, TINTA, 0.5, 0.5, F_TIT)
                _dev_bt(self, r, k + "p" + g, x + 118, y + 5, 42, u"+", _dev_muda(k, g, 10))
        self.esc(r, T(u"All four at once", u"As quatro de uma vez"), 492, 548, 18, TINTA, fonte=F_TIT)
        for i, (n, q) in enumerate(DEV_HUMOR):
            _dev_bt(self, r, "h%d" % i, 492 + i * 120, 578, 112, T(*n), _dev_faz(_dev_humor(q), u"Done.", u"Feito."))

    def _dev_pt():
        persistent.pt_livre = not pt_livre()
        idioma_certo()

    def _dev_celular(self, r):
        _dev_linha(self, r, 172, u"Reply time", u"Tempo de resposta", "resposta", [(None, u"Normal", u"Normal"), ("rapida", u"Fast", u"Rápido")], 150)
        _dev_linha(self, r, 252, u"Ignoring your messages", u"Te deixar no vácuo", "vacuo", [(None, u"Normal", u"Normal"), ("sempre", u"Always", u"Sempre"), ("nunca", u"Never", u"Nunca")], 150)
        _dev_linha(self, r, 332, u"Is she with you?", u"Ela tá do teu lado?", "perto", [(None, u"By scene", u"Pela cena"), ("junto", u"Always", u"Sempre"), ("longe", u"Never", u"Nunca")], 150)
        def troca():
            store.trocou = True
        _dev_fila(self, r, 440, [(T(u"Unlock contacts", u"Liberar contatos"), _dev_faz(troca, u"All contacts unlocked.", u"Contatos liberados.")), (T(u"Topics again", u"Assuntos de novo"), _dev_faz(_dev_assuntos, u"All topics are back.", u"Os assuntos voltaram.")), (T(u"Someone texts me", u"Alguém me chama"), _dev_faz(_dev_chama, u"Check your messages.", u"Olha as mensagens."))], 230, "c")
        _dev_fila(self, r, 492, [(T(u"Late replies now", u"Respostas atrasadas"), _dev_faz(_dev_tempo, u"Check your messages.", u"Olha as mensagens.")), (T(u"Delete all chats", u"Apagar conversas"), _dev_faz(_dev_conversas, u"Chats deleted.", u"Conversas apagadas."))], 230, "d")

        self.esc(r, T(u"Situations", u"Situações"), 980, 172, 18, TINTA, fonte=F_TIT)
        for i, (v, a, b) in enumerate(((None, u"On", u"Ligadas"), ("nao", u"Off", u"Desligadas"))):
            _dev_bt(self, r, "si%d" % i, 980 + i * 122, 200, 114, T(a, b), _dev_liga("situ", v), dev("situ") == v)
        self.esc(r, T(u"Intro", u"Intro"), 980, 252, 18, TINTA, fonte=F_TIT)
        for i, (v, a, b) in enumerate(((True, u"On", u"Liga"), (False, u"Off", u"Desl."))):
            _dev_bt(self, r, "in%d" % i, 980 + i * 82, 280, 76, T(a, b), _dev_faz(lambda v=v: setattr(persistent, "intro_nova", v), u"Saved.", u"Salvo."), (persistent.intro_nova is not False) == v)
        _dev_bt(self, r, "in9", 1144, 280, 76, T(u"Play", u"Ver"), lambda: renpy.call_in_new_context("ver_intro"))
        self.esc(r, T(u"AI notice", u"Aviso de IA"), 814, 172, 18, TINTA, fonte=F_TIT)
        for i, (v, a, b) in enumerate(((True, u"On", u"Liga"), (False, u"Off", u"Desl."))):
            _dev_bt(self, r, "ia%d" % i, 814 + i * 80, 200, 72, T(a, b), _dev_faz(lambda v=v: setattr(persistent, "aviso_ia", v), u"Saved.", u"Salvo."), (persistent.aviso_ia is not False) == v)
        self.esc(r, T(u"Sound", u"Som"), 986, 496, 16, TINTA, fonte=F_TIT)
        for i, (v, a, b) in enumerate(((None, u"New", u"Novo"), ("antigo", u"Old", u"Antigo"))):
            _dev_bt(self, r, "is%d" % i, 1048 + i * 88, 486, 80, T(a, b), _dev_liga("somintro", v), dev("somintro") == v, 38)
        self.esc(r, T(u"Key on the menu", u"Chavinha do menu"), 980, 332, 18, TINTA, fonte=F_TIT)
        for i, (v, a, b) in enumerate(((True, u"On", u"Ligada"), (False, u"Off", u"Desligada"))):
            _dev_bt(self, r, "cm%d" % i, 980 + i * 122, 360, 114, T(a, b), _dev_faz(lambda v=v: setattr(persistent, "chave_menu", v), u"Saved.", u"Salvo."), (persistent.chave_menu is not False) == v)
        # as novidades: cada uma liga e desliga aqui e nas Configuracoes
        self.esc(r, T(u"Interface", u"Interface"), 492, 548, 18, TINTA, fonte=F_TIT)
        for i, (v, a, b) in enumerate((("limpo", u"Clean", u"Limpa"), ("vidro", u"Glass", u"Vidro"), ("ddlc", u"DDLC", u"DDLC"))):
            _dev_bt(self, r, "ui%d" % i, 492 + i * 118, 576, 110, T(a, b), _dev_faz(lambda v=v: setattr(persistent, "interface", v), u"Saved.", u"Salvo."), persistent.interface == v)
        self.esc(r, T(u"New menus", u"Menus novos"), 890, 548, 18, TINTA, fonte=F_TIT)
        for i, (v, a, b) in enumerate(((True, u"On", u"Ligados"), (False, u"Off", u"Desligados"))):
            _dev_bt(self, r, "mn%d" % i, 890 + i * 138, 576, 130, T(a, b), _dev_faz(lambda v=v: setattr(persistent, "menu_novo", v), u"Saved.", u"Salvo."), (persistent.menu_novo is not False) == v)
        self.esc(r, T(u"Paranoia logo", u"Logo Paranoia"), 492, 643, 18, TINTA, 0.0, 0.5, F_TIT)
        for i, (v, a, b) in enumerate(((True, u"On", u"Ligado"), (False, u"Off", u"Desligado"))):
            _dev_bt(self, r, "lg%d" % i, 660 + i * 138, 626, 130, T(a, b), _dev_faz(lambda v=v: setattr(persistent, "logo_paranoia", v), u"Saved.", u"Salvo."), (persistent.logo_paranoia is True) == v)
        self.esc(r, T(u"Grow", u"Zoom"), 948, 643, 18, TINTA, 0.0, 0.5, F_TIT)
        for i, (v, a, b) in enumerate(((True, u"On", u"Ligado"), (False, u"Off", u"Desligado"))):
            _dev_bt(self, r, "pu%d" % i, 1006 + i * 104, 626, 98, T(a, b), _dev_faz(lambda v=v: setattr(persistent, "menu_pula", v), u"Saved.", u"Salvo."), (persistent.menu_pula is not False) == v)

    def _dev_historia(self, r):
        self.esc(r, T(u"Jump to a day (your love and sanity stay)", u"Pular pro dia (amor e sanidade continuam)"), 492, 176, 18, TINTA, fonte=F_TIT)
        for i, n in enumerate(range(3, 17)):
            _dev_bt(self, r, "d%d" % n, 492 + (i % 7) * 102, 208 + (i // 7) * 54, 92, T(u"Day %d", u"Dia %d") % n, _dev_dia(n), store.dia == n, 44)
        _dev_bt(self, r, "d21", 492, 316, 194, T(u"Festival", u"Festival"), _dev_dia(21), False, 44)
        if PT_DEV:
            _dev_bt(self, r, "ptl", 1104, 316, 120, T(u"PT: on", u"PT: liga") if pt_livre() else u"PT: off", _dev_faz(_dev_pt, u"Saved.", u"Salvo."), pt_livre(), 44)
        _dev_bt(self, r, "d22", 696, 316, 194, T(u"Sayori's door", u"Porta da Sayori"), _dev_dia(22), False, 44)
        _dev_bt(self, r, "d23", 900, 316, 194, T(u"Chase in the rain", u"Corrida na chuva"), _dev_dia(23), False, 44)
        self.esc(r, T(u"Save first if you want to come back.", u"Salva antes se quiser voltar."), 492, 376, 15, CINZA, 0.0, 0.5)
        self.esc(r, T(u"Dev settings", u"Opções da Dev"), 492, 396, 18, TINTA, fonte=F_TIT)
        _dev_bt(self, r, "zera", 492, 426, 300, T(u"Everything back to normal", u"Tudo de volta ao normal"), _dev_faz(_dev_zera, u"Dev settings reset.", u"Opções da Dev zeradas."))
        # a versao antiga da porta so existe em portugues: fica so no PC de quem faz o mod
        if PT_DEV:
            self.esc(r, T(u"Door scene", u"Cena da porta"), 840, 396, 18, TINTA, fonte=F_TIT)
        for i, (v, a, b) in enumerate(((None, u"Notebook", u"Caderno"), ("antiga", u"Yours", u"A tua")) if PT_DEV else ()):
            _dev_bt(self, r, "porta%d" % i, 840 + i * 160, 426, 150, T(a, b), _dev_liga("porta", v), dev("porta") == v)
        self.esc(r, T(u"Four Hands dark scene", u"Cena escura do Quatro Mãos"), 492, 604, 18, TINTA, fonte=F_TIT)
        for i, (v, a, b) in enumerate(((None, u"She finds out", u"Ela descobre"), ("antigo", u"Old", u"Antiga"))):
            _dev_bt(self, r, "pn%d" % i, 492 + i * 170, 632, 160, T(a, b), _dev_liga("piano", v), dev("piano") == v)
        self.esc(r, T(u"Tea Time look", u"Visual do chá"), 860, 604, 18, TINTA, fonte=F_TIT)
        for i, (v, a, b) in enumerate(((None, u"New", u"Novo"), ("antigo", u"Old", u"Antigo"))):
            _dev_bt(self, r, "ch%d" % i, 860 + i * 130, 632, 120, T(a, b), _dev_liga("cha", v), dev("cha") == v)
        self.esc(r, T(u"Natsuki art", u"Arte da Natsuki"), 1040, 541, 15, TINTA, fonte=F_TIT)
        for i, (v, a, b) in enumerate(((None, u"New", u"Nova"), ("antigo", u"Old", u"Antiga"))):
            _dev_bt(self, r, "nt%d" % i, 1036 + i * 92, 560, 86, T(a, b), _dev_liga("natsuki", v), dev("natsuki") == v, 34)
        self.esc(r, T(u"Sayori dark art", u"Escuro da Sayori"), 1040, 486, 15, TINTA, fonte=F_TIT)
        for i, (v, a, b) in enumerate(((None, u"New", u"Nova"), ("antigo", u"Old", u"Antiga"))):
            _dev_bt(self, r, "sy%d" % i, 1036 + i * 92, 504, 86, T(a, b), _dev_liga("sayori", v), dev("sayori") == v, 34)
        _dev_bt(self, r, "limpa", 492, 546, 230, T(u"Clean my PC now", u"Limpar meu PC agora"), _dev_faz(_dev_limpa_pc, u"Files and wallpaper cleaned.", u"Arquivos e papel de parede limpos."))
        _dev_bt(self, r, "perg", 732, 546, 290, T(u"Ask permissions again", u"Pedir as permissões de novo"), _dev_faz(_dev_perm, u"It will ask on the next jump.", u"Vai pedir no próximo pulo."))
        l = [T(u"day %d", u"dia %d") % store.dia, T(u"strange level %d", u"nível estranho %d") % nivel_estranho(), T(u"secrets %d/8", u"segredos %d/8") % len(store.reparou), T(u"dark sides %d/8", u"lados escuros %d/8") % len(store.lado_visto), T(u"minigames %d/8", u"minijogos %d/8") % len(store.jogos_vistos)]
        self.esc(r, u"   ".join(l), 492, 494, 16, CINZA)

    def _ab_dev(self, r, q):
        d = (1 - q) * 800
        self.titulo(r, u"Dev", q)
        if q < 0.98:
            return
        self.quadro(r, "caixa", 470, 152, 760, 528, 14)
        def vai(i):
            def f():
                _dev_pag[0] = i
                renpy.sound.play(SOM + "clica.ogg")
            return f
        for i, n in enumerate(DEV_PAGS):
            _dev_bt(self, r, "pag%d" % i, 474 + i * 150, 104, 142, T(*n), vai(i), _dev_pag[0] == i)
        (_dev_jogos, _dev_chances, _dev_meninas, _dev_celular, _dev_historia)[_dev_pag[0]](self, r)
        if _dev_msg[1] > 0:
            _dev_msg[1] -= self.dt
            w = self.mede(_dev_msg[0], 20, F_TIT)[0] + 90
            self.fita(r, "ink", 1000, 38, w, 44, 0.5)
            self.esc(r, _dev_msg[0], 1000, 57, 20, "#ffffff", 0.5, 0.5, F_TIT)

    MenuCelular.ab_dev = _ab_dev

    def _dev_limpa():
        """Desfaz a cena de agora e as chamadas em aberto, pra historia recomecar do dia escolhido."""
        while renpy.call_stack_depth() > store.dev_fundo:
            renpy.pop_call()
        for c in ("music", "sound", "ambiente", "choro", "susto", "lado"):
            renpy.music.stop(channel=c, fadeout=0.4)
        for s in ("cartao_dia", "reacoes", "sustos", "celular"):
            renpy.hide_screen(s)
        _sustos.ef = _sustos.espera = _sustos.pend = None
        renpy.music.set_volume(1.0, channel="music")
        _tela_cel.fila, _tela_cel.perg, _tela_cel.outras = [], None, {}
        store.junto = []
        store.ultimo_mj = store.recado_dia = 0
        store.flagra = None

# Pra onde a aba manda quando ele escolhe um dia
label dev_vai:
    $ _dev_limpa()
    scene black
    window auto
    $ quick_menu = True
    $ visual_sobrio = False
    $ no_festival = False
    $ vistos_hoje = []
    $ comeco_direto = True if dev_pula > 16 else "semana"
    if dev_pula == 21:
        $ dev_pula = 0
    jump dev_rumo
