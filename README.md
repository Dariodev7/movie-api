# MovieHub API

API RESTful para gerenciamento de filmes com FastAPI, PostgreSQL e Docker.

## Funcionalidades

- Autenticacao JWT
- CRUD completo de filmes
- PostgreSQL com SQLAlchemy
- Docker Compose

## Como usar

1. docker-compose up --build
2. Acesse: http://localhost:8000/docs

## Endpoints

- POST /api/v1/auth/register - Registrar usuario
- POST /api/v1/auth/login - Fazer login
- GET /api/v1/movies/ - Listar filmes
- POST /api/v1/movies/ - Criar filme
- PUT /api/v1/movies/{id} - Atualizar filme
- DELETE /api/v1/movies/{id} - Deletar filme
