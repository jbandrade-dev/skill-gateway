# Auditoria do SecondBrain - 2026-12-10

Issue: `jbandrade-dev/skill-gateway#4` · Branch: `research/secondbrain-20261210` · Coordenação: Claude Opus 5.5.

## 1. Resultado em uma linha

20 nós revisados (15 atualizados, 4 novos, 1 inalterado (`brand:jotabe-voice`), 0 IDs existentes renomeados; 2 rascunhos meus removidos por duplicar AIOS/Homelab). Nenhum serviço de servidor foi conferido ao vivo: todo status de VPS é **desconhecido** com a data da última evidência.

## 2. Bloqueios registrados (não contornados)

| Bloqueio | Efeito |
|---|---|
| `ssh vps` e `ssh contabo` (`docker service ls` / `docker ps`) exigiram aprovação | Sem inventário ao vivo das VPS. Usei só documentação local com data. A API Hostinger (MCP) **não** foi usada como desvio. |
| WebSearch, WebFetch, Tavily e Context7 negados para o coordenador e para os subagentes | Pesquisa pública de versão/suporte/EOL não foi feita. Nenhum valor upstream entrou nos nós; onde importa, está escrito "não verificado". |
| Enxame Haiku | **Disponível**: 5 agentes `model=haiku` de pesquisa pública (frontend, dados/auth, infra/ops, SDKs de IA/edge, Go/Python) + 1 Explore `model=haiku` para docs locais, todos só leitura e sem subdelegação. Os 5 de pesquisa pública voltaram "NÃO CONFIRMADO" em tudo por falta de acesso web. O Explore local funcionou e foi revisado por amostragem (correção feita no `crm`). |
| `uv run skill-gw validate` e `uv run pytest -q` exigiram aprovação; também o Python da venv principal com `PYTHONPATH` | Validação oficial e testes **não rodaram**. Rodei uma checagem estrutural própria (seção 9). |
| MCP da Cloudflare não autenticado | Uso real de Email Routing/Workers não pôde ser conferido no painel. |

## 3. Método

1. Leitura de `AGENTS.md`, `README.md`, `docs/CURADORIA-90-10.md`, `src/skill_gateway/schema.py` e `indexer.py` (schema canônico: `id`, `kind`, `title`, `summary`, `tags`, `edges`; status, evidências e incertezas ficam no corpo).
2. Inventário de manifests com `scripts/inventory_manifests.py` (novo, só leitura): `package.json`, `pyproject.toml`, `requirements.txt`, `go.mod`, `Cargo.toml`, `FROM` de Dockerfile e linhas `image:` de compose/stack. Não abre `.env`, não guarda valores de ambiente, não executa código de projeto. 67 projetos com manifest em `D:\jotabdev` (saída em `.audit-tmp/`, fora do git).
3. Status por documentos datados (`HANDOFF.md`, `DECISOES.md`, `README.md`, `docs/`, `STATE.md`) e linhas `image:` das stacks do homelab.
4. Correções do proprietário em 2026-12-10: AIOS e Homelab são o mesmo projeto; AIOS e Skill Gateway estão em desenvolvimento; Jev está sendo substituído pela Decisions API Luna na arquitetura em planejamento.

**Regra aplicada:** manifest/dependência ou README antigo não prova operação atual.

## 4. Taxonomia de status usada nos nós

`produção confirmada` (verificada ao vivo nesta auditoria - **nenhum item atingiu**) · `interno` (uso próprio, sem público) · `desenvolvimento` · `experimental` · `planejado` · `descontinuado` · `desconhecido` (com data da última evidência).

Tags de camada adicionadas: `camada-infra`, `camada-stack`, `camada-projeto`, `camada-lab`.

## 5. Inventário por camada

### 5.1 Infraestrutura real (todos desconhecidos hoje)

