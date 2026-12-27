# Shared architecture, files, and offline behavior

## Keep environment details at the edges

Use one domain core and command model with explicit inputs, outputs, errors, and
versioned project data. UI-free logic should be testable without a browser. Browser
APIs, engines, file access, persistence, and worker messaging live behind useful
boundaries. Do not add interfaces with no current use merely to anticipate SaaS.

Default first-release computation to the browser. Heavy engines belong in workers
so they do not block interaction; validate results and expose cancellation/failure.
Test a real feature/export early before committing to a large WASM dependency.
Record redistribution terms and notices for engines, codecs, fonts, and icons.

If an existing required capability depends on privileged local processes or remote
services, identify the mismatch. Do not claim it works on static hosting or sneak
a local-only business API into the shared build. Implement an authorized browser
equivalent, explicitly limit the claimed feature, or obtain the missing scope
decision. Provider credentials never belong in static JavaScript or frontend env.

A useful layout, adapted to the repository rather than imposed verbatim:

```text
src/core/             domain rules and project codecs
src/app/              application commands and state coordination
src/browser/          UI, file/storage adapters, workers
public/               bundled assets and host header rules
launcher/             static-server source and thin platform entry files
scripts/              reproducible build, package, and verification commands
tests/                fixtures, goldens, integration and browser journeys
docs/                 customer instructions and public build/release contract
dist/                 generated, frozen static output
release/              generated local archives and checksums
```

Nothing in the open app needs user accounts, roles, a plan column, a fake identity,
an always-allow entitlement adapter, licensing hooks, or payment environment fields.
Do not mistake speculative commercial infrastructure for modularity.

## One artifact, two consumers

Produce the frontend once from a locked clean build, inventory every file with
relative path, size, and digest, then use those bytes for both shells. A single-file build can ship byte-for-byte as `Open.html`. For a bundled server, the launcher
serves an adjacent replaceable `app/` payload; avoid embedding the changing frontend
inside each executable. Hosting configuration may live outside the tree, but it
must not change the app's behavior or insert another copy of the UI.

Keep bootstrap HTML, workers, imports, WASM paths, fonts, icons, and runtime data
independent of a developer filesystem and hard-coded production origin. Decide
whether root-only hosting is acceptable; if promising a subpath deployment, test it.
Do not regenerate a changing bundle while another check consumes the candidate.

For a single-file build use the [portable HTML check](local-distribution.md#portable-html). For a served payload the release audit helper verifies exact trees and a selected per-file limit:

```sh
python3 path/to/skill/scripts/audit_static_build.py \
  --web dist --local-web release/Product/app \
  --max-asset-bytes 26214400 --report release/static-audit.json
```

The numeric example matches the Cloudflare Pages limit checked in the hosting
reference; verify the current chosen host's limit before using it. A pass proves
byte parity and size only. It does not prove MIME/headers, licenses, launchability,
offline completion, absence of secrets, or deployment.

## Portable projects and origin-scoped data

Document a versioned editable project format. Bound and validate imported data,
preserve supported editing state, reject unsupported versions readably, and keep
migrations reversible where practical. Save exported work without silently
flattening or replacing the native project. Reuse the browser's filesystem API
when available, with explicit download/upload fallbacks.

Browser recovery is tied to origin: scheme, host, and port. `localhost` and
`127.0.0.1` differ, as do two ports or the hosted domain. Local and hosted editions
share file formats, not magically shared IndexedDB, permissions, or file handles.
Tell users how to move a project between them. Do not introduce accounts or sync
to hide that difference in the open release.

For direct HTML opening, rely on explicit portable files and test actual browser behavior. If stable origin storage is required, use the bundled launcher. Keep a stable local origin across launches and app updates. Choose a fixed product
port or persist a first successful bound port. Reuse a verified owned instance;
on collision, do not silently switch ports and make existing recovery look lost.
Offer readable recovery and an explicit change/migration path. Bind atomically
instead of probing/releasing a port and racing to reuse it.

Track document revision, recovery revision, and successfully saved revision
separately. Flush pending fields before Save/export; validation failures stop the
write. A late save cannot mark a newer edit saved. Restore the latest valid data,
not an older recovery record over a newer saved project. Test storage-denied and
quota failures with an independent saved-file oracle.

## Offline installation and safe updates

Distinguish these claims:

- A bundled local release can run on its first launch without network access.
- A hosted app can run offline after a verified first installation/load.
- A warm open tab still working says little about either claim.

Ship required assets locally. If offline use is promised, enumerate lazy engines,
workers, WASM, fonts, icons, language libraries, and other essential assets, not
only the initial HTML/JS. Show offline-ready only after the needed asset set is
verified. Do not silently count a CDN fetch as offline availability.

Version caches as complete sets. Do not replace the working version with a partial
download, wrong MIME/status, missing asset, or incompatible cache record. Preserve
the last good version, make failure/retry visible, and handle eviction. Keep live
responses and service-worker responses consistent for isolation and content type.
Unknown JavaScript/WASM paths must fail, not return the app's HTML page.

Apply an update without destroying unsaved edits, including multiple tabs. Coordinate
readiness with active documents; do not force reload or unconditional worker takeover
mid-edit. Use an ordinary save/reopen path and test rejected updates, a dirty-tab
cancel, unresponsive tabs, and recovery after browser restart as relevant.

Cold-test using a disposable browser profile: install, close the whole browser,
disable network/stop the local test server, relaunch at the same origin, first-use
an engine that was not warmed, edit, save, reopen, and export. Then test an update
and failed update. Record the actual browser version and preserve any failed result
when trying another browser. Offline support does not guarantee browser storage
can never be cleared; native files remain the user's portable copy.
