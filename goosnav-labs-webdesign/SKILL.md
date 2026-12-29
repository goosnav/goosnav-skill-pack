---
name: goosnav-labs-webdesign
description: Design or restyle Goosnav Labs websites and tools using the Fieldwork visual language. Use for new Labs tools, goosnav-labs-design, design-ref.goosnav.com, Fieldwork (formerly goosnav-fieldwork), Heraldry or a visual sibling of Photo Explorer or Field Notes. Preserve an existing editorial paper-and-ink identity unless asked to change it.
---

# Goosnav Labs Web Design

**Get the features from the customer and the visual language from the guide.** A request to look like [Goosnav Labs](https://github.com/goosnav/goosnav-labs-design/tree/8330b33904d607276355c4fdfe6592feedad1580) specifies typography, color, surfaces, controls and interaction states. Photo Explorer, the guide and Field Notes each solve a different problem. Their feature lists belong to those products.

## Design the task before looking at full screens

1. Use real content. Follow the current path if one exists. Name what the person brings, what they do most and what they leave with. Identify the likely mistake and how they recover. Preserve working URLs, data, edits, keyboard paths and accessibility.
2. Sketch that path in plain controls, without the reference open. Give the most space to the object the person reads, edits or compares. For a restyle, start from the existing useful structure. A visitor reading a test result may need only a page with one link.
3. For each proposed pane, command or setting, **remove it mentally**. What concrete action, decision or recovery becomes difficult? If none, leave it out. If a control exists solely to demonstrate the style system, omit it. Preserve requested and established functionality. Keep these decisions in working notes.
4. Now apply the visual rules below. Check a comparable component in the [design guide](https://design-ref.goosnav.com/guide) or [shared CSS](assets/fieldwork.css) when uncertain. Start from the target markup. Opening a finished demo first and renaming its nouns tends to preserve its assumptions.

## Carry the look with few parts

For a fixed appearance, copy [labs.css](assets/labs.css) and its sibling `fonts/` including the [license](assets/fonts/LICENSE.txt). Apply `class="labs"` to the product surface. This scoped stylesheet supplies type, colors, controls and states. The layout belongs to the product. Keep the existing stack. If the project already has equivalent tokens and controls, adapt those directly.

- **Type.** Use Fieldwork Screen regular and bold. Start at 12px on a 16px line for desktop controls. Set short section labels in regular uppercase on solid gray with `.fw-heading`. A major title can use 24px when it helps orientation. Use normal case for content. Check legibility, line length, zoom and missing glyphs.
- **Surfaces.** Use ink `#202020`, paper `#fafafa`, chrome `#e8e8e8` and thin rules `#aaa`. A narrow Phthalo green `#145a42` edge can identify a browser page without a title bar. Let content supply most of the color. Keep fields, text and padding on opaque surfaces. Use solid dividers within one task. Reserve 3px seams for genuinely different jobs.
- **Actions.** Use native links for destinations, buttons for operations and inset fields for edits. Use square edges, shallow relief and neutral emphasis on the primary button. Select individual illustrated icons in their original colors only where they help recognition. Retain clear labels for ambiguous outcomes. Underline current navigation. Distinguish selection from visible keyboard focus and expose both semantically.

## Let needs change the layout

| Task evidence | Design consequence |
| --- | --- |
| Read or download a public resource | Put the material first. Use scrolling, deep links, Back and a direct download. A single resource needs no catalog. |
| Convert one file | Keep input, necessary choices, result and recovery together. Give the person one obvious way to get the output. A button can work without a toolbar. |
| Compare records without losing place | Show the relevant values side by side. Add an inspector only for details needed during selection. Add a tree only for meaningful groups people traverse. |
| Repeated editing with many operations | Give the work the remaining space. Put frequent commands within reach. Group the rest only when there are enough to search. Share handlers across menus and shortcuts. Show real save or recovery state where it matters. |

A single job does not imply File/Edit/View/Help menus, a status bar, a sample library, a window switcher, wallpaper, a simulated desktop, device preview, custom cursors or appearance controls. Add those only for an explicit request or demonstrated workflow. A close button needs a real destination and safe recovery.

For **Heraldry**, put the quill beside work, the chevron beside navigation and the star beside inspection. Use only existing roles. A request for one edition can ship as one fixed edition. For a product that actually uses the full shell or preferences, read [application integration](references/window.md).

## Check both the task and the family

- Use the actual entry point with populated content, keyboard and pointer. Exercise the main action, one failure and recovery. Inspect the download, destination or reopened artifact. Check font requests, labels and focus.
- At phone width, keep the main object and action reachable. Use 44px touch targets and at least 16px editable text. Check long labels, custom targets and navigation links separately. Preserve selection, draft, scroll and focus when collapsing panes.
- Cover the name, logo and imagery. The type, edges, controls and states should still belong to Labs. Then hide the styling. The remaining structure should explain this particular task. Remove inherited sample records, filenames, storage keys, routes, scripts and controls that fail that test.
- Report the product-specific choices and any untested behavior. See [comparison and review cases](references/review-cases.md) for the two complete specimens and source versions.
