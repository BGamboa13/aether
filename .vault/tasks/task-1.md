---
created_by: jarvis
date: '2026-04-09'
status: completed
task_id: 1
type: task
---

# Project scaffold: pyproject.toml, directory structure, config, .env.example

**Description**: Create pyproject.toml with dependencies: fastapi, uvicorn[standard], sqlalchemy, alembic, pydantic-settings, python-jose[cryptography], passlib[bcrypt], psycopg2-binary, pytest, pytest-cov, httpx, pytest-asyncio. Create directory tree: src/app/{models,schemas,routers,services,dependencies,utils}/__init__.py, tests/, alembic/versions/. Create src/app/config.py using pydantic-settings BaseSettings with fields: DATABASE_URL, SECRET_KEY, ALGORITHM="HS256", ACCESS_TOKEN_EXPIRE_MINUTES=30, REFRESH_TOKEN_EXPIRE_DAYS=7. Create .env.example. Add [tool.pytest.ini_options] with testpaths=["tests"] and --cov=src/app --cov-report=term-missing --cov-fail-under=80 in pyproject.toml.

## Result


## References
- [[2026-04-09]]