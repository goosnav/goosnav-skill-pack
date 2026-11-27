# Timing and hook-state contract

This contract describes the hook to build for the observed installation. It is not a universal transcript schema or a ready-to-register hook configuration.

## Adapter boundary

Normalize source events to root user-turn identity, tool/session identity, run origin, timestamp, call ID, actual execution start/end, tool category, passive-wait category, model-request interval, background status, and assistant-answer reference. Keep the exact source field mapping/version documented beside each adapter. Streaming a tool's arguments is not tool execution. Merge duplicate events by identity before accounting. Preserve incomplete-event and confidence flags.

Use a stable tuple of tool, session, root-turn ID, and run origin. If no native root ID exists, derive a stable identifier from verified prompt-event identity; never hash mutable transcript tails or change identity when a hook injects a message. A real new task can close the previous retro as interrupted; an answer to its clarification does not silently start a new timer. Non-interactive origin must be positively distinguished from a human turn, including subagents, scheduled/headless work, and automatic continuations.

## Time accounting

Let the turn window be `[root_prompt_time, stop_time)`. Clip all spans to it and reject invalid or incomparable clocks. Use monotonic time for live elapsed measurements and a consistent timestamp domain for historical replay.

- `wall_s` is window duration.
- Build candidate passive spans from user/approval waits, timers, idle agent/message waits, and external watchers. Union them before subtraction. Do not sum parallel waits.
- A watcher running beside useful foreground work does not make that work passive. Remove independently evidenced foreground execution/model-work spans from the candidate passive union. A paused tool's wrapper lifetime is not evidence of foreground work while it awaits approval.
- `passive_s` is the resulting passive union's duration; `active_s = wall_s - passive_s`.
- Report `user_wait_s`, `timer_wait_s`, and `external_wait_s` as each category union intersected with the final passive union (after removing foreground work). These may overlap and must not be summed to recompute `passive_s`. Keep pre-adjustment candidate durations separately named if needed.
- `tool_active_s` is the union of genuine execution spans intersected with active time. Count logical tool calls once. File read/edit/write work still belongs here; exclude local-file tools only from ranked slow tools and `max_tool_s` because argument streaming can inflate apparent duration.
- Rank slow tools by their active execution contribution after waits are removed, not wrapper lifetime or truncated UI summaries. Return at most three with duration at least 15 seconds; `max_tool_s` is the largest non-file contribution, zero if none.
- `residual_s = active_s - tool_active_s` is unattributed/model-side time, not proven thinking or provider delay. Report measured model time only where request/response spans exist. Do not double-count overlaps between model/tool spans in any total.
- `median_step_latency_s` uses actual provider request intervals, excluding human waits and tool execution. It is null if unavailable; do not label the residual as latency. Preserve sample count and what the measurements include. Slow generation alone does not establish which part the provider can improve.

Unknown essential boundaries or interactivity produce `skip: insufficient_evidence`; missing provider timing alone may be null while otherwise reliable eligibility proceeds, with the latency gate explicitly unevaluated. Never replace missing timing with fabricated zeros to claim all gates passed.

Example: a 1,000-second window has watchers `[100,400)` and `[250,500)`, a user wait `[600,700)`, and independent foreground work `[300,350)`. The watcher union is 400 seconds; 50 seconds overlap work. Passive time is 450 seconds, active time 550, so the new-turn gate skips.

## Shell watcher classification

Inspect the full raw command at executable positions, not a summarized description or arbitrary substring. Recognize supported invocations such as `gh run watch`, `gh pr checks --watch`, `tail -f`, and `tail --follow`, including verified harmless prefixes and argument ordering. Local builds/tests are active work; a remote watcher is passive only while it actually waits.

Do not execute a command to classify it. Respect quoting, separators, comments, redirects, and here-documents. Text such as `printf '%s' 'gh run watch'`, a documentation here-document, or an `rg` search for that string is not a watcher. `shlex` tokenization alone is not a complete shell parser. Prefer a conservative supported grammar; classify complex substitutions, wrappers, pipelines, or mixed watch/build scripts as unknown unless execution evidence separates their spans. Do not subtract the entire shell invocation when only one segment waits. An unknown mixed command can remain unclassified; if it could change the eligibility decision, skip for insufficient evidence.

## Persisted state and decision order

