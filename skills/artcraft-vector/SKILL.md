---
id: artcraft-vector
version: 2.0.0
kind: tool-playbook
projects: [jotabe.ia.br, crm, frota, gometa]
domains: [design, vector, svg, graphics]
stack: [artcraft, docker, rust, astro, nextjs, tailwind]
triggers: ["vetor svg", "artcraft vector", "criar icone", "logo vetorial", "diagrama svg", "ilustracao vetorial"]
requires_context: ["tool:artcraft-mcp"]
requires_tools: ["artcraft-docker"]
excludes_when: ["auditoria de seguranca", "deploy producao", "qualificacao b2b", "edicao fotografica"]
steps_summary: "Precedencia ArtCraft -> Spec geometrica -> VectorCraft Docker MCP/CLI -> Paths/Contraste -> Exportar SVG/PNG -> Gate"
---
# Playbook: Criação Vetorial com `vectorcraft-cli` (Docker)

## Regra de Precedência
- **Sempre usar `vectorcraft-cli` em container (`artcraft-suite:local`)** para logotipos, ícones, diagramas, badges e ilustrações vetoriais, em vez de escrever `<svg>` manualmente à mão ou improvisar raster.
- **Execução isolada:** usar `python D:\jotabdev\artcraft-docker\scripts\mcp-docker-bridge.py vectorcraft --workspace <pasta>` (MCP) ou `D:\jotabdev\artcraft-docker\scripts\run-artcraft.ps1 vectorcraft -Workspace <pasta> ...` (CLI batch).
- **Flags MCP verificadas (`0.25.1`):** `vectorcraft-cli mcp --headless --automation-read-root /workspace --automation-write-root /workspace` (`33` ferramentas).

## Procedimento
1. **Definir brief, canvas e tokens**: Especificar dimensões (`width`/`height` em `Pixels` ou `Points`), `colorMode` (`rgb` para web ou `cmyk` para impresso) e paleta exata `#rrggbb` antes de abrir o documento.
2. **Construir geometria em camadas via `vectorcraft-cli`**: Iniciar documento (`file.new`), criar primitivas em grid inteiro (`shape.rectangle`, `shape.ellipse`, `shape.polygon`, `shape.star`, `path.create`), aplicar preenchimentos (`paint.setFill`) e traços (`paint.setStroke`), nomeando grupos/camadas.
3. **Normalizar tipografia e paths**: Em `text.create`, conferir `bounds` e `overflow`; para exportação web portável sem dependência de fonte do cliente, usar `--outline-text` no `convert` ou converter texto crítico em outlines antes do SVG final.
4. **Exportar SVG + PNG de conferência dentro de `/workspace`**: Salvar fonte editável (`.vectorcraft`) quando necessário e exportar `.svg` + `.png` via `document.export` ou `--export` (sessões headless descartam alterações não exportadas ao encerrar).
5. **Inspecionar visualmente e validar contraste**: Abrir o `.png` renderizado para checar alinhamento, margens, legibilidade em tamanho reduzido (16px/24px) e contraste WCAG (>= 4.5:1 para ícones funcionais/texto).
6. **Refinar e integrar**: Ajustar coordenadas/cores se houver corte ou baixo contraste e copiar os artefatos finais para a pasta de assets do projeto.

## Armadilhas Conhecidas
- `paint.setFill` e `text.create` **recusam `#rrggbbaa` e `#rgba`**: passar sempre `#rrggbb` + `opacity` (`0..100`).
- Caminhos fora de `/workspace` são recusados pelo confinamento (`--automation-read-root` / `--automation-write-root`).

## Checklist de Gate
- [ ] Arte gerada via `vectorcraft-cli` dentro de `artcraft-suite:local` (`--network=none --read-only`), nunca `<svg>` digitado manualmente.
- [ ] SVG validado (`viewBox` explícito, XML íntegro) e PNG derivado inspecionado visualmente.
- [ ] Documento salvo/exportado dentro de `/workspace` antes de encerrar a sessão MCP.
