---
name: goosnav-fieldwork
description: Build or restyle professional Goosnav Labs software with the Fieldwork interface. Use for compact gray tool windows, classic application menus, illustrated color icons, Compact and Large densities, background patterns, independent title accents or the Heraldry edition, or new Labs tools that should match the shared reference.
---

# Goosnav Labs Fieldwork

Identify the main task, the input it needs and the result the user keeps. Preserve existing data, shortcuts and save behavior.

## Start from the working example

Open `assets/index.html` in the installed skill. Its File, Edit, View and Help menus operate a small note editor. Read `assets/fieldwork.css` and `assets/appearance.js` for the current component and preference contracts. Include `cursors.css` after app styles and retain its sibling `cursors/` assets. The [live reference](https://design-ref.goosnav.com/) shows a full workbench.

Copy `assets/` into a new project. Preserve relative paths and the bundled font license. In a source checkout, use `../../starter/index.html` with the styles and assets from `../../public/`. Run `python3 build.py` at the repository root to regenerate the preview and downloads. In an existing app, map the window and command roles to its native components. Keep product data outside the layout.

## Choose an edition

Use **Fieldwork** for the standard tool window. Choose **Heraldry** to give distinct pane roles recognizable devices. Use the register shield for the working pane, the chevron for the index and the four-point star for the inspector. Pair each device with its text label. Use Argent white or Or gold against Gules red or Azure blue for clear metal/colour contrast. Keep the reading and editing areas quiet and preserve the same document and commands across editions. To start from the download, extract the complete starter ZIP into a project folder. In the installed skill, copy the contents of `assets/` into that folder. Open `index.html?edition=heraldic` or `index.html?edition=standard` to preview either edition directly.

Load `heraldry.css` after the app styles and before `cursors.css`. Keep its sibling `heraldry/` assets. Retain the labeled `edition-tabs` group with native buttons using `data-edition-choice="standard"` and `data-edition-choice="heraldic"`. The shared appearance script marks the active choice with `aria-pressed` and updates the root’s `data-edition`. Keep a single copy of the application state across editions.

On large plates, hatching conveys the tinctures in a single ink. Use the bundled `*-shield-hatched.svg` files at 52–64 pixels or larger. The build derives them from the color shields. Vertical lines represent Gules, horizontal lines Azure and dots Or. Argent stays blank. [The Heraldry Society, page 10](https://www.theheraldrysociety.com/wp-content/uploads/2018/03/Heraldry-For-Beginners.pdf#page=10).

## Build the work surface

- Start in Web application with Compact density. Fill the viewport and give the editor or preview the remaining height. Offer a Density control. In Large, increase control heights, row spacing and pane padding while keeping the same window bounds and text size. Preserve the active document, selection and scroll position during a switch.
- Offer Computer application as a separate workspace preference. On desktop, place the same app in a framed window with optional wallpaper. Field Notes uses a 640-pixel-wide window in this mode. Both workspaces fill the phone screen. Keep the wallpaper on the surrounding desktop and ship `wallpaper.webp` beside `fieldwork.css`.
- Use an angular window with narrow controls. Give the area behind the panes a Gray background by default. Inside the workspace, expose the backdrop only between panes with distinct jobs, such as folder navigation and a photo collection, and around their outer edges. The title, fields and body of the same task form one continuous opaque block with solid internal dividers. Offer White and Vellum yellow alternatives. Keep the title accent independent. Reserve a subtle highlight and shadow for edges that separate controls from the work surface.
- Use the bundled Fieldwork Screen throughout. Set menus, controls and row text at 12 CSS pixels and major headings at 24 pixels in the same family. Let the document or preview occupy the main area. Keep text readable at normal zoom.
- Give section labels the shared `fw-heading` class for regular uppercase type on solid gray. Underline active navigation and selected text labels.
- Show the app name once in its title area. Put infrequent commands in File, Edit, View and Help. Place frequent commands in the toolbar and share their handlers with the menus.
- Keep pointer and keyboard actions equivalent. Use short command labels, visible focus, meaningful disabled states and text labels for unfamiliar icons. Let Escape close a menu or dialog and return focus to its opener.
- Put related edits beside their result. Report actual save state or recovery actions in the status line. Preserve the work after errors.
- Keep illustrated command and navigation icons in their original colors. Keep menus, controls, headers and text on solid neutral surfaces. Use the accent in the title strip and optional popup headers. Keep the surrounding surface quiet. Use imagery for the user’s content. Add panes, status information and buttons when they help complete the task.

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

Preserve the current document, selection and focus while preferences change. Keep editable fields plain. Apply `fw-canvas` to the parent that holds independent panes. Use about 3 pixels of outer padding. Inside one document, place related sections directly against a shared solid divider. The title and body of Field Notes form one opaque document with a neutral interior. Keep text, controls, lists and editors opaque. Put `fw-backdrop` on the body so the shared stylesheet can show the same background behind the computer window when wallpaper is off. Let the shared script resolve Automatic per app. On desktop, Automatic shows the strip for a native host that can close its window, or a closable workspace in Computer application mode. Field Notes is a browser page, so its title strip starts hidden in both workspace modes. Automatic keeps a thin accent line when the strip is hidden. Off removes the line. An explicit strip preference belongs to that app. Wire a `data-host-close` button with an accessible name inside the app title bar. In a native wrapper, expose a trusted `window.FieldworkHost.closeWindow()` before the appearance script loads. Show the close action only when the host provides it. Give every genuine close button a `fw-close` class, the × symbol and an accessible name. The shared class renders a red box with a white cross. In a dialog header, make the button submit its native dialog form or call `dialog.close()`. Preserve edits and return focus to the opener. Popup headers start gray and can use the chosen accent independently of the main title strip.

Red triangle is the default desktop cursor. Its hover mark over commands can be X, Half X or Ring. Enable that selector while the Red triangle cursor is selected. Register gives users an offset registration mark, and System follows the platform. Preserve the text cursor inside editable fields. Let touch and forced-color modes use native pointers.

## Fit the mobile task

Use `html[data-layout="mobile"]` for mobile styles so the preview and automatic mode use the same layout. Keep the document as the main surface. Give controls 44-pixel touch targets and editable inputs at least 16-pixel type. Allow menus and toolbars to wrap. Constrain a forced mobile preview on a wide monitor to about 410 pixels. Preserve a user’s draft when resizing or rotating the device.

## Verify the result

Run a complete task with real input. Check the downloaded or saved file. Reload to verify persistence. Try invalid input and unavailable browser storage. Use the menus with a keyboard. Inspect Gray, White and Vellum yellow backgrounds at phone and desktop widths. Measure the outer frame. Compare the complete document, including its title/body divider and editor padding, with the pattern on and off. Its pixels should remain identical. Verify the same backdrop appears behind the framed window with wallpaper off. Check all five accents on the thin accent line and both header treatments. Measure both densities in the same viewport. Check that Web application fills it in both cases and Large gives controls more room. Switch to Computer application, toggle its wallpaper, then return to the same draft in Web application. Check all three device choices, all patterns, host-dependent close behavior, keyboard focus and touch target dimensions.
