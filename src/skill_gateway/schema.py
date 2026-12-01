"""Canonical Pydantic schemas and anti-fluff procedural validator."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Literal

import yaml
from pydantic import BaseModel, Field, field_validator

SkillKind = Literal["procedural-sop", "proprietary-context", "tool-playbook"]
NodeKind = Literal["project", "tech", "tool", "brand", "decision"]

_FRONTMATTER_RE = re.compile(r"\A---\s*\r?\n(.*?)\r?\n---\s*(?:\r?\n(.*))?\Z", re.DOTALL)
_SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
_NODE_ID_RE = re.compile(r"^[a-z]+:[a-z0-9]+(?:[-_.][a-z0-9]+)*$")

_NUMBERED_STEP_RE = re.compile(r"^\s*\d+[\.\)]\s+\S+", re.MULTILINE)
_CHECKLIST_ITEM_RE = re.compile(r"^\s*[-*]\s+\[[ xX]\]\s+\S+", re.MULTILINE)
_BULLET_ITEM_RE = re.compile(r"^\s*[-*]\s+\S+", re.MULTILINE)
_PROCEDURAL_HEADING_RE = re.compile(
    r"^\s{0,3}#{1,4}\s+.*?(?:"
    r"steps?|passos?|procedimento|procedure|checklist|regras?|rules?|gates?|"
    r"workflow|fluxo|execu[cç][aã]o|execution|playbook|protocolo|pipeline|"
    r"valida[cç][aã]o|verifica[cç][aã]o|invariantes?"
    r")\b",
    re.IGNORECASE | re.MULTILINE,
)


def _clean_str_list(values: list[str]) -> list[str]:
    cleaned: list[str] = []
    for item in values:
        text = str(item).strip()
        if text:
            cleaned.append(text)
    return cleaned


class SkillMeta(BaseModel):
    """Canonical frontmatter schema for a Skill Gateway skill."""

    id: str
    version: str
    kind: SkillKind
    projects: list[str] = Field(default_factory=list)
    domains: list[str] = Field(default_factory=list)
    stack: list[str] = Field(default_factory=list)
    triggers: list[str] = Field(min_length=2)
    requires_context: list[str] = Field(default_factory=list)
    requires_tools: list[str] = Field(default_factory=list)
    excludes_when: list[str] = Field(default_factory=list)
    steps_summary: str

    @field_validator("id")
    @classmethod
    def validate_id(cls, value: str) -> str:
        text = value.strip()
        if not text or not _SLUG_RE.match(text):
            raise ValueError(f"Skill id must be a kebab-case slug, got {value!r}")
        return text

    @field_validator("version", "steps_summary")
    @classmethod
    def validate_non_empty(cls, value: str) -> str:
        text = value.strip()
        if not text:
            raise ValueError("Field must be a non-empty string")
        return text

    @field_validator(
        "projects",
        "domains",
        "stack",
        "requires_context",
        "requires_tools",
        "excludes_when",
    )
    @classmethod
    def normalize_string_lists(cls, value: list[str]) -> list[str]:
        return _clean_str_list(value)

    @field_validator("triggers")
    @classmethod
    def validate_triggers(cls, value: list[str]) -> list[str]:
        cleaned = _clean_str_list(value)
        if len(cleaned) < 2:
            raise ValueError("Skill must define at least 2 non-empty triggers")
        return cleaned


class EdgeSpec(BaseModel):
    """Directed relationship edge from a SecondBrain node."""

    rel: str
    target: str

    @field_validator("rel", "target")
    @classmethod
    def validate_non_empty(cls, value: str) -> str:
        text = value.strip()
        if not text:
            raise ValueError("Edge rel and target must be non-empty")
        return text


class SecondBrainNode(BaseModel):
    """Canonical frontmatter schema for a SecondBrain knowledge graph node."""

    id: str
    kind: NodeKind
    title: str
    summary: str
    tags: list[str] = Field(default_factory=list)
    edges: list[EdgeSpec] = Field(default_factory=list)

    @field_validator("id")
    @classmethod
    def validate_node_id(cls, value: str) -> str:
        text = value.strip()
        if not _NODE_ID_RE.match(text):
            raise ValueError(
                f"SecondBrainNode id must follow '<kind>:<slug>' format, got {value!r}"
            )
        return text

    @field_validator("title", "summary")
    @classmethod
    def validate_non_empty(cls, value: str) -> str:
        text = value.strip()
        if not text:
            raise ValueError("Field must be non-empty")
        return text

    @field_validator("tags")
    @classmethod
    def normalize_tags(cls, value: list[str]) -> list[str]:
        return _clean_str_list(value)


@dataclass(frozen=True, slots=True)
class ParsedSkill:
    meta: SkillMeta
    body: str
    path: Path | None = None


@dataclass(frozen=True, slots=True)
class ParsedNode:
    meta: SecondBrainNode
    body: str
    path: Path | None = None


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    """Split YAML frontmatter and Markdown body from a document."""
    match = _FRONTMATTER_RE.match(text.lstrip("\ufeff"))
    if not match:
        raise ValueError("Missing or malformed YAML frontmatter delimited by '---'")
    raw_yaml, body = match.group(1), match.group(2) or ""
    data = yaml.safe_load(raw_yaml)
    if not isinstance(data, dict):
        raise ValueError("YAML frontmatter must parse to a mapping/object")
    return data, body.strip()


def validate_procedural_body(body: str, kind: SkillKind = "procedural-sop") -> None:
    """Anti-fluff gate: reject skills lacking structured procedures, checklists, or rules."""
    stripped = body.strip()
    if len(stripped) < 60:
        raise ValueError(
            "Anti-fluff rejection: skill body is too short and lacks structured procedure"
        )

    numbered_steps = _NUMBERED_STEP_RE.findall(stripped)
    checklist_items = _CHECKLIST_ITEM_RE.findall(stripped)
    bullet_items = _BULLET_ITEM_RE.findall(stripped)
    procedural_headings = _PROCEDURAL_HEADING_RE.findall(stripped)

    has_numbered_sop = len(numbered_steps) >= 2
    has_checklist_gate = len(checklist_items) >= 2
    has_structured_rules = len(procedural_headings) >= 1 and len(bullet_items) >= 2

    if not (has_numbered_sop or has_checklist_gate or has_structured_rules):
        raise ValueError(
            f"Anti-fluff rejection ({kind}): body must contain actionable numbered steps "
            "(>=2), checklist items (>=2), or a procedural/rules section with structured items"
        )


def validate_skill_document(text: str, path: Path | None = None) -> ParsedSkill:
    """Parse and validate a SKILL.md document including anti-fluff enforcement."""
    frontmatter, body = parse_frontmatter(text)
    meta = SkillMeta.model_validate(frontmatter)
    validate_procedural_body(body, kind=meta.kind)
    return ParsedSkill(meta=meta, body=body, path=path)


def validate_node_document(text: str, path: Path | None = None) -> ParsedNode:
    """Parse and validate a SecondBrain markdown node document."""
    frontmatter, body = parse_frontmatter(text)
    meta = SecondBrainNode.model_validate(frontmatter)
    return ParsedNode(meta=meta, body=body, path=path)
