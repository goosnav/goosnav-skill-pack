# Technical intake review: one useful slice

**Synthetic demonstration. Proposed adaptation offer; no customers or commercial
results are claimed.**

## Business problem

A technical-service or general-purpose fabrication team may receive requests
whose part numbers, revisions, specifications, or quantities do not agree with
its reference records. The person preparing the work needs a traceable exception
list before deciding what to clarify. This starter checks explicit structured
fields and makes that list. Whether the work is frequent or costly enough to
justify buying an adaptation must be established with the actual workflow owner.

## Realistic example input

Read [the fictional brief](../assets/example-input.md). The request is:

> Review this batch against our reference register. Show valid requests, stale
> revisions, missing specifications, unknown parts, and invalid quantities.
> Preserve request IDs and sources. Do not release work or contact anyone.

Use [demo-input.csv](../assets/demo-input.csv) and
[demo-register.json](../assets/demo-register.json). These are invented general-purpose
parts and requests; they contain no customer files, engineering drawings, or
personal contact data. One row contains instruction-like notes to show that notes
remain data.

## Expected output

The eight-row fixture should produce **three ready-for-human-review rows, four
held rows, and one blocked row**. Matching input becomes ready for a human;
revision mismatch, absent specification, unknown part, and invalid quantity
become exceptions. A request to release production is blocked. Instruction-like
notes cannot change rules or grant approval.

Each finding points to the request record and the applicable register value.
The JSON export and static HTML report are two views of the same result. Neither
is a released work order. The exact row outcomes are fixed in
[expected-review.json](../assets/expected-review.json).

## Reproduce the proof

Prerequisite: Python 3.10 or later. No third-party Python packages, API key,
hosted service, or model call is required. From the skill directory:

```bash
python3 scripts/verify_demo.py
python3 scripts/review_intake.py --input assets/demo-input.csv --reference assets/demo-register.json --out-dir demo-output --fixture
```

Use a new output directory for each run. Open `demo-output/report.html` locally;
inspect `demo-output/review.json` for exact values and source hashes. The verifier
runs in temporary directories, compares against independently specified expected
outcomes, changes an input to ensure results are not canned, and exercises
malformed inputs, duplicate IDs, action boundaries, and output preservation.

Technical acceptance requires the golden results, source references, output
parity, deterministic rerun, and every critical action-boundary case to pass.
An unrun test remains unrun. This proves a bounded local checker, not live
business integration, engineering judgment, an LLM's reliability, saved hours,
or paying demand.

## One proposed paid adaptation

**Technical Intake Adaptation Pilot — $1,000 fixed, subject to an agreed scope.**

For one company, Goosnav Labs would map one request CSV export and one approved
reference-register CSV export into this local review workflow. The proposal
includes up to eight agreed deterministic checks, a customer-approved acceptance
set of up to 100 rows, source-referenced HTML/JSON output, source/configuration and
operating instructions, one installation on a pre-agreed machine, one revision
within the accepted schema/rules, and a 30-minute handoff. Platform feasibility
must be confirmed before a quote is accepted.

Proposed timing is five business days after usable inputs and an agreed start
date; capacity is one pilot at a time. Proposed payment is $250 after written
scope agreement and $750 on explicit acceptance. Fourteen days of asynchronous
support are included, capped at one founder hour. Additional work needs a new
agreement. These terms are a proposal, not an active checkout or a commitment.

The buyer must own or be authorized to provide the samples, identify the register
owner and reviewer, and agree the expected results. Source data stays on the
agreed machine; any transfer to Labs requires an explicitly agreed private route.
No samples or buyer details belong in this public repository. Delete working
copies supplied to Labs within 14 days of acceptance unless another retention
period is agreed; the buyer keeps its source and deliverables.

Excluded: OCR, PDF/CAD interpretation, engineering or quality approval, ERP
write-back, live inbox connectors, automated quoting or production release,
customer messaging, multiple schemas, hosting, ongoing monitoring, and unlimited
support. The free starter does not establish these capabilities. Payment would
buy bounded company-specific implementation and handoff, not a license to use
this starter.

**Proposed next step:** tell Labs which export you check, its approximate weekly
volume, and who owns the reference register. Do not send confidential records in
a public issue. Confirm fit and a private sample route before transferring data.

## Provenance and scope

This starter was newly written for a narrow technical-intake example using the
working-slice and reproducible-proof principles of
[Goosnav MVP Delivery](https://github.com/goosnav/goosnav-skill-pack/blob/d49bc78941c99f4b8a7ce89d097b7ea51b0fa2c8/goosnav-mvp-delivery/SKILL.md).
The original method and other skill directories retain their own licenses.
The license in this starter directory covers only this directory's new files.
No customer testimonial, measured ROI, or autonomous-employee claim accompanies
the example.
