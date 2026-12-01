"""Typer CLI (`skill-gw`) for validation, indexing, search, graph inspection, and servers."""

from __future__ import annotations

import json
from pathlib import Path

import typer
import uvicorn

from skill_gateway.config import GatewayPaths
from skill_gateway.indexer import index_repository, validate_repository
from skill_gateway.mcp_server import run_stdio
from skill_gateway.search import SkillGatewayEngine

app = typer.Typer(name="skill-gw", help="Skill Gateway CLI", no_args_is_help=True)


@app.command()
def validate(
    root: Path | None = typer.Option(None, "--root", help="Repository root path"),
) -> None:
    """Validate all skills and SecondBrain markdown files against schema and anti-fluff rules."""
    paths = GatewayPaths.from_root(root=root)
    try:
        report = validate_repository(paths)
    except ValueError as exc:
        typer.secho(f"Validation failed: {exc}", fg=typer.colors.RED, err=True)
        raise typer.Exit(code=1) from exc

    typer.echo(
        f"Valid: {len(report.skills)} skills, {len(report.nodes)} secondbrain nodes"
    )
    for warning in report.warnings:
        typer.secho(f"Warning: {warning}", fg=typer.colors.YELLOW)


@app.command()
def index(
    root: Path | None = typer.Option(None, "--root", help="Repository root path"),
) -> None:
    """Validate and rebuild SQLite FTS5/BM25 + Graph index at data/gateway.db."""
    paths = GatewayPaths.from_root(root=root)
    try:
        stats = index_repository(paths)
    except ValueError as exc:
        typer.secho(f"Index failed: {exc}", fg=typer.colors.RED, err=True)
        raise typer.Exit(code=1) from exc

    typer.echo(
        f"Indexed {stats.skills_count} skills, {stats.nodes_count} nodes, "
        f"{stats.edges_count} edges -> {stats.db_path}"
    )
    for warning in stats.warnings:
        typer.secho(f"Warning: {warning}", fg=typer.colors.YELLOW)


@app.command()
def search(
    intent: str = typer.Argument(..., help="User task or intent query"),
    project: str | None = typer.Option(None, "--project", "-p"),
    domain: str | None = typer.Option(None, "--domain", "-d"),
    tech: str | None = typer.Option(None, "--tech", "-t"),
    as_json: bool = typer.Option(False, "--json", help="Print JSON output"),
    root: Path | None = typer.Option(None, "--root"),
) -> None:
    """Search Top-5 matching skills using SecondBrain graph + FTS5/BM25."""
    engine = SkillGatewayEngine(paths=GatewayPaths.from_root(root=root))
    result = engine.search(intent=intent, project=project, domain=domain, tech=tech)
    if as_json:
        typer.echo(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
        return

    typer.echo(
        f"Selected: {result.selected_skill} | mode={result.router_mode} | "
        f"latency={result.latency_ms}ms | tokens~{result.token_estimate}"
    )
    for idx, cand in enumerate(result.candidates, start=1):
        typer.echo(f"{idx}. [{cand.score:.2f}] {cand.id} ({cand.kind}) — {cand.steps_summary}")


@app.command()
def graph(
    entity_id: str = typer.Argument(..., help="Node id or slug, e.g. project:gometa"),
    depth: int = typer.Option(1, "--depth", min=1, max=3),
    root: Path | None = typer.Option(None, "--root"),
) -> None:
    """Inspect a SecondBrain node and its graph neighborhood."""
    engine = SkillGatewayEngine(paths=GatewayPaths.from_root(root=root))
    try:
        data = engine.query_graph(entity_id=entity_id, depth=depth)
    except KeyError as exc:
        typer.secho(str(exc), fg=typer.colors.RED, err=True)
        raise typer.Exit(code=1) from exc
    typer.echo(json.dumps(data, ensure_ascii=False, indent=2))


@app.command("serve-mcp")
def serve_mcp() -> None:
    """Start the stdio MCP server."""
    run_stdio()


@app.command("serve-http")
def serve_http(
    host: str = typer.Option("127.0.0.1", "--host"),
    port: int = typer.Option(8765, "--port"),
) -> None:
    """Start the FastAPI HTTP server."""
    uvicorn.run("skill_gateway.api:app", host=host, port=port, reload=False)


if __name__ == "__main__":
    app()