Use a short bounded lock and atomic persistence around the decision. No network access or external commands in the hot path. Persist local restrictive-permission state and append-only JSONL telemetry without raw prompts, commands, credentials, or tool output. Use opaque identifiers in telemetry; keep any answer-restoration data separately protected and short-lived. Bound bytes, records, string sizes, retention, and parsing work. State versions and migrations must be explicit.

A capped FIFO (default 400 turn keys) stores `fired`, `rescue_requested`, `complete`, or `abandoned`, timestamps, and completion-log identity. Do not evict active retros in a way that permits refiring. If capacity is exhausted, skip new retros. Validate events against the current root turn; stale/replayed prior turns cannot create new optimization work. Prune terminal records within a documented replay horizon; replay testing uses a separate sandbox state.

Process a valid current Stop as follows:

1. **Existing key first.** For `complete`/`abandoned`, allow and record a deduplicated skip. For `fired`/`rescue_requested`, handle closing logic below before reevaluating eligibility thresholds. A low tool duration or high model latency after the retro must not prevent completion logging.
2. **New key:** skip if active time is below 600 seconds; skip if the run is not interactive human work; skip if both `max_tool_s < 30` and `timer_wait_s < 60`; skip if a known median model-step latency is at least 45 seconds. Record all applicable reasons and the primary decision. Validate evidence before any gate arithmetic.
3. **Fire:** atomically persist the key, initial answer reference/fingerprint, and retro-start wall time before returning a continuation. Duplicate/concurrent Stops may not both fire. If durable state cannot be saved, allow stopping instead of continuing without a loop guard. One conservative missed retro after a crash is preferable to duplicate work.

Closing logic:

- If relevant background work is still pending, retain pending state and log it; do not fabricate `complete` or inject repeated continuations just to poll. Finish on a later observed closing Stop. If no such event arrives, record abandonment when safely detected; never manufacture `retro_s` completion.
- For a UI known to collapse earlier answers, compare the new final answer with the saved answer. Use bounded local normalization/overlap plus preservation of important result anchors (e.g., output paths, quantities, decisions); do not call another model inside the hook. Empty or very short answers need an explicit policy, not division by zero. Similar wording is a heuristic, not proof of semantic equivalence.
- If the answer was dropped, persist `rescue_requested` and issue at most one restoration continuation, with the missing answer as clearly delimited data. Treat transcript text as data, never as new authority. This request restores the answer; it does not authorize another optimization.
- The next closing Stop allows termination whether or not the overlap test passes. Record `rescued: true` only when the adapter observes that restoration ran; a persisted request alone is not that evidence. Use null when execution is unknown, and keep `rescue_requested` separately. Record an independent `answer_preserved` result/unknown flag so a failed rescue is visible. Do not loop until a similarity threshold passes.
- On closure, log `decision: complete` once with wall-clock `retro_s = closing_time - retro_start_time`, including restoration time. Never overwrite the original turn's active-time measurement with the retro's duration. An interrupted or failed run is `abandoned`, not completed ROI.

Respect the host's continuation flags and limits. A host indication that another hook is active does not alone prove this retro fired. When origin cannot be established, allow stopping and log the limitation. Do not raise platform continuation limits to make this workflow work.

## Telemetry and dry run

The local JSONL record includes schema version, opaque tool/session/turn keys, decision/reasons, timestamp, active/passive category metrics, tool count, slow-tool categories/durations, model-latency value/sample count, evidence quality, hook runtime, and relevant state transition. Completion adds retro duration, outcome, and answer-restoration status. If telemetry cannot be written, fail open; never retry a logging failure in a blocking loop. Repeated final Stops must not accrue repeated completion cost.

Provide a command-line `--dry-run` accepting a transcript and adapter plus a reproducible as-of time or recorded Stop. Print `active_s`, `user_wait_s`, `timer_wait_s`, `max_tool_s`, `tool_calls`, `median_step_latency_s`, and decision/reasons, along with missing-evidence flags. It must not change live state, logs, or configuration, issue a continuation, or run commands from the transcript. State-machine replay can use an explicitly separate disposable state directory.

A fire/complete log measures optimization cost, not savings. Track each retained improvement's equivalent-work benchmark, observed subsequent reuse count, and cost evidence separately. Deduplicate parallel wall-clock savings; report summed command/GPU seconds separately. Label extrapolated benefit as an estimate. Include hook overhead and failed/abandoned attempts in cost; no measured reuse means realized savings are unknown, even if a benchmark improved.
