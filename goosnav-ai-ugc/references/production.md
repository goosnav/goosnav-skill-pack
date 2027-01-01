# From script to playable video

Use the user's chosen generator or editor when available. For real product behavior, keep supplied footage or capture the actual workflow. A hybrid edit often works well. Generate the fictional host, retain the recording of the thing they are discussing, and join them over one voice track. A script request needs no provider.

## Choose the recording method

For a fixed recording or offline photo test, follow [presenter and product](presenter.md). To repeat a precise performance, check the [rehearsal](motion.md) before submitting a video edit.

| Available input or capability | How to use it |
| --- | --- |
| Text to video with speech | Write a self-contained scene. Quote the words once per speaker and identify the language, delivery, mic placement and sound sources. Reserve quiet windows. Verify what was spoken. |
| Character, product or location images | Map each image to a role. Use an approved, coherent identity across angles. Specify scale, contact, markings and what must survive a turn. If the tool animates the first frame literally, start from an in-scene frame, never a grid of character views. |
| Supplied voice or a precise read | Time the actual approved read first. Where supported, use the recording to drive the performance. Otherwise choose voiceover with cutaways when appropriate. A newly dubbed mouth on screen still needs sync. |
| Silent, hands-only or screen footage | Let touch, timing or readable UI carry the story. Distinguish no dialogue from no audio. Mute or remove the audio track on export when silence is required. |
| Existing clips, no generator | Inspect and edit them directly if they cover the request. Preserve originals. For missing shots deliver a short capture list or exact generation prompts and identify the gap. |

**If no tool is named**, check for an available video generator, authorized local workflow or configured provider. Compare [direct providers and incremental cost](models.md). The optional clients below support Google and Meta video and ElevenLabs speech. Do not infer a credential, permission to send a private reference, spend, reroll paid takes or post publicly. Honor existing authorization within its scope. If blocked, say which step needs what and finish the independent work. Animation of a still, a prompt file and a successful preflight are different deliverables from a generated performance.

## One plan, three outputs

For a single draft, plain language is fine. For revisions, multiple speakers or timed handoffs, use [take.py](../scripts/take.py) with an original plan based on the structure of [over.json](../assets/over.json). The helpers use Python 3.10+ with the standard library. Run in the project, keeping output outside the skill. In this offline example `UGC` points at the installed skill. Adjust it for a checkout or another installation.

```sh
UGC="$HOME/.agents/skills/goosnav-ai-ugc"
python3 "$UGC/scripts/take.py" "$UGC/assets/over.json" --out over-take
python3 "$UGC/scripts/omni.py" over-take/prompt.txt --duration 13 --ratio 9:16 --out over-take/google.mp4
python3 "$UGC/scripts/muse.py" over-take/prompt.txt --duration 13 --ratio 9:16 --out over-take/meta.mp4
python3 "$UGC/scripts/eleven.py" "$UGC/assets/over.json" --voice 'Sam=voiceID' --max-usd 0.02 --out over-take/voice.mp3
```

- Use numeric `duration` in seconds, a `ratio` string such as `"4:3"`, `setup` for constants and reference roles, and an ordered `beats` array. Each beat has an increasing numeric `end` in seconds and a single-line `cue` with direction. The clock starts at zero. Use up to three decimal places. The last end equals duration.
- Add `speaker` and `line` together for speech. Omit both for a pause or action without speech. Keep stage directions out of lines. Use separate beats for turns. Use a manual prompt or multiple tracks for overlapping voices.
- Read `script.txt` for clean dialogue, `prompt.txt` for generation including roles and timing, and `draft.srt` for provisional speech captions. With no spoken lines the compiler adds `actions.txt` for the performer and leaves the two speech files empty. The helper flags possible rushing above 3.5 whitespace-separated words per second. Its estimate cannot assess pronunciation, language or acting. Rehearse, edit the source plan and compile to a fresh directory.
- Confirm that the provider settings match the actual prompt. The last three commands check alternative requests locally. They do not evaluate the prose, use credentials, send media or render. The ElevenLabs example uses a dummy voice ID for this check only.

## Silent performance and post copy

