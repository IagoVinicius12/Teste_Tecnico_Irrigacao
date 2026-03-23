# 🏥 Danielle API - Sistema de Gerenciamento de Pessoas e Serviços

## 📌 Objetivo do Projeto

**Danielle** é uma API REST completa desenvolvida com Django REST Framework para gerenciamento integrado de pessoas, serviços profissionais, serviços domésticos e registros de check-in/check-out. O sistema foi projetado para atender a necessidades de:

- **Gerenciamento de Pessoas**: Cadastro, atualização e consulta de dados pessoais e de contato
- **Serviços Profissionais**: Registro e rastreamento de serviços especializados prestados
- **Serviços Domésticos**: Agendamento e controle de atividades domésticas
- **Check-in/Check-out**: Sistema de registro de entrada e saída, com suporte a companion (acompanhante)
- **Autenticação Segura**: Token-based authentication com PBKDF2 para proteção de dados

O projeto é ideal para:
- Plataformas de cuidado a idosos ou pacientes
- Serviços de home care
- Gestão de acompanhantes e profissionais
- Rastreamento de atendimentos domiciliares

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

## 🌱 Carregar Dados de Exemplo (Seeds)

O projeto inclui 400 registros de exemplo para testar a API com dados reais.

### Com Docker

```bash
# Após iniciar os containers
docker-compose exec danielle_api python danielle/manage.py load_seeds
```

### Sem Docker

```bash
cd danielle
python manage.py load_seeds
```

### Resultado Esperado

```
🌱 Iniciando carregamento de seeds...
📥 Carregando people.json...
✅ people.json carregado com sucesso!
📥 Carregando professional-services.json...
✅ professional-services.json carregado com sucesso!
📥 Carregando home-services.json...
✅ home-services.json carregado com sucesso!
📥 Carregando checkins.json...
✅ checkins.json carregado com sucesso!

📊 Resumo do banco de dados:
==================================================
👥 Pessoas: 100
⏱️  Check-ins: 100
🤝 Acompanhantes (Check-ins): 0
🏠 Serviços Domésticos: 100
💼 Serviços Profissionais: 100
==================================================

🎉 Seeds carregados com sucesso!
```

### Dados Carregados

| Entidade | Quantidade | Arquivo |
|----------|-----------|---------|
| Pessoas | 100 | `people.json` |
| Check-ins | 100 | `checkins.json` |
| Serviços Domésticos | 100 | `home-services.json` |
| Serviços Profissionais | 100 | `professional-services.json` |
| **Total** | **400** | - |

Os dados estão localizados em `danielle/people/fixtures/` e podem ser carregados novamente a qualquer momento.

## 📚 API Documentation

### Swagger UI (Recomendado)
Acesse `http://localhost:8000/api/docs/` para visualizar toda a API documentada de forma **interativa** com testes integrados.

### OpenAPI Schema
O schema OpenAPI está disponível em `http://localhost:8000/api/schema/`

## 📊 Dashboard de Monitoramento

### Visão Geral
O sistema inclui um **Dashboard MVT (Models, Views, Templates)** interativo que fornece visão em tempo real dos indicadores principais do sistema de cuidados.

**Acesso:** `http://localhost:8000/dashboard/`

### Características
- ✅ **Sem autenticação obrigatória** - rápido acesso aos dados
- ✅ **11 Indicadores em tempo real** - atualização automática
- ✅ **Design responsivo** - funciona em desktop, tablet e mobile
- ✅ **Tabelas de dados** - lista de acompanhantes e histórico de check-ins recentes
- ✅ **Performance otimizada** - consultas diretas ao banco de dados

### Indicadores Disponíveis

