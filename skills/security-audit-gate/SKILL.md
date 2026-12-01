---
id: security-audit-gate
version: 1.0.0
kind: procedural-sop
projects: [gometa, crm, frameworks, labmoveis, frota]
domains: [security, compliance, backend, audit]
stack: [go, python, nextjs, postgres, docker, traefik]
triggers: ["auditoria de seguranca", "security audit", "revisao de seguranca", "owasp", "pii", "vazamento de dados"]
requires_context: ["tech:infra-swarm-traefik-n8n-hermes", "tech:data-postgres-neon-redis-sqlite"]
requires_tools: []
excludes_when: ["copy landing", "post linkedin", "vetor svg"]
steps_summary: "Superficie -> Segredos/PII -> Auth/AuthZ -> Inputs/SQL -> Headers/Infra -> Veredito"
---
# SOP: Gate de Auditoria de Segurança

## Procedimento
1. **Mapear superfície de ataque**: Listar endpoints HTTP, webhooks externos, filas e variáveis de ambiente usando busca estrutural no código (`graft` ou `rg`).
2. **Varrer segredos e vazamento de PII**: Verificar ausência de chaves hardcoded, tokens em logs e garantir mascaramento de dados pessoais (CPF, telefone, nome) antes de chamadas a LLMs (ex.: Presidio).
3. **Auditar autenticação e autorização (AuthN/AuthZ)**: Conferir verificação de sessão/JWT em todas as rotas privadas, isolamento por tenant/usuário e assinatura HMAC em webhooks.
4. **Checar validação de entrada e banco**: Confirmar uso estrito de queries parametrizadas (`pgx`, `asyncpg`, `sqlite3 ?`), validação Pydantic/Zod e bloqueio de SSRF/path traversal.
5. **Validar transporte e container**: Checar TLS via Traefik, headers de segurança, CORS restrito e usuário não-root no Dockerfile.
6. **Emitir veredito com evidências**: Classificar achados por severidade (`CRÍTICO`, `ALTO`, `MÉDIO`) com `arquivo:linha`; qualquer achado `CRÍTICO` ou `ALTO` bloqueia release.

## Checklist de Gate
- [ ] Zero credenciais ou tokens commitados no repositório ou logs.
- [ ] 100% das queries SQL parametrizadas e webhooks autenticados.
- [ ] Nenhum achado `CRÍTICO` ou `ALTO` aberto antes de seguir para deploy.
