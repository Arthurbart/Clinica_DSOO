from Models.procedimento import Procedimento
from Views.telaProcedimento import TelaProcedimento
from DAOs.procedimentoDAO import ProcedimentoDAO


class ControladorProcedimento():
    def __init__(self, controlador_profissional):
        self.__tela_procedimento = TelaProcedimento()
        self.__procedimento_DAO = ProcedimentoDAO()
        self.__controlador_profissional = controlador_profissional
        self.__controlador_atendimento = None

    def abre_tela(self):
        continua = True
        while continua:
            opcao = self.__tela_procedimento.mostrar_opcoes()

            if opcao == 1:
                self.cadastrar_procedimento()
            elif opcao == 2:
                self.listar_procedimentos()
            elif opcao == 3:
                self.editar_procedimento()
            elif opcao == 4:
                self.excluir_procedimento()
            elif opcao == 5:
                continua = False

    def __atualizar_referencias(self, procedimento):
        profissional = (
            self.__controlador_profissional.encontrar_profissional_por_cpf(
                procedimento.profissional.cpf
            )
        )
        if profissional is not None:
            procedimento.profissional = profissional

    def obter_procedimentos(self):
        procedimentos = self.__procedimento_DAO.get_all()
        for procedimento in procedimentos:
            self.__atualizar_referencias(procedimento)
        return procedimentos

    def encontrar_procedimento_por_id(self, id):
        procedimento = self.__procedimento_DAO.get(id)
        if procedimento is not None:
            self.__atualizar_referencias(procedimento)
        return procedimento

    def dados_procedimento(self, procedimento):
        return {
            "descricao": procedimento.descricao,
            "custo": f"{procedimento.custo:.2f}",
            "profissional": procedimento.profissional.cpf,
            "nome_profissional": procedimento.profissional.nome
        }

    def __dados_profissionais(self):
        return [
            {"nome": profissional.nome, "cpf": profissional.cpf}
            for profissional in self.__controlador_profissional.obter_profissionais()
        ]

    def __criar_procedimento(self):
        profissionais = self.__dados_profissionais()

        if not profissionais:
            self.__tela_procedimento.mostra_mensagem(
                "Cadastre um profissional antes de cadastrar um procedimento."
            )
            return None

        dados_procedimento = (
            self.__tela_procedimento.pega_dados_procedimento(profissionais)
        )

        if dados_procedimento is None:
            return None

        profissional = (
            self.__controlador_profissional.encontrar_profissional_por_cpf(
                dados_procedimento["profissional"]
            )
        )

        if profissional is None:
            self.__tela_procedimento.mostra_mensagem(
                "Profissional não encontrado."
            )
            return None

        custo = dados_procedimento["custo"]

        if custo < 0:
            self.__tela_procedimento.mostra_mensagem(
                "O custo não pode ser negativo."
            )
            return None

        return Procedimento(
            self.__procedimento_DAO.proximo_id(),
            dados_procedimento["descricao"],
            custo,
            profissional
        )

    def cadastrar_procedimento_por_atendimento(self):
        procedimento = self.__criar_procedimento()

        if procedimento is None:
            return None

        self.__procedimento_DAO.add(procedimento)

        self.__tela_procedimento.mostra_mensagem(
            "Procedimento cadastrado com sucesso!"
        )

        return procedimento

    def cadastrar_procedimento(self):
        atendimentos = self.__controlador_atendimento.obter_atendimentos()

        if not atendimentos:
            self.__tela_procedimento.mostra_mensagem(
                "Cadastre um atendimento antes de cadastrar um procedimento."
            )
            return None

        procedimento = self.__criar_procedimento()

        if procedimento is None:
            return None

        vinculado = (
            self.__controlador_atendimento.vincular_procedimento(
                procedimento
            )
        )

        if not vinculado:
            return None

        self.__procedimento_DAO.add(procedimento)

        self.__tela_procedimento.mostra_mensagem(
            "Procedimento cadastrado e vinculado com sucesso!"
        )

        return procedimento

    def listar_procedimentos(self):
        procedimentos = self.obter_procedimentos()

        if not procedimentos:
            self.__tela_procedimento.mostra_mensagem("Nenhum procedimento cadastrado.")
            return

        self.__tela_procedimento.mostra_procedimentos(
            [self.dados_procedimento(p) for p in procedimentos]
        )

    def __seleciona_procedimento(self):
        procedimentos = self.obter_procedimentos()

        if not procedimentos:
            self.__tela_procedimento.mostra_mensagem("Nenhum procedimento cadastrado.")
            return None

        indice = self.__tela_procedimento.seleciona_procedimento(
            [self.dados_procedimento(p) for p in procedimentos]
        )

        if indice is None:
            return None

        return procedimentos[indice]

    def editar_procedimento(self):
        procedimento = self.__seleciona_procedimento()

        if procedimento is None:
            return

        profissionais = self.__dados_profissionais()

        if not profissionais:
            self.__tela_procedimento.mostra_mensagem(
                "Cadastre um profissional antes de editar um procedimento."
            )
            return

        novos_dados = self.__tela_procedimento.pega_dados_procedimento(
            profissionais, self.dados_procedimento(procedimento)
        )

        if novos_dados is None:
            return

        profissional = self.__controlador_profissional.encontrar_profissional_por_cpf(
            novos_dados["profissional"]
        )

        if profissional is None:
            self.__tela_procedimento.mostra_mensagem(
                "Profissional não encontrado."
            )
            return

        custo = novos_dados["custo"]

        if custo < 0:
            self.__tela_procedimento.mostra_mensagem(
                "O custo não pode ser negativo."
            )
            return

        procedimento.descricao = novos_dados["descricao"]
        procedimento.custo = custo
        procedimento.profissional = profissional

        self.__procedimento_DAO.update(procedimento)

        self.__controlador_atendimento.atualizar_procedimento(
            procedimento
        )

        self.__tela_procedimento.mostra_mensagem(
            "Procedimento editado com sucesso!"
        )

    def excluir_procedimento(self):
        procedimento = self.__seleciona_procedimento()

        if procedimento is None:
            return

        self.__controlador_atendimento.remover_procedimento(
            procedimento
        )

        self.__procedimento_DAO.remove(procedimento.id)

        self.__tela_procedimento.mostra_mensagem(
            "Procedimento excluído com sucesso!"
        )

    def definir_controlador_atendimento(self, controlador_atendimento):
        self.__controlador_atendimento = controlador_atendimento

    def remover_procedimentos(self, procedimentos):
        for procedimento in procedimentos:
            self.__procedimento_DAO.remove(procedimento.id)

    def excluir_procedimentos_por_atendimento(self, atendimento):
        self.remover_procedimentos(atendimento.procedimentos)

        atendimento.procedimentos = []
