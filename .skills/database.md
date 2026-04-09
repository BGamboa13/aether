---
id: python-fastapi:database:1
name: database
category: database
description: SQLAlchemy and database patterns
scope: [architect, database-reviewer, developer]
trigger_keywords: [alembic, database, migration, model, orm, query, schema, sqlalchemy]
auto_invoke: true
version: 1
---

# Database Patterns

## ORM
- Use SQLAlchemy 2.0+ style with mapped_column
- Models in src/models/{domain}.py
- Migrations via Alembic

## Query Patterns
- Use async sessions for non-blocking IO
- Eager loading for N+1 prevention
- Parameterized queries always (no raw SQL interpolation)