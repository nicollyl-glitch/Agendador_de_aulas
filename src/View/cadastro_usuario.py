import flet as ft 
from src.model.usuario_model import Usuario


class CadastroUsuarioView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()

        self.bgcolor= "#eeffe6"
        self.vertical_alignment= "Center"
        self.horizontal_alignment = "Center"

        self.pagina = pagina

        self.route = "/cadastro"


        imagem =ft.Image(
                        src="img/logo.png",  
                        width=500,
                        height=250,
                       )

       
        titulo = ft.Text(value ="Cadastro de Usuário",
                         size = 20,
                         color = "#06662b",
                         font_family= "Elephant")


        titulo2 = ft.Text(value= "Bem-vindo!",
                          size= 20,
                          color = "#006b05")




        self.campo_login = ft.TextField(label= "Digite o login",
                                   bgcolor= "#C6EEC6",
                                   border_radius =15,
                                   border_color = "#04641c"

                                   )

     

        self.campo_senha = ft.TextField(label= "Digite a senha",
                                   bgcolor= "#C6EEC6",
                                   border_radius =15,
                                   border_color="#04641c", 
                                   password = True,
                                   can_reveal_password = True,
                                   )

        


        button_cadastrar = ft.Button(content= "Cadastrar",
                                     bgcolor= "#04641c",
                                      color = "#ffffff",
                                     width=250,
                                     on_click = self.cadastrar
        
                                    )

       

        button_voltar = ft.Button(content= "Voltar ao login",
                                  bgcolor="#04641c",
                                   color = "#ffffff",
                                  on_click = self.voltar_login,

                                 )
        self.controls = [
            ft.Container(
                content=ft.Column(
                    controls=[ imagem ,titulo, titulo2,
                        self.campo_login,
                        self.campo_senha,
                        button_cadastrar,
                        button_voltar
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
                    color="#073A16",
                    offset=ft.Offset(0, 5) #serve para definir um deslocamento de tempo (espera ou antecipação) entre duas atividades dependentes no planejamento.
                ),
                width=400,
            
            )
        ]
                
    def cadastrar(self):
        if self.campo_login.value == "" or self.campo_senha.value == "":
            self.page.show_dialog(ft.SnackBar(ft.Text("Todos os campos devem ser preenchidos!", color= "#126426"), bgcolor="#cefad0"))
            self.page.update()
        else:
            usuario = self.campo_login.value
            senha = self.campo_senha.value

            if Usuario().cadastrar(usuario, senha):
                self.page.show_dialog(ft.SnackBar(ft.Text("Seus dados foram registrados com sucesso!", color= "#116319"), bgcolor="#B8F5C0"))
                self.page.update()

            else:
                self.page.show_dialog(ft.SnackBar(ft.Text("Houve um problema ao registrar seus dados!", color= "#e2bef3"), bgcolor="#7400aa"))
                self.page.update()

    async def voltar_login(self):
            await self.pagina.push_route("/login")
