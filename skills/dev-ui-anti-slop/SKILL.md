---
id: dev-ui-anti-slop
version: 1.0.0
kind: procedural-sop
projects: [jotabe.ia.br, gometa, labmoveis, crm, frameworks, frota]
domains: [frontend, ui, accessibility, performance, seo, typescript]
stack: [nextjs, astro, react, tailwind, shadcn, oxlint, typescript]
triggers: ["ui anti slop", "revisar ui", "limpar interface", "acessibilidade wcag", "motion performance", "metadata seo", "oxlint anti slop"]
requires_context: ["tech:web-next-astro-shadcn"]
requires_tools: []
excludes_when: ["backend go puro", "copy landing sem codigo", "post linkedin"]
steps_summary: "Rastrear superficie e DESIGN.md -> Baseline visual -> A11y e motion -> Metadata/TS anti-slop -> Gates lint/build"
---
# SOP: Auditoria e Deslop de UI, Acessibilidade, Motion e TypeScript

Elimina padrões genéricos de UI ("AI slop") e vícios de TypeScript/Oxlint em projetos Next.js, Astro, React, Tailwind e shadcn/ui, preservando a identidade visual do sistema existente. Catálogo completo em [references/rules-catalog.md](references/rules-catalog.md).

## Procedimento

1. **Mapear superfície e sistema de design vigente**:
   - Verificar `DESIGN.md`, tokens CSS/Tailwind e primitivos já existentes (`shadcn/ui`, `Radix`, `Base UI`). Nunca inventar paleta ou misturar duas bibliotecas de primitivos na mesma superfície.
   - Em auditoria read-only (`improve-ui`), provar cada achado com **Contrato** (regra/token real), **Runtime** (caminho importado/renderizado) e **Correção única**.
2. **Aplicar Baseline UI e eliminar AI slop visual**:
   - Usar `h-dvh` (nunca `h-screen`), `safe-area-inset` em fixos, escala fixa de `z-index`, `text-balance` em títulos, `text-pretty` em corpo, `tabular-nums` em métricas/tabelas e `cn()` para classes.
   - Proibir gradientes roxos/multicoloridos, efeitos glow como CTA primário e animações não solicitadas. Limitar a **1 cor de destaque por view** e dar **1 próxima ação clara** a empty states.
   - Usar `AlertDialog` para ações destrutivas, esqueletos estruturais em loading, erro inline próximo à ação e nunca bloquear `paste` em inputs.
3. **Corrigir Acessibilidade (WCAG) e Performance de Motion**:
   - *A11y*: usar `<button>`/`<a>`/`<input>` nativos (nunca `<div onClick>`), `aria-label` em botões só-ícone (`aria-hidden="true"` no SVG), `aria-describedby` + `aria-invalid` em erros de formulário, `aria-live` para erros críticos e foco preso/restaurado em diálogos.
   - *Motion*: animar apenas `transform` e `opacity` (<= `200ms`), respeitar `prefers-reduced-motion`, pausar loops off-screen, evitar `blur()` > 8px e nunca intercalar leituras e escritas de layout no mesmo frame.
4. **Auditar Metadados HTML e Higiene TypeScript (`anti-slop`)**:
   - *Metadados*: fonte única por página sem tags duplicadas; alinhar `title`, `description`, `canonical` e `og:url`; imagens OG com URL absoluta; JSON-LD apenas refletindo conteúdo real.
   - *TypeScript/Oxlint*: eliminar `as unknown as T`, widening para `unknown`/`object`/`Record<string, unknown>`, `filter().map()` encadeado desnecessário, spreads acumulativos em `reduce`, `typeof` ad-hoc fora de borda (usar Zod/parser), mocks de módulo (`vi.mock`) e exigir `// SAFETY: ...` antes de type assertions inevitáveis.
5. **Executar verificação técnica**: Rodar `lint` / `oxlint` / `typecheck` / `build` do projeto alvo (e `dev-reticle-verify` quando houver fluxo interativo rodando). Nunca suprimir regra de lint nem mascarar tipos para forçar aprovação.

## Checklist de Gate
- [ ] Zero mistura de primitivos de UI, zero `h-screen`, zero gradientes/glows não solicitados e respeita tokens/identidade do projeto.
- [ ] Controles interativos nativos com nomes acessíveis (`aria-label`), foco/teclado funcional e erros ligados via `aria-describedby`.
- [ ] Animações restritas a compositor (`transform`, `opacity`), metadados sem duplicação e URLs OG/canonical consistentes.
- [ ] Sem casts em cadeia, `unknown` vazando em assinaturas ou type assertions sem `// SAFETY:`; `lint` e `typecheck` verdes.
