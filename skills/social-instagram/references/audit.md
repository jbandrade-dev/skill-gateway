# Auditoria, Perfil (100 pts), Pesquisa Viral e Plano Semanal

## Auditoria de Conteúdo (`ig-audit`)
Não ranquear por visualizações brutas. Calcular por post (últimos ~30 posts):
- **Outlier multiple:** `views / mediana_de_views_da_conta` (> 3x = acerto real; < 1,5x = dia comum).
- **Non-follower reach (%):** alcance de não seguidores.
- **Hold at 3s:** retenção nos primeiros 3s (nota do gancho).
- **Average watch time** e **Sends per reach (`shares / reach`)** (sinal mais forte).
- **Diagnóstico chave:** alcance alto sem novos seguidores = problema de **perfil**, não de gancho; alcance baixo + hold@3s baixo = problema de **gancho** (primeiros 2s). Verificar dia/horário por último.

## Rubrica de Perfil 100 pts (`scripts/rubric.json`)
Corrigir em ordem decrescente de pontos perdidos:
1. `name_field` (12 pts): até 30 chars buscáveis (`Nome | o que você faz`).
2. `bio_first_line` (12 pts): para quem é e o que muda (sem lista de substantivos).
3. `pinned_three` (10 pts): 3 fixados (melhor prova, explicação clara da oferta, apresentação).
4. `recent_activity` (10 pts): post nos últimos 7 dias + respostas aos comentários.
5. `bio_body` (8), `link` (8 — 1 destino alinhado à bio), `highlights` (8 — 4 a 6 de FAQ: Preço, Como funciona, Resultados, Sobre), `grid_legibility` (8 — 9 primeiros legíveis em miniatura), `photo` (6), `handle` (6), `category_contact` (6), `story_presence` (6).

## Pesquisa de Referências (`scripts/swipe.py`)
- Coletar 6 a 12 contas (4 diretas até ~10x o tamanho da conta, 4 adjacentes, 2–4 maiores só para formato), calculando mediana dos últimos 12 Reels. Nunca fazer scraping automatizado ou login pela conta do usuário.
- Rodar `python scripts/swipe.py captured.tsv --out swipe.md` para ranquear por outlier multiple e cruzar com `hooks.json`.

## Plano Semanal (`ig-plan`)
- 4 a 5 posts/semana (pelo menos 3 Reels para não seguidores + carrossel para profundidade + Stories diários). Mix: 1 Proof, 1–2 Teach, 1 Opinion, 1 Story/quinzena, 1 Offer/quinzena.
- Rotina de engajamento: 20 min/dia pré-post (5 contas de alcance, 3 pares, 2 potenciais compradores).