| # | Indicador | Descrição |
|---|-----------|-----------|
| 1️⃣  | **Total de Pessoas** | Quantidade total de pessoas cadastradas no sistema |
| 2️⃣  | **Check-ins Hoje** | Registros de entrada no dia atual |
| 3️⃣  | **Total de Check-ins** | Todos os registros de entrada históricos |
| 4️⃣  | **Serviços Domésticos** | Total de serviços domésticos registrados |
| 5️⃣  | **Serviços Profissionais** | Total de serviços profissionais realizados |
| 6️⃣  | **Acompanhantes Ativos** | Quantidade de acompanhantes cadastrados |
| 📋  | **Top 5 Pessoas** | Pessoas com maior número de check-ins |
| 📅  | **Check-ins Recentes** | Últimos 10 registros de entrada |
| 👥  | **Acompanhantes** | Lista completa de acompanhantes cadastrados |

### Exemplo de Acesso

```bash
# Abrir dashboard no navegador
curl http://localhost:8000/dashboard/

# Ou acessar via navegador
# http://localhost:8000/dashboard/
```

### Apresentação Visual

O dashboard é organizado em:
- **Cards de Indicadores**: 6 métricas principais organizadas em grid responsivo
- **Tabela de Top Pessoas**: Ranking das pessoas com mais check-ins
- **Tabela de Check-ins Recentes**: Últimos 10 registros de entrada/saída
- **Tabela de Acompanhantes**: Lista completa com dados de cada acompanhante

### Exemplo de Resposta (HTML)

```html
<!DOCTYPE html>
<html>
  <head>
    <title>Dashboard - Danielle</title>
    <style>
      /* Grid responsivo com cards de indicadores */
      .indicator-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 8px;
        text-align: center;
      }
      
      .indicator-card h3 { margin: 0; font-size: 14px; }
      .indicator-card .number { font-size: 32px; font-weight: bold; }
    </style>
  </head>
  <body>
    <div class="dashboard">
      <h1>Dashboard - Monitoramento em Tempo Real</h1>
      
      <!-- Cards de Indicadores -->
      <div class="indicators-grid">
        <div class="indicator-card">
          <h3>👥 Total de Pessoas</h3>
          <div class="number">147</div>
        </div>
        <div class="indicator-card">
          <h3>⏱️ Check-ins Hoje</h3>
          <div class="number">12</div>
        </div>
        <!-- ... mais cards ... -->
      </div>
      
      <!-- Tabelas de Dados -->
      <table>
        <thead>
          <tr>
            <th>Nome</th>
            <th>Telefone</th>
            <!-- ... colunas ... -->
          </tr>
        </thead>
        <tbody>
          <!-- ... dados ... -->
        </tbody>
      </table>
    </div>
  </body>
</html>
```

## 🔐 Autenticação e Autorização

### Como Funciona
Todos os endpoints (exceto Login e Criação de Usuário) requerem **Token Authentication**. O token deve ser incluído no header da requisição.

### Obter Token

**POST** `/login/`

```bash
# Request
curl -X POST http://localhost:8000/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "seu_usuario",
    "password": "sua_senha"
  }'

# Response
{
  "token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b",
  "id": 1
}
```

### Usar o Token em Requisições

Inclua o token no header de autorização:
```bash
Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b
```

**Exemplo com curl:**
```bash
curl -X GET http://localhost:8000/api/v1/people/ \
  -H "Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"
```

## 📋 Endpoints Detalhados

### 🔑 Autenticação (sem autenticação obrigatória)

| Método | Rota | Descrição | Autenticação |
|--------|------|-----------|--------------|
| **POST** | `/login/` | Obter token de autenticação | ❌ Não |
| **POST** | `/users/` | Criar novo usuário/conta | ❌ Não |
| **GET** | `/users/<id>/` | Obter dados do usuário | ❌ Não |

**Exemplos:**

```bash
# 1. Criar novo usuário
POST /users/
{
  "username": "joao_silva",
  "password": "senha_segura_123",
  "email": "joao@example.com"
}
Response: 201 Created
{
  "id": 1,
  "username": "joao_silva",
  "email": "joao@example.com"
}

# 2. Fazer login
POST /login/
{
  "username": "joao_silva",
  "password": "senha_segura_123"
}
Response: 200 OK
{
  "token": "abc123def456...",
  "id": 1
}

# 3. Obter dados do usuário (sem auth)
GET /users/1/
Response: 200 OK
{
  "id": 1,
  "username": "joao_silva",
  "email": "joao@example.com"
}
```

