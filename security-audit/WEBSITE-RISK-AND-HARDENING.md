# Website risks and authorized hardening

Use this companion for a website launch-risk review or a request to fix website security. Load only the linked domain companions needed for the site's actual features. The checklist is a starting point, not a complete security certification.

## Scope and evidence

Read the repository instructions, current diff, entry points, middleware, schemas, migrations, server actions, background jobs, and deployment configuration relevant to the request. Record the reviewed revision and preserve unrelated work. Trace browser input to the server's last authorization or state-change decision; hiding a control in the UI does not enforce a boundary.

For each applicable item below, record: feature and source location, caller and affected resource, actual control, evidence or missing fact, proposed fix, and verification outcome. Use `not applicable` only when source supports the feature's absence; use `not assessed` for inaccessible or unreviewed surfaces. A missing backend or unseen provider policy is an explicit gap, not a pass. A public URL alone cannot establish backend safety: request source or owner-supplied evidence without probing the deployed service.

Distinguish confirmed defects, source-grounded hypotheses needing validation, and optional hardening. Only confirmed findings receive severity, under SKILL.md's evidence contract. Check a normal authorized path as well as the rejected adversarial path. Keep applicability separate from remediation status (`unchanged`, `changed and verified`, `changed but unverified`, or `owner action required`). Never mark a fix verified just because a patch was written.

## Fourteen checks from the reel

### 1. Administrative routes and actions

Trace admin pages, APIs, server actions, exports, and jobs to server-side authentication and role/capability checks. An exposed login page or a route named `/admin` is not itself a vulnerability. Deny unauthorized operations at the handler or trusted service, including direct calls that bypass the UI. Locally check anonymous, ordinary-member, and authorized-admin principals against the same dummy resource. Route obscurity and a browser redirect are insufficient fixes.

### 2. Object and tenant authorization

Follow IDs from URLs, request bodies, queries, bulk operations, and downloads. Derive requester identity from verified authentication and constrain every object operation to authorized ownership, membership, or policy. Test two dummy users/tenants and both read and write paths. UUIDs, parameterized SQL, and a client-supplied tenant ID do not replace authorization. Inspect RLS policies and privileged service-client bypasses where relevant; missing deployed policy remains unverified. See [DATA-ISOLATION-AND-LIFECYCLE.md](DATA-ISOLATION-AND-LIFECYCLE.md).

### 3. Credentials exposed to the browser

Inspect client imports, public environment prefixes, generated bundles available locally, source maps, and network-call construction. Distinguish intentionally publishable identifiers/keys from privileged credentials by their documented authority; a key-shaped string is not sufficient evidence. Keep privileged calls and credentials server-side with least privilege and authorization. For a real exposure, identify rotation/revocation as an owner action unless already authorized and supported; removing a string alone does not revoke access. Never print credential values or test them against a provider. See [CLOUD-AND-DEPLOYMENT.md](CLOUD-AND-DEPLOYMENT.md).

### 4. Client-controlled prices and order totals

The server must calculate totals from trusted products, prices, currency, discounts, tax, and shipping rules. Validate that a selected SKU or provider price ID belongs to the intended product and allowed purchase, rather than accepting arbitrary IDs or submitted totals. Use the project's correct money representation and rounding. Verify tampered totals/currencies cannot alter the authoritative order while ordinary checkout still works. Preserve legitimate price changes and discount rules.

### 5. Invalid quantities and arithmetic

Validate type, finiteness, integer requirements, minimum, maximum, inventory, and arithmetic bounds before charging or updating balances. A normal purchase cannot use a negative quantity to create a credit. Where zero means removing a cart line, keep that behavior separate from a purchasable order line. Reject fractions, overflow, and coercion surprises; do not silently clamp them into a different purchase. Refund/return flows require their own authorization and limits. Exercise boundary values with dummy inventory and no real payment.

### 6. Forged payment completion

A success URL, client callback, submitted `paid` flag, or unsigned event cannot authorize fulfillment. Use the provider's supported authenticated server-side payment evidence. For signed webhooks, verify signatures and replay/timestamp rules using the required bytes (Stripe requires the raw body) before acting; fail closed when verification configuration is missing. Bind successful status, order, expected amount/currency, merchant/account, and test/live environment to server-owned state. Handle delayed, duplicate, concurrent, and out-of-order events with idempotent state transitions and durable fulfillment retries; marking an event handled before its effects are durable can lose orders. Check invalid evidence, mismatched orders, and duplicate delivery using provider-compatible local fixtures; no live charges or external event replay. See [WEB-PROTOCOL-AND-AUTH.md](WEB-PROTOCOL-AND-AUTH.md).

