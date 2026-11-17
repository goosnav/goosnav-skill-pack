#!/usr/bin/env python3
"""Install this optional skill without replacing an existing installation."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path


NAME = "goosnav-intake-review"
SOURCE = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--user", action="store_true")
    scope.add_argument("--repo", type=Path)
    args = parser.parse_args()
    base = (args.repo if args.repo is not None else Path.home()).resolve()
    if not base.is_dir() or base == Path(base.anchor):
        parser.error("choose an existing repository directory or a valid user home")
    if base == SOURCE or SOURCE in base.parents:
        parser.error("installation destination must be outside the source skill")
    destination = base / ".agents" / "skills" / NAME
    if destination.exists() or destination.is_symlink():
        parser.error(f"installation already exists; preserve or move it before retrying: {destination}")
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(
            SOURCE,
            destination,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store", "demo-output"),
        )
    except OSError as exc:
        print(f"ERROR: installation failed: {exc}. Inspect {destination} before retrying.", file=sys.stderr)
        return 2
    print(f"Installed {NAME}: {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
