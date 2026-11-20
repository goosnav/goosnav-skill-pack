---
name: pufferlib-refactoring
description: "Simplify existing code using PufferLib's five-pass refactoring method while preserving behavior, performance, and determinism. Use for PufferLib or SKILL_ISSUES.md style requests, removing overengineering and single-use wrappers, reducing unnecessary source length, flattening nested logic, and focused C or CUDA cleanup."
---

# PufferLib Refactoring

Reduce source length without code golfing. Preserve behavior, performance, and
existing determinism. Long files and functions are acceptable; do not split code
into more files to satisfy a size heuristic.

Adapted from PufferAI's [original guide](references/upstream-SKILL_ISSUES.md).
See [source and scope](references/source-and-scope.md) for the pinned revision,
MIT attribution, and portability decisions.

## Establish the baseline

Read the repository instructions, affected code, callers, and build settings.
Keep the existing architecture and contracted module/public boundaries. Identify
observable results and errors, side effects, resource lifetimes, RNG draws,
floating-point order, and synchronization that the refactor must preserve.

Record the relevant existing test/build commands and run a focused baseline when
feasible. For performance-sensitive changes, use the same workload, inputs, seed,
build, and hardware before and after. Count the same production source scope
before and after; exclude tests, generated code, and vendored code.

## Apply the five passes in order

1. **Inline single-use functions and tighten the former call sites.** Check actual
   consumers, including callbacks, registration, exports, and indirect calls.
   Preserve a function boundary when its identity, public contract, recursion, or
   lifetime matters; one textual reference is not proof that it can disappear.
2. **Eliminate redundant defensive checks.** Replace convoluted handling of
   impossible internal states with plain assertions. Preserve checks and recovery
   that define supported input/error behavior. Assertions must have no required
   side effects and must not replace validation that must run when assertions are
   disabled, such as Python optimization or a C build with NDEBUG.
3. **Flatten deeply nested code.** Merge or invert conditionals while preserving
   short-circuit evaluation, side effects, early-exit cleanup, and operation order.
4. **Co-optimize shared functions with their callers.** Inspect all consumers and
   remove needless arguments, wrappers, duplicate work, and conversions together.
   Keep useful shared logic and required interfaces.
5. **Apply syntax and style last.** Use the rules below after the structural
   simplification, subject to explicit repository requirements.

The preservation objective governs every pass. Retain a construct when removing
it would change the contract; explain the specific reason instead of silently
changing behavior to achieve a lower line count.

## General style

- Use a soft 80-column target and a hard 100-column limit for edited code.
- Use four-space indentation. Indent continuations four additional spaces instead
  of aligning them to an opening parenthesis.
- Keep loops and conditionals on multiple lines.
- Use semantic vertical spacing sparingly. Avoid decorative comment dividers such
  as repeated dashes or hash marks.
- Keep tests useful; their length and style do not count toward source reduction.
  Do not add production complexity or compatibility shims merely to ease testing.

## C

- In the PufferLib layout, treat headers as source files rather than declaration
  lists. Avoid new declaration-only headers and unnecessary forward declarations;
  define functions close to first use. Preserve headers required by a public API
  or the existing build.
- Prefer initialization-time allocation for process-lifetime state, with OS
  reclamation at process exit. Keep cleanup required by reusable libraries,
  repeated initialization, or shorter-lived ownership.
- Keep runtime allocation rare and release temporary allocations in the same
  scope. Preserve ownership and failure behavior.
- Remove redundant static, const, and inline keywords only when linkage, storage
  duration, types, and observable behavior remain intact.
- Use macros for constants and constant expressions, not conditional control flow.
- Prefer designated struct initializers, such as foo = {.a = 1, .b = 2}, over
  setter wrappers.
- Avoid additional bare scoping blocks; disambiguate names instead when lifetime
  and initialization semantics permit it.

## CUDA

- Use a C99-oriented source style within the actual CUDA toolchain. This is a
  style constraint, not a request to compile CUDA as ISO C99.
- Do not introduce the C++ standard library, templates, or classes. Prefer C
  forms over nullptr, static_cast, and other C++ spellings where equivalent.
- Preserve existing or user-directed overloads for different numeric types.
- The upstream build disables unused-parameter and narrowing warnings. In that
  context, omit void casts for unused parameters and redundant numeric casts.
  Check the target build before applying this elsewhere; preserve casts needed
  for numerical behavior or required diagnostics and keep compiler flags intact.
- Apply the C rules above. Preserve reduction order, RNG order, precision, memory
  access semantics, and synchronization.

## Verify and report

Run the focused tests and builds again. Compare deterministic outputs and state,
including error cases affected by removed checks. Measure performance when the
change can affect it; do not infer a speedup from shorter source.

Report the simplification, consistent before/after source counts, commands and
observed results, any contract-driven exceptions, and unavailable measurements.
If no compatible toolchain or GPU is available, identify the unverified behavior.
Keep the patch bounded to the requested refactor.

The [review cases](references/review-cases.md) cover assertion semantics,
single-use callback boundaries, and CUDA determinism. The local
[scripts/validate_skill.py](scripts/validate_skill.py) checks this package's
metadata, resources, provenance, and installer syntax; it does not prove a
refactored program correct.
