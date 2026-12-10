---
id: project:jotabe-ia-br
kind: project
title: jotabe.ia.br
summary: Site comercial do João Andrade (automação de atendimento no WhatsApp, agentes de IA e sites para PMEs) em desenvolvimento - ambiente de teste publicado via CircleCI, GHCR e Portainer; endereço principal ainda vazio.
tags: [camada-projeto, desenvolvimento, marketing, copywriting, landing-page, whatsapp, pme, pt-br, brand, circleci, ghcr, portainer, nginx]
edges:
  - rel: has_brand
    target: brand:jotabe-voice
  - rel: uses_tech
    target: tech:web-next-astro-shadcn
  - rel: deployed_on
    target: tech:infra-swarm-traefik-n8n-hermes
  - rel: uses_edge
    target: tech:cloudflare-edge-inbox
  - rel: uses_tool
    target: tool:artcraft-mcp
---
# jotabe.ia.br (`D:\jotabdev\jotabe.ia.br`)

## Estágio

- **Desenvolvimento.** Última evidência (2026-12-02): só o ambiente de teste roda, na stack `jotabe` do Portainer; o endereço principal continua vazio. Fase 1 voltada a anúncios planejada para 07-15/12 (`DECISOES.md:62`, 2026-12-03).
- **Publicação documentada:** painel grava textos no GitHub; CircleCI testa e, por disparo manual na `main`, publica `jotabe-painel` e `jotabe-site` (nginx) no GHCR; stacks só pela API do Portainer.
- **Foco comercial:** PMEs (clínicas, imobiliárias, lojas, delivery); voz em `brand:jotabe-voice`.

## Evidências

- `D:\jotabdev\jotabe.ia.br\docs\publicar.md:3-20` (atualizado em 2026-12-02); `DECISOES.md:62`.
- Inventário 2026-12-10: imagens `jotabe-painel`, `jotabe-site`, `nginx`, `node`.

## Incertezas

- A aresta `uses_tech` para a stack web vem do nó anterior; o site é gerado por um painel Node e servido por nginx - o framework exato não foi reconferido.
- Estado ao vivo do teste não verificado.
