# Local distribution

## The first click

A user should be able to extract a download and double-click **one obvious item**. Lead the download page and short start card with that item, what opens, where work goes and how to quit. Link a verified hosted app when available. Separate developer setup, build commands and support diagnostics. Never make a source archive the recommended download without the same cold-start proof.

Choose the simplest delivery that actually does the job. Test the hardest operation early with the network disconnected when local operation is expected.

| Need | Deliver |
| --- | --- |
| Online use | A verified HTTPS link to the real app. Keep the local route when promised. |
| Everything works from a file | One self-contained `Open.html` with real controls and portable file import/export. |
| A stable origin, module graph, HTTP headers, workers, WASM or local services that fail from disk | A prebuilt GUI with a bundled launcher serving the same build on loopback. Include required engines and data. |
| An unavoidable first-use component | A graphical setup step inside an already runnable app. Make optional capabilities skippable and keep the base workflow available. |

## Two roots, four alternatives

In **both the target project root and the extracted customer root**, keep these actual launch files alongside the normal GUI route. A script inside a bundle, a build command, a link to a file in another checkout or a group buried in `scripts/` does not count.

| File | Behavior |
| --- | --- |
| `run.sh` | POSIX shell on macOS and Linux. Run directly and via `sh` from a different directory. It must work even if `run.command` is missing. |
| `run.command` | Finder-compatible Mac alternative. May delegate to the neighboring shell file. No Terminal input or running server tied to Terminal. |
| `run.cmd` | Open the Windows GUI directly, including when PowerShell scripts are restricted. Quote the full path relative to `%~dp0`. |
| `run.ps1` | Resolve from `$PSScriptRoot` and use literal paths. No policy changes. Sign for the intended distribution if needed. |

Use executable LF scripts with valid shebangs on Unix. Preserve execute bits in Git, the ZIP and extraction. Test spaces, Unicode, shell punctuation and a different working directory. Keep one launch implementation behind the alternatives. A convenience script may briefly show its interpreter. The primary click must never open a console, and no path may require a typed command or a terminal left running. Keep any needed contributor workflow under a clearly separate development entry point.

Default to the full desktop set. Do not infer Mac-only scope from the developer machine. If a user explicitly limits platforms or asks for separate downloads, document exceptions. Keep all four in the project and common distribution, test applicable routes against each real payload, and never ship dummy launchers for unsupported targets.

## Portable HTML

Use only if **the complete product** can be built as one standalone HTML document. Inline the required code, styles and assets in the production build. Verify local file access, import, export and restart in every target browser. Do not rely on storage under `file:` for recovery. A hosted preview, CDN cache, mock inference or a redirect to a site cannot pass the local test. Use the bundled route if functionality depends on an origin or another process.

The following commands are for the **agent or CI** with Python 3.10+, never the customer. Let `tool` point to [local_release.py](../scripts/local_release.py) in the installed skill. Run at the project root. Use the product's actual license and notices. The input directory must hold only the frozen `index.html`. The packager is not a bundler.

```sh
python3 "$tool" package --project . --web dist --zip release/Sketch.zip \
  --license LICENSE.txt --notices THIRD-PARTY-NOTICES.txt --guide docs/first-task.txt
```

Use the optional UTF-8 guide to give short, product-specific instructions for the first action, save, reopen and recovery. Keep all commands in developer documentation.

This creates missing root launchers and `Open.html`, copies the exact web page bytes into the download, and adds a short start card, notices and checksums. It refuses conflicting project files or an existing ZIP. Preserve custom work. For repeatable releases, have the build refresh only its own generated `Open.html` from the frozen entry and choose a fresh archive path. Ensure a source handoff actually includes its runnable entry. Never ship the build tool as a runtime requirement.

Extract the finished ZIP with the target's ordinary extractor away from the source. Point `--package` to that actual folder. Make this a failing step of the project release verifier, followed by [runtime checks](verification-and-release.md#first-run-evidence).

```sh
python3 "$tool" check --project . --package "/path/to/extracted/Sketch" --web dist
```

The portable check compares the four [starter scripts](../assets/browser/run.sh) and page bytes at both roots. It also checks the extracted inventory, notices and internal checksums. Compare the ZIP digest to your release record independently. It catches some obvious external loads. It cannot infer dynamic fetches, browser compatibility or real behavior. Test them. Do not remove assets to make the check pass.

## Bundled launcher

For an app that needs HTTP or local computation, prepare one convenient folder. Example for a universal build:

```text
Sketch/
  Sketch.app/       Sketch.exe       Sketch        graphical entry points
  run.sh            run.command      run.cmd       run.ps1
  app/              frozen web files
  launcher/         bundled engines and platform support files
  START HERE.txt    LICENSE.txt      THIRD-PARTY-NOTICES.txt
  checksums.sha256
```

