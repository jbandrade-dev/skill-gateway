---
id: tech:data-postgres-neon-redis-sqlite
kind: tech
title: Dados (PostgreSQL 17 + pgvector, PgBouncer, Redis 8, SQLite FTS5, RabbitMQ, Valkey, Neon)
summary: Persistência usada de fato - PostgreSQL 17 com pgvector 0.8.7 (homelab/AIOS), PgBouncer, Redis 8.8, SQLite FTS5 nos índices locais, drivers pgx/asyncpg/psycopg/pg e Drizzle; Valkey só na stack do GoMeta, Neon só no pipeline frameworks; estado ao vivo dos bancos de servidor desconhecido.
tags: [camada-stack, camada-infra, postgres, postgresql-17, pgvector, pgbouncer, redis, valkey, sqlite, fts5, bm25, rabbitmq, garage, s3, backup, pgbackweb, neon, drizzle, asyncpg, psycopg, pgx, database]
edges:
  - rel: runs_on
    target: tech:infra-swarm-traefik-n8n-hermes
---
# Dados e Mensageria

## Stack consolidado (uso em código, manifests lidos em 2026-12-10)

- **PostgreSQL** é o banco padrão: Go `jackc/pgx/v5` (14 módulos), Python `asyncpg` (6 projetos) e `psycopg`/`psycopg-pool`, Node `pg` 8.23 (13 projetos), Drizzle ORM 0.45 (joaoandrade.com; também no clone agentic-inbox-ops). Prisma só em clones/labs.
- **pgvector** para embeddings (imagem `pgvector/pgvector` em 6 projetos; kb do AIOS).
- **Redis** (go-redis v9 + asynq no GoMeta; `ioredis` em labs). **Valkey** só nos compose do GoMeta.
- **SQLite FTS5** `unicode61 remove_diacritics 2` + `bm25()` neste skill-gateway (desenvolvimento).
- **RabbitMQ** via `pika` em hermes-production (desenvolvimento) e no plano do AIOS.

## Infraestrutura de dados (sem verificação ao vivo - SSH bloqueado)

| Componente | Última evidência | O que dizia | Status hoje |
|---|---|---|---|
| `postgres_prod` = `pgvector/pgvector:0.8.7-pg17-trixie` | 2026-10-28 | VPS, um banco/role por app | desconhecido |
| PgBouncer v1.24 (transaction; Chatwoot em session) | 2026-10-28 | VPS | desconhecido |
| Redis 8.8.3 (prod e homelab) | 2026-10-28 | filas n8n, cache LiteLLM, GlitchTip, asynq | desconhecido |
| Stack `systemgo` com PostgreSQL e Valkey próprios | 2026-11-14 | no ar na VPS (piloto GoMeta) | desconhecido |
| RabbitMQ 4.3.6-management | 2026-10-28 | desktop | desconhecido (interno) |
| Garage v2.4.1 (S3) + PG Back Web 0.5.2 | 2026-10-28 | backups local/Garage/B2; PG Back Web preso ao note, mudança pendente | desconhecido |
| Postgres 17.11 + pgvector 0.8.7 em testes do AIOS | 2026-10-21 | usado nos testes reais do pack | desenvolvimento |
| Neon | sem data | banco declarado do pipeline `frameworks` | desenvolvimento |
| PostGIS | inventário | só em Gabinete | experimental |

## Evidências

- `D:\jotabdev\Lab\HOMELAB\stacks\README.md` (mtime 2026-10-28) e linhas `image:` de `{postgres_prod,pgbouncer,redis_prod,rabbitmq,garage,pgbackweb}.yaml`.
- `D:\jotabdev\Lab\HOMELAB\aios\STATE.md:15` (PostgreSQL 17.11/pgvector 0.8.7, 2026-10-21).
- `D:\jotabdev\gometa\docs\vps-systemgo.md:5,34` (2026-11-14).
- `D:\jotabdev\frameworks\README.md:4,12` (Neon).
- Inventário `scripts/inventory_manifests.py` (2026-12-10).

## Incertezas

- Neon sem pacote `@neondatabase/*`: acesso via Postgres padrão; não há evidência de uso em produção. A pasta `gometa-audit-neon-20261129` não foi lida.
- Versão de Postgres/Valkey da stack `systemgo` vem de arquivo `*.example.yml`; o deploy real pode divergir.
- Suporte upstream de PostgreSQL 17, pgvector e Redis 8: não verificado (pesquisa pública bloqueada).
