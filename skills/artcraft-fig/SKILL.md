---
id: artcraft-fig
version: 1.0.0
kind: tool-playbook
projects: [jotabe.ia.br, crm, gometa, labmoveis, frota]
domains: [ui, ux, design-system, wireframe, prototype]
stack: [artcraft, docker, rust, nextjs, astro, tailwind]
triggers: ["figcraft", "wireframe interface", "prototipo ui", "mockup tela", "design system tela", "landing page visual"]
requires_context: ["tool:artcraft-mcp"]
requires_tools: ["artcraft-docker"]
excludes_when: ["implementacao codigo css", "logotipo vetorial puro", "apresentacao slides", "diagramacao impressa"]
steps_summary: "Precedencia FigCraft -> Grid/Tokens -> Frames/Componentes -> Exportar PNG/SVG/PDF -> Inspecao visual -> Gate"
---
# Playbook: UI/UX e Protótipos com `figcraft-cli` (Docker)

## Regra de Precedência
- **Sempre usar `figcraft-cli` em container (`artcraft-suite:local`)** para mockups de telas, wireframes de alta fidelidade, fluxos UI/UX e visualização de design systems (`.figcraft`, `.fig`, `.penpot`, `.svg`, `.png`), em vez de desenhar caixas SVG ou HTML descartável à mão.
- **Execução isolada:** usar `python D:\jotabdev\artcraft-docker\scripts\mcp-docker-bridge.py figcraft --workspace <pasta>` ou `D:\jotabdev\artcraft-docker\scripts\run-artcraft.ps1 figcraft -Workspace <pasta> ...`.
- **Flags MCP verificadas (`0.19.0`):** `figcraft-cli mcp --headless --automation-read-root /workspace --automation-write-root /workspace` (`24` ferramentas).

## Procedimento
1. **Estabelecer viewport, grid e tokens**: Definir frames alvo (ex.: Desktop `1440x900` e Mobile `390x844`), escala tipográfica, espaçamentos em múltiplos de 4/8px e tokens de cor antes de criar nós.
2. **Estruturar árvore de componentes**: Criar página/frames via `create_node` e `set_properties` usando hierarquia limpa (Header, Hero, Cards, Form, Footer) e auto-layout consistente.
3. **Garantir consistência tipográfica determinística**: Quando a fidelidade entre máquinas for crítica, passar `--no-system-fonts` (ou `FIGCRAFT_NO_SYSTEM_FONTS=1`) para usar exclusivamente fontes embutidas no `figcraft-cli`.
4. **Exportar frames e salvar fonte `.figcraft`**: Exportar cada frame crítico como `.png` (e `.svg`/`.pdf` quando necessário) via `export` / `render`, além de salvar o `.figcraft` editável no `/workspace`.
5. **Inspecionar visualmente cada viewport**: Abrir os PNGs exportados e checar alinhamento, hierarquia visual, contraste de botões/textos, truncamento e respiração em mobile e desktop.
6. **Refinar e congelar spec**: Corrigir colisões ou problemas de ritmo vertical antes de entregar para implementação em código.

## Armadilhas Conhecidas
- Sem `--headless` e sem `--automation-read-root` / `--automation-write-root`, o `figcraft-cli` tenta anexar a uma GUI local inexistente; manter sempre os flags da bridge.
- Textos podem variar de métrica caso fontes customizadas não estejam no container; preferir fontes embutidas (`--no-system-fonts`) ou fontes Liberation/DejaVu instaladas na imagem.

## Checklist de Gate
- [ ] Protótipo criado via `figcraft-cli` em container isolado (`--headless`, `--network=none`, `--read-only`).
- [ ] Arquivo `.figcraft` salvo e PNGs dos viewports principais exportados em `/workspace`.
- [ ] Renders conferidos visualmente (hierarquia, contraste, zero overflow/sobreposição).
