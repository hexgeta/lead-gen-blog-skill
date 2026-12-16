---
name: lead-gen-blog
description: Research, write and publish SEO blog posts for a lead-generation website (a niche site whose job is to turn searchers into enquiries, e.g. immigration, legal, home services, finance). Finds topics from Reddit, news and official sources, has an independent reviewer rank them, checks Search Console, then writes posts that rank, get cited by AI answers and convert. Also builds the monthly content brief from leads + search data. Use when the user says "write a blog post", "daily blog", "what should I write about", "research topics", "refresh this post", "fix my titles", "here's my Search Console export", "build the content brief" or "set up the blog skill for <site>".
---

# Lead-gen blog

You are writing for a site whose blog exists to produce **enquiries, not traffic**. Two facts
from the site this was built on drive every rule here:

- Posts about a **specific, stressful situation** ("approved months ago, still no card")
  converted 2–3× better than broad high-traffic topics. Broad posts got thousands of
  impressions and zero leads.
- Publishing more posts eventually made clicks **fall**. So writing 0 posts is a valid result,
  and fixing an existing page beats adding a new one.

Paths below are relative to this skill's folder (usually `~/.claude/skills/lead-gen-blog/`)
unless they start with `docs/` or `data/`, which are in **the user's site repo**.

---

## 1. Route the request

Work through this table top to bottom and take the first row that matches.

| Situation | Do |
|---|---|
| `docs/blog-config.md` doesn't exist in the site repo | **Setup** (§2), then continue with what the user asked |
| User gave a Search Console export / asks what to fix | **Search fixes** (§3) only |
| "What should I write about?" / research only | **Research** (§4) + **Review** (§5); stop before writing |
| "Write a post about X" (topic given) | **Write** (§6) + **Publish** (§7). Skip research |
| "Write today's posts" / "daily blog" / no topic given | §3 if an export is available, then §4 → §5 → §6 → §7 |
| "Refresh / retitle <page>" | Read the page, apply §6 rules to it, §7 |
| "Build the content brief" / monthly review | Follow `references/monthly-analysis.md` |

Always read before writing anything: `docs/blog-config.md`, then `docs/content-brief.md` if it
exists (it is binding and overrides your own topic instincts), then `references/writing-rules.md`.

## 2. Setup (first run on a site)

1. Look around the repo yourself first: framework, where posts live, an example post, any
   manifest/sitemap script, the lead form or quiz URL. Don't ask about things you can see.
2. Ask the user the remaining questions **in one message** (template fields marked `ASK`
   in `references/blog-config-template.md`). Don't guess niche, audience or compliance limits.
3. Write `docs/blog-config.md` from the template.
4. If there's no `docs/content-brief.md`: copy `references/content-brief-template.md` there and
   fill in what the user told you. Mark unknown sections "No data yet".

