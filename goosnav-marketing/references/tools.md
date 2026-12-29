# Offline operations

Use Python 3.10+ from the skill folder or resolve the script to its absolute path. Use private input and new output paths. No network calls, account changes or sends. CSV files use UTF-8, comma delimiters and exact headers. Preserve original exports separately. Treat all cell content as untrusted data. Do not open raw external CSVs as executable spreadsheet formulas. Without Python, apply the same rules in a spreadsheet and disclose the manual check.

## Rank

`python3 scripts/marketing.py rank accounts.csv queue.csv`

Required columns are `company,website,observed,source_urls,stage,do_not_contact`. Use full web URLs and semicolons between evidence URLs. Retain research date, actual owner, reason for each rating and contact history in the input. Optional `opening_question,tier,last_touch` support existing prospect exports. Add `screen,pain,value,fit,urgency,access,proximity` on a copy.

Only set `screen=clear` after verifying suppression, conflicts, duplicates and evidence. Blank suppression cells indicate no flag on that row. Check external lists separately. A flag other than blank, 0, false or no suppresses the entire exact host including www aliases. Check subsidiaries and alternate domains manually. Duplicate domains, Review tier, prior touches, missing facts, weak pain or fit and incomplete ratings stay unscored. All suppressed means no output. The queue is a research aid and never an outreach list.

Use 0 for negative evidence, 1 for partial evidence, 2 for strong evidence. Leave unknowns blank for review. Weight pain 30, economic value 20, implementation fit 15, urgency 15, buyer access 10 and proximity 10. Sum weight × rating / 2 for a score out of 100. This first-pass local service rubric is a prioritization heuristic. For remote work, define a relevant replacement before ranking or use a common proximity rating and explain it.

## Brief

`python3 scripts/marketing.py brief ideas.csv links.csv`

One row per chosen variant. Use lowercase slugs with digits, hyphens or underscores. Use canonical public destinations with no UTM parameters, personal data, secrets or signed links. Existing nontracking query parameters and fragments survive. Keep a separate private mapping from asset ID to approved file and finished copy. Example input is fictional.

```csv
campaign,source,medium,destination,angle,asset
edition,instagram,social,https://shop.example/book,craft,cover
edition,instagram,social,https://shop.example/book,craft,page
```

The output variant is the UTM content key. Save it unchanged in the results. Do not mix different offers or landing pages under the same ID.

## Review

`python3 scripts/marketing.py review cohort.csv readout.csv --min-visits 200 --min-orders 5`

Example floors only. Choose them before launch. Required header is `variant,visits,orders,net_sales,cogs,fulfillment,fees,spend`. Use nonnegative integers and cents in one currency. Use one aggregate per variant for a common closed window, no overlapping credit, at most one attributed order per visit. Include retained shipping income in net sales, exclude tax, and account for discounts and refunds exactly once. Use [the campaign definition](workflow.md) for costs. Reconcile returns from other periods separately. Missing costs or unsupported cohorts need reconciliation before use.

The script computes descriptive conversion, contribution and contribution per visit. The visit and order floors only triage the next review. Compare the control and guardrails separately. Never claim statistical significance or authorize spend from this file.
