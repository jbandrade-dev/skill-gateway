# Reels: Roteiro, Ganchos (26 Fórmulas) e Beat Sheet

## Estrutura e Duração
- **Faixa ideal:** 15 a 45 segundos (< 7s infla loop sem retenção real; > 60s apenas se cada beat justificar).
- **0:00–0:02 (HOOK):** frase falada curta + card na tela no frame 1 + movimento visual inicial. Sem saudação, sem "nesse vídeo", sem vinheta.
- **0:02–0:07 (THE STAKE):** 1 linha dizendo por que importa para quem assiste.
- **0:07–fim (THE BODY):** 1 ideia por beat, mudando enquadramento/tela a cada beat (beat > 4s perde retenção).
- **Últimos 3s (PAYOFF + CTA):** entregar o que o gancho prometeu + **1 único CTA** (comentar palavra-chave, salvar ou seguir).
- **Última linha (LOOP):** ecoar 1 palavra do gancho para emendar no replay.

## Texto na Tela e Zona Segura (1080x1920)
- Máximo de **6 palavras por card**; hook card aparece no frame 1.
- Zona segura: nada acima de `y=230`, nada abaixo de `y=1440`, manter **230px livres à direita** (botões/áudio/legenda cobrem o resto).
- Legenda queimada no corpo (maioria assiste sem som).

## 26 Fórmulas de Gancho (`scripts/hooks.json`)
1. Cost Confession (`R$ X foi o custo do erro Y`)
2. Negative Command (`Pare de X. Faça Y.`)
3. Nobody Tells You (`Ninguém te conta que...`)
4. The Replacement (`X substituiu Y caro por Z`)
5. Time Collapse (`Levava X horas. Agora leva Y min.`)
6. The Receipt (`Fiz X por N dias. Os números reais:`)
7. Wrong Way, Right Way (`Você está fazendo X errado...`)
8. Insider Leak (`Passei N anos dentro de X...`)
9. The Steal (`Copie esse X que levou Y tempo`)
10. If This, Then Watch (`Se você passa por X, veja isso em Ys`)
11. Numbered With A Favourite (`N coisas... a número K ninguém usa`)
12. The Objection (`"[objeção literal]". Veja a versão que funciona`)
13. Before And After On Screen (`Mostra antes -> mostra depois -> 1 alavanca`)
14. The Callout (`[Grupo específico], você está ignorando isso`)
15. The Flop Record (`Meus primeiros N falharam. O que mudou no N+1`)
16. The Verbatim Question (`"[pergunta exata de comentário/caixinha]"`)
17. Head To Head (`A vs B por N dias`)
18. Cold Open Demo (`Começa no meio da ação`)
19. The Deadline (`X muda em [data]. Faça Y antes`)
20. Permission (`Você não precisa de [mito comum]`)
21. Mid-Sentence Start (`...e foi aí que [virada]`)
22. Contrarian Flip (`[ditado conhecido invertido]`)
23. The Statistic (`N% de [grupo] [dado real]`)
24. The Reveal (`Esse é o novo [objeto concreto]`)
25. Someone Else's Result (`Uma pessoa fez X em Y tempo`)
26. The Superlative (`O jeito mais rápido de X é Y`)

## Ferramentas Locais
```bash
python scripts/hookscore.py hooks.txt --json
python scripts/beats.py script.txt --target 30
```
- Se o melhor gancho pontuar `< 50` no `hookscore.py`, reescrever antes de roteirizar.
- Corrigir todo alerta do `beats.py`: gancho > 3s, beat > 4s, sequência abstrata sem concretude, ausência de loop.
