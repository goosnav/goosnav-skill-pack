# Application usability

Read this for a creative editor or other stateful early-web tool. These lessons
come from the owner's gsnv-paint feedback and observed workflow failures. Apply
the relevant principles to the requested product; its workspace count, file
formats, icon dimensions, and feature list are not requirements for every app.

## Start with the customer's work

Write a short interaction contract before changing a flow: what the person is
trying to do, where they expect the command, what changes, how they recover, and
what observable result completes it. Resolve ordinary choices from the existing
app and the user's request; ask only when missing information changes the result.

Put the canvas, document, timeline, or model at the center. Keep commands close to
their object and inspectors close to what they edit. Common actions should not
require an onboarding tour. Use familiar domain terms, not module names, codec
internals, or implementation status in the customer flow.

In a suite, keep the same shell and conventions while menus, tools, and panels
follow the active workspace. Choose the default by the common entry task and honor
reopened work. Paint-first was right for gsnv-paint even though CAD was the main
engineering priority; do not make that exact ordering a rule for other products.
Preserve each workspace's state, selection, and history when switching. Cross-tool
actions should name the source object, destination, and whether they send a snapshot
or an editable object; do not imply that a screenshot remains a parametric model.

Preserve the product's local/offline and privacy promises while improving it. Do
not introduce an account, upload, telemetry, server dependency, or remote asset
request merely to make an existing client-side workflow easier to implement.
If a browser capability is absent, explain the practical limitation and provide
the supported alternative, such as download/upload instead of a native file picker.

## Software inspired by an era

Keep a few coherent cues: restrained blue title strip, quiet neutral control faces,
shallow bevels, inset inputs, crisp edges, and readable era-appropriate type. Use
them consistently across menus, inspectors, dialogs, and active/pressed states.
Keep the work area visually dominant. Theme defaults must yield to the product's
explicitly approved design direction.

Remove fake desktop furniture. A browser tool does not need a Start/home bar,
taskbar, clock, wallpaper, or application exit button. Keep useful app menus,
toolbars, tool palettes, docked panels, and a status line when they help the work.
A status line can explain the next click or a real failure; it need not repeat
the active document name or announce that every idle panel is ready.

Choose density for the task and supported input devices. Inspect the declared
minimum desktop size with long labels and open panels; keep essential actions
reachable without shrinking the entire UI. Let large canvases pan/zoom, keep
inspectors scrollable, and keep dialogs/submenus inside the visible viewport.
Use an intentional narrow-screen layout or honest desktop capability guidance.
Neither a spacious catalog nor a dense editor is a universal layout template.

## Saving and exporting

Customers often understand “Save” as “give me the finished file.” Make both the
editable project and usable output easy to find without teaching internal formats.
When improving an editor with this confusion, the following pattern works:

| Entry point | Behavior |
| --- | --- |
| File → Save | Opens a submenu with the project and supported output formats |
| Toolbar Save… | Opens a focused choice dialog explaining project versus output |
| Visible Export… | Opens the available output choices directly |
| Established save shortcut, such as Ctrl+S | Keeps the direct editable-project save path |
| Frequent domain export, such as STEP | Retains its efficient path when useful |

Use short labels such as “Save project file,” “Save PNG image,” or “Save PDF.”
Explain once: “Project files keep your edits. Exported files work in other apps.”
Adapt that wording to what the product actually preserves. Put explanations beside
choices or below the selector; do not pack long paragraphs into truncated options.
Name the final action accurately; “Continue” fits a choice that opens another
exporter, whereas “Save PNG” fits a direct save. Use an ellipsis for an action that
requires another dialog and a branch indicator for a submenu.

Derive choices from the active workspace's real commands and current readiness.
Offer PDF only if that workspace produces PDF. An unsupported format should not be
advertised; a temporarily unavailable format can be disabled with its prerequisite
explained. Keep menu, toolbar, shortcut, and programmatic dispatch consistent.
Reuse existing exporters through an explicit format/command mapping rather than
guessing from labels or duplicating encoding logic in the shell.

Saving is a state transition, not just a download button:

- Commit and validate pending field edits before capturing project or export data.
  If validation fails, keep the work and show the field error; do not save stale data.
- Re-check the command and active document after that commit or an asynchronous
  readiness change. Never dispatch a removed or newly disabled command.
- Preserve native user activation for file pickers. Do not manufacture a second
  click, save on pointer-down, or bypass cancellation to repair a dropped click.
- Cancel writes nothing and preserves edits. A failed write leaves the document
  unsaved. Mark only the successfully saved revision as saved; later edits remain
  dirty even if an earlier save completes afterward.
- Exporting a flattened image, mesh, movie, or PDF does not save the editable source
  or erase its unsaved indicator. Preserve the existing project and history.
- Distinguish a recovery draft stored on this device from an actual portable file.
  Test native editable reopen and recovery; an autosave label is not evidence.

This is a pattern for document editors, not a requirement to add project saving
to a catalog or a modal to every existing Save command. Preserve established flows
unless the requested change calls for different behavior.

## Menus, focus, and stable interaction

Use native elements where suitable. A custom application menubar needs real focus
management and keyboard behavior, not just menu-shaped boxes or ARIA role names.
Follow the [W3C menu/menubar pattern](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/)
for the chosen structure. Ordinary website navigation does not need app-menu roles.

