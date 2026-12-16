# Research sources and queries

Fill the placeholders from `docs/blog-config.md`. Skip anything older than 14 days.

## Reddit and forums (WebSearch only)

Reddit blocks bots on reddit.com and its `.json` endpoints from servers, so discover threads
through search and judge them from the title + snippet:

```
site:reddit.com/r/<sub> <2-3 keywords>          (one per subreddit)
site:reddit.com <keyword> <keyword>             (one broad query)
```

Have Reddit API credentials (OAuth app)? Then `oauth.reddit.com/r/<sub>/search?q=...&restrict_sr=1&sort=new&t=week`
gives scores and comment counts. Drop posts with score < 2 AND comments < 2 unless clearly new.

What to look for: the same question asked repeatedly, a new problem several people report,
the exact words people use (these become titles).

## News

WebSearch `<keywords> <niche>` limited to the last 2 days. Prefer reputable outlets; drop SEO
farms and unrelated politics.

## Official sources (fastest and most accurate for rule changes)

Example set for Portuguese immigration; swap for your niche's equivalents:

| Source | Query / URL |
|---|---|
| Official gazette | `site:dre.pt (estrangeiros OR imigração OR "autorização de residência") <year>` |
| The agency's news page | WebFetch the agency's `/noticias` / news page; compare to last run |
| Parliament (draft bills, weeks early) | `site:parlamento.pt (<keywords>) <year>` |
| Professional blogs (interpretation) | `(site:firm1.com OR site:firm2.com) <keywords> <year>` |

For other niches: regulator announcements, licensing-board updates, court rulings,
manufacturer bulletins, local council notices.

## Existing content

`ls` the blog directory and read the manifest/sitemap so the reviewer can catch overlaps.
