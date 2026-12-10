# Curadoria 90/10 do Acervo de Skills (`skill-gateway`)

Documento de rastreabilidade da curadoria aplicada ao acervo local e externo para o `skill-gateway` (referência: `jbandrade-dev/frota#22`). Critério 90/10: **promover apenas procedimentos executáveis, linters, gates e regras reais de domínio BR**, descartando personas ("Você é um especialista..."), duplicatas e traduções genéricas sem densidade técnica.

> **Nota sobre arquivo morto local:** Nenhum arquivo original em `D:\jotabdev\repositorios-git-stars\01-skills-e-agentes\` ou `D:\jotabdev\jotabe.ia.br\.agents\skills\` foi removido; os repositórios locais permanecem intactos como referência fria.

---

## 1. Promovidas e Migradas — Marketing PT-BR (`D:\jotabdev\jotabe.ia.br\.agents\skills\`)

Todas as 12 skills PT-BR foram migradas para `skills/copy-*`, separando o método procedural reutilizável (no `SKILL.md`) dos fatos específicos da marca Jotabe (referenciados via `requires_context: ["brand:jotabe-voice"]`), preservando as referências PT-BR úteis e o linter `scripts/vicios.mjs`.

| Origem (`.agents/skills/`) | Destino (`skill-gateway/skills/`) | Artefatos Preservados (`references/` / `scripts/`) |
|---|---|---|
| `copywriting` | `copy-landing-ptbr` (atualizada v2.0.0) | `references/formulas-ptbr.md` |
| `escrita-ptbr` | `copy-escrita-ptbr` | `scripts/vicios.mjs`, `references/{vicios-ptbr,vocabulario-ptbr,ritmo-e-transicoes}.md` |
| `copy-editing` | `copy-editing` | `references/checklist-ptbr.md` |
| `ad-creative` | `copy-ad-creative` | `references/{anuncios-ptbr,hook-system,platform-specs}.md` |
| `offers` | `copy-offers` | `references/ofertas-brasil.md` |
| `cro` | `copy-cro` | Método consolidado no `SKILL.md` (baixo tráfego, WhatsApp, LGPD) |
| `customer-research` | `copy-customer-research` | `references/fontes-brasil.md` |
| `ab-testing` | `copy-ab-testing` | Tabelas de amostra, rotas baixo tráfego e regra anti-viés de painel IA no `SKILL.md` |
| `marketing-psychology` | `copy-marketing-psychology` | Teste de honestidade (5 perguntas) e limites CDC/CONAR/LGPD no `SKILL.md` |
| `marketing-council` | `copy-marketing-council` | `references/advisor-template.md`, `references/advisors/*.md` (12 dossiês) |
| `product-marketing` | `copy-product-marketing` | Estrutura 15 seções, governança `Aprendizados` e `Textos aprovados` no `SKILL.md` |
| `social` | `copy-social` | `references/{posts-ptbr,platform-limits}.md` |

---

## 2. Consolidadas em 3 Famílias Procedurais — Social Agent Skills (35 → 3)

As 35 skills de `D:\jotabdev\repositorios-git-stars\01-skills-e-agentes\{instagram,linkedin,youtube}-agent-skill` (verificadas idênticas às cópias em `C:\Users\jotab\.gemini\config\skills\{ig,li,yt}-*`, com 0 diferenças) foram consolidadas em 3 famílias procedurais, mantendo fórmulas de gancho, limites de corte/duração, rubricas, linters Python executáveis e checklists objetivos, removendo texto motivacional genérico.

| Família Destino | Origens Consolidadas (35 skills) | `references/` Concisas | `scripts/` Executáveis & Dados |
|---|---|---|---|
| `social-instagram` | 13 skills `ig-*` (`reel`, `carousel`, `caption`, `story`, `audit`, `profile`, `plan`, `comment`, `dm`, `reply`, `repurpose`, `viral`, `human`) | `reels.md`, `carousels.md`, `captions.md`, `stories.md`, `audit.md` | `hookscore.py`, `beats.py`, `caption.py`, `detect.py`, `humanize.py`, `swipe.py`, `hooks.json`, `slop.json`, `rubric.json` |
| `social-linkedin` | 11 skills `li-*` (`post`, `carousel`, `comment`, `dm`, `inbox`, `reply`, `audit`, `profile`, `plan`, `repurpose`, `human`) | `posts.md`, `carousels.md`, `comments.md`, `inbox.md`, `audit.md` | `detect.py`, `humanize.py`, `hooks.json`, `slop.json`, `rubric.json` |
| `social-youtube` | 11 skills `yt-*` (`script`, `package`, `retention`, `seo`, `shorts`, `chapters`, `edit`, `audit`, `comment`, `plan`, `viral`) | `scripts.md`, `packaging.md`, `retention.md`, `seo.md`, `shorts.md` | `hookscore.py`, `title.py`, `retention.py`, `deadair.py`, `chapters.py`, `swipe.py`, `hooks.json` |

> **Nota de transição:** As seeds anteriores `social-instagram-reel` e `social-linkedin-post` foram mantidas intactas durante a escrita paralela para limpeza controlada pelo coordenador.
>
> **Atualização 2026-12-10 (`skill-gateway#3`):** as duas seeds não existem mais em `skills/` (commit `84daf7d`). A igualdade com `.gemini/config/skills` não foi reverificada. Os scripts e dados copiados são MIT (Copyright (c) 2026 Jake Schincariol): aviso adicionado em `skills/social-*/LICENSE-UPSTREAM`. Lacunas de cobertura em `docs-development/dossies/redes-sociais.md`.

---

## 3. Mineradas via GitHub API — Domínio Brasil (`jnMetaCode/agency-agents-pt-BR`)

Extraídas apenas as regras técnicas e operacionais concretas dos 3 arquivos verticais brasileiros, descartando seções de roleplay/persona e ignorando as traduções genéricas do repositório:

- `engineering/engineering-pix-integration-engineer.md` → **`br-pix-integration`**: API PIX BCB (`/v2/cob`, `/v2/cobv`), validação `txid` (26–35 chars), BR Code EMV + CRC16, mTLS + OAuth2 em cofre, webhook com `2xx < 2s` e deduplicação por `e2eid`, polling fallback (`GET /v2/pix`) + conciliação D+1, PIX Devolução/MED e mascaramento LGPD.
- `marketing/marketing-whatsapp-business-operator.md` → **`br-whatsapp-cloud`**: Cloud API vs BSP, categorização HSM (`UTILITY`/`MARKETING`/`AUTHENTICATION`), janela de 24h e áudio, opt-in LGPD auditável + opt-out `SAIR`, warm-up por tiers (`1k -> 10k -> 100k`) e monitoramento de qualidade (`< 0,5%` bloqueio).
- `marketing/marketing-mercado-livre-seller.md` → **`br-marketplaces-meli`**: fórmula de margem líquida com comissão/tarifa fixa/frete/Simples/ST/DIFAL, NF-e obrigatória, título <= 60 chars + 6 fotos 1200x1200 + ficha 100% GTIN/EAN, disputa de Buy Box no Catálogo, logística Full/Flex/Coleta, termômetro verde (SLA < 24h) e teto de ACOS em Product Ads.

---

## 4. Promovidas — Engenharia e Qualidade de Interface (`01-skills-e-agentes/`)

- `reticle` → **`dev-reticle-verify`** (`requires_context: ["tool:dev-tooling-graft-context-reticle"]`): caminho crítico de setup (`init --flow`, armadilha de dev server antigo vs porta bridge `4400`), escada de verificação por menor custo (`reticle_verify` -> `reticle_flow_replay` -> `reticle_act_and_wait`), gravação de fluxos `asserted` e rejeição de falsos positivos (`unknown` / `no-fault`).
- `ui-skills` (`baseline-ui`, `fixing-accessibility`, `fixing-motion-performance`, `fixing-metadata`, `improve-ui`, `create-design-md`) + `anti-slop` (regras Oxlint TS/JS) → **`dev-ui-anti-slop`** (`requires_context: ["tech:web-next-astro-shadcn"]`, com `references/rules-catalog.md`): gate visual/a11y/motion/metadados + higiene de tipagem TypeScript/Oxlint.

---

## 5. Arquivadas como Referência Fria (Não Indexadas no `skill-gateway`)

Mantidas exclusivamente em `D:\jotabdev\repositorios-git-stars\01-skills-e-agentes\` sem promoção para `skills/`:

- **`agency-agents/`**: coleção ampla multi-área em inglês/traduções genéricas (centenas de arquivos de persona distribuídos em `engineering`, `marketing`, `integrations`, `specialized`, etc.) — alto ruído de roleplay; minerar apenas sob demanda pontual.
- **`jnMetaCode/agency-agents-pt-BR` (restante ~184 traduções)**: traduções genéricas sem especialização regulatória ou técnica brasileira adicional.
- **`skills/skills/` (`ads`: 14, `analytics`: 2, `cloud`: 124, `developers`: 2, `identity`: 1)**: catálogos de terceiros dependentes de plataformas específicas (ex.: GCP/Vercel/Stripe/anúncios específicos) mantidos como consulta fria até existir necessidade real de projeto ativo.
- **`diagram-design/` e `img2threejs/`**: ferramentas visuais especializadas mantidas como referência fria fora do núcleo diário 90/10.
