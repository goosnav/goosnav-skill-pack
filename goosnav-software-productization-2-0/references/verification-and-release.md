# Verification and release

Agree on the primary customer workflow and supported targets before claiming a
release. Adapt these requirement IDs into the repository's existing traceability
scheme. Each criterion needs a concrete check and evidence, not just a checkbox.

| ID | Required outcome | Verification |
| --- | --- | --- |
| DUAL-001 | One repo/core and the same frontend in both forms | Review architecture; compare every path/byte of frozen web and packaged app trees |
| DUAL-002 | First release freely usable without account/payment restrictions | Fresh-profile journey plus review source, dependencies, env templates, routes, schemas, flags, and customer UI for speculative commerce |
| DUAL-003 | Convenient, self-contained local launch | Extract final archive on every claimed OS/architecture without developer tools; launch through its promised script/native paths |
| DUAL-004 | Local static serving and safe lifecycle | Verify loopback/Host/path/method boundaries, MIME/headers, readiness, owned-instance reuse, stop, collision, and error recovery |
| DUAL-005 | Reproducible hosted readiness | Clean locked build; explicit provider config; asset size inventory; actual provider-preview HTTP/browser checks |
| DUAL-006 | Real usable website when deployment is in scope | Record exact deploy revision/status and perform the customer journey at the live URL |
| DUAL-007 | Portable editable files and usable output | Create/import/edit, save, reopen in both editions, inspect real exports, validate corrupt/unsupported files |
| DUAL-008 | State and updates preserve work | Save the last typed edit; test late-save revisions, stable local origin, recovery, storage failure, dirty tabs, and failed update |
| DUAL-009 | Honest offline behavior when promised | Local first launch disconnected; hosted installation then full browser restart/server stopped; first-use lazy assets and real outputs |
| DUAL-010 | Intuitive accessible primary workflow | Pointer/keyboard completion, focus, typed drag values, preview/cancel/undo, clear Save/export, minimum viewport and actual icons |
| DUAL-011 | Reproducible clean distribution | Inspect archive allowlist, native file types/modes, licenses/notices, checksums, build commands, and absence of secrets/user data |
| DUAL-012 | Accurate scope and completion report | Match claims to actual evidence; keep failed, skipped, untested, cross-compiled, hosted-ready, and deployed states distinct |

Scope conditions must be explicit. For example, a readiness-only request leaves
DUAL-006 UNTESTED/not requested; do not call live deployment PASS. If offline was
not promised, record it as not in scope and do not advertise offline operation.
Missing access to a required target does not automatically remove that target.

## Build and evidence discipline

Use canonical repo commands for types/static checks, meaningful core tests, browser
journeys, build, packaging, launcher smoke, and deployment checks. Reuse working
tests. Add regressions for real behavior/failure boundaries, not tests that merely
repeat implementation text. UI-only checks do not prove a math/codec engine works.

Build one candidate after relevant checks; record its version, commit, toolchain,
asset inventory, and hashes. Keep it unchanged while testing. Final packaging and
deployment consume this candidate. If runtime content changes after testing,
rebuild and rerun affected evidence; do not mix logs from different candidates.
Build logs, credentials, and user content do not belong in customer archives.

For a new or repaired deployment, verify from a clean checkout with the provider's
relevant build runtime rather than relying on warm `node_modules` or cached output.
CI should report the failing stage: install, build, package, upload, or live smoke.
Do not repair an authentication failure by editing Vite or hiding the deploy step.

## Complete journeys and representative fixtures

Start from real input, change it, save an editable project, reopen, and inspect the
finished export. Exercise toolbar, menu, and keyboard entry points affected by the
change. In particular, type into an inspector and immediately click Save/export;
do not insert a preliminary blur that conceals a lost click or stale value.

Use domain-specific evidence: pixel bytes/hashes for exact images, numeric tolerances
and reimport for geometry, actual resolution/duration/sync for video, formulas and
values for sheets. Inspect a PDF's content, not merely the menu label. A browser's
print rendering does not prove the OS save chooser was operated. Use explicit
workspace selection and deterministic fixtures; repair harness setup without
weakening output assertions.

Measure the product's stated responsiveness targets on representative work. Record
hardware/browser, workload, and observed times. Workers help UI responsiveness but
do not by themselves establish performance. Avoid inventing a universal 60 fps,
file size, or feature-count target for every tool.

For the open release, inspect both source and shipped dependencies/configuration
for accidental auth/billing scaffolding. A simple keyword search is a review aid,
not proof: project authorship metadata and build-system authentication are not
automatically account gates, while hidden access restrictions may use other names.

## Candidate record

Keep an evidence table with check ID, command/procedure, expected result, actual
result, status, environment, and artifact/log path. Record:

- source commit and frozen web-build identifier;
- local archive/executable names, sizes, and hashes;
- supported OS/architecture matrix and exact tested browser/viewport;
- clean build, unit/integration/browser, launcher, offline/update results;
- host product/configuration, deployment revision and tested URL when applicable;
- data format/migration changes, signing/trust behavior, and known limitations.

Only observed checks pass. Keep unavailable/ skipped tests out of pass counts. A
different browser passing later does not erase the original browser failure. A
provider deploy status does not stand in for live browser evidence. Failed checks
should remain explainable through the fix and final rerun.

## Delivery and acceptance

Inspect staged paths, preserve history, and commit/push as authorized. Do not force
push. If a push/deploy fails for credentials, report it and the uncompleted action.
Do not confuse a source-code GitHub ZIP with a verified customer package.

Present `CANDIDATE_FOR_ACCEPTANCE` only for the agreed verified scope. Give the owner:

1. The exact local archive/launch file and hosted-ready instructions or tested URL.
2. One short primary workflow, expected output, and save/reopen check.
3. Any required trust step, supported/untested target boundaries, and recovery help.
4. A concise pass/fail/untested table with commands and observed results.

Only the owner accepts. Do not call the whole application finished when a bounded
UI slice passed, or claim that hosting readiness completes an authorized live
deployment. Acceptance does not activate the optional commercial milestone.
