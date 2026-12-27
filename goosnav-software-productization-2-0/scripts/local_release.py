#!/usr/bin/env python3
"""Build a single-file browser ZIP or inspect both launcher roots. Builder use only."""

from __future__ import annotations

import argparse
import hashlib
from html.parser import HTMLParser
import os
from pathlib import Path
import plistlib
import re
import stat
import sys
from xml.parsers.expat import ExpatError
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

TEMPLATES = Path(__file__).resolve().parents[1] / "assets" / "browser"
SCRIPTS = ("run.sh", "run.command", "run.cmd", "run.ps1")
UNIX = SCRIPTS[:2]
PAYLOAD = (*SCRIPTS, "Open.html", "START HERE.txt", "LICENSE.txt", "THIRD-PARTY-NOTICES.txt")
MANIFEST = "checksums.sha256"
# Triage for custom native dispatchers. Read and exercise the full call chain too.
BOOTSTRAP = re.compile(
    r"\b(sudo|doas|pkexec|runas|brew|apt-get|winget|choco|uvx?|npm|npx|yarn|pnpm|"
    r"pip3?|poetry|conda|cargo|curl|wget|Invoke-WebRequest|Invoke-RestMethod|"
    r"Set-ExecutionPolicy|Unblock-File|xattr|spctl|Read-Host|Get-Credential|pause)\b"
    r"|-(?:ExecutionPolicy|ep)\s+\S+|(?:^|[;&|]\s*)read\s+"
    r"|(?:^|[\s;&|])(?:python[0-9.]*|node|git)\s+",
    re.I | re.M,
)


def regular(path: Path, executable: bool = False) -> None:
    if path.is_symlink() or not path.is_file() or not path.stat().st_size:
        raise ValueError(f"Missing, linked or empty file: {path}")
    if executable and os.name == "posix" and not (path.stat().st_mode & stat.S_IXUSR):
        raise ValueError(f"Missing executable bit: {path}")


def directory(path: Path) -> None:
    if path.is_symlink() or not path.is_dir():
        raise ValueError(f"Expected a real directory: {path}")


class Page(HTMLParser):
    """Catch common incomplete bundles. Only an offline journey can prove usability."""

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key == "src" or (tag == "link" and key == "href"):
                if value and not value.lower().startswith(("data:", "#")):
                    raise ValueError(f"External {tag} reference. Inline assets or use a bundled launcher.")


def single_page(web: Path) -> bytes:
    directory(web)
    index = web / "index.html"
    regular(index)
    if set(web.iterdir()) != {index}:
        raise ValueError("Expected only index.html. Never omit dependencies to fit this package.")
    data = index.read_bytes()
    text = data.decode("utf-8-sig")
    if not re.search(r"<(?:html|body|head|title|!doctype html)\b", text, re.I):
        raise ValueError("Expected a standalone HTML document")
    parser = Page()
    parser.feed(text)
    parser.close()
    return data


def scripts() -> dict[str, bytes]:
    # Normalize endings even on Windows build hosts. Never add a BOM to a shebang.
    result = {}
    for name in SCRIPTS:
        data = (TEMPLATES / name).read_bytes().replace(b"\r\n", b"\n")
        result[name] = data if name in UNIX else data.replace(b"\n", b"\r\n")
    return result


def manifest(files: dict[str, bytes]) -> bytes:
    return "".join(f"{hashlib.sha256(files[name]).hexdigest()}  {name}\n" for name in PAYLOAD).encode()


def package(project: Path, web: Path, output: Path, license_file: Path, notices: Path,
            guide: Path | None = None) -> None:
    """Populate missing launch files without overwriting edits. Construct a flat allowlisted ZIP."""
    directory(project)
    regular(license_file)
    regular(notices)
    usage = ""
    if guide:
        regular(guide)
        usage = guide.read_text(encoding="utf-8-sig").strip() + "\n\n"
    card = ("Extract the whole folder. Double-click Open.html to use the app in your browser.\n"
            "If it opens in another program, choose Open With and select your browser.\n"
            "No setup is needed. You can ignore the run files.\n\n"
            + usage + "Keep a copy of your work before closing the browser tab to quit.\n")
    files = {**scripts(), "Open.html": single_page(web)}
    if output.suffix.lower() != ".zip" or output.exists() or output.is_symlink():
        raise ValueError("Choose a new .zip output path")
    if web.resolve() in (project.resolve(), *output.resolve().parents):
        raise ValueError("Keep the project and ZIP outside the frozen web build")
    for name, data in files.items():
        dest = project / name
        if dest.is_symlink() or dest.exists():
            regular(dest, name in UNIX)
            if name in SCRIPTS:
                check_script(dest, data)
            elif dest.read_bytes() != data:
                raise ValueError(f"Preserved conflicting {dest}. Review it before updating the build.")
    for name, data in files.items():
        dest = project / name
        if not dest.exists():
            with dest.open("xb") as stream:
                stream.write(data)
            if name in UNIX:
                dest.chmod(0o755)

    files["START HERE.txt"] = card.replace("\n", "\r\n").encode()
    files["LICENSE.txt"] = license_file.read_bytes()
    files["THIRD-PARTY-NOTICES.txt"] = notices.read_bytes()
    files[MANIFEST] = manifest(files)

    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "x", compression=ZIP_DEFLATED) as archive:
        for name, data in files.items():
            info = ZipInfo(name)
            info.create_system = 3
            info.external_attr = (stat.S_IFREG | (0o755 if name in UNIX else 0o644)) << 16
            archive.writestr(info, data, compress_type=ZIP_DEFLATED)


