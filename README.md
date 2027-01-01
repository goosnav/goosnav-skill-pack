# Goosnav Skill Pack

**Agents start here → [AGENTS.md](AGENTS.md)**

When working in another repository, give the agent this instruction.

> Read https://github.com/goosnav/goosnav-skill-pack/blob/main/AGENTS.md, follow the relevant skills it links to, and apply them to this project.

Reusable Agent Skills for software engineers and founder-operators who need working products, honest evidence, and low-drama operations. Primary skills live at the repository top level and are installed together by default. Secondary, composable protocols live under `extra-skills/` and remain individually installable.

Use **[Goosnav Master](goosnav-master/SKILL.md)** (`$goosnav-master`) for the overall method: choose the right skills, keep one visual identity, build a useful journey, verify it, and complete the authorized delivery. Its [routing map](goosnav-master/references/skill-map.md) covers the full pack, including how web design, Elegant Interaction, linting, MVP development and Productization 2.0 work together. It loads specialists as needed; installing the master alone does not install the other skills.

## Three starting points

Name the outcome. The agent selects the relevant specialists and returns one result.

| Call | Example request |
| --- | --- |
| [`$goosnav-master`](goosnav-master/SKILL.md) | Build or resume this project and verify the main customer journey. |
| [`$goosnav-audit`](goosnav-audit/SKILL.md) | Can this build ship? Check it against what the customer actually needs. Show blockers, gaps and retests. Leave the code alone. |
| [`$goosnav-quality-control`](goosnav-quality-control/SKILL.md) | Improve this editor and the animation it exports. Compare responsiveness, motion and the final file on the same project. |

A broad [audit](goosnav-audit/references/coverage.md) includes product quality, architecture, correctness, test and lint coverage, defensive security, legal and privacy risk, search visibility, operations and delivery where applicable. It distinguishes a failed requirement from missing evidence. **A broad codebase audit or context drift request includes reversible local repairs by default.** Say “report only” or “leave the code unchanged” to prevent edits. A focused review stays read-only unless you ask for fixes. Deployment, destructive changes and external actions require their own authority.

The [whole-system review](goosnav-architecture-reset/references/system-review.md) reconstructs the customer outcome, diagrams the program and tests every module and connection. It checks that plausible wrong results actually fail and verifies what the customer receives. For repairs, the agent records sanitized findings in `dev/MODULE_MAP.md` or the project's equivalent and reassesses the final build. The [optional coverage checker](goosnav-architecture-reset/references/coverage.md) flags omissions. It cannot judge the quality of a result.

[Quality Control](goosnav-quality-control/references/product-checks.md) also works on its own. A review identifies what falls short and how to test an improvement. An improvement request carries the winning change through the delivered result. Neither skill requires the whole pack to be installed.

**[Productization 2.0](goosnav-software-productization-2-0/SKILL.md) is the default for apps.** Start with the first click on a fresh computer. Build one browser app for local use and hosting. Ship a graphical entry point plus `run.sh`, `run.command`, `run.cmd` and `run.ps1` in both the project and extracted folder. [Local distribution](goosnav-software-productization-2-0/references/local-distribution.md) includes a portable HTML packager, launcher checks, graphical setup guidance and clean-machine tests. Commands in the skill are for the builder.

