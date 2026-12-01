# AGENTS.md — skill-gateway

## Purpose

`skill-gateway` is the central skill and SecondBrain discovery service for Nova FROTA, consumed by Hermes, Claude Code, Codex, and Antigravity.

## Golden Rule (Non-Negotiable)

- **No generic fluff or personas**: Never add "You are an expert..." skills. Every `SKILL.md` MUST contain actionable procedural steps, checklists, or explicit verification gates.
- **No speculative stack**: `secondbrain/` nodes must document only technologies, projects, tools, and brand rules actually used in `D:\jotabdev`.
- **Keep MCP payload compact**: `skill_search` returns at most 5 compact candidates (<1,000 tokens total). Load full SOPs lazily via `skill_load`.

## Standard Workflow

1. Edit or add files in `skills/**/SKILL.md` or `secondbrain/**/*.md`.
2. Run `uv run skill-gw validate` to verify schemas and the anti-fluff gate.
3. Run `uv run skill-gw index` to refresh `data/gateway.db` (preserves `query_logs`).
4. Run `uv run pytest -q` before committing.

## Environment Variables

- `SKILL_GATEWAY_ROOT`: Override repository root path (defaults to auto-detected repo root / cwd).
- `SKILL_GATEWAY_DB`: Override SQLite database path (defaults to `<root>/data/gateway.db`).
- `JEV_ROUTING_MODE`: Layer 2 routing mode: `off` (default), `shadow`, or `active`.
