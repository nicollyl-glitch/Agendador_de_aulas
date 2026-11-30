from src.database.conexao import Conexao

class Usuario:
    def __init__(self):
        pass

    @staticmethod 
    def cadastrar(login:str,senha:str) -> bool:#se o login ou senha não fosse obrigatorios, então poderia ser (login:str = none)
        conexao, cursor= Conexao().conectar()

        if conexao == None:
            print("Erro ao tentar conectar!")
            return False
        #campos da tabela
        try:
            cursor.execute(""" insert into tb_usuario(login, senha) 
                                values(%s, %s)

                    """,[senha, login])# valores que apreceram após o preenchimento do campo
            conexao.commit()
            conexao.close()
            return True
        except Exception as e:
            print(f"Erro ao inserir: {e}")
            return False



    @staticmethod 
    def verificar(login:str,senha:str) -> dict:
        conexao, cursor = Conexao().conectar()
        if conexao == None:
                    print("Erro ao tentar conectar")
                    return None
        try:
            cursor.execute(""" select login, senha from tb_usuarios 
                                where login = %s
                                and senha = %s
                    """, [login, senha])
            
            resultado = cursor.fetchone()
            conexao.close()
            
            return resultado
        except Exception as e:
             print(f"erro ao verificar: {e}")
             return False