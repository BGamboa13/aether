---
id: python-fastapi:api-patterns:1
name: api-patterns
category: api-patterns
description: FastAPI endpoint design and schema patterns
scope: [architect, code-reviewer, developer, tdd-guide]
trigger_keywords: [api, endpoint, handler, pydantic, request, response, route, schema]
auto_invoke: true
version: 1
---

# API Patterns — FastAPI

## Endpoint Structure
- Routes in src/routes/{domain}.py
- Schemas in src/schemas/{domain}.py
- Services in src/services/{domain}.py

## Response Format
- Always use Pydantic response models
- Use HTTPException for errors with detail messages
- 201 for created, 204 for deleted, 200 for reads/updates

## Request Validation
- Use Pydantic BaseModel for request bodies
- Path params for resource IDs
- Query params for filtering/pagination