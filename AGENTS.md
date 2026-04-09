# AGENTS.md — AI Skills Index

## Detected Stack
- **Primary**: python-fastapi
- **Frameworks**: fastapi
- **Languages**: python
- **Testing**: pytest, pytest-asyncio

## Available Skills

| Skill | Category | File | Description | Auto-Invoke |
|-------|----------|------|-------------|-------------|
| ci-cd | ci-cd | [.skills/ci-cd.md](./.skills/ci-cd.md) | CI/CD pipeline configuration and best practices | No |
| error-handling | conventions | [.skills/error-handling.md](./.skills/error-handling.md) | Error handling patterns and best practices | Yes |
| git-workflow | conventions | [.skills/git-workflow.md](./.skills/git-workflow.md) | Git workflow and conventional commits | No |
| security | security | [.skills/security.md](./.skills/security.md) | Security best practices and OWASP compliance | Yes |
| tdd | testing | [.skills/tdd.md](./.skills/tdd.md) | Test-driven development methodology | Yes |
| api-patterns | api-patterns | [.skills/api-patterns.md](./.skills/api-patterns.md) | FastAPI endpoint design and schema patterns | Yes |
| architecture | architecture | [.skills/architecture.md](./.skills/architecture.md) | FastAPI project structure and patterns for aether | Yes |
| database | database | [.skills/database.md](./.skills/database.md) | SQLAlchemy and database patterns | Yes |
| deployment | deployment | [.skills/deployment.md](./.skills/deployment.md) | Docker and deployment configuration | No |
| testing | testing | [.skills/testing.md](./.skills/testing.md) | pytest testing patterns for aether | Yes |

## Auto-Invoke Table

| Action Keywords | Skill Triggered | Target Roles |
|----------------|-----------------|--------------|
| catch, error, exception, fallback, handling | error-handling | architect, code-reviewer, developer |
| auth, authentication, authorization, cors, csrf | security | architect, code-reviewer, developer, security-reviewer |
| coverage, red-green, tdd, test-driven, test-first | tdd | code-reviewer, developer, qa, tdd-guide |
| api, endpoint, handler, pydantic, request | api-patterns | architect, code-reviewer, developer, tdd-guide |
| architecture, fastapi, layer, module, organize | architecture | architect, code-reviewer, developer |
| alembic, database, migration, model, orm | database | architect, database-reviewer, developer |
| asyncio, coverage, fixture, mock, pytest | testing | code-reviewer, developer, qa, tdd-guide |

## Role -> Skills Matrix

| Role | Skills |
|------|--------|
| architect | error-handling, security, api-patterns, architecture, database |
| build-error-resolver | - |
| code-reviewer | error-handling, security, tdd, api-patterns, architecture, testing |
| codebase-scanner | - |
| csharp-reviewer | - |
| database-reviewer | database |
| developer | ci-cd, error-handling, git-workflow, security, tdd, api-patterns, architecture, database, deployment, testing |
| devops-engineer | - |
| doc-updater | ci-cd, git-workflow, deployment |
| e2e-runner | - |
| frontend-reviewer | - |
| go-build-resolver | - |
| go-reviewer | - |
| java-reviewer | - |
| mobile-developer | - |
| perf-benchmarker | - |
| planner | git-workflow |
| policeman | - |
| python-reviewer | - |
| qa | tdd, testing |
| rapid-prototyper | - |
| reality-checker | - |
| refactor-cleaner | - |
| reviewer | - |
| rust-reviewer | - |
| security-reviewer | security |
| svg-generator | - |
| tdd-guide | tdd, api-patterns, testing |
| workflow-optimizer | - |
