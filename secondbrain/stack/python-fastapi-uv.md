---
id: tech:python-fastapi-uv
kind: tech
title: Python 3.12 + uv + FastAPI + Pydantic v2 (coleta com httpx, Playwright, Trafilatura)
summary: Runtime Python 3.12 gerenciado por uv com FastAPI, Uvicorn, Pydantic v2, asyncpg/psycopg, httpx, tenacity, Playwright e Trafilatura; Scrapling é consumido como serviço MCP, não como dependência.
tags: [camada-stack, python, python-3.12, uv, fastapi, uvicorn, pydantic, typer, asyncpg, psycopg, httpx, tenacity, playwright, trafilatura, phonenumbers, tldextract, spacy, pytest, ruff, mcp]
edges:
  - rel: persists_in
    target: tech:data-postgres-neon-redis-sqlite
  - rel: tested_by
    target: tech:testing-quality-gates
  - rel: uses_sdk
    target: tech:llm-sdks-mcp
  - rel: used_by
    target: project:aios-homelab
---
# Python 3.12 (`uv`, `FastAPI`, `Pydantic v2`)

## Stack consolidado (manifests de 2026-12-10)

- **Ambiente:** `uv` (`uv sync`, `uv run`, `pyproject.toml`), `requires-python >=3.12` (frameworks, skill-gateway) ou `==3.12.*` (hermes-production); imagem base `ghcr.io/astral-sh/uv` em 4 projetos.
- **APIs e contratos:** FastAPI + Uvicorn + Pydantic 2 (+ `pydantic-settings`), CLI com Typer.
- **Coleta e parsing:** `httpx` + `tenacity`, `playwright`, `trafilatura`, `phonenumbers`, `tldextract`, `python-slugify`.
- **PII/NLP:** `presidio-analyzer`/`presidio-anonymizer` + `spacy` com `pt-core-news-sm` (hermes-production).
- **Testes:** `pytest`, `pytest-asyncio`, `respx`, `ruff`.

## Status (auditoria 2026-12-10)

- **Desenvolvimento:** skill-gateway (este repo), frameworks (pipeline de captação), hermes-production (local, não implantado), AIOS/Homelab (kb, prospect, frota-mcp).
- **Serviços Python implantados no homelab** (kb, prospect, frota-mcp): status **desconhecido**; última evidência 2026-10-22/28 (SSH bloqueado).

## Correção desta auditoria

- O nó antigo dizia que `frameworks` usa **Scrapling** como dependência: **não há `scrapling` em nenhum manifest** do frameworks. Scrapling 0.4.15 aparece como serviço MCP no homelab (`project:aios-homelab`) e no `hermes-local`.

## Evidências

- `D:\jotabdev\frameworks\pyproject.toml`, `D:\jotabdev\skill-gateway\pyproject.toml`, `D:\jotabdev\hermes-production\pyproject.toml`.
- `D:\jotabdev\Lab\HOMELAB\stacks\scrapling.yaml` (`image:` Scrapling 0.4.15) e README de stacks (mtime 2026-10-28).
- Inventário 2026-12-10: fastapi/pydantic/httpx/uvicorn em 10 projetos, pytest em 13.

## Incertezas

- Fase de suporte do Python 3.12 e versões upstream de FastAPI/Pydantic/uv **não verificadas** (pesquisa pública bloqueada).
