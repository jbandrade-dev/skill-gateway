---
id: svg-vectorize-kaggle
version: 1.0.0
kind: tool-playbook
projects: [jotabe.ia.br, labmoveis, frota]
domains: [design, vector, media]
stack: [kaggle-gpu, unlimited-svg]
triggers:
  - "vetorizar imagem complexa"
  - "converter foto ou croqui em svg"
  - "unlimited-svg kaggle"
  - "transformar png em svg editavel"
requires_context:
  - "tool:media-voicestudio-kaggle"
requires_tools:
  - "kaggle-cli"
excludes_when:
  - "criar logotipo ou icone vetorial do zero"
steps_summary: "Classificar imagem vs criacao -> Checar cota 30h/sem -> Preparar input -> Rodar notebook Kaggle -> Validar XML SVG -> Refinar no VectorCraft"
---

# Vetorização de Imagens/Croquis via Unlimited-SVG (Kaggle GPU 30h/sem)

Use este playbook quando precisar converter uma **imagem raster complexa, foto, documento ou croqui** em **SVG vetorial editável**, preservando a VRAM do desktop local. Para **logotipos ou ícones criados do zero**, use `artcraft-vector` (`VectorCraft`).

## Procedimento

1. **Confirmar que o caso é vetorização raster→SVG**: se for criação autoral limpa, abortar e usar `artcraft-vector`.
2. **Verificar cota semanal do Kaggle (teto de 30h/semana)**:
   - Conferir último `quota_report.json` em `D:\jotabdev\material-mkt\kaggle-unlimited-svg\`.
   - Informar `PRIOR_WEEKLY_USED_HOURS` para manter o teto de 30h seguro.
3. **Preparar notebook/input**:
   - Pasta padrão: `D:\jotabdev\material-mkt\kaggle-unlimited-svg\` (`kernel-metadata.json` + `script.py`).
   - Enviar imagem de entrada via dataset privado ou `INPUT_IMAGE_PATH`.
4. **Executar e baixar resultado**:
   - `kaggle kernels push -p D:\jotabdev\material-mkt\kaggle-unlimited-svg`
   - Acompanhar com `kaggle kernels status jbandrade/unlimited-svg-vectorize` e baixar com `kaggle kernels output`.
5. **Validar saída e registrar cota**:
   - Confirmar `/kaggle/working/output.svg` válido (XML bem-formado) e anotar `total_runtime_seconds` do `quota_report.json`.
6. **Pós-processamento opcional**:
   - Se precisar limpar camadas/cores para a web, passar o SVG resultante no `VectorCraft` (`artcraft-vector`).
