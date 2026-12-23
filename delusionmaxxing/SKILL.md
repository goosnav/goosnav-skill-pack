---
name: delusionmaxxing
description: Pursue unusually ambitious, measurable software improvements with preserved behavior, unchanged existing tests, and before/after evidence. Use for stretch targets such as major speedups, substantial code reduction, converting bug history into regression properties, or challenging an unsupported engineering limit. Set a bold target, investigate structural changes, and report what was actually achieved.
---

# Delusionmaxxing

Give the engineering work an ambitious target and make the result answer to evidence. A request
for a dramatic improvement can reveal a different algorithm, representation, or amount of work
than a request to tidy the current implementation. Keep that ambition through investigation;
neither confidence nor a disappointing first attempt establishes what is possible.

The core method is a stretch target plus three conditions: preserve existing tests, measure the
original and candidate, and substantiate any claimed limit. The name describes a prompting and
engineering technique. It does not make invented results acceptable.

## Set the challenge

Read the actual code, project instructions, user changes, and relevant callers. Identify the
unit of work and the observable outcome. Preserve the user's requested target; if it is vague,
choose a concrete provisional target tied to their task and state it. A 100× example is a
challenge, not a universal requirement or promised result. A read-only request stays read-only.

Record a compact contract in the existing task notes:

- **Target and scope:** the function, user journey, module, or bug set; metric and representative
  inputs; desired improvement and relevant resource limits.
- **Preservation:** outputs, ordering, errors, validation, precision, side effects, persistence,
  public interfaces, and platform/security guarantees that apply to this change.
- **Evidence:** the baseline revision/tree, existing tests and benchmark, environment, and the
  check that would show the improvement is real.
- **Experiment budget:** a bounded initial round appropriate to the task or the user's limit.
  Continue promising, distinct experiments within authorized scope; do not retry indefinitely.

Do not weaken the goal merely because it looks hard. Investigate what would have to change.
Do not silently enlarge scope, change the contract, spend money, or publish to hit the number.

## Execute the challenge

1. **Measure the real starting point.** Run relevant existing correctness checks and measure the
   requested operation before editing it. Inspect benchmark setup and what it includes. Record
   commands, inputs, versions, repetitions and results. Keep existing failures distinct from
   introduced ones. If execution is unavailable, prepare supported work and mark results unmeasured.
2. **Find the expensive assumption.** Profile or otherwise trace the work. Ask which repeated
   scans, transformations, allocations, calls, abstractions, or decisions the result actually
   requires. Consider structural alternatives before polishing constants. Removing unnecessary
   parsing is valid only if the contract does not require its validation or other effects.
3. **Try a material change.** State why it could move the target, implement it in an isolated or
   otherwise reviewable change, and test that explanation. Preserve unrelated edits. Do not
   replace a real result with a fixture, cached answer for one input, approximation, or less work
   outside the agreed semantics. Measure memory, startup or other relevant costs of the trade.
4. **Keep the correctness bar intact.** Do not edit, skip, delete, weaken, or suppress existing
   tests to meet the target. Preserve their fixtures, assertions and coverage. Add focused
   regression/property cases where the new approach exposes a gap. If an existing test is wrong
   or its contract must change, report that separately; do not count the optimization as verified.
5. **Compare honestly.** Re-run the same correctness checks and comparable measurement on the
   final candidate. Use representative and boundary inputs, not only the original favorable
   sample. Confirm that the intended work and output are still included. Keep the best verified
   candidate; reject regressions even if a headline metric improves.
6. **Challenge the stopping claim.** Missing the target is a reason to inspect the remaining
   bottleneck and try a genuinely different hypothesis when the budget permits. Before calling
   a limit unavoidable, test the assumption behind it. Report a best observed result, a measured
   bottleneck, and a justified bound as different things. End when the target is verified, the
   stated budget is reached, or further work needs a material scope/contract change; give the
   remaining gap and the most useful next experiment without declaring an unproved impossibility.

Use [measurement and limits](references/measurement-and-limits.md) for benchmark comparability,
code-size goals, bug/property work, and evidence of bounds. Use [prompt patterns](references/prompt-patterns.md)
when framing the challenge for yourself or another authorized coding agent. A prompt-writing
request produces a tailored prompt; an implementation request carries the experiment through.

## Report the actual outcome

Give the target, change, unchanged behavior/test evidence, baseline and final measurements,
achieved improvement, relevant tradeoffs, and remaining gap. Include the exact reproducible
commands and scope. State **target met**, **improved but target missed**, **no verified improvement**,
or **unmeasured** as supported. A useful partial gain is worth keeping without relabeling it 100×.
Avoid both automatic praise and unsupported pessimism.

Use this as a focused engineering method. `goosnav-out-of-distribution`, when available, helps
generate unfamiliar approaches; this skill holds a concrete challenge to its measurements.
PufferLib refactoring, linting, strict modular contracts, and productization may support the actual
task but do not become mandatory or lose their accepted boundaries. No provider or model is required.

For maintenance, read the [source and adaptations](references/source-and-scope.md), run the pack
and skill validators, and exercise [review cases](references/review-cases.md). The source reel's
reported gains are not this skill's guaranteed performance.
