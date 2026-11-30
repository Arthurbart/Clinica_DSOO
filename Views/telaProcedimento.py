from Views.telaBase import TelaBase


class TelaProcedimento(TelaBase):
    COLUNAS = ["Descrição", "Custo (R$)", "Profissional"]

    def mostrar_opcoes(self):
        return self.menu(
            "Procedimentos",
            ["Cadastrar procedimento", "Listar procedimentos",
             "Editar procedimento", "Excluir procedimento", "Voltar"]
        )


    def pega_dados_procedimento(self, profissionais, dados=None):
        opcoes = {f"{p['nome']} - CPF {p['cpf']}": p["cpf"]
                  for p in profissionais}

        iniciais = dict(dados or {})
        iniciais["profissional"] = ""
        if dados is not None:
            for rotulo, cpf in opcoes.items():
                if cpf == dados["profissional"]:
                    iniciais["profissional"] = rotulo

        def valida(valores):
            if self.converte_numero(valores["custo"]) is None:
                return "Digite um custo numérico válido."
            return None

        valores = self.formulario(
            "Editar procedimento" if dados is not None
            else "Cadastrar procedimento",
            [("descricao", "Descrição"), ("custo", "Custo (R$)"),
             ("profissional", "Profissional responsável", list(opcoes))],
            iniciais=iniciais, validar=valida
        )
        if valores is None:
            return None

        return {
            "descricao": valores["descricao"],
            "custo": self.converte_numero(valores["custo"]),
            "profissional": opcoes[valores["profissional"]]
        }

    def __linhas(self, procedimentos):
        return [[p["descricao"], p["custo"], p["nome_profissional"]]
                for p in procedimentos]

    def mostra_procedimentos(self, procedimentos):
        self.mostra_tabela("Procedimentos cadastrados", self.COLUNAS,
                           self.__linhas(procedimentos))

    def seleciona_procedimento(self, procedimentos):
        return self.seleciona_linha("Selecione o procedimento", self.COLUNAS,
                                    self.__linhas(procedimentos))
