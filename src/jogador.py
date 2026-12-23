class Jogador:

    # Construtor: guarda os dados do jogador
    def __init__(self, username, nome, data_criacao, ultima_utilizacao):
        self._username = username
        self._nome = nome
        self._data_criacao = data_criacao
        self._ultima_utilizacao = ultima_utilizacao

    # Devolve o nome de utilizador
    def get_username(self):
        return self._username

    # Devolve o nome para apresentação
    def get_nome(self):
        return self._nome

    # Devolve a data de criação
    def get_data_criacao(self):
        return self._data_criacao

    # Devolve a data da última utilização
    def get_ultima_utilizacao(self):
        return self._ultima_utilizacao

    # Altera o nome para apresentação
    def set_nome(self, novo_nome):
        self._nome = novo_nome

    # Altera a data da última utilização
    def set_ultima_utilizacao(self, nova_data):
        self._ultima_utilizacao = nova_data

    # Texto mostrado quando se faz print do jogador
    def __str__(self):
        return f"""Nome de utilizador: {self._username}
Nome para apresentação: {self._nome}
Data de criação: {self._data_criacao}
Última utilização: {self._ultima_utilizacao}"""
