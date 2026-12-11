---
name: goosnav-linting
description: Set up, run, diagnose, or repair repository linting, formatting, and related static checks across languages and monorepos. Use for lint failures, safe autofixes, incremental lint-debt cleanup, formatter conflicts, or aligning local checks with CI. Preserve behavior and existing toolchains; distinguish lint findings from tool failures, type errors, tests, and security evidence.
---

# Goosnav Linting

Make the code easier to change and the checks trustworthy. A useful lint setup catches mistakes early, runs predictably, and agrees with CI. A green badge obtained by hiding files, lowering rules, or discarding behavior is a regression.

## Match the request

- **Inspect or diagnose:** read configuration and run appropriate check-only commands; explain the cause without rewriting source or policy.
- **Fix:** repair in-scope findings, use reviewed automatic edits where appropriate, and verify both the checks and affected behavior. Do not migrate the toolchain as a side effect.
- **Set up:** choose a minimal stack-native toolset, pin it through the repository's existing dependency mechanism, define check/fix commands and scope, and wire non-mutating checks into the existing verifier or CI when requested.
- **Migrate or clean the whole repository:** establish an explicit compatibility and rollout plan. Keep mechanical formatting distinct from behavioral edits. This scope comes from the user, not from discovering old lint debt.

Use [stack recipes](references/stack-recipes.md) only for the languages present. Use [review cases](references/review-cases.md) to test decisions and setup behavior. Those examples are not commands to run blindly.

## Discover the actual lint contract

Read repository and package instructions, the current diff including staged/unstaged/untracked files, manifests, lockfiles, tool versions, configurations, ignore rules, editor settings, hooks, generated-file headers, and CI. In a monorepo, record the working directory and effective configuration for each affected package. Nested overrides, framework processors, plugin versions, and project references can change the result.

Prefer the repository's documented commands and pinned local tools. Inspect the script before running it: a script named `lint` may invoke fixes, a build, code generation, a network service, or deployment. Linters can execute configuration and plugins. Use the authorized execution environment, avoid ambient production secrets, and do not fetch or run an arbitrary latest binary through `npx`, `dlx`, `curl`, or an installer just to get a result. Within an authorized setup, add only necessary compatible development dependencies using the established package manager and lockfile.

Keep a small working record, in the existing task notes when useful:

| Scope / working directory | Tool and resolved version | Configuration | Check-only command | Fix command | Source and exclusions | Exit/warning policy |
| --- | --- | --- | --- | --- | --- | --- |

Resolve existing conflicts before adding another tool. One formatter should own each file type; one clear rule owner should enforce each concern. Keep lint, format, type checking, build, tests, dependency/security checks, and browser checks separately identifiable even when a canonical verifier composes them. A linter's accessibility rules do not prove a usable interface.

## Establish a truthful baseline

Run the smallest meaningful check-only baseline, preserving raw diagnostics and exit codes. Record the tree state, directory, command, scope, tool version, and any warning policy. Do not pipe away the real exit status, append `|| true`, or call a tool/configuration crash a source-code finding. Preserve sensitive output locally and report only necessary excerpts.

Classify outcomes as `PASS`, `FINDINGS`, `TOOL_ERROR`, `NOT_RUN`, or `PARTIAL`. `PASS` requires that the intended files were actually checked under the intended policy. An empty match, entirely ignored source, truncated diagnostics, missing executable, incompatible parser, or skipped package is not a clean result. Inspect representative first-party files and effective rules where discovery is uncertain.

Distinguish new findings from pre-existing debt using the baseline tree and diagnostic identity: rule, path/symbol, and relevant source context, not just total count or line number. If one old warning disappears and one new warning appears, the count is unchanged but the change introduced debt. Where an older revision is needed, use an isolated copy; do not disturb the user's checkout or run a blanket stash/reset.

For a narrow task, fix introduced and directly affected findings, and report remaining unrelated debt. For an authorized whole-repo cleanup, finish the full agreed scope. A new no-regression baseline or suppression policy is a deliberate policy change, not something to add silently because the baseline fails.

## Repair in a reviewable order

