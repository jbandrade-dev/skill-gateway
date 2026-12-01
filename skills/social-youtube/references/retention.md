# Retenção, Auditoria de Canal e Pesquisa Viral

## Análise de Retenção (`scripts/retention.py`)
Exportar CSV em `Studio -> Vídeo -> Analytics -> Engajamento -> Retenção de público`.
```bash
python scripts/retention.py retention.csv --duration 600 --transcript transcript.srt
```
- **HOOK LEAK:** perda nos primeiros 30s (`< 25%` é saudável). Correção fica nos primeiros 15s do roteiro, nunca na edição.
- **CLIFFS:** quedas abruptas pontuais (troca de assunto sem aviso, jabá longo, introdução longa). Cruzar com `--transcript` para achar a frase exata.
- **SLIDE:** sangramento contínuo no meio = ritmo lento (corrigir cortando excesso, não reescrevendo).
- Se hook leak estiver saudável e o slide for plano, o gargalo é **packaging** (`references/packaging.md`). Entregar **1 único maior vazamento** e 1 ação corretiva.

## Auditoria de Canal (`yt-audit`)
Inspecionar nesta ordem:
1. Últimos 10 títulos juntos no `scripts/title.py` (checar variedade de formato).
2. Thumbnails reduzidas ao tamanho do feed (legibilidade).
3. Primeiros 15s dos 3 últimos vídeos no `scripts/hookscore.py`.
4. Consistência de upload (constância > explosões seguidas de hiato).
5. Gráfico de retenção.
Entregar 1 maior correção prioritária + 3 pontos que já funcionam + o que **não** mexer agora.

## Pesquisa Viral por Outlier (`scripts/swipe.py`)
```bash
python scripts/swipe.py collected.json --min 2.0
```
- Exige mínimo de **4 vídeos por canal** para calcular mediana válida. Ranquear por múltiplo sobre a mediana do próprio canal (`yt-dlp --flat-playlist -J` público, nunca sessão logada).
