# Measurement and limits

Use this reference for quantitative or correctness challenges. Keep the user's actual target,
inputs, resource limits and required behavior in view. Record the baseline before editing.
Preserve existing tests, assertions, fixtures and coverage. Fix the implementation when it
fails. If a test conflicts with the requested contract, surface that conflict separately.
Add focused regression cases for gaps exposed by a new approach.

Profile the real work. If the same cost dominates each attempt, reconsider the representation,
the number of passes or what needs to be computed at all. Check whether work that seems
redundant also validates data or produces required side effects. Try a different hypothesis
while a credible path remains. Report commands, inputs, actual results, tradeoffs and any
remaining gap. Label work you could not run as unmeasured.

## Make comparisons mean the same thing

Prefer the repository's benchmark and profiler. Read them before trusting them. A faster
microbenchmark can coexist with an unchanged or slower customer operation.

- Match input content, size and distribution, machine/runtime, dependency versions, concurrency,
  and benchmark boundaries. Record baseline and candidate revisions plus relevant dirty state.
- Keep setup, I/O, parsing, result materialization and serialization consistent. Await asynchronous
  work and consume lazy outputs. Excluding work from the timer does not remove its cost.
- Warm up where appropriate, take enough repetitions to understand variation, and report the
  aggregate and spread. Preserve raw observations. Compare medians or another agreed statistic;
  do not compare the slowest baseline with the fastest candidate. Investigate noisy or trivial
  durations rather than publishing a dramatic ratio.
- Distinguish cold start, warm steady state and cache hits. Include cache/index construction,
  invalidation and memory where the real workload pays for them. State the amortization assumptions.
- Check small, typical, large, skewed and boundary inputs relevant to the contract. Compare
  outputs/errors with an independent oracle or characterized original where practical. A faster
  algorithm that changes tie order, precision, validation or failure behavior is a different result.
- Report CPU/memory, startup, latency tails, throughput or provider costs when the tradeoff makes
  them material. Do not buy more resources silently or hide a regression in another required target.

For lower-is-better duration, speedup is baseline duration divided by candidate duration on a
comparable statistic. Give actual durations as well as the ratio. If a measurement cannot be
obtained, report an estimate as an estimate and leave empirical success unclaimed.

## What would justify a limit?

| Evidence | What it supports |
| --- | --- |
| Several implementations plateau | Best result among the attempts under these conditions; no universal floor. |
| A profile shows most time in parsing or I/O | A measured bottleneck to investigate. Check whether the same data needs the same processing, without discarding required validation. |
| An externally imposed minimum delay lies on the mandatory serial path | A conditional lower bound while that contract and path hold. State why it cannot overlap or be removed. |
| An argument about required work under a specified computational model | A bound within those assumptions; asymptotic work alone does not determine an exact wall-clock floor. |
| A solver checks a finite model or bounded state space | Evidence for that model and bounds, not a proof of all deployed behaviors. |

Write down the supposedly unavoidable work, the assumptions making it unavoidable, and the
experiment or argument supporting it. Search for an alternative formulation that avoids the
assumption while preserving the contract. If none has been established, say the true limit is
unknown. A measured baseline is not a lower bound; repeating “impossible” does not strengthen it.

## Adapt the metric to the task

**Substantial code reduction.** Define what is being reduced: maintained source, duplication,
dependencies, generated output, or package size. Measure the same scope before and after.
Keep tests and required behavior. Minifying lines, moving logic to an uncounted file/package,
deleting documentation, or removing compatibility paths without authorization does not establish
simplification. Explain the eliminated responsibility or duplication and any new dependency cost.

**Historical bugs into regression properties.** Obtain the actual bug/reproducer list; do not
invent history. Derive a meaningful invariant, generators, boundary cases and shrinkable
counterexamples where appropriate. Use known reproducers or a safe isolated faulty version to
check that the property catches the defect. Report which bugs are covered and which are not;
passing examples or high line coverage does not mean every bug has been prevented.

**Implicit invariants.** Derive candidates from interfaces, state transitions and observed
requirements. State each domain and assumption. Produce a proof under those assumptions, a
concrete counterexample, or a named unresolved obligation. Do not manufacture a formal proof from
tests, silently tighten a precondition, or claim completeness for invariants not examined.

## If comparing prompts themselves

This is optional experimental work, not a prerequisite for every optimization. Use the same
starting revision, inputs, tools, model/version and resource budget; start independent sessions
when available and authorized. Separate variation across agent-generated implementations from
variation in benchmark timings of one implementation. Keep failed trials and report the range
and correctness results. Changing several prompt conditions together cannot establish which
condition caused a gain. No new external agent service or paid run is authorized by the skill.
