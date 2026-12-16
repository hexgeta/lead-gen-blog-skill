---
name: lead-gen-blog
description: Research, write and publish SEO blog posts for a lead-generation website (a niche site whose job is to turn searchers into enquiries, e.g. immigration, legal, home services, finance). Finds topics from Reddit, news and official sources, has an independent reviewer rank them, checks Search Console, then writes posts that rank, get cited by AI answers and convert. Also builds the monthly content brief from leads + search data. Use when the user says "write a blog post", "daily blog", "what should I write about", "research topics", "refresh this post", "build the content brief" or "set up the blog skill for <site>".
---

# Lead-gen blog

A blog on a lead-gen site exists to produce enquiries, not traffic. Every rule below comes
from running this on a real immigration-help site for a year: posts that name a specific,
stressful situation convert 2–3× better than broad high-traffic topics, and publishing more
posts eventually made clicks go *down*. So this skill is selective by design: it writes 0
posts on a day when nothing good turns up, and prefers fixing an existing page to adding a new one.

Two loops:

| Loop | When | Output |
|---|---|---|
| **Daily (or a few times a week)** | Steps 0–6 below | 0–3 posts or refreshes, committed |
| **Monthly** | `references/monthly-analysis.md` | An updated `docs/content-brief.md` |

The monthly brief steers the daily loop. If there's no brief yet, run the monthly
analysis first, or start from `references/content-brief-template.md` and fill in what you know.

## Step 0 — Load the site's config (first run: create it)

Look for `docs/blog-config.md` in the site's repo. If it's missing, ask the user these
questions in one go and write the file. Don't guess these:

- Site domain, and what counts as a lead (form, quiz, call, booking)
- Niche, in one sentence, **including what it is NOT** (e.g. "not Golden Visa investors")
- Target reader: who they are, what situation they're in, how worried they are
- Topic keywords (8–12), subreddits/forums to watch, official sources for the niche
  (government sites, gazettes, regulators), and respected industry blogs
- Author byline, and the allowed blog categories
- Compliance limits (see "Regulated niches" in `references/writing-rules.md`), e.g. "we are
  not lawyers, never tell someone whether they qualify"
- Where posts live in the repo and whether there's a registry/manifest/sitemap script

Then read `docs/content-brief.md` if it exists. Treat it as binding: it overrides your
own instincts about what's worth writing.

**Idempotency:** if `git log --since=00:00 -- <blog dir>` shows posts committed today and the
user didn't ask for more, stop and say so.

## Step 1 — Check what search already says (5 min)

Search Console data beats fresh ideas. If the user can give you a GSC export (Performance →
Export → CSV, last 3 months; the zip has `Queries.csv` and `Pages.csv`), run:

```bash
python3 <skill-dir>/scripts/gsc_buckets.py path/to/Queries.csv [path/to/Pages.csv]
```

It prints four buckets. Act on them in this order:

1. **Zero-click at a good position**: queries ranking top 10 with real impressions and ~0
   clicks. The page ranks but its title doesn't answer the query. **Retitle it** (title rule
   in `writing-rules.md`) and put a 40-word direct answer under the H1. This is the cheapest
   win there is; one retitle on the reference site was worth ~200 clicks/month.
2. **Striking distance** (position 5–20): expand/refresh the page that already ranks, don't write
   a new one.
3. **Low CTR**: same fix as 1, for smaller queries.
4. **Rising queries with no dedicated page**: net-new post candidates.

No export? Skip this step and say so in the summary; don't make up search data.

## Step 2 — Research raw sources (last 7 days, last 48h for news)

See `references/research-sources.md` for exact queries. In short:

- **Reddit/forums** via WebSearch (`site:reddit.com/r/<sub> <keywords>`). Don't WebFetch
  reddit.com; it blocks bots. Use the search snippet.
- **News**: WebSearch keywords + niche, last 2 days.
- **Official sources**: government gazette, the agency's own news page, parliament/regulator.
  These come out before the press and beat it for accuracy.
- **Industry/professional blogs** for interpretation.
- **Existing posts**: list the blog dir + manifest so duplicates get caught.

## Step 3 — Independent editorial review (delegate it)

