# Publish the right discovery files

For a public site with implementation in scope, ensure the production host serves a real `/robots.txt` and a current XML sitemap or sitemap index. Use the site's existing framework routes, CMS, plugin, static files or edge configuration. Keep one authoritative producer for each. Never edit a generated build as the only fix. For a private app, preserve access controls and limit discovery to genuinely public routes.

## Review the policy first

Check every relevant protocol, host and port separately. A subdirectory app may share a root file with unrelated products. Follow the [robots specification](https://www.rfc-editor.org/rfc/rfc9309.html) and [Google's parser rules](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec). Make a small table of intended and effective access by crawler for the homepage, key product page, deep article, required CSS/JS, a deliberate crawl exclusion and staging. Verify using the relevant engine's tooling where available.

- A specific matching group can replace the wildcard fallback. An unconditional `Allow: /` group for one crawler can silently drop shared restrictions. Keep exclusions in every relevant group. Check duplicate groups, longest matching path, case, trailing slash and query patterns. Avoid a redundant list of bot names.
- Keep the production file at the root, served as UTF-8 plain text with a successful direct response. Point `Sitemap:` at the absolute canonical XML URL. A successful response containing the SPA shell, a login screen or a challenge is broken. Inspect status, content type, body, CDN overrides and cache on the real host. Check the sitemap separately for parse errors and URL coverage.
- Robots directives are public. Never use them to protect secrets or advertise sensitive path inventories. Keep authentication and deliberate staging restrictions intact. To exclude an otherwise public URL from indexing, check that the crawler can see the relevant page or header directive. See [crawling and indexing](crawling-and-indexing.md).
- A blocked request may originate in the CDN, firewall, hosting bot settings or a rate limit. Use verified operator documentation and evidence from actual crawler requests. A spoofable user-agent string alone never justifies an access-control bypass.

## Search versus other uses

Check current provider documentation at use time. Examples reviewed 2026-12-17:

| Surface | What to inspect |
| --- | --- |
| Google Search and its AI features | Check Googlebot, canonical indexing, snippet eligibility, `nosnippet`, `max-snippet`, `data-nosnippet` and [Search Console inclusion](https://support.google.com/webmasters/answer/16908024). Preserve deliberate restrictions. [Google-Extended](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers) is a separate control. |
| Bing and Copilot | Check Bingbot access, indexing and actual [Bing reporting](provider-setup.md). |
| ChatGPT search | Check [OAI-SearchBot](https://developers.openai.com/api/docs/bots/) and applicable published network ranges. GPTBot governs training crawling separately. ChatGPT-User handles user-initiated requests and may operate differently. |
| Claude and Perplexity | Check [Claude-SearchBot](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) separately from ClaudeBot and Claude-User. Check [PerplexityBot](https://docs.perplexity.ai/guides/bots) separately from user fetches. |

Preserve the owner's training and reuse choices. A search visibility request alone does not authorize removing explicit bot exclusions. If an exclusion conflicts with the goal, explain the tradeoff before altering it. For example, when wildcard rules already permit the desired public pages, a separate `GPTBot` block can remain while OAI-SearchBot uses the wildcard policy. Confirm the live response after changes.

An `llms.txt` file is optional for an identified consumer. [Google's guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) says it is unnecessary for Google Search. If requested or useful for documentation, generate a concise list of maintained public canonical links with accurate descriptions. Exclude private material, keep it in sync and verify links. It cannot substitute for HTML, robots policy or a sitemap.

## Static sites without a generator

Use the [robots.txt starter](../assets/robots.txt) only for an approved globally open crawl policy. Its wildcard allows **all** crawlers, including training crawlers. Replace the example origin. For an existing crawl policy, merge only the needed change into its source. Never copy the broken files under `evals/fixtures/site` into a product.

For small static sites the optional [offline builder](../scripts/build_discovery.py) stages drafts from an explicit inventory. From this skill directory run:

```sh
python3 scripts/build_discovery.py /path/to/policy.json /path/to/new-draft
```

Use a new output directory outside the deployed tree. This creates `sitemap.xml` only. Append `--public-default` to also draft the permissive `robots.txt` when appropriate. The builder never overwrites an existing directory. Review and integrate the outputs into the target site. Here is the policy shape:

```json
{
  "production_origin": "https://example.com",
  "public_indexable_paths": ["/", "/guide/"],
  "private_paths": ["/account/", "/preview/"]
}
```

Use a confirmed lowercase HTTPS origin and plain, unescaped, root-relative paths. List only approved public canonical pages. Private prefixes are excluded defensively from the sitemap by rejecting conflicts. They do not generate robots rules or enforce access. The helper does not inspect the pages or infer privacy. For nonstandard origins, parameters, encoded path semantics, multilingual alternates, frequent changes or large inventories, use a site-native generator. Check final URLs against the site's routing and [sitemap requirements](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap).

Rebuild, request both endpoints without credentials, parse the XML, compare the complete URL set to the approved inventory and sample each route family for final 200 responses, canonicals and indexability. Confirm no example domains or staging URLs remain. Verify intentionally excluded routes separately. Repeat against production after authorized deployment, then use [provider setup](provider-setup.md).
