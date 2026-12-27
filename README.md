# Goosnav Skill Pack

Reusable Agent Skills for software engineers and founder-operators who need working products, honest evidence, and low-drama operations. Primary skills live at the repository top level and are installed together by default. Secondary, composable protocols live under `extra-skills/` and remain individually installable.

## Primary skills

| Skill | Use it when |
| --- | --- |
| `goosnav-software-productization` | A working local product needs gated cross-platform distribution, later SaaS/mobile expansion, or the existing M1a launcher protocol. |
| `goosnav-mvp-delivery` | An idea must become a complete, launchable vertical slice with a shared core, GUI/CLI, fixtures, verifier, and proof. |
| `goosnav-codebase-upgrade` | A partially working MVP needs adversarial health audits, specialist repairs, end-user/browser proof, security hardening, honest docs, and GitHub readiness. |
| `goosnav-website-legal-audit` | A website needs a concise, accessible privacy policy, truthful privacy disclosures, applicable notice/consent/data controls, and evidence-based checks for COPPA, fonts, replay, marketing, renewals and DMCA. |
| `goosnav-modular-coding-method` | Code must be built one contracted, testbenched black-box module at a time, with human sign-off between bricks and a growing assembly proven at every rung. |
| `nasa-v-model` | An idea must become a complete, traceable specification suite (ConOps → requirements → architecture → detailed design → V&V, with a traceability matrix) before anyone writes code. |
| `optimized-web-app` | A task-focused web app needs fewer steps, intuitive controls, restrained copy, device-appropriate handoffs, and proof that its default workflow produces the right result. |
| `aesthetic-web-design` | Design a distinctive new interface or remove visual AI slop from an existing page with an approval-gated styling pass, matched desktop/mobile evidence, and independent visual/diff reviews. |
| `goosnav-comics-branding` | Design or copy must follow the Goosnav Comics brand standard (GC-BRD-001 Rev B) — web pages, shop, social, ads, email, packaging copy. Ships the brand bible and quick-reference PDFs. |
| `minimal-html-web-design` | A page should be built from plain, semantic HTML with little or no CSS — highly functional, fast, accessible, and still sensibly organized. |
| `humanize-english-asd-ste100` | All prose the agent writes (comments, markdown, docs, commits, stories) must follow ASD-STE100 Simplified Technical English (Issue 7, 2017). Ships the spec PDF and a manual-download zip. |

## Supplemental skills

| Skill | Use it when |
| --- | --- |
| `goosnav-parent-verification` | Delegated agent work must be reconciled against the actual diff, rerun, browser-smoked, classified, and cleaned. |
| `goosnav-local-first-workbench` | A polished browser workbench should run locally, preserve deterministic state, edit workflows, and export portable artifacts. |
| `goosnav-revenue-validation` | Useful software needs a concrete offer and a truthful outreach/signal ledger without invented traction. |
| `goosnav-agentic-orchestration` | Claude, Codex, or local models need bounded assignments, evaluator contracts, recovery handoffs, and an anti-repeat loop. |
| `goosnav-research-simulation` | A research, agent, society, or simulation product needs a deterministic constrained core, replay artifacts, and explicit fictional/safety boundaries. |
| `goosnav-web-to-client` | An authorized browser workflow should become a faster direct client/CLI using sanitized HAR evidence, weakest-hypothesis protocol discovery, fixture replay, and explicit mutation gates. |
| `goosnav-codebase-architecture-flow` | A developer needs an evidence-backed visual map of modules, dependencies, and process flows with interactive HTML, GitHub SVG, and local PDF output. |

Use the narrowest skill that owns the immediate outcome. Combine skills through their handoff artifacts: for example, MVP Delivery can hand a candidate to Parent Verification, Local-First Workbench can hand a product to Software Productization, and Revenue Validation can consume the proof artifact from either. Modular Coding Method consumes a `nasa-v-model` architecture as its module map and hands finished subsystems to Codebase Upgrade or Software Productization.

## Layout

