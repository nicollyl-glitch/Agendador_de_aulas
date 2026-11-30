DROP DATABASE IF EXISTS agendador_aulas;
CREATE DATABASE agendador_aulas;
USE agendador_aulas;

CREATE TABLE tb_disciplina (
    id_disciplina INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    materia VARCHAR(50)
);

CREATE TABLE tb_professor (
    id_professor INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(50) NOT NULL
);

CREATE TABLE tb_salas (
    id_sala INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    identificacao VARCHAR(50)
);

CREATE TABLE tb_usuario (
    id_usuario INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    senha VARCHAR(50),
    login VARCHAR(10)
);

CREATE TABLE tb_aulas (
    id_aulas INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    dia_semana VARCHAR(50),
    hora_inicio TIME,
    hora_fim TIME,
    id_usuario INT NOT NULL,
    id_professor INT NOT NULL,
    id_sala INT NOT NULL,
    id_disciplina INT NOT NULL,

    FOREIGN KEY (id_usuario) REFERENCES tb_usuario (id_usuario),
    FOREIGN KEY (id_professor) REFERENCES tb_professor (id_professor),
    FOREIGN KEY (id_sala) REFERENCES tb_salas (id_sala),
    FOREIGN KEY (id_disciplina) REFERENCES tb_disciplina (id_disciplina)
);



