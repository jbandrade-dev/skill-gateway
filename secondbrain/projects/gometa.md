---
id: project:gometa
kind: project
title: GoMeta (systemgo)
summary: Plataforma em Go (chi, pgx, asynq) com painel Next.js/Astro, PostgreSQL e Valkey/Redis, implantada como stack systemgo na VPS; última evidência (2026-11-14) mostrava piloto com uma função real ligada só para o cliente do Jota - estado atual desconhecido.
tags: [camada-projeto, desconhecido, piloto, go, chi, pgx, asynq, postgres, valkey, redis, nextjs, astro, xyflow, meta, docker-swarm, traefik, backend, release]
edges:
  - rel: uses_tech
    target: tech:go-backend
  - rel: uses_tech
    target: tech:web-next-astro-shadcn
  - rel: uses_data
    target: tech:data-postgres-neon-redis-sqlite
  - rel: deployed_on
    target: tech:infra-swarm-traefik-n8n-hermes
  - rel: tested_by
    target: tech:testing-quality-gates
  - rel: uses_tool
    target: tool:dev-tooling-graft-context-reticle
---
# GoMeta (`D:\jotabdev\gometa`)

## Estágio

- **Desconhecido hoje** (VPS não consultada). Última evidência, 2026-11-14: stack `systemgo` no ar com imagens do commit `ae422b6`; "Conectar com Meta" com conta real só para a conta do Jota; função `publicar` ligada só para o cliente do Jota com aprovação escrita; `responder`, `campanhas` e `automacoes` desligadas. O que entrou na `main` depois de `ae422b6` não estava no servidor.
- **Stack:** Go 1.26 (`chi/v5`, `pgx/v5`, `asynq`, `go-redis/v9`, `anthropic-sdk-go/v2`); web em Next.js 15.5.29 (`web/app`) e Astro 7.4 (`web/v3`) com `@xyflow/react` 12; testes Vitest 3.2 e Playwright 1.63.
- Publicação exige aprovação escrita do Jota para cada passo que muda o servidor (registrado no próprio doc).

## Evidências

- `D:\jotabdev\gometa\docs\vps-systemgo.md:1-15,34`.
- `D:\jotabdev\gometa\go.mod`, `web\app\package.json`, `web\v3\package.json`.

## Incertezas

- Muitas cópias `gometa-*` em `D:\jotabdev` (builds, críticas, legal, v3, tensis): não auditadas individualmente; a fonte considerada é `gometa`.
