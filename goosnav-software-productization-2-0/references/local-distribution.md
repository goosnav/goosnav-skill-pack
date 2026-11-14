# Local distribution

## The customer artifact

The default deliverable is an extracted folder with an obvious launch action, a
prebuilt browser app, and no customer dependency-install/build step. Example:

```text
Product/
  Open Product.command           macOS script dispatches to the matching launcher
  Open Product.cmd               Windows convenience entry point
  Open Product.sh                Linux convenience entry point
  Open Product — Windows x64.exe  direct native launch, if x64 is claimed
  Open Product — macOS.app/       direct native launch, if macOS is claimed
  launcher/                      other claimed architecture binaries and metadata
  app/                           exact static build also used by the web host
  README.txt                     recommended launcher, data, stop/recovery, help
  LICENSE.txt
  THIRD-PARTY-NOTICES.txt
  checksums.sha256
```

Adapt names and targets to the release contract. Use separate named downloads if
one universal archive causes more confusion. Do not include empty/fake platform
launchers or call a renamed shell script an `.exe`/`.app`/`.AppImage`. Do not claim
an architecture merely because a compiler can emit it. A `.ps1` can support Windows
maintenance, but should not require customers to change execution policy globally.

Keep the root free of developer tooling, `node_modules`, tests, temporary builds,
private specs, customer files, logs, credentials, and install caches. Assemble from
an explicit allowlist and inspect the extracted final ZIP, not only the staging
folder. Preserve executable permissions and platform bundle structure.

## One launch protocol

Prefer a small native static-server launcher with no runtime prerequisites. A
standard-library Go implementation is one practical choice, not a compulsory
rewrite of a working launcher. A pinned bundled runtime is acceptable if the
result is self-contained and meets the target matrix. A managed first-run download
must be explicitly selected and honestly described; it cannot count as a fully
offline first launch. Never use an unverified download-and-execute fallback.

Platform scripts only locate the matching launcher, pass explicit arguments, and
surface errors. Share the actual startup, server, and lifecycle code. Resolve paths
from the launcher/package location, not the working directory. Handle spaces and
Unicode safely; do not interpolate paths into shell command strings.

The launcher must:

1. Validate required adjacent files and its OS/architecture.
2. Resolve its own runtime-state/log directory outside the release payload.
3. Acquire an owned instance lock, check existing-instance identity, and either
   reopen the healthy app or bind the documented stable loopback origin.
4. Serve only the approved static root and required read-only readiness metadata.
5. Wait until the actual app entry and required headers are available.
6. Open the default browser to the app, or show a copyable URL and a readable
   browser-launch failure. A background server alone is not a successful GUI launch.
7. Keep the process lifetime understandable and preserve work across relaunch.
8. Stop and clean only its own processes/locks when requested or when startup fails.

Preserve launcher-image hashes across frontend-only releases when its protocol and
product identity are unchanged. Rebuild when server behavior, target, metadata,
icon, runtime, or signing changes. Do not force a risky launcher reuse merely to
keep a hash stable.

## Static-serving boundary

Bind `127.0.0.1`, never all network interfaces by default. Validate Host against the
chosen loopback origin. Serve only contained normalized paths; reject traversal,
symlink escape, directory listings, and methods that would mutate files. Do not
serve `.git`, source secrets, the parent folder, or arbitrary filesystem paths.
Use correct MIME for modules, workers, WASM, fonts, and media; implement ranges when
the app's media paths need them. Missing assets must not become an HTML fallback.

Apply the app's actual isolation/cache headers consistently. Do not ship Vite's
development or preview server as the consumer production host. A narrow readiness
response may expose product/protocol/build identity; it must not expose secrets
or be treated as proof that an unrelated process is owned by this launcher.

There is no local database/API/business server in the default static architecture.
If a shutdown endpoint is added, it is a real state-changing boundary: authenticate
it locally and enforce origin checks. Prefer launcher/native controls or a clear
terminal stop command when that avoids adding an app API. Do not add fake browser
window exit chrome. Closing one browser tab is not permission to kill work in
another tab; never kill an arbitrary PID just because it occupies the desired port.

Keep the host and port stable as described in shared architecture. Persisted port
state, locks, and logs are launcher data; browser projects/recovery remain in the
browser or files explicitly saved by the user. A read-only extracted app folder
must remain usable. Updating the app folder must not wipe user data.

## Trust prompts and failure behavior

State signing/notarization status honestly. Test OS trust/execution behavior using
the downloaded/extracted artifact on each claimed target. Do not tell users to
disable Gatekeeper, SmartScreen, antivirus, or system policy globally. Add signing,
notarization, installers, or a different packaging format when the target customer
needs them; they do not imply that accounts or payments are required.

Report an actionable error for missing/corrupt assets, wrong architecture, an
occupied origin, permission/disk issues, launch lock contention, readiness timeout,
or failure to open the browser. Leave the message visible and give a real recovery
step and log location. Avoid raw stack traces as the only customer-facing output.
Log no project content or credentials by default. Retry only transient failures,
with a bounded policy; do not loop forever or hide failed integrity checks.

## Target-system evidence

For each claimed OS/architecture, extract the archive as an ordinary user without
developer tools. Use the actual script and native launch entry points. Verify:

- browser opens the real app; edit/save/export/reopen succeeds;
- first launch offline succeeds if promised; second launch reuses the app safely;
- spaces/Unicode, an arbitrary working directory, and a read-only payload work;
- stable-origin recovery survives restart and frontend-only update;
- a port collision, stale lock, corrupt payload, and browser-open failure are visible;
- stop/relaunch does not orphan owned processes, delete work, or kill another app;
- archive contents, permissions, native file types, notices, and hashes are correct.

Record any unavailable OS or architecture as UNTESTED. Build success on Linux does
not prove macOS double-click behavior or Windows security prompts. Do not describe
the original Paint source launchers as evidence for a completed universal package.
