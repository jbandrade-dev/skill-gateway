---
id: mcp-server-hardening
version: 1.0.0
kind: procedural-sop
projects: [frota]
domains: [mcp, security, ai-engineering, agents]
stack: [mcp, python, fastapi, typescript]
triggers: ["endurecer mcp server", "revisar seguranca de mcp", "criar tool mcp", "novo servidor mcp", "mcp stdio seguro"]
requires_context: []
requires_tools: []
excludes_when: ["apenas consumir mcp de terceiro", "auditoria completa de seguranca do repo"]
steps_summary: "Inventario de tools -> Schema e limites de input -> Menor privilegio -> SSRF e token passthrough -> Timeouts e tamanho -> Logs sem PII -> Teste com Inspector -> Veredito"
---
# SOP: Endurecimento de Servidor MCP

Para criar ou revisar um servidor MCP próprio (ex.: `skill-gateway`, ainda em desenvolvimento). Os passos vêm da spec MCP, não da arquitetura atual de nenhum servidor; limites citados como exemplo (ex.: Top-5 do `skill_search`) são regras do `AGENTS.md` deste repositório. Auditoria ampla do repositório fica com `security-audit-gate`.

## Procedimento

1. **Inventariar as tools**: Tabela `tool` | `inputs` | `efeito` (leitura, escrita local, rede, execução de processo) | `dados sensíveis tocados`. Tool com escrita ou execução precisa de justificativa em uma linha.
2. **Validar todo input**: Schema estrito por tool (tipos, `maxLength`, enums, faixas numéricas, rejeitar campos extras). Caminho de arquivo: resolver e confirmar que fica dentro da raiz permitida (bloquear `..`, links simbólicos para fora, caminhos absolutos não autorizados).
3. **Aplicar menor privilégio**: Servidor roda com o mínimo de acesso a arquivos, rede e processos; escopos/permissões mínimos (*scope minimization*). Nenhum comando arbitrário vindo do modelo vira `subprocess` sem allowlist.
4. **Bloquear SSRF e token passthrough**: Tool que faz requisição de saída valida esquema e host contra allowlist e recusa IPs privados/metadados de nuvem. O servidor não repassa ao serviço downstream um token recebido do cliente que não foi emitido para ele.
5. **Limitar tempo e tamanho**: Timeout por tool e teto de bytes/itens na resposta (ex.: `skill_search` <= 5 candidatos). Erro de validação volta como erro MCP estruturado, nunca como stack trace.
6. **Logar sem PII**: Registrar tool, duração, status e ids; não registrar conteúdo bruto de input/arquivo quando puder conter dado pessoal ou segredo.
7. **Testar**: Testes automatizados do projeto (`uv run pytest -q` no `skill-gateway`) cobrindo input inválido, caminho fora da raiz e resposta truncada; inspeção manual com `npx @modelcontextprotocol/inspector --cli <comando-do-servidor>` (pacote de terceiro — rodar só na máquina do dono, não em agente sem aprovação).
8. **Emitir veredito**: `FAIL` se houver escrita/execução sem allowlist, caminho que escapa da raiz, requisição de saída sem validação de host ou segredo em log; `WARN` se faltar timeout ou teto de resposta; `PASS` caso contrário.

## Checklist de Gate
- [ ] Inventário de tools com efeito declarado.
- [ ] Input fora do schema e caminho com `..` retornam erro estruturado (coberto por teste).
- [ ] Nenhuma requisição de saída sem allowlist de host; nenhum token do cliente repassado adiante.
- [ ] Timeout e teto de resposta definidos por tool.
- [ ] Log de teste sem conteúdo de input sensível nem segredo.

## Fontes
- MCP spec, *Security Best Practices* (`modelcontextprotocol/modelcontextprotocol`, `docs/docs/2025-11-25/tutorials/security/security_best_practices.mdx`; 9.883 estrelas, push 2026-12-08) — seções verificadas em 2026-12-10: *Confused Deputy*, *Token Passthrough*, *SSRF*, *Session Hijacking*, *Local MCP Server Compromise* (sandbox, privilégios mínimos, acesso restrito a arquivos/rede), *stdio Transport Security in Proxy Scenarios*.
- `modelcontextprotocol/inspector` README (11.462 estrelas): modo `--cli` verificado; flags de método não verificadas nesta sessão.
- Dossiê: `docs-development/dossies/engenharia-ia.md`.
