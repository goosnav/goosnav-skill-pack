# Stack-specific choices

Read the applicable row, inspect installed versions and scripts, then adapt. Commands below show tool semantics; resolve them through the existing pinned environment. They do not authorize downloading a tool or assume a particular package manager. Test new flags against the installed version's help and official documentation.

| Stack | First evidence to inspect | Check/fix distinction and important limits |
| --- | --- | --- |
| JavaScript / TypeScript | Package scripts and lockfile, ESLint flat/legacy configuration for its version, Biome configuration, formatter ownership, framework processors, `tsconfig` and workspace roots | ESLint without `--fix` checks; `--fix-dry-run --format json` can preview fixes. Prettier `--check` checks formatting and `--write` mutates. Biome `ci` is non-writing but its configured formatter/linter/assist scope must be understood. Do not run all three over the same formatting rules. |
| TypeScript projects | Existing `typecheck`/build command, project references, framework-generated types | Type checking is a separate gate. `tsc --noEmit` is appropriate only when compatible with the project; use the existing build/reference workflow otherwise. Do not pass a few filenames and accidentally bypass project configuration. Vue/Svelte/framework templates may need their native checker. |
| Python | `pyproject.toml`, Ruff/Flake8/Pylint/Black/isort configuration, lock/env manager, supported Python version, type-checker settings | Ruff `check` and `format --check` are separate; `check --fix` and `format` mutate. Inspect rule-specific safety overrides before treating default fixes as safe. Avoid `--unsafe-fixes` by habit. Mypy/Pyright and tests remain separate evidence. Preserve public re-exports, annotation evaluation, side-effect imports, and supported interpreter syntax. |
| Go | `go.mod`, `go.work`, toolchain/build tags, generated sources, current vet/staticcheck/golangci-lint setup | `gofmt -l` lists differences but a nonempty list alone does not provide a failing CI exit code: the check wrapper must test for output. `gofmt -w` mutates. `go vet` and the repo's chosen analyzer check different concerns. Choose actual modules/tags; do not assume `./...` from a workspace root covers everything. |
| Rust | `Cargo.toml`, lockfile, toolchain file, workspace members, feature/target matrix, lint policy | `cargo fmt --check` checks formatting; `cargo fmt` mutates. Clippy analyzes code and may compile build scripts; use the agreed targets/features. Do not enable `--all-features` where features are mutually exclusive or require unavailable systems. Add `-D warnings` only when it matches the agreed warning policy. |
| Shell | Interpreter/shebang, shellcheck/shfmt configs, sourced libraries, supported platform | Check the declared shell and external-source policy. Use the existing formatter's diff/check mode. A Bash-only rewrite can break a POSIX launcher; quote paths and preserve exit/cleanup behavior. Do not run scripts just to lint them. |
| CSS, HTML, Markdown, YAML, JSON | Stylelint/HTML/template/markdown/YAML tooling and existing formatters; embedded-language processors | Follow the actual dialect and generator ownership. Keep meaningful HTML semantics, intentional Markdown line breaks, CSS cascade/fallback ordering, and YAML scalar types intact. A formatter is not an accessibility or deployment validator. |
| C/C++, C#, JVM, other ecosystems | Compile database/build graph or native project configuration and existing analyzers | Prefer configured clang-tidy/clang-format, .NET analyzers/format checks, Checkstyle/Spotless, or the established native tools. Preserve compiler flags, public ABI, precision, ownership, and target differences. Do not impose a JS/Python policy or a speculative analyzer migration. |

## Minimal command contract

Keep the concrete contract in the repository's existing contributor documentation or task record:

```text
Package and working directory:
Runtime/tool/plugin versions and their lock source:
Authored source included; generated/vendor/output excluded and why:
Non-writing lint command and warning policy:
Non-writing formatter check:
Type/build/test commands needed for this change:
Explicit fix command, scope and preview/review method:
CI entry point using the same policy:
Baseline findings and any unavailable checks:
```

Do not paste placeholders into production scripts. A single command may implement several checks, but record which checks it actually performs and preserve failure propagation.

## Examples of sound scope decisions

- A two-file React repair uses the existing ESLint and formatter. If effect dependencies change, run the relevant interaction/regression checks; do not add Biome or turn off the hook rule.
- A formatter-policy change affects every package that inherits it. Test representative file types and the agreed package scope, rather than claiming two changed files prove repository-wide compatibility.
- A Python import cleanup preserves explicit public exports and initializer imports with side effects. Choose an appropriate export declaration or narrow justified exception instead of deleting working behavior.
- A tool's changed-only CI mode might compare committed changes with a base ref while excluding uncommitted edits. Read its semantics and verify the actual input set before using it for a local repair.
- A generated client has thousands of style diagnostics. Inspect its generator and exact generated path; keep handwritten wrapper code checked. Do not rewrite the client by hand and lose the fix on regeneration.
