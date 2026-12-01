"""Indexer, FTS5, SecondBrain graph traversal, and skill_load tests."""

from __future__ import annotations

import sqlite3
from pathlib import Path

from skill_gateway.config import GatewayPaths
from skill_gateway.indexer import index_repository
from skill_gateway.search import SkillGatewayEngine


def _temp_paths(tmp_path: Path) -> GatewayPaths:
    base = GatewayPaths.from_root()
    return GatewayPaths(
        root=base.root,
        skills_dir=base.skills_dir,
        secondbrain_dir=base.secondbrain_dir,
        db_path=tmp_path / "gateway.db",
    )


def test_indexes_repo_and_preserves_query_logs(tmp_path: Path) -> None:
    paths = _temp_paths(tmp_path)
    stats = index_repository(paths)
    assert stats.skills_count >= 8
    assert stats.nodes_count >= 16
    assert stats.edges_count >= 15

    engine = SkillGatewayEngine(paths=paths)
    engine.search(intent="copy da landing page", project="jotabe.ia.br")
    assert len(engine.recent_logs(limit=10)) == 1

    # Re-indexing must keep historical query_logs intact
    index_repository(paths)
    logs_after = engine.recent_logs(limit=10)
    assert len(logs_after) == 1

    # Verify FTS5 accent-insensitive PT-BR matching directly
    conn = sqlite3.connect(str(paths.db_path))
    rows = conn.execute(
        "SELECT id FROM skills_fts WHERE skills_fts MATCH 'producao'"
    ).fetchall()
    conn.close()
    assert any(r[0] == "release-production-gate" for r in rows)


def test_graph_traversal_and_context_resolution(tmp_path: Path) -> None:
    paths = _temp_paths(tmp_path)
    index_repository(paths)
    engine = SkillGatewayEngine(paths=paths)

    graph = engine.query_graph("project:gometa", depth=1)
    assert graph["node"]["id"] == "project:gometa"
    outgoing_targets = {edge["target"] for edge in graph["outgoing"]}
    assert "tech:go-backend" in outgoing_targets
    assert "tech:infra-swarm-traefik-n8n-hermes" in outgoing_targets

    graph_d2 = engine.query_graph("project:gometa", depth=2)
    assert len(graph_d2["neighbors"]) >= len(graph["neighbors"])

    loaded = engine.load_skill("copy-landing-ptbr", include_context=True)
    ctx_ids = {item["id"] for item in loaded["context"]}
    assert loaded["id"] == "copy-landing-ptbr"
    assert "brand:jotabe-voice" in ctx_ids
    assert "project:jotabe-ia-br" in ctx_ids
    assert loaded["missing_context"] == []
