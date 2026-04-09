# aether

A Python FastAPI application providing a REST API with JWT-based authentication, user management, and PostgreSQL persistence.

## Stack

- **Runtime**: Python 3.11+
- **Framework**: FastAPI + Uvicorn
- **ORM**: SQLAlchemy (sync)
- **Migrations**: Alembic
- **Auth**: python-jose (JWT) + passlib (bcrypt)
- **Database**: PostgreSQL (psycopg2-binary)
- **Settings**: pydantic-settings (.env file)
- **Tests**: pytest + pytest-cov + httpx

## Project Structure

```
aether/
├── src/
│   └── app/
│       ├── config.py          # Settings loaded from environment
│       ├── database.py        # SQLAlchemy engine, session factory, Base
│       ├── models/
│       │   ├── user.py        # User model (UUID PK, email, hashed_password)
│       │   └── refresh_token.py # RefreshToken model (JWT refresh tokens)
│       ├── schemas/           # Pydantic request/response schemas
│       ├── services/          # Business logic layer
│       ├── routers/           # FastAPI route handlers
│       ├── dependencies/      # FastAPI dependency injection
│       └── utils/             # Shared utilities
├── alembic/
│   ├── env.py                 # Alembic migration environment
│   └── versions/
│       └── 001_initial_schema.py  # Initial users + refresh_tokens tables
├── tests/
│   ├── conftest.py            # SQLite test fixtures
│   ├── test_config.py         # Settings validation tests
│   ├── test_database.py       # Database module tests
│   ├── test_models.py         # Model unit + integration tests
│   └── test_migration.py      # Alembic migration structure tests
├── alembic.ini
├── pyproject.toml
└── .env.example
```

## Prerequisites

- Python 3.11+
- PostgreSQL 15+ running and accessible

## Local Development Setup

### 1. Clone and install dependencies

```bash
cd /path/to/aether
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

### 2. Configure environment

Copy `.env.example` to `.env` and fill in values:

```bash
cp .env.example .env
```

Required variables (see `.env.example`):

| Variable | Description | Example |
|---|---|---|
| `DATABASE_URL` | PostgreSQL connection string | `postgresql://user:pass@localhost:5432/aether` |
| `SECRET_KEY` | JWT signing secret (generate with `openssl rand -hex 32`) | `abc123...` |
| `ALGORITHM` | JWT algorithm (default: `HS256`) | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Access token TTL in minutes (default: `30`) | `30` |
| `REFRESH_TOKEN_EXPIRE_DAYS` | Refresh token TTL in days (default: `7`) | `7` |

### 3. Run database migrations

```bash
alembic upgrade head
```

This creates the `users` and `refresh_tokens` tables in PostgreSQL.

### 4. Start the development server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Running Tests

Tests use SQLite in-memory (no PostgreSQL required):

```bash
pytest
```

The test suite enforces 80% minimum coverage. To see detailed coverage:

```bash
pytest --cov=app --cov-report=term-missing
```

## Database Schema

### `users`

| Column | Type | Constraints |
|---|---|---|
| `id` | UUID | primary key |
| `email` | VARCHAR(255) | unique, not null, indexed |
| `hashed_password` | VARCHAR(255) | not null |
| `is_active` | BOOLEAN | not null, default true |
| `created_at` | TIMESTAMPTZ | not null |
| `updated_at` | TIMESTAMPTZ | not null |

### `refresh_tokens`

| Column | Type | Constraints |
|---|---|---|
| `id` | UUID | primary key |
| `token` | VARCHAR(512) | unique, not null, indexed |
| `user_id` | UUID | FK → users.id (CASCADE DELETE), not null |
| `expires_at` | TIMESTAMPTZ | not null |
| `revoked` | BOOLEAN | not null, default false |
| `created_at` | TIMESTAMPTZ | not null |

## Migrations

Alembic manages schema migrations. The migration environment reads `DATABASE_URL` from settings at runtime.

```bash
# Apply all pending migrations
alembic upgrade head

# Rollback one migration
alembic downgrade -1

# Check current revision
alembic current

# Generate a new migration (after model changes)
alembic revision --autogenerate -m "description"
```

## API Documentation

When the server is running, interactive API docs are available at:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Configuration Reference

All settings are managed via `src/app/config.py` using `pydantic-settings`. Values are read from environment variables or a `.env` file. The settings object is cached with `@lru_cache`.
