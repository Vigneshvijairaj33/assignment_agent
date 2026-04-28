# Testing Guide

## Overview

This directory contains tests for the MCP Smart Productivity Agent.

## Test Structure

```
tests/
├── test_api.py           # API endpoint tests
├── test_agents.py        # Agent workflow tests
├── test_rag.py          # RAG system tests
├── test_services.py     # Service layer tests
└── test_tools.py        # MCP tool tests
```

## Running Tests

### All Tests
```bash
pytest tests/
```

### Specific Test File
```bash
pytest tests/test_api.py
```

### With Coverage
```bash
pytest --cov=backend tests/
```

### Verbose Output
```bash
pytest -v tests/
```

## Test Categories

### 1. Unit Tests
Test individual components in isolation.

### 2. Integration Tests
Test component interactions.

### 3. End-to-End Tests
Test complete workflows.

## Writing Tests

### Example Test

```python
import pytest
from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
```

## Test Requirements

Install test dependencies:
```bash
pip install pytest pytest-cov pytest-asyncio httpx
```

## Continuous Integration

Tests should run automatically on:
- Pull requests
- Main branch commits
- Before deployment
