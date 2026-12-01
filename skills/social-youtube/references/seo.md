# SEO YouTube, Capítulos, Comentários e Plano Semanal

## Descrição e Tags (`yt-seo`)
- **Primeiras 2 linhas:** únicas visíveis antes do "...mais" e usadas como snippet de busca; escrever na consulta exata que um humano digitaria.
- **Ordem abaixo:** link/recurso principal acima da dobra -> capítulos -> descrição longa (o que cobre, para quem é, pré-requisitos).
- **Tags:** sinal fraco usado só para desambiguação (grafias, siglas, nomes de ferramentas); **<= 15 tags**, sem enchimento.
- **Teste da consulta:** listar as 3 buscas que o vídeo deve vencer e confirmar que título + 2 primeiras linhas contêm esses termos.

## Capítulos Validados (`scripts/chapters.py`)
```bash
python scripts/chapters.py transcript.srt --target 8
```
Regras obrigatórias do YouTube (se quebrar qualquer uma, nenhum capítulo renderiza):
1. Primeiro timestamp obrigatoriamente **`00:00`**.
2. Mínimo de **3 capítulos**.
3. Cada capítulo com duração **>= 10 segundos**.
Reescrever títulos gerados pelo script para promessas de **3 a 5 palavras** (se não couber em 5 palavras, há 2 seções ou enchimento).

## Comentários (`yt-comment`) e Plano (`yt-plan`)
- **Comentários:** triar em `Questions` (viram próximos vídeos), `Corrections`, `Praise` (específico, sem "obrigado!" repetido) e `Bait` (ignorar). Respostas **< 30 palavras** respondendo na 1ª frase; fixar a pergunta mais útil.
- **Plano semanal (3 uploads):** 1 vídeo âncora no melhor dia do Analytics + 1 vídeo leve (reação/follow-up de comentário) + 3 Shorts cortados do âncora.
