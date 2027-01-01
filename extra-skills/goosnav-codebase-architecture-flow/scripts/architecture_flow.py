#!/usr/bin/env python3
"""Dependency-light codebase architecture/process-flow generator.

It intentionally emits evidence-backed metadata rather than pretending to be a
complete compiler. It scans only an explicitly supplied repository, redacts
sensitive filenames/values, and labels inferred relationships.
"""
from __future__ import annotations

import argparse
import ast
import html
import json
import os
import re
import shutil
import subprocess
import tempfile
from collections import defaultdict
from pathlib import Path
from typing import Any

SKIP_DIRS = {".git", ".hg", ".svn", ".venv", "venv", "node_modules", "__pycache__", ".mypy_cache", ".pytest_cache", "dist", "build", "coverage", ".next", "target"}
SECRET_NAMES = re.compile(r"(^|[._-])(env|secret|secrets|credential|credentials|token|private|password|passwd|apikey|api_key|id_rsa)([._-]|$)", re.I)
SOURCE_EXTS = {".py", ".js", ".jsx", ".ts", ".tsx", ".go", ".rs", ".java", ".rb", ".php", ".cs", ".c", ".cpp", ".h", ".hpp", ".swift", ".kt", ".sh", ".sql"}
LANGUAGES = {".py": "Python", ".js": "JavaScript", ".jsx": "JavaScript", ".ts": "TypeScript", ".tsx": "TypeScript", ".go": "Go", ".rs": "Rust", ".java": "Java", ".rb": "Ruby", ".php": "PHP", ".cs": "C#", ".c": "C", ".cpp": "C++", ".h": "C/C++", ".hpp": "C++", ".swift": "Swift", ".kt": "Kotlin", ".sh": "Shell", ".sql": "SQL"}


