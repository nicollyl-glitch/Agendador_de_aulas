# Agendador_de_aulas
Gerencia aulas (disciplina, professor, sala, dia da semana e horário)


class Aulas:
    def __init__(self):
        pass

    @staticmethod 
    def cadastrar(hora_inicio:str, hora_fim:str, nome_professor:str, identificacao:str, materia:str, login) -> bool:#se o login ou senha não fosse obrigatorios, então poderia ser (login:str = none)
        conexao, cursor= Conexao().conectar()

        if conexao == None:
            print("Erro ao tentar conectar!")
            return False
        #campos da tabela
        try:
            cursor.execute(""" insert into tb_aulas(hora_inicio, hora_fim, nome_professor, identificacao, materia, login) 
                                values(%s, %s,%s,%s,%s,%s)

                    """,[hora_inicio, hora_fim, nome_professor, identificacao, materia, login])# valores que apreceram após o preenchimento do campo
            conexao.commit()
            conexao.close()
            return         
        except Exception as e:
            print(f"Erro ao inserir: {e}")
            
            return False







            


            def cadastrar_aula(self):

        resultado = Aulas().cadastrar(
            self.campo_hora_inicio.value,
            self.campo_hora_fim.value,
            self.campo_nome_professor.value,
            self.campo_identificacao.value,
            self.campo_materia.value,
            self.login
        )

        if resultado:
            self.campo_hora_inicio.value = ""
            self.campo_hora_fim.value = ""
            self.campo_nome_professor.value = ""
            self.campo_identificacao.value = ""
            self.campo_materia.value = ""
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


@staticmethod
    def verificar(login: str) -> dict:
        conexao, cursor = Conexao().conectar()
        if conexao == None:
            print("Erro ao tentar conectar")
            return None
        try:
            cursor.execute("""
                SELECT login
                FROM tb_aulas
                WHERE login = %s
            """, [login])

            resultado = cursor.fetchone()
            conexao.close()

            return resultado
        except Exception as e:
            print(f"erro ao verificar: {e}")
            return False
