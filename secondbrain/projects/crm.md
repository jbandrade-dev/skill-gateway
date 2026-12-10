---
id: project:crm
kind: project
title: CRM Imobiliário (imob-crm-preview)
summary: Preview isolado em desenvolvimento (dados sintéticos, sem login nem banco no app, proibido publicar) em Next.js 15.5 App Router, React 19, Tailwind 4/shadcn e Zod 4, com system packs (imob-exemplo); `pg` só em testes isolados.
tags: [camada-projeto, desenvolvimento, nextjs, react, tailwind, shadcn, zod, postgres, crm, imobiliaria]
edges:
  - rel: uses_tech
    target: tech:web-next-astro-shadcn
  - rel: uses_data
    target: tech:data-postgres-neon-redis-sqlite
  - rel: tested_by
    target: tech:testing-quality-gates
  - rel: uses_tool
    target: tool:dev-tooling-graft-context-reticle
---
# CRM Imobiliário (`D:\jotabdev\crm`)

## Estágio

- **Desenvolvimento** - "não é produto homologado"; sem login, banco, rotas de escrita, chamadas externas ou segredos; "nunca publique este preview". A aresta antiga `deployed_on` infra foi removida.
- **Stack:** Next.js 15.5.29, React 19.2.4, Tailwind 4.3, Zod 4.6.7, `nuqs`, Reticle; `pg` 8.23 aparece no package para o teste `test:pg:isolated`.
- **Checks de build:** `checar-tailwind.mjs`, `use-pack.mjs`, `tsc --noEmit`, `test:pg:isolated`, `smoke:ui:chrome` (herdado do nó anterior).

## Evidências

- `D:\jotabdev\crm\README.md:3,14`; `D:\jotabdev\crm\package.json`.

## Incertezas

- Data do README não registrada. O README cita "F06" (provável fase do pack imobiliário do AIOS) - relação não confirmada.
