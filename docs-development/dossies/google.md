# Dossiê: Google (Workspace, Cloud, Ads, Analytics, Search Console, Gemini)

- Pesquisa: subagente Haiku (somente leitura), 2 rodadas, 2026-12-10. Revisão: Opus coordenador.
- Ferramentas: 1ª rodada Bash negado; 2ª rodada `gh api` GET funcionou em comando simples. WebSearch/WebFetch negados/bloqueados — docs `developers.google.com` **não lidas**. Context7 também negado ao coordenador.

## Uso real confirmado no `D:\jotabdev`
- **Search Console**: `jotabe.ia.br/docs/producao.md` manda cadastrar `sitemap.xml` no GSC.
- **Sem GA4/rastreadores**: decisão de 22/11/2026 em `jotabe.ia.br/docs/producao.md` (Web Analytics desligado; Privacidade diz que não há rastreadores de terceiros).
- **Gemini** via Antigravity (`agy`) — já coberto pela skill global `antigravity`.
- Conectores Drive/Calendar/Gmail no Claude — uso de assistente, sem SOP necessário.
- **Não confirmados**: Google Ads (só copy em `copy-ad-creative`), GA4, Google Cloud/gcloud, Workspace Admin.

## Fontes

| Repo/doc | Estrelas | Último push | Licença | Manutenção | Aproveitável | Qualidade | Recomendação |
|---|---|---|---|---|---|---|---|
| google-gemini/gemini-cli | 109.866 | 2026-12-10 | Apache-2.0 | ativa | CLI de agente | B | referência futura |
| googleworkspace/cli | 32.712 | 2026-12-05 | Apache-2.0 | ativa | `gws auth login` (OAuth) | B | lacuna latente |
| googleworkspace/apps-script-samples | 5.277 | 2026-07-30 | Apache-2.0 | ativa | não lido | B | lacuna latente |
| google/adk-python | 22.615 | 2026-12-10 | Apache-2.0 | ativa | não lido | B | lacuna latente |
| googleads/google-ads-python | 769 | 2026-12-09 | Apache-2.0 | ativa | <1000★ | — | fora (Ads não usado) |
| GoogleCloudPlatform/generative-ai | 18.059 | 2026-12-09 | Apache-2.0 | ativa | não lido | B | lacuna latente |
| GoogleCloudPlatform/agent-starter-pack | 6.599 | 2026-11-15 | Apache-2.0 | **arquivado** | — | — | rejeitar |
| GoogleChrome/lighthouse | 31.349 | 2026-12-10 | Apache-2.0 | ativa | já usado em `lighthouse-a11y-gate` | B | manter |
| googleanalytics/google-analytics-mcp | 3.954 | 2026-12-07 | Apache-2.0 | ativa | GA4 não usado | B | lacuna latente |
| google/search-console | — | — | — | 404 (não existe) | — | — | — |
| google/schema-dts | 1.271 | — | Apache-2.0 | — | tipos JSON-LD | — | já citado em `seo-geo-audit` |

## Matriz produto → skill

| Produto | Uso | Skill | Situação |
|---|---|---|---|
| Search Console | confirmado | `seo-geo-audit` | **melhorada v1.1.0** (passo 6 + gate) |
| Gemini / Antigravity | confirmado | `antigravity` (global) | coberto |
| Drive/Calendar/Gmail | confirmado (conectores) | — | sem SOP necessária |
| Lighthouse | confirmado | `lighthouse-a11y-gate` | coberto |
| Google Ads | não | `copy-ad-creative` (copy) | lacuna latente |
| GA4 | não (decisão de privacidade) | — | lacuna latente; não criar |
| Google Cloud | não | — | lacuna latente |

## Pendência
Reconferir na doc oficial do Search Central os nomes dos relatórios e limites de sitemap antes de citar números. O passo novo do `seo-geo-audit` não cita números por isso.