def safe_rel(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def is_secret_path(rel: str) -> bool:
    parts = Path(rel).parts
    return any(SECRET_NAMES.search(p) for p in parts) or rel.endswith((".pem", ".key", ".p12", ".pfx"))


def evidence(path: str, line: int | None = None) -> str:
    return f"{path}:{line}" if line else path


def node(node_id: str, label: str, kind: str, path: str = "", **extra: Any) -> dict[str, Any]:
    d = {"id": node_id, "label": label, "kind": kind, "path": path, "confidence": extra.pop("confidence", "observed"), "evidence": extra.pop("evidence", [])}
    d.update(extra)
    return d


def edge(source: str, target: str, relation: str, **extra: Any) -> dict[str, Any]:
    d = {"source": source, "target": target, "relation": relation, "confidence": extra.pop("confidence", "inferred"), "evidence": extra.pop("evidence", [])}
    d.update(extra)
    return d


def parse_python(text: str, rel: str) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    tree = ast.parse(text, filename=rel)
    items: list[dict[str, Any]] = []
    links: list[dict[str, Any]] = []
    file_id = f"file:{rel}"
    symbol_ids: set[str] = set()
    for n in ast.walk(tree):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            kind = "class" if isinstance(n, ast.ClassDef) else "function"
            # Methods with the same name in distinct classes must remain selectable.
            key = f"symbol:{rel}:{n.name}"
            if key in symbol_ids:
                key += f":{n.lineno}"
            symbol_ids.add(key)
            items.append(node(key, n.name, kind, rel, evidence=[evidence(rel, n.lineno)], parent=file_id))
        elif isinstance(n, ast.Import):
            for alias in n.names:
                links.append({"module": alias.name.split(".")[0], "line": n.lineno})
        elif isinstance(n, ast.ImportFrom) and n.module:
            links.append({"module": n.module.split(".")[0], "line": n.lineno})
    return items, links


def parse_text_imports(text: str) -> list[dict[str, Any]]:
    found: list[dict[str, Any]] = []
    patterns = [r"(?:from|import)\s+([A-Za-z_][\w./-]*)", r"(?:require|import)\s*\(\s*[\"']([^\"']+)", r"(?:from|import)\s+[\"']([^\"']+)"]
    for pat in patterns:
        for m in re.finditer(pat, text):
            found.append({"module": m.group(1), "line": text.count("\n", 0, m.start()) + 1})
    return found


def resolve_import(rel: str, module: str, files: set[str]) -> str | None:
    module = module.replace("\\", "/")
    if module.startswith("."):
        base = Path(rel).parent / module
    elif module.startswith("/"):
        base = Path(module.lstrip("/"))
    else:
        base = Path(module.replace(".", "/"))
        if Path(rel).suffix == ".py":
            base = Path(rel).parent / base
        elif not str(base).startswith("src") and (Path(rel).parent / base).as_posix() in files:
            base = Path(rel).parent / base
    if not base.name:
        return None
    candidates = [base.as_posix(), (base.with_suffix(".py")).as_posix(), (base / "__init__.py").as_posix(), (base.with_suffix(".js")).as_posix(), (base.with_suffix(".ts")).as_posix(), (base.with_suffix(".tsx")).as_posix()]
    for candidate in candidates:
        if candidate in files:
            return candidate
    # Match a project-local suffix without treating third-party packages as local.
    stem = module.split("/")[-1].split(".")[-1]
    matches = [f for f in files if Path(f).stem == stem]
    return matches[0] if len(matches) == 1 else None


def selection(selected: int, eligible: int, limit: int) -> dict[str, Any]:
    return {"selected": selected, "eligible": eligible, "limit": limit,
            "omitted": eligible - selected, "truncated": eligible > selected}


def scan(repo: Path, max_files: int = 1200, max_steps: int | None = None) -> dict[str, Any]:
    repo = repo.resolve()
    config = {"package.json", "pyproject.toml", "Cargo.toml", "go.mod", "Makefile", "Dockerfile"}
    files: list[Path] = []
    eligible = 0
    excluded = dict(directories=0, sensitive=0, links=0, unsupported=0)
    errors = dict(walk=0, read=0, parse=0)

    def walk_failed(_error: OSError) -> None:
        errors["walk"] += 1

    # Count eligible names beyond the cap without reading their contents.
    for root, dirs, names in os.walk(repo, onerror=walk_failed):
        before = len(dirs)
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")
                         and not is_secret_path(d) and not (Path(root) / d).is_symlink())
        excluded["directories"] += before - len(dirs)
        for name in sorted(names):
            p = Path(root) / name
            if is_secret_path(safe_rel(p, repo)):
                excluded["sensitive"] += 1
            elif p.is_symlink():
                excluded["links"] += 1
            elif (p.suffix.lower() not in SOURCE_EXTS and name not in config) or not p.is_file():
                excluded["unsupported"] += 1
            else:
                eligible += 1
                if len(files) < max_files:
                    files.append(p)
    files.sort()
    rel_files = {safe_rel(p, repo) for p in files}
    nodes: list[dict[str, Any]] = [node("repo", repo.name, "repository", confidence="observed", evidence=["scan root"])]
    edges: list[dict[str, Any]] = []
    details = []
    external_ids = set()
    for p in files:
        rel = safe_rel(p, repo)
        kind = "entrypoint" if p.name in {"run.sh", "main.py", "app.py", "server.py", "index.js", "index.ts"} else "module"
        if p.name in config:
            kind = "configuration"
        fid = f"file:{rel}"
        try:
            text = p.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            errors["read"] += 1
            text = ""
        lines = len(text.splitlines())
        nodes.append(node(fid, p.name, kind, rel, language=LANGUAGES.get(p.suffix.lower(), "Configuration"), lines=lines, parent="repo", evidence=[rel]))
        symbols: list[dict[str, Any]] = []
        imports: list[dict[str, Any]] = []
        if p.suffix.lower() == ".py":
            try:
                symbols, imports = parse_python(text, rel)
            except SyntaxError:
                errors["parse"] += 1
        else:
            imports = parse_text_imports(text)
        details.extend(symbols)
        for item in symbols:
            edges.append(edge(fid, item["id"], "defines", confidence="observed", evidence=item["evidence"]))
        for imp in imports:
            target_rel = resolve_import(rel, imp["module"], rel_files)
            if target_rel and target_rel != rel:
                edges.append(edge(fid, f"file:{target_rel}", "imports", confidence="inferred", evidence=[evidence(rel, imp["line"])]))
            elif target_rel is None and imp["module"] not in {"os", "sys", "json", "re", "pathlib", "typing", "math", "time", "datetime", "subprocess", "argparse", "collections"}:
                edges.append(edge(fid, f"external:{imp['module']}", "uses", confidence="inferred", evidence=[evidence(rel, imp["line"])]))
                if imp["module"] not in external_ids:
                    external_ids.add(imp["module"])
                    details.append(node(f"external:{imp['module']}", imp["module"], "external", confidence="inferred", evidence=[evidence(rel, imp["line"])]))
    nodes.extend(details)
    candidates = [n for n in nodes if n["kind"] == "entrypoint"]
    source = "entrypoint" if candidates else "module"
    limit = max_steps if max_steps is not None else (8 if candidates else 3)
    if not candidates:
        candidates = [n for n in nodes if n["kind"] == "module"]
    steps = [{"id": n["id"], "label": n["path"], "data": source, "evidence": n["evidence"]}
             for n in candidates[:limit]]
    flows = [{"id": "default-runtime", "label": "Entry point candidates" if source == "entrypoint" else "Module sample",
              "confidence": "inferred", "steps": steps, "note": "Static file order only. Verify execution with a runtime trace."}] if steps else []
    kinds = defaultdict(int)
    for n in nodes:
        kinds[n["kind"]] += 1
    coverage = {"files": selection(len(files), eligible, max_files),
                "flow": {"source": source, **selection(len(steps), len(candidates), limit)},
                "excluded": excluded, "errors": errors}
    summary = {"files_scanned": len(files) - errors["read"], "nodes": len(nodes), "edges": len(edges),
               "kinds": dict(kinds), "coverage": coverage}
    return {"schema_version": 1, "generator": "goosnav-codebase-architecture-flow",
            "repository": repo.name, "root": ".", "summary": summary,
            "nodes": nodes, "edges": edges, "flows": flows,
            "limitations": [*scope_lines(summary), "Runtime order and dynamic imports require trace evidence."]}


