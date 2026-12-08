import flet as ft
from src.model.aulas_model import Aulas 


class HorarioView(ft.View):

    def __init__(self, pagina: ft.Page):
        super().__init__()
        self.vertical_alignment = "Center"

        self.pagina = pagina
        self.login = pagina.session.store.get("usuario_logado")

        self.route = "/horario"
        self.bgcolor = "#ecffe6"
        self.scroll = ft.ScrollMode.AUTO

        dias = [
            "Segunda-feira",
            "Terça-feira",
            "Quarta-feira",
            "Quinta-feira",
            "Sexta-feira",
        ]

        # Título da página
        titulo = ft.Text(
            "Meu horário semanal",
            size=25,
            color="#126b00",
            weight=ft.FontWeight.BOLD,
            font_family="Elephant",
        )

        # Buscar as aulas cadastradas do usuário logado
        aulas = Aulas.listar_aulas(self.login) or []

        # Guardar os horários únicos e colocar em ordem
        horarios = []
        for aula in aulas:
            horario = str(aula["hora_inicio"])[:5]  # pega os 5 primeiros caracteres
            if horario not in horarios:
                horarios.append(horario)

        horarios.sort() #*aprendi(sort serve aparecer os horarios em  ordem cronológica)

        # Cabeçalho da tabela
        cabecalho = [
            ft.Container(
                content=ft.Text("Horário", color="white", weight=ft.FontWeight.BOLD),
                bgcolor="#1e6b0f",
                width=100,
                height=60,
                border_radius=8,
                alignment=ft.Alignment.CENTER,
            )
        ]

        for dia in dias:
            cabecalho.append(
                ft.Container(
                    content=ft.Text(
                        dia,
                        color="white",
                        weight=ft.FontWeight.BOLD,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    bgcolor="#1e6b0f",
                    width=155,
                    height=60,
                    border_radius=8,
                    alignment=ft.Alignment.CENTER,
                )
            )

        linhas = [ft.Row(controls=cabecalho, spacing=4)]

        # Criar as linhas de horários da tabela
        for horario in horarios:
            celulas = [
                ft.Container(
                    content=ft.Text(
                        horario, weight=ft.FontWeight.BOLD, color="#126b00"
                    ),
                    bgcolor="#C6EEC6",
                    width=100,
                    height=120,
                    border_radius=8,
                    alignment=ft.Alignment.CENTER,
                )
            ]

            for dia in dias:
                conteudo = []

                # Encaixa a aula na coluna correspondente ao dia salvo no cadastro
                for aula in aulas:
                    if (
                        aula["dia_semana"] == dia
                        and str(aula["hora_inicio"])[:5] == horario
                    ):
                        # Linha com o nome da matéria + ícone de excluir
                        conteudo.append(
                            ft.Row(
                                controls=[
                                    ft.Text(
                                        str(aula["materia"]),
                                        weight=ft.FontWeight.BOLD,
                                        color="#126b00",
                                        expand=True,
                                        overflow=ft.TextOverflow.ELLIPSIS,
                                    ),
                                    ft.IconButton(
                                        icon=ft.Icons.DELETE,
                                        icon_color="#126b00",
                                        icon_size=18,
                                        tooltip="Excluir aula",
                                        data=aula.get("id_aulas"),
                                        on_click=self.excluir_aula,
                                    ),
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                spacing=2,
                            )
                        )
                        conteudo.append(
                            ft.Text(
                                f"Prof: {aula['nome_professor']}",
                                size=11,
                                color="#333333",
                            )
                        )
                        conteudo.append(
                            ft.Text(
                                f"Sala: {aula['identificacao']}",
                                size=11,
                                color="#333333",
                            )
                        )
                        conteudo.append(
                            ft.Text(
                                f"Até: {str(aula['hora_fim'])[:5]}",
                                size=11,
                                color="#555555",
                            )
                        )

                # Se não tiver aula nesse dia e horário, mostra um traço
                if len(conteudo) == 0:
                    conteudo.append(ft.Text("-", color="#888888", size=16))

                celulas.append(
                    ft.Container(
                        content=ft.Column(
                            controls=conteudo,
                            alignment=ft.MainAxisAlignment.CENTER,
                            spacing=2,
                        ),
                        bgcolor="white",
                        border=ft.Border.all(1, "#9dcc9d"),
                        border_radius=8,
                        width=155,
                        height=120,
                        padding=5,
                        alignment=ft.Alignment.CENTER,
                    )
                )

            linhas.append(ft.Row(controls=celulas, spacing=4))

        # Mensagem de status
        if len(aulas) == 0:
            mensagem = "Nenhuma aula cadastrada ainda."
        else:
            mensagem = f"Total de {len(aulas)} aula(s) cadastrada(s)."

        tabela = ft.Column(
            controls=linhas,
            spacing=4,
            scroll=ft.ScrollMode.AUTO,
           
        )

               # 1. No cabeçalho e nas linhas, adicione tight=True
        tabela = ft.Column(
            controls=linhas,
            spacing=4,
            width=895,  # Largura exata das 6 colunas -> centraliza perfeitamente!
        )

        self.controls = [
            ft.Container(
                content=ft.Column(
                    controls=[
                        titulo,
                        ft.Text(mensagem, color="#126b00", size=14),
                        tabela,
                    ],
                    spacing=15,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                padding=15,
                alignment=ft.Alignment.TOP_CENTER,  # Centraliza no meio sem cortar o topo!
            )
        ]

        

        

    def excluir_aula(self, e):
        id_aula = e.control.data
        if id_aula and Aulas.excluir(id_aula):
            # self.pagina.views[-1] = HorarioView(self.pagina)
            self.atualizar_tela()


            self.pagina.update()

    
    def atualizar_tela(self):
        dias = [
            "Segunda-feira",
            "Terça-feira",
            "Quarta-feira",
            "Quinta-feira",
            "Sexta-feira",
        ]

        # Título da página
        titulo = ft.Text(
            "Meu horário semanal",
            size=25,
            color="#126b00",
            weight=ft.FontWeight.BOLD,
            font_family="Elephant",
        )

        # Buscar as aulas cadastradas do usuário logado
        aulas = Aulas.listar_aulas(self.login) or []

        # Guardar os horários únicos e colocar em ordem
        horarios = []
        for aula in aulas:
            horario = str(aula["hora_inicio"])[:5]  # pega os 5 primeiros caracteres
            if horario not in horarios:
                horarios.append(horario)

        horarios.sort()

        # Cabeçalho da tabela
        cabecalho = [
            ft.Container(
                content=ft.Text("Horário", color="white", weight=ft.FontWeight.BOLD),
                bgcolor="#1e6b0f",
                width=100,
                height=60,
                border_radius=8,
                alignment=ft.Alignment.CENTER,
            )
        ]

        for dia in dias:
            cabecalho.append(
                ft.Container(
                    content=ft.Text(
                        dia,
                        color="white",
                        weight=ft.FontWeight.BOLD,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    bgcolor="#1e6b0f",
                    width=155,
                    height=60,
                    border_radius=8,
                    alignment=ft.Alignment.CENTER,
                )
            )

        linhas = [ft.Row(controls=cabecalho, spacing=4)]

        # Criar as linhas de horários da tabela
        for horario in horarios:
            celulas = [
                ft.Container(
                    content=ft.Text(
                        horario, weight=ft.FontWeight.BOLD, color="#126b00"
                    ),
                    bgcolor="#C6EEC6",
                    width=100,
                    height=120,
                    border_radius=8,
                    alignment=ft.Alignment.CENTER,
                )
            ]

            for dia in dias:
                conteudo = []

                # Encaixa a aula na coluna correspondente ao dia salvo no cadastro
                for aula in aulas:
                    if (
                        aula["dia_semana"] == dia
                        and str(aula["hora_inicio"])[:5] == horario
                    ):
                        # Linha com o nome da matéria + ícone de excluir
                        conteudo.append(
                            ft.Row(
                                controls=[
                                    ft.Text(
                                        str(aula["materia"]),
                                        weight=ft.FontWeight.BOLD,
                                        color="#126b00",
                                        expand=True,
                                        overflow=ft.TextOverflow.ELLIPSIS,
                                    ),
                                    ft.IconButton(
                                        icon=ft.Icons.DELETE,
                                        icon_color="#126b00",
                                        icon_size=18,
                                        tooltip="Excluir aula",
                                        data=aula.get("id_aulas"),
                                        on_click=self.excluir_aula,
                                    ),
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                spacing=2,
                            )
                        )
                        conteudo.append(
                            ft.Text(
                                f"Prof: {aula['nome_professor']}",
                                size=11,
                                color="#333333",
                            )
                        )
                        conteudo.append(
                            ft.Text(
                                f"Sala: {aula['identificacao']}",
                                size=11,
                                color="#333333",
                            )
                        )
                        conteudo.append(
                            ft.Text(
                                f"Até: {str(aula['hora_fim'])[:5]}",
                                size=11,
                                color="#555555",
                            )
                        )

                # Se não tiver aula nesse dia e horário, mostra um traço
                if len(conteudo) == 0:
                    conteudo.append(ft.Text("-", color="#888888", size=16))

                celulas.append(
                    ft.Container(
                        content=ft.Column(
                            controls=conteudo,
                            alignment=ft.MainAxisAlignment.CENTER,
                            spacing=2,
                        ),
                        bgcolor="white",
                        border=ft.Border.all(1, "#9dcc9d"),
                        border_radius=8,
                        width=155,
                        height=120,
                        padding=5,
                        alignment=ft.Alignment.CENTER,
                    )
                )

            linhas.append(ft.Row(controls=celulas, spacing=4))

        # Mensagem de status
        if len(aulas) == 0:
            mensagem = "Nenhuma aula cadastrada ainda."
        else:
            mensagem = f"Total de {len(aulas)} aula(s) cadastrada(s)."

            
        tabela = ft.Column(
            controls=linhas,
            spacing=4,
            width=895,  # Largura exata das 6 colunas -> centraliza perfeitamente!
        )

        self.controls = [
            ft.Container(
                content=ft.Column(
                    controls=[
                        titulo,
                        ft.Text(mensagem, color="#126b00", size=14),
                        tabela,
                    ],
                    spacing=15,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                padding=15,
                alignment=ft.Alignment.TOP_CENTER,  # Centraliza no meio sem cortar o topo!
            )
        ]
