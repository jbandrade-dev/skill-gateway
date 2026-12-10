---
id: project:aios-homelab
kind: project
title: AIOS / Homelab (mesmo projeto)
summary: Projeto em desenvolvimento que monta o sistema de agentes (AIOS) sobre o Swarm do homelab - LiteLLM, Hermes, Hindsight, Presidio pt-BR, kb com pgvector, n8n e canais WhatsApp/Chatwoot - sem atendimento real; vários componentes estavam documentados como ativos em out/2026, estado atual desconhecido.
tags: [aios, homelab, camada-projeto, desenvolvimento, litellm, hermes, hindsight, presidio, pii, lgpd, kb, pgvector, frota-mcp, scrapling, browserless, chatwoot, evolution-go, n8n, postiz, listmonk, umami, directus, penpot, gotenberg, imgproxy, jev, decisions-api-luna]
edges:
  - rel: runs_on
    target: tech:infra-swarm-traefik-n8n-hermes
  - rel: persists_in
    target: tech:data-postgres-neon-redis-sqlite
  - rel: observed_by
    target: tech:observability-grafana-glitchtip
  - rel: uses_tech
    target: tech:python-fastapi-uv
  - rel: uses_sdk
    target: tech:llm-sdks-mcp
  - rel: includes
    target: project:frota
---
# AIOS / Homelab

AIOS e Homelab são **o mesmo projeto** (correção do proprietário em 2026-12-10). Repositórios locais: `D:\jotabdev\Lab\AIOS` (PRD/SPEC/plano) e `D:\jotabdev\Lab\HOMELAB` (stacks, scripts, `aios/` com estado de implementação).

## Estágio do projeto

- **Desenvolvimento** (proprietário, 2026-12-10). Último checkpoint lido: `Lab\HOMELAB\aios\STATE.md:3-10` (2026-10-21) - "goal pré-Swarm ativo, **sem implantação/atendimento real**".
- Não classificar o AIOS inteiro como produção. Componentes individuais podem estar rodando, mas isso só vale com evidência contemporânea.

## Componentes e status

Legenda: produção confirmada / interno / desenvolvimento / experimental / planejado / descontinuado / desconhecido. Nenhum serviço foi conferido ao vivo nesta auditoria (SSH às VPS exigiu aprovação), então todo serviço implantado aparece como **desconhecido** com a data da última evidência.

| Componente | Última evidência | O que a evidência dizia | Status hoje |
|---|---|---|---|
| LiteLLM (gateway com chaves virtuais e guardrail Presidio) | 2026-10-14/15 | rodando na VPS, tag v1.104.2 | desconhecido |
| Hermes (runtime de agentes) | 2026-10-22 | rodando na VPS; YAML com v0.23.5, texto anterior cita v0.21.6 | desconhecido |
| Hindsight (memória, só texto mascarado) | 2026-10-21 | rodando na VPS, 0.9.2 multilíngue | desconhecido |
| Presidio pt-BR (analyzer/anonymizer, fail-closed) | 2026-10-15 | rodando na VPS, 2.2.364 | desconhecido |
| kb (base de conhecimento + MCP, pgvector) | 2026-10-28 | rodando na VPS | desconhecido |
| frota-mcp, prospect (captação, DRY_RUN) | 2026-10-22 / 2026-10-17 | no ar só para avaliação | desconhecido |
| Scrapling MCP 0.4.15, Browserless 2.57, MCP Inspector | 2026-10-28 | rodando no desktop | desconhecido (interno) |
| Roteador **Jev** em modo sombra | 2026-10-16 | registra rota sugerida, não troca | desconhecido; **sendo substituído** |
| **Decisions API Luna** | 2026-12-10 (proprietário) | substitui o Jev na arquitetura em planejamento | **planejado** (não operacional) |
| Postiz + Temporal | 2026-11-26 | movido para a Contabo "VAZIO: reconectar as redes" | desconhecido |
| Umami, Listmonk | 2026-10-28 | coleta/páginas públicas | desconhecido |
| Directus, Penpot (+MCP), imgproxy, Excalidraw, Obsidian | 2026-10-28 | rodando no desktop/note, só LAN | desconhecido (interno) |
| Gotenberg, openshorts, Open SEO, MiroFish | 2026-10-28 | rodando no note/desktop; Open SEO com IA desligada | desconhecido (experimental) |
| RabbitMQ (fila de envios do perfil WhatsApp) | 2026-10-28 | rodando no desktop | desconhecido; no plano AIOS é componente obrigatório do piloto |

## Práticas documentadas (registro de out/2026 - não é regra permanente)

- PII é tokenizada antes do LLM e da memória (cofre por contato no banco `aios`) e restaurada só na entrega; Presidio fora do ar derruba a chamada.
- Chamadas pagas passam por chave virtual do LiteLLM com orçamento; rotas de assinatura não passam pelo LiteLLM.
- Estas práticas descrevem uma arquitetura provisória em evolução; conferir `Lab\AIOS\SPEC.md` e decisões vigentes antes de usá-las como requisito.

## Evidências

- `D:\jotabdev\Lab\HOMELAB\aios\STATE.md:3-26` (checkpoint 2026-10-21).
- `D:\jotabdev\Lab\AIOS\05_ESTADO_ATUAL.md:2-22` (checkpoint documental 2026-09-10; "nenhuma stack AIOS implantada" naquela data; composição recomendada do piloto).
- `D:\jotabdev\Lab\HOMELAB\stacks\README.md` (mtime 2026-10-28), seções AIOS, Presidio, Cofre de PII, Jev, GlitchTip, Prospect; linhas `image:` dos YAML de `Lab\HOMELAB\stacks\`.
- `D:\jotabdev\traefik-v8-rascunho\contabo-postiz.yaml:2` (2026-11-26).

## Incertezas

- Estado ao vivo de todos os serviços: **desconhecido** (SSH bloqueado por permissão; não contornado).
- `hermes-production\CONTEXT.md` (2026-09-06) trata Hindsight/LiteLLM/Presidio/RabbitMQ como planejados - anterior às evidências de outubro.
- Sobre a Decisions API Luna não há documento local lido nesta auditoria; o registro vem da correção do proprietário.
