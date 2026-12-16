# Evidence and delivery contract

Keep a small audit in chat unless the user requests a saved report. Follow an existing repository documentation convention when a report belongs there. Do not force a new legal-document suite or compliance platform.

Scale the report to the evidence and changes. For a small site, use a brief scope paragraph, a compact matrix covering privacy and the six conditional checks, and short repairs/tests and owner-action lists. Combine repeated access limitations and source dates in one place. Cite legal authority for substantive claims and unresolved applicable risks; absent features need only their evidence and reason. Expand issue details when the risk or implementation needs them. A two-line repair should remain easy to review.

## Source triage

The optional [local locator](../scripts/locate_flows.py) reports up to 40 matching lines per area plus counts of additional matches and skipped items. It searches common source, template and configuration extensions, including tests and examples. It skips hidden paths, symlinks, common dependency and build directories, files over 2 MB and some minified files. Check the script for the exact scope. Follow up with targeted searches in omitted formats, generated bundles and deployed configuration as needed. Review path names for sensitive details before sharing them.

For example, run `python3 scripts/locate_flows.py evals/fixtures` from this skill directory and inspect the synthetic files as text. Never send form data to the fixture URLs.

- `index.html:6` references a Google stylesheet. Trace the resulting font requests in an authorized environment before claiming an actual transfer. A system font would remove this dependency.
- `index.html:14` loads `replay.js`. Its input listener at line 2 posts the field value at lines 3–5. Removing that script include would stop this code path. Keep the separate local preview and test that typing still updates it without outbound requests.
- `privacy-site/index.html:9` also listens for input. It only updates text on the page. Close that lead after inspecting the handler. A source scan cannot rule out other scripts added by the host.

For each real finding, connect the initiating action to the receiving system. Record whether the event happened before a choice, after rejection or after withdrawal. Identify the smallest change that would stop the unwanted behavior and the observation that would demonstrate it worked. Where a provider controls the last step, name the exact artifact needed, such as a rendered campaign or cancellation event.

## Required report content

Lead with what changed and what still needs a decision. Include:

1. **Scope.** Site, environment, audit date, repository revision/working changes where relevant, audiences/locations, access supplied, and unavailable surfaces. Separate supplied assertions from directly observed evidence.
   For an evidence-only request, qualify no-feature results as “based on supplied facts; not independently verified.” Those facts can support a provisional no-change decision; they do not verify positive claims about provider suppression, consent or billing behavior.
2. **Coverage matrix.** Privacy-policy presence, discoverability and truthfulness plus the six conditional areas, including those absent or unresolved. For privacy, separate the requested product baseline from statutory applicability and any additional essential-control findings:

   | Area | Applicability + reason | Observed evidence / gap | Technical finding | Remediation state |
   | --- | --- | --- | --- | --- |
   | One row per check | APPLIES / POTENTIALLY APPLIES / NOT APPLICABLE / UNKNOWN | File:line or URL + reproduction; missing access | ISSUE OBSERVED / NO ISSUE OBSERVED / UNVERIFIED | FIXED AND VERIFIED / CHANGED, UNVERIFIED / RECOMMENDED / OWNER/COUNSEL ACTION / no change needed |

   Applicability and finding are independent: an observed remote request can coexist with uncertain jurisdiction. “No issue observed” is bounded to tested behavior, not an assertion of compliance. If a material subcheck is unverified, keep it visible within the row instead of giving the whole area a green result.
   For browser/provider behavior, source-only removal is `CHANGED, UNVERIFIED`; describe any successful static check separately. Use `FIXED AND VERIFIED` when the relevant behavior has been exercised at the stated boundary, while keeping untested deployment/provider boundaries explicit.
3. **Evidence for each issue.** Behavior and reproduction, source citation and access date, jurisdiction/conditions, confidence, and practical priority. Distinguish a confirmed technical defect from possible legal exposure. Prioritize sensitive-data leakage or unexplained charges without speculative fines or a made-up legal score.
4. **Repairs and verification.** Changed paths/configuration and purpose; exact commands/actions and observed results. State the environment and whether provider behavior was actually exercised. Failed tests and unavailable tools remain explicit.
5. **Owner/counsel actions.** Action, responsible role, destination/provider URL, required information and proof to obtain. Examples: supply valid postal address and confirm final ESP footer; verify DMCA legal entity and directory entry; decide audience classification; approve actual trial/renewal terms. Separate a missing fact from a missing authorization.
6. **Residual scope.** Identify unresolved checks and affected flows, including unconfirmed privacy facts or notice/choice obligations. Say once that this is technical risk triage, not legal advice, and direct the specific unresolved legal decisions to qualified counsel. These checks do not exhaust privacy, security, consumer, accessibility, tax or content obligations; expand essential controls only when the actual site warrants them. Policy presence is not an FTC-compliance certificate.

## Verification selection

Use the existing project's meaningful checks and a focused regression for changed behavior. Do not install a new browser/test framework solely for this skill. If a browser, backend or provider is unavailable, perform useful source/static checks and mark the corresponding runtime behavior unverified. Synthetic evaluation examples are never evidence about a real site.

| Boundary | Useful evidence | Insufficient alone |
| --- | --- | --- |
| Privacy policy / essential controls | Direct route and footer access; mobile/keyboard/readability review; statements matched to verified data practices; applicable collection notices and functional rights/consent controls | A footer anchor alone, invisible text, generic promises, policy acceptance presented as consent, or unverified vendor/retention claims |
| Children | Synthetic age/consent cases through actual account endpoints; pre-collection network/storage inspection | Age field, 13+ terms, client-only validation |
| Fonts | Uncached browser trace with request initiators and rendering on routes/embeds | Package name, regex scan, CSP block errors, cache hits |
| Replay | Requests/payloads/storage across unchosen, dismiss, reject, accept, withdraw and navigation states; synthetic marker inspection | Banner screenshot, zero-cookie claim, vendor marketing assurance |
| Email | Rendered provider output plus suppression at real send boundary after opt-out, retries and re-import | Footer in unused template, dead unsubscribe anchor, local mock presented as ESP proof |
| Renewal | Actual consent view plus backend/provider sandbox charge, acknowledgment, notice and cancellation lifecycle | Pricing page screenshot, terms link, cancel UI that leaves renewal active |
| DMCA | Matching current directory designation and reachable published agent; synthetic operational intake | Email address alone, blank policy template, assumption that cloud host covers operator |

Network captures can contain credentials and personal data. Prefer endpoint/timing summaries and redacted synthetic payloads to raw HAR exports. Do not send real child data, uploads or replay recordings to third-party analysis tools. Do not transmit synthetic password markers to a live recorder just to prove the defect: use an authorized local/sandbox setup or inspect existing configuration safely.

## Example of bounded delivery

“The main font is bundled locally, but the FAQ iframe made a browser request to a font CDN. Changed the widget setting in the local build; the uncached homepage/widget trace now has no requests to that CDN. Other routes were not accessible. GDPR applicability remains provisional pending operator and targeting facts. The ESP template and official agent designation could not be inspected; neither check is marked passed.”

This is a reporting example, not an observation about the user's site.
