from Views.telaProfissional import TelaProfissional
from Models.profissional import Profissional
from DAOs.profissionalDAO import ProfissionalDAO
from Exceptions.cpfDuplicadoException import CpfDuplicadoException


class ControladorProfissional:
    def __init__(self, controlador_pessoa):
        self.__tela_profissional = TelaProfissional()
        self.__profissional_DAO = ProfissionalDAO()
        self.__controlador_pessoa = controlador_pessoa

    def abre_tela(self):
        continua = True
        while continua:
            opcao = self.__tela_profissional.mostrar_opcoes()

            if opcao == 1:
                self.cadastrar_profissional()
            elif opcao == 2:
                self.listar_profissionais()
            elif opcao == 3:
                self.editar_profissional()
            elif opcao == 4:
                self.excluir_profissional()
            elif opcao == 5:
                continua = False

    def obter_profissionais(self):
        return self.__profissional_DAO.get_all()

    def dados_profissional(self, profissional):
        return {
            "nome": profissional.nome,
            "celular": profissional.celular,
            "cpf": profissional.cpf,
            "especialidade": profissional.especialidade,
            "registro_profissional": profissional.registro_profissional
        }

    def cadastrar_profissional(self):
        dados_profissional = self.__tela_profissional.pega_dados_profissional()

        if dados_profissional is None:
            return

        try:
            self.__controlador_pessoa.verificar_cpf_duplicado(dados_profissional["cpf"])

            profissional = Profissional(
                dados_profissional["nome"],
                dados_profissional["celular"],
                dados_profissional["cpf"],
                dados_profissional["especialidade"],
                dados_profissional["registro_profissional"]
            )

            self.__profissional_DAO.add(profissional)
            self.__tela_profissional.mostra_mensagem(
                "Profissional cadastrado com sucesso!"
            )

        except CpfDuplicadoException as erro:
            self.__tela_profissional.mostra_mensagem(str(erro))

    def listar_profissionais(self):
        profissionais = self.__profissional_DAO.get_all()
        if not profissionais:
            self.__tela_profissional.mostra_mensagem("Nenhum profissional cadastrado.")
            return
        self.__tela_profissional.mostra_profissionais(
            [self.dados_profissional(p) for p in profissionais]
        )

    def __seleciona_profissional(self):
        profissionais = self.__profissional_DAO.get_all()
        if not profissionais:
            self.__tela_profissional.mostra_mensagem("Nenhum profissional cadastrado.")
            return None
        cpf = self.__tela_profissional.seleciona_profissional_por_cpf(
            [self.dados_profissional(p) for p in profissionais]
        )
        if cpf is None:
            return None
        return self.encontrar_profissional_por_cpf(cpf)

    def editar_profissional(self):
        profissional = self.__seleciona_profissional()

        if profissional is None:
            return

        novos_dados = self.__tela_profissional.pega_dados_profissional(
            self.dados_profissional(profissional)
        )

        if novos_dados is None:
            return

        profissional.nome = novos_dados["nome"]
        profissional.celular = novos_dados["celular"]
        profissional.especialidade = novos_dados["especialidade"]
        profissional.registro_profissional = novos_dados["registro_profissional"]

        self.__profissional_DAO.update(profissional)
        self.__tela_profissional.mostra_mensagem("Profissional editado com sucesso!")

    def excluir_profissional(self):
        profissional = self.__seleciona_profissional()

        if profissional is None:
            return

        self.__profissional_DAO.remove(profissional.cpf)
        self.__tela_profissional.mostra_mensagem("Profissional excluído com sucesso!")

    def encontrar_profissional_por_cpf(self, cpf):
        return self.__profissional_DAO.get(cpf)
