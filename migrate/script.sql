DROP DATABASE IF EXISTS agendador_aulas;
CREATE DATABASE agendador_aulas;
USE agendador_aulas;

CREATE TABLE tb_usuario (
    id_usuario INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    senha VARCHAR(50) NOT NULL,
    login VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE tb_aulas (
    id_aulas INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    hora_inicio TIME,
    hora_fim TIME,
    nome_professor VARCHAR(50) NOT NULL,
    identificacao VARCHAR(50) NOT NULL,
    materia VARCHAR(50) NOT NULL,
    login VARCHAR(50) NOT NULL,
    dia_semana VARCHAR (50) NOT NULL

    FOREIGN KEY (login) REFERENCES tb_usuario (login)
);



