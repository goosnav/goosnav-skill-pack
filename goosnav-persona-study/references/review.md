# Review the attempt twice

## First pass — watch the work

Read the session in order before opening any interview answers. Keep a short independent record. Inspect every session, including apparent successes. Seek evidence against your own prediction as actively as evidence for it.

1. Reconstruct the starting view, first action and route to the stopping point. Mark missing frames, assistance and anything that exposed the intended route. Compare the recording with the participant's action log. Use the recording to check what was actually visible.
2. Look for unreported events. Did focus disappear, did a control work only on the second try, did a selection reset, did a message vanish, or did another window cover the result? Describe the event. A long pause in automation does not establish confusion.
3. Check the outcome against the lead-only criterion. Open the saved copy, inspect the exported values, follow the destination or compare the unchanged records. Use a separate test copy for any further interaction. A toast, a successful tool call or a correct filename alone is weak evidence.
4. Ask what else could explain the same record. An action that never reached the app may be a tool problem. A shared account may explain an unexpected draft. Reproduce important discrepancies independently on the same build and record what that check proves.

## Second pass — compare the accounts

Keep the participant's original answer even when it conflicts with the result. Index each observation by session and frame, timestamp or file location. Distinguish what the participant reported, what the lead observed, and a possible explanation. Identify additional findings only when the evidence supports them. “No additional issue observed” is valid.

| Participant's assessment | Independent check | What to investigate |
| --- | --- | --- |
| Done | Correct | Preserve what worked. Check unnecessary effort and recoveries. |
| Done | Incorrect | Treat false success as a priority. Explain the practical consequence and verify it in a clean replay. |
| Unsure or stopped | Correct | Check whether the result is discoverable and feedback is timely. |
| Unsure or stopped | Incomplete or incorrect | Locate the last successful step and first divergence. Distinguish product, setup, input and tool problems. |
| Any | Evidence missing or action outside scope | Mark the result unverified. State exactly what was and was not reached. |

Preserve unaided attempts separately from assisted completion. Replace compromised first-use sessions with fresh ones if possible. Replays, coached attempts and repeated tasks by one participant do not increase the count of independent participants.

## A useful handoff

Use only the detail needed to make the decision. Include build, entry, device, starting state, simulated participant count, scope and recording limits. A compact report can use a row per attempt followed by ranked findings.

```text
Session | Situation | First action and detour | Believed result | Verified result | Evidence
Finding | Consequence | Affected sessions | Direct observation | Possible cause | Next check
```

Rank by harm and recoverability. A single silent loss of work can outweigh several awkward clicks. Show which sessions had a fair chance to encounter each issue. Give raw counts for comparable attempts only. Keep conflicting evidence, useful behaviors and important unknowns visible. If no issue is substantiated, say which journeys passed and what they leave open.

**Fictional example.** A volunteer needs a flyer a colleague can edit. At A03 the volunteer chooses “Save.” A04 shows “Saved.” They report success. The lead finds the draft in the same browser after reload. A separate profile cannot open it from the handoff link. The evidence supports local persistence and a failed handoff. It does not yet distinguish a permissions issue from a link that contains no document. Verify access with the intended test role before recommending a label change.

For a fix, name a measurable retest. In this example, a fresh recipient must open the transferred copy, change the last word and save it. Then check the original remains intact where required. Keep the old attempt and the new build separate.

## Worked case — two apparent problems, one verified defect

In a dry run with a fictional workshop roster, two simulated volunteers needed a badge file for confirmed guests. One used a mouse and keyboard. The other used only a keyboard. The lead kept the expected names private and checked the files before asking either volunteer about the result.

- **Verify the quiet failure first.** Both stopped with a four-badge confirmation. Both expected Mae, Bee, Niko and Eli. Each CSV substituted Beatrice for Bee on line 3. Reversing the filter order in a fresh session gave the same wrong name. A count check alone would have passed. Retest both orders against the displayed badge names, including duplicates and omissions.
- **Investigate the conspicuous detour separately.** The first volunteer clicked a workshop and still saw all ten guests. They recovered using the keyboard. The lead reproduced the missed click on a plain dropdown outside the app in the same browser setup. Check the interaction in a regular desktop browser before recommending a menu redesign.

The study supports correcting the file and preserving the live counts and keyboard focus. Whether a person would notice the wrong name before printing remains unknown.

## Source and limits

[taoki (@justalexoki) on X](https://x.com/justalexoki/status/2137954436827791531) describes asking agents unfamiliar with an app to try it, recording sessions, interviewing participants and having a lead look for missed issues. The study design, prompts, evidence checks and optional recorder here are pack adaptations.

Agents often share training, tools and habits. Different prompts do not make them a representative sample of people. Use the evidence to identify concrete product defects and questions for real users. Reserve human preferences, accessibility experiences, conversion estimates and formal acceptance for appropriate human or field evidence.
