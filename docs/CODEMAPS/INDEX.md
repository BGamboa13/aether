# aether — Codemap Index

**Last Updated:** 2026-04-09
**Project:** aether (Python FastAPI)
**Entry Point:** `src/app/` (no `main.py` yet — app factory not yet wired)

## Areas

| Codemap | Description |
|---|---|
| [backend.md](./backend.md) | FastAPI app structure, models, config, database layer |
| [database.md](./database.md) | Schema, migrations, ORM models |

## Architecture Overview

```
Request
  └── FastAPI app (planned: app factory in app/main.py)
        ├── Routers          (src/app/routers/)
        │     └── route handlers
        ├── Dependencies     (src/app/dependencies/)
        │     └── DB session, auth injection
        ├── Services         (src/app/services/)
        │     └── business logic
        ├── Schemas          (src/app/schemas/)
        │     └── Pydantic request/response models
        └── Models           (src/app/models/)
              ├── User
              └── RefreshToken

Database Layer
  └── database.py — SQLAlchemy engine + session
        └── Alembic (migrations/)
```

## Current Implementation Status

| Layer | Status |
|---|---|
| Config / Settings | Done |
| Database engine + session | Done |
| SQLAlchemy models | Done |
| Alembic migrations | Done |
| Schemas (Pydantic) | Stubbed |
| Services | Stubbed |
| Routers | Stubbed |
| Dependencies (DI) | Stubbed |
| App factory / main.py | Not present |
| Docker / docker-compose | Not present |
| GitHub Actions CI | Not present |
