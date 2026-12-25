# historia.rpy
# Os dias depois, o clube e a terapia.

# Cenario: Kimagure After (gakaisozai.seesaa.net)
image bg consultorio = "mod_assets/bg/consultorio.png"

define mae = Character("tr(u'M\\xe3e')", dynamic=True, what_prefix='"', what_suffix='"', ctc="ctc", ctc_position="fixed")
define helena = Character(u"Helena", what_prefix='"', what_suffix='"', ctc="ctc", ctc_position="fixed")

# Escolhas que a terapia retoma depois.
default resposta_helena = ""

transform respira:
    truecenter
    zoom 1.0
    linear 40.0 zoom 1.06


# ===========================================================================
# Os dias depois
# ===========================================================================
label habito:
    $ visual_sobrio = False
    hide screen nao_pule
    $ allow_skipping = True
    $ config.allow_skipping = True
    $ titulo_normal()
    $ quick_menu = True
    scene black
    $ renpy.pause(1.0, hard=True)

    "Me põem num quarto de hospital com a janela que não abre."
    "Tiram o meu cinto. Tiram o cadarço do meu tênis. A cada quinze minutos uma lanterna passa no meu rosto."
    "Eu não durmo. Quando eu fecho o olho, o peso dela volta pro meu colo."
    call caderno_hospital

    call velorio
    if mod_ate_velorio:
        return

    scene bg bedroom with dissolve_scene_full
    "Três semanas."
    "Eu volto pra casa e a porta do meu quarto não tem mais fechadura. Ficou o buraco."
    "Não tem mais faca na cozinha. A minha mãe corta tudo com a mão, e acha que eu não percebi."
    "Da minha janela dá pra ver a dela. Ficou acesa toda noite, a vida inteira, até umas três da manhã. Eu achava que ela tinha medo do escuro."
    "Agora está apagada. Eu olho mesmo assim."
    "Tem um gelo atrás das minhas costelas que não sai com banho, nem com sol, nem com cobertor. Eu durmo de casaco e acordo batendo os dentes."
    play sound "sfx/closet-close.ogg"
    "Tarde da noite, alguma coisa encosta na minha porta."
    "É ela. Ela dorme no corredor desde que eu voltei. No chão, atravessada, pra eu não conseguir sair sem ela acordar."
    mae "...Você tá respirando?"
    "Ela pergunta isso toda noite. Ela não sabe que pergunta em voz alta."
    menu:
        "Responder":
            $ persistent.mod_abriu_porta = True
            mc "Tô."
            "O silêncio do outro lado dura muito."
            mae "Eu liguei pra polícia perguntando se tinha acontecido alguma coisa na rua. Eu ouvi a sirene do trabalho."
            mae "Eles falaram que era um menino com uma faca. E eu pensei: ainda bem que o meu está na escola."
            "Ela chora com a boca encostada na madeira. Eu ponho a mão do outro lado, na altura em que eu acho que está o rosto dela."
        "Prender a respiração":
            $ persistent.mod_abriu_porta = False
            "Eu prendo."
            "Eu quero saber quanto tempo leva."
            "Quatro segundos. A porta abre com tanta força que bate na parede."
            "Ela me sacode pelos ombros, e quando eu abro o olho ela me dá um tapa. Depois ela me abraça tão apertado que dói."
            mae "Nunca mais. Nunca mais faz isso. Nunca mais, nunca mais."
            "Eu não peço desculpa. Eu não sinto nada. É isso que me assusta."

    scene bg residential_day with wipeleft_scene
    "Na segunda-feira me deixam voltar pra escola."
    "Eu saio mais cedo pra dar tempo de esperar a Sayori se arrumar."
    scene bg house with wipeleft_scene
    "Só lembro quando já estou com o dedo na campainha."
    "O frio desce de uma vez, da nuca até o calcanhar. Como perder um degrau no escuro."
    "Fico parado ali com o braço levantado, feito um idiota, até passar um cara com um cachorro e eu fingir que estava olhando o número da casa."

    window hide(None)
    $ quick_menu = False
    $ cel_contato = u"Sayori"
    $ cel_lig_estado = tr(u"Chamando")
    show screen celular_ligacao
    play sound chamando
    $ renpy.pause(2.5, hard=True)
    stop sound
    $ cel_lig_estado = tr(u"Caixa postal")
    window auto
    $ quick_menu = True
    "{i}\"Oi! Você ligou pra Sayori! Eu provavelmente tô dormindo, ou perdi o celular de novo, ehehe~\"{/i}"
    "Antes do \"ehehe\" dá pra ouvir ela segurando o riso. Eu nunca tinha notado."
    "{i}\"Deixa um recado que eu te ligo depois!\"{/i}"
    play sound bipe
    $ cel_lig_estado = tr(u"Caixa postal cheia")
    "A caixa postal está cheia."
    "São todas minhas."
    hide screen celular_ligacao

    call clube_vazio
    return


