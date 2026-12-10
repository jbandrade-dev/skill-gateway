---
id: tech:go-backend
kind: tech
title: Go Backend (Go 1.26, chi, pgx, asynq, go-redis)
summary: Serviços backend em Go 1.26 com roteador chi/v5, pgx/v5 (pgxpool), filas asynq sobre go-redis/v9, cron e JSON Schema; imagens FROM scratch com healthcheck embutido.
tags: [camada-stack, go, golang, chi, pgx, asynq, go-redis, cron, jsonschema, anthropic-sdk-go, scratch, backend, api, workers]
edges:
  - rel: persists_in
    target: tech:data-postgres-neon-redis-sqlite
  - rel: runs_on
    target: tech:infra-swarm-traefik-n8n-hermes
  - rel: tested_by
    target: tech:testing-quality-gates
---
# Go Backend (`chi`, `pgx`, `asynq`)

## Stack consolidado (manifests de 2026-12-10)

- **Roteamento HTTP:** `github.com/go-chi/chi/v5` (padrão de middlewares timeout/request-id/auth herdado do nó anterior, não reconferido no código).
- **Banco:** `github.com/jackc/pgx/v5` (`pgxpool`); migrations no boot no GoMeta.
- **Filas e agendamento:** `github.com/hibiken/asynq` sobre `github.com/redis/go-redis/v9`; `github.com/robfig/cron/v3`.
- **Contratos:** `github.com/santhosh-tekuri/jsonschema/v6`; `github.com/anthropics/anthropic-sdk-go/v2` no GoMeta.
- **Empacotamento (GoMeta, out/2026):** imagem `FROM scratch`, segredos via `<VAR>_FILE`, subcomando `/app healthcheck` (GET `/readyz`, `--deps` pinga Postgres e Redis).

## Status (auditoria 2026-12-10)

- **GoMeta / stack `systemgo`:** **desconhecido** hoje. Última evidência (2026-11-14): no ar na VPS com imagens do commit `ae422b6`, função real `publicar` ligada só para o cliente do próprio Jota; `responder`, `campanhas` e `automacoes` desligadas. O próprio documento pede conferir o estado antes de afirmar.
- **GoMeta antigo** (`gometa_api`/`gometa_worker`, modo teste desde 2026-10-21): desconhecido; última evidência 2026-11-12.
- **Desenvolvimento:** jotabe-api (protótipo local, "NOT DEPLOYED" em 2026-11-21), canvas-infinity/backend.
- **Planejado:** chatbot-jotabe.ia.br (arquitetura; README de 2026-12-10 proíbe implementação de produção).
- **Versões da diretiva `go`:** 1.26 (gometa), 1.26.11 (canvas-infinity/backend), **1.23.0 (jotabe-api)**.

## Evidências

- `D:\jotabdev\gometa\go.mod` (`go 1.26`), `D:\jotabdev\jotabe-api\go.mod` (`go 1.23.0`), `D:\jotabdev\canvas-infinity\backend\go.mod` (`go 1.26.11`).
- `D:\jotabdev\gometa\docs\vps-systemgo.md:1-13` (estado registrado em 2026-11-14) e `:26` (GoMeta antigo).
- `D:\jotabdev\Lab\HOMELAB\stacks\README.md` (mtime 2026-10-28), seção "GoMeta, motor de mensuração (2026-10-21, MODO TESTE)".
- `D:\jotabdev\jotabe-api\docs\14-handoff.md:4,14,21` ("NOT DEPLOYED", 2026-11-21); `D:\jotabdev\chatbot-jotabe.ia.br\README.md:5-10`.
- Inventário 2026-12-10: chi, asynq, go-redis em 8 variantes do GoMeta; pgx em 14 módulos.

## Incertezas

- Pela política pública do Go (cada versão é suportada até sair a segunda versão maior seguinte), `go 1.23.0` em jotabe-api provavelmente está fora de suporte - **inferência não verificada online** (pesquisa pública bloqueada).
- Situação de manutenção do `hibiken/asynq` **não verificada**.
