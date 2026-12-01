"""Repository validator and SQLite FTS5/BM25 + Graph indexer."""

from __future__ import annotations

import json
import sqlite3
from dataclasses import dataclass
from pathlib import Path

from skill_gateway.config import GatewayPaths
from skill_gateway.schema import (
    ParsedNode,
    ParsedSkill,
    validate_node_document,
    validate_skill_document,
)

DDL_STATEMENTS = """
PRAGMA journal_mode = WAL;
PRAGMA synchronous = NORMAL;

CREATE TABLE IF NOT EXISTS skills (
    id TEXT PRIMARY KEY,
    version TEXT NOT NULL,
    kind TEXT NOT NULL,
    projects_json TEXT NOT NULL,
    domains_json TEXT NOT NULL,
    stack_json TEXT NOT NULL,
    triggers_json TEXT NOT NULL,
    requires_context_json TEXT NOT NULL,
    requires_tools_json TEXT NOT NULL,
    excludes_when_json TEXT NOT NULL,
    steps_summary TEXT NOT NULL,
    body TEXT NOT NULL,
    path TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS nodes (
    id TEXT PRIMARY KEY,
    kind TEXT NOT NULL,
    title TEXT NOT NULL,
    summary TEXT NOT NULL,
    tags_json TEXT NOT NULL,
    body TEXT NOT NULL,
    path TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS edges (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_id TEXT NOT NULL,
    rel TEXT NOT NULL,
    target_id TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_edges_source ON edges(source_id);
CREATE INDEX IF NOT EXISTS idx_edges_target ON edges(target_id);

CREATE VIRTUAL TABLE IF NOT EXISTS skills_fts USING fts5(
    id UNINDEXED,
    triggers,
    domains,
    projects,
    stack,
    steps_summary,
    body,
    tokenize='unicode61 remove_diacritics 2'
);

CREATE TABLE IF NOT EXISTS query_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts TEXT NOT NULL,
    intent TEXT NOT NULL,
    project TEXT,
    domain TEXT,
    tech TEXT,
    top5_json TEXT NOT NULL,
    selected_skill TEXT,
    latency_ms REAL NOT NULL,
    router_mode TEXT NOT NULL,
    confidence REAL NOT NULL
);
"""


@dataclass(frozen=True, slots=True)
class ValidationReport:
    skills: list[ParsedSkill]
    nodes: list[ParsedNode]
    warnings: list[str]


@dataclass(frozen=True, slots=True)
class IndexStats:
    skills_count: int
    nodes_count: int
    edges_count: int
    db_path: Path
    warnings: list[str]


def discover_skill_files(skills_dir: Path) -> list[Path]:
    if not skills_dir.is_dir():
        return []
    return sorted(skills_dir.rglob("SKILL.md"))


def discover_node_files(secondbrain_dir: Path) -> list[Path]:
    if not secondbrain_dir.is_dir():
        return []
    return sorted(
        path
        for path in secondbrain_dir.rglob("*.md")
        if path.name.lower() != "readme.md"
    )


