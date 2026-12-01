---
id: project:frota
kind: project
title: Nova FROTA (Skill Gateway + Agente Único)
summary: Arquitetura de Agente Único consumindo Skill Gateway (MCP + SecondBrain + SQLite FTS5/BM25) em Hermes, Claude Code, Codex e Antigravity.
tags: [frota, mcp, sqlite, fts5, bm25, python, uv, hermes, jev, governance]
edges:
  - rel: uses_tech
    target: tech:python-fastapi-uv
  - rel: uses_data
    target: tech:data-postgres-neon-redis-sqlite
  - rel: runs_on
    target: tech:infra-swarm-traefik-n8n-hermes
  - rel: uses_tool
    target: tool:dev-tooling-graft-context-reticle
---
# Nova FROTA (`D:\jotabdev\skill-gateway`)

- **Objetivo:** Substituir 250 personas genéricas por descoberta progressiva (`skill_search`, `skill_load`, `kb_graph`) com Regra de Ouro e telemetria `query_logs` para calibração da Camada 2 (Jev).
- **Clientes MCP:** Hermes, Claude Code, Codex e Antigravity.
