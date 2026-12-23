import random

VITORIAS_PARA_GANHAR = 3
OPCOES = ["Pedra", "Papel", "Tesoura"]
VENCE = {"Pedra": "Tesoura", "Tesoura": "Papel", "Papel": "Pedra"}


# Devolve o nome do jogo
def get_name():
    return "Pedra, Papel ou Tesoura"


# Devolve as instruções do jogo
def get_instructions():
    return f"""Objetivo: ser o primeiro a vencer {VITORIAS_PARA_GANHAR} rondas contra o computador.
Regras: Pedra vence Tesoura, Tesoura vence Papel, Papel vence Pedra.
Como jogar: em cada ronda escreva 1 (Pedra), 2 (Papel) ou 3 (Tesoura).
Fim: ganha quem chegar primeiro a {VITORIAS_PARA_GANHAR} vitórias. Os empates não contam.
Pontuação: se ganhar, 100 pontos menos 20 por cada ronda perdida.
           Se perder, 10 pontos por cada ronda ganha."""


# Pede a opção do jogador até ser válida
def pedir_escolha():
    while True:
        try:
            numero = int(input("\n1. Pedra  2. Papel  3. Tesoura: "))
            if 1 <= numero <= 3:
                return OPCOES[numero - 1]
            print("Erro: escolha 1, 2 ou 3.")
        except ValueError:
            print("Erro: deve introduzir um número inteiro.")


# Joga uma partida e devolve a pontuação
def play():
    vitorias = 0
    derrotas = 0

    while vitorias < VITORIAS_PARA_GANHAR and derrotas < VITORIAS_PARA_GANHAR:
        jogador = pedir_escolha()
        computador = random.choice(OPCOES)
        print(f"Jogador: {jogador} | Computador: {computador}")

        if jogador == computador:
            print("Empate!")
        elif VENCE[jogador] == computador:
            print("Ganhou a ronda!")
            vitorias = vitorias + 1
        else:
            print("Perdeu a ronda.")
            derrotas = derrotas + 1
        print(f"Resultado: Jogador {vitorias} - {derrotas} Computador")

    if vitorias == VITORIAS_PARA_GANHAR:
        print("\nVenceu a partida!")
        return 100 - 20 * derrotas
    print("\nO computador venceu a partida.")
    return 10 * vitorias
