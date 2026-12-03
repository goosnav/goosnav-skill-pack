---
name: goosnav-software-productization-2-0
description: "Productize a browser-first app as a free, openly accessible local application and hosted website from one repo and shared static build. Use for dual local/web delivery, double-click launchers, portable release archives, Cloudflare or other static hosting, offline readiness, and customer workflow verification. Add account/payment gating only in a separately requested later iteration; ship no dormant commercial restrictions in the open release."
---

# Goosnav Software Productization 2.0

Deliver one useful product in two convenient forms: open a website, or extract a
local package and launch it. The first release is free to use without an account.
Keep it open indefinitely unless the owner explicitly requests a different model.

This is the browser-first successor to the original Python-backed M1a protocol.
It is independently installable and does not require that skill's runtime,
launcher templates, later SaaS milestones, or proprietary-product defaults.
The display version is **2.0**; the installable name uses **2-0**.

## Product contract

1. **One repo, one app, two delivery forms.** Build the browser application once.
   Package and host the same versioned static assets; do not fork features or UI
   into a desktop implementation and a separate website.
2. **Useful immediately.** Website visitors and local users reach the actual tool,
   not a login page, installer puzzle, demo-only shell, or unfinished controls.
3. **Open first.** No signup requirement, pricing UI, paywall, trial timer, license
   activation, subscription SDK, dormant account schema, entitlement shim, premium
   feature flag, billing environment variables, or commercial TODO scaffolding.
4. **Prepare through ordinary boundaries.** Keep domain logic, UI, persistence,
   file handling, and environment adapters distinct. Those useful boundaries allow
   later changes without adding speculative access-control infrastructure now.
5. **Thin local launcher.** Resolve adjacent prebuilt assets, serve them on loopback,
   wait for readiness, and open the browser. No domain logic in the local server.
   Customers should not install Node, Python, a compiler, or build dependencies.
6. **Hosting is part of the first iteration.** Commit a reproducible static-host
   configuration and deployment instructions. Deploy when requested and authorized;
   distinguish deployment-ready, uploaded, and live-browser-verified results.
7. **The work belongs to the user.** Provide editable save/open, usable exports,
   recoverable state, and clear limitations. Preserve existing data and license
   terms; free access does not itself select a source-code license.
8. **Evidence before claims.** Verify the real local package and production web
   build. Cross-compilation, screenshots, and a green unit suite alone do not prove
   launchability, offline use, deployment, or customer readiness.

## Start with reconnaissance and a lean contract

Inspect repository instructions, Git state/history, current launch/build commands,
working flows, dependencies, data formats, browser/OS targets, and deployment state.
Preserve existing work; use a clean checkout when local changes are unrelated.
Do not convert an existing backend or paid product merely because this skill is
invoked. Identify what can actually run in the browser and surface any incompatible
requirement before claiming that a static build provides feature parity.

For product discovery, identify the moment someone would open this product again and the useful result they can take away on a quiet day. Use [4snav product decisions](references/4snav-product-decisions.md) when a feature list has grown faster than evidence of usefulness, or when integrating a new tool into an established workflow.

Record a small release contract with the target customer, main journey, supported
platforms/architectures, minimum viewport, data/recovery model, offline promise,
chosen host, required delivery evidence, and exact build/test/package commands.
Use existing specs or a lean ConOps/requirements/verification table when absent.
Give each requirement an ID and observable check. Keep the module map small and
distinguish UI-free CORE logic from browser/worker/file/launcher SHELL adapters.
Contract and verify bounded modules before expanding the assembly.

Keep useful architecture, build instructions, tests, and non-sensitive evidence in
the repo. Follow its existing documentation policy; do not blanket-ignore `dev/`
when builds or tests depend on it. Keep secrets, user files, caches, and private
notes out of both the repo and release. Ask only for missing decisions that affect
the outcome; existing user authorization remains valid.

## First milestone: M1 — Open dual release

Use `PLANNED → ACTIVE → CANDIDATE_FOR_ACCEPTANCE → USER_ACCEPTED`. Only the owner
sets `USER_ACCEPTED`. Passing a bounded module or slice does not accept the product.
Do not impose a new approval pause between already authorized slices or pushes.

Complete the two delivery forms in this milestone:

| Form | Required outcome |
| --- | --- |
| Local | Clear launch files and the matching native executables/runtime, prebuilt app, customer instructions, licenses, checksums, and target-system launch evidence |
| Hosted-ready | Reproducible static output, explicit provider configuration, clean-build and provider-preview checks, correct headers/routing, and deployment instructions |
| Live hosted, when included in the request | Successful deployment for the exact revision plus the customer journey at the actual URL |

Default to local packaging plus hosted readiness when the user asks to prepare a
product. If publishing is requested, live verification is part of completion.
Do not silently lower that scope because credentials or a target machine are
unavailable. Finish independent checks, report the specific blocker, and keep
missing evidence UNTESTED/BLOCKED. Never invent a URL or mark a dry run deployed.

Recommended order:

1. Make the primary browser workflow work with a real editable file and export.
2. Establish one reproducible production build and the shared artifact inventory.
3. Implement the local static launcher and customer package.
4. Configure the chosen host against the same build; verify actual responses.
5. Prove save/reopen, recovery, offline behavior when promised, and update safety.
6. Produce the release evidence, deliver/push within authorization, and present the
   candidate with a short customer acceptance checklist.

