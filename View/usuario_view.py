import flet as ft
from src.model.usuario_model import Usuario

class LoginUsuarioView(ft.View):
    def __init__(self,pagina: ft.Page):
        super().__init__() #so pq tem o ft.View

        self.pagina = pagina

        self.route = "/login"

        self.bgcolor = "#f7e6ff"
        self.vertical_alignment = "CENTER"
        self.horizontal_alignment = "CENTER"

        imagem =ft.Image(
                                src="img/logo2.png",  
                                width=500,
                                height=250,
                               )

        titulo = ft.Text(value="Login",
                         size=30,
                         font_family = "Elephant",
                         color = "#49006b")


        self.controls = [imagem, titulo,
                         
                        ]
        