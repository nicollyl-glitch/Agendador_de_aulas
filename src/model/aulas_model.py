from src.database.conexao import Conexao


from src.database.conexao import Conexao

class Aulas:

    @staticmethod
    def cadastrar(hora_inicio: str, hora_fim: str,
                  nome_professor: str, identificacao: str,
                  materia: str, login: str) -> bool:

        conexao, cursor = Conexao.conectar()

        if conexao is None:
            print("Erro ao tentar conectar!")
            return False

        try:
            cursor.execute("""
                INSERT INTO tb_aulas
                (hora_inicio, hora_fim, nome_professor,
                 identificacao, materia, login)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (
                hora_inicio,
                hora_fim,
                nome_professor,
                identificacao,
                materia,
                login
            ))

            conexao.commit()
            conexao.close()
            return   True      
        except Exception as e:
            print(f"Erro ao inserir: {e}")
            
            return False



    @staticmethod
    def verificar(login: str) -> dict:
        conexao, cursor = Conexao().conectar()
        if conexao == None:
            print("Erro ao tentar conectar")
            return None
        try:
            cursor.execute("""
                SELECT login
                FROM tb_aulas
                WHERE login = %s
            """, [login])

            resultado = cursor.fetchone()
            conexao.close()

            return resultado
        except Exception as e:
            print(f"erro ao verificar: {e}")
            return False



    
