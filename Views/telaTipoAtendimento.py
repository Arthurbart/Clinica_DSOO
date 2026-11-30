from Views.telaBase import TelaBase


class TelaTipoAtendimento(TelaBase):
    COLUNAS = ["Nome", "Descrição"]

    def mostrar_opcoes(self):
        return self.menu(
            "Tipos de Atendimento",
            ["Cadastrar tipo de atendimento", "Listar tipos de atendimento",
             "Editar tipo de atendimento", "Excluir tipo de atendimento",
             "Voltar"]
        )

    def pega_dados_tipo_atendimento(self, dados=None):
        editando = dados is not None
        return self.formulario(
            "Editar tipo de atendimento" if editando
            else "Cadastrar tipo de atendimento",
            [("nome", "Nome"), ("descricao", "Descrição")],
            iniciais=dados,
            bloqueados=("nome",) if editando else ()
        )

    def __linhas(self, tipos):
        return [[t["nome"], t["descricao"]] for t in tipos]

    def mostra_tipos_atendimento(self, tipos):
        self.mostra_tabela("Tipos de atendimento cadastrados", self.COLUNAS,
                           self.__linhas(tipos))

    def seleciona_tipo_atendimento_por_nome(self, tipos):
        indice = self.seleciona_linha("Selecione o tipo de atendimento",
                                      self.COLUNAS, self.__linhas(tipos))
        if indice is None:
            return None
        return tipos[indice]["nome"]
