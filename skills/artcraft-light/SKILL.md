---
id: artcraft-light
version: 1.0.0
kind: tool-playbook
projects: [jotabe.ia.br, labmoveis, frota]
domains: [photography, color-grading, raw, retouching]
stack: [artcraft, docker, rust]
triggers: ["lightcraft", "tratar foto", "ajustar exposicao cor", "revelar raw", "exportar lote fotos"]
requires_context: ["tool:artcraft-mcp"]
requires_tools: ["artcraft-docker"]
excludes_when: ["composicao banners camadas texto", "logotipo vetorial", "edicao video"]
steps_summary: "Precedencia LightCraft -> Confinamento OS + --compact -> Importar fotos pontuais -> Ajustes exposicao/cor -> Exportar JPG/PNG -> Inspecao visual -> Gate"
---
# Playbook: Tratamento Fotográfico Não-Destrutivo com `lightcraft-cli` (Docker)

## Regra de Precedência
- **Sempre usar `lightcraft-cli` em container (`artcraft-suite:local`)** para revelação RAW, ajuste não-destrutivo de exposição, curvas, balanço de branco, recorte e exportação em lote (`.jpg`, `.png`, `.tif`, `.webp`), em vez de filtros destrutivos improvisados em Python/ImageMagick.
- **Confinamento obrigatório por container (OS):** `lightcraft-cli` (`0.22.0`) **não possui flags `--automation-read-root` / `--automation-write-root`**. Execute **exclusivamente** via container isolado (`--network=none --read-only --cap-drop=ALL --tmpfs /tmp -v <pasta>:/workspace`): `python D:\jotabdev\artcraft-docker\scripts\mcp-docker-bridge.py lightcraft --workspace <pasta>`.
- **Flags MCP verificadas (`0.22.0`):** `lightcraft-cli mcp --compact` (`17` ferramentas compactas em vez de `406`).

## Procedimento
1. **Isolar fotos alvo em `/workspace`**: Montar apenas a pasta do trabalho em `/workspace`; **não** passar pasta posicional em `mcp --compact` para evitar indexação/importação automática de toda a árvore no arranque.
2. **Importar somente os arquivos necessários**: Usar importação explícita (`--import` em `run` ou ferramenta MCP) ou `lightcraft-cli render <in> -o <out>` para revelação pontual com `--set CONTROL=VALUE`.
3. **Aplicar revelação não-destrutiva**: Ajustar exposição (`light.exposure`), contraste, realces/sombras, temperatura/matiz e recorte de forma incremental.
4. **Exportar dentro de `/workspace`**: Gravar `.jpg`/`.png`/`.tif` no `/workspace` com resolução (`longEdge`) e perfil de saída adequados.
5. **Inspecionar visualmente o resultado**: Abrir a imagem exportada para verificar ausência de estouro em altas luzes, ruído excessivo em sombras, fidelidade de pele/produto e nitidez.

## Armadilhas Conhecidas
- **Sempre usar `--compact` no MCP:** sem `--compact`, o `lightcraft-cli` publica **406 ferramentas**, inflamando o contexto do cliente MCP; com `--compact`, publica **17** (todas as demais continuam acessíveis via `command_run`).
- Em container sem GPU, `lightcraft-cli` emite `WARN lightcraft_gpu: rendering on the CPU: no GPU adapter...` e faz fallback automático e funcional para CPU — comportamento esperado, não erro.
- Nunca passar diretório posicional na inicialização MCP se a pasta tiver milhares de arquivos.

## Checklist de Gate
- [ ] Execução isolada em `artcraft-suite:local` (`--network=none --read-only --cap-drop=ALL`) com `mcp --compact`.
- [ ] Fotos tratadas exportadas dentro de `/workspace` sem escrita externa.
- [ ] Resultado inspecionado visualmente (exposição equilibrada, sem clipping ou artefatos).
