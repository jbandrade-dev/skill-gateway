---
id: artcraft-effect
version: 1.0.0
kind: tool-playbook
projects: [jotabe.ia.br, crm, gometa, frota]
domains: [motion, animation, lottie, video-fx]
stack: [artcraft, docker, rust, astro, nextjs]
triggers: ["effectcraft", "animacao lottie", "motion graphics", "criar lottie json", "animacao interface"]
requires_context: ["tool:artcraft-mcp"]
requires_tools: ["artcraft-docker"]
excludes_when: ["edicao corte video longo", "imagem estatica", "apresentacao slides"]
steps_summary: "Precedencia EffectCraft -> Spec comp fps/duracao -> Layers/Keyframes path -> Exportar Lottie/MP4 -> Render frames -> Gate"
---
# Playbook: Motion Design e Lottie com `effectcraft-cli` (Docker)

## Regra de Precedência
- **Sempre usar `effectcraft-cli` em container (`artcraft-suite:local`)** para animações de interface, micro-interações, motion graphics e exportação **Lottie JSON / `.lottie` / MP4 / WebM / GIF**, em vez de escrever JSON Lottie manualmente à mão.
- **Execução isolada:** usar `python D:\jotabdev\artcraft-docker\scripts\mcp-docker-bridge.py effectcraft --workspace <pasta>` ou `D:\jotabdev\artcraft-docker\scripts\run-artcraft.ps1 effectcraft -Workspace <pasta> ...`.
- **Flags MCP verificadas (`0.26.0`):** `effectcraft-cli mcp --automation-read-root /workspace --automation-write-root /workspace` (`27` ferramentas).

## Procedimento
1. **Definir composição, fps e duração**: Criar composição (`comp.new`) com largura/altura exatas (ex.: `512x512` para Lottie de UI), `frameRate` (`24` ou `30`), `duration` em segundos e fundo (ou transparente para overlay).
2. **Construir layers e formas**: Adicionar `layer.newShape`, `layer.newSolid` ou `layer.newText` (ou importar SVG via `edit.pasteSvg`) com nomes explícitos por camada.
3. **Animar propriedades com caminhos exatos**: Inserir keyframes via `prop.addKey` usando `path` (`transform/position`, `transform/scale`, `transform/rotation`, `transform/opacity`) e ajustar easing (`keys.interpolation`).
4. **Exportar Lottie ou vídeo dentro de `/workspace`**: Para web/app, usar `file.exportLottie` (preferir `textAsShapes: true` se houver texto); para vídeo/prévia, usar `effectcraft-cli render --out ...`.
5. **Validar estrutura e inspecionar frames**: Conferir JSON Lottie (`v`, `fr`, `ip`, `op`, `layers`) e renderizar frames inicial/médio/final com `effectcraft-cli render-frame --time S --out frame.png` para inspeção visual.

## Armadilhas Conhecidas
- **Armadilha de parâmetro em `prop.addKey`:** o parâmetro obrigatório é **`path`** (ex.: `"path": "transform/position"`), e **não** `prop: "Transform.Position"` — passar `prop` com nome inválido falha na validação.
- Scripts `.jsx` são recusados quando o servidor MCP roda confinado com `--automation-read-root` / `--automation-write-root`; usar comandos MCP estruturados (`execute_command` / `run`).

## Checklist de Gate
- [ ] Animação gerada via `effectcraft-cli` em container isolado (`--network=none --read-only`).
- [ ] JSON Lottie validado (ou MP4/GIF verificado) e salvo em `/workspace`.
- [ ] Frames representativos renderizados com `render-frame` e inspecionados visualmente.