1. Resolve execution/configuration errors: wrong directory, incompatible locked versions, missing parser/project inputs, stale generated declarations, or conflicting configuration. Do not solve a configuration failure by disabling the affected rules.
2. Address correctness and semantic diagnostics before cosmetic churn. Understand callers, types, side effects, async behavior, and error paths. An unused import may register a plugin; a dependency-array change may alter effects; replacing a value with `any` can conceal a contract error.
3. Preview automatic fixes where the tool supports it, or apply them to an isolated copy and review the diff. Restrict the file set to authorized work. Treat a tool's safe-fix label as useful evidence, not a guarantee; inspect configured safety overrides and plugins. Unsafe fixes require semantic review and relevant behavior checks, not merely an extra flag.
4. Apply mechanical formatting with the existing owner and options. Avoid reformatting unrelated user edits, generated/vendor files, snapshots, or the whole repository for a small repair. If a shared formatter/config change necessarily affects many files, report its reach and handle it as the requested policy/migration scope.
5. Re-run the affected check without write/fix flags. Inspect the complete diff for removed logic, changed public APIs, modified data/fixtures, accidental lockfile churn, or source files that became ignored. Run type/build/tests or a concrete interaction check where the edits can affect behavior; no new test suite is needed for a purely mechanical change with adequate existing checks.

Fix the generator or template for generated-code problems, then regenerate through the documented path when authorized. Keep an output exclusion precise and justified. Never exclude a first-party source tree because it is noisy. A narrowly scoped suppression can be legitimate for a documented false positive or necessary interop constraint: use the smallest rule/location, explain why the alternative is wrong, and retain verification. Do not add blanket disables, mass `noqa`/`eslint-disable`, broad type ignores, weaker warning budgets, or weakened tests to manufacture success.

## Keep feedback fast without shrinking the promise

During iteration, check changed files when rules are truly file-local. Build the file list from Git safely, with null-delimited paths or an argument array; handle spaces, renames, deletions, untracked files, and leading dashes. Confirm whether a tool's changed/staged mode includes the user's actual changes. Do not equate committed-only checks with worktree coverage.

Package/project-aware type rules, import graphs, shared configuration, lockfiles, generators, and public interfaces often require the affected package or dependency closure. Run the full agreed check scope before declaring the cleanup complete. A changed-files pass can be reported as `PARTIAL` while broader work remains.

Reuse tool-supported caches keyed by the relevant source, configuration, tool/plugin versions, and dependencies. On a suspected cache discrepancy, perform one fresh check and diagnose it. Parallelize independent read-only checks only when CPU/memory budgets permit and outputs do not conflict. Do not run competing formatters/fixers concurrently or repeatedly rerun a green unchanged suite.

## Set up a maintainable gate

Choose a small rule set that matches the runtime, framework, and repository conventions. Prefer correctness, likely mistakes, and consistent mechanical formatting over enabling every stylistic rule. Do not impose universal line length, complexity, public-symbol, or file-size thresholds across unrelated languages. Add domain-specific rules only when they enforce a real contract and have manageable false positives.

Use stable commands such as the project's equivalents of `lint`, `lint:fix`, `format:check`, and `typecheck`; preserve existing names when clear. Check scripts must not rewrite source. CI should use the same locked tool versions, working directories, file scope, and error/warning policy as local verification, propagate failures, and avoid automatic fix commits. Respect the repo's CI platform and permission model. Do not create branch-protection rules, install machine-global hooks, or change repository settings unless requested.

For a new setup, prove that a representative valid file passes and a deliberate supported violation fails in disposable fixtures or a temporary copy. Confirm that ignores exclude intended artifacts while first-party code remains checked. Remove the probe afterward. Verify local/CI command parity and tool-error handling. If dependencies or CI execution are unavailable, leave those checks `NOT_RUN`; a configuration file alone is not evidence of a working gate.

## Finish with evidence

Report what was fixed or configured, exact commands and directories, checked scope, results, meaningful remaining findings, and any unrun behavior/CI checks. Distinguish a clean affected package from a clean repository. Do not claim runtime correctness, accessibility, security, or release readiness from lint alone.

When maintaining this skill, run its validator, the pack validator, and realistic cases in [review cases](references/review-cases.md). Current primary references and version cautions are in [sources](references/sources.md).
