# Legendas, Hashtags, Comentários e DMs

## Job A vs Job B da Legenda
- **Job A (Reels):** o vídeo já trouxe o gancho nos 2s iniciais; não competir com ele. Linha 1 traz o pedido (CTA) ou contexto direto + termos de busca no corpo.
- **Job B (Carrossel / Foto):** a legenda carrega o gancho. Linha 1 corta em suspense dentro dos **125 caracteres visíveis** antes do "... mais". Nunca abrir com saudação, hashtag ou emoji.

## Limites e Regras de Legenda (`scripts/caption.py`)
- Teto técnico: 2.200 chars (faixa enxuta recomendada ~400–700 chars para Job B).
- **Hashtags:** teto oficial de **5 hashtags** por post (ideal 1 a 3 específicas de tema; banir `#viral`, `#fyp`, `#explorepage`).
- **Busca (SEO Instagram):** incluir 2 a 3 termos que o público pesquisa naturalmente em frases reais do corpo da legenda.
- **Links e CTA:** legenda não tem link clicável (não colar URL no corpo). Apenas **1 pedido** por legenda; se for palavra-chave para comentário, usar 1 palavra simples sem espaços nem emoji.
- **Emojis:** máximo <= 4 por 100 caracteres (nunca como marcador de lista).

```bash
python scripts/caption.py draft.txt --keywords "termo 1,termo 2"
```

## Comentários e Respostas (Regras Objetivas)
- **Comentando fora (rotina de 20 min pré-post):** 1 a 3 frases; 9 tipos (dado novo, caso faltante, discordância respeitosa começando pelo acordo, extensão de 1 linha, pergunta específica, recibo/experiência própria, correção factual breve, reenquadramento, one-liner < 10 palavras). Banir "Ótimo post", emoji no início e pitch.
- **Respondendo próprios comentários (triagem 6 buckets):** `KEYWORD` -> `LEAD` (resposta completa em público + 1 frase de convite) -> `SUBSTANCE` -> `QUESTION` (responder com Reel usando fórmula #16) -> `SUPPORT` (curtir + 3-8 palavras) -> `NOISE` (ignorar/ocultar se abusivo).

## DMs (Apenas após sinal ou vínculo)
- **Entrega de keyword:** entregar o prometido **na primeira mensagem sem gate**, + 1 linha de uso + 1 pergunta curta.
- **Abordagem morna / collab:** 2 a 4 frases referenciando algo específico, sem link/calendário na msg 1.
- **Follow-ups:** máximo 2 (`+4 dias` com fato novo; `+10 dias` fechando o loop). Nunca automatizar DM fria em massa.