---

### 👥 Pessoas (requer autenticação)

Gerencia dados de indivíduos cadastrados no sistema: nome, telefone, CPF, endereço e outros dados pessoais.

| Método | Rota | Descrição |
|--------|------|-----------|
| **GET** | `/api/v1/people/` | Listar todas as pessoas (paginado) |
| **POST** | `/api/v1/people/` | Criar nova pessoa |
| **GET** | `/api/v1/people/<id>/` | Obter detalhes de uma pessoa |
| **PUT** | `/api/v1/people/<id>/` | Atualizar todos os dados de uma pessoa |
| **PATCH** | `/api/v1/people/<id>/` | Atualizar parcialmente uma pessoa |
| **DELETE** | `/api/v1/people/<id>/` | Deletar uma pessoa |

**Exemplo de Pessoa:**
```json
{
  "id": 1,
  "name": "Maria Silva",
  "phone": "11987654321",
  "cpf": "12345678901",
  "birthdate": "1950-05-15",
  "address": "Rua A, 123",
  "city": "São Paulo",
  "state": "SP"
}
```

**Exemplos de Requisições:**

```bash
# Listar pessoas (com paginação)
curl -X GET "http://localhost:8000/api/v1/people/?limit=10&offset=0" \
  -H "Authorization: Token YOUR_TOKEN_HERE"

# Criar pessoa (POST com curl)
curl -X POST http://localhost:8000/api/v1/people/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "name": "João Santos",
    "phone": "11999888777",
    "cpf": "98765432101",
    "birthdate": "1985-06-15",
    "address": "Avenida Paulista, 1000",
    "city": "São Paulo",
    "state": "SP"
  }'

Response: 201 Created
{
  "id": 1,
  "name": "João Santos",
  "phone": "11999888777",
  "cpf": "98765432101",
  "birthdate": "1985-06-15",
  "address": "Avenida Paulista, 1000",
  "city": "São Paulo",
  "state": "SP"
}

# Obter pessoa específica
curl -X GET http://localhost:8000/api/v1/people/1/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"

# Atualizar pessoa (todos os campos)
curl -X PUT http://localhost:8000/api/v1/people/1/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "name": "João Santos Silva",
    "phone": "11999888777",
    "cpf": "98765432101"
  }'

# Atualizar parcialmente (apenas alguns campos)
curl -X PATCH http://localhost:8000/api/v1/people/1/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "phone": "11888888888"
  }'

# Deletar pessoa
curl -X DELETE http://localhost:8000/api/v1/people/1/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"

# Buscar pessoa por nome
curl -X GET "http://localhost:8000/api/v1/people/?search=João" \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

---

### ⏱️ Check-ins e Check-outs (requer autenticação)

Registra entrada e saída de pessoas, com informações de data/hora. Sistema de check-in permite rastrear quando uma pessoa chega e sai.

| Método | Rota | Descrição |
|--------|------|-----------|
| **GET** | `/api/v1/checkins/` | Listar todos os check-ins |
| **POST** | `/api/v1/checkins/` | Registrar novo check-in (entrada) |
| **GET** | `/api/v1/checkins/<id>/` | Obter detalhes de um check-in |
| **PUT** | `/api/v1/checkins/<id>/` | Atualizar check-in |
| **PATCH** | `/api/v1/checkins/<id>/` | Atualizar parcialmente (ex: marcar saída) |
| **DELETE** | `/api/v1/checkins/<id>/` | Deletar check-in |

**Exemplo de Check-in:**
```json
{
  "id": 1,
  "person": 1,
  "person_name": "Maria Silva",
  "created_at": "2026-03-22T10:30:00Z",
  "active": true
}
```

**Exemplos:**

```bash
# Criar check-in (registrar entrada) com curl
curl -X POST http://localhost:8000/api/v1/checkins/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "person": 1
  }'

