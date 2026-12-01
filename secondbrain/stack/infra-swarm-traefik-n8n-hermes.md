---
id: tech:infra-swarm-traefik-n8n-hermes
kind: tech
title: Infra e Operação (Docker Swarm, Traefik, n8n, Hermes, Hindsight, LiteLLM, Presidio, Evolution API, Chatwoot, Postiz)
summary: Orquestração e automação em produção com Docker Swarm, Traefik, n8n, Hermes, Hindsight, LiteLLM, Presidio, Evolution API, Chatwoot e Postiz.
tags: [docker, swarm, traefik, n8n, hermes, hindsight, litellm, presidio, evolution-api, chatwoot, postiz, deploy, whatsapp]
edges:
  - rel: integrates_edge
    target: tech:cloudflare-edge-inbox
---
# Infra, Automação e Atendimento

- **Orquestração e ingresso:** Docker Swarm + Traefik (TLS automático, roteamento por labels, healthcheck obrigatório antes de promover).
- **Agentes, memória e LLM gateway:** Hermes, Hindsight, LiteLLM e Presidio (mascaramento de PII/CPF/nome/telefone antes de enviar a LLMs).
- **Automação e canais:** n8n, Evolution API / API oficial WhatsApp, Chatwoot e Postiz.
