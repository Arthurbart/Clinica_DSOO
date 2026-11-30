from Views.telaClinica import TelaClinica
from Models.clinica import Clinica
from DAOs.clinicaDAO import ClinicaDAO
from Exceptions.clinicaDuplicadaException import ClinicaDuplicadaException
from datetime import datetime


class ControladorClinica:
    def __init__(self):
        self.__tela_clinica = TelaClinica()
        self.__clinica_DAO = ClinicaDAO()

    def abre_tela(self):
        continua = True
        while continua:
            opcao = self.__tela_clinica.mostrar_opcoes()

            if opcao == 1:
                self.cadastrar_clinica()
            elif opcao == 2:
                self.listar_clinicas()
            elif opcao == 3:
                self.editar_clinica()
            elif opcao == 4:
                self.excluir_clinica()
            elif opcao == 5:
                continua = False

    def obter_clinicas(self):
        return self.__clinica_DAO.get_all()

    def dados_clinica(self, clinica):
        return {
            "nome": clinica.nome,
            "localizacao": clinica.localizacao,
            "descricao": clinica.descricao,
            "horario_abertura": clinica.horario_abertura.strftime("%H:%M"),
            "horario_fechamento": clinica.horario_fechamento.strftime("%H:%M")
        }

    def cadastrar_clinica(self):
        dados_clinica = self.__tela_clinica.pega_dados_clinica()

        if dados_clinica is None:
            return

        try:
            self.verificar_nome_duplicado(dados_clinica["nome"])

            abertura, fechamento = self.validar_horarios(
                dados_clinica["horario_abertura"], dados_clinica["horario_fechamento"]
            )

            clinica = Clinica(dados_clinica["nome"], dados_clinica["localizacao"], dados_clinica["descricao"], abertura, fechamento)
            self.__clinica_DAO.add(clinica)
            self.__tela_clinica.mostra_mensagem("Clínica cadastrada com sucesso!")
        except (ClinicaDuplicadaException, ValueError) as erro:
            self.__tela_clinica.mostra_mensagem(str(erro))

    def listar_clinicas(self):
        clinicas = self.__clinica_DAO.get_all()
        if not clinicas:
            self.__tela_clinica.mostra_mensagem("Nenhuma clínica cadastrada.")
            return
        self.__tela_clinica.mostra_clinicas(
            [self.dados_clinica(clinica) for clinica in clinicas]
        )

    def __seleciona_clinica(self):
        clinicas = self.__clinica_DAO.get_all()
        if not clinicas:
            self.__tela_clinica.mostra_mensagem("Nenhuma clínica cadastrada.")
            return None
        nome = self.__tela_clinica.seleciona_clinica_por_nome(
            [self.dados_clinica(clinica) for clinica in clinicas]
        )
        if nome is None:
            return None
        return self.encontrar_clinica_por_nome(nome)

    def editar_clinica(self):
        clinica = self.__seleciona_clinica()

        if clinica is None:
            return

        novos_dados = self.__tela_clinica.pega_dados_clinica(
            self.dados_clinica(clinica)
        )

        if novos_dados is None:
            return

        try:
            abertura, fechamento = self.validar_horarios(
                novos_dados["horario_abertura"], novos_dados["horario_fechamento"]
            )

            clinica.localizacao = novos_dados["localizacao"]
            clinica.descricao = novos_dados["descricao"]
            clinica.horario_abertura = abertura
            clinica.horario_fechamento = fechamento

            self.__clinica_DAO.update(clinica)
            self.__tela_clinica.mostra_mensagem("Clínica editada com sucesso!")
        except ValueError as erro:
            self.__tela_clinica.mostra_mensagem(str(erro))

    def excluir_clinica(self):
        clinica = self.__seleciona_clinica()

        if clinica is None:
            return

        self.__clinica_DAO.remove(clinica.nome)
        self.__tela_clinica.mostra_mensagem("Clínica excluída com sucesso!")

    def encontrar_clinica_por_nome(self, nome):
        return self.__clinica_DAO.get(nome)

    def verificar_nome_duplicado(self, nome, clinica_atual=None):
        for clinica in self.__clinica_DAO.get_all():
            if clinica.nome.strip().lower() == nome.strip().lower() and clinica != clinica_atual:
                raise ClinicaDuplicadaException()

    def validar_horarios(self, horario_abertura, horario_fechamento):
        try:
            abertura = datetime.strptime(
                horario_abertura, "%H:%M"
            ).time()

            fechamento = datetime.strptime(
                horario_fechamento, "%H:%M"
            ).time()

        except ValueError:
            raise ValueError(
                "Horário inválido! Utilize o formato HH:MM."
            )

        if abertura >= fechamento:
            raise ValueError(
                "O horário de abertura deve ser anterior ao fechamento."
            )

        return abertura, fechamento