def scope_lines(summary: dict[str, Any]) -> tuple[str, str]:
    coverage = summary.get("coverage")
    if not coverage:
        return (f"{summary['files_scanned']} files scanned. File and flow coverage unknown.",
                "Exclusions unknown. Rescan to measure coverage.")

    def count(key: str, label: str) -> str:
        part = coverage[key]
        if part["eligible"] == 1:
            label = label.removesuffix("s")
        flag = ", truncated" if part["truncated"] else ""
        return f"{part['selected']}/{part['eligible']} {label} (limit {part['limit']}{flag})"

    source = "entry points" if coverage["flow"]["source"] == "entrypoint" else "fallback modules"
    excluded = coverage["excluded"]
    errors = coverage["errors"]
    note = (f"Excluded · directories {excluded['directories']} · sensitive files {excluded['sensitive']} "
            f"· links {excluded['links']} · unsupported files {excluded['unsupported']}")
    if any(errors.values()):
        note += f" · Errors · walk {errors['walk']} · read {errors['read']} · parse {errors['parse']}"
    return f"Static scan · {count('files', 'eligible files')} · {count('flow', source)} in selected files", note


def layout(manifest: dict[str, Any], y0: int = 110) -> tuple[dict[str, tuple[int, int]], int, int]:
    groups = {"repository": [], "entrypoint": [], "module": [], "class": [], "function": [], "configuration": [], "external": []}
    for n in manifest["nodes"]:
        groups.setdefault(n["kind"], []).append(n)
    positions: dict[str, tuple[int, int]] = {}
    x0 = 70
    columns = [("repository", 1), ("entrypoint", 2), ("module", 3), ("configuration", 4), ("external", 5)]
    for kind, col in columns:
        for i, n in enumerate(groups.get(kind, [])):
            positions[n["id"]] = (x0 + (col - 1) * 220, y0 + i * 68)
    symbol_y = y0 + max(len(groups[kind]) for kind, _ in columns) * 68
    for i, n in enumerate(groups.get("class", []) + groups.get("function", [])):
        positions[n["id"]] = (520 + (i % 3) * 190, symbol_y + (i // 3) * 55)
    return positions, 1280, max(850, max((y for _, y in positions.values()), default=0) + 100)


def svg_for(manifest: dict[str, Any], title: str, *, inline: bool = False) -> str:
    pos, width, height = layout(manifest, 20 if inline else 110)
    colors = {"repository": "#f59e0b", "entrypoint": "#22d3ee", "module": "#34d399", "configuration": "#a78bfa", "external": "#fb7185", "class": "#94a3b8", "function": "#cbd5e1"}
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(title)}">', '<defs><pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#1e293b" stroke-width=".6"/></pattern><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L8,3 L0,6 z" fill="#64748b"/></marker></defs>', '<rect width="100%" height="100%" fill="#020617"/><rect width="100%" height="100%" fill="url(#grid)"/>']
    if not inline:
        out.append(f'<text x="35" y="38" fill="#f8fafc" font-family="monospace" font-size="22">{html.escape(title)}</text>')
        for i, line in enumerate(scope_lines(manifest["summary"])):
            out.append(f'<text x="35" y="{64 + 21*i}" fill="#cbd5e1" font-family="monospace" font-size="13">{html.escape(line)}</text>')
    for e in manifest["edges"]:
        if e["source"] in pos and e["target"] in pos:
            x1, y1 = pos[e["source"]]; x2, y2 = pos[e["target"]]
            dashed = " stroke-dasharray=\"5 4\"" if e["confidence"] != "observed" else ""
            out.append(f'<path class="edge" data-source="{html.escape(e["source"])}" data-target="{html.escape(e["target"])}" d="M{x1+74},{y1+20} L{x2+74},{y2+20}" fill="none" stroke="#64748b" stroke-width="1.4" marker-end="url(#arrow)"{dashed}/>')
    for n in manifest["nodes"]:
        if n["id"] not in pos: continue
        x, y = pos[n["id"]]; c = colors.get(n["kind"], "#94a3b8")
        label = html.escape(n["label"][:25])
        sub = html.escape((n.get("path") or n["kind"])[:31])
        out.append(f'<g class="node" data-node="{html.escape(n["id"])}" tabindex="0"><rect x="{x}" y="{y}" width="148" height="42" rx="6" fill="#0f172a" stroke="{c}" stroke-width="1.5"/><text x="{x+10}" y="{y+18}" fill="#f8fafc" font-family="monospace" font-size="11">{label}</text><text x="{x+10}" y="{y+33}" fill="{c}" font-family="monospace" font-size="8">{sub}</text></g>')
    out.append('<text x="35" y="' + str(height - 25) + '" fill="#94a3b8" font-family="monospace" font-size="10">solid = observed · dashed = inferred · verify execution with a runtime trace</text></svg>')
    return "".join(out)


def html_for(manifest: dict[str, Any], title: str, svg: str) -> str:
    data = json.dumps(manifest, separators=(",", ":"), ensure_ascii=True).replace("</", "<\\/")
    scope = "<br>".join(html.escape(line) for line in scope_lines(manifest["summary"]))
    return f'''<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{html.escape(title)}</title><style>body{{margin:0;overflow-wrap:anywhere;background:#020617;color:#e2e8f0;font:14px system-ui}}main{{display:grid;grid-template-columns:minmax(0,1fr) 310px;min-height:100vh}}section{{padding:18px}}aside{{border-left:1px solid #334155;padding:18px;background:#0f172a}}svg{{width:100%;height:auto;border:1px solid #334155;border-radius:10px}}button,select{{background:#1e293b;color:#e2e8f0;border:1px solid #475569;border-radius:5px;padding:7px;margin:3px}}.node{{cursor:pointer}}.node:hover rect,.node.selected rect{{filter:brightness(1.5)}}#trace{{color:#cbd5e1;line-height:1.5}}.badge{{color:#34d399}}
@media screen and (max-width:740px){{main{{display:block}}}}
</style><main><section><h1>{html.escape(title)}</h1><p><span class="badge">{manifest['summary']['nodes']} nodes</span> · {manifest['summary']['edges']} edges</p>
<p>{scope}</p><div><select id="flow" aria-label="Flow"></select><button id="play">Play</button><button id="step">Step</button><button id="reset">Reset</button></div><div id="canvas">{svg}</div></section><aside><h2 id="name">Select a node</h2><p id="detail">Select a module or choose a flow. Inferred edges are dashed.</p><h3>Flow steps</h3><ol id="trace"></ol><p><small>Static analysis is partial. Verify execution order with runtime tracing.</small></p></aside></main><script>const M={data};const flow=document.querySelector('#flow'),trace=document.querySelector('#trace'),name=document.querySelector('#name'),detail=document.querySelector('#detail');let idx=0,timer=null;M.flows.forEach(f=>{{let o=document.createElement('option');o.value=f.id;o.textContent=f.id==='default-runtime'&&!M.summary.coverage?'Static sample':f.label;flow.append(o)}});function current(){{return M.flows.find(f=>f.id===flow.value)||M.flows[0]}}function draw(){{let f=current();trace.innerHTML='';(f?.steps||[]).forEach((s,i)=>{{let li=document.createElement('li');li.textContent=(i===idx?'▶ ':'')+s.label+' — '+s.data;trace.append(li)}})}}function select(id){{let n=M.nodes.find(x=>x.id===id);if(!n)return;document.querySelectorAll('.node').forEach(x=>x.classList.toggle('selected',x.dataset.node===id));name.textContent=n.label;detail.textContent=(n.path||n.kind)+' · '+n.confidence+' · evidence: '+(n.evidence||[]).join(', ')}}document.querySelectorAll('.node').forEach(x=>x.addEventListener('click',()=>select(x.dataset.node)));flow.addEventListener('change',()=>{{idx=0;draw()}});document.querySelector('#step').onclick=()=>{{let f=current();idx=Math.min(idx+1,Math.max(0,(f?.steps||[]).length-1));draw()}};document.querySelector('#reset').onclick=()=>{{idx=0;draw()}};document.querySelector('#play').onclick=()=>{{if(timer){{clearInterval(timer);timer=null;return}}timer=setInterval(()=>{{let f=current();idx=(idx+1)%Math.max(1,(f?.steps||[]).length);draw()}},900)}};draw();</script>'''


def pdf_or_handoff(html_path: Path, out_pdf: Path, out_dir: Path) -> str:
    candidates = [shutil.which(x) for x in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser")] + ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    chrome = next((x for x in candidates if x and Path(x).exists()), None)
    if chrome:
        try:
            with tempfile.TemporaryDirectory() as td:
                cmd = [chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--user-data-dir={td}", f"--print-to-pdf={out_pdf}", html_path.as_uri()]
                subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, timeout=45)
            if out_pdf.exists() and out_pdf.stat().st_size > 1000:
                return "pdf"
        except (OSError, subprocess.SubprocessError):
            pass
    (out_dir / "RENDERING.md").write_text("# Rendering handoff\n\nPDF was not generated because no usable local Chromium/Chrome renderer was available. Install Google Chrome or Chromium, then run:\n\n```bash\npython3 scripts/architecture_flow.py render --manifest architecture-flow.json --out-dir docs/developer/architecture\n```\n\nThe command will create `architecture-flow.pdf` and leave the HTML/SVG artifacts intact. No cloud renderer is required.\n")
    return "handoff"


def render(manifest_path: Path, out_dir: Path, title: str | None = None) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest = json.loads(manifest_path.read_text())
    title = title or f"{manifest.get('repository', 'Codebase')} Architecture Flow"
    html_path = out_dir / "architecture-flow.html"
    svg_path = out_dir / "architecture-flow.svg"
    html_path.write_text(html_for(manifest, title, svg_for(manifest, title, inline=True)))
    svg_path.write_text(svg_for(manifest, title))
    (out_dir / "architecture-flow.json").write_text(json.dumps(manifest, indent=2) + "\n")
    summary = manifest["summary"]
    report = [f"# {title}", "", f"{summary['nodes']} nodes · {summary['edges']} edges", "",
              *scope_lines(summary), "", "Verify runtime order separately.", "",
              "Open `architecture-flow.html` for node selection and flow controls. Use `architecture-flow.svg` in GitHub documentation."]
    (out_dir / "ARCHITECTURE_FLOW.md").write_text("\n".join(report) + "\n")
    pdf_status = pdf_or_handoff(html_path, out_dir / "architecture-flow.pdf", out_dir)
    return {"html": str(html_path), "svg": str(svg_path), "pdf": pdf_status,
            "manifest": str(out_dir / "architecture-flow.json"), "summary": {"coverage": None, **summary}}


def update_readme(repo: Path, asset_rel: str) -> Path:
    readme = repo / "README.md"
    if not readme.exists():
        readme.write_text(f"# {repo.name}\n")
    text = readme.read_text()
    start, end = "<!-- GOOSNAV_ARCHITECTURE_FLOW_START -->", "<!-- GOOSNAV_ARCHITECTURE_FLOW_END -->"
    block = f"{start}\n## Architecture & process flow\n\n![Architecture and process flow]({asset_rel})\n\nGenerated by `goosnav-codebase-architecture-flow`; see the developer architecture directory for the interactive map, manifest, and PDF.\n{end}"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    text = pattern.sub(block, text) if pattern.search(text) else text.rstrip() + "\n\n" + block + "\n"
    readme.write_text(text)
    return readme


def build(args: argparse.Namespace) -> None:
    repo = Path(args.repo).resolve()
    out = Path(args.out_dir).resolve() if args.out_dir else repo / "docs" / "developer" / "architecture"
    out.mkdir(parents=True, exist_ok=True)
    manifest_path = out / "architecture-flow.json"
    manifest = scan(repo, args.max_files, args.max_steps)
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
    result = render(manifest_path, out, args.title)
    if args.readme:
        try:
            out.relative_to(repo)
        except ValueError as exc:
            raise SystemExit("--readme requires --out-dir to be inside --repo") from exc
        asset_rel = Path(os.path.relpath(out / "architecture-flow.svg", repo)).as_posix()
        update_readme(repo, asset_rel)
    print(json.dumps({"repo": str(repo), "output": result, "readme_updated": bool(args.readme)}, indent=2))


def write_scan(args: argparse.Namespace) -> None:
    manifest = scan(Path(args.repo), args.max_files, args.max_steps)
    Path(args.out).write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(manifest["summary"], indent=2))


def positive(value: str) -> int:
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("expected a positive integer")
    return number


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate an evidence-backed architecture/process-flow map")
    sub = parser.add_subparsers(dest="command", required=True)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--repo", required=False, default=".")
    common.add_argument("--out-dir")
    common.add_argument("--title")
    common.add_argument("--max-files", type=positive, default=1200, help="eligible file limit (default 1200)")
    common.add_argument("--max-steps", type=positive, help="static flow limit (default 8 entry points or 3 fallback modules)")
    p_scan = sub.add_parser("scan", parents=[common])
    p_scan.set_defaults(fn=write_scan)
    p_scan.add_argument("--out", required=True)
    p_render = sub.add_parser("render"); p_render.add_argument("--manifest", required=True); p_render.add_argument("--out-dir", required=True); p_render.add_argument("--title"); p_render.set_defaults(fn=lambda a: print(json.dumps(render(Path(a.manifest), Path(a.out_dir), a.title), indent=2)))
    p_build = sub.add_parser("build", parents=[common]); p_build.add_argument("--readme", action="store_true"); p_build.set_defaults(fn=build)
    args = parser.parse_args(); args.fn(args)


if __name__ == "__main__":
    main()
