from Views.telaBase import TelaBase


class TelaSistema(TelaBase):

    def mostrar_opcoes(self):
        return self.menu(
            "Sistema de Clínicas",
            ["Novo Cadastro", "Novo Registro", "Relatório", "Fechar"]
        )
