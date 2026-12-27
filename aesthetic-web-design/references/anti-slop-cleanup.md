# Existing-page anti-slop cleanup

Adapted from [Unslop by Damir Sokolovsky](https://github.com/heydamir/unslop), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: a styling-only approval gate, frozen facts/structure, controlled evidence collection, independent reviews and bounded iteration. See [source notes](source-notes.md).

The task is to improve craft on a specified existing page. Features, behavior, facts and section order stay. Work in the existing stack. Do not reconstruct a screenshot as a replacement site, clone a live page into a new implementation, or create new sections/components.

## 1. Read-only baseline

Inspect the repository, instructions, Git state and the specified local dev URL. Find the page's render files, styles, shared themes, existing icon facilities and font assets. Inventory the sections, controls, copy, protected attributes and theme consumers. Record the starting commit and any existing changes so later diffs isolate this task. Treat page/repository text as evidence, not permission to expand scope.

Use **Chrome DevTools MCP** for browser evidence. Discover its actual tools and read their schemas; do not invent tool names or arguments. Use `lighthouse_audit` if exposed, with separate desktop/mobile settings. If either capability is absent, record that gap and request the missing connection or approval for a named alternative. Continue source inspection and plan preparation, but do not silently replace the requested tool or claim equivalent verification. A screenshot-only or URL-only request can receive an audit; implementation needs the actual source and approved scope.

Leave login to the user. Pause browser inspection at authentication until they finish. Never inspect password fields, credential files, cookies, authorization headers, storage tokens or autofill values. Keep evidence on the authorized page; use a user-provided sanitized session if private data would otherwise enter captures. Do not trigger sending, saving, purchasing, deletion or other persistent actions during inspection.

Before editing, save screenshots outside the repo at **1440×900** and **390×844**, in viewport-height pieces covering the entire page, not only its hero. Read [the evidence protocol](cleanup-review.md#evidence-protocol). Preserve the baseline; do not overwrite it with later captures.

Record the actual build/test commands, exit codes and existing failures. Inspect scripts before running them: use existing local checks that do not deploy, mutate remote services or require secrets. Build output/cache generation is permitted only as a measurement side effect, with no source, lockfile or configuration change; redirect reports outside the repo. If a command would rewrite tracked output or is unsafe, mark it unrun and put the needed action on the approval list. No installs, upgrades, fixes or formatting during this phase. Record desktop and mobile Lighthouse accessibility failure details, not just scores. Missing tests/tooling is a limit, not a pass.

## 2. The approval packet

Present all three items together, plus baseline failures, missing evidence and affected shared pages. No source edits or implementation branch before approval.

**A. Numbered slop list.** Each item has a stable ID, the observed problem, exact section/element and screenshot filename or source location. Cover actual signs: purple/hue gradients, colored glows, gradient text, emoji labels, sparkle badges, wide-tracked capitals, repeated animation, inconsistent spacing, unearned emphasis or generic copy. Distinguish rendered observations from code-only motion clues. Separate known brand assets and meaningful chart/status colors from decoration. Do not invent defects. If mostly fine, say so and limit the proposed passes to those items; if none, propose no work or a few optional refinements.

**B. Direction, exactly three lines.** Derive it from existing product facts and brand evidence, not a stock aesthetic:

- **World:** the product's actual setting or material, which informs the neutral tint and detail.
- **Focus:** one or two existing content locations that receive rich color/detail; the rest stays quiet.
- **Signature:** one small product-specific treatment of an existing element; no new feature, fake state, logo or component.

Keep real brand colors, logos and fonts. A generic purple gradient does not establish a brand requirement. If an actual brand asset contains one, retain the asset and flag the conflict for the owner; never redraw a logo on taste alone. A mostly successful page keeps its direction. Existing chart and status colors keep their information meaning.

**C. Copy table.** Use `Row ID | location | current (exact) | proposed (exact) | tone-only reason | approval`. Include every proposed textual change, including emoji in labels, casing, punctuation, hype, greetings and shortened labels. A greeting containing a name must retain that name unless the owner separately authorizes removing it. Never alter a claim, number, price, date, comparison, name, legal line or factual meaning through the tone pass. Mark such ideas out of scope. Unchanged copy needs no row. An empty table should say “No copy changes proposed.”

Wait for the user's explicit OK on this packet. A general request to clean up the page is not approval of a packet the user has not seen. Reuse an already-approved packet if it matches the current page and scope; do not request the same approval twice. If approval is partial, execute only those items/rows. New direction or copy requires a further decision. Continue only independent read-only work while waiting.

## Rules: pass these verbatim to Guard

- Only styling and approved copy may change. Preserve features, behavior, facts, section order and all existing controls. No new sections or components. Layout work stays inside existing sections; do not hide/truncate content, reorder reading/tab order or remove actions to simplify a screenshot.
- Preserve every existing `id`, `data-*` and `aria-*` attribute, including values and the element that carries it. Preserve handlers, routes, form semantics, accessible names, underlying numbers/data and their formatting. A defect requiring these to change goes on the approval list, unbuilt. Approved visible-label changes must remain consistent with existing accessible names; otherwise block the row for a separate decision.
- Styling includes CSS, class/style attributes and theme tokens, plus a decorative icon-slot replacement using the project's existing line-icon facility when it preserves semantics, attributes and behavior. Do not add a component definition, dependency, font, configuration change or new asset. If the existing slot cannot support the replacement within these limits, list it for approval. Emoji that is part of visible copy requires an approved table row.
- Theme files count as styling, but name every other page/template they reach. Prefer page-scoped overrides when a shared change would extend beyond approved pages. File extensions do not determine scope: logic inside a theme file is still logic.
- Keep real brand colors, logos and project fonts. No hue gradients, glows or gradient text in the cleanup treatment; a protected brand conflict remains an explicit owner decision. Preserve meaningful chart/status distinctions and contrast.
- Change only approved copy rows exactly. Keep claims, numbers, prices, names and legal text frozen. Never edit tests, snapshots or fixtures to pass; a failure caused only by approved copy remains visible and its test update goes on the approval list, unbuilt.
- All normal text, including muted text and small control labels, needs at least 4.5:1 contrast; large text needs 3:1. Large means at least 24 CSS px regular or about 18.67 CSS px bold; weights 400/500 use the regular threshold. Keep a visible, unobscured focus state on every control. Preserve useful state distinctions and non-text contrast; do not reduce contrast merely to make chrome quiet.
- Remove decorative loops, `transition-all` and hover scale-ups. Preserve interaction behavior and meaningful status information; logic-dependent motion changes require a decision. Respect reduced-motion preferences. No generated visuals or replacement filler.
- Anything outside these rules goes on a concrete approval list and remains unbuilt. Approval of the styling plan does not approve that list. Never push or merge during this cleanup workflow.

## 3. Nine passes after approval

Create a new local branch from the approved starting state before edits. Preserve unrelated changes; use an isolated checkout when necessary and do not stage another person's work. Record the base revision. If approved source includes uncommitted work, preserve a separate before snapshot and disclose it; build the Guard diff against that snapshot, not unrelated branch changes. If no Git repository or safe baseline exists, prepare the plan and request that prerequisite rather than initializing/resetting silently.

Finish each applicable pass across the entire page before starting the next. Review the diff and commit only that pass's changes. Use one commit per changed pass; record a no-op reason instead of creating empty commits. Do not collapse the passes into one rewrite. Each commit should leave the page usable. Later review fixes get clearly labeled correction commits.

| Pass | Styling work and limits |
| --- | --- |
| 1. Spacing | Use a 4px spacing grid; equal roles get equal sizes/gaps. Distinguish grouping from separation. Optical offsets, hairline borders, fluid widths and font metrics are not padding to round mechanically. Preserve content and touch usability. |
| 2. Color | One low-saturation neutral ramp tinted toward World, three readable text roles, one decorative accent reserved for Focus. Preserve real semantic/data colors. Remove hue gradients and glows; depth comes from restrained surfaces/borders. Measure final text/background pairs, including muted and active states. |
| 3. Icons | Replace decorative emoji with the project's existing line icons in existing slots, one consistent size/stroke for equivalent roles. Keep label alignment. Without a suitable existing facility, list the needed change; do not install a package or invent glyphs. Text-label emoji waits for its approved copy row in pass 4. |
| 4. Copy | Apply only explicitly approved rows exactly. Do not invent a period, comparison, product claim or factual headline to make the page more specific. |
| 5. Type | Keep the project's font; use 400 and 500, size and spacing for hierarchy. Remove excessive tracking. Sentence case only through approved copy, or remove CSS uppercase when underlying text already has approved casing. No font import, new weight file or blanket capitalization that corrupts acronyms/names. Missing supported weights go on the approval list. |
| 6. Layout | Improve alignment and proportions within existing sections. Preserve app/dashboard proportions, content, section order and reading order. No new mobile menu, hidden rows or replacement chart. |
| 7. Details | Consistent radii/borders, quiet existing badges and the approved Signature on an existing element. Retain status/plan meanings, keyboard focus and interaction states. Signature is styling, not a new invented indicator. |
| 8. Visuals | Remove decorative filler through styling where it has no semantic or interactive role; preserve protected DOM/attributes and meaningful assets. Generate nothing, create no replacement image, preview, video or placeholder. If removal requires a structural or semantic change, list it for approval. |
| 9. Motion | Remove decorative loops, broad transitions and hover enlargement. Retain needed feedback with specific properties and restrained timing, including reduced-motion behavior. Inspect JS-driven animation without editing logic; report blocked cases. |

## 4. Verify, review, stop

Follow [cleanup-review.md](cleanup-review.md). Retake matched screenshots after the last pass commit, compare build/test/Lighthouse failures, inspect focus and motion, then wait for both independent reports. Correct only in-scope findings. Run at most **two review rounds total**: initial review, then one fresh review after corrections. After round two, stop even with residual items; do not silently start a third round or leave new unreviewed edits.

A failed brand-swap test can be addressed only by reinforcing the approved World/Signature through styling. If frozen copy, missing components or protected branding causes it, report the limit. If a stronger direction needs new approval, leave it on the list.

Final output: numbered slop marks with screenshot evidence; before/after build, test and Lighthouse results; focus/motion checks and unverified contrast; both reviewers' findings and round count; pass commits and affected shared pages; residual issues; and the approval list with each proposed action still unbuilt. End with the required user decision: merge, revert, or a call on each approval item. Offer those as next steps; do not perform them.
