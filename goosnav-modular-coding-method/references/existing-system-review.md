# Mode E — assess an existing system

Use the parent audit's scope, constraints, baseline and candidate. When invoked alone, assess existing code without edits unless the request includes repairs. A broad audit or drift recovery can authorize local fixes. Protect human-accepted contracts, data and explicit limits.

## Build an independent inventory

Start from a real input, the customer's required result, a plausible wrong answer and the operations that are forbidden. Use the system review in `goosnav-architecture-reset` when available. Reuse one diagram and one results record across the review.

Reconcile first-party sources, configuration, entry points, tests, state stores, jobs, fallbacks and loaded components against observed execution. Account for inactive code and exclusions. Diagram the modules and labeled connections to the final output. Include the events, guards, writes, side effects, errors and recovery paths of state machines. Preserve existing boundaries during assessment. A responsibility can span files and a file can contain multiple responsibilities.

## Treat each module as a black box, then read its implementation

For every module record its source, purpose, input domain, units, output contract, state owned, allowed effects, failure behavior and downstream consumer. Derive the contract from intended use. Characterization tests describe current behavior and can preserve an existing bug.

1. Exercise the public interface with a normal example and the most revealing boundary or failure. Derive expected content independently. Use the local test runner or an isolated temporary harness. Record actual output and state. Run independent tests in any order, continuing when another module fails.
2. Confirm that the assertion rejects a plausible wrong result for the right reason. Change meaningful inputs and verify the required change or invariant. Inspect the implementation for fixture shortcuts, partial computations, swallowed errors and unsupported assumptions. Treat unexercised branches explicitly.
3. Test each connection with the real producer **and** consumer. Verify names, units, ordering, ownership, retries and visible consequences. Test transitions on both sides of a guard. Check cancellation, repeated events and restart when relevant. Mark simulated dependencies.
4. Isolate a fault by substituting a valid intermediate, then restoring the original path. Check which defect persists. Explain what breaks without each disputed module. Consider a missing step, two owners for one decision, or a test that never examined the result.
5. Record pass, fail or unverified with evidence for every module, connection and customer outcome. Count against the independent inventory. Separate a blocked test from a failing contract. Recommend what to retain, repair, simplify, remove, add or replace and why.

**Example.** A packer returns cartons per item. The renderer expects units per item. Both pass tests using one item with one unit. Give the real chain two different SKUs that require different numbers of cartons. Independently calculate both fields. Swap the item labels in a disposable result and confirm that the check fails even when totals agree. Find which producer or consumer broke the contract before changing the arithmetic.

## Finish in the original scope

For repairs keep the failing example as a regression, rerun each affected contract and connection and verify the combined result through the public entry point. Continue through the full inventory for broad audits. Reopen the actual output, inspect rendered views or play through the controls as relevant. Keep a sanitized map and results in the project's development notes when editing. Keep read-only assessments outside the project. Never declare a module human-accepted from a test result.
