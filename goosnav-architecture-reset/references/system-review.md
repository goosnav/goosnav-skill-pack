# Review an existing system

Use this for broad audits and context drift. Keep a focused diagnosis bounded to the affected path. Work from a safe copy. Keep the baseline and the final candidate distinct.

## Recover the contract independently

Before reading the implementation's proposed solution, write a customer example and a plausible wrong result using the [acceptance questions](../SKILL.md#reconstruct-the-job). Include the next action, input burden, required quality and forbidden shortcuts. Reconcile that model with real callers, rejected examples, requirements and supported older data. Name conflicts. A historical test describes an expectation whose authority still needs checking.

Exercise the public entry point under representative conditions. Follow one identifiable item all the way to its consumer. Capture the exact input, settings, version, output and downstream effect. Open what was delivered. Keep a known working case. If nothing fails yet, test what the design would find hardest.

## Map the system before selecting suspects

1. Inventory first-party files independently of import reachability. Compare tracked files and local additions with manifests, packaging, build inputs, configuration, entry points, jobs, generated sources, loaded plugins and runtime observations. Review test and fixture paths for production use. Account for excluded vendor code, generated copies and non-executable material by category and reason. Record truncation, ignored runtime inputs, unreadable paths and external dependencies. Never infer full coverage from a scanner limit.
2. Group by responsibility. For **every module** identify its purpose, source locations, callers, inputs, outputs, units, invariants, state owner, side effects, error contract and link to an outcome. Include apparently dead routes, optional modes and recovery code. Flag missing responsibilities and competing owners. Check the actual implementation of each module, including its defaults. Large projects can be batched against the same inventory. Continue through every batch or state exactly what remains.
3. Draw a readable system diagram, using Mermaid or a text graph. Connect producers to actual consumers, stores, external systems and visible outcomes. Give each handoff a stable ID and label what crosses it. For stateful work add a transition table with current state, event, guard, action, write, next state and observable result. Include retries, cancellation, error, restart and rollback where applicable. Distinguish inferred edges from observed calls by evidence. Use `goosnav-codebase-architecture-flow` if available as a starting sketch. Reconcile it manually.
4. Freeze this inventory before looking at test coverage. Record discoveries as corrections with reasons. Reconcile files to modules, modules to connections and customer outcomes to direct observations. Do not shrink the inventory to fit a passing run.

## Test every responsibility and handoff

Use `goosnav-modular-coding-method` in existing-system mode if available. Work in any order. Start independent probes in parallel when safe. Continue beyond the first failure. A shared scenario can cover several items only when it observes each one.

- For each module, derive the expected value, state change and prohibited effects independently of its code. Run a representative contract test and a discriminating edge or failure case. Include realistic scale and non-demo input. Use temporary harnesses for review-only work. Label substitutes and blocked checks. A mock cannot clear the operation it replaced.
- Challenge the **assertion**. Feed it a credible wrong value or use an isolated faulty variant. Confirm rejection for the intended reason. A report can preserve every total yet attach quantities to the wrong items. A functional page can make a rare, destructive action look like the natural next step. For qualitative results compare actual compositions against outstanding work and a plausible but inferior alternative. Identify the meaning or aesthetic quality lost, with visible evidence. Use a small literal equality check only when the contract itself is literal. Never manufacture a rejection record.
- For each connection and transition, run producer and consumer together. Observe the value leaving one and entering the other, then verify the committed or displayed effect. Try mismatched units, omitted fields, reordered events, repeated actions and interrupted writes where meaningful. Passing unit checks can hide incompatible assumptions.
- Treat the user's experience as a separate outcome. For example, a site can meet every speed and spacing target while feeling impersonal and cheap. Compare actual screens against strong art direction at the same scale. Trace the discrepancy to composition, content, typography, imagery, interaction or the design system itself. Reconsider the template if every local fix preserves the same wrong idea.
- For each outcome, repeat the ordinary journey with the actual build. Parse the exported rows by identity, reopen saved work in its consumer, inspect rendered views, operate controls, play the game or watch the encoded motion as applicable. Use `goosnav-quality-control` when available. An artifact path only proves that a file may exist. Mark unobserved qualities unverified.
- Look specifically for fixture substitution on error, demo branches, constants masquerading as computation, swallowed exceptions, stale snapshots, approximate heuristics outside their tested range and agent success signals before persistence. Vary inputs that should change the answer and others that should leave it invariant. Check that invalid input fails visibly without overwriting valid work.

## Isolate causes and repair

Locate the first divergence on each affected path. Predict the effect of substituting a known-good intermediate, bypassing a layer or replaying a different event order. Change one variable in isolation. Compare the final outcome and a previously working control. Trace downstream failures again after fixing an upstream cause. A high error count alone can point at a healthy consumer of damaged input.

Record a disposition for each responsibility. **Retain** verified behavior. **Repair** a local breach. **Simplify** redundant steps when the direct path survives the hardest case. **Replace** an incapable mechanism after proving an alternative. **Remove** unreachable or harmful work only after checking callers, compatibility and recovery. **Add** a missing responsibility where a required fact or decision has no owner. Mark unresolved items **unverified**. Prioritize observed customer harm and the improvement from the controlled comparison. A working system may need no code changes.

When repairing, preserve the baseline first. Make reversible local changes, retain meaningful regression tests and reconnect the real path. Inventory the new candidate, explain removed or added items, and repeat the full assessment on the integrated result. Inspect the real output again. Preserve explicit staged approval rules, user edits and protected data. Never self-approve a human acceptance gate.

## Keep evidence usable

For repairs, maintain a concise, sanitized `dev/MODULE_MAP.md` or the project's equivalent. Include the contract, diagram, source and transition index, dispositions, expected versus observed results, reproducible evidence locations, baseline and final coverage, reasons for gaps and next decisive checks. Update existing project notes according to local rules. Keep decisions distinct from test evidence. Preserve historical approvals. Keep internal documentation out of shipped artifacts. Keep raw inputs, captures, logs, scratch harnesses and sensitive data outside the product. For read-only work return the map and results in the review or a separate permitted artifact. Do not edit project files.

Reconcile counts separately for modules, connections and outcomes. Give passed, failed and unverified counts against each inventory total. Explain exclusions. Use the optional [coverage checker](coverage.md) for a mechanical cross-check. Independently inspect its evidence and the scope it was given.
