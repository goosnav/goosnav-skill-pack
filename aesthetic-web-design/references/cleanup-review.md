# Evidence and independent cleanup review

Adapted from [Unslop by Damir Sokolovsky](https://github.com/heydamir/unslop), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), with the user's screenshot, audit, Judge/Guard and two-round requirements. See [source notes](source-notes.md).

## Evidence protocol

Create a run directory outside the repository. Store screenshots, command logs, audit reports, approved packet, base revision/snapshot, pass ledger, review bundles and reports there. Never put credentials or session tokens in evidence.

For each capture set, record URL/route, viewport, device-pixel ratio, zoom, theme, browser/tool version, application state and capture time. Desktop is 1440×900; mobile is 390×844. Hold settings, content state and emulation consistent between before/after; record unavoidable dynamic differences instead of editing data to make screenshots match.

Capture screen-height tiles in reading order from top to bottom. Record each tile's actual scroll offset and the sections visible. The last tile may overlap the preceding one; a changed page height can require a different number of tiles. Match both offsets and section landmarks for comparison. Record sticky/fixed overlays and nested scroll regions; capture their content as needed so they do not hide defects. Do not inject CSS that disables motion or hides UI for flattering captures. Allow normal fonts/assets to settle, and record motion separately.

Use stable names such as `before/desktop-01-y0000.png`, `before/mobile-01-y0000.png`, `round-1/after/desktop-01-y0000.png`. Inspect the images, including the last tile. A full-page screenshot can supplement, not replace, the required pieces. Do not claim desktop/mobile coverage from a resized desktop image.

Capture comparable Lighthouse accessibility reports for both profiles before/after, with the tool/settings and audit date recorded. If the exposed API is named differently or offers no profile setting, inspect its documented behavior and report the exact limitation; do not fabricate `lighthouse_audit` results. A failed/missing audit is unverified, not 100. Save violation IDs, affected elements, descriptions and counts. Compare the failure sets; equal aggregate scores can conceal regressions. Existing failures remain listed, new ones require repair or an explicit unresolved status.

Keep a compact matrix:

| Check | Before evidence | After evidence | Existing failures | New failures / limit |
| --- | --- | --- | --- | --- |
| Build | command, exit code, log | same | exact errors | result |
| Tests | command, failing cases, log | same | exact cases | result |
| Lighthouse desktop/mobile | settings, report, audit IDs | matched | IDs/elements | added/changed failures |
| Focus | manual tab observations | same controls | defects | result |
| Contrast | measured text/background pairs | same states | defects | image/gradient text unchecked unless manually verified |
| Motion | source/runtime observation | same scope | loops/broad transitions | remaining or blocked cases |

Run builds/tests in the same safe configuration as baseline. **No new failures** is the target, not permission to rewrite tests. If approved copy breaks a literal-text assertion, retain the failure, show the row responsible and put the proposed test update on the approval list. If there are no tests, use only known read-only controls and label that weaker proof. Check handlers before clicks; do not test by sending, saving, deleting, paying or submitting real forms. Tabbing and observing focus must not activate controls. If focus itself triggers a write, report it and avoid triggering it.

Lighthouse does not establish contrast for text over images/gradients or all interactive states. List those unchecked unless separately measured across the actual rendered backgrounds/states; do not label unmeasured text AA. Manually tab through every reachable control, inspect visible focus and responsive clipping. Use source search plus available runtime inspection for what stills miss, for example:

```sh
rg -n 'transition-all|transition:\s*all|animate-(pulse|ping|bounce)|animation[^;]*(infinite)|hover[^}]*scale|scale\(|requestAnimationFrame|setInterval' <page-and-shared-style-paths>
```

Review matches, imported styles, keyframes and JS animation call sites; a match may be legitimate, and zero matches do not prove no motion. Keep the search out of credential files and dependency/vendor trees. Inspect reduced-motion behavior where available.

## Prepare the review bundles

Read the reviewers' actual outputs, not just their exit status. Spawn **two new, independent agents with no inherited conversation** (for tools supporting it, `fork_turns="none"`). They must not edit, browse the site, inspect other files or spawn more agents. Do not reuse the implementer, previous reviewer or a fork carrying the conversation. Give each only its permitted bundle and the evaluation instructions below. Tool access is limited by their instructions; if stronger sandboxing is available, use it.

If fresh isolated reviewers cannot be created, report that prerequisite as unavailable and stop short of claiming independent review. Self-review is useful but not a substitute. Do not send repository context, desired verdicts or implementation explanations to Judge. Do not send screenshots or aesthetic judgments to Guard.

### Judge: visual evidence only

Input: before and after screenshots for both sizes, with their factual capture filenames/viewport/offset metadata, and the numbered slop list. These are the only task artifacts.

Use this instruction with those inputs:

> Assess only the supplied images and slop list. Do not edit, inspect source, open the site or request hidden implementation context. For every numbered item return `GONE`, `STILL THERE` or `CAN'T TELL`, with before/after screenshot filenames and the visible region supporting your mark. Call out clipping, overlap, unreadable text, hidden controls or other breakage at phone width, citing a screenshot. Do not infer behavior, motion, exact contrast or accessibility from stills. Perform the swap test: would this screen's design still make sense under another company's name? Answer pass/fail/uncertain and explain what is visibly product-specific. If identity depends on frozen copy or cannot be judged, say so. Do not invent a problem to force a redesign.

### Guard: rules and full diff only

Input: the exact **Rules** section from `anti-slop-cleanup.md`, the approved copy rows (including precise old/new strings and approval status), and the full task branch diff from its recorded base. Include tracked/untracked additions and binary changes; a name-only summary is insufficient. If unrelated baseline work existed, include a separately labeled full baseline-to-result task diff and disclose how it was obtained. Do not omit a file because it “looks like styling.”

Use this instruction with those inputs:

> Audit only these rules, approved copy rows and full diff. Do not edit or inspect other context. List every change outside styling or exact approved copy. Cite file and hunk; identify logic/data/config/dependency/font/asset changes, section/component additions or removals, changed protected attributes/handlers/accessible names, factual or unapproved text, hidden meaningful content, test edits and unexpectedly broad selectors. CSS can change behavior: inspect display, pointer events, clipping, visual order and interaction styles. Call out shared-style scope risks visible in the diff. Distinguish a confirmed violation from something the diff cannot establish. A binary change you cannot inspect is unverified, not clear. Do not grade aesthetics or assume green tests authorize a forbidden change.

## Two-round stop

- **Round 1:** after the nine passes and matched checks, send the two bundles to fresh Judge and Guard. Wait for **both** reports before deciding repairs. Keep every finding visible.
- Address confirmed, in-scope issues with correction commits; put forbidden or evidence-blocked work on the approval list. If the reports conflict, investigate within the authorized scope rather than choosing the flattering verdict. Reinforce the existing World/Signature in styling if the swap test fails; frozen-copy limitations remain reported.
- If corrections were made, retake the complete matched screenshot set, rerun the affected build/tests plus both accessibility audits, focus and motion checks, and obtain **new** Judge and Guard reports for **round 2**. Guard receives the full base-to-final diff, not only the corrections. If round 1 was clear, stop there; no extra round is required.
- Wait for both round-2 reports, then stop. Do not make further edits or start round 3. Report unresolved items and which decision is needed. A user can authorize a separate follow-up later.

Never report “all fixed” for `CAN'T TELL`, missing audits, untested behavior or outstanding Guard violations. Handoff includes the evidence location, final commits, exact remaining decisions and the choice to merge or revert; do neither automatically.
