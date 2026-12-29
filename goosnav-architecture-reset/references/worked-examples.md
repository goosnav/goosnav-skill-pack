# Worked examples

These are fictional cases. Use the differences between them to choose a test for the project in front of you.

## Color the existing drawing

An artist has a transparent line layer, a palette and a few color hints. They want editable flats beneath their exact ink, ready for the next panel. They forbid generative image synthesis in the artwork. The design notes call a high visual similarity score a success.

**Define a rejection case.** A gorgeous redraw with a slightly different eyelid fails. So does an unchanged drawing with color leaking from the jacket into the background. Use a panel with thin antialiased ink, a small gap in a contour and two touching regions. Keep another panel out of tuning.

- Compare the reopened ink layer's decoded pixels, alpha, dimensions and registration with the original. Inspect the separate color layer for missing fills, halos and spills at the edges. Edit a flat, save, reopen and inspect the exported composite too.
- Trace the pixels back to the permitted operations. Inspect tool calls and alternate paths. Exercise the low-confidence branch with any forbidden provider replaced by a test double that fails on invocation. A pixel comparison alone cannot establish how the colors were produced.
- If the artist explicitly allows generated palette inspiration, confine it to that role. Keep generated imagery out of the artwork. A blanket ban on generative AI rules out even that step. A narrower permission still grants no permission to upload the drawing.

**Separate the possible causes.** If the system uses masks, save the mask, the fill command and the resulting flat for the same failing panel. Run the fill directly against the current mask. Then substitute a verified mask and repeat through the normal workflow.

| Observation | What to change next |
| --- | --- |
| The same fill works directly. The worker also paints the right pixels but a late retry restores an older layer. | Replay the two completions out of order. Repair which revision may commit and test save and reopen after the stale completion. Keep the painter. |
| The mask already merges jacket and background across the gap. A verified mask fixes the spill. | Test gap handling on a working copy of the boundaries. Include an intentional opening of similar width. If a global threshold closes both, stop tuning it. Try a local boundary hint if the agreed input permits one. Keep the ink intact. |
| The pipeline only retains a flattened generated image. No stage has the source ink or editable regions. | Replace the rendering path. Carry the source layer through untouched and use masks, fills or brush operations on separate layers. Prove the difficult panel survives the actual file format before migrating the rest. |

A hand-drawn mask localizes the fault. Requiring the artist to trace every region to make the verification pass would change the job. If the agreed inputs cannot resolve a genuinely ambiguous contour, show that ambiguity and the minimum decision it needs.

## Retire a bad assumption in a staffing report

Three patches adjusted rounding. The tests all pass. The report still says a desk had two people on duty all day while someone worked alone for four hours. A concise record could read like this.

> All fixes assumed paid hours determine coverage. That predicts the same answer for two desks with 16 staff-hours each. Lake had two people for eight hours. Park had three people for four hours and one for the next four. Lake was short for zero minutes and Park for 240. The CSV contains shift times and names, but the daily total discards both. No rounding change can recover them.
>
> Keep the CSV and dashboard. Replace the daily total with a count of distinct people on duty between shift changes. Check it against a separate minute-by-minute tally, including duplicate shifts, handovers and a one-minute gap.

## Plan a stock counter before there is code

A shop wants an offline scanner that counts each physical item exactly once. The scanner supplies a product code and timestamp on every scan. Someone suggests a five-second deduplication window.

Walk two histories through that rule. One carton scanned twice two seconds apart must count as one. Two identical cartons scanned two seconds apart must count as two. With product codes alone both histories can emit the same events. No choice of timeout can guarantee both answers.

Check what the scanner actually exposes. If it records a serial per carton, plan to persist seen serials per count session and derive totals from those records. Test two distinct serials for one product, replay of one serial after restart and a new session that legitimately counts it again. Reject this design if the identifier is per scan or per product.

If there is no item identity, distinguish duplicate delivery of one scan from a second physical scan. A stable event ID can address only the former. Explain the remaining choice between acquiring item identity and asking the operator to resolve ambiguous repeats. Verify the extra effort is acceptable before changing the input contract. A plan can end with that decision and a concrete trial. There is no reason to build a queue first.
