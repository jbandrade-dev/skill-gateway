---
id: tech:cloudflare-edge-inbox
kind: tech
title: Cloudflare Edge e Inbox (Workers, R2, Durable Objects, Email Routing)
summary: Borda, armazenamento de objetos e entrada de e-mails com Cloudflare Workers, R2, Durable Objects e Email Routing.
tags: [cloudflare, workers, r2, durable-objects, email-routing, edge]
edges: []
---
# Cloudflare Edge & Inbox

- **Compute & estado na borda:** Cloudflare Workers + Durable Objects para coordenação leve e webhooks de baixa latência.
- **Objetos e mídia:** R2 para artefatos estáticos e anexos sem custo de egress.
- **Inbox:** Cloudflare Email Routing para recepção/encaminhamento em domínios próprios.
