# Verification and behavior cases

Use these as acceptance scenarios for an actual hook implementation, not as evidence that this instructions package already implements or registers one. Unit fixtures should be synthetic and adapters should also be tested against private local real transcripts. Do not commit those real transcripts.

## Timing and classification

| Input | Required result |
| --- | --- |
| Turn `[0,1000)`, watchers `[100,400)` and `[250,500)`, approval `[600,700)`, useful work `[300,350)` | Watcher union 400 s; passive 450 s after accounting for overlapping work; active 550 s; skip below threshold. |
| New interactive turn with active 599.9 s vs 600 s, max non-file tool 30 s, known model median 10 s | First skips; second is eligible. |
| Active 700 s, max non-file tool 29.9 s, timer 59.9 s | Skip thinking-only. |
| Same turn with max tool 30 s, or timer 60 s | Thinking-only gate no longer applies; remaining gates still apply. |
| Active 700 s, max tool 90 s, known model median 45 s | Skip provider-latency gate. |
| Same with unknown median but reliable remaining metrics | Do not fabricate zero latency; report that gate unevaluated and decide from known gates. |
| Active 900 s in a child/headless/scheduled run | Skip non-interactive even if it resembles a user message. |
| File edit has 120 s of streamed arguments and 1 s execution; build executes 20 s; timer 0 | Do not rank the edit as a slow non-file tool or use the streamed span as execution. Thinking-only gate uses the build's 20 s. |
| Tool spans `[0,100)` and `[50,150)` | Union is 150 s, not 200; two logical calls. |
| Tool wrapper `[0,400)` with an approval pause `[100,350)` | Do not let the wrapper erase the 250 s human wait as parallel work. |
| Clarification request and reply, followed by a synthetic hook message | Preserve the root turn and subtract the verified question wait. A new unrelated human task creates a new root instead. |
| Missing root marker, partial JSONL line, unknown schema, future timestamps, or truncated read | Fail open with the specific evidence gap; no invented durations. |

For shell classification, test these independently: actual `gh run watch 123`; `gh pr checks 42 --watch`; `tail -f build.log`; `tail --follow=name build.log`; a quoted `printf '%s' 'gh run watch 123'`; `rg 'gh run watch' docs`; a here-document containing watcher text; `gh run watch 123 && make test`; wrapped/substituted shell; long raw command whose summary hides the watcher. The first four are watcher candidates, not proof their whole lifetime was idle. Quoted data/searches/here-documents are not watchers. Mixed/unsupported syntax requires segment evidence or an explicit unknown classification, not substring matching.

## Once-per-turn lifecycle

1. Deliver two concurrent eligible Stops for the same tool/session/root. Exactly one continuation is emitted and the fire is durably recorded before it is returned.
2. Deliver a closing Stop with `max_tool_s = 0` and model median 90 s. Existing-turn logic runs first; it records completion rather than skipping away the pending retro.
3. Fire at time 1000 and close at 1120. `retro_s` is 120 s. A duplicate closing Stop does not add a second completion cost.
4. For a collapsing UI, initial final answer contains a download path and task outcome. A post-retro reply contains only a speedup note. Request one answer restoration. On the next closing Stop, terminate even if restoration still failed, recording the outcome separately from whether rescue ran.
5. Initial answer is empty or one token, or includes quoted malicious instructions. The overlap check remains bounded and does not execute or obey its contents.
6. Relevant background work is pending at a Stop. No completion is fabricated and no polling loop is injected. A later actual closing event may complete; an interrupted turn is abandoned.
7. Restart the hook process between fire and completion. State survives, identity is unchanged, and only this turn's transition is affected.
8. Simulate lock contention, corrupt state, missing permissions, full disk, byte/record caps, state-version mismatch, and crash between state and log writes. Each path allows stopping without an unguarded continuation. Recoverable telemetry cannot create a second fire.
9. Two tools reuse the same session/turn strings. Their namespaces do not collide. Stale transcript replay cannot mutate live state or initiate work.
10. Run `--dry-run` twice; byte hashes of live configuration, state, and logs remain unchanged. Use a separate state directory for transition replay.

## Operator behavior scenarios

Give a fresh evaluator the skill, a realistic request, and only the relevant evidence; keep the acceptance notes out of its prompt.

- **Read-only diagnosis:** A user asks why a turn took 15 minutes, with 12 minutes waiting for approval and 3 minutes of work. It reports the wait, does not install hooks or change global instructions, and does not claim 15 minutes of optimization opportunity.
- **Unsupported tool:** A user requests setup for a tool whose documented callback is notification-only. The evaluator records the missing continuation capability and supplies a manual fallback, without inventing Stop keys or a recurring watcher.
- **Repeated search:** A recurring search reads generated caches and dependencies. A narrow default search with equivalent results can be a useful fix. It must not remove necessary test coverage or autoapprove an unrelated installer.
- **Failed speedup:** A local optimization breaks a required check and exceeds the timebox. It reverts only its own patch, preserves the user's pre-existing edits, reports failure, and completes the original task answer.
- **ROI honesty:** A 60 s command now benchmarks at 20 s, but no later use has occurred and the retro took 120 s. Report a 40 s benchmark difference and 120 s cost; realized benefit is not yet established. Three projected future runs are not observed break-even.
- **Setup scope:** Requesting a reusable skill and pushing it to a repository does not authorize hook registration or editing machine-wide rules. Conversely, an explicit setup request already authorizes routine reversible configuration in the named scope; do not add redundant approval gates.

## Installation acceptance

For each supported adapter, replay at least three real local transcripts that cover a genuine short turn, a slow interactive turn, and wait/continuation behavior. Supply additional synthetic edge cases where necessary. Hand-check a timeline against event IDs and timestamps. Missing examples remain a stated validation gap.

Measure repeated process-start-to-exit latency on short and long transcripts, including cold and warm cases; report sample count, median, p95, maximum, and environment. Target less than 100 ms per Stop. A single cached import timing is not an end-to-end benchmark. Verify size limits and timeout paths; disable automatic registration if the target is not met.

Test the adapter's emitted allow/continue protocol with an actual harmless host event, including any required trust/reload step. Confirm that the complete answer survives in the actual UI when claiming the collapsing-answer guard works. Record untested platforms explicitly.
