"""Layer 1 deterministic search (SecondBrain graph + SQLite FTS5/BM25) and Layer 2 DecisionRouter."""

from __future__ import annotations

import json
import os
import re
import sqlite3
import time
import unicodedata
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from typing import Any, Literal

from skill_gateway.config import GatewayPaths
from skill_gateway.indexer import init_db, open_connection

RoutingMode = Literal["off", "shadow", "active"]

_PT_STOPWORDS = frozenset(
    {
        "a",
        "ao",
        "aos",
        "as",
        "com",
        "como",
        "criar",
        "da",
        "das",
        "de",
        "do",
        "dos",
        "e",
        "em",
        "eu",
        "fazer",
        "meu",
        "minha",
        "na",
        "nas",
        "no",
        "nos",
        "o",
        "os",
        "ou",
        "para",
        "por",
        "pra",
        "preciso",
        "pro",
        "que",
        "quero",
        "rodar",
        "sem",
        "seu",
        "sobre",
        "sua",
        "um",
        "uma",
        "umas",
        "uns",
        "usar",
    }
)

_TOKEN_RE = re.compile(r"[a-z0-9]+")


def normalize_text(text: str) -> str:
    """Lowercase and strip diacritics for accent-insensitive PT-BR matching."""
    decomposed = unicodedata.normalize("NFKD", text)
    ascii_only = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return re.sub(r"\s+", " ", ascii_only.lower()).strip()


def tokenize(text: str, drop_stopwords: bool = True) -> list[str]:
    """Extract normalized alphanumeric tokens."""
    norm = normalize_text(text)
    tokens = _TOKEN_RE.findall(norm)
    if drop_stopwords:
        filtered = [t for t in tokens if len(t) >= 2 and t not in _PT_STOPWORDS]
        if filtered:
            return filtered
    return [t for t in tokens if len(t) >= 2]


def estimate_tokens(payload: Any) -> int:
    """Conservative token estimate (~3.2 chars/token for mixed PT-BR + JSON)."""
    serialized = payload if isinstance(payload, str) else json.dumps(payload, ensure_ascii=False)
    return max(1, (len(serialized) + 2) // 3)


@dataclass(frozen=True, slots=True)
class SearchCandidate:
    id: str
    kind: str
    steps_summary: str
    triggers: list[str]
    requires_context: list[str]
    requires_tools: list[str]
    score: float

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True, slots=True)
class RoutingDecision:
    mode: RoutingMode
    selected_skill: str | None
    confidence: float
    reason: str


@dataclass(frozen=True, slots=True)
class SearchResult:
    candidates: list[SearchCandidate]
    selected_skill: str | None
    router_mode: RoutingMode
    confidence: float
    latency_ms: float
    token_estimate: int
    expanded_context: dict[str, list[str]]

    def to_dict(self) -> dict[str, Any]:
        return {
            "candidates": [c.to_dict() for c in self.candidates],
            "selected_skill": self.selected_skill,
            "router_mode": self.router_mode,
            "confidence": self.confidence,
            "latency_ms": self.latency_ms,
            "token_estimate": self.token_estimate,
            "expanded_context": self.expanded_context,
        }


class DecisionRouter:
    """Layer 2 routing interface prepared for Jev calibration."""

    def __init__(self, mode: RoutingMode | None = None) -> None:
        raw_mode = (mode or os.environ.get("JEV_ROUTING_MODE", "off")).strip().lower()
        if raw_mode not in ("off", "shadow", "active"):
            raw_mode = "off"
        self.mode: RoutingMode = raw_mode  # type: ignore[assignment]

    def route(
        self,
        intent: str,
        candidates: list[SearchCandidate],
        context: dict[str, Any] | None = None,
    ) -> RoutingDecision:
        if not candidates:
            return RoutingDecision(
                mode=self.mode,
                selected_skill=None,
                confidence=0.0,
                reason="no_candidates",
            )

        top = candidates[0]
        if len(candidates) == 1:
            confidence = min(1.0, max(0.5, top.score / 15.0))
        else:
            margin = max(0.0, top.score - candidates[1].score)
            confidence = min(1.0, round(0.45 + (margin / max(top.score, 1.0)) * 0.55, 4))

        if self.mode == "off":
            return RoutingDecision(
                mode="off",
                selected_skill=top.id,
                confidence=round(confidence, 4),
                reason="deterministic_top1",
            )
        if self.mode == "shadow":
            # Shadow hook: preserves deterministic ranking while logging Jev readiness.
            return RoutingDecision(
                mode="shadow",
                selected_skill=top.id,
                confidence=round(confidence, 4),
                reason="shadow_deterministic_mirror",
            )
        # Active hook: ready for Jev classifier override when plugged in.
        return RoutingDecision(
            mode="active",
            selected_skill=top.id,
            confidence=round(confidence, 4),
            reason="active_fallback_top1",
        )


