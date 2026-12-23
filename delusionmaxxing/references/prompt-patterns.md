# Prompt patterns

Replace the brackets with actual project evidence. Choose one challenge that serves the user;
do not apply all of these by default. Carry existing scope and authorization into the prompt.

## Performance

> Use $delusionmaxxing to make [operation] [target] faster on [representative workload].
> Preserve [outputs, order, validation, error behavior, interfaces and resource limits].
> Measure the original and final implementation with [actual benchmark command] under the
> same conditions. Do not edit, skip, delete or weaken existing tests. Add focused checks if
> the new approach exposes a coverage gap. Investigate structural alternatives. If the target
> remains unmet, deliver the best verified result, identify the remaining bottleneck and
> substantiate any claimed limit; distinguish that limit from the best result found so far.
> Work within [experiment scope/budget] and report actual measurements and tradeoffs.

## Simplicity

> Use $delusionmaxxing to reduce [maintained module/scope] by [ambitious target] while preserving
> its public behavior and existing tests. Define and measure the size metric consistently.
> Remove responsibilities or duplication; do not game the count by compressing lines or moving
> work outside the measured scope. Explain what became simpler, verify the real callers, and
> report the achieved reduction even if it falls short of the target.

## Bugs and invariants

> Use $delusionmaxxing to turn [actual bug list/reproducers] into regression properties, or to
> investigate [specified system invariants]. State assumptions and input domains. Preserve the
> existing checks and demonstrate that new properties catch relevant known failures. For an
> invariant, give a scoped proof, a concrete counterexample, or an explicit unresolved result.
> Keep the coverage ledger honest; do not claim that unexamined behavior has been proved.

For an initial vague request, inspect the code first and fill in the operation, metric and
preservation contract. Do not ask the user to supply details already present in the repository.
