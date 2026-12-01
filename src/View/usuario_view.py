import flet as ft
from src.model.usuario_model import Usuario

class LoginUsuarioView(ft.View):
    def __init__(self,pagina: ft.Page):
        super().__init__() #so pq tem o ft.View

        self.pagina = pagina

        self.route = "/login"

        self.bgcolor = "#eeffe6"
        self.vertical_alignment = "CENTER"
        self.horizontal_alignment = "CENTER"

        imagem =ft.Image(
                                src="img/logo.png",  
                                width=500,
                                height=250,
                               )

        titulo = ft.Text(value="Login",
                         size=30,
                         font_family = "Agendador de aulas",
                         color = "#126b00")
        
        self.caixa_login = ft.TextField(label = "Login",
                                border_color = "#0f5f0f",
                                bgcolor= "#C6EEC6",
                                width=300,
                                border_radius =15,
                                ) 



        self.caixa_senha = ft.TextField(label = "Senha ",
                                border_color = "#155309",
                                bgcolor= "#B5F3A8",
                                width = 300,
                                password = True,
                                can_reveal_password = True,
                                border_radius =15,
                                ) 
        
        botao_entrar = ft.Button(content = "ENTRAR", 
                          bgcolor = "#197921",
                          color = "#f9fdf9",
                          width = 250,
                          on_click = self.entrar
                        )
        
        botao_cadastre_se = ft.Button(content = "CADASTRE-SE", 
                          bgcolor = "#085e08",
                          color = "#ffffff",
                          width = 250,
                          on_click = self.cadastrar_se
                        )
        
        self.controls = [
    ft.Container(
        content=ft.Column(
            controls=[ imagem ,titulo,
                self.caixa_login,
                self.caixa_senha,
                botao_entrar,
                botao_cadastre_se
            ],
            horizontal_alignment="CENTER",
            spacing=20
        ),
        bgcolor="#ffffff",
        padding=30,
        border_radius=20,
        shadow=ft.BoxShadow(
            spread_radius=2,
            blur_radius=15,
            color="#095A02",
            offset=ft.Offset(0, 5) #serve para definir um deslocamento de tempo (espera ou antecipação) entre duas atividades dependentes no planejamento.
        ),
        width=400
    )
]
        
    async def entrar(self):
        if self.caixa_login.value == "" or self.caixa_senha.value == "":
            self.page.show_dialog(ft.SnackBar(ft.Text("Todos os campos devem ser preenchidos!", color="#ffffff"), bgcolor="#090036"))
            self.page.update()
        
        else:
            login = self.caixa_login.value
            senha = self.caixa_senha.value

        resultado =Usuario().verificar(login, senha)
            
        if resultado:
                self.pagina.session.store.set("usuario_logado", resultado.get("login"))
                await self.verificando()               
        else:
                self.page.show_dialog(ft.SnackBar(ft.Text("Houve um problema no acesso!", color="#ffffff"), bgcolor="#090036"))
                self.page.update()



    async def verificando(self):
        await self.pagina.push_route("/principal")

    async def cadastrar_se(self):
        await self.pagina.push_route("/cadastro")


        
        