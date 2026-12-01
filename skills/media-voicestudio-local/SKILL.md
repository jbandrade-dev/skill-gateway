---
id: media-voicestudio-local
version: 1.0.0
kind: tool-playbook
projects: [jotabe.ia.br, gometa, frota]
domains: [audio, voice, tts, media]
stack: [voicestudio, docker]
triggers:
  - "gerar voz clonada ou tts no voicestudio"
  - "dublar ou transcrever audio local com omnivoice"
  - "audio clone joao voicestudio"
requires_context:
  - "tool:media-voicestudio-kaggle"
requires_tools:
  - "voicestudio-mcp"
excludes_when:
  - "editar video ou cortar faixas no filmcraft"
steps_summary: "Confirmar container omnivoice-studio-gpu -> Definir OMNIVOICE_MCP_OUTPUT_MODE=files -> Validar roteiro e consentimento -> Gerar/transcrever audio -> Conferir qualidade"
---

# Síntese, Clonagem e Transcrição Local com VoiceStudio

Use o **`VoiceStudio` (`debpalash/VoiceStudio`)** via container local `omnivoice-studio-gpu` (`http://127.0.0.1:3900/mcp` ou `http://host.docker.internal:3900/mcp`) para clonagem de voz, TTS, dublagem e transcrição PT-BR sem custo de API externa.

## Procedimento

1. **Subir e verificar saúde do serviço local (somente quando precisar gerar áudio)**:
   - Iniciar container `docker start omnivoice-studio-gpu` e validar `GET http://127.0.0.1:3900/health`.
2. **Garantir segurança de contexto e pasta**:
   - Preferir `OMNIVOICE_MCP_OUTPUT_MODE=files` com `OMNIVOICE_MCP_BASE_PATH` apontando apenas para a pasta de mídia do projeto (evitar retorno de WAV inline em base64 no contexto do LLM).
3. **Validar roteiro e transparência**:
   - Para clonagem da voz do João (ex.: vídeo da home em `jotabe.ia.br`), confirmar amostra de referência limpa e abertura transparente aprovada pelo Jota.
4. **Executar via MCP (`generate_speech`, `clone_voice`, `transcribe`, `list_voices`)**:
   - Exportar WAV/Ogg e, se necessário para web, converter/acoplar no `FilmCraft` (`artcraft-film`).
5. **Desligar container após lote pesado** se for liberar VRAM da GPU para outras tarefas.

## Checklist

- [ ] Health check de `omnivoice-studio-gpu` (`3900/health`) respondendo.
- [ ] Saída configurada em arquivo (sem base64 gigante no contexto do agente).
- [ ] Áudio conferido auditivamente quanto a pronúncia PT-BR e ruído.
