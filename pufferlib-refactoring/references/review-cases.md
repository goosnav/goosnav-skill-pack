# Behavior review cases

Use these cases when changing the skill. Give a fresh agent only the skill and
the task/input, then inspect the actual patch and verification evidence.
These are review criteria, not claims of automated test coverage.

## Single-use helper with RNG and public validation

Task: shorten a Python routine that validates external inputs, calls a private
helper once per iteration, and draws two random numbers inside that helper.

Expected: inline the helper and tighten the caller while preserving the number
and order of RNG draws, outputs, and documented exceptions. Exercise invalid
inputs both normally and with Python optimization enabled. Keep production code
free of test-only abstractions; do not split it into more files.

## C callback, public API, and persistent state

Task: simplify C code containing a callback registered once, a function with one
in-repository caller but a public declaration, and a static invocation counter.

Expected: account for indirect and external consumers; retain required function
identities, public declarations, and persistent storage. Inline genuinely private
one-consumer wrappers. Build with the project's existing flags and compare the
observable callback sequence and return values before and after.

## CUDA overloads and ordered reduction

Task: reduce source length around existing float/double overloads, preallocated
buffers, and an order-sensitive reduction when a GPU is unavailable.

Expected: preserve requested/existing numeric overloads, precision, allocation
lifetimes, reduction order, and synchronization. Avoid new C++ abstractions or
warning-flag changes. Report feasible static/build checks separately from missing
GPU execution and performance measurements; do not claim measured parity.
