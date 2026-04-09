---
id: python-fastapi:architecture:1
name: architecture
category: architecture
description: FastAPI project structure and patterns for aether
scope: [architect, code-reviewer, developer]
trigger_keywords: [architecture, fastapi, layer, module, organize, structure]
auto_invoke: true
version: 1
---

# Architecture — aether (FastAPI)

## Project Structure
📄 AGENTS.md
📄 CLAUDE.md
📄 README.md
📁 alembic
📄 pyproject.toml
📁 src
📁 tests

## Layer Model
- **Routes** (src/routes/): HTTP endpoint definitions
- **Schemas** (src/schemas/): Pydantic request/response models
- **Services** (src/services/): Business logic
- **Models** (src/models/): ORM/data models

## Conventions
- Snake case for all Python identifiers
- Type hints on all public functions
- Pydantic schemas for all API boundaries