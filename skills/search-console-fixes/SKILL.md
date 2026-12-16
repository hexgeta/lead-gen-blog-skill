---
name: search-console-fixes
description: Turn a Google Search Console export into a ranked list of fixes, mainly retitling pages that rank in the top 10 but get no clicks, and expanding pages stuck on page 2. Use when the user shares GSC CSVs, asks "why does this page get no clicks", "what should I fix in Search Console", "which titles should I change" or wants quick SEO wins on an existing site.
---

# Search Console fixes

**Works alone.** Input: a GSC export (Performance → last 3 months → Export → CSV; the zip has
`Queries.csv` and `Pages.csv`). Output: a fix list, and optionally the retitles applied.
Useful only once a site has ~3 months of search data. On a new site, say so and stop.

## 1. Bucket the data

```bash
python3 ~/.claude/skills/search-console-fixes/scripts/gsc_buckets.py Queries.csv Pages.csv [--min-impr 50]
```
(Adjust the path if the skill is installed elsewhere, e.g. inside a plugin.)

No export? Ask for one once. Never make up search data.

## 2. Act in this order

1. **Zero-click in top 10:** the page ranks but the title doesn't contain the query → retitle.
   This is the biggest, cheapest win. On the site this was built on, a page at position 2 for a
   5,500-impression query had 0 clicks until its title said what people searched for.
2. **Striking distance (pos 5–20):** expand/refresh the page that already ranks; don't write a
   new page for the same query.
3. **Low CTR in top 10:** rewrite title + meta description.
4. **Pages with impressions but CTR < 1%:** title doesn't match intent.

Find the page for a query: ask the user (GSC → filter by query → Pages tab) or search
`site:<domain> <query>`.

## 3. How to retitle

Name the reader's frustration first, then the query as they type it:
`<question/feeling>? <query + concrete promise>`, title tag ≤ 65 chars, hook first.
e.g. "What Is Taking AIMA So Long? What 'Waiting for Decision' Really Means".
Then add a ~40-word direct answer under the H1. The body must deliver what the title promises.

Don't retitle more than ~5 pages at once. Record each one:
`YYYY-MM-DD | retitle | <url> | <query> | before: pos X, CTR Y%` in `data/blog-log.md`.
After 2–4 weeks, compare. If a page fell more than 2 positions on flat impressions, revert that title.

## 4. Read the trend, not just the buckets

- Clicks down, position flat or better → AI answers are taking the clicks. Fix: answer-first
  titles and sections, sources on anything quotable.
- Clicks down with position → ranking problem; refresh the content.
- Post count rising, clicks flat/falling for 2 months → stop adding posts; refresh and merge instead.
