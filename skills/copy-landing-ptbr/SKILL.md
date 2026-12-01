---
id: copy-landing-ptbr
version: 2.0.0
kind: procedural-sop
projects: [jotabe.ia.br, gometa, labmoveis, crm]
domains: [marketing, copywriting, landing-page]
stack: [astro, nextjs, tailwind]
triggers: ["landing page", "copy home", "headline", "pagina de vendas", "texto do site", "hero section", "copywriting"]
requires_context: ["brand:jotabe-voice", "project:jotabe-ia-br"]
requires_tools: []
excludes_when: ["cold email B2B", "post linkedin", "roteiro reel", "revisao pontual sem texto novo"]
steps_summary: "Contexto e Aprendizados -> Diagnostico A/B/C -> Divida e Trave -> Hero + Secoes -> Prova e Recusa -> vicios.mjs -> Gate"
---
# SOP: Copywriting de Páginas e Landing Pages em PT-BR

Redige ou reestrutura páginas de conversão (home, landing page, preços, serviço, sobre) em PT-BR natural com afirmações sustentadas por prova. Referência de fórmulas de título e encaixe mensagem-mercado em [references/formulas-ptbr.md](references/formulas-ptbr.md).

## Procedimento

1. **Carregar contexto, Aprendizados e Restrições**: Ler `brand:jotabe-voice`, `project:jotabe-ia-br` e `.agents/product-marketing.md` (se existir). Ângulos já testados não voltam como novidade; linhas aprovadas entram travadas e só mudam sob pedido explícito. Carregar também `copy-escrita-ptbr`.
2. **Diagnosticar o modo antes de escrever (declarar em 1 linha com evidência)**:
   - *A (Em branco ou genérico)*: montar o argumento a partir dos fatos do contexto, sem inventar número, cliente ou resultado.
   - *B (Voz real presente)*: restaurar o rascunho preservando vocabulário, ênfase e ângulo do autor, consertando apenas o ponto enterrado, abstrações e vícios.
   - *C (Edição pontual)*: alterar somente o trecho pedido e o mínimo ao redor; não reescrever o restante.
3. **Executar protocolo Divida e Trave (seção por seção)**: Para cada unidade (título, subtítulo, CTA, corpo de seção, bloco de prova), gerar 2 a 3 versões, escolher a melhor, corrigir seu pior defeito, rodar os 4 testes de linha (`copy-escrita-ptbr`) e travar antes de montar o fluxo completo.
4. **Estruturar dobra inicial e seções centrais**:
   - *Hero*: aplicar mudança `desconforto atual -> situação melhor -> caminho` e o teste "Agora você consegue...". Subtítulo amplia com diferencial e mecanismo. CTA único com verbo + o que a pessoa recebe/faz (ex.: informar explicitamente quando abre o WhatsApp).
   - *Ordem*: Prova verificável -> Problema em cena concreta -> Solução e benefícios (3 a 5 reais) -> Como funciona (passos reais) -> Objeções/FAQ -> CTA final.
   - *Por tipo de página*: Home (roteia intenções); Landing (1 mensagem, 1 CTA casado com origem do tráfego); Preços (ajuda a escolher; explica "sob proposta"); Serviço (recurso -> benefício -> resultado); Sobre (história ligada ao benefício + CTA).
5. **Aplicar regra de afirmação com prova e recusa com caminho**: Nunca publicar afirmação sem fonte; se faltar evidência, recusar a frase e indicar exatamente qual prova a liberaria (`[FALTA: ...]`, `[CONFIRMAR: ...]`, `[EXEMPLO]`). Rodar `Teste do deixa-quieto` nos modos B e C para desfazer alterações sem ganho mensurável.
6. **Validar PT-BR e entregar com Gate**: Rodar `node ../copy-escrita-ptbr/scripts/vicios.mjs` no rascunho. Entregar diagnóstico, copy por seção, alternativas de título/CTA, checagem de evidências e resultado do linter. Nunca alterar código de produção nem publicar sem aprovação explícita.

## Checklist de Gate
- [ ] Diagnóstico (A/B/C) declarado e textos aprovados anteriores preservados.
- [ ] Toda afirmação numérica, prazo, garantia ou comparação possui fonte real ou marcação `[FALTA: ...]` / `[CONFIRMAR: ...]` / `[EXEMPLO]`.
- [ ] CTA principal usa verbo + benefício/destino explícito (ex.: avisa que abre WhatsApp) e sem clichês fracos ("Saiba mais", "Clique aqui").
- [ ] Linter `vicios.mjs` executado: zero travessões em elementos curtos, zero termos proibidos (`brand:jotabe-voice`) e máximo de 1 recurso retórico por tipo em cada seção.
- [ ] Aprovação explícita solicitada antes de editar arquivos do site ou publicar.
