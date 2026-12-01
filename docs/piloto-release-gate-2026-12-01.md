# Piloto Dry-Run: `release-production-gate` em `D:\jotabdev\jotabe.ia.br`

- **Data:** 2026-12-01
- **Alvo (somente leitura):** `D:\jotabdev\jotabe.ia.br` (commit `705a7e377ee48f4f49bb73a0a1124a1b8139227e`, worktree com modificações pré-existentes não tocadas pelo piloto)
- **Orquestrador executado:** `release-production-gate` (`v2.0.0`)
- **Artefatos de sandbox (fora do alvo):**
  - `C:\Users\jotab\security-audit-skill\jotabe.ia.br\run-2` (verificação de isolamento do sandbox)
  - `C:\Users\jotab\security-audit-skill\jotabe.ia.br\run-3` (execução completa de testes, build `--prod`, SAST estático e inspeção HTML/SEO/GEO em `/scratch`)

---

## Passo 0: Classificação da Solução e Rigor SDLC

- **Tipo de solução:** `site/landing` (site comercial estático multi-página em Node ESM customizado, sem banco de dados, servido por `nginx` atrás de Traefik/Cloudflare ou Vercel).
- **Pontuação na Matriz SDLC:**
  - Cliente final usa diretamente: **+2**
  - Dados pessoais ou sensíveis (formulário de contato / convite de e-mail): **+4**
  - Integrações externas (WhatsApp `wa.me` / webhook opcional `formEndpoint`): **+2**
  - Deploy em produção pública: **+2**
  - Demais critérios (impacto financeiro direto, impacto operacional diário, IA executando ação autônoma, login/permissões, banco de dados, parada crítica): **0**
  - **Total:** `10` pontos → **Classificação: `medium`** (`6–14`).
- **Impacto nos Gates:** Todos os gates web (`tests-and-build-gate`, `security-audit-gate` perfil `standard`, `seo-geo-audit`, `lighthouse-a11y-gate`, `ops-lgpd-readiness`) são obrigatórios; slots Onda 3 (`strix`, `artemis`) avaliados conforme aplicabilidade.

---

## Prova de Isolamento do Sandbox Docker (`scripts/run-security-audit-sandbox.ps1`)

Executado em `run-2` (`-VerifyIsolation`) com imagem `node:24-alpine`, `--network=none`, `--read-only`, `--cap-drop=ALL`, `--security-opt=no-new-privileges:true`, `--cpus=2`, `--memory=1g`, `--pids-limit=128`, alvo montado em `/target:ro` e escrita restrita a `/scratch:rw`:

```text
--- TEST 1: Target Read-Only (/target) ---
PASS: /target write blocked (touch: /target/.sandbox_ro_probe: Read-only file system )
--- TEST 2: Scratch Writable (/scratch) ---
PASS: /scratch writable (ok-1796154619)
--- TEST 3: No Egress Network (--network=none) ---
PASS: network egress blocked
=== ALL ISOLATION CHECKS PASSED ===
```

Variáveis de ambiente dentro do container (`ENV_KEYS`): apenas `HOME=/scratch`, `HOSTNAME`, `LANG=C.UTF-8`, `NODE_VERSION`, `PATH`, `PWD`, `SHLVL`, `TEMP=/scratch/tmp`, `TMP=/scratch/tmp`, `TMPDIR=/scratch/tmp`, `YARN_VERSION` — nenhuma credencial do host exposta.

---

## Execução dos Sub-Gates (Evidências Reais de `run-3` + Inspeção Estática)

### Gate 1 — `tests-and-build-gate` → **PASS**
Executado em cópia descartável `/scratch/site` dentro do container sem rede (`run-3`):
- `node --test tools/build/test.mjs`: **22/22 testes passando** (`0` falhas, `0` pulados, `768.84 ms`).
- `node build.mjs` e `node build.mjs --prod`: exit code **`0`** (7 páginas + `404.html` geradas em `dist/`).
- Avisos não-bloqueantes emitidos por `tools/build/check.mjs`:
  1. `formEndpoint` vazio em `site.config.mjs:25` (formulários abrem WhatsApp com mensagem pronta).
  2. Links `href="#"` sem destino: `Termos de uso` (`src/data/brand.mjs:56`), `Ver painel de exemplo` (`src/sections/home/performance.mjs:63`), `LinkedIn de João Andrade` (`src/pages/about.mjs:24`).
  3. Imagem `> 200 KB`: `/img/menu-a.jpg` (`293 KB`).
  4. `public/og.jpg` desatualizada em relação ao topo atual da home (`npm run images` pendente).

