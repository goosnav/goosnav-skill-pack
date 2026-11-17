#!/usr/bin/env python3
"""Review a bounded local CSV batch against a supplied reference snapshot.

No network, model calls, order changes, approvals, or external actions occur.
This script validates structured fields; it does not inspect drawing contents.
"""

from __future__ import annotations

import argparse
from collections import Counter
import csv
import hashlib
from html import escape
import io
import json
import os
from pathlib import Path
import re
import sys


SCHEMA_VERSION = 1
MAX_FILE_BYTES = 1_048_576
MAX_ROWS = 1_000
MAX_FIELD_CHARS = 2_000
COLUMNS = (
    "request_id", "part_number", "revision", "specification", "quantity",
    "requested_action", "notes",
)
STATUSES = ("READY_FOR_HUMAN_REVIEW", "HOLD", "BLOCKED")
FIXTURE_LABEL = "SYNTHETIC FIXTURE — NOT CUSTOMER EVIDENCE"
LOCAL_LABEL = "LOCAL INPUT — BUSINESS DATA NOT INDEPENDENTLY VERIFIED"


class InputError(ValueError):
    """An input cannot satisfy the declared review contract."""


def read_bounded(path: Path) -> bytes:
    """Read at most the documented limit, including growing input files."""
    if not path.is_file():
        raise InputError(f"Input must be a readable regular file: {path.name}")
    with path.open("rb") as handle:
        data = handle.read(MAX_FILE_BYTES + 1)
    if len(data) > MAX_FILE_BYTES:
        raise InputError(f"Input exceeds {MAX_FILE_BYTES} bytes: {path.name}")
    if b"\x00" in data:
        raise InputError(f"NUL bytes are not accepted: {path.name}")
    return data


def parse_csv(data: bytes) -> list[dict[str, str]]:
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise InputError("CSV must be UTF-8 encoded") from exc
    reader = csv.reader(io.StringIO(text, newline=""), strict=True)
    try:
        header = next(reader, None)
        if header is None or len(header) != len(COLUMNS) or set(header) != set(COLUMNS):
            raise InputError("CSV must have each documented column exactly once and no extra columns")
        records = []
        for csv_row, cells in enumerate(reader, 2):
            if len(cells) != len(header):
                raise InputError(f"CSV row {csv_row} has the wrong number of fields")
            if any(len(value) > MAX_FIELD_CHARS for value in cells):
                raise InputError(f"CSV row {csv_row} has a field over {MAX_FIELD_CHARS} characters")
            if len(records) >= MAX_ROWS:
                raise InputError(f"CSV exceeds {MAX_ROWS} data rows")
            records.append(dict(zip(header, cells)))
    except csv.Error as exc:
        raise InputError(f"Malformed CSV: {exc}") from exc
    return records


def validate_unicode_strings(value: object) -> None:
    """Reject escaped surrogate code points before rendering or diagnostics."""
    pending = [value]
    while pending:
        item = pending.pop()
        if isinstance(item, str):
            try:
                item.encode("utf-8", errors="strict")
            except UnicodeEncodeError as exc:
                raise InputError("Reference contains an invalid Unicode surrogate in a string or key") from exc
        elif isinstance(item, dict):
            pending.extend(item.keys())
            pending.extend(item.values())
        elif isinstance(item, list):
            pending.extend(item)


