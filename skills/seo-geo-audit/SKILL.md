---
id: seo-geo-audit
version: 1.1.0
kind: procedural-sop
projects: [jotabe.ia.br, labmoveis, gometa, frameworks]
domains: [seo, geo, ai-search, web, marketing, schema-org]
stack: [nextjs, astro, html, json-ld, schema-dts]
triggers: ["seo geo audit", "auditoria seo", "ai search readiness", "json-ld", "sitemap robots canonical", "llms.txt"]
requires_context: ["tech:web-next-astro-shadcn", "project:jotabe-ia-br"]
requires_tools: []
excludes_when: ["api privada sem frontend", "worker background", "roteiro reel"]
steps_summary: "Meta/Title/Headings -> Canonical/Robots/Sitemap -> JSON-LD (schema-dts) -> GEO/AI Search (llms.txt e citabilidade) -> Search Console (sitemap, inspecao, indexacao) -> Veredito"
---
# SOP: Gate de SEO Técnico e GEO / AI Search (`seo-geo-audit`)

Audita HTML gerado, metadados de indexação, dados estruturados (`schema.org` / `schema-dts`) e prontidão para motores generativos (GEO: ChatGPT, Claude, Perplexity, Google AI Overviews).

## Procedimento

1. **Auditar `<head>` e metadados por página**:
   - Verificar presença única e não-vazia de `<title>` (ideal `<= 60` chars) e `<meta name="description">` (`<= 160` chars) sem duplicação entre páginas indexáveis.
   - Validar Open Graph (`og:title`, `og:description`, `og:url`, `og:image` com dimensão `1200x630` existente e atualizada) e `twitter:card`.
2. **Validar estrutura semântica HTML e headings**:
   - Garantir exatamente um `<h1>` relevante por página e progressão contínua de `H1 -> H2 -> H3` sem saltos de nível.
   - Conferir atributo `lang` no `<html>` (ex.: `pt-BR`), textos `alt` em imagens de conteúdo e ausência de texto placeholder/lorem ou links internos quebrados (`href="#"` indevidos, rotas 404).
3. **Conferir indexabilidade: `canonical`, `robots.txt` e `sitemap.xml`**:
   - Verificar `<link rel="canonical">` absoluto com `https://` em todas as páginas não-404.
   - Validar coerência entre `<meta name="robots">` (`max-image-preview:large` nas indexáveis vs `noindex` intencional em rascunhos/páginas em preparação), `robots.txt` (`Allow` + URL do `Sitemap`) e `sitemap.xml` (apenas URLs `200 OK` indexáveis).
4. **Validar Dados Estruturados JSON-LD (`schema.org` / `schema-dts`)**:
   - Extrair blocos `<script type="application/ld+json">` e validar JSON sintaticamente válido.
   - Conferir `@context: "https://schema.org"`, `@type` adequados (`WebSite`, `Organization` / `ProfessionalService`, `BreadcrumbList`, `FAQPage`, `Product`/`Offer` quando aplicável), `url`, `sameAs` e contatos reais sem placeholders.
5. **Avaliar GEO (Generative Engine Optimization / AI Search Readiness)**:
   - Verificar `llms.txt` na raiz publicada com resumo claro da marca, oferta, localização, contato e links canônicos das páginas indexáveis.
   - Checar se o HTML entregue no primeiro byte (SSR/SSG) contém o conteúdo principal legível sem depender de hidratação client-side para fatos-chave (quem é, o que faz, onde atende, prova/preço).
   - Confirmar que crawlers de IA não estão bloqueados acidentalmente no `robots.txt` ou WAF quando a visibilidade orgânica é desejada.
6. **Conferir o Google Search Console (site já publicado)**: Passo do dono (exige login em https://search.google.com/search-console; o agente não autentica). Pedir, um item por vez: (a) relatório *Sitemaps* com o `sitemap.xml` de produção enviado e status de sucesso; (b) *Inspeção de URL* da home e de 1 página-chave mostrando que a URL está no Google, solicitando indexação após mudança grande; (c) relatório *Indexação de páginas*: nenhuma página indexável listada como excluída por `noindex`, canonical alternativo ou erro 404/5xx. Nunca remover o registro DNS/TXT de verificação da propriedade.
7. **Emitir veredito do Gate**:
   - `FAIL`: página pública principal com `noindex` acidental em produção, ausência de `canonical`/`title`, JSON-LD inválido com erro de parse, ou `sitemap.xml`/`robots.txt` incoerentes bloqueando o site inteiro.
   - `WARN`: título/descrição acima de 60/160 chars, `og.jpg` desatualizada, `llms.txt` ausente, `sameAs` incompleto ou páginas secundárias em `noindex` documentado.
   - `PASS`: metadados, headings, `canonical`, `robots.txt`, `sitemap.xml`, JSON-LD e GEO validados sem bloqueios.

## Checklist de Gate
- [ ] `<title>`, `<meta description>`, `og:*` e hierarquia `H1–H6` validados em todas as páginas geradas.
- [ ] `<link rel="canonical">`, `robots.txt` e `sitemap.xml` coerentes com a política de indexação de produção.
- [ ] Blocos `<script type="application/ld+json">` parseados sem erro e alinhados ao domínio/contatos reais.
- [ ] Prontidão GEO verificada (`llms.txt` atualizado + conteúdo factual presente no HTML estático/SSR).
- [ ] Site publicado: sitemap enviado no Search Console com status de sucesso e páginas-chave inspecionadas (confirmado pelo dono); `WARN` se ainda não conferido, `FAIL` se o sitemap enviado estiver com erro.

## Fontes
- Fluxo de Search Console (relatórios *Sitemaps*, *Inspeção de URL*, *Indexação de páginas*): documentação Google Search Central — **não lida nesta sessão** (WebSearch/WebFetch bloqueados para os subagentes); passo descrito pelos nomes dos relatórios, sem números de limite. Uso real confirmado em `jotabe.ia.br/docs/producao.md` (cadastro do `sitemap.xml` no Search Console).
- `google/schema-dts` (1.271 estrelas, Apache-2.0) e `schemaorg/schemaorg` (6.334 estrelas, Apache-2.0) para tipos JSON-LD. Dossiê: `docs-development/dossies/google.md`.
