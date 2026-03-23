# Danielle API
> Sistema de Gerenciamento de Pessoas e Serviços

---

## 1. Objetivo do Projeto

A Danielle API é uma API REST desenvolvida com Django REST Framework para gerenciamento integrado de pessoas, serviços profissionais, serviços domésticos e registros de check-in/check-out. Ideal para plataformas de home care, cuidado a idosos e rastreamento de atendimentos domiciliares.

---

## 2. Stack Tecnológico

| Componente | Versão |
|---|---|
| Django | 5.0.3 |
| Django REST Framework | 3.14.0 |
| drf-spectacular (Swagger) | 0.27.0 |
| MySQL | 8.0 |
| Docker | Latest |
| Python | 3.11 |

---

## 3. Quick Start com Docker

**Pré-requisitos:** Docker e Docker Compose instalados.

```bash
git clone <seu-repo>
cd user-management-django-custom-admin
cp .env.example .env
docker-compose up
```

Após subir os containers:
- API: http://localhost:8000
- Swagger: http://localhost:8000/api/docs/
- Dashboard: http://localhost:8000/dashboard/

---

## 4. Configuração Local (sem Docker)

```bash
python -m venv venv
source venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
cp .env.example .env
cd danielle
python manage.py migrate
python manage.py runserver
```

---

## 5. Variáveis de Ambiente (.env)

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

## 6. Carregar Dados de Exemplo (Seeds)

**Com Docker:**
```bash
docker-compose exec danielle_api python danielle/manage.py load_seeds
```

**Sem Docker:**
```bash
cd danielle
python manage.py loaddata people/fixtures/people.json
python manage.py loaddata people/fixtures/checkins.json
python manage.py loaddata people/fixtures/home-services.json
python manage.py loaddata people/fixtures/professional-services.json
```

| Entidade | Quantidade |
|---|---|
| Pessoas | 100 |
| Check-ins | 100 |
| Serviços Domésticos | 100 |
| Serviços Profissionais | 100 |
| **Total** | **400** |

---

## 7. Autenticação

**1. Criar usuário**
```bash
POST /users/
{
  "username": "joao",
  "password": "senha123",
  "email": "joao@example.com"
}
```

**2. Fazer login**
```bash
POST /login/
{
  "username": "joao",
  "password": "senha123"
}
# Resposta: { "token": "abc123...", "id": 1 }
```

**3. Usar o token**
```
Authorization: Token abc123...
```
> Importante: incluir a palavra `Token` seguida de espaço antes do hash.

---

## 8. Endpoints Principais

**Autenticação (sem autenticação obrigatória)**

| Método | Rota | Descrição |
|---|---|---|
| POST | `/login/` | Obter token |
| POST | `/users/` | Criar usuário |
| GET | `/users/<id>/` | Obter dados do usuário |

**Pessoas (requer autenticação)**

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/v1/people/` | Listar pessoas |
| POST | `/api/v1/people/` | Criar pessoa |
| GET | `/api/v1/people/<id>/` | Obter pessoa |
| PUT | `/api/v1/people/<id>/` | Atualizar pessoa |
| PATCH | `/api/v1/people/<id>/` | Atualizar parcialmente |
| DELETE | `/api/v1/people/<id>/` | Deletar pessoa |

**Check-ins/Check-outs (requer autenticação)**

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/v1/checkins/` | Listar check-ins |
| POST | `/api/v1/checkins/` | Registrar entrada |
| GET | `/api/v1/checkins/<id>/` | Obter check-in |
| PATCH | `/api/v1/checkins/<id>/` | Marcar saída |
| DELETE | `/api/v1/checkins/<id>/` | Deletar check-in |

