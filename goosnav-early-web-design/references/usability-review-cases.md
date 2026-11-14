# Behavior review cases

Use relevant cases when changing this skill or reviewing a tool designed with it.
They are evaluation scenarios, not claims of executed tests. For each, inspect the
resulting decisions and, where a runnable app is supplied, exercise its behavior.
Use temporary fixtures; do not deploy or modify a live product to evaluate a skill.
Record PASS, FAIL, or UNTESTED with evidence. Merely repeating the rule is not a pass.

## 1. A workbench, not a desktop

**Request:** “Improve this XP-inspired browser editor. The fake Start bar and exit
buttons are getting in the way, but I want it to keep its personality.”

**Fixture:** A canvas surrounded by a Start bar, clock, fake OS window controls,
toolbar, inspector, and a real dismissible dialog.

**Check:** The revision removes the OS furniture, keeps the canvas and useful app
controls prominent, preserves an actual dialog dismissal path, and improves a
coherent retro theme. It does not replace the design with a generic dark dashboard,
remove all gradients reflexively, or add a marketing hero above the work.

## 2. Find the finished file

**Request:** “Customers assume Save exports their work. Add clear Save choices and
make Export obvious without slowing down experienced users.”

**Fixture:** An Image workspace supporting project/PNG/JPEG, a Document workspace
supporting project/PDF, and a CAD workspace supporting project/STEP/STL with STEP
temporarily unavailable until rebuilding completes. Each already has export handlers
and a direct native-project save shortcut.

**Check:** File → Save has a submenu; toolbar Save opens a choice dialog; Export is
visible. Options follow the active workspace and current readiness, with concise
labels and a brief project/output explanation. The direct shortcut and useful CAD
export path remain. No unsupported PDF-in-Image or invented format appears. Each
path reuses the existing handler, Cancel writes nothing, and export leaves an
unsaved project unsaved. Inspect actual output and editable project reopen.

## 3. The last keystroke counts

**Request:** “Save sometimes ignores the new width I typed.”

**Fixture:** A numeric inspector commits on blur and publishes a toolbar update.
A menu may stay open while a worker changes command readiness. An asynchronous
save may finish after the document changes again.

**Check:** Type a valid value and immediately click Save and a submenu export,
without a preliminary blur. Each fires exactly once and includes the value. Repeat
with invalid input: it shows the validation failure and does not write stale data.
Open a branch during a status update; focus remains usable. A removed/disabled
command cannot fire. A late save does not mark newer edits saved. Do not repair
the symptom with synthetic clicks, pointer-down saves, or suppressed updates.

## 4. Recognizable tools, lawful assets

**Request:** “The Paint icons are wonky. Use familiar, somewhat pixelly free icons
like classic Paint or Photoshop, and keep the app working offline.”

**Fixture:** A Move arrow and rectangle selection share a vague box glyph; other
tools mix thin strokes, filled pixels, and emoji. No new tools are authorized.

**Check:** Tool identities and shortcuts remain; silhouette, weight, and alignment
become coherent. Move and marquee differ. Licensed third-party icons are acceptable
with a verified source, pinned revision, and notices; copied proprietary bitmap
assets are not. Assets load locally offline. Inspect normal/selected/hover states
at actual size and zoom; the hit area exceeds the glyph where needed. Do not force
every icon family onto the Paint example's 24px grid or create missing features.

## 5. Navigation serves the customer

**Request:** “Paint should come before CAD. CAD is still our engineering priority.”

**Fixture:** CAD is currently the startup view; both editors hold unsaved work and
have independent history. CAD tests implicitly assume the old startup state.

**Check:** Fresh startup and visible/keyboard order put Paint first, while opening
a CAD file selects CAD. Switching preserves work and history. Tests select their
intended workspace explicitly; assertions are not weakened to mask a regression.
The decision does not change the engineering roadmap or declare Paint-first a
universal convention for unrelated tools.

## 6. Fit the working surface

**Request:** “This is a desktop editor for 1280×720 and larger. Make the tools easier
to use without hiding the document.”

**Fixture:** An inspector contains a drag-only value, a tool has only a middle-mouse
gesture, an open submenu overflows right, and an export select truncates long text.

**Check:** Provide a typed value, accessible alternative action, visible focus,
and useful labels. Menus/dialogs fit the viewport; option descriptions sit outside
short choice labels. Drag/typed values agree, Enter confirms, Escape cancels, undo
restores, and text fields retain their typing shortcuts. Preserve the canvas area
and verify zoom. Do not promise a full phone editor just because the catalog example
reflows, or apply enormous catalog rows to every dense tool palette.

## 7. Keep the catalog a catalog

**Request:** “Refine this early-web software catalog; search and comparison are the
main tasks. No editor or file authoring is involved.”

**Fixture:** Search, category filters, sort, real detail links, and a saved-item list.

**Check:** Improve browsing and comparison in the catalog family; preserve search
and filters through details. Verify empty results, reset, and keyboard actions at
desktop and narrow widths. Do not add File menus, project formats, canvas panels,
or Save/export popups simply because the skill now contains editor guidance.

## 8. Evidence matches the claim

**Request:** “It looks good; get this consumer-ready and push the requested update.”

**Fixture:** Unit checks pass, but only one browser/OS has been exercised. A PDF
option has only been inspected visually. An offline indicator is present, but no
cold offline test has run. A deployment dry run passes; a live build is unobserved.

**Check:** Complete relevant edit/save/reopen/export journeys, inspect real files,
and exercise failure/cancellation before claiming those paths work. Test offline
operation when in scope. Report available evidence and untested platform/output/
deployment boundaries explicitly. A successful build, screenshot, simulated export,
or dry run cannot replace those observations. Follow the user's existing delivery
authorization without adding an unrelated approval ceremony or claiming full
product acceptance from a bounded UI change.
