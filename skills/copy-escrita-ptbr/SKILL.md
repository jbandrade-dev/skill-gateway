---
id: copy-escrita-ptbr
version: 1.0.0
kind: procedural-sop
projects: [jotabe.ia.br, gometa, labmoveis, crm]
domains: [marketing, copywriting, pt-br, editing]
stack: [nodejs]
triggers: ["escrita ptbr", "texto parece ia", "humanizar texto", "revisar portugues", "vicios de ia", "tom brasileiro"]
requires_context: ["brand:jotabe-voice"]
requires_tools: []
excludes_when: ["codigo fonte", "deploy producao", "auditoria de seguranca"]
steps_summary: "Fatos e ficha -> Redacao direta -> 4 testes de linha -> Cota retorica -> vicios.mjs -> Gate"
---
# SOP: Escrita Comercial em PT-BR (Anti-IA e Anti-Tradução)

Padroniza qualquer texto comercial em português do Brasil para soar como conversa direta entre pessoas reais, sustentada por fatos verificáveis. Use em conjunto com `copy-landing-ptbr`, `copy-editing`, `copy-ad-creative`, `copy-offers` e `copy-social`.

## Procedimento

1. **Carregar voz e contexto**: Ler `brand:jotabe-voice` e o documento comercial do projeto (`.agents/product-marketing.md` quando existir). Nunca inventar caso, número, cliente ou depoimento; ausências recebem `[FALTA: ...]`, suposições `[CONFIRMAR: ...]` e ilustrações `[EXEMPLO]`.
2. **Preencher a ficha silenciosa antes de redigir**: Definir quem lê e de onde vem, o que já sabe, qual decisão precisa tomar, qual a única ação esperada, quem escreve e a lista de fatos confirmados.
3. **Atacar as três causas de texto de IA na ordem**:
   - *Falta de matéria-prima*: substituir abstrações ("mais eficiência") por fato concreto (prazo, cena, etapa, objeto).
   - *Molde do inglês*: eliminar excesso de possessivos ("seu/sua"), Title Case, "através de", gerúndio de arremate (", garantindo...") e contraste encenado ("não é X, é Y").
   - *Piloto automático retórico*: respeitar a cota máxima por seção (no máximo 1 tríade, 1 fragmento, 1 pergunta real do leitor e 1 contraste).
4. **Aplicar regras de estilo e pontuação PT-BR**:
   - Fato antes de adjetivo; benefício do cliente antes da tecnologia (trocar "IA" por "funcionário rápido" para testar clareza).
   - Sujeito que age + voz ativa ("Ligo o WhatsApp à agenda", não "Realizamos a integração").
   - Zero travessões (`—`) em título, subtítulo, CTA, anúncio e post curto (no máximo 2 em texto longo); zero `!` em site; títulos só com a primeira letra maiúscula; padrão brasileiro (`R$ 1.500`, `98,7%`, `7 a 30 dias`).
   - Evitar gíria forçada ("bora", "partiu", "top", "sem mimimi").
5. **Rodar os 4 testes em cada linha crítica (título, subtítulo, card, CTA)**:
   - *Dá para ver?* Traz cena ou objeto concreto?
   - *Dá para provar ou desmentir?* Afirmação falseável vence adjetivo.
   - *O concorrente assinaria?* Se servir para qualquer agência, reescrever ou marcar `[FALTA: diferencial]`.
   - *Você diria isso no balcão?* Ler em voz alta como conversa de balcão; se soar como release ou post de coach, reescrever.
6. **Executar linter e segunda passada**: Rodar `node scripts/vicios.mjs <arquivo.md>` e consultar [references/vicios-ptbr.md](references/vicios-ptbr.md), [references/vocabulario-ptbr.md](references/vocabulario-ptbr.md) e [references/ritmo-e-transicoes.md](references/ritmo-e-transicoes.md). Checar frases > 25 palavras, 3+ possessivos por frase e vícios de segunda geração (frase de sabedoria final, esperteza encenada, seções idênticas).

## Checklist de Gate
- [ ] Fatos, números e prazos rastreados no contexto ou marcados com `[FALTA: ...]`, `[CONFIRMAR: ...]` ou `[EXEMPLO]`.
- [ ] Cada título, subtítulo e CTA passou em pelo menos 3 dos 4 testes de linha.
- [ ] Script `node scripts/vicios.mjs` executado e alertas avaliados (zero travessões em peça curta, zero contraste encenado automático).
- [ ] Texto respeita posicionamento e limites de exposição de `brand:jotabe-voice`.