| Item | Última evidência | Nó |
|---|---|---|
| Docker Swarm em migração: antigo (gerente desktop, VPS worker `papel=prod`) → "Swarm novo" com gerente na Hostinger + nó Contabo | 2026-11-12 / 2026-11-23 | `tech:infra-swarm-traefik-n8n-hermes` |
| Portainer 2.45.2 (API como único caminho de deploy de apps) | 2026-12-02 | idem |
| Traefik v3.7.14 + CrowdSec v1.8.1; edge Contabo só aceita origem Cloudflare | 2026-11-25 | idem |
| n8n 2.43.2 modo fila + runners; Chatwoot v4.18.0; Evolution Go 0.7.2 | 2026-10-28 | idem |
| Postgres 17 + pgvector 0.8.7, PgBouncer v1.24, Redis 8.8.3, RabbitMQ 4.3.6, Garage, PG Back Web | 2026-10-28 | `tech:data-postgres-neon-redis-sqlite` |
| Prometheus, Grafana 13, Loki, Alloy, GlitchTip 6.2.6, Uptime Kuma, GoAccess | 2026-10-28 | `tech:observability-grafana-glitchtip` |
| Cloudflare DNS com proxy + Access | 2026-11-12 / 2026-11-25 | `tech:cloudflare-edge-inbox` |

### 5.2 Stack consolidado (presença recorrente em código)

Go 1.26 + chi/pgx/asynq/go-redis · Python 3.12 + uv + FastAPI + Pydantic 2 + httpx/Playwright/Trafilatura · Next.js 15.5/16 + React 19.2 + Tailwind 4.3 + Zod 4 + Better Auth 1.7 · Astro 7.4 · Vitest/Playwright/pytest/ruff · SDK MCP (Python/TS) · Postgres via pgx/asyncpg/psycopg/pg + Drizzle 0.45 · ArtCraft (11 CLIs) · graft/context-mode/reticle.

### 5.3 Projetos ativos

| Projeto | Estágio | Última evidência | Nó |
|---|---|---|---|
| AIOS / Homelab (mesmo projeto) | desenvolvimento; componentes implantados com status desconhecido | 2026-10-21 ("pré-Swarm, sem atendimento real") + correção de 2026-12-10 | `project:aios-homelab` (novo) |
| Skill Gateway / Nova FROTA | desenvolvimento | 2026-12-10 | `project:frota` |
| GoMeta (stack `systemgo`) | desconhecido; piloto com 1 cliente em 2026-11-14 | 2026-11-14 | `project:gometa` |
| jotabe.ia.br | desenvolvimento; só ambiente de teste | 2026-12-02 | `project:jotabe-ia-br` |
| Romaneio / LabMóveis | desenvolvimento local | 2026-11-14 | `project:labmoveis` |
| CRM imobiliário (preview) | desenvolvimento, proibido publicar | sem data | `project:crm` |
| Frameworks (captação B2B, Neon) | desenvolvimento | sem data | `project:frameworks` |
| jotabe-api | desenvolvimento ("NOT DEPLOYED") | 2026-11-21 | sem nó (citado em `tech:go-backend`) |
| chatbot-jotabe.ia.br | planejado | 2026-12-10 | sem nó (citado em `tech:go-backend`) |
| jbandrade.com | desenvolvimento ("NÃO PRONTO") | 2026-11-16 | sem nó |
| jotaconsent | planejado | 2026-11-27 | sem nó |

### 5.4 Laboratório / clones (fora do SecondBrain)

`Lab` (scripts), `jbdevs`, `exec-parte1`, `worktrees`, `DarkcommClone`, `CRMClone`, `perfis-dark`, `portfolio-lab`, `BuilderApp`, `DSH`, `wdi-*`, `webdesigner-downloader`, `agentic-inbox-ops` (upstream de terceiros), `canvas-infinity` e `Infoprodutos` (Electron, experimental), `Gabinete`, `MapaEleitoral`. Dependências que só aparecem aqui (Prisma, Supabase, WAHA, Caddy, MailHog, Google ADK, Vercel AI SDK, Hono/Workers) não foram promovidas a uso real.

## 6. Correções feitas nos nós existentes

