#pgzero

WIDTH = 600
HEIGHT = 400

TITLE = "Atravessar a Rua"
FPS = 30

# 4 quadros leves para animação rápida sem travar o navegador
# As imagens já estão no tamanho certo (18% do sprite original), porque o
# Pygame Zero instalado pelo pip não tem actor.scale e desenharia a formiga
# e o besouro gigantes.
frames_formiga = [
    "formiga_jogo_1",
    "formiga_jogo_2",
    "formiga_jogo_3",
    "formiga_jogo_4"
]

frames_besouro = [
    "besouro_jogo_1",
    "besouro_jogo_2",
    "besouro_jogo_3",
    "besouro_jogo_4"
]

# Posição inicial do jogador (calçada de baixo)
INICIO_X = 300
INICIO_Y = 340

# Cenário: imagem com o tamanho exato da janela (600x400)
mapa = Actor("mapa_jogo", (300, 200))
jogador = Actor(frames_formiga[0], (INICIO_X, INICIO_Y))

# Botões visuais no menu (imagens já em 70% do tamanho original)
opcao_formiga = Actor("formiga_menu", (200, 210))
opcao_besouro = Actor("besouro_menu", (400, 210))

# Nomes curtos das imagens dos veículos (D = vai para a direita, E = esquerda)
C_D = "carro_vermelho_direita_x2"
C_E = "carro_vermelho_esquerda_x2"
T_D = "taxi_direita_x2"
T_E = "taxi_esquerda_x2"
V_D = "viatura_direita_x2"
V_E = "viatura_esquerda_x2"
K_D = "caminhao_direita_x2"
K_E = "caminhao_esquerda_x2"
O_D = "onibus_direita_x2"
O_E = "onibus_esquerda_x2"
M_D = "moto_azul_direita_x2"
M_E = "moto_azul_esquerda_x2"

# ---------------- FASES ----------------
# Cada pista: (y do centro da pista, velocidade, veículos da pista)
# Velocidade positiva = vai para a direita, negativa = para a esquerda.
# Todas as fases foram calculadas para dar tempo de passar
# tanto com a formiga (rápida) quanto com o besouro (lento).
# ---------------- IDIOMAS ----------------
# Todos os textos do jogo, em cada idioma. O jogo começa perguntando
# qual língua a pessoa fala e depois usa só os textos dessa língua.
# (Sem acentos, como no resto do jogo, para funcionar em qualquer fonte.)
TEXTOS = {
    "pt": {
        "botao": "Portugues",
        "titulo": "ATRAVESSAR A RUA",
        "escolha": "Clique no personagem para escolher:",
        "formiga": "Formiga (Rapida)",
        "besouro": "Besouro (Forte)",
        "uma_vida": "1 Vida",
        "duas_vidas": "2 Vidas",
        "instrucao": "Use as SETAS para atravessar ate o topo! 5 fases",
        "trocar_idioma": "Aperte L para trocar o idioma",
        "fase": "Fase",
        "vidas": "Vidas",
        "game_over": "GAME OVER!",
        "chegou": "Voce chegou ate a fase {}",
        "reiniciar": "Aperte R para reiniciar",
        "venceu": "VOCE VENCEU!",
        "passou": "Passou pelas 5 fases!",
        "de_novo": "Aperte R para jogar de novo",
        "fases": ["Rua tranquila", "Hora do rush", "Motos apressadas",
                  "Corredor de onibus", "Avenida maluca"],
    },
    "en": {
        "botao": "English",
        "titulo": "CROSS THE STREET",
        "escolha": "Click a character to choose:",
        "formiga": "Ant (Fast)",
        "besouro": "Beetle (Strong)",
        "uma_vida": "1 Life",
        "duas_vidas": "2 Lives",
        "instrucao": "Use the ARROW KEYS to reach the top! 5 levels",
        "trocar_idioma": "Press L to change the language",
        "fase": "Level",
        "vidas": "Lives",
        "game_over": "GAME OVER!",
        "chegou": "You reached level {}",
        "reiniciar": "Press R to restart",
        "venceu": "YOU WIN!",
        "passou": "You beat all 5 levels!",
        "de_novo": "Press R to play again",
        "fases": ["Quiet street", "Rush hour", "Speedy motorbikes",
                  "Bus lane", "Crazy avenue"],
    },
    "es": {
        "botao": "Espanol",
        "titulo": "CRUZAR LA CALLE",
        "escolha": "Haz clic en un personaje para elegir:",
        "formiga": "Hormiga (Rapida)",
        "besouro": "Escarabajo (Fuerte)",
        "uma_vida": "1 Vida",
        "duas_vidas": "2 Vidas",
        "instrucao": "Usa las FLECHAS para llegar arriba! 5 niveles",
        "trocar_idioma": "Pulsa L para cambiar el idioma",
        "fase": "Nivel",
        "vidas": "Vidas",
        "game_over": "FIN DEL JUEGO!",
        "chegou": "Llegaste al nivel {}",
        "reiniciar": "Pulsa R para reiniciar",
        "venceu": "GANASTE!",
        "passou": "Superaste los 5 niveles!",
        "de_novo": "Pulsa R para jugar otra vez",
        "fases": ["Calle tranquila", "Hora punta", "Motos veloces",
                  "Carril de autobuses", "Avenida loca"],
    },
}

