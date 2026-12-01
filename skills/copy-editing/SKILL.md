---
id: copy-editing
version: 1.0.0
kind: procedural-sop
projects: [jotabe.ia.br, gometa, labmoveis, crm]
domains: [marketing, copywriting, editing, pt-br]
stack: []
triggers: ["revisar copy", "copy editing", "enxugar texto", "melhorar headline", "revisao de pagina", "varredura de copy"]
requires_context: ["brand:jotabe-voice"]
requires_tools: []
excludes_when: ["escrever pagina do zero", "codigo fonte", "auditoria de seguranca"]
steps_summary: "Modo A/B/C -> 7 varreduras focadas -> Checagem de vicios -> Teste deixa-quieto -> Entrega com motivos"
---
# SOP: Revisão de Copy em PT-BR (Sete Varreduras)

Revisa, enxuga e corrige copy existente em passadas de foco único preservando a mensagem central e a voz do autor. Checklist final detalhado em [references/checklist-ptbr.md](references/checklist-ptbr.md).

## Procedimento

1. **Carregar contexto e definir modo**: Ler `brand:jotabe-voice`, `.agents/product-marketing.md` (se existir) e `copy-escrita-ptbr`. Classificar o pedido:
   - *Modo A (Genérico)*: rodar as 7 varreduras reconstruindo a partir de fatos reais.
   - *Modo B (Voz real)*: restaurar mantendo vocabulário, ênfase e ângulo do autor; linhas aprovadas ficam travadas (problemas nelas viram observação separada).
   - *Modo C (Edição pontual)*: alterar somente a linha ou seção pedida + o mínimo adjacente para coesão; devolver apenas as linhas alteradas com 1 linha de motivo cada, sem relatório de varredura.
2. **Executar as 7 varreduras em sequência (Modos A e B)**: Após cada passada, conferir que as anteriores não degradaram.
   - *1. Clareza*: o leitor entende de primeira? 1 ideia por seção; cortar jargão e abstração.
   - *2. Voz e tom*: consistência de pessoa ("eu" vs "nós") e aderência aos atributos de voz; sem gíria forçada.
   - *3. E daí?*: toda afirmação de recurso responde "o que significa para mim?" com ganho concreto.
   - *4. Prove*: listar afirmações sem fonte; acrescentar prova real, suavizar, cortar ou marcar `[FALTA: prova]` com o que a liberaria. Nunca inventar número.
   - *5. Especificidade*: trocar verbos vagos ("otimizar") por fato/prazo; rodar o teste do concorrente em títulos e subtítulos.
   - *6. Emoção*: ancorar em cena concreta do dia a dia sem dramatização de coach nem medo genérico.
   - *7. Risco zero*: eliminar atrito perto do CTA, esclarecer próximo passo, prazo de resposta e privacidade.
3. **Executar checagem de vícios e Teste do deixa-quieto**: Rodar `node ../copy-escrita-ptbr/scripts/vicios.mjs` e corrigir ocorrências automáticas (contraste encenado, lista de ausências, arremate de gerúndio, pergunta que responde a si mesma, dois-pontos de revelação, travessão em texto curto, Title Case). Desfazer qualquer edição que seja apenas "diferente" e não mensuravelmente melhor.
4. **Painel de especialistas (opcional, apenas páginas principais)**: Simular 3 a 5 lentes (conversão, UX, cliente-alvo, marca, revisor PT-BR) dando nota de 1 a 10 e crítica acionável. Tratar notas apenas como triagem interna (nunca como validação real de conversão).
5. **Entregar revisão estruturada**: Apresentar texto revisado, tabela `antes -> depois -> motivo (varredura ou atributo de voz)`, checagem de evidências, resumo do `vicios.mjs` e observações sobre linhas travadas. Se o dono aprovar ou recusar com motivo, propor registro em `Aprendizados`.

## Checklist de Gate
- [ ] Modo (A/B/C) respeitado; edição pontual não reescreveu vizinhos sem pedido.
- [ ] Todas as 7 varreduras aplicadas (nos Modos A e B) sem introduzir contradição com `brand:jotabe-voice`.
- [ ] Nenhuma métrica, caso ou depoimento inventado para cobrir lacuna de prova.
- [ ] Verificador `vicios.mjs` e [references/checklist-ptbr.md](references/checklist-ptbr.md) checados antes da entrega.
