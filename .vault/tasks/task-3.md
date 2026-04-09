---
created_by: jarvis
date: '2026-04-09'
status: completed
task_id: 3
type: task
---

# Auth service + User CRUD service

**Description**: CREATE `src/app/services/auth_service.py` — class `AuthService` with injected `Session`. Methods: `register(data: UserCreate) -> User` (check email unique, hash password, persist User), `login(email, password) -> Token` (verify password, create access+refresh tokens, persist RefreshToken row), `refresh(refresh_token: ***REDACTED*** -> Token` (validate token not revoked/expired, decode sub, revoke old token, issue new pair). CREATE `src/app/services/user_service.py` — class `UserService` with injected `Session`. Methods: `get_all(skip, limit) -> list[User]`, `get_by_id(id: UUID) -> User`, `update(id: UUID, data: UserUpdate) -> User`, `delete(id: UUID) -> None`. Raise `HTTPException(404)` for not-found. UPDATE `src/app/services/__init__.py` to export both. Services are consumed by routers in Task 5.

## Result


## References
- [[2026-04-09]]