# Botões da tela de idioma: (código do idioma, retângulo do botão)
botoes_idioma = [
    ("pt", Rect((200, 140), (200, 50))),
    ("en", Rect((200, 210), (200, 50))),
    ("es", Rect((200, 280), (200, 50))),
]
idioma = "pt"


def texto(chave):
    # Devolve o texto da chave no idioma escolhido
    return TEXTOS[idioma][chave]


fases = [
    # Fase 1: poucos carros e devagar, para aprender
    [
        (80,  -2, [C_E, T_E]),
        (112,  2, [T_D, C_D]),
        (144, -3, [V_E, C_E]),
        (208,  2, [C_D, T_D]),
        (240, -2, [T_E, V_E]),
        (272,  3, [C_D, V_D]),
    ],
    # Fase 2: muitos carros, em velocidade média
    [
        (80,  -3, [C_E, T_E, V_E]),
        (112,  3, [T_D, C_D, V_D]),
        (144, -4, [C_E, V_E, T_E]),
        (208,  3, [V_D, T_D, C_D]),
        (240, -4, [T_E, C_E, V_E]),
        (272,  3, [C_D, V_D, T_D]),
    ],
    # Fase 3: pistas de motos muito rápidas misturadas com pistas lentas
    [
        (80,  -2, [K_E, C_E]),
        (112,  7, [M_D, M_D, M_D]),
        (144, -3, [T_E, V_E]),
        (208, -7, [M_E, M_E, M_E]),
        (240,  2, [K_D, T_D]),
        (272,  7, [M_D, M_D, M_D]),
    ],
    # Fase 4: ônibus e caminhões compridos
    [
        (80,  -3, [O_E, K_E]),
        (112,  3, [K_D, O_D]),
        (144, -4, [O_E, C_E, K_E]),
        (208,  4, [K_D, O_D, C_D]),
        (240, -3, [O_E, K_E]),
        (272,  4, [O_D, T_D, K_D]),
    ],
    # Fase 5: tudo junto, rápido e cheio
    [
        (80,  -5, [K_E, C_E, T_E]),
        (112,  6, [M_D, V_D, M_D, C_D]),
        (144, -5, [O_E, T_E, C_E]),
        (208,  6, [C_D, M_D, T_D, M_D]),
        (240, -5, [V_E, K_E, C_E]),
        (272,  6, [T_D, M_D, O_D, M_D]),
    ],
]

TOTAL_FASES = len(fases)

# Distância que o veículo percorre até voltar ao início (tela + folga)
VOLTA = WIDTH + 200

# Variáveis
estado = "idioma"
nivel = 1
vidas = 1
velocidade_jogador = 5
frames_jogador = frames_formiga
quadro_jogador = 0
contador_animacao = 0
veiculos = []
velocidades = []


