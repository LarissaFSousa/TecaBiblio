## TecaBiblio

## Ideia do projeto

O sistema permitirá cadastrar e consultar livros, autores e usuários, além de controlar empréstimos e devoluções.

## Funcionalidades planejadas

- Cadastro, consulta, atualização e remoção de livros.
- Cadastro e consulta de autores.
- Cadastro e consulta de usuários.
- Registro de empréstimos e devoluções.

## Objetivo

Desenvolver uma API para facilitar o gerenciamento de uma biblioteca, permitindo organizar seu acervo e controlar a movimentação dos livros.

## Tecnologias utilizadas

- Python 3.14
- FastAPI
- SQLAlchemy
- Alembic
- SQLite
- python-dotenv
- Poetry
- Pytest
- Ruff
- HTTPX

## Execução do projeto

- poetry install
- Copie `.env.example` para `.env` (ou configure `DATABASE_URL`)
- poetry run alembic upgrade head
- poetry run uvicorn app:app --reload

http://127.0.0.1:8000/docs

## Como executar os testes

poetry run pytest

## Banco de dados e migrações

O banco padrão é SQLite, salvo em `biblioteca.db`. A URL pode ser alterada
pela variável `DATABASE_URL` no arquivo `.env`; por exemplo:

```env
DATABASE_URL=sqlite:///./biblioteca.db
```

As tabelas são criadas e versionadas pelo Alembic, não automaticamente pela
API. Para aplicar as migrações pendentes, execute
`poetry run alembic upgrade head`. Para criar uma nova migração após alterar
os modelos, use
`poetry run alembic revision --autogenerate -m "descricao da alteracao"`.
Se o banco já contiver a tabela `livros` criada por uma versão anterior da
API, confira se ela corresponde ao modelo atual e registre a revisão inicial
sem recriar a tabela com `poetry run alembic stamp 20261207_1800`.

## Dupla

- Íris Marianne da Silva Rocha e Larissa Feitosa Sousa
