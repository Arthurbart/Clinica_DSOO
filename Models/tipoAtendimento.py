class TipoAtendimento():
    def __init__(self, nome, descricao):
        self.__nome = nome
        self.__descricao = descricao

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, nome):
        self.__nome = nome

    @property
    def descricao(self):
        return self.__descricao

    @descricao.setter
    def descricao(self, descricao):
        self.__descricao = descricao

    def __eq__(self, other):
        return isinstance(other, TipoAtendimento) and self.__nome == other.nome

    def __hash__(self):
        return hash(self.__nome)
