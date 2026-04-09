---
id: python-fastapi:ci-cd:1
name: ci-cd
category: ci-cd
description: CI/CD pipeline configuration and best practices
scope: [developer, doc-updater]
trigger_keywords: [build, cd, ci, deploy, github-actions, pipeline, workflow]
auto_invoke: false
version: 1
---

# CI/CD Practices

## Pipeline Stages
1. Lint and format check
2. Type checking
3. Unit tests
4. Integration tests
5. Build
6. Deploy (staging → production)

## Best Practices
- Fast feedback: lint and type checks first
- Parallel test execution where possible
- Cache dependencies between runs