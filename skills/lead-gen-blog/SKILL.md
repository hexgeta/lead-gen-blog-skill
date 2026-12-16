---
name: lead-gen-blog
description: Run the full blog process for a lead-generation website (a niche site whose job is to turn searchers into enquiries): set the site up, then research → independent review → write → publish → log, steered by Search Console and a content brief. Chains the blog-topic-research, blog-post-writer, search-console-fixes, content-brief and regulated-niche-copy skills. Use when the user says "write today's blog posts", "daily blog", "run the blog", or "set up the blog skill for <site>".
---

# Lead-gen blog (full process)

This skill **sets the site up and runs the other skills in order**. Each step is its own skill and
can also be used on its own. If a skill below isn't installed, open its `SKILL.md` from this repo's
`skills/` folder and follow it directly.

Two facts drive every rule:
- Posts about a **specific, stressful situation** converted 2–3× better than broad topics.
  Broad posts got thousands of impressions and zero leads.
- Publishing more posts eventually made clicks **fall**. Writing 0 posts is a valid result, and
  fixing an existing page beats adding a new one.

## 1. Route the request

| Situation | Do |
|---|---|
| `docs/blog-config.md` missing in the site repo | **Setup** (§2), then continue |
| GSC export given / "what should I fix" | `search-console-fixes` only |
| "What should I write about?" | `blog-topic-research` only |
| "Write a post about X" | `blog-post-writer` only |
| "Is this compliant?" / reviewing copy | `regulated-niche-copy` only |
| Monthly review / "build the brief" | `content-brief` only |
| "Write today's posts" / "daily blog" | **Daily run** (§3) |

## 2. Setup (first run on a site)

1. Explore the repo yourself first: framework or CMS, posts directory, an example post,
   manifest/sitemap script, build command, lead-form URL, host. Don't ask what you can see.
2. Ask the user the remaining `ASK` fields of `references/blog-config-template.md` **in one message**.
3. Write `docs/blog-config.md`. Record **maturity**: `new` (< ~3 months of GSC data or < ~20 leads)
   or `established`.
4. No `docs/content-brief.md`? Run `content-brief` (it handles the no-data case).

## 3. Daily run (cap: 3 posts or fixes)

1. Read `docs/blog-config.md` and `docs/content-brief.md`.
2. **Established site with a fresh GSC export:** run `search-console-fixes` and take up to 3 fixes
   from the top. Each fix uses one of the 3 slots.
3. Remaining slots: run `blog-topic-research`.
   - GO → `blog-post-writer` for each topic, best first.
   - FALLBACK → the brief's refresh queue, then an evergreen post on a situation that converts.
     If nothing is good, write 0 and say why.
4. Regulated niche → `regulated-niche-copy` check on everything before publishing.
5. Report: published/drafted (title + URL or path), fixes, dropped topics (one line each), missing
   data. Established sites: if `data/blog-log.md` shows posts rising for 2 months while clicks
   stay flat or fall, recommend pausing new posts in favour of refreshing and merging.

## Running unattended (cron / `claude -p`)

No questions. If the config or brief is missing, stop and report; don't guess setup.
If `git log --since=00:00 -- <posts dir>` shows a post committed today, skip unless forced.
Push at most once a day to hosts that bill per build.
