# Aldebaran Fleet

Sistema interno de check-in e check-out de veículos — Grupo Aldebaran.

## Stack

| Camada | Tecnologia |
|--------|-----------|
| Back-end | Python 3.12 · FastAPI · SQLAlchemy (async) · Alembic · Pydantic v2 |
| Front-end | React 18 · Vite · TailwindCSS · React Query · Zustand |
| Banco | PostgreSQL 16 · Redis |
| Infra | Docker Compose · Nginx · Certbot (SSL) |
| Auth | JWT (access + refresh) · OAuth2PasswordBearer |
| Testes | pytest · httpx |

---

## Estrutura do repositório

```
aldebaran-fleet/
├── backend/
│   ├── app/
│   │   ├── api/v1/routers/     # auth, vehicles, checkins, photos
│   │   ├── core/               # config, security, deps
│   │   ├── crud/               # operações de banco async
│   │   ├── db/                 # session, base declarativa
│   │   ├── models/             # Vehicle, User, CheckIn, CheckItem, Photo
│   │   ├── schemas/            # Pydantic schemas (Create / Update / Read)
│   │   ├── services/           # pdf.py (geração de relatório)
│   │   └── main.py
│   ├── alembic/
│   ├── tests/
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── src/
│   │   ├── components/         # PhotoUpload, ChecklistTable, ...
│   │   ├── lib/                # axios instance + interceptors
│   │   ├── pages/              # Login, CheckInForm, CheckInList
│   │   ├── stores/             # Zustand: authStore
│   │   └── App.tsx
│   ├── package.json
│   └── Dockerfile
│
├── nginx/
│   └── nginx.conf
├── scripts/
│   ├── setup.sh
│   └── seed.py
├── docker-compose.yml
├── .env.example
└── Makefile
```

---

## Pré-requisitos

- Docker >= 24 e Docker Compose v2
- GNU Make
- Git

---

## Instalação

```bash
# 1. Clone o repositório
git clone https://github.com/grupo-aldebaran/aldebaran-fleet.git
cd aldebaran-fleet

# 2. Configure as variáveis de ambiente
cp .env.example .env
# Edite .env com seus valores (banco, JWT secret, domínio)

# 3. Suba o ambiente completo
make dev
```

O script `make dev` executa:
- build das imagens Docker
- criação do banco e execução das migrations
- seed com dados iniciais (veículos do Grupo Aldebaran)
- start de todos os containers

Acesse em `http://localhost` (ou seu domínio com SSL configurado).

---

## Variáveis de ambiente

```env
# Banco
POSTGRES_DB=aldebaran_fleet
POSTGRES_USER=aldebaran
POSTGRES_PASSWORD=troque_esta_senha
DATABASE_URL=postgresql+asyncpg://aldebaran:troque_esta_senha@db:5432/aldebaran_fleet

# Redis
REDIS_URL=redis://redis:6379/0

# JWT
SECRET_KEY=gere_com_openssl_rand_hex_32
ACCESS_TOKEN_EXPIRE_MINUTES=60
REFRESH_TOKEN_EXPIRE_DAYS=30

# App
ENVIRONMENT=development
ALLOWED_ORIGINS=http://localhost,https://seudominio.com.br

# Upload
UPLOAD_DIR=/app/uploads
MAX_UPLOAD_MB=10
```

---

## Comandos disponíveis

```bash
make dev        # sobe todos os containers em modo desenvolvimento
make test       # roda a suíte de testes (pytest)
make migrate    # aplica as migrations pendentes (Alembic)
make seed       # popula o banco com dados de exemplo
make logs       # tail nos logs de todos os containers
make deploy     # build de produção + restart (sem downtime)
make shell      # abre shell no container do backend
```

---

## API

Documentação interativa disponível em `/api/docs` (Swagger UI) após subir o projeto.

### Endpoints principais

| Método | Rota | Descrição |
|--------|------|-----------|
| POST | `/api/v1/auth/login` | Login, retorna access + refresh token |
| POST | `/api/v1/auth/refresh` | Renova o access token |
| GET | `/api/v1/vehicles` | Lista veículos da frota |
| POST | `/api/v1/checkins` | Abre novo check-in |
| PATCH | `/api/v1/checkins/{id}/checkout` | Registra retorno do veículo |
| POST | `/api/v1/checkins/{id}/photos` | Anexa fotos a um check-in |
| GET | `/api/v1/checkins/{id}/pdf` | Gera e retorna o PDF do check-in |

---

## Fluxo principal

```
Motorista faz login
   → Seleciona veículo
   → Preenche dados de saída (km, combustível, destino)
   → Registra avarias com fotos
   → Confirma checklist de itens
   → Salva check-in  ←──────────────────────────┐
                                                  │
No retorno:                                       │
   → Reabre o check-in pelo ID ou placa           │
   → Preenche dados de retorno                    │
   → Gera PDF assinado e compartilha  ────────────┘
```

---

## Testes

```bash
# Todos os testes
make test

# Com cobertura
docker compose exec backend pytest --cov=app --cov-report=term-missing

# Apenas um módulo
docker compose exec backend pytest tests/test_checkins.py -v
```

---

## Deploy em produção

1. Aponte o DNS do seu domínio para o IP do VPS
2. Edite `.env`: `ENVIRONMENT=production` e preencha `ALLOWED_ORIGINS`
3. Execute:

```bash
make deploy
# O script roda certbot automaticamente para emitir o certificado SSL
```

---

## Licença

Uso interno — Grupo Aldebaran. Todos os direitos reservados.
