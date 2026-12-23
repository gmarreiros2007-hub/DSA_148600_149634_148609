import random

MAX_ERROS = 6
ALFABETO = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
PALAVRAS_BASE = ["PYTHON", "TECLADO", "PROGRAMA"]


# Devolve o nome do jogo
def get_name():
    return "Jogo da Forca"


# Devolve as instruções do jogo
def get_instructions():
    return f"""Objetivo: descobrir a palavra escondida, letra a letra.
Regras: cada letra que não existe na palavra é um erro. Não há acentos.
Como jogar: escreva uma letra e prima Enter.
Fim: ganha se descobrir todas as letras. Perde se fizer {MAX_ERROS} erros.
Pontuação: 100 pontos, menos 15 por cada erro. Se perder, 0 pontos."""


# Lê as palavras do ficheiro (uma por linha). Ignora as que têm acentos
def carregar_palavras():
    palavras = []
    for pasta in ["data/", "../data/", "arcade/data/"]:
        try:
            with open(pasta + "words.txt", "r") as f:
                for linha in f:
                    palavra = linha.upper()
                    if palavra[-1] == "\n":
                        palavra = palavra[:-1]
                    valida = len(palavra) > 0
                    for letra in palavra:
                        if letra not in ALFABETO:
                            valida = False
                    if valida:
                        palavras.append(palavra)
            break
        except FileNotFoundError:
            continue
        except ValueError:
            print("Aviso: words.txt tem caracteres inválidos. Use palavras sem acentos.")
            break
    if len(palavras) == 0:
        return PALAVRAS_BASE
    return palavras


# Devolve a palavra com _ no lugar das letras por descobrir
def esconder(palavra, usadas):
    texto = ""
    for letra in palavra:
        if letra in usadas:
            texto = texto + letra + " "
        else:
            texto = texto + "_ "
    return texto


# Pede uma letra até ser válida e ainda não ter sido usada
def pedir_letra(usadas):
    while True:
        letra = input("Letra: ").upper()
        if len(letra) != 1 or letra not in ALFABETO:
            print("Erro: introduza uma única letra, sem acentos.")
        elif letra in usadas:
            print("Já usou essa letra.")
        else:
            return letra


# Joga uma partida e devolve a pontuação
def play():
    palavra = random.choice(carregar_palavras())
    usadas = []
    erros = 0

    while "_" in esconder(palavra, usadas) and erros < MAX_ERROS:
        print(f"\nPalavra: {esconder(palavra, usadas)}")
        print(f"Letras usadas: {usadas}")
        print(f"Erros: {erros} de {MAX_ERROS}")

        letra = pedir_letra(usadas)
        usadas.append(letra)
        if letra in palavra:
            print("Certo!")
        else:
            print("Errado!")
            erros = erros + 1

    print(f"\nA palavra era: {palavra}")
    print(f"Tentativas: {len(usadas)} | Erros: {erros}")
    if erros == MAX_ERROS:
        print("Perdeu!")
        return 0
    print("Ganhou!")
    return 100 - 15 * erros
