---
id: tests-and-build-gate
version: 1.0.0
kind: procedural-sop
projects: [gometa, crm, frameworks, labmoveis, jotabe.ia.br, frota]
domains: [testing, build, ci, release, quality]
stack: [go, python, uv, pytest, nodejs, nextjs, astro, docker]
triggers: ["tests and build gate", "rodar testes e build", "validar build producao", "testes unitarios", "reproducible build"]
requires_context: ["tech:go-backend", "tech:python-fastapi-uv", "tech:web-next-astro-shadcn"]
requires_tools: []
excludes_when: ["copy landing", "post linkedin", "roteiro reel"]
steps_summary: "Detectar stack -> Validar worktree/deps -> Rodar testes unitarios/integracao -> Build producao reprodutivel -> Verificar migrations/artefatos"
---
# SOP: Gate de Testes e Build Reprodutível (`tests-and-build-gate`)

Garante que testes automatizados, checagens de contrato e build de produção executam sem falhas antes de qualquer auditoria de segurança dinâmica ou deploy.

## Procedimento

1. **Identificar stack e escopo de build**:
   - Inspecionar raiz do repositório (`go.mod`, `pyproject.toml`/`uv.lock`, `package.json`, `Dockerfile`) e confirmar que não há dependências não declaradas ou lockfiles ausentes.
   - Se o repositório alvo não puder ser sujado durante a inspeção, executar o build em cópia descartável em `scratch/` ou validar o `dist/` gerado dentro do pipeline oficial sem editar fontes.
2. **Executar suíte por stack**:
   - **Go (`tech:go-backend`)**: `go vet ./...` e `go test -race ./...` (ou `go test ./...` quando CGO indisponível no runner).
   - **Python / uv (`tech:python-fastapi-uv`)**: `uv run pytest -q` (e checagem de schema/lint se configurada, ex.: `ruff check`).
   - **Node / Next.js / Astro / Estático (`tech:web-next-astro-shadcn`)**: `npm test` (ex.: `node --test`, Vitest/Jest) e build estrito de produção (`npm run build:prod` ou `npm run build` com `NODE_ENV=production`).
3. **Validar build reprodutível e integridade de saída**:
   - Confirmar exit code `0` no build de produção sem warnings bloqueantes ou placeholders/lorem ipsum deixados no output final.
   - Se houver `Dockerfile`, validar presença de multi-stage build, `HEALTHCHECK` e compatibilidade dos arquivos gerados (`dist/`, `nginx.conf`, `vercel.json`) com o que está commitado.
4. **Checar migrations e compatibilidade retroativa**:
   - Em projetos com banco (`tech:data-postgres-neon-redis-sqlite`), conferir se migrations SQL/Alembic/Atlas são idempotentes e não quebram réplicas antigas durante rolling update.
5. **Emitir veredito do Gate**:
   - `FAIL`: qualquer teste falhando, erro de compilação/build `--prod`, lockfile inconsistente ou migration destrutiva sem guarda.
   - `WARN`: ausência de testes automatizados em código não-trivial (em projeto `easy`), ou aviso não-bloqueante de asset/media pendente.
   - `PASS`: 100% dos testes passando e build de produção concluído com artefatos íntegros.

## Checklist de Gate
- [ ] Suíte de testes da stack executada após a última alteração com 0 falhas.
- [ ] Build de produção (`--prod` / release binary) concluído com código de saída `0`.
- [ ] Lockfiles presentes (`go.sum`, `uv.lock`, `package-lock.json` ou zero dependências externas declaradas) e artefatos de saída verificados.
- [ ] Migrations (quando aplicável) idempotentes e compatíveis com zero-downtime deploy.
