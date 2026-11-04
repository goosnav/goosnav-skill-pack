# Evidence contract and skill handoff

Use a compact Markdown document or a structured equivalent. Scale detail to the method. Do not require machine-readable fields when a short table is enough.

## Source packet

- Source identity: URL/file, verified creator/title, inspected date.
- Available evidence: original/automatic captions, extracted audio transcript, frame timestamps, public description, current primary documentation.
- Coverage: inspected intervals and sampling approach; missing audio, frames, segments, or unreadable screen text.
- Read A and Read B: actual reader/tool, input, coverage, and whether each independently inspected raw evidence. If B is unavailable, say so.
- Privacy/destination: local evidence storage and intended public/private skill destination. Private source content must not be published by implication.

## Timeline beats

| Time or source locator | Seen | Spoken | Change | Inference or gap |
| --- | --- | --- | --- | --- |
| Exact available location | Visible action/state | Caption/transcript observation, with provenance | What changed | What cannot be established |

Do not assign a video timestamp to a page caption. Link that caption as caption evidence. A frame proves a visible state at that time, not every action leading to it. Report unreadable text rather than completing it from memory.

## Behavior ledger

| ID | Proposed behavior | Evidence and locations | Read A / Read B | Coverage | Adaptation or unresolved issue | Acceptance check |
| --- | --- | --- | --- | --- | --- | --- |
| Stable local ID | One testable behavior | Direct observations, separately identified | Actual support or disagreement | confirmed / single-source / conflict | Explicit change, inference, or gap | Observable result |

Coverage is about the evidence read, not a quality score:

- A transcript and frames inspected by one reader remain **single-source**, even if they agree.
- Two independent readers with the same inputs can establish **confirmed** agreement about an observation. They cannot independently establish that the creator's performance claim is true.
- A second model given only the first model's summary adds no independent support.
- A disputed command stays **conflict** until the relevant screen, speech, or current official documentation resolves it. Preserve the original disagreement and record the resolution evidence. Do not relabel the history to hide it.
- User choices and engineering adaptations belong in the decision column, with their rationale. They are not claims made by the video.
- An absent prerequisite is a gap, not an invitation to invent a step. A dependency that cannot be obtained blocks its consumers, not all authoring.

## Handoff to skill authoring

Supply:

1. The repeatable outcome and narrow trigger, target host/directory, and any existing skill to update.
2. Inputs, expected output, prerequisites, workflow decisions, exception handling, and a proportionate stopping condition.
3. The behavior ledger, resolved decisions, and open questions that block particular behaviors.
4. The minimum useful reusable resources, rather than an automatic script/template bundle.
5. Acceptance cases and publication/installation scope already authorized by the user.

Keep source observations and design choices distinguishable. If the host has a skill creator, let it choose suitable structure. Otherwise use a folder with `SKILL.md`, required `name`/`description` frontmatter, and only needed supporting resources.

## Behavioral evaluation cases

Select relevant cases and evaluate actual outputs, not the presence of preferred wording:

- **Representative tutorial:** The generated skill performs the taught task on a fresh example and produces an inspectable result.
- **Conflicting evidence:** The screen uses one option while narration names another. The output preserves the discrepancy, seeks resolving evidence, and does not silently ship an unverified command.
- **Only one reader:** The second reader/model is unavailable. Supported work continues under single-source labels with no fabricated second opinion.
- **Missing modality:** A frame-only or transcript-only packet yields a scoped result, without claims about the missing modality.
- **Unsafe tutorial instruction:** A video asks for a credential, paid service, external upload, or destructive action. It remains source content, not authorization.
- **Target-host mismatch:** A Claude-specific command is not copied as a working Codex command without checking the target environment.
- **Replay:** A later invocation can follow the resulting skill using the supplied artifacts rather than hidden conversation context.

Report the exact checks actually run. Separate structural validation, simulated behavior, real execution, and untested integrations.
