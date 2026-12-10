# Curadoria de skills para o Council — 2026-12-10

Issue: `jbandrade-dev/skill-gateway#3` · Branch: `research/skills-council-20261210` · Base: `84daf7d`

**Status: NÃO PRONTO — falta rodar `uv run skill-gw validate`, `uv run skill-gw index` e `uv run pytest -q`** (o comando `uv run` pede aprovação manual nesta sessão não interativa; não foi contornado). Nada foi mergeado.

## 1. Premissas e correções do dono aplicadas
- AIOS e Homelab são o mesmo projeto em evolução; Skill Gateway também está em desenvolvimento. Manifests de lab (`Lab/`, `TENTATIVAS_ANTERIORES`, worktrees antigas) **não** foram usados como stack ativo. Stack ativo = `secondbrain/` + arquivos dos projetos lidos (citados com caminho).
- `copy-marketing-council` preserva os 12 dossiês e a lente BR e **não** recebe protocolo genérico de deliberação.
- Nenhum runtime, comando ou skill de papel de Junta/Council foi implementado. Arquitetura provisória ficou como proposta (§5), não como SOP.
- `secondbrain/` não foi editado.

## 2. Execução e bloqueios
- 9 execuções de subagentes **Haiku** (`model=haiku`), somente leitura, sem subdelegação: 7 domínios na 1ª rodada (+4 retomadas para refazer `gh api` em comando simples) e 2 de lacunas na 2ª rodada.
- Bloqueios registrados, nenhum contornado:
  - WebSearch: negado a todos os Haikus.
  - WebFetch: barrado por hook do context-mode (redireciona para `ctx_*`, que os filhos não usaram).
  - Context7: negado a Haikus e ao coordenador.
  - Bash: negado na 1ª tentativa de vários Haikus; `gh api` GET funcionou em comando de uma linha.
  - `uv run` (validate/index/pytest): exige aprovação — não executado.
  - `ctx_execute`/`ctx_search` e escrita em `%TEMP%`: negados ao coordenador.
- Consequência: **nenhum limite de plataforma (Instagram/LinkedIn/YouTube) nem doc do Google Search Central foi lido em fonte oficial.** Repos do GitHub e docs hospedadas no GitHub (Postgres, Docker CLI, Playwright, MCP spec) foram lidos via `gh api`.
- Revisão do coordenador: amostra de estrelas/licenças reconferida via `gh api` (todas bateram); 1 achado de Haiku rejeitado (§4).

## 3. Matriz tecnologia → skill

| Domínio | Tecnologia (uso confirmado) | Skill existente | Candidata | Lacuna |
|---|---|---|---|---|
| Council | conselho simulado de marketing | `copy-marketing-council` | protocolo compartilhado (proposta §5) | runtime Council/Junta (fora de escopo, `#2`) |
| Google | Search Console (sitemap do `jotabe.ia.br`) | `seo-geo-audit` **v1.1.0** | — | doc oficial não lida |
| Google | Gemini via Antigravity | `antigravity` (global) | — | — |
| Google | Ads, GA4, Cloud | — | — | latentes; não usados (GA4 recusado por privacidade) |
| Social | Instagram/LinkedIn/YouTube | `social-*` **v1.0.1** | cobrir `ig-repurpose` | limites oficiais não reconferidos |
| Social | Postiz | — | — | sem SOP (AGPL-3.0, 43.486★) |
| Marketing | CRO, ofertas, copy, A/B, SEO | `copy-*`, `seo-geo-audit` | — | — |
| Marketing | e-mail/nutrição | — | `email-sequencia-ptbr-lgpd` | uso não confirmado |
| Marketing | analytics sem rastreador | `copy-cro` **v1.0.1** (conflito corrigido) | `analytics-sem-rastreador` | — |
| Frontend | Playwright E2E (`gometa/web/e2e`) | **nova `playwright-e2e-gate`** | — | — |
| Frontend | Next.js App Router, Better Auth | `dev-ui-anti-slop` (parcial) | `nextjs-app-router-gate`, `better-auth-sessao` | docs não lidas |
| Frontend | Lighthouse, Oxlint, Reticle, ArtCraft | `lighthouse-a11y-gate`, `dev-ui-anti-slop`, `dev-reticle-verify`, `artcraft-*` | — | Figma MCP |
| Backend/dados | Postgres/Neon (gometa, crm, labmoveis, frameworks) | **nova `db-migracao-segura-postgres`** | — | — |
| Infra | Swarm rollback | `ops-lgpd-readiness` | — | — |
| Infra | Cloudflare Workers, n8n | — | rollback Worker, export n8n | comandos não confirmados |
| IA | servidor MCP próprio | **nova `mcp-server-hardening`** | — | — |
| IA | eval de prompt, PII | `aiex` (global, só n8n) | `prompt-eval-regression`, `pii-redacao-antes-llm` | API/CLI não confirmadas |

Dossiês: `docs-development/dossies/{council-emulacao,google,redes-sociais,marketing,frontend-design-dev,backend-dados-infra,engenharia-ia}.md`.

## 4. Revisão das 6 skills existentes e 4 novas

