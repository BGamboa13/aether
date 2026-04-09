---
created_by: jarvis
date: '2026-04-09'
status: completed
task_id: 6
type: task
---

# Pytest test suite: fixtures, unit + integration tests, 80%+ coverage

**Description**: Create tests/conftest.py: override settings.DATABASE_URL to sqlite:///./test.db, create TestClient with lifespan that runs alembic upgrade head / downgrade base around session, provide db fixture and client fixture. Create tests/test_health.py: GET /health returns 200 + {status: "ok"}. Create tests/test_auth.py: register happy path, register duplicate email 409, login happy path (returns tokens), login wrong password 401, refresh valid token, refresh revoked token 401, refresh expired token 401. Create tests/test_users.py: GET /users unauthenticated 401, GET /users authenticated returns list, GET /users/me returns current user, GET /users/{id} returns user, PATCH /users/{id} updates fields, DELETE /users/{id} 204, GET /users/{id} after delete 404. Run pytest --cov and confirm ≥80%.

## Result


## References
- [[2026-04-09]]