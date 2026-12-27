---
name: goosnav-software-productization-2-0
description: "Default Goosnav method for starting, building, packaging or repairing browser apps and MVPs. Deliver one shared app as a portable GUI and hosted-ready build. Use for clean-machine launch, first-run setup, double-click and shell entry points, OS trust, save and recovery, and release verification. Preserve existing product contracts and explicit scope."
---

# Goosnav Software Productization 2.0

Design for the second computer from day one. A person with a supported OS and browser should be able to open the app, do real work, keep the result and come back tomorrow. Pick that first click before choosing a runtime. Verify it with the first useful feature and again from the final download.

**Default for a new app or MVP:** one shared build, a local GUI and a hosted-ready site. Respect explicit local-only, web-only, existing backend or narrower repair scopes. New tools start free and usable without accounts. Leave existing commercial and data contracts intact.

Read [local distribution](references/local-distribution.md) and [release checks](references/verification-and-release.md) now for any local product. Build and test the actual first run. A plan, a command that works on the author's computer or a compiled launcher alone leaves delivery open.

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
5. **Zero manual setup.** Prefer a self-contained browser file if the real workflow passes from disk. Otherwise ship a trusted graphical launcher and bundle its runtime. Keep startup independent of any developer environment. If a necessary component cannot ship in the package, provide an already runnable graphical setup wizard. No terminal interaction, password prompts for setup, package managers or disabling OS protections.
6. **Prepare hosting by default.** Commit a reproducible static-host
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

Unless the user explicitly limits the scope, cover both delivery forms in this milestone.

| Form | Required outcome |
| --- | --- |
| Local | Direct GUI plus all four root scripts in project and extracted package, frozen assets, necessary runtime, notices, checksums and fresh-machine proof |
| Hosted-ready | Reproducible static output, explicit provider configuration, clean-build and provider-preview checks, correct headers/routing, and deployment instructions |
| Live hosted, when included in the request | Successful deployment for the exact revision plus the customer journey at the actual URL |

Default to local packaging plus hosted readiness when the user asks to prepare a
product. If publishing is requested, live verification is part of completion.
Do not silently lower that scope because credentials or a target machine are
unavailable. Finish independent checks, report the specific blocker, and keep
missing evidence UNTESTED/BLOCKED. Never invent a URL or mark a dry run deployed.

Recommended order:

1. Choose the first click and prove the highest-risk operation in that environment. Complete the main browser workflow with real input and output.
2. Establish one reproducible production build and the shared artifact inventory.
3. Package the production GUI and test all four launch paths outside the checkout.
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
    HTML or bundled launcher       static web host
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

## Local delivery is a release gate

- Give the customer one obvious item to open. Start with a self-contained `Open.html` when possible. If workers, model files, browser policies, persistent origins or native features require it, ship an actual GUI with a bundled loopback host. Keep the same working app. A working website alone leaves any promised local edition incomplete.
- Provide **`run.sh`, `run.command`, `run.cmd` and `run.ps1` at the top level of both the project and extracted customer package**. Every script starts the same product without prompting. `run.sh` must work directly on macOS and Linux even if `run.command` is absent. Windows users can open the GUI or `run.cmd` without PowerShell. Move developer bootstraps out of the customer path.
- For a single HTML build, use the [portable packager](scripts/local_release.py) and its [build recipe](references/local-distribution.md#portable-html). For heavier apps implement the [native route](references/local-distribution.md#bundled-launcher) and [graphical setup](references/local-distribution.md#when-setup-is-unavoidable) if required. Preserve substantive features. Never ship an incomplete static preview in place of the app.
- Add `local_release.py check` to the project's release verification, covering both roots. Use the [fresh-machine matrix](references/verification-and-release.md#first-run-evidence) to exercise every applicable route on the actual download. Missing files, a setup shell, OS trust blocks, or success only with developer tools are release failures. Treat unavailable machines and signing as open items. Repair and retest before claiming support.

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
