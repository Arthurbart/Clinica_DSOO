from DAOs.dao import DAO
from Models.paciente import Paciente


class PacienteDAO(DAO):
    def __init__(self):
        super().__init__("pacientes.pkl")

    def add(self, obj: Paciente):
        if isinstance(obj, Paciente) and isinstance(obj.cpf, str):
            super().add(obj.cpf, obj)

    def update(self, obj: Paciente):
        if isinstance(obj, Paciente) and isinstance(obj.cpf, str):
            super().update(obj.cpf, obj)

    def get(self, key: str):
        if isinstance(key, str):
            return super().get(key)

    def remove(self, key: str):
        if isinstance(key, str):
            return super().remove(key)
