---
id: artcraft-cad
version: 1.0.0
kind: tool-playbook
projects: [labmoveis, frota, gometa]
domains: [cad, engineering, dxf, dwg, technical-drawing]
stack: [artcraft, docker, rust]
triggers: ["cadcraft", "desenho cad dxf", "planta tecnica dwg", "converter dxf svg png", "desenho tecnico 2d"]
requires_context: ["tool:artcraft-mcp"]
requires_tools: ["artcraft-docker"]
excludes_when: ["ilustracao artistica", "apresentacao slides", "edicao video", "romaneio skp decimaljs"]
steps_summary: "Precedencia CADCraft -> Unidades metricas/layers -> Geometria/Cotas -> Salvar DXF/DWG + Converter SVG/PNG -> Inspecao visual -> Gate"
---
# Playbook: Desenho Técnico 2D e CAD (DXF/DWG) com `cadcraft-cli` (Docker)

## Regra de Precedência
- **Sempre usar `cadcraft-cli` em container (`artcraft-suite:local`)** para criar, inspecionar, validar ou converter desenhos técnicos 2D (`.dxf`, `.dwg`, `.dwt`) para `.svg`, `.png` ou `.pdf`, em vez de montar DXF cru por concatenação de texto.
- **Execução isolada:** usar `python D:\jotabdev\artcraft-docker\scripts\mcp-docker-bridge.py cadcraft --workspace <pasta>` ou `D:\jotabdev\artcraft-docker\scripts\run-artcraft.ps1 cadcraft -Workspace <pasta> ...`.
- **Flags MCP verificadas (`0.21.0`):** `cadcraft-cli mcp --automation-read-root /workspace --automation-write-root /workspace` (`12` ferramentas).

## Procedimento
1. **Definir unidades e camadas técnicas**: Iniciar desenho (`new {metric: true}` para milímetros/metros no padrão brasileiro), organizar layers padronizadas (contorno, eixo/centro, cotas, hachuras, carimbo).
2. **Construir ou inspecionar geometria precisa**: Abrir arquivo existente (`open` / `info`) ou executar comandos CAD via `execute`/`script`/`command_line` com coordenadas exatas e blocos/cotas consistentes.
3. **Exportar entregável CAD + derivações visuais**: Salvar `.dxf`/`.dwg` em `/workspace` e converter para `.svg` / `.png` / `.pdf` com `cadcraft-cli convert <in> <out>`.
4. **Validar fidelidade de roundtrip quando necessário**: Para intercâmbio crítico DXF/DWG, rodar `cadcraft-cli roundtrip` para detectar perdas de entidade antes de enviar para cliente/CNC/marcenaria.
5. **Inspecionar visualmente o desenho renderizado**: Abrir o `.png` exportado para conferir legibilidade de cotas, espessura de linha, hachuras e carimbo técnico.

## Armadilhas Conhecidas
- Atenção à unidade (`metric: true` vs imperial) ao iniciar desenho novo para evitar escala 25.4x errada.
- Caracteres técnicos (ex.: `Ø`, acentos PT-BR) dependem de fontes de fallback; se houver glifo ausente, configurar `--fontfallback` ou validar no PNG renderizado.

## Checklist de Gate
- [ ] Desenho/conversão executado via `cadcraft-cli` em container isolado (`--network=none --read-only`).
- [ ] DXF/DWG validado (`info` e/ou `roundtrip`) e exportado em `/workspace`.
- [ ] Render PNG/SVG inspecionado visualmente (cotas, camadas e dimensões legíveis).
