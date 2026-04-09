---
id: python-fastapi:error-handling:1
name: error-handling
category: conventions
description: Error handling patterns and best practices
scope: [architect, code-reviewer, developer]
trigger_keywords: [catch, error, exception, fallback, handling, retry, try]
auto_invoke: true
version: 1
---

# Error Handling

## Principles
- Handle errors explicitly at every level
- Provide user-friendly messages in UI-facing code
- Log detailed context server-side
- Never silently swallow errors

## Patterns
- Use typed/custom exceptions for domain errors
- Fail fast with clear messages at boundaries
- Graceful degradation for non-critical features