### 7. Repeated coupons, credits, and one-time actions

Locate redemption eligibility, expiry, per-user/global limits, and benefit application. Enforce the intended rule atomically with a transaction, unique constraint, or conditional update; a separate read-then-write check is raceable. Bind idempotency keys to the authenticated caller and operation. Use a small bounded concurrent local fixture to demonstrate only the allowed benefit is granted, including retries and rollback. Do not perform a hundred requests against a deployed site. Review existing data before proposing a uniqueness migration that could reject legitimate records.

### 8. Signup and profile privilege injection

Inspect signup, invitations, profile updates, and object binding for mass assignment. Allowlist caller-editable fields; derive roles, tenant membership, verification flags, balances, and entitlements from trusted policy. Avoid spreading arbitrary request bodies into persistence. Verify an added privileged field cannot grant authority, while allowed profile fields still save. A field allowlist does not replace authorization to edit the object. See [WEB-PROTOCOL-AND-AUTH.md](WEB-PROTOCOL-AND-AUTH.md).

### 9. Guessable or reusable login codes

Inspect generation, storage, lifetime, recipient/purpose binding, resend behavior, verification attempts, and atomic one-time consumption. Use cryptographically secure generation and protected storage appropriate to the low entropy of short codes. Bound attempts per account/challenge with appropriate broader abuse controls; an IP-only or single-process counter is insufficient for a distributed deployment. Prevent unlimited reset of the guessing budget via resend, avoid permanent attacker-triggered lockout, and avoid code/account disclosure in responses or logs. Check expiry, exhaustion, wrong purpose, and concurrent reuse locally. Preserve legitimate recovery. See [WEB-PROTOCOL-AND-AUTH.md](WEB-PROTOCOL-AND-AUTH.md).

### 10. AI prompt injection crossing a boundary

Treat prompts, retrieved text, uploads, and model output as untrusted. Trace actual tool execution, data retrieval, URLs, rendering, and secrets. Enforce caller authorization, argument constraints, allowed actions/destinations, and least privilege in deterministic code outside the model; keep consequential actions within the user's authorization. A model obeying hostile text is not automatically a security finding without an unauthorized effect. Test with a stub model and dummy tools/data; a system-prompt warning or keyword filter alone is not a fix. See [AI-AND-LLM.md](AI-AND-LLM.md).

### 11. Stored or reflected script injection

Trace usernames and other user-controlled fields to all renderers, including admin views, email previews, Markdown, and raw HTML sinks. Keep framework escaping, use context-appropriate encoding and safe DOM APIs, and sanitize deliberately supported rich HTML with an appropriate maintained sanitizer. Validate URL schemes where values become links. Test ordinary text and a harmless local marker across distinct dummy viewers. Do not rely on stripping a single tag, CSP alone, or treating intended same-user editing as cross-user execution. See [CLIENT-SIDE.md](CLIENT-SIDE.md).

### 12. Unsafe file uploads

Check authorization, supported formats, actual decoding/signatures, byte and decoded-size limits, generated storage names, path handling, and download access. Extensions and client MIME alone cannot establish a photo's type. Re-encode supported raster images when appropriate; do not process unbounded files or quietly break intentionally supported SVG/documents. Store files outside executable paths and serve active content with suitable isolation and response headers. Verify spoofed types, unsafe paths, oversize input, and a normal supported upload using bounded inert local fixtures. See [ATTACK-CLASSES.md](ATTACK-CLASSES.md) and [RESOURCE-EXHAUSTION-AND-AVAILABILITY.md](RESOURCE-EXHAUSTION-AND-AVAILABILITY.md).

### 13. Secrets in Git and published artifacts

Inspect tracked configuration, relevant available history, and artifact rules without echoing discovered values. Record only location, credential class, and non-secret evidence. `.gitignore` prevents future additions but does not untrack files or erase previous commits. Replace real credentials with safe templates and secret injection; list prompt revocation/rotation, affected credentials, and log review for the owner. Coordinate any authorized history rewrite separately because clones, forks, caches, and deployed bundles may retain copies. Never claim deleting `.env` repaired a leaked credential. See [SUPPLY-CHAIN-AND-RELEASE.md](SUPPLY-CHAIN-AND-RELEASE.md).

### 14. Database injection and exposed data access

