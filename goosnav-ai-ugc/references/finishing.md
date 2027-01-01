# Finish a natural take

Work on a copy. Keep original video, approved speech, ambience, titles and captions separate until the cut is settled. For a generation request, complete the edit and inspect the processed export before delivering it. For prompt-only work, put the right physical and audio cues into the prompt. Keep post-production directions out of spoken copy.

## A performance with a reason to be imperfect

Watch a real recording from a similar situation. Pick one or two ordinary consequences of the situation. Give the subject something to do while the thought forms. The viewer should never have to notice the technique.

| What feels synthetic | More useful direction | What to inspect |
| --- | --- | --- |
| Instant, constant eye contact | Read the question just below the lens, then look up at the word being challenged. | Eyes settle first. The head can follow. No repeated glance on every line. |
| Perfectly centered throughout | Set the phone beside the sink. Let the speaker lean out to reach the towel and come back a little off center. | Stationary grout lines if the phone is propped. A grip change moves a handheld camera once. |
| Perfectly lit, weightless skin and fabric | Use one actual window, sleeve compression under a wrist, soft contact shadows and a few loose hairs displaced by movement. | Stable features behind fingers and plausible texture at the nearest distance. No painted-on pores or theatrical grime. |
| Every word has identical polish | Give the speaker a listener, a quiet aside, a breath decision and one ordinary word they barely stress. | No automatic fillers, compulsory stammer or identical rise at every sentence end. |
| Movement as soon as the line starts | Let the listener react slightly late. Start handling the object before naming it. | Speech, hands and camera should not all move on every syllable. |

A bad hand, melting label, voice switch or inaccurate lip movement is a defect. Repair it at the shot or performance stage. A texture pass will not make the interaction correct.

## Measure before cutting

