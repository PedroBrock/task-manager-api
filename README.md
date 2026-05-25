# ⚙️ Task Manager API

API REST para gerenciamento de tarefas com autenticação JWT, construída com **FastAPI**, **PostgreSQL** e **Docker**.

---

## 📖 Descrição

Cada usuário se cadastra, faz login e gerencia suas próprias tarefas com controle de prioridade e status. A API conta com autenticação via JWT, migrations com Alembic, testes automatizados com pytest e ambiente containerizado com Docker.

---

## 🚀 Tecnologias

- **FastAPI** — framework web moderno e de alta performance
- **PostgreSQL** — banco de dados relacional
- **SQLAlchemy** — ORM para mapeamento objeto-relacional
- **Alembic** — controle de migrations do banco de dados
- **JWT (python-jose)** — autenticação stateless via tokens
- **Passlib + bcrypt** — hash seguro de senhas
- **Docker + Docker Compose** — containerização do ambiente
- **pytest + httpx** — testes automatizados

---

## 📋 Funcionalidades

- Cadastro e autenticação de usuários
- Login com retorno de token JWT
- CRUD completo de tarefas (criar, listar, buscar, editar, deletar)
- Filtros por **status** (`pending`, `in_progress`, `done`) e **prioridade** (`low`, `medium`, `high`)
- Cada usuário acessa apenas suas próprias tarefas
- Documentação interativa automática via Swagger

---

## 🗂️ Estrutura do projeto

```
task-manager-api/
├── app/
│   ├── core/
│   │   ├── config.py       # Configurações via variáveis de ambiente
│   │   └── security.py     # JWT e hash de senhas
│   ├── models/
│   │   ├── user.py         # Model do usuário
│   │   └── task.py         # Model da tarefa
│   ├── schemas/
│   │   ├── user.py         # Schemas de entrada/saída do usuário
│   │   ├── task.py         # Schemas de entrada/saída da tarefa
│   │   └── token.py        # Schema do token JWT
│   ├── routers/
│   │   ├── auth.py         # Endpoints de registro e login
│   │   ├── users.py        # Endpoint do usuário autenticado
│   │   └── tasks.py        # Endpoints CRUD de tarefas
│   ├── services/
│   │   ├── auth.py         # Dependência de autenticação
│   │   └── tasks.py        # Regras de negócio das tarefas
│   ├── tests/
│   │   ├── test_auth.py    # Testes de autenticação
│   │   └── test_tasks.py   # Testes das tarefas
│   ├── database.py         # Configuração do banco e sessão
│   └── main.py             # Instância do FastAPI e routers
├── alembic/                # Migrations do banco de dados
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── .env.example
```

---

## 🔌 Endpoints

### Autenticação
| Método | Rota | Descrição |
|---|---|---|
| `POST` | `/auth/register` | Cadastrar novo usuário |
| `POST` | `/auth/login` | Login e geração do token JWT |

### Usuários
| Método | Rota | Descrição |
|---|---|---|
| `GET` | `/users/me` | Dados do usuário autenticado |

### Tarefas
| Método | Rota | Descrição |
|---|---|---|
| `POST` | `/tasks/` | Criar tarefa |
| `GET` | `/tasks/` | Listar tarefas (com filtros opcionais) |
| `GET` | `/tasks/{id}` | Buscar tarefa por ID |
| `PATCH` | `/tasks/{id}` | Atualizar tarefa |
| `DELETE` | `/tasks/{id}` | Deletar tarefa |

---

## 🛠️ Como executar

### Pré-requisitos
- [Docker](https://www.docker.com/) e [Docker Compose](https://docs.docker.com/compose/)

### 1. Clone o repositório

```bash
git clone https://github.com/PedroBrock/task-manager-api.git
cd task-manager-api
```

### 2. Configure as variáveis de ambiente

```bash
cp .env.example .env
```

Edite o `.env` e defina um `SECRET_KEY` seguro:

```bash
# Gere uma chave segura com o comando abaixo
python -c "import secrets; print(secrets.token_hex(32))"
```

### 3. Suba os containers

```bash
docker-compose up --build
```

### 4. Execute as migrations

Em outro terminal:

```bash
docker-compose exec api alembic revision --autogenerate -m "init"
docker-compose exec api alembic upgrade head
```

### 5. Acesse a documentação

Abra no navegador: **[http://localhost:8000/docs](http://localhost:8000/docs)**

---

## 🧪 Testes

```bash
docker-compose exec api pytest app/tests/ -v
```

---

## 🔐 Variáveis de ambiente

| Variável | Descrição | Exemplo |
|---|---|---|
| `DATABASE_URL` | URL de conexão com o PostgreSQL | `postgresql://postgres:postgres@db:5432/taskmanager` |
| `SECRET_KEY` | Chave secreta para assinar os tokens JWT | `sua_chave_secreta` |
| `ALGORITHM` | Algoritmo do JWT | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Tempo de expiração do token (minutos) | `30` |

---

## 📚 Referências

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Alembic Documentation](https://alembic.sqlalchemy.org/)
- [Docker Documentation](https://docs.docker.com/)
