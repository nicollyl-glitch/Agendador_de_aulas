from src.database.conexao import Conexao

class Sala:
    def __init__(self):
        pass

    @staticmethod
    def cadastrar(identificacao:str)-> bool:#se o login ou senha não fosse obrigatorios, então poderia ser (login:str = none)
            conexao, cursor= Conexao().conectar()
    
            if conexao == None:
                print("Erro ao tentar conectar!")
                return False
            #campos da tabela
            try:
                cursor.execute(""" insert into tb_salas(identificacao)
                                    values(%s)
    
                        """,[identificacao])# valores que apreceram após o preenchimento do campo
                conexao.commit()
                conexao.close()
                return True
            except Exception as e:
                print(f"Erro ao inserir: {e}")
                return False