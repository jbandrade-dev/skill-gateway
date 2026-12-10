---
id: social-linkedin
version: 1.0.1
kind: procedural-sop
projects: [jotabe.ia.br, frota]
domains: [marketing, social, linkedin, b2b]
stack: [python]
triggers: ["linkedin", "post linkedin", "carrossel linkedin", "comentario linkedin", "inbox linkedin", "perfil linkedin", "auditoria linkedin"]
requires_context: ["brand:jotabe-voice"]
requires_tools: []
excludes_when: ["instagram reel", "roteiro youtube", "landing page"]
steps_summary: "Voz e frente -> Regras formato/limites -> 3 hooks/rascunho -> Anti-slop PT-BR/EN -> Gate de aprovacao"
---
# SOP: Operação Completa de LinkedIn (Posts, Carrosséis, Comentários, Inbox e Auditoria)

Consolida escrita de posts, carrosséis em PDF, comentários estratégicos, convites/DMs, triagem de inbox, auditoria e otimização de perfil no LinkedIn. Para textos em PT-BR, aplicar sempre junto `copy-escrita-ptbr`.

## Procedimento

1. **Validar voz, limites de exposição e carregar frente**: Ler `brand:jotabe-voice` (respeitar posicionamento máximo pleno, zero política/clientes não autorizados/infra interna/contratante fora da Experiência). Carregar a referência do fluxo solicitado:
   - *Posts e reaproveitamento*: [references/posts.md](references/posts.md) (`scripts/hooks.json`).
   - *Carrosséis em documento PDF*: [references/carousels.md](references/carousels.md).
   - *Comentários, respostas e DMs*: [references/comments.md](references/comments.md).
   - *Triagem de inbox (5 buckets)*: [references/inbox.md](references/inbox.md).
   - *Auditoria, Perfil (100 pts) e Plano*: [references/audit.md](references/audit.md) (`scripts/rubric.json`).
2. **Aplicar regras estruturais do formato**:
   - *Post*: 900–1.300 chars; linha 1 sozinha cabendo em **~140 chars no mobile**; linha 2 entrega o payoff da linha 1; parágrafos de 1–3 linhas; 1 virada + 1 fechamento específico; zero links no corpo (1º comentário); máx. 3 hashtags.
   - *Carrossel PDF*: 8–12 slides `1080x1350`; capa <= 6 palavras; máx. 25 palavras/slide; recap autossuficiente + 1 CTA + texto de 2–3 linhas no post.
   - *Comentários*: 2–4 frases em 1 dos 9 tipos (sem "Ótimo post" nem emoji inicial); em respostas aos próprios posts, triar em `LEAD / SUBSTANCE / PEER / SUPPORT / NOISE`.
   - *Convites/DMs*: convite <= **200 caracteres** sem pedido (exibir contagem); msg 1 após 1 dia com valor antes do pedido e sem link de calendário; máx. 2 follow-ups (`+4d`, `+10d`); <= 20 convites/dia.
3. **Gerar opções e executar revisão anti-IA**:
   - Propor 3 ganchos de fórmulas distintas de `scripts/hooks.json` antes de redigir o post vencedor (ou 2 comentários de tipos distintos).
   - Em PT-BR: rodar `node ../copy-escrita-ptbr/scripts/vicios.mjs` (zero travessões, zero "broetry", zero "sênior/especialista", zero números inventados).
   - Em inglês: rodar `python scripts/humanize.py` e `python scripts/detect.py` (`PASS >= 70`, nenhuma métrica `< 55`).
4. **Respeitar limites operacionais da plataforma**: Proibido automatizar postagem, comentários, convites ou scraping de feed/inbox via navegador. Tudo sai como rascunho para execução manual pelo usuário.
5. **Gate de entrega**: Apresentar bloco pronto para cópia (ou plano/auditoria/triagem) e aguardar confirmação explícita antes de publicar ou registrar histórico.

## Checklist de Gate
- [ ] Limites estruturais respeitados (linha 1 <= 140 chars mobile, post 900–1.300 chars, convite <= 200 chars, zero links no corpo do post).
- [ ] Regras de `brand:jotabe-voice` respeitadas (posicionamento <= pleno, zero exposição de clientes/política/contratante/infra).
- [ ] Checagem anti-IA executada (`vicios.mjs` em PT-BR ou `detect.py` em EN) e zero métricas inventadas.
- [ ] Aprovação explícita do usuário solicitada antes de publicar qualquer item.

## Fontes e licença
- Adaptado de `Jakeschincariol/linkedin-agent-skill` (4.369 estrelas em 2026-12-10, push 2026-09-17), licença MIT, Copyright (c) 2026 Jake Schincariol. `scripts/` e dados (`hooks.json`, `slop.json`, `rubric.json`) são cópias; o aviso de copyright e o texto da licença estão em `LICENSE-UPSTREAM`.
- Limites como convite <= 200 chars e post 900–1.300 chars vêm do upstream e não foram reconferidos em fonte oficial em 2026-12-10 (ver `docs-development/dossies/redes-sociais.md`).
