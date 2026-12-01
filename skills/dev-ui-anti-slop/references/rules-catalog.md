# Catálogo Técnico de Regras (`dev-ui-anti-slop`)

## 1. Regras Visuais, Layout e Motion (`ui-skills`)
- **Stack:** defaults do Tailwind CSS, `cn` (`clsx` + `tailwind-merge`), primitivos acessíveis já presentes no projeto (`Radix` / `Base UI` / `React Aria`) sem misturar sistemas na mesma superfície.
- **Viewport e camadas:** usar `h-dvh` (nunca `h-screen`), `safe-area-inset` em elementos fixos, escala fixa de `z-index`, `size-*` para quadrados.
- **Tipografia e cor:** `text-balance` em títulos, `text-pretty` em parágrafos, `tabular-nums` em números/tabelas, zero `tracking-*` arbitrário, no máximo 1 cor de destaque por tela, zero gradientes roxos/multicoloridos ou glows como affordance primária, zero animações não solicitadas.
- **Interação e a11y:** `AlertDialog` para ações destrutivas, esqueletos estruturais de loading, erros exibidos junto ao campo com `aria-describedby` + `aria-invalid`, nunca bloquear paste em `input`/`textarea`, botões só-ícone com `aria-label` e ícone `aria-hidden="true"`, foco preso em modais e restaurado ao fechar, nunca `div`/`span` clicável sem semântica nativa (`button`/`a`).
- **Motion:** animar apenas `transform` e `opacity` (<= `200ms` para feedback, `ease-out` na entrada), respeitar `prefers-reduced-motion`, pausar animações fora de tela (`IntersectionObserver`), evitar `blur()` > 8px ou contínuo, nunca intercalar leitura e escrita de layout no mesmo frame (usar FLIP ou CSS Scroll/View Timelines).
- **Metadados:** 1 única origem por página (sem duplicar `title`/`description`/`canonical`/`robots`), `og:url` == `canonical`, imagens OG com URL absoluta, JSON-LD apenas para conteúdo realmente renderizado.

## 2. Regras TypeScript / Oxlint (`dmmulroy/anti-slop`)
Quando o projeto usar TypeScript com Oxlint (`oxlint.config.ts` / Vite+ `vp check`):
- **Zero widening e casts inseguros:** evitar `no-chained-type-assertions` (`as unknown as T`), `no-known-value-widening`, `no-widen-then-assert`, `no-unknown-parameters`, `no-unknown-returns`, `no-unknown-type-aliases`, `no-object-parameters`, `no-unsafe-dictionary-type` (`Record<string, unknown>` -> usar schema/tipo explícito ou `satisfies`).
- **Boundary parsing em vez de `typeof` ad-hoc:** `no-runtime-typeof` (preferir Zod/validação de borda; sondas `typeof x === "undefined"` permitidas).
- **Segurança de asserção e nomes:** `require-safety-comment-for-type-assertion` (exige comentário `// SAFETY: ...` ou `INVARIANT:` antes de `as` não-const), `no-shape-in-symbol-names`, `no-reflect-apply`, `no-reflect-get`.
- **Loops e arrays:** `oxc/no-accumulating-spread` + `no-reduce-accumulator-copy` (mutar acumulador local novo em `reduce` em vez de `{ ...acc }` ou `acc.concat()`), `no-array-filter-map` (preferir `flatMap` ou iterador lazy `.values().filter().map().toArray()` quando suportado).
- **Testes e legibilidade:** `no-module-mocking` (preferir seams de dependência reais a `vi.mock`/`jest.mock`), `no-conditional-empty-object-spread`, `require-readable-spacing`.
