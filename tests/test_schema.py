"""Schema validation and anti-fluff procedural gate tests."""

from __future__ import annotations

import pytest
from pydantic import ValidationError

from skill_gateway.config import GatewayPaths
from skill_gateway.indexer import validate_repository
from skill_gateway.schema import validate_node_document, validate_skill_document


def test_accepts_valid_procedural_skill() -> None:
    doc = """---
id: deploy-check
version: 1.0.0
kind: procedural-sop
projects: [gometa]
domains: [devops]
stack: [docker]
triggers: ["deploy check", "validar deploy"]
requires_context: ["project:gometa"]
requires_tools: []
excludes_when: ["rascunho"]
steps_summary: "Build -> Test -> Healthcheck"
---
# SOP: Deploy Check

## Procedimento
1. Rodar suite de testes antes do build da imagem.
2. Verificar endpoint /health apos subir container no Swarm.
"""
    parsed = validate_skill_document(doc)
    assert parsed.meta.id == "deploy-check"
    assert len(parsed.meta.triggers) == 2


def test_rejects_generic_fluff_skill_without_procedure() -> None:
    fluff_doc = """---
id: marketing-guru
version: 1.0.0
kind: procedural-sop
projects: []
domains: [marketing]
stack: []
triggers: ["escrever texto", "marketing criativo"]
requires_context: []
requires_tools: []
excludes_when: []
steps_summary: "Escrever um texto incrivel"
---
Voce e um especialista em marketing digital altamente criativo e persuasivo.
Sempre escreva textos envolventes, inspiradores e profissionais para encantar clientes.
"""
    with pytest.raises(ValueError, match="Anti-fluff rejection"):
        validate_skill_document(fluff_doc)


def test_rejects_skill_with_fewer_than_two_triggers() -> None:
    doc = """---
id: one-trigger
version: 1.0.0
kind: procedural-sop
projects: []
domains: [dev]
stack: []
triggers: ["apenas um"]
requires_context: []
requires_tools: []
excludes_when: []
steps_summary: "Passo 1 -> Passo 2"
---
1. Executar verificacao inicial de ambiente.
2. Confirmar saida sem erros no terminal.
"""
    with pytest.raises(ValidationError):
        validate_skill_document(doc)


def test_rejects_empty_steps_summary() -> None:
    doc = """---
id: empty-summary
version: 1.0.0
kind: procedural-sop
projects: []
domains: [dev]
stack: []
triggers: ["trigger a", "trigger b"]
requires_context: []
requires_tools: []
excludes_when: []
steps_summary: "   "
---
1. Executar verificacao inicial de ambiente.
2. Confirmar saida sem erros no terminal.
"""
    with pytest.raises(ValidationError):
        validate_skill_document(doc)


def test_validates_secondbrain_node() -> None:
    node_doc = """---
id: tech:go-chi
kind: tech
title: Go Chi Router
summary: Roteador HTTP idiomatico em Go usado no GoMeta.
tags: [go, chi, http]
edges:
  - rel: used_by
    target: project:gometa
---
# Go Chi

Configurar timeouts explicitos em cada grupo de rotas.
"""
    parsed = validate_node_document(node_doc)
    assert parsed.meta.id == "tech:go-chi"
    assert parsed.meta.edges[0].target == "project:gometa"


def test_repository_seed_passes_validation_without_warnings() -> None:
    paths = GatewayPaths.from_root()
    report = validate_repository(paths)
    assert len(report.skills) >= 8
    assert len(report.nodes) >= 16
    assert report.warnings == []
