# Danielle API
> API REST para gerenciamento de pessoas, serviços e check-ins em casas de apoio a pacientes com câncer.

---

## Stack

| Componente | Versão |
|---|---|
| Python | 3.11 |
| Django | 5.0.3 |
| Django REST Framework | 3.14.0 |
| drf-spectacular | 0.27.0 |
| MySQL | 8.0 |
| Docker | Latest |

---

## Execução com Docker

```bash
git clone https://github.com/IagoVinicius12/Teste_Tecnico_Irrigacao
cd Teste_Tecnico_Irrigação
cp .env.example .env
docker-compose up --build -d
```

| Serviço | URL |
|---|---|
| API | http://localhost:8000 |
| Swagger | http://localhost:8000/api/docs/ |
| Dashboard | http://localhost:8000/dashboard/ |

---

## Execução Local (sem Docker)

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
cd danielle
python manage.py migrate
python manage.py runserver
```

---

## Variáveis de Ambiente (.env)

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1,0.0.0.0
DB_ENGINE=django.db.backends.mysql
DB_HOST=localhost
DB_PORT=3306
DB_NAME=danielle_db
DB_USER=danielle_user
DB_PASSWORD=danielle_password
```

---

## Seeds (Dados de Exemplo)

```bash
# Com Docker (opção 1 - precisa estar na pasta do docker-compose.yml)
docker-compose exec danielle_api python danielle/manage.py load_seeds

# Com Docker (opção 2 - funciona de qualquer lugar)
docker exec danielle_api python danielle/manage.py load_seeds

# Sem Docker (cd danielle primeiro)
python manage.py loaddata people/fixtures/people.json
python manage.py loaddata people/fixtures/checkins.json
python manage.py loaddata people/fixtures/home-services.json
python manage.py loaddata people/fixtures/professional-services.json
```

400 registros no total: 100 pessoas, 100 check-ins, 100 serviços domésticos, 100 serviços profissionais.

---

## Autenticação

```bash
# 1. Criar usuário
POST /users/  { "username": "joao", "password": "senha123", "email": "joao@email.com" }

# 2. Login
POST /login/  { "username": "joao", "password": "senha123" }
# Retorna: { "token": "abc123...", "id": 1 }

# 3. Usar o token em todas as requisições autenticadas
Authorization: Token abc123...
```

---

## Endpoints

| Recurso | Rota Base | Métodos |
|---|---|---|
| Pessoas | `/api/v1/people/` | GET, POST, PUT, PATCH, DELETE |
| Check-ins | `/api/v1/checkins/` | GET, POST, PATCH, DELETE |
| Acompanhantes | `/api/v1/patient-companion-checkins/` | GET, POST, PATCH |
| Serviços Domésticos | `/api/v1/home-services/` | GET, POST, PUT, DELETE |
| Serviços Profissionais | `/api/v1/professional-services/` | GET, POST, PUT, DELETE |

Todos os endpoints requerem autenticação, exceto `/login/`, `/users/` e `/dashboard/`.

Filtros disponíveis: `?search=`, `?limit=`, `?offset=`, `?ordering=`, `?active=`.

---

## Melhorias Implementadas

### 1. Containerização com Docker

**User Story:** Como desenvolvedor, eu quero executar a aplicação em containers Docker, para que o ambiente seja reproduzível e fácil de configurar em qualquer máquina.

**5W2H:**

| | |
|---|---|
| O quê? | Dockerfile, docker-compose.yml e .dockerignore para containerizar Django e MySQL |
| Por quê? | Eliminar problemas de ambiente e padronizar a execução do projeto |
| Onde? | Raiz do projeto |
| Quando? | Na inicialização em qualquer ambiente |
| Quem? | Desenvolvedor ou DevOps |
| Como? | Docker Compose com serviços mysql:8.0 e Django 3.11, healthcheck no banco e migrations automáticas |
| Quanto? | Sem custo adicional |

**Critérios de Aceitação:**
- `docker-compose up` sobe aplicação e banco sem erros
- API responde em http://localhost:8000 após inicialização
- Migrations são aplicadas automaticamente
- Serviço web aguarda healthcheck do banco antes de iniciar

---

### 2. Variáveis de Ambiente com .env

**User Story:** Como desenvolvedor, eu quero centralizar configurações sensíveis em um arquivo `.env`, para que credenciais não sejam expostas no repositório.

**5W2H:**

| | |
|---|---|
| O quê? | Extração de credenciais do settings.py para .env via python-dotenv |
| Por quê? | Evitar exposição de credenciais e facilitar configuração por ambiente |
| Onde? | `.env` na raiz; `settings.py` atualizado com `os.environ.get()` |
| Quando? | Na inicialização de qualquer ambiente |
| Quem? | Desenvolvedor ou administrador |
| Como? | python-dotenv carrega o `.env`; `.env.example` disponível como referência; `.env` no `.gitignore` |
| Quanto? | Sem custo adicional |

**Critérios de Aceitação:**
- `.env` está no `.gitignore` e não é commitado
- `.env.example` disponível no repositório
- `settings.py` sem credenciais hardcoded
- Aplicação inicia corretamente lendo as variáveis do `.env`

---

### 3. Rate Limiting (Throttling)

**User Story:** Como administrador da API, eu quero limitar requisições por usuário e IP, para que a aplicação esteja protegida contra força bruta e abuso de endpoints.

**5W2H:**

| | |
|---|---|
| O quê? | Throttling nativo do DRF com limites globais e limite específico no endpoint de login |
| Por quê? | Proteger contra brute force no login e sobrecarga do servidor |
| Onde? | `settings.py` (global) e `people/views/token.py` (login) |
| Quando? | Em todas as requisições recebidas pela API |
| Quem? | Qualquer cliente da API |
| Como? | `AnonRateThrottle` e `UserRateThrottle` globais; `LoginRateThrottle` customizado com `scope = 'login'` |
| Quanto? | Sem dependências adicionais, nativo do DRF |

**Critérios de Aceitação:**
- Usuários anônimos recebem HTTP 429 após 100 req/dia
- Usuários autenticados recebem HTTP 429 após 1000 req/dia
- `POST /login/` retorna HTTP 429 após 5 tentativas/minuto por IP

---

## Testes

```bash
# Com Docker
docker exec danielle_api python -m pytest danielle/people/tests/ -v --cov=danielle/people

# Sem Docker
pytest people/tests/ --cov=people -v
```

Cobertura geral: ~82% (569 statements).

---

## Troubleshooting

| Problema | Solução |
|---|---|
| Porta 3306 em uso | `sudo systemctl stop mysql` |
| Erro 401 | Incluir `Authorization: Token <token>` no header |
| HTTP 429 | Aguardar reset do rate limit (1 min no login, 1 dia nos demais) |
| Migrations não aplicadas | `docker-compose exec web python danielle/manage.py migrate` |