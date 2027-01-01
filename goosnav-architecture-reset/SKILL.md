---
name: goosnav-architecture-reset
description: Reassess failing software or a proposed design from the customer's inputs, required output and constraints. Use for context drift, whole-system diagnosis, when patches keep missing the goal, tests pass but real results fail, an agent keeps defending a bad assumption, or a new project's proposed architecture needs a feasibility check. Diagnose what to keep, repair or replace and verify the authorized change.
---

# Goosnav Architecture Reset

**If the code and design notes vanished, what would the customer still need?** Answer in terms the customer could recognize before adopting the project's vocabulary. Then make the current design and any replacement earn their place against the same evidence.

For a broad existing-system or context drift request, follow the [system review](references/system-review.md). Map every module, connection and outcome, test each, then repair confirmed causes locally and reversibly by default. Preserve baseline evidence first. A focused repair can stay focused. Explicit review-only, diagnosis-only, report-only and no-change instructions take precedence. For planning, produce a design and a way to disprove it. Never infer permission to publish, migrate real data, spend money or change live systems.

## Reconstruct the job

Start with the latest request, corrections, actual examples and the person or system that consumes the result. Inspect applicable instructions and commitments. Check the claims in design notes, tests and earlier agent summaries against actual behavior. If intent is unclear, look at what downstream users do with the result and which outputs they rejected. Distinguish those observations from your inferences.

Write a short working example before proposing a fix. Use the project's existing notes or the response as appropriate.

- **Input.** What does the person actually have at the start? Include ordinary imperfections, scale and effort. Would a proposed input require them to solve the hard part themselves?
- **Output.** What can they do with the result next? Specify the artifact or state, what must change, what must survive, and what happens on uncertainty or failure.
- **Quality.** Pair a good result with a plausible but unacceptable one. Name the observation that separates them. Use supplied tolerances, reference examples or direct inspection where judgment matters. Label provisional criteria. Never invent a passing score.
- **Boundaries.** Separate required properties and forbidden methods from suggestions about implementation. Check both the result and how it was produced. A lookalike made by a prohibited route fails.

For a proposed technique, ask what failure it is meant to prevent. Challenge a poor suggestion with a concrete counterexample and use a better route when the method is open. Honor an explicit requirement even if inconvenient. If two firm requirements conflict, show the smallest example and ask which may change. Continue independent work. Do not silently relax the goal, change the input burden or claim a guess was a user decision.

## Find the assumption doing the damage

Sketch the shortest plausible route from those inputs to the result without reusing the current component list. Work backward from the consumer. What information, decisions and state must survive each step? Which steps exist only to undo damage from an earlier step?

**Existing software.** Check for forbidden operations and external side effects before running the code. Block prohibited calls and make attempts observable. Reproduce the problem through the normal entry point on a representative failure and keep a working case for comparison. Inspect the actual saved, returned or delivered result. Follow the same item through the running path. Find the last correct value and the first point where required information or behavior is lost. Trace that change back to its cause. Verify which code, configuration and fallback actually ran.

**New software.** Walk a realistic example through the proposed design by hand. Identify the earliest step that needs information the customer lacks or a capability nobody has demonstrated. Compare with a direct route. Before building surrounding infrastructure, test the riskiest operation on difficult input when authorized. For a plan alone, state the exact trial, expected result and design decision it would change.

Choose a test that could make you abandon your favorite explanation. State what it predicts and what a competing explanation predicts. Change one thing at a time.

| Question | Decisive observation to look for |
| --- | --- |
| Could the job be done from these inputs? | Two situations have identical available inputs but require different answers. Identify the missing fact. If the inputs differ, find where the software erased the distinction. |
| Is the core operation wrong? | Run it directly on known input. Feed a known-good intermediate result to the next step. Check whether the defect follows the operation or remains downstream. |
| Does orchestration break a good operation? | Replay one failing run. Compare what the agent saw, the tools it could call, the arguments it sent and what the tools returned. Check state transitions and writes for stale reads, retries, discarded edits or premature success. |
| Does the check reward the wrong behavior? | Give it a convincing wrong result. If it passes, repair the check against the customer's example and retain valid coverage. |

A bypass or hand-made intermediate is diagnostic evidence only. Reconnect the real path. If execution is blocked, separate what the source proves from what still needs a run.

## Change course when evidence changes

When attempts pile up, list what they all assumed. Pick the shared assumption whose failure would change the design most. Record its prediction, the observation and the decision in a few lines. When a prediction fails, retire or revise the assumption **before another patch**. Discard your failed workaround safely. Reopen the earliest disputed step if the same failure returns, exceptions multiply or a metric improves while the artifact stays wrong. Repeat an experiment only when it can teach you something new.

Compare the strongest local fix and the direct alternative on the same cases. Reject any route that violates a firm constraint. Among viable routes weigh quality, reliability across inputs and repeats, customer effort, complexity and migration risk. Count the work to make a route dependable, including its workarounds.

- **Repair locally** when one script, transition or check explains the failure and the surrounding path can meet the contract.
- **Replace the mechanism or architecture** when its assumptions prevent the result. Show the counterexample. Prove the new path on the hardest meaningful case before widening the change. Replace the whole design when the obstacle spans it. Sunk effort and file count carry no authority.
- **Challenge the concept** when even a correct implementation lacks a necessary fact or cannot satisfy the constraints together. Show the limit and the least burdensome viable choice. Distinguish an unproven method from an impossible promise.

Protect user edits, stored work and supported interfaces. For a replacement, establish a reversible cutover, test old data and recovery, switch the actual callers and retire superseded paths within scope. Avoid leaving competing sources of truth.

## Prove the result

Run the original failure, a previously working case and a fresh variation that would expose a special case. Derive expected results independently of the suspect logic. Exercise relevant repeat, interruption or recovery paths. For variable results, report failures across repeated runs as well as successes. Inspect what the customer receives and check method restrictions across normal and fallback paths. Preserve a regression test that would have caught the old behavior. Correct misleading guidance within scope so the next session can see which assumption failed and why.

Report the result, decisive evidence, what changed or stayed, and any unverified limits. Stop expanding the design once the agreed job works reliably. If uncertainty remains, name the next observation that would resolve it.

See [worked examples](references/worked-examples.md) for prohibited shortcuts, stale writes, a series of failed patches and a new design that assumes missing information.
