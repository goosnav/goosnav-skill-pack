"""Check the routing table against the skills actually shipped in a pack."""
from __future__ import annotations

from pathlib import Path
import re

NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
ROW = re.compile(r"^\| `([^`]+)` \| `([^`]+)` \|")


def validate_catalog(markdown: str, pack_root: Path | None = None) -> list[str]:
    errors: list[str] = []
    entries: dict[str, str] = {}
    paths: set[str] = set()
    for line in markdown.splitlines():
        if not line.startswith("| `"):
            continue
        match = ROW.match(line)
        if not match:
            errors.append(f"catalog: malformed skill row: {line}")
            continue
        name, path = match.groups()
        if not NAME.fullmatch(name) or len(name) > 64:
            errors.append(f"catalog: invalid skill name: {name}")
        if name in entries:
            errors.append(f"catalog: duplicate skill: {name}")
        if path in paths:
            errors.append(f"catalog: duplicate path: {path}")
        # Exact supported layouts also reject absolute paths and traversal.
        if path not in (f"{name}/SKILL.md", f"extra-skills/{name}/SKILL.md"):
            errors.append(f"catalog: invalid repository path for {name}: {path}")
        entries[name] = path
        paths.add(path)

    if not entries:
        errors.append("catalog: no skill rows found")
    if pack_root is None:
        return errors

    pack_root = pack_root.resolve()
    actual: dict[str, str] = {}
    for file in sorted((*pack_root.glob("*/SKILL.md"), *pack_root.glob("extra-skills/*/SKILL.md"))):
        path = file.relative_to(pack_root).as_posix()
        if not file.resolve().is_relative_to(pack_root):
            errors.append(f"catalog: skill source escapes pack: {path}")
            continue
        try:
            body = file.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"catalog: cannot read {path}: {exc}")
            continue
        header = re.match(r"\A---\n(.*?)\n---\n", body, re.S)
        names = re.findall(r"^name:\s*([^\n]+)$", header.group(1), re.M) if header else []
        name = names[0].strip().strip("\"'") if len(names) == 1 else ""
        if not NAME.fullmatch(name) or name != file.parent.name:
            errors.append(f"catalog: invalid or mismatched source name: {path}")
            continue
        if name in actual:
            errors.append(f"catalog: duplicate source name: {name}")
        actual[name] = path

    for name in sorted(actual.keys() - entries.keys()):
        errors.append(f"catalog: missing skill: {name} ({actual[name]})")
    for name in sorted(entries.keys() - actual.keys()):
        errors.append(f"catalog: stale skill: {name}")
    for name in sorted(actual.keys() & entries.keys()):
        if entries[name] != actual[name]:
            errors.append(f"catalog: wrong path for {name}: expected {actual[name]}, got {entries[name]}")
    return errors
