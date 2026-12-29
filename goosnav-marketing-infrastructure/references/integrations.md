# Connectors and recurring work

## Add a provider only for a measured gap

Keep canonical fields, scoring, prompts, experiment records and outcomes under the operator's control. Inventory the actual authorized connectors first. Start from a manual file adapter. For a new provider verify current documentation, scopes, rate limits, access terms, pagination, prices and export rights. Choose a direct read-only API or supported connector. Keep tokens in the host secret store. Restrict data per client and role.

Define a narrow interface for each job. Example for a channel adapter:

```text
read(window_start, window_end, cursor, fields)
  -> rows, next_cursor, source_time, cost, completeness
normalize(rows, mapping_version)
  -> canonical_csv, rejected_count, rejection_reasons
```

Require stable source IDs and field provenance. Split provider-specific parsing from domain decisions. Test two adapters with the same fictional cases and compare normalized results. Replacing a vendor should require changing only the adapter and mapping. Preserve a working manual route.

For enrichment, try existing verified fields first. For each missing field check allowed sources in cost order. Stop at a verified answer, conflict, exhausted sources or budget limit. Keep unknowns unknown. Never send an entire CRM to resolve one missing field. Review a sample before paying for volume.

## Operate a job

1. Record authorized owner, timezone, cadence, input scope, last good watermark, maximum records, dollars, attempts, output destination, stop condition and alert route. Use one scheduled invocation of a tested command. Run locally when sufficient. An unattended job needs an actual scheduler and available host.
2. Separate read, normalize, validate, store and report. Give the model only necessary evidence. Use code for parsing, totals, caps and duplicate checks. Restrict write tools separately. A scheduler never expands authority.
3. Lock by client and feed. Page within bounds. Stop on incomplete pagination, unexpected schema, stale data, missing permissions or a cost overrun. Retry transient reads with bounded backoff. Use idempotency keys for paid or write requests. For ambiguous results reconcile before retrying.
4. Reconcile source counts, totals, window boundaries, duplicate event IDs and a sample. Advance the watermark only after a complete verified import. Log run ID, adapter version, dates, row counts, cost, rejected count, snapshot ID, result and errors without secrets or record bodies. Preserve the last verified snapshot and mark stale reports.
5. Test a dry run, replay, interrupted source and rollback. If scheduling was requested and authorized, register the job, verify its actual next run and inspect a completed invocation before claiming ongoing operation. Provide a disable path. Otherwise deliver setup evidence and an unscheduled command.
6. Move to a managed or self-hosted relational database only when concurrent writers, data volume, row updates or access controls justify it. Compare counts and totals, test restoration and leave the old path intact during cutover.

The included helper only stores and verifies local snapshots. Custom adapters, secret management, scheduling, monitoring and retention use the target environment. Report each as implemented, tested, proposed or blocked.
