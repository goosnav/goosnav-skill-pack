# How to build software the Goosnav way

If someone points you at this repository, start here. For a typical web change, open the target app, follow one real task, read [Elegant Interaction](goosnav-elegant-interaction/SKILL.md), and choose the visual direction that belongs to that product. Make the task easier. Verify the result through the same entry point a customer will use.

For the overall coding method or work spanning several skills, use [Goosnav Master](goosnav-master/SKILL.md). It carries this shared philosophy into an independently installable skill, explains how design, implementation, linting and Productization 2.0 fit together, and resolves overlapping methods. Its [complete routing map](goosnav-master/references/skill-map.md) covers every primary and supplemental skill. Select the skills that serve the actual task; a small repair can stay small.

## Choose one entry point

Use [Master](goosnav-master/SKILL.md) to build or resume work, [Audit](goosnav-audit/SKILL.md) to assess release readiness or investigate drift, and [Quality Control](goosnav-quality-control/SKILL.md) to evaluate or improve the result. Choose the specialists for the user. One broad audit includes Quality Control and returns a single release recommendation. Broad codebase audits and context drift requests preserve baseline evidence, repair confirmed causes locally and reversibly by default and verify the integrated result. Focused reviews stay read-only unless fixes are requested. Explicit audit-only, report-only, planning and no-change limits always win.

For broad audits follow the [system review](goosnav-architecture-reset/references/system-review.md). Map and test every module, handoff and customer outcome. Challenge the checks with plausible wrong results. For design and media use the [experience review](goosnav-quality-control/references/experience-review.md). Inspect actual compositions beside strong references, operate the controls, play the game or watch the delivered motion as appropriate. Identify what you could not observe.

## Start apps with Productization 2.0

For new apps, MVPs, launch repairs and releases, open [Productization 2.0](goosnav-software-productization-2-0/SKILL.md) first. Decide the [local first run](goosnav-software-productization-2-0/references/local-distribution.md) before choosing dependencies. Start from one shared browser build. Give people a clickable GUI on a fresh computer. No terminal setup, passwords for installation, security overrides or developer tools. Keep `run.sh`, `run.command`, `run.cmd` and `run.ps1` in both the project root and the extracted package root. Run the [package check](goosnav-software-productization-2-0/scripts/local_release.py) and [test the actual download](goosnav-software-productization-2-0/references/verification-and-release.md). Preserve narrower scopes and existing product contracts.

## Using this pack from another project

1. Identify the target repository. Read its instructions, inspect its current changes and look at the actual interface, assets and working behavior. The user's request sets the scope. Preserve their edits and established product decisions.
2. Open the relevant linked `SKILL.md` below. Read its applicable references and inspect its specimens. Resolve their paths relative to the skill folder. With a GitHub link, follow the files on the same revision. With a checkout, read them directly. Installation is optional.
3. Apply the guidance in the **target project**. An agent working elsewhere may need an explicit pointer to this file. Keep implementation notes, design reasoning and verification evidence out of customer-facing screens.
4. Use judgment on routine reversible choices. Ask when missing information changes the outcome or authority. If asked to explore ideas, stay in discussion. If asked to implement, carry the change through verification and any requested delivery.

## Keep each project ready to resume