Each skill directory is independently installable and contains `SKILL.md`, `install.sh`, `install.ps1`, and a local validator under `scripts/`. Detailed guidance lives in each skill's `references/`; the software-productization directory also carries its launcher assets. Pack-level installers intentionally discover only top-level skill directories, so supplemental skills are not installed unless selected explicitly.

```text
goosnav-skill-pack/
├── README.md
├── install-all.sh        # ./install-all.sh  (no args = install all for the user)
├── install-all.command   # macOS: double-click to install all
├── install-all.ps1
├── validate-pack.py
├── .gitignore
├── goosnav-software-productization/
├── goosnav-mvp-delivery/
├── goosnav-codebase-upgrade/
├── goosnav-website-legal-audit/
├── goosnav-modular-coding-method/
├── nasa-v-model/
├── optimized-web-app/
├── aesthetic-web-design/
├── goosnav-comics-branding/
├── minimal-html-web-design/
├── humanize-english-asd-ste100/
└── extra-skills/
    └── goosnav-<supplemental-skill>/
```

## Install all primary skills

macOS or Linux — installs every primary skill for the current user, no arguments needed:

```bash
./install-all.sh
```

On macOS you can also just **double-click `install-all.command`** in Finder; it runs the same thing.

Repository-scoped (optional):

```bash
./install-all.sh --repo /path/to/repository
```

PowerShell equivalents (Windows) — `-Scope User` is the default, so bare invocation installs for the user:

```powershell
.\install-all.ps1
.\install-all.ps1 -Scope Repo -RepoPath C:\path\to\repository
```

To install one primary or supplemental skill, run the corresponding script from that skill directory with the same mode. For example, `./extra-skills/goosnav-parent-verification/install.sh --user`. On macOS every skill directory also carries its own **`install.command`**, so double-clicking that file in Finder installs just that skill for the current user; it reports the failure and waits rather than closing the window if anything goes wrong. Installation copies only that skill into `.agents/skills/<skill-name>`, replaces an older canonical copy, and removes only same-name legacy copies from `.codex/skills` and `.claude/skills`. Installers refuse missing repository roots, filesystem roots, and destinations nested inside their own source skill.

## Safety and data rules

- Installation is local source-to-destination copying. No installer downloads code or contacts a network service.
- Installers strip `.DS_Store` from the staged copy, so Finder metadata never reaches an installed skill. Source folders are left untouched.
- Never place credentials, customer data, personal outreach data, production exports, or user workspaces in this pack.
- Treat fixture/sample modes as visibly fictional and deterministic. Never pass their output off as observed customer or market evidence.
- Use owner gates before sending outreach, spending money, publishing, deleting data, or performing irreversible external actions.
- Keep local services loopback-only by default. Validate all imported paths and exported archives.
- Completion claims must cite commands, artifacts, and observed results; untested platforms and blocked external actions stay explicit.

## Validate the pack

```bash
python3 validate-pack.py
for validator in goosnav-*/scripts/validate_skill.py; do python3 "$validator"; done
for validator in extra-skills/goosnav-*/scripts/validate_skill.py; do python3 "$validator"; done
find . -mindepth 2 -maxdepth 2 -name install.sh -exec bash -n {} \;
find extra-skills -mindepth 2 -maxdepth 2 -name install.sh -exec bash -n {} \;
git diff --check
```

PowerShell parser checks run automatically from `validate-pack.py` when `pwsh` is available.

## Cloudflare security audit

`security-audit/` vendors the [Cloudflare security audit skill](https://github.com/cloudflare/security-audit-skill), with the upstream revision recorded in `UPSTREAM.json` and its MIT license retained. Install it with `bash security-audit/install.sh`, or use the pack installers. The upstream audit workflow requires independent agents and isolated local validation; it does not probe production services. The local [website-risk companion](security-audit/WEBSITE-RISK-AND-HARDENING.md) adds fourteen practical launch checks and a separate, explicitly authorized source-hardening mode. Audit-only requests remain read-only, and external settings or unrun checks remain explicit owner actions.