For a vertical submenu, Right/Enter enters the branch; Left/Escape returns to its
parent. Up/Down navigate that level; Home/End reach its ends when implemented. Tab
leaves and closes the menus. Outside interaction closes them without stealing
focus from the newly chosen control. Disabled actions never execute. Reflect the
expanded, checked, selected, and disabled states accessibly.

Hover and click must cooperate: clicking a submenu parent that hover just opened
should keep the branch usable, not close it before a child can be chosen. Do not
make hover the only way in. Keep the pointer path to the child traversable and
place or flip the submenu so it fits the viewport.

Background status updates must not destroy an open branch or its focused item.
Retain stable control identities when their commands persist; if an item disappears
or becomes unavailable, repair focus and prevent stale dispatch. Apply this to
canvas/tool focus and text selections as well as menus.

Watch the blur-to-click seam: pressing Save can blur an inspector field, commit the
edit, and trigger a render before click arrives. Replacing the pressed button at
that moment drops the action. Preserve the node through ordinary updates and
dispatch exactly once through normal pointer/keyboard events. Test an actual click
immediately after typing; a test that blurs first conceals this failure.

## Direct manipulation and reversible dialogs

Pair dragged numbers with typed fields and consistent units, validation, and
constraints. Make precision possible without dexterity. Keep the domain's expected
zoom, pan, selection, context menu, copy/paste, delete, and undo/redo conventions.
Do not let canvas shortcuts consume keystrokes intended for a text field. Provide
on-screen access for important actions that otherwise need a middle mouse button
or obscure shortcut. Do not add tools outside the authorized feature scope.

Give each tool a recognizable icon, accessible name, shortcut hint, visible active
state, and useful next-action guidance. Previews should be immediate where feasible,
without becoming permanent edits: Enter/OK confirms valid input, Escape/Cancel
restores the previous state, and undo can recover committed edits. Avoid an undo
entry for every transient preview tick. Preserve document selection and restore
focus to a useful place after a dialog or export.

Use visible progress and cancellation for long work. Keep the interface responsive
and preserve the previous valid result when processing fails. Flag a failed CAD
feature or unsupported media capability with a readable reason; do not silently
show an incorrect result or an enabled command that cannot work. Optimizations must
not change the saved output's meaning or hide errors.

## Icons and type

Recognizable silhouettes matter more than novelty. Pencil, brush, eraser, bucket,
eyedropper, stamp, text, marquee, lasso, and shape tools should be distinguishable
at toolbar size. In particular, a Move arrow is not a selection marquee. Use text
for primary actions such as Save/Export; do not make an unfamiliar glyph carry the
whole meaning.

Choose one coherent original or freely licensed family and matching replacements
for gaps. Verify distribution rights, pin the source/version, keep license and
attribution notices, and record which assets were adapted. For offline software,
ship required icons and fonts locally. Avoid emoji whose rendering changes across
platforms, runtime icon CDNs, or unlicensed Microsoft/Adobe bitmaps. Inspiration
from Paint or Photoshop is not permission to redistribute their assets.

For pixel icons, respect the source grid, filled/stroked treatment, optical weight,
and alignment. Prefer native size or clean integer scaling; inspect browser zoom
and device scale rather than assuming pixelated rendering fixes every asset. The
Paint update used filled 24px-grid icons in 32px targets; that is a working example,
not a mandatory size for another family. Keep target size independent from glyph
size and leave enough separation for reliable selection.

Keep readable text, visible focus, and sufficient contrast in normal, hover,
selected, and disabled states. A Tahoma-like system stack can evoke XP without
shipping proprietary font files. Do not turn one product's deliberately crunchy
bitmap text into a rule requiring tiny type throughout the skill pack.

## Verify the customer journey

Select checks that match the change and report their real scope:

| Journey or risk | Useful evidence |
| --- | --- |
| Default workspace and navigation | Fresh load, reopen, switch away/back, and keyboard order match the intended task |
| Latest edit reaches Save/export | Type a value, immediately click each affected entry point, and inspect the resulting file |
| Project versus output | Reopen the native project with edits intact; inspect output content; exporting preserves the project's dirty state |
| Menu and dialog behavior | Hover then click; keyboard traversal; Enter/Escape; outside/Tab; disabled actions; update while a branch is open |
| Precise editing and recovery | Compare typed/dragged values; cancel a preview; undo/redo; restore an interrupted session if recovery is in scope |
| Icons and layout | Inspect screenshots at the minimum supported viewport with a tool active, long labels, panels, menu, and dialog open |
| Capability or output failure | Use an unsupported/unready path, cancel or fail a write, and verify no stale result or false saved state |
| Offline promise | After installation, stop network/server access and cold-start the supported app; exercise required assets and actual outputs |

Inspect file contents as well as names. Pixel-exact output can compare all RGBA
bytes or their hashes; timing-sensitive media needs actual duration/sync checks.
A PDF option's presence does not prove PDF export. Distinguish browser-rendered
print content from an operating system's Save as PDF chooser. Use deterministic
fixtures and explicit workspace selection so a navigation reorder does not silently
redirect a CAD test into Paint. Preserve assertions when repairing test setup.

Record the browser/OS, viewport, commands, and meaningful pass/fail/untested
results. Check deployment separately if the task includes it; build, dry run, upload,
and live operation are different evidence. A visual improvement does not establish
that every editor, platform, offline scenario, or performance target is complete.
Use the [review cases](usability-review-cases.md) when maintaining this guidance.
