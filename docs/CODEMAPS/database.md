# Database Codemap

**Last Updated:** 2026-04-09
**Engine:** PostgreSQL (production), SQLite (tests)
**ORM:** SQLAlchemy (synchronous)
**Migration Tool:** Alembic

## Schema

### `users`

```sql
CREATE TABLE users (
    id          UUID PRIMARY KEY,
    email       VARCHAR(255) NOT NULL UNIQUE,   -- indexed as ix_users_email
    hashed_password VARCHAR(255) NOT NULL,
    is_active   BOOLEAN NOT NULL DEFAULT true,
    created_at  TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at  TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

### `refresh_tokens`

```sql
CREATE TABLE refresh_tokens (
    id          UUID PRIMARY KEY,
    token       VARCHAR(512) NOT NULL UNIQUE,   -- indexed as ix_refresh_tokens_token
    user_id     UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                                                -- indexed as ix_refresh_tokens_user_id
    expires_at  TIMESTAMPTZ NOT NULL,
    revoked     BOOLEAN NOT NULL DEFAULT false,
    created_at  TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

## Relationships

```
User (1) ──< RefreshToken (many)
  cascade: all, delete-orphan
  (deleting a User deletes all their RefreshTokens)
```

## ORM Models

| Model | File | Table | Key Constraints |
|---|---|---|---|
| `User` | `src/app/models/user.py` | `users` | UUID PK, unique email |
| `RefreshToken` | `src/app/models/refresh_token.py` | `refresh_tokens` | UUID PK, unique token, FK to users |

## Migrations

Location: `alembic/versions/`

| Revision | Description | Tables |
|---|---|---|
| `001_initial_schema` | Initial schema | `users`, `refresh_tokens` |

### Running Migrations

```bash
# Apply all pending migrations
alembic upgrade head

# Roll back one revision
alembic downgrade -1

# Show current applied revision
alembic current

# Show migration history
alembic history

# Auto-generate migration after model changes
alembic revision --autogenerate -m "your description"
```

The Alembic environment (`alembic/env.py`) reads `DATABASE_URL` from `app.config.get_settings()` at runtime. Both offline and online migration modes are supported.

## Database Session Lifecycle

```python
# database.py
engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
```

Sessions are created per request. In production the `dependencies/` layer will inject `SessionLocal` into route handlers. Tests use a session-scoped SQLite engine with table creation/teardown in `conftest.py`.

## Related Areas

- [backend.md](./backend.md) — App structure and settings
