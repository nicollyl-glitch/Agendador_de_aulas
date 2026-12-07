



import flet as ft
from src.model.aulas_model import Aulas


class HorarioView(ft.View):

    def __init__(self, pagina: ft.Page, login):
        super().__init__()

        self.pagina = pagina
        self.login = login

        self.route = "/horario"
        self.bgcolor = "#ecffe6"
        self.scroll = ft.ScrollMode.AUTO

        dias = [
            "Segunda-feira",
            "Terça-feira",
            "Quarta-feira",
            "Quinta-feira",
            "Sexta-feira"
        ]

        titulo = ft.Text(
            "Meu horário semanal",
            size=25,
            color="#126b00",
            weight=ft.FontWeight.BOLD
        )

        # Buscar aulas do usuário no banco
        aulas = Aulas.listar_aulas(self.login)

        # Identificar os horários existentes
        horarios = sorted(set(
            str(aula[1])[:5] for aula in aulas 
        )) #*aprendi (sorted serve para ordenar uma lista com outra nova lista sem alterar a lista original)

        # Criar o cabeçalho
        cabecalho = [
            ft.Container(
                content=ft.Text(
                    "Horário",
                    color="white",
                    weight=ft.FontWeight.BOLD
                ),
                bgcolor="#1e6b0f",
                width=100,
                height=60,
                alignment=ft.Alignment.CENTER
            )
        ]

        for dia in dias:
            cabecalho.append(
                ft.Container(
                    content=ft.Text(
                        dia,
                        color="white",
                        weight=ft.FontWeight.BOLD,
                        text_align=ft.TextAlign.CENTER
                    ),
                    bgcolor="#1e6b0f",
                    width=155,
                    height=60,
                    alignment=ft.Alignment.CENTER,
                    padding=5
                )
            )

        linhas = [ft.Row(controls=cabecalho, spacing=2)]

        # Criar as linhas de horários
        for horario in horarios:

            celulas = [
                ft.Container(
                    content=ft.Text(
                        horario,
                        weight=ft.FontWeight.BOLD
                    ),
                    bgcolor="#C6EEC6",
                    width=100,
                    height=120,
                    alignment=ft.Alignment.CENTER
                )
            ]

            for dia in dias:

                # Encontrar a aula daquele dia e horário
                aulas_encontradas = [
                    aula for aula in aulas
                    if aula[0] == dia
                    and str(aula[1])[:5] == horario
                ]

                conteudo = []

                for aula in aulas_encontradas:

                    materia = aula[3]
                    professor = aula[4]
                    sala = aula[5]
                    hora_fim = str(aula[2])[:5]

                    conteudo.append(
                        ft.Text(
                            materia,
                            weight=ft.FontWeight.BOLD,
                            color="#126b00",
                            size=13
                        )
                    )

                    conteudo.append(
                        ft.Text(
                            f"Professor: {professor}",
                            size=10
                        )
                    )

                    conteudo.append(
                        ft.Text(
                            f"Sala: {sala}",
                            size=10
                        )
                    )

                    conteudo.append(
                        ft.Text(
                            f"Até: {hora_fim}",
                            size=10
                        )
                    )

                if not conteudo:
                    conteudo = [
                        ft.Text(
                            "-",
                            color="#888888"
                        )
                    ]

                celulas.append(
                    ft.Container(
                        content=ft.Column(
                            controls=conteudo,
                            spacing=3,
                            alignment=ft.MainAxisAlignment.CENTER,
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER
                        ),
                        bgcolor="#ffffff",
                        border=ft.border.all(1, "#9dcc9d"),
                        border_radius=8,
                        width=155,
                        height=120,
                        padding=5,
                        alignment=ft.Alignment.CENTER
                    )
                )

            linhas.append(
                ft.Row(
                    controls=celulas,
                    spacing=2
                )
            )

        if not aulas:
            mensagem = ft.Text(
                "Nenhuma aula cadastrada ainda.",
                color="#126b00",
                size=16
            )
        else:
            mensagem = ft.Text(
                "Horários cadastrados no banco de dados.",
                color="#126b00"
            )

        tabela = ft.Column(
            controls=linhas,
            spacing=3,
            scroll=ft.ScrollMode.AUTO
        )

        self.controls = [
            ft.Container(
                content=ft.Column(
                    controls=[
                        titulo,
                        mensagem,
                        tabela
                    ],
                    spacing=20,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER
                ),
                padding=15,
                expand=True
            )
        ]

       