Build and include the actual native GUI for each target. For macOS start the signed app bundle via Launch Services. For Windows start the GUI executable independently of PowerShell. For Linux launch the matching executable or desktop package. Scripts in both roots should dispatch to those GUIs. A native window that starts a Terminal document, or a renamed script, fails. Avoid a second desktop UI for the product itself.

Use the native checker and [payload audit](../scripts/audit_static_build.py) on the extracted universal package. Arguments after `--native` are the actual top-level macOS, Windows and Linux GUI names, in that order.

```sh
python3 "$tool" check --project . --package "$extracted" --native Sketch.app Sketch.exe Sketch
python3 "$skill/scripts/audit_static_build.py" --web dist --local-web "$extracted/app"
```

Here `skill` is the 2.0 skill directory. The check inspects roots, common bootstrap mistakes and basic binary headers. Follow each dispatcher through its child processes and verify dependencies and signatures separately. For signed custom scripts, split downloads or another native format, adapt equivalent automated layout and payload tests to the actual distribution and keep the same first-click checks. Never silence a failed check.

## One launch protocol for bundled hosts

Prefer a small native static host. If the project already needs a local engine, include its redistributable, pinned runtime, libraries and models for the right OS and CPU. Verify from an isolated location without global Python, Node, package managers, developer toolchains, virtual environments, external model caches, keys or hard-coded user paths. Make optional online integrations opt-in. Never replace required local processing with an upload.

Launch the child directly with an argument array, never a shell assembled from paths. Own its logs and lifecycle in the GUI. Use an application window, status item or tray action for Open, Retry and Quit. Do not depend on closing Terminal or pressing Control-C. Keep build tools and privileged operations out of the runtime.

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
it locally and enforce origin checks. Prefer native launcher controls for shutdown. Do not add fake browser
window exit chrome. Closing one browser tab is not permission to kill work in
another tab; never kill an arbitrary PID just because it occupies the desired port.

Keep the host and port stable as described in shared architecture. Persisted port
state, locks, and logs are launcher data; browser projects/recovery remain in the
browser or files explicitly saved by the user. A read-only extracted app folder
must remain usable. Updating the app folder must not wipe user data.

## When setup is unavoidable

Implement the wizard, including its error paths, as part of the product. It must start **before** the component it installs. A Python-based setup dialog that requires the missing interpreter cannot help. Prefer no wizard when bundling solves the problem.

1. Detect missing or incompatible components and available space. Skip setup entirely when ready. Use a trusted native window or an already functional browser UI backed by a bundled helper for local installs. A plain webpage cannot install system components silently.
2. State the component, purpose, size, network need and destination in plain language. Offer **Set up** and **Cancel**, plus **Skip** for optional extras. Never require a package manager, terminal, administrator password, API key or system-wide change to reach the default workflow.
3. After consent, stage files in an app-owned per-user directory. Use a pinned source and verify a trusted signature or expected digest before activation. Show progress and cancellation. Keep the last good version intact. Clean up just this attempt on failure. A required first-use download rules out an offline-first claim.
4. Verify readiness with a real operation. Open the app automatically, remember success and skip the wizard on relaunch. On failure, keep a readable dialog open with specific recovery such as **Retry**, **Choose folder**, **Use browser version** when equivalent, or **Close**. Diagnostics are optional. Do not send the user to a shell.

Test missing files, cancellation, interrupted download, integrity failure, insufficient space, a denied destination, successful retry and repeat launch without another download. If a requirement truly needs elevation, stop the consumer release claim and design a per-user or web alternative. Report any real deployment constraint.

## Trust and recovery

Test what the user downloads via the intended channel with normal protections and download metadata intact. An OS confirmation of a known publisher differs from a refusal or an override.

- For direct macOS native distribution, sign the final nested code and bundle with Developer ID, notarize, staple where supported and validate the downloaded artifact through Finder with Gatekeeper enabled. Local ad hoc signing or a successful build alone is insufficient.
- On Windows sign the distribution as appropriate, check the publisher and test Explorer, SmartScreen and actual script policy. Signing alone cannot guarantee reputation. Keep GUI and CMD independent of PowerShell. On Linux verify file associations, executable modes and desktop behavior on the claimed distributions.
- Never instruct users to remove quarantine, bypass warnings, relax execution policy, disable antivirus, run as administrator or grant broad permissions. A blocked launch is a failed path even when a manual override succeeds. Missing signing or test access leaves that target blocked or untested. A wizard cannot run before the OS allows its host to start. Offer a verified web or portable alternative where possible.

See [platform guidance](sources.md#first-launch-on-a-second-computer). For corrupt or missing files, wrong architecture, occupied ports, a stale lock, readiness timeout or browser failure, keep recovery visible. Offer a safe retry, an ordinary redownload or a clickable local URL for a healthy instance. Bound retries and keep secrets and artwork out of diagnostics.

## Target-system evidence

For the bundled path on each claimed OS/architecture, extract the archive as an ordinary user without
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