Response: 201 Created
{
  "id": 1,
  "person": 1,
  "person_name": "Maria Silva",
  "created_at": "2026-03-22T10:30:00Z",
  "active": true
}

# Listar check-ins ativos
curl -X GET "http://localhost:8000/api/v1/checkins/?active=true" \
  -H "Authorization: Token YOUR_TOKEN_HERE"

Response: 200 OK
{
  "count": 3,
  "results": [...]
}

# Registrar saída (marcar check-in como inativo/completo)
curl -X PATCH http://localhost:8000/api/v1/checkins/1/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "active": false
  }'

# Filtrar por pessoa
curl -X GET "http://localhost:8000/api/v1/checkins/?person=1" \
  -H "Authorization: Token YOUR_TOKEN_HERE"

# Listar com paginação
curl -X GET "http://localhost:8000/api/v1/checkins/?limit=20&offset=0" \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

---

### 🤝 Patient Companion Check-ins (requer autenticação)

Registra entrada/saída de **acompanhantes de pacientes** (companion = acompanhante). Ideal para controlar quem acompanha o paciente.

| Método | Rota | Descrição |
|--------|------|-----------|
| **GET** | `/api/v1/patient-companion-checkins/` | Listar todos os companion check-ins |
| **POST** | `/api/v1/patient-companion-checkins/` | Registrar companion check-in |
| **GET** | `/api/v1/patient-companion-checkins/<id>/` | Obter detalhes |
| **PUT** | `/api/v1/patient-companion-checkins/<id>/` | Atualizar |
| **PATCH** | `/api/v1/patient-companion-checkins/<id>/` | Atualizar parcialmente |
| **DELETE** | `/api/v1/patient-companion-checkins/<id>/` | Deletar |

**Exemplo:**
```json
{
  "id": 1,
  "patient": 1,
  "patient_name": "Maria Silva",
  "companion": 2,
  "companion_name": "João Santos",
  "created_at": "2026-03-22T10:30:00Z",
  "active": true
}
```

**Exemplos:**

```bash
# Registrar entrada do acompanhante com paciente (POST com curl)
curl -X POST http://localhost:8000/api/v1/patient-companion-checkins/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "patient": 1,
    "companion": 2
  }'

Response: 201 Created
{
  "id": 1,
  "patient": 1,
  "patient_name": "Maria Silva",
  "companion": 2,
  "companion_name": "João Santos",
  "created_at": "2026-03-22T10:30:00Z",
  "active": true
}

# Listar acompanhantes ativos
curl -X GET "http://localhost:8000/api/v1/patient-companion-checkins/?active=true" \
  -H "Authorization: Token YOUR_TOKEN_HERE"

Response: 200 OK
{
  "count": 5,
  "results": [...]
}

# Registrar saída do acompanhante
curl -X PATCH http://localhost:8000/api/v1/patient-companion-checkins/1/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "active": false
  }'

# Listar acompanhantes de um paciente específico
curl -X GET "http://localhost:8000/api/v1/patient-companion-checkins/?patient=1" \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

---

### 🏠 Serviços Domésticos (requer autenticação)

Registra e gerencia serviços domésticos: limpeza, lavanderia, cozinha, jardim, etc. Ideal para controlar atividades de cuidados domiciliares.

| Método | Rota | Descrição |
|--------|------|-----------|
| **GET** | `/api/v1/home-services/` | Listar todos os serviços domésticos |
| **POST** | `/api/v1/home-services/` | Criar novo serviço doméstico |
| **GET** | `/api/v1/home-services/<id>/` | Obter detalhes |
| **PUT** | `/api/v1/home-services/<id>/` | Atualizar serviço |
| **PATCH** | `/api/v1/home-services/<id>/` | Atualizar parcialmente |
| **DELETE** | `/api/v1/home-services/<id>/` | Deletar serviço |

**Exemplo de Serviço Doméstico:**
```json
{
  "id": 1,
  "person": 1,
  "person_name": "Maria Silva",
  "service_type": "limpeza",
  "description": "Limpeza geral da casa",
  "starting_date": "2026-03-22",
  "ending_date": "2026-04-22",
  "created_at": "2026-03-22T10:30:00Z"
}
```

**Exemplos:**

```bash
# Criar serviço doméstico com curl
curl -X POST http://localhost:8000/api/v1/home-services/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "person": 1,
    "service_type": "limpeza",
    "description": "Limpeza semanal da residência",
    "starting_date": "2026-03-22",
    "ending_date": "2026-04-22"
  }'

