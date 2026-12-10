---
id: project:frameworks
kind: project
title: Frameworks (Captação e Qualificação B2B)
summary: Monorepo Python 3.12 em desenvolvimento (uv, FastAPI, asyncpg, Pydantic v2, Playwright, Trafilatura) para prospecção e qualificação B2B, com Neon declarado como banco.
tags: [camada-projeto, desenvolvimento, python, uv, fastapi, asyncpg, pydantic, playwright, trafilatura, neon, b2b, prospect]
edges:
  - rel: uses_tech
    target: tech:python-fastapi-uv
  - rel: uses_data
    target: tech:data-postgres-neon-redis-sqlite
  - rel: tested_by
    target: tech:testing-quality-gates
  - rel: uses_tool
    target: tool:dev-tooling-graft-context-reticle
---
# Frameworks - Pipeline B2B (`D:\jotabdev\frameworks`)

## Estágio

- **Desenvolvimento** (README sem data de deploy).
- **Módulos:** `core`, `captacao`, `qualificacao`.
- **Stack (pyproject):** Python >=3.12, `uv`, FastAPI, Uvicorn, asyncpg, Pydantic 2 + pydantic-settings, httpx, tenacity, playwright, trafilatura, phonenumbers, tldextract, python-slugify; testes pytest/pytest-asyncio/respx/ruff.

## Correção desta auditoria

- O nó antigo listava **Scrapling** como dependência: não há `scrapling` nos manifests do frameworks.

## Evidências

- `D:\jotabdev\frameworks\pyproject.toml`; `D:\jotabdev\frameworks\README.md:3-4,12` (Neon).

## Incertezas

- Relação com o serviço `prospect` do homelab (captação, fase 1 em avaliação em 2026-10-17) não confirmada no código.
