---
title: Home
---

# FastAPI Starter

This repo demonstrates:

- A minimal **FastAPI** app
- **Pytest** unit tests
- **Docker** (multi-stage) where the `test` stage runs tests
- **GitHub Actions** CI
- A **Jekyll** site deployed to **GitHub Pages**

## API

- `GET /health` → `{ "status": "ok" }`

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
pytest -q
uvicorn app.main:app --reload
```
