---
id: artcraft-film
version: 1.0.0
kind: tool-playbook
projects: [jotabe.ia.br, frota, labmoveis]
domains: [video, editing, timeline, audio, mp4]
stack: [artcraft, docker, rust]
triggers: ["filmcraft", "editar video", "montagem timeline mp4", "cortar video", "exportar h264"]
requires_context: ["tool:artcraft-mcp"]
requires_tools: ["artcraft-docker"]
excludes_when: ["animacao vetorial lottie", "imagem estatica", "tratamento raw foto", "roteiro texto"]
steps_summary: "Precedencia FilmCraft -> Confinamento OS -> Importar midias /workspace -> Timeline/Cortes -> Exportar MP4 -> Probe + Render frames -> Gate"
---
# Playbook: Edição e Montagem de Vídeo com `filmcraft-cli` (Docker)

## Regra de Precedência
- **Sempre usar `filmcraft-cli` em container (`artcraft-suite:local`)** para montagem de timeline, cortes, composição de faixas de vídeo/áudio e exportação H.264/HEVC/ProRes/GIF, quando houver edição estruturada de projeto em vez de transcodificação simples.
- **Confinamento obrigatório por container (OS):** `filmcraft-cli` (`0.21.0`) **recusa flags `--automation-read-root` / `--automation-write-root`**. Por isso, deve ser executado **exclusivamente** dentro do container Docker (`--network=none --read-only --cap-drop=ALL --tmpfs /tmp -v <pasta>:/workspace`) via `scripts/mcp-docker-bridge.py filmcraft --workspace <pasta>` ou `scripts/run-artcraft.ps1 filmcraft -Workspace <pasta> ...`.
- **Flags MCP verificadas (`0.21.0`):** `filmcraft-cli mcp` (`17` ferramentas; isolamento garantido pelo container).

## Procedimento
1. **Validar insumos dentro de `/workspace`**: Colocar todos os clipes, imagens e faixas de áudio dentro da pasta montada em `/workspace` e inspecionar mídia com `filmcraft-cli probe <arquivo>`.
2. **Estruturar projeto e sequência**: Importar mídias (`media_import` / `import`), configurar resolução e FPS da sequência (`inspect`), posicionar clipes na timeline usando `seconds=`, `frame=` ou `timecode=`.
3. **Executar cortes, transições e áudio**: Aplicar operações de timeline (`exec` / `command_batch`), verificando duração total e sincronismo antes de renderizar.
4. **Exportar dentro de `/workspace`**: Exportar via `export` / `file.exportMedia` (ex.: `h264`, `hevc`, `prores`, `gif`) gravando explicitamente em `/workspace/<saida>.mp4`.
5. **Validar saída por `probe` e quadros renderizados**: Rodar `filmcraft-cli probe <saida.mp4>` para conferir codec/resolução/fps/duração e `filmcraft-cli render --seconds S --out frame.png` em pontos-chave para inspeção visual.

## Armadilhas Conhecidas
- **Nunca passar `--automation-read-root` ou `--automation-write-root` ao `filmcraft-cli`:** ele rejeita flags desconhecidas. A segurança é 100% garantida pelo container `--network=none --read-only` montando apenas `/workspace`.
- Mídia ausente/offline faz o `export` renderizar placeholders e sair com código `1` (a menos que `--allow-offline` seja passado).
- Sempre confirmar se o arquivo de saída em `/workspace` existe e tem duração esperada via `probe`.

## Checklist de Gate
- [ ] Execução realizada exclusivamente dentro de `artcraft-suite:local` (`--network=none --read-only --cap-drop=ALL`).
- [ ] Vídeo exportado em `/workspace` validado com `filmcraft-cli probe`.
- [ ] Quadros representativos renderizados em PNG (`render --seconds ...`) e conferidos visualmente.
