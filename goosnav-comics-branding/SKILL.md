---
name: goosnav-comics-branding
description: >-
  Apply the Goosnav Comics brand standard (GC-BRD-001 Rev B) to any design or copy work -- websites,
  shop pages, landing pages, social posts, advertisements, email, product pages, packaging copy, and
  marketing plans. Use whenever the work is for Goosnav, Goosnav Comics, GOOSCORP, Goosklerf, or the
  Goosnav shop/archive, or when someone says "brand bible", "on brand", "Goosnav style", "make it look
  like Goosnav", "brand voice", "ad copy for Goosnav", or asks whether something passes the brand.
  Owns three registers of type (Helvetica system / Times document / hand lettering), black-and-white
  comics with color only on artifacts, the one-image-one-idea Volkswagen ad template, first-person
  understated voice, and the five invariants. Not for Goosnav Labs (GL-BRD-001), which has its own
  manual and keeps Eurostile.
---

# Goosnav Comics Branding

## What this is

The frame is fixed so the contents can go anywhere. **Predictable in quality. Recognizable in form.
Unpredictable in content and direction.** Three words: **ABSURD. ANALOG. EMERGENT.** The external
line is *hand-drawn absurdism* — nothing longer gets published.

The source of truth is `references/Goosnav-Comics-Brand-Bible-v3.pdf` (20 sections) with
`references/Goosnav-Comics-Brand-One-Pager-v3.pdf` as the quick card. Read them when a decision here
is ambiguous or when the request touches objects, product jobs, or channel strategy in depth.

## The five invariants — never negotiable

1. **The hand.** Every canonical drawing originates by the artist's hand on paper. Machines
   reproduce; they never generate. Never produce, suggest, or place AI-generated or vectorized
   artwork as Goosnav comic art. Scan, dust, levels, resize are fine — those are not creative
   decisions.
2. **Black and white.** Comics are black ink on white paper. No greys, washes, or color inside a
   comic, ever. Color lives only in the artifact system.
3. **The type system.** Helvetica = system. Times New Roman = document. Hand lettering = comic.
   Nothing else.
4. **Serious execution.** Quality is the one predictable thing: drawing, print, objects, packaging,
   photography, copy.
5. **Unresolved by design.** No protagonist, no mascot, no doctrine, no lore wiki, no explanation,
   no face on Comics surfaces.

Freedoms: subject, characters, products, scale, medium, motifs, collaborations, tone, where it goes.

## Web and screen design

**Clear at the artifact, unclear at the system.** Mystery belongs in what Goosnav contains, never in
whether someone can find the checkout. Navigation, prices, and captions are perfectly legible. The
site is deliberately plain so the drawings carry all the personality.

```css
:root {
  --ink: #000;
  --paper: #fff;
  --sans: "Helvetica Neue", Helvetica, Arial, system-ui, sans-serif; /* system */
  --serif: "Times New Roman", Times, Tinos, serif;                   /* document */
  /* One artifact color per page, at most. Never inside a drawing. */
}
body { background: var(--paper); color: var(--ink); font-family: var(--serif); }
h1, h2, nav, .label, .price { font-family: var(--sans); font-weight: 700; }
h1 { letter-spacing: -0.02em; } /* caps tight: -2 to 0. Never letterspaced wide. */
```

Rules that decide most layout questions:

- **Helvetica Bold** for titles, nav, labels, buttons, prices, product names. Helvetica Regular for
  short informational text. It should disappear — it is never expressive typography.
- **Times** for body copy, essays, letters, product descriptions, colophons — anything read slowly.
- Hierarchy comes from **size and weight, never from color**. No colored headings, no accent links
  that carry meaning by hue alone.
- White ground, generous white space, wide margins. The joke is allowed to sit there.
- Comics render at 4:5 for social, one per page in books, centered with an even margin, wordmark
  small at bottom right, always the same place.
- Product photography: on white, or in the real room the object lives in. No lifestyle sets, props,
  or gradients.
- Every comic numbered, dated, findable. The archive is the primary text.
- Motion: effectively none on Comics surfaces. Nothing animates the wordmark or a drawing.

**Never:** decorative treatments, fake paper texture, drop shadows, novelty type, gradients, dark
mode as a "brand look", stacked badges, carousels of selling points, urgency banners, countdown
timers, chat bubbles, cookie-consent theater beyond what law requires, mascot poses, or any visual
explanation of the name. There are no geese. The name is a name.

## Color

Comics: black on white, no exceptions. **Artifacts** own one identifying color each, locked for life:

