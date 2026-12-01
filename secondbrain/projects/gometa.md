---
id: project:gometa
kind: project
title: GoMeta
summary: Plataforma backend em Go (chi, pgx, asynq) com PostgreSQL e Redis, operada em Docker Swarm com Traefik.
tags: [go, chi, pgx, asynq, postgres, redis, docker-swarm, traefik, backend, release]
edges:
  - rel: uses_tech
    target: tech:go-backend
  - rel: uses_data
    target: tech:data-postgres-neon-redis-sqlite
  - rel: deployed_on
    target: tech:infra-swarm-traefik-n8n-hermes
  - rel: uses_tool
    target: tool:dev-tooling-graft-context-reticle
---
# GoMeta

- **Repositório:** `D:\jotabdev\gometa`
- **Stack principal:** Go 1.26 (`github.com/go-chi/chi/v5`, `github.com/jackc/pgx/v5`, `github.com/hibiken/asynq`, `github.com/redis/go-redis/v9`).
- **Infra e release:** Docker Swarm + Traefik; exige gate de segurança e rollback antes de publicar em produção.
