---
created_by: jarvis
date: '2026-04-09'
status: completed
task_id: 2
type: task
---

# Database layer: SQLAlchemy engine, session, User + RefreshToken models, Alembic init + migration

**Description**: Create src/app/database.py with SQLAlchemy engine from settings.DATABASE_URL, SessionLocal, Base, and get_db() dependency yielding a session. Create src/app/models/user.py: User model (id UUID PK, email unique not-null, hashed_password not-null, is_active bool default True, is_superuser bool default False, created_at, updated_at). Create src/app/models/refresh_token.py: RefreshToken model (id UUID PK, token string unique index, user_id FK→users.id, expires_at datetime, revoked bool default False, created_at). Run `alembic init alembic`, configure alembic/env.py to import Base from src.app.database and models from src.app.models, set target_metadata=Base.metadata. Generate initial migration with `alembic revision --autogenerate -m "initial"`.

## Result


## References
- [[2026-04-09]]