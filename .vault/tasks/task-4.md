---
created_by: jarvis
date: '2026-04-09'
status: completed
task_id: 4
type: task
---

# FastAPI dependencies: DB session + current-user injection

**Description**: CREATE `src/app/dependencies/db.py` — `get_db()` generator yielding `SessionLocal()` with finally-close. CREATE `src/app/dependencies/auth.py` — `get_current_user(token: ***REDACTED*** = Depends(oauth2_scheme), db: Session = Depends(get_db), settings: Settings = Depends(get_settings)) -> User`: decode JWT, load User from db, raise `401` if invalid/inactive. UPDATE `src/app/dependencies/__init__.py` to export `get_db` and `get_current_user`. Both dependencies consumed by routers in Task 5.

## Result


## References
- [[2026-04-09]]