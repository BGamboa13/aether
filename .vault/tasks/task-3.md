---
created_by: jarvis
date: '2026-04-09'
status: completed
task_id: 3
type: task
---

# FastAPI app factory + health router wired into main.py

**Description**: Create src/app/routers/health.py with GET /health returning {status: "ok", version: "1.0.0"}. Create src/app/main.py: define create_app() that instantiates FastAPI(title="Aether API"), calls app.include_router(health_router, prefix="/health", tags=["health"]), adds startup event to create tables (for dev). Expose app = create_app() at module level so uvicorn can find it. Wire: main.py imports and includes health_router.

## Result


## References
- [[2026-04-09]]