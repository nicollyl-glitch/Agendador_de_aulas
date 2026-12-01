import flet as ft

import flet as ft

class HorarioView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/horario"
        self.bgcolor = "#eeffe6"

        # Dias da semana
        dias = [
            "SEGUNDA",
            "TERÇA",
            "QUARTA",
            "QUINTA",
            "SEXTA"
        ]

        # Horários
        horarios = [
            "07:00",
            "08:00",
            "09:00",
            "10:00",
            "11:00"
        ]

        # Dados de exemplo (posteriormente virão do banco)
        materias = {
            "SEGUNDA": {
                "07:00": "Matemática",
                "08:00": "Português",
                "09:00": "História"
            },
            "TERÇA": {
                "07:00": "Geografia",
                "08:00": "Biologia"
            },
            "QUARTA": {
                "07:00": "Programação",
                "08:00": "Matemática"
            },
            "QUINTA": {
                "07:00": "Inglês",
                "09:00": "Física"
            },
            "SEXTA": {
                "07:00": "Banco de Dados",
                "08:00": "Programação"
            }
        }

        # Função para criar cada célula
        def criar_celula(texto, cor="#ffffff", largura=None):
            return ft.Container(
                content=ft.Text(
                    texto,
                    size=12,
                    color="#155309",
                    weight="bold",
                    text_align=ft.TextAlign.CENTER
                ),
                bgcolor=cor,
                width=largura,
                height=65,
                expand=1 if largura is None else None,
                alignment=ft.Alignment(0, 0),
                border=ft.border.all(1, "#c5d6bd"),
                border_radius=5
            )

        # Cabeçalho dos dias
        cabecalho = ft.Row(
            controls=[
                criar_celula("HORÁRIO", "#cf71fa", 90)
            ] + [
                criar_celula(dia, "#cf71fa")
                for dia in dias
            ],
            spacing=5
        )

        # Linhas dos horários
        linhas = []

        for horario in horarios:

            celulas = [
                criar_celula(horario, "#d9c0e8", 90)
            ]

            for dia in dias:

                materia = materias.get(dia, {}).get(
                    horario, ""
                )

                celulas.append(
                    criar_celula(
                        materia,
                        "#ffffff" if materia else "#f3f5f1"
                    )
                )

            linhas.append(
                ft.Row(
                    controls=celulas,
                    spacing=5
                )
            )

        # Conteúdo da página
        self.controls = [
            ft.Column(
                controls=[
                    ft.Text(
                        "Meu Horário",
                        size=30,
                        weight="bold",
                        color="#155309"
                    ),

                    ft.Text(
                        "Visualize suas aulas durante a semana",
                        size=14,
                        color="#666666"
                    ),

                    ft.Container(height=10),

                    cabecalho,

                    *linhas
                ],
                horizontal_alignment="CENTER",
                spacing=10,
                scroll=ft.ScrollMode.AUTO
            )
        ]