**Serviços Domésticos e Profissionais (requer autenticação)**

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/v1/home-services/` | Listar serviços domésticos |
| POST | `/api/v1/home-services/` | Criar serviço doméstico |
| GET | `/api/v1/professional-services/` | Listar serviços profissionais |
| POST | `/api/v1/professional-services/` | Criar serviço profissional |

---

## 9. Filtros, Busca e Paginação

| Recurso | Exemplo |
|---|---|
| Paginação | `/api/v1/people/?limit=10&offset=0` |
| Busca | `/api/v1/people/?search=Maria` |
| Filtro por status | `/api/v1/checkins/?active=true` |
| Ordenação | `/api/v1/checkins/?ordering=-created_at` |

---

## 10. Testes e Cobertura

**Com Docker:**
```bash
docker exec danielle_api python -m pytest danielle/people/tests/ -v
docker exec danielle_api python -m pytest danielle/people/tests/ --cov=danielle/people --cov-report=term-missing -v
```

**Sem Docker:**
```bash
cd danielle
pytest people/tests/ --cov=people --cov-report=term-missing -v
```

| Módulo | Cobertura | Status |
|---|---|---|
| admin.py | 100% | ✅ Completo |
| serializers (person, home_services, professional_services) | 100% | ✅ Completo |
| views (checkin, home_services, person, professional_service) | 100% | ✅ Completo |
| models (base, checkin, checkout, person) | > 90% | ✅ Bom |
| views/user.py | 89% | ✅ Bom |
| views/token.py | 60% | ⚠️ Parcial |
| serializers/user.py | 40% | ⚠️ Parcial |

---

## 11. Comandos Docker Úteis

```bash
docker-compose up              # Iniciar containers
docker-compose up -d           # Background
docker-compose down            # Parar
docker-compose logs -f web     # Ver logs
docker-compose ps              # Status dos containers
docker-compose exec web python danielle/manage.py migrate
```

---

## 12. Segurança

- Token-based Authentication (DRF TokenAuthentication)
- PBKDF2 password hashing
- CORS configurável via variável de ambiente
- Variáveis sensíveis isoladas no `.env`
- Rate limiting: 100 req/dia anônimo, 1000 req/dia autenticado, 5 req/min no login

---

## 13. Melhorias Implementadas

### Melhoria 1 — Containerização com Docker

**Título (User Story):**
Como desenvolvedor ou operador do sistema, eu quero executar a aplicação em containers Docker, para que o ambiente seja reproduzível, isolado e fácil de configurar em qualquer máquina sem dependências manuais.

**Explicação da Melhoria (5W2H):**

| Dimensão | Descrição |
|---|---|
| O quê? | Criação de Dockerfile, docker-compose.yml e .dockerignore para containerizar a aplicação Django e o banco de dados MySQL |
| Por quê? | Eliminar problemas de ambiente (dependências, versões, configurações) e padronizar a execução do projeto em qualquer sistema operacional |
| Onde? | Raiz do projeto: Dockerfile, docker-compose.yml, .dockerignore |
| Quando? | Antes de qualquer execução do projeto em novo ambiente |
| Quem? | Desenvolvedor ou DevOps responsável pelo projeto |
| Como? | Docker Compose orquestra dois serviços: mysql:8.0 (banco com healthcheck) e a aplicação Django (Python 3.11). Migrations são executadas automaticamente na inicialização |
| Quanto? | Sem custo adicional de infraestrutura para ambiente local |

**Critérios de Aceitação:**
- `docker-compose up` sobe a aplicação e o banco sem erros
- A API responde em http://localhost:8000 após a inicialização
- O banco de dados é inicializado com as migrations aplicadas automaticamente
- O container do banco possui healthcheck configurado e o serviço web aguarda sua disponibilidade
- O `.dockerignore` exclui arquivos desnecessários do contexto de build (venv, `__pycache__`, `.env`)

---

### Melhoria 2 — Variáveis de Ambiente com .env

**Título (User Story):**
Como desenvolvedor responsável pela aplicação, eu quero centralizar todas as configurações sensíveis em um arquivo `.env`, para que credenciais e segredos não sejam expostos no repositório e o projeto possa ser configurado facilmente para diferentes ambientes.

**Explicação da Melhoria (5W2H):**

| Dimensão | Descrição |
|---|---|
| O quê? | Extração de todas as configurações sensíveis do settings.py para um arquivo .env, com carregamento via python-dotenv |
| Por quê? | Evitar exposição de credenciais no repositório, facilitar a troca de configurações por ambiente (dev/prod) sem alterar código |
| Onde? | Arquivo `.env` na raiz do projeto; `settings.py` atualizado para consumir os valores via `os.environ.get()` |
| Quando? | Na inicialização de qualquer ambiente (local ou Docker) |
| Quem? | Desenvolvedor ou administrador do sistema |
| Como? | Adicionar python-dotenv ao requirements.txt, criar `.env` com as variáveis, adicionar `.env` ao `.gitignore` e disponibilizar `.env.example` como referência |
| Quanto? | Sem custo adicional; python-dotenv é uma dependência leve |

**Critérios de Aceitação:**
- O arquivo `.env` está listado no `.gitignore` e não é commitado
- Um arquivo `.env.example` está disponível no repositório como referência
- O `settings.py` não contém credenciais hardcoded
- A aplicação inicia corretamente lendo as variáveis do `.env`
- Variáveis cobertas: `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, `DB_ENGINE`, `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`

---

### Melhoria 3 — Rate Limiting (Throttling)

**Título (User Story):**
Como administrador da API, eu quero limitar o número de requisições por usuário e por IP, para que a aplicação esteja protegida contra ataques de força bruta, abuso de endpoints e uso excessivo dos recursos do servidor.

**Explicação da Melhoria (5W2H):**

| Dimensão | Descrição |
|---|---|
| O quê? | Configuração de throttling nativo do DRF com limites globais por tipo de usuário e limite específico mais restritivo no endpoint de login |
| Por quê? | Proteger a API contra brute force no login, abuso de endpoints e sobrecarga do servidor. Segurança básica esperada em qualquer API de produção |
| Onde? | `settings.py` (configuração global) e `people/views/token.py` (throttle específico no login) |
| Quando? | Em todas as requisições recebidas pela API, de forma transparente |
| Quem? | Qualquer cliente da API (usuário autenticado ou anônimo) |
| Como? | Uso das classes `AnonRateThrottle` e `UserRateThrottle` do DRF via `DEFAULT_THROTTLE_CLASSES`. Criação de `LoginRateThrottle` customizado com `scope = 'login'` aplicado diretamente na view de autenticação |
| Quanto? | Sem dependências adicionais; o throttling é nativo do DRF |

**Critérios de Aceitação:**
- Usuários anônimos recebem HTTP 429 após 100 requisições no mesmo dia
- Usuários autenticados recebem HTTP 429 após 1000 requisições no mesmo dia
- O endpoint `POST /login/` retorna HTTP 429 após 5 tentativas por minuto do mesmo IP
- As demais rotas funcionam normalmente dentro dos limites estabelecidos
- A configuração está centralizada no `REST_FRAMEWORK` do `settings.py`

---

## 14. Troubleshooting

| Problema | Solução |
|---|---|
| Porta 3306 em uso | `sudo systemctl stop mysql` antes de subir o Docker |
| Erro 401 Unauthorized | Incluir `Authorization: Token <seu_token>` no header |
| Migrations não aplicadas | `docker-compose exec web python danielle/manage.py migrate` |
| Container do banco não sobe | `docker-compose logs db` para verificar o erro |
| HTTP 429 Too Many Requests | Aguardar o período de reset do rate limit (1 min para login, 1 dia para demais) |