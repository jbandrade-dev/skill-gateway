---
id: tech:infra-swarm-traefik-n8n-hermes
kind: tech
title: Infraestrutura real (Docker Swarm + Portainer, Traefik v3, CrowdSec, n8n 2 em fila, Chatwoot, Evolution Go)
summary: Infraestrutura própria em Docker Swarm (desktop, note e VPS Hostinger/Contabo) com Portainer, Traefik v3 + CrowdSec, n8n 2 em modo fila, Chatwoot e Evolution Go; topologia em migração desde nov/2026 e estado ao vivo desconhecido nesta auditoria. Componentes de agentes (Hermes, LiteLLM, Presidio) ficam em project:aios-homelab.
tags: [camada-infra, docker, swarm, portainer, traefik, crowdsec, n8n, n8n-runners, queue-mode, chatwoot, evolution-go, whatsapp, vaultwarden, hostinger, contabo, homelab, deploy, rollback]
edges:
  - rel: integrates_edge
    target: tech:cloudflare-edge-inbox
  - rel: persists_in
    target: tech:data-postgres-neon-redis-sqlite
  - rel: observed_by
    target: tech:observability-grafana-glitchtip
---
# Infraestrutura real

## Status (auditoria 2026-12-10)

**Nada foi conferido ao vivo:** `ssh vps` e `ssh contabo` exigiram aprovação nesta sessão e não foram contornados. Todo serviço abaixo é **desconhecido**, com a data da última evidência documental.

| Componente | Última evidência | O que a evidência dizia | Status hoje |
|---|---|---|---|
| Docker Swarm (topologia) | 2026-11-12 / 2026-11-23 | antigo: gerente no desktop, VPS como worker `papel=prod`; novo: "Swarm novo (gerente = Hostinger)" + nó Contabo | desconhecido; **em migração** |
| Portainer CE 2.45.2 | 2026-12-02 | stacks de apps criadas só pela API do Portainer, painel atrás do Cloudflare Access | desconhecido |
| Traefik v3.7.14 (edge) + CrowdSec v1.8.1 | 2026-11-25 | edge da Contabo aceita só conexões da Cloudflare; bloqueio CrowdSec ligado desde 2026-10-14 | desconhecido |
| n8n 2.43.2 modo fila (editor, webhook, 2 workers, 2 task runners, Redis dedicado) | 2026-10-28 | rodando na VPS `papel == prod` | desconhecido |
| Chatwoot v4.18.0 (web, api, sidekiq) | 2026-10-28 | rodando na VPS, via PgBouncer em modo session | desconhecido |
| Evolution Go 0.7.2 | 2026-10-28 | rodando na VPS (uma sessão WhatsApp por vez) | desconhecido |
| Vaultwarden 1.37.4, socket proxy 0.5.0 | 2026-10-28 | desktop, só LAN | desconhecido (interno) |
| Evolution API (Node), WAHA, Caddy, MailHog | inventário 2026-12-10 | só em repositórios clone/lab | sem uso próprio comprovado |

## Práticas documentadas (registro de out-nov/2026 - não é regra permanente)

- Uma stack por serviço; configs versionadas como objeto novo (`<nome>_vN`); segredos só como Docker secrets.
- `update_config.failure_action: rollback`; `stop-first` em bancos, n8n editor e Evolution Go.
- jotabe.ia.br: imagens no CircleCI → GHCR; GoMeta/systemgo: imagens locais via `docker save | docker load`.

## Evidências

- `D:\jotabdev\Lab\HOMELAB\stacks\README.md` (mtime 2026-10-28) e linhas `image:` de `Lab\HOMELAB\stacks\*.yaml`.
- `D:\jotabdev\gometa\docs\vps-systemgo.md:20-28` (checagem só leitura de 2026-11-12).
- `D:\jotabdev\traefik-v8-rascunho\portainer.yaml:2`, `contabo-dynamic.v8.yml:32,57,68`, `contabo-postiz.yaml:2` (2026-11-23/25).
- `D:\jotabdev\jotabe.ia.br\docs\publicar.md:7-10` (2026-12-02).

## Incertezas

- Quais serviços já migraram para o Swarm novo, réplicas e tags em execução: desconhecido.
- `traefik-v8-rascunho` é pasta de rascunho; `dynamic.v10-vivo.yml` sugere a versão viva, não conferida.
- Versões upstream e suporte (Traefik, n8n, Portainer, Chatwoot): não verificados (pesquisa pública bloqueada).