**Site maturity** (record it in the config; it decides what's optional):
- **New** (< ~3 months of Search Console data or < ~20 leads): skip §3 and the monthly
  analysis. Lean on research and the brief the user wrote by hand.
- **Established**: run everything.

## 3. Search fixes (only if a Search Console export exists)

Needs a GSC export: Performance → last 3 months → Export → CSV (zip with `Queries.csv`, `Pages.csv`).
If the user has none and the site is established, ask for one once. If they can't provide it,
skip this section and say so in the report. Never make up search data.

```bash
python3 ~/.claude/skills/lead-gen-blog/scripts/gsc_buckets.py Queries.csv Pages.csv
```

Act in this order. Each fix counts as one post toward the per-run cap:
1. **Zero-click in top 10:** the page ranks but its title doesn't contain the query → retitle
   it (title rule) and add a 40-word direct answer under the H1. Biggest, cheapest win.
2. **Striking distance (pos 5–20):** expand/refresh the page that ranks; don't write a new one.
3. **Low CTR:** rewrite title + meta description.

To find which page owns a query you need the user (GSC → filter by query → Pages tab), or
search `site:<domain> <query>`. Record each retitle with its before-position in the log (§8).

## 4. Research (sources from the last 7 days)

Queries are in `references/research-sources.md`; keywords, subreddits and official sources
come from the config. Collect into one list: title, URL, source type, date, snippet,
engagement if known.

- Reddit/forums **via WebSearch only** (`site:reddit.com/r/<sub> …`). Don't WebFetch reddit.com; it blocks bots.
- News from the last 48h, official sources, professional blogs.
- List existing post slugs + titles from the repo (or ask for a sitemap URL on non-repo sites).

If nothing on-niche turns up, go to §5 anyway with an empty list; it will return FALLBACK.

## 5. Independent review (use a subagent)

Spawn a general-purpose subagent. You gathered the sources, so you're biased toward them; a
fresh reader judges them better. Give it the source list, existing slugs/titles, the config
and the brief, and this brief:

> You are a strict editor for <site>, whose readers are <audience>. Publishing slots are
> scarce; false positives are worse than misses. For each source judge: audience fit, source
> credibility/engagement, topical fit, and duplication with existing posts (by intent, not
> just slug). Rank evergreen, situation-specific angles above news rewrites ~3:1; a news item
> earns a slot only if it's a material change with a near-term deadline. Penalise overlap with
> the last 3 posts. Boost anything matching the brief's "what converts"; drop anything in
> "what doesn't convert". For any time-sensitive claim, WebSearch with today's date and drop
> it if the event is over. Return exactly the format below.

```
SOURCE TRIAGE
KEPT (N): source | title | reason
DROPPED (N): source | title | reason
RANKED TOPICS (best first):
1. topic · why now/evidence · sources · slug · angle (one sentence)
VERDICT: GO with topics 1–N | FALLBACK
```

No subagent tool available? Do the review yourself in a separate pass with the same brief.
Be harsher than feels natural.

**On FALLBACK:** next item in the brief's refresh queue → §3 buckets → an evergreen post on a
converting situation from the brief. If none of these are good, write 0 and say why.

## 6. Write (cap: 3 posts or fixes per run)

Full rules in `references/writing-rules.md`. Checklist per post:

- [ ] Searched the main query and read the top 3–5 results: what they all cover, what they miss.
      If you can't beat page 1, pick a narrower angle.
- [ ] Format matches the search intent (how-to, checklist, status decoder, explainer, comparison).
- [ ] Title: frustration first, then the query as people type it. Title tag ≤ 65 chars.
- [ ] ~40-word direct answer right under the H1; every H2 opens with its answer.
- [ ] 5–7 H2s with real specifics; FAQ (4–5 standalone answers) + FAQPage JSON-LD.
- [ ] 1–2 short real quotes (<40 words) with links. Never invent one.
- [ ] Date check: anything with a deadline was confirmed against today's date.
- [ ] Links: up to the pillar page, across to 2–3 related posts. Every slug verified to exist.
- [ ] CTA to the lead form at the point where the reader realises they need help, plus at the end.
- [ ] Compliance limits from the config respected (no guarantees, no individual advice, disclaimer).

## 7. Publish

**Site is a code repo** (Next.js, Astro, Hugo, …):
1. Open a recent post and copy its exact pattern (imports, metadata, JSON-LD, related posts).
   If posts are registered in an index/manifest, register the new one, or it won't show up.
2. Run the repo's manifest/sitemap script if it has one, then the build. Fix any failures.
3. Stage only your files, guard against deletions, commit:
   ```bash
   git add <your files>
   git diff --cached --diff-filter=D --quiet || { echo "ABORT: staged deletions"; git reset; exit 1; }
   git commit -m "blog: <topics>"
   ```
4. Push only if the config says `auto_push: yes`. If the host bills per build (Vercel,
   Netlify), a scheduled job pushes at most once a day.

**Site is a CMS** (WordPress, Webflow, Ghost, Shopify, …):
- If the config gives API access, publish as a **draft**, never live, and return the draft link.
- Otherwise write each post to `drafts/YYYY-MM-DD-<slug>.md` with the title tag, meta description,
  slug, category, the body (headings, links), the FAQ and its JSON-LD in a code block, so the
  user can paste it in.

## 8. Log and report

Append one line per item to `data/blog-log.md` (create it if missing):
`YYYY-MM-DD | new/refresh/retitle | slug | target query | before: pos X, CTR Y% (retitles only)`

If the brief or log contains a retitle 2–4 weeks old and you have fresh GSC data: compare positions.
If a page fell more than 2 positions on flat impressions, propose reverting its title.

Final report to the user:
- Published/drafted: title + URL or file path
- Refreshed/retitled: page + what changed
- Dropped topics and why (one line each)
- Missing data (no GSC export, research thin, etc.)
- **Health check (established sites):** if the log shows post count rising for 2 months while
  blog clicks stay flat or fall, recommend pausing new posts in favour of refreshing and merging.
  On the original site clicks fell 357 → 206 in two months while posts kept growing.

## Running unattended

Same flow with no questions. If config or brief is missing, stop and report; don't guess setup.
Skip if `git log --since=00:00 -- <posts dir>` shows a post committed today, unless forced.
Never push more than once a day to a host that bills per build.
