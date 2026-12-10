# Dossiê: Redes sociais (verificação da consolidação 35→3)

- Pesquisa: subagente Haiku (somente leitura, 119 chamadas), 2026-12-10. Revisão: Opus coordenador.
- Ferramentas: Bash e WebSearch negados ao subagente; Glob negado em `C:\Users\jotab\.gemini`. O coordenador reconferiu upstream e licença via `gh api` e Grep.

## Contagem
- Origem: 13 `ig-*` + 11 `li-*` + 11 `yt-*` = **35 SKILL.md** (confirmado por Glob).
- Destino: `social-instagram`, `social-linkedin`, `social-youtube`. Os 21 arquivos de `scripts/` e dados existem no destino com a mesma contagem de linhas da origem (não é diff byte a byte).
- Seeds antigas `social-instagram-reel` e `social-linkedin-post`: **não existem** no commit `84daf7d` (base desta branch). A nota de transição de `docs/CURADORIA-90-10.md` §2 estava desatualizada e foi corrigida.
- Afirmação "0 diferenças com `.gemini/config/skills`": **não verificada** (acesso negado).

## Cobertura (resumo)
- Cobertura completa: reel, carousel, story, plan, reply, viral (IG); post, carousel, comment, dm, inbox, reply, plan, audit, profile (LI); script, package, retention, seo, shorts, chapters, edit, viral (YT).
- **Parcial**: `ig-audit` (falta "follows per reach" e aviso de amostra pequena), `ig-human`/`li-human` (as 5 checagens do `detect.py` não descritas), `li-repurpose` (1 parágrafo), `yt-audit`, `yt-comment`, `yt-plan`.
- **Não coberta**: `ig-repurpose` (6 categorias de extração e roteamento por formato).

## Upstream e licença (reconferido pelo coordenador)

| Repo | Estrelas | Último push | Licença |
|---|---|---|---|
| Jakeschincariol/instagram-agent-skill | 12.886 | 2026-09-13 | MIT |
| Jakeschincariol/linkedin-agent-skill | 4.369 | 2026-09-17 | MIT |
| Jakeschincariol/youtube-agent-skill | 9.470 | 2026-09-16 | MIT |
| gitroomhq/postiz-app (Postiz, usado no stack) | 43.486 | 2026-12-10 | AGPL-3.0 |

**Não conformidade corrigida**: os scripts copiados não traziam o aviso de copyright MIT. Adicionados `LICENSE-UPSTREAM` (cópia literal do LICENSE de origem) e seção "Fontes e licença" nas 3 famílias (v1.0.1).

## Limites de plataforma
Nenhum limite foi reconferido em fonte oficial (WebSearch negado). Itens com risco de desatualização, para revisão manual:
- LinkedIn: convite 200 chars (há relatos de 300 — **não verificado**).
- Instagram: "teto oficial de 5 hashtags", legenda 2.200 chars, carrossel até 20.
- YouTube: 60/40 chars de título são cortes de exibição; limite oficial conhecido do título é outro — rotulado como heurística no SKILL.

## Correções pendentes (fora desta PR)
1. Cobrir `ig-repurpose` e expandir `li-repurpose`.
2. Descrever as 5 checagens de `detect.py` em `ig-human`/`li-human`.
3. Completar `ig-audit`.
4. Reconferir limites oficiais das 3 plataformas e atualizar `references/`.
