---
id: artcraft-photo
version: 1.0.0
kind: tool-playbook
projects: [jotabe.ia.br, crm, labmoveis, frota]
domains: [design, image, raster, banner, social]
stack: [artcraft, docker, rust]
triggers: ["banner imagem", "post imagem", "photocraft", "composicao raster", "edicao psd png", "capa opengraph"]
requires_context: ["tool:artcraft-mcp"]
requires_tools: ["artcraft-docker"]
excludes_when: ["tratamento raw fotografia", "logotipo vetorial", "apresentacao slides", "edicao video"]
steps_summary: "Precedencia PhotoCraft -> Brief/Dimensoes -> Camadas/Composicao -> Exportar PNG/JPG/PSD -> Inspecao visual -> Gate"
---
# Playbook: Composição e Edição de Imagens com `photocraft-cli` (Docker)

## Regra de Precedência
- **Sempre usar `photocraft-cli` em container (`artcraft-suite:local`)** para banners, posts, composições em camadas, peças publicitárias e manipulação raster (`.pcraft`, `.psd`, `.png`, `.jpg`, `.webp`, `.tif`), em vez de scripts Python/Pillow improvisados ou HTML-to-image ad hoc.
- **Execução isolada:** usar `python D:\jotabdev\artcraft-docker\scripts\mcp-docker-bridge.py photocraft --workspace <pasta>` ou `D:\jotabdev\artcraft-docker\scripts\run-artcraft.ps1 photocraft -Workspace <pasta> ...`.
- **Flags MCP verificadas (`0.23.1`):** `photocraft-cli mcp --no-gpu --automation-read-root /workspace --automation-write-root /workspace` (`26` ferramentas).

## Procedimento
1. **Definir formato e resolução**: Confirmar largura x altura em pixels (ex.: `1200x630` OpenGraph, `1080x1350` feed vertical, `1200x400` banner), profundidade de cor e tokens visuais.
2. **Preparar insumos dentro de `/workspace`**: Garantir que todas as imagens de entrada (`.png`, `.jpg`, `.psd`, `.webp`) estejam dentro do diretório montado em `/workspace` (arquivos fora são recusados).
3. **Montar composição em camadas**: Criar ou abrir documento via `photocraft-cli` MCP (`command_run`/`command_batch`) ou `run`, organizando fundo, recortes, máscaras, ajustes de cor e tipografia em camadas nomeadas.
4. **Exportar entregável + editável**: Exportar versão final (`.png`/`.jpg`/`.webp`) e manter `.pcraft` ou `.psd` quando houver previsão de retrabalho.
5. **Inspecionar visualmente o render**: Abrir a imagem exportada para verificar nitidez, enquadramento, ausência de cortes de texto e contraste sobre fundos fotográficos.
6. **Refinar antes de entregar**: Corrigir posicionamento, padding ou peso tipográfico e re-exportar antes de integrar ao projeto.

## Armadilhas Conhecidas
- Usar sempre `--no-gpu` no container headless para evitar sondagem desnecessária de adaptador Vulkan/GPU.
- Não referenciar caminhos absolutos do host fora de `/workspace`; o container bloqueia leitura/escrita externa.

## Checklist de Gate
- [ ] Imagem gerada via `photocraft-cli` em container isolado (`--network=none --read-only --no-gpu`).
- [ ] Dimensões exatas e qualidade de compressão conferidas no arquivo exportado.
- [ ] Peça inspecionada visualmente para contraste, margens e legibilidade.
