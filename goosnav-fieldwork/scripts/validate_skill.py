#!/usr/bin/env python3
"""Check the standalone Fieldwork starter and, optionally, its original skill ZIP."""

import argparse
from hashlib import sha256
from pathlib import Path
import re
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
SITE = ROOT / "examples/patterns/index.html"
# public/goosnav-fieldwork.zip from goosnav-labs-design at 7ba5612
UPSTREAM_SHA256 = "5d645d032b39dfd96deb81b3b1e63dce94e83e07dc9d9a0ebb9dfe2fcf2fe57f"


def check_file(path):
    if not path.is_file() or not path.stat().st_size:
        raise SystemExit(f"Missing or empty: {path}")


def check_reference(source, ref, boundary):
    if ref.startswith(("data:", "#")):
        return
    path = (source.parent / ref.split("#")[0]).resolve()
    if boundary not in path.parents:
        raise SystemExit(f"External dependency in {source.name}: {ref}")
    check_file(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="Upstream public/goosnav-fieldwork.zip")
    args = parser.parse_args()
    for name in ("SKILL.md", "agents/openai.yaml", "install.sh", "install.command", "install.ps1",
                 "assets/index.html", "assets/fonts/LICENSE.txt", "assets/README.md",
                 "references/window.md", "references/review-cases.md"):
        check_file(ROOT / name)
    check_file(SITE)

    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    agent = (ROOT / "agents/openai.yaml").read_text(encoding="utf-8")
    if ROOT.name != "goosnav-fieldwork" or not skill.startswith(f"---\nname: {ROOT.name}\n"):
        raise SystemExit("Skill identity does not match the Fieldwork folder")
    if f"${ROOT.name}" not in agent:
        raise SystemExit("Missing Fieldwork invocation in the agent prompt")

    for source in (ROOT / "SKILL.md", *(ROOT / "references").glob("*.md")):
        for ref in re.findall(r"\]\(([^)]+)\)", source.read_text(encoding="utf-8")):
            if not ref.startswith("https://"):
                check_reference(source, ref, ROOT)

    for source in (ASSETS / "index.html", *ASSETS.glob("*.css"), SITE):
        content = source.read_text(encoding="utf-8")
        refs = set(re.findall(r'(?:href|src)="([^"]+)"', content))
        refs.update(re.findall(r"""url\(['"]?([^'")]+)""", content))
        for ref in refs:
            check_reference(source, ref, ROOT if source == SITE else ASSETS)

    if args.archive:
        if sha256(args.archive.read_bytes()).hexdigest() != UPSTREAM_SHA256:
            raise SystemExit("Unexpected upstream ZIP. Check the pinned source revision.")
        payload = {p.relative_to(ROOT.parent).as_posix(): p for p in ASSETS.rglob("*")
                   if p.is_file() and p.name != ".DS_Store"}
        with ZipFile(args.archive) as archive:
            if set(archive.namelist()) != set(payload) | {"goosnav-fieldwork/SKILL.md",
                                                        "goosnav-fieldwork/agents/openai.yaml"}:
                raise SystemExit("Fieldwork asset list differs from the upstream ZIP")
            for name, path in payload.items():
                if archive.read(name) != path.read_bytes():
                    raise SystemExit(f"Differs from upstream: {name}")
        print(f"PASS: {len(payload)} starter assets match the pinned ZIP")
    print("PASS: Fieldwork identity, documentation, app and site dependencies and font license")


if __name__ == "__main__":
    main()
