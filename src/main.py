import csv
import json
import jogador
import adivinha
import ppt
import forca
import galo

PERMITIDOS = "abcdefghijklmnopqrstuvwxyz0123456789"
CABECALHO_JOGADORES = "username,nome,data_criacao,ultima_utilizacao\n"
CABECALHO_PARTIDAS = "id_jogo,username,data,pontos\n"

# Liga o nome do módulo (texto no jogos.json) ao módulo importado
MODULOS = {"adivinha": adivinha, "ppt": ppt, "forca": forca, "galo": galo}


# ---------- PEDIR DADOS ----------

# Pede um número inteiro até estar entre minimo e maximo
def ler_inteiro(mensagem, minimo, maximo):
    while True:
        try:
            numero = int(input(mensagem))
            if minimo <= numero <= maximo:
                return numero
            print(f"Erro: escreva um número entre {minimo} e {maximo}.")
        except ValueError:
            print("Erro: deve escrever um número inteiro.")


# Pede um nome até ter 3 a 15 letras (sem acentos) ou números
def ler_nome(mensagem):
    while True:
        nome = input(mensagem)
        valido = 3 <= len(nome) <= 15
        for letra in nome.lower():
            if letra not in PERMITIDOS:
                valido = False
        if valido:
            return nome
        print("Erro: use 3 a 15 letras sem acentos ou números, sem espaços.")


# Mostra um menu numerado e devolve a opção escolhida (0 = voltar ou sair)
def menu(titulo, opcoes, opcao_zero):
    print(f"\n===== {titulo} =====")
    for i in range(len(opcoes)):
        print(f"{i + 1}. {opcoes[i]}")
    print(f"0. {opcao_zero}")
    return ler_inteiro("Opção: ", 0, len(opcoes))


# ---------- FICHEIROS ----------

# Descobre onde está a pasta data, conforme a pasta aberta no VS Code
def encontrar_pasta():
    for pasta in ["data/", "../data/", "arcade/data/"]:
        try:
            with open(pasta + "jogos.json", "r"):
                return pasta
        except FileNotFoundError:
            continue
    return "data/"


# Escreve texto num ficheiro: modo "w" (reescrever) ou "a" (acrescentar)
def escrever(ficheiro, modo, texto):
    try:
        with open(ficheiro, modo) as f:
            f.write(texto)
    except FileNotFoundError:
        print("Erro: pasta data não encontrada. Abra a pasta arcade no VS Code.")
    except PermissionError:
        print(f"Erro: feche o ficheiro {ficheiro} e tente de novo.")


# Lê um CSV e devolve uma matriz sem o cabeçalho (cria o ficheiro se não existir)
def ler_csv(ficheiro, cabecalho):
    linhas = []
    try:
        with open(ficheiro, "r") as f:
            for linha in csv.reader(f):
                if len(linha) == 4:
                    linhas.append(linha)
                else:
                    print(f"Aviso: linha mal formatada ignorada em {ficheiro}.")
    except FileNotFoundError:
        escrever(ficheiro, "w", cabecalho)
    except ValueError:
        print(f"Aviso: {ficheiro} tem caracteres inválidos.")
    return linhas[1:]


# Lê os jogadores e devolve uma lista de objetos Jogador
def carregar_jogadores(pasta):
    jogadores = []
    for linha in ler_csv(pasta + "jogadores.csv", CABECALHO_JOGADORES):
        jogadores.append(jogador.Jogador(linha[0], linha[1], linha[2], linha[3]))
    return jogadores


# Guarda todos os jogadores no ficheiro
def guardar_jogadores(pasta, jogadores):
    texto = CABECALHO_JOGADORES
    for j in jogadores:
        texto = texto + f"{j.get_username()},{j.get_nome()},"
        texto = texto + f"{j.get_data_criacao()},{j.get_ultima_utilizacao()}\n"
    escrever(pasta + "jogadores.csv", "w", texto)


# Devolve uma matriz: cada linha é [id_jogo, username, data, pontos]
def carregar_partidas(pasta):
    partidas = []
    for linha in ler_csv(pasta + "partidas.csv", CABECALHO_PARTIDAS):
        try:
            partidas.append([linha[0], linha[1], linha[2], int(linha[3])])
        except ValueError:
            print("Aviso: partida com pontuação inválida ignorada.")
    return partidas


