---
id: tech:web-next-astro-shadcn
kind: tech
title: Web Frontend (Next.js 15/16, Astro 7, React 19, Tailwind 4, shadcn/ui, Zod 4, Better Auth, nuqs)
summary: Stack web em Node/TypeScript - Next.js App Router (15.5 em crm e gometa, 16.x nos projetos mais novos), Astro 7.4, React 19.2, Tailwind 4.3, shadcn/ui (Radix), Zod 4, Better Auth 1.7, nuqs, React Flow (@xyflow) e three.js.
tags: [camada-stack, node, typescript, nextjs, astro, react, tailwind, shadcn, radix, zod, better-auth, nuqs, xyflow, react-flow, threejs, vite, drizzle, frontend]
edges:
  - rel: persists_in
    target: tech:data-postgres-neon-redis-sqlite
  - rel: tested_by
    target: tech:testing-quality-gates
  - rel: uses_sdk
    target: tech:llm-sdks-mcp
---
# Web Frontend & Fullstack TS

## Versões em uso (manifests lidos em 2026-12-10)

| Peça | Versões encontradas | Onde |
|---|---|---|
| Next.js | 15.5.29 | crm, gometa/web/app |
| Next.js | 16.2–16.4 | design-system (portal, site), joaoandrade.com, Gabinete/Reimont CRM |
| Astro + `@astrojs/node` | 7.4.12 / 11.1.x | romaneio, gometa/web/v3, jbandrade.com |
| React | 19.2.x (19.3 em canvas-infinity) | quase todos |
| Tailwind CSS | 4.3.x (3.4 só em upstream vendorizado) | 28 projetos |
| Zod | 4.4–4.6 (3.25 no clone agentic-inbox-ops) | 26 projetos |
| TypeScript | 5.8–5.9 (7.0 em canvas-infinity) | 34 projetos |
| Better Auth | 1.7.x | romaneio, design-system/portal, joaoandrade.com |
| nuqs | presente | crm, design-system |
| @xyflow/react | 12.12 | gometa (web/app e v3), canvas-infinity |
| three.js | 0.185–0.187 | jbandrade.com, joaoandrade.com |
| Vite | 6.3–8.3 | 16 projetos |

## Status

- **Stack consolidado** (presença em manifests; não prova operação): Next.js + React 19 + Tailwind 4 + Zod; Astro para sites; Better Auth onde há login.
- **Desenvolvimento:** linha Next 16 nos projetos mais novos; crm e gometa ainda em Next 15.5. Status de operação de cada app fica nos nós `project:*`.
- **Experimental:** TypeScript 7.0 e Electron 45 (canvas-infinity, Infoprodutos) - desktop, não web.
- **Laboratório / clones:** agentic-inbox-ops (Zod 3.25, Hono) é upstream de terceiros.

## Evidências

- `D:\jotabdev\crm\package.json`, `D:\jotabdev\gometa\web\app\package.json`, `D:\jotabdev\romaneio\package.json`, `D:\jotabdev\design-system\apps\portal\package.json`, `D:\jotabdev\joaoandrade.com\apps\web\package.json`, `D:\jotabdev\agentic-inbox-ops\package.json`, `D:\jotabdev\canvas-infinity\package.json`.
- Inventário agregado `scripts/inventory_manifests.py` (2026-12-10): contagens por projeto da coluna "Onde".

## Incertezas

- Se Next.js 15.x ainda recebe correções de segurança em 2026-12 **não foi verificado** (pesquisa pública bloqueada). Recomendação: tratar crm e gometa como candidatos a upgrade para 16.x após checar a política oficial.
- Versões upstream mais recentes de todas as peças **não verificadas**.
