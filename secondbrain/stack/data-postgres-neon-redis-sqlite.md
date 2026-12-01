---
id: tech:data-postgres-neon-redis-sqlite
kind: tech
title: Dados (PostgreSQL, Neon, Redis/Valkey, SQLite FTS5, RabbitMQ)
summary: Camada de persistência e mensageria com PostgreSQL/Neon, Redis/Valkey, SQLite FTS5/BM25 para índices locais e RabbitMQ.
tags: [postgres, neon, redis, valkey, sqlite, fts5, bm25, rabbitmq, database]
edges: []
---
# Dados e Mensageria

- **OLTP principal:** PostgreSQL local/Docker e Neon Postgres serverless.
- **Cache, locks e filas rápidas:** Redis / Valkey (usado por GoMeta/`asynq`, sessões e rate limit).
- **Busca local ultrarrápida (<15 ms):** SQLite com `FTS5` (`tokenize='unicode61 remove_diacritics 2'`) e ranking `bm25()`.
- **Mensageria desacoplada:** RabbitMQ para eventos entre serviços quando necessário.
