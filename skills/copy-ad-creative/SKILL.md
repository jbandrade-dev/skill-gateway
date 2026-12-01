---
id: copy-ad-creative
version: 1.0.0
kind: procedural-sop
projects: [jotabe.ia.br, gometa, labmoveis, crm]
domains: [marketing, ads, paid-media, copywriting, pt-br]
stack: []
triggers: ["criativo de anuncio", "ad creative", "meta ads", "google ads", "anuncio whatsapp", "variacoes de anuncio"]
requires_context: ["brand:jotabe-voice"]
requires_tools: []
excludes_when: ["orcamento de midia", "configuracao de pixel", "landing page completa"]
steps_summary: "Contexto e insumos reais -> Modo 1-4 -> Angulos e variacoes -> Limites plataforma -> Compliance BR/CDC/CONAR -> Gate"
---
# SOP: Criativos de Anúncio em PT-BR (Meta e Google Ads)

Cria e itera títulos, descrições, textos principais e ganchos para Meta (feed, Stories, Reels, clique para WhatsApp) e Google Ads (pesquisa responsiva), com LinkedIn e TikTok em segundo plano. Consultar [references/anuncios-ptbr.md](references/anuncios-ptbr.md), [references/hook-system.md](references/hook-system.md) e [references/platform-specs.md](references/platform-specs.md).

## Procedimento

1. **Carregar contexto e insumos reais**: Ler `brand:jotabe-voice`, `.agents/product-marketing.md` (inclusive `Aprendizados`) e `copy-escrita-ptbr`. Para lotes em escala, exigir acervo real (`winning-ads/`, `reviews/`, `comments/`, `conversas/` de WhatsApp anonimizadas pela LGPD); se não houver avaliações publicáveis, não usar prova social.
2. **Selecionar o modo de operação**:
   - *Modo 1 (Do zero)*: definir plataforma, formato, proposta de valor, diferencial, público específico e nível de consciência.
   - *Modo 2 (Iterar por dados)*: puxar métricas (CTR, conversão, custo por conversa no WhatsApp, ROAS; nunca aposentar antes de ~1.000 impressões), extrair padrões vencedores/perdedores e gerar novas variações.
   - *Modo 3 (Lote de estáticos)*: derivar conceitos ligados a fonte real explícita e nível de consciência.
   - *Modo 4 (Estratégia/Roadmap)*: cruzar desempenho, linguagem do cliente e orgânico usando [references/hook-system.md](references/hook-system.md).
3. **Estruturar 3 a 5 ângulos distintos e gerar variações**: Variar motivo do clique (dor concreta, resultado, curiosidade, comparação, identidade, contra a corrente; urgência/prova social só se reais), estrutura e abertura (evitar 10 anúncios começando igual). Para clique para WhatsApp, entregar peça única: texto principal + título + mensagem de boas-vindas + perguntas sugeridas.
4. **Validar limites exatos de caracteres (contando acentos e espaços)**:
   - *Google Ads RSA*: até 15 títulos (máx. 30 chars, cada um independente, sem `!` nem caixa alta), até 4 descrições (máx. 90 chars), 2 caminhos (15 chars).
   - *Meta*: texto principal (125 chars visíveis, máx. 2.200), título (40 recomendados), descrição (30 recomendados). Vídeo vertical 9:16 com área segura 720x1200.
   - *Secundários*: LinkedIn (intro 150/600, título 70/200), TikTok (80/100), X (280).
5. **Aplicar compliance brasileiro e anti-IA**:
   - *CDC/CONAR*: oferta vincula; sem superlativos sem prova ("o melhor", "nº 1"); dramatização/IA identificada; conselhos profissionais verificados.
   - *Meta/LGPD*: proibido "você" ligado a atributo pessoal; atenção a antes/depois de saúde; conversas de WhatsApp anonimizadas; quem clica para WhatsApp não entra em lista de marketing sem opt-in.
   - *Hipótese de teste*: sempre falseável, nomeando métrica e comparação (nunca usar nota de IA como validação).
6. **Rodar `vicios.mjs` e entregar por ângulo/CSV**: Verificar todo o lote com `node ../copy-escrita-ptbr/scripts/vicios.mjs`, cortar o que exceder limite e entregar organizado por ângulo (com contagem de chars) ou CSV + registro de iteração.

## Checklist de Gate
- [ ] Todo conceito/afirmação tem fonte real citada ou está marcado como `[FALTA: ...]`, `[CONFIRMAR: ...]` ou `[EXEMPLO]`.
- [ ] Contagem de caracteres conferida campo a campo contra os limites da plataforma (nenhum título > 30 no Google RSA).
- [ ] Conformidade checada contra CDC, CONAR, LGPD e política da Meta (zero atributo pessoal, zero superlativo sem prova).
- [ ] Lote verificado com `vicios.mjs` (zero clichês de anúncio como "Pare de rolar o feed", "Diga adeus", travessões).