Compile [Pockets](../assets/pockets.json) offline. Its [direction notes](directions.md#direct-a-wordless-take) describe the starting image. The still and a generated video are not bundled. Use the actual approved image in place of `opening.jpg` for the optional price check. If creating from text alone, replace the opening image tag and direction with a concrete initial pose, scene and framing, then omit `--image`.

```sh
python3 "$UGC/scripts/take.py" "$UGC/assets/pockets.json" --out pockets
python3 "$UGC/scripts/muse.py" pockets/prompt.txt --image opening.jpg --duration 10 --ratio 9:16 --max-usd 0.80 --out pockets/take.mp4
```

- **No words.** Omit all speaker and line fields. Specify any wanted location sound in the setup and cues. Use the timed `actions.txt` as the visual script.
- **No audio.** Add `"silent": true`. This directs the generator to omit all sounds and rejects spoken lines. Remove contradictory sound cues yourself. A prompt cannot guarantee a trackless file. For total silence use `--mute` on export. Skip voice and ambience passes.
- **One persistent message.** Add an optional `overlay` string with plain text and line breaks. It becomes one full-duration cue in `overlay.srt`, separate from speech captions. The compiler keeps those words out of the generation prompt. Check the final duration and adjust the cue if the cut changes. For variants change only the local overlay and export from the same clean take. Use the editor for multiple simultaneous layers or complex styling.

The price check does not render. With a real take in hand, inspect the actual release time and replace the example start time below. Keep the source. Check that the posted copy remains clear of the action and the final report says `has_audio: false` for silent delivery.

```sh
python3 "$UGC/scripts/review.py" pockets/take.mp4 --sheet pockets/release.jpg --detail-from 5.75
python3 "$UGC/scripts/finish.py" pockets/take.mp4 --mute --captions pockets/overlay.srt --position top --out pockets/post.mp4
python3 "$UGC/scripts/review.py" pockets/post.mp4 --sheet pockets/post.jpg
```

## Direct generation

Generate only the layers you need. The three helpers above use Python's standard library to contact the provider directly. No account is needed to check a plan offline. Give each job a fresh output path. All prices in the clients are examples dated 31 December 2026. Check [current prices and account terms](models.md#estimate-what-the-finished-edit-costs) first.

- Each client accepts `--max-usd` for a **single local estimate**. Use the remaining allowance for this step. This check cannot enforce billing limits or track cumulative spending. Include plan costs, retries and usage elsewhere in your project total. If the quoted rate differs from a client, recalculate with current rates and reconcile the difference before live use.
- Only for an authorized generation, confirm the actual final inputs, use the appropriate environment variable and add **`--submit` to the selected command once**. An interrupted job can still cost money. Check project history and billing before another attempt. Never put API keys in prompts, command arguments, logs or project files. Check provider storage, consent and reference permissions before uploading.
- For either video helper, put `@Image1`, `@Image2` and so on in the prompt, matching repeated `--image path/to/file.png` flags. Use JPEG, PNG or WebP in provider limits. Inspect the content and private metadata before sending. The helper checks attachment tags and headers, never rights or what is in the picture.
- These clients are optional. If another direct service is already available and meets the brief, use it. Verify the actual file with [the review steps below](#edit-and-verify).

### Google Omni

[omni.py](../scripts/omni.py) uses Google's [Interactions API](https://aistudio.google.com/docs/omni) directly with `GEMINI_API_KEY` and `gemini-omni-1.2-flash`. It sends one synchronous request with text and up to six ordered images. It converts each numbered image tag to a plain reference in the prompt. Use `9:16` or `16:9`, 3–15 whole seconds and `--resolution 360p`, `720p` (default) or `1080p` (upscaled). Keep speech directions in the scene. This path does not accept a separate voice file. For a locked read, cut to off-camera material or check a dedicated lip-sync pass.

The estimate covers video output. When using `--max-usd`, include a positive `--extras-usd` allowance for input and thinking. For example, `--max-usd 1.00 --extras-usd 0.05` checks one 13-second 720p job at about $0.904 output plus $0.05 reserved. Choose the actual reserve from comparable usage. No automatic rerolls.

### ElevenLabs voice

[eleven.py](../scripts/eleven.py) uses `ELEVENLABS_API_KEY` with [Text to Dialogue](https://elevenlabs.io/docs/api-reference/text-to-dialogue/convert). It selects [eleven_v4](https://elevenlabs.io/docs/changelog/2026/9/28) explicitly. Replace the example ID with an authorized voice ID from the account. Supply one `--voice 'Speaker=ID'` for each exact speaker name. A request covers up to ten distinct voices and 2,000 characters. Only the lines and voice IDs are sent with the model setting. Direction, silence and timing stay local.

Listen to the resulting MP3. A dialogue pass gives the performer room to interpret the copy. It does **not** impose silent beats or exact duration. Cut at phrase boundaries, leave reaction space, align to the action, and retime captions to the performance. For the example, keep the fridge closing between the question and the errand. Match room sound across the join. For exact control use separate line groups. Never lay a second voice over the first. For existing footage without a visible speaking mouth, use the approved read as voiceover, retaining the real contact sounds in a separate mix.

If the whole cut is silent picture under narration, align the voice in the editor first. For an already aligned voice starting at zero, confirm the end of the final word fits inside the video. This shortcut **replaces all original audio** and pads the tail with silence. Replace the five seconds below with the exact video duration from FFprobe. This keeps AAC padding or an early audio cutoff from changing the join. Review the tail before adding ambience.

```sh
ffprobe -v error -select_streams v:0 -show_entries stream=duration silent.mp4
ffmpeg -n -i silent.mp4 -i aligned.wav -map 0:v:0 -map 1:a:0 -c:v copy -af "apad,atrim=duration=5" -c:a aac -movflags +faststart voiced.mp4
```

### Meta Muse Video 2

[Meta's API reference](https://dev.meta.ai/docs/muse-video) is the source for the [client](../scripts/muse.py). Check the selected project's current access, price, retention and limits before live use. Meta receives the prompt and supplied references and retains job data. The client uses the local `MODEL_API_KEY` environment variable for live actions. Keep it out of chat, prompts, logs and files in the skill.

- For an approved opening still, follow [Meta's keyframe guidance](https://dev.meta.ai/docs/skills/muse-video-2-guide.md). Assign `@Image1` to the first frame explicitly. Compare the opening crop, pose, contact and room with the original. Attachment alone gives no pixel-exact guarantee. The API describes 24 fps video with AAC audio. Direct a quiet take in the prompt and [remove the audio track](finishing.md#picture-finish-and-captions) for silent output.
- This route takes one 4–30 second whole-number duration, at 720p. Choose `9:16`, `16:9`, `4:3`, `3:4`, `1:1` or `21:9`. For a three-second opening, add a one-second silent hold to the end of the source plan, set its duration to four seconds, recompile and trim the hold locally. Changing only the command flag would contradict the timed prompt. For a longer piece, plan the joins before spending. Check actual output properties.
- Use up to 20 inline images. For video edits, attach project IDs with `--video video_abc123` or `--video file-abc123` in `@Video1` order. For voice guidance use `--voice file-abc123` in `@Audio1` order. Replace example IDs. Up to five of each. This client does not upload local video or audio. Use existing project assets or the provider's authorized Files workflow first.
- Verify each video input, including a continuation source. Use MP4 or MOV, exactly 24 fps, no rotation metadata, one of the provider's exact 720p sizes (720 × 1280 portrait) and at least 4 s per clip, 30 s total maximum. Pass `--input-seconds` with the combined duration rounded up. Without a duration, the estimate reserves the full 30 s of input when any video is attached. Both input and output video are billable.
- For an authorized render, run the checked command with **`--submit`** added once. This sends one billable request. Save the printed job ID in private project notes. Polling stops after about ten minutes. A local interruption can leave the remote job running. After a failed or ambiguous submission, check existing jobs before considering another.
- To retrieve an existing job, use `python3 "$UGC/scripts/muse.py" --resume video_abc123 --out take-recovered.mp4` with the actual ID and a new path. This performs live reads only. The client refuses existing paths. Inspect the download even when it has a valid container signature.
- To continue a completed shot, use `--previous video_abc123` on a **new** request with the same ratio. Refer to the previous video in plain language. Describe only the new action. Check the final pose, eyeline, hand, prop orientation, light and sound from the last approved take first. Each continuation returns only the new footage. For an independent angle, reuse the original references instead. Treat each submission as a separate cost.

## Edit and verify

Keep a short list of sources, in and out times and intended joins. For each shot, compare the last usable frame and sound with the next shot's first. Match action, gaze and room sound, or make the discontinuity intentional. Protect the moment that proves the point. A cut across an apparent success can undermine it.

For example, join two synchronized clips with matching frame size, rate, pixel aspect and audio layout. Use the actual filenames, a fresh output and an available local FFmpeg installation. Check both video track lengths. In this example they are 9 and 6 seconds. **Replace both `atrim` durations with the measured values** to keep decoded AAC padding from shifting the join. For video-only inputs, omit audio filters and mapping and use `[v0][v1]concat=n=2:v=1:a=0[v]`. Conform mismatches before joining.

```sh
ffprobe -v error -select_streams v:0 -show_entries stream=duration first.mp4
ffprobe -v error -select_streams v:0 -show_entries stream=duration second.mp4
ffmpeg -n -i first.mp4 -i second.mp4 -filter_complex "[0:v]setpts=PTS-STARTPTS[v0];[0:a]atrim=duration=9,asetpts=PTS-STARTPTS[a0];[1:v]setpts=PTS-STARTPTS[v1];[1:a]atrim=duration=6,asetpts=PTS-STARTPTS[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -movflags +faststart cut.mp4
ffprobe -v error -show_entries format=duration:stream=duration,codec_type,codec_name,width,height,avg_frame_rate cut.mp4
ffmpeg -v error -xerror -i cut.mp4 -f null -
```

1. **Watch and listen at normal speed.** Does the key action cause the result? Compare every approved word, pronunciation, turn and pause with the sound. Listen through the end. Check for switched voices, invented speech or music, a clipped last syllable and vanished room sound.
2. **Inspect the hard frames.** Scrub around hands entering or leaving, the closest view, contact, the reveal, joins and the last frame. Compare the actor, object, environment and UI with their references. If a hand mutates, simplify the grip or use a real insert. If a line overruns, reclaim time from the setup before touching the payoff. Preserve approved material and stay within the take budget.
3. **Finish and check the delivery version.** Follow [sound and picture finishing](finishing.md), including a processed copy of generated footage unless raw delivery is requested. Time captions against the actual take. Break phrases at natural boundaries and leave purposeful speech gaps clear. Add meaningful sound cues for accessibility. Keep captions, labels and disclosures readable away from controls, faces and evidence. Watch muted at the target display size. Reopen the exported file and confirm duration, orientation, sound, subtitle delivery and the final frame.
4. **Deliver the usable artifact.** Lead with the file or requested copy. Include editable sources, settings or unresolved limitations when useful. Separate the approved clean master from a captioned version when both were requested. Report what was checked and anything unverified. Publishing is a separate action.