| Artifact | Pantone | Hex |
| --- | --- | --- |
| Book One | PMS 485 | `#DA291C` |
| Book Two | PMS 286 | `#0033A0` |
| Book Three | PMS 355 | `#009639` |
| Reserve (next major artifact) | PMS 116 | `#FFCD00` |
| Goosklerf (closed set of 3) | PMS 326 / 021 / 2685 | `#00B2A9` `#FE5000` `#330072` |

Kraft (~PMS 7508) and wood (~PMS 728) are materials, not accents. The color does titles, endpapers,
seals, bands, stickers — never the drawings. Print: solids at 75–85%, white margins, uncoated stock,
no rich black; Riso is the reference process. Goosklerf's three-color set is the one ensemble
exception, because a game is one artifact made of many pieces.

## Advertising and marketing

The model is Volkswagen print, 1960s–90s: **one ad, one idea, then stop.** The literal template:

- **Image** — one photograph or drawing, centered, white ground, nothing else in frame.
- **Headline** — Helvetica Bold, one line, understated. The joke is the gap between image and line.
- **Body** — Times, 40–80 words, honest including the unflattering parts, cuttable by half.
  Sometimes zero words.
- **Wordmark** — small, bottom right, always the same place. No lockups, no tagline.
- **Everything else** — absent. In print and on screen, that is the whole ad.

Never stack five selling points, badges, fake urgency, testimonial graphics, giant arrows,
engagement bait, or multiple CTAs. **Layer one sells:** a customer buys the book because one comic
was funny. Marketing never explains the metaphysics and never routes anyone through the deep themes
to reach checkout. Prices are stated like measurements, without justification. Discounts are rare,
flat, never urgent. Scarcity is real or unmentioned. Algorithms may distribute the work; they never
design it.

## Voice and copy

First person singular. One person talking to one person. Dry, concise, matter-of-fact, curious,
occasionally self-critical, comfortable with silence. Three registers: **the Artist** (plain — "I
made another one"), **the Observer** (encountering the work alongside everyone — "This character is
back. I did not plan this"), **the Artifact** (no copy at all — the default when in doubt).

Good: *"This is Book Two." "600 comics. Most of them survived." "The lamp remains available."
"Apparently people wanted the brick." "It's a brick." "Goosnav continues."*

Never: *"You asked, we listened!" "Big things are coming." "Don't miss out!" "Which one is YOUR
favorite?" "Tag a friend." "POV: you just discovered…" "We're so excited to announce…"*

- Understate. The flattest true sentence carries the most nonsense.
- One idea per piece. A second idea is a second piece.
- No puns, no wordplay, no gross-out, no hype, no winking. Incongruity, yes.
- Self-criticism allowed and often the best line. Self-promotion is not.
- Silence is a valid response. Most things need no caption.
- GOOSCORP is a minor character inside the work — never a spokesman, logo, premise, or signature.
- Never confirm a pattern. "I noticed that too" is allowed; "yes, that was the plan" is not.
- When production slips, one plain sentence. No apology theater, no promises.
- Test: read it aloud as a person describing something they made. If it sounds like a company, cut it.

## Run these tests before shipping

**New idea** — 1) Could this come from Goosnav and nowhere else? 2) Is there an actual idea, or just
randomness? 3) Does explaining it make it worse? 4) Is execution more serious than the premise
deserves? 5) Does it expand what Goosnav can be without making it easier to categorize? Mostly yes:
make it. Mostly no: it is a doodle, and doodles are free.

**Marketing** — one dominant idea; half the copy removable; the image doing most of the work; the
reader treated as intelligent; it looks like an advertisement, not content marketing; it would look
right printed in a magazine. Any no: simplify and test again.

**Magazine test** — would it look right in a magazine in 1968, and still in 2048? If either answer
is no, simplify until both are yes.

**Object** — a recognizable function; one obvious violation of conventional design logic; execution
more serious than the premise deserves. Two of three is a prototype; three of three ships.

**Analog** — did the creative decision (line, composition, expression, lettering) originate in the
artist's hand on paper? Photoshop afterward does not make it digital. Generation does, and that is
never Goosnav.

**Domestication audit** — quarterly, look at the last twenty pieces. If the twentieth was
predictable from the first nineteen, spend from the incomprehensibility budget: an anomaly, a
category jump, an object that should not exist. Spend it on the system, never on the interface.

## How to answer a brand question

State the ruling, cite the section, stop. If a rule here conflicts with *predictable in quality,
recognizable in form, unpredictable in content and direction*, the sentence wins and the rule gets
rewritten — record the reversal in the bible's Section 20 decisions log rather than drifting
silently. When asked to explain the brand at length in public-facing copy, decline: no positioning
statement is ever published. Goosnav is encountered, not explained.
