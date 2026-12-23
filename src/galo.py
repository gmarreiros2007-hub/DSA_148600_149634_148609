import random


# Devolve o nome do jogo
def get_name():
    return "Jogo do Galo"


# Devolve as instruções do jogo
def get_instructions():
    return """Objetivo: fazer três X em linha antes de o computador fazer três O.
Regras: o jogador é o X e começa. Só se pode jogar em casas vazias.
Como jogar: escreva o número da linha (1 a 3) e o da coluna (1 a 3).
Fim: ganha quem completar uma linha, coluna ou diagonal. Tabuleiro cheio é empate.
Pontuação: vitória = 100, empate = 50, derrota = 0."""


# Mostra o tabuleiro
def mostrar(matriz):
    print("\n   1   2   3")
    for i in range(3):
        print(f"{i + 1}  {matriz[i][0]} | {matriz[i][1]} | {matriz[i][2]}")


# Pede a linha e a coluna até ser uma casa vazia e coloca o X
def jogada_jogador(matriz):
    while True:
        try:
            i = int(input("Linha (1 a 3): "))
            j = int(input("Coluna (1 a 3): "))
        except ValueError:
            print("Erro: deve introduzir um número inteiro.")
            continue

        if i < 1 or i > 3 or j < 1 or j > 3:
            print("Erro: a linha e a coluna devem estar entre 1 e 3.")
        elif matriz[i - 1][j - 1] != " ":
            print("Erro: essa casa está ocupada.")
        else:
            matriz[i - 1][j - 1] = "X"
            break


# Sorteia casas até encontrar uma vazia e coloca o O
def jogada_computador(matriz):
    i = random.randint(0, 2)
    j = random.randint(0, 2)
    while matriz[i][j] != " ":
        i = random.randint(0, 2)
        j = random.randint(0, 2)
    matriz[i][j] = "O"
    print(f"\nO computador jogou na linha {i + 1}, coluna {j + 1}.")


# Devolve True se o símbolo tiver três em linha
def ganhou(m, simbolo):
    for n in range(3):
        if m[n][0] == m[n][1] == m[n][2] == simbolo:
            return True
        if m[0][n] == m[1][n] == m[2][n] == simbolo:
            return True
    if m[0][0] == m[1][1] == m[2][2] == simbolo:
        return True
    if m[0][2] == m[1][1] == m[2][0] == simbolo:
        return True
    return False


# Joga uma partida e devolve a pontuação
def play():
    matriz = [[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]]
    mostrar(matriz)

    for jogada in range(9):
        if jogada % 2 == 0:
            jogada_jogador(matriz)
        else:
            jogada_computador(matriz)
        mostrar(matriz)

        if ganhou(matriz, "X"):
            print("Ganhou!")
            return 100
        if ganhou(matriz, "O"):
            print("O computador ganhou.")
            return 0

    print("Empate!")
    return 50