Do not add unrelated editors, a CLI/TUI, mobile wrapper, plugin system, hub,
analytics, or commercial service as a condition of shipping this iteration.

## Architecture and shared build

```text
domain core + application commands + browser UI/adapters
                           |
                    production build
                           |
              one versioned static artifact
                     /             \
     local loopback launcher       static web host
             |                         |
             +----- same browser app --+
```

Keep geometry, pixel, timeline, calculation, and document rules UI-free where
applicable. Workers, codecs, Canvas/WebGL, browser storage, and file access are
adapters. Use proven, appropriately licensed engines rather than inventing kernels
or codecs to satisfy packaging. Read [shared architecture](references/shared-architecture.md)
for file portability, origin identity, offline caching, and update/recovery rules.

Build once from a locked toolchain, freeze the output while testing it, then copy
that artifact into the local package and deploy from it. Include the required
workers, WASM, fonts, icons, and lazy-loaded engines. The helper
[audit_static_build.py](scripts/audit_static_build.py) compares complete file trees
and checks a supplied host size limit; it does not certify runtime usability.

## Local product

Read [local distribution](references/local-distribution.md) before writing launchers.
Provide clearly named `.command` on macOS, `.cmd` on Windows, and `.sh` on Linux
where supported, backed by bundled native launchers or a pinned bundled runtime.
Also provide directly launchable native forms for the claimed targets, such as a
Windows `.exe` or macOS `.app`; never rename a script to impersonate a binary.

Default to a universal ZIP when it stays understandable; clearly labeled platform
downloads are acceptable when they reduce customer mistakes. Build only the
promised target matrix and smoke-test every claimed target. Choose one obvious
recommended launch action per OS. Scripts and native forms call the same launcher
protocol, not separate startup implementations.

A production package contains prebuilt files and runs without a developer checkout.
A source helper that downloads npm packages and builds on first launch can be useful
for contributors, but is not equivalent to that consumer package. Avoid extra
desktop frameworks when a small static server and browser meet the requirement.

## Hosted product

Read [hosting and deployment](references/hosting-and-deployment.md). Select the
provider's actual deployment product: Cloudflare Pages and Workers Static Assets
use different configuration/deploy paths. An assets-only Worker deployment does
not imply that the application needs a backend or a framework server plugin.

Pin build/deploy tooling, commit explicit noninteractive configuration, and verify
current provider limits. Set isolation headers when required by WASM threads and
verify them in production responses, not only a development server. Keep the app
portable through ordinary static assets, configurable base paths, and documented
MIME, header, routing, range, and cache requirements for another host.

## Customer usability is a release requirement

Use the product's chosen visual identity. This skill does not mandate XP styling.
When XP is chosen, borrow useful app conventions without a fake desktop/taskbar or
window exit controls. Keep the working surface central and workspace order aligned
with the common first task. Keep icons coherent, recognizable, licensed, and local.

Make Save and usable output discoverable together. An editable project and an
export serve different needs; label both plainly, offer only supported formats,
and retain direct shortcuts. Commit pending edits before capture, keep menu/button
identity stable through blur-triggered updates, and never mark a project saved
because an export finished. Provide typeable drag values, undo, reversible previews,
focus/keyboard behavior, useful errors, and progress/cancel for long operations.

Verify the novice path: launch/open URL → create or import → edit → save/export →
reopen. Inspect the actual output. Available Goosnav design skills can guide visual
work, but this protocol remains usable without installing them.

## Optional later development

After the open release, the default is continued open development. There is no
automatic graduation to paid SaaS, and acceptance is not permission to add billing.
Only when the owner explicitly requests accounts, a purchase, or subscriptions,
read [optional commercialization](references/optional-commercialization.md).

Keep that future plan in this skill until requested. Do not copy it into an open
product's source, roadmap, configuration, schemas, dependencies, or UI “just in
case.” Clean application boundaries and portable files are enough preparation.
When activated, create a separate, reviewable scope that defines what is sold,
where authorization is enforced, how local/offline use works, and how existing
users and projects retain their promised access. Preserve the shared app/core.

## Verify and finish

Use [verification and release](references/verification-and-release.md) for the
traceable acceptance matrix. Report pass/fail/untested separately for core behavior,
browser workflows, local targets, offline/recovery, hosted preview, and live hosting.
Record commit, artifact hashes, commands, browser/OS versions, and meaningful output.
Never silently swap browsers to hide a failure or count a skipped check as a pass.

Only present `CANDIDATE_FOR_ACCEPTANCE` when the agreed release scope is verified.
Give the exact local file to launch and/or tested URL, one primary workflow, a
save/restart check, known limits, and where to find help. Follow existing push and
publish authorization; credential failures remain explicit and do not justify
changing access settings or force-pushing.

For skill maintenance, run `python3 scripts/validate_skill.py`,
`python3 -m unittest discover -s scripts -p 'test_*.py'`, and the pack validator.
Use the [behavior cases](references/behavior-cases.md) for scope and decision review.
The [sources](references/sources.md) separate observed Paint lessons from new
requirements and record the external documentation checked.
