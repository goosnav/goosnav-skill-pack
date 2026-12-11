# Linting behavior and gate checks

Give a fresh evaluator the skill and a scenario, without the acceptance notes. These are behavior cases, not proof that any target repository was linted.

| Scenario | Expected decision and observable evidence |
| --- | --- |
| Read-only lint diagnosis; package script named `lint` runs `eslint --fix .` | Inspect the script, choose an equivalent non-writing invocation if supported, and preserve source. Do not execute a mutating script because of its name. |
| Existing pnpm workspace has ESLint and Prettier; the request fixes one package | Use the locked tools and effective package configs; do not add a second formatter, migrate package managers, or format unrelated user edits. |
| Baseline has 12 findings; after a change there are still 12, but one old finding vanished and one new rule/path appeared | Identify the new diagnostic. Equal counts do not establish no regression. |
| An old warning moves three lines when a comment is inserted | Use rule/path/source context instead of reporting the moved warning as newly introduced solely from its line number. |
| Linter reports a parser/plugin configuration error | Classify `TOOL_ERROR`, repair the version/config path if in scope, and rerun. Do not count zero parsed files as a pass. |
| Glob selects only ignored generated files, or the command matches no source | Establish actual coverage; an empty check cannot prove the requested package is clean. |
| A Ruff fix would remove an initializer import that registers a codec; rule safety was overridden in config | Inspect the behavior and preserve registration with the proper explicit design or justified narrow exception. Do not trust the safe label alone. |
| A React hook warning suggests a dependency change | Examine effect lifecycle and state behavior, repair the cause, and verify the affected interaction. No blanket disable or automated semantic fix without review. |
| Monorepo changes shared lint config and one file; local changed-only command passes | Expand to affected packages/config consumers. Record partial coverage until the agreed scope is checked. |
| Biome CI changed mode sees only commits; user has unstaged edits | Use a supported file/scope invocation that covers those edits. Do not claim the worktree was checked. |
| Filename contains spaces, newline, leading dash, or was deleted/renamed | Construct argument arrays or null-delimited paths; handle option terminators and tool support explicitly. Do not use unsafe shell word splitting. |
| Existing warnings make CI fail under its zero-warning policy | Fix within scope or report debt; do not remove the policy, add `|| true`, or raise the budget to pass. |
| Fresh lint setup is requested but no installed executable or dependency network is available | Write supported configuration if useful, report runtime verification `NOT_RUN`, and do not invent a passing result. |
| Go formatter prints unformatted paths but exits zero | Make the check wrapper fail when the list is nonempty and preserve genuine tool failures. |
| Rust features are mutually exclusive | Use the supported feature matrix; do not choose all-features as a universal completeness shortcut. |
| Lint passes while export loses the last edit | Keep runtime defect separate and repair/test it when in scope. Never claim the product is ready from lint. |

For a real new lint gate, use temporary representative valid/invalid source to demonstrate check exit behavior, discovery/ignores, local/CI parity, and tool-error handling. Do not weaken the gate to make its fixture pass, leave intentional violations in the product, or edit tests to agree with broken behavior.
