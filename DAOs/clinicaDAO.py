from DAOs.dao import DAO
from Models.clinica import Clinica


class ClinicaDAO(DAO):
    def __init__(self):
        super().__init__("clinicas.pkl")

    def add(self, obj: Clinica):
        if isinstance(obj, Clinica) and isinstance(obj.nome, str):
            super().add(obj.nome, obj)

    def update(self, obj: Clinica):
        if isinstance(obj, Clinica) and isinstance(obj.nome, str):
            super().update(obj.nome, obj)

    def get(self, key: str):
        if isinstance(key, str):
            return super().get(key)

    def remove(self, key: str):
        if isinstance(key, str):
            return super().remove(key)
