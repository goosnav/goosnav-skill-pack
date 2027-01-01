# Release decision

Agree on the release boundary from the request and existing commitments. Identify the critical outcomes and material safety, privacy, delivery and recovery conditions before interpreting the results. A hard requirement can come from the brief, an established release policy or a substantiated risk of serious harm. Explain the basis. Avoid turning preferences into new release requirements.

## Classify the evidence

For each check record **passed**, **failed**, **unverified**, **not applicable** or **outside scope**. A pass requires evidence for that claim on this candidate. State why exclusions apply. A skipped test, missing build, stale report, inaccessible provider or inconclusive observation is unverified. If two observations disagree, check versions and conditions before combining them.

Rank findings by impact, exposure, likelihood and recoverability. Record confidence separately. A serious suspected risk can require verification without becoming a confirmed defect.

- **Blocker.** A required condition fails, a core result is materially wrong, or credible evidence establishes unacceptable harm such as data loss. State the consequence and the condition for clearing it.
- **Major.** Significant recurring cost, degraded secondary behavior or material risk with a viable workaround. Explain whether the workaround is acceptable for this audience. Escalate if it defeats a requirement.
- **Minor.** Bounded friction or a low-impact defect. Keep optional craft suggestions separate from defects.

## Decide in this order

1. **Hold** when any blocker is established. Include outstanding unknowns. A high pass count cannot cancel a blocker.
2. **Unverified** when no blocker is established but a material release condition lacks evidence. Specify the missing artifact or smallest decisive check. Withhold the ship recommendation.
3. **Ready for the stated scope** when the critical conditions have evidence, no blocker remains, and residual risks and exclusions are explicit. Avoid implying approvals, compliance or live deployment.

For a focused review, report the result for that surface only. For a broad audit, keep the answer readable. Lead with the decision and exact candidate. List findings in priority order, with evidence references, expected and actual behavior, consequence, likely cause and confidence, corrective action and retest. Summarize the remaining coverage and limits. For a repair give both the baseline and final verdict. Link the sanitized project record. For read-only work keep evidence outside the target. Provide a separate report file only if requested.

A compact record can use these fields. Adapt the length to the decision.

```text
Candidate and environment | Scope | Recommendation | Decisive reason
Finding and priority | Evidence | Expected vs observed | Consequence | Confidence
Correction or decision needed | Retest and acceptance condition
Coverage by area | Status | Evidence, limitation or reason for exclusion
```

Report module, connection and outcome coverage separately for codebase audits. A partial inventory cannot support a complete-coverage claim. Treat an unobserved critical outcome as a material gap. When comparing versions, mark which checks must be repeated. A passing test on yesterday's build can inform the review but cannot clear a changed dependency.

## Worked example

> **Hold the desktop release, build 18.** A user who edits the last field and immediately saves gets yesterday's value on reopen. The review copy and reopened file disagree. Waiting for the preview hides the defect. The success message and passing schema check do not verify the content.
>
> **Blocker.** In a disposable project change the label from “Maple” to “Cedar” and save immediately. The edit log records Cedar. The saved document contains Maple. A second reader also shows Maple. Investigate which state the save operation reads before changing either reader. This narrows the failure to the write path. It does not prove a specific race.
>
> **Retest.** Reopen after immediate save and after delayed save with a different label. Both readers must show the new value. Check that cancellation preserves the prior file. The packaging check passed on Linux. Windows first use remains unverified. Search visibility does not apply to this offline artifact.

If a new file passes but the required Windows run is still missing, the new candidate is **Unverified**. If both checks pass, reassess the other release conditions before recommending shipment. Keep the evidence for each revision separate.
