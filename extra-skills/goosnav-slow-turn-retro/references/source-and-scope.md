# Source and adaptation scope

Inspired by [@shinboson's post of November 26, 2026](https://x.com/shinboson/status/2125979023331189057), read on November 27, 2026. The full post was retrieved from the public X page and cross-checked against its public embed representation; the attached results graphic was inspected. This package paraphrases the operating idea and supplies an original implementation/verification contract. It does not redistribute the post or its image.

The source proposes a ten-minute trigger, passive-wait accounting, selective eligibility, a bounded recurring-work repair, completion-cost logging, and protection against losing the original answer. Its reported experiment is the author's observation, not independently reproduced evidence or an expected return for users of this skill.

This adaptation adds explicit setup versus diagnosis scope; version-specific adapter discovery; overlap-aware accounting when useful work accompanies a watcher; missing-evidence handling; failure-safe state persistence; bounded answer recovery; privacy limits; narrow rollback; and a distinction between benchmark estimates and realized benefit. The source's timings are configurable starting defaults, not universal optima.

The skill intentionally ships no universal transcript parser or ready-to-enable hook. Installed versions and observed local transcripts determine those implementations. A skill-package validation pass proves neither cross-agent hook compatibility nor real runtime latency. Do not activate automation merely by installing this skill.

For implementation, start with local version/help/configuration evidence and then the relevant current official vendor reference. [Claude Code's hook reference](https://code.claude.com/docs/en/hooks) documents event-dependent input/output and continuation behavior; consult the section matching the installed version. For other agents, discover the official reference instead of assuming the same JSON schema, configuration path, trust model, or continuation semantics.
