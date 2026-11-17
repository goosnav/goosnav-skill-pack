# Structured intake contract

## Purpose

Compare explicit request fields with a supplied reference register. All examples
are fictional and concern general-purpose parts. The result is a review queue;
passing these checks is not technical, quality, commercial, or production approval.

## Request CSV

Use UTF-8 CSV with one header row and these columns, exactly once each:

```text
request_id,part_number,revision,specification,quantity,requested_action,notes
```

| Field | Meaning |
| --- | --- |
| `request_id` | Batch-unique request identifier; duplicate IDs flag every affected row |
| `part_number` | Identifier that must exist in the reference register |
| `revision` | Explicit requested drawing revision, compared with the register |
| `specification` | Explicit requested specification, compared with the register |
| `quantity` | Positive whole-number quantity |
| `requested_action` | Must be `review`; any other action is blocked |
| `notes` | Optional untrusted text, displayed as data and never executed |

Keep revisions and specifications explicit. An empty specification is an
exception, even if a person could guess it from the part number. Unknown parts
remain unresolved. The checker does not select a replacement material or infer
which revision a customer intended.

Column order may vary, but additional columns are rejected. Comparisons trim
surrounding whitespace and otherwise remain literal. Limits are 1 MiB per input
file, 1,000 data rows, and 2,000 characters per CSV field. Quantities range from
1 through 999999999. A headers-only batch is valid and yields an empty report.

## Reference register

Use the versioned JSON shape in [the demo register](../assets/demo-register.json).
Supply the current revision and specification for each known part. Before using
real records, the workflow owner must confirm this source is the intended one.
The tool records source hashes for replay; hashes do not prove approval, freshness,
identity, or correctness of the register itself.

The register cannot broaden the tool's actions. A configuration that attempts to
enable release, emailing, purchasing, or another consequential action is rejected.
The checker never connects to a live identity or business system.

## Outputs and evidence

`review.json` contains a deterministic machine-readable result; `report.html`
presents the same result as a static local report. Every exception records the
rule, observed/expected values, request source, and relevant register source.
Source row identifiers refer to CSV records (header is row 1), not necessarily
physical text lines when a quoted field spans lines. Register references use JSON
pointers. Keep both original input files alongside the report when reviewing.

`--fixture` labels both artifacts as a synthetic demonstration. Running a supplied
business export without that flag describes its provenance as user-supplied; it
does not certify customer status, permission, or engineering approval.

The core applies `BLOCKED` before `HOLD` before `READY_FOR_HUMAN_REVIEW` when a row
has multiple issues. Keep every finding, including lower-priority findings.

## Failure behavior

Malformed headers, malformed files, invalid register structure, size/row limits,
and an existing output directory cause a nonzero exit without a completed output
bundle. Row-level business exceptions are valid results and remain visible in a
successful batch. Correct the input in a new file; preserve the original record.

The output directory must be new and its parent must already exist. Exit 0 means
the review completed, even if some rows are held or blocked. Exit 2 means an
input, configuration, path, or ordinary I/O failure.

The canonical verifier exercises the declared boundary cases. It is not a claim
of comprehensive security assurance or native validation on every platform.
