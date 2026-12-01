---
id: tech:python-fastapi-uv
kind: tech
title: Python 3.12 + uv + FastAPI + Scrapling
summary: Runtime Python 3.12 gerenciado por uv com FastAPI, Pydantic v2, asyncpg, httpx, Playwright, Trafilatura e Scrapling.
tags: [python, uv, fastapi, pydantic, asyncpg, httpx, scrapling, playwright, trafilatura, mcp]
edges:
  - rel: persists_in
    target: tech:data-postgres-neon-redis-sqlite
---
# Python 3.12 (`uv`, `FastAPI`, `Pydantic v2`, `Scrapling`)

- **Ambiente e dependências:** `uv` (`uv sync`, `uv run`, `pyproject.toml`) com Python 3.12.
- **APIs e contratos:** FastAPI + Uvicorn + Pydantic >=2 com validação estrita na entrada e saída.
- **Coleta e parsing:** `httpx`, `Scrapling`, `Playwright` e `Trafilatura` para extração resiliente de sites B2B.
