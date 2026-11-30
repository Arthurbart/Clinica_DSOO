import FreeSimpleGUI as sg

from Views.telaBase import TelaBase


class TelaAtendimento(TelaBase):
    COLUNAS_RESUMO = ["Paciente", "Data", "Clínica", "Valor (R$)"]
    COLUNAS_LISTA = ["Paciente", "Profissional", "Clínica", "Data", "Horário",
                     "Tipo", "Total (R$)", "Restante (R$)", "Pagamento",
                     "Procedimentos"]

    def mostrar_opcoes(self):
        return self.menu(
            "Atendimentos",
            ["Cadastrar atendimento", "Listar atendimentos",
             "Editar atendimento", "Excluir atendimento", "Voltar"]
        )

    def pega_dados_atendimento(self, pacientes, profissionais, clinicas,
                               tipos, dados=None):
        opcoes_pacientes = {f"{p['nome']} - CPF {p['cpf']}": p["cpf"]
                            for p in pacientes}
        opcoes_profissionais = {f"{p['nome']} - CPF {p['cpf']}": p["cpf"]
                                for p in profissionais}
        opcoes_clinicas = {c["nome"]: c["nome"] for c in clinicas}
        opcoes_tipos = {t["nome"]: t["nome"] for t in tipos}

        escolhas = {
            "paciente": opcoes_pacientes,
            "profissional": opcoes_profissionais,
            "clinica": opcoes_clinicas,
            "tipo_atendimento": opcoes_tipos
        }

        iniciais = dict(dados or {})
        for chave, opcoes in escolhas.items():
            iniciais[chave] = ""
            if dados is not None:
                for rotulo, valor in opcoes.items():
                    if valor == dados[chave]:
                        iniciais[chave] = rotulo

        def valida(valores):
            if self.converte_numero(valores["valor"]) is None:
                return "Digite um valor numérico válido."
            return None

        valores = self.formulario(
            "Editar atendimento" if dados is not None
            else "Cadastrar atendimento",
            [("paciente", "Paciente", list(opcoes_pacientes)),
             ("profissional", "Profissional", list(opcoes_profissionais)),
             ("clinica", "Clínica", list(opcoes_clinicas)),
             ("tipo_atendimento", "Tipo de atendimento", list(opcoes_tipos)),
             ("data", "Data (DD/MM/AAAA)"),
             ("horario_inicio", "Horário de início (HH:MM)"),
             ("horario_fim", "Horário de fim (HH:MM)"),
             ("valor", "Valor do atendimento (R$)")],
            iniciais=iniciais, validar=valida
        )
        if valores is None:
            return None

        for chave, opcoes in escolhas.items():
            valores[chave] = opcoes[valores[chave]]
        valores["valor"] = self.converte_numero(valores["valor"])
        return valores

    def pede_por_procedimento(self):
        resposta = sg.popup_yes_no(
            "Foi feito algum procedimento?", title="Procedimentos"
        )
        return "s" if resposta == "Yes" else "n"

    def seleciona_atendimento(self, atendimentos):
        linhas = [[a["paciente"], a["data"], a["clinica"],
                   f"{a['valor']:.2f}"] for a in atendimentos]
        return self.seleciona_linha("Selecione o atendimento",
                                    self.COLUNAS_RESUMO, linhas)

    def mostra_atendimentos(self, atendimentos):
        linhas = [[a["paciente"], a["profissional"], a["clinica"], a["data"],
                   f"{a['horario_inicio']} - {a['horario_fim']}", a["tipo"],
                   f"{a['valor']:.2f}", f"{a['restante']:.2f}",
                   a["forma_pagamento"], a["procedimentos"]]
                  for a in atendimentos]
        self.mostra_tabela("Atendimentos cadastrados", self.COLUNAS_LISTA,
                           linhas)