def validate_repository(paths: GatewayPaths) -> ValidationReport:
    """Discover and validate all SKILL.md and secondbrain markdown files."""
    skills: list[ParsedSkill] = []
    nodes: list[ParsedNode] = []
    warnings: list[str] = []
    seen_skill_ids: set[str] = set()
    seen_node_ids: set[str] = set()

    for skill_path in discover_skill_files(paths.skills_dir):
        text = skill_path.read_text(encoding="utf-8")
        try:
            parsed = validate_skill_document(text, path=skill_path)
        except Exception as exc:
            raise ValueError(f"Invalid skill at {skill_path}: {exc}") from exc
        if parsed.meta.id in seen_skill_ids:
            raise ValueError(f"Duplicate skill id {parsed.meta.id!r} at {skill_path}")
        seen_skill_ids.add(parsed.meta.id)
        skills.append(parsed)

    for node_path in discover_node_files(paths.secondbrain_dir):
        text = node_path.read_text(encoding="utf-8")
        try:
            parsed = validate_node_document(text, path=node_path)
        except Exception as exc:
            raise ValueError(f"Invalid secondbrain node at {node_path}: {exc}") from exc
        if parsed.meta.id in seen_node_ids:
            raise ValueError(f"Duplicate node id {parsed.meta.id!r} at {node_path}")
        seen_node_ids.add(parsed.meta.id)
        nodes.append(parsed)

    for skill in skills:
        for ctx_id in skill.meta.requires_context:
            if ctx_id not in seen_node_ids:
                warnings.append(
                    f"Skill {skill.meta.id!r} requires missing context node {ctx_id!r}"
                )

    for node in nodes:
        for edge in node.meta.edges:
            if edge.target not in seen_node_ids:
                warnings.append(
                    f"Node {node.meta.id!r} edge ({edge.rel} -> {edge.target!r}) points to unindexed node"
                )

    return ValidationReport(skills=skills, nodes=nodes, warnings=warnings)


def init_db(conn: sqlite3.Connection) -> None:
    """Ensure all gateway tables and FTS5 index exist."""
    conn.executescript(DDL_STATEMENTS)


def open_connection(db_path: Path) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    return conn


def _rel_path(path: Path | None, root: Path) -> str:
    if path is None:
        return ""
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def index_repository(paths: GatewayPaths) -> IndexStats:
    """Validate and rebuild skills, nodes, edges, and FTS5 index while preserving query_logs."""
    report = validate_repository(paths)
    conn = open_connection(paths.db_path)
    edges_count = 0
    try:
        init_db(conn)
        with conn:
            conn.execute("DELETE FROM skills")
            conn.execute("DELETE FROM skills_fts")
            conn.execute("DELETE FROM edges")
            conn.execute("DELETE FROM nodes")

            for skill in report.skills:
                meta = skill.meta
                rel = _rel_path(skill.path, paths.root)
                conn.execute(
                    """
                    INSERT INTO skills (
                        id, version, kind, projects_json, domains_json, stack_json,
                        triggers_json, requires_context_json, requires_tools_json,
                        excludes_when_json, steps_summary, body, path
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        meta.id,
                        meta.version,
                        meta.kind,
                        json.dumps(meta.projects, ensure_ascii=False),
                        json.dumps(meta.domains, ensure_ascii=False),
                        json.dumps(meta.stack, ensure_ascii=False),
                        json.dumps(meta.triggers, ensure_ascii=False),
                        json.dumps(meta.requires_context, ensure_ascii=False),
                        json.dumps(meta.requires_tools, ensure_ascii=False),
                        json.dumps(meta.excludes_when, ensure_ascii=False),
                        meta.steps_summary,
                        skill.body,
                        rel,
                    ),
                )
                conn.execute(
                    """
                    INSERT INTO skills_fts (
                        id, triggers, domains, projects, stack, steps_summary, body
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        meta.id,
                        " | ".join(meta.triggers),
                        " ".join(meta.domains),
                        " ".join(meta.projects),
                        " ".join(meta.stack),
                        meta.steps_summary,
                        skill.body,
                    ),
                )

            for node in report.nodes:
                meta = node.meta
                rel = _rel_path(node.path, paths.root)
                conn.execute(
                    """
                    INSERT INTO nodes (id, kind, title, summary, tags_json, body, path)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        meta.id,
                        meta.kind,
                        meta.title,
                        meta.summary,
                        json.dumps(meta.tags, ensure_ascii=False),
                        node.body,
                        rel,
                    ),
                )
                for edge in meta.edges:
                    conn.execute(
                        "INSERT INTO edges (source_id, rel, target_id) VALUES (?, ?, ?)",
                        (meta.id, edge.rel, edge.target),
                    )
                    edges_count += 1
    finally:
        conn.close()

    return IndexStats(
        skills_count=len(report.skills),
        nodes_count=len(report.nodes),
        edges_count=edges_count,
        db_path=paths.db_path,
        warnings=report.warnings,
    )
