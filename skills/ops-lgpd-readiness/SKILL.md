---
id: ops-lgpd-readiness
version: 1.0.0
kind: procedural-sop
projects: [gometa, crm, frameworks, labmoveis, jotabe.ia.br, frota]
domains: [ops, lgpd, privacy, secrets, backup, rollback]
stack: [docker, swarm, traefik, nginx, postgres, sqlite, cloudflare]
triggers: ["ops lgpd readiness", "prontidao operacional", "lgpd checklist", "backup restore rollback", "segredos producao"]
requires_context: ["tech:infra-swarm-traefik-n8n-hermes", "tech:data-postgres-neon-redis-sqlite"]
requires_tools: []
excludes_when: ["rascunho de copy", "post linkedin", "experimentacao local"]
steps_summary: "Varredura de segredos -> Config .env/Docker Secrets -> Backup/Restore -> Healthcheck/Swarm -> PII/LGPD/Dados reais -> Plano de Rollback"
---
# SOP: Gate de Prontidão Operacional, Segredos e LGPD (`ops-lgpd-readiness`)

Valida que a aplicação está segura para operar em produção contínua: sem segredos vazados, com healthcheck ativo, rotina de backup/restore, conformidade LGPD e rollback imediato documentado.

## Procedimento

1. **Varrer segredos e credenciais no repositório e artefatos**:
   - Confirmar `.gitignore` cobrindo `.env*`, chaves privadas (`*.pem`, `*.key`), dumps de banco e diretórios de build/cache.
   - Inspecionar código, configs e arquivos gerados (`dist/`, `vercel.json`, `deploy/`) garantindo zero API keys, senhas, tokens JWT/webhook ou strings de conexão reais hardcoded.
   - Validar separação entre variáveis públicas de build (`PUBLIC_*`) e segredos de runtime (`.env` fora do git ou Docker Secrets em Swarm).
2. **Validar Healthcheck, limites e deploy (`Dockerfile` / `stack.yaml` / proxy)**:
   - Confirmar `HEALTHCHECK` funcional no `Dockerfile` e na definição Swarm (`deploy/stack.yaml`), com `interval`, `timeout`, `retries` e endpoint leve (`/health` ou `/`).
   - Verificar `deploy.resources.limits` (CPU/memória), `update_config` (`order: start-first`, `failure_action: rollback`) e headers de segurança (`HSTS`, `CSP`, `X-Content-Type-Options`, `X-Frame-Options` / `frame-ancestors`, `Referrer-Policy`).
3. **Conferir Política de Backup & Restore**:
   - Para sistemas com estado (`tech:data-postgres-neon-redis-sqlite`): confirmar existência de rotina automatizada de backup (ex.: `pg_dump` / `pgbackweb` / snapshot SQLite) e registro do último teste de restore válido.
   - Para sites estáticos sem banco: confirmar que o estado canônico reside integralmente no Git + tag da imagem Docker imutável.
4. **Auditar Conformidade LGPD, PII e Conteúdo Real de Produção**:
   - Confirmar página/política de privacidade acessível (`/privacidade`), identificando controlador, finalidade dos dados coletados (formulários, WhatsApp, newsletter, logs), base legal, prazo de retenção e canal de contato do encarregado/titular funcionando (e-mail real confirmado).
   - Verificar Termos de uso (sem link morto `#` quando exibido em rodapé legal) e coleta mínima nos formulários.
   - **Bloqueio de conteúdo provisório/fictício**: confirmar ausência de depoimentos fictícios, logos de terceiros não autorizados, e-mails/telefones provisórios, links `href="#"` em CTAs ativos ou promessas comerciais não confirmadas em produção.
   - Em fluxos com IA/LLM: confirmar mascaramento/anonimização de PII antes de envio a provedores externos e política de não-retenção em logs.
5. **Documentar Plano de Rollback Imediato**:
   - Registrar o comando exato de rollback para o ambiente alvo (ex.: `docker service rollback <service>` ou `docker service update --image <repo>:<tag_anterior> <service>`, ou rollback de deploy na Vercel/Cloudflare) e verificar que a tag anterior permanece disponível.
6. **Emitir veredito do Gate**:
   - `FAIL`: segredo/credencial exposta, formulário coletando PII sem Política de Privacidade válida, depoimento/dado fictício ou e-mail/contato não confirmado exposto em produção, ou ausência total de healthcheck/rollback em serviço crítico.
   - `WARN`: link de Termos de uso pendente, `formEndpoint` ainda caindo em fallback WhatsApp/mailto, ou monitoramento externo (Uptime Kuma / n8n) pendente de ativação pós-deploy.
   - `PASS`: segredos limpos, healthcheck e rollback validados, backup/estado coberto e LGPD 100% conforme.

## Checklist de Gate
- [ ] Zero segredos, tokens ou `.env` rastreados no Git ou embutidos em imagens/artefatos gerados.
- [ ] `HEALTHCHECK`, limites de recursos e headers HTTP de segurança verificados.
- [ ] Backup/restore (se stateful) ou imutabilidade Git+imagem (se stateless) e comando de rollback validados.
- [ ] Conformidade LGPD conferida: Política de Privacidade publicada, canal de contato real confirmado e zero conteúdo fictício/placeholder visível.
