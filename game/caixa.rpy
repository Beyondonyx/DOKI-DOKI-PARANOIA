# caixa.rpy
# A caixa do clube antigo: cenarios da cidade, manhas, escola e a historia que liga os dias 3 a 16.
# Cenarios: Kimagure After (gakaisozai.seesaa.net) e Minchirie (min-chi.material.jp)

default casual = False
default roupa = ""
default livros_devolvidos = 0

image bg shopping = "mod_assets/bg/shopping.png"
image bg shopping_fechado = "mod_assets/bg/shopping_fechado.png"
image bg cafe_dia = "mod_assets/bg/cafe_dia.png"
image bg cafe_tarde = "mod_assets/bg/cafe_tarde.png"
image bg cafe_noite = "mod_assets/bg/cafe_noite.png"
image bg centro_dia = "mod_assets/bg/centro_dia.png"
image bg centro_tarde = "mod_assets/bg/centro_tarde.png"
image bg centro_noite = "mod_assets/bg/centro_noite.png"
image bg centro_chuva = "mod_assets/bg/centro_chuva.png"
image bg trem_dia = "mod_assets/bg/trem_dia.png"
image bg trem_tarde = "mod_assets/bg/trem_tarde.png"
image bg lago_dia = "mod_assets/bg/lago_dia.png"
image bg lago_tarde = "mod_assets/bg/lago_tarde.png"
image bg biblioteca_dia = "mod_assets/bg/biblioteca_dia.png"
image bg biblioteca_tarde = "mod_assets/bg/biblioteca_tarde.png"

define haruko = Character("tr(u'Dona Haruko')", dynamic=True, who_size=19, what_prefix='"', what_suffix='"', ctc="ctc", ctc_position="fixed")
define vice = Character("tr(u'Vice-diretor')", dynamic=True, who_size=19, what_prefix='"', what_suffix='"', ctc="ctc", ctc_position="fixed")
define kenji = Character(u"Kenji", what_prefix='"', what_suffix='"', ctc="ctc", ctc_position="fixed")
define alguem = Character(u"???", what_prefix='"', what_suffix='"', ctc="ctc", ctc_position="fixed")

init python:
    # Estes cenarios ainda nao existem. Quando o arquivo entrar em mod_assets/bg, o jogo passa a usar sozinho.
    for _nome, _reserva in (("praia", "lago_dia"), ("enfermaria", "consultorio"), ("livraria", "biblioteca_tarde"), ("karaoke", "cafe_noite")):
        _arq = "mod_assets/bg/" + _nome + ".png"
        renpy.image(("bg", _nome), _arq if renpy.loadable(_arq) else "mod_assets/bg/" + _reserva + ".png")

    # Roupa de verao: o corpo e novo, o rosto e o do proprio jogo. Assim todas as expressoes funcionam.
    # A 2a pose (braco levantado) entra sozinha quando existir o arquivo <nome>_2.png.
    import re as _re
    _ROSTOS = {"sayori": "abcdefghijklmnopqrstuvwxy", "natsuki": "abcdefghijklmnopqrstuvwxyz", "yuri": "abcdefghijklmnopqrstuvw", "monika": "abcdefghijklmnopqr"}
    for _g in _ROSTOS:
        _p1 = "mod_assets/personagens/verao/" + _g + "_1.png"
        _p2 = "mod_assets/personagens/verao/" + _g + "_2.png"
        if not renpy.loadable(_p2):
            _p2 = _p1
        _pos = (18, 22) if _g == "natsuki" else (0, 0)
        for _l in _ROSTOS[_g]:
            for _n in "12345":
                renpy.image((_g, _n + "v" + _l), im.Composite((960, 960), (0, 0), _p1 if _n in "12" else _p2, _pos, _g + "/" + _l + ".png"))

    # Fora da escola as meninas trocam de roupa sem precisar mudar cada fala.
    _show_do_jogo = renpy.show
    def _show_com_roupa(name, *args, **kwargs):
        letra = "v" if store.roupa == "verao" else ("b" if store.casual else "")
        if letra and isinstance(name, tuple) and len(name) == 2 and name[0] in _ROSTOS:
            _m = _re.match(r"^(\d+)([a-z])$", name[1])
            if _m:
                _novo = (name[0], _m.group(1) + letra + _m.group(2))
                if _novo in renpy.display.image.images:
                    name = _novo
        return _show_do_jogo(name, *args, **kwargs)
    renpy.show = _show_com_roupa
    config.show = _show_com_roupa


