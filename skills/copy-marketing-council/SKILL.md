---
id: copy-marketing-council
version: 1.0.0
kind: procedural-sop
projects: [jotabe.ia.br, gometa, labmoveis, crm]
domains: [marketing, strategy, positioning, review, pt-br]
stack: []
triggers: ["conselho de marketing", "marketing council", "opinar posicionamento", "revisao de copy por especialistas", "debate estrategico"]
requires_context: ["brand:jotabe-voice"]
requires_tools: []
excludes_when: ["escrever pagina final sem decisao", "auditoria tecnica de codigo"]
steps_summary: "Contexto e modo -> Selecao conselheiros + dissidente -> Lente BR -> Falas + Discordancias -> Sintese"
---
# SOP: Conselho Simulado de Marketing (Com Lente Brasileira)

Aplica as lentes documentadas de 12 estrategistas (`references/advisors/*.md`) para expor trade-offs reais em decisões de posicionamento, oferta, canal ou revisão de copy antes de executar.

## Procedimento

1. **Carregar contexto e definir o modo**: Ler `brand:jotabe-voice`, `.agents/product-marketing.md` (não reabrir o que testes reais já encerraram em `Aprendizados`) e `copy-escrita-ptbr` (obrigatória no modo revisão de copy). Escolher o modo:
   - *Opinião rápida*: 1 conselheiro.
   - *Sessão do conselho (padrão)*: 3 a 5 conselheiros — incluir obrigatoriamente **>= 1 dissidente designado** (ex.: Dunford/Godin/Schwartz vs Sharp; Hormozi/Halbert/Brunson vs Sutherland/Godin).
   - *Conselho completo*: todos os 12 (apenas decisões estratégicas de alto risco).
   - *Revisão de copy*: cadeiras fixas Ogilvy, Schwartz, Handley + 1 dissidente (Sutherland, Halbert ou Hopkins), classificando cada apontamento como *Argumento* (prioridade) ou *Linguagem* (item de `vicios-ptbr.md`).
2. **Carregar dossiês necessários**: Ler apenas os arquivos dos conselheiros sentados em `references/advisors/` (ex.: `april-dunford.md`, `alex-hormozi.md`, `eugene-schwartz.md`, `david-ogilvy.md`, `byron-sharp.md`, `rory-sutherland.md`).
3. **Aplicar a Lente Brasileira obrigatória**: Traduzir métodos anglo-saxões para a realidade local:
   - Conversão de PME via conversa no **WhatsApp** (não checkout self-serve).
   - Ceticismo do público com promessas amplas de IA e chatbots de menu.
   - Ticket e pagamento de PME (Pix, parcelado, setup + manutenção mensal, orçamento restrito de mídia).
   - Sazonalidade BR e restrições legais (CDC, CONAR, LGPD, políticas Meta).
4. **Executar regras inegociáveis de fundamentação**:
   - Declarar no topo que é **simulação** baseada em obras publicadas e que veredito/nota simulada **não valida conversão** (quem decide é `copy-ab-testing` ou `copy-customer-research`).
   - Nunca inventar citações literais sem fonte verificada no dossiê; nunca atribuir opinião real sobre a empresa do usuário; nunca sugerir usar casos/depoimentos inexistentes.
5. **Entregar mapa de discordâncias e síntese acionável**: Apresentar falas ancoradas nos métodos de cada dossiê (2 a 4 parágrafos cada), listar 2 a 4 conflitos reais com qual evidência os resolveria, e fechar com *Síntese do presidente* contendo `Fazer`, `Sinal de alerta`, `Transferência para o Brasil` e skills de execução (`copy-landing-ptbr`, `copy-offers`, `copy-cro`, etc.).

## Checklist de Gate
- [ ] Aviso explícito de que é simulação e que nota/veredito não entra como aprendizado `ativo`.
- [ ] Pelo menos 1 dissidente real incluído para evitar conselho que apenas concorda.
- [ ] Lente brasileira aplicada explicitamente na síntese ("Transferência para o Brasil").
- [ ] Zero citações inventadas e zero fatos/provas inexistentes sugeridos como reais.
