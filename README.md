# Danielle API - Gerenciamento de Pessoas e Serviços

API REST desenvolvida com Django REST Framework para gerenciamento de pessoas, serviços profissionais, serviços domésticos e check-ins.

## 🚀 Quick Start com Docker

### Pré-requisitos
- Docker e Docker Compose instalados

### Executar com Docker Compose

```bash
# Clone o repositório
git clone <seu-repo>
cd user-management-django-custom-admin

# Crie um arquivo .env (copie de .env.example e atualize os valores)
cp .env.example .env

# Inicie os containers
docker-compose up

# A API estará disponível em http://localhost:8000
# Swagger estará em http://localhost:8000/api/docs/
```

## 🔧 Configuração Local (sem Docker)

### Pré-requisitos
- Python 3.11+
- MySQL 8.0+
- pip

### Instalação

```bash
# Crie um ambiente virtual
python -m venv venv

# Ative o ambiente virtual
# No Windows:
venv\Scripts\activate
# No macOS/Linux:
source venv/bin/activate

# Instale as dependências
pip install -r requirements.txt

# Crie um arquivo .env com suas configurações
cp .env.example .env
# Edite .env com suas credenciais de banco de dados

# Execute as migrações
cd danielle
python manage.py migrate

# Crie um superusuário (opcional)
python manage.py createsuperuser

# Inicie o servidor
python manage.py runserver
```

## 📚 API Documentation

### Swagger UI
Acesse `http://localhost:8000/api/docs/` para visualizar toda a API documentada de forma interativa.

### ReDoc
Acesse `http://localhost:8000/api/redoc/` para uma documentação em formato ReDoc.

### OpenAPI Schema
O schema OpenAPI está disponível em `http://localhost:8000/api/schema/`

## 🔐 Autenticação

### Obter Token

**POST** `/login/`

```json
{
  "username": "seu_usuario",
  "password": "sua_senha"
}
```

Resposta:
```json
{
  "token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b",
  "id": 1
}
```

### Usar o Token

Inclua o token no header de autorização:
```
Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b
```

## 📋 Endpoints

### Autenticação
- `POST /login/` - Obter token de autenticação
- `POST /users/` - Criar novo usuário
- `GET /users/<id>/` - Obter detalhes do usuário

### Pessoas
- `GET /api/v1/people/` - Listar pessoas
- `POST /api/v1/people/` - Criar pessoa
- `GET /api/v1/people/<id>/` - Obter pessoa
- `PUT /api/v1/people/<id>/` - Atualizar pessoa
- `DELETE /api/v1/people/<id>/` - Deletar pessoa

### Check-ins/Check-outs
- `GET /api/v1/checkins/` - Listar check-ins
- `POST /api/v1/checkins/` - Criar check-in
- `GET /api/v1/checkins/<id>/` - Obter check-in
- `PUT /api/v1/checkins/<id>/` - Atualizar check-in
- `DELETE /api/v1/checkins/<id>/` - Deletar check-in

### Patient Companion Check-ins
- `GET /api/v1/patient-companion-checkins/` - Listar
- `POST /api/v1/patient-companion-checkins/` - Criar

### Serviços Domésticos
- `GET /api/v1/home-services/` - Listar
- `POST /api/v1/home-services/` - Criar
- `GET /api/v1/home-services/<id>/` - Obter
- `PUT /api/v1/home-services/<id>/` - Atualizar
- `DELETE /api/v1/home-services/<id>/` - Deletar

### Serviços Profissionais
- `GET /api/v1/professional-services/` - Listar
- `POST /api/v1/professional-services/` - Criar
- `GET /api/v1/professional-services/<id>/` - Obter
- `PUT /api/v1/professional-services/<id>/` - Atualizar
- `DELETE /api/v1/professional-services/<id>/` - Deletar

## ⚙️ Variáveis de Ambiente

### Arquivo .env

```bash
# Django
SECRET_KEY=your-secret-key-here
DEBUG=True  # False em produção
ALLOWED_HOSTS=localhost,127.0.0.1,0.0.0.0

# Database (MySQL)
DB_ENGINE=django.db.backends.mysql
DB_HOST=localhost
DB_PORT=3306
DB_NAME=danielle_db
DB_USER=danielle_user
DB_PASSWORD=danielle_password

# CORS
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8000

# API Documentation
API_TITLE=Danielle API
API_DESCRIPTION=API para gerenciamento de pessoas e serviços
API_VERSION=1.0.0
```

## 🐳 Comandos Docker Úteis

```bash
# Iniciar containers
docker-compose up

# Iniciar em background
docker-compose up -d

# Parar containers
docker-compose down

# Ver logs
docker-compose logs -f web

# Acessar o container da web
docker-compose exec web bash

# Executar comando no container
docker-compose exec web python danielle/manage.py migrate

# Remover volumes (cuidado - apaga dados)
docker-compose down -v
```

## 🔒 Segurança

- **Autenticação**: Token-based com Django REST Framework
- **Permissões**: Todos os endpoints autenticados (exceto login e criação de usuário)
- **Senha**: Armazenada com PBKDF2 (algoritmo padrão do Django)
- **CORS**: Configurável via variáveis de ambiente

## 🛠️ Stack Tecnológico

- **Framework**: Django 5.0.3
- **REST API**: Django REST Framework 3.14.0
- **Documentação**: drf-spectacular 0.27.0 (Swagger/OpenAPI)
- **Banco de Dados**: MySQL 8.0
- **Containerização**: Docker & Docker Compose
- **Autenticação**: Django REST Token Authentication
- **Ferramentas**: Python-dotenv para variáveis de ambiente

## 📝 Exemplos de Uso

### Criar um novo usuário

```bash
curl -X POST http://localhost:8000/users/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "joao",
    "password": "senha123",
    "email": "joao@example.com"
  }'
```

### Fazer login

```bash
curl -X POST http://localhost:8000/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "joao",
    "password": "senha123"
  }'
```

### Listar pessoas (com autenticação)

```bash
curl -X GET http://localhost:8000/api/v1/people/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

## 🐛 Troubleshooting

### Erro de conexão com banco de dados
- Verifique se o MySQL está rodando
- Verifique as credenciais em .env
- Se usando Docker, certifique-se que o container `danielle_db` está saudável: `docker-compose ps`

### Erro 401 Unauthorized
- Certifique-se de incluir o token no header `Authorization: Token YOUR_TOKEN`
- Reobtenha um novo token via `/login/`

### Migrations não aplicadas
```bash
# Local
cd danielle
python manage.py migrate

# Docker
docker-compose exec web python danielle/manage.py migrate
```

## 📄 Licença

Este projeto é de uso educacional e técnico.

## 📧 Contato

Para dúvidas ou sugestões, entre em contato através do repositório.
