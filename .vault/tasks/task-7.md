---
created_by: jarvis
date: '2026-04-09'
status: completed
task_id: 7
type: task
---

# GitHub Actions CI + Dockerfile + docker-compose

**Description**: CREATE `.github/workflows/ci.yml` — trigger on push/PR to main; jobs: `test` (python 3.11, install deps with `pip install -e ".[dev]"`, run `pytest --cov=app --cov-fail-under=80`), `lint` (ruff check src/ tests/). CREATE `Dockerfile` — multi-stage: builder installs deps, runtime stage copies src and runs `uvicorn app.main:app --host 0.0.0.0 --port 8000`. CREATE `docker-compose.yml` — services: `db` (postgres:16-alpine, healthcheck), `api` (build: ., env_file: .env, depends_on db with condition healthy, ports 8000:8000). CREATE `.env.example` update if needed with POSTGRES_* vars matching compose service name.

## Result


## References
- [[2026-04-09]]