**Project notes come with Master**, both in the default pack and when installed alone. On coding tasks the agent creates or resumes `dev/roadmap.md` and `dev/progress.md` in each target project. The roadmap tracks tasks and completion checks. Progress records what changed, what passed, what remains blocked and where to resume. [See a worked handoff](goosnav-master/references/project-contract.md#project-notes). Installation itself leaves project files alone.

Use **[Goosnav Linting](goosnav-linting/SKILL.md)** (`$goosnav-linting`) to diagnose or fix static findings, clean up authorized lint debt, or establish a reliable local/CI gate. It preserves the existing toolchain and separates lint findings, tool failures, formatting, types and runtime evidence.

## Primary skills

| Skill | Use it when |
| --- | --- |
| `goosnav-comics-branding` | Apply the Goosnav Comics brand standards. |
| `optimized-web-app` | Simplify a task-focused web app and verify its output. |
| `security-audit` | Review security risks and implement authorized hardening. |
| [`goosnav-decisions`](goosnav-decisions/SKILL.md) | Preserve lasting decisions in your words and review design choices the agent made on its own. |
| `goosnav-master` | A project needs the overall Goosnav philosophy, skill selection, coordination and delivery method without applying every workflow to every change. |
| [`goosnav-audit`](goosnav-audit/SKILL.md) | Reassess a codebase against its intent, review specific risks or make an evidence-based release recommendation. Includes Quality Control. |
| [`goosnav-quality-control`](goosnav-quality-control/SKILL.md) | Evaluate or improve how well the product runs, looks, feels and delivers its result, including animation and media. |
| `goosnav-linting` | Lint or formatting fails, static checks need setup, old lint debt needs a bounded cleanup, or local and CI quality gates disagree. |
| [`delusionmaxxing`](delusionmaxxing/SKILL.md) | The work meets the brief but feels generic, a better result seems out of reach, or you want the agent to push beyond its first good answer. |
| [`goosnav-software-productization-2-0`](goosnav-software-productization-2-0/SKILL.md) | The default for building and delivering apps. One browser build, a clean first run, a portable download and a hosted-ready site. |
| `goosnav-mvp-delivery` | An idea must become a complete, launchable vertical slice with a shared core, GUI/CLI, fixtures, verifier, and proof. |
| [`goosnav-games-and-animation`](goosnav-games-and-animation/SKILL.md) | Build a video game or animated scene with compatible tools. Test the controls, motion, frame timing and final output. |
| [`goosnav-persona-study`](goosnav-persona-study/SKILL.md) | Watch fresh agents try a working product without coaching. Compare what each one believes happened with the actual result. |
| [`goosnav-simple-systems`](goosnav-simple-systems/SKILL.md) | A proposed stack looks overbuilt or a working system has too many moving parts. Find the simplest reliable route and test what can go. |
| [`goosnav-architecture-reset`](goosnav-architecture-reset/SKILL.md) | Patches keep failing customers, or you want to challenge a proposed design before building it. Work back from the required result to find what to keep, repair or replace. |
| `goosnav-codebase-upgrade` | A partially working MVP needs adversarial health audits, specialist repairs, end-user/browser proof, security hardening, honest docs, and GitHub readiness. |
| [`goosnav-website-legal-audit`](goosnav-website-legal-audit/SKILL.md) | Review a website before launch. Trace privacy claims, child data, fonts, replay, marketing mail, recurring billing and user uploads to source and provider behavior. |
| [`goosnav-marketing`](goosnav-marketing/SKILL.md) | Select a buyer, produce a campaign, rank sourced prospects, tag creative variants and review outcomes. Works directly from private CSV exports. |
| [`goosnav-marketing-infrastructure`](goosnav-marketing-infrastructure/SKILL.md) | Set up private SQLite snapshots, replay imports, verify exports and plan interchangeable connectors or recurring jobs. |
| [`goosnav-seo-optimization`](goosnav-seo-optimization/SKILL.md) | Improve SEO and answer engine optimization (AEO). Repair public discovery and page content, set up search consoles and compare AI citations and recommendations against qualified visits. |
| `pufferlib-refactoring` | Existing code needs PufferLib's five-pass simplification and C/CUDA style while preserving behavior, performance, and determinism. |
| [`goosnav-modular-coding-method`](goosnav-modular-coding-method/SKILL.md) | Verify existing module contracts and integration in any order, or build in explicit stages with human sign-off. |
| `goosnav-video-to-skill` | A video tutorial should become a reusable skill through timestamped evidence, independent reads, conflict resolution, and behavior tests. |
| `heartbeat-scratchpad-loop` | A monitor, recurring check-in, or long-running task should wake in a thread, advance one focused step, rewrite compact working memory, and stop at an explicit condition. |
| `content-principles` | Reels, TikTok, Shorts, social posts, and brief ads need psychologically compelling writing without recycled hook formulas or invented specifics. |
| [`goosnav-viral-content-finder`](goosnav-viral-content-finder/SKILL.md) | Find viral Shorts, TikToks, Reels, competitor ads and other posts. Audit your own results, check for format fatigue and choose an original idea to test. |
| [`goosnav-ai-ugc`](goosnav-ai-ugc/SKILL.md) | Write original creator scripts, direct an AI performance, prepare timed prompts and subtitles, or generate, edit and review a finished video. |
| [`goosnav-out-of-distribution`](goosnav-out-of-distribution/SKILL.md) | You want to explore unconventional approaches to code or design. Let the model imagine capabilities freely, then test the ideas that depend on them. |
| `nasa-v-model` | An idea must become a complete, traceable specification suite (ConOps → requirements → architecture → detailed design → V&V, with a traceability matrix) before anyone writes code. |
| [`design-direction`](design-direction/SKILL.md) | Choose a visual language from the audience and subject. Study accomplished websites and art, make a visual mood board and compare rendered alternatives. |
| `aesthetic-web-design` | A web page or app needs deliberate art direction and intuitive controls. Fix unclear grouping, placement and symbols before adding explanatory text; remove AI filler while retaining useful labels and meaning. |
| [`goosnav-labs-webdesign`](goosnav-labs-webdesign/SKILL.md) | Apply the [Labs visual language](https://github.com/goosnav/goosnav-labs-design) to a site or app. Choose the workflow and controls for the customer first. |
| [`goosnav-labs-report-design`](goosnav-labs-report-design/SKILL.md) | Write a technical paper or briefing in Simplified Technical English. Use the Goosnav Brain's report and slide layouts. |
| `goosnav-web-design` | A Labs site or existing interface needs the editorial style with strong type, paper and ink, crisp rules, and purposeful primary-color accents. |
| `goosnav-elegant-interaction` | A working UI needs the Goosnav Steve Jobs-style simplification pass. Decide which steps, titles and labels earn space within the existing visual identity. |
| `goosnav-early-web-design` | A Goosnav interface should echo early-web catalogs or XP-inspired tools, with customer-centered workflows, clear Save/export choices, recognizable icons, and modern interaction quality. |
| `minimal-html-web-design` | A page should be built from plain, semantic HTML with little or no CSS — highly functional, fast, accessible, and still sensibly organized. |
| `evangelion-ui` | An interface should be art-directed in the classic Neon Genesis Evangelion instrument language — NERV/MAGI panels, analog CRT rendering, functional information design. |

Try `$goosnav-games-and-animation` with “Improve the lighting and wet road in this race. Show me the same corner before and after and check the frame rate.” The [rendering guide](goosnav-games-and-animation/references/rendering.md) adapts [Gogna’s comparison](https://x.com/gognaa/status/2135435633418256684) for games and animated shots. Compare [the same frame of Center Roll before and after](docs/center-roll.png) or try the [race and animation examples](goosnav-games-and-animation/references/worked-examples.md).

To make a scene feel lived in, try “Show me where the operator grips this press every day. Keep the stroke and timing intact.” The [art direction examples](goosnav-games-and-animation/references/rendering.md#turn-a-prompt-into-art-direction) build on [Felix Yang’s 3D prompts](https://x.com/gofelixpy/status/2138944255049728502). [Watch the press move](docs/workshop-press.mp4) or [compare the open and contact poses](docs/workshop-press.jpg). The reflection travels along the orange lever while the painted stripes stay in place.

For a first-person close-up, try “Use my phone footage to animate a folding compass changing hands. Preserve the grip when the lid opens.” The [prop animation guide](goosnav-games-and-animation/references/prop-animation.md) adapts [Rumored God’s thread](https://x.com/RumoredGod/status/2138401930153984503) into a method for building a reusable model, tracking motion and checking hand contact. In the [six poses of a lantern handoff](docs/lantern-handoff.jpg), watch the orange gripper close before the blue one releases.

The [project guide](goosnav-games-and-animation/references/project-guide.md) covers all 20 projects from [路遥’s post](https://x.com/JamesDa55049936/status/2138417351460864376). Installation copies only local skill files. The projects are reading references and require [separate review](goosnav-games-and-animation/references/dependency-review.md) before use.

Try `$goosnav-persona-study` with “Can a new volunteer get the right badge file for tomorrow’s workshop? Try two different perspectives, show me what they missed and leave the app alone.” Inspired by [taoki’s post](https://x.com/justalexoki/status/2137954436827791531). The [field guide](goosnav-persona-study/references/field-guide.md) provides a participant brief, recording options and a debrief. The [review method](goosnav-persona-study/references/review.md) checks the actual output. These are simulated usability trials. Human acceptance still belongs to the people using the product.

Try `$goosnav-simple-systems` with “We use four agents, a search index and a queue to draft release notes. What could we remove without losing accuracy?” The [worked examples](goosnav-simple-systems/references/worked-examples.md) apply ideas from [Kerman Kohli’s thread](https://x.com/kermankohli/status/2138096901140721686) and [John Hwang’s reply](https://x.com/ainativefirm/status/2138018509812855158) to software and agent design.

Try `$goosnav-architecture-reset` with “We've tuned the fill tool three times and it still paints outside the jacket. Fix it. I need editable colors under my original ink. No generative AI.” The [worked examples](goosnav-architecture-reset/references/worked-examples.md) show how to distinguish a bad mask from a stale write and how to test an idea before writing code.

Try `$goosnav-out-of-distribution` with “Every version of this editor ends up with a timeline. Explore how else I could cut a clip to the beat.” Inspired by [Josh’s post on getting out of distribution](https://x.com/joshcrnls/status/2132914031279407324).

Try `$goosnav-website-legal-audit` with “Audit this site before launch. Show me where each risk starts, how to fix it and what you couldn't verify. Leave the code unchanged.” The optional [local source locator](goosnav-website-legal-audit/references/reporting-and-verification.md#source-triage) finds files and lines to inspect. Legal applicability and provider behavior require separate evidence.

Try `$goosnav-seo-optimization` with “Fix SEO and AEO for this site. Check robots.txt and the sitemap, use the browser to finish authorized Google and Bing setup, and show which buyer questions our pages miss.” The skill includes [discovery file tools](goosnav-seo-optimization/references/discovery-files.md), [provider setup](goosnav-seo-optimization/references/provider-setup.md) and [answer research and measurement](goosnav-seo-optimization/references/answer-engines.md).

## Supplemental skills

| Skill | Use it when |
| --- | --- |
| `goosnav-codebase-architecture-flow` | Map codebase architecture and runtime flows. |
| `goosnav-web-to-client` | Build an authorized client from a browser workflow. |
| `goosnav-parent-verification` | Delegated agent work must be reconciled against the actual diff, rerun, browser-smoked, classified, and cleaned. |
| `goosnav-local-first-workbench` | A polished browser workbench should run locally, preserve deterministic state, edit workflows, and export portable artifacts. |
| `goosnav-revenue-validation` | Useful software needs a concrete offer and a truthful outreach/signal ledger without invented traction. |
| `goosnav-intake-review` | A structured technical-request CSV needs a local, source-referenced review against an approved register, with a reproducible synthetic example. |
| `goosnav-agentic-orchestration` | Claude, Codex, or local models need bounded assignments, evaluator contracts, recovery handoffs, and an anti-repeat loop. |
| `goosnav-slow-turn-retro` | Coding-agent turns need measured bottleneck diagnosis or a verified Stop-hook setup with wait accounting, bounded repairs, answer preservation, and local ROI evidence. |
| `goosnav-research-simulation` | A research, agent, society, or simulation product needs a deterministic constrained core, replay artifacts, and explicit fictional/safety boundaries. |

Use `$content-principles` to script or critique a short-form video, hook, or post without turning the result into a standard viral-content template. For claims about customer demand or offer validation, pair it with `$goosnav-revenue-validation`; that skill owns evidence and approvals. See the [source attribution](content-principles/references/source-and-scope.md).

Try `$goosnav-viral-content-finder` with “Find drawing Shorts that broke out this month. Give me the original links, show how each did against ordinary posts, and pick one idea I can film using just a phone and paper.” Start with the [free research routes](goosnav-viral-content-finder/references/routes.md), [ad libraries](goosnav-viral-content-finder/references/ads.md) or [worked search](goosnav-viral-content-finder/references/field-test.md). The [optional helpers](goosnav-viral-content-finder/references/tools.md) support public channel feeds, Bluesky and local comparisons without a paid data service.

For an [audit of your own posts](goosnav-viral-content-finder/references/virality.md#audit-recent-posts), try “Using these ten Shorts and my Studio export, tell me where viewers leave. Show me one opening to keep and one edit to test.” The [eight-page example](goosnav-viral-content-finder/references/virality.md#worked-example-from-the-eight-page-post) shows what you can learn with public figures alone.

Try `$goosnav-ai-ugc` with “Make a 12-second video message about the first sound I heard in my new apartment. Give me the script and a prompt I can render.” The [source study](goosnav-ai-ugc/references/source-study.md) compares [Simone Canc’s prompt and video](https://x.com/simonecanciello/status/2138364230340600060). The [examples](goosnav-ai-ugc/references/directions.md) cover a family joke, a wordless process, a screen reply and a paid demo. [Production](goosnav-ai-ugc/references/production.md) includes offline timing and cost checks, direct Google, Meta and ElevenLabs clients, and [local sound and picture finishing](goosnav-ai-ugc/references/finishing.md). Compare [provider roles and rates](goosnav-ai-ugc/references/models.md) before paid work.

For [a silent performance from one photo](goosnav-ai-ugc/references/directions.md#direct-a-wordless-take), try “Use my opening still for a ten-second outfit reveal. Keep the phone fixed and give me two text options for the same take.” The [Pockets example](goosnav-ai-ugc/references/production.md#silent-performance-and-post-copy) shows how to keep the visual script, video prompt and on-screen words separate.

For [a take that drifted from the reference](goosnav-ai-ugc/references/matching.md), try “Compare these clips and my prompt. The camera moves during the reveal. Fix the framing and keep the timing of the tray tap.” The local review tool can compare selected frames on a grid and locate short sound cues.

Use the same skill for a [basic prompt](goosnav-ai-ugc/references/writing.md), a [change of emotion](goosnav-ai-ugc/references/performance.md), a [product and voice recording](goosnav-ai-ugc/references/presenter.md) or [outfit changes](goosnav-ai-ugc/references/casting.md#changes-across-cuts). For [complex movement](goosnav-ai-ugc/references/motion.md), try “Show the same steps from the front and back in one continuous shot.” To repeat a gesture across rooms, preview the [six-second mannequin](goosnav-ai-ugc/assets/after-you.mp4) or edit its [Blender scene](goosnav-ai-ugc/assets/after-you.blend).

Use [`goosnav-slow-turn-retro`](extra-skills/goosnav-slow-turn-retro/SKILL.md) to diagnose repeated agent delays or configure supported local Stop hooks. Its installer copies the skill only; hook registration follows a separate requested setup with version-specific evidence. Install it with `bash extra-skills/goosnav-slow-turn-retro/install.sh --user`.

Use the narrowest skill that owns the immediate outcome. Combine skills through their handoff artifacts: for example, MVP Delivery can hand a candidate to Parent Verification, Local-First Workbench can hand a product to Software Productization, and Revenue Validation can consume the proof artifact from either. Modular Coding Method consumes a `nasa-v-model` architecture as its module map and hands finished subsystems to Codebase Upgrade or Software Productization.

Use `$pufferlib-refactoring` for a focused source-simplification pass within the existing architecture. It retains the ordered method and C/CUDA preferences from PufferAI's `SKILL_ISSUES.md`, with an unchanged upstream copy and MIT notice. See the [source and adaptation scope](pufferlib-refactoring/references/source-and-scope.md).

The [original Python-backed productization method](archive/goosnav-software-productization/SKILL.md) is archived for reference. It is excluded from active routing and new pack installs. A full pack upgrade moves an unchanged copy in `.agents/skills/` to `.agents/archive/` when that destination is free. Customized, linked and separately synced copies stay in place. Use the exact 2.0 name even when an older copy is still listed.

Use `goosnav-video-to-skill` to turn a tutorial into an evidence-backed specification and reusable skill. It works with available video tools and clearly reports missing evidence; it does not bundle or install a video downloader or external-model service.

Use `$delusionmaxxing` when you want an exceptional result in design, writing, analysis or engineering.
If every revision of a comparison page still makes you flip between tabs, try putting the deciding
differences side by side. Test it with the hardest pair to tell apart. Carry the winning idea
through the actual page. Use Out of Distribution for open exploration of possibilities.

See the [prompt examples](delusionmaxxing/references/prompt-patterns.md) and
[review cases](delusionmaxxing/references/review-cases.md). The [source notes](delusionmaxxing/references/source-and-scope.md)
explain where the original speed experiment fits.

## Technical-intake starter

The optional [Goosnav Intake Review](extra-skills/goosnav-intake-review/SKILL.md)
starter turns a request CSV and an owner-supplied part/revision/specification
register into an offline HTML/JSON review report. Its
[synthetic example and proposed adaptation](extra-skills/goosnav-intake-review/references/pilot.md)
include exact expected results and a reproducible verifier. It does not approve
orders, interpret engineering drawings, or connect to business systems.

```bash
python3 extra-skills/goosnav-intake-review/scripts/verify_demo.py
```

This starter is individually installable and is not added to the default primary
installation. Its [MIT license](extra-skills/goosnav-intake-review/LICENSE.txt)
covers only its own directory; all other skill licenses remain unchanged.

## Optional third-party research

[TubeLab’s YouTube research skills](third-party/tubelab/README.md) cover trend, channel, audience, and video research. They are bundled as an opt-in reference, not installed by default. Use Content Principles for original Goosnav creative; using TubeLab data requires a separate connection.

## Choose a visual direction

![Bundled specimens: Goosnav core, refined early web, and Evangelion instruments](docs/design-previews.png)

Keep established identities. Goosnav LLC and Goosnav-branded work defaults to the existing design suite below. For other open briefs use [`$design-direction`](design-direction/SKILL.md) on its own or let Master select it. It studies real websites and artwork, makes a [visual mood board](design-direction/references/board-and-brief.md) and compares compositions against professional work. With no clear identity or audience, start from the subject and study fashion, architecture and industrial design. Use the [visual critique](design-direction/references/critique.md) to judge what a working page still gets wrong.

Choose one primary design skill for a screen. Keep its typography, geometry, and color roles consistent across the product. The general `aesthetic-web-design` skill can support a quality review; explicit brand rules take precedence over its generic palette and type heuristics.

| Direction | Character | Example request | Working specimen |
| --- | --- | --- | --- |
| **Labs Web Design** | Fieldwork Screen, gray surfaces, square controls and optional Heraldry. | `Use $goosnav-labs-webdesign to build a registration list tool.` | [Component CSS](goosnav-labs-webdesign/assets/labs.css) · [Pattern Archive](goosnav-labs-webdesign/examples/patterns/index.html) · [Field Notes](goosnav-labs-webdesign/examples/field-notes.html) |
| **Goosnav core** | Editorial engineering: strong sans headings, Times prose, white space, ruled task regions, square controls; selective red, blue, and yellow. | `Use $goosnav-web-design to design an editorial Labs product page.` | [Local workbench](goosnav-web-design/assets/workbench.html) |
| **Goosnav early web** | Searchable catalogs, visible categories, compact navigation, restrained blue title bars, inset fields, and shallow bevels. Choose a coherent early-web or desktop family for the task. | `Use $goosnav-early-web-design for a refined early-internet software catalog.` | [Searchable catalog](goosnav-early-web-design/assets/catalog.html) |
| **Evangelion instruments** | Condensed instrument type, precise framing, semantic luminous color, optional CRT texture, and real product state. Select explicitly for this direction. | `Use $evangelion-ui to style this JSON workbench with subtle analog effects.` | [JSON inspector](evangelion-ui/assets/inspector.html) and [screen recipes](evangelion-ui/assets/templates/index.html) |

For the Comics Windows XP look, use the [4snav recipe with desktop and phone captures](goosnav-early-web-design/references/4snav-luna.md). For the interaction decisions behind that design, use [Elegant Interaction](goosnav-elegant-interaction/SKILL.md) with any existing visual identity. Productization 2.0 includes [lessons on recurring customer value and proof](goosnav-software-productization-2-0/references/4snav-product-decisions.md).

Use `$goosnav-labs-webdesign` for [Goosnav Labs design](https://github.com/goosnav/goosnav-labs-design), Fieldwork or Heraldry. A single-file converter can use the [fixed styles](goosnav-labs-webdesign/assets/labs.css), fonts and one button. A photo browser may need navigation and an inspector. Start with the task and compare only the relevant components to the demos.

The former `goosnav-fieldwork` name is retired. Use the new invocation in saved prompts. A full pack upgrade moves an unchanged copy of the previous skill to `.agents/archive/` when that slot is free. Linked or customized copies remain in place.

The [adaptation cases](goosnav-labs-webdesign/references/review-cases.md) distinguish the current design repository from the deployed example version. To verify the example assets, run `python3 goosnav-labs-webdesign/scripts/validate_skill.py --archive /path/to/goosnav-fieldwork.zip` against the [pinned starter](https://github.com/goosnav/goosnav-labs-design/blob/7ba56128ab8c4bddb38979d200ebc9613b42ed35/public/goosnav-fieldwork.zip).

The core and early-web source notes distinguish current Labs/3D Comic Engine implementation, documented brand rules, and the owner's October 23, 2026 extension for controlled primary-color accents and refined early-web chrome. Comics artwork, lettering, and assigned product colors keep their own rules. Evangelion remains an optional direction rather than the default Goosnav identity.

The early-web skill also carries the November 14, 2026 lessons from gsnv-paint:
useful application chrome without a fake operating system, task-driven workspace
order, discoverable project/export choices, coherent licensed icons, and stable
editing and saving interactions. Its [application usability reference](goosnav-early-web-design/references/application-usability.md)
and [behavior review cases](goosnav-early-web-design/references/usability-review-cases.md)
cover editors; the catalog specimen keeps its browsing focus.

To inspect the specimens, open their HTML files from your local checkout in a browser. They include their local CSS/JavaScript resources and need no build step. GitHub's file view displays the source. Install from the source folders to get the current skill, references, and assets.

The former embedded `evangelion-ui.zip` snapshot has been retired so there is one current version of that skill. The folder and its installers include the updated application example.

## Labs reports and presentations

Try `$goosnav-labs-report-design` with “Use these test results to prepare an editable report and a short briefing. Explain whether the release criteria were met.” The skill covers [writing](goosnav-labs-report-design/references/writing.md), [technical papers](goosnav-labs-report-design/references/reports.md) and [slide layouts](goosnav-labs-report-design/references/slides.md). It includes an [offline importer](goosnav-labs-report-design/scripts/start_project.py) for the reviewed ShareLaTeX and Beamer projects. Exact projects require an authorized Brain checkout or original ZIP. Private templates and licensed fonts stay outside this pack.

## Layout

Each skill directory is independently installable and contains `SKILL.md`, `install.sh`, `install.ps1`, and a local validator under `scripts/`. Detailed guidance lives in each skill's `references/`; Productization 2.0 includes browser launcher assets. Pack-level installers intentionally discover only top-level skill directories, so supplemental skills are not installed unless selected explicitly.

```text
goosnav-skill-pack/
├── README.md
├── install-all.sh        # ./install-all.sh  (no args = install all for the user)
├── install-all.command   # macOS: double-click to install all
├── install-all.ps1
├── validate-pack.py
├── .gitignore
├── goosnav-master/
├── goosnav-audit/
├── goosnav-quality-control/
├── goosnav-linting/
├── delusionmaxxing/
├── archive/              # retired methods, excluded from installation
├── goosnav-software-productization-2-0/
├── goosnav-mvp-delivery/
├── goosnav-games-and-animation/
├── goosnav-persona-study/
├── goosnav-simple-systems/
├── goosnav-architecture-reset/
├── goosnav-codebase-upgrade/
├── goosnav-website-legal-audit/
├── goosnav-seo-optimization/
├── pufferlib-refactoring/
├── goosnav-modular-coding-method/
├── goosnav-video-to-skill/
├── heartbeat-scratchpad-loop/
├── content-principles/
├── goosnav-viral-content-finder/
├── goosnav-ai-ugc/
├── goosnav-out-of-distribution/
├── nasa-v-model/
├── design-direction/
├── aesthetic-web-design/
├── goosnav-labs-webdesign/
├── goosnav-labs-report-design/
├── goosnav-web-design/
├── goosnav-elegant-interaction/
├── goosnav-early-web-design/
├── minimal-html-web-design/
├── evangelion-ui/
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
python3 test_install_pack.py
python3 goosnav-master/scripts/test_catalog.py
python3 goosnav-architecture-reset/scripts/test_coverage.py
python3 extra-skills/goosnav-codebase-architecture-flow/scripts/test_architecture_flow.py
bash extra-skills/goosnav-codebase-architecture-flow/scripts/smoke_test.sh
python3 -m unittest discover -s goosnav-software-productization-2-0/scripts -p 'test_*.py'
python3 goosnav-website-legal-audit/scripts/test_locate_flows.py
python3 test_marketing.py
python3 -B -m unittest discover -s goosnav-viral-content-finder/scripts -p 'test_*.py'
python3 -B -m unittest discover -s goosnav-ai-ugc/scripts -p 'test_*.py'
python3 goosnav-labs-report-design/scripts/test_start_project.py
node --test goosnav-persona-study/scripts/test_record.cjs
python3 goosnav-seo-optimization/scripts/test_seo.py
for validator in */scripts/validate_skill.py; do python3 "$validator"; done
for validator in extra-skills/goosnav-*/scripts/validate_skill.py; do python3 "$validator"; done
find . -mindepth 2 -maxdepth 2 -name install.sh -exec bash -n {} \;
find extra-skills -mindepth 2 -maxdepth 2 -name install.sh -exec bash -n {} \;
git diff --check
```

The pack validator runs Productization 2.0 packaging tests and checks that the master routing map covers every shipped skill at its actual path. The catalog tests exercise additions, removals, moves, duplicate identities and standalone validation. PowerShell parser checks run automatically from `validate-pack.py` when `pwsh` is available.

The Persona Study recorder tests run in Node. To include the offline browser trial, make Playwright available to Node and set `PERSONA_CHROMIUM` to the path of a compatible browser executable.
