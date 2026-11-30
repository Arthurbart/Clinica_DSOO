from DAOs.dao import DAO
from Models.pagamento import Pagamento


class PagamentoDAO(DAO):
    def __init__(self):
        super().__init__("pagamentos.pkl")

    def add(self, pagamento: Pagamento):
        if isinstance(pagamento, Pagamento) and isinstance(pagamento.atendimento.id, int):
            super().add(pagamento.atendimento.id, pagamento)

    def update(self, pagamento: Pagamento):
        if isinstance(pagamento, Pagamento) and isinstance(pagamento.atendimento.id, int):
            super().update(pagamento.atendimento.id, pagamento)

    def get(self, key: int):
        if isinstance(key, int):
            return super().get(key)

    def remove(self, key: int):
        if isinstance(key, int):
            return super().remove(key)
