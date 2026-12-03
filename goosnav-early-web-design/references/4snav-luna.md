# The 4snav Comics XP interface

Use this recipe when the request names 4snav, Goosnav Comics Windows XP, or the blue imageboard look. For another product, keep its own mark, content, destinations and verbs. These values reconstruct a specific implementation. Increase type or target size when content and input devices need more room.

![Desktop homepage at 980 CSS pixels wide](4snav-desktop.png)

![Same feed at 390 CSS pixels wide](4snav-phone.png)

Both captures use the real 4snav shell at revision d5013d3 with fictional local posts, counts and a fixture canvas preview. Compare the overall proportions first, then inspect each control at its native size. The working surface is white. The strongest color occupies a thin band above it and a narrow rail beside it.

## Build the desktop shell from the outside in

| Piece | Source measurements and construction |
| --- | --- |
| Title strip | Full width, minimum 30px high. Vertical gradient from #2c80f7 to #0a5ae6 at 18%, hold through 72%, finish at #0848d4. Add a 1px #0831a8 bottom edge. Put the supplied clover and **4snav** on the left. Put actual destinations at the right, with a 3px gap. Use the pixel storefront, goose head and palette for Shop, Canvas and Paint. Name each destination once. |
| Frame | Use #ece9d8 for the surrounding face, then a white window inset 6px from the edge, capped at 1320px. A 1px #716f64 top/left edge and white bottom/right edge give it depth. Inside, use a 156px rail and a flexible main column with a zero minimum width. Start content 16px down and 18px in. |
| Rail | Blue gradient #7ba2e7 to #6375d6. Four working navigation controls in reading order: home, shuffle, back, forward. Use gray disabled arrows when history is exhausted. Group underlined board links on #d6dff7 with a light task header. An actual linked Canvas preview earns its space here. Omit a second brand stamp. |
| Typography | Use the project’s licensed Pixel Tahoma in the chrome, with Tahoma, Verdana and sans-serif fallbacks. Source desktop labels and metadata are 11px. Use Times New Roman or Times for reading, around 16px body and 18px bold linked subjects. A 24px thread heading can orient a detail page. Underline links in #0033a0 and distinguish visited links (#59338b). |
| Buttons and fields | Share a 28px desktop control height. Use a 1px #003c74 outline, 3px corners, a white-to-warm-gray face and a shallow lower edge. Reverse the bevel on press. Use #7f9db9 around white editable fields. Keep visible keyboard focus and a distinct selected state. Inspect 16–18px action glyphs at native scale. |

For a new shell, use the [scoped Luna stylesheet](../assets/4snav-luna.css). Put `luna-app` on the enclosing element, `luna-titlebar` on its header and `luna-window` on the two-column region containing `luna-rail` and `luna-content`. In a `luna-tools` row, use `luna-button` on real commands, `luna-field` on inputs and `luna-trailing` on the right-side group. The starter uses scalable labels and system font fallbacks. Use the target project’s licensed fonts and actual navigation. For an existing UI, map these roles onto its components.

## Establish reading and acting order

Start the homepage with **+ New thread** at left and a sort selector at right. It applies the chosen order directly. A large “Threads” title, a separate “Sort” caption and a Go button would delay the first item. Give the selector an accessible name. Open the board composer from the same compact action. Expand to a full editing surface when there is something to write.

Lay feed rows on two columns. Give an image an 88 × 72px well with a 1px neutral border and contained artwork. Leave 12px between well and text. Align the avatar, handle, flag and time at their centers on one wrapping byline. Follow with the linked subject and excerpt. Give the row 16px vertical padding and divide rows with a single pale rule. Keeping boxes around media and controls gives the eye landmarks without boxing every paragraph.

Span the footer across both columns. Put views then replies at lower left, with the board link just beneath. Put actions at lower right, separated from the excerpt. Vote counts already live in the thumb buttons. Use a bubble for Reply, a floppy disk for Save and a share glyph for Share. Keep “Reply” when space and recognition warrant it. In the actual thread, keep the byline and post number at top, then group the actions and counts along the lower edge. Put Report and Delete in the secondary text row. The subject still identifies the page after following a deep link.

## Recompose the phone layout

At the source’s 520px breakpoint the frame becomes a single column. The rail changes to a pale blue strip. Stack two flex pairs on the left: home/shuffle above back/forward. Keep each history target around 36px square. Put the board links alongside at natural widths, with a short slug for each and wrapping **between** names. Equal-width columns caused long or bold selected names to collide. Keep accessible full names. Hide the rail preview and retain the named Canvas shortcut in the top strip. Put privacy, posting help and moderation in the footer.

Use a shared 40px toolbar height on phones, 4px between related actions and about 8px between groups. Reduce the thumbnail column to 64px with a 58px well and an 8px gap. Keep the footer independent of the thumbnail width. When a large count or translation runs out of room, wrap an intact action group. Check 320px, 390px, a desktop width and enlarged type with real long labels. A thin phone screen still needs a readable focus outline, an identifiable selected board and room to tap.

## Continue the language past the homepage

For image creation, reuse the blue title strip, neutral toolbox, inset white canvas and original pixel tools inside a real modal dialog. Put creation beside file selection. Attach through the ordinary preview flow. Cancel returns to the draft. An icon can open a picker while named choices resolve ambiguity inside it. For saving, the floppy disk reveals *Single post* and *Full thread*. Carry the product identifier into the export’s top blue bar and frame its content. Use the image area for the artifact itself.

For visual review open a populated feed, a board, a deep-linked thread, its composer or picker, and a saved post. Compare what moved between widths, the first task above the fold, outlines of adjacent controls and the order of author, content, metrics and actions. Click through, tab through, cancel and reopen. A visually correct drawing window that loses the draft is a failed implementation.

Source files at the design revision: [shell](https://github.com/goosnav/4snav/blob/d5013d39fa5014a32159b7525b3ce4267879e35f/public/index.html), [styles](https://github.com/goosnav/4snav/blob/d5013d39fa5014a32159b7525b3ce4267879e35f/public/style.css), [views](https://github.com/goosnav/4snav/blob/d5013d39fa5014a32159b7525b3ce4267879e35f/public/views.js), [export](https://github.com/goosnav/4snav/blob/d5013d39fa5014a32159b7525b3ce4267879e35f/public/export-png.js).
