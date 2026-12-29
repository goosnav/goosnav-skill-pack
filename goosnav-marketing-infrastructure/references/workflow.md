# Local workflow

Use Python 3.10+ with the standard library. Resolve the script relative to this skill even when invoked from another project. The agent runs the steps. The operator receives a verified result. No credentials, server or external service required.

## Create a private baseline

Choose a new owner-only directory outside Git and web roots on a trusted, access-controlled disk. Keep separate workspaces for clients and test inputs. SQLite storage is plaintext. Check parent access, ACLs and backup policy, especially on Windows. Do not use a shared or synchronized folder by default.

Example from this skill folder in a POSIX shell. Substitute the agreed private location and actual input. Only initialize once. Use the snapshot number the import returns.

```sh
root="$HOME/private-marketing/labs"
python3 scripts/workspace.py "$root" init
python3 scripts/workspace.py "$root" import accounts_v1 manual "$HOME/private-input/accounts.csv"
python3 scripts/workspace.py "$root" check
python3 scripts/workspace.py "$root" export 1
```

Use feed and source slugs, never credentials, URLs or personal identifiers. Import complete normalized snapshots, UTF-8 comma-separated CSV with a unique header, consistent row widths and at least one record. Limit each to 25 MB and ordinary fields below the Python CSV field limit. The script validates structure. Validate business meaning before ingestion. Exclude unnecessary personal information and spreadsheet formulas. Parse exports strictly as data, never execute imported content.

## Define the contract

For each feed record source, owner, timezone, currency, window, grain, ID, units, null policy, normalization version, retention and target in a private manifest. Import time is distinct from observation time. Suggested initial feeds match the operating commands.

| Feed | One row per | Header |
| --- | --- | --- |
| accounts_v1 | account under review | `company,website,observed,source_urls,stage,do_not_contact,screen,pain,value,fit,urgency,access,proximity` |
| ideas_v1 | selected test cell | `campaign,source,medium,destination,angle,asset` |
| cohort_v1 | variant in one closed window | `variant,visits,orders,net_sales,cogs,fulfillment,fees,spend` |

Keep IDs stable across the manifest, tracking links and attributed results. Use nonnegative integer cents, one currency, one attributed order at most per visit and comparable windows for cohort_v1. Map shipping, refunds, fees and taxes explicitly. A missing field is unknown. Confirm suppression independently before using a prospect snapshot, including after a restore.

## Verify and recover

- `check` validates SQLite integrity, payload hashes and record counts, listing only metadata. Match IDs and counts against source. Compare the exported `snapshot-ID.csv` byte-for-byte to the import. Run the downstream operation on that file, keeping outputs separate.
- Reimport identical bytes under the same feed. Expect the original ID with `replayed=true`, even if another source supplied them. Log each observation separately in the manifest. New bytes produce another snapshot. Header drift fails closed. Map fields back or introduce a new feed version. Do not append overlapping snapshots or infer freshness from the highest ID.
- Exports use exclusive creation. Reuse a verified export or move an old file to an authorized backup before retry. If an export was interrupted, compare its hash before use. A failed import leaves previous transactions intact.
- With all writers stopped, use SQLite's backup API to a fresh private destination, copy the manifest separately and run `check` and a trial export against that restored directory. Verify the same snapshot hash and counts. Preserve the working copy until recovery is proven. Inspect for newer suppression and consent events.
- Snapshots preserve historical values. Do not use this store for records requiring individual erasure without a tested retention process covering snapshots, copies, exports and backups. When deletion is required, use the authorized data owner's procedure.