For coding work, follow [Master's project notes](goosnav-master/references/project-contract.md#project-notes) by default, even when using just one specialist. Read `dev/roadmap.md` and `dev/progress.md` at the target project root and create missing files before implementation. Keep the ordered goals and completion checks in the roadmap. After each task, test the result and update both files with verified status, blockers and the next step. Check inherited claims against the current code and request. Preserve existing notes and respect read-only or limited-file requests.

## Preserve decisions

Use [Goosnav Decisions](goosnav-decisions/SKILL.md) to find applicable prior directions before consequential choices, retain durable user decisions in their actual words and make the agent's own meaningful design choices and considered alternatives visible at handoff. Keep decisions separate from progress notes and respect privacy and scope.

## Choose a visual direction

| What you see or were asked for | What to open |
| --- | --- |
| Goosnav Comics software, 4snav, Windows XP, Paint, early web | [Early Web Design](goosnav-early-web-design/SKILL.md). For the 4snav look, inspect the [desktop and phone examples, measurements and CSS](goosnav-early-web-design/references/4snav-luna.md) before styling. For editors, read [application usability](goosnav-early-web-design/references/application-usability.md). |
| Explicit [goosnav-labs-design](https://github.com/goosnav/goosnav-labs-design) website or app, new Labs tool, Fieldwork or Heraldry | [Goosnav Labs Web Design](goosnav-labs-webdesign/SKILL.md). Choose the workflow before looking at a demo. Apply the [component styles](goosnav-labs-webdesign/assets/labs.css) to the product's own layout. Include a pane or command only when it serves the work. |
| Labs editorial site or existing paper-and-ink interface | [Goosnav Web Design](goosnav-web-design/SKILL.md). Use strong type, white paper, ink, rules and selective primary color. |
| Another established identity | Use approved specimens. Apply [Aesthetic Web Design](aesthetic-web-design/SKILL.md) within that visual language. |
| Open art direction | Use [Design Direction](design-direction/SKILL.md) to study outstanding websites and artwork, identify the audience and compare visual approaches. For web implementation continue with Aesthetic Web Design. |
| Explicitly plain HTML or Evangelion instruments | Use [Minimal HTML](minimal-html-web-design/SKILL.md) or [Evangelion UI](evangelion-ui/SKILL.md) respectively. |

Honor an explicit direction. Default to the existing design suite for Goosnav-branded and Goosnav LLC work. Other projects inherit their own identity or use Design Direction. Choose one visual family. “Make it better,” “clean it up,” and “Steve Jobs” describe the quality of the interaction. Keep the existing identity across the homepage, detail views, dialogs and exports. A Comics XP tool can be beautifully simple with its blue title strip, pixel icons and shallow bevels intact.

## What elegance means here

Start with a person, something in their hands and a result they want. Someone halfway through a reply wants to sketch a joke. Put **Create image** beside file selection. Open a small painter, attach through the existing preview, and return to the draft. Let them cancel, revise and decide when to publish. That one path tells you which tools belong, which code to reuse and what to test.

Apply the [interaction method](goosnav-elegant-interaction/SKILL.md) in this order.

- **Remove work first.** Can an existing input accept the new result? Can the app remember a preference, apply a reversible choice immediately or defer a decision until it matters? Fix the awkward step before writing instructions for it.
- **Make the design communicate.** Before adding explanatory prose, repair grouping, placement, alignment, shape, recognizable symbols or visible state. Use [Design before copy](aesthetic-web-design/references/design-before-copy.md); keep a short label when a symbol is ambiguous and preserve necessary guidance. Empty space does not need filler.
- **Make every visible word earn space.** Read the populated screen aloud. What becomes harder if this phrase disappears? Cut greetings, taglines, repeated status, explanatory subtitles and instructions that merely describe adjacent controls. Close the gap. Preserve the user's content.
- **Be especially strict with titles.** A thread subject identifies the page someone just landed on. “Threads” above an obvious feed wastes a line. A working screen can begin with its controls. Keep meaningful document titles, semantic structure and accessible names.
- **Prefer a recognizable symbol.** A thumb and its count say enough. A floppy disk can reveal the actual save choices. Keep “Reply” beside a bubble when it might also mean “Read comments.” Test recognition at display size on a phone without hover. Give every action a clear accessible name, focus state and usable target.
- **Put information where someone uses it.** Keep authorship together, metrics near the item and actions within reach. Move occasional help to its point of need and operational totals to the operator view. Keep consequential warnings, required disclosures and specific recovery steps visible when they matter.
- **Use alignment to show relationships.** Match adjacent control heights. Leave more space between groups than within one. Try a single rule before adding a card. On phones, let whole labels wrap naturally. The longest selected board name exposed collisions that a tidy grid of short examples concealed.

Reject a design that needs a paragraph to explain its ordinary controls. Restore a word if removing it makes a person guess. Stop once the task is clear and complete.

## Choose the engineering or product skill by the job

Before adding a layer, name what would fail without it. Start with a direct path through the tools the project already uses. Count the work to run and recover the result, including any burden passed to the customer. Apply the same test to extra agents, tools and instructions.

| Assignment | Starting point |
| --- | --- |
| Build a video game, animated shot or interactive scene | Use [Games and Animation](goosnav-games-and-animation/SKILL.md) to choose compatible tools and verify gameplay or rendered motion. Its [project guide](goosnav-games-and-animation/references/project-guide.md) is for research only. Keep outside code out until reviewed and authorized. |
| A working system is overbuilt, or a proposal adds services and agents before they have a job | Use [Simple Systems](goosnav-simple-systems/SKILL.md). Try the direct route on the case most likely to justify the extra machinery. Keep the protections that matter. |
| Find out whether someone new can use the product without coaching | Use [Persona Study](goosnav-persona-study/SKILL.md). Give independent agents the task, record what they do and check what they actually get. Keep the participants separate from the product team and label the study as simulated. |
| Repeated patches miss the customer's goal, or a proposed design rests on a shaky assumption | Use [Architecture Reset](goosnav-architecture-reset/SKILL.md). Define an acceptable result, test the assumption on a case that separates competing explanations and repair or replace the part that prevents it. |
| Explore unconventional ways to build or design something | [Out of Distribution](goosnav-out-of-distribution/SKILL.md) gives the model room to question assumptions and invent possibilities. Check any capabilities the implementation relies on. |
| Push beyond a first pass that technically works but falls short | [Delusionmaxxing](delusionmaxxing/SKILL.md) challenges the assumption holding the work back. Try a different approach on the hardest part and finish the strongest version within the brief. |
| One feature or repair in a working app | Follow its existing conventions. Trace the normal path from input through storage to output. Reuse that path, preserve older data and handle cancellation, retries and failure. A small fix can stay small. |
| An idea needs its first usable version | [Productization 2.0](goosnav-software-productization-2-0/SKILL.md) defines delivery. Use [MVP Delivery](goosnav-mvp-delivery/SKILL.md) for one complete journey and [Local-First Workbench](extra-skills/goosnav-local-first-workbench/SKILL.md) for local editor data. |
| An inherited app needs a broader repair pass | [Codebase Upgrade](goosnav-codebase-upgrade/SKILL.md). Establish what already works, prioritize failures customers experience and retest the normal entry points. |
| Website legal risk, liability or privacy review | [Website Legal Risk Audit](goosnav-website-legal-audit/SKILL.md) traces the privacy policy and six launch risks to actual behavior. Keep this legal review read-only unless fixes are requested. |
| Campaigns, pipeline, creative tests or results | Start with [Marketing](goosnav-marketing/SKILL.md). Use [Marketing Infrastructure](goosnav-marketing-infrastructure/SKILL.md) for persistent imports, provider changes and scheduling. One-off work can use files directly. |
| Viral examples, trends or a review of why posts spread | Use [Viral Content Finder](goosnav-viral-content-finder/SKILL.md) to compare original posts, audit viewing and sharing, and separate public counters from paid outcomes. |
| AI UGC script, creator performance, motion rehearsal, prompt or finished clip | Start with [AI UGC](goosnav-ai-ugc/SKILL.md). A simple prompt can end there. Use its specialist guides when timing, performance, reference transfer or production needs more control. Preserve real product evidence. |
| Search visibility, AI recommendations or search console setup | [SEO and AEO](goosnav-seo-optimization/SKILL.md) covers public crawl access, content, buyer questions and citations. Use the browser to complete authorized provider work and verify it. |
| Diagnose lint failures, fix static findings or establish a quality gate | [Linting](goosnav-linting/SKILL.md). Use the existing toolchain, preserve behavior, distinguish old debt from regressions, and align check-only local and CI commands. Lint does not replace user-path proof. |
| Package an app, fix startup or make it work on a second computer | [Productization 2.0](goosnav-software-productization-2-0/SKILL.md) owns delivery, including fresh-machine first use. |
| Decide what deserves building next | [Product decisions](goosnav-software-productization-2-0/references/4snav-product-decisions.md). Ask why someone would open it today, what they get even on a quiet day and what brings them back. Use [Revenue Validation](extra-skills/goosnav-revenue-validation/SKILL.md) for commercial evidence. |
| Goosnav Labs technical report, audit paper, specification layout or slide briefing | Use [Labs Report Design](goosnav-labs-report-design/SKILL.md) for Simplified Technical English and the Brain's paper and slide templates. Keep the evidence and its limits consistent across formats. |
| Formal specification, staged modules or focused refactoring | Select [V-model](nasa-v-model/SKILL.md), [Modular Coding Method](goosnav-modular-coding-method/SKILL.md) or [PufferLib Refactoring](pufferlib-refactoring/SKILL.md) when the assignment calls for that method. |

The [full directory](README.md#primary-skills) covers specialist work including content, simulations, monitoring and verification. Add a second skill only when it resolves a real part of the assignment.

## Optional third-party research

[TubeLab’s YouTube research skills](third-party/tubelab/README.md) cover trend, channel, audience, and video research. They are bundled as an opt-in reference, not installed by default. Use Content Principles for original Goosnav creative; using TubeLab data requires a separate connection.

## Before calling it done

Open the result as a customer would. For web work, inspect a populated desktop and phone view, long labels, keyboard focus and the relevant empty or failed state. Try the main action, back out, then repeat it. For an editor, change the last field, save, reopen and inspect the exported file. For a launcher, start it outside the development environment. Use the checks that apply to the actual change.

Report the result, where to use it, what you verified and any remaining limitation. Distinguish a local change, a pushed commit and a verified live deployment. When authorized to publish, check the destination.

If the assignment is to maintain **this pack**, keep skills independently usable. Put shared direction here, keep the master method aligned, place detailed recipes beside their skill and discovery links in the README. Update the master's routing map when adding or removing a skill; the pack validator checks it against the actual inventory. Check relative links, run the [pack and affected skill validators](README.md#validate-the-pack), and try a representative request when changing how agents make decisions.
