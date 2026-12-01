---
id: release-production-gate
version: 2.0.0
kind: procedural-sop
projects: [gometa, crm, frameworks, labmoveis, jotabe.ia.br, frota]
domains: [release, deploy, production, devops, security, seo, a11y, lgpd]
stack: [docker, swarm, traefik, go, python, nextjs, astro, postgres]
triggers: ["release production gate", "deploy producao", "release producao", "subir para producao", "go live", "pronto para producao", "checklist go-live"]
requires_context: ["tech:infra-swarm-traefik-n8n-hermes", "tool:dev-tooling-graft-context-reticle"]
requires_tools: ["skill_load", "reticle"]
excludes_when: ["rascunho de copy", "post linkedin", "roteiro reel", "brainstorm inicial"]
steps_summary: "Passo 0 Classificar (tipo + easy/medium/hard) -> Cadeia deterministica via skill_load (tests-and-build -> security-audit -> seo-geo -> lighthouse-a11y -> slots Onda 3 strix/artemis -> ops-lgpd) -> Tabela de Veredito GO/NO-GO"
---
# SOP: Meta-Skill Orquestradora de Release em Produção (`release-production-gate`)

Orquestrador determinístico de go-live. Classifica a solução e o rigor, carrega e executa os sub-gates especializados via `skill_load`, consolida evidências reais e emite decisão binária `GO` ou `NO-GO`.

## Procedimento

### Passo 0: Classificação da Solução e Rigor SDLC
1. **Identificar tipo de solução e nível de rigor (`easy` | `medium` | `hard`)**:
   - **Tipos de solução**:
     - `site/landing`: site institucional, landing page, portfólio ou catálogo estático/SSG.
     - `api/backend`: serviço HTTP/gRPC, webhook consumer, worker/fila ou CLI de produção.
     - `saas/fullstack`: sistema web multi-tenant ou interno com frontend, backend, autenticação e banco relacional.
     - `pwa/mobile`: web app instalável ou app empacotado via Capacitor / TWA / Android.
   - **Matriz de rigor (baseada em impacto e superfície)**:
     - Pontuação por critério: cliente final usa diretamente (+2), dados pessoais/sensíveis (+4), impacto financeiro (+4), impacto operacional diário (+3), integrações externas (+2), IA/agente executa ação (+4), login/permissões (+2), banco de dados (+2), deploy em produção (+2), falha causa prejuízo/parada (+5).
     - Faixas: `0–5` = `easy` | `6–14` = `medium` | `15+` = `hard`.
     - Promoção manual obrigatória para `medium` ou `hard` se houver risco jurídico/comercial, cliente estratégico, dados sensíveis ou ação irreversível.

### Cadeia Determinística de Execução (`skill_load`)
2. **Gate 1 — Build & Testes (`tests-and-build-gate`)** [OBRIGATÓRIO para todos]:
   - Carregar via `skill_load("tests-and-build-gate")`.
   - Executar suíte de testes (`go test`, `uv run pytest`, `npm test`), build reprodutível de produção (`--prod`) e validação de artefatos/migrations.
3. **Gate 2 — Auditoria de Segurança SAST em Sandbox (`security-audit-gate`)** [OBRIGATÓRIO para todos; profundidade `quick` para `easy`, `standard` para `medium`, `deep` para `hard`]:
   - Carregar via `skill_load("security-audit-gate")`.
   - Executar o fluxo de 6 fases da `cloudflare/security-audit-skill` com verificador independente e execução confinada via `scripts/run-security-audit-sandbox.ps1` (sem egress, alvo `:ro`, escrita apenas em `scratch/`).
4. **Gate 3 — SEO & GEO / AI Search (`seo-geo-audit`)** [OBRIGATÓRIO para `site/landing`, `saas/fullstack` público e `pwa/mobile` web]:
   - Carregar via `skill_load("seo-geo-audit")`.
   - Validar `<title>`, `<meta description>`, hierarquia H1–H6, `canonical`, `robots.txt`, `sitemap.xml`, JSON-LD (`schema.org`) e prontidão GEO (`llms.txt`, entidades claras, SSR/HTML limpo). Marcar `SKIPPED` apenas para `api/backend` privado.
