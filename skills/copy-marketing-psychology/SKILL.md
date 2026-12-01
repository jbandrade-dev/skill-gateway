---
id: copy-marketing-psychology
version: 1.0.0
kind: procedural-sop
projects: [jotabe.ia.br, gometa, labmoveis, crm]
domains: [marketing, psychology, persuasion, pt-br]
stack: []
triggers: ["psicologia do marketing", "modelos mentais", "vieses cognitivos", "teste de honestidade", "persuasao etica", "ancoragem"]
requires_context: ["brand:jotabe-voice"]
requires_tools: []
excludes_when: ["auditoria de seguranca", "arquitetura de software", "copy completa sem contexto"]
steps_summary: "Contexto -> Selecao de modelos -> Aplicacao concreta -> Teste 5 perguntas -> Filtro CDC/CONAR/LGPD -> PT-BR"
---
# SOP: Psicologia Aplicada ao Marketing e Teste de Honestidade

Seleciona modelos mentais e princípios comportamentais para destravar conversão e preço, filtrando toda tática pelo teste ético e pela legislação brasileira (CDC, CONAR, LGPD).

## Procedimento

1. **Ler contexto e hipóteses de público**: Consultar `brand:jotabe-voice` e `.agents/product-marketing.md` (`Aprendizados`). Tratar premissas comportamentais sobre PME brasileira (desconfiança de promessa mágica de IA, peso da indicação, preferência por WhatsApp direto, aversão a fidelidade longa) como hipóteses a validar via `copy-customer-research`, não como dogma.
2. **Selecionar os modelos adequados ao gargalo**:
   - *Pouca conversão*: Lei de Hick (1 CTA claro vence 3), Energia de ativação (WhatsApp pré-preenchido), BJ Fogg (`Comportamento = Motivação x Capacidade x Gatilho`).
   - *Objeção de preço*: Ancoragem real, Regra do 100 (< R$100 usar %, >= R$100 usar R$), Contabilidade mental (mostrar sempre o total junto), Aversão à perda concreta (mostrar perda real atual, sem terrorismo).
   - *Confiança (especialmente sem casos publicáveis)*: Efeito Pratfall (admitir limite real aumenta confiança, ex.: quando a IA chama humano), Reciprocidade, Afinidade/Unidade, Prova verificável do método.
   - *Decisão e onboarding*: Paradoxo da escolha (máx. 3 opções, 1 recomendada), Gradiente de meta, Efeito IKEA, Maldição do conhecimento (banir jargão técnico como "RAG/LLM" para leigo).
   - *Estratégia*: Primeiros princípios, Inversão, Teoria das restrições (atacar o gargalo real), Ótimo local vs global.
3. **Executar o Teste de Honestidade (5 perguntas obrigatórias antes de recomendar)**:
   1. *É verdade?* Número, prazo, vaga e preço anterior têm fonte real?
   2. *Funcionaria se o cliente soubesse como a tática opera?*
   3. *Você explicaria em voz alta ao cliente sem constrangimento?*
   4. *Ajuda a decidir ou impede de pensar com pressa fabricada?*
   5. *Sair é tão fácil quanto entrar?*
   Se qualquer resposta for "não", descartar ou reescrever a tática e informar qual pergunta falhou.
4. **Checar limites legais no Brasil**: Nunca usar urgência falsa ou "de/por" fictício (CDC), depoimento fabricado (CONAR), exploração de medo genérico ("vai falir sem IA" = publicidade abusiva no CDC), adicional pré-marcado, "grátis" que cobra depois, nem usar dados sem finalidade/consentimento (LGPD) ou atributo pessoal em anúncio Meta. Em dúvida jurídica específica, marcar `[CONFIRMAR: com advogado]`.
5. **Traduzir para peça final em PT-BR**: Se a recomendação virar frase de página, anúncio ou mensagem, passar por `copy-escrita-ptbr` e nunca fabricar prova social para ativar um viés.

## Checklist de Gate
- [ ] Modelos selecionados respondem ao gargalo concreto com explicação psicológica e aplicação prática.
- [ ] Todas as 5 perguntas do Teste de Honestidade passaram com "sim".
- [ ] Conformidade verificada contra CDC (oferta vincula, sem omissão/abuso), CONAR, LGPD e políticas Meta.
- [ ] Zero provas, números ou depoimentos inventados para forçar gatilhos; textos revisados com `copy-escrita-ptbr`.
