---
id: tech:go-backend
kind: tech
title: Go Backend (chi, pgx, asynq)
summary: Stack de serviços backend em Go 1.26 com roteador chi/v5, driver pgx/v5 para PostgreSQL e filas assíncronas asynq sobre Redis.
tags: [go, golang, chi, pgx, asynq, backend, api, workers]
edges:
  - rel: persists_in
    target: tech:data-postgres-neon-redis-sqlite
---
# Go Backend (`chi`, `pgx`, `asynq`)

- **Roteamento HTTP:** `github.com/go-chi/chi/v5` com middlewares explícitos de timeout, request-id e auth.
- **Banco de dados:** `github.com/jackc/pgx/v5` (`pgxpool`) com queries parametrizadas e migrations versionadas.
- **Filas e agendamento:** `github.com/hibiken/asynq` apoiado em `go-redis/v9` para jobs idempotentes.