Trace query construction, raw ORM helpers, RPCs, database permissions, and client-accessible database policies. Bind values with parameterized queries; use fixed mappings/allowlists for dynamic identifiers that cannot be bound. Preserve tenant/object authorization independently of injection prevention and use least-privileged database roles. Test a harmless literal input and unauthorized dummy-row access locally; do not dump data or query a public database. An ORM, hidden API URL, or restrictive browser CORS policy is not proof of protection. See [ATTACK-CLASSES.md](ATTACK-CLASSES.md) and [DATA-ISOLATION-AND-LIFECYCLE.md](DATA-ISOLATION-AND-LIFECYCLE.md).

## Implementing authorized fixes

1. In review-only mode, report findings and smallest proposed fixes without editing target source. In hardening mode, use the user's existing authorization to patch applicable local defects; do not ask again for routine scoped edits. Separate optional defense-in-depth changes from confirmed defect repairs. Do not add features merely to satisfy this checklist.
2. Prefer the existing framework's authentication, validation, database, and provider mechanisms. Fix the trusted decision point and all affected callers. Keep normal behavior intact. Derive event types, status values, signature inputs, and caller contracts from source and current provider documentation; do not invent an adapter convention and make tests agree with it. If a required contract is unavailable, complete the independent supported fixes and identify the blocked repair and exact missing evidence. State when a proposed dependency, schema migration, or policy change needs additional scope or deployment work; do not invent provider settings or silently apply destructive migrations.
3. Add focused regression coverage for each changed boundary, including an allowed path and a rejected path; include concurrency/retry cases for one-time state. Execute target-controlled tests only with every sandbox control in SKILL.md. Without that sandbox, source edits and test authoring may proceed, but tests remain unrun and the repair remains unverified. Do not weaken tests or report a static review as a runtime pass.
4. For hardening tests, the parent allocates per-run scratch outside the target and follows SKILL.md's Write isolation procedure for any retained target-produced evidence. Hardening agents remain read-only; the parent alone applies source edits. Execution cannot access the working checkout as writable or inherit credentials. Delete disposable target-produced output after extracting permitted evidence.
5. Review the final diff for bypass paths, changed behavior, secret exposure, and unrelated edits. Record the changed source revision/worktree state separately from the audited revision. Do not rewrite an original audit report to imply it validated a later patch. Reassess changed boundaries and state precisely what was verified.
6. Provider-side rotations, dashboard settings, database policies, and deployment checks remain named owner actions unless specifically authorized and safely supported outside this source/local workflow. Do not infer push, deployment, or permission to probe a live site from permission to harden source. Stop retries after a repeated blocker and give the exact remaining action.

## Other applicable website obligations

For legal disclosures, consent, subscriptions, marketing email, child-directed services, or user-upload takedown handling, use the pack's `goosnav-website-legal-audit` skill when available. If it is unavailable, identify the gap instead of inventing compliance. A privacy policy should accurately describe actual data practices and have a quiet, accessible link; required disclosures or consent must still be sufficiently clear and prominent. A privacy page, cookie banner, or disclaimer does not secure a vulnerable endpoint or prove legal compliance. Keep privacy/legal findings distinct from technical security evidence.

Beyond the reel, follow the applicable existing companions for sessions, CSRF, SSRF, dependencies, backups, logging, and availability. Name additional scope explicitly; these fourteen checks do not exhaust a website's attack surface.

## Deliverable

For reviews, lead with findings and evidence gaps; for hardening, lead with the defects repaired and their remaining limits. Include a compact applicability/evidence table for the fourteen checks when reviewing the whole checklist, changed files and enforced invariants where applicable, exact checks run and outcomes, unrun checks and blockers, and owner actions with the needed evidence of completion. For a focused request, report only its scoped items plus material adjacent discoveries. Never claim the website is secure, legally compliant, or production-verified based solely on this pass.

## Sources and maintenance

Starting point: [Ryan Naghibzadeh's website-risk reel](https://www.instagram.com/reel/DgEnfQmuViz/), caption “Vibe code safely”, reviewed 2026-11-24. The fourteen topics above map in order to the on-screen checklist visible at approximately 00:24 of the 30-second video. This reference paraphrases and expands that visual checklist; it is not an audio transcript. Treat social-media demonstrations as leads, not evidence of a defect in the user's site. Do not retain downloaded video or signed media URLs in the skill.

Implementation guidance checked against these primary sources on 2026-11-24. Consult current framework/provider documentation when implementing provider-specific behavior:

- [OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [mass assignment](https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html), and [authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html).
- [Stripe webhooks: signature validation, duplicate delivery, and event ordering](https://docs.stripe.com/webhooks).
- [OWASP XSS prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html), [file uploads](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html), and [SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html).
- [OWASP prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html).
- [GitHub: removing sensitive repository data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).
