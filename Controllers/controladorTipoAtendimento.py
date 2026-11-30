from Views.telaTipoAtendimento import TelaTipoAtendimento
from Models.tipoAtendimento import TipoAtendimento
from DAOs.tipoAtendimentoDAO import TipoAtendimentoDAO
from Exceptions.tipoDuplicadoException import TipoDuplicadoException


class ControladorTipoAtendimento:
    def __init__(self):
        self.__tela_tipo_atendimento = TelaTipoAtendimento()
        self.__tipo_atendimento_DAO = TipoAtendimentoDAO()

    def abre_tela(self):
        continua = True
        while continua:
            opcao = self.__tela_tipo_atendimento.mostrar_opcoes()

            if opcao == 1:
                self.cadastrar_tipo_atendimento()
            elif opcao == 2:
                self.listar_tipos_atendimento()
            elif opcao == 3:
                self.editar_tipo_atendimento()
            elif opcao == 4:
                self.excluir_tipo_atendimento()
            elif opcao == 5:
                continua = False
            else:
                self.__tela_tipo_atendimento.mostra_mensagem(
                    "Opção inválida."
                )

    def obter_tipos_atendimento(self):
        return self.__tipo_atendimento_DAO.get_all()

    def dados_tipo_atendimento(self, tipo_atendimento):
        return {
            "nome": tipo_atendimento.nome,
            "descricao": tipo_atendimento.descricao
        }

    def cadastrar_tipo_atendimento(self):
        dados_tipo_atendimento = (
            self.__tela_tipo_atendimento.pega_dados_tipo_atendimento()
        )

        if dados_tipo_atendimento is None:
            return

        try:
            self.verificar_nome_duplicado(
                dados_tipo_atendimento["nome"]
            )

            tipo_atendimento = TipoAtendimento(
                dados_tipo_atendimento["nome"],
                dados_tipo_atendimento["descricao"]
            )

            self.__tipo_atendimento_DAO.add(tipo_atendimento)

            self.__tela_tipo_atendimento.mostra_mensagem(
                "Tipo de atendimento cadastrado com sucesso!"
            )

        except TipoDuplicadoException as erro:
            self.__tela_tipo_atendimento.mostra_mensagem(str(erro))

    def listar_tipos_atendimento(self):
        tipos = self.__tipo_atendimento_DAO.get_all()

        if not tipos:
            self.__tela_tipo_atendimento.mostra_mensagem(
                "Nenhum tipo de atendimento cadastrado."
            )
            return

        self.__tela_tipo_atendimento.mostra_tipos_atendimento(
            [self.dados_tipo_atendimento(tipo) for tipo in tipos]
        )

    def __seleciona_tipo_atendimento(self):
        tipos = self.__tipo_atendimento_DAO.get_all()

        if not tipos:
            self.__tela_tipo_atendimento.mostra_mensagem(
                "Nenhum tipo de atendimento cadastrado."
            )
            return None

        nome = (
            self.__tela_tipo_atendimento
            .seleciona_tipo_atendimento_por_nome(
                [self.dados_tipo_atendimento(tipo) for tipo in tipos]
            )
        )

        if nome is None:
            return None

        return self.encontrar_tipo_atendimento_por_nome(nome)

    def editar_tipo_atendimento(self):
        tipo_atendimento = self.__seleciona_tipo_atendimento()

        if tipo_atendimento is None:
            return

        novos_dados = (
            self.__tela_tipo_atendimento
            .pega_dados_tipo_atendimento(
                self.dados_tipo_atendimento(tipo_atendimento)
            )
        )

        if novos_dados is None:
            return

        tipo_atendimento.descricao = novos_dados["descricao"]

        self.__tipo_atendimento_DAO.update(tipo_atendimento)

        self.__tela_tipo_atendimento.mostra_mensagem(
            "Tipo de atendimento editado com sucesso!"
        )

    def excluir_tipo_atendimento(self):
        tipo_atendimento = self.__seleciona_tipo_atendimento()

        if tipo_atendimento is None:
            return

        self.__tipo_atendimento_DAO.remove(tipo_atendimento.nome)

        self.__tela_tipo_atendimento.mostra_mensagem(
            "Tipo de atendimento excluído com sucesso!"
        )

    def encontrar_tipo_atendimento_por_nome(self, nome):
        return self.__tipo_atendimento_DAO.get(nome)

    def verificar_nome_duplicado(
        self, nome, tipo_atendimento_atual=None
    ):
        for tipo in self.__tipo_atendimento_DAO.get_all():
            if tipo.nome.strip().lower() == nome.strip().lower():
                if tipo != tipo_atendimento_atual:
                    raise TipoDuplicadoException()
