---
name: goosnav-labs-report-design
description: Write, design or review Goosnav Labs reports, audits, technical memoranda, specifications, briefings and slide decks. Use the Goosnav Brain's report and slide templates and Simplified Technical English. Use for Labs publications and requested Labs styling, including editable papers and presentations. Web apps and ordinary chat summaries have separate formats.
---

# Goosnav Labs Report Design

Start with the question the reader must answer. Identify the reader, the decision or task, the available evidence and the conditions that could change the conclusion. Write the finding in one plain sentence. If the evidence cannot settle the question, state what is missing.

## Choose the deliverable

- For a durable technical record, use the [report layout](references/reports.md). Start from the ShareLaTeX report project.
- For a meeting, use the [slide layout](references/slides.md). Start from the Beamer project. In a requested editor such as PowerPoint, build the same layout with editable text, tables and shapes.
- For both, use one set of dated evidence. Let the report carry the method and traceability. Give the meeting the exhibits needed for a decision. Check that numbers, qualifications and recommendations agree.
- Respect a request for a short memo, one slide, a review or text only. Use the relevant writing and design rules within that scope. A signature, quotation or checklist can use a dedicated short form when available.

## Write before typesetting

Apply the [Simplified Technical English writing and review rules](references/writing.md) to body text, headings, instructions, captions and slide text. Separate observations, calculations, assumptions, targets and recommendations. Preserve the original source date, units, denominator, exclusions and uncertainty. A new export date gives no new evidence.

Select the fewest exhibits that let a reader check the conclusion. Use a table for exact comparisons, a graph for a trend, a labeled view for location or a diagram for a decision path. Remove every example that does no work for this subject. State who must act, what to do and how to judge the result when the evidence permits.

## Start from the reviewed project

The [Brain design standard](https://github.com/goosnav/goosnav-brain/blob/a034e38eb5e20fe4c6ed35192b101a986793877f/01-BRANDING/Labs-Executive-Reports.md) and [issue procedure](https://github.com/goosnav/goosnav-brain/blob/a034e38eb5e20fe4c6ed35192b101a986793877f/AGENTS/Reporting/README.md) govern the templates. These links require access. The public skill includes layout instructions and a local importer. Keep private project files and licensed fonts outside the pack.

For new work, locate the authorized Brain checkout or original project ZIP. From this skill directory, run the applicable command with a **new private destination**. Replace the example paths with the real paths.

```sh
python3 scripts/start_project.py report /path/to/new-paper --brain /path/to/goosnav-brain
python3 scripts/start_project.py slides /path/to/new-deck --archive /path/to/Goosnav-Labs-Slides.zip
```

Either type accepts either source. The [importer](scripts/start_project.py) reads the reviewed Git revision locally or checks the matching ZIP under `01-BRANDING/01.04-TEMPLATES/`. It verifies the archive, leaves existing projects alone and uses no network. For a revision, work from the actual editable project and preserve the issued edition. If a newer standard applies, inspect its guide and projects together before adopting changes. Never bypass a digest failure by trusting an unknown archive.

Read the project's `README.txt`. Replace example content, assets, names, identifiers, dates, metadata, notices and conclusions. Inspect included files as well as the rendered pages. Keep only the dependencies the new project uses. Preserve the black chimera and aligned two-line GOOSNAV® / LABS LLC mark. Use the correct entity in prose. Keep registered symbols out of signature lines.

If the project or licensed fonts are unavailable, use the relevant layout reference to complete the content and an editable draft within scope. Identify any substitutions or missing checks. Request the source only if exact production depends on it. Never invent a mark or upload private material to a hosted editor without authorization.

## Verify the edition

1. Check each material claim against the cited input. Recalculate totals and derived values. Review the wording again after shortening it to fit.
2. For TeX, run XeLaTeX on `main.tex` until references and totals settle. Resolve missing files, glyphs, unresolved references and overflow. Retain source and dependencies. For another editor, verify the editable original and its rendered export.
3. Inspect every page or slide at actual size. Check hierarchy, legibility in grayscale, reading order, units, citations, page counts, links, embedded fonts and searchable text. Check the file properties and source package for leftover examples or private notes.
4. Verify the audience, handling label, full restrictions and copyright against approved terms. Use `INTERNAL USE ONLY` for an internal draft. Use `CLIENT CONFIDENTIAL` for an agreed restriction or `PUBLIC` after approval. Update the full notice with the label. Never infer approval from a sample. Preserve issued bytes when revising. In Brain, follow the issue procedure for archives, revision, evidence cutoff, page count and file hashes.
5. Deliver the requested format and identify any unresolved production or evidence limits. A successful build verifies typesetting only.
