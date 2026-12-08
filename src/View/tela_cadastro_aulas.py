import flet as ft

from src.model.aulas_model import Aulas
from src.View.principal import PrincipalView



class CadastroAulasView(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.bgcolor = "#ecffe6"
        self.vertical_alignment= "Center"
        self.horizontal_alignment = "Center"
        self.pagina = pagina
        self.route = "/cadastroaulas"
        self.login = pagina.session.store.get("usuario_logado")



        titulo = ft.Text(value = "Cadastre sua aula",
                         size = 20,
                         color = "#126b00",
                         font_family= "Elephant",
                         )



        self.campo_hora_inicio = ft.TextField(label = "Horario do inicio",
                                              bgcolor = "#C6EEC6",
                                              border_radius = 15,
                                              border_color = "#04641c",
                                               width=500
                         )

        self.campo_hora_fim = ft.TextField(label = "Horario do fim",
                                            bgcolor = "#C6EEC6",
                                            border_radius = 15,
                                            border_color = "#04641c",
                                            width=500 )

        

        self.campo_nome_professor = ft.TextField(label = "Nome do professor",
                                                            bgcolor = "#C6EEC6",
                                                            border_radius = 15,
                                                            border_color = "#04641c",width=500 )
        self.campo_identificacao = ft.TextField(label = "Sala",
                                                            bgcolor = "#C6EEC6",
                                                            border_radius = 15,
                                                            border_color = "#04641c",width=500 )
        self.campo_materia= ft.TextField(label = "Materia",
                                                            bgcolor = "#C6EEC6",
                                                            border_radius = 15,
                                                            border_color = "#04641c",width=500 )

        self.campo_dia_semana = ft.Dropdown(
                                label="Dia da semana",
                                options=[
                                    ft.dropdown.Option("Segunda-feira"),
                                    ft.dropdown.Option("Terça-feira"),
                                    ft.dropdown.Option("Quarta-feira"),
                                    ft.dropdown.Option("Quinta-feira"),
                                    ft.dropdown.Option("Sexta-feira"),
                                ],
                                width=500
                            )
                                    

        
        button_salvar = ft.Button(content = "Salvar", 
                          bgcolor = "#1e6b0f",
                          color = "#ffffff",
                          width = 350,
                          height = 50,
                          on_click = self.cadastrar_aula)



        self.controls = [titulo, self.campo_hora_inicio, self.campo_hora_fim, self.campo_nome_professor, self.campo_identificacao, self.campo_materia, self.campo_dia_semana,button_salvar]


    
    def cadastrar_aula(self):

        ja_existe = Aulas.verificar(
            self.campo_hora_inicio.value,
            self.campo_dia_semana.value,
        )

        if ja_existe:
            self.pagina.show_dialog(
                ft.SnackBar(
                    content="Você já cadastrou uma aula nesse mesmo dia e horário!",
                    bgcolor="#0a8006",
                )
            )
        else:

            resultado = Aulas().cadastrar(
                self.campo_hora_inicio.value,
                self.campo_hora_fim.value,
                self.campo_nome_professor.value,
                self.campo_identificacao.value,
                self.campo_materia.value,
                self.campo_dia_semana.value,
                self.login
            )

            if resultado:
                self.campo_hora_inicio.value = ""
                self.campo_hora_fim.value = ""
                self.campo_nome_professor.value = ""
                self.campo_identificacao.value = ""
                self.campo_materia.value = ""
                self.campo_dia_semana.value = None



                self.pagina.update()

                self.pagina.show_dialog(
                    ft.SnackBar(
                        content="Cadastro efetuado com sucesso",
                        bgcolor="#1e7a2c"
                    )
                )

            else:
                self.pagina.show_dialog(
                    ft.SnackBar(
                        content="Erro ao cadastrar",
                        bgcolor="#1d630b"
                    )
                )



        