Response: 201 Created
{
  "id": 1,
  "person": 1,
  "person_name": "Maria Silva",
  "service_type": "limpeza",
  "description": "Limpeza semanal da residência",
  "starting_date": "2026-03-22",
  "ending_date": "2026-04-22",
  "created_at": "2026-03-22T10:30:00Z"
}

# Filtrar serviços por pessoa
curl -X GET "http://localhost:8000/api/v1/home-services/?person=1" \
  -H "Authorization: Token YOUR_TOKEN_HERE"

Response: 200 OK
{
  "count": 3,
  "results": [...]
}

# Filtrar por tipo de serviço
curl -X GET "http://localhost:8000/api/v1/home-services/?service_type=limpeza" \
  -H "Authorization: Token YOUR_TOKEN_HERE"

# Criar serviço de lavanderia
curl -X POST http://localhost:8000/api/v1/home-services/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "person": 1,
    "service_type": "lavanderia",
    "description": "Lavagem de roupas e cama"
  }'

# Atualizar serviço
curl -X PATCH http://localhost:8000/api/v1/home-services/1/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "description": "Limpeza completa - incluindo cozinha"
  }'
```

---

### 💼 Serviços Profissionais (requer autenticação)

Registra serviços especializados prestados por profissionais: médico, enfermeiro, fisioterapeuta, psicólogo, etc.

| Método | Rota | Descrição |
|--------|------|-----------|
| **GET** | `/api/v1/professional-services/` | Listar todos os serviços profissionais |
| **POST** | `/api/v1/professional-services/` | Criar novo serviço profissional |
| **GET** | `/api/v1/professional-services/<id>/` | Obter detalhes |
| **PUT** | `/api/v1/professional-services/<id>/` | Atualizar serviço |
| **PATCH** | `/api/v1/professional-services/<id>/` | Atualizar parcialmente |
| **DELETE** | `/api/v1/professional-services/<id>/` | Deletar serviço |

**Exemplo de Serviço Profissional:**
```json
{
  "id": 1,
  "professional": 2,
  "professional_name": "Dr. Carlos Silva",
  "title": "Médico",
  "person": 1,
  "person_name": "Maria Silva",
  "description": "Consulta de rotina e avaliação clínica",
  "starting_date": "2026-03-22",
  "ending_date": "2026-03-22",
  "created_at": "2026-03-22T10:30:00Z"
}
```

**Exemplos:**

```bash
# Criar serviço profissional com curl
curl -X POST http://localhost:8000/api/v1/professional-services/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "professional": 2,
    "title": "Médico",
    "person": 1,
    "description": "Consulta de acompanhamento e prescrição de medicamentos"
  }'

Response: 201 Created
{
  "id": 1,
  "professional": 2,
  "professional_name": "Dr. Carlos Silva",
  "title": "Médico",
  "person": 1,
  "person_name": "Maria Silva",
  "description": "Consulta de acompanhamento",
  "starting_date": "2026-03-22",
  "ending_date": "2026-03-22",
  "created_at": "2026-03-22T10:30:00Z"
}

# Criar serviço com fisioterapeuta
curl -X POST http://localhost:8000/api/v1/professional-services/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "professional": 3,
    "title": "Fisioterapeuta",
    "person": 1,
    "description": "Sessão de reabilitação - movimento de membros inferiores",
    "starting_date": "2026-03-22",
    "ending_date": "2026-04-22"
  }'

# Filtrar serviços por profissional
curl -X GET "http://localhost:8000/api/v1/professional-services/?professional=2" \
  -H "Authorization: Token YOUR_TOKEN_HERE"

