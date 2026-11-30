import os
import pickle
from abc import ABC, abstractmethod


PASTA_DADOS = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dados"
)


class DAO(ABC):
    @abstractmethod
    def __init__(self, datasource=""):
        os.makedirs(PASTA_DADOS, exist_ok=True)
        self.__datasource = os.path.join(PASTA_DADOS, datasource)
        self.__cache = {}
        try:
            self.__load()
        except (FileNotFoundError, EOFError):
            self.__dump()

    def __dump(self):
        with open(self.__datasource, "wb") as arquivo:
            pickle.dump(self.__cache, arquivo)

    def __load(self):
        with open(self.__datasource, "rb") as arquivo:
            self.__cache = pickle.load(arquivo)

    def add(self, key, obj):
        self.__cache[key] = obj
        self.__dump()

    def update(self, key, obj):
        try:
            if self.__cache[key] is not None:
                self.__cache[key] = obj
                self.__dump()
        except KeyError:
            return None

    def get(self, key):
        try:
            return self.__cache[key]
        except KeyError:
            return None

    def remove(self, key):
        try:
            self.__cache.pop(key)
            self.__dump()
        except KeyError:
            return None

    def get_all(self):
        return list(self.__cache.values())
