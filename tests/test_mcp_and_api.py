"""Smoke tests for stdio MCP tools and FastAPI HTTP endpoints."""

from __future__ import annotations

import asyncio
import json
from pathlib import Path

from fastapi.testclient import TestClient

from skill_gateway.api import create_app
from skill_gateway.config import GatewayPaths
from skill_gateway.indexer import index_repository
from skill_gateway.mcp_server import create_mcp_server


def _indexed_paths(tmp_path: Path) -> GatewayPaths:
    base = GatewayPaths.from_root()
    paths = GatewayPaths(
        root=base.root,
        skills_dir=base.skills_dir,
        secondbrain_dir=base.secondbrain_dir,
        db_path=tmp_path / "smoke.db",
    )
    index_repository(paths)
    return paths


def test_mcp_three_tools_smoke(tmp_path: Path) -> None:
    paths = _indexed_paths(tmp_path)
    mcp = create_mcp_server(paths=paths)

    async def _run() -> tuple[list[str], dict, dict, dict]:
        tools = await mcp.list_tools()
        tool_names = sorted(t.name for t in tools)

        search_call = await mcp.call_tool(
            "skill_search",
            {"intent": "copy da landing page", "project": "jotabe.ia.br"},
        )
        load_call = await mcp.call_tool(
            "skill_load",
            {"skill_id": "copy-landing-ptbr", "include_context": True},
        )
        graph_call = await mcp.call_tool(
            "kb_graph",
            {"entity_id": "project:gometa", "depth": 1},
        )
        return (
            tool_names,
            search_call.structured_content,
            load_call.structured_content,
            graph_call.structured_content,
        )

    tool_names, search_res, load_res, graph_res = asyncio.run(_run())
    assert tool_names == ["kb_graph", "skill_load", "skill_search"]
    assert search_res["selected_skill"] == "copy-landing-ptbr"
    assert search_res["token_estimate"] < 1000
    assert load_res["id"] == "copy-landing-ptbr"
    assert any(c["id"] == "brand:jotabe-voice" for c in load_res["context"])
    assert graph_res["node"]["id"] == "project:gometa"


def test_fastapi_endpoints_smoke(tmp_path: Path) -> None:
    paths = _indexed_paths(tmp_path)
    app = create_app(paths=paths)
    client = TestClient(app)

    health = client.get("/health")
    assert health.status_code == 200
    assert health.json()["status"] == "ok"

    search = client.get("/search", params={"intent": "deploy producao docker swarm", "project": "gometa"})
    assert search.status_code == 200
    payload = search.json()
    assert payload["selected_skill"] == "release-production-gate"
    assert payload["token_estimate"] < 1000

    skill = client.get("/skills/release-production-gate", params={"include_context": True})
    assert skill.status_code == 200
    assert skill.json()["id"] == "release-production-gate"
    assert len(skill.json()["context"]) >= 1

    missing_skill = client.get("/skills/nao-existe")
    assert missing_skill.status_code == 404

    graph = client.get("/graph/project:gometa", params={"depth": 1})
    assert graph.status_code == 200
    assert graph.json()["node"]["id"] == "project:gometa"

    missing_graph = client.get("/graph/node:inexistente")
    assert missing_graph.status_code == 404

    logs = client.get("/logs/recent", params={"limit": 5})
    assert logs.status_code == 200
    assert len(logs.json()["logs"]) == 1
    assert json.loads(json.dumps(logs.json()))["logs"][0]["selected_skill"] == "release-production-gate"
