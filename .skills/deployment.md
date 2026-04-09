---
id: python-fastapi:deployment:1
name: deployment
category: deployment
description: Docker and deployment configuration
scope: [developer, doc-updater]
trigger_keywords: [compose, container, deploy, docker, dockerfile, production]
auto_invoke: false
version: 1
---

# Deployment

## Docker
- Multi-stage Dockerfile for minimal image
- Use .dockerignore to exclude dev files
- Health check endpoint: /health

## Environment
- All config via environment variables
- Use .env.example as template
- Never commit .env files