# =============================================================================
# As manhas. O jeito como a Sayori aparece e a pista de como ela esta.
# =============================================================================
label caminho_sayori:
    # Uma linha so, que muda com a sanidade de verdade.
    if san["sayori"] >= 60:
        "Sete e quarenta. Ela já está na esquina, comendo uma torrada e ofendida por eu ter demorado."
    elif san["sayori"] >= 45:
        "Sete e quarenta e oito. Ela vem correndo com um sapato na mão."
    elif san["sayori"] >= 30:
        "Sete e cinquenta e cinco. Eu já ia tocar a campainha quando a porta abriu. O laço está do lado errado."
    else:
        "Oito e três. Ela sai devagar, pede desculpa, e depois pede desculpa por ter pedido desculpa."
    return

label manha_3:
    play music t2 fadein 1.0
    show sayori 1x at t11
    s "Bom dia! Você fez a lição de matemática?"
    mc "Fiz."
    s 1q "Que orgulho. Posso orgulhar de perto?"
    scene bg corridor with Dissolve(0.8)
    show sayori 4r at t11
    "Ela copia no parapeito da janela, em pé, com a letra redonda dela. No fim da folha desenha um sol usando óculos."
    s 4q "Pronto. O sol é meu. Assim ninguém desconfia."
    return

label manha_4:
    play music t2 fadein 1.0
    call caminho_sayori
    scene bg corridor with Dissolve(0.8)
    "O corredor virou um rio de papelão. A biblioteca vai mudar de prédio e alguém achou que uma sexta-feira era um bom dia pra isso."
    show natsuki 4e at t11
    n "Me empurraram uma caixa de enciclopédia. Eu tenho cara de carrinho?"
    mc "Quer ajuda?"
    n 4c "Pega embaixo. Não embaixo ASSIM, a minha mão tá aí."
    hide natsuki with Dissolve(0.3)
    scene bg club_day with Dissolve(0.8)
    play music t3 fadein 1.0
    show monika 1d at t41
    show sayori 4m at t42
    show yuri 1f at t43
    show natsuki 1c at t44
    with Dissolve(0.4)
    s "Gente. GENTE. Eu achei um tesouro."
    "Ela põe na mesa uma caixa mole de umidade. Na tampa, em caneta desbotada: \"Clube de Literatura\"."
    m "A gente não tem caixa nenhuma. O clube tem um mês."
    show yuri 1a at t43
    y "Este não é o nosso. Olhem a data das fichas. Tem mais de vinte anos."
    "Dentro tem doze livros. Cada um com uma ficha presa por um clipe enferrujado: um nome, um dia, um lugar da cidade."
    show natsuki 1k at t44
    n "São livros que pegaram emprestado e nunca voltaram?"
    y 1f "Ou o contrário. Que alguém ficou de entregar e nunca entregou."
    show sayori 4b at t42
    s "O homem da mudança falou que era pra jogar fora."
    "Ninguém fala nada por um tempinho. A Monika passa o dedo na poeira da tampa, em cima da palavra \"Clube\"."
    show monika 2b at t41
    m "Doze livros, cinco pessoas. A gente devolve."
    n 4e "Pra gente de VINTE ANOS atrás?"
    m 2a "Eu peço duas semanas pra escola. Se der errado, pelo menos a gente passeou."
    show sayori 4r at t42
    s "Passeio! Ela falou passeio! Tá na ata!"
    stop music fadeout 1.5
    return

label manha_7:
    play music t3 fadein 1.0
    return

