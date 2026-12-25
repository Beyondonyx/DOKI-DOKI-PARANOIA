# abertura.rpy
# Abertura do mod: a manhã, a descoberta, o resgate e a CG da Sayori nos braços.
# Arquivos novos: mod_assets/cg/sayori_colo.png e mod_assets/sfx/zumbido.ogg
# O resto (cenários, sons, efeitos) vem do próprio DDLC.

init python:
    import random

    def _tremor_forte(trans, st, at):
        trans.xoffset = random.randint(-12, 12)
        trans.yoffset = random.randint(-8, 8)
        return 0.03

    def _tremor_fraco(trans, st, at):
        trans.xoffset = random.randint(-3, 3)
        trans.yoffset = random.randint(-2, 2)
        return 0.05

# --- Imagens -----------------------------------------------------------------

# A CG dela no colo, já de noite: mais escura e mais fria.
# Desde o primeiro quadro ela aparece embacada, como quem olha com o olho cheio de lagrima.
init -1 python:
    _colo_turvo = im.Scale(im.Scale(im.Scale("mod_assets/cg/sayori_colo.png", 64, 36), 320, 180), 1280, 720)

image cg_colo = im.MatrixColor(_colo_turvo,
    im.matrix.tint(0.78, 0.85, 1.05) * im.matrix.brightness(-0.06))

# A cena da descoberta montada numa imagem só, em resolução maior (1600x900),
# para o zoom no rosto não borrar tanto. Rosto em (519, 188) nessa imagem.
image descoberta = im.Composite((1600, 900),
    (0, 0), im.Scale("images/cg/s_kill_bg.png", 1600, 900),
    (394, -37), "images/cg/s_kill.png")
image descoberta_pb = im.MatrixColor(im.Composite((1600, 900),
    (0, 0), im.Scale("images/cg/s_kill_bg.png", 1600, 900),
    (394, -37), "images/cg/s_kill.png"),
    im.matrix.desaturate() * im.matrix.brightness(-0.08))

# Versão negativa da CG, para os piscões de "colapso".
image cg_colo_neg = im.MatrixColor(_colo_turvo,
    im.matrix.invert() * im.matrix.desaturate())

# Caixa de erro falsa, no estilo das do DDLC.
image erro_falso = ConditionSwitch("persistent.idioma == 'pt'", Text(u"Exception: sayori.chr não pode ser encontrado.\n\nO personagem não existe mais.\nO personagem não existe mais.\nO personagem não exist", style="erro_falso_txt"), "True", Text(u"Exception: sayori.chr could not be found.\n\nThe character no longer exists.\nThe character no longer exists.\nThe character no longer exist", style="erro_falso_txt"))

# Fundo da caixa de erro: retângulo claro com borda.
image exception_bg:
    "mod_assets/fx/erro_box.png"
    pos (110, 60)

style erro_falso_txt:
    font "gui/font/F25_Bank_Printer.ttf"
    size 22
    color "#000"
    outlines []

# --- Lembrança no parque: os dois, já adolescentes, voltam ao parque da infância. ---
init python:
    renpy.music.register_channel("choro", mixer="sfx", loop=True)
    renpy.music.register_channel("sirene", mixer="sfx", loop=True)

# Cenario: Kimagure After (gakaisozai.seesaa.net)
image memoria_bg = im.MatrixColor("mod_assets/bg/parque.png",
    im.matrix.saturation(0.85) * im.matrix.brightness(0.02))
image sayori_memoria = im.MatrixColor(im.Composite((960, 960),
    (0, 0), "images/sayori/1l.png", (0, 0), "images/sayori/1r.png", (0, 0), "images/sayori/r.png"),
    im.matrix.saturation(0.7) * im.matrix.tint(1.0, 0.9, 0.8) * im.matrix.brightness(0.03))
# Tarja preta sobre os olhos (posição dentro do sprite de 960x960).
image tarja_olhos = "mod_assets/fx/tarja.png"

define audio.choro = "mod_assets/sfx/choro.ogg"
define audio.grito = "mod_assets/sfx/grito.ogg"

transform memoria_pos:
    xalign 0.5 yalign 1.0 yoffset 120 zoom 0.85

transform tarja_pos:
    xpos 568 ypos 257 zoom 0.85

