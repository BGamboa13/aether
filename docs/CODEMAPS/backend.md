# Backend Codemap

**Last Updated:** 2026-04-09
**Entry Points:** `src/app/config.py`, `src/app/database.py`
**Package Root:** `src/app/`

## Architecture

```
src/app/
├── config.py          # Pydantic Settings — reads from .env / environment
├── database.py        # SQLAlchemy engine, SessionLocal, declarative Base
├── models/
│   ├── __init__.py    # Re-exports: User, RefreshToken
│   ├── user.py        # User ORM model
│   └── refresh_token.py  # RefreshToken ORM model
├── schemas/
│   └── __init__.py    # (stubbed — Pydantic schemas go here)
├── services/
│   └── __init__.py    # (stubbed — business logic goes here)
├── routers/
│   └── __init__.py    # (stubbed — FastAPI routers go here)
├── dependencies/
│   └── __init__.py    # (stubbed — DI providers go here)
└── utils/
    └── __init__.py    # (stubbed — shared utilities go here)
```

## Key Modules

| Module | Purpose | Exports | Dependencies |
|---|---|---|---|
| `config.py` | App settings via pydantic-settings | `Settings`, `get_settings` | pydantic-settings |
| `database.py` | DB engine + session factory | `engine`, `SessionLocal`, `Base` | SQLAlchemy, `config.py` |
| `models/user.py` | User ORM model | `User` | SQLAlchemy, `database.Base` |
| `models/refresh_token.py` | JWT refresh token ORM model | `RefreshToken` | SQLAlchemy, `database.Base` |
| `models/__init__.py` | Model re-exports | `User`, `RefreshToken` | `models/user`, `models/refresh_token` |

## Settings (`config.py`)

Loaded via `pydantic-settings` from environment or `.env` file. Cached with `@lru_cache`.

| Setting | Type | Default | Required |
|---|---|---|---|
| `DATABASE_URL` | str | — | Yes |
| `SECRET_KEY` | str | — | Yes |
| `ALGORITHM` | str | `"HS256"` | No |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | int | `30` | No |
| `REFRESH_TOKEN_EXPIRE_DAYS` | int | `7` | No |

## Data Flow

```
.env file / environment
  └── pydantic-settings (Settings)
        └── get_settings() — lru_cache singleton
              └── database.py — engine created at import time
                    └── SessionLocal — per-request sessions (to be injected via dependencies/)
```

## External Dependencies

| Package | Purpose | Declared In |
|---|---|---|
| `fastapi` | Web framework | pyproject.toml |
| `uvicorn[standard]` | ASGI server | pyproject.toml |
| `sqlalchemy` | ORM + query builder | pyproject.toml |
| `alembic` | Schema migrations | pyproject.toml |
| `pydantic-settings` | Settings from env | pyproject.toml |
| `python-jose[cryptography]` | JWT encoding/decoding | pyproject.toml |
| `passlib[bcrypt]` | Password hashing | pyproject.toml |
| `psycopg2-binary` | PostgreSQL driver | pyproject.toml |

## Dev Dependencies

| Package | Purpose |
|---|---|
| `pytest` | Test runner |
| `pytest-cov` | Coverage reporting (80% minimum) |
| `httpx` | Async HTTP client for testing FastAPI |
| `pytest-asyncio` | Async test support |

## Test Configuration

Tests use SQLite with `check_same_thread=False` via `conftest.py`. No PostgreSQL required for tests.

```bash
pytest                              # Run all tests with coverage
pytest --cov=app --cov-report=html  # Generate HTML coverage report
```

Coverage minimum: 80% (enforced via `pyproject.toml` `--cov-fail-under=80`).

## Related Areas

- [database.md](./database.md) — Schema and migration details