def _build_fts_query(tokens: list[str]) -> str:
    """Build a safe FTS5 OR query with prefix expansion for stems >= 4 chars."""
    seen: list[str] = []
    for tok in tokens:
        clean = re.sub(r"[^a-z0-9]", "", tok)
        if not clean:
            continue
        expr = f"{clean}*" if len(clean) >= 4 else clean
        if expr not in seen:
            seen.append(expr)
    return " OR ".join(seen)


def _resolve_node_row(conn: sqlite3.Connection, entity_ref: str) -> sqlite3.Row | None:
    """Resolve a node by exact id, alias (e.g. 'entity:brand/jotabe-voice'), or slug."""
    raw = entity_ref.strip()
    if not raw:
        return None

    row = conn.execute("SELECT * FROM nodes WHERE id = ?", (raw,)).fetchone()
    if row is not None:
        return row

    normalized = raw.removeprefix("entity:").replace("/", ":")
    row = conn.execute("SELECT * FROM nodes WHERE id = ?", (normalized,)).fetchone()
    if row is not None:
        return row

    norm_slug = normalize_text(raw)
    all_nodes = conn.execute("SELECT * FROM nodes").fetchall()
    for candidate in all_nodes:
        cid = str(candidate["id"])
        suffix = cid.split(":", 1)[-1]
        if (
            normalize_text(cid) == norm_slug
            or normalize_text(suffix) == norm_slug
            or normalize_text(str(candidate["title"])) == norm_slug
        ):
            return candidate
    return None


def _expand_graph_context(
    conn: sqlite3.Connection,
    project: str | None,
    tech: str | None,
) -> dict[str, list[str]]:
    """Expand project and tech hints across 1-hop SecondBrain graph neighbors."""
    expanded_nodes: set[str] = set()
    expanded_tags: set[str] = set()
    expanded_projects: set[str] = set()

    seeds: list[str] = []
    if project:
        expanded_projects.add(normalize_text(project))
        seeds.append(project)
        if ":" not in project:
            seeds.append(f"project:{project}")
    if tech:
        expanded_tags.add(normalize_text(tech))
        seeds.append(tech)
        if ":" not in tech:
            seeds.append(f"tech:{tech}")
            seeds.append(f"tool:{tech}")

    visited_ids: set[str] = set()
    for seed in seeds:
        row = _resolve_node_row(conn, seed)
        if row is None or row["id"] in visited_ids:
            continue
        node_id = str(row["id"])
        visited_ids.add(node_id)
        expanded_nodes.add(node_id)
        for tag in json.loads(row["tags_json"]):
            expanded_tags.add(normalize_text(tag))

        neighbors = conn.execute(
            """
            SELECT target_id AS neighbor_id FROM edges WHERE source_id = ?
            UNION
            SELECT source_id AS neighbor_id FROM edges WHERE target_id = ?
            """,
            (node_id, node_id),
        ).fetchall()
        for n in neighbors:
            nid = str(n["neighbor_id"])
            expanded_nodes.add(nid)
            nrow = conn.execute("SELECT * FROM nodes WHERE id = ?", (nid,)).fetchone()
            if nrow is not None:
                for tag in json.loads(nrow["tags_json"]):
                    expanded_tags.add(normalize_text(tag))
                expanded_tags.add(normalize_text(nid.split(":", 1)[-1]))

    return {
        "nodes": sorted(expanded_nodes),
        "tags": sorted(t for t in expanded_tags if t),
        "projects": sorted(p for p in expanded_projects if p),
    }


def _matches_exclusion(excludes_when: list[str], combined_norm: str, intent_tokens: set[str]) -> bool:
    for rule in excludes_when:
        rule_norm = normalize_text(rule)
        if not rule_norm:
            continue
        if rule_norm in combined_norm:
            return True
        rule_tokens = set(tokenize(rule_norm, drop_stopwords=True))
        if len(rule_tokens) >= 2 and rule_tokens.issubset(intent_tokens):
            return True
    return False


def _enforce_token_budget(candidates: list[SearchCandidate], max_tokens: int = 950) -> list[SearchCandidate]:
    kept = list(candidates[:5])
    while kept and estimate_tokens([c.to_dict() for c in kept]) > max_tokens:
        if len(kept) > 1:
            kept.pop()
        else:
            c = kept[0]
            kept[0] = SearchCandidate(
                id=c.id,
                kind=c.kind,
                steps_summary=c.steps_summary[:180],
                triggers=c.triggers[:3],
                requires_context=c.requires_context,
                requires_tools=c.requires_tools,
                score=c.score,
            )
            break
    return kept


