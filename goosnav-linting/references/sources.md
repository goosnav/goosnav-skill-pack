# Version-aware primary references

Checked on 2026-12-11. Prefer the repository's installed version and configuration over examples for a newer major. The skill selects and verifies the existing tools; it does not bundle or install a linter automatically.

- [ESLint CLI](https://eslint.org/docs/latest/use/command-line-interface): non-writing checks, fix previews, rule/configuration options, exit behavior.
- [Prettier CLI](https://prettier.io/docs/cli): check versus write, quoted globs, and separate formatting/tool-error exit codes.
- [Biome CLI](https://biomejs.dev/reference/cli/): non-writing CI checks and the scope of changed-only modes. Recheck those semantics for the installed version.
- [Ruff linter](https://docs.astral.sh/ruff/linter/): fix safety, configured overrides, suppression, and exit codes.
- [TypeScript CLI](https://www.typescriptlang.org/docs/handbook/compiler-options.html): project selection and compiler options.
- [Go formatting](https://go.dev/blog/gofmt) and [vet](https://pkg.go.dev/cmd/vet): distinct formatting and suspicious-code checks.
- [Clippy usage](https://doc.rust-lang.org/clippy/usage.html): target/feature choices and lint configuration.

Scope selection, baseline comparison, dirty-worktree preservation, and evidence reporting are this pack's workflow guidance. Tool output is evidence within its checked scope, not a certification of product behavior.
