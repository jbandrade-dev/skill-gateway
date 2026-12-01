"""Stdio MCP server exposing 3 compact tools for Nova FROTA discovery."""

from __future__ import annotations

from typing import Any

from mcp.server.mcpserver import MCPServer

from skill_gateway.config import GatewayPaths
from skill_gateway.search import SkillGatewayEngine


def create_mcp_server(paths: GatewayPaths | None = None) -> MCPServer:
    """Create the MCPServer instance with the 3 compact discovery tools."""
    mcp = MCPServer("skill-gateway")
    engine = SkillGatewayEngine(paths=paths)

    @mcp.tool()
    def skill_search(
        intent: str,
        project: str | None = None,
        domain: str | None = None,
        tech: str | None = None,
    ) -> dict[str, Any]:
        """Search procedural skills and proprietary context (returns Top-5 compact candidates)."""
        result = engine.search(intent=intent, project=project, domain=domain, tech=tech)
        return {
            "candidates": [c.to_dict() for c in result.candidates],
            "selected_skill": result.selected_skill,
            "latency_ms": result.latency_ms,
            "token_estimate": result.token_estimate,
        }

    @mcp.tool()
    def skill_load(skill_id: str, include_context: bool = True) -> dict[str, Any]:
        """Load full SOP markdown for skill_id and resolve required SecondBrain context nodes."""
        return engine.load_skill(skill_id=skill_id, include_context=include_context)

    @mcp.tool()
    def kb_graph(entity_id: str, depth: int = 1) -> dict[str, Any]:
        """Inspect a SecondBrain node and its incoming/outgoing relationships."""
        return engine.query_graph(entity_id=entity_id, depth=depth)

    return mcp


mcp = create_mcp_server()


def run_stdio() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    run_stdio()
