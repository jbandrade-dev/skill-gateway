---
id: project:crm
kind: project
title: CRM Imobiliário (imob-crm-preview)
summary: Aplicação web Next.js 15 App Router + React 19 + Tailwind/shadcn + Zod + PostgreSQL com system packs (imob-exemplo).
tags: [nextjs, react, tailwind, shadcn, zod, postgres, crm, imobiliaria]
edges:
  - rel: uses_tech
    target: tech:web-next-astro-shadcn
  - rel: uses_data
    target: tech:data-postgres-neon-redis-sqlite
  - rel: deployed_on
    target: tech:infra-swarm-traefik-n8n-hermes
  - rel: uses_tool
    target: tool:dev-tooling-graft-context-reticle
---
# CRM Imobiliário (`D:\jotabdev\crm`)

- **Stack:** Next.js 15 App Router, React 19, Radix/shadcn/ui, Tailwind, Zod, `pg` (PostgreSQL), `nuqs`.
- **Checks de build:** `checar-tailwind.mjs`, `use-pack.mjs`, `tsc --noEmit`, `test:pg:isolated`, `smoke:ui:chrome`.
