---
name: aesthetic-web-design
description: >-
  Design genuinely good-looking web interfaces that read as intentional, human, and high-craft --
  the opposite of generic AI-generated "slop." Use this whenever the visual quality of a web page or
  app matters: landing pages, marketing sites, portfolios, hero sections, dashboards, pricing pages,
  product UI, or any time the user says "make it beautiful", "make it look good/premium/polished",
  "not generic", "not templated", "distinctive", "high-end", "modern", "clean but not boring", or
  reacts that something looks "AI-generated", "cheap", or "like every other site". Covers art
  direction, type, color, spacing, intuitive controls, excessive explanatory text, and polish. Produces
  CSS/HTML (framework-agnostic; works with plain CSS, Tailwind, or any stack). Pair with a component
  library skill for implementation. Use design-direction for an open visual brief.
---

# Aesthetic Web Design

## What this is for

Make deliberate, coherent interfaces. Elegant simplicity is a complete design direction.
Distinctive work can come from proportion, typography, alignment, and useful content.
More text, effects, or visual signatures do not make a page better.

This skill translates the chosen direction into web layouts and CSS. It does not
depend on a particular framework — the same type scale, palette, and spacing system express fine in
plain CSS, Tailwind, or CSS-in-JS.

## Respect an explicit design system

When a named brand or style skill is selected, let it own the actual visual language. Use
`goosnav-web-design` for core Goosnav software, `goosnav-early-web-design` for its refined
early-internet variant, and `evangelion-ui` when that instrument aesthetic is requested.
Apply this skill as a quality review without blending their skins. The advice below about
tinted neutrals, type pairings, and accent counts is a starting heuristic: deliberate pure
white/black, Helvetica/Times, semantic primary colors, or a coherent retro treatment can be
the correct supplied identity. Preserve that identity and improve its execution.

In a working app, test the layout with the ornamental copy removed before adding a visual signature. Keep headings that identify an object or destination. Give familiar repeated actions a recognizable symbol and an accessible name. Keep a word when the icon leaves the outcome ambiguous. Compare the populated view on a phone before spending its first viewport on chrome. For a dedicated reduction pass, use `goosnav-elegant-interaction` when available.

## The anti-slop thesis

Most AI-generated (and template-generated) web design fails the same way: it reaches for the safest
default at every fork, and safe defaults stacked on safe defaults read as generic. The fix is not
"more effects" — it's **committing to a point of view** and executing the fundamentals precisely.

Use `references/anti-slop.md` as a diagnostic after studying actual work. If your design has these,
stop and reconsider:

- A purple/indigo→blue gradient hero, glassmorphism cards, and a big blurred blob background.
- `Inter` / system-sans for everything, one weight, no real type scale.
- Three feature cards, each with a rounded-square pastel icon and a one-line heading.
- Everything centered, everything `border-radius: 12px`, a soft drop shadow on every element.
- Tailwind's default `gray-*` / `blue-500` palette used raw.
- Emoji as iconography; hero copy that says "Build faster. Ship smarter." and means nothing.
- Uniform 60-70% opacity "muted" text everywhere instead of a real type hierarchy.
- Eyebrow + heading + subtitle + helper paragraph around an ordinary control, or instructions
  added to compensate for unclear grouping, placement, symbols, or state.

None of these are *illegal* — they're just what "no decision was made" looks like. Quality comes from
the opposite: a chosen typeface with intent, a committed palette, a real spatial system, one clear
focal point, and details that reward a second look.

## Make the interface communicate before adding explanation

Every visible phrase must help someone identify, decide, act, or recover. Treat explanatory
copy as a design decision, not the default way to fill a screen or repair a confusing control.
For each proposed instruction, first identify the missing cue: grouping, alignment, proximity,
position, shape, a familiar symbol, or a visible state. Fix that cue within the authorized scope.
Do this **before** polishing type and color, including when building a new screen.

Remove duplicate headings, obvious instructions, motivational filler, and narration of adjacent
controls. Close their gaps; leave useful empty space empty. Do not replace every deleted sentence
with an icon, badge, tooltip, or help panel. Put implementation explanations in developer notes
or the handoff. Keep actual user content, names, facts, units, consent, consequences, constraints,
and actionable errors where people need them.

Use a familiar symbol alone only when its meaning is clear at the actual size and location,
without hover. Preserve an accessible name, semantic grouping, focus, and a usable target.
Keep a short visible word when it distinguishes outcomes; a speech bubble alone cannot reliably
distinguish Reply from Read comments. Color, shape, position, and tooltips must not be the only
way to understand required information. Fewer words are useful only if the task stays clear.

Read [Design before copy](references/design-before-copy.md) for the decision sequence, examples,
and recognition checks. Apply it to the rendered screen, dialog, or export, not just its strings.
For deeper interaction repair, use `goosnav-elegant-interaction` when available; this principle
also works when this skill is installed alone. Respect a styling-only or frozen-copy scope:
report a needed behavior/content change without silently expanding the assignment.

## Workflow

Do these in order. Direction before pixels — skipping to components is how you end up with slop.

### 1. Establish a direction (before any CSS)

Preserve an established identity. Default to the existing design family for Goosnav LLC and Goosnav-branded work. For other open briefs use `design-direction` when available. Skip the full exploration for a repair with settled direction.

Start with a concrete task and its actual material. For an open brief, infer the audience and inspect multiple exceptional websites and works of art. Include a real example of the decision your user faces. Look at a populated interior view and a transition. Make a private visual mood board with sources. When both identity and audience are unknown, derive an original concept from the subject and strong fashion, industrial design and architectural references.

