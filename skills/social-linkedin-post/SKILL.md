---
id: social-linkedin-post
version: 1.0.0
kind: procedural-sop
projects: [jotabe.ia.br, frota]
domains: [marketing, social, linkedin]
stack: []
triggers: ["post linkedin", "publicacao linkedin", "texto linkedin", "hook linkedin", "carrossel linkedin"]
requires_context: ["brand:jotabe-voice"]
requires_tools: []
excludes_when: ["instagram reel", "roteiro reel", "landing page", "deploy producao"]
steps_summary: "Tese real -> 3 Hooks -> Rascunho curto -> Filtro de voz -> Anti-slop -> Gate"
---
# SOP: Post de LinkedIn na Voz do João

## Procedimento
1. **Validar aderência ao `brand:jotabe-voice`**: Confirmar que o tema não toca política, trabalhos públicos, empresa Criar fora da Experiência, clientes finais ou infraestrutura interna.
2. **Gerar 3 opções de hook (primeiras 2 linhas)**: Escrever aberturas diretas antes do corte "ver mais", partindo de situação real de rotina, marcenaria/vendas ou construção de sistema.
3. **Redigir rascunho em primeira pessoa**: Usar frases curtas, parágrafos de 1 a 2 linhas, português simples e no máximo 1 posicionamento central (ex.: entender a rotina antes de automatizar).
4. **Aplicar filtro anti-alegação**: Garantir que não há métricas inventadas, posicionamento acima de pleno ("sênior", "especialista", "SQL avançado") nem promessa garantida de vendas.
5. **Executar revisão anti-IA**: Eliminar travessões (`—`), emojis excessivos e termos da lista de slop PT-BR.
6. **Gate de publicação**: Entregar bloco pronto para cópia e aguardar "sim" explícito do João; nunca publicar automaticamente.

## Checklist de Gate
- [ ] Sem travessões, sem "sênior/especialista", sem números inventados.
- [ ] Nenhum cliente, domínio ou trabalho político citado.
- [ ] Bloco final aguarda aprovação explícita antes de postar.
