# Roteiros YouTube: Primeiros 15s, 21 Fórmulas e Beats

## Estrutura do Roteiro (`yt-script`)
- **0:00–0:15 (Hook):** confirmar o clique prometido pelo título, abrir uma pergunta que o espectador não consegue fechar e provar que o payoff existe. Escrever **5 ganchos** com fórmulas distintas de `scripts/hooks.json`, ranquear com `python scripts/hookscore.py` e entregar os **2 melhores** com pontuação.
- **0:15–0:45 (The Turn):** 1 frase dizendo o que o vídeo vai fazer e começar imediatamente. Proibido vinheta longa, "antes de começar", apresentação do canal ou pedido de inscrição (causas do penhasco de 0:30).
- **Corpo:** 1 ideia por beat. Marcar cada beat com `[ON SCREEN: ...]` (b-roll, tela, gráfico, corte) para não virar podcast em vídeo.
- **Payoff:** entregar explicitamente o que o gancho prometeu.
- **Fechamento:** **1 único CTA** (não pedir curtir, comentar, se inscrever e clicar no link ao mesmo tempo).
- Estimar duração em **150 palavras por minuto**.

## 21 Fórmulas de Gancho (`scripts/hooks.json`)
`the-statistic`, `someone-elses-result`, `the-mistake`, `contrarian-flip`, `the-reveal`, `the-superlative`, `the-clock`, `i-tried-it`, `the-question`, `the-before-after`, `the-teardown`, `the-stack`, `the-warning`, `the-list`, `the-receipt`, `the-insider`, `the-impossible`, `the-comparison`, `the-origin`, `the-deadline`, `the-direct-address`.

## Edição por Transcrição (`yt-edit` / `scripts/deadair.py`)
```bash
python scripts/deadair.py transcript.srt --floor 0.35 --json
```
- **DEAD:** pausas acima do piso cortadas pelo **meio** (preserva respiração dos dois lados).
- **FILLER:** cacoetes ("um", "então", "basicamente").
- **REPEAT:** reinício de frase comparado contra a fala anterior (ignorando "um" intermediário).
- Conferir contra vídeo se houver demo silenciosa na tela (o corte de fala superestima cortes totais).