1. `tech:cloudflare-edge-inbox`: Workers/R2/Durable Objects/Email Routing não têm uso próprio comprovado (só clone de terceiros); uso documentado é DNS/proxy/Access.
2. `tech:python-fastapi-uv` e `project:frameworks`: Scrapling não está nos manifests do frameworks; aparece como serviço MCP no homelab e no `hermes-local`.
3. `tool:artcraft-mcp`: era descrito como só vetorial; é uma suíte de 11 CLIs confinada em container.
4. `tech:data-postgres-neon-redis-sqlite`: Postgres 17 + pgvector, PgBouncer, Redis 8; Valkey só na stack do GoMeta; Neon só no frameworks; RabbitMQ não estava descrito com onde roda.
5. `tech:infra-swarm-traefik-n8n-hermes`: "Evolution API" → Evolution Go; topologia em migração; componentes de agentes movidos para `project:aios-homelab`.
6. `project:crm`: removida a aresta `deployed_on` (README proíbe publicar; app sem banco).
7. `project:gometa`: de "operado em produção" para "desconhecido, piloto em 2026-11-14".
8. Jev: registrado como modo sombra em 2026-10-16 (última evidência) e **Decisions API Luna como planejado**, sem declarar migração.
9. Práticas de out-nov/2026 (cofre de PII, rollout, chaves virtuais) foram marcadas como "registro datado, não regra permanente".

## 7. Matriz tecnologia → skills (proposta; nenhuma skill foi editada)

| Tecnologia / nó | Skills que já cobrem | Lacuna | Skill necessária (proposta) |
|---|---|---|---|
| Infra Swarm/Portainer/Traefik (`tech:infra-...`) | `release-production-gate`, `security-audit-gate`, `ops-lgpd-readiness` | Não há SOP de rollout de stack via API do Portainer com config `_vN` e rollback; nem de inventário só leitura de VPS | `ops-swarm-portainer-rollout`, `ops-vps-readonly-inventory` |
| n8n 2 modo fila + runners | nenhuma | Sem SOP de deploy/validação de fluxo n8n e fila | `ops-n8n-queue-mode` (usar as skills oficiais `n8n-*` como referência) |
| WhatsApp via **Evolution Go** + Chatwoot | `br-whatsapp-cloud` (cobre a Cloud API oficial da Meta) | A stack real é Evolution Go + Chatwoot; a skill aponta para outro caminho | `whatsapp-evolution-go-chatwoot`, ou ajustar `excludes_when` de `br-whatsapp-cloud` |
| AIOS: LiteLLM + Presidio pt-BR + Hindsight + Hermes (`project:aios-homelab`) | `ops-lgpd-readiness` (parcial) | Sem SOP de mascaramento de PII antes do LLM, chave virtual com orçamento e teste fail-closed | `aios-pii-guardrail-gate` (somente quando a arquitetura estabilizar) |
| Decisions API Luna (planejado) | nenhuma | Ainda é planejamento | nenhuma agora; revisar quando houver SPEC aprovada |
| Postgres 17/pgvector/PgBouncer (`tech:data-...`) | `br-pix-integration`, `security-audit-gate` (contexto) | Sem SOP de migração com dump antes, role por app e backup verificado | `data-postgres-migration-backup-gate` |
| Observabilidade (`tech:observability-...`) | nenhuma | Sem gate de "erro chega ao GlitchTip sem PII" e monitor no Kuma | `ops-observability-pii-safe` |
| Go (`tech:go-backend`) | `tests-and-build-gate` | Sem checagem de versão `go` suportada (jotabe-api em 1.23) | ampliar `tests-and-build-gate` com checagem de toolchain (proposta) |
| Web Next/Astro (`tech:web-...`) | `dev-ui-anti-slop`, `lighthouse-a11y-gate`, `seo-geo-audit`, `tests-and-build-gate`, `copy-*` | Sem SOP de upgrade Next 15 → 16 | `web-next-upgrade-gate` (depois de checar a política oficial) |
| Testes (`tech:testing-quality-gates`, novo) | `tests-and-build-gate`, `dev-reticle-verify` | `tests-and-build-gate` não referencia o novo nó | adicionar `tech:testing-quality-gates` ao `requires_context` (proposta) |
| SDKs LLM/MCP (`tech:llm-sdks-mcp`, novo) | nenhuma | Sem SOP de servidor MCP (stdio, payload compacto) | `dev-mcp-server-checklist` |
| Python/uv (`tech:python-...`) | `prospect-site-qualify`, `tests-and-build-gate` | coberto | - |
| Cloudflare DNS/Access | nenhuma | Sem SOP de rota pública só via Cloudflare + Access | `ops-cloudflare-access-edge` |
| ArtCraft (`tool:artcraft-mcp`) | `artcraft-*` (11), `svg-vectorize-kaggle` | coberto | - |
| Mídia (`tool:media-voicestudio-kaggle`) | `media-voicestudio-local`, `social-*` | coberto (experimental) | - |
| Dev tooling | `dev-reticle-verify` | coberto | - |

