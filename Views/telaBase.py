import FreeSimpleGUI as sg


class TelaBase():
    """Componentes de interface compartilhados por todas as telas.

    Cada tela abre uma janela, lê o botão clicado e os valores dos
    componentes (como no exemplo da aula) e fecha a janela em seguida.
    """

    def __init__(self):
        self.__window = None
        sg.theme("DarkTeal4")

    def abrir(self, titulo, layout):
        self.__window = sg.Window(titulo, layout)
        try:
            botao, valores = self.__window.read()
        finally:
            self.close()
        return botao, (valores or {})

    def close(self):
        if self.__window is not None:
            self.__window.close()
            self.__window = None

    def mostra_mensagem(self, mensagem):
        sg.popup(str(mensagem), title="Sistema de Clínicas")

    def converte_numero(self, texto):
        try:
            return float(str(texto).strip().replace(",", "."))
        except ValueError:
            return None


    def menu(self, titulo, opcoes):
        layout = [[sg.Text(titulo, font=("Helvetica", 20))]]
        for numero, texto in enumerate(opcoes, start=1):
            layout.append([sg.Button(texto, key=numero, size=(40, 1))])

        botao, _ = self.abrir(titulo, layout)

        if botao is None:
            return len(opcoes)
        return botao

    def formulario(self, titulo, campos, iniciais=None, bloqueados=(), validar=None):
        iniciais = dict(iniciais or {})

        while True:
            layout = [[sg.Text(titulo, font=("Helvetica", 18))]]

            for campo in campos:
                chave, rotulo = campo[0], campo[1]
                inicial = str(iniciais.get(chave, ""))
                bloqueado = chave in bloqueados

                if len(campo) == 3:
                    componente = sg.Combo(
                        campo[2], default_value=inicial, readonly=True,
                        disabled=bloqueado, key=chave, size=(40, 1)
                    )
                else:
                    componente = sg.InputText(
                        inicial, disabled=bloqueado, key=chave, size=(42, 1)
                    )

                layout.append([sg.Text(rotulo, size=(26, 1)), componente])

            layout.append([sg.Button("Confirmar"), sg.Cancel("Cancelar")])

            botao, valores = self.abrir(titulo, layout)

            if botao != "Confirmar":
                return None

            resultado = {}
            for campo in campos:
                chave = campo[0]
                if chave in bloqueados:
                    resultado[chave] = str(iniciais.get(chave, ""))
                else:
                    resultado[chave] = str(valores.get(chave, "")).strip()

            erro = None
            if any(valor == "" for valor in resultado.values()):
                erro = "Preencha todos os campos."
            elif validar is not None:
                erro = validar(resultado)

            if erro is None:
                return resultado

            self.mostra_mensagem(erro)
            iniciais = resultado

    def mostra_tabela(self, titulo, colunas, linhas):
        layout = [
            [sg.Text(titulo, font=("Helvetica", 18))],
            [sg.Table(
                values=linhas, headings=colunas, auto_size_columns=True,
                justification="left", num_rows=min(max(len(linhas), 3), 15),
                key="-TABELA-"
            )],
            [sg.Button("Fechar")]
        ]
        self.abrir(titulo, layout)

    def seleciona_linha(self, titulo, colunas, linhas):
        while True:
            layout = [
                [sg.Text(titulo, font=("Helvetica", 18))],
                [sg.Table(
                    values=linhas, headings=colunas, auto_size_columns=True,
                    justification="left", num_rows=min(max(len(linhas), 3), 15),
                    select_mode="browse", key="-TABELA-"
                )],
                [sg.Button("Selecionar"), sg.Cancel("Cancelar")]
            ]

            botao, valores = self.abrir(titulo, layout)

            if botao != "Selecionar":
                return None

            selecionadas = valores.get("-TABELA-")
            if selecionadas:
                return selecionadas[0]

            self.mostra_mensagem("Selecione uma linha da tabela.")
