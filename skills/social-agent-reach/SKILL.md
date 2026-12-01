---
id: social-agent-reach
version: 1.0.0
kind: tool-playbook
projects: [gometa, jotabe.ia.br, frota]
domains: [research, social, youtube, web]
stack: [python, agent-reach]
triggers:
  - "pesquisar youtube reddit x via agent-reach"
  - "ler url social ou thread sem api paga"
  - "agent-reach pesquisa concorrentes"
requires_context:
  - "project:gometa"
requires_tools:
  - "agent-reach"
excludes_when:
  - "auditoria html tecnica ou crawling stealth de site"
steps_summary: "Verificar canal no agent-reach -> Rodar busca/leitura publica -> Extrair sinais estruturados -> Registrar fontes"
---

# Pesquisa Social & Web Pública com Agent-Reach

Use o CLI **`agent-reach`** (`Panniantong/Agent-Reach`) para pesquisar e ler conteúdos públicos de YouTube, Reddit, Twitter/X, GitHub e web sem depender de APIs pagas. Para auditoria técnica HTML ou scraping stealth de sites próprios/B2B, use `prospect-site-qualify` (`Scrapling`).

## Procedimento

1. **Verificar canais disponíveis localmente (sem rede)**:
   - Executar `agent-reach doctor --text` e `agent-reach channels`.
2. **Consultar rotas públicas primeiro**:
   - Usar `--backend public-web` quando quiser garantir acesso público sem browser local.
   - Para links específicos: `agent-reach read "<url>"`.
   - Para buscas por canal: `agent-reach <canal> <acao> <args>` (saída em JSON).
3. **Filtrar ruído antes de passar ao agente principal**:
   - Extrair apenas títulos, métricas públicas, URLs canônicas e trechos úteis em JSON/Markdown enxuto (usando `context-mode` se o retorno passar de 20 linhas).
4. **Citar proveniência real**:
   - Registrar URL exata, data da coleta e canal utilizado; nunca extrapolar métricas privadas que não vieram no JSON.

## Checklist

- [ ] Canal verificado via `agent-reach doctor --text`.
- [ ] Saída filtrada e compactada antes de entrar no contexto principal.
- [ ] Fontes e URLs preservadas com data da coleta.
