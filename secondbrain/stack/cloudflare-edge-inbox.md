---
id: tech:cloudflare-edge-inbox
kind: tech
title: Cloudflare (DNS, proxy, Access; Workers/R2/Durable Objects/Email Routing só em estudo)
summary: Cloudflare documentada como DNS com proxy na frente das VPS, Cloudflare Access para painéis e desafio DNS dos certificados do Traefik (última evidência nov/2026, estado atual desconhecido); Workers, Durable Objects, R2 e Email Routing só aparecem num clone de terceiros.
tags: [camada-infra, cloudflare, dns, proxy, cloudflare-access, zero-trust, traefik-dns-challenge, workers, r2, durable-objects, email-routing, hono, wrangler, edge]
edges:
  - rel: fronts
    target: tech:infra-swarm-traefik-n8n-hermes
---
# Cloudflare

## Status (auditoria 2026-12-10)

Painel da Cloudflare não consultado (MCP da Cloudflare não autenticado) e VPS não consultadas: tudo abaixo é **desconhecido hoje**, com a última evidência.

| Uso | Última evidência | O que dizia |
|---|---|---|
| DNS com proxy ligado nos domínios públicos do GoMeta/systemgo | 2026-11-12 (checagem só leitura) | resolvia para a Cloudflare com proxy |
| Cloudflare Access na frente do Portainer e do Postiz; edge da Contabo só aceita origem Cloudflare | 2026-11-23/25 (rascunho de config) | configurado no `traefik_edge_dynamic` v8 |
| Token DNS para o certificado wildcard do Traefik do homelab | 2026-10-28 | em uso no homelab |
| Workers, Durable Objects, R2, Email Routing | inventário 2026-12-10 | só no clone de terceiros `agentic-inbox-ops` - **sem uso próprio comprovado** |

## Correção desta auditoria

- O nó antigo afirmava uso de Workers, R2, Durable Objects e Email Routing. A única evidência é o clone de terceiros; o uso real é DNS/proxy/Access.

## Evidências

- `D:\jotabdev\gometa\docs\vps-systemgo.md:28` (DNS com proxy, checagem de 2026-11-12).
- `D:\jotabdev\traefik-v8-rascunho\contabo-dynamic.v8.yml:57,68` e `portainer.yaml:3` (arquivos de 2026-11-23/25).
- `D:\jotabdev\Lab\HOMELAB\stacks\README.md:5,9` (wildcard via token DNS Cloudflare).
- `D:\jotabdev\agentic-inbox-ops\README.md:6,22` e `package.json` (clone de terceiros).

## Incertezas

- Se o Email Routing está ativo em algum domínio próprio não pôde ser verificado (painel da Cloudflare não consultado; MCP da Cloudflare não autenticado).
- Estado atual das features Cloudflare **não verificado** (pesquisa pública bloqueada).
