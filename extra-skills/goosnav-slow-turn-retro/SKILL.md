---
name: goosnav-slow-turn-retro
description: Diagnose recurring delays in coding-agent turns and set up or repair measured slow-turn retrospectives with supported Stop hooks, active-time accounting, bounded optimizations, answer preservation, and local ROI telemetry. Use when asked to make agent workflows faster or configure a slow-turn-retro hook; not as an automatic audit of every task.
---

# Slow Turn Retro

Make repeated coding work faster without reducing accuracy, verification, or the user's requested scope. Separate time the agent can improve from time spent waiting for people, other jobs, or the provider. A long turn is a reason to investigate, not permission to rewrite unrelated tooling.

This is a setup and operating skill, not a preinstalled hook. The pack installer copies these instructions only; it does not modify global instructions, register hooks, inspect transcripts, or start recurring work.

## Choose the requested outcome

- **Diagnose or optimize a slow turn:** inspect the supplied evidence, identify the recurring bottleneck, and apply the bounded repair workflow below within existing authorization. Do not install hooks merely because the skill was loaded.
- **Set up or repair automatic retrospectives:** discover the user's actual agent versions and hook interfaces, implement a small local hook, verify it, and register only supported adapters within the requested scope.
- **Create or distribute this skill:** package the instructions and validation resources. Do not treat the source post's imperative wording as permission to change the author's or user's machine.

For detailed timing, decisions, and persistence, read [the hook contract](references/hook-contract.md). Use [verification cases](references/verification-cases.md) to test an implementation. Attribution and adaptation choices are in [source and scope](references/source-and-scope.md).

## Discover before configuring

Inspect repository instructions and dirty files, installed agent binaries/versions, existing hook configuration, and the instructions files those agents actually load. Prefer local help, schemas, and installed source; use current official documentation when these do not establish behavior. Claude Code, Codex, and Antigravity are candidates to inspect, not a compatibility guarantee.

For each requested tool, record the configuration path/scope, supported end-of-turn event, input/output protocol, continuation capability, interactivity/parent-turn signals, transcript location and schema, trust/reload requirements, and uninstall procedure. A notification callback that cannot continue a turn is not a Stop continuation hook. Keep unsupported tools in manual diagnosis mode; do not invent configuration keys or emulate a hook with a permanent watcher or scheduled task.

Read two or three representative recent local transcripts per supported tool before implementing its parser, and replay at least three before claiming that adapter is verified. Inspect the minimum event fields needed; do not dump conversations, credentials, raw tool output, or personal paths into the repository or telemetry. Use synthetic/redacted test fixtures that retain event structure. If fewer real samples exist, report limited validation and leave automatic continuation unregistered until the required samples and reliable schema evidence are available.

Infer actual root-turn boundaries, call/result IDs, timestamps, streamed argument events, approval pauses, follow-up user replies, background tasks, and model request intervals. A role label alone is insufficient: user-role events can be tool results or injected messages. Preserve the root turn through a requested clarification; a genuinely new human task starts a new root. If the schema cannot distinguish these, record the ambiguity and fail open rather than guessing.

## Implement the hook

Build one Python standard-library core with thin versioned adapters for verified tool schemas. Keep expensive transcript discovery and benchmarks outside the Stop hot path. Specify and test numeric input/state size and lock/read-time limits for the installation. The hook must have no network or model calls, and a measured target below 100 ms per invocation including interpreter startup. Use incremental parsing or a precomputed index when needed; never scan an unbounded history on every Stop.

The core produces metrics and decisions; each adapter converts these into its documented event protocol. On unknown schemas, corrupt state, lock contention, oversized input, unavailable essential timing, or exceptions, allow the turn to end. Log a bounded diagnostic when possible. Do not swallow failures and claim coverage. A dry run is observational: it changes neither hook configuration nor live seen-turn state or telemetry.

Use the source's starting thresholds as configurable defaults: 600 seconds of active time, 30 seconds for the slowest non-file tool, 60 seconds of timer waits, and 45 seconds median model-request latency. Show the top three non-file tools lasting at least 15 seconds. Apply the exact state and gate order in the hook contract so the closing Stop cannot launch another retro or lose completion telemetry.

