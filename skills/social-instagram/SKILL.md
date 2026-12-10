---
id: social-instagram
version: 1.0.1
kind: procedural-sop
projects: [jotabe.ia.br, labmoveis, gometa]
domains: [marketing, social, instagram, reels, carousels]
stack: [python, voicestudio]
triggers: ["instagram", "roteiro reel", "carrossel instagram", "legenda instagram", "stories instagram", "auditoria instagram", "perfil instagram"]
requires_context: ["brand:jotabe-voice", "tool:media-voicestudio-kaggle"]
requires_tools: []
excludes_when: ["post linkedin", "roteiro youtube longo", "anuncio pago meta ads"]
steps_summary: "Modo e voz -> Regras de formato -> 3 ganchos/rascunho -> Scorers e linters locais -> Revisao anti-slop -> Gate"
---
# SOP: Operação Completa de Instagram (Reels, Carrossel, Legenda, Stories e Auditoria)

Consolida criação, otimização de perfil, auditoria por métricas e engajamento no Instagram com linters e scorers executáveis em `scripts/`. Sempre carregar junto `copy-escrita-ptbr` para textos em português.

## Procedimento

1. **Carregar voz, restrições e definir fluxo**: Ler `brand:jotabe-voice` e o histórico/voz do projeto. Identificar a frente da tarefa e carregar a referência correspondente:
   - *Reels*: [references/reels.md](references/reels.md) (`scripts/hookscore.py`, `scripts/beats.py`, `scripts/hooks.json`).
   - *Carrossel 1080x1350*: [references/carousels.md](references/carousels.md).
   - *Legenda, Comentários e DMs*: [references/captions.md](references/captions.md) (`scripts/caption.py`).
   - *Stories e funil DM*: [references/stories.md](references/stories.md).
   - *Auditoria, Perfil (100 pts), Swipe e Plano*: [references/audit.md](references/audit.md) (`scripts/rubric.json`, `scripts/swipe.py`).
2. **Aplicar regras estruturais do formato escolhido**:
   - *Reels*: 15–45s; gancho falado + card no frame 1 + movimento em `0:00–0:02`; zona segura `y=230..1440` com `230px` livres à direita; máx. 6 palavras por card; 1 único CTA + eco de loop no final.
   - *Carrossel*: 6–10 slides; capa <= 6 palavras afastadas 120px das bordas; máx. 25 palavras/slide; slide de recap autossuficiente + 1 CTA.
   - *Legenda*: decidir **Job A** (vídeo já tem gancho -> abrir com CTA/contexto) vs **Job B** (carrossel/foto -> gancho nos 125 chars visíveis); máx. 5 hashtags específicas; termos de busca orgânica no corpo; sem URL no corpo.
   - *Stories*: 3–7 frames; rosto/mão no frame 1; figurinha de ação no frame 4; zona segura `y=250..1600`.
3. **Gerar opções e executar ferramentas locais de verificação**:
   - Em Reels, propor 3 ganchos de fórmulas distintas de `scripts/hooks.json`, ranquear com `python scripts/hookscore.py` (exigir >= 50) e validar ritmo com `python scripts/beats.py --target <seg>`.
   - Em legendas, validar com `python scripts/caption.py --keywords "..."`.
   - Em textos em inglês usar `scripts/humanize.py` + `scripts/detect.py` (`PASS >= 70` e nenhuma checagem `< 55`); em textos PT-BR rodar `node ../copy-escrita-ptbr/scripts/vicios.mjs`.
4. **Aplicar higiene de prova e políticas da plataforma**: Nunca inventar métricas, clientes ou resultados (`{{numero}}` ou `[FALTA: ...]`). Nunca automatizar DM fria, scraping ou postagem automática; automação só para entrega de keyword comentada via ferramenta oficial/aprovada.
5. **Gate de entrega**: Entregar peça pronta para cópia, tabela de auditoria ou plano semanal. Nunca publicar ou agendar sem aprovação explícita.

## Checklist de Gate
- [ ] Formato escolhido respeita limites rígidos (15–45s em Reels, <= 6 palavras/card, <= 125 chars visíveis em legenda Job B, <= 5 hashtags, zona segura).
- [ ] Scripts locais aplicáveis executados (`hookscore.py`, `beats.py`, `caption.py`, `vicios.mjs` ou `detect.py`) sem falhas bloqueantes.
- [ ] Apenas 1 CTA por peça e zero números/clientes inventados; aderente a `brand:jotabe-voice`.
- [ ] Entregue exclusivamente como rascunho/roteiro aguardando confirmação explícita para publicar.

## Fontes e licença
- Adaptado de `Jakeschincariol/instagram-agent-skill` (12.886 estrelas em 2026-12-10, push 2026-09-13), licença MIT, Copyright (c) 2026 Jake Schincariol. `scripts/` e dados (`hooks.json`, `slop.json`, `rubric.json`) são cópias; o aviso de copyright e o texto da licença estão em `LICENSE-UPSTREAM`.
- Limites de plataforma nas `references/` são em parte heurísticas editoriais do upstream e não foram reconferidos em fonte oficial em 2026-12-10 (ver `docs-development/dossies/redes-sociais.md`).