The helpers below use Python 3.10+, FFmpeg and FFprobe. Set `UGC` to this skill directory as in [production](production.md#one-plan-three-outputs). Run them in the private project.

```sh
python3 "$UGC/scripts/review.py" rough.mp4 --sheet rough.jpg
python3 "$UGC/scripts/review.py" rough.mp4 --sheet contact.jpg --detail-from 6.25
```

[review.py](../scripts/review.py) outputs JSON for the first video and audio tracks and optionally a contact sheet in reading order. Match frames to `sheet_times_s`. It reports duration, display size, average frame rate, likely cuts, likely cuts per ten seconds, audio channels, integrated loudness and true peak when measurable. The scene threshold is 0.30. A fast pan can trigger it. A matched cut can be missed. `low_audio_s` marks intervals below −35 dB for at least a quarter second. Quiet audio can contain meaningful sound. Missing audio is a different state.

For fast contact, find the event in playback and set `--detail-from` just before it. The sheet shows up to 12 consecutive frames starting at or after that second. At 24 fps this covers about half a second. Check the reachable pose, exact contact, load, release and what keeps moving. Follow the same fingers, seams or strap through any obstruction. A fixed landmark should stay put when the person changes distance. Step through the original at full resolution if the sheet is too small. Judge the rhythm at normal speed.

For [matched comparisons](matching.md), use these optional controls.

- `--at 0 1.5 3.5` replaces `--detail-from` and samples the first frame at or after each playback time. Supply 1–12 increasing times. Compare `sheet_targets_s` with `sheet_times_s`. When two targets select the same frame or fall past the last frame, move them apart or inspect consecutive frames.
- `--grid` draws 10% divisions, yellow center lines and a clock beneath each image on the sheet. It needs FFmpeg's drawtext filter and an available font. Omit it and use the JSON times if unavailable.
- `--accents` checks up to ten minutes of audio for brief peaks in 10 ms windows. The [detector](../scripts/cues.py) merges events closer than 80 ms. Read `candidate_accents_s` on the same clock as cuts. `accent_status` distinguishes a missing track, digital silence, no strong accents and possible hits. Verify by listening. Consonants can trigger it and quiet or sustained sounds can be missed.

Compare a relevant reference and the rough cut. Mark each gap as a breath, reaction, reading time, contact, intentional atmosphere or actual stall. Check the picture and ears on both sides. Shorten an unmotivated stall on matching video and audio boundaries. Keep a little air at the join. Never run blanket silence removal. In the [source study](source-study.md), the longest quiet interval carries the reveal. In a demo the same gap may contain the only evidence that a lid closed. Compare the cut to the untrimmed version before committing. Retime subtitles after the cut.

## Voice first, background just below notice

1. **Listen to the voice alone.** Use a take that pronounces the names, lands the stresses and gives the last word room. If the read sounds synthetic, rephrase or direct a new read first. Record or generate an ordinary speaking sample for continuity across shots. Keep voice, dialect, speaking distance and room consistent. If an approved take exists, cut to it. Recheck mouth closure on consonants after any replacement.
2. **Listen to the existing room.** If faint room sound already connects the phrases, keep it. If the gaps sound unnaturally empty, select one unobtrusive layer. A little distant ventilation in a kitchen, soft exterior air on a porch, or an almost inaudible original instrumental texture in a montage can work. Avoid recognizable tunes, lyrics, prominent beats, rising swells, cycling noise and events that compete with the story. Avoid layering music over room tone by habit. Explicit silence or isolated speech takes precedence.
3. **Keep control of the mix.** Make new sounds separately. For original background music use Sound by default when available, or the user's authorized music workflow. Retain authorized existing audio when it fits. Keep illustrative accents separate from continuous background. Place the one actual zipper sound at contact. Never let the background rise automatically when speech stops.
4. **Check both versions.** At the same listening volume, alternate a full phrase, the quietest phrase, a deliberate pause, every join and the tail. Listen in mono, ideally also through a phone and headphones. If you start following the bed, hear a loop, lose a consonant or notice a change when the person pauses, turn it down or omit it. Prefer the version in which the viewer attends to the speaker. A meter cannot make that decision.

An original ambience brief for a spoken close-up might be “Empty small kitchen heard from a phone by the sink. A distant, steady wash of air through the house, no obvious pitch or rhythm. No taps, voices, footsteps or music. Even level throughout.” Generate long enough to span the final cut. For restrained music, specify an original sparse instrumental with no lead, hook, vocals or percussion accents, then mix it separately. A phone diary usually needs just the room.

```sh
python3 "$UGC/scripts/mix.py" cut.mp4 room.wav --speech 2.5 5.8 --out mix.mp4
```

[mix.py](../scripts/mix.py) needs a spoken MP4 with mono or stereo sound and a local background file at least as long as the cut. Replace the example seconds with an ordinary stretch of continuous speech free of loud effects. This helper copies the picture and produces a new AAC mix. It starts the bed at zero, fades its ends, limits peaks and keeps its average **at least 30 dB below** the selected speech RMS. This is a conservative starting choice. It never boosts an already quiet bed. Try `--below-db 36` or a quieter source if still conspicuous. Compare against the original rather than feeding the mix through again. Check the actual output for clipping and target delivery levels.

## Picture finish and captions

For a generated phone-style clip, make a separate processed master. Apply a small amount of changing, fine luminance grain at delivery size after grading and before typography. Keep motion, composition, color, identity, contact, audio and duration intact. Fit the treatment to the material. Avoid simulated damage, aggressive sharpening, universal shake, skin smoothing or a heavy color cast. Protect precise UI and flat line art. When the original camera texture is already appropriate, use a lighter pass or finish the contrast and captions in the editor.

```sh
python3 "$UGC/scripts/finish.py" mix.mp4 --out master.mp4
python3 "$UGC/scripts/finish.py" mix.mp4 --captions final.srt --out captioned.mp4
python3 "$UGC/scripts/review.py" captioned.mp4 --sheet final.jpg
```

Both versions start from the same mix, so grain is applied once. [finish.py](../scripts/finish.py) is for a single 8-bit SDR yuv420p MP4 picture with at most one audio track. By default it encodes H.264, passes audio through and uses mild temporal grain (default 3, lighter 2, stronger 4). FFmpeg needs libx264 for this encode and libass when burning subtitles. Handle HDR, multiple tracks, layered composites, brand-specific titles and complex color workflows in the project editor.

- Use `--mute` to remove all audio. With `--mute --grain 0` and no captions the helper copies the encoded video without a new encode. Verify the final track list. A track containing silence still counts as audio.
- Use `--captions` with one reviewed SRT, including [a persistent overlay](production.md#silent-performance-and-post-copy). Choose `--position top`, `middle` or `bottom` (default) and compare against the closest pose, widest pose, busiest frame and final frame. Add `--grain 0` for a text-only picture pass.

- Use the final audio, not draft timings. Break at natural spoken phrases. Avoid spoiling a turn. Keep words clear of the mouth, evidence, platform controls and disclosures. Inspect the longest cue at the real destination size. The preset is a starting position. If it collides, use custom positioning in the editor. Include a sidecar or clean copy when requested.
- Compare motion and texture on skin, dark walls, gradients, product lettering and a still interval at full size and phone size. Recheck after delivery compression when available. Reject crawling, edge halos, disappearing text or color shifts. Verify playback, last frame, audio sync and level through the final export. See [edit checks](production.md#edit-and-verify).
- **Use a provider's authorized clean export for visible branding.** Grain is an aesthetic treatment. It cannot guarantee removal of embedded marks. Keep source files, attribution, required labels and provenance. Re-encoding may invalidate signed metadata even if ordinary tags are copied. Where the provider requires preservation, use a compatible editing and export route and verify it before distribution. See [provider notes](models.md#clean-delivery).
