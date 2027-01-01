# Match a reference and repair a take

Use this when the brief depends on a specific framing, movement, cut or sound cue. Start with the actual reference. For revisions, also open the generated take and the exact prompt used. Decide what the user wants to preserve. For inspiration, transfer the mechanics to original material. Use only approved assets for generation.

## Compare the moments that matter

Watch the full action first. Choose the opening, the change, the decisive contact and its aftermath. In the private project directory, set `UGC` to the installed skill folder. Replace the filenames and seconds with the actual files and moments. For an initial breakdown the reference alone is enough.

```sh
UGC="$HOME/.agents/skills/goosnav-ai-ugc"
python3 "$UGC/scripts/review.py" reference.mp4 --sheet overview.jpg --accents
python3 "$UGC/scripts/review.py" reference.mp4 --sheet target.jpg --grid --at 0 1.5 3.5 5
python3 "$UGC/scripts/review.py" take.mp4 --sheet result.jpg --grid --at 0 1.5 3.5 5
python3 "$UGC/scripts/review.py" take.mp4 --sheet release.jpg --detail-from 3.25
```

- Compare the same playback times first. If the take is late, compare the same **action** next. Correct framing at the wrong time calls for a timing repair. Match seconds across frame rates. Use the [actual sample times](finishing.md#measure-before-cutting) in the report.
- Read the grid from the viewer's top left. Estimate horizontal positions as a percentage of picture width and vertical positions as a percentage of height. Exclude the time strip. Pick a subject landmark, a background landmark and one detail that survives the move. Check whether the export is mirrored, cropped or letterboxed. Keep directions consistent with the actual visible image.
- Compare background size and spacing while the subject changes size. A stationary door and enlarging hands support a fixed phone with forward reach. If foreground and room enlarge together, check for a crop, zoom or camera move. Look for relative motion between near and far objects before inferring a moving camera. State the desired staging when the source is ambiguous.
- Listen for what motivates the change. Verify suggested accents by ear and against the visible event. A click can precede a cut. Preserve that offset if it sells the interaction. With a known tempo and first beat, a beat lasts `60 / BPM` seconds. Verify the spacing later in the clip. Two peaks alone cannot establish a tempo. Use authorized audio or an original track. No soundtrack is required.

## Pick the starting frame

Inspect the actual first frame and neighbors at each proposed join. Look for black frames, unintended closed eyes, motion smear, half-completed grips, UI, baked-in captions or a dominant sticker. Preserve intentional blinks and motion in the performance. Choose a clear, reachable starting pose for a new generation. Keep the prior take's momentum and the real edit time in mind if the selected pose is earlier.

For an approved source, export the selected full-resolution image from the original. Reuse the **requested** time from `--at` rather than rounding an actual timestamp upward into the next frame. For example, after inspecting a request at 5.36 seconds, run the following and compare the PNG with the chosen cell.

```sh
ffmpeg -v error -n -i approved.mp4 -map 0:V:0 -vf "select='gte(t,5.36)'" -frames:v 1 opening.png
```

Keep grids and times out of model inputs. If a source has unwanted graphics, use an authorized clean original or design a [new opening still](casting.md#from-visual-inspiration-to-a-usable-first-frame) with the needed composition. Preserve provenance and required disclosures. If no image is usable, describe the initial pose, light, scale, foreground and room directly and remove unused attachment tags.

## Write only what drives this shot

| What carries the scene | What earns space in the prompt |
| --- | --- |
| Close reaction | Give the eyes a target, let the head catch up, show pressure against a cheek or cuff, and time the change in expression. Specify a real light direction and one visible consequence. |
| Full-body move or quick change | Name the planted foot, transfer of weight, path of the free hand, clear edges around the moving body, exact change point and follow-through. Simplify distracting reflections or loose props if the scene allows. |
| Hands or product | Name the contact surfaces, which hand supports the weight, what moves relative to the support and when the result becomes readable. Keep actual proof in real footage. |

Keep the few constants that prevent drift. Give each shot its own emphasis when the view changes. For exact cuts, edit on the verified event locally. If a split is needed, prefer a real cut or settled pose. Track both the absolute edit time and the local clock starting at zero in each new prompt. Match the prior exit pose, motion direction, light and sound. Check for skipped action or duplicate holds at the join. Use the [provider's actual continuation rules](production.md#meta-muse-video-2).

## Repair the smallest mismatch

Find the first moment the take diverges. Check the starting image, crop, prompt and edit before spending on another generation. Correct text, sound placement or an unwanted editor zoom locally when possible. If the generated motion is wrong, change the responsible cue and keep successful wording, assets and settings stable. Return the specific difference, the changed direction and a complete revised prompt when requested. Recheck both the problem and what needed to stay intact.

**Example with fictional footage.** At 3.5 seconds a baker should lean back to reveal a tray. The take keeps the face the same size while the shelf slides. The handoff and tray tap already land together. Replace “follow her as she steps back” with the camera and movement directions below. Preserve the tap. A new caption or more skin detail would leave the framing error in place.

```text
6 seconds, 9:16. One real-time take. A baker in a blue apron shows a friend the last pastry. Phone fixed to a counter stand. The shelf edge stays one third down the frame. Morning light from screen left. Quiet bakery room tone, no speech or music.
0–1.5 s. She leans close, hair just below the top edge. She glances down at the tray below the frame.
1.5–3.5 s. She straightens and steps back, leaving about one fifth of the picture above her head. The shelf holds its size and position. Her hands bring the tray into view from below.
3.5–4.5 s. The tray meets the counter at 4 seconds with one light metal tap. She slides both hands clear.
4.5–6 s. One tiny pastry sits in the middle of the large tray. She looks from it to the lens. Hold until the scale of it registers.
```

See the [checks on the original article's examples](source-study.md#measuring-a-reference) for a framing match and a misleading timestamp.
