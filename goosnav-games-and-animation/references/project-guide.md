# Choosing a component

[路遥's post](https://x.com/JamesDa55049936/status/2138417351460864376) groups twenty projects by the job they can do. It uses a water race to show how to combine them. The [earlier list by 0xCarrera](https://x.com/0xCarrera/status/2138022361802702867) links the same projects. Start with the gap in your scene. Most jobs need only a few capabilities.

**Reading references only.** Each project link points to one GitHub source revision examined on 2026-12-31. The notes reflect selected source, documentation, license and manifest checks. They do not cover every file, dependency or published artifact. No external project is bundled or approved for installation. Use [dependency review](dependency-review.md) before adoption.

## Decide what belongs in the build

- **A rendered shot** can use the artist's existing rig, animation curves and offline renderer. Bake the simulation and export the frames. A browser animation with a few shapes may need only SVG and a shared timeline. Look at a timeline library when sequencing, scrubbing or blending tracks becomes the hard part.
- **A game** needs one simulation and one view of its current state. Use a rendering library when you already have input, state and physics. Consider an integrated engine when its scene model, animation and tools cover several missing systems. A 2D game with a few sprites may fit the existing canvas.
- **A playable scene and a trailer** can share assets, poses, event timing and camera paths. Record the initial state and inputs at simulation ticks. For a solver that cannot replay deterministically, record transforms and events instead. Render the trailer at its requested cadence without tying the game to that frame rate.

**Check a real version conflict.** At the revisions below, the Procedural Terrains studio pins Three.js 0.185.1. That satisfies Postprocessing's peer range but falls below the 00GameDevs VFX minimum of 0.186.0. If all you need is the landscape, export terrain data in an approved authoring environment. Keep the studio out of the player. If you need live editing, evaluate a compatible combination before changing the project's locked renderer.

## Lighting and effects

| Project | When it helps | What to check |
| --- | --- | --- |
| [Postprocessing](https://github.com/pmndrs/postprocessing/tree/e51bb4eb878c6122a42011309c5c5d7dd1fd7ee0) | Combine Three.js effects such as bloom and depth of field. Check whether the built-in passes already suffice. | The Zlib project's `package.json` requires Three.js ≥0.168.0 and <0.189.0. Check the existing version before composing passes. |
| [LYGIA](https://github.com/patriciogonzalezvivo/lygia/tree/d89ae0acc1dd989b8d6f5ca95d31ceee0e35fd5c) | Study reusable shading functions for water, lighting or materials. | `LICENSE.md` uses Prosperity 3.0 with a limited commercial trial. Confirm applicable terms before commercial use or distribution. |
| [00GameDevs VFX](https://github.com/00vchannel/00GameDevs-VFX-Library/tree/43f679ec2d98a37c4ede64426d8ac6e55c3757fb) | Look at procedural effects for a specific impact or ability. | `NOTICE.md` excludes site branding and promotional images from the MIT code grant. The manifest declares a CLI and requires Three.js ≥0.186.0. |
| [WebGL Fluid Simulation](https://github.com/PavelDoGreat/WebGL-Fluid-Simulation/tree/a2d292931f19d9b3b9f564e23e6c32729d2121c3) | Study dye advection for trails or smoke. Keep collision and buoyancy separate. | The MIT demo's `index.html` loads remote analytics and a minified GUI. Study the technique without launching the demo. |

## World building

| Project | When it helps | What to check |
| --- | --- | --- |
| [WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse/tree/de7d22e705e816b62b4d613199d0463820fcaef3) | Generate tiles from adjacency constraints. Validate reachability and provide a bounded retry or authored fallback. | C# reference implementation. `WaveFunctionCollapse.csproj` builds a program with ImageSharp. Check sample art separately from the MIT code. |
| [EZ-Tree](https://github.com/dgreenheck/ez-tree/tree/dcf309bd86bd521083d9c70f01f2de45fdc7c457) | Create seeded vegetation. Consider baking a tree once and instancing it. | The MIT project's `package.json` expects Three.js ≥0.167. Check exported textures and geometry budgets. |
| [Procedural Terrains](https://github.com/ZyFou/ProceduralTerrains/tree/c3c3920fde535384630402187562c27f38deb8e5) | Shape terrain during authoring. Bake a height field for the game if live editing adds nothing. | `package.json` includes material fetching. The README distinguishes the core MIT project from the GPL Blender integration. Review plugins separately. |
| [Spark](https://github.com/sparkjsdev/spark/tree/6af54f082c6d11a39418e6ca50a17bccb45170c6) | Render a captured scene as Gaussian splats. Provide separate walkable surfaces and collision geometry. | The MIT project's `package.json` includes an asset downloader and WebAssembly builds. Check capture rights, memory and local availability. |

## Engines and a design study

| Project | When it helps | What to check |
| --- | --- | --- |
| [Three.js](https://github.com/mrdoob/three.js/tree/a4b7d83da139eb98d1db64a93deef319751abfc4) | Compose a 3D scene, camera, lights and animation tracks when you own the game loop. | The MIT core and optional loaders have different needs. Check each decoder and add-on used by the scene. |
| [Babylon.js](https://github.com/BabylonJS/Babylon.js/tree/5ea8ffcd4f4dedbffd2ddadb8a4717a171aba718) | Consider an integrated 3D engine for scene, animation and game systems. | Apache-2.0. The source checkout's `prepare` builds tools and calls `scripts/setupGitHooks.mjs`, which can set Git's hooks path. |
| [PlayCanvas Engine](https://github.com/playcanvas/engine/tree/c76b6ff5c608484d46be0047803697ef97634b68) | Combine entities, components and character animation states in the browser. | MIT engine. The development manifest includes native tooling. Evaluate the runtime, asset decoders and hosted editor separately. |
| [LittleJS](https://github.com/KilledByAPixel/LittleJS/tree/daf1799f7fe66b99b5fa9118defffa70c4519b90) | Build a compact 2D sprite game with a small control set. | MIT engine. The README describes a Box2D WebAssembly plugin. Simple sprite contacts may already be covered. |
| [Q1K3](https://github.com/phoboslab/q1k3/tree/8ee934856c3f5de3c584724b9dd554314a911694) | Study how a small first-person game budgets code, draw calls and content. | Reading only. The README discusses a C map compiler, compression tools and multiple credits. Keep its code, game content and music out of the deliverable. |

## Motion, physics and controls

| Project | When it helps | What to check |
| --- | --- | --- |
| [Rapier](https://github.com/dimforge/rapier/tree/475caa3ff4646fd9a796b67d14116256f4962bc7) | Resolve rigid bodies, joints and high-speed contacts in 2D or 3D. Use the existing solver first. | Apache-2.0 Rust workspace. The JavaScript bindings and compiled WebAssembly need their own artifact review. |
| [Camera Controls](https://github.com/yomotsu/camera-controls/tree/c51601107e266097edf6a9caa57bfa9eaa77427c) | Plan a Three.js camera transition or orbit. Give user input and authored tracks separate turns. | MIT. The source manifest's `prepare` runs Husky. Check existing engine camera support before adding another update loop. |
| [ZzFX](https://github.com/KilledByAPixel/ZzFX/tree/7e0cd48da2c1cb6b16b4a7ad7e87bf3f0cf321b8) | Design short synthesized action cues. Trigger once per event after audio becomes available. | MIT Web Audio effects. Check the specific source and sound parameters. Keep a working muted path. |
| [Anime.js](https://github.com/juliangarnier/anime/tree/271ec6787976305647d63cb4d406a8b3ca4fe447) | Coordinate timeline beats or HUD transitions. Sample the same time as the scene for export. | MIT. The development lockfile includes dependencies with install scripts. Review editor integrations separately. |
| [nipplejs](https://github.com/yoannmoinet/nipplejs/tree/ea425b3e81deaed14e384a2edcfbbd6a9a50f45b) | Translate a touch stick to the same movement axes as keyboard or controller input. | MIT workspace. `packages/nipplejs/package.json` has a prepack build. Verify dead zone, pointer cancellation and release. |

## Multiplayer and delivery

| Project | When it helps | What to check |
| --- | --- | --- |
| [Trystero](https://github.com/dmotz/trystero/tree/00d0df31db2176111881c27d73d1e66de4451ef8) | Evaluate peer discovery for an explicitly networked game. Define authority, disconnects and resynchronization separately. | MIT. `docs/signaling.md` describes public relay connections by default. Omit for offline play. |
| [vite-plugin-singlefile](https://github.com/richardtallent/vite-plugin-singlefile/tree/59e8faa9ed8df908baf06b86101641d8abd73ca3) | Inline JavaScript and CSS in an existing Vite build when one file is required. | MIT build plugin. The checkout's `prepare` runs a build. Verify workers, textures, fonts, audio and WebAssembly from disk with the network off. |