# Granulado de filme com arranhões, animado.
image grao:
    zoom 2.0
    "mod_assets/fx/grao0.png"
    pause 0.06
    "mod_assets/fx/grao1.png"
    pause 0.06
    "mod_assets/fx/grao2.png"
    pause 0.06
    "mod_assets/fx/grao3.png"
    pause 0.06
    "mod_assets/fx/grao4.png"
    pause 0.06
    "mod_assets/fx/grao5.png"
    pause 0.06
    repeat

define audio.zumbido = "mod_assets/sfx/zumbido.ogg"

# --- Movimentos ----------------------------------------------------------------

transform tremor_forte:
    function _tremor_forte

transform tremor_fraco:
    function _tremor_fraco

# O olhar trava no rosto dela: a câmera vai se fechando devagar no rosto,
# com um tremor leve e uma "respiração" de zoom.
transform zoom_rosto:
    xanchor 0.3244 yanchor 0.2089
    xpos 0.3244 ypos 0.2089
    zoom 0.8
    easeout 9.0 zoom 2.2 xpos 0.5 ypos 0.40

# Mesma câmera, mas em preto e branco, aparecendo por cima depois de t segundos.
transform zoom_rosto_pb(t=2.0):
    xanchor 0.3244 yanchor 0.2089
    xpos 0.3244 ypos 0.2089
    zoom 0.8 alpha 0.0
    parallel:
        easeout 9.0 zoom 2.2 xpos 0.5 ypos 0.40
    parallel:
        pause t
        linear 1.2 alpha 1.0

# A CG da Sayori: entra ampliada e respira, tremendo de leve.
transform colo_camera:
    truecenter
    zoom 1.08
    parallel:
        function _tremor_fraco
    parallel:
        linear 8.0 zoom 1.16

# Escurece e clareia no ritmo do coração.
transform pulso_escuro:
    alpha 0.0
    block:
        linear 0.12 alpha 0.45
        linear 0.55 alpha 0.0
        pause 0.4
        repeat

# Clarão que cresce até tomar a tela.
transform clarao:
    alpha 0.0
    linear 1.2 alpha 1.0

# --- Pedaços reutilizáveis ---------------------------------------------------

label flash_colo(tempo=0.12):
    show noise zorder 3 at noise_alpha
    show cg_colo zorder 2 at tremor_forte
    $ renpy.pause(tempo, hard=True)
    hide cg_colo
    hide noise
    return

label rasgo_tela(tempo=0.2):
    show screen tear(20, 0.1, 0.1, 0, 40)
    play sound "sfx/s_kill_glitch1.ogg"
    $ renpy.pause(tempo, hard=True)
    stop sound
    hide screen tear
    return


# ============================================================================
label abertura:
    # o visual novo continua no festival, e o celular tambem (ate ele abrir a porta)
    $ visual_sobrio = False
    $ tem_celular = True
    $ no_festival = True
    if dev_pula == 23:
        $ dev_pula = 0
        jump abertura_sonho
    if dev_pula == 22:
        $ dev_pula = 0
        call perguntar_pc
        call perguntar_arquivos
        call perguntar_janelas
        jump dev_porta

    $ quick_menu = True
    scene black
    $ renpy.pause(1.5, hard=True)

    # --- Manhã em casa: a mensagem, a ligação, a corrida (celular.rpy) ---------
    call manha_casa

    stop music fadeout 3.0
    scene bg house with wipeleft_scene
    play sound "sfx/run.ogg"
    "O portão está aberto. Dá pra ver os sapatos dela jogados na frente da entrada."
    mc "SAYORIII!"
    "Eu bato na porta e ela abre sozinha."
    if persistent.mod_voltas:
        "Eu já sabia que ela ia abrir. Não sei como eu sabia."

    scene black with wipeleft
    "Eu entro correndo. Está tudo bagunçado."
    "Tem uma tigela virada no chão. Cereal e leite pra todo lado."
    "Isso me assusta mais do que tudo. A Sayori nunca ia desperdiçar comida desse jeito."
    mc "SAYORI, ME RESPONDE!"
    play sound "sfx/run.ogg"
    "Eu corro até a escada e subo como se não houvesse amanhã."
    "Bato na porta do quarto com força."
    mc "Sayori, se você estiver se arrumando a culpa é sua!"
    "Nada."