# De tarde, no dia da chuva.
label clube_7:
    "Metade da caixa pegou goteira. A sala do clube virou um varal: doze livros abertos de barriga pra baixo no encosto das cadeiras."
    show yuri 1f at t11
    y "Uma folha de papel entre cada dez páginas. Sem apertar. Papel molhado lembra de tudo que fazem com ele."
    "Eu troco as folhas do livro de terror. Na margem da página quarenta tem uma pergunta a lápis. Embaixo, em outra letra, uma resposta."
    mc "Yuri. Tinha duas pessoas conversando aqui dentro."
    show yuri 2m at t11
    "Ela larga tudo. Lê a pergunta. Lê a resposta. Senta no chão mesmo, com o livro no colo."
    y 2c "Elas não assinaram. Que coisa mais bonita."
    hide yuri with Dissolve(0.4)
    return

label manha_8:
    play music t3 fadein 1.0
    call caminho_sayori
    scene bg corridor with Dissolve(0.8)
    show monika 1a at t11
    vice "Senhorita. Aquela caixa ainda está na sala do clube."
    m 1b "Está! A gente está devolvendo os livros. Já foram três."
    vice "Eu preciso da prateleira até sexta. E, sendo sincero, uma sala inteira para cinco pessoas também é uma coisa que eu preciso rever."
    m 1a "Claro. Eu entendo."
    "Ele vai embora. Ela continua sorrindo pro lugar onde ele estava."
    m 1c "Você ouviu, né."
    mc "Ouvi."
    m 1i "Amanhã eu falo com ele direito. Hoje eu preciso treinar em alguém."
    $ livros_devolvidos = 3
    return

label manha_9:
    play music t3 fadein 1.0
    call caminho_sayori
    scene bg corridor with Dissolve(0.8)
    show monika 2a at t11
    "Dez da manhã. A Monika parou o vice-diretor no meio do corredor. Tem uns vinte alunos fingindo que não estão ouvindo."
    m "O senhor disse que são cinco pessoas. São cinco pessoas que em uma semana fizeram três famílias ligarem pra escola pra agradecer."
    m 2b "O senhor pode checar com a secretaria. Eu chequei."
    vice "..."
    vice "Mais uma semana."
    m 2j "Obrigada! Tenha um ótimo dia!"
    show monika 1g at t11
    "Ele some na escada. Ela dá três passos até a parede e encosta a mão aberta nela, como quem confere se é firme."
    menu:
        "Ninguém mais está olhando."
        "\"Você foi incrível.\"":
            $ mexe("monika", r=2, a=6)
            m 1j "Fui, né?"
            "Ela tira a mão da parede. Ficou uma marca úmida, do tamanho certo."
        "Encostar na parede do lado dela":
            $ mexe("monika", r=4, s=5)
            m 1m "Minha perna está tremendo."
            mc "A minha também, e eu só assisti."
            m 1l "Idiota."
            $ lembra("monika", u"As pernas tremendo no corredor")
        "\"E se ele tivesse dito não?\"":
            $ mexe("monika", r=1, s=1)
            m 1i "Eu tinha um segundo discurso. E um terceiro."
    scene bg club_day with Dissolve(0.8)
    play music t5 fadein 1.0
    show natsuki 4o at t21
    show yuri 1n at t22
    n "Isso aqui é a primeira edição. A PRIMEIRA EDIÇÃO. Tava embaixo de um dicionário!"
    y 1h "Não encoste sem luva!"
    n 4c "Você também? Finalmente alguém com juízo nesse clube."
    show yuri 1b at t22
    y "É um documento histórico."
    show natsuki 4y at t21
    n "Ouviram? Mangá. É. Documento. Histórico. A Yuri que falou."
    y 1d "Eu falei sem pensar. Mas mantenho."
    $ mexe("natsuki", s=1)
    $ mexe("yuri", s=1)
    return

label manha_10:
    play music t2 fadein 1.0
    call caminho_sayori
    scene bg class_day with Dissolve(0.8)
    "No almoço cada uma lê um livro da caixa. A Sayori lê de cabeça pra baixo, porque a capa também está, e ela quer entender a ideia."
    show sayori 1l at t11
    s "Tem dois ingressos aqui dentro! De um parque! Ninguém usou."
    s 1b "Quem compra ingresso e não vai?"
    "Ela guarda os dois de volta na página certa, com muito cuidado."
    return

