---
id: tool:artcraft-mcp
kind: tool
title: Suíte ArtCraft MCP (11 CLIs Rust headless em container confinado)
summary: Suíte ArtCraft de 11 apps criativos em Rust (vetor, foto, interface, apresentação, texto, PDF, diagramação, motion, vídeo, revelação de foto e CAD) expostos como MCP, rodando headless em container sem rede, somente leitura e com /workspace como única pasta gravável.
tags: [camada-stack, interno, artcraft, mcp, rust, vectorcraft, photocraft, figcraft, deckcraft, wordcraft, pdfcraft, designcraft, effectcraft, filmcraft, lightcraft, cadcraft, docker, sandbox, svg, design]
edges: []
---
# Suíte ArtCraft MCP

## Status (auditoria 2026-12-10)

- **Interno (uso local):** imagem `artcraft-suite:local` sobre `debian:bookworm-slim`, chamada via `docker-compose.yml`, `scripts/run-artcraft.ps1` ou `scripts/mcp-docker-bridge.py`; também configurada como servidores MCP no Claude Code desta máquina.
- **Não está em produção** em servidor (nenhuma stack ArtCraft nas VPS documentadas).

## Versões das CLIs (README do artcraft-docker)

VectorCraft 0.25.1, PhotoCraft 0.23.1, FigCraft 0.19.0, DeckCraft 0.20.0, WordCraft 0.19.1, PdfCraft 0.23.1, DesignCraft 0.22.0, EffectCraft 0.26.0, FilmCraft 0.21.0, LightCraft 0.22.0, CADCraft 0.21.0.

## Confinamento documentado no README do artcraft-docker

- Execução confinada: usuário não-root, `--network=none`, `--read-only`, `--cap-drop=ALL`, `no-new-privileges`, só `/workspace` montado.
- FilmCraft e LightCraft não têm `--automation-read-root/--automation-write-root`: o confinamento é do container.
- Validar viewBox, contraste e camadas antes de integrar um vetor a um projeto web.

## Correção desta auditoria

- O nó antigo descrevia a suíte só como ferramenta vetorial (SVG/logos). Ela cobre 11 apps; as 11 skills `artcraft-*` dependem deste nó.

## Evidências

- `D:\jotabdev\artcraft-docker\README.md:3-30`.
- Inventário 2026-12-10: imagens `artcraft-suite` e `debian` em `artcraft-docker`.

## Incertezas

- Versões upstream mais recentes das CLIs **não verificadas** (pesquisa pública bloqueada).
