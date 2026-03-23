# 🏥 Danielle API - Sistema de Gerenciamento de Pessoas e Serviços

## 📌 Objetivo do Projeto

**Danielle** é uma API REST completa desenvolvida com Django REST Framework para gerenciamento integrado de pessoas, serviços profissionais, serviços domésticos e registros de check-in/check-out. Ideal para plataformas de home care, cuidado a idosos e rastreamento de atendimentos domiciliares.

---

## 🚀 Quick Start com Docker

### Pré-requisitos
- Docker e Docker Compose instalados

### Executar

```bash
# Clone o repositório
git clone <seu-repo>
cd user-management-django-custom-admin

# Crie um arquivo .env
cp .env.example .env

# Inicie os containers
docker-compose up

# API: http://localhost:8000
# Swagger: http://localhost:8000/api/docs/
```

---

## 🔧 Configuração Local (sem Docker)

```bash
# Crie um ambiente virtual
python -m venv venv

# Ative o ambiente virtual
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

# Instale as dependências
pip install -r requirements.txt

# Crie um arquivo .env
cp .env.example .env

# Execute as migrações
cd danielle
python manage.py migrate

# Crie um superusuário (opcional)
python manage.py createsuperuser

# Inicie o servidor
python manage.py runserver
```

---

## 🌱 Carregar Dados de Exemplo (Seeds)

O projeto inclui 400 registros de exemplo para testar. Depois de configurar, carregue os dados:

### Com Docker

```bash
# Carregar seeds
docker-compose exec danielle_api python danielle/manage.py load_seeds

# Resultado esperado:
# 👥 Pessoas: 100
# ⏱️  Check-ins: 100
# 🏠 Serviços Domésticos: 100
# 💼 Serviços Profissionais: 100
```

### Sem Docker

```bash
cd danielle
python manage.py load_seeds
```

### Dados Carregados

| Entidade | Quantidade |
|----------|-----------|
| Pessoas | 100 |
| Check-ins | 100 |
| Serviços Domésticos | 100 |
| Serviços Profissionais | 100 |
| **Total** | **400** |

Agora você pode testar a API com dados reais!

---

## 📚 Documentação Interativa

**Swagger UI** (Recomendado): http://localhost:8000/api/docs/
**OpenAPI Schema**: http://localhost:8000/api/schema/

---

## 🔐 Autenticação

### 1. Criar Usuário
```bash
POST /users/
{
  "username": "joao",
  "password": "senha123",
  "email": "joao@example.com"
}
```

### 2. Fazer Login
```bash
POST /login/
{
  "username": "joao",
  "password": "senha123"
}
Response:
{
  "token": "abc123...",
  "id": 1
}
```

### 3. Usar o Token
```bash
Authorization: Token abc123...
```

---

## 📋 Endpoints Principais

### 🔑 Autenticação (sem autenticação obrigatória)
| Método | Rota | Descrição |
|--------|------|-----------|
| **POST** | `/login/` | Obter token |
| **POST** | `/users/` | Criar usuário |
| **GET** | `/users/<id>/` | Obter dados do usuário |

### 👥 Pessoas (requer autenticação)
| Método | Rota | Descrição |
|--------|------|-----------|
| **GET** | `/api/v1/people/` | Listar pessoas |
| **POST** | `/api/v1/people/` | Criar pessoa |
| **GET** | `/api/v1/people/<id>/` | Obter pessoa |
| **PUT** | `/api/v1/people/<id>/` | Atualizar pessoa |
| **PATCH** | `/api/v1/people/<id>/` | Atualizar parcialmente |
| **DELETE** | `/api/v1/people/<id>/` | Deletar pessoa |

**Exemplo:**
```bash
# Criar pessoa
POST /api/v1/people/
{
  "name": "Maria Silva",
  "phone": "11987654321",
  "cpf": "12345678901"
}

# Listar
GET /api/v1/people/?search=Maria
```

