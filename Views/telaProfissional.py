from Views.telaBase import TelaBase


class TelaProfissional(TelaBase):
    COLUNAS = ["Nome", "Celular", "CPF", "Especialidade", "Registro"]

    def mostrar_opcoes(self):
        return self.menu(
            "Profissionais",
            ["Cadastrar profissional", "Listar profissionais",
             "Editar profissional", "Excluir profissional", "Voltar"]
        )

    def pega_dados_profissional(self, dados=None):
        editando = dados is not None
        return self.formulario(
            "Editar profissional" if editando else "Cadastrar profissional",
            [("nome", "Nome"), ("celular", "Celular"), ("cpf", "CPF"),
             ("especialidade", "Especialidade"),
             ("registro_profissional", "Registro profissional")],
            iniciais=dados,
            bloqueados=("cpf",) if editando else ()
        )

    def __linhas(self, profissionais):
        return [[p["nome"], p["celular"], p["cpf"], p["especialidade"],
                 p["registro_profissional"]] for p in profissionais]

    def mostra_profissionais(self, profissionais):
        self.mostra_tabela("Profissionais cadastrados", self.COLUNAS,
                           self.__linhas(profissionais))

    def seleciona_profissional_por_cpf(self, profissionais):
        indice = self.seleciona_linha("Selecione o profissional", self.COLUNAS,
                                      self.__linhas(profissionais))
        if indice is None:
            return None
        return profissionais[indice]["cpf"]
