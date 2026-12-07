from src.database.conexao import Conexao


from src.database.conexao import Conexao

class Aulas:

    @staticmethod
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
    
    @staticmethod 
    def verificar(hora_inicio:str,dia_semana:str) -> dict:
        conexao, cursor = Conexao().conectar()
        if conexao == None:
                    print("Erro ao tentar conectar")
                    return None
        try:
            cursor.execute(""" select hora_inicio, dia_semana from tb_aulas 
                                where hora_inicio = %s
                                and dia_semana = %s
                    """, [hora_inicio, dia_semana])
            
            resultado = cursor.fetchone()
            conexao.close()
            
            return resultado
        except Exception as e:
             print(f"erro ao verificar: {e}")
             return False


    @staticmethod
    def listar_aulas(login):

        conexao, cursor = Conexao().conectar()

        if conexao is None:
            print("Erro ao conectar!")
            return []

        try:
            cursor.execute("""
                SELECT id_aulas, dia_semana, hora_inicio, hora_fim,
                       materia, nome_professor, identificacao
                FROM tb_aulas
                WHERE login = %s
                ORDER BY hora_inicio
            """, (login,))

            resultado = cursor.fetchall()
            return resultado

        except Exception as e:
            print(f"Erro ao buscar aulas: {e}")
            return []

        finally:
            cursor.close()
            conexao.close()

    def excluir(id_aulas:int) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("erro ao tentar conectar")
            return False
        try:
            cursor.execute(""" delete from tb_aulas where id_aulas = %s;""",
                            [id_aulas])

            conexao.commit()
            conexao.close()
            return True

        except Exception as e:
            print(f"erro ao excluir:{e}")
            return False



    