### ⏱️ Check-ins/Check-outs (requer autenticação)
| Método | Rota | Descrição |
|--------|------|-----------|
| **GET** | `/api/v1/checkins/` | Listar check-ins |
| **POST** | `/api/v1/checkins/` | Registrar entrada |
| **GET** | `/api/v1/checkins/<id>/` | Obter check-in |
| **PATCH** | `/api/v1/checkins/<id>/` | Marcar saída |
| **DELETE** | `/api/v1/checkins/<id>/` | Deletar check-in |

**Exemplo:**
```bash
# Registrar entrada
POST /api/v1/checkins/
{
  "person": 1
}

# Registrar saída
PATCH /api/v1/checkins/1/
{
  "active": false
}

# Filtrar ativos
GET /api/v1/checkins/?active=true
```

### 🤝 Patient Companion Check-ins (requer autenticação)
| Método | Rota | Descrição |
|--------|------|-----------|
| **GET** | `/api/v1/patient-companion-checkins/` | Listar |
| **POST** | `/api/v1/patient-companion-checkins/` | Criar |
| **PATCH** | `/api/v1/patient-companion-checkins/<id>/` | Marcar saída |

**Exemplo:**
```bash
# Registrar acompanhante
POST /api/v1/patient-companion-checkins/
{
  "patient": 1,
  "companion": 2
}
```

### 🏠 Serviços Domésticos (requer autenticação)
| Método | Rota | Descrição |
|--------|------|-----------|
| **GET** | `/api/v1/home-services/` | Listar |
| **POST** | `/api/v1/home-services/` | Criar |
| **GET** | `/api/v1/home-services/<id>/` | Obter |
| **PUT** | `/api/v1/home-services/<id>/` | Atualizar |
| **DELETE** | `/api/v1/home-services/<id>/` | Deletar |

**Exemplo:**
```bash
POST /api/v1/home-services/
{
  "person": 1,
  "service_type": "limpeza",
  "description": "Limpeza semanal"
}
```

### 💼 Serviços Profissionais (requer autenticação)
| Método | Rota | Descrição |
|--------|------|-----------|
| **GET** | `/api/v1/professional-services/` | Listar |
| **POST** | `/api/v1/professional-services/` | Criar |
| **GET** | `/api/v1/professional-services/<id>/` | Obter |
| **PUT** | `/api/v1/professional-services/<id>/` | Atualizar |
| **DELETE** | `/api/v1/professional-services/<id>/` | Deletar |

**Exemplo:**
```bash
POST /api/v1/professional-services/
{
  "professional": 2,
  "title": "Médico",
  "person": 1,
  "description": "Consulta de acompanhamento"
}
```

---

## 📊 Fluxo de Uso Típico

```
1. Criar Usuário → POST /users/
2. Fazer Login → POST /login/ (obtém token)
3. Cadastrar Pessoas → POST /api/v1/people/
4. Registrar Check-in → POST /api/v1/checkins/
5. Adicionar Serviços → POST /api/v1/home-services/
6. Registrar Saída → PATCH /api/v1/checkins/<id>/
7. Obter Relatórios → GET /api/v1/checkins/?active=false
```

---

## 🔍 Recursos - Filtros e Paginação

### Paginação
```bash
GET /api/v1/people/?limit=10&offset=0
```

### Busca
```bash
GET /api/v1/people/?search=Maria
```

### Filtros
```bash
GET /api/v1/checkins/?active=true
GET /api/v1/professional-services/?professional=2
```

### Ordenação
```bash
GET /api/v1/checkins/?ordering=-created_at
```

---

## ⚙️ Variáveis de Ambiente (.env)

```bash
# Django
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1,0.0.0.0

# Database (MySQL)
DB_ENGINE=django.db.backends.mysql
DB_HOST=localhost
DB_PORT=3306
DB_NAME=danielle_db
DB_USER=danielle_user
DB_PASSWORD=danielle_password
```

---

## 🐳 Comandos Docker Úteis

```bash
docker-compose up              # Iniciar containers
docker-compose up -d           # Background
docker-compose down            # Parar
docker-compose logs -f web     # Ver logs
docker-compose ps              # Status dos containers
docker-compose exec web python danielle/manage.py migrate  # Migrations
```

---

## 🧪 Testes e Cobertura

### Com Docker (Recomendado)