# Lê o jogos.json e devolve só os jogos que têm módulo
def carregar_jogos(pasta):
    jogos = []
    try:
        with open(pasta + "jogos.json", "r") as f:
            for jogo in json.load(f):
                if jogo["modulo"] in MODULOS and jogo["id"] != "" and jogo["descricao"] != "":
                    jogos.append(jogo)
    except:
        print("Aviso: jogos.json não existe ou tem erros. São usados todos os jogos.")
        jogos = []
        for nome in MODULOS:
            jogos.append({"id": nome, "descricao": "sem descrição", "modulo": nome})
    return jogos


# ---------- JOGADORES ----------

# Devolve o jogador com esse nome de utilizador, ou None se não existir
def procurar_jogador(jogadores, username):
    for j in jogadores:
        if j.get_username().lower() == username.lower():
            return j
    return None


# Cria um jogador e devolve-o (None se o nome já existir)
def criar_jogador(jogadores, data):
    username = ler_nome("Nome de utilizador: ")
    if procurar_jogador(jogadores, username) != None:
        print("Erro: esse nome de utilizador já existe.")
        return None
    novo = jogador.Jogador(username, ler_nome("Nome para apresentação: "), data, data)
    jogadores.append(novo)
    return novo


# Mostra os jogadores por ordem alfabética e devolve o escolhido (None = voltar)
def selecionar_jogador(jogadores):
    usernames = []
    for j in jogadores:
        usernames.append(j.get_username())
    usernames.sort()
    opcao = menu("JOGADORES", usernames, "Voltar")
    if opcao == 0:
        return None
    return procurar_jogador(jogadores, usernames[opcao - 1])


# ---------- JOGAR ----------

# Mostra os jogos e devolve o escolhido (None = voltar)
def escolher_jogo(jogos):
    opcoes = []
    for jogo in jogos:
        opcoes.append(f"{MODULOS[jogo['modulo']].get_name()}: {jogo['descricao']}")
    opcao = menu("JOGOS", opcoes, "Voltar")
    if opcao == 0:
        return None
    return jogos[opcao - 1]


# Menu de um jogo: jogar (as vezes que quiser) ou ver as instruções
def menu_jogo(jogo, ativo, partidas, data, pasta):
    modulo = MODULOS[jogo["modulo"]]
    print(f"\nIdentificador: {jogo['id']} | Módulo: {jogo['modulo']}.py")
    opcao = 1
    while opcao != 0:
        opcao = menu(modulo.get_name(), ["Jogar", "Ver instruções"], "Voltar")
        if opcao == 1:
            print(f"\nJogador: {ativo.get_nome()}")
            pontos = modulo.play()
            print(f"\nJogo: {modulo.get_name()} | Pontuação obtida: {pontos}")
            username = ativo.get_username()
            partidas.append([jogo["id"], username, data, pontos])
            texto = f"{jogo['id']},{username},{data},{pontos}\n"
            escrever(pasta + "partidas.csv", "a", texto)
        elif opcao == 2:
            print(f"\n{modulo.get_instructions()}")


# ---------- HISTÓRICO, ESTATÍSTICAS E RANKINGS ----------

# Devolve as partidas de um jogo e de um jogador ("" = todos)
def filtrar(partidas, id_jogo, username):
    resultado = []
    for p in partidas:
        if (id_jogo == "" or p[0] == id_jogo) and (username == "" or p[1] == username):
            resultado.append(p)
    return resultado


# Devolve uma lista: [número de partidas, total de pontos, melhor pontuação]
def calcular(partidas):
    total = 0
    melhor = 0
    for p in partidas:
        total = total + p[3]
        if p[3] > melhor:
            melhor = p[3]
    return [len(partidas), total, melhor]


# Mostra as partidas, começando pelas mais recentes
def mostrar_historico(partidas, id_jogo):
    lista = filtrar(partidas, id_jogo, "")
    lista.reverse()
    print("\nData | Jogador | Jogo | Pontos")
    for p in lista:
        print(f"{p[2]} | {p[1]} | {p[0]} | {p[3]}")
    print(f"Total de partidas: {len(lista)}")


