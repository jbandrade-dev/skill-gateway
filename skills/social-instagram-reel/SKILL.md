---
id: social-instagram-reel
version: 1.0.0
kind: procedural-sop
projects: [jotabe.ia.br, labmoveis]
domains: [marketing, social, instagram, video]
stack: [voicestudio]
triggers: ["instagram reel", "roteiro reel", "video curto", "gancho instagram", "reels", "script video"]
requires_context: ["brand:jotabe-voice", "tool:media-voicestudio-kaggle"]
requires_tools: []
excludes_when: ["post linkedin", "landing page", "auditoria de seguranca"]
steps_summary: "Angulo -> 3 Ganchos 3s -> Roteiro falado + Texto tela -> Beat Sheet -> Lint PT-BR -> Gate"
---
# SOP: Roteiro de Instagram Reel

## Procedimento
1. **Definir um único corte de ideia**: Escolher 1 problema real da rotina do cliente ou 1 entrega concreta (nunca tentar explicar 3 serviços no mesmo vídeo).
2. **Propor 3 ganchos para os primeiros 3 segundos**: Combinar frase falada curta (<= 10 palavras) com texto na tela que cria contraste direto sem clickbait falso.
3. **Escrever roteiro falado + texto na tela (beat sheet)**: Estruturar em blocos temporais (`0-3s` Gancho, `3-15s` Problema concreto, `15-35s` Demonstração/Mecanismo real, `35-45s` Fechamento + 1 CTA).
4. **Preparar áudio/locução quando aplicável**: Se não houver gravação ao vivo, gerar trilha no VoiceStudio seguindo o ritmo pausado definido no beat sheet.
5. **Executar Lint PT-BR anti-IA**: Remover travessões, palavras de slop ("jornada", "segredo", "virar o jogo") e checar conformidade com os limites de exposição de `brand:jotabe-voice`.
6. **Gate de revisão**: Validar duração total (<= 60s) e pedir aprovação do João antes de gravar ou agendar no Postiz.

## Checklist de Gate
- [ ] Gancho testado nos primeiros 3 segundos com texto na tela legível.
- [ ] Apenas 1 CTA no fechamento (sem pedir curtir, salvar, comentar e mandar DM ao mesmo tempo).
- [ ] Zero métricas inventadas ou exposição de clientes/política.
