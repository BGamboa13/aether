---
created_by: jarvis
date: '2026-04-09'
status: completed
task_id: 5
type: task
---

# Routers + FastAPI app factory (entry point)

**Description**: CREATE `src/app/routers/health.py` — `GET /health` returns `{status: "ok", version: "0.1.0"}`. CREATE `src/app/routers/auth.py` — `POST /auth/register` (→ UserRead 201), `POST /auth/login` (→ Token), `POST /auth/refresh` (→ Token). CREATE `src/app/routers/users.py` — all require `Depends(get_current_user)`: `GET /users` (→ list[UserRead]), `GET /users/{id}` (→ UserRead), `PATCH /users/{id}` (→ UserRead), `DELETE /users/{id}` (→ 204). CREATE `src/app/main.py` — `create_app() -> FastAPI`: instantiate app, include all 3 routers with prefixes (`/api/v1`), add CORS middleware. Expose `app = create_app()` at module level for uvicorn. This is the execution entry point — every router is wired here.

## Result


## References
- [[2026-04-09]]