# Optional application behavior

Consult only the section for a feature that the user needs or the application already provides. The defaults here describe the bundled [Field Notes demo](../examples/field-notes.html). They add no requirements to a new product.

## Existing Fieldwork shell

Use the [full CSS](../assets/fieldwork.css) in place of the fixed component sheet when integrating a full shell. Check global selectors such as `body`, `button` and `.panel`. Scope them if embedding. Keep the font license. Keep the wallpaper beside this CSS only if using the computer background, or remove its unused URL from the product copy. Map controls to the existing handlers. Avoid replacing a working entry point, importing the note editor's storage keys or creating a second document model.

For a fixed Phthalo browser edge with the full CSS, put `data-edition="standard" data-theme="phthalo" data-strip="off" data-strip-preference="auto"` on the root and use the `.window` top border. No script is needed. Keep the work opaque. Use `.fw-canvas` with 3px gaps only between independent panes.

## Preferences and navigation

Read [appearance.js](../assets/appearance.js) before integrating it. It writes root attributes, stores preferences on the origin and can change the edition query and browser history. If the product needs this runtime, give the root a stable product-specific `data-app` and a `data-window-kind` appropriate to the host. Field Notes uses `page`. Subscribe to `fieldworkappearance` to update visible controls. Preserve unrelated URL parameters, deep links and Back behavior. If the product already owns these responsibilities, integrate the styles into its settings instead.

| Existing preference | Bundled runtime |
| --- | --- |
| Density | `setSize` accepts compact or large. Increase control and row spacing within the same window bounds. |
| Workspace | `setWorkspace` accepts web or computer. `setWallpaper` takes a boolean. The editor's 640px frame belongs to that example. |
| Background | `setPalette` accepts gray, white or vellum. `setTexture` accepts plain, dots or crosses. Keep patterns off fields and documents. |
| Accent | `setTone` accepts phthalo, spruce, pine, ink or oxblood. `setPopup` accepts gray or accent. |
| Layout | `setDevice` accepts auto, desktop or mobile. Read the resolved `layout` and use responsive CSS for the actual form factor. |
| Title | `setStrip` accepts auto or a boolean. A browser page normally shows the thin edge. |
| Edition | `setEdition` accepts standard or heraldic. Keep any existing switch on the same document. |

Use a native dialog close action for dialogs. Give it a visible focus state and an accessible name. Restore focus on Escape. For a real native host, bind `data-host-close` only if the trusted wrapper can supply `window.FieldworkHost.closeWindow()`. An embedded workspace needs a way to return to the same work after closing.

## Heraldry and pointers

Load [heraldry.css](../assets/heraldry.css) after product styles with its sibling artwork. Check selectors against the actual markup. For a fixed Heraldry treatment set `data-edition="heraldic"`. Shields identify pane roles beside text. Use the hatched artwork for large monochrome plates. When switching is part of the product, use native buttons with `data-edition-choice` and `aria-pressed`.

The [current upstream pointer styles](https://github.com/goosnav/goosnav-labs-design/blob/8330b33904d607276355c4fdfe6592feedad1580/public/cursors.css) use Classic and System. The older bundled demo uses Red triangle, Register and System. Keep CSS, artwork and runtime from one version. Default to platform pointers when the task has no custom pointer requirement. Preserve native editing, resizing, touch and forced-color behavior.

## Verify only supported behavior

Exercise the task before and after each supported change. Preserve the last edit, selection, focus and scroll. Try reload, unavailable storage, keyboard operation, phone width and return from a detail panel. Check actual output and recovery. For appearance work, confirm that switching a backdrop leaves the document's pixels unchanged. A control missing from the customer's brief and product is no reason to add it for this check.
