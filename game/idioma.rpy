# idioma.rpy
# Ingles e portugues. A base dos textos e o ingles; o portugues fica em PT, embaixo.
# Falas e menus passam por tr() sozinhos (config.say_menu_text_filter); as telas chamam tr() ou T().

default persistent.idioma = None

default persistent.pt_livre = True

init -50 python:
    def pt_dev():
        """So o PC de quem faz o mod tem esse arquivo do lado do jogo."""
        try:
            import os
            return os.path.exists(os.path.join(config.basedir, "paranoia_dev.txt"))
        except Exception:
            return False

    PT_DEV = pt_dev()

    def pt_livre():
        return PT_DEV and persistent.pt_livre is not False

    def idioma_certo():
        if persistent.idioma == "pt" and not pt_livre():
            persistent.idioma = "en"

    idioma_certo()

    class EscolhePt(Action):
        """O botao Portugues: continua na tela, mas so troca quando ta liberado."""
        def __call__(self):
            if pt_livre():
                persistent.idioma = "pt"
            else:
                renpy.notify(u"Portuguese isn't available yet.")
            renpy.restart_interaction()

        def get_selected(self):
            return persistent.idioma == "pt"

        def get_sensitive(self):
            return True

    def em_uso(cod):
        return (persistent.idioma or "en") == cod

    def tr(s):
        e = eco(s) if hasattr(store, "eco") else None
        if e:
            return e
        if persistent.idioma == "pt":
            if s in PT:
                return PT[s]
            # as falas dos dias 1 e 2 (idioma_dias.rpy); nos outros dias elas nao entram, para nao misturar
            if getattr(store, "dia", 1) <= 2:
                return FALAS_1_2.get(s, s)
            if getattr(store, "dia", 1) <= 6:
                return FALAS_3_6.get(s, s)
            return s
        return EN_BASE.get(s, s)

    def palavra(p):
        """As palavras do minijogo do poema."""
        return PALAVRAS.get(p, p) if persistent.idioma == "pt" else p

    def T(en, pt):
        return pt if persistent.idioma == "pt" else en

    config.say_menu_text_filter = tr

    PT = {
        u"{b}Warning{/b}": u"{b}Aviso{/b}",
        u"This mod can also make changes to your computer: it can swap your wallpaper for an image from one of these scenes, and create and open a text file with your username in it.": u"Ele também pode fazer alterações no seu computador: trocar o seu papel de parede por uma imagem de uma dessas cenas, e criar e abrir um arquivo de texto com o seu nome de usuário.",
        u"Your original wallpaper is saved, and it comes back by itself the next time you open the mod.": u"O seu papel de parede original fica guardado e volta automaticamente na próxima vez que você abrir o mod.",
        u"If you don't want this, choose not to allow it. The story stays the same.": u"Se você não quiser isso, escolha não permitir. A história é a mesma.",
        u"Do you allow changes to your computer?": u"Você permite alterações no seu computador?",
        u"Allow": u"Permitir",
        u"Don't allow": u"Não permitir",
        u"I understand that this mod has heavy content. Do you want to continue?": u"Eu entendo que este mod tem conteúdo pesado. Quer continuar?",
        u"Continue": u"Continuar",
        u"Back to the menu": u"Voltar ao menu",
        u"Are you sure? Later on, some scenes show suicide directly. If you're not doing well right now, it's okay to stop here.": u"Tem certeza? Mais pra frente, algumas cenas mostram suicídio de forma direta. Se não estiver bem agora, tudo bem parar aqui.",
        u"Yes, I want to continue": u"Sim, quero continuar",
        u"No, I want to stop": u"Não, quero parar",
        u"Where do you want to start?": u"De onde você quer começar?",
        u"From the beginning": u"Do começo",
        u"Straight to the new days (day 3)": u"Direto nos dias novos (dia 3)",
        u"Straight to the festival": u"Direto no festival",
        u"This game is an unofficial fan game, unaffiliated with Team Salvato.": u"Este é um jogo de fã, não oficial, sem ligação com a Team Salvato.",
        u"Please support Doki Doki Literature Club.": u"Por favor, apoie o Doki Doki Literature Club.",
        u"Monika is watching you code.": u"A Monika está vendo você programar.",
        u"[config.name] is a Doki Doki Literature Club fan mod that is not affiliated in anyway with Team Salvato.": u"[config.name] é um mod de fã de Doki Doki Literature Club, sem nenhuma ligação com a Team Salvato.",
        u"It is designed to be played only after the official game has been completed, and contains spoilers for the official game.": u"Ele foi feito pra ser jogado só depois de terminar o jogo oficial, e contém spoilers dele.",
        u"Game files for Doki Doki Literature Club are required to play this mod and can be downloaded for free at: https://ddlc.moe or on Steam.": u"Você precisa dos arquivos do Doki Doki Literature Club pra jogar este mod. Dá pra baixar de graça em https://ddlc.moe ou na Steam.",
        u"All characters in this story are at least 18 years old.": u"Todos os personagens desta história têm 18 anos ou mais.",
        u"By playing [config.name] you agree that you have completed Doki Doki Literature Club and accept any spoilers contained within.": u"Ao jogar [config.name] você concorda que já terminou o Doki Doki Literature Club e aceita os spoilers que aparecerem.",
        u"I agree.": u"Eu concordo.",
        u"A previous save file has been found. Would you like to delete your save data and start over?": u"Encontrei um save antigo. Você quer apagar os seus dados e começar de novo?",
        u"Yes, delete my existing data.": u"Sim, apagar os meus dados.",
        u"Deleting save data...{nw}": u"Apagando os dados...{nw}",
        u"No, continue where I left off.": u"Não, continuar de onde parei.",
        u"Back": u"Voltar",
        u"History": u"Histórico",
        u"Skip": u"Pular",
        u"Auto": u"Auto",
        u"Save": u"Salvar",
        u"Load": u"Carregar",
        u"Phone": u"Celular",
        u"Settings": u"Opções",
        u"New Game": u"Novo jogo",
        u"Save Game": u"Salvar jogo",
        u"Load Game": u"Carregar jogo",
        u"End Replay": u"Sair do replay",
        u"Main Menu": u"Menu principal",
        u"Help": u"Ajuda",
        u"Quit": u"Sair",
        u"Return": u"Voltar",
        u"Q.Save": u"Q.Save",
        u"Q.Load": u"Q.Load",
        u"empty slot": u"vazio",
        u"{#file_time}%A, %B %d %Y, %H:%M": u"{#file_time}%d/%m/%Y, %H:%M",
        u"Page {}": u"Página {}",
        u"Display": u"Tela",
        u"Window": u"Janela",
        u"Fullscreen": u"Tela cheia",
        u"Rollback Side": u"Lado pra voltar",
        u"Disable": u"Desligado",
        u"Left": u"Esquerda",
        u"Right": u"Direita",
        u"Language": u"Idioma",
        u"Unseen Text": u"Texto não lido",
        u"After Choices": u"Depois das escolhas",
        u"Choices": u"Escolhas",
        u"Clean": u"Limpa",
        u"Scares": u"Sustos",
        u"On": u"Ligado",
        u"Off": u"Desligado",
        u"Heart": u"Coração",
        u"Glass": u"Vidro",
        u"Transitions": u"Transições",
        u"Text Speed": u"Velocidade do texto",
        u"Auto-Forward Time": u"Tempo do automático",
        u"Music Volume": u"Volume da música",
        u"Sound Volume": u"Volume dos sons",
        u"Voice Volume": u"Volume da voz",
        u"Test": u"Testar",
        u"Mute All": u"Silenciar tudo",
        u"The dialogue history is empty.": u"O histórico está vazio.",
        u"OK": u"OK",
        u"Yes": u"Sim",
        u"No": u"Não",
        u"Skipping": u"Pulando",
        u"What's your name?": u"Qual é o seu nome?",
        u"The help file has been opened in your browser.": u"O arquivo de ajuda foi aberto no seu navegador.",
        u"Are you sure?": u"Tem certeza?",
        u"Are you sure you want to delete this save?": u"Tem certeza que quer apagar este save?",
        u"Are you sure you want to overwrite your save?": u"Tem certeza que quer salvar por cima deste?",
        u"Loading will lose unsaved progress.\nAre you sure you want to do this?": u"Se você carregar, vai perder o que não salvou.\nTem certeza?",
        u"Are you sure you want to quit?": u"Tem certeza que quer sair?",
        u"Are you sure you want to return to the main menu?\nThis will lose unsaved progress.": u"Tem certeza que quer voltar pro menu principal?\nVocê vai perder o que não salvou.",
        u"Are you sure you want to end the replay?": u"Tem certeza que quer sair do replay?",
        u"Are you sure you want to begin skipping?": u"Tem certeza que quer começar a pular?",
        u"Are you sure you want to skip to the next choice?": u"Tem certeza que quer pular até a próxima escolha?",
        u"Are you sure you want to skip unseen dialogue to the next choice?": u"Tem certeza que quer pular texto não lido até a próxima escolha?",
        u"The save file could not be loaded.": u"Não deu pra carregar este save.",
        u"Are you trying to cheat?": u"Você tá tentando trapacear?",
        u"It's time to write a poem!\n\nPick words you think your favorite club member\nwill like. Something good might happen with\nwhoever likes your poem the most!": u"Hora de escrever um poema!\n\nEscolha palavras que a sua garota favorita\ndo clube vai gostar. Quem gostar mais do poema\npode te dar uma surpresa boa!"
    }