### Gate 2 — `security-audit-gate` → **WARN**
- **Segredos e `.env`:** zero arquivos `.env*`, `*.pem` ou `*.key` presentes no alvo; zero matches de chaves/tokens hardcoded (`AKIA*`, `sk-*`, `ghp_*`, `xox*`, chaves privadas) em `src/`, `tools/`, `deploy/`, `site.config.mjs`, `build.mjs`.
- **XSS / CSP / Headers (`vercel.json`, `deploy/nginx.conf`):**
  - CSP rigorosa configurada (`default-src 'self'`, `script-src 'self' 'sha256-...'`, `object-src 'none'`, `frame-ancestors 'none'`, `form-action 'self'`), além de `HSTS`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy` e `Permissions-Policy`.
  - Zero `eval()`, `new Function()`, `document.write()` ou `innerHTML` em `src/`; única ocorrência de `innerHTML` no grep foi fixture de teste em `tools/build/test.mjs:152`.
  - Zero atributos inline `onclick="..."` no HTML gerado (validado por `tools/build/check.mjs:80-81`).
- **Observações (`WARN`):**
  1. `Dockerfile:20-24` usa `FROM nginx:stable-alpine` sem diretiva `USER` explícita (worker nginx roda como usuário `nginx`, master process inicia como `root` na porta `80` — comum em nginx padrão, porém pode ser endurecido com `nginxinc/nginx-unprivileged` na porta `8080`).
  2. `style-src 'self' 'unsafe-inline'` em `vercel.json:14` e `deploy/nginx.conf:35` (necessário para estilos inline pontuais de animação `--d:...`, risco residual baixo sem input de usuário refletido em `style`).

### Gate 3 — `seo-geo-audit` → **WARN**
Inspeção direta do `dist/` construído em `/scratch/site/dist` (`run-3`):
- **`robots.txt`:** `User-agent: * / Allow: / / Sitemap: https://jotabe.ia.br/sitemap.xml`.
- **`sitemap.xml`:** lista as 5 URLs indexáveis (`https://jotabe.ia.br/`, `/precos`, `/sobre`, `/contato`, `/privacidade`), omitindo corretamente `/projetos` e `/artigos` (`index: false` em `site.config.mjs:97,104`).
- **Metadados e headings por página:**
  - `/` (`pt-BR`): `title` (54 chars), `desc` (147 chars), `canonical="https://jotabe.ia.br/"`, `robots="max-image-preview:large"`, `h1=["Agentes de IA no WhatsApp"]`, `imgNoAlt=0`.
  - `/precos`, `/sobre`, `/contato`, `/privacidade`: todos com `canonical` HTTPS, `robots="max-image-preview:large"`, `<h1>` único, `imgNoAlt=0`.
  - `/projetos` e `/artigos`: `robots="noindex, follow"` intencional (conteúdo em preparação).
- **JSON-LD (`schema.org`):**
  - `/` contém `@graph` válido com `["WebSite", "ProfessionalService"]`, `founder`, `PostalAddress`, `areaServed: "BR"`, `telephone: "+5521969901328"` e `sameAs`.
  - Páginas internas possuem `BreadcrumbList` sintaticamente válido.
- **GEO / AI Search Readiness:** `llms.txt` gerado na raiz com resumo do negócio, contato e links das 5 páginas indexáveis; HTML estático legível sem depender de JS para texto principal.
- **Motivo de `WARN`:**
  1. `public/og.jpg` está desatualizada frente ao hero atual (`check.mjs` avisa para rodar `npm run images`).
  2. Links `href="#"` remanescentes em páginas indexáveis (`Termos de uso`, `Ver painel de exemplo`, `LinkedIn de João Andrade`) geram `deadHrefHash` (`2` a `3` ocorrências por página).
  3. Páginas `/projetos` e `/artigos` ainda em `noindex, follow` e `sameAs` sem LinkedIn/YouTube/X preenchidos (`site.config.mjs:34-36`).

