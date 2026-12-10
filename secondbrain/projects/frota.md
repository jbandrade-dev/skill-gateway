---
id: project:frota
kind: project
title: Nova FROTA (Skill Gateway + Agente Único)
summary: Skill Gateway em desenvolvimento - descoberta progressiva de skills e SecondBrain por MCP stdio, FastAPI e CLI com SQLite FTS5/BM25 - consumido por Hermes, Claude Code, Codex e Antigravity dentro do projeto AIOS/Homelab.
tags: [camada-projeto, desenvolvimento, frota, skill-gateway, mcp, sqlite, fts5, bm25, python, uv, hermes, governance]
edges:
  - rel: uses_tech
    target: tech:python-fastapi-uv
  - rel: uses_data
    target: tech:data-postgres-neon-redis-sqlite
  - rel: uses_sdk
    target: tech:llm-sdks-mcp
  - rel: part_of
    target: project:aios-homelab
  - rel: uses_tool
    target: tool:dev-tooling-graft-context-reticle
---
# Nova FROTA / Skill Gateway (`D:\jotabdev\skill-gateway`)

## Estágio

- **Desenvolvimento** (proprietário, 2026-12-10). README do repo descreve o gateway como MVP.
- Descoberta progressiva (`skill_search`, `skill_load`, `kb_graph`), Regra de Ouro anti-persona e telemetria `query_logs`.
- **Roteamento de camada 2:** o código tem `JEV_ROUTING_MODE=off|shadow|active` (padrão `off`). Na arquitetura em planejamento o Jev está sendo substituído pela **Decisions API Luna** - **planejado**, não operacional (proprietário, 2026-12-10).

## Evidências

- `D:\jotabdev\skill-gateway\README.md:3`, `AGENTS.md` (variáveis de ambiente) deste repositório.
- `D:\jotabdev\skill-gateway\pyproject.toml` (`mcp`, `fastapi`, `typer`, `pydantic`, Python >=3.12).

## Incertezas

- Quais clientes MCP já consomem o gateway em rotina não foi medido (o `query_logs` local não foi lido).
