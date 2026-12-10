---
id: copy-cro
version: 1.0.1
kind: procedural-sop
projects: [jotabe.ia.br, gometa, labmoveis, crm]
domains: [marketing, cro, conversion, landing-page, pt-br]
stack: [astro, nextjs]
triggers: ["cro", "otimizacao de conversao", "pagina nao converte", "formulario abandonado", "botao whatsapp", "auditoria de conversao"]
requires_context: ["brand:jotabe-voice"]
requires_tools: []
excludes_when: ["auditoria de codigo", "testes unitarios", "seo tecnico"]
steps_summary: "Volume e contexto -> Metodo baixo trafego -> Auditoria 7 dimensoes -> WhatsApp/Form LGPD -> Plano priorizado"
---
# SOP: Otimização de Conversão (CRO) para PMEs Brasileiras

Diagnostica por que uma página, botão de WhatsApp ou formulário não converte e ordena o que corrigir primeiro, adaptado para sites de serviço com tráfego baixo ou médio no Brasil.

## Procedimento

1. **Mapear contexto e volume de tráfego**: Ler `brand:jotabe-voice` e `.agents/product-marketing.md` (se existir). Identificar tipo de página (home, landing, preço, serviço, blog), conversão principal (clique no WhatsApp, formulário, orçamento), origem do tráfego (Instagram mobile, Google, indicação) e volume mensal.
2. **Escolher método conforme o tráfego**:
   - *Pouco tráfego (dezenas de visitas/dia)*: não propor teste A/B na página se a amostra exigir meses (confirmar via `copy-ab-testing`). Seguir nesta ordem: (1) análise heurística, (2) gravação de sessão/mapa de calor (~20 sessões reais) **somente se a política de privacidade do projeto permitir script de terceiro** — em `jotabe.ia.br` não permite (decisão de 22/11/2026: sem rastreadores de terceiros); nesse caso pular para (3) e usar clique no `wa.me` com mensagem distinta por página, (3) conversa com quem chamou no WhatsApp e quem desistiu (`copy-customer-research`), (4) teste de mensagem em anúncio pago se houver verba.
   - *Mudança heurística é hipótese/decisão*: nunca registrar como "teste comprovado", e nunca usar nota de LLM como evidência de conversão.
3. **Auditar a página nas 7 dimensões (da maior para a menor influência)**:
   1. *Clareza em 5 segundos*: o que é, para quem é, benefício nas palavras do cliente (sem "IA com RAG").
   2. *Título*: comunica valor específico e casa com o anúncio/post de origem.
   3. *CTA*: 1 ação principal visível sem rolar no celular, texto de verbo+benefício, repetido após preço/FAQ.
   4. *Hierarquia visual*: leitura em diagonal, respiro, sem imagens genéricas de banco.
   5. *Confiança e prova social BR*: além de depoimentos autorizados e avaliações do Google, checar CNPJ/MEI no rodapé, cidade/área atendida, foto e nome real de quem atende, WhatsApp visível e política de privacidade. Se faltar prova social, substituir por processo passo a passo, faixa de preço e demonstração real (nunca inventar prova).
   6. *Objeções*: responder preço, compatibilidade com sistema atual, quem atende pós-pagamento e uso de dados (LGPD).
   7. *Atrito*: lentidão em 4G, layout quebrado no mobile, link de WhatsApp abrindo web errado no celular.
4. **Auditar conversão via WhatsApp e formulários (LGPD)**:
   - *WhatsApp*: link `https://wa.me/55DDDNUMERO?text=...` com mensagem curta pré-preenchida e distinta por página/campanha para atribuição; medir evento de clique + conversas reais; declarar prazo real de resposta perto do botão (se o time demora horas, o gargalo está no atendimento).
   - *Formulários*: mínimo de campos (nome, WhatsApp, 1 pergunta aberta), máscara BR (DDD + 9º dígito), aviso de privacidade ao lado do botão, consentimento separado desmarcado para newsletter/remarketing, evitar dados sensíveis sem necessidade.
5. **Entregar recomendações separando fato observado de suposição**: Dividir em *Ganhos rápidos*, *Mudanças de alto impacto*, *Ideias de teste* (indicando viabilidade estatística) e *Alternativas de texto* (revisadas com `copy-escrita-ptbr` e `vicios.mjs`).

## Checklist de Gate
- [ ] Método compatível com o volume real de tráfego (sem sugerir teste A/B inviável para site com poucas visitas).
- [ ] Fatos observados na página separados de suposições sobre o visitante.
- [ ] Fluxo de WhatsApp (`wa.me`, mensagem de rastreio, SLA de resposta) e conformidade LGPD em formulários auditados.
- [ ] Sugestões de texto verificadas com `copy-escrita-ptbr` e sem prova social inventada.
- [ ] Nenhuma ferramenta de rastreamento de terceiro recomendada para projeto cuja política de privacidade a proíbe.
