from src.database.conexao import Conexao

class Aulas:
    def __init__(self):
        pass

    @staticmethod 
    def cadastrar(hora_inicio:str, hora_fim:str, nome_professor:str, identificacao, materia, id_usuario) -> bool:#se o login ou senha não fosse obrigatorios, então poderia ser (login:str = none)
        conexao, cursor= Conexao().conectar()

        if conexao == None:
            print("Erro ao tentar conectar!")
            return False
        #campos da tabela
        try:
            cursor.execute(""" insert into tb_aulas(hora_inicio, hora_fim, nome_professor, identificacao, materia, id_usuario) 
                                values(%s, %s,%s,%s,%s,%s)

                    """,[hora_inicio, hora_fim, nome_professor, identificacao, materia, id_usuario])# valores que apreceram após o preenchimento do campo
            conexao.commit()
            conexao.close()
            return True
        except Exception as e:
            print(f"Erro ao inserir: {e}")
            return False



    @staticmethod
    def verificar(id_usuario: int) -> dict:
        conexao, cursor = Conexao().conectar()
        if conexao == None:
            print("Erro ao tentar conectar")
            return None
        try:
            cursor.execute("""
                SELECT id_usuario
                FROM tb_aulas
                WHERE id_usuario = %s
            """, (id_usuario,))

            resultado = cursor.fetchone()
            conexao.close()

            return resultado
        except Exception as e:
            print(f"erro ao verificar: {e}")
            return False
