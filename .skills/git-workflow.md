---
id: python-fastapi:git-workflow:1
name: git-workflow
category: conventions
description: Git workflow and conventional commits
scope: [developer, doc-updater, planner]
trigger_keywords: [branch, commit, git, merge, pr, pull-request, rebase]
auto_invoke: false
version: 1
---

# Git Workflow

## Commit Messages
- Format: `<type>: <description>`
- Types: feat, fix, refactor, docs, test, chore, perf, ci
- Keep subject under 72 characters

## Branch Strategy
- Feature branches from main: `feat/<name>`
- Bug fixes: `fix/<name>`
- Always rebase before merge

## Pull Requests
- Include summary of changes
- Reference related issues
- Add test plan