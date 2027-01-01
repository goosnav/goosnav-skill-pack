# Improve the scene in motion

When someone asks for “AAA” graphics, find the first moment that breaks the illusion. Is a tire floating, is every surface plastic, or does the next bend disappear at speed? Choose a treatment that suits the art direction. A hand-painted game may need stronger silhouettes and a few painted contact shadows. Preserve deliberate flat colors, stepped animation and pixel edges.

## Turn a prompt into art direction

Read the scene first. For a broad request or a long list of effects, sum up what the current camera reveals, which change is likely to help and what must stay clear. Check which features the project's renderer and target device support. Make the smallest useful test. If the deliverable is a prompt, describe the visible result over time and give the user a way to judge the take. A convincing highlight alone cannot tell you which shader produced it.

**Close-up.** “As the orange lever drops, let a narrow reflection travel down its rounded edge. Keep the two cream stripes and the scuff near the grip fixed to the lever. Hold focus where the steel head meets the rubber pad. Preserve the camera, stroke and contact frame.”

**Playable scene.** “Make the quiet ferry dock feel used. Put a rubbed strip along the cart route and coil spare rope beside the bollards. Keep the boarding line visible through the whole turn, even at the lowest quality setting.” A stylized game could do this with two painted shapes and a revised silhouette.

## Get a fair comparison

Capture a short repeatable action through the actual camera. Include a close contact, a distant landmark and a fast turn or cut. Keep the input, seed, simulation ticks, camera path, resolution and device scale fixed. Save matching frames and a short before clip when feasible. For a game, record frame times after warm-up and note first-use stalls separately. For a shot, use the delivery frame rate and view transform.

Name what must stay legible at speed and what must stay unchanged. In a downhill race the player needs to see the next hazard before committing to a line. Preserve handling, collision shapes, scoring, camera behavior and timing during a rendering change. For a film shot preserve poses, staging, edit points and continuity.

## Show how the object is used

Pick a cause that fits the story. Follow the hand, tool, wheel or weather across the surface. A sheltered latch can have a polished grip and dust behind the hinge. A new instrument may need only a clean edge reflection. Leave quiet surfaces around the action.

