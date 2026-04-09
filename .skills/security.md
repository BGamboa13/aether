---
id: python-fastapi:security:1
name: security
category: security
description: Security best practices and OWASP compliance
scope: [architect, code-reviewer, developer, security-reviewer]
trigger_keywords: [auth, authentication, authorization, cors, csrf, injection, owasp, password, secret, security, token, xss]
auto_invoke: true
version: 1
---

# Security Practices

## Input Validation
- Validate all user input at system boundaries
- Use schema validation (Pydantic, Zod, etc.)
- Never trust external data

## Authentication
- Use secure token storage
- Implement proper session management
- Rate limit auth endpoints

## Secrets
- Never hardcode secrets in source
- Use environment variables or secret manager
- Rotate compromised secrets immediately