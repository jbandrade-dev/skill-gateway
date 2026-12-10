# Dossiê: Council / emulação de conselhos

- Pesquisa: subagente Haiku (somente leitura), 2026-12-10. Revisão: Opus coordenador.
- Ferramentas: `gh api` GET funcionou; WebSearch negado (3x) e WebFetch bloqueado por hook do context-mode (5x) — não contornados. Papers não lidos.
- Metadados abaixo **reconferidos pelo coordenador** via `gh api` em 2026-12-10.

## Fontes

| Repo/doc | Estrelas | Último push | Licença | Manutenção | Aproveitável | Qualidade | Recomendação |
|---|---|---|---|---|---|---|---|
| karpathy/llm-council | 27.480 | 2025-11-22 | **nenhuma** | parado; autor declara sem suporte | 3 estágios: opiniões independentes → revisão anonimizada → presidente | B | referência de procedimento; não copiar código |
| lm-sys/FastChat (`fastchat/llm_judge`) | 39.554 | 2026-05-01 | Apache-2.0 | ativo | julgamento *single-answer* (padrão) e *pairwise* | A | fonte primária LLM-as-judge |
| microsoft/autogen | 61.987 | 2026-11-12 | CC-BY-4.0 (API) | **arquivado** | GroupChat clássico | C | rejeitar |
| ag2ai/ag2 | 5.118 | 2026-12-08 | Apache-2.0 | ativo | tipos de turno: round-robin, consulta, grafo | B | referência |
| composable-models/llm_multiagent_debate (Du et al.) | 563 | 2025-04-24 | nenhuma | parado | código de experimentos de debate | C | exceção <1000★; só referência conceitual |
| thunlp/ChatEval | 349 | 2024-10-19 | Apache-2.0 | parado | juízes com papéis debatem antes de julgar | C | exceção <1000★; referência |
| crewAI / camel-ai/camel / langchain-ai/langgraph | 61.691 / 18.106 / 46.103 | 2026-12-10 | MIT / Apache-2.0 / MIT | ativos | não lidos em profundidade | — | fora desta rodada |
| MT-Bench (arXiv 2306.05685) | — | — | — | — | viés de posição/verbosidade | não lido | regra mantida como cautela, sem números |

## Padrões procedurais extraídos
1. Opiniões independentes antes de qualquer revisão cruzada (llm-council, estágio 1).
2. Anonimizar respostas antes do ranking (llm-council, estágio 2).
3. Critério fixo e declarado para o ranking (llm-council).
4. Presidente separado sintetiza (llm-council, estágio 3).
5. *Single-answer grading* como padrão; *pairwise* como alternativa (FastChat llm_judge).
6. Tipo de turno explícito (ag2).
7. Avaliar par a par nas duas ordens para neutralizar viés de posição (MT-Bench — não verificado nesta sessão).

## Decisão do coordenador (revisada após correção do dono em 2026-12-10)
- `copy-marketing-council` **sem alteração** (v1.0.0): 12 dossiês e lente BR preservados; não recebe protocolo genérico de deliberação.
- **Nenhuma SOP nova de Council** nesta missão. Uma versão inicial (`council-deliberacao-tecnica`) foi escrita e **retirada** antes do commit: duplicava o protocolo genérico e cristalizava arquitetura ainda provisória.
- Os padrões 1–7 acima viram **proposta** de separação "protocolo compartilhado × especificidade de marketing" em `docs-development/curadoria-council-20261210.md` §4. Implementação (runtime, comandos, skills de papel) fica fora desta missão.