class SkillGatewayEngine:
    """In-process query engine backed by SQLite FTS5/BM25 + SecondBrain graph."""

    def __init__(self, paths: GatewayPaths | None = None, router: DecisionRouter | None = None) -> None:
        self.paths = paths or GatewayPaths.from_root()
        self.router = router or DecisionRouter()

    def _connect(self) -> sqlite3.Connection:
        conn = open_connection(self.paths.db_path)
        init_db(conn)
        return conn

    def search(
        self,
        intent: str,
        project: str | None = None,
        domain: str | None = None,
        tech: str | None = None,
        log_query: bool = True,
    ) -> SearchResult:
        t0 = time.perf_counter()
        conn = self._connect()
        try:
            expanded = _expand_graph_context(conn, project=project, tech=tech)
            intent_norm = normalize_text(intent)
            domain_norm = normalize_text(domain or "")
            tech_norm = normalize_text(tech or "")
            project_norm = normalize_text(project or "")
            combined_norm = " ".join(part for part in (intent_norm, domain_norm, tech_norm) if part)

            query_tokens = tokenize(
                " ".join(part for part in (intent, domain or "", tech or "") if part),
                drop_stopwords=True,
            )
            intent_token_set = set(tokenize(combined_norm, drop_stopwords=True))
            fts_query = _build_fts_query(query_tokens)

            bm25_scores: dict[str, float] = {}
            if fts_query:
                fts_rows = conn.execute(
                    """
                    SELECT id, bm25(skills_fts, 3.0, 2.0, 2.0, 1.5, 2.5, 1.0) AS rank
                    FROM skills_fts
                    WHERE skills_fts MATCH ?
                    ORDER BY rank ASC
                    LIMIT 25
                    """,
                    (fts_query,),
                ).fetchall()
                for frow in fts_rows:
                    # FTS5 bm25() returns negative values where more negative is better.
                    bm25_scores[str(frow["id"])] = max(0.0, -float(frow["rank"]))

            skill_rows = conn.execute("SELECT * FROM skills").fetchall()
            scored: list[SearchCandidate] = []

            expanded_tag_tokens: set[str] = set()
            for tag in expanded["tags"]:
                expanded_tag_tokens.update(tokenize(tag, drop_stopwords=False))
            expanded_node_set = set(expanded["nodes"])

            for srow in skill_rows:
                excludes_when: list[str] = json.loads(srow["excludes_when_json"])
                if _matches_exclusion(excludes_when, combined_norm, intent_token_set):
                    continue

                sid = str(srow["id"])
                projects: list[str] = json.loads(srow["projects_json"])
                domains: list[str] = json.loads(srow["domains_json"])
                stack: list[str] = json.loads(srow["stack_json"])
                triggers: list[str] = json.loads(srow["triggers_json"])
                requires_context: list[str] = json.loads(srow["requires_context_json"])
                requires_tools: list[str] = json.loads(srow["requires_tools_json"])
                steps_summary = str(srow["steps_summary"])

                score = bm25_scores.get(sid, 0.0)

                # Deterministic trigger matching
                trigger_boost = 0.0
                for trig in triggers:
                    trig_norm = normalize_text(trig)
                    if trig_norm and trig_norm in intent_norm:
                        trigger_boost += 7.5
                    else:
                        trig_tokens = set(tokenize(trig_norm, drop_stopwords=True))
                        overlap = trig_tokens & intent_token_set
                        if overlap:
                            trigger_boost += 2.2 * len(overlap)
                score += trigger_boost

                # Deterministic project boost (explicit + graph-expanded)
                proj_norms = {normalize_text(p) for p in projects}
                if project_norm and project_norm in proj_norms:
                    score += 6.0
                elif expanded["projects"] and proj_norms.intersection(expanded["projects"]):
                    score += 5.0

                # Deterministic domain boost
                domain_norms = {normalize_text(d) for d in domains}
                domain_tokens = {tok for d in domains for tok in tokenize(d, drop_stopwords=False)}
                if domain_norm and (
                    domain_norm in domain_norms
                    or set(tokenize(domain_norm, drop_stopwords=False)) & domain_tokens
                ):
                    score += 4.5
                if intent_token_set & domain_tokens:
                    score += 1.5 * len(intent_token_set & domain_tokens)

                # Deterministic stack / tool boost (explicit tech + SecondBrain graph expansion)
                stack_and_tools = stack + requires_tools
                stack_tokens = {
                    tok for item in stack_and_tools for tok in tokenize(item, drop_stopwords=False)
                }
                if tech_norm:
                    tech_tokens = set(tokenize(tech_norm, drop_stopwords=False))
                    if tech_norm in {normalize_text(x) for x in stack_and_tools}:
                        score += 5.0
                    elif tech_tokens & stack_tokens:
                        score += 3.5
                if expanded_tag_tokens & stack_tokens:
                    score += min(3.0, 1.0 * len(expanded_tag_tokens & stack_tokens))
                if expanded_node_set.intersection(requires_context):
                    score += 2.0

                # Subtle boost when intent tokens appear in skill id or steps_summary
                id_tokens = set(tokenize(sid.replace("-", " "), drop_stopwords=False))
                summary_tokens = set(tokenize(steps_summary, drop_stopwords=True))
                score += 1.5 * len(intent_token_set & id_tokens)
                score += 0.8 * len(intent_token_set & summary_tokens)

                if score <= 0.0:
                    continue

                scored.append(
                    SearchCandidate(
                        id=sid,
                        kind=str(srow["kind"]),
                        steps_summary=steps_summary,
                        triggers=triggers,
                        requires_context=requires_context,
                        requires_tools=requires_tools,
                        score=round(score, 4),
                    )
                )

            scored.sort(key=lambda item: (-item.score, item.id))
            top5 = _enforce_token_budget(scored, max_tokens=950)
            decision = self.router.route(
                intent=intent,
                candidates=top5,
                context={
                    "project": project,
                    "domain": domain,
                    "tech": tech,
                    "expanded": expanded,
                },
            )

            latency_ms = round((time.perf_counter() - t0) * 1000.0, 3)
            payload_dicts = [c.to_dict() for c in top5]
            token_est = estimate_tokens(payload_dicts)

            if log_query:
                ts = datetime.now(timezone.utc).isoformat()
                with conn:
                    conn.execute(
                        """
                        INSERT INTO query_logs (
                            ts, intent, project, domain, tech, top5_json,
                            selected_skill, latency_ms, router_mode, confidence
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            ts,
                            intent,
                            project,
                            domain,
                            tech,
                            json.dumps(payload_dicts, ensure_ascii=False),
                            decision.selected_skill,
                            latency_ms,
                            decision.mode,
                            decision.confidence,
                        ),
                    )

            return SearchResult(
                candidates=top5,
                selected_skill=decision.selected_skill,
                router_mode=decision.mode,
                confidence=decision.confidence,
                latency_ms=latency_ms,
                token_estimate=token_est,
                expanded_context=expanded,
            )
        finally:
            conn.close()

    def load_skill(self, skill_id: str, include_context: bool = True) -> dict[str, Any]:
        """Load full skill markdown plus resolved SecondBrain requires_context nodes."""
        conn = self._connect()
        try:
            row = conn.execute("SELECT * FROM skills WHERE id = ?", (skill_id,)).fetchone()
            if row is None:
                raise KeyError(f"Skill not found: {skill_id!r}")

            requires_context: list[str] = json.loads(row["requires_context_json"])
            resolved_context: list[dict[str, Any]] = []
            missing_context: list[str] = []

            if include_context:
                for ctx_ref in requires_context:
                    nrow = _resolve_node_row(conn, ctx_ref)
                    if nrow is None:
                        missing_context.append(ctx_ref)
                    else:
                        resolved_context.append(
                            {
                                "id": nrow["id"],
                                "kind": nrow["kind"],
                                "title": nrow["title"],
                                "summary": nrow["summary"],
                                "tags": json.loads(nrow["tags_json"]),
                                "body": nrow["body"],
                            }
                        )

            return {
                "id": row["id"],
                "version": row["version"],
                "kind": row["kind"],
                "projects": json.loads(row["projects_json"]),
                "domains": json.loads(row["domains_json"]),
                "stack": json.loads(row["stack_json"]),
                "triggers": json.loads(row["triggers_json"]),
                "requires_context": requires_context,
                "requires_tools": json.loads(row["requires_tools_json"]),
                "excludes_when": json.loads(row["excludes_when_json"]),
                "steps_summary": row["steps_summary"],
                "body": row["body"],
                "path": row["path"],
                "context": resolved_context,
                "missing_context": missing_context,
            }
        finally:
            conn.close()

    def query_graph(self, entity_id: str, depth: int = 1) -> dict[str, Any]:
        """Return a SecondBrain node and its incoming/outgoing edges up to depth."""
        safe_depth = max(1, min(depth, 3))
        conn = self._connect()
        try:
            root_row = _resolve_node_row(conn, entity_id)
            if root_row is None:
                raise KeyError(f"SecondBrain node not found: {entity_id!r}")

            root_id = str(root_row["id"])
            frontier = {root_id}
            seen_nodes = {root_id}
            outgoing_edges: list[dict[str, str]] = []
            incoming_edges: list[dict[str, str]] = []
            edge_dedup: set[tuple[str, str, str]] = set()
            neighbors: dict[str, dict[str, Any]] = {}

            for _ in range(safe_depth):
                if not frontier:
                    break
                next_frontier: set[str] = set()
                for current_id in sorted(frontier):
                    out_rows = conn.execute(
                        "SELECT source_id, rel, target_id FROM edges WHERE source_id = ?",
                        (current_id,),
                    ).fetchall()
                    for erow in out_rows:
                        key = (str(erow["source_id"]), str(erow["rel"]), str(erow["target_id"]))
                        if key not in edge_dedup:
                            edge_dedup.add(key)
                            outgoing_edges.append(
                                {"source": key[0], "rel": key[1], "target": key[2]}
                            )
                        if key[2] not in seen_nodes:
                            seen_nodes.add(key[2])
                            next_frontier.add(key[2])

                    in_rows = conn.execute(
                        "SELECT source_id, rel, target_id FROM edges WHERE target_id = ?",
                        (current_id,),
                    ).fetchall()
                    for erow in in_rows:
                        key = (str(erow["source_id"]), str(erow["rel"]), str(erow["target_id"]))
                        if key not in edge_dedup:
                            edge_dedup.add(key)
                            incoming_edges.append(
                                {"source": key[0], "rel": key[1], "target": key[2]}
                            )
                        if key[0] not in seen_nodes:
                            seen_nodes.add(key[0])
                            next_frontier.add(key[0])

                for nid in sorted(next_frontier):
                    nrow = conn.execute("SELECT * FROM nodes WHERE id = ?", (nid,)).fetchone()
                    if nrow is not None:
                        neighbors[nid] = {
                            "id": nrow["id"],
                            "kind": nrow["kind"],
                            "title": nrow["title"],
                            "summary": nrow["summary"],
                            "tags": json.loads(nrow["tags_json"]),
                        }
                frontier = next_frontier

            return {
                "node": {
                    "id": root_row["id"],
                    "kind": root_row["kind"],
                    "title": root_row["title"],
                    "summary": root_row["summary"],
                    "tags": json.loads(root_row["tags_json"]),
                    "body": root_row["body"],
                    "path": root_row["path"],
                },
                "outgoing": outgoing_edges,
                "incoming": incoming_edges,
                "neighbors": list(neighbors.values()),
                "depth": safe_depth,
            }
        finally:
            conn.close()

    def recent_logs(self, limit: int = 20) -> list[dict[str, Any]]:
        safe_limit = max(1, min(limit, 200))
        conn = self._connect()
        try:
            rows = conn.execute(
                """
                SELECT id, ts, intent, project, domain, tech, top5_json,
                       selected_skill, latency_ms, router_mode, confidence
                FROM query_logs
                ORDER BY id DESC
                LIMIT ?
                """,
                (safe_limit,),
            ).fetchall()
            return [
                {
                    "id": row["id"],
                    "ts": row["ts"],
                    "intent": row["intent"],
                    "project": row["project"],
                    "domain": row["domain"],
                    "tech": row["tech"],
                    "top5": json.loads(row["top5_json"]),
                    "selected_skill": row["selected_skill"],
                    "latency_ms": row["latency_ms"],
                    "router_mode": row["router_mode"],
                    "confidence": row["confidence"],
                }
                for row in rows
            ]
        finally:
            conn.close()


def search_skills(
    intent: str,
    project: str | None = None,
    domain: str | None = None,
    tech: str | None = None,
    paths: GatewayPaths | None = None,
) -> SearchResult:
    return SkillGatewayEngine(paths=paths).search(
        intent=intent, project=project, domain=domain, tech=tech
    )


def load_skill(
    skill_id: str,
    include_context: bool = True,
    paths: GatewayPaths | None = None,
) -> dict[str, Any]:
    return SkillGatewayEngine(paths=paths).load_skill(
        skill_id=skill_id, include_context=include_context
    )


def query_graph(
    entity_id: str,
    depth: int = 1,
    paths: GatewayPaths | None = None,
) -> dict[str, Any]:
    return SkillGatewayEngine(paths=paths).query_graph(entity_id=entity_id, depth=depth)
