#!/usr/bin/env python3
"""Validate this starter's metadata and local resource links without dependencies."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "SKILL.md", "LICENSE.txt", "install.sh", "install.ps1", "agents/openai.yaml",
    "scripts/review_intake.py", "scripts/verify_demo.py", "scripts/install_skill.py",
    "assets/demo-input.csv", "assets/demo-register.json", "assets/expected-review.json",
    "assets/example-input.md", "references/input-contract.md", "references/pilot.md",
)


def main() -> int:
    errors = [f"missing {name}" for name in REQUIRED if not (ROOT / name).is_file()]
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"\A---\nname: ([^\n]+)\ndescription: ([^\n]+)\n---\n", skill)
    if not match or match[1] != ROOT.name or not 1 <= len(match[2]) <= 1024:
        errors.append("invalid name/description frontmatter")
    for path in ROOT.rglob("*.md"):
        content = path.read_text(encoding="utf-8")
        if "[TODO" in content:
            errors.append(f"unfinished template in {path.name}")
        for link in re.findall(r"\[[^\]]*\]\(([^)]+)\)", content):
            if "://" in link or link.startswith("#"):
                continue
            target = (path.parent / link.split("#", 1)[0]).resolve()
            if not target.is_file() or ROOT not in target.parents:
                errors.append(f"invalid local link in {path.name}: {link}")
    for name in ("demo-register.json", "expected-review.json"):
        try:
            json.loads((ROOT / "assets" / name).read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            errors.append(f"{name}: {exc}")
    interface = (ROOT / "agents/openai.yaml").read_text(encoding="utf-8")
    if "$goosnav-intake-review" not in interface:
        errors.append("UI default prompt must invoke this skill")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("PASS: intake-review metadata, required resources, and local links")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
