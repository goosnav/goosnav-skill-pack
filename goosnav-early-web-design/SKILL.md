---
name: goosnav-early-web-design
description: "Design or refine Goosnav websites and software with early-internet character and modern usability: the Goosnav Comics Windows XP / 4snav look, XP-inspired creative workbenches, early media libraries, or search-led catalogs. Use for requested Goosnav retro-web, Y2K, early YouTube/eBay/Amazon-inspired interfaces, including tool layout, Save/export discovery, and recognizable icons. Keep the customer's work ahead of the theme. Select this for an early-web aesthetic, not merely because a task mentions Goosnav."
---

# Goosnav Early Web Design

Build a useful modern interface whose organization recalls the early web. Preserve
Goosnav's editorial precision, honest controls, plain language, and serious execution.
Make the nostalgia visible in useful structure and affordances. A convincing theme
is unfinished until a customer can complete the work and obtain the result.

## Establish the direction

1. Read the project's instructions, existing screens, components, routes, and styles.
2. Describe one customer journey: starting material, main task, editable state, and
   finished result. Identify the next action and where a new user would look for it.
3. Choose **one dominant family** from the table below; state the choice briefly.
4. Keep working flows, contracts, data, and established brand assets intact. Apply
   the requested changes without expanding the product's feature list.
5. Implement one representative screen and its states before extending the system.
6. Check the journey with real input and output, pointer and keyboard use, the
   supported viewport sizes, and rendered output. A screenshot alone is not proof.

| Family | Use for | Structural cues |
| --- | --- | --- |
| Comics XP / 4snav | Community feeds, boards, post composers | Thin Luna title strip, blue task rail, compact tool row, white serif reading surface, pixel action icons |
| XP workbench | Editors, batch jobs, local tools | One titled work area, grouped task controls, inset fields, restrained bevels, explicit progress and result areas |
| Early media library | Comics, videos, archives | Content-first player or preview, thumbnail-and-metadata rows, clear browsing and pagination, adjacent related items |
| Search-led catalog | Software libraries, products, research tools | Persistent search, category rail, count and sort toolbar, compact comparable rows, clear detail and action areas |

For **Windows XP like 4snav**, start with the [4snav Luna recipe and desktop/phone captures](references/4snav-luna.md). Use its dimensions, control roles and responsive transformations in place of the generic catalog defaults below. Retain an established Comics XP identity when the request is simply “improve the design.” For a broader simplification pass, the independently installable `goosnav-elegant-interaction` skill covers the tradeoffs behind removing titles, labels and steps.

Use a second family only for a specific functional need. Do not combine a taskbar,
fake desktop, auction catalog, video portal, and storefront into one screen.
Read [pattern recipes](references/pattern-recipes.md) for component-level decisions.
For editors or other stateful tools, also read
[application usability](references/application-usability.md) before changing their
shell, commands, menus, dialogs, icons, or saving flows. Catalog-only work does not
need editor controls or project formats.

## Keep the Goosnav foundation

- Start with white paper, black ink, rules, aligned edges, and a clear reading order.
- Default to `Helvetica Neue, Helvetica, Arial, sans-serif` for interface text and
  headings. An expressly chosen XP workbench may use a readable Tahoma-style system
  stack. Preserve the product's established direction instead of making every
  early-web screen look like the catalog specimen.
- Use `Times New Roman, Times, serif` for a short editorial introduction or long-form
  reading; keep form labels, navigation, tables, and dense metadata in the UI face.
- Retain an existing licensed Eurostile/approved Labs display face if the project
  already uses it. Do not fetch or bundle proprietary fonts to imitate an era.
- Use a centered frame near 1100px for a catalog; let working tools use more width
  when their content needs it. Limit reading prose to about 68 characters per line.
- Use a coherent spacing scale: 0.5, 1, 1.75, and 3rem, with smaller internal gaps
  only where needed. Let density come from organization rather than tiny type.
