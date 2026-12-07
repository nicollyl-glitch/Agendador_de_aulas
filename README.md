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














class HorarioView(ft.View):

    def __init__(self, pagina: ft.Page):
        super().__init__()
        self.vertical_alignment= "Center"
        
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
            font_family= "Elephant"
        )

        # Buscar as aulas cadastradas do usuário logado
        aulas = Aulas.listar_aulas(self.login) or []

        # Guardar os horários únicos e colocar em ordem
        horarios = []
        for aula in aulas:
            horario = str(aula["hora_inicio"])[:5] #-> quero que pegue a 5 primeiras caracteres
            if horario not in horarios:
                horarios.append(horario) # parte criada para quando o usuario digitar o horario que ele quer começar a aula dele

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
                    content=ft.Text(horario, weight=ft.FontWeight.BOLD, color="#126b00"), #negrito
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
                        conteudo.append(
                            ft.Text(
                                str(aula["materia"]),
                                weight=ft.FontWeight.BOLD,
                                color="#126b00",
                                text_align=ft.TextAlign.CENTER,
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
                            # horizontal_alignment=ft.CrossAxisAlignment.CENTER,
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
        if len(aulas) == 0: #*aprendi (len serve para contar os itens)
            mensagem = "Nenhuma aula cadastrada ainda."
        else:
            mensagem = f"Total de {len(aulas)} aula(s) cadastrada(s)." #essa mensagem serve para indicar ao usuario quantas aulas estão cadastradas

        tabela = ft.Column(
            controls=linhas,
            spacing=4,
            scroll=ft.ScrollMode.AUTO,
            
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
                expand=True,
            )
        ]






        def cadastrar(hora_inicio: str, hora_fim: str,
                  nome_professor: str, identificacao: str,
                  materia: str, dia_semana,login: str) -> bool:

        conexao, cursor = Conexao.conectar()

        if conexao is None:
            print("Erro ao tentar conectar!")
            return False

        try:
            cursor.execute("""
                INSERT INTO tb_aulas
                (hora_inicio, hora_fim, nome_professor,
                 identificacao, materia, dia_semana,login)
                VALUES (%s, %s, %s, %s, %s, %s,%s)
            """, (
                hora_inicio,
                hora_fim,
                nome_professor,
                identificacao,
                materia,
                dia_semana,
                login
            ))



            conexao.commit()
            conexao.close()
            return   True      
        except Exception as e:
            print(f"Erro ao inserir: {e}")
            
            return False