# Mostra o ranking: soma dos pontos (todos os jogos) ou melhor pontuação (um jogo)
def mostrar_ranking(partidas, jogadores, id_jogo):
    tabela = []
    for j in jogadores:
        dados = calcular(filtrar(partidas, id_jogo, j.get_username()))
        if dados[0] > 0 and id_jogo == "":
            tabela.append([dados[1], j.get_username()])
        elif dados[0] > 0:
            tabela.append([dados[2], j.get_username()])
    tabela.sort()
    tabela.reverse()
    print("\n----- RANKING -----")
    for i in range(len(tabela)):
        print(f"{i + 1}º {tabela[i][1]}: {tabela[i][0]} pontos")


# Menu usado pelo histórico e pelos rankings: tudo ou só um jogo
def menu_filtro(titulo, partidas, jogadores, jogos):
    opcao = 1
    while opcao != 0:
        opcao = menu(titulo, ["Ver tudo", "Filtrar por jogo"], "Voltar")
        id_jogo = ""
        if opcao == 2:
            jogo = escolher_jogo(jogos)
            if jogo == None:
                continue
            id_jogo = jogo["id"]
        if opcao != 0 and titulo == "HISTÓRICO":
            mostrar_historico(partidas, id_jogo)
        elif opcao != 0:
            mostrar_ranking(partidas, jogadores, id_jogo)


# Mostra as estatísticas do jogador ativo em cada jogo
def mostrar_estatisticas(partidas, jogos, ativo):
    print(f"\n===== ESTATÍSTICAS | {ativo.get_nome()} =====")
    for jogo in jogos:
        dados = calcular(filtrar(partidas, jogo["id"], ativo.get_username()))
        print(f"{MODULOS[jogo['modulo']].get_name()}: {dados[0]} partidas, "
              f"{dados[1]} pontos, melhor pontuação {dados[2]}")


# ---------- MENUS PRINCIPAIS ----------

# Menu principal: devolve True para sair e False para mudar de jogador
def menu_principal(ativo, jogadores, partidas, jogos, data, pasta):
    opcoes = ["Jogar", "Histórico", "Estatísticas", "Rankings", "Ver perfil",
              "Alterar nome", "Mudar de jogador"]
    while True:
        opcao = menu(f"MENU PRINCIPAL | {ativo.get_nome()}", opcoes, "Sair")
        if opcao == 0:
            return True
        elif opcao == 1:
            jogo = escolher_jogo(jogos)
            while jogo != None:
                menu_jogo(jogo, ativo, partidas, data, pasta)
                jogo = escolher_jogo(jogos)
        elif opcao == 2:
            menu_filtro("HISTÓRICO", partidas, jogadores, jogos)
        elif opcao == 3:
            mostrar_estatisticas(partidas, jogos, ativo)
        elif opcao == 4:
            menu_filtro("RANKINGS", partidas, jogadores, jogos)
        elif opcao == 5:
            print(f"\n{ativo}")
        elif opcao == 6:
            ativo.set_nome(ler_nome("Novo nome: "))
            guardar_jogadores(pasta, jogadores)
        else:
            return False


# Carrega os dados e repete o menu de entrada até o utilizador sair
def main():
    print("Bem-vindo ao ARCADE!")
    pasta = encontrar_pasta()
    jogadores = carregar_jogadores(pasta)
    partidas = carregar_partidas(pasta)
    jogos = carregar_jogos(pasta)

    print("\nIndique a data de hoje.")
    dia = ler_inteiro("Dia: ", 1, 31)
    mes = ler_inteiro("Mês: ", 1, 12)
    ano = ler_inteiro("Ano: ", 2026, 2100)
    data = f"{dia}/{mes}/{ano}"

    sair = False
    while not sair:
        opcao = menu("ENTRAR", ["Selecionar jogador", "Criar jogador"], "Sair")
        ativo = None
        if opcao == 0:
            sair = True
        elif opcao == 1:
            ativo = selecionar_jogador(jogadores)
        else:
            ativo = criar_jogador(jogadores, data)

        if ativo != None:
            print(f"\nOlá, {ativo.get_nome()}! Última utilização: {ativo.get_ultima_utilizacao()}")
            ativo.set_ultima_utilizacao(data)
            guardar_jogadores(pasta, jogadores)
            sair = menu_principal(ativo, jogadores, partidas, jogos, data, pasta)
    print("Até à próxima!")


main()
