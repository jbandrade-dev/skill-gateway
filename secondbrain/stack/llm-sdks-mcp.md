---
id: tech:llm-sdks-mcp
kind: tech
title: SDKs de LLM e MCP no código (MCP SDK Python/TS, Anthropic, OpenAI, Vercel AI SDK)
summary: Bibliotecas de LLM usadas no código dos projetos - SDK oficial MCP em Python e TypeScript, Anthropic SDK (Go v2, Python, TS), OpenAI SDK, Vercel AI SDK 6 e Google ADK (lab).
tags: [camada-stack, mcp, modelcontextprotocol, anthropic-sdk, anthropic-sdk-go, openai-sdk, vercel-ai-sdk, ai-sdk, google-adk, llm, agents, sdk]
edges:
  - rel: used_by
    target: project:aios-homelab
  - rel: used_by
    target: project:frota
---
# SDKs de LLM e MCP

## Uso real (manifests lidos em 2026-12-10)

| SDK | Projetos | Status |
|---|---|---|
| `mcp` (Python, servidor stdio) | skill-gateway e seus worktrees, Lab, jbdevs | desenvolvimento; skill-gateway consumido por Hermes/Claude Code/Codex/Antigravity |
| `@modelcontextprotocol/sdk` (TS) | DSH, componentes_n8n, design-system, perfis-dark, JevTests | desenvolvimento/lab |
| `github.com/anthropics/anthropic-sdk-go/v2` | gometa, gometa-legal | desconhecido (GoMeta; última evidência 2026-11-14) |
| `anthropic` (Python) / `@anthropic-ai/sdk` (TS) | BuilderApp, portfolio-lab / DSH, bateria-agente | experimental (laboratório) |
| `openai` (Python/Node) | BuilderApp, DSH, design-system, wdi-* | experimental (laboratório) |
| `ai` + `@ai-sdk/*` (Vercel AI SDK 6.x) | design-system, wdi-*; agentic-inbox-ops é clone de terceiros | experimental |
| `google-adk` | Lab | experimental |

## Prática documentada (AIOS, out/2026 - arquitetura provisória, não regra permanente)

- No desenho do AIOS os apps chamam modelos pela chave virtual do LiteLLM (guardrail Presidio) ou pelo Hermes, não pelo provedor direto. Ver `project:aios-homelab`.

## Evidências

- Inventário `scripts/inventory_manifests.py` (2026-12-10), categorias `py`, `npm` e `go`.
- `D:\jotabdev\agentic-inbox-ops\package.json`, `D:\jotabdev\gometa\go.mod`, `D:\jotabdev\skill-gateway\pyproject.toml`.

## Incertezas

- Revisão atual da especificação MCP e versões atuais dos SDKs **não verificadas** (pesquisa pública bloqueada).
- Projetos marcados "lab" não foram auditados quanto a estarem ativos.
