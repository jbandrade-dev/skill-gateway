---
id: tech:observability-grafana-glitchtip
kind: tech
title: Observabilidade (Prometheus, Grafana, Loki, Alloy, GlitchTip, Uptime Kuma, GoAccess)
summary: Stack de observabilidade documentada no homelab - Prometheus 3, Grafana 13, Loki + Alloy, GlitchTip 6 (compatível com SDK Sentry, sem PII), Uptime Kuma 2 e GoAccess sobre logs do Traefik; estado ao vivo desconhecido nesta auditoria.
tags: [camada-infra, observabilidade, prometheus, grafana, loki, alloy, node-exporter, glitchtip, sentry, uptime-kuma, goaccess, diun, alertas]
edges:
  - rel: monitors
    target: tech:infra-swarm-traefik-n8n-hermes
  - rel: monitors
    target: project:aios-homelab
  - rel: reads_from
    target: tech:data-postgres-neon-redis-sqlite
---
# Observabilidade

## Status (auditoria 2026-12-10)

Sem verificação ao vivo (SSH bloqueado por permissão). Última evidência: `Lab\HOMELAB\stacks\README.md`, mtime 2026-10-28.

| Componente | Tag documentada | Nó documentado | Status hoje |
|---|---|---|---|
| GlitchTip (web + worker) | 6.2.6 | VPS prod (ingestão pública, painel LAN) | desconhecido |
| GoAccess (+ nginx do relatório) | 1.10.1 | VPS | desconhecido |
| Prometheus | v3.15.0 | desktop | desconhecido (interno) |
| Grafana | 13.2.3 | desktop | desconhecido (interno) |
| Loki / Grafana Alloy | 3.7.8 / v1.20.1 | desktop | desconhecido (interno) |
| node-exporter / pgbouncer-exporter | v1.12.1 / v0.12.0 | global / VPS | desconhecido |
| Uptime Kuma | 2.5.5 | note (saiu do cluster; mudança para "VPS nova" pendente) | desconhecido |
| Diun | 4.33.0 | desktop | desconhecido (interno) |

## Práticas documentadas (registro de 2026-10-22 - não é regra permanente)

- Apps Python do homelab enviam erros ao GlitchTip por uma camada `sentry-sdk` com `send_default_pii=False`, sem corpo de requisição nem variáveis locais, e CPF/CNPJ/e-mail/telefone trocados por `[removido]`.
- Roles de leitura dedicadas para o Grafana, com SELECT só nas views necessárias.

## Evidências

- `D:\jotabdev\Lab\HOMELAB\stacks\README.md` (mtime 2026-10-28), seções "GlitchTip nos apps (2026-10-22)" e "Painel de custo da FROTA no Grafana (2026-10-21)".
- Linhas `image:` de `Lab\HOMELAB\stacks\{prometheus,grafana,loki,alloy,glitchtip_web,uptime_kuma,goaccess,diun}.yaml`.
- Inventário de manifests 2026-12-10: `@sentry/*` em 5 projetos (ex.: `@sentry/nextjs` 10.73 em joaoandrade.com).

## Incertezas

- Estado ao vivo e localização atual do Uptime Kuma: desconhecidos.
- Versões upstream e fim de suporte: não verificados (pesquisa pública bloqueada).
