
import flet as ft
from src.model.aulas_model import Aulas


class HorarioView(ft.View):

    def __init__(self, pagina, login):

        super().__init__(
            route="/horario",
            scroll=ft.ScrollMode.AUTO
        )

        self.pagina = pagina
        self.login = login

        dias = [
            "Segunda",
            "Terça",
            "Quarta",
            "Quinta",
            "Sexta"
        ]

        # Buscar os horários cadastrados pelo usuário
        aulas = Aulas.listar_horarios(self.login)

        # Converter horários para o formato HH:MM
        def formatar_hora(valor):

            if hasattr(valor, "total_seconds"):
                segundos = int(valor.total_seconds())
                horas = segundos // 3600
                minutos = (segundos % 3600) // 60
                return f"{horas:02d}:{minutos:02d}"

            return str(valor)[:5]

        # Descobrir os intervalos cadastrados
        horarios = sorted(set(
            (
                formatar_hora(aula["hora_inicio"]),
                formatar_hora(aula["hora_fim"])
            )
            for aula in aulas
        ))

        # Criar cabeçalho
        colunas = [
            ft.DataColumn(
                ft.Text("Horário", weight=ft.FontWeight.BOLD)
            )
        ]

        for dia in dias:
            colunas.append(
                ft.DataColumn(
                    ft.Text(dia, weight=ft.FontWeight.BOLD)
                )
            )

        # Criar linhas da tabela
        linhas = []

        for inicio, fim in horarios:

            celulas = [
                ft.DataCell(
                    ft.Text(f"{inicio} - {fim}")
                )
            ]

            for dia in dias:

                materias = []

                for aula in aulas:

                    hora_inicio = formatar_hora(
                        aula["hora_inicio"]
                    )

                    hora_fim = formatar_hora(
                        aula["hora_fim"]
                    )

                    if (
                        aula["dia_semana"] == dia
                        and hora_inicio == inicio
                        and hora_fim == fim
                    ):

                        materias.append(
                            f'{aula["materia"]}\n'
                            f'{aula["nome_professor"]}'
                        )

                texto = "\n\n".join(materias) if materias else "Livre"

                celulas.append(
                    ft.DataCell(
                        ft.Text(texto, size=12)
                    )
                )

            linhas.append(
                ft.DataRow(cells=celulas)
            )

        # Montar tabela
        tabela = ft.DataTable(
            columns=colunas,
            rows=linhas,
            border=ft.border.all(1, "#CCCCCC"),
            vertical_lines=ft.border.BorderSide(
                1, "#CCCCCC"
            ),
            horizontal_lines=ft.border.BorderSide(
                1, "#CCCCCC"
            ),
            column_spacing=25,
        )

        self.controls = [
            ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Text(
                            "Meu Horário Semanal",
                            size=28,
                            weight=ft.FontWeight.BOLD
                        ),

                        ft.Text(
                            "Visualize suas aulas cadastradas.",
                            size=14,
                            color="#888888"
                        ),

                        ft.Row(
                            controls=[tabela],
                            scroll=ft.ScrollMode.AUTO
                        )
                    ],
                    spacing=20
                ),
                padding=20
            )
        ]
