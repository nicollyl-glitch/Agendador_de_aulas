import flet as ft


class PrincipalView(ft.View):
    def __init__(self, pagina : ft.Page):
        super().__init__()

        self.pagina = pagina 
        self.route = "/principal"
        
        self.login = pagina.session.store.get("usuario_logado") or {}
    
        
       

        self.bgcolor= "#ecffe6"
        self.vertical_alignment= "Center"
        self.horizontal_alignment = "Center"

        imagem =ft.Image(src="img/logo.png",  
                        width=500,
                        height=250,
                                       )
        
        
        titulo = ft.Text(value= f"Bem-vindo(a)!{self.login} ao seu agendador de aulas",
                        size=30,
                         font_family= "Elephant",
                          color = "#126b00")


        self.controls = [imagem, titulo]
