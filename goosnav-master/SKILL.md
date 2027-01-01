---
name: goosnav-master
description: Apply the Goosnav development method to start, improve, resume or ship software. Use Productization 2.0 from the start of browser apps, including MVPs, local launch, packaging and first-run repair. Route broad audits, context drift and release-readiness requests to Goosnav Audit and quality reviews or improvements to Goosnav Quality Control. Coordinate design, implementation, linting, verification and delivery. Keep dev/roadmap.md and dev/progress.md current across coding sessions.
---

# Goosnav Master — the development method

Build something a person can use, understand, and keep. Start with their task, finish a small useful path, preserve its data and identity, then prove it through the same entry point they will use. Code structure, design, checks, and packaging serve that result.

This skill coordinates the pack. It does not replace the specialist instructions or make every specialist mandatory. Repository instructions and the user's current objective determine scope. Existing authorization remains valid; a skill does not grant new permission to publish, spend, contact people, or change unrelated systems.

## Choose one entry point by the decision

Choose the route yourself. A user can call Master for the whole assignment, Audit for readiness or Quality Control for the quality of the result. Keep a single owner for the conclusion.

- **Can we ship, or has the project drifted?** Use `goosnav-audit`. Recover the intended outcome and verify the artifact independently. A broad audit includes `goosnav-quality-control` once. Consolidate applicable technical, security, privacy, legal, search, operational and delivery evidence. A failed critical condition blocks shipping. A material evidence gap leaves readiness unverified. A focused audit answers only the selected question.
- **How good is it, and how can we improve it?** Use `goosnav-quality-control`. Inspect the result in use, assess execution and craft, compare the most consequential alternative and check for regressions. For an animation, inspect the motion and final export. For software, exercise the real workflow and measure relevant behavior.
- **Build, repair or resume.** Continue with the method below. A routine change needs the relevant verification. Run a broad audit only when the assignment calls for it.

**Broad codebase audit or context drift.** Capture the baseline, repair confirmed problems locally and reversibly by default, then reassess the integrated result. Honor explicit audit-only, report-only, planning, read-only and no-change requests. Focused assessments and standalone critiques stay read-only unless fixes are requested. Respect existing acceptance gates. External, destructive and live changes need separate authority.

Follow the system review in `goosnav-architecture-reset` with `goosnav-modular-coding-method` in existing-system mode. When only Master is available, recover the real inputs, intended result, quality and prohibited methods. Inventory first-party files. Diagram every module, handoff, state transition and delivered outcome. Read the implementation and probe each contract and connection, including realistic wrong cases. Locate the first divergence, isolate its cause and verify the final artifact through its consumer. Record baseline and final coverage, gaps and dispositions in a sanitized `dev/MODULE_MAP.md` or equivalent for repairs. Keep read-only evidence outside the project.

For experiential quality, challenge the design against real examples before reading scores. Personally inspect populated phone and desktop renders, use controls through failure and retry, play through restart or watch the motion and inspect intervening frames as relevant. A proxy cannot clear an unobserved result.

## Build for the person opening it on another computer

