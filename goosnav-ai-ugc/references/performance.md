# Direct a change of mind

Start with the simplest cue that will read at the final size. An actor can argue with someone while trying to hold back a laugh. The point is the effort to keep arguing. “Very funny, very realistic” gives the performer nothing to do.

## When the body takes longer to catch up

In the [first selfie](source-study.md) the pause gives us time to reassess the speaker. In [Simone’s second example](https://x.com/simonecanciello/status/2138700091317993909) it also gives the performer a physical task. The [direction sheet](https://pbs.twimg.com/media/Ha4wRvEXwAE-TbA.jpg?name=orig) leaves the words open. It plans a dab and recovery from 6–7.5 seconds and a change in delivery around 9.65. In the posted take the eyes are already wet, a breath interrupts the first thought and the hand reaches the eye. The sound drops around 6.23–7.46 and again around 9.17–9.78. The speaker becomes quite matter-of-fact while the cheeks, breath and nasal sound still carry the earlier feeling.

**Direct what changes fast and what takes longer.** A speaker can choose the next sentence immediately. A held breath, damp cheek or tight jaw takes time to clear. Write the new intention into the words and one lingering sign into the picture or voice. Keep the person, room, microphone and underlying voice continuous. A completely recovered face on the first dry word looks like a different take.

1. Start partway through a feeling. What is the person trying to get done despite it? Pick one involuntary sign that interferes briefly.
2. Give the person something specific to notice. Leave the mouth free to breathe or swallow. Keep the hand clear of the next important mouth shape. Don't write speech over a closed mouth.
3. Put the new thought in plain language. Let a small sign from the previous thought survive it. End on the listener's likely response. If every channel announces the turn together, try removing the music cue, exaggerated look or explanatory line.
4. Listen with the screen hidden. Does the sentence turn while the voice remains the same? Watch muted. Can you see what triggered it? Then check both together, including the frames after the hand passes. Repair resets, repeated artificial sniff sounds, frozen eyes or a tear that changes sides. Leave quiet room sound alone.

### Try an original scene

In [Doorframe](../assets/doorframe.json), Mara is sending her sibling a last look around an empty house. She struggles through “Dad put the date next to every line.” During 8.40–9.85 s she dabs one eye and notices a particular pencil mark. Still a little congested, she says “That top one doesn't count.” A beat for an objection. “You had your skates on.” If she starts smiling before the discovery, the earlier feeling reads as an act.

```sh
UGC="$HOME/.agents/skills/goosnav-ai-ugc"
python3 "$UGC/scripts/take.py" "$UGC/assets/doorframe.json" --out doorframe
```

Compare the compiled prompt, dialogue and four draft captions. The gap belongs to the action. A separate read of the bare script can lose that space. Time the actual voice before driving a face or captioning a final. For a different register, let a nervous cook hear the timer stop, give calm instructions and still grip the cloth too hard. For relief, let the shoulders drop before the voice steadies. Use honest fiction. A distressed fictional customer cannot substantiate a testimonial.

## When a specific facial cue must repeat

[Brucky’s split screen](https://x.com/danikkk_wqs/status/2139017730942529606) pairs a gray face rig and a portrait. Look at the tongue and jaw early on, the pursed lips and cheeks around 5.5 s, the grin around 7.5 and the wink with tilt around 8.5–9.5. The eyes and brows later change before the grin. It is useful for choosing what to animate. The comparison cannot verify the named model, a real-time connection or exact correspondence.

For a simple look, give a timed cue. For repeated close-ups where timing or side keeps failing, use an approved filmed performance or a rig. In Blender, animate only the controls you need. Separate gaze, lids, brow, cheeks, lip corners, jaw and tongue. Define left and right on the character and check the final mirrored view. Keep a neutral frame for comparison.

| Example at 24 fps | A silent conspiratorial wink to a friend |
| --- | --- |
| 0–17 | Look at the friend with level brows. Jaw relaxed. |
| 18–28 | The performer's left cheek rises a little. The left lid follows. Right eye stays on the friend. |
| 29–32 | Left eye closes briefly. No identical blink on the right. |
| 33–53 | The eye reopens. Only now does one lip corner lift. |
| 54–95 | Hold the connection and let the grin ease. |

Render a clean four-second reference, including the whole chin, without interface controls or the split screen. Match angle and scale to the approved portrait. A transfer direction for an expression-capable tool could read as follows.

> Four seconds, one silent close-up. Use the face, hair and lighting of the supplied portrait. Follow only the reference performance's gaze, cheek lift, single left wink and delayed half smile. Preserve the other eye's focus and the relaxed closed mouth. The phone stays still. No speech, text or sound.

For speech, give the approved read control of the mouth. Drop competing jaw or tongue cues, or perform the rig to that read. Test the hardest few seconds first. Compare onset, peak, release, which eye moved and what stayed still. Reject double blinks, extra teeth, identity drift and unrequested mouthing. Keep an approved animation directly when that suits the brief. Switch to a real take or a simpler cue if transfer fails.

[Alibaba’s HappyWan guide](https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-prompt-guide) describes expression transfer and stylized references. Check the [direct API](https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-api-reference), cost, consent and availability before considering it. No dedicated client is bundled. Generic [body transfer](motion.md) offers no guarantee of a precise facial gesture.

Source observations above are from 1 January 2027. The selfie review included speech and picture. The facial comparison was visual only. Public posts cannot establish actual costs or take counts.