label manha_11:
    play music t3 fadein 1.0
    call caminho_sayori
    scene bg class_day with Dissolve(0.8)
    "A carteira da Yuri está vazia na primeira aula. Ela entra na segunda, com a manga abotoada até o pulso, e diz que foi o trem."
    "Ela vem a pé pra escola."
    scene bg club_day with Dissolve(0.8)
    $ livros_devolvidos = 6
    show monika 1d at t21
    show natsuki 1c at t22
    m "Seis de doze. E olhem o que caiu do atlas."
    "É uma foto. Esta sala, com outras cortinas. Cinco alunos espremidos num banco, um deles fazendo chifre no do lado."
    n "Atrás tem os nomes."
    show natsuki 1k at t22
    n "...Tem quatro nomes."
    "Eu conto as pessoas de novo. São cinco."
    m 1c "Vai ver a quinta foi quem escreveu."
    n 1c "Aí a pessoa não ia pôr o próprio nome?"
    "A Monika prende a foto no mural. Ninguém tem uma resposta, e a gente deixa ela lá, olhando."
    return

label manha_13:
    show monika 1b at t11
    m "Bom dia! Eu sei que é domingo. Eu trouxe papelzinho dobrado."
    "Sorteio de duplas. Dois livros, dois endereços, e uma pessoa sobra pra comprar lanche. Eu tiro um papel do estojo dela."
    $ _dupla = menos_vista()
    scene bg lago_dia with Dissolve(0.8)
    play music t2 fadein 1.0
    "O endereço é uma casa do outro lado do lago. A gente anda quarenta minutos pela passarela de madeira."
    if _dupla == "sayori":
        show sayori 1a at t11
        s "Faz tempo que a gente não faz uma coisa só nós dois, né."
        mc "A gente mora do lado."
        s 1d "Morar do lado não conta. Eu moro do lado do carteiro também."
    elif _dupla == "natsuki":
        show natsuki 1c at t11
        n "Então. A gente quase nem se fala."
        mc "É que você me ameaça."
        n 1y "Aquilo sou eu falando. Você ia saber se prestasse atenção."
    elif _dupla == "yuri":
        show yuri 1f at t11
        y "Eu preparei quatro assuntos, para o caso de haver silêncio."
        mc "E tem silêncio?"
        y 1c "Tem. É do tipo bom. Vou economizar os assuntos."
    else:
        show monika 1e at t11
        m "Eu não roubei no sorteio. Só pra constar."
        mc "Eu não falei nada."
        m 1l "Eu sei. Eu fiquei com medo de você pensar."
    "Ninguém atende na casa. Um gato cinza sai pela janela, senta em cima do livro e fecha os olhos."
    mc "Acho que ele assinou o recibo."
    $ mexe(_dupla, r=5, s=5)
    $ lembra(_dupla, u"O gato que assinou o recibo")
    "No portão tem um bilhete velho, escrito \"volto logo\". A gente deixa o livro num saco plástico, embaixo do bilhete."
    $ livros_devolvidos = 9
    return

label manha_14:
    play music t3 fadein 1.0
    call caminho_sayori
    scene bg corridor with Dissolve(0.8)
    "Agora a escola tem um nome pra gente: \"o clube que devolve livro\"."
    if "natsuki" in fora:
        show monika 1e at t11
        m "Uma menina do primeiro ano perguntou pela Natsuki. Queria pedir ajuda pra achar o livro da avó."
        m 1g "Eu falei que ela volta logo. Eu espero que seja verdade."
        return
    show natsuki 4d at t11
    n "Uma menina do primeiro ano me parou pra perguntar se eu achava o livro da avó dela. Me parou! No corredor! Como se eu fosse alguém!"
    mc "Você é alguém."
    n 4h "Ah, cala a boca."
    n 4j "...Eu falei que ia procurar."
    return