## 8. Melhorias propostas para o gateway (não implementadas)

1. **Status estruturado no schema:** hoje o status vive no corpo. Propor campos opcionais `status` (enum da seção 4), `last_evidence` (data) e `sources` em `SecondBrainNode`, e fazer o `skill_search` rebaixar contexto `desconhecido`/`planejado`.
2. **Validação de vocabulário de `rel`:** as arestas usam rótulos livres (`uses_tech`, `runs_on`, `deployed_on`...). Uma lista fechada evita sinônimos.
3. **`JEV_ROUTING_MODE`:** quando a SPEC da Decisions API Luna for aprovada, renomear/estender a variável e a interface `DecisionRouter`; até lá, manter como está.
4. **Re-auditoria com SSH aprovado:** rodar só `docker service ls --format '{{.Name}}|{{.Image}}|{{.Replicas}}'` e `docker ps --format '{{.Names}}|{{.Image}}|{{.Status}}'` nas duas VPS e trocar "desconhecido" por status com data.
5. **Pesquisa pública com web liberada:** reaproveitar os 5 briefs Haiku (frontend, dados/auth, infra/ops, SDKs IA/edge, Go/Python) para preencher versão atual, suporte/EOL e fonte oficial; prioridades: Next.js 15.x (crm, gometa), Go 1.23 (jotabe-api), asynq (manutenção), Traefik/n8n/Chatwoot.
6. **`scripts/inventory_manifests.py`:** incluído no repositório como ferramenta de auditoria reprodutível (só leitura).

## 9. Validação

- `uv run skill-gw validate`, `uv run skill-gw index` e `uv run pytest -q`: **não executados** (permissão negada nesta sessão).
- Checagem estrutural própria com Python do sistema (`yaml.safe_load`): 20 nós, 56 arestas, IDs únicos no formato `<kind>:<slug>`, `kind` válido, campos obrigatórios presentes, **nenhuma aresta pendente** e **nenhum `requires_context` de skill apontando para nó inexistente**. Isso não substitui o validador Pydantic nem os testes.

## 10. Arquivos

- Alterados: `secondbrain/projects/{crm,frameworks,frota,gometa,jotabe-ia-br,labmoveis}.md`, `secondbrain/stack/{artcraft-mcp,cloudflare-edge-inbox,data-postgres-neon-redis-sqlite,dev-tooling-graft-context-reticle,go-backend,infra-swarm-traefik-n8n-hermes,media-voicestudio-kaggle,python-fastapi-uv,web-next-astro-shadcn}.md`.
- Novos: `secondbrain/projects/aios-homelab.md`, `secondbrain/stack/{llm-sdks-mcp,observability-grafana-glitchtip,testing-quality-gates}.md`, `scripts/inventory_manifests.py`, este relatório.
- Fora do commit: `graft/` (gerado) e `.audit-tmp/` (inventário com nomes de projetos privados).
