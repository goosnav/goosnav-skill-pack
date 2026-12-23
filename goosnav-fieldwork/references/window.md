# Full application window

Use this when building a Fieldwork application shell or maintaining the corresponding settings. Match the controls and checks to the features the product actually offers. Paths below are relative to the [starter folder](../assets/index.html). See its [integration notes](../assets/README.md).

## Integration

- For a new full workbench, copy the starter into the target's asset structure, preserve relative URLs and the font license, then replace the editor, branding, storage key and command handlers with the product's own. Never overwrite a project entry point with a demo. The source repository's build script packages the design reference and is unnecessary for consuming it.
- Load `fieldwork.css`, then the app's own layout rules, then any edition and cursor styles. In an existing project, check global selectors such as `body`, `button` and `.panel` and adapt their scope. Keep preference state separate from domain state. Read the [actual runtime](../assets/appearance.js) before integrating it with a router. It writes root attributes, uses shared origin preferences, and may change the edition query and browser history. Preserve existing routes, queries, drafts and Back behavior.
- Default a new full shell to Web application and Compact. Large changes control heights, row spacing and padding within the same window bounds. Computer application frames the workspace on desktop with optional wallpaper. Size it for the task. The starter's 640px width belongs to a note editor. Both modes fill a phone screen.
- Gray and Plain are defaults. White or Vellum and optional dots or crosses change the backdrop only. Illustrated buttons keep their colors. Accents are independent of the backdrop and popup headers. Keep `wallpaper.webp` next to the shared CSS.

## Edition support

Use **Fieldwork** for the standard tool window. Choose **Heraldry** to give distinct pane roles recognizable devices. Use the register shield for the working pane, the chevron for the index and the four-point star for the inspector. Pair each device with its text label. Use Argent white or Or gold against Gules red or Azure blue for clear metal/colour contrast. Keep the reading and editing areas quiet and preserve the same document and commands across editions.

Open `index.html?edition=heraldic` or `index.html?edition=standard` to preview either edition directly.

Load `heraldry.css` after the app styles and before `cursors.css`. Keep its sibling `heraldry/` assets. For a two-edition app retain the labeled `edition-tabs` group with native buttons using `data-edition-choice="standard"` and `data-edition-choice="heraldic"`. The shared appearance script marks the active choice with `aria-pressed` and updates the root’s `data-edition`. Keep a single copy of the application state across editions.

On large plates, hatching conveys the tinctures in a single ink. Use the bundled `*-shield-hatched.svg` files at 52–64 pixels or larger. The build derives them from the color shields. Vertical lines represent Gules, horizontal lines Azure and dots Or. Argent stays blank. [The Heraldry Society, page 10](https://www.theheraldrysociety.com/wp-content/uploads/2018/03/Heraldry-For-Beginners.pdf#page=10).

## Apply appearance settings

Use the shared surface tokens `--chrome`, `--paper`, `--line`, `--pale`, `--light`, `--ink` and `--muted`. Use `--fw-heading-bg` for section headers and `--fw-rail` for navigation. The shared backdrop owns the desktop behind the computer window. Use `--accent` for title color. Load `appearance.js` next to the stylesheet. Set a stable `data-app` identifier and a `data-window-kind` on the root. Field Notes uses `page` because it is a browser document. Subscribe to the `fieldworkappearance` event to synchronize visible controls.

| Setter on `FieldworkAppearance` | Accepted values | Read back |
| --- | --- | --- |
| `setEdition(value)` | `standard` (default), `heraldic` | `edition`, root `data-edition` |
| `setSize(value)` | `compact`, `large` | `size`, root `data-size` |
| `setWorkspace(value)` | `web` (default), `computer` | `workspace`, root `data-workspace` |
| `setWallpaper(value)` | `true` (default), `false` | `wallpaper`, root `data-wallpaper` (`on` or `off`) |
| `setDevice(value)` | `auto`, `desktop`, `mobile` | `device` for preference, `layout` for resolved mode |
| `setStrip(value)` | `"auto"`, `true`, `false` | `stripPreference` for controls, `strip` for visibility |
| `setPopup(value)` | `gray` (default), `accent` | `popup`, root `data-popup` |
| `setPalette(value)` | `gray` (default), `white`, `vellum` | `palette`, root `data-palette` |
| `setTone(value)` | `phthalo`, `spruce`, `pine`, `ink`, `oxblood` | `tone`, root `data-theme` |
| `setCursor(value)` | `red-arrow` (Red triangle), `fieldwork` (Register), `system` (System) | `cursor` |
| `setPointerMark(value)` | `x` (default), `half-x`, `ring` | `pointerMark`, root `data-pointer-mark` |
| `setTexture(value)` | `plain`, `dots`, `crosses` | `texture` |

Preserve the current document, selection and focus while preferences change. Keep editable fields plain. Apply `fw-canvas` to the parent that holds independent panes. Use about 3 pixels of outer padding. Inside one document, place related sections directly against a shared solid divider. The title and body of Field Notes form one opaque document with a neutral interior. Keep text, controls, lists and editors opaque. Put `fw-backdrop` on the body so the shared stylesheet can show the same background behind the computer window when wallpaper is off.

Let the shared script resolve Automatic per app. On desktop, Automatic shows the strip for a native host that can close its window, or a closable workspace in Computer application mode. Field Notes is a browser page, so its title strip starts hidden in both workspace modes. Automatic keeps a thin accent line when the strip is hidden. Off removes the line. An explicit strip preference belongs to that app.

Wire a `data-host-close` button with an accessible name inside the app title bar. In a native wrapper, expose a trusted `window.FieldworkHost.closeWindow()` before the appearance script loads. Show the close action only when the host provides it. Give every genuine close button a `fw-close` class, the × symbol and an accessible name. The shared class renders a red box with a white cross. In a dialog header, make the button submit its native dialog form or call `dialog.close()`. Preserve edits and return focus to the opener. Popup headers start gray and can use the chosen accent independently of the main title strip.

Red triangle is the default desktop cursor. Its hover mark over commands can be X, Half X or Ring. Enable that selector while the Red triangle cursor is selected. Register gives users an offset registration mark, and System follows the platform. Preserve the text cursor inside editable fields. Let touch and forced-color modes use native pointers.

## Fit the mobile task

Use `html[data-layout="mobile"]` for mobile styles so the preview and automatic mode use the same layout. Keep the document as the main surface. Give controls 44-pixel touch targets and editable inputs at least 16-pixel type. Allow menus and toolbars to wrap. Constrain a forced mobile preview on a wide monitor to about 410 pixels. Preserve a user’s draft when resizing or rotating the device.

## Verify the supported settings

Run a complete task with real input. Check the downloaded or saved file. Reload to verify persistence. Try invalid input and unavailable browser storage. Use the menus with a keyboard. Inspect Gray, White and Vellum yellow backgrounds at phone and desktop widths. Measure the outer frame. Compare the complete document, including its title/body divider and editor padding, with the pattern on and off. Its pixels should remain identical. Verify the same backdrop appears behind the framed window with wallpaper off. Check all five accents on the thin accent line and both header treatments. Measure both densities in the same viewport. Check that Web application fills it in both cases and Large gives controls more room. Switch to Computer application, toggle its wallpaper, then return to the same draft in Web application. For full starter parity check all three device choices, all patterns, host-dependent close behavior, keyboard focus and touch target dimensions.
