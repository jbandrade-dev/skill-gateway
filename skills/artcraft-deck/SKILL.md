---
id: artcraft-deck
version: 1.0.0
kind: tool-playbook
projects: [jotabe.ia.br, crm, gometa, labmoveis, frota]
domains: [presentation, slides, pitch, proposal]
stack: [artcraft, docker, rust]
triggers: ["deckcraft", "apresentacao slides", "criar pptx", "pitch deck", "slides proposta", "exportar powerpoint"]
requires_context: ["tool:artcraft-mcp"]
requires_tools: ["artcraft-docker"]
excludes_when: ["documento texto longo", "diagramacao revista", "edicao pdf existente", "animacao lottie"]
steps_summary: "Precedencia DeckCraft -> Roteiro/Tema -> Slides 960x540 -> Salvar PPTX/PDF -> Render PNG -> Inspecao visual -> Gate"
---
# Playbook: Apresentações e Pitch Decks com `deckcraft-cli` (Docker)

## Regra de Precedência
- **Sempre usar `deckcraft-cli` em container (`artcraft-suite:local`)** para apresentações, propostas em slides e pitch decks (`.deckcraft`, `.pptx`, `.pdf`), em vez de gerar HTML/Reveal.js improvisado, scripts `python-pptx` crus ou subir Presenton sem demanda explícita por UI web (ver `docs/DECISAO-DECKCRAFT-VS-PRESENTON.md`).
- **Execução isolada:** usar `python D:\jotabdev\artcraft-docker\scripts\mcp-docker-bridge.py deckcraft --workspace <pasta>` ou `D:\jotabdev\artcraft-docker\scripts\run-artcraft.ps1 deckcraft -Workspace <pasta> ...`.
- **Flags MCP verificadas (`0.20.0`):** `deckcraft-cli mcp --automation-read-root /workspace --automation-write-root /workspace` (`25` ferramentas; **não** aceita `--headless` — a presença das raízes já inicia o servidor in-process headless).

## Procedimento
1. **Definir narrativa, tema e estrutura de slides**: Mapear sequência de slides (capa, problema, arquitetura/solução, provas, próximos passos), layouts (`title`, `titleAndContent`, `twoContent`, `comparison`, `titleOnly`, `blank`) e paleta.
2. **Construir slides no canvas `960x540 pt`**: Criar apresentação (`file.new`), adicionar slides (`slide.new`), inserir formas/cards (`shape.insert` com `rect: [x, y, width, height]` em pontos), tabelas (`insert.table`) e notas (`slide.notes`).
3. **Executar lote reprodutível quando aplicável**: Para decks estruturados via CLI, usar `deckcraft-cli run --cmd-file comandos.txt` (evita problemas de escaping de shell e suporta até 16 MiB por linha).
4. **Salvar `.pptx` / `.deckcraft` e exportar `.pdf` + `.png`**: Executar `file.save` (`.pptx` e/ou `.deckcraft`) e `file.export` para `.pdf` e `.png` (`slide` 0-based) dentro de `/workspace`.
5. **Inspecionar visualmente cada slide renderizado**: Conferir `deckcraft-cli info <arquivo.pptx>` e abrir os PNGs dos slides para validar margens, quebra de texto, sobreposição de shapes e contraste.
6. **Refinar e validar saída final**: Ajustar coordenadas/tamanhos de fonte se houver texto encavalado e re-exportar `.pptx` e `.pdf`.

## Armadilhas Conhecidas
- Índices de slides são **0-based** (`slide: 0` = primeiro slide).
- `deckcraft-cli mcp` **recusa `--headless`**; usar somente `--automation-read-root /workspace --automation-write-root /workspace`.
- Comandos `format.*` atuam sobre o objeto recém-criado/selecionado no slide atual; usar `slide.go {"index": N}` e `edit.select {"ids": [...]}` ao voltar para slides anteriores.

## Checklist de Gate
- [ ] Deck gerado via `deckcraft-cli` em container isolado (`--network=none --read-only`).
- [ ] `.pptx` e `.pdf` gravados em `/workspace` e conferidos com `deckcraft-cli info` / `pdfcraft-cli info`.
- [ ] Slides chave renderizados em `.png` e inspecionados visualmente sem overflow ou sobreposição.
