#pgzero

WIDTH = 600
HEIGHT = 400

TITLE = "Atravessar a Rua"
FPS = 30

# 4 quadros leves para animação rápida sem travar o navegador
frames_formiga = [
    "formiga_andando_1_3x",
    "formiga_andando_5_3x",
    "formiga_andando_9_3x",
    "formiga_andando_13_3x"
]

frames_besouro = [
    "besouro_andando_1_3x",
    "besouro_andando_5_3x",
    "besouro_andando_9_3x",
    "besouro_andando_13_3x"
]

# Tamanho da formiga e do besouro no jogo (0.15 = menor, 0.22 = maior)
ESCALA_JOGADOR = 0.18

# Posição inicial do jogador (calçada de baixo)
INICIO_X = 300
INICIO_Y = 340

# Cenário: imagem com o tamanho exato da janela (600x400)
mapa = Actor("mapa_jogo", (300, 200))
jogador = Actor("formiga_andando_1_3x", (INICIO_X, INICIO_Y), size = (32,32))
jogador.scale = ESCALA_JOGADOR

# Botões visuais no menu
opcao_formiga = Actor("formiga_andando_1_3x", (200, 210))
opcao_formiga.scale = 0.7
opcao_besouro = Actor("besouro_andando_1_3x", (400, 210))
opcao_besouro.scale = 0.7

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
nomes_fases = [
    "Rua tranquila",
    "Hora do rush",
    "Motos apressadas",
    "Corredor de onibus",
    "Avenida maluca",
]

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
estado = "menu"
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
    jogador.scale = ESCALA_JOGADOR


def draw():
    if estado == "menu":
        screen.fill("#2E8B57")
        screen.draw.text("ATRAVESSAR A RUA", center=(300, 60), color="white", fontsize=42)
        screen.draw.text("Clique no personagem para escolher:", center=(300, 120), color="#FFE4B5", fontsize=24)

        opcao_formiga.draw()
        screen.draw.text("Formiga (Rapida)", center=(200, 265), color="white", fontsize=22)
        screen.draw.text("1 Vida", center=(200, 290), color="#FFFF00", fontsize=20)

        opcao_besouro.draw()
        screen.draw.text("Besouro (Forte)", center=(400, 265), color="white", fontsize=22)
        screen.draw.text("2 Vidas", center=(400, 290), color="#FFFF00", fontsize=20)

        screen.draw.text("Use as SETAS para atravessar ate o topo! 5 fases", center=(300, 355), color="white", fontsize=20)

    elif estado == "jogando":
        mapa.draw()

        for veiculo in veiculos:
            veiculo.draw()
        jogador.draw()

        # Placar com sombra preta
        texto_fase = "Fase " + str(nivel) + "/" + str(TOTAL_FASES)
        screen.draw.text(texto_fase, topleft=(17, 10), color="black", fontsize=24)
        screen.draw.text(texto_fase, topleft=(15, 8), color="white", fontsize=24)
        nome = nomes_fases[nivel - 1]
        screen.draw.text(nome, center=(302, 20), color="black", fontsize=24)
        screen.draw.text(nome, center=(300, 18), color="#FFE4B5", fontsize=24)
        screen.draw.text("Vidas: " + str(vidas), topright=(587, 10), color="black", fontsize=24)
        screen.draw.text("Vidas: " + str(vidas), topright=(585, 8), color="white", fontsize=24)

    elif estado == "gameover":
        screen.fill("#8B0000")
        screen.draw.text("GAME OVER!", center=(300, 140), color="white", fontsize=50)
        screen.draw.text("Voce chegou ate a fase " + str(nivel), center=(300, 200), color="white", fontsize=26)
        screen.draw.text("Aperte R para reiniciar", center=(300, 250), color="#FFE4B5", fontsize=26)

    elif estado == "vitoria":
        screen.fill("#006400")
        screen.draw.text("VOCE VENCEU!", center=(300, 140), color="white", fontsize=50)
        screen.draw.text("Passou pelas 5 fases!", center=(300, 200), color="white", fontsize=26)
        screen.draw.text("Aperte R para jogar de novo", center=(300, 250), color="#FFE4B5", fontsize=26)


def update(dt):
    global estado, nivel, vidas, quadro_jogador, contador_animacao

    if estado == "jogando":
        andando = False

        if keyboard.left and jogador.x > 25:
            jogador.x -= velocidade_jogador
            jogador.angle = 90
            andando = True
        elif keyboard.right and jogador.x < 575:
            jogador.x += velocidade_jogador
            jogador.angle = -90
            andando = True
        elif keyboard.up and jogador.y > 40:
            jogador.y -= velocidade_jogador
            jogador.angle = 0
            andando = True
        elif keyboard.down and jogador.y < 375:
            jogador.y += velocidade_jogador
            jogador.angle = 180
            andando = True

        # Troca de sprite leve (+10 pts)
        if andando:
            contador_animacao += 1
            if contador_animacao >= 4:
                contador_animacao = 0
                quadro_jogador += 1
                if quadro_jogador >= 4:
                    quadro_jogador = 0
                jogador.image = frames_jogador[quadro_jogador]
                jogador.scale = ESCALA_JOGADOR

        # Movimento dos veículos com velocidades variáveis (+10 pts)
        for i in range(len(veiculos)):
            veiculo = veiculos[i]
            vel = velocidades[i]
            veiculo.x += vel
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
    global estado, vidas, velocidade_jogador, frames_jogador, nivel
    if estado == "menu" and button == mouse.LEFT:
        if opcao_formiga.collidepoint(pos):
            frames_jogador = frames_formiga
            jogador.image = frames_jogador[0]
            jogador.scale = ESCALA_JOGADOR
            velocidade_jogador = 6
            vidas = 1
            nivel = 1
            carregar_fase(1)
            estado = "jogando"
        elif opcao_besouro.collidepoint(pos):
            frames_jogador = frames_besouro
            jogador.image = frames_jogador[0]
            jogador.scale = ESCALA_JOGADOR
            velocidade_jogador = 4
            vidas = 2
            nivel = 1
            carregar_fase(1)
            estado = "jogando"


def on_key_down(key):
    if key == keys.R:
        reiniciar()


carregar_fase(1)