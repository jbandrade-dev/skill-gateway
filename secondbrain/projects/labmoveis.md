---
id: project:labmoveis
kind: project
title: LabMóveis / Romaneio
summary: Romaneio determinístico de móveis planejados com dashboard Astro, motor decimal.js, Better Auth, PostgreSQL e integração n8n.
tags: [romaneio, skp, sketchup, moveis-planejados, astro, decimal-js, better-auth, postgres, n8n, sandbox]
edges:
  - rel: uses_tech
    target: tech:web-next-astro-shadcn
  - rel: uses_data
    target: tech:data-postgres-neon-redis-sqlite
  - rel: uses_infra
    target: tech:infra-swarm-traefik-n8n-hermes
---
# LabMóveis / Romaneio (`D:\jotabdev\romaneio`)

- **Produto:** Calculadora e romaneio determinístico de móveis planejados (origem da trajetória de 8 anos de marcenaria do João).
- **Stack:** Astro, `@astrojs/node`, Node >=22, `decimal.js`, `better-auth`, `pg` (PostgreSQL), `read-excel-file` / `write-excel-file`, fluxos n8n (`n8n/gerar-workflow.ts`).
- **Regras de domínio:** Cálculo de chapa, fita de borda, corte e exportação `.skp`/planilha devem rodar com precisão decimal determinística em sandbox antes de liberar lote.
