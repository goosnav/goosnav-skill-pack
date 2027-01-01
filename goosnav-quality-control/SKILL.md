---
name: goosnav-quality-control
description: Review or improve the quality of a product that may already work. Use for a quality pass, polish, code quality, performance, reliability, usability, accessibility, visual design, gameplay, animation, media or output fidelity. Select applicable specialists, compare alternatives and verify the delivered result. Use goosnav-audit for an overall release decision.
---

# Goosnav Quality Control

**What would still disappoint the person using this if every automated test passed?** Find the precise action, delay, frame, passage or failure that answers that question. Preserve what already works well.

For a standalone review or critique, inspect and recommend without editing. When asked to improve, implement the best supported change and verify it. Inside a broader audit inherit its scope, repair authority, baseline and final candidate. Return findings to the parent without starting a second audit or deciding release independently.

## Set the standard

1. Identify the recipient, input, intended effect, supported environment and exact deliverable. Inspect the actual product and its constraints. An editor, the exported movie and the phone playing it can each produce a different problem.
2. Anchor the review in the brief, a known good result, a representative example or an observed baseline. Name one difficult case and what must survive an improvement. Distinguish a **requirement** from a **measured baseline** and a **craft judgment**. State assumptions where a target is missing. Never invent a passing score.
3. Use the [product checks](references/product-checks.md) to select relevant methods yourself. For a broad pass cover the user journey, underlying code and runtime, presentation and delivered output where present. For a narrow request stay on that dimension and its immediate regressions. Read relevant specialist instructions from the same pack or installation when available. The checks here work independently. Identify any gap left by a missing method or artifact.

## Inspect the experience and its cause

For visual, interactive or time-based work, follow the [experience review](references/experience-review.md). Set the design standard from the identity and audience first. Use the Goosnav design suite for Goosnav LLC and Goosnav-branded work, and `design-direction` for other open briefs. Search for evidence of failure even in your own strongest work. Inspect the actual renders, play through the controls or watch the delivered sequence. Missing direct evidence leaves the corresponding judgment unverified.

Run the ordinary path with realistic material, then the hard case. Capture a reproducible baseline before changing anything. Use safe copies and synthetic data. If execution is unavailable, inspect the evidence you have and label which conclusions still require a run.

- Start at the receiving end. Open the file, replay the sequence, use the controls, read the result or call the public interface. Find where someone would hesitate, misread, lose work, wait or notice a break in continuity.
- For qualitative work, compare what the result communicates with the desired experience. An attractive page that signals the wrong priority and a working page that looks generic have different defects. Explain the gap with visual evidence and a better precedent. Assess visual craft separately from task completion.
- Test the test itself. Would it reject a confidently wrong answer with the right format, total, speed or exit code? Try a controlled counterexample and confirm why it fails. Inspect the specific content, meaning, state change or visible detail that distinguishes them. A green proxy cannot overrule the observed result.
- Trace the observation to the implementation. Is a slow interaction waiting on a query, drawing too much, or giving no feedback? Inspect timings and state changes before choosing a fix. A source smell alone does not establish a runtime effect.
- Separate a broken contract, a measurable regression, a specific craft weakness and personal taste. Prioritize consequences, frequency, cost of recovery and confidence. A rare lost edit can outweigh a common visual annoyance. Preserve intentional style and artist choices.

## Try a better approach

Use `delusionmaxxing` when a correct first pass still falls short. Imagine the current approach perfected. If the problem would survive, challenge the approach. On the hardest part, compare a credible alternative with the baseline at comparable fidelity. Prefer removing a step, correcting a cause or improving the material over adding explanations and effects. If every proposal repeats the same assumption, use `goosnav-out-of-distribution` where available to find a materially different approach within the brief. For a review, give the proposed comparison and mark it untested.

For implementation, use the same inputs, camera, workload and test conditions where relevant. Inspect side effects on other dimensions. A faster export that drops detail, a smooth animation with sliding feet or cleaner code that loses retries fails the comparison. Keep the original if it wins. Follow the [comparison examples](references/comparisons.md) for conflicts between quality and cost.

## Verify and return the result

Finish the winning change throughout the requested deliverable. Recheck the original weak point, a previously good case and a fresh variation. Test the actual export or build after integration. Stop when another change would only express a preference, repeat a failed idea or expand scope.

Lead with the delivered result or the highest-impact observation. For each important dimension say **meets the target**, **needs work** or **unverified**, with a location, evidence, consequence and precise next check. Show before and after when measured. Identify what to preserve and any tradeoff. Tie craft judgments to what can be seen or heard. Distinguish simulated observations from real user feedback. Escalate material defects to the parent audit if present.