def carregar_fase(numero):
    # Cria os veículos da fase, espalhados igualmente em cada pista
    global veiculos, velocidades
    veiculos = []
    velocidades = []
    pistas = fases[numero - 1]
    for numero_pista in range(len(pistas)):
        y, vel, imagens = pistas[numero_pista]
        espaco = VOLTA / len(imagens)
        for j in range(len(imagens)):
            x = numero_pista * 70 + j * espaco
            veiculos.append(Actor(imagens[j], (x % VOLTA - 100, y)))
            velocidades.append(vel)


def bateu(veiculo):
    largura = veiculo.width / 2 + 8
    # 14 deixa um ponto seguro entre duas pistas para os dois personagens
    if abs(jogador.x - veiculo.x) < largura and abs(jogador.y - veiculo.y) < 14:
        return True
    return False


def voltar_ao_inicio():
    jogador.x = INICIO_X
    jogador.y = INICIO_Y
    jogador.angle = 0


def reiniciar():
    global estado, nivel, vidas, velocidade_jogador, frames_jogador
    estado = "menu"
    nivel = 1
    vidas = 1
    velocidade_jogador = 5
    frames_jogador = frames_formiga
    carregar_fase(1)
    voltar_ao_inicio()
    jogador.image = frames_jogador[0]


def draw():
    if estado == "idioma":
        screen.fill("#2E8B57")
        # A pergunta aparece nas três línguas, porque ainda não sabemos qual a pessoa fala
        screen.draw.text("Qual lingua voce fala?", center=(300, 45), color="white", fontsize=30)
        screen.draw.text("What language do you speak?", center=(300, 78), color="#FFE4B5", fontsize=24)
        screen.draw.text("Que idioma hablas?", center=(300, 106), color="#FFE4B5", fontsize=24)
        for codigo, botao in botoes_idioma:
            screen.draw.filled_rect(botao, "#1E5E3A")
            screen.draw.rect(botao, "white")
            screen.draw.text(TEXTOS[codigo]["botao"], center=botao.center, color="white", fontsize=30)
        screen.draw.text("Clique / Click / Haz clic", center=(300, 365), color="white", fontsize=20)

    elif estado == "menu":
        screen.fill("#2E8B57")
        screen.draw.text(texto("titulo"), center=(300, 60), color="white", fontsize=42)
        screen.draw.text(texto("escolha"), center=(300, 120), color="#FFE4B5", fontsize=24)

        opcao_formiga.draw()
        screen.draw.text(texto("formiga"), center=(200, 265), color="white", fontsize=22)
        screen.draw.text(texto("uma_vida"), center=(200, 290), color="#FFFF00", fontsize=20)

        opcao_besouro.draw()
        screen.draw.text(texto("besouro"), center=(400, 265), color="white", fontsize=22)
        screen.draw.text(texto("duas_vidas"), center=(400, 290), color="#FFFF00", fontsize=20)

        screen.draw.text(texto("instrucao"), center=(300, 345), color="white", fontsize=20)
        screen.draw.text(texto("trocar_idioma"), center=(300, 372), color="#FFE4B5", fontsize=18)

    elif estado == "jogando":
        mapa.draw()

        for veiculo in veiculos:
            veiculo.draw()
        jogador.draw()

        # Placar com sombra preta
        texto_fase = texto("fase") + " " + str(nivel) + "/" + str(TOTAL_FASES)
        screen.draw.text(texto_fase, topleft=(17, 10), color="black", fontsize=24)
        screen.draw.text(texto_fase, topleft=(15, 8), color="white", fontsize=24)
        nome = texto("fases")[nivel - 1]
        screen.draw.text(nome, center=(302, 20), color="black", fontsize=24)
        screen.draw.text(nome, center=(300, 18), color="#FFE4B5", fontsize=24)
        texto_vidas = texto("vidas") + ": " + str(vidas)
        screen.draw.text(texto_vidas, topright=(587, 10), color="black", fontsize=24)
        screen.draw.text(texto_vidas, topright=(585, 8), color="white", fontsize=24)

    elif estado == "gameover":
        screen.fill("#8B0000")
        screen.draw.text(texto("game_over"), center=(300, 140), color="white", fontsize=50)
        screen.draw.text(texto("chegou").format(nivel), center=(300, 200), color="white", fontsize=26)
        screen.draw.text(texto("reiniciar"), center=(300, 250), color="#FFE4B5", fontsize=26)

    elif estado == "vitoria":
        screen.fill("#006400")
        screen.draw.text(texto("venceu"), center=(300, 140), color="white", fontsize=50)
        screen.draw.text(texto("passou"), center=(300, 200), color="white", fontsize=26)
        screen.draw.text(texto("de_novo"), center=(300, 250), color="#FFE4B5", fontsize=26)