- Use 1px structural rules, square panels, and at most 2-4px control corners.
- Keep the interface calm enough that the actual work supplies its personality.

## Keep the task ahead of the chrome

Design an application that runs inside the browser. Do not add a fake Start/home
bar, OS taskbar, desktop wallpaper, clock, resize grip, or window minimize/maximize/
exit controls. The browser owns its window. A real document tab or dismissible
dialog may have a close control because it closes something inside the app.

Retro character does not require more labels. In working tools, name the active object once.
Remove repeated titlebars, breadcrumbs, “Your…” headings, process narration, and permanent
success panels when the result already shows completion. Keep controls and useful data in the
first viewport. Put optional help in a disclosure; retain errors, required constraints, sample
labels, and accessible names. Remove text that does not change a decision or action.

For a creative suite, use one consistent shell: workspace navigation, relevant
menus and tools, a stable canvas, and contextual panels. Order workspaces and choose
the initial view around the common first task; engineering priority does not decide
navigation order. Preserve a reopened document's workspace and ongoing work when
switching. Keyboard order must follow the visible order.

Expose the finished result where customers expect it. When people confuse Save
with Export, put editable project and supported output choices together: File →
Save can open a submenu; a toolbar Save button can open a choice dialog. Keep
Export visible and preserve established direct shortcuts. Label formats explicitly
and explain the project/output distinction once. Use the detailed
[saving recipe](references/application-usability.md#saving-and-exporting) rather
than offering formats the application cannot produce.

When feedback says the retro design is clumsy, fix hierarchy, affordances, icons,
or behavior within the requested direction. Do not silently replace it with a
generic dark studio, card dashboard, or unrelated modern theme.

## Apply color deliberately

Use blue for links, selected controls, and the principal action by default. Use red
for errors or destructive actions; use yellow for a local notice or important
annotation with dark text. A branded title stripe may repeat the active accent.

Keep most of the surface neutral. Do not color every section, metric, or button.
Use text, icons, borders, or position alongside color so meaning survives grayscale.
Distinguish product-identifying colors from status colors; never imply that a red
book cover is an error. Reserve strong primary fills for small, purposeful regions.

Use the starter tokens in [assets/early-web.css](assets/early-web.css). Treat these
as software defaults for this requested variant, not historical brand law. Override
the scoped `--gew-*` variables when an existing product palette has priority.

## Refine the early-web cues

- Make titlebars describe real work areas. Keep them short and visually subordinate
  to the content. Do not add decorative minimize, maximize, or close controls.
- Give buttons shallow raised edges and a pressed state. Use inset borders for
  editable fields; make affordances consistent rather than photorealistic.
- Use a restrained blue title gradient or neutral control gradient where helpful;
  keep content backgrounds flat. Avoid glass, bloom, scanlines, and bevels everywhere.
- Use underlined text links with a distinct visited state in browsable archives.
- Put useful metadata beside the object: name, type, version or date when real,
  relevant properties, and the next action. Do not fabricate popularity or reviews.
- Prefer list rows when people compare items. Use a gallery only when images do the
  comparison work. Include sort and result count when a collection warrants them.
- Use real tabs only for peer views. Implement their keyboard model; otherwise use
  ordinary links or pressed-state filter buttons with honest semantics.
- Use real product media or simple geometric diagrams. Do not invent canonical
  Goosnav comic drawings, goose mascots, or borrowed corporate logos.
- Choose familiar tool silhouettes before decorative cleverness. Use one coherent,
  appropriately licensed icon family; keep adjacent tools distinguishable and
  inspect them at their actual size. Preserve licenses and source provenance, and
  bundle required assets locally for offline products. Read the
  [icon guidance](references/application-usability.md#icons-and-type) for pixel art.

## Maintain modern behavior

- Prefer 44px targets for primary actions and touch use; keep readable body text
  around 16px and secondary text around 14px. Dense desktop tool palettes can use
  smaller, well-spaced targets when the product needs them; do not confuse glyph
  size with hit area. Check the [target-size guidance](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)
  and verify focus, zoom, and legibility. Historical pixel size is not a mandate.
- Give every input a persistent label. Use native buttons, links, forms, headings,
  lists, and details where they solve the task; add ARIA only when necessary.
- Supply visible focus, keyboard completion of the main task, and visible selection.
- Meet at least 4.5:1 contrast for ordinary text and 3:1 for large text and essential
  component boundaries. Check actual pairs, including gradients and hover states.
- Reflow catalog sidebars above results or into an explicit disclosure at narrow
  widths. Stack row actions without changing logical reading order; avoid page
  overflow at 320px. For desktop workbenches, honor the declared minimum viewport
  and make smaller-screen limits clear rather than pretending a full editor works
  on a phone. In either case retain controls and readable text at 200 percent zoom.
- Preserve useful content while loading where possible. Mark the busy region and
  announce the result, not each transient keystroke. Prevent duplicate submissions.
- Explain empty states in terms of the current search or missing input; provide a
  useful reset or next step. Show a specific error and a functional retry path.
- Keep disabled controls visibly different and explain the prerequisite nearby.
- Respect reduced motion; avoid forced intros, blinking labels, autoplay audio,
  draggable windows, or ornamental status displays. Use a tool cursor only when it
  conveys a real editing mode; preserve recognizable pointer, text, and resize cues.
- Make drag-set values typeable, preview reversible changes, and provide reliable
  confirm/cancel and undo paths. Keep menu focus, active controls, and document
  state stable through updates; saving must include the last pending field edit.

## Respect the Comics boundary

For a Comics application, retain its approved software shell and marks. For Labs/general software, use the selected early-web family within that product’s identity. Preserve
canonical Comics artwork in black and white; do not recolor it to match the chrome.
Keep assigned artifact colors intact. Treat GOOSCORP as a fictional organization,
never the company's voice, and do not derive a goose mascot from the Goosnav name.

Use concise, literal product copy. Humor may sit in the contents or premise; keep
labels, prices, navigation, error recovery, and checkout unambiguous. Do not import
Comics-only rules such as facelessness or analog authorship into software engineering.
Read [source and scope notes](references/source-and-scope.md) when changing branding.

## Use the specimen

Open [assets/catalog.html](assets/catalog.html) with its adjacent stylesheet. Use it
as a component specimen: search, categories, sorting, saved items, inline details,
example JSON downloads, and loading/error recovery all operate locally. Every entry
is labeled example content. The page has no external dependencies or font downloads.

Copy only relevant components into the existing application. Preserve the `.gn-web`
scope or adapt it to the project's component system; do not paste a global reset over
an established app. Replace the specimen's sample data and demonstration controls
with the project's actual states. Do not ship the fixture catalog as real inventory.

## Finish the work

Verify the flows relevant to the screen. For catalogs, combine search/filter/sort,
empty results, details, retries, disabled states, and the primary action. For tools,
create or edit something, save the last edit, reopen it, and inspect the actual
export. Exercise cancel, keyboard paths, and unavailable capabilities. Inspect the
declared minimum viewport, applicable narrow layout, text zoom, and focus states.
Use the project's meaningful checks; do not require a new framework or redesign
working architecture just to apply the theme.

Report what works, what failed, and what was not tested with the actual environment
and evidence. A green build is not proof of browser usability, deployed success,
native OS dialogs, or product acceptance. Do not certify untested platforms or
unfinished editor features. Follow existing authorization for delivery; this skill
does not add a new approval gate to work the user has already requested.

For skill maintenance, run `python3 scripts/validate_skill.py` from this folder and
the pack's validation command. Use the
[behavior review cases](references/usability-review-cases.md) to assess whether
revisions guide sensible decisions; structural validation alone cannot prove that.
Follow the repository's delivery instructions.
