# Dossiê: Frontend e ferramentas de design/desenvolvimento

- Pesquisa: subagente Haiku (somente leitura), 2 rodadas, 2026-12-10. Revisão: Opus coordenador.
- Ferramentas: 1ª rodada Bash, WebSearch, WebFetch e Context7 negados/bloqueados; 2ª rodada `gh api` GET funcionou, mas docs grandes foram truncados pelo hook do context-mode. O coordenador leu trechos do `best-practices-js.md` do Playwright via `gh api` + `grep`.

## Fontes

| Repo | Estrelas | Último push | Licença | Aproveitável | Recomendação |
|---|---|---|---|---|---|
| vercel/next.js | 144.057 | 2026-12-10 | MIT | upgrade 15, App Router (`docs/01-app/02-guides/upgrading/version-15.mdx`, não lido) | fonte para SOP futura |
| microsoft/playwright | 102.255 | 2026-12-10 | Apache-2.0 | `docs/src/best-practices-js.md` (**seções verificadas pelo coordenador**) | fonte da `playwright-e2e-gate` |
| shadcn-ui/ui | 130.425 | 2026-12-10 | MIT | CLI/registry | referência |
| withastro/astro | 64.677 | 2026-12-10 | NOASSERTION | build estático, CSP | licença a confirmar |
| better-auth/better-auth | 31.057 | 2026-12-10 | MIT | sessão (docs não lidas) | fonte para SOP futura |
| tailwindlabs/tailwindcss | 99.242 | 2026-12-09 | MIT | — | referência |
| GoogleChrome/lighthouse | 31.349 | 2026-12-02 | Apache-2.0 | gate de performance | já em `lighthouse-a11y-gate` |
| oxc-project/oxc | 23.889 | 2026-12-10 | MIT | Oxlint | já em `dev-ui-anti-slop` |
| colinhacks/zod | 44.676 | 2026-12-02 | MIT | validação | referência |
| anthropics/skills | 206.617 | 2026-12-04 | null (licença por skill) | frontend-design, webapp-testing | conferir licença por skill |
| vercel-labs/agent-skills | 35.765 | 2026-11-20 | null | react-best-practices | conferir licença |

## Matriz tecnologia → skill

| Tecnologia | Situação |
|---|---|
| Lighthouse / a11y | coberto (`lighthouse-a11y-gate`) |
| Oxlint / TS anti-slop | coberto (`dev-ui-anti-slop`) |
| Tailwind / shadcn | coberto parcial (`dev-ui-anti-slop`) |
| Reticle | coberto (`dev-reticle-verify`) |
| ArtCraft (11 apps) | coberto (`artcraft-*`) |
| **Playwright E2E** | **criada `playwright-e2e-gate`** |
| Next.js 15 App Router (cache, server actions) | lacuna — candidata `nextjs-app-router-gate` |
| Better Auth (sessão, cookies, rotação) | lacuna — candidata `better-auth-sessao` |
| Astro estático + CSP | lacuna parcial (`lighthouse-a11y-gate` passo 4) |
| Figma MCP (design-to-code) | lacuna (`artcraft-fig` cobre FigCraft) |
| Zod, nuqs, decimal.js | baixa prioridade |

## Decisão do coordenador
Criada só a `playwright-e2e-gate`, porque foi a única com fonte oficial efetivamente lida. A 1ª versão listava crm/labmoveis/jotabe.ia.br, que **não** usam Playwright (nenhum `@playwright/test`/`playwright.config`); a versão final cobre só o uso real em `gometa/web/e2e` e respeita a configuração do projeto (fluxos encadeados, `workers: 1`, `retries: 0`). Next.js e Better Auth ficam como candidatas até as docs serem lidas.
