---
id: artcraft-design
version: 1.0.0
kind: tool-playbook
projects: [jotabe.ia.br, labmoveis, crm, frota]
domains: [editorial, layout, print, catalog, magazine]
stack: [artcraft, docker, rust]
triggers: ["designcraft", "diagramacao editorial", "catalogo impresso", "revista colunas pdf", "folder a4 designcraft"]
requires_context: ["tool:artcraft-mcp"]
requires_tools: ["artcraft-docker"]
excludes_when: ["apresentacao slides", "prototipo ui web", "edicao video", "cad tecnico"]
steps_summary: "Precedencia DesignCraft -> Grid/Margens/Colunas -> Estilos/Fluxo texto -> Exportar PDF/PNG -> Preflight PDF/X -> Gate"
---
# Playbook: Diagramação Editorial e Impressos com `designcraft-cli` (Docker)

## Regra de Precedência
- **Sempre usar `designcraft-cli` em container (`artcraft-suite:local`)** para catálogos, revistas, folders, relatórios diagramados em colunas, materiais impressos com sangria e PDF/X, em vez de HTML+PrintCSS improvisado ou scripts ReportLab crus.
- **Execução isolada:** usar `python D:\jotabdev\artcraft-docker\scripts\mcp-docker-bridge.py designcraft --workspace <pasta>` ou `D:\jotabdev\artcraft-docker\scripts\run-artcraft.ps1 designcraft -Workspace <pasta> ...`.
- **Flags MCP verificadas (`0.22.0`):** `designcraft-cli mcp --automation-read-root /workspace --automation-write-root /workspace` (`26` ferramentas).

## Procedimento
1. **Especificar formato, margens, colunas e sangria**: Definir tamanho de página (ex.: A4 `210x297 mm`), número de colunas, medianiz (gutter), sangria (bleed) para gráfica e estilos tipográficos.
2. **Montar páginas-mestre, estilos e fluxo de texto**: Criar documento via `designcraft-cli`, aplicar estilos de parágrafo/caractere consistentes, posicionar imagens vinculadas dentro de `/workspace` e encadear caixas de texto sem overset.
3. **Salvar `.designcraft` e exportar PDF + PNG por página**: Gerar o fonte editável `.designcraft`, exportar `.pdf` (com `--pdf-options` quando necessário) e exportar prévia `.png` (`--all-pages` ou `thumbnail`) para revisão visual.
4. **Executar preflight PDF/X**: Quando o destino for gráfica/impressão, rodar `designcraft-cli validate-pdf <arquivo.pdf> --standard x4` (ou `x1a`) para detectar fontes não incorporadas e violações de padrão.
5. **Inspecionar visualmente as páginas**: Abrir os PNGs gerados para conferir alinhamento em colunas, viúvas/órfãs, corte de imagens e legibilidade.

## Armadilhas Conhecidas
- Imagens vinculadas e fontes locais fora de `/workspace` falham no confinamento do container; copiar ativos para dentro do `/workspace` antes de montar a diagramação.
- Sempre conferir texto estourado (overset) nas caixas em colunas antes de exportar o PDF final.

## Checklist de Gate
- [ ] Diagramação criada via `designcraft-cli` em container isolado (`--network=none --read-only`).
- [ ] PDF exportado validado (com `validate-pdf` quando destinado a impressão).
- [ ] Páginas renderizadas em PNG e inspecionadas visualmente sem overset ou desalinhamento de colunas.
