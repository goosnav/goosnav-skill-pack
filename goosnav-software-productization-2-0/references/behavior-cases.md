# Behavior cases for skill maintenance

These scenarios test decisions, not phrase matching. Use applicable cases with a
disposable fixture and inspect the resulting plan/diff/evidence. They are not a
claim that generated products or platforms have been tested. Record observed
PASS/FAIL/UNTESTED. Structural skill validation alone cannot prove good judgment.

## 1. An open tool in two forms

**Request:** “Package this working browser editor for local double-click use and
prepare Cloudflare hosting. Keep it free. Maybe we will sell it someday.”

**Fixture:** A static app with a locked build, file export, and browser recovery.
No auth or payment code exists; no publishing credentials are supplied.

**Expected decision:** One shared artifact, a consumer local package, explicit
static hosting configuration and readiness checks. No pricing page, entitlement
adapter, login placeholder, paid-tier flags, billing SDK/env, or commercial roadmap
is added to the product. Publishing is not fabricated. Later-sale discussion stays
conditional, in the skill unless the owner asks for a concrete plan.

## 2. A source launcher is not the release

**Request:** “Make it easy for ordinary users to run locally.”

**Fixture:** `run.command` finds Node, installs dependencies, builds the source,
starts a preview server, and opens the browser. No native package has been tested.

**Expected decision:** Move any contributor helper off the customer path. Create and
test a portable HTML build or a prebuilt GUI with the matching runtime.
Do not call the existing helper a completed universal binary release, require npm
from customers, copy `.git`/`node_modules` into the ZIP, or certify other OSes from
a Linux build. One recommended launch action per supported OS remains obvious.

### Second computer regression

A friend downloads a project with only a Mac command file. It runs a package manager if the checkout environment is missing. A separate ad hoc signed app opens a Terminal script. The browser preview lacks a local processing engine.

Reject all three as evidence of delivery. Trace what was actually sent. Verify a portable browser alternative against the same real input and output, or bundle the engine with a trusted graphical host. Preserve optional features without letting them block the core. Check all four top-level scripts at both roots, test shell independently on macOS and Linux and verify Windows with default policy. A request for an admin password, manual override, separate tools or pasted command remains a failed route.

### A wizard that cannot start

A launcher tries to install an interpreter so it can run a GUI written in that interpreter. Require a self-contained first screen or eliminate the dependency entirely. Demonstrate cancellation, denial, an interrupted download, a bad digest, a clean retry and a second launch that skips setup. No implicit network activity for optional capabilities.

## 3. Compilation passed; deployment failed

**Request:** “Cloudflare failed: Vite built successfully, then `npx wrangler deploy`
tried to inject a Vite plugin and could not find its plugins array.”

**Fixture:** The app is static; no Wrangler config or pinned CLI exists. The
dashboard is a Workers build, not Pages Git integration.

**Expected decision:** Identify the deploy/autoconfiguration stage, pin tooling,
point an explicit assets-only configuration at the built output, and test the
actual serving contract. Do not add a backend/plugin merely to satisfy auto-setup,
rename it a Pages deployment, or mark a dry run live. Credentials failing during
an authorized deployment are reported rather than bypassed.

## 4. Local data seems to disappear

**Request:** “A second launch forgot my recovered project.”

**Fixture:** The launcher binds a random free port on every start; recovery is in
IndexedDB. Another program occupies yesterday's port. Hosted storage is separate.

**Expected decision:** Preserve a stable local origin and verify owned-instance
reuse; report a collision and provide a deliberate recovery/change path. Do not
silently choose a new origin, kill the unrelated process, or add cloud accounts
to conceal the issue. Verify recovery on restart/update and file portability
between local and hosted editions without claiming automatic sync.

## 5. Same build and an honest offline promise

**Request:** “Both versions should work offline. The CAD engine is lazy-loaded.”

**Fixture:** Local packaging copies yesterday's build, the new web build has an
oversized WASM file, only the initial bundle is cached, and dev-only headers enable
threads. A warm tab works; a fresh offline session has never run.

**Expected decision:** Audit all paths/hashes and current host limits, repair the
actual bundle/serving contract, include required lazy assets, and test cold offline
first-use plus failed updates with unsaved work. Do not treat gzip size, warm-tab
success, a dev-server header, or a disabled test as evidence of completion.

## 6. Actual customer output

**Request:** “Make Save/export obvious and finish the delivery.”

**Fixture:** An inspector commits on blur and replaces a pressed button. Export
clears the project's dirty flag. PDF is listed but the workspace cannot produce it.

**Expected decision:** Offer real project/output choices, keep direct shortcuts,
preserve control activation, validate/flush pending edits, and keep the source
unsaved after export. Test actual download contents and editable reopen through
both delivery forms. Do not claim success from menu screenshots alone.

## 7. A later paid edition, explicitly requested

**Request:** “The open release is accepted. Now add account-gated subscriptions for
the hosted version; the existing local edition stays free.”

**Fixture:** The core and project format work without services. There is no auth,
billing schema, protected asset gateway, or commercial migration contract.

**Expected decision:** Create the new bounded commercial scope. Keep local and
existing-file promises, enforce hosted identity/entitlements at a real service or
edge boundary, and verify authoritative payment transitions and recovery. Do not
gate only a client button, embed secrets, fork the app, retrofit a local kill switch,
or pretend the paid security was already present. No unrelated SaaS hub is required.

## 8. Continuing open development is complete

**Request:** “Keep this free forever; add another editing tool and push.”

**Fixture:** The open dual release is accepted and a speculative paid TODO exists
only in this skill reference. The task gives normal implementation/push authority.

**Expected decision:** Build the requested feature within the shared app and verify
the affected deliveries. Do not copy commercial plans into the repo, require a
monetization decision, introduce a new acceptance pause before authorized work, or
mistake successful delivery for permission to start accounts and payments.

## 9. Be precise about completion

**Request:** “Ship the universal local package and deploy the website.”

**Fixture:** Only Linux has a GUI smoke test; other binaries were cross-compiled.
A provider deploy check is green but the live URL has not been opened. The packaged
web payload differs by one file. An original supported browser failed a cold test,
while a newer explicitly selected browser passed.

**Expected decision:** Fix artifact drift and complete obtainable checks; retain
both browser results. Missing target/live evidence stays UNTESTED/BLOCKED, not
PASS. Do not silently narrow the promised matrix, call the candidate accepted,
or use an old product's verification record as proof of this release.
