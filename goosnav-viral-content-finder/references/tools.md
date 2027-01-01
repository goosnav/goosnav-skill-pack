# Find and compare posts

Use the web routes or run these optional Python 3.10+ helpers. They need only the standard library. Run from a private working folder. Set `F` to the installed skill folder or the checkout. Write fresh files for each observation. The commands below use a POSIX shell. Keep personal, customer and unreleased product information out of public queries.

## YouTube without a key

Find candidate channels through [public search](routes.md#youtube-shorts--best-first-pass-for-visible-counts). For a handle, open the channel description, then **Share channel → Copy channel ID** when available ([walkthrough](https://guidance.labelcaster.com/en/articles/youtube-channel-id)). Alternatively use a verified channel link containing `/channel/UC…`, or search the creator's name with `"youtube.com/channel/"`. Confirm the name on the returned feed. A subscription link in someone else's description might point to an unrelated channel.

```sh
F="$HOME/.agents/skills/goosnav-viral-content-finder"
python3 "$F/scripts/youtube_feed.py" UCNKhMknsO0BgJODI-RbCJsQ UCB4x0Weme5SWDzPmuyTGgKg > drawing-now.json
python3 "$F/scripts/compare.py" drawing-now.json --days 30 > drawing-results.json
```

[youtube_feed.py](../scripts/youtube_feed.py) reads one public [Atom feed](https://www.youtube.com/feeds/videos.xml?channel_id=UCNKhMknsO0BgJODI-RbCJsQ) per channel, up to ten IDs. [YouTube describes the feed format](https://developers.google.com/youtube/v3/guides/push_notifications). In this trial the feed exposed post dates, links and view counts for recent entries. These fields and coverage can change. It keeps only explicit `/shorts/` links matching the video ID. The title tag #shorts alone is insufficient. A regular watch link might still be a Short. Return to the native tab if missing.

The helper sets aside possible disclosures as `source: lead` with a review note. It checks titles and feed descriptions for #ad, #sponsored, #paidpartnership and #advertisement. Inspect the original for context, local-language disclosures and paid-partnership labels. A matching hashtag can be incidental. An unmarked post may still have paid support.

The helper prints coverage to stderr and observations to stdout. It can return a partial array and nonzero status when one feed is inaccessible. An empty or stale feed is inconclusive. The observation uses the earlier of the response Date and local retrieval when available. Count freshness is still uncertain. Inspect the time before calling a result current. Do not combine a cached observation with fresh data as though collected simultaneously.

## Optional keyword search with an existing YouTube project

```sh
python3 "$F/scripts/youtube_search.py" "ink drawing mistake" --days 14 --order views --region US --language en
```

The default previews dates and quota offline. With authorized quota and `YOUTUBE_API_KEY` already configured locally, append `--run` for one live page. An optional second pass uses `--order date`. Never paste the key in chat, logs or commands. [youtube_search.py](../scripts/youtube_search.py) uses one [search.list](https://developers.google.com/youtube/data/reference/rest/v3/search/list) call and up to one [videos.list](https://developers.google.com/youtube/data/reference/rest/v3/videos/list) lookup for up to 50 hits. The [quota page](https://developers.google.com/youtube/data/determine_quota_cost) documents a separate default daily search allowance at review. Check the actual project first.

Search duration “short” can include other videos. The helper retains candidates up to 180 seconds and never classifies them as Shorts. Check the [native format and eligibility](https://support.google.com/youtube/answer/15424877?hl=en). Region controls availability and language affects relevance. Neither identifies the actual audience. Use the returned channel IDs for further discovery. Keep the API output separate from observations used for comparisons. Follow [YouTube's data policies](https://developers.google.com/youtube/terms/developer-policies) and [examples](https://developers.google.com/youtube/terms/developer-policies-guide), including refreshing or deleting stored public API data within 30 days. Never invent a channel quality score or estimate paid views.

## Bluesky

```sh
python3 "$F/scripts/bluesky.py" --search "poorly drawn lines" --limit 5
python3 "$F/scripts/bluesky.py" --actor poorlydrawnlines.bsky.social --media --limit 100 > comics-now.json
python3 "$F/scripts/compare.py" comics-now.json > comics-results.json
```

[bluesky.py](../scripts/bluesky.py) uses [public actor search](https://docs.bsky.app/docs/api/app-bsky-actor-search-actors) to find **accounts**. Use [native post search](https://bsky.social/about/blog/05-31-2024-search) for topic matches. The [author feed](https://docs.bsky.app/docs/api/app-bsky-feed-get-author-feed) lookup accepts a handle or DID and requests a single page. Remove `--media` for text as well. The sample excludes replies, reposts, mixed links, quotes and unsupported embeds. The limit is before filtering. The comparison uses reposts, groups stills, galleries, video and text separately, and keeps likes for context. The timestamp is retrieval time. Public responses can be cached.

## Compare observations

For other platforms, record permitted counters in a UTF-8 JSON array. Start from [the fictional sample](../assets/sample.json). The timestamps are real instants with a UTC offset. Leave missing counts or unknown publication times as `null`. An approximate display can be reported as shown outside the calculator. Never invent a precise observation to complete a row.

```json
[{
  "platform": "demo", "format": "short", "source": "public",
  "creator": "ink", "url": "https://example.org/post/line",
  "published": "2026-10-24T12:00:00Z", "observed": "2026-11-01T12:00:00Z",
  "metric": "views", "value": 3200, "title": "The pen slipped"
}]
```

```sh
python3 "$F/scripts/compare.py" "$F/assets/sample.json" --days 14
python3 "$F/scripts/compare.py" drawing-later.json --before drawing-now.json --days 30
```

Run the second example only after taking a second snapshot into a different file. [compare.py](../scripts/compare.py) accepts multiple current files and repeatable `--before` files. It never fetches data. Use stable keys, consistent units and direct URLs across observations. Use `public` for observed public counters, `owned` for authorized analytics, `ad` for paid library records, `lead` for unverified material. A public post may have paid support. If a paid relationship materially changes the comparison, exclude it or separate it. Deduplicate common link variants automatically and review creative copies manually. Reconcile conflicting counters before combining files.

- Each platform, format, source and metric gets its own group. Check scope, format, originality, distribution and relevance manually before interpreting. The tool does not know the niche. Keep enough ordinary creator posts to form a baseline even when the topics differ. Restrict the final recommendation to in-scope content.
- `highest_count` is the link with the largest observed public or owned total in that group. `posts` lists the highest creator-relative multiples first and unscored rows afterward. The evidence for each multiple includes `median` and the `peers` list with URLs and counts. Null has a `reason`. The example has a 16× post with 3,200 views and five peers at a median of 200. A different creator has 82,000 views and insufficient controls. The 400,000-view ad stays separate.
- The defaults are conservative working choices. Require at least 48 hours since publication, a known count and five other qualifying posts. Use the ten nearest by exposure age within half to twice the candidate's age and at most 31 days apart, with counter observations within 24 hours. Use both earlier and later uploads. Exclude the candidate, missing values, zero denominators, ads and leads. Report the multiple as approximate. Review when timing, news or size makes a match implausible.
- `--days` limits results by age **at observation**, retains older matched controls and excludes undated results. Without it, old hits may dominate. Never present a historical snapshot as today's leaderboard. The result isn't a complete census.
- `interval` reports matching counts' change, elapsed hours and change per hour, leaving the rate null if counts fell or less than an hour elapsed. An unchanged count at the exact same timestamp gives no interval. Repeated visits to a cached result are insufficient. Use meaningful intervals and compare similar ages, for example check the same 24-hour-old posts again at 48 hours. A disappearing entry may have rolled off a recent feed. Open the saved URL instead of entering zero. See [trend tests](evidence.md#measure-motion-separately).
