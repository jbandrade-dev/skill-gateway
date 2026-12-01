---
id: lighthouse-a11y-gate
version: 1.0.0
kind: procedural-sop
projects: [jotabe.ia.br, labmoveis, gometa, crm, frameworks]
domains: [performance, accessibility, a11y, frontend, web-vitals, wcag]
stack: [nextjs, astro, html, css, lighthouse, axe-core]
triggers: ["lighthouse a11y gate", "auditoria performance", "core web vitals", "acessibilidade wcag", "lcp inp cls", "axe-core"]
requires_context: ["tech:web-next-astro-shadcn", "tool:dev-tooling-graft-context-reticle"]
requires_tools: ["reticle"]
excludes_when: ["api headless", "worker cli", "copy texto puro"]
steps_summary: "Core Web Vitals (LCP/INP/CLS) -> Lighthouse / DevTools -> Axe-Core / WCAG 2.1 AA -> Midia/Fontes/CSP -> Responsividade 390-1440px"
---
# SOP: Gate de Performance e Acessibilidade (`lighthouse-a11y-gate`)

Valida Core Web Vitals, orçamento de carregamento inicial, acessibilidade WCAG 2.1 AA e integridade responsiva antes da publicação de qualquer frontend web.

## Procedimento

1. **Medir Core Web Vitals e orçamento de primeira carga**:
   - Metas alvo para produção: `LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`.
   - Conferir peso da primeira dobra (HTML + CSS + JS crítico + fontes pré-carregadas + poster de vídeo/imagem hero) e verificar lazy loading (`loading="lazy"`, `preload="none"` / `IntersectionObserver`) em mídia fora da tela inicial.
   - Garantir dimensões explícitas (`width`/`height` ou `aspect-ratio`) em imagens e placeholders para evitar layout shift (`CLS`).
2. **Executar Lighthouse CLI / Chrome DevTools (quando servidor local ou preview disponível)**:
   - Servir o build de produção com os cabeçalhos reais (ex.: `npm run preview` ou container nginx local) e rodar Lighthouse (`--only-categories=performance,accessibility,best-practices,seo`) ou inspeção via DevTools / `reticle`.
   - Meta recomendada: Performance `>= 85` (ideal `>= 90`), Accessibility `>= 95`, Best Practices `>= 95`. Se o ambiente não possuir Chromium/Lighthouse CLI instalado, registrar `WARN` ou `needs_validation` para a medição dinâmica e executar todas as checagens estáticas de bundle/mídia/ARIA abaixo.
3. **Auditar Acessibilidade (`@axe-core` / WCAG 2.1 AA)**:
   - Conferir landmarks semânticos (`<header>`, `<nav>`, `<main>`, `<footer>`), atributo `lang` em `<html>` e skip-link / foco visível em teclado.
   - Validar controles interativos: botões com texto ou `aria-label`, atributos WAI-ARIA corretos em abas (`role="tablist"`, `role="tab"`, `aria-selected`, `aria-controls`, `role="tabpanel"`), modais/menus (`aria-expanded`, `aria-controls`) e formulários (`label` ou `aria-label`, feedback acessível via `aria-live` ou `.form-status`).
   - Verificar `prefers-reduced-motion` respeitado em animações CSS/JS e contraste mínimo `4.5:1` (texto normal) / `3:1` (texto grande e componentes UI).
4. **Checar Fontes, Mídia e Política de Segurança (CSP)**:
   - Confirmar fontes críticas self-hosted em `public/fonts` (`font-display: swap`) e `<link rel="preload">` apenas para fontes usadas acima da dobra.
   - Verificar que imagens pesadas (`> 200 KB`) foram otimizadas e que não há event handlers inline (`onclick="..."`) bloqueados por CSP estrita.
5. **Validar Responsividade (`390px` a `1440px`)**:
   - Inspecionar em `390px` (mobile), `768px`/`945px` (tablet) e `1440px` (desktop), via `reticle` ou preview, garantindo ausência de overflow horizontal (`scrollWidth <= clientWidth`), textos legíveis e áreas de toque mínimas (`>= 44x44px` em mobile quando aplicável).
6. **Emitir veredito do Gate**:
   - `FAIL`: violação crítica WCAG 2.1 AA (controle inacessível por teclado, formulário sem rótulo acessível, contraste ilegível), overflow horizontal em `390px`, ou falha de CSP bloqueando interação essencial.
   - `WARN`: Lighthouse dinâmico não executado por ausência de browser headless no runner, imagem `> 200 KB`, ou score de Performance entre `70–84`.
   - `PASS`: checagens estáticas e métricas de performance/acessibilidade/responsividade dentro das metas.

## Checklist de Gate
- [ ] Orçamento de primeira carga, lazy-loading de vídeos/imagens e fontes self-hosted verificados.
- [ ] Atributos ARIA, landmarks, rótulos de formulário e suporte a `prefers-reduced-motion` conferidos (WCAG 2.1 AA).
- [ ] Layout testado/validado na faixa responsiva `390px`–`1440px` sem overflow horizontal ou bloqueios de CSP.
- [ ] Resultado do Lighthouse / `@axe-core` (ou lacuna explícita caso sem browser no ambiente) registrado com números reais.
