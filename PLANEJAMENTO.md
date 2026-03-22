# Planejamento: Implementação de .env, Docker Compose e drf-spectacular

## 📋 Resumo Geral
Implementação de três componentes principais para melhorar a configuração, containerização e documentação da API Django.

---

## 1. 🔐 Arquivo `.env`

### Localização
`/home/iago123/Teste_tecnico_irrigacao_sem_fronteiras/user-management-django-custom-admin/.env`

### Variáveis a Implementar
```
# Django Settings
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1,0.0.0.0,web

# Database MySQL (Docker)
DB_ENGINE=django.db.backends.mysql
DB_HOST=db
DB_PORT=3306
DB_NAME=danielle_db
DB_USER=danielle_user
DB_PASSWORD=danielle_password

# CORS Settings
CORS_ORIGIN_ALLOW_ALL=True
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8000

# API Documentation
API_TITLE=Danielle API
API_DESCRIPTION=API de Gerenciamento de Pessoas e Serviços
API_VERSION=1.0.0
```

### Integração no `settings.py`
- Adicionar `python-dotenv` às dependências
- Importar e carregar variáveis de ambiente no início de `settings.py`
- Substituir valores hardcoded por `os.getenv()`

---

## 2. 🐳 Docker Compose

### Localização
`/home/iago123/Teste_tecnico_irrigacao_sem_fronteiras/user-management-django-custom-admin/docker-compose.yml`

### Estrutura do arquivo
```yaml
version: '3.9'

services:
  db:
    image: mysql:8.0
    container_name: danielle_db
    environment:
      MYSQL_DATABASE: ${DB_NAME}
      MYSQL_USER: ${DB_USER}
      MYSQL_PASSWORD: ${DB_PASSWORD}
      MYSQL_ROOT_PASSWORD: root_password_change_me
    volumes:
      - mysql_data:/var/lib/mysql
    ports:
      - "3306:3306"
    networks:
      - danielle-network
    healthcheck:
      test: ["CMD", "mysqladmin", "ping", "-h", "localhost"]
      interval: 10s
      timeout: 5s
      retries: 5

  web:
    build: .
    container_name: danielle_api
    command: sh -c "python danielle/manage.py migrate && python danielle/manage.py runserver 0.0.0.0:8000"
    volumes:
      - .:/app
    ports:
      - "8000:8000"
    env_file:
      - .env
    environment:
      - DEBUG=True
    depends_on:
      db:
        condition: service_healthy
    networks:
      - danielle-network

volumes:
  mysql_data:

networks:
  danielle-network:
    driver: bridge
```

### Arquivo `Dockerfile`
Será criado na raiz do projeto com:
- Imagem base Python 3.11
- Instalação de dependências
- Setup do projeto Django
- Comando padrão: runserver

### Recursos Inclusos
- ✅ Banco de dados MySQL 8.0 em container separado
- ✅ Volume persistente para dados do banco (`mysql_data`)
- ✅ Healthcheck do banco antes de iniciar Django
- ✅ Volume para desenvolvimento (hot reload)
- ✅ Carregamento de variáveis `.env`
- ✅ Mapeamento de portas (8000:8000 para API, 3306:3306 para DB)
- ✅ Network isolada para comunicação entre containers
- ✅ Migrations automáticas ao iniciar
- ✅ Dependência entre serviços (web aguarda DB)

---

## 3. 📚 drf-spectacular (Swagger)

### Instalação
- Adicionar `drf-spectacular==0.27.0` ao `requirements.txt`

### Configurações Necessárias

#### `settings.py`
 1. Adicionar `'drf_spectacular'` ao `INSTALLED_APPS`
 2. Adicionar configuração REST_FRAMEWORK com:
    - `DEFAULT_SCHEMA_CLASS = 'drf_spectacular.openapi.AutoSchema'`
    - Configurações de título e versão da API (via .env)
    - Exemplo de configuração básica

 3. Adicionar `SPECTACULAR_SETTINGS` para personalizar:
    - Título: "Danielle API"
    - Descrição: "API de Gerenciamento de Pessoas e Serviços"
    - Versão: "1.0.0"
    - Esquema de autenticação: TokenAuthentication

