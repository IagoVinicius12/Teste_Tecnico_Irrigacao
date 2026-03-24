# 📝 Exemplos de Requisições - Danielle API

## 🔐 Autenticação

### Criar Usuário
```bash
curl -X POST http://localhost:8000/users/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "joao_silva",
    "password": "senha_segura_123",
    "email": "joao@example.com"
  }'
```

### Fazer Login
```bash
curl -X POST http://localhost:8000/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "joao_silva",
    "password": "senha_segura_123"
  }'
# Resposta: { "token": "abc123...", "id": 1 }
```

---

## 👥 Pessoas

### Criar Pessoa
```bash
curl -X POST http://localhost:8000/api/v1/people/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN" \
  -d '{
    "name": "Maria Silva",
    "phone": "11987654321",
    "cpf": "12345678901",
    "birthdate": "1950-05-15",
    "address": "Rua A, 123",
    "city": "São Paulo",
    "state": "SP"
  }'
```

---

## ⏱️ Check-ins

### Registrar Entrada (Simples)
```bash
curl -X POST http://localhost:8000/api/v1/checkins/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN" \
  -d '{
    "person": 1,
    "reason": "patient"
  }'
```

### Registrar Entrada (Completo)
```bash
curl -X POST http://localhost:8000/api/v1/checkins/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN" \
  -d '{
    "person": 1,
    "reason": "patient",
    "companion": 2,
    "chemotherapy": true,
    "radiotherapy": false,
    "surgery": false,
    "exams": true,
    "appointment": true,
    "other": false,
    "ca_number": "CA123456",
    "social_vacancy": true
  }'
```

### Tipos de Reason
```
"patient" - Paciente
"companion" - Acompanhante
"professional" - Profissional
"voluntary" - Voluntário
"visitor" - Visitante
"other" - Outros
```

### Registrar Saída
```bash
curl -X PATCH http://localhost:8000/api/v1/checkins/1/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN" \
  -d '{
    "active": false
  }'
```

---

## 🤝 Acompanhantes (Patient Companion)

### Registrar Entrada do Acompanhante
```bash
curl -X POST http://localhost:8000/api/v1/patient-companion-checkins/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN" \
  -d '{
    "patient": 1,
    "companion": 2
  }'
```

### Registrar Saída do Acompanhante
```bash
curl -X PATCH http://localhost:8000/api/v1/patient-companion-checkins/1/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN" \
  -d '{
    "active": false
  }'
```

---

## 🏠 Serviços Domésticos

### Criar Serviço Doméstico
```bash
curl -X POST http://localhost:8000/api/v1/home-services/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN" \
  -d '{
    "person": 1,
    "service_type": "limpeza",
    "description": "Limpeza semanal da residência",
    "starting_date": "2026-03-22",
    "ending_date": "2026-04-22"
  }'
```

### Outros Tipos
```bash
# Lavanderia
"service_type": "lavanderia"

# Cozinha
"service_type": "cozinha"

# Jardim
"service_type": "jardim"
```

---

## 💼 Serviços Profissionais

### Registrar Serviço Médico
```bash
curl -X POST http://localhost:8000/api/v1/professional-services/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN" \
  -d '{
    "professional": 2,
    "title": "Médico",
    "person": 1,
    "description": "Consulta de acompanhamento",
    "starting_date": "2026-03-22",
    "ending_date": "2026-03-22"
  }'
```

### Outros Profissionais
```bash
# Fisioterapeuta
"title": "Fisioterapeuta"

# Enfermeiro
"title": "Enfermeiro"

# Psicólogo
"title": "Psicólogo"
```

---

## 📊 Dashboard

### Acessar Dashboard em Tempo Real
```bash
curl http://localhost:8000/dashboard/

# Ou abrir no navegador:
# http://localhost:8000/dashboard/
```

**Indicadores Disponíveis:**
- Total de Pessoas
- Check-ins Hoje
- Total de Check-ins
- Serviços Domésticos
- Serviços Profissionais
- Acompanhantes Ativos
- Top 5 Pessoas (mais check-ins)
- Últimos 10 Check-ins
- Lista de Acompanhantes

---

## 🔍 Filtros e Buscas Úteis

```bash
# Buscar pessoa por nome
curl "http://localhost:8000/api/v1/people/?search=Maria" \
  -H "Authorization: Token YOUR_TOKEN"

# Listar check-ins ativos
curl "http://localhost:8000/api/v1/checkins/?active=true" \
  -H "Authorization: Token YOUR_TOKEN"

# Filtrar serviços por pessoa
curl "http://localhost:8000/api/v1/home-services/?person=1" \
  -H "Authorization: Token YOUR_TOKEN"

# Filtrar por tipo de serviço
curl "http://localhost:8000/api/v1/home-services/?service_type=limpeza" \
  -H "Authorization: Token YOUR_TOKEN"

# Paginação (10 resultados por página)
curl "http://localhost:8000/api/v1/people/?limit=10&offset=0" \
  -H "Authorization: Token YOUR_TOKEN"
```

---

## ✅ Response Codes

| Código | Significado |
|--------|-------------|
| **201** | Criado com sucesso |
| **200** | OK - Requisição bem-sucedida |
| **204** | Deletado com sucesso (sem conteúdo) |
| **400** | Erro na requisição (dados inválidos) |
| **401** | Não autenticado (token inválido/faltante) |
| **404** | Recurso não encontrado |
| **500** | Erro interno do servidor |

---

## 💡 Dicas Rápidas

1. **Sempre inclua o token** após fazer login (exceto em `/login/` e `/users/`)
2. **Dashboard não requer autenticação** - acesso livre
3. **Headers obrigatórios**: `Content-Type: application/json` para POST/PATCH
4. **Substitua `YOUR_TOKEN`** pelo token obtido no login
5. **IDs são numéricos** - use números para filtros e atualizações
