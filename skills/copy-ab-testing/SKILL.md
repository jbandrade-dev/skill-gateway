---
id: copy-ab-testing
version: 1.0.0
kind: procedural-sop
projects: [jotabe.ia.br, gometa, labmoveis, crm]
domains: [marketing, analytics, experimentation, cro]
stack: []
triggers: ["teste ab", "ab testing", "tamanho de amostra", "significancia estatistica", "experimento cro", "hipotese de teste"]
requires_context: ["brand:jotabe-voice"]
requires_tools: []
excludes_when: ["escrever copy completa", "auditoria de codigo", "testes unitarios de software"]
steps_summary: "Hipotese falseavel -> Calculo amostra/duracao -> Rota baixo trafego -> Metricas/protecao -> Leitura e Aprendizados"
---
# SOP: Planejamento e Leitura de Testes A/B

Desenha testes com rigor estatístico e indica alternativas honestas quando o volume de tráfego não permite teste A/B conclusivo na página.

## Procedimento

1. **Ler histórico e contexto**: Consultar `brand:jotabe-voice` e `.agents/product-marketing.md` (`Aprendizados`) para não retestar hipóteses resolvidas. Garantir que variantes de texto passaram por `copy-escrita-ptbr` (variante com vício de IA testa o vício, não a ideia).
2. **Formular hipótese falseável com 1 variável**: Usar `Como [dado/observação], acreditamos que [mudança única] vai causar [resultado esperado] para [público]. Saberemos quando [métrica principal]`. Definir 1 métrica principal, secundárias interpretativas e métricas de proteção (reclamações, reembolsos).
3. **Calcular amostra e duração antes de lançar**:
   - Referência (95% confiança bicaudal, 80% poder) por variante: baseline 1% (160k / 43k / 7,7k para +10%/+20%/+50% relativo); 3% (53k / 14k / 2,5k); 5% (31k / 8,2k / 1,5k); 10% (15k / 3,8k / 690).
   - Duração: `(amostra_variante * n_variantes) / (visitantes_dia * fração_exposta)`. Rodar >= 1 semana inteira (2 ciclos em B2B) e <= 60 dias, evitando datas atípicas. Nunca espiar e encerrar cedo (salvo piora grave em métrica de proteção).
4. **Aplicar rota honesta para pouco tráfego**: Se o cálculo passar de ~60 dias, não forçar A/B na página. Escolher entre:
   - *Teste de mensagem em anúncio pago*: usar divisão formal A/B do Meta Ads ou experimentos do Google Ads (solicitar aprovação de verba antes; medir clique/conversa, sem extrapolar venda no site).
   - *Teste de preferência com 5 a 10 clientes reais*: ordem alternada, pedir explicação com as próprias palavras (nunca tratar % de 10 pessoas como taxa de conversão).
   - *Antes e depois sequencial*: mesmos dias da semana (ex.: 4 sem vs 4 sem), registrando fatores externos; sinal direcional apenas, nunca chamar de "comprovado".
5. **Enquadrar uso de painel de IA**: Painéis de LLMs servem apenas para triagem e detecção de defeitos. Notas de IA nunca medem conversão e **nunca** entram como aprendizado `ativo`.
6. **Analisar resultado e propor Aprendizado**: Checar se atingiu amostra planejada, reportar efeito + intervalo de confiança 95% + p-valor (sem interpretar p-valor como probabilidade da hipótese), checar proteções e segmentos. Registrar em `Aprendizados` como `ativo` (só A/B completo ou padrão em >=2 campanhas), `observar` ou `aposentado`.

## Checklist de Gate
- [ ] Hipótese nomeia observação, mudança única, público e métrica principal mensurável.
- [ ] Amostra e duração calculadas antes do início; se inviável (>60 dias), alternativa de pouco tráfego aplicada com limites declarados.
- [ ] Métricas de proteção e rastreamento (ex.: evento de clique no WhatsApp por variante) configurados.
- [ ] Resultados de antes/depois, entrevistas pequenas ou painéis de IA nunca promovidos a aprendizado `ativo`.
