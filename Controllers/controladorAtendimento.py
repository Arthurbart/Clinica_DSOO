from Views.telaAtendimento import TelaAtendimento
from Models.atendimento import Atendimento
from DAOs.atendimentoDAO import AtendimentoDAO
from datetime import datetime


class ControladorAtendimento():
    def __init__(self, controlador_procedimentos, controlador_tipo_atendimento, controlador_paciente, controlador_profissional, controlador_clinica, controlador_pagamentos):
        self.__tela_atendimento = TelaAtendimento()
        self.__atendimento_DAO = AtendimentoDAO()
        self.__controlador_procedimentos = controlador_procedimentos
        self.__controlador_tipo_atendimento = controlador_tipo_atendimento
        self.__controlador_paciente = controlador_paciente
        self.__controlador_profissional = controlador_profissional
        self.__controlador_clinica = controlador_clinica
        self.__controlador_pagamentos = controlador_pagamentos

    def abre_tela(self):
        continua = True
        while continua:
            opcao = self.__tela_atendimento.mostrar_opcoes()

            if opcao == 1:
                self.cadastrar_atendimento()
            elif opcao == 2:
                self.listar_atendimentos()
            elif opcao == 3:
                self.editar_atendimento()
            elif opcao == 4:
                self.excluir_atendimento()
            elif opcao == 5:
                continua = False

    def __atualizar_referencias(self, atendimento):
        paciente = self.__controlador_paciente.encontrar_paciente_por_cpf(
            atendimento.paciente.cpf
        )
        if paciente is not None:
            atendimento.paciente = paciente

        profissional = self.__controlador_profissional.encontrar_profissional_por_cpf(
            atendimento.profissional.cpf
        )
        if profissional is not None:
            atendimento.profissional = profissional

        clinica = self.__controlador_clinica.encontrar_clinica_por_nome(
            atendimento.clinica.nome
        )
        if clinica is not None:
            atendimento.clinica = clinica

        tipo = self.__controlador_tipo_atendimento.encontrar_tipo_atendimento_por_nome(
            atendimento.tipo_atendimento.nome
        )
        if tipo is not None:
            atendimento.tipo_atendimento = tipo

        procedimentos = []
        for procedimento in atendimento.procedimentos:
            atual = self.__controlador_procedimentos.encontrar_procedimento_por_id(
                procedimento.id
            )
            procedimentos.append(atual if atual is not None else procedimento)
        atendimento.procedimentos = procedimentos

    def obter_atendimentos(self):
        atendimentos = self.__atendimento_DAO.get_all()
        for atendimento in atendimentos:
            self.__atualizar_referencias(atendimento)
        return atendimentos

    def encontrar_atendimento_por_id(self, id):
        atendimento = self.__atendimento_DAO.get(id)
        if atendimento is not None:
            self.__atualizar_referencias(atendimento)
        return atendimento

    def __recalcular_valores(self, atendimento):
        valor_procedimentos = 0

        for procedimento in atendimento.procedimentos:
            valor_procedimentos += procedimento.custo

        atendimento.valor_procedimentos = valor_procedimentos
        atendimento.valor = atendimento.valor_atendimento + valor_procedimentos

    def __dados_resumo(self, atendimento):
        return {
            "paciente": atendimento.paciente.nome,
            "data": atendimento.data.strftime("%d/%m/%Y"),
            "clinica": atendimento.clinica.nome,
            "valor": atendimento.valor
        }

    def __dados_formulario(self, atendimento):
        return {
            "paciente": atendimento.paciente.cpf,
            "profissional": atendimento.profissional.cpf,
            "clinica": atendimento.clinica.nome,
            "tipo_atendimento": atendimento.tipo_atendimento.nome,
            "data": atendimento.data.strftime("%d/%m/%Y"),
            "horario_inicio": atendimento.horario_inicio.strftime("%H:%M"),
            "horario_fim": atendimento.horario_fim.strftime("%H:%M"),
            "valor": f"{atendimento.valor_atendimento:.2f}"
        }

    def __opcoes_formulario(self):
        pacientes = self.__controlador_paciente.obter_pacientes()
        if not pacientes:
            self.__tela_atendimento.mostra_mensagem(
                "Não é possível cadastrar atendimento sem um paciente cadastrado."
            )
            return None

        profissionais = self.__controlador_profissional.obter_profissionais()
        if not profissionais:
            self.__tela_atendimento.mostra_mensagem(
                "Não é possível cadastrar atendimento sem um profissional cadastrado."
            )
            return None

        clinicas = self.__controlador_clinica.obter_clinicas()
        if not clinicas:
            self.__tela_atendimento.mostra_mensagem(
                "Não é possível cadastrar atendimento sem uma clínica cadastrada."
            )
            return None

        tipos = self.__controlador_tipo_atendimento.obter_tipos_atendimento()
        if not tipos:
            self.__tela_atendimento.mostra_mensagem(
                "Não é possível cadastrar atendimento sem tipo de atendimento."
            )
            return None

        return (
            [{"nome": p.nome, "cpf": p.cpf} for p in pacientes],
            [{"nome": p.nome, "cpf": p.cpf} for p in profissionais],
            [{"nome": c.nome} for c in clinicas],
            [{"nome": t.nome} for t in tipos]
        )

    def __seleciona_atendimento(self):
        atendimentos = self.obter_atendimentos()

        if not atendimentos:
            self.__tela_atendimento.mostra_mensagem(
                "Nenhum atendimento cadastrado."
            )
            return None

        indice = self.__tela_atendimento.seleciona_atendimento(
            [self.__dados_resumo(a) for a in atendimentos]
        )

        if indice is None:
            return None

        return atendimentos[indice]

    def cadastrar_atendimento(self):
        opcoes = self.__opcoes_formulario()

        if opcoes is None:
            return

        dados_atendimento = self.__tela_atendimento.pega_dados_atendimento(*opcoes)

        if dados_atendimento is None:
            return

        paciente = self.__controlador_paciente.encontrar_paciente_por_cpf(
            dados_atendimento["paciente"]
        )
        profissional = self.__controlador_profissional.encontrar_profissional_por_cpf(
            dados_atendimento["profissional"]
        )
        clinica = self.__controlador_clinica.encontrar_clinica_por_nome(
            dados_atendimento["clinica"]
        )
        tipo_atendimento = (
            self.__controlador_tipo_atendimento
            .encontrar_tipo_atendimento_por_nome(
                dados_atendimento["tipo_atendimento"]
            )
        )

        if None in (paciente, profissional, clinica, tipo_atendimento):
            self.__tela_atendimento.mostra_mensagem(
                "Paciente, profissional, clínica ou tipo de atendimento não encontrado."
            )
            return

        dados_validos = self.validar_data_horarios(
            dados_atendimento, clinica
        )

        if dados_validos is None:
            return

        data, horario_inicio, horario_fim = dados_validos

        valor_atendimento = dados_atendimento["valor"]

        if valor_atendimento < 0:
            self.__tela_atendimento.mostra_mensagem(
                "O valor do atendimento não pode ser negativo."
            )
            return

        procedimentos = self.registrar_procedimentos()

        valor_procedimentos = 0

        for procedimento in procedimentos:
            valor_procedimentos += procedimento.custo

        valor_total = valor_atendimento + valor_procedimentos

        atendimento = Atendimento(
            self.__atendimento_DAO.proximo_id(),
            clinica,
            paciente,
            profissional,
            data,
            horario_inicio,
            horario_fim,
            tipo_atendimento,
            valor_atendimento,
            valor_procedimentos,
            valor_total,
            procedimentos
        )

        if valor_total > 0:
            pagamento_cadastrado = (
                self.__controlador_pagamentos.cadastrar_pagamento(atendimento)
            )

            if not pagamento_cadastrado:
                self.__controlador_procedimentos.remover_procedimentos(
                    procedimentos
                )
                self.__tela_atendimento.mostra_mensagem(
                    "Atendimento não cadastrado porque o pagamento não foi concluído."
                )
                return

        self.__atendimento_DAO.add(atendimento)

        self.__tela_atendimento.mostra_mensagem(
            "Atendimento cadastrado com sucesso!"
        )

    def listar_atendimentos(self):
        atendimentos = self.obter_atendimentos()

        if not atendimentos:
            self.__tela_atendimento.mostra_mensagem(
                "Nenhum atendimento cadastrado."
            )
            return

        dados_atendimentos = []

        for atendimento in atendimentos:
            pagamento = (
                self.__controlador_pagamentos.encontrar_pagamento_por_atendimento(atendimento)
            )

            if atendimento.procedimentos:
                procedimentos = "; ".join(
                    f"{p.descricao} (R$ {p.custo:.2f}, {p.profissional.nome})"
                    for p in atendimento.procedimentos
                )
            else:
                procedimentos = "Nenhum"

            dados_atendimentos.append({
                "paciente": atendimento.paciente.nome,
                "profissional": atendimento.profissional.nome,
                "clinica": atendimento.clinica.nome,
                "data": atendimento.data.strftime("%d/%m/%Y"),
                "horario_inicio": atendimento.horario_inicio.strftime("%H:%M"),
                "horario_fim": atendimento.horario_fim.strftime("%H:%M"),
                "tipo": atendimento.tipo_atendimento.nome,
                "valor": atendimento.valor,
                "restante": pagamento.valor_pago if pagamento is not None else 0,
                "forma_pagamento": (
                    pagamento.forma_pagamento() if pagamento is not None else "-"
                ),
                "procedimentos": procedimentos
            })

        self.__tela_atendimento.mostra_atendimentos(dados_atendimentos)

    def editar_atendimento(self):
        atendimento = self.__seleciona_atendimento()

        if atendimento is None:
            return

        opcoes = self.__opcoes_formulario()

        if opcoes is None:
            return

        valor_anterior = atendimento.valor

        dados_atendimento = self.__tela_atendimento.pega_dados_atendimento(
            *opcoes, dados=self.__dados_formulario(atendimento)
        )

        if dados_atendimento is None:
            return

        paciente = self.__controlador_paciente.encontrar_paciente_por_cpf(
            dados_atendimento["paciente"]
        )
        profissional = self.__controlador_profissional.encontrar_profissional_por_cpf(
            dados_atendimento["profissional"]
        )
        clinica = self.__controlador_clinica.encontrar_clinica_por_nome(
            dados_atendimento["clinica"]
        )
        tipo_atendimento = (
            self.__controlador_tipo_atendimento
            .encontrar_tipo_atendimento_por_nome(
                dados_atendimento["tipo_atendimento"]
            )
        )

        if None in (paciente, profissional, clinica, tipo_atendimento):
            self.__tela_atendimento.mostra_mensagem(
                "Paciente, profissional, clínica ou tipo de atendimento não encontrado."
            )
            return

        dados_validos = self.validar_data_horarios(
            dados_atendimento, clinica
        )

        if dados_validos is None:
            return

        data, horario_inicio, horario_fim = dados_validos

        valor_atendimento = dados_atendimento["valor"]

        if valor_atendimento < 0:
            self.__tela_atendimento.mostra_mensagem(
                "O valor do atendimento não pode ser negativo."
            )
            return

        atendimento.paciente = paciente
        atendimento.profissional = profissional
        atendimento.clinica = clinica
        atendimento.data = data
        atendimento.horario_inicio = horario_inicio
        atendimento.horario_fim = horario_fim
        atendimento.tipo_atendimento = tipo_atendimento
        atendimento.valor_atendimento = valor_atendimento

        self.__recalcular_valores(atendimento)

        self.__atendimento_DAO.update(atendimento)

        self.__controlador_pagamentos.atualizar_valor_pagamento(atendimento, valor_anterior)

        self.__tela_atendimento.mostra_mensagem(
            "Atendimento editado com sucesso!"
        )

    def excluir_atendimento(self):
        atendimento = self.__seleciona_atendimento()

        if atendimento is None:
            return

        self.__controlador_pagamentos.excluir_pagamento_por_atendimento(
            atendimento
        )

        self.__controlador_procedimentos.excluir_procedimentos_por_atendimento(
            atendimento
        )

        self.__atendimento_DAO.remove(atendimento.id)

        self.__tela_atendimento.mostra_mensagem(
            "Atendimento, procedimentos e pagamento excluídos com sucesso!"
        )

    def registrar_procedimentos(self):
        procedimentos = []

        resposta = self.__tela_atendimento.pede_por_procedimento()

        while resposta.lower() == "s":
            procedimento = self.__controlador_procedimentos.cadastrar_procedimento_por_atendimento()

            if procedimento is not None:
                procedimentos.append(procedimento)

            resposta = self.__tela_atendimento.pede_por_procedimento()

        if not procedimentos:
            self.__tela_atendimento.mostra_mensagem(
                "Nenhum procedimento foi registrado."
            )

        return procedimentos

    def atualizar_procedimento(self, procedimento):
        for atendimento in self.obter_atendimentos():
            if procedimento in atendimento.procedimentos:
                valor_anterior = atendimento.valor

                self.__recalcular_valores(atendimento)

                self.__atendimento_DAO.update(atendimento)

                self.__controlador_pagamentos.atualizar_valor_pagamento(
                    atendimento, valor_anterior
                )

    def remover_procedimento(self, procedimento):
        for atendimento in self.obter_atendimentos():
            if procedimento in atendimento.procedimentos:
                valor_anterior = atendimento.valor

                atendimento.procedimentos.remove(procedimento)

                self.__recalcular_valores(atendimento)

                self.__atendimento_DAO.update(atendimento)

                self.__controlador_pagamentos.atualizar_valor_pagamento(
                    atendimento, valor_anterior
                )

    def validar_data_horarios(self, dados, clinica):
        try:
            data = datetime.strptime(
                dados["data"], "%d/%m/%Y"
            ).date()

            horario_inicio = datetime.strptime(
                dados["horario_inicio"], "%H:%M"
            ).time()

            horario_fim = datetime.strptime(
                dados["horario_fim"], "%H:%M"
            ).time()

        except ValueError:
            self.__tela_atendimento.mostra_mensagem(
                "Data ou horário inválido. Use DD/MM/AAAA e HH:MM."
            )
            return None

        if horario_inicio >= horario_fim:
            self.__tela_atendimento.mostra_mensagem(
                "O horário de início deve ser anterior ao horário de término."
            )
            return None

        if (horario_inicio < clinica.horario_abertura or
                horario_fim > clinica.horario_fechamento):
            self.__tela_atendimento.mostra_mensagem(
                "O atendimento deve ocorrer dentro do horário de funcionamento da clínica."
            )
            return None

        return data, horario_inicio, horario_fim

    def vincular_procedimento(self, procedimento):
        atendimento = self.__seleciona_atendimento()

        if atendimento is None:
            return False

        valor_anterior = atendimento.valor

        atendimento.procedimentos.append(procedimento)

        self.__recalcular_valores(atendimento)

        self.__atendimento_DAO.update(atendimento)

        self.__controlador_pagamentos.atualizar_valor_pagamento(
            atendimento, valor_anterior
        )

        return True
