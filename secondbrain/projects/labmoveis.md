---
id: project:labmoveis
kind: project
title: LabMóveis / Romaneio
summary: Romaneio determinístico de móveis planejados em desenvolvimento local - Astro 7 com @astrojs/node, decimal.js, Better Auth, PostgreSQL em Docker e geração de fluxos n8n.
tags: [camada-projeto, desenvolvimento, romaneio, skp, sketchup, moveis-planejados, astro, decimal-js, better-auth, postgres, n8n, sandbox]
edges:
  - rel: uses_tech
    target: tech:web-next-astro-shadcn
  - rel: uses_data
    target: tech:data-postgres-neon-redis-sqlite
  - rel: uses_infra
    target: tech:infra-swarm-traefik-n8n-hermes
---
# LabMóveis / Romaneio (`D:\jotabdev\romaneio`)

## Estágio

- **Desenvolvimento local** (dashboard, n8n e Postgres em Docker na máquina local; última evidência 2026-11-13/14).
- **Stack:** Astro 7.4, `@astrojs/node` 11.1, Node >=22, `decimal.js`, Better Auth 1.7, `pg` 8.23, `read-excel-file`/`write-excel-file`, fluxos n8n (`n8n/gerar-workflow.ts`).
- **Domínio:** cálculo de chapa, fita de borda, corte e exportação `.skp`/planilha com precisão decimal determinística.

## Evidências

- `D:\jotabdev\romaneio\HANDOFF.md:43,53`; `D:\jotabdev\romaneio\package.json`.

## Incertezas

- A aresta `uses_infra` reflete a integração planejada com n8n; nenhum deploy encontrado.
