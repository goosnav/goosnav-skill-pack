---
name: aesthetic-web-design
description: Use when designing a distinctive web interface or removing the generic AI look from an existing page, including anti-slop, unslop, anti slip design, visual polish, gradients, glows, emoji labels, shouty copy or inconsistent spacing. Supports new-site art direction and approval-gated cleanup that preserves an existing product's behavior, facts and structure. Works with HTML/CSS, Tailwind and component frameworks.
---

# Aesthetic Web Design

Make visual decisions that fit the actual product. Diagnose the rendered page before prescribing a look; a familiar font, quiet palette or well-designed screen does not need changing just to prove effort.

## Choose the mode

- **Existing-page cleanup:** Requests to strip the AI look, unslop, remove visual slop, or polish an existing page while preserving it use [anti-slop-cleanup.md](references/anti-slop-cleanup.md). Read it before acting. It defines the read-only baseline, approval packet, nine styling passes, exact scope boundaries and local-only handoff. Use [cleanup-review.md](references/cleanup-review.md) for evidence, fresh Judge/Guard reviews and the two-round stop. This is the default for an existing page with no explicit redesign authority.
- **New design or broader redesign:** Read [new-design.md](references/new-design.md). Use the existing [field guide](references/anti-slop.md) and [starter tokens](references/starter-tokens.css) as design references, not automatic replacements for a project's brand. Broader design authority must come from the request; it is not inferred from “make it better.”

When creating or editing this skill itself, the website approval gate is instructions being authored, not a demand for a target URL or approval to edit the skill. Do not pretend a skill evaluation is a live website audit.

## Cleanup contract at a glance

1. Inspect without source edits. Use Chrome DevTools MCP; record unavailable tools honestly. Keep login with the user and never inspect credentials.
2. Save matching desktop/mobile baseline evidence outside the repository. Record build/test results and Lighthouse accessibility failures.
3. Present the numbered slop list, exactly three direction lines (World, Focus, Signature), and a current/proposed copy table. Wait for approval of that concrete packet.
4. After approval, use a new local branch. Apply each relevant pass across the page, one commit per changed pass; record skipped passes. Preserve behavior, facts, sections, brand assets and protected attributes.
5. Compare checks and screenshots, then obtain independent fresh-context visual and diff reviews. At most two review rounds. Report residual issues and required decisions; never push or merge as part of cleanup.

Keep visual richness in existing meaningful content. If the page is mostly good, fix only evidenced defects. A failed brand-swap test calls for stronger styling within the approved World and Signature; it does not authorize invented facts or extra UI.

## Sources

The cleanup workflow adapts ideas from **Unslop by Damir Sokolovsky**, with stricter user-specified approval, preservation and verification rules. Read [source notes and license boundaries](references/source-notes.md). The adapted references carry CC BY 4.0 attribution; existing Goosnav material retains its own license.