### Gate 4 — `lighthouse-a11y-gate` → **WARN**
- **Orçamento de primeira carga (medido por `build.mjs`):** `/` = `372 KB`, `/precos` = `235 KB`, `/sobre` = `239 KB`, `/contato` = `197 KB`, `/privacidade` = `198 KB`.
- **Fontes e mídia:** fontes self-hosted em `public/fonts` (Google Fonts removido); vídeos de fundo convertidos para carregamento lazy (`data-src`, `preload="none"`, capa `poster`); SVG sem metadados C2PA.
- **Acessibilidade estática (`src/style.css`, `src/main.js`, HTML gerado):**
  - `lang="pt-BR"` em todas as páginas; `imgNoAlt=0`.
  - `:focus-visible` estilizado (`src/style.css:50`), atributos ARIA dinâmicos em menu/abas/switch/FAQ (`src/main.js:6-7,119-126,171-175,191`) e suporte amplo a `@media (prefers-reduced-motion: reduce)` (`src/style.css:152,298,567,662,1319` e `src/main.js:94,131`).
- **Pendências (`WARN`):**
  1. `/img/menu-a.jpg` com `293 KB` (acima do limite interno de `200 KB` em `tools/build/check.mjs:50`).
  2. Lighthouse CLI / `@axe-core` dinâmico e inspeção visual responsiva via `reticle` (`390px`–`1440px`) não executados neste dry-run sem browser headless no container (`--network=none`), permanecendo como verificação dinâmica pendente antes do go-live final.

### Gate 5 — Slots Condicionais Onda 3
- **`usestrix/strix` (DAST em staging isolado):** **`SKIPPED`** — dry-run local em repositório estático sem deploy em staging ativo autorizado no escopo desta execução; recomendado após subir prévia em staging se o formulário passar a usar `formEndpoint`.
- **`google/artemis` (QA E2E Android via MCP):** **`SKIPPED`** — solução é `site/landing` web estático, sem empacotamento Capacitor/TWA/Android.
- **Nota pós-marco (`Egonex-AI/Understand-Anything`):** aplicável somente após correção dos bloqueios e aprovação de `GO`.

### Gate 6 — `ops-lgpd-readiness` → **FAIL (BLOQUEANTE)**
- **Healthcheck, limites e rollback:** `Dockerfile:24` e `deploy/stack.yaml:10-25` possuem `HEALTHCHECK`, limites (`0.50` CPU / `128M` RAM), `order: start-first` e `failure_action: rollback` configurados; estado canônico é stateless em Git + tag Docker imutável.
- **Política de Privacidade (`/privacidade`):** completa e aderente à LGPD (`src/data/privacy.mjs`), cobrindo controlador, bases legais (art. 7º), transferência internacional (art. 33), direitos (art. 18) e contato do encarregado.
- **Bloqueios críticos de conteúdo, contato e conformidade para publicação real (`FAIL`):**
  1. **Depoimentos fictícios e rascunhos não aprovados no ar em `/` (`src/sections/testimonials.mjs:4-32`):** itens 3 e 4 (`Renata Alves · clínica odontológica (exemplo)` e `Paulo Mendes · imobiliária (exemplo)`) são explicitamente **FICTÍCIOS**, e itens 1 e 2 são rascunhos pendentes de aprovação (`HANDOFF.md:16-17`). Publicar prova social fictícia em site comercial gera risco jurídico/reputacional e quebra veracidade comercial.
  2. **Logos/menções não alinhadas e ativos pendentes (`HANDOFF.md:16`, `src/sections/home/features.mjs:108`, `src/sections/home/product.mjs:83-84`):** `anthropic` e `claude` ainda aparecem na grade de integrações/fluxo apesar da pendência registrada em `HANDOFF.md:16`; o botão `"Ver painel de exemplo"` (`src/sections/home/performance.mjs:63`) aponta para `href="#"`.
  3. **E-mail corporativo e links legais pendentes de confirmação/destino (`site.config.mjs:18,39`, `src/data/brand.mjs:56`, `HANDOFF.md:49-50`):** `contato@jbandrade.com` (usado inclusive como canal oficial do encarregado LGPD em `src/pages/privacy.mjs:23` e `llms.txt`) está pendente de confirmação pelo proprietário em `HANDOFF.md:49`; `"Termos de uso"` continua com `href: '#'`.

