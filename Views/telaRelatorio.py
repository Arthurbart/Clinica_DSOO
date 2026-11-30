import FreeSimpleGUI as sg

from Views.telaBase import TelaBase


class TelaRelatorio(TelaBase):

    def mostrar_opcoes(self):
        return self.menu(
            "Relatórios",
            ["Clínicas com maior número de atendimentos",
             "Atendimentos mais caros e mais baratos",
             "Procedimentos mais realizados",
             "Procedimentos mais caros e mais baratos",
             "Voltar"]
        )

    def mostra_relatorio(self, titulo, linhas):
        sg.popup_scrolled(
            "\n".join(linhas), title=titulo, size=(70, 18)
        )
