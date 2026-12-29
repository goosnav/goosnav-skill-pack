#!/usr/bin/env python3
"""Copy a reviewed Labs template to a new, private working directory offline."""

import argparse
from hashlib import sha256
from io import BytesIO
import os
from pathlib import Path
import re
import subprocess
from zipfile import BadZipFile, ZipFile


REVISION = "a034e38eb5e20fe4c6ed35192b101a986793877f"
TEMPLATES = Path("01-BRANDING/01.04-TEMPLATES")
DIGESTS = {
    "report": "1e70e4488a02c1c4d4bc4a290856c422f8de5d481464fd72057694d5d30db89c",
    "slides": "f96d7c67cce97179de6e7c9742f75d2f4cde718355c451ca24a08cc573dead37",
}


def read_archive(path: Path) -> bytes:
    if not path.is_file():
        raise ValueError(f"Expected an original Labs project ZIP file at {path}.")
    if path.stat().st_size > 4 * 1024 * 1024:
        raise ValueError("Archive exceeds both reviewed templates. Supply the original project ZIP.")
    return path.read_bytes()


def read_brain(root: Path, template: Path) -> bytes:
    """Use the reviewed Git object without changing the checkout or fetching."""
    if (root / ".git").exists():
        try:
            return subprocess.check_output(
                ["git", "-C", str(root), "cat-file", "blob", f"{REVISION}:{template.as_posix()}"],
                env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_ALLOW_PROTOCOL": ""},
                stderr=subprocess.DEVNULL,
            )
        except (FileNotFoundError, subprocess.CalledProcessError):
            pass  # The checked-out ZIP can still match the reviewed one.
    if not (root / template).is_file():
        raise ValueError(f"Missing {template} at {REVISION}. Supply the reviewed ZIP with --archive.")
    return read_archive(root / template)


def create_project(kind: str, data: bytes, destination: Path) -> None:
    if sha256(data).hexdigest() != DIGESTS[kind]:
        raise ValueError(
            f"Unrecognized {kind} ZIP. Use the original archive from Brain revision {REVISION} "
            "or review the new template before updating the pin."
        )

    skill = Path(__file__).resolve().parents[1]
    protected = skill.parent if (skill.parent / "validate-pack.py").is_file() else skill
    if destination.resolve().is_relative_to(protected):
        raise ValueError("Choose a private project directory outside the skill pack.")

    with ZipFile(BytesIO(data)) as archive:
        names = archive.namelist()
        required = {"main.tex", f"labs-{kind}.sty", "README.txt", "chimera.pdf"}
        if not required.issubset(names):
            raise ValueError("The selected project lacks required template files.")
        # Both reviewed projects consist entirely of files at the ZIP root.
        if len(set(names)) != len(names) or any(
            not re.fullmatch(r"[A-Za-z0-9_-]+\.(tex|sty|txt|pdf|png)", name) for name in names
        ):
            raise ValueError("Unexpected template path or duplicate entry.")
        files = {name: archive.read(name) for name in names}

    destination.mkdir(mode=0o700, parents=True, exist_ok=False)
    for name, content in files.items():
        with (destination / name).open("xb") as output:
            output.write(content)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=DIGESTS)
    parser.add_argument("destination", type=Path, help="New project directory. Must not already exist.")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--brain", type=Path, help="Local Goosnav Brain root")
    source.add_argument("--archive", type=Path, help="Original Labs project ZIP")
    args = parser.parse_args()
    try:
        template = TEMPLATES / f"Goosnav-Labs-{args.kind.title()}.zip"
        data = read_brain(args.brain, template) if args.brain else read_archive(args.archive)
        create_project(args.kind, data, args.destination)
    except (OSError, ValueError, BadZipFile) as exc:
        parser.error(str(exc))
    print(f"Created {args.destination / 'main.tex'}. Replace the sample content and review the notices.")


if __name__ == "__main__":
    main()
