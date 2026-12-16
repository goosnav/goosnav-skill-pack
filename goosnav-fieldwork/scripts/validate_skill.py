#!/usr/bin/env python3
"""Check the standalone Fieldwork starter and, optionally, its original skill ZIP."""

import argparse
from pathlib import Path
import re
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"


def check_file(path):
    if not path.is_file() or not path.stat().st_size:
        raise SystemExit(f"Missing or empty: {path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="Upstream public/goosnav-fieldwork.zip")
    args = parser.parse_args()
    for name in ("SKILL.md", "agents/openai.yaml", "install.sh", "install.command", "install.ps1",
                 "assets/index.html", "assets/fonts/LICENSE.txt", "assets/README.md"):
        check_file(ROOT / name)

    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    agent = (ROOT / "agents/openai.yaml").read_text(encoding="utf-8")
    if ROOT.name != "goosnav-fieldwork" or not skill.startswith(f"---\nname: {ROOT.name}\n"):
        raise SystemExit("Skill identity does not match the Fieldwork folder")
    if f"${ROOT.name}" not in agent:
        raise SystemExit("Missing Fieldwork invocation in the agent prompt")

    html = (ASSETS / "index.html").read_text(encoding="utf-8")
    references = set(re.findall(r'(?:href|src)="([^"]+)"', html))
    for css in ASSETS.glob("*.css"):
        references.update(re.findall(r"""url\(['"]?([^'")]+)""", css.read_text(encoding="utf-8")))
    for ref in references:
        if ref.startswith(("data:", "#")):
            continue
        path = (ASSETS / ref).resolve()
        if ASSETS not in path.parents:
            raise SystemExit(f"External starter dependency: {ref}")
        check_file(path)

    if args.archive:
        files = [ROOT / "SKILL.md", ROOT / "agents/openai.yaml", *ASSETS.rglob("*")]
        payload = {p.relative_to(ROOT.parent).as_posix(): p for p in files
                   if p.is_file() and p.name != ".DS_Store"}
        with ZipFile(args.archive) as archive:
            if set(archive.namelist()) != set(payload):
                raise SystemExit("Fieldwork file list differs from the upstream ZIP")
            for name, path in payload.items():
                if archive.read(name) != path.read_bytes():
                    raise SystemExit(f"Differs from upstream: {name}")
        print(f"PASS: {len(payload)} files match the upstream ZIP")
    print("PASS: Fieldwork identity, starter dependencies and font license")


if __name__ == "__main__":
    main()
