---
id: copy-offers
version: 1.0.0
kind: procedural-sop
projects: [jotabe.ia.br, gometa, labmoveis, crm]
domains: [marketing, offers, pricing, pt-br]
stack: []
triggers: ["desenho de oferta", "melhorar oferta", "garantia", "urgencia honesta", "precificacao servico", "equacao de valor"]
requires_context: ["brand:jotabe-voice"]
requires_tools: []
excludes_when: ["auditoria tecnica", "copywriting completo da pagina", "criativo de anuncio"]
steps_summary: "Contexto -> Equacao de valor -> Anatomia 6 partes -> Pagamento BR -> Filtro CDC/CONAR -> Ciclo 7 passos"
---
# SOP: Desenho e Diagnóstico de Ofertas no Brasil

Estrutura ou corrige a oferta em si (entrega, bônus, garantia, urgência, nome, preço e pagamento) antes de reescrever a página. Exemplos e modelos adaptados para serviço B2B de PME em [references/ofertas-brasil.md](references/ofertas-brasil.md).

## Procedimento

1. **Carregar contexto e restrições**: Ler `brand:jotabe-voice`, `.agents/product-marketing.md` (inclusive `Aprendizados`) e `copy-escrita-ptbr`. Identificar o tipo de negócio (serviço empacotado/implementação+manutenção, B2B ticket alto, infoproduto, resposta direta; se for SaaS self-serve de planos, focar em faixas/métrica de valor).
2. **Diagnosticar pela Equação de Valor**: Pontuar de 1 a 10 (leitura qualitativa para priorizar, não métrica):
   - Numerador (subir): *Resultado desejado* e *Chance percebida* (em negócios novos sem casos, sobe com método detalhado, piloto, critério de aceite por escrito e garantia de serviço, nunca prometendo vendas).
   - Denominador (reduzir): *Tempo até o resultado* e *Esforço/sacrifício*.
3. **Auditar a anatomia de 6 partes**: (1) Entrega principal, (2) Bônus que complementa sem inflar falso valor, (3) Garantia cumprível, (4) Escassez/urgência real, (5) Nome claro, (6) Preço e pagamento. Escolher apenas 1 alavanca prioritária por rodada.
4. **Modelar preço e pagamento para o comprador brasileiro**:
   - Mostrar quanto sai por mês/etapa junto do total: Pix à vista (desconto explícito), parcelado no cartão (sempre informar se há juros e o total parcelado), entrada/implementação + manutenção mensal (dois valores por escrito e escopo claro do que fica à parte), boleto CNPJ ou diagnóstico/piloto pago.
   - Evitar fidelidade longa de 12 meses quando assusta PME; se existir, declarar multa antes da assinatura. Evitar desconto para conquistar cliente novo (preferir aumentar valor ou oferecer etapa menor).
5. **Passar pelo filtro legal brasileiro (CDC, CONAR, LGPD)**:
   - *Oferta vincula (CDC)*: bônus, prazo e garantia anunciados obrigam o cumprimento.
   - *Arrependimento de 7 dias (CDC)*: contratação online dá 7 dias por lei; nunca vender isso como "garantia exclusiva" nem usar anti-garantia ("sem reembolso") contra consumidor/PME vulnerável.
   - *Preço e escassez*: "De X por Y" só se X foi realmente cobrado; "a partir de" só se o piso existir; cronômetro falso ou "últimas vagas" permanentes são publicidade enganosa.
   - *Provas*: depoimento real, identificável e representativo (CONAR); em dúvida contratual, marcar `[CONFIRMAR: com advogado]`.
6. **Redigir peça da oferta sem vocabulário de guru**: Proibir "revolucionário", "10x", "segredo", "resultado garantido" em IA (garantir entrega, prazo e critério de aceite). Rodar `node ../copy-escrita-ptbr/scripts/vicios.mjs` em qualquer texto final.

## Checklist de Gate
- [ ] Todas as 6 partes da oferta auditadas e a alavanca mais fraca priorizada.
- [ ] Condições de pagamento exibem valor total, parcelas/juros e o que está incluso ou excluído por escrito.
- [ ] Garantia, bônus e escassez são reais, cumpríveis e não confundem direito legal de 7 dias com garantia própria.
- [ ] Vocabulário proibido e vícios de IA verificados via `copy-escrita-ptbr`; lacunas marcadas com `[FALTA: ...]` ou `[CONFIRMAR: ...]`.