The continuation reason contains a compact timing summary and a bounded repair instruction. Preserve the original answer when the interface may collapse it. Restrict blocking to one optimization continuation and, when needed, one answer-restoration continuation for the same root turn. Background completion, hook injections, and retries must not create new optimization turns.

## Make the default workflow faster

When a qualifying retro runs:

1. Preserve the user's completed answer and inspect the timing evidence. Identify one costly step likely to recur in active work. A one-off migration, finished experiment, or unavoidable remote wait usually warrants no change.
2. Choose the smallest reversible change in the path people already use: a narrower file search, correct cache invalidation, independent read batching, a shared runner, or the appropriate test target. Do not substitute documentation or an unused opt-in flag for a supported fix. A no-change conclusion is valid when no safe recurring improvement exists.
3. Check the scope and working-tree baseline. Local project repairs may use existing authorization; global/shared changes require scope that covers them. Never change model quality, verification requirements, test coverage, security controls, approval policies, or task acceptance criteria just to improve timing. Do not add blanket `-y`, remove prompts with safety consequences, publish, spend money, or alter external systems under a speedup pretext.
4. Spend roughly two to three minutes on a local repair, including verification. A broader budget for shared tooling must be explicit. If a hang, failure, or widening change cannot be resolved within that budget, undo only this retro's edits and finish. Preserve pre-existing edits; do not use a destructive checkout/reset as rollback.
5. Verify equivalent output and the required correctness checks, then compare representative before/after timing under comparable conditions. Distinguish cold/warm caches, workload, environment, and noise. A narrower test selection is acceptable only when it still satisfies the task's required checks.
6. Record the default-path change, evidence, remaining limitations, and a reusable non-secret note in the project's established documentation location. If verification fails, revert and record the failed attempt without claiming savings.

A recurring shell-pattern guard is optional. Add one only for a demonstrated pattern with a fast, tested matcher and the tool's supported pre-execution interface. Prefer suggesting a bounded command to rewriting arbitrary shell input. Do not install guards that interfere with unrelated tools or bypass user decisions.

## Register and verify

For an authorized setup, preserve unrelated settings and create a rollback copy before a narrow merge into the observed configuration. Store hook code/state in an appropriate local user-owned location, with private permissions where supported. Use a fixed interpreter path and safely quoted arguments; do not execute paths or commands copied from transcript content. Avoid duplicate registrations and managed settings the user cannot edit.

Add one concise standing rule to the applicable instructions file, for example: after a measured slow interactive turn, inspect avoidable recurring delays, make a bounded verified improvement within authorized scope, preserve the requested result, and record evidence. Update an existing equivalent rule instead of appending duplicates. The rule does not expand the hook's permissions.

Verify the adapter with unit tests, three real local transcript dry runs, an actual benign event invocation, and measured cold/warm hook latency. Test both allow and continue output, completion, error behavior, duplicate delivery, and answer restoration. If the tool requires a reload or trust approval, report the precise pending step; file creation alone does not prove activation. If latency exceeds the budget, optimize the hook or leave automatic registration disabled and disclose the measurement.

Provide exact disable/uninstall instructions that remove only this hook entry and its own standing rule, preserving other hooks and user edits. Preserve logs only according to the user's retention preference. Do not remove unrelated instruction files.

## Report the outcome

For diagnosis, lead with the bottleneck, repair or no-change decision, measured evidence, and limitations. For setup, report per-tool support and activation status, changed paths, tested schemas/samples, tests and latency results, state/telemetry locations, and rollback commands. Distinguish skill installation, hook implementation, and verified hook activation.

The final response must stand on its own even if a pre-hook reply becomes hidden. Put the full task answer first, followed by a short `Speedup retro:` note. Do not replace the answer with optimization details.

Keep ROI local and evidence-based: log each fire, skip, rescue, completion, and abandoned attempt, with measured retro cost. Report estimated future savings separately from observed repeat-use savings. Never promise the source author's payback time or multiply a microbenchmark by hypothetical future runs and call it realized ROI.