label dev_porta:
    $ tem_celular = False
    play sound "mod_assets/s/porta_abre.ogg"
    "Eu abro a porta com cuidado."
    mc "{cps=30}Sayo--{/cps}{nw}"

    # --- Descoberta ----------------------------------------------------------
    $ quick_menu = False
    # O arquivo dela some da pasta characters, o save fica assombrado,
    # o título da janela muda e pular passa a ser proibido.
    $ delete_character("sayori")
    $ save_name = tr(u"ela ainda está aqui")
    $ assombrado = True
    $ set_titulo("sayori.chr")
    window hide(None)
    stop music

    # A tela fica como o jogador deixou. So nos ultimos 3 segundos ela vira janela (instante_ritmo.rpy)
    scene black
    $ fuga_preparar()

    # O instante: um minuto e meio na cabeca dele, menos de um segundo no relogio (instante.rpy)
    call instante_rapido
    # O caderno continua ate o hospital (caderno_vivo.rpy). No Dev, "Cena da porta: a tua" volta pra versao antiga.
    if dev("porta") != "antiga":
        $ renpy.pause(1.2, hard=True)
        call caderno_vivo
        jump abertura_sonho
    $ renpy.pause(2.3, hard=True)

    # --- O resgate -----------------------------------------------------------
    window auto
    $ quick_menu = True

    $ renpy.say(None, T(u"08:14:04. The clock starts moving again.", u"08:14:04. O relógio volta a andar."))
    mc "NÃO! NÃO NÃO NÃO! SAYORI!"
    play sound "sfx/run.ogg"
    "Eu saio correndo pra cozinha. Uma faca. Eu preciso de uma faca pra cortar a corda."
    play sound "sfx/fall.ogg"
    with vpunch
    "Eu tropeço na escada e desço rolando."
    "A dor é absurda. Eu levanto mesmo assim e continuo correndo."
    play sound "sfx/smack.ogg"
    with hpunch
    "Eu puxo a gaveta com tanta força que ela sai voando junto com os talheres."
    "Eu pego a faca e corro de volta."
    play sound "sfx/run.ogg"
    mc "NÃO, POR FAVOR! SAYORI, NÃO ME DEIXA!"
    stop sound
    play music hb
    "Eu abraço ela com um braço e com a outra mão tento cortar a corda."
    "Não corta."
    mc "PORRA!"
    mc "{cps=50}CORTA! CORTA CORTA CORTA!{/cps}"
    play sound "sfx/fall.ogg"
    with vpunch
    "A corda cede e ela cai em cima de mim."
    stop sound
    "Eu seguro ela de joelhos. Dou uns tapinhas no rosto dela."
    mc "Sayori, acorda. Por favor."
    mc "Sayori..."
    mc "{cps=15}Por favor...{/cps}"
    window hide(None)
    $ renpy.pause(1.8, hard=True)
    window auto
    mc "SOCORRO! ALGUÉM ME AJUDA!"
    "Ninguém escuta. Está todo mundo no festival."
    mc "Sayori, para. Já pode responder. Não tem graça."
    window hide(None)
    $ renpy.pause(1.5, hard=True)
    window auto
    "Eu puxo ela pro meu colo e grito."
    "Eu estou tão desesperado que só saem gritos sem sentido nenhum."
    "Eu seguro a cabeça dela como se fosse a de um recém-nascido."

    # Escolha impossível: "Salvar ela" foge do mouse.
    window hide(None)
    $ quick_menu = False
    $ foge_pos = [640, 330]
    $ foge_fugas = 0
    $ foge_desistiu = False
    $ foge_rastro = []
    $ chama_sem_prender("escolha_foge")
    window auto
    $ quick_menu = True
    "..."

    # --- O tempo passa e ele não sai do lugar --------------------------------
    play music td fadein 4.0
    "Eu seguro a mão dela e sinto um frio pior do que qualquer coisa que eu já senti."
    "Eu coloco a mão dela embaixo da minha camisa. Uma tentativa inútil de esquentar ela."
    "Mas eu não esquento ela."
    "{cps=20}É ela que me congela.{/cps}"
    "O celular dela vibra em cima da mesa."
    call celular_dela
    "Eu olho o celular dela. O meu nome está salvo com um pão do lado. Eu não sei por quê. Eu nunca perguntei."
    "Eu continuo segurando."
    mc "Vai ficar tudo bem."
    "Eu continuo segurando."
    mc "Você prometeu que estava melhor."
    "Eu continuo segurando."
    $ style.say_dialogue = style.edited
    "{cps=25}Foi o que você disse ontem.{/cps}{w=1.6}{nw}"
    $ style.say_dialogue = style.normal
    "Eu continuo segurando."
    "A luz da janela anda pelo chão do quarto."
    "{cps=25}Amarela.{w=0.6} Laranja.{w=0.6} Cinza.{/cps}"
    "Eu devia trocar de braço. Mas aí eu teria que soltar."
    "{cps=12}Quando eu percebi já tinha escurecido.{/cps}"
    window hide(None)
    $ renpy.pause(1.5, hard=True)

    # --- A CG, de noite --------------------------------------------------------
    $ quick_menu = False
    window hide(None)
    $ renpy.pause(1.0, hard=True)

    call rasgo_tela(0.15)
    call flash_colo(0.10)
    $ renpy.pause(0.15, hard=True)
    call flash_colo(0.20)

    play music td if_changed
    play audio "sfx/interference.ogg"
    show noise zorder 3 at noise_alpha
    show vignette zorder 3
    show black zorder 4 as pulso at pulso_escuro
    show grao zorder 6
    show cg_colo zorder 2 at colo_camera
    with Dissolve(1.5)
    window auto
    $ quick_menu = True

    mc "Já é de noite, Sayori."
    mc "Você perdeu o festival. Tinha barraquinha de takoyaki, você ficou um mês falando disso."
    mc "Eu te levo no próximo. Eu pago. Pode pedir duas porções."
    "Eu espero ela dizer três."
    "O silêncio dura tanto que eu ouço a geladeira lá embaixo."
    "Eu puxo os cobertores da cama e enrolo ela. Um. Dois. Todos."
    "Não adianta."

    # Lembrança do parque, com o choro de criança por baixo.
    call memoria_parque
    play music td fadein 1.0

    hide cg_colo
    hide pulso
    scene black
    with Dissolve(0.5)

    mc "Acorda."
    mc "{cps=30}Acorda. Acorda. Acorda.{/cps}"
    $ style.say_dialogue = style.edited
    $ gtexto = glitchtext(24)
    mc "{cps=60}Acorda acorda acorda acorda [gtexto]{/cps}{nw}"
    $ style.say_dialogue = style.normal

    # --- Colapso: a tela "quebra" junto com ele ---------------------------------
    $ set_titulo(tr(u"por que"))
    window hide(None)
    $ quick_menu = False
    play sound "sfx/s_kill_glitch1.ogg"
    show screen tear(40, 0.05, 0.05, 0, 80)
    show glitch_color zorder 8
    $ renpy.pause(0.25, hard=True)
    hide screen tear
    show cg_colo_neg zorder 2 at tremor_forte
    show veins zorder 7
    $ renpy.pause(0.12, hard=True)
    scene bg glitch
    show m_rectstatic zorder 8
    play sound "sfx/glitch3.ogg"
    $ renpy.pause(0.18, hard=True)
    show cg_colo zorder 2 at tremor_forte
    show veins zorder 7
    show glitch_color2 zorder 8
    $ renpy.pause(0.2, hard=True)
    show cg_colo_neg zorder 2 at tremor_forte
    $ renpy.pause(0.06, hard=True)
    show screen tear(40, 0.05, 0.05, 0, 80)
    play sound "sfx/glitch1.ogg"
    $ renpy.pause(0.3, hard=True)
    hide screen tear
    scene black
    stop music
    $ renpy.pause(0.8, hard=True)

    # Erro falso no meio da tela, como no DDLC.
    show exception_bg zorder 2
    show erro_falso zorder 3:
        xpos 140 ypos 90
    play sound "sfx/s_kill_glitch1.ogg"
    $ renpy.pause(0.25, hard=True)
    stop sound
    $ renpy.pause(2.8, hard=True)
    hide erro_falso
    hide exception_bg
    scene black
    $ renpy.pause(1.0, hard=True)
    play music hb
    window auto
    $ quick_menu = True

    window hide(None)
    $ quick_menu = False
    scene black
    $ renpy.pause(1.0, hard=True)

    # Silêncio. Só o coração, bem baixo.
    $ renpy.music.set_volume(0.5, channel="music")
    play music hb fadein 2.0
    window auto
    $ quick_menu = True

    "Ontem a gente estava tão feliz um com o outro."
    "Ela disse: \"você já ficou cansado de um jeito que dormir não resolve?\""
    "E eu disse: \"é só passar a semana de provas que melhora\"."
    "Ela riu. Falou \"é, deve ser\"."
    $ gtexto = glitchtext(10)
    "{cps=40}Deve ser. Deve ser. Deve ser. Deve [gtexto]{/cps}{nw}"
    call rasgo_tela(0.1)
    # O clube, a polícia (invasao.rpy).
    call clube_chega
    "{cps=10}E eu...{/cps}"

    window hide(None)
    $ quick_menu = False
    play audio zumbido
    show noise zorder 3 at noise_alpha
    show cg_colo zorder 2 at colo_camera
    show vignette zorder 3
    show grao zorder 6
    $ renpy.pause(1.4, hard=True)
    call rasgo_tela(0.3)
    show white zorder 7 at clarao
    $ renpy.pause(1.2, hard=True)
    stop music
    stop audio
    stop choro
    scene black
    $ renpy.music.set_volume(1.0, channel="music")
    $ renpy.pause(2.5, hard=True)

    # Depois do clarão: o sonho e o minijogo (loucuras.rpy).
