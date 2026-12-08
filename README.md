# Agendador_de_aulas
Gerencia aulas (disciplina, professor, sala, dia da semana e horário)


# 📅 Projeto 19: Agendador de Aulas

**Área:** Educação e Informação  
**Stack sugerida:** Python, Tkinter / CustomTkinter, SQLite

---

## 📋 Sobre o Projeto

Sistema desktop desenvolvido para organizar e visualizar grades horárias escolares ou acadêmicas. Além do gerenciamento completo de registros, a aplicação transforma os dados armazenados em uma grade semanal visual e intuitiva, facilitando a identificação de horários livres, salas ocupadas e distribuição de disciplinas.

---

## ✨ Funcionalidades

### Core CRUD (Gerenciamento de Aulas)
- **Cadastrar Aula:** Inserção de novos horários informando disciplina, professor, sala, dia da semana e hora de início.
- **Listar e Consultar:** Visualização de todas as aulas cadastradas com suporte a filtros por dia, professor ou sala..
- **Excluir Aula:** Remoção de registros do banco de dados com confirmação de segurança.

### 🌟 Desafio Extra: Vista de Horário Visual
- **Grade Semanal Dinâmica:** Construída utilizando um `Frame` estruturado com gerenciador de layout `.grid()` (5 colunas representando de Segunda a Sexta-feira × 5 linhas representando os blocos de horário).
- **População Automática:** Consulta direta ao banco de dados para preencher automaticamente as células (`Labels`) correspondentes com os detalhes da disciplina, professor e sala, simulando um quadro de horários real.

---

## 🗄️ Estrutura do Banco de Dados

Tabela principal `aulas`:

| Campo | Tipo | Descrição |
| :--- | :--- | :--- |
| `id` | `INTEGER PRIMARY KEY` | Identificador único da aula |
| `disciplina` | `TEXT` | Nome da matéria ou curso |
| `professor` | `TEXT` | Nome do docente responsável |
| `sala` | `TEXT` | Local ou número da sala de aula |
| `dia_semana` | `TEXT` | Dia da semana (Segunda a Sexta) |
| `hora_inicio` | `TEXT` | Horário de início do bloco (ex: `08:00`) |

---

## 🚀 Como Executar

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/seu-usuario/agendador-de-aulas.git](https://github.com/nicollyl-glitch/Agendador_de_aulas.git)
   cd agendador-de-aulas