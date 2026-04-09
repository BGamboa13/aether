---
created_by: jarvis
date: '2026-04-09'
status: completed
task_id: 5
type: task
---

# User CRUD router: list, get, update, delete — all protected by get_current_user

**Description**: Create src/app/schemas/user.py: UserOut(id, email, is_active, is_superuser, created_at), UserUpdate(email?, is_active?, is_superuser?). Create src/app/services/user.py: get_users(db, skip, limit), get_user(db, user_id), update_user(db, user_id, data) — returns new copy, never mutates, raises 404 if not found, delete_user(db, user_id). Create src/app/routers/users.py: GET /users (list, paginated skip/limit), GET /users/me (current user from dependency), GET /users/{user_id}, PATCH /users/{user_id}, DELETE /users/{user_id}. All routes use Depends(get_current_user). Wire in main.py: app.include_router(users_router, prefix="/users", tags=["users"]).

## Result


## References
- [[2026-04-09]]