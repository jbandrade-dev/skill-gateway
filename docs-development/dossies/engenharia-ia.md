# Dossiê: Engenharia de IA

- Pesquisa: subagente Haiku (somente leitura), 2 rodadas, 2026-12-10. Revisão: Opus coordenador.
- Ferramentas: 1ª rodada Bash/WebSearch negados; 2ª rodada `gh api` GET funcionou (um `for` foi negado). WebFetch bloqueado. O coordenador leu os títulos e a mitigação de *Local MCP Server Compromise* da spec MCP via `gh api`.

## Fontes

| Repo/doc | Estrelas | Último push | Licença | Aproveitável | Recomendação |
|---|---|---|---|---|---|
| modelcontextprotocol/modelcontextprotocol (`docs/docs/2025-11-25/tutorials/security/security_best_practices.mdx`) | 9.883 | 2026-12-08 | NOASSERTION | confused deputy, token passthrough, SSRF, session hijacking, local server compromise, stdio em proxy (**seções reconferidas**) | fonte da `mcp-server-hardening` |
| modelcontextprotocol/inspector | 11.462 | 2026-12-10 | NOASSERTION | modo `--cli` (**reconferido**) | gate manual |
| promptfoo/promptfoo | 28.230 (reconferido) | 2026-12-10 | MIT | asserções, `assert-set` com threshold | fonte para SOP futura |
| data-privacy-stack/presidio (antes `microsoft/presidio`; a API redireciona) | 12.262 (reconferido) | 2026-12-07 | MIT | analyzer/anonymizer (API não lida) | fonte para SOP futura |
| BerriAI/litellm | 64.901 | 2026-12-10 | NOASSERTION | fallbacks/budgets (não lido) | já é proxy do stack |
| openai/codex | 137.859 | 2026-12-10 | Apache-2.0 | CLI em uso | referência |
| anthropics/skills | 206.617 | 2026-12-04 | null | skill-creator, mcp-builder (não lidos) | referência |
| obra/superpowers | 335.848 | 2026-12-10 | MIT | TDD/debug (não lido) | referência |
| confident-ai/deepeval | 20.176 | 2026-12-10 | Apache-2.0 | evals Python | alternativa |
| langfuse/langfuse | 38.466 | 2026-12-10 | NOASSERTION | tracing | fora da prioridade |
| huggingface/peft | 21.982 | 2026-12-10 | Apache-2.0 | LoRA | fora da prioridade |

## Matriz tecnologia → skill

| Tecnologia | Situação |
|---|---|
| VoiceStudio/TTS | coberto (`media-voicestudio-local`) |
| Vetorização Kaggle | coberto (`svg-vectorize-kaggle`) |
| **Servidor MCP próprio** | **criada `mcp-server-hardening`** |
| Eval de prompt com dataset dourado | lacuna parcial — `aiex` (global) cobre só n8n; candidata `prompt-eval-regression` (promptfoo) |
| PII antes da LLM (Presidio) | lacuna — candidata `pii-redacao-antes-llm` |
| Autoria de SKILL.md que passa no gate | lacuna parcial — o gate está em `AGENTS.md` |
| Hermes, LiteLLM, Codex, Antigravity | sem SOP local; delegação coberta por skills globais |

## Decisão do coordenador
`mcp-server-hardening` priorizada: o próprio `skill-gateway` é servidor MCP consumido por 4 agentes, e a fonte oficial foi lida. `prompt-eval-regression` e `pii-redacao-antes-llm` ficam candidatas: a sintaxe do CLI do promptfoo e a API do Presidio não foram confirmadas.