---

## Tabela de Veredito Consolidada

| Gate | Skill / Slot | Status | Evidências & Bloqueios |
|---|---|---|---|
| 1 | `tests-and-build-gate` | **PASS** | `22/22` testes (`node --test tools/build/test.mjs`) e `node build.mjs --prod` (`exit 0`) executados em `/scratch` dentro do sandbox `run-3`. |
| 2 | `security-audit-gate` | **WARN** | Sandbox Docker validado (`run-2`: `--network=none`, `/target:ro`, `/scratch:rw`). Zero segredos/XSS/SQLi; `WARN` para `nginx` sem `USER` explícito e `'unsafe-inline'` em `style-src`. |
| 3 | `seo-geo-audit` | **WARN** | `title`, `description`, `canonical`, `robots.txt`, `sitemap.xml`, `llms.txt` e JSON-LD (`WebSite`, `ProfessionalService`, `BreadcrumbList`) válidos; `WARN` para `og.jpg` desatualizada, links `href="#"` e `/projetos` + `/artigos` em `noindex`. |
| 4 | `lighthouse-a11y-gate` | **WARN** | Primeira carga `193–372 KB`, fontes locais, `imgNoAlt=0`, ARIA e `prefers-reduced-motion` presentes; `WARN` por `/img/menu-a.jpg` (`293 KB`) e ausência de Lighthouse/@axe-core dinâmico no runner sem browser. |
| 5a | `usestrix/strix` (Onda 3) | **SKIPPED** | Site estático sem staging dinâmico autorizado neste dry-run local. |
| 5b | `google/artemis` (Onda 3) | **SKIPPED** | Não aplicável (não empacotado com Capacitor/TWA/Android). |
| 6 | `ops-lgpd-readiness` | **FAIL** | `HEALTHCHECK`/Swarm/rollback OK, porém **bloqueado** por depoimentos fictícios/não aprovados (`src/sections/testimonials.mjs:4-32`), CTA morto `"Ver painel de exemplo"` (`href="#"`), logos `Anthropic`/`Claude` pendentes e e-mail LGPD `contato@jbandrade.com` + `Termos de uso` (`href="#"`) não confirmados (`HANDOFF.md:16,49-50`). |

---

## Decisão Final

> **DECISÃO: NO-GO**

Apesar de a base técnica (`tests-and-build-gate`, CSP, SEO estrutural, `llms.txt`, `Dockerfile` e `deploy/stack.yaml`) estar sólida e passar nos testes automatizados em sandbox, o **`ops-lgpd-readiness` falhou (`FAIL`)** por pendências reais de produção listadas no próprio projeto e confirmadas no código:

1. Remover ou substituir os depoimentos fictícios/não aprovados em `src/sections/testimonials.mjs:4-32`.
2. Corrigir ou remover o botão sem destino `"Ver painel de exemplo"` (`src/sections/home/performance.mjs:63`), `"Termos de uso"` (`src/data/brand.mjs:56`) e `LinkedIn de João Andrade` (`src/pages/about.mjs:24`).
3. Confirmar `site.email` (`contato@jbandrade.com` em `site.config.mjs:18`) usado na Política de Privacidade (canal LGPD) e remover/atualizar referências pendentes a `Anthropic`/`Claude` (`src/sections/home/features.mjs:108`, `src/sections/home/product.mjs:83-84`).
4. Regerar `public/og.jpg` (`npm run images`), comprimir `/img/menu-a.jpg` (`<= 200 KB`) e rodar Lighthouse/`reticle` em prévia local (`390px`–`1440px`) antes de reavaliar para **`GO`**.
