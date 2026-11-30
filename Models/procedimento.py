class Procedimento():
    def __init__(self, id, descricao, custo, profissional):
        self.__id = id
        self.__descricao = descricao
        self.__custo = custo
        self.__profissional = profissional

    @property
    def id(self):
        return self.__id

    @property
    def descricao(self):
        return self.__descricao

    @descricao.setter
    def descricao(self, descricao):
        self.__descricao = descricao

    @property
    def custo(self):
        return self.__custo

    @custo.setter
    def custo(self, custo):
        self.__custo = custo

    @property
    def profissional(self):
        return self.__profissional

    @profissional.setter
    def profissional(self, profissional):
        self.__profissional = profissional

    def __eq__(self, other):
        return isinstance(other, Procedimento) and self.__id == other.id

    def __hash__(self):
        return hash(self.__id)