| What the camera sees | How to build it | What to watch as it moves |
| --- | --- | --- |
| A boxy tool with no sense of construction | Break the silhouette at a functional part such as the lever pivot. Place panel seams where pieces separate. Give exposed edges a small bevel in proportion to the part. Use a normal map for shallow grooves that never affect the outline. | Sweep a light across the edge. A micro-bevel should catch a narrow highlight. Check that corners still fit, seams open at the right joint and fine lines stay stable at delivery size. |
| Paint, exposed metal and rubber read alike | In a [metallic workflow](https://dev.epicgames.com/documentation/en-us/unreal-engine/physically-based-materials-in-unreal-engine), use metalness 0 for ordinary paint and rubber, 1 for clean bare steel. Use a wear mask to reveal the substrate only where paint has chipped. Change roughness for a polished patch where the paint is still intact. | Turn the object under a broad light. The reflection moves with the view. The chip stays put. Remove uniform silver outlines and noise that flickers at a distance. |
| A machine looks unused | Place edge wear at impacts, rain streaks below fasteners or a service mark on a replacement part. Anchor scratches in local coordinates on rigid parts. Attach a [decal](https://dev.epicgames.com/documentation/en-us/unreal-engine/decal-materials-in-unreal-engine) to the moving part. For deforming surfaces, paint the mark into a texture with stable UVs. | Open, turn and hide the part, then bring it back. Look for sliding, flicker between overlapping faces and projection spilling across a hinge. A mark painted on a door should leave the frame with it. |
| A place feels unoccupied | Group the tools for a particular task within reach. For procedural clutter, use a repeatable seed and exclude travel lanes, doors, moving parts and critical sightlines. Keep decorative pieces out of gameplay collision. | Replay the approach and restart. Check the nearest and farthest views for repetition, popping and objects mistaken for pickups. Remove detail that competes with the cue. |

## Work from the light to the final image

Use these checks selectively. They describe an order for diagnosing a scene. Follow the renderer's actual pass order and color conventions.

| Symptom | First change to try | Test in motion |
| --- | --- | --- |
| The sky, ground and objects seem to belong to different places | Establish a light direction and exposure. Match the sky, environment lighting, key light and reflections. Use an approved HDRI for image-based lighting or build the sky, key and fill locally. Avoid doubling the sun. | Follow the subject from sun to shade. Check the direction of highlights and cast shadows against the background. |
| The subject disappears in shade | Look for bounce light from the floor or a colored wall. Try a soft fill from that direction. If a dark shoulder still merges with the background, use a rim light motivated by a rear window. | Follow the turn past the window. Keep form on the shadow side and drop the rim where the source is blocked. |
| Feet, wheels or props float | Check the pose, shadow casters, receivers, coverage and bias first. Try a short contact shadow for the gap. Use ambient occlusion (AO) to reduce indirect light in crevices. Check for AO already baked into the asset. | Watch touchdown and lift. A moving shadow should separate on takeoff. Avoid a painted footprint left behind or a double-dark seam. |
| Wax or skin looks opaque at thin edges | Try [subsurface scattering](https://dev.epicgames.com/documentation/en-us/unreal-engine/shading-models-in-unreal-engine) where light travels through the material. Set the scattering distance to suit the object's scale when supported. | Turn the thin edge toward and away from a backlight. Keep the thicker part solid and the features distinct. |
| Distance is hard to read | Separate near, middle and far values with sky-colored depth fog. Reserve [volumetric light](https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-fog-in-unreal-engine) for visible scattering, such as sun through dusty air. | Compare the first frame where a hazard is identifiable. Sweep a moving light through the haze and check for lingering trails. |
| Reflections pop or slide | Match reflections to surface roughness. A wet patch can have a tighter glint than dry pavement. Start with the environment or local probes. For a prominent flat surface consider a planar reflection. Screen-space reflections need a fallback when the source leaves the frame. | Pan past the screen edge and behind an occluder. Check that highlights belong to the surface and the reflection fades or persists plausibly. |
| Highlights clip, shadows disappear or the whole image glows | Check exposure and the color pipeline before grading. Preserve highlight detail with a suitable tone curve. Limit bloom to motivated bright sources and keep the HUD clear. | Compare a bright opening and a dark turn. Look for pumping exposure, washed-out edges and unreadable signs. |
| The background steals attention | Try simpler staging or value separation first. For a close shot, set [depth of field](https://dev.epicgames.com/documentation/en-us/unreal-engine/depth-of-field-in-unreal-engine) around the contact plane. Time a focus pull to the change in attention. | Check the cue before, during and after contact. Keep a wider range sharp for a player who can look or aim elsewhere. Check thin foreground edges for halos. |
| Fine detail crawls or moving objects smear | Check texture filtering and mipmaps. If using temporal anti-aliasing (TAA), check motion vectors, history rejection and newly revealed pixels. Test velocity-based motion blur separately. | Track a thin rail, wheels, foliage, particles and a fast crossing object. Look for trails after a cut, missing detail and blur over text. |

Apply the chosen lighting and material rules across the scene. Inspect a secondary prop, spawned object, distant level of detail and transparent surfaces as well as the hero. Keep intentional exceptions such as unlit interface art. Use trusted local assets and [review outside material](dependency-review.md) before adoption. The exercise needs no downloaded preset or plugin.

## Check the renderer's assumptions

- **Materials.** In a typical linear workflow for physically based rendering (PBR), decode color images such as sRGB albedo and emissive maps as authored. Treat normal, roughness and metalness channels as data. Check UV scale, tangent orientation, packed channels and the HDR environment's actual encoding. See [Three.js material inputs](https://threejs.org/docs/pages/MeshStandardMaterial.html).
- **Color.** Start with the project's approved view. If highlights lose detail, compare available alternatives such as AgX and ACES Filmic on the same bright frame and shadow transition. Hold lighting, exposure and output target fixed. Check gradients, saturated signal colors and neutral surfaces. Verify the [renderer options](https://threejs.org/docs/pages/WebGLRenderer.html) in the installed version. Apply the intended tone mapping and [output conversion](https://threejs.org/docs/pages/OutputPass.html) once for display. A linear compositing master may need that transform only in preview.
- **History.** Reset temporal history on camera cuts, teleports or discontinuous seeks. Check moving and deforming geometry as well as camera velocity. Compare with accumulation disabled. If vectors are unavailable or the effect destroys fine edges, try a spatial alternative or preserve the intended hard edges. See [Epic's temporal rendering guide](https://dev.epicgames.com/documentation/en-us/unreal-engine/temporal-super-resolution-in-unreal-engine).
- **Shutter.** A single velocity per pixel can fail on crossing objects, reflections and shadows. Reduce or omit blur when it hides a cue. For offline motion blur, sample across the shutter using a baked or fixed-step simulation. At a loop boundary sample the neighboring cycle and warm up temporal effects so the first frame has valid history. Compare event times with blur off. See [Epic's motion blur notes](https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-motion-blur).

## Decide what earns its cost

Toggle one suspect change at a time on the same replay. Compare stills for contact and material response, then watch at normal speed for clarity and stability. A split view helps only when the camera and action line up. Check the final combined result again.

If set dressing increases draw calls, try [instancing](https://threejs.org/docs/pages/InstancedMesh.html) repeated meshes that share geometry and material. An atlas can let different markings share one material when batching is supported. Check padding at smaller mip levels. Compare draw calls **and** frame times. If the slowdown follows screen coverage, test fewer overlapping decals or a simpler fog pass first.

- **Real time.** Compare median and 95th percentile frame intervals and visible stalls against the target. At 60 fps the budget is about 16.7 ms per frame. Record the device, resolution and sample window. Distinguish presentation timing from GPU timings. Reduce the most expensive optional effect first and retest. Check the lower quality path, input response, score and collisions. Keep the simulation clock unchanged.
- **Rendered shot.** Inspect the exported sequence, including edges, reflections, cuts and loop seams. Check sample stability and cost per frame at output size. Use extra samples only where they improve the delivered image.

Report the visible change, a matched comparison, its measured cost where available and what you turned down or left out. State which hardware or outputs remain untested.

**Example — a timing game.** A ball rolls over a scoring stripe. Give the ball a moving contact shadow and a broad highlight, soften the distant backdrop and keep the stripe crisp. Skip motion blur if it hides the instant of overlap. Test taps just inside and outside the scoring window, then tap twice on one pass. If you cache the scenery, check the first playable frame too. Extra work at startup can consume the opening move even when steady frame times look good.

## Source observations

[Felix Yang’s illustrated post](https://x.com/gofelixpy/status/2138944255049728502) groups 3D vocabulary by what the artist can change. His replies suggest [checking the project first](https://x.com/gofelixpy/status/2139024374317601207) and [showing signs of habitation](https://x.com/gofelixpy/status/2139016583133741454). His [follow-up on AgX](https://x.com/gofelixpy/status/2138981716182397163) expresses a preference. Compare the available views on the actual shot. A [reader’s optimization suggestion](https://x.com/theOKamerican/status/2139011949614834036) motivates the batching test.

[Gogna’s downhill example](https://x.com/gognaa/status/2135435633418256684) shows a flat starting view near 0–2 seconds. The labeled stages around 2.8–7.8 seconds introduce the sky lighting, surface response, grounding, distance and reflections. Around 8.8–12 seconds the contrast, blur and glow change. A wipe near 16 seconds compares the treatments. The post suggests TAA. The visible comparison alone cannot establish the underlying algorithms, performance or gameplay equivalence.
