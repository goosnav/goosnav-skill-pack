# Decision records and review

## A compact record

Keep the user's wording and the agent's interpretation separate. Use one entry per decision when that helps search. The source can be a conversation link, file and line, or another accessible pointer. A source pointer may be unavailable in some environments. Say so. Use a private record if the source cannot safely be committed.

```markdown
## D-014 — Product family
Status: current
Scope: Example editor, visual design
Date: 2026-12-28
Source: user request, conversation reference if available
User's words: “Keep the blue title bar on this editor.”
Context: Restyling the editor's toolbar.
```

If the user later says “Use the green title bar on the editor instead,” add a new record with those exact words and a link to D-014. Mark D-014 superseded for that editor. Do not infer that all future products must use green.

A design-choice note can be much smaller:

```markdown
- Toolbar grouping: placed Save beside Export to make both outputs findable.
  Considered a separate menu. Kept the buttons because both are frequent.
```

This is an agent decision, not a user directive. Report it with any alternatives actually considered. No mandatory table, fake debate, numerical score or extra explanation in the product.

## Review cases

- The ledger says “Keep Comics XP blue” for one editor. A new request changes only its toolbar. Keep the visual family. A separate Labs site does not inherit that decision.
- The user says “Use green for this release” after an earlier blue decision. Apply green in that scope, preserve the history and link the newer decision. Do not apply the change to unrelated products.
- A record says “maybe use tabs” with no final decision. Treat it as tentative. Choose the best in-scope solution without a new approval ritual.
- “Yes, push this fix” grants the requested push. It does not authorize future pushes or turn into a project-wide policy.
- A design choice was made during an earlier session, but its alternatives were not recorded. Report the choice and say alternatives are unknown. Do not invent them.
- A task asks for an exact final artifact or read-only audit. Honor that scope. Do not create a ledger during a read-only audit.
- After context compaction, the progress notes say the task is done but current tests fail. Inspect the current state, retain the original user goal and fix the failure within the authorized task.
- The user requests a private design direction while the repository is public. Keep the private quote out of the public ledger and verify the storage location before recording it.

## Sources

[Gary Basin's Rulings](https://github.com/gbasin/rulings) inspired preserving a user's exact words and tracking supersession. This skill uses ordinary Markdown and project instructions. It does not install or invoke Rulings or download conversation history. [Thariq's design decision prompt](https://x.com/trq212/status/2136923689232855137) inspired reporting choices and alternatives considered. Its prompt does not establish that context configuration is automatically corrected. This skill applies that idea to explicit handoffs and rechecking the current project.
