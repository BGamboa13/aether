---
created_by: jarvis
date: '2026-04-09'
status: completed
task_id: 1
type: task
---

# Database layer: SQLAlchemy base, session factory, Alembic config, User + RefreshToken models, initial migration

**Description**: CREATE `src/app/database.py` with SQLAlchemy `engine`, `SessionLocal`, and declarative `Base`. CREATE `alembic.ini` (sqlalchemy.url reads from env). CREATE `alembic/env.py` importing `Base` from `src/app/database.py` and all models so autogenerate picks them up. CREATE `src/app/models/user.py` — `User` table (id UUID PK, email unique not-null, hashed_password not-null, is_active bool default True, created_at/updated_at timestamps). CREATE `src/app/models/refresh_token.py` — `RefreshToken` table (id UUID PK, token str unique not-null, user_id FK→users.id cascade delete, expires_at datetime not-null, revoked bool default False). UPDATE `src/app/models/__init__.py` to export both models. Generate `alembic/versions/001_initial_schema.py` with upgrade/downgrade. No orphan code: Base and SessionLocal will be consumed by Task 4 (dependencies).

## Result


## References
- [[2026-04-09]]