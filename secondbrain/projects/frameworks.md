---
id: project:frameworks
kind: project
title: Frameworks (Captação e Qualificação B2B)
summary: Monorepo Python 3.12 (uv, FastAPI, asyncpg, Pydantic v2, Playwright, Trafilatura, Scrapling) para prospecção e qualificação B2B.
tags: [python, uv, fastapi, asyncpg, pydantic, playwright, trafilatura, scrapling, b2b, prospect]
edges:
  - rel: uses_tech
    target: tech:python-fastapi-uv
  - rel: uses_data
    target: tech:data-postgres-neon-redis-sqlite
  - rel: uses_tool
    target: tool:dev-tooling-graft-context-reticle
---
# Frameworks — Pipeline B2B (Captação + Qualificação)

- **Repositório:** `D:\jotabdev\frameworks` (`leadgen-frameworks`)
- **Módulos:** `core`, `captacao`, `qualificacao`.
- **Stack:** Python 3.12, `uv`, `FastAPI`, `uvicorn`, `asyncpg`, `Pydantic>=2`, `httpx`, `tenacity`, `playwright`, `trafilatura`, `phonenumbers`, `tldextract`, `Scrapling`.
- **Uso:** Raspagem determinística de sites, extração de texto/contatos e qualificação de leads B2B antes de envio comercial.
