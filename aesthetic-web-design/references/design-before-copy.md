# Design before copy

An agent can explain a confusing interface faster than it can improve that interface. Resist
that shortcut. Make relationships and actions apparent, then use words for the meaning that
the design cannot carry clearly. This applies to new screens and cleanup, including dialogs,
print layouts, and exported artifacts within a web-design task.

## Decide what the phrase is doing

Start from a populated screen and one real task. Identify the object, the available actions,
and how someone recognizes the result. For each explanation, ask what becomes harder without
it. Choose the smallest effective change:

1. **Delete redundant narration.** A line that repeats the heading, names an obvious control,
   congratulates routine progress, or fills an empty area usually adds reading rather than help.
   Remove its reserved space too. Do not retain it as a tooltip by reflex.
2. **Express the relationship in the design.** Put the action beside the object it affects;
   align labels with values; use shared baselines, closer spacing within a group, and larger
   separation between groups. Place units beside values. Give interactive controls a consistent
   shape and recognizable states. Preserve semantic grouping and meaningful reading order.
3. **Use a recognizable control or symbol.** Prefer an existing native or project convention
   over a new metaphor. Judge it in context at the rendered phone size. Add an accessible name;
   keep the visible word if the symbol leaves more than one plausible outcome. Avoid turning
   a short instruction into a decorative rebus of icons that now needs a legend.
4. **Keep the shortest useful language at the decision.** Name the object, distinguish similar
   actions, state a necessary limit or consequence, or explain a specific recovery. A short
   label can communicate an unfamiliar concept more directly than shape or placement alone.
5. **Disclose occasional detail where it is used.** Reuse existing contextual help when useful.
   Do not build a new help system to house filler. Required consent, price/renewal terms,
   destructive consequences, field labels, and critical errors stay available at the decision;
   they do not become hover-only content or disappear behind an unlabeled question mark.

If missing behavior causes the confusion, repair that behavior when authorized. A timer that
fails to stop, a Save button that loses edits, or a missing selected state is not fixed by an
instruction. Under a styling-only or read-only brief, explain the needed change separately and
stay within scope. Preserve protected copy and facts until their change is authorized.

## Concrete choices

| What appears on screen | Better design decision |
| --- | --- |
| “Use the buttons below to zoom in and out” above `−` and `+` beside a zoom value | Remove the sentence. Group the controls around the value; retain accessible Zoom out/Zoom in names and targets. Check that the symbols cannot be mistaken for adding/removing an item. |
| “Click a card to select it” over a row of options | Make options recognizable as selectable and show the current selection. Preserve keyboard interaction and semantic selected/checked state. Keep task-specific guidance if the options themselves remain unfamiliar. |
| “This button deletes the item on the left” in a table header | Put the action in the item's row and associate it with that item. Preserve a clear action name and any required consequence/confirmation. |
| A familiar planner's totals followed by “Stop when the timer ends,” “Full focus earns the check,” and “Par is optional” | Keep totals, units, and useful headings. Remove coaching that the established workflow already makes clear. If optionality or the condition for a check is otherwise unknown, keep a compact cue beside the relevant header/control, such as “Par (optional)”; spacing cannot invent a scoring rule. Do not add a motivational footer in the vacated space. |
| A “Paused” screen with a subtitle, a sentence describing Resume, and a footer about returning to the adventure | Keep the state and necessary actions. Remove the stacked paraphrases. Keep unfamiliar input/capture consequences only when needed for a real decision; put developer explanations in documentation. |
| A speech bubble might mean Read comments or Reply | Keep the distinguishing word or use a better established control. An accessible name alone does not tell a sighted touch user which outcome to expect. |
| “Choose a file to get started” above a labeled file chooser | Remove the duplicate prompt. Retain real format/size limits at selection, and a specific error if an actual file is rejected. |
| A first-run empty state has no obvious way to add the first item | Give it one direct action with a clear label. Keep a concise explanation if the concept or required input is unfamiliar. Do not replace necessary orientation with an unexplained symbol. |

These are choices in context, not blanket deletions. User writing, product information, useful
article text, prices, legal meaning, and domain instructions are not clutter merely because
they contain words. A clean result may keep more text than a cryptic result.

## Verify understanding, not a word quota

- Compare the same populated desktop and narrow views. Include a long name, selected state,
  and relevant empty/error state. Check that removed copy did not leave holes or break groups.
- Attempt the task without explanatory narration or hover. Identify which object each action
  affects and predict its result before activating it. Check keyboard order, focus, accessible
  names and state, touch targets, wrapping, and the actual result.
- If a person unfamiliar with the design is available, observe the first control they choose
  and where they hesitate. An agent review can expose ambiguity; it is not a human usability
  study. Report only the recognition and interaction evidence actually obtained.
- If comprehension fails, first revisit the control or relationship; restore a concise label
  when it resolves the ambiguity. Do not respond by adding paragraphs or forcing icon-only UI.
- In the handoff, name the meaningful design changes and any unresolved ambiguity. Keep audit
  notes and design rationale out of the customer interface. Word-count reduction is not proof.

## Source and scope

The owner's 2026-12-22 brief and marked-up planner photo motivate this workflow: stop using
explanatory prose as a substitute for intuitive design. The image is not redistributed here.
[Garrett Petersen's linked post](https://x.com/garrettpetersen/status/2135139091926913073)
argues that each piece of on-screen text should justify itself, particularly in generated game
interfaces. Its text was retrieved on 2026-12-22 through the
[public post mirror](https://api.fxtwitter.com/GarrettPetersen/status/2135139091926913073).
The decision sequence, examples, and preservation/verification rules above are this pack's
application of the owner's request, not a claim that the post prescribes these details.
