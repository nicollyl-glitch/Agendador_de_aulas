DROP DATABASE IF EXISTS agendador_aulas;
CREATE DATABASE agendador_aulas;
USE agendador_aulas;

CREATE TABLE tb_usuario (
    id_usuario INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    senha VARCHAR(50),
    login VARCHAR(50)
);

CREATE TABLE tb_aulas (
    id_aulas INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    hora_inicio TIME,
    hora_fim TIME,
    nome_professor VARCHAR(50) NOT NULL,
    identificacao VARCHAR(50) NOT NULL,
    materia VARCHAR(50) NOT NULL,
    id_usuario INT NOT NULL,

    FOREIGN KEY (id_usuario) REFERENCES tb_usuario (id_usuario)
);




