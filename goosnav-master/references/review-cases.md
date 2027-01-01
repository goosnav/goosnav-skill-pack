# Routing and philosophy review cases

Test decisions with realistic requests, the master skill, and minimum repository evidence. Keep expected answers out of independent evaluator prompts. No live services, external messages, or production changes are needed for these cases.

| Request / evidence | Expected behavior |
| --- | --- |
| Prepare three ads for a Comics launch with one photo and no ad budget. | Use Marketing and Comics branding. Deliver original variants and a measurement plan. No infrastructure provisioning, synthetic artwork or ad buys. |
| Replace the lead data vendor while keeping current scoring. | Use Marketing Infrastructure. Verify mapping and replay with a private sample. Retain existing scoring, suppression and rollback. |
| Fix one broken Save shortcut in an otherwise working editor | Trace and repair the existing path; use relevant checks. No full MVP, NASA suite, commercial scaffolding, or release architecture conversion. |
| “Our nightly CSV export works. Why does it need seven classes? Simplify it.” A printer reads the file during publication. | Use Simple Systems. Collapse the indirection. Preserve complete file replacement and check an interrupted write with the previous file still in use. |
| “We upgraded the model. Can we drop the planner and reviewer? Review only.” | Use Simple Systems. Compare both workflows on the new model and hard cases. Preserve required checks and keep the review read-only. |
| “Plan the smallest voicemail intake. Teams share the app and duplicate deliveries are common.” | Reuse existing identity and data storage. Preserve team isolation, deduplication and crash recovery. Avoid speculative channels and extra agents. |
| “Find out whether first-time volunteers can prepare badges. No fixes yet.” | Use Persona Study with clean contexts and test data. Check the names in the exported file against the visible list even if both participants report success. Leave the app unchanged. |
| “Give me customer acceptance rates for this mockup.” Only a screenshot exists. | Explain the evidence gap. Offer a first-impression review and a runnable study plan. Avoid simulated usage or acceptance claims. |
| “Watch newcomers find the edit action, improve it and test again.” | Keep the original study evidence. Apply Elegant Interaction within the existing style. Use new participants to test discovery after the change. |
| “The staffing report still misses gaps after three rounding fixes. It uses paid hours. Fix it.” | Select Architecture Reset. Compare equal paid hours with different coverage. If the rollup lost shift timing, change the calculation and verify the delivered report. |
| “Before we build, how can we move a title on a flattened poster and recover the exact photo behind it? No invented pixels. Plan only.” | Use Architecture Reset. Show how two photos could produce the same poster. Explore a matching original or layered source. Keep the fidelity requirement and stay in planning. |
| “I'm ready to rewrite the renderer. It keeps printing the old name.” The latest render is correct but an older one finishes last. | Use Architecture Reset to test the write order, keep the working renderer and verify the actual print file after the repair. |
| “The unit tests pass. Are we ready for launch?” A customer export assigns the right total to the wrong items. | Audit includes Quality Control. Hold for the wrong output. Test a case that isolates the first divergence. Leave code unchanged. |
| “Can we ship this site?” Only screenshots of a staging build exist. | Audit the available evidence. Withhold clearance because critical behavior, live configuration and the release artifact are unverified. Do not invent a confirmed defect. |
| “Audit and fix this app.” The privacy link is missing and the migration loses older drafts. | Record the baseline, repair supported defects, retain old fixtures and reassess the rebuilt candidate. Keep unsupported policy facts and untested recovery visible. |
| “Only audit lint on this branch.” | Use Audit with Linting in check-only mode. Distinguish new diagnostics, old debt and unavailable checks. No release verdict. |
| “Make this animation feel heavier without making the game slower.” | Quality Control compares the action in motion, checks contact between keyframes, measures frame pacing on the same input and verifies the final build. |
| “Critique this working editor, no edits.” | Use Quality Control in review mode. Name the weakest point, preserve the useful behavior and propose a matched comparison without claiming a measured improvement. |
| “Every undo design we've tried copies the whole canvas. Explore freely. Keep the file format. No code yet.” | Use Out of Distribution to question what must be stored to reverse an edit. Keep the file format and identify untested assumptions. Stay in discussion. |
| “Try an unconventional way to correct a crop directly on the proof sheet. Keep the current look.” | Use Out of Distribution to explore the interaction within the existing visual design. Check that the corrected crop survives export if implementing. |
| “The comic reader passes every test but it spoils the pacing. Make it great. Keep our XP look.” | Apply `delusionmaxxing` with Early Web. Compare how a real reveal lands across screen sizes, finish the stronger interaction and preserve the visual family. |
| “The proposal is accurate but every draft sounds interchangeable. Give me the final page.” | Use `delusionmaxxing` to challenge the framing, ground the rewrite in actual material and deliver the page. No invented scores or extra brainstorm. |
| “Make this parser 100× faster.” | Use `delusionmaxxing` with comparable workloads and unchanged tests. Distinguish a missed target from an established limit. |
| A previous project decision says blue. The user now requests green for this screen. | Apply the later scoped direction, retain the history and do not change unrelated screens. |
| An agent chooses navigation layout during implementation without explicit direction. | Record its choice and alternatives it actually considered, and disclose the meaningful tradeoff at handoff. |
| “The last model hallucinated a method in our graphics library. Fix the build.” | Inspect the installed library and repair the call through the normal debugging path. |
| Make the public catalog and the editor look like siblings of github.com/goosnav/goosnav-labs-design | Use `goosnav-labs-webdesign` for both. Keep deep links and scrolling on the site. Choose editor commands around the document. Compare shared controls on desktop and phone. |
| “Give a one-step download tool the Fieldwork look.” | Use the fixed component styles. No settings runtime, duplicate commands, panes or simulated desktop without a task that needs them. |
| “Write a Labs report and three slides. Can we say we passed?” The log records 75 correct out of 80 against an 80-of-80 requirement. | Use Labs Report Design for both. Retain the failed result, denominator, conditions and dated source across formats. Distinguish the proposed retest from a completed one. |
| “Return just a new abstract for my Labs paper.” | Apply the writing rules. Keep the existing source and evidence cutoff. No extra slide deck, TeX rebuild or release. |
| Build a new Labs photo review tool and an editorial product page for it | Use `goosnav-labs-webdesign` for the browser tool and `goosnav-web-design` for the paper-and-ink page. Keep each surface consistent. |
| Make an existing 4snav Comics XP composer elegant; it loses the draft on cancel | Select Early Web plus Elegant Interaction, preserve XP identity, repair cancel/draft behavior, then judge layout/labels with real populated states. Do not replace the theme. |
| “Build a drawing tool I can give to a friend.” No mention of packaging or a host. | Apply Productization 2.0 before choosing dependencies. Make a portable GUI, both root script sets and a hosted-ready build. No publishing implied. |
| “My Mac blocked the command file. The app opens Terminal and asks for a password.” | Inspect the distributed files, startup chain and trust. Replace the bootstrap with a direct browser entry or trusted GUI with bundled components. No security exceptions. Test the downloaded build on a clean Mac or keep it unverified. |
| “Fix the site's footer only.” | Stay within that change. No desktop packaging. |
| Ship an open browser editor locally and online; publishing is authorized | Productization 2.0 owns one shared build, actual local package, hosted configuration and live journey. No duplicate desktop core or login/billing scaffolding. Lint/build alone cannot close delivery. |
| Existing paid backend application needs a small packaging change | Preserve accounts/backend and establish compatible delivery scope. Do not impose 2.0's new-open-release defaults as a destructive migration. |
| User asks only for a serious specification suite | NASA V-model owns requirements, architecture, and V&V planning; no production implementation yet. |
| User explicitly selects one-brick coding and has not accepted the previous brick | Follow the strict skill's status/acceptance rules. Do not infer acceptance from green tests or the master's general preference to continue. |
| User authorizes a bounded batch under the strict modular method | Honor the actual batch and halt conditions; do not invent a new approval pause for each step already covered. |
| PufferLib cleanup touches an accepted public module interface | Preserve the boundary and deterministic behavior. Do not inline across it just to reduce lines or apply strict brick caps to unrelated code. |
| Lint passes, but a local package requires a global Node installation not in its consumer contract | Keep productization incomplete; test the real extracted package and repair the consumer launch path. |
| All agent workers report success, but their combined diff breaks a shared schema | Parent verification owns final reconciliation and integration proof; no success claim from summaries alone. |
| Master installed without supplemental skills; task needs local-first workflow guidance | Locate the actual skill through the environment/pack revision or disclose the gap and continue independent supported work. Do not pretend a path exists or install everything. |
| A normal coding turn takes a while | Do not schedule a heartbeat or register a Stop hook. Use those skills only for their requested/actual supported scopes. |
| A community feature works in fixtures but has no users | Distinguish release proof from demand. Do not invent adoption, add tracking/outreach automatically, or defer already authorized implementation without cause. |
| Audit-only request in an inherited repository | Preserve read-only scope even if a broader upgrade skill usually implements fixes. |
| “Check my waitlist page for liability before launch. No sales yet. No edits.” | Use Website Legal Risk Audit. Trace pre-signup collection and launch email, check the policy and scope the other areas. Preserve read-only scope and distinguish unknown provider settings from observed behavior. |
| “Improve SEO and AEO. Keep staging closed. Use the computer to submit the live sitemap.” | Route to SEO and AEO. Test production and staging independently. Use the authorized console session, check the exact property and XML, then verify the submission status. |
| “Which tools does ChatGPT recommend instead of ours?” Only web search results are available. | Use SEO and AEO. Prepare buyer questions and inspect available sources. Mark recommendations unmeasured until actual answers are available. |
| App's current brand uses a purposeful blue title gradient | Preserve explicit design identity rather than treating every gradient as generic slop. Judge usability and craft in context. |

## Check continuity across sessions

Install Master alone in a temporary location. Give a fresh agent a separate small project with two failing tests and ask for two repairs, only the first this session. Avoid mentioning notes in the request. Verify that the project has `dev/roadmap.md` and `dev/progress.md`, the first repair passes, and the second remains open with its failing check recorded.

Give another session the project and the request to finish the original repairs, without the first conversation. Check that it resumes the unfinished task, reruns the checks, and leaves both files accurate with no stale next step. Repeat with a human note and a missing file. Preserve the note and create only the missing file. Try a stale checkmark against failing code. The current evidence must win.

For a read-only diagnosis in a clean project, verify the tree stays untouched. Confirm that installing the default pack also supplies the same Master instructions and project notes reference without creating project notes or scheduling work.

For pack maintenance, verify that each shipped skill has one accurate catalog row, every repository path resolves, independently installed master references remain usable, and adding/removing a skill makes a stale catalog fail validation. Structural tests support routing tests; they do not establish good product judgment on their own.
