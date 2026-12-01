"""FastAPI HTTP gateway for Skill Gateway."""

from __future__ import annotations

from typing import Any

from fastapi import FastAPI, HTTPException, Query

from skill_gateway.config import GatewayPaths
from skill_gateway.search import SkillGatewayEngine


def create_app(paths: GatewayPaths | None = None) -> FastAPI:
    app = FastAPI(title="Skill Gateway", version="0.1.0")
    engine = SkillGatewayEngine(paths=paths)

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok", "router_mode": engine.router.mode}

    @app.get("/search")
    def search(
        intent: str = Query(..., min_length=1),
        project: str | None = Query(default=None),
        domain: str | None = Query(default=None),
        tech: str | None = Query(default=None),
    ) -> dict[str, Any]:
        result = engine.search(intent=intent, project=project, domain=domain, tech=tech)
        return result.to_dict()

    @app.get("/skills/{skill_id}")
    def get_skill(
        skill_id: str,
        include_context: bool = Query(default=True),
    ) -> dict[str, Any]:
        try:
            return engine.load_skill(skill_id=skill_id, include_context=include_context)
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc

    @app.get("/graph/{entity_id}")
    def get_graph(
        entity_id: str,
        depth: int = Query(default=1, ge=1, le=3),
    ) -> dict[str, Any]:
        try:
            return engine.query_graph(entity_id=entity_id, depth=depth)
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc

    @app.get("/logs/recent")
    def logs_recent(limit: int = Query(default=20, ge=1, le=200)) -> dict[str, Any]:
        return {"logs": engine.recent_logs(limit=limit)}

    return app


app = create_app()
