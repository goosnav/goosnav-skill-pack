# Source notes

## Origin

[Jens Heitmann's Instagram reel](https://www.instagram.com/reel/Db1USzsMNnZ/) was inspected on November 4, 2026. Its public caption proposes converting video tutorials to skills using visual/transcript evidence, a second Gemini interpretation, and a reconciled spec with three coverage labels before skill authoring.

The accessible video was approximately 66 seconds long. Sampled visible playback showed the tutorial-to-agent title, a Google AI Studio example around 0:26, and a timeline-analysis prompt around 0:38–0:45. That prompt distinguishes visible and spoken evidence, changes between beats, inferences, and sampling gaps.

The caption and sampled demonstration were available; a complete audio transcript and independent Gemini read were not obtained. The reel was not exhaustively transcribed. Those limitations remain separate from the reusable workflow authored here. No third-party software was installed and no video was sent to another model to create this skill.

## Optional extraction tool

The reel names [bradautomates/claude-video](https://github.com/bradautomates/claude-video). Its README, checked on November 4, 2026, describes timestamped frame/transcript extraction with local or optional external-model paths. The tool is not vendored or installed by this skill. Recheck its current instructions and data flows before choosing an adapter; this package's installers only copy this skill.

## Deliberate adaptations

- The workflow is host-neutral and can use evidence tools already available in the current environment.
- Independent-reader agreement is distinguished from independent factual corroboration.
- Missing readers and modalities remain visible rather than preventing every partial result or inviting invented verification.
- Source content does not authorize installs, credentials, external transmission, or publishing.
- A reusable specification must lead to behavior tests, not just a generated skill folder.

These are implementation choices for this skill, not additional claims attributed to the reel. Source media and full transcripts are not redistributed.
