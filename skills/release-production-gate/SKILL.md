---
id: release-production-gate
version: 1.0.0
kind: procedural-sop
projects: [gometa, crm, frameworks, labmoveis, jotabe.ia.br, frota]
domains: [devops, release, deploy, production]
stack: [docker, swarm, traefik, go, python, nextjs, astro, postgres]
triggers: ["deploy producao", "release producao", "subir para producao", "publicar em producao", "docker swarm", "go live"]
requires_context: ["tech:infra-swarm-traefik-n8n-hermes", "tool:dev-tooling-graft-context-reticle"]
requires_tools: ["reticle"]
excludes_when: ["rascunho de copy", "post linkedin", "roteiro reel"]
steps_summary: "Diff/Build -> Testes/Migrations -> Security Gate -> Deploy Swarm/Traefik -> Smoke Health/Reticle -> Rollback ready"
---
# SOP: Gate de Release em Produção

## Procedimento
1. **Congelar escopo e revisar diff**: Confirmar branch limpo, ausência de arquivos `.env` ou segredos no git e variáveis obrigatórias documentadas.
2. **Rodar bateria de build e testes locais**: Executar `pytest`, `go test ./...` ou `npm run build && npm test` conforme a stack do projeto; zero falhas toleradas.
3. **Validar migrations e compatibilidade**: Garantir que migrations PostgreSQL/SQLite são idempotentes e retrocompatíveis com a versão anterior durante rolling update.
4. **Checar pré-requisito de segurança**: Confirmar que `security-audit-gate` não possui achados `CRÍTICO` ou `ALTO` pendentes no escopo da release.
5. **Executar deploy com healthcheck ativo**: Subir stack no Docker Swarm / Traefik (ou build de produção) aguardando `/health` retornar `200 OK` antes de encerrar réplica antiga.
6. **Verificar em runtime e manter rollback pronto**: Rodar smoke check HTTP/UI (via `reticle` em apps web) e confirmar comando exato de rollback (`docker service rollback` ou tag anterior) antes de dar a entrega por concluída.

## Checklist de Gate
- [ ] Build e suíte de testes passando 100% após o último commit.
- [ ] Endpoint `/health` e fluxo crítico validados em produção após deploy.
- [ ] Plano de rollback imediato testado/identificado.
