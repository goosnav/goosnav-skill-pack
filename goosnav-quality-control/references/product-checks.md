# Product checks

Choose by the deliverable. A mixed product can need several checks on the same example. Keep one set of observations. These are practical review methods informed by the [ISO/IEC 25010 product quality model](https://www.iso.org/standard/25010), with additional criteria for creative work. They do not establish certification.

## Software execution

- **Functional suitability and reliability.** Derive expected output independently. Compare content, units, ordering and precision. Try boundary values, empty and invalid input. Change the last field, cancel, repeat, interrupt and resume where relevant. Inspect saved state after restart and read an older example. Use `goosnav-architecture-reset` when the approach cannot produce the promised result and `goosnav-local-first-workbench` for local persistence.
- **Code quality.** Trace one change through the public interface. Identify who owns mutable state, validates inputs, reports errors and releases resources. Check coupling at module boundaries and whether a change to one rule requires edits in several places. Look for competing writes, divergent implementations and tests that repeat the implementation's mistake. Use `goosnav-linting` for project checks and `goosnav-simple-systems` for unnecessary layers. Use `pufferlib-refactoring` for a requested focused refactor. Keep working interfaces and coverage.
- **Performance efficiency.** Measure the operation the user waits for, including transfer, computation and rendering as applicable. Fix the device, build mode, input size and workload. Separate cold and warm runs. Record sample count, typical time, variation, slow cases and relevant memory, CPU or network costs. Check sustained use for growth. Profile before optimizing. Rerun the same workload and verify output equivalence. Use a tail percentile only with enough observations to support it.
- **Compatibility and portability.** Exercise representative target platforms, file versions and input methods. Try the packaged product outside the development setup when delivery matters. Use `goosnav-software-productization-2-0` for app distribution. An emulated viewport cannot verify physical device performance.
- **AI and simulation.** Include difficult, ambiguous and unsupported inputs. Repeat variable cases, record model or seed and settings, and check errors as well as successes. Compare with a direct baseline. Verify factual claims, provenance, prohibited methods, fallback behavior, cost and stop conditions. Use `goosnav-research-simulation` for simulation validity. Check output quality independently of an agent's self-assessment.

## Interface, accessibility and visual design

Use `goosnav-elegant-interaction` to follow the ordinary task and remove needless decisions. Use `optimized-web-app` for a task-focused web app and `goosnav-persona-study` when uncoached discovery is in question. A scripted regression cannot establish discoverability.

Choose one visual family. Preserve the established identity. Use `goosnav-labs-webdesign` for Labs tools, `goosnav-web-design` for editorial paper and ink, `goosnav-early-web-design` for Comics and XP, or `design-direction` then `aesthetic-web-design` for open web briefs. Follow the [experience review](experience-review.md) for design selection, direct inspection, play and playback. Use `goosnav-comics-branding`, `minimal-html-web-design` or `evangelion-ui` when the brief calls for them. Borrow the visual rules only where the task needs them.

Inspect populated desktop and narrow views, long text, empty, loading, invalid, disabled and recovery states. Check hierarchy, alignment, contrast, image crop and whether each control communicates its purpose. Attempt the task with keyboard alone. Check accessible names, focus order and restoration, zoom, reflow, touch targets, status feedback and reduced motion. Use the applicable [WCAG criteria](https://www.w3.org/TR/WCAG22/) and assistive technology when available. State exactly what was tested. An automated scan covers only part of accessibility.

## Games, animation and media

Use `goosnav-games-and-animation` where available. Preserve intentional stylization. For timed work identify the beat the viewer must understand and the constraints on either side.

- **Motion.** Watch at normal speed. Step through anticipation, contact, release and settling, including adjacent frames and the loop boundary. Check silhouettes, weight, spacing, arcs, planted contacts, intersections, shadows, camera continuity and lighting. Compare poses in the same coordinate space. Sample between keyframes if interpolation could violate a constraint. Check rhythm and readability after the mechanical correction.
- **Gameplay.** Try input, feedback, collision, failure, recovery and restart in the playable build. Check frame pacing during the busiest moment and compare simulation behavior at different display rates. Look for lost inputs, double events and effects that obscure the next choice. A still cannot establish game feel.
- **Final media.** Decode the delivered file. Check duration, cadence, crop, color, alpha, audio sync, intelligibility, silence and captions where specified. Listen as well as measuring. Compare key moments before and after compression. For creator clips use `goosnav-ai-ugc` if available. Check performance continuity, voice, product accuracy and evidence for claims.

## Writing, data and other outputs

Use `content-principles` for copy, `goosnav-labs-report-design` for Labs documents and slides, and the relevant format tool for rendering. Check a reader's main decision, evidence, terminology, labels, numerical totals, units, citations and uncertainty. Compare charts with the underlying rows. Inspect page breaks, clipping and legibility at final size. Reopen editable deliverables and change a value. Verify a cross-format example against the same source.

For outputs governed by a formal specification, trace each critical requirement to an observable acceptance test. Use an existing verification matrix when available. Use `nasa-v-model` for requested formal verification planning and `goosnav-modular-coding-method` for an explicitly staged build.

For marketing claims use `goosnav-marketing` or `goosnav-revenue-validation` when applicable. Use `goosnav-viral-content-finder` if available for distribution evidence. Keep creative judgment, observed engagement and verified business outcomes distinct.
