from Views.telaPaciente import TelaPaciente
from Models.paciente import Paciente
from DAOs.pacienteDAO import PacienteDAO
from Exceptions.cpfDuplicadoException import CpfDuplicadoException
from Exceptions.menorDeIdadeException import MenorDeIdadeException


class ControladorPaciente:
    def __init__(self, controlador_pessoa):
        self.__tela_paciente = TelaPaciente()
        self.__paciente_DAO = PacienteDAO()
        self.__controlador_pessoa = controlador_pessoa

    def abre_tela(self):
        continua = True
        while continua:
            opcao = self.__tela_paciente.mostrar_opcoes()

            if opcao == 1:
                self.cadastrar_paciente()
            elif opcao == 2:
                self.listar_pacientes()
            elif opcao == 3:
                self.editar_paciente()
            elif opcao == 4:
                self.excluir_paciente()
            elif opcao == 5:
                continua = False

    def obter_pacientes(self):
        return self.__paciente_DAO.get_all()

    def dados_paciente(self, paciente):
        return {
            "nome": paciente.nome,
            "celular": paciente.celular,
            "cpf": paciente.cpf,
            "idade": paciente.idade
        }

    def cadastrar_paciente(self):
        dados_paciente = self.__tela_paciente.pega_dados_paciente()

        if dados_paciente is None:
            return

        try:
            if int(dados_paciente["idade"]) < 18:
                raise MenorDeIdadeException()

            self.__controlador_pessoa.verificar_cpf_duplicado(dados_paciente["cpf"])

            paciente = Paciente(
                dados_paciente["nome"],
                dados_paciente["celular"],
                dados_paciente["cpf"],
                dados_paciente["idade"]
            )

            self.__paciente_DAO.add(paciente)
            self.__tela_paciente.mostra_mensagem("Paciente cadastrado com sucesso!")

        except (CpfDuplicadoException, MenorDeIdadeException) as erro:
            self.__tela_paciente.mostra_mensagem(str(erro))

    def listar_pacientes(self):
        pacientes = self.__paciente_DAO.get_all()
        if not pacientes:
            self.__tela_paciente.mostra_mensagem("Nenhum paciente cadastrado.")
            return
        self.__tela_paciente.mostra_pacientes(
            [self.dados_paciente(paciente) for paciente in pacientes]
        )

    def __seleciona_paciente(self):
        pacientes = self.__paciente_DAO.get_all()
        if not pacientes:
            self.__tela_paciente.mostra_mensagem("Nenhum paciente cadastrado.")
            return None
        cpf = self.__tela_paciente.seleciona_paciente_por_cpf(
            [self.dados_paciente(paciente) for paciente in pacientes]
        )
        if cpf is None:
            return None
        return self.encontrar_paciente_por_cpf(cpf)

    def editar_paciente(self):
        paciente = self.__seleciona_paciente()

        if paciente is None:
            return

        novos_dados = self.__tela_paciente.pega_dados_paciente(
            self.dados_paciente(paciente)
        )

        if novos_dados is None:
            return

        try:
            if int(novos_dados["idade"]) < 18:
                raise MenorDeIdadeException()

            paciente.nome = novos_dados["nome"]
            paciente.celular = novos_dados["celular"]
            paciente.idade = novos_dados["idade"]

            self.__paciente_DAO.update(paciente)
            self.__tela_paciente.mostra_mensagem("Paciente editado com sucesso!")

        except MenorDeIdadeException as erro:
            self.__tela_paciente.mostra_mensagem(str(erro))

    def excluir_paciente(self):
        paciente = self.__seleciona_paciente()

        if paciente is None:
            return

        self.__paciente_DAO.remove(paciente.cpf)
        self.__tela_paciente.mostra_mensagem("Paciente excluído com sucesso!")

    def encontrar_paciente_por_cpf(self, cpf):
        return self.__paciente_DAO.get(cpf)
