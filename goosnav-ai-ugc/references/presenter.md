# A presenter, a voice and something to show

## What the viewer should get

Use [Sophie's demonstration](https://x.com/sophienavarrett/status/2138726635830473118/video/1) as a quality target for spoken product work. After one viewing on a phone, can someone describe what the person showed, pick out the same object and tell what the reaction was about? Watch again muted. The object should still be recognizable at the closest point and after the hand moves away.

| Approximate time in the published ten seconds | What helps | Apply elsewhere |
| --- | --- | --- |
| 0–2.4 s | The speaker moves through an ordinary room toward window light. The bottle comes up beside the face. | Put the object within reach. Give the movement a destination where it will be easier to see. |
| 2.4–3.34 s | The pink bottle takes more of the frame. Speech leaves a little space. | Clear fingers from the detail, slow the approach and allow time to inspect it. Check at phone size. |
| Around 5 s | A cut changes to a higher angle. The free hand can point at the cheek. | Use a cut to free a hand or reveal a previously hidden surface. Carry voice and room through it. |
| 6.5–10 s | The face turns toward the light, there's another quiet beat, then the item and reaction return together. | Give the viewer a second look at the relevant detail. Let the reaction follow the evidence. |

The title cards and generation thumbnails explain a demo of a workflow. Leave them out of an ordinary post. A lit cheek and a recommendation cannot establish a product effect. Preserve actual labels, hands-on tests, conditions and disclosures. The X rendition reviewed with speech on 1 January 2027 was 1080 × 1920 at 48 fps. Those are delivery properties. [The creator’s site](https://sophienavarrett.blog/) describes online tools for the showcase examples. Treat local parity and claims about free production as unverified.

## Choose the footage around the evidence

- **Approved voice file.** Use that recording as the clock. Mark phrase starts, breaths and the exact pause where the object should do the talking. Drive a suitable face with the file or cut to real footage under the original read. A model's voice reference can generate a different performance. Keep the original audio for a locked read.
- **Flexible read, hands sharing the shot.** Try one coherent native performance when a natural hold matters more than exact words. Compare first contact, closest approach, release and the return against approved views. Reject changing logos, caps, fingers or scale. If contact fails twice in the same place, use a real insert or change the framing before spending again.
- **Only a portrait.** Begin with a clear authorized face, visible jaw, room to turn and a plausible eyeline. Use the presenter for context or reaction. A talking portrait has no information about the reverse of an object. Record or request the missing view if it matters to the claim.

### An original eight-second example

Suppose the actual book has a die-cut moon that becomes an owl's eye when the page turns. Use the real book for the reveal.

| Edit | Picture | Sound |
| --- | --- | --- |
| 0–2.4 s | Fictional bookseller looks down toward the book just below the phone, then back at the viewer. | “Wait. Flip the page over.” One close, quiet voice. |
| 2.4–5.9 s | Cut to the real open book. A fingertip traces the hole and turns the page. Hold on the owl until the finger clears. | Keep the same room. One real paper sound. Give the viewer the discovery. |
| 5.9–8 s | Back to the seller. Eyes still down for a beat, then a small smile at the lens. | A soft exhale. No explanation. |

Generate only the missing picture. For a locked voice and just one portrait, another clean edit starts with the seller, cuts on “flip” and ends on the owl. It needs no second portrait take. If the book is imaginary, describe the scene as a concept. Don't advertise the feature without the prop.

## Test a local photo and voice

Start with a private, short, representative read. Include a closed-lip consonant, a pause and a change of expression. Use an existing approved setup. Check the model, dependencies, detector, voice and input rights for the intended use. Local inference can avoid provider fees while still using memory, power and time.

**If Goosnav AI UGC Studio is already set up on Linux**, open **Produce → Video → Video checks without API credits**. Select **Local motion**, change **Use your own line** if needed, then select **Local presenter test**. Its built-in fictional face and Kokoro speech are a small 128 × 128 diagnostic. Ditto moves the head and expressions. Wav2Lip tests the lower face. Those stock workflows are for noncommercial research only. See [InsightFace model terms](https://github.com/deepinsight/insightface#license) and [Wav2Lip terms](https://github.com/Rudrabha/Wav2Lip). Keep the test out of ads. Check each provider in a mixed setup before assuming it runs offline.

In a private CPU check on 1 January 2027 with the same fictional 512 px portrait and 1.4-second Kokoro read, Wav2Lip took about four seconds. Ditto's 35 frames took over six minutes on the shared machine. Both decoded with speech. The mouth-only version kept the eyes still. The fuller animation added head motion but left the lips parted after the line. Use the quick route for timing. Neither test establishes the quality of a full product scene.

**For a supplied portrait and WAV** in that same prepared research setup, use a new private working directory with `portrait.png` and `voice.wav`. Set `STUDIO` to the trusted Studio checkout. This optional path uses the installed CPU environment and emits silent frames first. It needs FFmpeg and FFprobe. The skill itself needs no Studio install.

```sh
set -eu
: "${STUDIO:?Set STUDIO to the existing AI UGC Studio checkout}"
RUNTIME="$HOME/.local/share/ai-ugc-studio"
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
test ! -e silent.mp4 && test ! -e silent.mp4.tmp.mp4 && test ! -e silent.frames || exit 1
"$RUNTIME/motion/bin/python" -I -B "$STUDIO/studio/local_motion.py" \
  "$PWD/portrait.png" "$PWD/voice.wav" "$PWD/silent.mp4"
D=$(ffprobe -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 silent.mp4)
ffmpeg -v error -n -i silent.mp4 -i voice.wav -map 0:v:0 -map 1:a:0 \
  -c:v copy -af "apad,atrim=duration=$D" -c:a aac -movflags +faststart local-review.mp4
```

For another local setup, inspect the official ComfyUI templates for [InfiniteTalk](https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_1_infinitetalk.json) or [Wan speech to video](https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_14B_s2v.json). Trace the image and audio inputs through to the saved video. Check the actual checkpoint licenses, memory, frame budget and whether any node sends data off-device. A template alone doesn't establish a working installation or commercial clearance.

**Accept or change course.** Decode the export. Compare picture and original waveform length. Check lip closures on M, B and P and lower lip contact on F and V. Inspect a pause for invented speech, a frozen gaze or drifting hair. Check sync again at the end. Listen on a phone with the background off, then with [barely audible ambience](finishing.md). If the words lack conviction, direct a better read. If the mouth alone fails, keep the read and move the cut to the relevant object. If the proof fails, replace the evidence shot.
