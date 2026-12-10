"""Read-only manifest inventory for the SecondBrain audit.

Reads ONLY dependency manifests (package.json, pyproject.toml, requirements.txt, go.mod,
Cargo.toml, Dockerfile FROM lines, compose/stack `image:` lines). Never opens .env files,
never copies environment values, never executes project code.

Usage: python -I scripts/inventory_manifests.py <root> <out.json>
The JSON output may contain private project names: keep it out of git (.audit-tmp/).
"""

from __future__ import annotations

import json
import os
import re
import sys
import tomllib
from collections import defaultdict

SKIP_DIRS = {
    "node_modules", ".git", ".venv", "venv", "__pycache__", "dist", "build", ".next", ".astro",
    "vendor", "site-packages", ".turbo", ".cache", "target", "_backup", "_backups", "backups",
    "repositorios-git-stars", "clones", "ComfyUI", "Fooocus", "LoRA_Training", ".audit-tmp",
}
COMPOSE_RE = re.compile(r"^(docker-)?compose.*\.ya?ml$|^stack.*\.ya?ml$|.*-stack\.ya?ml$")
IMAGE_RE = re.compile(r"^\s*image:\s*['\"]?([^\s'\"#]+)")
FROM_RE = re.compile(r"^\s*FROM\s+(?:--platform=\S+\s+)?(\S+)", re.I)
PY_NAME_RE = re.compile(r"[<>=!~\[; @]")
MAX_DEPTH = 4


def norm_project(top: str) -> str:
    name = re.sub(
        r"-(build|audit|verif|retro|issue|fatia|roadmap|rc|demo|critica|copy|worktree|wt)[-\w]*$",
        "",
        top,
    )
    return re.sub(r"-\d+$", "", name)


def image_name(ref: str) -> str:
    ref = ref.split("@")[0]
    last = ref.split("/")[-1]
    return ref.rsplit(":", 1)[0] if ":" in last else ref


def scan(root: str) -> tuple[dict, dict]:
    records: dict = defaultdict(lambda: defaultdict(set))
    files_seen: dict = defaultdict(list)
    for top in sorted(os.listdir(root)):
        top_path = os.path.join(root, top)
        if not os.path.isdir(top_path) or top in SKIP_DIRS or top.startswith("."):
            continue
        proj = norm_project(top)
        for dirpath, dirnames, filenames in os.walk(top_path):
            depth = dirpath[len(top_path):].count(os.sep)
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]
            if depth >= MAX_DEPTH:
                dirnames[:] = []
            for fn in filenames:
                path = os.path.join(dirpath, fn)
                rel = os.path.relpath(path, root)
                try:
                    if fn == "package.json":
                        with open(path, encoding="utf-8") as fh:
                            data = json.load(fh)
                        for key in ("dependencies", "devDependencies"):
                            records[proj]["npm"].update((data.get(key) or {}).keys())
                    elif fn == "pyproject.toml":
                        with open(path, "rb") as fh:
                            data = tomllib.load(fh)
                        deps = list(data.get("project", {}).get("dependencies", []) or [])
                        for grp in (data.get("dependency-groups") or {}).values():
                            deps += [d for d in grp if isinstance(d, str)]
                        records[proj]["py"].update(
                            PY_NAME_RE.split(d.strip())[0].lower() for d in deps if d.strip()
                        )
                    elif fn == "requirements.txt":
                        with open(path, encoding="utf-8", errors="ignore") as fh:
                            for line in fh:
                                line = line.strip()
                                if line and not line.startswith(("#", "-")):
                                    records[proj]["py"].add(PY_NAME_RE.split(line)[0].lower())
                    elif fn == "go.mod":
                        with open(path, encoding="utf-8", errors="ignore") as fh:
                            for line in fh:
                                m = re.match(r"^\s*(?:require\s+)?([a-z0-9.\-]+\.[a-z]+/\S+)\s+v", line)
                                if m:
                                    records[proj]["go"].add(m.group(1))
                                m2 = re.match(r"^go\s+(\S+)", line)
                                if m2:
                                    records[proj]["lang"].add("go " + m2.group(1))
                    elif fn == "Cargo.toml":
                        with open(path, "rb") as fh:
                            data = tomllib.load(fh)
                        records[proj]["rust"].update((data.get("dependencies") or {}).keys())
                    elif fn == "Dockerfile" or fn.startswith("Dockerfile."):
                        with open(path, encoding="utf-8", errors="ignore") as fh:
                            for line in fh:
                                m = FROM_RE.match(line)
                                if m and "$" not in m.group(1):
                                    records[proj]["image"].add(image_name(m.group(1)))
                    elif COMPOSE_RE.match(fn):
                        # Only `image:` lines are extracted; environment values are never kept.
                        with open(path, encoding="utf-8", errors="ignore") as fh:
                            for line in fh:
                                m = IMAGE_RE.match(line)
                                if m and "$" not in m.group(1):
                                    records[proj]["image"].add(image_name(m.group(1)))
                    else:
                        continue
                    files_seen[proj].append(rel)
                except Exception as exc:  # noqa: BLE001 - inventory is best-effort
                    records[proj]["errors"].add(f"{fn}: {type(exc).__name__}")
    out = {p: {c: sorted(v) for c, v in cats.items()} for p, cats in records.items()}
    return out, files_seen


def main() -> None:
    root, out_path = sys.argv[1], sys.argv[2]
    out, files_seen = scan(root)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump({"projects": out, "files": files_seen}, fh, indent=1)
    agg: dict = defaultdict(set)
    for proj, cats in out.items():
        for cat, vals in cats.items():
            if cat != "errors":
                for val in vals:
                    agg[(cat, val)].add(proj)
    print("projects_with_manifests:", len(out))
    for cat in ("image", "go", "py", "npm", "rust", "lang"):
        items = sorted(((k[1], len(v)) for k, v in agg.items() if k[0] == cat), key=lambda x: -x[1])
        print(f"[{cat}] distinct={len(items)} top:", ", ".join(f"{n}({k})" for n, k in items[:40]))


if __name__ == "__main__":
    main()
