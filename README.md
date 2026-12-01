# Skill Gateway

MVP discovery gateway for **Nova FROTA (Agente Único)** combining a lightweight **SecondBrain graph** (Markdown/YAML in Git) with **SQLite FTS5/BM25** search, exposed over **MCP (stdio)**, **FastAPI (HTTP)**, and **Typer CLI (`skill-gw`)**.

## Golden Rule

Only two classes of knowledge belong in `skills/`:
1. **Proprietary / inaccessible context** (local systems, private architecture, brand voice invariants, internal tool playbooks).
2. **Human procedural SOPs** (deterministic execution order, concrete checklists, explicit verification gates).

Generic LLM persona prompts and fluff are rejected at validation time by `schema.py`.

## Architecture

- `secondbrain/`: Grounded graph nodes (`project`, `tech`, `tool`, `brand`, `decision`) covering **only** technologies actively used today.
- `skills/**/SKILL.md`: Procedural skills with canonical YAML frontmatter + structured SOP body.
- `src/skill_gateway/schema.py`: Pydantic v2 schemas (`SkillMeta`, `SecondBrainNode`) + anti-fluff procedural validator.
- `src/skill_gateway/indexer.py`: Builds `data/gateway.db` (`skills`, `nodes`, `edges`, `skills_fts` with `unicode61 remove_diacritics 2`, and `query_logs`).
- `src/skill_gateway/search.py`:
  - **Layer 1 (<15 ms)**: SecondBrain graph context expansion + `excludes_when` negative filter + deterministic project/domain/stack boost + FTS5 BM25 ranking. Returns max Top-5 compact candidates (<1,000 tokens) and logs every query to `query_logs`.
  - **Layer 2 (`DecisionRouter`)**: Interface ready for Jev (`JEV_ROUTING_MODE=off|shadow|active`, default `off`).
- `src/skill_gateway/mcp_server.py`: 3 compact stdio MCP tools (`skill_search`, `skill_load`, `kb_graph`).
- `src/skill_gateway/api.py`: FastAPI HTTP endpoints (`/health`, `/search`, `/skills/{id}`, `/graph/{entity_id}`, `/logs/recent`).

## Commands

```powershell
uv sync
uv run skill-gw validate
uv run skill-gw index
uv run skill-gw search "copy landing page" --project jotabe.ia.br
uv run skill-gw graph project:gometa --depth 1
uv run skill-gw serve-mcp
uv run skill-gw serve-http --port 8765
uv run pytest -q
```
