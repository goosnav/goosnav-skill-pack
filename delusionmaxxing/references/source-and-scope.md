# Source and adaptations

- Source: [Instagram reel DgwJk9zvRnI](https://www.instagram.com/reel/DgwJk9zvRnI/), by
  `hassan.builds_`; public caption describes a Claude Code prompting experiment.
- Inspected: 2026-12-22. Duration: approximately 65.49 seconds. Public embedded media was
  obtained without account cookies. Raw media remains outside the repository.
- Coverage: parent inspected frames across 0–64 seconds with closer reads at 15–18 and
  48–59.5 seconds. A fresh independent agent inspected raw frames across the clip and its
  prompt/result details. Both read visible captions/charts; audio existed but was not
  perceptible in this environment. There is no verified speech transcript.

| Time | Visible evidence | Coverage / implication |
| --- | --- | --- |
| 0:00 | Opening post suggests ambitious speed, code-size and testing challenges. | Confirmed interpretation by both readers; only performance is demonstrated. |
| 0:10–0:18 | 200,000 log lines, 17.4-second baseline, three variants with three fresh sessions each. | Confirmed reading of the experiment's setup. |
| 0:25–0:40 | Ordinary request reports 24–42×; 100× request reports 49–58× with an impossibility claim. | Confirmed reading of reported results, not independent reproduction. |
| 0:47–0:53 | Strong target plus unchanged tests, before/after timing, and justification of limits. | Confirmed for the performance example. |
| 0:55–0:59 | Selective parsing/aggregation example and reported 104–130× range. | Confirmed; reconsider required work while preserving semantics. |

Here “confirmed” means two independent interpretations of the same footage agree. Full code,
data, raw timings, environment, complete patches and passing test evidence were not supplied.
The reel neither establishes universal gains nor isolates which condition caused them.

## How the pack uses the idea

The owner's clarification sets the broader goal. An agent can stop at the first acceptable
result or keep refining an approach that cannot deliver the quality the task deserves. The
skill asks the agent to imagine a stronger outcome, question what it has taken for granted,
give a materially different approach a fair trial and finish the best work it can within scope.
A qualitative comparison can be decisive. The writing, design and analysis cases are pack
adaptations. The reel illustrates one engineering application.

## Engineering adaptations

| Behavior | Adaptation and acceptance check |
| --- | --- |
| Stretch goal with a preservation contract | Use the user's metric and existing semantics; a faster candidate that drops validation is rejected. |
| Keep existing tests intact | Preserve assertions, fixtures and coverage; allow additive regression cases that expose new failure risks. |
| Comparable measurement | Match workload and timing boundaries; reject a cached or partial computation presented as equivalent whole-operation timing. |
| Evidence for a limit | Separate observed best, bottleneck and a conditional/formal bound. A plateau alone must not become “impossible.” |
| Stopping judgment | Check how a gain affects the whole task. Honor agreed limits and preserve useful verified improvements. |
| Other engineering challenges | Code-size, bug-property and invariant modes extend the opening suggestions; they were not validated by the video experiment. |

The skill is model-independent and installs no provider, profiler, benchmark package or agent
service. Its small evaluation fixture is original synthetic code, not the reel's program. That
fixture tests execution discipline and correctness; it cannot reproduce the creator's results.
