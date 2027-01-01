# Two ways to direct the same motion

The water race adapts the [source prompt](https://x.com/JamesDa55049936/status/2138417351460864376). The loop is an original animation exercise. These are design and test examples. Choose components already trusted by the target project. See the [project guide](project-guide.md) for alternatives.

## Playable water race

A rider boosts through a narrow gate, grazes a buoy, then steers back onto the course. A trailing camera keeps the next gate visible. The race must work with a keyboard and touch, including on a second run.

**Divide the work.** In a project that already uses Three.js and Rapier, let the renderer own the view and the solver own the rider's position and contacts. In an engine with its own physics, try that first. The post also suggests Postprocessing and ZzFX. Consider them only if the existing effects and sound tools cannot deliver the required feedback. A local time trial with computer opponents needs no peer connections.

**Keep the water honest.** Use one set of wave parameters and simulation time for the visible surface and support heights. Sample bow, stern and sides for pitch and roll. Keep small shading ripples out of the ride forces. Follow the smoothed hull position with a stable horizon. Emit spray at the stern when it touches water, with intensity tied to speed and sideways slip. A brief highlight and a change in wake length can read better than a screen full of bloom.

**Make one lap count.** Map both input methods to steering, throttle and boost. Clear held controls on blur or pointer cancellation. Advance both player and opponents through ordered gates using the same crossing rules. Cross from the correct side inside the gate span. At boost speed test the segment from the previous tick to this one, since both endpoints can be outside a narrow trigger. Count a finish once, save only a valid time and reset contacts, boost, camera, event listeners and transient effects on retry.

**Try to break it.** Miss a gate, cross backwards, scrape the buoy at maximum speed, hide and resume the tab, then finish two valid runs. Check the saved ranking after reopening. Record a short trace through the busiest turn before and after effects at the same resolution and device scale. At 60 frames per second the total frame budget is about 16.7 ms. Report the median, slow frames such as the 95th percentile and visible stalls. Check whether switching off the expensive pass helps while leaving the simulation unchanged. Reopen the actual shared build with networking disabled if offline play is promised.

## A four-second looping harbor shot

A small moored boat rocks under a lamp. The lamp swings slightly behind the roll. A band of reflected light travels across the hull. Deliver a silent 24 fps loop using the existing timeline or renderer.

**Choose what can be authored.** Use the boat's waterline as the roll pivot. Parent the bracket to the boat and pivot the lamp at its hook. Animate a repeating swell with a smaller second harmonic. Offset the lamp's swing in phase, then judge the lag against the boat at each reversal. For physically simulated rigging, pre-roll to a repeatable cycle and bake the motion. Keep the camera still until the motion reads.

**Give preview and export one time base.** Four seconds at 24 fps gives 96 frames. Sample frame indices 0 through 95 at `i / 24` seconds. For example, set phase to `2π × i / 96` and use a periodic function of that phase for each track. A one-based timeline uses frames 1 through 96 with `i = frame - 1`. Frame 96 in zero-based time is a diagnostic sample at four seconds and belongs to the next cycle. Including it in the file creates a hold.

**Check the seam.** Compare the diagnostic pose at four seconds with the starting pose. Check that position and velocity agree there. Step through 94, 95, 0, 1 and compare the wrap displacement with its neighbors. The last exported frame usually differs from the first. Check the lamp attachment, reflection, particles and exposure too. Render an interior frame both directly and after playback to catch hidden dependence on elapsed wall time. Reopen the encoded file, confirm 96 frames and four seconds, then play it twice at speed.
