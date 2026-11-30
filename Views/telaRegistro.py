from Views.telaBase import TelaBase


class TelaRegistro(TelaBase):

    def mostrar_opcoes(self):
        return self.menu(
            "Registros",
            ["Atendimentos", "Procedimentos", "Pagamentos", "Voltar"]
        )