Compare two different compositions of the same difficult view. Show where the observed relationships appear in each. A direction statement belongs in working notes. Look at the renders without it. Can you tell what matters, what is happening and what this product is like? If the result feels interchangeable, recompose from the content.

### 2. Set the type system

Study the actual words, language, numerals and reading distance. Compare type samples with the most awkward names and values. Choose faces for the forms of their letters and the voice of this product. A single family can do the job. Establish a hierarchy with scale, weight, width, leading, alignment and rhythm. Inspect line endings, punctuation, optical alignment and text density in the rendered work. Confirm the intended fonts loaded and the fallback behaves acceptably.

### 3. Commit to a palette

Derive color roles from the selected direction, real material and status meanings. Inspect a populated screen. Does the strongest color point to the right action or imply a state that has not occurred? Check contrast for text and interactive controls, including focus. As a baseline aim for at least 4.5:1 for normal text and 3:1 for large text. Verify states survive loss of color. Avoid forcing every subject into the same muted palette.

### 4. Compose the space

Compare the large masses and reading sequence at thumbnail size, then inspect edges, gaps, crops and transitions at actual size. Use consistent intervals to connect related material and deliberate changes of density to set the pace. Design a narrow composition for the way the product will be held. A desktop grid rearranged into an endless stack often loses the hierarchy. Check the real content before extracting reusable component rules.

### 5. Design the components to the system

Derive controls, navigation, image treatment and states from the composition. Compare a control at rest, in focus, pressed and disabled. Preserve the affordances people rely on. Use borders, depth or ornament where they serve the subject or clarify structure. Do not add panels merely to enclose space.

### 6. Add motion with restraint

Motion should feel like the interface responding, not decoration. Fast (`150-250ms`), eased
(`ease-out` for enter), on real interactions (hover, focus, disclosure). Respect
`prefers-reduced-motion`. One considered transition beats ten autoplaying ones. No parallax-for-its-
own-sake, no elements flying in on scroll unless it earns its keep.

### 7. Polish pass

Open the rendered desktop and phone views. Look for the strongest evidence against your own design judgment with populated, selected, long-label and error states. Compare to the chosen specimens. Operate the primary controls and verify the resulting change. Mark unobserved aspects unverified. Automated measurements cannot establish visual quality.

Compare the whole page with the best references at equivalent fidelity. Reject both drafts if they still look like rough studies beside professional work. Correct the concept or source material first. Then inspect the details.

- Optical alignment (icons/text often need a nudge past mathematical centering).
- Consistent corner radii, border weights, and shadow across every component.
- Real content, not lorem — bad copy makes good layout look bad.
- Text and recognition: inspect each phrase in the populated view. Remove redundant narration,
  repair unclear visual relationships, and keep distinguishing labels. Check narrow layouts and
  the actual task without coaching; screenshots alone do not establish comprehension.
- Empty, loading, error, and hover/focus states actually designed.
- Responsive: the type scale and spacing should *shrink sensibly*, not just reflow. Check ~375px and a
  wide viewport.
- Dark mode (if in scope) is a designed palette, not `invert()`.

## Operating principles

- **Commit, don't hedge.** A design with a clear opinion that some dislike beats a safe one nobody
  remembers. Slop is the average of all choices; taste is a specific choice.
- **Fundamentals over effects.** Resolve the composition, type, spacing and material before adding effects.
- **Consistency reads as competence.** Tokens (scale, palette, spacing, radius) applied uniformly are
  what make a page feel professionally made.
- **Readability is not negotiable.** Contrast, measure, and hierarchy come before decoration.
- **Distinctive, not weird.** The goal is a memorable point of view executed cleanly — not novelty that
  fights usability.

## Reference files

- [Design before copy](references/design-before-copy.md) — replace explanatory patches with
  clearer relationships and controls; keep the words that resolve real ambiguity.
- [Copy review cases](references/copy-review-cases.md) — maintainer scenarios for testing these
  decisions, including unfamiliar icons, essential guidance, and restricted edit scope.
- `references/anti-slop.md` offers examples of common problems and possible remedies. Test each suggestion against the chosen direction.
- `references/starter-tokens.css` is an optional implementation aid after visual design. Derive values from the composition and content. Skip it when an existing system fits.

## Verification checklist

Before calling a design done, confirm:

- [ ] I can state the design direction in one sentence, and the page obviously serves it.
- [ ] Headings and body use a real type scale (distinct, intentional steps), not near-uniform sizes.
- [ ] The measure supports the actual reading task and normal body text passes 4.5:1 contrast.
- [ ] The palette has clear roles, fits the direction and communicates the intended state with sufficient contrast.
- [ ] Deliberate spacing shows relationships at the intended viewing size.
- [ ] I can trace the intended reading order and explain the strongest unresolved criticism against the references.
- [ ] Each visible phrase earns its place in the actual task; ornamental explanation and duplicate
  narration are removed without filling their space with new decoration.
- [ ] Grouping, placement, shape, symbols, and state communicate their intended relationships.
  The narrow/touch view remains understandable without hover, coaching, or a paragraph of help.
- [ ] Essential labels, units, consequences, errors, disclosures, accessible names, and user
  content remain. Uncertain recognition is reported, not called proven usability.
- [ ] Radius, border, and shadow are consistent across components.
- [ ] Motion is fast, purposeful, and respects `prefers-reduced-motion`.
- [ ] None of the anti-slop tells from `references/anti-slop.md` are present unintentionally.
