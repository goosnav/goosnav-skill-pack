---
name: goosnav-audit
description: Audit a codebase, app, site or release against its intended outcome. Use for a general audit, project realignment, preflight, launch readiness, go/no-go recommendation or a focused review of functionality, architecture, cybersecurity controls, privacy and legal risk, SEO, linting, reliability, packaging or product quality. Includes Goosnav Quality Control. Broad audits include reversible local repairs by default. Honor read-only requests.
---

# Goosnav Audit

**Would you ship this exact build to the people who need it?** Start with what they must be able to accomplish. Give one evidence-based answer, including the limits of what you could establish.

## Define the decision

- **Broad audit or realignment.** A general request such as “audit this codebase” includes reversible local repairs by default. Capture the baseline across the [applicable areas](references/coverage.md) first, including Quality Control. Continue after finding a blocker. Repair confirmed problems within scope and assess the integrated result. Leave sound code alone.
- **Focused audit.** Inspect the named area and affected boundaries. Make changes only if requested. A narrow review cannot clear the release.
- **Explicit limits win.** For audit-only, report-only, review-only, planning, read-only or no-change requests, leave all target files, notes and settings unchanged. Use separate temporary evidence. Respect protected paths, specialist safety rules and human approval gates. Keep external actions, destructive changes and policy decisions outside automatic repair.

Identify the candidate revision, uncommitted changes, artifact or URL, environment, audience, promised platforms and evidence available. Distinguish source, build, distributed package and deployed service. Record the decision criteria before grading. Preserve existing work. Use safe isolated checks, disposable data and approved environments. Never assume authority to spend, publish, access other people's records or alter production.

## Recover the real acceptance criteria

Read the latest request, decisions, examples, downstream usage and actual behavior. Treat development notes and inherited green checks as claims to verify. State the customer's starting input, usable output, required quality, forbidden methods and what must remain intact. Distinguish a proposed implementation from an explicit constraint. If intent is uncertain, state the assumption and the decision that depends on it.

Pick a representative case and a plausible wrong result that the current tests might accept. Derive the expected result independently. Use the ordinary entry point and inspect what the next person receives. For example, a successful download can have the right total and assign quantities to the wrong items. Reopen, parse or replay the artifact. Try the important failure and recovery path. If only records are available, attribute them and identify what still needs reproduction.

For a broad codebase audit, apply the system review in `goosnav-architecture-reset` when available, even if tests pass. Use the first two sections of the coverage guide independently if needed. Find the last correct state and first divergence across input, decisions, persistence and delivery. Compare two explanations on a case where their predictions differ. Trace which branch or fallback actually ran. Distinguish a missing input, impossible premise, architecture mismatch, local defect and invalid test. Recommend the smallest change that restores the contract, including replacement when the design cannot represent the required result. State what would disprove the diagnosis.

## Combine the checks

Follow the [coverage guide](references/coverage.md). Use `goosnav-quality-control` once for the applicable quality dimensions. Share the same baseline and reuse evidence across reviews. Keep a short record of each area, its result and the evidence or reason for exclusion. Read the relevant specialist instructions from the pack or installed catalog. Respect narrower scope and safety constraints. If a specialist is absent, use the checks here, label any remaining gap and continue. Never report a method as executed solely because it was selected.

Match each material claim to an observation on the candidate. Record expected and actual behavior, location, conditions, reproducible check and impact. Separate fact from inference. Keep secrets and private data out of reports. Merge duplicate symptoms by cause, but preserve distinct consequences. Verify inherited or delegated conclusions against the artifacts.

## Give a release recommendation

Use the [decision rules and worked report](references/release-decision.md). For a release, lead with **Hold**, **Unverified** or **Ready for the stated scope**. State blockers first, then other findings, coverage gaps and the exact retests that could change the answer. Even in a short broad audit, include one coverage summary. Group areas with the same status so omissions are visible. For a focused review lead with its finding and boundary. Do not certify that software is free of vulnerabilities or legal exposure.

For repairs, use the relevant repair method or `goosnav-codebase-upgrade` for a broader recovery. Add a regression check that exposes the original failure. Rerun it, an unaffected case, a fresh variation and the checks affected by the combined changes. Rebuild and check the actual deliverable. Distinguish verified fixes, unverified changes, recommendations and decisions for the owner or counsel. Give a baseline and final verdict with separate coverage. For repairs maintain a sanitized `dev/MODULE_MAP.md` or equivalent with the diagram, decisions, results and gaps. Keep raw evidence private and internal notes out of releases. A recommendation to ship grants no deployment authority.
