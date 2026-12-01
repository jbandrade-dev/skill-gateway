---
id: prospect-site-qualify
version: 1.0.0
kind: procedural-sop
projects: [frameworks]
domains: [prospect, b2b, scraping, qualification]
stack: [python, uv, fastapi, asyncpg, pydantic, playwright, trafilatura, scrapling]
triggers: ["qualificar site", "prospeccao b2b", "captacao de leads", "raspar site", "qualificacao de lead", "scrapling"]
requires_context: ["project:frameworks", "tech:python-fastapi-uv"]
requires_tools: ["scrapling", "playwright"]
excludes_when: ["copy landing", "romaneio", "post linkedin"]
steps_summary: "Normalizar dominio -> Coleta HTTP/Playwright -> Extracao Trafilatura -> Sinais B2B -> Score Pydantic -> Gate"
---
# SOP: Captação e Qualificação de Site B2B (`frameworks`)

## Procedimento
1. **Normalizar domínio e deduplicar**: Extrair domínio raiz via `tldextract`, validar formato de telefone com `phonenumbers` e descartar domínios já processados no PostgreSQL (`asyncpg`).
2. **Coletar HTML com fallback controlado**: Tentar coleta leve primeiro (`httpx` / `Scrapling`) com timeout curto e retry via `tenacity`; acionar `Playwright` somente quando a página exigir renderização JS.
3. **Extrair conteúdo útil**: Limpar boilerplate com `Trafilatura` e capturar links de contato (WhatsApp `wa.me`, formulários, e-mail comercial, CNPJ/endereço).
4. **Calcular sinais objetivos de qualificação**: Verificar presença de canal WhatsApp ativo, clareza de oferta, tipo de operação (clínica, imobiliária, loja, serviço B2B) e gargalos visíveis de atendimento.
5. **Validar saída com contrato Pydantic v2**: Preencher o schema tipado de qualificação sem inferir receita ou tamanho não comprovado no HTML coletado.
6. **Persistir e registrar evidência**: Salvar lead qualificado no banco com URL exata e timestamp da coleta antes de liberar para fila comercial.

## Checklist de Gate
- [ ] Domínio normalizado e verificado contra duplicidade antes da raspagem.
- [ ] Nenhum dado inventado fora do conteúdo extraído do site.
- [ ] Payload validado pelo schema Pydantic do módulo `qualificacao`.