label manha_15:
    play music t3 fadein 1.0
    call caminho_sayori
    scene bg class_day with Dissolve(0.8)
    if san["sayori"] < 45:
        "Na chamada, o professor diz o nome da Sayori duas vezes. Ela responde na segunda, sorrindo, com a marca do caderno no rosto."
    else:
        "Na chamada, a Sayori responde \"presente\" e tira da mochila um presente. É uma maçã. O professor fica sem saber o que fazer."
    return

label manha_16:
    play music t2 fadein 1.0
    call caminho_sayori
    scene bg corridor with Dissolve(0.8)
    if "yuri" in fora:
        show monika 1c at t11
        m "Sobrou um. A Yuri tinha separado, com um bilhete: \"este é o mais importante\". Não tem nome nem endereço. Só um desenho."
        "É uma xícara. Do lado, cinco risquinhos, desses que a gente faz pra contar."
        m 1e "Eu mandei uma foto pra ela. Ela respondeu na hora. É a xícara da placa de um café, depois da estação."
        return
    show yuri 1f at t11
    y "Sobrou um. O último não tem nome nem endereço. Só um desenho na ficha."
    "É uma xícara. Do lado, cinco risquinhos, desses que a gente faz pra contar."
    y 1c "Eu conheço esta xícara. É a da placa de um café, depois da estação."
    return


# ----- Dia 6: o Kenji ------------------------------------------------------------
label domingo_kenji:
    scene bg centro_dia with Dissolve(0.8)
    play music t3 fadein 1.0
    show natsuki 1c at t31
    show yuri 1a at t32
    show monika 1b at t33
    with Dissolve(0.4)
    "Nove da manhã, centro. A Sayori mandou \"tô indo!!\" às oito, e às oito e dez mandou a mesma mensagem, dormindo."
    m "\"Kenji, segundo B. Rua do relógio, número sete.\" É aqui."
    n 1e "É uma loja de ferragem."
    "O homem atrás do balcão deve ter uns quarenta anos e um lápis na orelha."
    kenji "Kenji sou eu. Segundo B? Nossa. Quem mandou vocês?"
    show yuri 1f at t32
    y "O senhor pegou este livro emprestado. Ou ia pegar. A ficha não explica."
    kenji "Eu não lembro disso, não. Eu nem gostava de ler."
    "Ele abre na primeira página, por educação. Vira pra segunda. Um cliente entra, pergunta de um parafuso, espera, e vai embora."
    show natsuki 1k at t31
    n "Moço?"
    kenji "...Era pra uma prova. Uma menina do clube falou que eu ia gostar. Eu falei que ela tava doida."
    "Ele olha o relógio da parede. Vira a placa da porta para \"fechado\", em pleno domingo de promoção, e puxa um banquinho."
    kenji "Vocês me dão licença? É que ela tinha razão, pelo jeito."
    show monika 1m at t33
    "Na calçada ninguém fala nada por meio quarteirão."
    n 1j "Tá. Isso foi legal. Não vou repetir."
    $ livros_devolvidos = 1
    $ mexe("natsuki", s=1)
    $ mexe("yuri", s=1)
    $ mexe("monika", s=1)
    scene bg bedroom with Dissolve(0.8)
    play music t8 fadein 1.0
    return


# ----- Dia 14: a aluna do primeiro ano ---------------------------------------------
label clube_14:
    "De tarde ela aparece na porta do clube. Segura a alça da mochila com as duas mãos."
    alguem "É aqui que devolve livro?"
    show yuri 1f at t11
    y "É... sim. Pode entrar. Você quer chá?"
    "A Yuri nunca oferece chá primeiro. Todo mundo olha pra ela. Ela percebe, e serve com muita dignidade."
    alguem "Minha avó dizia que tinha um clube aqui. Que foi a melhor época. Aí eu perguntei por que acabou, e ela falou que não sabia. Que um dia parou."
    show monika 1c at t21
    show yuri 1e at t22
    m "Só parou?"
    alguem "É. Ninguém brigou nem nada."
    "A Monika anota. Depois risca o que anotou."
    $ mexe("yuri", s=2)
    return


