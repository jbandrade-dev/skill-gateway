---
id: playwright-e2e-gate
version: 1.0.0
kind: procedural-sop
projects: [gometa]
domains: [testing, e2e, frontend, qa]
stack: [playwright, typescript, pnpm]
triggers: ["teste e2e", "playwright test", "rodar e2e do gometa", "teste de ponta a ponta", "escrever spec playwright"]
requires_context: ["project:gometa"]
requires_tools: []
excludes_when: ["scraping com playwright python", "verificacao manual com reticle", "teste unitario"]
steps_summary: "Escopo de fluxos -> Locators por papel/rotulo -> Assercoes web-first -> Estado e dependencias declarados -> Rodar pela pilha de dry run -> Diagnostico de falha -> Veredito"
---
# SOP: Gate de Testes E2E com Playwright

Uso real verificado em 2026-12-10: `gometa/web/e2e/` (`@playwright/test` 1.63.0, `playwright.config.mjs`, script `pnpm e2e`, executado por `scripts/dryrun.sh e2e`). Complementa `dev-reticle-verify` (verificação runtime pontual) e `tests-and-build-gate` (unitários/build). Scraping com Playwright em Python (`frameworks`) está fora de escopo.

## Procedimento

1. **Escolher os fluxos**: Só fluxos que o usuário vê e que quebram receita ou acesso. Testar comportamento visível, não detalhe de implementação. *(oficial: "Test user-visible behavior")*
2. **Escrever locators por papel ou rótulo**: `page.getByRole(...)`, `getByLabel`, `getByText`, com encadeamento e `filter`; não usar XPath nem classe CSS gerada. Rascunho opcional com `npx playwright codegen <url>`. *(oficial: "Use locators", "Generate locators")*
3. **Usar asserções web-first**: `await expect(locator).toBeVisible()` / `toHaveText(...)`; proibido `page.waitForTimeout` e asserção manual sobre valor lido. *(oficial: "Use web first assertions")*
4. **Declarar estado e dependências**: O padrão oficial é teste isolado. No `gometa` os fluxos dependem um do outro por decisão do projeto (`fullyParallel: false`, `workers: 1`, `retries: 0`, comentário no config) — manter essa configuração; spec nova declara no topo de qual fluxo anterior depende. Não chamar serviço de terceiro real: interceptar com `page.route`. *(oficial: "Make tests as isolated as possible", "Avoid testing third-party dependencies"; exceção: prática do projeto)*
5. **Rodar pela pilha do projeto**: No `gometa`, `scripts/dryrun.sh e2e` (reset + up + `pnpm e2e` + down). Não subir segundo servidor nem apontar para produção; `E2E_BASE_URL` só para a pilha de dry run.
6. **Diagnosticar falha**: O dry run usa `--trace off` e `screenshot: "only-on-failure"` (saída em `.dryrun/e2e`). Para investigar, repetir só a spec que falhou com `--trace on` e abrir com `npx playwright show-trace`. *(oficial: "Debugging on CI", `--trace on`)*
7. **Lint dos testes**: Se o projeto tiver ESLint em TS, ativar `@typescript-eslint/no-floating-promises` para pegar `await` esquecido. *(oficial: "Lint your tests")*
8. **Emitir veredito**: `FAIL` se qualquer fluxo crítico falhar ou houver `test.only`/`test.skip` sem motivo escrito; `PASS` com número de testes e tempo total.

## Checklist de Gate
- [ ] `scripts/dryrun.sh e2e` (ou `pnpm e2e` contra a pilha de dry run) terminou com 0 falhas.
- [ ] Zero `waitForTimeout`, zero `test.only`, e todo `test.skip` com motivo no código.
- [ ] Locators por papel/rótulo/texto; nenhum seletor por classe CSS gerada.
- [ ] Dependência entre specs declarada no topo de cada spec nova.
- [ ] Evidência de falha anexada (screenshot de `.dryrun/e2e` ou trace).

## Fontes
- Oficial: `microsoft/playwright`, `docs/src/best-practices-js.md` (102.255 estrelas em 2026-12-10, Apache-2.0) — seções lidas pelo coordenador; rótulos *(oficial)* acima.
- Prática do projeto: `gometa/web/e2e/playwright.config.mjs`, `gometa/web/package.json`, `gometa/scripts/dryrun.sh` (lidos em 2026-12-10).
- Dossiê: `docs-development/dossies/frontend-design-dev.md`.
