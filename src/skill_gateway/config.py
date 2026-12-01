"""Path and runtime configuration helpers for Skill Gateway."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


def resolve_repo_root(start: Path | None = None) -> Path:
    """Resolve the skill-gateway repository root cleanly."""
    env_root = os.environ.get("SKILL_GATEWAY_ROOT")
    if env_root:
        return Path(env_root).resolve()

    candidates = [start, Path.cwd(), Path(__file__).resolve().parents[2]]
    for base in candidates:
        if base is None:
            continue
        for current in [base, *base.parents]:
            if (current / "skills").is_dir() and (current / "secondbrain").is_dir():
                return current.resolve()
    return Path.cwd().resolve()


@dataclass(frozen=True, slots=True)
class GatewayPaths:
    """Canonical filesystem paths for skills, secondbrain, and SQLite DB."""

    root: Path
    skills_dir: Path
    secondbrain_dir: Path
    db_path: Path

    @classmethod
    def from_root(
        cls,
        root: Path | None = None,
        db_path: Path | None = None,
    ) -> GatewayPaths:
        resolved_root = (root or resolve_repo_root()).resolve()
        env_db = os.environ.get("SKILL_GATEWAY_DB")
        resolved_db = (
            db_path.resolve()
            if db_path is not None
            else Path(env_db).resolve()
            if env_db
            else (resolved_root / "data" / "gateway.db").resolve()
        )
        return cls(
            root=resolved_root,
            skills_dir=resolved_root / "skills",
            secondbrain_dir=resolved_root / "secondbrain",
            db_path=resolved_db,
        )