# ----- Dia 16: o cafe -------------------------------------------------------------
label cafe_haruko:
    scene bg cafe_tarde with Dissolve(1.0)
    play music t8 fadein 1.5
    show monika 1a at t41
    show sayori 1c at t42
    if "yuri" not in fora:
        show yuri 1a at t43
    if "natsuki" not in fora:
        show natsuki 1c at t44
    with Dissolve(0.5)
    "A placa tem a mesma xícara. Dentro cheira a café e a madeira velha. A dona do lugar seca um copo, olha a ficha na minha mão, e para de secar."
    haruko "Onde é que vocês acharam isso?"
    m "No depósito da escola. A senhora conhece?"
    haruko "Fui eu que desenhei."
    "Ela chama a Haruko. Dona Haruko, agora. Ela aponta com o queixo uma mesa no fundo, perto da janela. Cinco cadeiras."
    show sayori 1b at t42
    s "Cinco. Que nem a gente."
    if fora:
        "Hoje não somos cinco. Ninguém corrige ela."
        haruko "Hoje faltou gente, pelo que eu vejo."
    else:
        haruko "Que nem vocês."
    haruko "Era eu, a Emi, o Kenji não, o Kenji só comia o nosso lanche. Era eu, a Emi, o Taro, a Mitsu. E o Shun."
    if "natsuki" in fora:
        m 1d "A foto só tem quatro nomes."
    else:
        show natsuki 1k at t44
        n "A foto só tem quatro nomes."
    haruko "Eu sei. Fui eu que escrevi."
    stop music fadeout 3.0
    "Ela puxa a quinta cadeira um palmo pra fora. Fica com a mão no encosto."
    haruko "O Shun era o engraçado. Toda turma tem um. Aí ele faltou numa terça. Faltou na quinta. A gente falou: deve estar gripado."
    haruko "Na outra semana ele não veio também."
    play music t9 fadein 2.0
    haruko "A gente reparou, sabe? Os quatro. Eu achei que a Emi ia ligar. A Emi achou que era eu. O Taro disse que não queria ser chato."
    if "yuri" in fora:
        mc "E ninguém ligou."
    else:
        show yuri 1v at t43
        y "E ninguém ligou."
    haruko "Quando eu liguei, a família tinha mudado de cidade fazia um mês. Ele tinha passado um tempo bem ruim, e a gente soube por um vizinho."
    show monika 1o at t41
    m "Ele está bem?"
    haruko "Está. Tem dois filhos, e continua engraçado. A gente se fala no Natal."
    haruko "Mas eu nunca mais consegui escrever o nome dele naquela foto. Porque ele ia perguntar por que eu demorei."
    "Ninguém mexe no café. Uma colher encosta num pires e faz barulho demais."
    show sayori 1d at t42
    s "Talvez ele não quisesse incomodar."
    haruko "Foi o que ele falou. Com essas palavras."
    show sayori 1q at t42
    "A Sayori sorri e toma o chocolate dela inteiro, de uma vez. Fica com um bigode de espuma. Todo mundo ri, com alívio."
    menu:
        "Eu olho pra ela um segundo a mais que os outros."
        "Rir também":
            "Eu rio. Ela aponta pro próprio bigode, orgulhosa."
        "Guardar isso comigo":
            $ mexe("sayori", s=1, a=2)
            "Ela me vê olhando. Limpa a boca com as costas da mão e pergunta que horas são."
        "Dizer à Monika, na saída: \"liga pra ela amanhã também\"":
            $ avisa_rede("haruko")
            $ mexe("sayori", s=4, a=-4)
            show monika 1c at t41
            m 1c "Pra Sayori? Por quê?"
            mc "Não sei. Pra não ficar um esperando o outro."
            "Ela pensa. Tira a caneta do bolso e escreve na própria mão."
    haruko "Fica com o livro, menina. Era o dele. Ele deixou de propósito, disse que um dia ia aparecer uma turma nova."
    "Ela dá o livro pra Sayori. Antes de sair, empurra a quinta cadeira de volta pro lugar, bem encostada na mesa."
    $ livros_devolvidos = 12
    $ lembra("sayori", u"A quinta cadeira do café")
    $ lembra("monika", u"A foto com quatro nomes")
    return
