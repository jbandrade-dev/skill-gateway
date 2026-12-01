---
id: romaneio-skp-sandbox
version: 1.0.0
kind: procedural-sop
projects: [labmoveis]
domains: [cad, marcenaria, romaneio, calculation]
stack: [astro, nodejs, decimal-js, postgres, n8n]
triggers: ["romaneio", "arquivo skp", "sketchup", "moveis planejados", "lista de corte", "sandbox romaneio"]
requires_context: ["project:labmoveis", "tech:web-next-astro-shadcn"]
requires_tools: []
excludes_when: ["copy landing", "post linkedin", "prospeccao b2b"]
steps_summary: "Validar entrada SKP/Planilha -> Rodar motor sandbox decimal.js -> Conferir chapas/fitas -> Simular webhook n8n -> Gate"
---
# SOP: Execução em Sandbox de Romaneio / `.skp` (`labmoveis`)

## Procedimento
1. **Isolar arquivo de entrada no sandbox**: Copiar o `.skp` ou planilha de peças para diretório de teste isolado; nunca rodar experimento direto sobre pedido de produção.
2. **Validar dimensões e espessuras**: Conferir unidade (mm), espessura nominal de MDF/compensado, sentido do veio e lados de fita de borda antes do cálculo.
3. **Executar motor determinístico (`decimal.js`)**: Rodar `npm test` e `node n8n/simular-pedido.ts` garantindo aritmética decimal exata sem ponto flutuante nativo (`float`).
4. **Conferir totalizadores e exportação**: Comparar área de chapas, metragem de fita de borda e integridade do arquivo gerado via `write-excel-file`.
5. **Testar integração n8n em ambiente controlado**: Disparar `node n8n/testar-webhook.ts` contra endpoint de sandbox e confirmar idempotência no PostgreSQL.
6. **Gate de liberação**: Só promover regra de cálculo nova após 100% dos casos de regressão baterem até a segunda casa decimal.

## Checklist de Gate
- [ ] Cálculos executados exclusivamente com `decimal.js` (zero `Number` float em soma/área).
- [ ] Saída Excel/JSON conferida contra pedido de referência em sandbox.
- [ ] Suíte `tests/**/*.test.ts` passando sem regressões.