```bash
# Iniciar containers
docker-compose up -d

# Esperar 15 segundos para banco de dados ficar pronto
sleep 15

# Rodar todos os testes
docker exec danielle_api python -m pytest danielle/people/tests/ -v

# Rodar testes com coverage report
docker exec danielle_api python -m pytest danielle/people/tests/ --cov=danielle/people --cov-report=term-missing -v
```

**Resultado esperado:**
```
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.0.2
django: version: 5.0.3, settings: danielle.test_settings
collected 5 items

danielle/people/tests/test_checkin_checkout.py::PersonViewTests::test_create_simple_checkin PASSED [ 20%]
danielle/people/tests/test_person_views.py::PersonViewTests::test_create_person_just_with_name PASSED [ 40%]
danielle/people/tests/test_person_views.py::PersonViewTests::test_create_person_with_name_and_cpf PASSED [ 60%]
danielle/people/tests/test_person_views.py::PersonViewTests::test_list_people PASSED [ 80%]
danielle/people/tests/test_person_views.py::PersonViewTests::test_list_people_with_12_in_page PASSED [100%]

============================== 5 passed in 0.83s ===============================
Coverage: 82% (569 statements, 102 missed lines)
```

### Coverage Report Detalhado

```bash
# Gerar relatório HTML (melhor visualização)
docker exec danielle_api python -m pytest danielle/people/tests/ --cov=danielle/people --cov-report=html

# Copiar para host (opcional)
docker cp danielle_api:/app/htmlcov ./coverage-report
```

### Sem Docker (Setup Local)

```bash
# Criar ambiente virtual
python -m venv venv
source venv/bin/activate  # macOS/Linux
# ou: venv\Scripts\activate  # Windows

# Instalar dependências
pip install -r requirements.txt

# Executar testes
cd danielle
pytest people/tests/ -v

# Testes com coverage
pytest people/tests/ --cov=people --cov-report=term-missing -v
```

### Testes Específicos

```bash
# Apenas testes de Person
docker exec danielle_api python -m pytest danielle/people/tests/test_person_views.py -v

# Apenas testes de Check-in
docker exec danielle_api python -m pytest danielle/people/tests/test_checkin_checkout.py -v

# Um teste específico
docker exec danielle_api python -m pytest danielle/people/tests/test_person_views.py::PersonViewTests::test_create_person_just_with_name -v
```

### Cobertura por Arquivo

**100% Cobertura:**
- ✅ admin.py
- ✅ serializers (person, home_services, professional_services)
- ✅ views (checkin, home_services, person, professional_service)
- ✅ urls.py

**>85% Cobertura:**
- ✅ models (base: 92%, checkin: 94%, checkout: 91%, person: 92%)
- ✅ views/user.py: 89%

**Parcial (<85%):**
- ⚠️ views/token.py: 60% (validações de erro não cobertas)
- ⚠️ serializers/user.py: 40% (métodos auxiliares não testados)

---

## 📦 Carregar Dados (Seeds)

```bash
python manage.py loaddata people/fixtures/people.json
python manage.py loaddata people/fixtures/checkins.json
python manage.py loaddata people/fixtures/home-services.json
python manage.py loaddata people/fixtures/professional-services.json
```

---

## 🛠️ Stack Tecnológico

| Componente | Versão |
|-----------|--------|
| **Django** | 5.0.3 |
| **Django REST Framework** | 3.14.0 |
| **drf-spectacular** | 0.27.0 |
| **MySQL** | 8.0 |
| **Docker** | Latest |
| **Python** | 3.11 |

---

## 🔒 Segurança

- ✅ Token-based Authentication
- ✅ PBKDF2 password hashing
- ✅ CORS configurável
- ✅ Variáveis de ambiente sensíveis
- ✅ Permissões por endpoint

---

## 🐛 Troubleshooting

### Erro de conexão com banco
```bash
docker-compose ps  # Verificar se danielle_db está healthy
docker-compose logs db
```

### Erro 401 Unauthorized
- Incluir `Authorization: Token <seu_token>` no header
- Refazer login se expirou

### Migrations não aplicadas
```bash
docker-compose exec web python danielle/manage.py migrate
```

---

## 📄 Licença

Projeto de uso educacional e técnico.