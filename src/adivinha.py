import random

MINIMO = 1
MAXIMO = 100


# Devolve o nome do jogo
def get_name():
    return "Adivinha o Número"


# Devolve as instruções do jogo
def get_instructions():
    return f"""Objetivo: descobrir o número secreto entre {MINIMO} e {MAXIMO}.
Regras: após cada tentativa, o jogo diz se o número é superior ou inferior.
Como jogar: escreva um número inteiro e prima Enter.
Fim: ganha quando descobrir o número. Não há derrota.
Pontuação: 100 pontos, menos 10 por cada tentativa a mais. Mínimo: 10 pontos."""


# Joga uma partida e devolve a pontuação
def play():
    secreto = random.randint(MINIMO, MAXIMO)
    tentativas = 0
    palpite = 0
    print(f"O número secreto está entre {MINIMO} e {MAXIMO}.")

    while palpite != secreto:
        try:
            palpite = int(input("O seu palpite: "))
        except ValueError:
            print("Erro: deve introduzir um número inteiro.")
            continue

        if palpite < MINIMO or palpite > MAXIMO:
            print(f"Erro: o número deve estar entre {MINIMO} e {MAXIMO}.")
            continue

        tentativas = tentativas + 1
        if secreto > palpite:
            print("O número secreto é SUPERIOR.")
        elif secreto < palpite:
            print("O número secreto é INFERIOR.")
        else:
            print("O número secreto é IGUAL. Acertou!")

    print(f"Tentativas utilizadas: {tentativas}")
    pontos = 100 - 10 * (tentativas - 1)
    if pontos < 10:
        pontos = 10
    return pontos
