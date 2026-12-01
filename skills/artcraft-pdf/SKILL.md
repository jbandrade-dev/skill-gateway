---
id: artcraft-pdf
version: 1.0.0
kind: tool-playbook
projects: [jotabe.ia.br, crm, gometa, labmoveis, frota]
domains: [pdf, document, inspection, redaction, extraction]
stack: [artcraft, docker, rust]
triggers: ["pdfcraft", "editar pdf", "extrair paginas pdf", "combinar pdf", "auditar redacao pdf", "inspecionar pdf"]
requires_context: ["tool:artcraft-mcp"]
requires_tools: ["artcraft-docker"]
excludes_when: ["criar apresentacao slides", "diagramacao editorial nova", "edicao imagem raster"]
steps_summary: "Precedencia PdfCraft -> Info/Audit entrada -> Operacao MCP/CLI -> Validar texto/info -> Render PNG -> Gate"
---
# Playbook: Inspeção, Edição e Auditoria de PDFs com `pdfcraft-cli` (Docker)

## Regra de Precedência
- **Sempre usar `pdfcraft-cli` em container (`artcraft-suite:local`)** para ler, combinar, dividir, extrair páginas, girar, anotar, assinar, otimizar, fazer OCR ou auditar PDFs existentes, em vez de scripts ad hoc (`pypdf`/`pdfminer`) ou edição destrutiva manual.
- **Execução isolada:** usar `python D:\jotabdev\artcraft-docker\scripts\mcp-docker-bridge.py pdfcraft --workspace <pasta>` (aceita `-- --compact` para reduzir as `217` ferramentas ao núcleo compacto + `tool_search`/`tool_call`) ou `D:\jotabdev\artcraft-docker\scripts\run-artcraft.ps1 pdfcraft -Workspace <pasta> ...`.
- **Flags MCP verificadas (`0.23.1`):** `pdfcraft-cli mcp --automation-read-root /workspace --automation-write-root /workspace` (`217` ferramentas; suporta `--compact`).

## Procedimento
1. **Inspecionar PDF de entrada no `/workspace`**: Rodar `pdfcraft-cli info <arquivo.pdf>` (páginas, dimensões, PDF/A, PDF/UA, criptografia, reparos) e `pdfcraft-cli text <arquivo.pdf>` antes de modificar.
2. **Auditar tarjas quando houver sigilo/LGPD**: Executar `pdfcraft-cli audit <arquivo.pdf>` para detectar falsas tarjas (faux redactions onde texto subjacente ainda pode ser copiado).
3. **Executar operação determinística**: Usar subcomandos CLI (`extract`, `combine`, `split`, `edit`, `batch`) ou ferramentas MCP (`doc_open`, etc.) gravando sempre em arquivo de saída separado dentro de `/workspace`.
4. **Verificar integridade da saída**: Conferir contagem de páginas e metadados com `pdfcraft-cli info <saida.pdf>` e texto extraído com `pdfcraft-cli text <saida.pdf>`.
5. **Renderizar páginas para conferência visual**: Executar `pdfcraft-cli render <saida.pdf> --page 1 --dpi 96 --out <check.png>` e inspecionar visualmente rotação, corte, fontes e carimbos/anotações.

## Armadilhas Conhecidas
- `pdfcraft-cli mcp` expõe **`217` ferramentas** sem `--compact`; em clientes com janela de contexto apertada, passar `-- --compact` à bridge para ativar `tool_search`/`tool_call`.
- Em `pdfcraft-cli edit`, opções como `--rotate`, `--delete` e `--move` executam **em ordem**, e os números de página referem-se ao estado após a opção anterior.

## Checklist de Gate
- [ ] Operação executada via `pdfcraft-cli` em container isolado (`--network=none --read-only`).
- [ ] `pdfcraft-cli info` e `pdfcraft-cli text` conferidos no PDF resultante (e `audit` se envolver tarjas).
- [ ] Ao menos uma página renderizada em PNG e inspecionada visualmente.
