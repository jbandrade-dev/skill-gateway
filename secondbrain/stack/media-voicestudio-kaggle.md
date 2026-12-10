---
id: tool:media-voicestudio-kaggle
kind: tool
title: Mídia e GPU (VoiceStudio local, Kaggle/Colab com humano no loop, Blender local)
summary: Ferramentas de mídia em uso experimental - VoiceStudio ligado ao Hermes local, Kaggle/Colab só com o Jota rodando o notebook, e Blender local quando ele basta para o render.
tags: [camada-lab, experimental, voicestudio, kaggle, colab, gpu, blender, audio, tts, video, reels, media, human-in-the-loop]
edges:
  - rel: used_by
    target: project:aios-homelab
---
# VoiceStudio, Kaggle e render local

## Status (auditoria 2026-12-10)

- **Experimental:** VoiceStudio conectado ao runtime Hermes local (`hermes-local`, sem tocar na VPS; README sem data).
- **Uso pontual com humano no loop:** Kaggle e Colab - o Claude entrega o notebook, o Jota roda e devolve (decisão registrada em 2026-11-15).
- **Registro de 2026-11-16:** no render do jbandrade.com o Blender local bastou (89 quadros em menos de 2 min) e o Kaggle não foi usado.
- Nenhum uso de VoiceStudio em produção encontrado.

## Evidências

- `D:\jotabdev\hermes-local\README.md:3` (Hermes v0.23.5 + Scrapling MCP + Agent-Reach + VoiceStudio).
- `D:\jotabdev\jbandrade.com\DECISOES.md:13` (2026-11-15) e `:27` (2026-11-16).
- `D:\jotabdev\jotabe.ia.br\HANDOFF.md:70` (menção a Kaggle).

## Incertezas

- Versão e forma de instalação do VoiceStudio não documentadas nos arquivos lidos.
