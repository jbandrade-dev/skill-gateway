---
id: artcraft-word
version: 1.0.0
kind: tool-playbook
projects: [jotabe.ia.br, crm, gometa, labmoveis, frota]
domains: [document, docx, proposal, report, contract]
stack: [artcraft, docker, rust]
triggers: ["wordcraft", "documento docx", "proposta comercial word", "relatorio formal docx", "converter markdown docx"]
requires_context: ["tool:artcraft-mcp"]
requires_tools: ["artcraft-docker"]
excludes_when: ["apresentacao slides", "diagramacao revista", "manipulacao pdf pronto", "codigo fonte"]
steps_summary: "Precedencia WordCraft -> Estrutura/Regiao A4 -> Secoes/Estilos/Tabelas -> Salvar DOCX/PDF --strict -> Render PNG -> Gate"
---
# Playbook: Documentos de Texto e Propostas com `wordcraft-cli` (Docker)

## Regra de Precedência
- **Sempre usar `wordcraft-cli` em container (`artcraft-suite:local`)** para propostas comerciais, contratos, relatórios estruturados, cartas e conversões envolvendo `.docx`, `.odt`, `.rtf`, `.pdf`, `.md` e `.html`, em vez de montar XML OOXML na mão ou gerar `.docx` frágil por script improvisado.
- **Execução isolada:** usar `python D:\jotabdev\artcraft-docker\scripts\mcp-docker-bridge.py wordcraft --workspace <pasta>` ou `D:\jotabdev\artcraft-docker\scripts\run-artcraft.ps1 wordcraft -Workspace <pasta> ...`.
- **Flags MCP verificadas (`0.19.1`):** `wordcraft-cli mcp --automation-read-root /workspace --automation-write-root /workspace` (`18` ferramentas).

## Procedimento
1. **Definir estrutura, estilos e padrão de página**: Planejar cabeçalho/rodapé, hierarquia de títulos (`Heading 1/2/3`), tabelas, margens e tamanho de papel (A4 para Brasil: usar `WORDCRAFT_REGION=pt-BR` ou configurar tamanho explícito).
2. **Montar ou converter documento via `wordcraft-cli`**: Iniciar documento (`new_document`) ou importar Markdown/HTML/DOCX existente, aplicando estilos consistentes, listas, tabelas (`insert_table`) e campos atualizáveis.
3. **Salvar `.docx` editável e exportar `.pdf` com `--strict`**: Ao gerar PDF ou PNG, usar `--strict` (`wordcraft-cli convert ... --strict` / `render --strict`) para detectar imediatamente qualquer glifo não desenhado ou imagem ausente/corrompida (exit code `3`).
4. **Inspecionar texto e renderização de páginas**: Rodar `wordcraft-cli info <arquivo>` e `wordcraft-cli render <arquivo> <pagina.png> --page 1 --scale 2` para conferir paginação, quebras de tabela e aparência tipográfica.
5. **Refinar quebras de página e entregáveis**: Corrigir títulos órfãos, largura de colunas ou margens antes de finalizar o `.docx` e o `.pdf`.

## Armadilhas Conhecidas
- Sem `LC_ALL`/`WORDCRAFT_REGION`, documentos novos/MD/HTML seguem o locale padrão do container (em `debian:bookworm-slim` mínimo pode cair em Letter/A4 conforme ambiente); definir formato de página explicitamente ou validar via `wordcraft-cli info`.
- Em `convert --strict` / `render --strict`, erro de fonte/imagem aborta escrita com exit `3` e JSON no stderr.

## Checklist de Gate
- [ ] Documento criado/convertido via `wordcraft-cli` em container isolado (`--network=none --read-only`).
- [ ] Exportação PDF validada sem falhas de glifos/imagens (`--strict` quando aplicável).
- [ ] Páginas principais renderizadas em PNG e inspecionadas visualmente antes da entrega.
