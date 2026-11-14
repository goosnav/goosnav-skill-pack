# Optional commercialization — read only after explicit continuation

This reference describes a later development choice. It is not a list of work to
scaffold into the open release. Keep it in the skill, not in generated product
source, migrations, configuration, dependencies, roadmap, or customer copy unless
the owner explicitly asks for that planning or implementation.

## What preparation already exists

The open app's ordinary separation of domain logic, application commands, browser
UI, persistence, files, and delivery adapters makes later changes possible. It
does not need account-shaped placeholders or abstract `AccessPolicy`/
`EntitlementProvider` interfaces that always return true. Avoid even dormant trial
flags, paid-tier enums, Stripe/Supabase installs, empty login routes, billing env
variables, upgrade buttons, or license checks.

Keeping the product free forever is a complete valid outcome. Do not infer a
commercial request from “production-ready,” “productize,” a release acceptance,
or the fact that this reference exists. An explicit request for accounts alone
also does not authorize payments.

## Define the later offer before implementing it

When continuation is explicit, resolve only the decisions needed for that request:

- Is payment for hosted access, a download, ongoing services/support, or specific
  new capabilities? Is it a subscription or a one-time purchase?
- Does the existing open edition remain available? What access do existing users
  retain, and how do existing editable files and local workflows continue working?
- Does the local edition remain account-free, require a one-time download purchase,
  or need an explicitly requested activation/offline-license model?
- What data, if any, moves to a server? Who can access it? What are the recovery,
  export/deletion, support, and offline expectations?

Record a bounded commercial change contract and migration/rollback plan. Preserve
existing licenses and promises; free public access is not itself a source-code
license, and paid hosting is not a reason to silently relicense existing work.
Check current provider capabilities and applicable terms when selecting services.

## Enforce access at a real trust boundary

Introduce authentication and purchase/subscription authorization in a hosted
service or edge layer outside the domain core. Choose the smallest topology that
supports the actual offer; do not automatically add organizations, jobs, quotas,
an admin hub, or multiple pricing tiers.

Authentication establishes identity. Authorization checks whether that identity
can use the protected resource. Payments inform that decision; a client-controlled
boolean or a success-page URL cannot establish it. Keep provider secrets server-side
and validate sessions/ownership wherever protected data or operations are served.

For a private hosted browser app, enforce the intended gate before serving its
protected pages/assets as well as any protected API. Hiding navigation, relying on
CORS, or checking a flag in downloaded JavaScript is not access control. If selling
server-backed services, enforce their entitlement on the server for each relevant
operation. Keep the client domain code shared where it still applies.

A fully client-side program already downloaded by a user cannot provide reliable
remote revocation while staying entirely offline and under that user's control.
Protecting future hosted access or downloads is different from retroactively
locking an open local copy. Do not promise strong DRM from obfuscation or a
client-only subscription flag. Do not break existing files to create a paywall.

## Billing and identity, only as selected

Use a proven identity service/library and a payment provider's supported checkout
flow rather than handling raw payment credentials in the app. Keep test and
production environments separate and scope credentials to the actual service.
Define account recovery and session expiry before treating login as complete.

Grant access using server-verified payment state. Verify webhook authenticity,
process events idempotently, reconcile reordered/missed events, and never grant
durable access solely from a browser redirect. Test the offer's relevant states:
successful purchase, renewal, cancellation, failed payment, refund/revocation,
duplicate notification, and recovery. Define grace and downgrade behavior rather
than letting provider timing accidentally decide it. Do not double-charge retries.

Include readable customer-facing access status, receipts/provider portal where
appropriate, and an export/recovery path consistent with the promise made. Avoid
blocking a user's own data export solely because a subscription state changed
unless that restriction was explicitly chosen and is permissible.

Do not upload local projects or add analytics merely because accounts now exist.
If cloud storage or collaboration is separately requested, add ownership/isolation,
backups, deletion, and migration tests for that feature. Keep local and hosted data
boundaries explicit.

## Local and hosted editions remain one product

A paid download can be gated at the storefront while the downloaded application
keeps running locally without accounts. A subscription website can coexist with
an openly available local edition. If the owner chooses a licensed local edition,
design signed licenses, offline grace, clock/expiry behavior, recovery, and updates
as a separate scope; do not quietly convert the old local copy into one.

Reuse the core, project format, and build/release process. Isolate commercial
adapters and policy from calculations and document editing. If separate editions
become necessary, produce them from deliberate, documented build composition,
not a second drifting application repository. Test old files, saved data, existing
open distribution, and both delivery forms after the change.

The later release is a new candidate with its own auth, payment, migration, and
operational evidence. The open-release tests do not certify these added services.