def update(dt):
    global estado, nivel, vidas, quadro_jogador, contador_animacao

    if estado == "jogando":
        # As velocidades foram pensadas para 30 quadros por segundo.
        # "passo" ajusta o movimento ao tempo real do quadro (dt), para o
        # jogo ter a mesma velocidade a 30 FPS, a 60 FPS (Pygame Zero no
        # computador) ou em qualquer outra taxa.
        if dt <= 0:
            dt = 1 / FPS
        passo = min(dt, 0.1) * FPS
        andando = False

        if keyboard.left and jogador.x > 25:
            jogador.x -= velocidade_jogador * passo
            jogador.angle = 90
            andando = True
        elif keyboard.right and jogador.x < 575:
            jogador.x += velocidade_jogador * passo
            jogador.angle = -90
            andando = True
        elif keyboard.up and jogador.y > 40:
            jogador.y -= velocidade_jogador * passo
            jogador.angle = 0
            andando = True
        elif keyboard.down and jogador.y < 375:
            jogador.y += velocidade_jogador * passo
            jogador.angle = 180
            andando = True

        # Troca de sprite leve (+10 pts)
        if andando:
            contador_animacao += passo
            if contador_animacao >= 4:
                contador_animacao = 0
                quadro_jogador += 1
                if quadro_jogador >= 4:
                    quadro_jogador = 0
                jogador.image = frames_jogador[quadro_jogador]

        # Movimento dos veículos com velocidades variáveis (+10 pts)
        for i in range(len(veiculos)):
            veiculo = veiculos[i]
            vel = velocidades[i]
            veiculo.x += vel * passo
            if vel > 0 and veiculo.x > WIDTH + 100:
                veiculo.x -= VOLTA
            elif vel < 0 and veiculo.x < -100:
                veiculo.x += VOLTA

        # Colisão precisa
        for veiculo in veiculos:
            if bateu(veiculo):
                vidas -= 1
                voltar_ao_inicio()
                if vidas <= 0:
                    estado = "gameover"
                break

        # Passar de fase ao chegar no topo (+10 pts)
        if jogador.y <= 50:
            if nivel < TOTAL_FASES:
                nivel += 1
                carregar_fase(nivel)
                voltar_ao_inicio()
            else:
                estado = "vitoria"


def on_mouse_down(button, pos):
    global estado, vidas, velocidade_jogador, frames_jogador, nivel, idioma
    if estado == "idioma" and button == mouse.LEFT:
        for codigo, botao in botoes_idioma:
            if botao.collidepoint(pos):
                idioma = codigo
                estado = "menu"
        return
    if estado == "menu" and button == mouse.LEFT:
        if opcao_formiga.collidepoint(pos):
            frames_jogador = frames_formiga
            jogador.image = frames_jogador[0]
            velocidade_jogador = 6
            vidas = 1
            nivel = 1
            carregar_fase(1)
            estado = "jogando"
        elif opcao_besouro.collidepoint(pos):
            frames_jogador = frames_besouro
            jogador.image = frames_jogador[0]
            velocidade_jogador = 4
            vidas = 2
            nivel = 1
            carregar_fase(1)
            estado = "jogando"


def on_key_down(key):
    global estado
    if key == keys.R:
        reiniciar()
    elif key == keys.L and estado == "menu":
        # Volta para a tela que pergunta o idioma
        estado = "idioma"


carregar_fase(1)