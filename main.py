import flet as ft

from src.View.principal import PrincipalView
from src.View.usuario_view import LoginUsuarioView
from src.View.cadastro_usuario import CadastroUsuarioView
from src.View.tela_cadastro_aulas import CadastroAulasView
from src.View.telas_dias_semana import HorarioView

def main(pagina:ft.Page):
    
   
  
    def navegacao(componente):
                item_clicado = componente.control.selected_index
                if item_clicado == 0:
                    pagina.navigate("/cadastroaulas") # Quando estiver carregando muito é porque ele esta procuramdo para qual página ele deve ir
    
                elif item_clicado == 1:
                    pagina.navigate("/horario")

                elif item_clicado == 2:
                    pagina.navigate("/login")
    
                
    
                
    
              
    
    barra_navegacao = (ft.NavigationBar(destinations = [ft.NavigationBarDestination(icon = ft.Icons.CIRCLE, label="Cadastro aulas", bgcolor ="#d270ff"),
                                                            ft.NavigationBarDestination(icon = ft.Icons.ADD, label="Aulas dia da semana", bgcolor ="#d270ff"),
                                                            ft.NavigationBarDestination(icon = ft.Icons.EXIT_TO_APP, label="Sair",bgcolor ="#d270ff", ),],on_change =navegacao))


    def roteamento(e = None):
        pagina.views.clear()


        if pagina.route == "/cadastro":
            tela_cadastro_usuario = CadastroUsuarioView(pagina)
            pagina.views.append(tela_cadastro_usuario)

        elif pagina.route == "/login":
            tela_login_usuario = LoginUsuarioView(pagina)
            pagina.views.append(tela_login_usuario)


        elif pagina.route == "/principal":
                tela_principal =  PrincipalView(pagina)
                tela_principal.navigation_bar= barra_navegacao
                pagina.views.append(tela_principal)

        elif pagina.route == "/cadastroaulas":
              tela_cadastro_aula =  CadastroAulasView(pagina)
              tela_cadastro_aula.navigation_bar = barra_navegacao
              pagina.views.append(tela_cadastro_aula)



        
        elif pagina.route == "/horario":

            login = pagina.client_storage.get("login") #armazenar dados locais

            tela_horario = HorarioView(pagina, login)
            tela_horario.navigation_bar = barra_navegacao

            pagina.views.append(tela_horario)


        


        
 

        
    pagina.update()

        

    pagina.on_route_change = roteamento
    roteamento()
    pagina.navigate("/login")

    

ft.run(main)

