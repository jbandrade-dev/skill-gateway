---
id: social-youtube
version: 1.0.1
kind: procedural-sop
projects: [jotabe.ia.br, frota]
domains: [marketing, social, youtube, video, seo]
stack: [python, yt-dlp, voicestudio]
triggers: ["youtube", "roteiro youtube", "titulo youtube", "thumbnail youtube", "retencao youtube", "capitulos youtube", "shorts youtube"]
requires_context: ["brand:jotabe-voice", "tool:media-voicestudio-kaggle"]
requires_tools: []
excludes_when: ["instagram reel", "post linkedin", "landing page"]
steps_summary: "Voz e frente -> Regras formato -> Ferramentas scripts/ -> Revisao anti-IA -> Gate de aprovacao"
---
# SOP: Operação Completa de YouTube (Roteiro, Packaging, Retenção, SEO e Shorts)

Consolida roteirização (21 fórmulas), packaging (título + thumbnail), diagnóstico de retenção/auditoria, edição por transcrição, capítulos, SEO, comentários, pesquisa viral e recortes Shorts com validadores executáveis em `scripts/`.

## Procedimento

1. **Carregar voz, restrições e frente de trabalho**: Ler `brand:jotabe-voice` e o histórico do canal. Nunca inventar números, casos ou resultados. Carregar a referência da tarefa:
   - *Roteiro (21 fórmulas, 15s iniciais) e Edição EDL*: [references/scripts.md](references/scripts.md) (`scripts/hookscore.py`, `scripts/hooks.json`, `scripts/deadair.py`).
   - *Packaging (Título + Thumbnail)*: [references/packaging.md](references/packaging.md) (`scripts/title.py`).
   - *Retenção, Auditoria e Pesquisa Outlier*: [references/retention.md](references/retention.md) (`scripts/retention.py`, `scripts/swipe.py`).
   - *SEO, Capítulos, Comentários e Plano*: [references/seo.md](references/seo.md) (`scripts/chapters.py`).
   - *Recortes para Shorts (20–55s)*: [references/shorts.md](references/shorts.md).
2. **Aplicar regras objetivas e executar os linters locais**:
   - *Roteiro*: escrever 5 ganchos de fórmulas distintas, pontuar com `python scripts/hookscore.py` e entregar os 2 melhores; `0:15–0:45` sem vinheta ou pedido de inscrição; marcar `[ON SCREEN: ...]` em todo beat; estimar a **150 ppm**; **1 único CTA**.
   - *Packaging*: gerar 10 títulos e validar com `python scripts/title.py` (corte mobile **40 chars**, desktop **60 chars**, máx. **2 palavras em CAIXA ALTA**, thumbnail <= **3 palavras** sem repetir o título).
   - *Retenção / Edição*: rodar `python scripts/retention.py` para isolar o maior vazamento (Hook Leak < 25% em 30s, Cliffs ou Slide) e `python scripts/deadair.py` para EDL de silêncios/repetições.
   - *Capítulos*: validar com `python scripts/chapters.py` garantindo `00:00`, >= 3 capítulos, >= 10s cada, títulos de 3–5 palavras.
   - *SEO / Shorts / Comentários*: primeiras 2 linhas com termos de busca + <= 15 tags; Shorts autossuficientes (20–55s) com nova linha inicial e ponto de loop; respostas de comentário < 30 palavras.
3. **Revisar naturalidade da fala**: Para roteiros e textos em PT-BR, passar por `copy-escrita-ptbr` (`node ../copy-escrita-ptbr/scripts/vicios.mjs`) garantindo frases faláveis sem travessões ou clichês de IA.
4. **Gate de entrega**: Entregar apenas blocos prontos para cópia, EDL ou diagnóstico priorizado. Nunca publicar nem automatizar sessão logada. Fechar perguntando se publica ou ajusta.

## Checklist de Gate
- [ ] Scripts locais aplicáveis executados (`hookscore.py`, `title.py`, `retention.py`, `chapters.py`, `deadair.py` ou `swipe.py`) sem violação de limites.
- [ ] Primeiros 15s do roteiro sem vinheta/pedido de inscrição e com `[ON SCREEN: ...]` em cada beat.
- [ ] Título (<= 40 chars sujeito mobile / <= 60 desktop) e thumbnail (<= 3 palavras) não repetem texto entre si.
- [ ] Capítulos começam em `00:00` (>= 3 blocos >= 10s) e zero números/provas inventadas.

## Fontes e licença
- Adaptado de `Jakeschincariol/youtube-agent-skill` (9.470 estrelas em 2026-12-10, push 2026-09-16), licença MIT, Copyright (c) 2026 Jake Schincariol. `scripts/` e `hooks.json` são cópias; o aviso de copyright e o texto da licença estão em `LICENSE-UPSTREAM`.
- 60/40 chars de título e 20–55s de Shorts são cortes de exibição/heurísticas editoriais, não limites oficiais; não reconferidos em fonte oficial em 2026-12-10 (ver `docs-development/dossies/redes-sociais.md`).