Response: 200 OK
{
  "count": 5,
  "results": [...]
}

# Filtrar por tipo de profissional
curl -X GET "http://localhost:8000/api/v1/professional-services/?title=Enfermeiro" \
  -H "Authorization: Token YOUR_TOKEN_HERE"

# Listar serviços de uma pessoa específica
curl -X GET "http://localhost:8000/api/v1/professional-services/?person=1" \
  -H "Authorization: Token YOUR_TOKEN_HERE"

# Atualizar serviço
curl -X PATCH http://localhost:8000/api/v1/professional-services/1/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "description": "Consulta de emergência - controle de pressão arterial"
  }'
```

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

| Componente | Versão |
|-----------|--------|
| **Framework** | Django 5.0.3 |
| **REST API** | Django REST Framework 3.14.0 |
| **Documentação** | drf-spectacular 0.27.0 (OpenAPI 3.0) |
| **Banco de Dados** | MySQL 8.0 |
| **Containerização** | Docker & Docker Compose |
| **Autenticação** | Django Token Authentication + PBKDF2 |
| **Config** | python-dotenv |
| **Python** | 3.11 |

## 📊 Estrutura do Banco de Dados

**Principais Tabelas:**

| Tabela | Campo Chave | Descrição |
|--------|-------------|-----------|
| **users** | id | Usuários e cuidadores do sistema |
| **people** | id | Pessoas cadastradas (pacientes, acompanhantes, etc) |
| **checkins** | id | Registros de entrada das pessoas |
| **patientcompanioncheckins** | id | Registros de acompanhantes |
| **homeservices** | id | Serviços domésticos prestados |
| **professionalservices** | id | Serviços profissionais realizados |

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

## 📊 Fluxo de Uso Típico

Aqui está um exemplo de como usar o sistema na prática:

```
1️⃣  Criar Usuário
    POST /users/ 
    → Registra um novo usuário/cuidador no sistema

2️⃣  Fazer Login
    POST /login/ 
    → Obtém token de autenticação

3️⃣  Cadastrar Pessoas
    POST /api/v1/people/ 
    → Adiciona pacientes, acompanhantes e profissionais

4️⃣  Registrar Check-in
    POST /api/v1/checkins/ 
    → Registra quando a pessoa chega

5️⃣  Adicionar Serviços
    POST /api/v1/home-services/ ou /api/v1/professional-services/
    → Registra serviços prestados

6️⃣  Registrar Saída (Check-out)
    PATCH /api/v1/checkins/<id>/
    → Marca a saída da pessoa

7️⃣  Obter Relatórios
    GET /api/v1/checkins/ → Histórico de chegadas/saídas
    GET /api/v1/home-services/ → Serviços domésticos
    GET /api/v1/professional-services/ → Atendimentos profissionais
```

## � Recursos Especiais - Filtros e Busca

### Paginação

Todos os endpoints de listagem (GET) suportam paginação:

```bash
GET /api/v1/people/?limit=10&offset=0
# limit: quantidade de resultados por página
# offset: número de registros a pular
```

### Busca por Texto

Endpoints de pessoas suportam busca por nome:

```bash
GET /api/v1/people/?search=Maria
# Retorna todas as pessoas com nome contendo "Maria"
```

### Filtros Específicos

```bash
# Filtrar check-ins ativos
GET /api/v1/checkins/?active=true

# Filtrar check-ins de uma pessoa específica
GET /api/v1/checkins/?person=1

# Filtrar serviços domésticos por tipo
GET /api/v1/home-services/?service_type=limpeza

# Filtrar serviços profissionais por profissional
GET /api/v1/professional-services/?professional=2
```

### Ordenação

```bash
# Ordenar por data de criação (mais recentes primeiro)
GET /api/v1/checkins/?ordering=-created_at

# Ordenar por nome (crescente)
GET /api/v1/people/?ordering=name
```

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

## 📄 Licença

Este projeto é de uso educacional e técnico.

## 📧 Contato

Para dúvidas ou sugestões, entre em contato através do repositório.
