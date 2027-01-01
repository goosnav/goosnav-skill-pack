# Audit coverage

For a broad audit, consider every section. Record the applicable checks, evidence and gaps in one short coverage summary. Group irrelevant areas with a reason. Missing access leaves an applicable check unverified. For a focused request select only relevant sections. Resolve specialist names from installed skills or a matching pack checkout, including its supplemental skills. Read only the references that serve this product.

For example, an offline library can have versioned API, dependency, licensing and performance obligations without a public search surface. A public store needs checks across the search landing page, product selection, checkout, payment confirmation, fulfillment and cancellation. For money or external effects, use approved sandbox evidence and verify the resulting record, including duplicate delivery and recovery. Never place a live order as part of a review.

## 1. Intent, architecture and correctness

Use the acceptance criteria in the [audit method](../SKILL.md). Use `goosnav-codebase-architecture-flow` for unclear runtime paths, `goosnav-architecture-reset` for disputed assumptions and `goosnav-simple-systems` to test whether a layer protects a real requirement. Trace a concrete input through the active path. Identify the authoritative state and the component that can commit it. Compare output to independently known facts, including forbidden shortcuts.

Check what is reachable from a clean start. Try the most consequential boundary, cancellation, repeat or recovery case. Exercise real contracts between components. Distinguish simulated services from provider evidence. For APIs, check supported callers, version compatibility, response semantics and handling of partial failures. For AI systems inspect representative failures, uncertainty, repeatability, tool permissions, resource limits and fallback behavior. Verify the user's method constraints even when output looks convincing.

## 2. Code, tests and build

Use `goosnav-linting`. Inspect manifests, lockfiles, project instructions and CI. Identify the actual check-only formatting, lint, type, test and build commands. Review commands for side effects before running them. Use an approved isolated copy if checks write files. Compare scope with the release target. Record commands, versions where relevant, exit status, skipped suites, exclusions and warnings. Distinguish an unavailable tool, an existing failure and a new regression. Avoid autofix during review.

Sample a critical unit contract, the integration boundary and a real end-to-end result. Inspect assertions for false positives, stale snapshots, mocks replacing the disputed operation and tests that only count rows or check success messages. Use a known wrong result to test the assertion in isolation where safe. Keep the baseline intact. Use `goosnav-parent-verification` when reconciling delegated work.

## 3. Cybersecurity and supply chain

Use `security-audit` in guidance mode for a release's defensive control review. Keep this pass within authorized review of implementation, configuration, control records and existing safe test evidence. Observe the specialist's execution safeguards. No active probing, credential testing, exploit attempts or live-system changes. If safe execution is unavailable, review evidence statically and identify missing assurance. A general release review does not imply a penetration test.

Identify protected data, trusted decision points, roles and service permissions. Compare expected access with documented enforcement and approved allow/deny test results for ownership or tenant separation. Review session handling, input and output safeguards, file handling, secret storage, sensitive logs, default permissions and recoverability. Check dependency provenance, lockfile integrity, release artifacts and existing advisory reports against the versions actually shipped. Verify material advisory claims with current vendor sources. Keep sensitive detail private and recommend a defensive correction plus a regression check. See [OWASP ASVS](https://asvs.owasp.org/) for web controls and [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) for development and release practices.

## 4. Privacy, rights and legal exposure

Use `goosnav-website-legal-audit` for sites and apps. Identify audiences, jurisdictions and actual data flows from the first visit, including refusal or withdrawal. Check the reachable privacy policy against collection, sharing, third parties, retention and deletion. Treat the policy check as a product baseline. Assess children's data, remote fonts, session replay, marketing email, subscription renewal and hosted uploads separately where applicable. Include material pricing, cancellation, accessibility, content rights, dependency licenses and distribution obligations relevant to the product.

Distinguish observed behavior, an applicable duty, a public promise and a question for counsel. Verify current law and effective dates with primary sources for the relevant jurisdiction. [FTC privacy guidance](https://www.ftc.gov/business-guidance/privacy-security) is one US starting point. Cite the source and check date for material claims. Unknown jurisdiction or missing provider evidence stays explicit. Avoid legal verdicts and speculative damages.

## 5. Search visibility

Use `goosnav-seo-optimization` for public content intended for discovery, including public pages beside a private app. Compare a representative landing page, detail page and intended exclusion. Check responses, redirects, crawl directives, indexing directives, canonical URLs, sitemap, internal links, rendered content, titles and structured data against the actual offer. Check page experience and query fit. Preserve private and staging boundaries. Search directives cannot substitute for access control.

Separate source intent, live crawlability, index eligibility, actual indexing, search visibility and conversion. Check authorized console evidence when available. A local build cannot establish ranking. Keep console submissions and DNS changes outside review. Consult [Google Search technical requirements](https://developers.google.com/search/docs/essentials/technical) for current criteria.

## 6. Quality control

Apply `goosnav-quality-control` in review mode. Evaluate the work at the intended size, speed, input method and workload. Return observed defects, measurable regressions, craft judgments and unknowns separately. Where helpful, use `goosnav-persona-study` for uncoached first use. Keep simulated attempts distinct from human research.

When installed alone, check the same tasks against the brief. Inspect maintainability, error handling, performance under realistic load, legibility, visual hierarchy, keyboard focus, zoom, narrow layouts and recovery states. Use the appropriate [WCAG criteria](https://www.w3.org/TR/WCAG22/) for accessibility. For motion, play at speed and inspect adjacent frames at impact, cuts and loop boundaries. For games, test controls, frame pacing and restart. Check final exports for fidelity and editability. Compare the weakest moment with a credible improvement and name what should survive. Promote violated acceptance criteria to release findings. Keep taste separate.

## 7. Data integrity, operations and delivery

Check duplicate submissions, concurrent or stale writes, partial failure, migration compatibility, backup restoration and rollback on safe fixtures as applicable. Use `goosnav-local-first-workbench` for local persistence. Compare response times, resource use and capacity with the declared workload. Inspect whether failures are visible to the user and diagnosable by the operator without exposing sensitive data. Identify missing monitoring, recovery ownership and release instructions when material.

Use `goosnav-software-productization-2-0` for app delivery. Inspect the exact release artifact, entry points and a cold start outside the development setup. For the pack's portable apps, verify all four launchers at both roots, run the package check and try the extracted download on promised targets. For hosted releases verify the actual deployed version, configuration and core journey when authorized. For libraries test a consuming project. For media open the delivered encoding. Report which environments, integrations and recovery paths remain untested.
