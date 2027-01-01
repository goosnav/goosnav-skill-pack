# Rehearse a movement once

Decide whether the viewer needs to recognize a **sequence** or reproduce a **specific performance**. Try a timed prompt for the first. For exact placement, repeated takes or a difficult contact, use an approved performance or a mannequin. Keep real demonstrations directly in the cut.

## Long movement from a prompt

[Kumo’s post](https://x.com/kumo0x/status/2139017494874460647) makes the subject change the shot size. The phone and room landmarks stay put. An opening near the phone becomes a clear full-body view by about 3.5 seconds. A wide stance narrows, small hand accents alternate with steps, and the dancer turns away and returns. Around 17–20 seconds a second turn lets us see the movement from behind. The [portrait sheet](https://pbs.twimg.com/media/HarptkLXAAAMma8.jpg?name=orig) covers the front, profile and back. Those views become useful when the face disappears.

The public text says 26 seconds. Its prompt excerpt specifies 15 seconds at 9:16. The video-only copy inspected on 1 January 2027 contains 779 frames at 30 fps, 720 × 1206, about 25.97 seconds. Consecutive frames around 15 seconds show the arm and hair continuing through a turn. A continuous-looking result cannot establish the number of jobs, an extension, the original aspect or edit history. The linked kit requires a follow. The [quoted article](https://x.com/kumo0x/status/2132218547619209295) covers reference methods without resolving the timing discrepancy.

**Write the path before the gestures.**

1. Mark the nearest and farthest positions, the floor under the feet, turning clearance and one unmoving background feature. Put the camera where all required actions will read. If the performer travels, avoid asking for a compensating zoom by default.
2. Rehearse the hardest transition. At its start and end name the facing, supporting foot, free limb, direction of travel and anything still moving. Advance by physically reachable poses. Release a loaded foot before it travels. Give hair or loose clothing a moment to settle.
3. Pick one short movement the viewer can recognize. Repeat it with **one change** such as speed, facing or arm accent. Give each phrase a time range. Reserve room to get into place and recover. For an authorized audio cue, time the actual accents. For precise choreography, use a permitted performance reference.
4. Read the entire plan on one clock. Request a continuous generation when the model supports it. Check the full take at speed, then compare each return to the same floor mark. Inspect both sides of turns for changed clothes, duplicated feet, reversed direction, teleporting furniture and shifts in cadence.

Try [Turn](../assets/turn.json), an original teacher's demonstration. The student first sees the steps facing the teacher, then follows from behind. The instructor repeats a four-second phrase and a three-second variation. The camera never needs to move.

```sh
UGC="$HOME/.agents/skills/goosnav-ai-ugc"
python3 "$UGC/scripts/take.py" "$UGC/assets/turn.json" --out turn
python3 "$UGC/scripts/muse.py" turn/prompt.txt --duration 26 --ratio 9:16 --out turn/draft.mp4 --max-usd 2.08
```

These commands compile and estimate offline. At [Meta's direct rate](https://dev.meta.ai/docs/pricing-rate-limits), one 26-second output is $2.08. Generating 15 seconds and then continuing for 11 costs $3.28 total including the prior 15 seconds as input. A 26-second edit of an existing 26-second performance costs $4.16. Check current rates and [constraints](production.md#meta-muse-video-2). Only use a continuation if needed. Choose a stable load-bearing pose, preserve motion already under way, then compare the join for a repeated step or sound. Disclose an assembled take when a single generation matters.

The original turn spans 13–16 seconds. For the 15 + 11 option, finish the walking half turn by 15, then spend the first second of the continuation settling over the same foot. Keep the original eight beats for a single generation. A hard cut mid-pivot risks a reversed turn.

## Repeating a precise movement

[Kevin’s comparison](https://x.com/heyitskevinai/status/2139049010539491826) shows a hand at the forehead at about 0.5 s, hands down by 2.5, a turn through profile around 4.5 and the back around 5.5. Both figures approach the lens near the end. You can check those events independently of styling. Hair swing, expression and believable grip still need direction. The public comparison does not establish how many attempts it took.

## Make the motion readable

1. Use a permitted rehearsal, an existing 3D scene or a simple recording first. Keep the viewpoint, framing, duration and floor of the intended shot. Include a proxy the size and shape of anything touched. A mimed handle in midair rarely transfers cleanly.
2. Give the movement a cause. Mark where weight leaves one foot, what carries it next, what touches, when it lets go and what settles last. Rehearse from the intended camera. Inspect at normal speed, then step through contact. Fix sliding feet, clipped hands, impossible reach and ambiguous silhouettes here.
3. Keep one clean performer and frame. Remove guides, cursors and comparison panes from your own rehearsal. A locked phone stays locked. Separate hand motion from camera motion. Use a short complete action, ideally under ten seconds when that fits.
4. Preserve the approved movement in the edit. Give appearance and place their own references. Confirm the aisle, light, eye height, horizon and scale agree. For a new room, change only the room reference and corresponding light or placement instructions. For a different action, make a new rehearsal. For a wink or spoken beat read [performance](performance.md).

## Try the included invitation

Play the original [six-second silent rehearsal](../assets/after-you.mp4). The [editable Blender scene](../assets/after-you.blend) has baked poses at 24 fps, frames 0–143. Open a copy, scrub to frame 84 to inspect the palm, then check the audience's view through the camera. The MP4 can be used without Blender.

| Time | What to check |
| --- | --- |
| 0–1.25 s | Faces the visitor, glances screen right and shifts weight. |
| 1.25–2.5 s | Steps screen left and brings the trailing foot over. The lane opens on screen right. |
| 2.5–4.25 s | Turns a little, presents the open lane palm up, looks back and holds. Both feet stay put. |
| 4.25–6 s | A small nod, then the arm drops and the body settles. |

For a new rehearsal without a rig, an original prompt could read as follows. Only spend on this step if the local options fall short.

> Six seconds, portrait 9:16. Silent, fixed full-body phone view of a matte gray adult mannequin against a slightly lighter wall. Visible floor and soft contact shadows. One waist-high box at screen left. The figure faces us with empty hands. At 1 s it looks down and bends toward the box. At 2 s its near palm plants on the lid and takes a little weight. At 3.5 s the figure looks back at us, hand still planted. At 4.5 s it pushes off, releases and stands upright. Leave both feet and the lid in frame throughout. Hold until the cut. No lettering.

## Transfer and check

[Meta's direct guide](https://dev.meta.ai/docs/skills/muse-video-2-guide.md) covers motion references and 3D blocking. For the invitation, use the [transfer prompt](../assets/after-you.txt). The rehearsal controls movement and camera as `@Video1`. The adult host and outfit are `@Image1`. The empty room is `@Image2`. Let the rehearsal supply the detailed timing once. Explicitly assign the look to the images so the gray surface and studio stay behind.

The following is a local estimate. Set `UGC` to this skill and supply the two approved image files. The sample file ID stands in for the rehearsal. For an authorized live edit first use the provider's Files workflow for the MP4 or use a matching completed project video ID. This client cannot upload a local MP4. An earlier job ID points to that job's render, even if a local copy was later trimmed. Use `--video` for transfer. `--previous` generates what happens next.

```sh
python3 "$UGC/scripts/muse.py" "$UGC/assets/after-you.txt" \
  --video file-afteryou --image creator.jpg --image room.jpg \
  --input-seconds 6 --duration 6 --ratio 9:16 --out invitation.mp4 --max-usd 0.96
python3 "$UGC/scripts/review.py" "$UGC/assets/after-you.mp4" \
  --sheet rehearsal.jpg --grid --at 0 1.25 2.5 3.5 4.5 5.75
```

At [Meta's 1 January 2027 rate](https://dev.meta.ai/docs/pricing-rate-limits), six seconds from stills cost $0.48. Reusing a six-second video costs $0.48 input plus $0.48 output per edit. Two rooms using the included motion cost $1.92 total before retries. A newly generated six-second Muse rehearsal adds $0.48 once. Reuse buys control. It saves money only if it avoids enough failed takes. Recheck [input specs and authorization](production.md#meta-muse-video-2) before submission.

With a result in hand, repeat the review command for the new file and a fresh sheet. Compare the feet, opening, hand, gaze and nod at the same times. Check the cuffs, cast shadow and face through the turn. If a key hand disappears in both clips, fix the rehearsal. If only the host's hand disappears, check sleeve length, contrast and placement before changing the motion. For silence [remove the output audio](finishing.md#picture-finish-and-captions) and verify.
