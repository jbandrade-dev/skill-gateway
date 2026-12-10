---
id: tech:testing-quality-gates
kind: tech
title: Testes e gates de qualidade (Vitest, Playwright, Testing Library, pytest, ruff, go test, Reticle)
summary: Ferramentas de teste efetivamente usadas - Vitest 3-5 e Playwright 1.56-1.63 no front, Testing Library + jsdom, pytest/pytest-asyncio/respx/ruff no Python, go vet/test no Go e Reticle para verificação em runtime.
tags: [camada-stack, testing, circleci, vitest, playwright, testing-library, jsdom, pytest, pytest-asyncio, respx, ruff, go-test, go-vet, reticle, eslint, ci, quality-gate]
edges:
  - rel: uses_tool
    target: tool:dev-tooling-graft-context-reticle
---
# Testes e gates de qualidade

## Uso real (manifests lidos em 2026-12-10)

- **JS/TS:** Vitest em 21 projetos (3.2.x em gometa; 4.1 em Gabinete; 5.1 em canvas-infinity), `@playwright/test` em 14 (1.56-1.63), `@testing-library/react` + `jsdom` em 15, ESLint em 15 (`eslint-config-next` em 12).
- **Python:** pytest em 13 projetos, `pytest-asyncio`, `respx` (mock de httpx), `pytest-timeout`, `ruff`.
- **Go:** `go vet` + `go test` no build das imagens (ex.: `gometa-build.sh`).
- **Runtime:** `@reticle/*` em crm, design-system, MapaEleitoral.
- **CI:** runner auto-hospedado do GitHub Actions em VM KVM descartável por job (registro de 2026-10-28); CircleCI no jotabe.ia.br (2026-12-02).

## Status

- **Stack consolidado:** Vitest, Playwright, pytest e ruff aparecem em vários projetos ativos (contagens acima).
- **CI auto-hospedado:** runner `ci-cluster` no desktop - desconhecido hoje; última evidência 2026-10-28. jotabe.ia.br usa CircleCI (2026-12-02).

## Evidências

- Inventário `scripts/inventory_manifests.py` (2026-12-10).
- `D:\jotabdev\Lab\HOMELAB\stacks\README.md` (mtime 2026-10-28): linha `ci-runner` e seção GoMeta (`gometa-build.sh` = vet+test).
- `D:\jotabdev\jotabe.ia.br\docs\publicar.md:8,12-20` (CircleCI, 2026-12-02).

## Incertezas

- Três majors de Vitest convivem (3, 4, 5); compatibilidade e versões upstream **não verificadas** (pesquisa pública bloqueada).