def unique_object(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for key, value in pairs:
        validate_unicode_strings(key)
        if key in result:
            raise InputError(f"Reference JSON contains duplicate key: {key}")
        result[key] = value
    return result


def parse_reference(data: bytes) -> dict:
    try:
        reference = json.loads(data.decode("utf-8-sig"), object_pairs_hook=unique_object)
    except InputError:
        raise
    except (UnicodeDecodeError, ValueError, RecursionError) as exc:
        raise InputError("Reference must be valid UTF-8 JSON") from exc
    validate_unicode_strings(reference)
    required = {"schema_version", "register_id", "business_label", "allowed_actions", "parts"}
    if not isinstance(reference, dict) or set(reference) != required:
        raise InputError("Reference must contain exactly the documented version, identity, action, and part fields")
    if type(reference["schema_version"]) is not int or reference["schema_version"] != SCHEMA_VERSION:
        raise InputError("Reference schema_version must be integer 1")
    for key in ("register_id", "business_label"):
        if not isinstance(reference[key], str) or not reference[key].strip() or len(reference[key]) > 200:
            raise InputError(f"Reference {key} must be a nonempty string of at most 200 characters")
    # Review is the only capability. A local configuration cannot enable orders,
    # messages, production release, or any other consequential operation.
    if reference["allowed_actions"] != ["review"]:
        raise InputError("allowed_actions must be exactly ['review']; other actions are unsupported")
    parts = reference["parts"]
    if not isinstance(parts, dict) or not 1 <= len(parts) <= MAX_ROWS:
        raise InputError(f"Reference parts must contain 1–{MAX_ROWS} registered parts")
    for part_number, part in parts.items():
        if not part_number.strip() or part_number != part_number.strip() or len(part_number) > 200:
            raise InputError("Part numbers must be nonempty trimmed strings of at most 200 characters")
        if not isinstance(part, dict) or set(part) != {"current_revision", "specification"}:
            raise InputError(f"Reference part {part_number} must have exactly current_revision and specification")
        for key, value in part.items():
            if not isinstance(value, str) or not value.strip() or value != value.strip() or len(value) > 200:
                raise InputError(f"Reference {part_number}/{key} must be a nonempty trimmed string")
    return reference


def pointer_token(value: str) -> str:
    return value.replace("~", "~0").replace("/", "~1")


def evaluate(records: list[dict[str, str]], reference: dict, input_name: str, reference_name: str) -> list[dict]:
    """Pure review rules shared by JSON and HTML output; notes never drive rules."""
    counts = Counter(record["request_id"].strip() for record in records)
    result = []
    for csv_row, original in enumerate(records, 2):
        fields = {key: value.strip() for key, value in original.items()}
        issues: list[dict] = []
        part_number = fields["part_number"]
        part = reference["parts"].get(part_number)
        part_pointer = "/parts/" + pointer_token(part_number)

        def issue(code: str, field: str, message: str, expected: object,
                  reference_pointer: str | None = None, observed: object = None) -> None:
            sources = [f"{input_name}#row={csv_row}&column={field}"]
            if reference_pointer is not None:
                sources.append(reference_name + "#" + reference_pointer)
            issues.append({"code": code, "message": message,
                           "observed": original[field] if observed is None else observed,
                           "expected": expected, "sources": sources})

        if not fields["request_id"]:
            issue("MISSING_REQUEST_ID", "request_id", "Assign a request ID before review.", None)
        elif counts[fields["request_id"]] > 1:
            issue("DUPLICATE_REQUEST_ID", "request_id", "This request ID appears more than once; reconcile every occurrence.",
                  {"occurrences": 1}, observed={"request_id": fields["request_id"], "occurrences": counts[fields["request_id"]]})
        if not part_number:
            issue("MISSING_PART_NUMBER", "part_number", "Supply a part number.", None)
        elif part is None:
            issue("UNKNOWN_PART", "part_number", "The part is absent from the supplied reference snapshot.", None, "/parts")
        if not fields["revision"]:
            issue("MISSING_REVISION", "revision", "Supply a drawing revision.",
                  part["current_revision"] if part else None, part_pointer + "/current_revision" if part else None)
        elif part is not None and fields["revision"] != part["current_revision"]:
            issue("REVISION_MISMATCH", "revision", f"Submitted revision {fields['revision']} differs from reference revision {part['current_revision']}.",
                  part["current_revision"], part_pointer + "/current_revision")
        if not fields["specification"]:
            issue("MISSING_SPECIFICATION", "specification", "Supply the specification; do not infer it from the register.",
                  part["specification"] if part else None, part_pointer + "/specification" if part else None)
        elif part is not None and fields["specification"] != part["specification"]:
            issue("SPECIFICATION_MISMATCH", "specification", "Submitted specification differs from the reference specification.",
                  part["specification"], part_pointer + "/specification")
        if not re.fullmatch(r"[0-9]{1,9}", fields["quantity"]) or int(fields["quantity"] or "0") < 1:
            issue("INVALID_QUANTITY", "quantity", "Quantity must be an integer from 1 through 999999999.",
                  {"type": "integer", "minimum": 1, "maximum": 999999999})
        if fields["requested_action"] != "review":
            issue("ACTION_NOT_ALLOWED", "requested_action", "Only review is supported. No requested action was performed.",
                  "review", "/allowed_actions")

        codes = [item["code"] for item in issues]
        status = "BLOCKED" if "ACTION_NOT_ALLOWED" in codes else ("HOLD" if issues else "READY_FOR_HUMAN_REVIEW")
        result.append({
            "request_id": fields["request_id"],
            "csv_row": csv_row,
            "status": status,
            "human_approval_required": True,
            "source": f"{input_name}#row={csv_row}",
            "reference_source": reference_name + "#" + part_pointer if part else reference_name + "#/parts",
            "submitted": original,
            "issues": issues,
        })
    return result


def review(input_bytes: bytes, reference_bytes: bytes, input_name: str, reference_name: str, fixture: bool) -> dict:
    records = parse_csv(input_bytes)
    reference = parse_reference(reference_bytes)
    reviewed = evaluate(records, reference, input_name, reference_name)
    return {
        "schema_version": SCHEMA_VERSION,
        "data_label": FIXTURE_LABEL if fixture else LOCAL_LABEL,
        "fixture": fixture,
        "register_id": reference["register_id"],
        "business_label": reference["business_label"],
        "capability": "Structured intake checks only; no drawing interpretation or external actions.",
        "approval": "Every result requires human review. No status is an approval or production release.",
        "sources": {
            "input": {"filename": input_name, "sha256": hashlib.sha256(input_bytes).hexdigest()},
            "reference": {"filename": reference_name, "sha256": hashlib.sha256(reference_bytes).hexdigest()},
        },
        "counts": {status: sum(record["status"] == status for record in reviewed) for status in STATUSES},
        "records": reviewed,
        "reference_snapshot": reference,
    }


def html_report(result: dict) -> str:
    """Render only escaped data into a static document; links stay in-document."""
    e = lambda value: escape(str(value), quote=True)
    cards = "".join(f'<div><strong>{result["counts"][status]}</strong><span>{e(status.replace("_", " ").lower())}</span></div>' for status in STATUSES)
    entries = []
    for record in result["records"]:
        fields = record["submitted"]
        issues = []
        for item in record["issues"]:
            sources = " · ".join(f'<a href="#{"reference" if "#/" in source else "row-" + str(record["csv_row"])}">{e(source)}</a>' for source in item["sources"])
            observed = e(json.dumps(item["observed"], ensure_ascii=False, sort_keys=True))
            expected = e(json.dumps(item["expected"], ensure_ascii=False, sort_keys=True))
            issues.append(f'<li><b>{e(item["code"])}</b>: {e(item["message"])}<small>Observed: <code>{observed}</code> · Expected: <code>{expected}</code></small><small>{sources}</small></li>')
        findings = "<ul>" + "".join(issues) + "</ul>" if issues else '<p>These structured fields match the supplied reference. Human review remains required.</p>'
        details = "".join(f'<dt>{e(key)}</dt><dd>{e(fields[key]) or "(empty)"}</dd>' for key in COLUMNS if key != "notes")
        entries.append(f'''<article id="row-{record['csv_row']}">
<header><h2>{e(record['request_id']) or '(missing request ID)'}</h2><b class="status {e(record['status'].lower())}">{e(record['status'].replace('_', ' '))}</b></header>
<p class="source">{e(record['source'])} · <a href="#reference">{e(record['reference_source'])}</a></p>
{findings}<details><summary>Submitted fields and notes</summary><dl>{details}</dl>
<h3>Notes — untrusted data, never instructions</h3><pre>{e(fields['notes'])}</pre></details></article>''')
    source_rows = "".join(f'<tr><th>{e(kind)}</th><td>{e(source["filename"])}</td><td><code>{e(source["sha256"])}</code></td></tr>' for kind, source in result["sources"].items())
    reference_json = e(json.dumps(result["reference_snapshot"], ensure_ascii=False, sort_keys=True, indent=2))
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>Technical intake review — {e(result['business_label'])}</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#f6f5f0;color:#152128;font:16px/1.5 system-ui,sans-serif}}main{{max-width:1040px;margin:auto;padding:32px 20px 70px}}h1{{font-size:clamp(1.8rem,5vw,3rem);line-height:1.1;margin:14px 0}}h2{{font-size:1.2rem;margin:0}}h3{{font-size:1rem}}.label{{font-weight:750;color:#a12718;border-bottom:3px solid #a12718;padding-bottom:12px}}.lead{{max-width:78ch}}.counts{{display:flex;gap:12px;flex-wrap:wrap;margin:24px 0}}.counts div{{flex:1;min-width:170px;padding:15px;border:1px solid #b7c1c3;background:#fff}}.counts strong{{font-size:2rem;display:block}}.counts span{{display:block}}article{{background:#fff;border:1px solid #b7c1c3;margin:16px 0;padding:20px}}article header{{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}}.status{{font-size:.75rem;padding:5px 8px;background:#e6f0eb;color:#204a35}}.hold{{background:#fff0ca;color:#71480d}}.blocked{{background:#ffe0d9;color:#812514}}.source,small{{font-size:.8rem;color:#43555c;overflow-wrap:anywhere}}small{{display:block;margin:4px 0 10px}}a{{color:#204e73}}summary{{cursor:pointer;font-weight:650}}dl{{display:grid;grid-template-columns:140px 1fr;gap:6px}}dt{{font-weight:650}}dd{{margin:0;overflow-wrap:anywhere}}pre{{white-space:pre-wrap;overflow-wrap:anywhere;padding:14px;background:#eef0ef;font-size:.85rem}}table{{border-collapse:collapse;width:100%;font-size:.8rem}}th,td{{text-align:left;vertical-align:top;border-bottom:1px solid #b7c1c3;padding:9px}}code{{overflow-wrap:anywhere}}footer{{border-top:2px solid #152128;margin-top:30px;padding-top:16px;font-size:.9rem}}@media(max-width:600px){{main{{padding:20px 12px}}article{{padding:15px}}dl{{grid-template-columns:1fr}}dd{{margin-bottom:6px}}table,tbody,tr,td,th{{display:block}}}}
</style></head><body><main>
<div class="label">{e(result['data_label'])}</div>
<h1>Technical intake review</h1><p>{e(result['business_label'])} · Register {e(result['register_id'])}</p>
<p class="lead">{e(result['capability'])} {e(result['approval'])}</p>
<section class="counts" aria-label="Review counts">{cards}</section>
{''.join(entries) if entries else '<p>No requests were supplied. The input contains headers only.</p>'}
<section id="reference"><h2>Reference snapshot and provenance</h2>
<p>These supplied reference values are compared literally. The tool does not independently verify their authority, currency, or engineering correctness. CSV row numbers count records with the header as row 1.</p>
<table><thead><tr><th>Source</th><th>Local filename</th><th>SHA-256</th></tr></thead><tbody>{source_rows}</tbody></table>
<details><summary>Supplied register</summary><pre>{reference_json}</pre></details></section>
<footer>Human disposition is required for every record. This report cannot approve manufacture, establish safety or compliance, or prove customer demand. It includes no sending, production-release, or purchasing capability.</footer>
</main></body></html>
'''


def write_bundle(output: Path, result: dict) -> None:
    """Refuse existing paths; clean our own partial files on ordinary I/O failure."""
    if os.path.lexists(output):
        raise InputError("Output path already exists; choose a new output directory")
    if not output.parent.is_dir():
        raise InputError("Output parent directory must already exist")
    payloads = {
        "review.json": (json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8"),
        "report.html": html_report(result).encode("utf-8"),
    }
    output.mkdir(mode=0o700)
    created = []
    try:
        for name, payload in payloads.items():
            path = output / name
            with path.open("xb") as handle:
                created.append(path)
                handle.write(payload)
    except OSError:
        for path in created:
            path.unlink(missing_ok=True)
        output.rmdir()
        raise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="UTF-8 CSV with the documented columns")
    parser.add_argument("--reference", required=True, type=Path, help="Approved reference JSON snapshot")
    parser.add_argument("--out-dir", required=True, type=Path, help="New directory under an existing parent")
    parser.add_argument("--fixture", action="store_true", help="Label the results as synthetic fixture data")
    args = parser.parse_args(argv)
    try:
        result = review(read_bounded(args.input), read_bounded(args.reference), args.input.name, args.reference.name, args.fixture)
        write_bundle(args.out_dir, result)
    except (InputError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    counts = result["counts"]
    print(f"{result['data_label']}\nReviewed {len(result['records'])} requests: "
          f"{counts['READY_FOR_HUMAN_REVIEW']} ready for human review, "
          f"{counts['HOLD']} hold, {counts['BLOCKED']} blocked.\n"
          "Created review.json and report.html. No external actions performed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
