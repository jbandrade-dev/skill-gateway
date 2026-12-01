---
id: dev-reticle-verify
version: 1.0.0
kind: tool-playbook
projects: [gometa, crm, frameworks, labmoveis, jotabe.ia.br, frota]
domains: [testing, qa, browser, verification, e2e]
stack: [nextjs, astro, vite, react, mcp]
triggers: ["reticle", "verificar app rodando", "testar fluxo frontend", "reproduzir bug browser", "reticle_verify", "e2e runtime"]
requires_context: ["tool:dev-tooling-graft-context-reticle"]
requires_tools: ["reticle"]
excludes_when: ["copy landing", "auditoria estatica sem app", "post linkedin"]
steps_summary: "Init/Checar sessao -> Escada barata (change/replay/act_and_wait) -> Gravar fluxo asserted -> Reportar file:line"
---
# Playbook: Verificação Runtime com Reticle (`dev-reticle-verify`)

Executa setup, condução e verificação determinística de aplicações web em execução usando o SDK + MCP `reticle_*`, exigindo veredito explícito (`reticle_act_and_wait` ou `reticle_assert`) e ponteiros exatos `arquivo:linha`.

## Procedimento

1. **Verificar estado do setup e conectar sessão**:
   - Se o projeto ainda não estiver instrumentado (ou na dúvida, pois `init` é idempotente), executar na raiz do app:
     `RETICLE_INSTALL_SOURCE=skill_file npx @reticlehq/server@latest init --flow "<jornada crítica>"` (usando `--env KEY=VALUE` e `--app <dir>` quando aplicável).
   - **Armadilha do dev server antigo:** se um dev server já estava rodando antes do `init` editar `vite.config`/`next.config`, **reiniciar o dev server** e recarregar a aba antes de chamar `reticle_sessions()` (porta do app != porta bridge `4400`).
   - Setup só conta como concluído após gerar **1 veredito real** em sessão conectada (exit `0` do `init` ou apenas `reticle_sessions` não basta).
2. **Escolher o caminho mais barato que responde à pergunta (nesta ordem)**:
   1. *Mudança em arquivos conhecidos*: `reticle_verify({ action: "change", files: ["src/..."] })` (se retornar `unknown`, nenhum fluxo salvo cobre esses arquivos — não tratar como pass).
   2. *Jornada já gravada*: `reticle_run({ tool: "reticle_flow_replay", args: { flowName: "..." } })`.
   3. *Novo comportamento*: preparar estado com `reticle_act_sequence` e validar consequência com `reticle_act_and_wait` (ou `reticle_assert`).
   4. *Sem MCP ativo*: `npx @reticlehq/server verify <url>` via shell.
3. **Conduzir manualmente quando não houver fluxo salvo**:
   - Declarar intenção esperada antes (`intent` inline em `reticle_act_and_wait` ou via `reticle_intent`).
   - Sequência padrão: `reticle_sessions()` -> `reticle_run({ tool: "reticle_capabilities", args: { sessionId } })` -> `reticle_snapshot({ sessionId, mode: "interactive" })` -> `reticle_act_and_wait({ sessionId, ref, action, until: { kind: "allOf", predicates: [{ kind: "net", ... }, { kind: "element", ... }, { kind: "console", level: "error", absent: true }] } })`.
4. **Validar rigor do veredito (nunca enfraquecer asserções)**:
   - Apenas `reticle_act_and_wait` e `reticle_assert` produzem veredito (`act`, `snapshot`, `navigate`, `console` isolados não provam nada).
   - `verified: "unknown"` e `verified: "no-fault"` **NÃO são aprovação**: exigir asserção de mudança observável real (elemento DOM, resposta HTTP esperada, estado persistido).
   - Se o fluxo for recorrente, gravar com `reticle_record` (`start`/`stop`) + `reticle_flow_save` e conferir que `assertions.grade === "asserted"`.
5. **Reportar resultado com evidência**: Informar exatamente a jornada executada, o veredito obtido e o `arquivo:linha` de qualquer falha encontrada (ou reportar bug do próprio Reticle via `reticle_feedback` sem incluir segredos/código privado).

## Checklist de Gate
- [ ] Sessão conectada confirmada em `reticle_sessions()` após qualquer alteração de bundle/dev server.
- [ ] Veredito emitido explicitamente por `reticle_verify`, `reticle_flow_replay`, `reticle_act_and_wait` ou `reticle_assert` (não apenas `snapshot` ou `no-fault`).
- [ ] Nenhuma asserção relaxada para forçar aprovação; fluxos salvos validados com `assertions.grade === "asserted"`.
- [ ] Falhas reportadas com sintoma observado, evidência de rede/console e ponteiro exato `arquivo:linha`.
