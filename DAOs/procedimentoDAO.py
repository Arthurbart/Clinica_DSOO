from DAOs.dao import DAO
from Models.procedimento import Procedimento


class ProcedimentoDAO(DAO):
    def __init__(self):
        super().__init__("procedimentos.pkl")

    def add(self, obj: Procedimento):
        if isinstance(obj, Procedimento) and isinstance(obj.id, int):
            super().add(obj.id, obj)

    def update(self, obj: Procedimento):
        if isinstance(obj, Procedimento) and isinstance(obj.id, int):
            super().update(obj.id, obj)

    def get(self, key: int):
        if isinstance(key, int):
            return super().get(key)

    def remove(self, key: int):
        if isinstance(key, int):
            return super().remove(key)

    # gera o próximo id livre (ids são sequenciais)
    def proximo_id(self):
        return max((obj.id for obj in self.get_all()), default=0) + 1
