from Views.telaBase import TelaBase


class TelaPaciente(TelaBase):
    COLUNAS = ["Nome", "Celular", "CPF", "Idade"]

    def mostrar_opcoes(self):
        return self.menu(
            "Pacientes",
            ["Cadastrar paciente", "Listar pacientes",
             "Editar paciente", "Excluir paciente", "Voltar"]
        )

    def __valida(self, valores):
        if not valores["idade"].isdigit():
            return "A idade deve ser um número inteiro."
        return None

    def pega_dados_paciente(self, dados=None):
        editando = dados is not None
        valores = self.formulario(
            "Editar paciente" if editando else "Cadastrar paciente",
            [("nome", "Nome"), ("celular", "Celular"),
             ("cpf", "CPF"), ("idade", "Idade")],
            iniciais=dados,
            bloqueados=("cpf",) if editando else (),
            validar=self.__valida
        )
        if valores is None:
            return None

        valores["idade"] = int(valores["idade"])
        return valores

    def mostra_pacientes(self, pacientes):
        linhas = [[p["nome"], p["celular"], p["cpf"], p["idade"]]
                  for p in pacientes]
        self.mostra_tabela("Pacientes cadastrados", self.COLUNAS, linhas)

    def seleciona_paciente_por_cpf(self, pacientes):
        linhas = [[p["nome"], p["celular"], p["cpf"], p["idade"]]
                  for p in pacientes]
        indice = self.seleciona_linha("Selecione o paciente", self.COLUNAS, linhas)
        if indice is None:
            return None
        return pacientes[indice]["cpf"]
