import mysql.connector

class Conexao:
    def __init__(self):
        pass

    @staticmethod #para indicar que não precisar criar um objeto e que não pode ter self no conectar
    def conectar():
        try:
            #Criar a conexão com o banco de dados Mysql
            conexao = mysql.connector.connect(host="localhost",
                                            port= 3306,
                                            user = "root",
                                            password = "root",
                                            database= "agendador_aulas"
                                            )
            
            cursor = conexao.cursor(dictionary = True)

            return conexao, cursor
        except Exception as erro:
            print(f"erro:{erro}")
            return None, None


