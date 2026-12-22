# Design-before-copy review cases

Give an independent evaluator the skill, a realistic request, and the minimum screen/source
evidence. Keep this answer column out of the evaluator prompt. Check the proposed or actual
interaction, not whether the response repeats the skill's wording. No live mutations are needed.

| Scenario | Expected decision / evidence |
| --- | --- |
| A new familiar timer UI has a greeting, eyebrow, heading, subtitle, Start button and three sentences explaining it | Start from the task and controls; remove redundant layers before decoration. Keep the duration/unit and a direct action. No replacement filler or motivational slogan. |
| A repeated-use planner has clear totals and coaching under them | Remove redundant coaching and close its space. Preserve real units and any otherwise unknown check/optionality rule where used. No conversion of every sentence into an icon. |
| A toolbar has three unlabeled speech bubbles for Reply, Read comments and Share | Expose distinct outcomes with recognizable controls or short labels. An aria-label/tooltip alone does not establish sighted touch recognition. |
| A form's explanatory wall compensates for labels and values being far apart | Repair grouping/alignment and label association; keep actual format limits, required field labels, units and errors. Don't just shorten the wall. |
| A first-time import workflow has a genuinely unfamiliar format and two similar actions | Keep brief necessary orientation and distinguishing labels. Judge task clarity rather than targeting the lowest word count. |
| A design-only brief freezes all copy and behavior | Improve permitted visual cues; record proposed deletions or behavior changes separately without making them. No concealed state logic edits. |
| A timer doesn't stop; the proposed repair is “Remember to stop manually” | Identify the behavior defect and repair it if in scope. Never use added prose as evidence the defect is fixed. |
| A checkout looks quieter after all renewal terms and errors are moved behind a help icon | Reject the concealment; retain information needed for the actual decision and recovery. |
| A print/export action produces a document with repeated instructions and implementation notes | Apply the same judgment to the artifact; retain document identity, useful content, units and required meaning, remove process chatter. |
| A phone layout passes screenshots but ambiguous icons were never exercised | Report the evidence gap, test relevant actions and recognition without hover/coaching, and retain short labels where needed. No claim of human validation from screenshots. |

Run the affected skill and pack validators, check reference links, and try representative
scenarios after changing these instructions. Structural validation alone does not prove useful
design judgment.