label abertura_sonho:
    # antes das letras: ela correndo na chuva (perseguicao.rpy)
    call minijogo_perseguicao
    window auto
    "Tem uma folha de caderno do tamanho de um prédio, com a letra dela."
    "Ela está lá em cima, chorando, do jeito que chorou no parque. Sem saber por quê."
    "Dessa vez eu não vou dizer que amanhã passa. Eu só preciso chegar lá."
    window hide(None)
    call minijogo_parkour

    $ allow_skipping = True
    $ config.allow_skipping = True
    return


label memoria_parque:
    # --- Lembrança: os dois pequenos, no parque --------------------------------
    window hide(None)
    $ quick_menu = False
    scene black
    $ renpy.pause(0.8, hard=True)
    play music t2 fadein 2.0
    scene memoria_bg
    show sayori_memoria at memoria_pos
    show grao zorder 6
    with Dissolve(2.0)
    window auto
    $ quick_menu = True
    $ renpy.music.set_volume(0.7, channel="choro")
    play choro choro fadein 2.0
    "O parque perto de casa. Eu tinha seis anos, e achei ela sentada no banco, sozinha, com o sol indo embora."
    "Ela estava chateada, encarando as nuvens. O rosto dela estava todo molhado."
    mc "Tá tudo bem, Sayo?"
    s "Não."
    mc "Alguém brigou com você?"
    s "Não."
    mc "Então por que você tá chorando?"
    "Ela pensou muito. Balançou os pés, que nem alcançavam o chão."
    s "Eu não sei."
    s "Hoje foi legal. Eu brinquei bastante. Aí eu olhei pro céu e veio."
    s "Às vezes eu sinto raiva das nuvens."
    "Eu falei que amanhã passava. Que o dia ia ser lindo."
    "Ela me deu o sorriso mais bonito do mundo e disse \"tá bom\"."
    "E nunca mais ficou chateada na minha frente."
    "{cps=20}Eu fiquei orgulhoso. Eu achei que tinha consertado.{/cps}"

    # A lembrança apodrece.
    stop choro fadeout 0.5
    window hide(None)
    $ quick_menu = False
    play music t2g
    show tarja_olhos zorder 3 at tarja_pos
    $ renpy.pause(0.5, hard=True)
    call rasgo_tela(0.15)
    show sayori glitch as sayori_memoria at memoria_pos
    show glitch_color zorder 8
    $ renpy.pause(0.15, hard=True)
    show sayori_memoria at memoria_pos, tremor_forte
    $ renpy.pause(0.2, hard=True)
    show sayori glitch as sayori_memoria at memoria_pos, tremor_forte
    show m_rectstatic zorder 8
    play sound "sfx/glitch3.ogg"
    $ renpy.pause(0.25, hard=True)
    call rasgo_tela(0.3)
    stop music
    scene black
    $ renpy.pause(1.2, hard=True)

    $ allow_skipping = True
    $ config.allow_skipping = True
    return
