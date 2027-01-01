# From a reference to a convincing grip

A first-person viewmodel is the object and body parts rendered close to the player's camera. A small slip between a thumb and a latch can dominate the frame. Test the grip before spending time on polish. Use the same method for a close-up in a film, a tool in a workshop game or a character passing an object to someone else.

## Separate the model from the performance

**Read the brief and inspect the project.** Ask only questions whose answers would change the build. Will the player see the back of the prop? Does it need to fit an existing hand rig? Which actions can be interrupted? Which framing, timing or reference is fixed? Resolve routine details from the scene. If the user wants to direct iterations, show the earliest pose that exposes a meaningful choice.

**Build the reusable asset first.** Find proportion references for the object and separate motion references for the performance. A side view helps establish lengths. An oblique view reveals depth and clearances. Block out the silhouette at the actual field of view. Check scale against the hand. Separate moving pieces, set their pivots and travel, and mark grip and contact points in local space. Keep a neutral pose, stable names and editable source. Check that the model opens without the shot, lighting rig or player controller. Stop here for a model-only request. Reuse a finished asset for an animation request.

**Plan the performance.** Describe the reference, the beats to extract and how to test the hardest contact. Keep the approved proportions, rig version, camera and unresolved questions with the project. Ordinary project notes suffice. The source prompt's suggestion of chat monitoring grants no permission to install hooks. For a planning request, return the approach. For implementation, carry it through without adding an automatic approval step.

## Read the motion

Prefer footage the user supplies or owns. If references are missing, look for suitable material in the project or permitted public sources before asking the user to find it. For a custom take, suggest filming hands with a phone and a harmless stand-in of similar size and weight. Frame the wrist, the working fingers and the full motion. Keep the camera still for one take. A side angle helps when one hand hides the other.

Use public examples to study general principles and author an original performance. Keep a record of sources and rights. A clip is enough to study timing. It does not grant permission to copy someone else's animation, models or rig. Follow [dependency review](dependency-review.md) for outside files.

1. **Mark the beats.** Watch at speed, then step through first contact, load, release, transfer and settle. Record timestamps, which hand leads, what supports the weight and when a result becomes visible. Distinguish an edit or slowed replay from a real pause.
2. **Track what stays together.** For most shots, key the few poses that change the action. For a closer match to owned footage, mark widely spaced, identifiable points on the rigid body, at different depths where possible. Track the wrist, fingers and independent pieces separately. Mark hidden points missing. Check for identity swaps when they return.
3. **Separate the camera.** Use the background to spot camera movement. Match framing and lens before judging the prop's path. A single view often leaves scale, depth and hidden joints ambiguous. With known 3D points and camera calibration, estimate translation and rotation relative to the camera and project the points back onto the footage. Check errors in pixels, especially around occlusion. Recheck outliers against the frames. Without that evidence, describe the fit as approximate and work in screen space.
4. **Keep the accents.** Save the raw curves. A low pixel error can hide depth jitter. Compare the paths and play both versions. Check whether smoothing shifted a reversal, a catch or the first frame of contact. Use the visible beat to resolve a disagreement. Keep deliberate holds. Match event times in seconds when changing frame rates.

## Make the hands carry the object

Start with a neutral material, steady camera and visible joints. Let the leading hand drive the prop or constrain the hand to a keyed prop. Choose one driver at a time. Fit the palm and wrist first. Try a few thumb placements and finger curls around the actual surface. Save the usable grips. Check silhouettes through the shot camera and intersections from the side. If every grip fails, revisit scale, joint range or the rig before tuning curves.

On transfer, match the incoming grip to the object's current world pose before changing its parent or constraint. Preserve the offset at the switch. Let the receiving hand take the load before the other lets go. Keep the attachment fixed through the hold. Give free fingers, wrist and elbow distinct arcs into the next pose. Blend a small settle after the action reads. Add camera response last and compare with it off.

**Check for drift.** Put matching markers on the palm and handle at contact. Track their separation and relative orientation through the hold, including between keys. Check the actual surfaces too. The markers can line up while a fingertip passes through the housing. At the switch, compare the object's world pose under both drivers at the same time. Then step through the surrounding frames to check the path and speed. A continuous pose can still hide a sudden stop.

**Example — pass a folding compass.** The left hand supports the case. The right thumb lifts the lid around its hinge. The right palm takes the case, the left fingers open and the compass settles into view. Keep the lid open as the grip changes. On a canceled handoff, return control to the hand that currently owns the case. Check that a second interaction cannot duplicate the compass or replay the opening event.

## Review the same instant

Line up the authorized reference, motion curves, plain rig with contact markers and final camera view at the same action beat. A simple scrub through matched frames often suffices. Change one cause per revision. Give a direction someone can act on, such as “At the catch the palm is already turning away. Hold it against the case until the thumb closes. Keep the case path and camera.”

| What looks wrong | What to isolate |
| --- | --- |
| The whole prop jumps | Check camera motion, parent offsets and interpolation across the switch. |
| The prop moves well but the grip looks wooden | Compare wrist angle, palm seating, finger closure order and the release pause. Check that the elbow can follow. |
| A part changes state offscreen | Check its last visible pose, first returning pose and the event that connects them. |
| A logo slips or scratches swim while the grip holds | Check the [surface coordinates and decal attachment](rendering.md#show-how-the-object-is-used) on the moving part before changing the hand keys. |
| It works only in the editor | Reopen the export in the receiving engine. Check units, axes, attachment points, baked constraints and key reduction. |

Play at speed, half speed and frame by frame across the contact. For games, repeat, interrupt before and after the transfer, and test the supported fields of view. For shots, check the cut and the exported result. Report what the reference established and what you inferred.

## Source notes

[Rumored God’s demonstration](https://x.com/RumoredGod/status/2138401930153984503) and [two starting prompts](https://x.com/RumoredGod/status/2138401932943511872) separate the standalone model from first-person animation. The author describes using [photos for form](https://x.com/RumoredGod/status/2138674033751372274) and suggests filming an original performance. The [revision reel](https://x.com/RumoredGod/status/2138683074376306937) calls out hand placement, stiffness and grip in its first eight seconds. The [breakdown](https://x.com/RumoredGod/status/2138698427139551351) shows tracked landmarks, curves, a rig and the render around 6–22 seconds, then grip variants around 24–33 seconds. Treat [continuity feedback](https://x.com/shloo12/status/2138511330881708468) as a reason to inspect transitions. These clips cannot establish asset provenance, exact measurement accuracy or portability.
