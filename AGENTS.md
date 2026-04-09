# AGENTS.md — AI Skills Index

## Detected Stack
- **Primary**: generic
- **Frameworks**: none
- **Languages**: unknown
- **Testing**: unknown

## Available Skills

| Skill | Category | File | Description | Auto-Invoke |
|-------|----------|------|-------------|-------------|
| ci-cd | ci-cd | [.skills/ci-cd.md](./.skills/ci-cd.md) | CI/CD pipeline configuration and best practices | No |
| error-handling | conventions | [.skills/error-handling.md](./.skills/error-handling.md) | Error handling patterns and best practices | Yes |
| git-workflow | conventions | [.skills/git-workflow.md](./.skills/git-workflow.md) | Git workflow and conventional commits | No |
| security | security | [.skills/security.md](./.skills/security.md) | Security best practices and OWASP compliance | Yes |
| tdd | testing | [.skills/tdd.md](./.skills/tdd.md) | Test-driven development methodology | Yes |

## Auto-Invoke Table

| Action Keywords | Skill Triggered | Target Roles |
|----------------|-----------------|--------------|
| catch, error, exception, fallback, handling | error-handling | architect, code-reviewer, developer |
| auth, authentication, authorization, cors, csrf | security | architect, code-reviewer, developer, security-reviewer |
| coverage, red-green, tdd, test-driven, test-first | tdd | code-reviewer, developer, qa, tdd-guide |

## Role -> Skills Matrix

| Role | Skills |
|------|--------|
| architect | error-handling, security |
| build-error-resolver | - |
| code-reviewer | error-handling, security, tdd |
| codebase-scanner | - |
| csharp-reviewer | - |
| database-reviewer | - |
| developer | ci-cd, error-handling, git-workflow, security, tdd |
| devops-engineer | - |
| doc-updater | ci-cd, git-workflow |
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
| qa | tdd |
| rapid-prototyper | - |
| reality-checker | - |
| refactor-cleaner | - |
| reviewer | - |
| rust-reviewer | - |
| security-reviewer | security |
| svg-generator | - |
| tdd-guide | tdd |
| workflow-optimizer | - |