5. **Gate 4 — Performance & Acessibilidade (`lighthouse-a11y-gate`)** [OBRIGATÓRIO para `site/landing`, `saas/fullstack` e `pwa/mobile`]:
   - Carregar via `skill_load("lighthouse-a11y-gate")`.
   - Auditar Core Web Vitals (`LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`), acessibilidade WCAG 2.1 AA (`@axe-core` / Lighthouse), imagens/fontes/CSP e responsividade (`390px`–`1440px`) + `reticle` se runtime ativo. Marcar `SKIPPED` apenas para `api/backend` headless.
6. **Gate 5 — Slots Condicionais Onda 3 (`strix` / `artemis` / pós-marco)**:
   - **DAST em Staging Isolado (`usestrix/strix`)**: executar quando a solução for pública ou `medium`/`hard` exposta à internet e houver ambiente de staging isolado autorizado (nunca apontar DAST agressivo para produção compartilhada). Caso não haja staging ou escopo aplicável, registrar `SKIPPED` com motivo explícito.
   - **QA E2E Android Autônomo (`google/artemis` via MCP)**: executar quando `pwa/mobile` for empacotado com Capacitor ou TWA para Android. Caso contrário, registrar `SKIPPED`.
   - **Nota Pós-Marco (`Egonex-AI/Understand-Anything`)**: após `GO` em releases `medium`/`hard` com mudança arquitetural relevante, atualizar o grafo de conhecimento arquitetural do projeto.
7. **Gate 6 — Operação, Segredos & LGPD (`ops-lgpd-readiness`)** [OBRIGATÓRIO para todos]:
   - Carregar via `skill_load("ops-lgpd-readiness")`.
   - Auditar segredos/tokens, `.env` vs Docker Secrets, `HEALTHCHECK`, política de backup/restore, conformidade PII/LGPD (privacidade, placeholders reais vs fictícios, consentimento/endpoints de formulário) e comando exato de rollback.

### Veredito Padronizado e Regra de Decisão (`GO` / `NO-GO`)
8. **Consolidar Tabela de Veredito**:
   - Cada gate recebe exatamente um status: `PASS | WARN | FAIL | SKIPPED`.
   - Formato obrigatório da tabela no relatório:
     - `| Gate | Skill / Slot | Status | Evidências & Bloqueios |`
   - **Regras de bloqueio absoluto (`NO-GO`)**:
     - Qualquer `FAIL` em `tests-and-build-gate` bloqueia `GO`.
     - Qualquer `FAIL` (achado `critical` ou `high` confirmado, ou falha de build/segurança) em `security-audit-gate` bloqueia `GO`.
     - Qualquer vazamento de segredo/credencial ou violação crítica de LGPD/conteúdo fictício/quebrado em `ops-lgpd-readiness` bloqueia `GO`.
     - Em releases `medium`/`hard`, `FAIL` em `seo-geo-audit` (páginas indexáveis sem canonical/robots ou noindex acidental) ou `lighthouse-a11y-gate` (erros graves WCAG AA / layout quebrado) também bloqueia `GO`.
   - Emitir veredito final explícito: **`DECISÃO: GO`** (todos os gates aplicáveis em `PASS`/`WARN` sem bloqueios) ou **`DECISÃO: NO-GO`** (listando os itens bloqueantes com `arquivo:linha` e ação corretiva mínima).

## Checklist de Gate
- [ ] Solução classificada quanto ao tipo (`site/landing`, `api/backend`, `saas/fullstack`, `pwa/mobile`) e rigor (`easy`, `medium`, `hard`).
- [ ] Todos os sub-gates aplicáveis carregados via `skill_load` e executados com evidências verificáveis (zero veredito inventado).
- [ ] Tabela padronizada (`PASS | WARN | FAIL | SKIPPED`) preenchida com status dos slots condicionais (`strix`, `artemis`).
- [ ] Decisão final binária `GO` ou `NO-GO` emitida respeitando os bloqueios absolutos (testes/build, segurança, segredos/LGPD).
