---
id: copy-product-marketing
version: 1.0.0
kind: procedural-sop
projects: [jotabe.ia.br, gometa, labmoveis, crm]
domains: [marketing, positioning, context, pt-br]
stack: []
triggers: ["contexto comercial", "product marketing", "registrar aprendizado", "atualizar posicionamento", "textos aprovados", "identidade verbal"]
requires_context: ["brand:jotabe-voice", "project:jotabe-ia-br"]
requires_tools: []
excludes_when: ["escrever anuncio", "auditoria tecnica de codigo", "deploy"]
steps_summary: "Verificar arquivo existente -> Coletar via repo ou conversa -> Estruturar 15 secoes -> Versionar e registrar Aprendizados -> Gate"
---
# SOP: Manutenção de Contexto Comercial (`product-marketing.md`)

Cria, atualiza e versiona o documento comercial compartilhado (`.agents/product-marketing.md`) que alimenta todas as skills de copy, oferta, CRO e social entre sessões.

## Procedimento

1. **Localizar contexto existente**: Verificar `.agents/product-marketing.md` (ou caminhos legados `.claude/product-marketing.md`, `product-marketing-context.md`). Se existir, resumir versão atual e últimas linhas de `Histórico` e atualizar apenas as seções pedidas.
2. **Coletar informações quando não existir**:
   - *Rascunho pelo repositório (preferido)*: ler páginas, README, `DECISOES.md` e commits de copy; texto já no site **não** entra como "aprovado" sem registro explícito.
   - *Entrevista estruturada*: conduzir seção por seção, insistindo na fala literal do cliente (`copy-customer-research`).
3. **Estruturar as 15 seções canônicas (adaptadas a serviço/PME)**: (1) Visão geral, (2) Posicionamento (com alternativas reais), (3) Público-alvo e anti-persona, (4) Serviços e oferta, (5) Proposta de valor/diferenciais (passando no teste do concorrente), (6) Dores e objeções, (7) Identidade verbal (atributos "é / não é" + `copy-escrita-ptbr`), (8) Vocabulário (cliente vs proibido), (9) Exemplos de comunicação com status, (10) Evidências com fonte/data e lista do que não existe, (11) Restrições (Textos aprovados travados + CDC/CONAR/LGPD), (12) Objetivos, (13) Anúncios pagos (se houver), (14) Aprendizados, (15) Lacunas.
4. **Aplicar governança rigorosa em `Aprendizados` e `Textos aprovados`**:
   - Só entra como `ativo`: teste real com amostra planejada, padrão repetido em >=2 campanhas, decisão explícita do dono ou correção repetida >=2 vezes.
   - Nota de LLM ou painel simulado **nunca** entra como `ativo` (no máximo `observar` identificado como opinião de modelo).
   - Quando um aprendizado cair, mudar para `aposentado` com motivo em vez de apagar. Textos substituídos vão para Exemplos com status `substituída`.
5. **Versionar e gravar após confirmação**: Incrementar versão (`v1 -> v2`), atualizar data e inserir resumo causal no topo do `Histórico` sem reescrever entradas antigas. Nunca preencher lacuna com suposição.

## Checklist de Gate
- [ ] Nenhuma métrica, depoimento ou prova suposta entrou sem fonte; lacunas preservadas em `Lacunas`.
- [ ] Seção `Aprendizados` distingue `ativo`, `observar` e `aposentado`, sem opiniões de IA promovidas a `ativo`.
- [ ] `Textos aprovados` diferencia linhas travadas de textos meramente existentes no site.
- [ ] Versão e `Histórico` atualizados após confirmação explícita do dono.
