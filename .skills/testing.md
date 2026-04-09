---
id: python-fastapi:testing:1
name: testing
category: testing
description: pytest testing patterns for aether
scope: [code-reviewer, developer, qa, tdd-guide]
trigger_keywords: [asyncio, coverage, fixture, mock, pytest, test]
auto_invoke: true
version: 1
---

# Testing — aether

## Frameworks
pytest, pytest-asyncio

## Patterns
- Shared fixtures in conftest.py
- Use pytest-asyncio for async tests
- Factory pattern for test data
- Parametrize for edge cases

## Coverage
- Target: 80%+ line coverage
- Run: `pytest --cov=src/ --cov-report=term-missing`