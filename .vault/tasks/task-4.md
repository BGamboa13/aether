---
created_by: jarvis
date: '2026-04-09'
status: completed
task_id: 4
type: task
---

# Auth service + JWT utils + register/login/refresh endpoints

**Description**: Create src/app/utils/jwt.py: create_access_token(data, expires_delta), create_refresh_token(data, expires_delta), decode_token(token) using python-jose, raises HTTPException 401 on invalid/expired. Create src/app/schemas/auth.py: RegisterRequest(email, password), LoginRequest(email, password), TokenResponse(access_token, refresh_token, token_type), RefreshRequest(refresh_token). Create src/app/services/auth.py: register_user(db, req) — check email unique, hash password with passlib bcrypt, create User, create RefreshToken row, return tokens. login_user(db, req) — verify email+password, revoke old tokens, issue new tokens. refresh_tokens(db, req) — validate refresh_token row (not revoked, not expired), rotate tokens. Create src/app/dependencies/auth.py: get_current_user(token=***REDACTED*** db=Depends(get_db)) — decode JWT, load User from DB, raise 401 if inactive. Create src/app/routers/auth.py: POST /register, POST /login, POST /refresh. Wire in main.py: app.include_router(auth_router, prefix="/auth", tags=["auth"]).

## Result


## References
- [[2026-04-09]]