# ===========================================================================
# O clube, com cinco cadeiras e um cartaz a menos
# ===========================================================================
label clube_vazio:
    stop music fadeout 1.0
    scene bg corridor with wipeleft_scene
    "No corredor as pessoas param de falar quando eu passo."
    "Não é pena. Elas ouviram da faca. Uma menina do primeiro ano puxa a amiga pro outro lado do corredor."

    scene bg club_day with wipeleft_scene
    show natsuki 1g at t33
    with Dissolve(0.5)
    "Só tem uma pessoa na sala. A Natsuki está sentada em cima da mesa, balançando o pé."
    "Ela me vê e o pé para."
    "Eu fico na porta. Eu não sei se ainda posso entrar aqui."
    mc "O que eu falei no velório..."
    show natsuki at f33
    n 1w "Não."
    n 1g "Eu ainda tô com raiva. Se você pedir desculpa eu vou ter que fazer alguma coisa com ela, e eu tô cansada."
    n 1q "Entra logo."
    "Eu sento na outra ponta da mesa. Longe o bastante pra ela alcançar a porta antes de mim. Ela percebe que eu fiz a conta."
    n 1m "Eu vim ontem também. E anteontem. Não tinha ninguém. Eu falei em casa que tinha clube."
    show natsuki 1g at t33
    "Ela fala isso como quem fala do tempo. Eu não sei se era pra eu perguntar. Quando decido perguntar, a porta já abriu."

    show yuri 1g at t32
    show monika 1i at t31
    with Dissolve(0.4)
    show monika at f31
    m 1n "Desculpa, eu sei que eu falei três e meia, é que a reunião com o conselho não..."
    "Ela me vê. A frase não termina."
    m 1o "Oi."
    "Tem uma marca amarela no nariz dela, quase sumindo. Ela vê que eu estou olhando e vira o rosto, pra {i}me{/i} poupar."
    "A Yuri entra atrás dela, tira a bolsa do ombro e para no meio do gesto."
    show yuri 1f at t32
    show monika at t31
    show yuri at f32
    y "Cadê o cartaz?"
    "Eu demoro a entender. Aí eu vejo."
    "Do lado do quadro, quatro pedacinhos de fita. Um retângulo de parede mais claro que o resto."
    "O cartaz torto. O último que ela colou. Eu não tinha endireitado aquele."
    y 2g "Ele estava aqui na sexta."
    show yuri at t32
    show monika at f31
    m 1f "O conselho pediu pra limpar a sala. O festival acabou, tem uma regra de..."
    show monika at t31
    show yuri at f32
    y 1h "Quem tirou?"
    show yuri at t32
    show monika at f31
    m 1o "Eu tirei."
    window hide(None)
    $ renpy.pause(1.2, hard=True)
    window auto
    show monika at t31
    show yuri at f32
    y "E você pôs onde?"
    show monika 1q at t31
    "A Monika não responde. Ela olha pro cesto de lixo, muito rápido, e o cesto está vazio."
    play music t9 fadein 5.0
    y 1r "Você jogou fora."
    show yuri at t32
    show monika at f31
    m 1p "Yuri, eu estava com o formulário na mão, a moça estava do meu lado esperando, eu nem..."
    show monika 1o
    show natsuki 1p
    show monika at t31
    show yuri at f32
    y 3r "A letra dela. Você amassou a letra dela porque tinha um {i}formulário{/i}?"
    show yuri 3n
    "Eu nunca ouvi a Yuri levantar a voz. Pela cara dela, ela também não."
    show yuri at t32
    show monika at f31
    m 1i "E o que você queria que eu fizesse? Que eu chorasse na frente da moça?"
    m 2i "Alguém tem que assinar as coisas! Alguém tem que ir lá, e sorrir, e falar que o clube tem quatro membros agora!"
    show monika 1r at t31
    show yuri 2v
    show natsuki 1u
    "Quatro."
    "A palavra fica na sala. O meu estômago vira uma pedra de gelo."
    show monika at f31
    m "...Na segunda eu fiz a chamada."
    m "Ela não respondeu, e eu marquei falta."
    m 1q "Eu marquei {i}falta{/i}, gente."
    window hide(None)
    $ renpy.pause(1.4, hard=True)
    window auto
    show monika at t31
    show natsuki at f33
    n 1u "Tá comigo."
    show yuri 1g at t32
    show monika 1p at t31
    n "O cartaz. Eu peguei do lixo. Tá no meu armário, dentro de um mangá, pra desamassar."
    n 1w "Não precisa fazer essa cara. Eu ia falar."
    n 1n "É o volume que ela me devia, aliás. O mangá."
    n "Eu cobrei ela na quinta. No corredor, na frente de todo mundo. Falei que ela não ligava pra nada que era dos outros."
    n 1u "Ela riu. Falou \"desculpa, Nat, eu tô meio com a cabeça na lua\"."
    n 1n "Tava na mochila. A mãe dela me entregou. Tava na mochila esse tempo todo, com um laço."
    show natsuki 1n at t33
    "Ela não chora. Ela só aperta o pacote de salgadinho até ele parar de fazer barulho."
    show yuri at f32
    y 1v "Na véspera ela entrou e não me deu oi."
    "A Yuri diz isso pra mesa."
    y "Ela sempre dá oi. Alto. Me irrita um pouco, até. Eu perco a linha do livro."
    y 2v "E naquele dia ela só sentou."
    y 1w "Eu pensei: que bom."
    y 2w "Foi isso que eu pensei. Eu pensei \"que bom, silêncio\", e virei a página."
    window hide(None)
    $ renpy.pause(1.5, hard=True)
    window auto
    "É a minha vez."
    "Ninguém falou que tem vez. Mas tem."
    "Eu tenho a frase pronta na boca. {i}Eu ri.{/i} São duas palavras. Elas estão tão geladas que grudam na língua."
    show yuri at t32
    mc "Eu..."
    mc "Eu não vi as mensagens a tempo."
    "É verdade. É por isso que funciona tão bem como mentira."
    "A Natsuki me olha um segundo a mais do que devia. E deixa passar."

    show natsuki 1g at t33
    "Ela sai e volta com o cartaz. Tem uma marca de sola num canto, e a nuvem que a Sayori desenhou ficou com uma ruga no meio da testa."
    show monika at f31
    m 1o "Eu seguro. Alguém tem fita?"
    "Eu tenho. Está na minha mochila desde a véspera do festival."
    menu:
        "Colar reto":
            $ persistent.mod_cartaz_torto = False
            "Eu endireito. É o que eu faço. Ela cola torto e eu endireito."
            "Fica perfeito."
            "Eu olho aquilo e me dá enjoo. Parece que eu apaguei ela de novo."
            show monika at t31
            show natsuki at f33
            n 1q "...Ficou bom."
            "Ninguém acredita, nem ela."
        "Colar torto":
            $ persistent.mod_cartaz_torto = True
            "Eu ponho do jeito que estava. Quase caindo pra esquerda."
            show natsuki at t33
            show yuri at f32
            y 1u "Mais. Estava pior que isso."
            show yuri at t32
            show natsuki at f33
            n 1y "Muito pior. Parecia que ela tinha colado de olho fechado."
            show monika 1l
            "A Monika solta uma risada, e a risada quebra no meio e vira outra coisa. A Yuri, que ainda está com raiva dela, passa o lenço mesmo assim."
    show monika 1m at t31
    show natsuki at t33
    show monika at f31
    m "Tem cinco cadeiras."
    m 1q "Eu ia tirar uma. Eu puxei e... devolvi."
    show monika at t31
    show natsuki at f33
    n 1c "Deixa."
    show natsuki at t33
    show yuri at f32
    y 1f "Deixa."
    "A gente não leu nenhum poema."
    "Quando deu a hora, ninguém levantou. Escureceu com a gente lá dentro, e ninguém quis ser a pessoa que acende a luz."
    stop music fadeout 3.0
    window hide(None)
    scene black with Dissolve(2.0)
    $ renpy.pause(1.0, hard=True)
    return