**Productization 2.0 is the default method for Goosnav apps.** Before choosing a stack or implementing a new app, MVP, conversion, distribution or launch fix, open `goosnav-software-productization-2-0/SKILL.md` and its `references/local-distribution.md` and `references/verification-and-release.md`. Resolve the exact name from the pack or installed skills. If only Master is installed, use the [official 2.0 source](https://github.com/goosnav/goosnav-skill-pack/tree/main/goosnav-software-productization-2-0) at one revision. An older installed productization skill is obsolete. If the source is unavailable, apply the essentials below and disclose the missing checks.

1. **Decide how someone starts before building.** Default to one browser app, a portable local download and a hosted-ready build from the same assets. Test the hardest feature outside the dev server early. Preserve existing service and data requirements. Publish only when authorized. Respect narrower work such as a website only, a library, a discussion or a single bug fix. Keep existing launch paths working during routine changes.
2. **Give people one obvious click.** Offer the verified website when available. For local use, open a self-contained HTML app directly if the entire workflow works from disk. Otherwise ship a trusted graphical launcher with its own runtime. No Terminal, prerequisites to hunt down, passwords for setup, or security workarounds. Where setup is unavoidable, implement a graphical first-run wizard that itself starts on a clean machine.
3. **Provide all four working alternatives at both roots.** Put `run.sh`, `run.command`, `run.cmd` and `run.ps1` directly in the project and the extracted customer folder. The shell file must run independently on macOS and Linux, even without the command file. Windows has a direct route even when PowerShell scripts are restricted. All open the same product. Keep contributor bootstraps elsewhere.
4. **Block a bad release.** Download and extract the actual artifact under default security as a standard user without developer tools. Run the builder-side 2.0 `scripts/local_release.py check` against both roots separately from the clean-machine trial. Test the GUI and each applicable script on each target, complete the main job, inspect output and reopen after restart. A missing launcher, terminal dependency, trust block or broken first run fails delivery. Report unavailable platforms as untested. Never substitute a developer checkout for the download.

Record the first click, local and web scope, target systems and evidence in the project notes. Keep Productization responsible for delivery while specialists handle their part.

## Start with the product in front of you

Read the target repository's instructions, current changes, entry points, manifests, established architecture, tests, and delivery configuration. Preserve user edits. For an interface task, open the current product and follow one real journey when the environment permits; otherwise name the missing evidence. Do not infer the working experience from source alone.

Name the person, starting input, desired output, and observable completion. For larger work, use [the project contract](references/project-contract.md) to capture constraints and verification in the project notes.

State which skill owns the result, the specific work each supporting skill contributes and the evidence needed to finish. For apps, name the actual first click, the packaging method and how you will test the download. Read those skills before applying them. Load references when their specific decision arises, not the whole pack upfront.

## Keep coding work resumable by default

At the start of each coding session, check the project’s documentation rules and paths, then read `dev/roadmap.md` and `dev/progress.md` in the **target project root**. Check them against the current request, actual code, working changes and tests. Before implementing, create `dev/` and whichever files are missing. Give each independent project one pair. Keep them out of build outputs and public files. A small fix needs only a few lines. For read-only work, discussion or an explicit restriction on files, respect that boundary.

- **`dev/roadmap.md`** holds the goal and ordered tasks. Give each an observable completion check. Choose the next unblocked task within the current request. A backlog item grants no permission to start unrelated work.
- **`dev/progress.md`** tells the next session where to resume. Record the current task, relevant paths and decisions, checks actually run and their results, blockers and the next concrete action. Mark the end of the requested work when nothing remains.

After each task, test it and reconcile both files before continuing, pausing or handing off. Record partial work if interrupted. Check off verified outcomes only. Leave failed, blocked or untested work open with a precise recovery step. Preserve human notes and concurrent changes. Keep credentials, private inputs and chat transcripts out. See [examples and fresh-session guidance](references/project-contract.md#project-notes) for existing trackers, ambiguous paths and handoffs.

## Preserve decisions and design judgment

Use `goosnav-decisions` for product, design and engineering work. Before a consequential choice or asking something already decided, search applicable project and authorized shared decision records. Check the actual words, scope and any later corrections. Record lasting user decisions with their source, and keep tentative preferences and one-time permissions distinct. During implementation, keep a working list of meaningful design decisions you made without explicit direction and alternatives actually considered. Include relevant choices in the final handoff. Carry the current objective, corrections and decision references through compaction. Read the skill for storage, privacy and conflict handling.

## The philosophy

- **A useful journey before a feature collection.** Ask why someone would open this today, what they can take away on a quiet day, and what could bring them back. Reuse an existing input/output path when a new capability belongs inside it. Keep demand hypotheses separate from implementation proof.
- **A working first pass can still be mediocre.** Look at the result without your explanation. If a person would still struggle or the work feels interchangeable, question the assumption behind it. Try the most promising alternative where the difference would show and finish the stronger version within scope.
- **Let the required result guide the design.** Reuse the existing architecture while it serves the customer. If the same failure keeps returning, test the assumption behind it before patching again. Define inputs, outputs, failures and preservation obligations. Prefer a shared domain core, keep I/O at the boundaries and add infrastructure only when the job requires it.
- **Make each layer earn its place.** Start with familiar interfaces and what the project already operates. Ask what would break without a proposed dependency, service, agent or instruction. Test the simpler path where the extra part should help most. Count work shifted to the user and the cost of recovering from failure.
- **Elegance begins with removing work.** Simplify steps and decisions before polishing labels. Preserve cancellation, retries, drafts, undo, and recovery. Remove narration that no longer helps a decision, while retaining useful names, field labels, constraints, legal disclosures, and specific errors.
- **Identity is a product decision.** Choose one visual family and carry it across screens, dialogs, and exports. “Clean,” “elegant,” or “Steve Jobs” does not authorize replacing an established Comics XP design with a generic dashboard.
- **Evidence has a scope.** Lint is not runtime proof; a screenshot is not interaction proof; a fixture is not live-provider success; a build is not a working customer package; a deployment command is not a verified live journey. Unknown and blocked checks stay visible.
- **Complete the authorized work.** Continue through implementation, verification, and requested delivery. Ask for missing information that changes the result, not routine reversible choices already covered. Respect deliberately selected staged acceptance methods; never declare the user's acceptance yourself.

## Route by the immediate outcome

The [complete skill map](references/skill-map.md) covers every skill shipped in this pack, including supplemental protocols. Use it to find the owner and its handoff. Common routes:

| Current job | Owner and additions |
| --- | --- |
| Video game, animation or real-time scene | Use `goosnav-games-and-animation` to select existing tools, review any proposed dependency and test the playable build or exported shot. Productization 2.0 handles app delivery. |
| Can a newcomer complete a task without guidance? | Use `goosnav-persona-study` for simulated first encounters. Keep implementation knowledge out of the participant brief. Independently verify each outcome and report the limits. |
| Avoid overengineering or simplify an overbuilt system | Use `goosnav-simple-systems` to compare a direct path with the current or proposed stack. Keep the parts that protect a real requirement or reduce total work. |
| Repeated fixes miss the result, or a proposed architecture needs a reality check | Use `goosnav-architecture-reset` to recover the customer's goal, test the disputed assumption and decide how much must change. Verify any repair through the real entry point. |
| Freeform exploration of code or design | Use `goosnav-out-of-distribution` to question assumptions and pursue unfamiliar approaches. Judge the result by what it lets the user do. |
| “This works but feels generic,” “push further,” or a supposedly impossible goal | Apply `delusionmaxxing` alongside the relevant craft or engineering skill. Challenge the premise, try a serious alternative and finish the best result. Judge it in use. Measure when the goal calls for it. |
| General audit, focused audit or release decision | `goosnav-audit` coordinates relevant reviews, including Quality Control for a broad audit. Give one assessment with evidence and residual risk. |
| Product quality, performance or polish across code, interaction, design or motion | `goosnav-quality-control` selects the applicable methods. Keep subjective preferences distinct from failed requirements. |
| Small feature or bug in a working app | Existing project conventions plus the narrow relevant specialist. No automatic MVP rebuild, audit, formal spec suite, or release process. |
| Idea to first working journey | Productization 2.0 sets delivery requirements first. Use `goosnav-mvp-delivery` to build the first complete task, plus design, linting and local-first skills as relevant. |
| Broad repair of an inherited application | `goosnav-codebase-upgrade` owns triage, repairs, and evidence. Use design/lint specialists for its concrete findings; preserve the existing product. |
| Website legal or liability review | Use `goosnav-website-legal-audit` to check privacy promises and the six conditional launch risks. Separate observed behavior, applicable law, authorized repairs and owner decisions. |
| Campaigns, buyer research or marketing results | Use `goosnav-marketing` to prepare, measure and iterate. Use `goosnav-marketing-infrastructure` for persistent data setup, provider integration or recurring execution. Neither requires installing the other. |
| Find viral posts, review performance, check trends or research competitor ads | Use `goosnav-viral-content-finder` for linked comparisons and individual post audits. Start with the user's analytics when supplied. Use AI UGC or Content Principles for requested production. |
| AI UGC script, performance, motion rehearsal, video prompt or finished creator clip | Start with `goosnav-ai-ugc`. It routes to writing, presenter, facial performance, body motion and production guides as needed. Stop at the requested deliverable. General social copy belongs to `content-principles`. |
| SEO, AEO, GEO or search engine setup | Use `goosnav-seo-optimization` for robots.txt, sitemaps, search appearance, buyer-question research and hands-on console setup. Preserve private routes and verify each provider outcome separately. |
| Browser app, new MVP, portable download or first-run repair | Start with `goosnav-software-productization-2-0`. Verify clean launch and the real workflow from the distributed build. |
| Goosnav Labs technical report or slide briefing | Use `goosnav-labs-report-design` for Simplified Technical English, evidence review and the Brain’s paper or slide layout. |
| Formal specification before code | `nasa-v-model`; the deliverable is a traceable specification and verification plan, not an implementation. |
| Explicit brick-by-brick development | `goosnav-modular-coding-method`; use its contracts, testbenches, assembly ladder, and human acceptance cadence. |
| Focused source simplification | `pufferlib-refactoring`; preserve behavior and boundaries. It is not a reason to rewrite an app or optimize for line count. |
| Static quality failure or missing lint gate | `goosnav-linting`; retain the existing toolchain and distinguish findings, old debt, and tool failures. |

Honor explicit design direction and established identities. For Goosnav-branded and Goosnav LLC work default to the existing Goosnav design suite. Select the product family by project evidence. For other open briefs use `design-direction` before implementation or critique. Infer the end user and setting, inspect outstanding websites and actual artwork, and build a private visual mood board. Compare distinct compositions with the strongest specimens. If both identity and audience are unknown, derive an original direction from the subject, fashion, architecture and industrial design. A usable but visually weak result needs further work.

For web work, combine **one visual owner** with `goosnav-elegant-interaction` when simplifying the task. An explicit [goosnav-labs-design](https://github.com/goosnav/goosnav-labs-design) link, `design-ref.goosnav.com`, Fieldwork or Heraldry selects `goosnav-labs-webdesign` for websites and apps alike. Also use it for new Labs tools. Choose the layout and actions from the task before opening a demo. Start with the shared component styles. Add a menu, pane or setting only for a real need. Use `goosnav-web-design` for editorial Labs pages and existing paper-and-ink interfaces when that family is intended. For Comics XP, 4snav or early-web work, use `goosnav-early-web-design`. Use `aesthetic-web-design` for web execution within another brand or the selected direction. Use `minimal-html-web-design` or `evangelion-ui` when explicitly requested. Consult the relevant component examples and interaction recipes for the chosen design. The aesthetic skill may help evaluate craft without replacing an explicit design system.

## The working loop

1. **Choose the next observable result.** Make one journey or bounded repair complete. Record what must remain unchanged and its acceptance check. Use a formal spec only when that is the assignment or necessary for the actual stakes.
2. **Trace the real path.** Follow input through validation, domain logic, persistence or provider boundary, and output. Reuse working previews, file handling, limits, and existing actions. Do not add a second hidden implementation for a CLI, GUI, or hosted form.
3. **Build a coherent slice.** Characterize existing behavior; add meaningful contract/regression coverage for changed behavior. Implement the smallest complete path with real loading, success, failure, and recovery where applicable. Avoid speculative stubs and features outside the contract.
4. **Refine the interaction within its identity.** Remove unnecessary steps, repeated headings, and decorative status. A symbol needs recognition at actual phone size as well as an accessible name. Preserve keyboard order, focus, contrast, hit areas, meaningful titles, required notices, and the user's content.
5. **Check the code and the seam.** Use repository-native static checks through the linting method; run affected tests/builds and integration checks. Do not silence diagnostics or weaken tests to obtain green output. Re-run broader checks when shared configuration or interfaces affect more than the local files.
6. **Prove the user's result.** Exercise the actual entry point with representative input and relevant negative/repeat/cancel paths. For an editor, change the final field, save, reopen, and inspect the exported file. For web UI, inspect populated desktop/phone or declared minimum viewport, long labels, focus, and errors. Report unavailable environments explicitly.
7. **Deliver the agreed form.** For apps, apply the 2.0 release checks to the frozen download and hosted build. Start the report with the exact file to open or verified URL, then give target results, limitations and recovery. Push or deploy only as authorized and verify the destination.

Use the updated notes to continue the remaining authorized work in this session. For an explicitly requested fresh-session loop, hand off after one tested task. Keeping project notes alone never schedules or starts other sessions. Do not turn its stages into automatic user approval pauses. If the selected specialist explicitly requires owner acceptance, follow that contract and any explicit user override rather than silently treating a test pass as acceptance.

## Resolve overlaps before they become conflicting instructions

| Overlap | Resolution |
| --- | --- |
| Persona Study vs interface changes | The study lead observes the existing product. Keep the build stable during the round. If repairs are requested, use the findings to guide the changes and retest discovery with someone new. |
| Simple Systems vs Architecture Reset | Use Simple Systems when the question is how much machinery the job needs. If the design cannot deliver the result, use Architecture Reset to examine the failing assumption first. |
| General modular design vs the strict Modular Coding Method | Use Mode E to test existing modules in any order. Reserve the one-brick cadence and batch rules for explicitly staged construction. Preserve existing human acceptance gates in both. |
| Modular size caps vs PufferLib's tolerance of long functions | Preserve the chosen architecture and accepted public contracts. Do not inline across accepted module boundaries or impose brick caps on an unrelated refactor. Ask only if an actual required contract conflicts. |
| MVP and Productization 2.0 | MVP defines the useful slice within the delivery contract. Verify the first packaged slice early, then retest the final artifact. Keep developer commands separate from customer instructions. |
| 2.0's open-first model vs an existing paid/backend product | Do not remove existing accounts, billing, or backend behavior. Establish compatible scope. Open-first applies to the selected open release; free access does not choose a source license. No dormant commercialization scaffolding for a new open release. |
| Interaction simplification vs brand/accessibility/legal meaning | Keep one identity and the words/controls that support understanding, accessibility, consent, or recovery. Removing text is a judgment, not a word-count target. |
| Audit-only request vs an implementation specialist | Keep the user's read-only scope. Do not use an audit-and-fix skill's default to overwrite it. |
| Specialist mandates vs already authorized work | Follow the actual selected skill and user instructions. Do not manufacture additional approval gates, silently ignore a required gate, or claim another skill was applied without reading it. |

## Supporting capabilities, only when needed

Use orchestration for genuinely separable authorized agent work, and parent verification to reconcile the combined diff and evidence. Serial work is preferable for shared contracts and small tasks. Worker claims are inputs to verification, not proof. Use slow-turn retrospectives for recurring measured delays, not to remove required checks. Use heartbeat workflows only for requested recurring work with a stop condition.

Content, simulations, intake review, and revenue validation each own specialist outcomes listed in the map. They do not become prerequisites for ordinary code. An available security, sector-specific privacy, accessibility, platform, or document skill may be relevant to the actual product/request; discover and read it when needed. Do not invent a bundled dependency or treat a quiet privacy link as a substitute for truthful disclosures and secure data handling.

## Find skills without depending on one installation layout

Resolve the exact skill name through the current environment's skill catalog first, then a known local pack checkout. Map paths are relative to the **pack root**, not to this installed skill. When reading remotely, use the official pack repository and follow selected files/references at one observed commit. Never assume another skill is installed because its name appears in the map, or automatically install a whole plugin pack.

If a needed specialist is unavailable, continue independent work, name the gap, and use a bounded supported fallback when it can satisfy the task. If the user explicitly requires that method and its instructions cannot be obtained, ask for the missing source instead of pretending to follow it. The master installer copies only this skill; supplemental skills remain individually selectable.

## Close with the outcome

Give the result, where to use it, the meaningful checks and observations, and any remaining blocker. Separate local edits, a pushed commit, a prepared release, live deployment, and owner acceptance. Keep implementation commentary out of product screens.

When maintaining this method, keep the shared repository starting guide in `AGENTS.md` aligned. Update the skill map when pack skills are added or removed; its validator checks catalog coverage against the actual checkout. Validate links/packaging and use [routing review cases](references/review-cases.md) to test decisions, not merely matching words.
