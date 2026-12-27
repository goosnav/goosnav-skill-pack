---
name: optimized-web-app
description: Simplify task-focused web apps by removing confusing workflow branches, unnecessary copy, emoji, and redundant controls while proving the real end-to-end result. Use when building or refining a tool that must feel intuitive, work efficiently on its target device, and produce correct outputs. Complements brand and visual-design skills; not a landing-page styling recipe.
---

# Optimized Web App

Make the user's next action apparent and make that action deliver the intended result. A beautiful screen over the wrong behavior is a failed product. Start by asking what can be removed; keep what users need to understand, act, recover, and trust the result.

## Establish the task, privately

Inspect the existing product, representative inputs, and the user's reported path. Write a small working contract in development notes, not a tutorial on the product screen:

- The user's intended result, target device, and next destination for the output.
- The shortest complete path from input to that result, including leaving and returning from another app.
- The transformations the system must perform, and what must survive a refresh or return visit.
- A concrete output check that would expose a plausible but wrong result.

Use available context before asking questions. Respect the chosen framework, brand, and shipping scope. A simplification request does not authorize replacing the product or expanding it into a platform.

For a reported failure, reproduce the route the user actually took. Do not demonstrate success through a different importer, hidden setting, or manually repaired state. Trace the visible control to the final output. Capture the failing behavior before fixing it when practical.

## Remove decisions the system can make

Use one visible entry point for one user intent. Route accepted formats internally using reliable metadata and validation. Do not ask users to choose among implementation concepts such as decoder, assembly mode, or an editing application's name.

Distinct user goals may need distinct controls. Combining unrelated operations into a mystery button is not simplicity. When an input can legitimately mean two different things and metadata cannot resolve it, ask one short contextual question instead of silently guessing.

Make the default path complete. Optional setup must not be required for the ordinary result: a recording feature is optional when synthesized speech is the promised default. Place speed, duration, or other frequently adjusted controls beside the thing they change; update dependent results together.

Keep hidden configuration out of the user's work. Derive compatible format and timing settings where possible. Preserve intentional expert controls behind a relevant disclosure rather than deleting valuable capability.

Remove obsolete branches from the behavior as well as the screen. A hidden passthrough, legacy preference, or restored state must not silently bypass the transformation. Decide how older work migrates and preserve recoverable user inputs if migration fails.

## Make the interface carry the explanation

Use placement, grouping, selection, preview, and control state before adding prose. Present one clear next action for the current stage. Give adjacent alternatives less emphasis. Disable unavailable actions with a discoverable reason when the prerequisite is not apparent.

Use short, familiar action labels such as Upload, Play, and Export. Keep distinct outputs distinguishable: “Download references” and “Export animation” can be clearer than two identical Download buttons. Show real state: selected items, processing progress, duration, unsaved work, and actionable failures.

Do not add emoji as interface decoration or replace icons with emoji. Use consistent SVG/CSS icons or conventional symbols where their meaning is established. Decorative icons usually deserve removal. Give icon-only controls accessible names; retain a short visible label when a symbol would require guessing. Do not pursue a zero-text interface.

Delete slogans, feature boasts, redundant subtitles, repeated instructions, protocol IDs, fake metrics, and ornamental badges. A title plus a paragraph explaining every control is usually a workflow problem. Move infrequent procedures into contextual Help. Keep essential constraints, destructive consequences, units, field labels, and recovery guidance visible when they affect the decision.

Keep errors concise and specific: what failed, what remains intact when relevant, and the next action. Do not hide a useful error in a generic toast to make the screen look cleaner. Avoid repeated success messages for obvious visual changes.

Respect the existing visual language. Use emphasis and spacing deliberately; reserve strong color for action, selection, and meaningful state. This skill does not prescribe an Apple imitation, a font, a palette, a framework, or a universal ban on cards.

## Optimize the actual device journey

Design for the requested device first. On a phone or tablet, verify that the next action is reachable without scrolling past a large decorative preview. Use touch-sized controls (normally at least 44 CSS px), visible focus, semantic elements, readable labels, and enough separation to avoid accidental actions. Never make hover or precision dragging the only route.

Use compact selectable previews for large collections; show detail in the main preview instead of forcing users through a wall of full-sized thumbnails. Preserve order explicitly when order matters. Do not assume a native multi-file picker returns the user's intended sequence; expose numbered selection or reordering when needed.

Treat browser-to-other-app handoff as part of the product. Verify file format, frame/order identity, size, save/share behavior, restoration, and reimport. Prefer a single compatible artifact when it reduces file handling, while preserving the output type and editing capabilities the user needs. Keep fallbacks available without making every user choose a transport protocol. Never promise direct gallery saving when the browser can only offer a share sheet or download.

Keep edits transactional: build and validate a replacement before committing it. Failure or cancellation should preserve usable work. A speed change must update audio and timing together; old absolute-time corrections must be deliberately retimed or cleared. Do not silently reuse stale outputs after their inputs change.

## Prove the user outcome

Run the ordinary path from a clean state using the controls a user sees and default settings. Then test the relevant return path: reload, saved older project, repeated upload, or cancellation. Test the most consequential failure, not every hypothetical edge case.

Inspect the produced artifact, not just a success toast or file existence. Choose evidence that distinguishes the intended transformation from a plausible bypass. For example, if a video carries unique drawings for a dialogue tool, decode the exported result and check that drawings repeat at speech times, duration follows dialogue rather than the carrier, and default audio is present. Raising the MP4 frame-rate field alone does not improve a six-fps mouth timeline.

For other tools, choose equally concrete checks: parsed spreadsheet values, page order, actual crop pixels, successful import in the destination app, or a playable audio track. Independent fixtures or readers help expose round-trip tests that share the same bug.

Inspect rendered screens at the target sizes. Check next-action visibility, overflow, touch targets, keyboard access, focus, and empty/error/loaded states. Emulated tablet dimensions do not prove mobile Safari, Photos sharing, or a native editing app works; state precisely what was and was not exercised.

Do a final subtraction pass. For each visible element ask: does it help the user decide, act, verify, or recover here? Remove the rest. Verify that removal did not erase meaning, accessibility, or an important capability.

Report the changed behavior, evidence, and material remaining limitation briefly. Keep implementation notes and test details in development artifacts. Do not paste the internal audit checklist into the shipped UI.