def check_contents(root: Path) -> list[str]:
    """Verify the allowlist and internal consistency, not publisher authenticity."""
    issues = []
    extra = {item.name for item in root.iterdir()} - {*PAYLOAD, MANIFEST}
    if extra:
        issues.append(f"Unexpected release entries: {sorted(extra)}")
    try:
        for name in (*PAYLOAD, MANIFEST):
            regular(root / name)
        if manifest({name: (root / name).read_bytes() for name in PAYLOAD}) != (root / MANIFEST).read_bytes():
            issues.append("Checksums do not match the extracted product")
    except (OSError, ValueError) as error:
        issues.append(str(error))
    return issues


def check_script(path: Path, template: bytes | None) -> None:
    regular(path, path.name in UNIX)
    data = path.read_bytes()
    if path.name in UNIX and (b"\r" in data or not data.startswith(b"#!")):
        raise ValueError(f"Expected LF endings and a shebang: {path}")
    if template is not None:
        if data.replace(b"\r\n", b"\n") != template.replace(b"\r\n", b"\n"):
            raise ValueError(f"Differs from portable launcher: {path}")
        return
    text = data.decode("utf-8-sig")
    commands = "\n".join(line.strip() for line in text.splitlines()
                         if not line.lstrip().startswith(("#", "::")))
    problem = BOOTSTRAP.search(commands)
    if problem:
        raise ValueError(f"Review setup, policy or interaction in {path}: {problem[0].strip()}")
    if path.name == "run.cmd" and re.search(r"(?i)\b(powershell|pwsh)\b|\.ps1\b", commands):
        raise ValueError(f"CMD must run without PowerShell: {path}")
    if not commands or (path.name == "run.sh" and ".command" in commands):
        raise ValueError(f"Expected an independent working launcher: {path}")


def check_native(root: Path, name: str, platform: str) -> None:
    if not name or name in (".", "..") or any(c in name for c in "/\\:"):
        raise ValueError(f"Expected a top-level GUI name for {platform}")
    path = root / name
    if platform == "macOS":
        if path.suffix != ".app":
            raise ValueError(f"Expected a Mac app bundle: {path}")
        for part in (path, path / "Contents", path / "Contents/MacOS"):
            directory(part)
        info = path / "Contents/Info.plist"
        regular(info)
        with info.open("rb") as stream:
            plist = plistlib.load(stream)
        exe = plist.get("CFBundleExecutable") if isinstance(plist, dict) else None
        if not isinstance(exe, str) or not exe or Path(exe).name != exe:
            raise ValueError(f"Invalid bundle executable: {info}")
        path = path / "Contents/MacOS" / exe
        signatures = (b"\xcf\xfa\xed\xfe", b"\xca\xfe\xba\xbe", b"\xca\xfe\xba\xbf")
    elif platform == "Windows":
        if path.suffix.lower() != ".exe":
            raise ValueError(f"Expected a Windows executable: {path}")
        signatures = (b"MZ",)
    else:
        signatures = (b"\x7fELF",)
    regular(path, platform != "Windows")
    with path.open("rb") as stream:
        if not stream.read(4).startswith(signatures):
            raise ValueError(f"Unexpected {platform} binary header: {path}")


def check(project: Path, extracted: Path, web: Path | None, native: list[str] | None) -> list[str]:
    directory(project)
    directory(extracted)
    if project.resolve() == extracted.resolve():
        raise ValueError("Extract the customer archive separately from the project")
    issues = []
    templates = scripts() if web else {}
    for root in (project, extracted):
        for name in SCRIPTS:
            try:
                check_script(root / name, templates.get(name))
            except (OSError, ValueError) as error:
                issues.append(str(error))
    if web:
        issues.extend(check_contents(extracted))
        data = single_page(web)
        for root in (project, extracted):
            page = root / "Open.html"
            try:
                regular(page)
                if page.read_bytes() != data:
                    issues.append(f"Stale or different HTML: {page}")
            except (OSError, ValueError) as error:
                issues.append(str(error))
    else:
        if not native or len(native) != 3:
            raise ValueError("Supply GUI names for macOS, Windows and Linux")
        for platform, name in zip(("macOS", "Windows", "Linux"), native):
            try:
                check_native(extracted, name, platform)
            except (OSError, ValueError, plistlib.InvalidFileException, ExpatError) as error:
                issues.append(str(error))
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    build = sub.add_parser("package", help="Create browser launchers and a new portable ZIP")
    build.add_argument("--project", type=Path, required=True)
    build.add_argument("--web", type=Path, required=True, help="Frozen directory with only index.html")
    build.add_argument("--zip", type=Path, required=True)
    build.add_argument("--license", type=Path, required=True)
    build.add_argument("--notices", type=Path, required=True)
    build.add_argument("--guide", type=Path, help="UTF-8 first task, save/reopen and recovery instructions")
    audit = sub.add_parser("check", help="Check both roots without executing the product")
    audit.add_argument("--project", type=Path, required=True)
    audit.add_argument("--package", type=Path, required=True, help="Extracted product folder")
    mode = audit.add_mutually_exclusive_group(required=True)
    mode.add_argument("--web", type=Path, help="Single-file web build for the portable template")
    mode.add_argument("--native", nargs=3, metavar=("MAC_APP", "WINDOWS_EXE", "LINUX_ELF"),
                      help="Top-level native GUI names in a universal folder")
    args = parser.parse_args()
    try:
        if args.action == "package":
            package(args.project, args.web, args.zip, args.license, args.notices, args.guide)
            print(f"Created {args.zip}. Extract, check and test it before delivery.")
        else:
            issues = check(args.project, args.package, args.web, args.native)
            if issues:
                for issue in issues:
                    print(f"FAIL: {issue}", file=sys.stderr)
                return 1
            print("PASS: launcher layout only. Trust, GUI launch and runtime behavior still need target tests.")
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
