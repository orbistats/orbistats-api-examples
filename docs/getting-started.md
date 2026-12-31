# Getting started

## Learning path

1. Read the repository README and understand the contract-first rule.
2. Run the local tests; they use a mock transport and synthetic fixtures.
3. Read [authentication](authentication.md) and [API contract governance](api-contract-governance.md).
4. Select one product and inspect its current official Orbistats documentation.
5. Record method, route, auth, parameters, response fields, entitlements, and data rights.
6. Add a small adapter test using a sanitized approved fixture.
7. Only then enable a live request in a controlled environment.

## Local setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest
```

Windows PowerShell activation: `.venv\Scripts\Activate.ps1`.

## Environment

Copy `.env.example` to `.env` locally (never commit it). Set the exact API base URL and auth header name for the endpoint under test. Use a secret manager outside local development.
