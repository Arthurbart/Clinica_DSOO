from DAOs.dao import DAO
from Models.profissional import Profissional


class ProfissionalDAO(DAO):
    def __init__(self):
        super().__init__("profissionais.pkl")

    def add(self, obj: Profissional):
        if isinstance(obj, Profissional) and isinstance(obj.cpf, str):
            super().add(obj.cpf, obj)

    def update(self, obj: Profissional):
        if isinstance(obj, Profissional) and isinstance(obj.cpf, str):
            super().update(obj.cpf, obj)

    def get(self, key: str):
        if isinstance(key, str):
            return super().get(key)

    def remove(self, key: str):
        if isinstance(key, str):
            return super().remove(key)
