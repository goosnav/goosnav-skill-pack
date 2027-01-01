#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -P "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
cp -R "$ROOT/fixtures/mini_repo" "$TMP/repo"
python3 "$ROOT/scripts/architecture_flow.py" build --repo "$TMP/repo" --out-dir "$TMP/repo/docs/developer/architecture" --readme > "$TMP/result.json"
python3 - <<'PY' "$TMP"
import json, pathlib, sys
root=pathlib.Path(sys.argv[1]); out=root/'repo/docs/developer/architecture'
result=json.loads((root/'result.json').read_text())
manifest=json.loads((out/'architecture-flow.json').read_text())
assert result['output']['summary'] == manifest['summary']
assert not any(manifest['summary']['coverage'][kind]['truncated'] for kind in ('files', 'flow'))
assert manifest['nodes'] and manifest['edges'] and manifest['flows']
assert all('confidence' in x and 'evidence' in x for x in manifest['nodes'])
assert all('confidence' in x and 'evidence' in x for x in manifest['edges'])
assert '<script>' in (out/'architecture-flow.html').read_text()
assert '<svg' in (out/'architecture-flow.svg').read_text()
readme=(root/'repo/README.md').read_text(); assert 'GOOSNAV_ARCHITECTURE_FLOW_START' in readme
assert result['output']['pdf'] in ('pdf','handoff')
for p in out.iterdir():
    if p.is_file():
        s=p.read_text(errors='ignore')
        assert str(pathlib.Path.home()) not in s and 'Bearer ' not in s and 'PRIVATE KEY' not in s
print('SMOKE_OK')
PY
