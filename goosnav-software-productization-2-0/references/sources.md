# Sources and scope

Owner request: 2026-11-14. Create a successor protocol for one repository delivering
an intuitive local software application and accessible hosted web application.
The initial iteration is free/open to use. Commercial accounts/payment gating is
only a later explicitly selected development path, with no dormant restrictions
or commercial scaffolding in a product that remains open.

## Internal lessons

The original `goosnav-software-productization` contributes stable launcher/payload
separation, customer-oriented packaging, target-system verification, clear failure
recovery, and the distinction between candidate and owner acceptance. Its mandatory
Python bootstrap, postponed hosted milestone, and commercial default are not
defaults of this successor. The original skill is archived outside the active pack.

The gsnv-paint work contributes a static browser build shared with local serving,
explicit assets-only hosting, origin-aware recovery, worker/WASM asset readiness,
complete offline/update journeys, and customer-centered Save/export behavior.
Source records are pinned to commit
[`1003aa7`](https://github.com/goosnav/gsnv-paint/commit/1003aa7496408f33feba8002b40f683f506d614d):

- [Cloudflare failure and repair](https://github.com/goosnav/gsnv-paint/blob/1003aa7496408f33feba8002b40f683f506d614d/dev/CLOUDFLARE-DEPLOYMENT.md).
- [Offline/recovery evidence and retained failures](https://github.com/goosnav/gsnv-paint/blob/1003aa7496408f33feba8002b40f683f506d614d/dev/OFFLINE-WORKFLOW.md).
- [Source-launcher behavior](https://github.com/goosnav/gsnv-paint/blob/1003aa7496408f33feba8002b40f683f506d614d/launcher/start.mjs).
- [Save/export contract and real output checks](https://github.com/goosnav/gsnv-paint/blob/1003aa7496408f33feba8002b40f683f506d614d/dev/SAVE-EXPORT-UX.md).
- [Blur-triggered command activation repair](https://github.com/goosnav/gsnv-paint/blob/1003aa7496408f33feba8002b40f683f506d614d/dev/CHROME-COMMIT-ACTIVATION.md).

These references are evidence pointers, not dependencies on the Paint repository.
That checkpoint did not prove a finished universal native release or all original
editor functions. This skill strengthens the consumer packaging contract; it does
not claim that every proposed practice was already completed in Paint. No Paint
code, engines, icons, or fonts are bundled with the skill.

## First launch on a second computer

The December 2026 Art Bot report exposed two distinct failures. A checkout command expected a Python environment or package manager. The Mac build also opened a command through Terminal. Treat source helpers, native packaging, OS trust, a working graphical launch and completion of the actual task as separate checks. Do not assume which artifact a user received or which prompt they saw without evidence.

Check the intended distribution channel and OS versions before release.

- [Apple on opening downloaded apps](https://support.apple.com/en-us/102445) and [developer notarization](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution).
- [Microsoft on SmartScreen reputation](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation) and [PowerShell execution policy](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies).
- [MDN on file origins](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Same-origin_policy#file_origins).

## External deployment references

Checked 2026-11-14. Recheck the selected provider and CLI at implementation time;
service limits, flags, and dashboard flows can change.

- [Cloudflare Pages Git integration](https://developers.cloudflare.com/pages/get-started/git-integration/).
- [Cloudflare Workers Static Assets configuration](https://developers.cloudflare.com/workers/static-assets/binding/).
- [Cloudflare static response headers](https://developers.cloudflare.com/workers/static-assets/headers/).
- [Cloudflare Pages limits](https://developers.cloudflare.com/pages/platform/limits/)
  — 25 MiB per asset at review time; not a universal-host limit.

The skill's commercial reference is an architectural boundary and continuation
protocol, not a pinned payment-provider implementation or legal/license ruling.
Select providers and review current documentation only after that work is requested.
The skill package's own license does not set the license of generated applications.
