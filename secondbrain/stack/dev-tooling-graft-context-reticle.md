---
id: tool:dev-tooling-graft-context-reticle
kind: tool
title: Dev Tooling (graft, context-mode, reticle)
summary: "Ferramentas internas de engenharia usadas pelos agentes: graft para navegação de símbolos, context-mode para economia de contexto e reticle para verificação runtime."
tags: [camada-stack, interno, graft, context-mode, reticle, tooling, testing, runtime, verification]
edges: []
---
# Dev Tooling (`graft`, `context-mode`, `reticle`)

## Status (auditoria 2026-12-10)

- **Interno, em uso nesta máquina:** os três aparecem ativos na própria sessão desta auditoria (hook do graft no prompt, context-mode indexando saídas grandes, servidor MCP do reticle configurado).
- `@reticle/*` em manifests de crm, design-system e MapaEleitoral; pastas `graft/` geradas em vários repositórios (artefato gerado, não versionar).

## Uso

- **`graft`:** consulta estrutural do código (definições, chamadores e impacto) antes de abrir arquivos grandes.
- **`context-mode`:** saídas grandes ficam indexadas fora da janela de contexto.
- **`reticle`:** verificação runtime da aplicação no navegador com veredito e ponteiro `arquivo:linha`.

## Evidências

- Inventário `scripts/inventory_manifests.py` (2026-12-10): `@reticle` em 4 projetos.
- Observação direta da sessão de auditoria de 2026-12-10 (ferramentas carregadas).

## Incertezas

- Versões instaladas não registradas nesta auditoria.