# ===========================================================================
# A terapia. A pergunta que ele se faz ganha, enfim, outra pessoa na sala.
# ===========================================================================
label terapia:
    $ visual_sobrio = False
    $ titulo_normal()
    $ quick_menu = True
    $ allow_skipping = True
    $ config.allow_skipping = True
    $ style.say_dialogue = style.normal
    scene bg consultorio at respira
    with Dissolve(3.0)
    $ renpy.pause(1.5, hard=True)
    window auto
    helena "Faz uns quatro minutos que você está olhando pro relógio."
    helena "Não tem problema. Ele é meio hipnótico mesmo, eu comprei torto."
    "O consultório tem cheiro de café e de livro velho. A caixa de lenço está virada pra mim, com um lenço já puxado."
    "Minha mãe está do meu lado no sofá. Ela segura a bolsa no colo como se estivesse no metrô."
    helena "Quer me contar onde você estava agora?"
    mc "No sonho dessa noite."
    mc "Eu acordava na hora. Eu chegava. Ela me abria a porta, e a gente ia no parque."
    mc "Aí ela segurava a minha mão e perguntava por que eu não fui."
    "A minha mão ainda está gelada. Eu escondo embaixo da perna."
    helena "Ela perguntava assim? A Sayori que você conhecia falava desse jeito com você?"
    "Eu abro a boca pra dizer que sim."
    mc "...Não."
    mc "Ela pedia desculpa quando {i}eu{/i} pisava no pé {i}dela{/i}."
    helena "Então de quem era a voz?"
    "O relógio torto faz tique. Eu conto onze."
    mc "Minha."
    helena "É. Eu também acho."
    helena "Ela usou o rosto da sua amiga pra você escutar. Mas a pergunta é sua, e é com você que ela está sendo cruel."
    mc "E naquele dia de verdade? Eu fiquei lá até de noite, com ela no colo, e ninguém vinha."
    "Minha mãe para de mexer no zíper da bolsa."
    mae "Filho..."
    mae "As suas amigas chegaram às nove e quarenta. Da manhã."
    "..."
    mc "Não. Estava escuro."
    mae "Tinha sol, meu amor."
    "Quarenta minutos."
    "Eu procuro a noite na minha cabeça e ela está lá, inteira. A janela preta. O frio."
    helena "Isso acontece mais do que você imagina."
    helena "Num susto desse tamanho, a cabeça não guarda as horas direito. Você não está mentindo e não está ficando louco."
    helena "Pra você foi uma noite inteira. Eu acredito."
    mc "Eu quebrei o nariz da Monika. Eu apontei uma faca pra gente que eu gosto."
    mc "A mãe dela se curvou pra mim. Pra eu ir embora."
    helena "Sim. Isso aconteceu, e você vai ter que olhar pra isso."
    helena "Mas não hoje, tudo de uma vez, e não sozinho."

    play music t9 fadein 4.0
    mc "Ela me escreveu às sete e quarenta e um."
    mc "Eu acordei uma hora depois. Aí li \"urgente\" e pensei que fosse barata."
    mc "Eu ri. Eu estava deitado, e ri."
    "No clube eu quase contei. Eu menti no lugar. Agora saiu, e eu espero a cara da minha mãe mudar."
    "Ela só põe a mão nas minhas costas."
    helena "Se você tivesse acordado às sete e quarenta e um, podia ter sido diferente?"
    mc "Podia."
    helena "Talvez. Eu não vou te dizer que não, porque você ia perceber que eu estou chutando."
    helena "Mas olha o que você está fazendo. Você está lendo aquela mensagem já sabendo o final."
    helena "Às oito e quarenta e dois você tinha quatro mensagens e uma história de barata."
    "Eu quero discutir. Eu tenho a resposta pronta há semanas."
    "Ela não vem."
    helena "A Sayori estava doente fazia muito tempo. E escondia muito bem, inclusive de gente que olhava pra ela todo dia."
    mae "Ela almoçava lá em casa toda quinta."
    mae "Ela lavou a louça na última. Cantando. Eu falei pra minha irmã: \"essa menina é um sol\"."
    "A voz da minha mãe falha no \"sol\". Eu nunca tinha pensado que ela também estava procurando o dia em que devia ter percebido."
    if persistent.mod_abriu_porta:
        mae "Naquela noite, na porta, eu quase te falei. Mas você tinha respondido. Eu fiquei com medo de estragar."
    else:
        mae "Eu te bati. Eu nunca tinha te batido. Eu ouvi quatro segundos de silêncio e fiquei louca."
        mc "Eu sei. Eu contei também."
    "Eu puxo o lenço. Era pra isso que ele estava puxado."

    stop music fadeout 4.0
    helena "Eu vou te fazer uma pergunta direta, e qualquer resposta serve."
    helena "Com tudo isso, você tem pensado em morrer também?"
    "Minha mãe não se mexe. Ninguém olha pro relógio."
    menu:
        "\"Não. Mas eu queria parar de acordar às sete e quarenta e um.\"":
            $ resposta_helena = "nao"
            helena "Todo dia?"
            mc "Todo dia. Sem despertador."
            helena "Então a gente começa por aí. Pelo sono. É uma coisa que dá pra cuidar."
            helena "E se um dia essa resposta mudar, você me conta. Não precisa esperar a consulta."
        "\"Às vezes.\"":
            $ resposta_helena = "as vezes"
            "Sai baixinho. Mas sai."
            "Minha mãe pega a minha mão e aperta. Ela não chora, não grita, não sai correndo. Tudo que eu tinha medo que ela fizesse, ela não faz."
            helena "Obrigada por me dizer. Isso é difícil de falar em voz alta."
            helena "Hoje a gente não vai embora daqui sem combinar o que você faz quando esse pensamento vier, e pra quem você liga. Pode ser de madrugada."
            mae "Pra mim. Você me acorda. Eu quero ser acordada."
        "Não responder":
            $ resposta_helena = "silencio"
            "Eu olho pro cinzeiro vazio na mesa."
            helena "Tudo bem não saber responder agora. Eu vou perguntar de novo, hoje e semana que vem."
            helena "Eu prefiro ser a chata que pergunta."
            mae "Eu também vou perguntar. Já aviso."

    helena "A gente tem dez minutos. Me conta uma coisa dela que não seja daquele dia."
    "Eu abro a boca pra dizer que não consigo."
    mc "A luz do quarto dela ficava acesa até as três. Eu via da minha janela."
    mc "Quando a gente era criança eu piscava a minha duas vezes, e ela piscava a dela de volta. Era boa noite."
    mc "Uma hora eu parei. Eu achei que a gente já era grande."
    "Eu não sei quando o choro começou. Não é o do velório. Esse não ri."
    "Minha mãe chora junto, sem me mandar parar."
    if persistent.mod_cartaz_torto:
        mc "E ela colava tudo torto. Tem um cartaz dela no clube, quase caindo. A gente brigou pra ver quem lembrava direito o quanto era torto."
    else:
        mc "E ela colava tudo torto. Eu endireitei o último cartaz dela. Amanhã eu vou lá entortar de novo."
    helena "Como ela se chamava?"
    "Ela sabe como. Está escrito na ficha."
    "Ela quer que eu diga."
    $ renpy.pause(1.0, hard=True)
    mc "Sayori."
    "É a primeira vez que eu falo o nome dela sem ser chamando."
    window hide(None)
    $ renpy.pause(2.5, hard=True)
    scene black with Dissolve(3.0)
    $ renpy.pause(1.5, hard=True)
    return
