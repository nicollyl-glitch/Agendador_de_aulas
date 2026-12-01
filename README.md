# Agendador_de_aulas
Gerencia aulas (disciplina, professor, sala, dia da semana e horário)


class Aulas:
    def __init__(self):
        pass

    @staticmethod 
    def cadastrar(hora_inicio:str, hora_fim:str, nome_professor:str, identificacao:str, materia:str, login) -> bool:#se o login ou senha não fosse obrigatorios, então poderia ser (login:str = none)
        conexao, cursor= Conexao().conectar()

        if conexao == None:
            print("Erro ao tentar conectar!")
            return False
        #campos da tabela
        try:
            cursor.execute(""" insert into tb_aulas(hora_inicio, hora_fim, nome_professor, identificacao, materia, login) 
                                values(%s, %s,%s,%s,%s,%s)

                    """,[hora_inicio, hora_fim, nome_professor, identificacao, materia, login])# valores que apreceram após o preenchimento do campo
            conexao.commit()
            conexao.close()
            return         
        except Exception as e:
            print(f"Erro ao inserir: {e}")
            
            return False







            


            def cadastrar_aula(self):

        resultado = Aulas().cadastrar(
            self.campo_hora_inicio.value,
            self.campo_hora_fim.value,
            self.campo_nome_professor.value,
            self.campo_identificacao.value,
            self.campo_materia.value,
            self.login
        )

        if resultado:
            self.campo_hora_inicio.value = ""
            self.campo_hora_fim.value = ""
            self.campo_nome_professor.value = ""
            self.campo_identificacao.value = ""
            self.campo_materia.value = ""
