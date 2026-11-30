from Views.telaBase import TelaBase


class TelaPagamento(TelaBase):
    COLUNAS = ["Paciente", "Data do último pagamento", "Valor restante (R$)",
               "Forma de pagamento"]

    def mostrar_opcoes(self):
        return self.menu(
            "Pagamentos",
            ["Listar pagamentos", "Realizar pagamento",
             "Excluir pagamento", "Voltar"]
        )

    def mostrar_opcoes_novo_pagamento(self):
        return self.menu(
            "Forma de pagamento", ["Dinheiro", "PIX", "Cartão", "Cancelar"]
        )

    def __rotulo_data(self, data_atendimento):
        return (f"Data do primeiro/único pagamento "
                f"(DD/MM/AAAA, anterior a {data_atendimento.strftime('%d/%m/%Y')})")

    def pega_dados_dinheiro(self, data_atendimento):
        return self.formulario(
            "Pagamento em dinheiro",
            [("data", self.__rotulo_data(data_atendimento))]
        )

    def pega_dados_cartao(self, data_atendimento):
        return self.formulario(
            "Pagamento no cartão",
            [("data", self.__rotulo_data(data_atendimento)),
             ("numero_cartao", "Número do cartão"),
             ("bandeira", "Bandeira do cartão")]
        )

    def pega_dados_pix(self, data_atendimento):
        return self.formulario(
            "Pagamento via PIX",
            [("data", self.__rotulo_data(data_atendimento)),
             ("cpf_pagador", "CPF do pagador")]
        )

    def pega_nova_data_pagamento(self):
        valores = self.formulario(
            "Nova data do pagamento",
            [("data", "Nova data (DD/MM/AAAA)")]
        )
        if valores is None:
            return None
        return valores["data"]

    def pega_dados_realizar_pagamento(self):
        def valida(valores):
            if self.converte_numero(valores["valor"]) is None:
                return "Digite um valor numérico válido."
            return None

        valores = self.formulario(
            "Realizar pagamento",
            [("data", "Data deste pagamento (DD/MM/AAAA)"),
             ("valor", "Valor pago (R$)")],
            validar=valida
        )
        if valores is None:
            return None

        valores["valor"] = self.converte_numero(valores["valor"])
        return valores

    def __linhas(self, pagamentos):
        return [[p["paciente"], p["data"], f"{p['valor_restante']:.2f}",
                 p["forma_pagamento"]] for p in pagamentos]

    def mostra_pagamentos(self, pagamentos):
        self.mostra_tabela("Pagamentos", self.COLUNAS,
                           self.__linhas(pagamentos))

    def seleciona_pagamento(self, pagamentos):
        return self.seleciona_linha("Selecione o pagamento", self.COLUNAS,
                                    self.__linhas(pagamentos))
