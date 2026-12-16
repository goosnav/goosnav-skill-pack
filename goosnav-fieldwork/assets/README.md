# Fieldwork starter

Open `index.html` in a browser. Write a note, save it, reload the page and download the text. The example keeps one draft in this browser profile. Use the download for a portable copy. If the browser restricts storage for local files, run `python3 -m http.server 8000 --bind 127.0.0.1` here and open <http://127.0.0.1:8000/>.

## Choose an edition

Extract the starter ZIP into one folder and open `index.html`. Choose **Fieldwork** for the standard tool window or **Heraldry** for its shields in vivid red, blue, gold and white. Switching preserves the current note and commands. Open `index.html?edition=heraldic` or `index.html?edition=standard` in a browser to choose an edition by URL.

## Adapt the example

1. Set the page title, window title, accessible name and root `data-app` identifier for your app. Use `data-window-kind="page"` for a browser document.
2. Replace the note editor and its commands with your main task. Give the app a unique draft storage key.
3. Keep `fieldwork.css`, `appearance.js`, `heraldry.css`, `heraldry/`, `cursors.css`, `cursors/`, `wallpaper.webp`, `fonts/` and their relative paths together. Include the font license when you ship the app.
4. Start in Web application with Compact density. The app fills the browser and the editor takes the remaining height. Large density increases control height and spacing within the same workspace. Keep the active note, selection and scroll position across changes.
5. Use the bundled screen font for the title, commands, form fields and status text. Use square corners and thin borders. Start with the Gray background and Phthalo title accent. Keep the illustrated icons in color. Keep shadows subtle.
6. Put your most frequent commands in the toolbar. Place the complete command set under File, Edit, View and Help. Connect each menu item to a real action.
7. Open View → Appearance and choose Computer application for a framed desktop window with optional wallpaper. Both workspaces fill the phone screen. The same dialog controls the device layout, title strip, popup header color, accent, background, pattern and cursor. Choose Gray, White or Vellum yellow behind the document. A 3-pixel frame reveals the selected color and pattern around its outer edge. Title and Notes share one opaque pane with a single neutral divider. With desktop wallpaper off, the same background fills the desktop behind the computer window. Choose a title accent independently from Phthalo, Spruce, Pine, Ink blue and Oxblood. Automatic leaves a thin accent line when the browser hides the title bar. Off removes the line. Popup headers start gray and can use the selected accent. Red triangle is the default pointer. Choose X, Half X or Ring for its hover mark over commands. Register uses offset registration marks. System uses the browser’s pointer shapes. Device and title strip default to Automatic. The shared script resolves the choices for this app and browser.
8. Put `fw-canvas` on the parent of a complete document pane. Use 3 pixels of outer padding. Inside the workspace the backdrop shows through only between panes with distinct jobs, such as folder navigation and the collection it controls. The title, fields and body of one task form a continuous opaque block with solid internal dividers. Give section labels the `fw-heading` class for regular uppercase type on solid gray. Keep controls, fields, tabs and text on solid neutral surfaces. Put `fw-backdrop` on the body so the shared stylesheet can paint the desktop behind the computer window and apply the wallpaper preference.
9. Retain the mobile rules for a single narrow work surface, 44-pixel control targets and text inputs of at least 16 pixels. On mobile, keep the edition switch beside File, Edit, View and Help. Put Density in View → Appearance and keep file actions on a single toolbar row. Desktop and Mobile previews share the same draft.
10. To embed the app in a native window, provide a trusted `window.FieldworkHost.closeWindow()` integration before loading `appearance.js`. The shell exposes the title-bar close control when the host can close the actual window. Give every working X button the shared `fw-close` class, the × symbol and a descriptive accessible name. The dialog examples use native dialog forms to close and return focus.
11. Test a save, reload, export and failed save. Check focus with the keyboard and layout at a narrow width.

Goosnav Labs owns its name and mark. Use your product identity when adapting the example. The [Fieldwork reference](https://design-ref.goosnav.com/) shows a larger workbench.
