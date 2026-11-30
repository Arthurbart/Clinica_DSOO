from DAOs.dao import DAO
from Models.tipoAtendimento import TipoAtendimento


class TipoAtendimentoDAO(DAO):
    def __init__(self):
        super().__init__("tipos_atendimento.pkl")

    def add(self, obj: TipoAtendimento):
        if isinstance(obj, TipoAtendimento) and isinstance(obj.nome, str):
            super().add(obj.nome, obj)

    def update(self, obj: TipoAtendimento):
        if isinstance(obj, TipoAtendimento) and isinstance(obj.nome, str):
            super().update(obj.nome, obj)

    def get(self, key: str):
        if isinstance(key, str):
            return super().get(key)

    def remove(self, key: str):
        if isinstance(key, str):
            return super().remove(key)
