# A small project contract and evidence record

Use the target repository's existing conventions. This is a prompt for capturing decisions, not a mandatory new file or formal specification suite.

## Outcome

For **[person in a situation]**, turn **[input]** into **[usable result]** through **[entry point]**. Completion is observable as **[result/check]**.

Record only decisions that change the work:

- Included work and explicit non-goals; existing behavior, data, identity, and edits to preserve.
- Runtime/platform/browser/viewport promises, persistence and editable save/export expectations.
- Current implementation owner; visual owner if relevant; supporting verification/release skills and why.
- Delivery requested: local change, pushed commit, prepared package, hosted-ready build, or verified deployment. Identify the destination from actual project configuration/user context.
- Existing authorization, actual unresolved decisions, and any deliberately chosen staged acceptance method.

## Evidence

| Requirement or preserved invariant | Observable check | Evidence / exact command and environment | Status |
| --- | --- | --- | --- |
| Primary task | Start at the real entry point and obtain the result | Record what actually happened | Not run / pass / fail / blocked |
| Relevant failure/recovery path | Invalid input, cancel, retry, or interrupted operation | Preserve useful work and check the actual state | Not run / pass / fail / blocked |
| Changed behavior and static quality | Existing relevant tests, lint, format, types/build | Record scope and exit results; don't conflate gates | Not run / pass / fail / blocked |
| Requested release form | Launch the package / open the deployed revision / inspect output | Record supported targets and missing coverage | Not run / pass / fail / blocked |

A proof record may be one short section in the final response for a small task. For a release, keep enough non-sensitive evidence in the established project location to reproduce it. Do not copy private inputs, credentials, or personal transcripts into source control. Screenshots show appearance; pair them with the actual relevant interaction checks.

## Handoff

Pass the current revision and dirty state, contract, selected skills, changed boundaries, checks/results, real unresolved blockers, and next concrete action. Do not pass an entire transcript where a small truthful handoff is sufficient. A receiving agent must inspect the current tree before trusting inherited claims.
