---
name: goosnav-fieldwork
description: Design or implement websites and apps in the Goosnav Labs Fieldwork family. Use when the user points to goosnav-labs-design or design-ref.goosnav.com, asks for Fieldwork or Heraldry, wants a sibling of Photo Explorer or Field Notes, or requests a new Labs software tool. Adapt the shared type, surfaces, controls and behavior to the actual product.
---

# Goosnav Labs Fieldwork

Make the product recognizable by its typography, surfaces, controls and behavior, even with the logo covered. Let the work determine the shape of the screen.

Use this family for an explicit [goosnav-labs-design](https://github.com/goosnav/goosnav-labs-design/tree/7ba56128ab8c4bddb38979d200ebc9613b42ed35) request, including a public website. The pack's separate `goosnav-web-design` covers editorial Labs work in the paper-and-ink style. Preserve an established identity unless the brief calls for changing it. A general request to make something elegant leaves the product's visual identity intact.

## Start with the real task

Inspect the current product, instructions, assets, routes and states. Follow one ordinary journey. Name the thing the person came for, the action they take most, and the result they keep. Preserve existing data, shortcuts, URLs, accessibility and working flows. When asked to build, implement and exercise that journey in the project's stack.

Look at the [Field Notes editor](assets/index.html) and [Pattern Archive website](examples/patterns/index.html) at their rendered size. Compare the [shared CSS](assets/fieldwork.css) with the product-specific layout in each page. The upstream [Photo Explorer](https://design-ref.goosnav.com/) and [interactive guide](https://design-ref.goosnav.com/guide) show browsing and reference reading. The two bundled examples work offline. If rendering is unavailable, inspect their source and disclose the missing visual check.

In working notes, choose the closest example and identify one thing the new product should do differently. For each pane or command, name the user action that needs it. Omit anything whose only purpose is to look like the reference.

| What the person does | Composition that earns its space |
| --- | --- |
| Reads, compares or downloads from a public site | Use natural page scrolling, real links, a compact masthead, ruled sections and the actual material up front. Give each item its relevant action. Keep direct URLs and browser navigation. |
| Converts a file, fills a form or edits one document | Start with one continuous surface. Put inputs next to the result and group common actions within reach. A single useful command can stand on its own. |
| Browses a collection and acts on the selection | Add navigation only when there are meaningful groups. Add an inspector when people need details while comparing items. A small collection can stay a single list. |
| Works repeatedly with many commands | Give the canvas or document the remaining viewport. Put frequent actions above it. Group less frequent commands into meaningful menus. Menu and toolbar versions share handlers. Use a status line for real progress, save state or recovery. |

A page can link into a tool in the same family. Keep the type, controls and states consistent across that transition. Let the page scroll and the workbench manage its working area. Avoid a generic landing hero, a wall of feature cards, or a compulsory three-pane template.

## Carry the family through the details

- **Type.** Use the bundled Fieldwork Screen regular and bold faces with their [license](assets/fonts/LICENSE.txt). Start at 12px/16px for desktop chrome. Use regular uppercase on solid gray for short pane labels (`.fw-heading`), 24px for a major title when useful, and normal case for reading and data. Give longer text a comfortable measure. Check zoom, glyph coverage and fallbacks.
- **Surfaces.** Use the shared `--chrome`, `--paper`, `--ink`, `--line` and `--fw-rail` tokens. Keep corners square, borders thin, controls shallowly raised and editable fields inset. Use the neutral primary button treatment. The standard Phthalo accent marks the top edge. Let the product's photos, diagrams, documents or results supply most of the color.
- **Grouping.** A 3px gap in `.fw-canvas` reveals the backdrop where the job changes, such as collection to inspector. Within a single job keep the title, fields, body and padding opaque and connected by solid rules. Never texture text, inputs or a reading surface. A border on every paragraph obscures these relationships.
- **Commands.** Use native links for destinations and buttons for actions. Use the bundled illustrated icons in color at small sizes, where they clarify intent. Keep distinguishing words for ambiguous outcomes. Underline current navigation, show selection separately from keyboard focus, and pair each with its semantic state. Replace explanations of obvious controls with better placement. Preserve essential limits, errors and disclosures.
- **Identity.** Use the target's name, mark, content and verbs. Remove all inherited demo commands, sample records, titles, draft keys and download names. A real product detail, such as a tile shown once beside its repeat, does more than a row of decorative badges.

## Choose how much of the shell belongs

A static page can use the stylesheet, local fonts and selected icons with ordinary HTML. Keep the existing framework and scope global CSS when embedding. Keep referenced relative asset paths intact. The [site example](examples/patterns/index.html) uses a fixed standard appearance with no preference runtime. Its pattern art is content.

For a full tool or existing Fieldwork shell, follow the [application and appearance reference](references/window.md). Preserve supported preferences and one live document across changes. Add density, desktop framing, wallpaper, custom cursors or appearance controls when requested or useful to the product. A public page needs no File menu, simulated desktop, edition picker or fake close button. A browser page normally has a thin accent edge. Show a close action only for something it can actually dismiss, with a way back to the work.

Use standard Fieldwork by default. For Heraldry, pair the quill with the working area, chevron with navigation and star with inspection, each beside its label. Use only the roles present. Keep reading areas quiet. Check the selectors in [heraldry.css](assets/heraldry.css) against the new markup. Shield artwork identifies roles and never stands in for commands.

## Check the result beside the reference

1. Compare populated desktop and phone views with the closest example. Cover names, marks and distinctive pictures. The top treatment, type rhythm, pane edges, buttons and selection should still feel related. If only the green line matches, revisit the components. If only the nouns changed, revisit the layout.
2. At phone width, keep the primary object and action reachable. Collapse secondary panes into a picker or a detail view with a clear return path. Preserve selection, scroll, draft and focus. Allow long labels to wrap. Check 44px touch targets and at least 16px editable text. The shared CSS alone does not supply every mobile rule.
3. Follow the real path with pointer and keyboard. Check focus, current and disabled states, navigation, cancellation and one relevant failure. Verify the actual destination, downloaded file or reopened work. Check font and icon requests and watch for leaked demo controls. Test applicable appearance changes without losing work.
4. Report the product-specific choices, what worked and any untested states. Keep that rationale out of the interface. For skill maintenance use the [adaptation cases](references/review-cases.md).
