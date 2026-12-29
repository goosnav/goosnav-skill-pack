---
name: goosnav-decisions
description: Preserve and apply a user's lasting product, design and engineering decisions across sessions. Search relevant decisions before consequential choices, record source wording and scope, track supersession and uncertainty, and report the agent's own unrequested design decisions with alternatives considered. Use when building, designing or resuming work where prior directions or creative judgment matter.
---

# Goosnav Decisions

Keep the user's directions available across long work and fresh sessions. A record is evidence of a decision and its context. It does not acquire authority beyond what the user actually decided.

## Find the right context

Before a consequential product, design, architecture or workflow decision, and before asking a question the user may already have answered, search the relevant project decision records and any authorized shared Goosnav records. Check project instructions, current request, existing product and the roadmap and progress notes too. Search related terms and synonyms. Open the actual source and surrounding context for promising hits. Apply a prior decision only when its project, audience and conditions fit.

A fresh explicit instruction overrides an older preference within its stated scope. Record a changed durable direction as a new entry linked to the old one. Keep the original. A partial match, a tentative preference, an old project-specific choice or a one-time authorization is not a universal rule. Where a consequential conflict remains genuinely unresolved, explain it and ask. Otherwise make a reasonable reversible choice and continue.

## Keep the user's words

For a decision the user clearly intends to last, add a compact record in the target project's `dev/decisions.md`, or its existing decision ledger. Create it when needed. Use the exact available words as a quotation with a source pointer, date when known, project/scope and relevant question or constraints. Do not reconstruct a quote from memory or treat an agent's summary as a quote. When exact words are unavailable, identify the entry as an unverified paraphrase and seek the source before treating it as definitive. Do not promote an inferred preference, speculative draft, one-off permission or a single implementation choice into a lasting instruction.

Keep statuses clear: current, tentative, superseded, or unresolved. Link the later entry when a direction changes. Preserve nuance and exceptions. A user's answer to one task does not authorize purchases, publication, sharing private data or actions in other projects. Store only material appropriate to that location. Do not put secrets, private conversations or sensitive customer details into a public repository. If the source is private, use an authorized private location and reference it without exposing content. Never automatically publish, push, download session history or send records to a third party.

## Make design judgment visible

While implementing, keep a short working list of meaningful taste, interaction and design choices you made that were not specified by the user. For each, note the chosen approach, the real alternatives you considered, and the reason for the choice in the context of this product. Capture decisions as they occur so a long session or context compaction does not erase them. Do not invent alternatives after the fact, list trivial implementation details, or describe an unconsidered option as considered. If none was considered, say so when the choice matters.

In the final response, report the relevant choices and alternatives concisely so the user can evaluate the design. Honor a request for an exact output format or only the finished artifact. Keep rationale out of customer-facing UI. An agent choice stays a working choice until the user actually adopts it. If the user corrects a choice, follow the correction and update the relevant record without labeling your earlier decision as theirs.

## Resume without drift

Use `dev/roadmap.md` for the goal and remaining work, `dev/progress.md` for observed status and next action, and the decision ledger for durable user direction. When work continues across sessions or context is compacted, preserve the current objective, latest user corrections, exact decision references, unresolved constraints, relevant design choices and alternatives, verification results and next action. Re-read the files and inspect the current tree. Separate verified facts from assumptions and check for stale or superseded entries.

For formats, realistic cases and source notes, see [decision records and review](references/records-and-review.md).
