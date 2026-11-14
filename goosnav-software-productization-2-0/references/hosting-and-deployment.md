# Hosting and deployment

## Pick the actual target

A first-release website is the real shared tool, freely accessible by URL. It is
not a marketing page pointing at a local-only implementation. Choose a static host
that can deliver the app's assets, headers, routes, and media requirements. Keep
domain setup and deployment secrets outside the browser build.

Record the repository root, install/build command, output directory, build runtime,
pinned deployment CLI, provider project/product, and route/base-path policy. Use the
repository's existing package manager and lockfile. A typical JS clean check is
`npm ci` followed by the project's test/build scripts; those are developer/CI steps,
not customer launch steps. Confirm dependencies and assets are redistributable.

Inspect a failing pipeline stage before changing code. In Paint, compilation
succeeded; `wrangler deploy` failed while attempting automatic framework setup.
The repair was explicit static-assets configuration and a pinned CLI. Adding a
Vite plugin or a fake `plugins` array would have addressed the setup symptom while
introducing an unnecessary integration.

## Cloudflare: Pages versus Workers Static Assets

For **Pages Git integration**, configure the actual build command and output
directory (often `dist`) in the Pages project. Do not blindly use `wrangler deploy`
as a Pages command. If direct uploading Pages instead, choose its documented Pages
deployment flow. Keep the chosen flow explicit and verify its current behavior.
See [Pages Git integration](https://developers.cloudflare.com/pages/get-started/git-integration/).

For **Workers Static Assets**, commit a configuration pointing at the existing
build. Illustrative `wrangler.jsonc`, to adapt and validate with the locked CLI:

```json
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "name": "product-name",
  "compatibility_date": "2026-11-14",
  "send_metrics": false,
  "assets": {
    "directory": "./dist",
    "not_found_handling": "single-page-application"
  }
}
```

Use the actual project name and a tested compatibility date. Choose SPA fallback
only for an app whose routes need it. This mode can publish assets without an
application Worker entrypoint or server-side domain logic. Check the current
[asset configuration](https://developers.cloudflare.com/workers/static-assets/binding/).
Install/pin Wrangler in the project and lockfile; do not let `npx` fetch an arbitrary
new CLI and mutate the project during CI deployment.

For a CLI version supporting these flags, run the pinned executable's
`wrangler deploy --dry-run --no-autoconfig` against the frozen build. Confirm current
CLI help for the chosen version. Treat automatic framework setup during a release
job as a configuration problem, not permission to rewrite the app. A dry run makes
no claim about credentials, upload, DNS, or live browser operation.

## Assets and response headers

Verify the current per-file/count limits for the selected host. Cloudflare Pages
documents **25 MiB (26,214,400 bytes) per asset**, checked 2026-11-14. Do not carry
that number forward unchecked or assume another product shares it. Measure every
emitted file, especially WASM and language runtimes. Transfer compression alone
does not make an oversized source asset acceptable. Trim a proven engine's build
or choose a compatible serving arrangement; reverify functionality, isolation,
licensing, and offline behavior after the change. See [Pages limits](https://developers.cloudflare.com/pages/platform/limits/).

When the app needs cross-origin isolation, a Cloudflare `_headers` file in the
emitted asset directory can contain:

```text
/*
  Cross-Origin-Opener-Policy: same-origin
  Cross-Origin-Embedder-Policy: require-corp
  Cross-Origin-Resource-Policy: same-origin

/
  Cache-Control: no-cache
/index.html
  Cache-Control: no-cache
/offline-sw.js
  Cache-Control: no-cache
/offline-manifest.json
  Cache-Control: no-cache
```

Adapt filenames and policy to the app. These are conditional response rules, not
a requirement to add offline files to a product that does not have them. Ensure
the build copies the file; development-server header settings do not deploy it.
Cloudflare applies these rules to asset responses, not arbitrary Worker-generated
responses. Avoid overlapping contradictory cache rules. See [static headers](https://developers.cloudflare.com/workers/static-assets/headers/).

Verify HTML, modules, workers, fonts, WASM, and required cross-origin resources
under actual serving conditions. Check `crossOriginIsolated` and perform a real
threaded operation when required. Do not add permissive CORS as a substitute for
understanding resource isolation. Recheck popup/login flows if an account layer
is explicitly introduced in a later iteration.

Keep entry HTML, update manifests, and service workers fresh; fingerprinted
immutable assets may use long-lived caching. Test root and physical-index
canonicalization, reload on real routes, missing asset errors, MIME, and range
requests when media uses them. Do not return a successful HTML fallback for a
missing module or WASM file. Local serving and offline cached responses need the
same relevant semantics.

## Other static hosts

Keep the compiled app portable. Translate the serving contract into the selected
host's header/routing configuration and verify it, rather than creating another
frontend or embedding provider SDKs into domain logic. If a host cannot supply a
required capability, say so and choose a supported arrangement within scope; do
not advertise equal support from an untested upload.

A plain production static-server smoke test helps expose provider assumptions.
It does not certify every hosting platform. Do not provision a second host, buy a
domain, or create new paid services merely to demonstrate portability.

## Delivery evidence

Keep four results separate:

1. A clean checkout builds and passes meaningful tests.
2. The actual static host/preview serves the candidate with working workflows.
3. The provider accepts the exact revision/artifact and reports a successful deploy.
4. A browser opens the actual hosted URL and completes the customer journey.

When publishing is authorized, perform it and inspect the resulting deployment
status. Then verify the live URL, exported output, and relevant capability/offline
behavior. A remote green build is valuable evidence but not a live workflow test.
If credentials fail, stop the attempted push/deploy and report the exact operation
and blocker; do not change access settings, fabricate success, or force-push.
For a readiness-only task, hand off exact deployment instructions and mark live
hosting UNTESTED instead of creating an approval ceremony for unrelated work.
