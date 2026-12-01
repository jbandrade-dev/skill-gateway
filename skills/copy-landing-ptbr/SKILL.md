---
id: copy-landing-ptbr
version: 1.0.0
kind: procedural-sop
projects: [jotabe.ia.br, gometa, labmoveis, crm]
domains: [marketing, copywriting, landing-page]
stack: [astro, nextjs, tailwind]
triggers: ["landing page", "copy home", "headline", "pagina de vendas", "texto do site", "hero section"]
requires_context: ["brand:jotabe-voice", "project:jotabe-ia-br"]
requires_tools: []
excludes_when: ["cold email B2B", "post linkedin", "roteiro reel", "instagram reel"]
steps_summary: "Briefing -> Fatos -> 3 Hooks -> Rascunho -> Lint PT-BR -> Gate"
---
# SOP: Copy de Landing Page em PT-BR

## Procedimento
1. **Carregar fatos verificados**: Ler `brand:jotabe-voice` e o arquivo de contexto comercial do projeto antes de redigir qualquer linha. Marcar lacunas como `LACUNA` em vez de inventar dados.
2. **Definir dor, público e alternativa**: Explicitar quem decide (ex.: dono de PME), contra qual alternativa a página compete (planilha manual, chatbot de menu, agência) e qual a próxima ação (WhatsApp ou diagnóstico de 30 min).
3. **Gerar 3 opções de headline + subheadline**: Aplicar conversa direta de dono para dono, citando objeto concreto (WhatsApp, planilha, atendimento) sem jargão técnico nem promessa garantida de vendas.
4. **Escrever seções na ordem**: Hero -> Problema concreto -> Como funciona em passos curtos -> Diferenciais com mecanismo real (ex.: mascaramento de dados) -> FAQ de objeções -> CTA único.
5. **Executar Lint PT-BR anti-IA**: Remover travessões (`—`), proibir termos como "revolucionário", "disruptivo", "alavancar", "especialista", "sênior", e checar se toda prova usada tem fonte real.
6. **Gate de aprovação**: Apresentar opções + rascunho ao João; nunca publicar nem alterar arquivo de produção sem confirmação explícita.

## Checklist de Gate
- [ ] Nenhuma métrica, cliente ou depoimento inventado.
- [ ] Zero uso de "sênior", "especialista", "expert" ou travessões.
- [ ] CTA leva para ação real existente (WhatsApp ou diagnóstico gratuito de 30 min).
