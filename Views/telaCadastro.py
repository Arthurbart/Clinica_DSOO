from Views.telaBase import TelaBase


class TelaCadastro(TelaBase):

    def mostrar_opcoes(self):
        return self.menu(
            "Cadastros",
            ["Paciente", "Profissional", "Clínica",
             "Tipo de Atendimento", "Voltar"]
        )