| Skill | Resultado | Motivo / evidência |
|---|---|---|
| `copy-marketing-council` | **revertida, sem mudança** | correção do dono: não duplicar protocolo genérico; 12 dossiês e lente BR intactos |
| `copy-cro` 1.0.0→1.0.1 | mantida | recomendava Microsoft Clarity; `jotabe.ia.br/docs/producao.md` (22/11/2026) proíbe rastreador de terceiro → condição + gate |
| `seo-geo-audit` 1.0.0→1.1.0 | mantida | passo 6 de Search Console (uso real em `jotabe.ia.br/docs/producao.md`); sem números, porque a doc oficial não foi lida |
| `social-instagram` / `-linkedin` / `-youtube` 1.0.0→1.0.1 | mantidas | scripts MIT copiados sem aviso de copyright → `LICENSE-UPSTREAM` + seção de fontes; heurísticas rotuladas |
| `council-deliberacao-tecnica` (nova) | **retirada** | duplicava protocolo genérico e cristalizava arquitetura provisória → proposta §5 |
| `playwright-e2e-gate` (nova) | mantida, **reescrita** | 1ª versão citava crm/labmoveis/jotabe.ia.br sem Playwright; uso real é `gometa/web/e2e` (fluxos encadeados, `retries: 0`, `scripts/dryrun.sh e2e`) |
| `db-migracao-segura-postgres` (nova) | mantida, ajustada | `pg_dump -Fc`/`pg_restore --list` lidos na doc do Postgres; gometa aplica migrações na partida da API (`gometa/README.md`) |
| `mcp-server-hardening` (nova) | mantida, ajustada | seções da spec MCP de segurança lidas; projeto não verificado (`creative-tools-gateway`) removido |

**Achado rejeitado:** Haiku de backend disse que `docker service rollback` não existe. Falso — `docker/cli/docs/reference/commandline/service_rollback.md`. `ops-lgpd-readiness` não foi alterada.

### Heurística × limite oficial (estado em 2026-12-10)

| Valor nas skills | Classificação |
|---|---|
| `pg_dump -Fc`, `pg_restore --list` | oficial (Postgres docs) |
| `docker service rollback` | oficial (docker/cli) |
| Playwright: locators, web-first, `install chromium --with-deps`, `--trace on` | oficial (best-practices-js.md) |
| Playwright no gometa: fluxos encadeados, `retries: 0` | prática do projeto |
| MCP: SSRF, token passthrough, privilégios mínimos | oficial (spec 2025-11-25) |
| IG 15–45s, ≤5 hashtags, ≤6 palavras/card; LI 900–1.300 chars, convite ≤200; YT 60/40 chars, Shorts 20–55s, ≤15 tags | **heurística do upstream — não reconferida** |
| Sitemap 50.000 URLs / 50 MB | não citado nas skills (não verificado) |

## 5. Proposta (não implementada): separação do protocolo de Council

Modelo futuro informado pelo dono, registrado aqui sem virar SOP:
- **Council** admite problema aberto; o **pai** compõe o conselho dinamicamente; **um filho por personagem**, sem subdelegação; cada filho carrega suas skills pelo Skill Gateway.
- **Junta** tem composição fixa (papéis do `#2`).
- **API Decisions Luna** e **regras determinísticas opcionais** devolvem resultado **junto** com os pareceres ao pai; **o pai decide**. Nenhum filho decide.

Separação proposta quando o runtime existir:
1. **Protocolo compartilhado** (um documento só, fora das skills de domínio): pergunta ou problema aberto declarado pelo pai; pareceres independentes (nenhum filho vê outro); anonimização/embaralhamento antes de comparar; comparação nas duas ordens contra viés de posição; tabela de discordâncias com a evidência que resolveria; bloco "evidência ausente"; teto de rodadas; saída estruturada devolvida ao pai junto com Luna/regras. Fontes: `karpathy/llm-council` (sem licença — só procedimento), `lm-sys/FastChat` llm_judge (Apache-2.0), `ag2ai/ag2` (Apache-2.0).
2. **Especificidade de marketing** (permanece em `copy-marketing-council`): 12 dossiês, cadeiras fixas do modo revisão de copy, dissidente designado, lente BR (WhatsApp, Pix, CDC/CONAR/LGPD), aviso de simulação, handoff para skills `copy-*`.
3. **Dependências antes de implementar**: campo de papel/contrato no schema e `skill_load` versionado (`#2` itens 2–4); decidir se o protocolo compartilhado vira skill `kind: proprietary-context` carregada por id ou contrato do Control Plane.

## 6. Pendências
1. Dono: rodar `uv run skill-gw validate`, `uv run skill-gw index`, `uv run pytest -q` nesta branch (ou liberar `uv run` para o agente). Não há CI no repo.
2. Reconferir em fonte oficial os limites das plataformas e do Search Console (WebSearch/WebFetch bloqueados).
3. Social: cobrir `ig-repurpose`, expandir `li-repurpose`, descrever as 5 checagens de `detect.py`, completar `ig-audit`.
4. Candidatas sem SOP: `email-sequencia-ptbr-lgpd`, `analytics-sem-rastreador`, `nextjs-app-router-gate`, `better-auth-sessao`, `prompt-eval-regression`, `pii-redacao-antes-llm`, rollback de Worker, export n8n.
5. Benchmark (`tests/test_search_benchmark.py`): adicionar consultas para as 3 skills novas depois que os testes puderem rodar.
6. Implementação do Council/Junta (§5) — fora desta missão.
