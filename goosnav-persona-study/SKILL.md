---
name: goosnav-persona-study
description: Run a simulated usability study with independent agents who encounter a working app for the first time. Use for persona studies, uncoached first-use tests, onboarding and discoverability checks, or a simulated user acceptance rehearsal. Record real interactions, debrief each participant and independently verify the outcome. Human research and formal acceptance require separate evidence.
---

# Goosnav Persona Study

**Could someone who missed every design meeting get the result they came for?** Give fresh agents a reason to use the app. Let them choose the route. Inspect their attempts, including the ones they consider easy.

You are the study lead. Separate the participant, the observer and the person who can check the delivered result. The lead can do the last two jobs. Keep your product knowledge out of the participant's session.

## Decide what counts before running

- Name one decision the study should inform. Identify a real entry point, starting state, user-owned input, outcome and likely cost of a mistake. Choose a task where someone could reasonably succeed, give up or believe they succeeded too soon.
- Write a **lead-only check**. Specify what to inspect outside the success message, such as the contents of an export, a reopened edit, the recipient's view or the state after cancel. Identify what must stay unchanged. Record the build and test conditions. Keep suspected problems and the route you expect private.
- Prepare a safe starting state. Use fictional data, disposable accounts and an isolated copy when possible. Check that the app opens and recording works without rehearsing the path with participants. Keep a study read-only with respect to the code unless repairs were requested.
- When only a design or inaccessible app is available, do the supported work and label it precisely. A prototype can support a navigation trial. A screenshot supports a first-impression review. Neither proves that the underlying operation works.

## Choose perspectives that change the task

Start with someone who has an ordinary reason to use the product. Add a contrasting case where experience, input, device or context could change a decision. For a focused question, start with two or three independent sessions unless the brief sets a different scope. For each one, name a choice it can illuminate. If two briefs differ only in personality, change the situation or drop one. Never invent an audience distribution.

Use domain knowledge people plausibly bring to the task. A bookkeeper knows what a reconciliation is. They have never seen this app's custom names. A returning customer can start with a saved project without knowing which menu restores it. Avoid biographies that prescribe reactions or stereotypes. Test actual keyboard operation, narrow screens or other constraints you can implement. Do not claim lived experience from a prompt.

For comparisons, hold the job, data and build fixed and vary one condition when practical. For broader exploration use distinct jobs and report them separately. Put the highest-value first encounter first. An agent who has learned the interface cannot repeat a first encounter.

## Run independent sessions

Use the [field guide](references/field-guide.md) to prepare the brief, capture interactions and conduct the debrief. Send only the completed participant brief during the attempt.

1. **Start clean.** Use one fresh context per participant with no inherited conversation. When supported, use `fork_turns="none"`. Keep repository context, onboarding hints, prior findings, other sessions and the grading criteria out. Use a neutral working directory and a fresh browser profile or equivalent. A new tab can share state. Record any unavoidable exposure.
2. **Hand over a goal.** Supply the real entry point, situation, safe materials, interaction constraints, recording method and stopping point. Let participants use what a customer can actually see or access, including in-product help. They must operate the product. Do not suggest controls, hidden routes or correct answers.
3. **Observe without steering.** Capture the first view, ordered actions and outcomes, mistakes, recovery, stopping state and any artifact. Keep each session's evidence separate and private. Run concurrently only with isolated tools, storage and records. Freeze the build until the round ends. Never relay a discovery from one participant to another.
4. **Respect the stop.** Success, abandonment, an unsafe next action, an environmental block or the agreed limit all end an attempt. Preserve what happened before offering help. Record any assisted continuation separately. An agent who stops has provided useful evidence.

For a playable product give the participant an objective and a safe restart point. Record their actual input sequence, on-screen response, recovery and second attempt. For a rendered interface preserve populated views at the participant's size. Independently open the captures and resulting artifact. Separate poor recognition from a control that never worked. A participant's confidence, passing score or completion time alone cannot establish quality.

If fresh agents are unavailable, use a clean interactive walkthrough where possible. Disclose prior knowledge and label it a single walkthrough. Changing hats in one conversation does not create independent observations. If nobody can interact, provide the prepared scenarios and missing prerequisites, with no invented findings.

## Review before reading the verdict

Inspect the ordered evidence and the artifact first. Record your own observations before reading the participant's interpretation. Then ask that same participant the [debrief questions](references/field-guide.md#debrief-after-the-attempt). If the platform returns everything together, separate the evidence from the commentary where possible and disclose the review order.

Use the [review method](references/review.md) to check outcomes, find events the participant did not mention and rank problems by consequence. Keep disagreements. A participant may be correct despite low confidence, or confident with the wrong file. Verify high-impact findings in a separate clean replay without changing the original record.

## Deliver the decision

Lead with what the observed attempts support. Identify the study as simulated, give the scope and actual number of sessions, and link findings to safe evidence. Show where each attempt ended, what each participant believed, what you verified, and what remains uncertain. Include what worked and should survive a change. Avoid invented quotes, human timing estimates, market claims and sign-off.

For a study alone, stop after reporting findings and useful retests. For authorized fixes, preserve the baseline, repair the cause and rerun the outcome check. Use a fresh participant for discoverability. A scripted regression can verify correctness while leaving first-use behavior untested.

The [source and limits](references/review.md#source-and-limits) distinguish the original idea from this pack's procedure.