#### `urls.py` (danielle/danielle/)
Adicionar as rotas do Swagger:
```python
from drf_spectacular.views import SpectacularSwaggerView, SpectacularReDocView, SpectacularAPIView

urlpatterns = [
    # ... existing urls ...
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularReDocView.as_view(url_name='schema'), name='redoc'),
]
```

### Funcionalidades Habilitadas
- ✅ Swagger UI em `/api/docs/`
- ✅ ReDoc em `/api/redoc/`
- ✅ Schema OpenAPI em `/api/schema/`
- ✅ Autenticação por token na interface
- ✅ Auto-detecção de endpoints e modelos

---

## 4. 📝 Arquivos a Modificar/Criar

| Arquivo | Ação | Descrição |
|---------|------|-----------|
| `.env` | ✨ Criar | Variáveis de ambiente |
| `docker-compose.yml` | ✨ Criar | Orquestração de containers (web + PostgreSQL) |
| `Dockerfile` | ✨ Criar | Imagem Docker da aplicação |
| `.dockerignore` | ✨ Criar | Arquivos a ignorar no build |
| `requirements.txt` | ✏️ Modificar | Adicionar `drf-spectacular`, `python-dotenv` e `mysqlclient` |
| `danielle/settings.py` | ✏️ Modificar | Configurar .env, banco de dados dinâmico, drf-spectacular |
| `danielle/urls.py` | ✏️ Modificar | Adicionar rotas do Swagger |

---

## 5. 🚀 Próximas Etapas (Após Aprovação)

### Ordem de Implementação
1. ✅ Criar `.env` com valores padrão
2. ✅ Atualizar `requirements.txt`
3. ✅ Criar `Dockerfile` e `.dockerignore`
4. ✅ Criar `docker-compose.yml`
5. ✅ Modificar `settings.py` para carregar .env e drf-spectacular
6. ✅ Modificar `urls.py` para adicionar rotas Swagger
7. ✅ Atualizar `README.md` com instruções de uso

### Comandos de Uso
```bash
# Iniciar com Docker
docker-compose up

# Criar/resetar banco de dados
docker-compose exec web python danielle/manage.py migrate

# Criar superuser
docker-compose exec web python danielle/manage.py createsuperuser

# Acessar documentação
- Swagger: http://localhost:8000/api/docs/
- ReDoc: http://localhost:8000/api/redoc/
```

---

## 6. ⚠️ Considerações Importantes

- **Segurança**: A SECRET_KEY no `.env` deve ser mudada em produção
- **Banco de Dados**: MySQL 8.0 em container, com dados persistentes em volume
- **Credenciais DB**: Credenciais padrão devem ser alteradas em produção
- **Debug**: `DEBUG=True` apenas para desenvolvimento
- **CORS**: Atualmente permite todas as origens (`CORS_ORIGIN_ALLOW_ALL=True`)
- **Volumes Docker**: Mantém sincronização código local ↔ container para desenvolvimento ativo
- **Healthcheck**: Garante que PostgreSQL está pronto antes do Django iniciar
- **Dados Persistentes**: O volume `postgres_data` mantém dados mesmo após parar containers

---

## 📊 Benefícios

| Aspecto | Benefício |
|--------|-----------|
| **Configuração** | Centralizada em `.env`, fácil de gerenciar |
| **Banco de Dados** | MySQL 8.0 em container, isolado, dados persistentes |
| **Ambiente** | Docker isola dependências, versões e banco de dados |
| **Documentação** | Swagger auto-gerado, sempre sincronizado com código |
| **Desenvolvimento** | Hot reload via volumes Docker, fácil onboarding |
| **Reliabilidade** | Healthcheck garante banco pronto antes de iniciar API |
| **Produção** | Pronto para deploy containerizado com BD escalável |

---

**Status**: ⏳ Aguardando aprovação para prosseguir com a implementação
