---
created_by: jarvis
date: '2026-04-09'
status: completed
task_id: 2
type: task
---

# Pydantic schemas + JWT/password utilities

**Description**: CREATE `src/app/schemas/user.py` — `UserCreate` (email, password), `UserUpdate` (email?, is_active?), `UserRead` (id, email, is_active, created_at; `model_config = ConfigDict(from_attributes=True)`). CREATE `src/app/schemas/token.py` — `Token` (access_token, refresh_token, token_type), `TokenPayload` (sub: str, exp: int). CREATE `src/app/utils/password.py` — `hash_password(plain: str) -> str` using `passlib CryptContext(bcrypt)`, `verify_password(plain, hashed) -> bool`. CREATE `src/app/utils/jwt.py` — `create_access_token(subject: str, settings: Settings) -> str`, `create_refresh_token(subject: str, settings: Settings) -> str` (both using `python-jose`), `decode_token(token: ***REDACTED*** settings: Settings) -> TokenPayload`. All utils consumed by AuthService in Task 3.

## Result


## References
- [[2026-04-09]]