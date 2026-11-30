from Views.telaBase import TelaBase


class TelaClinica(TelaBase):
    COLUNAS = ["Nome", "Localização", "Descrição", "Abertura", "Fechamento"]

    def mostrar_opcoes(self):
        return self.menu(
            "Clínicas",
            ["Cadastrar clínica", "Listar clínicas",
             "Editar clínica", "Excluir clínica", "Voltar"]
        )

    def pega_dados_clinica(self, dados=None):
        editando = dados is not None
        return self.formulario(
            "Editar clínica" if editando else "Cadastrar clínica",
            [("nome", "Nome"), ("localizacao", "Localização"),
             ("descricao", "Descrição"),
             ("horario_abertura", "Horário de abertura (HH:MM)"),
             ("horario_fechamento", "Horário de fechamento (HH:MM)")],
            iniciais=dados,
            bloqueados=("nome",) if editando else ()
        )

    def __linhas(self, clinicas):
        return [[c["nome"], c["localizacao"], c["descricao"],
                 c["horario_abertura"], c["horario_fechamento"]]
                for c in clinicas]

    def mostra_clinicas(self, clinicas):
        self.mostra_tabela("Clínicas cadastradas", self.COLUNAS,
                           self.__linhas(clinicas))

    def seleciona_clinica_por_nome(self, clinicas):
        indice = self.seleciona_linha("Selecione a clínica", self.COLUNAS,
                                      self.__linhas(clinicas))
        if indice is None:
            return None
        return clinicas[indice]["nome"]
