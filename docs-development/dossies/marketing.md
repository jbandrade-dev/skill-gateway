# Dossiê: Marketing

- Pesquisa: subagente Haiku (somente leitura), 2 rodadas, 2026-12-10. Revisão: Opus coordenador.
- Ferramentas: 1ª rodada Bash/WebSearch negados; 2ª rodada `gh api` GET funcionou. WebFetch bloqueado por hook. Corpo das skills externas lido só em parte (~2.500 chars/arquivo).

## Fontes

| Repo/doc | Estrelas | Último push | Licença | Aproveitável | Qualidade | Recomendação |
|---|---|---|---|---|---|---|
| coreyhaines31/marketingskills | 65.580 (reconferido) | 2026-12-09 | MIT | emails, launch, pricing, schema, analytics, cro | B — todo SKILL.md abre com "You are an expert in..." (persona) | referência; adaptar o procedimento, nunca a persona |
| schemaorg/schemaorg | 6.334 | 2026-12-09 | Apache-2.0 | vocabulário oficial | — | referência de `seo-geo-audit` |
| google/schema-dts | 1.271 (reconferido) | 2026-11-01 | Apache-2.0 | tipos JSON-LD | — | já citado |
| anthropics/skills | 206.617 | 2026-12-04 | null no repo | sem marketing | — | descartar para este domínio |
| vercel-labs/agent-skills, addyosmani/agent-skills, mattpocock/skills, obra/superpowers, microsoft/markitdown | 35.765 – 344.173 | 2026-11/12 | MIT ou null | engenharia, não marketing | — | descartar para este domínio |
| VoltAgent/awesome-agent-skills, hesreallyhim/awesome-claude-code, sickn33/antigravity-awesome-skills | 37.977 / 59.776 / 51.290 | 2026-12 | MIT / NOASSERTION / MIT | índices | — | índice, não SOP |

## Matriz skill externa → local

| Externa | Local | Situação |
|---|---|---|
| `emails` | — | **lacuna** (falta opt-in LGPD e WhatsApp) |
| `launch` | — | lacuna parcial (orientada a SaaS) |
| `pricing` | `copy-offers` | coberta para serviço |
| `schema` | `seo-geo-audit` passo 4 | coberta; acrescentar elegibilidade de rich result por tipo |
| `analytics` | — | lacuna, mas a externa depende de rastreador de terceiro (conflita com o stack) |
| `cro` | `copy-cro` | coberta |
| `referrals`, `programmatic-seo` | — | lacuna não validada |

## Achado aceito pelo coordenador
`copy-cro` passo 2 recomendava **Microsoft Clarity**, em conflito com a decisão de 22/11/2026 do `jotabe.ia.br` (sem rastreadores de terceiros). Corrigido em `copy-cro` v1.0.1: gravação de sessão só se a política do projeto permitir + gate novo.

## Candidatas (não criadas nesta PR)
1. `email-sequencia-ptbr-lgpd` — opt-in registrado, descadastro em cada envio, saída automática ao responder/comprar.
2. `analytics-sem-rastreador` — eventos de conversão sem script de terceiro, UTMs e `wa.me` por página, reconciliação de totais.
3. `lancamento-pme-checklist` — confiança baixa (fonte externa é SaaS).
Motivo de não criar agora: corpo das fontes lido só em parte; sem uso confirmado de e-mail marketing no stack.