Spawn a **general-purpose subagent** with the raw source list, the existing slugs, the config
and the brief. Brief it as a strict editor: false positives waste publishing slots. You
gathered the sources, so a fresh reader judges them better than you do. It scores each
source on audience fit, credibility/engagement, topical fit and duplication, and returns:

```
SOURCE TRIAGE
KEPT (N): source | title | reason
DROPPED (N): source | title | reason

RANKED TOPICS (best first):
1. [BREAKING only if a real change in the last 48h] topic
   Why now / evidence · Sources: URLs · Slug: kebab-case · Angle: one sentence
...
VERDICT: GO with topics 1–N | FALLBACK — nothing strong enough today
```

Ranking rules to give it:
- Evergreen, situation-specific angles beat news rewrites ~3:1. News earns a slot only when
  a material change has a near-term deadline for the reader.
- Penalise topics that overlap *thematically* with the last 3 posts, not just by slug.
- Score up anything in the brief's "what converts"; drop anything in "what doesn't convert",
  however newsworthy.
- **Freshness audit:** any time-sensitive claim gets a WebSearch with today's date. If the
  event is over, change the angle or drop it.

On FALLBACK: take the next item from the brief's **refresh queue** (a retitle/expansion counts
as a post), then the Step 1 buckets. Only write an evergreen post if nothing else is left.
Writing 0 is fine.

## Step 4 — Write (max 3 per run)

For each topic, in this order. Full rules in `references/writing-rules.md`:

1. **Search the main query and read the top 3–5 results.** Note what they all cover (you must too) and what
   they miss or have let go stale (your angle). If you can't beat page 1 on specificity or
   freshness, pick a sharper long-tail angle instead.
2. **Pick the format the query wants**: how-to, checklist, explainer, comparison,
   timeline, status decoder.
3. **Title** with the frustration-then-query rule. Title tag ≤ 60–65 chars, hook first.
4. **First paragraph answers the title's question** in ~40 words. Every H2 opens with its own
   direct answer, then explains. This is what gets you cited by AI Overviews/ChatGPT.
5. 5–7 H2s, real specifics (figures, deadlines, article numbers, document names), FAQ block
   of 4–5 standalone answers + FAQPage JSON-LD, 8–12 min read.
6. 1–2 short verbatim quotes (<40 words) from the real sources, linked. Never invent a quote.
7. **Internal links:** one up to the topic's pillar page, 2–3 across to related posts, all slugs
   verified to exist. Don't compete with your own pillar: write a long-tail angle that links to it.
8. **CTA inside the post** at the moment the reader realises they need help, not only at the
   bottom. Sell the service inside situation posts; standalone "hire a lawyer/expert"
   posts have almost no search demand.
9. Compliance pass (regulated niches): no guarantees, no individual advice, sourced
   timelines, disclaimer present.

**Match the repo's existing post pattern exactly.** Open a recent post and copy its imports,
metadata shape, JSON-LD, related-posts wiring. If posts are registered in an
index/manifest, register the new one too, or it won't show up.

## Step 5 — Publish safely

```bash
<run the repo's manifest/sitemap script if it has one>
npm run build   # or the repo's equivalent: a broken post must not reach main
git add <only the files you created/changed>
# Guard: this job only adds/edits. Abort if anything would be deleted.
git diff --cached --diff-filter=D --quiet || { echo "ABORT: staged deletions"; git diff --cached --name-only --diff-filter=D; git reset; exit 1; }
git commit -m "blog: <topics>"
```

Push only if the user wants publishing to be automatic. **If the site builds on Vercel/Netlify,
each push is a paid build: if this runs on a schedule, commit each run and push at most once a day.**

## Step 6 — Log and report

Append to `data/blog-log.md`: date, slug, title, target query, type (new/refresh/retitle),
and for retitles the page's position/CTR before the change. Then check retitles 2–4 weeks
later: if one fell more than 2 positions on flat impressions, revert that title.

Report: posts published (title + URL), what was refreshed, topics dropped and why, and
any data you didn't have.

## When to stop publishing

Watch blog clicks per 28 days against post count. If the post count keeps rising while
clicks stay flat or fall for two months, stop writing new posts and spend the time on
retitles, refreshes and merging overlapping posts. On the reference site, clicks fell
357 → 206 in two months while posts kept growing; another site went from 72 to 128 posts
while impressions fell from 29k to 9.5k. More near-duplicate pages dilute the site.
