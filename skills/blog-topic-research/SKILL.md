---
name: blog-topic-research
description: Find and rank blog topics for a niche lead-gen site from Reddit, news, official sources and industry blogs, with an independent reviewer that drops weak, off-audience and duplicate topics. Returns a ranked topic list with sources, slugs and angles; writes nothing. Use when the user asks "what should I write about", "research blog topics", "what's new in <niche>" or before writing posts.
---

# Blog topic research

**Works alone.** Output: a ranked topic list with a verdict of GO or FALLBACK. It writes no posts.
Inputs, from `docs/blog-config.md` if it exists, otherwise ask the user in one message:
niche (including what it's NOT), target reader, 8–12 keywords, subreddits, official sources.
If `docs/content-brief.md` exists, read it; its "what converts" / "doesn't convert" lists steer the ranking.

## 1. Collect (last 7 days; news last 48h)

Queries in `references/research-sources.md`. One list: title, URL, source type, date, snippet,
engagement if known.
- Reddit/forums **via WebSearch only**. Don't WebFetch reddit.com; it blocks bots.
- News, official sources (gazette, agency news page, regulator), professional blogs.
- Existing posts: list slugs/titles from the repo, or the sitemap URL for CMS sites.

## 2. Independent review

Spawn a general-purpose subagent. You collected the sources, so a fresh reader judges them better.
Give it the list, existing posts, audience and brief, with this instruction:

> You are a strict editor for <site>, whose readers are <audience>. Publishing slots are scarce;
> false positives are worse than misses. For each source judge audience fit, credibility/engagement,
> topical fit, and duplication with existing posts by intent (not just slug). Rank evergreen,
> situation-specific angles above news rewrites ~3:1; news earns a slot only if it's a material
> change with a near-term deadline. Penalise overlap with the last 3 posts. Boost the brief's
> "what converts"; drop its "what doesn't convert". For any time-sensitive claim, WebSearch with
> today's date and drop it if the event is over. Return exactly this format:

```
SOURCE TRIAGE
KEPT (N): source | title | reason
DROPPED (N): source | title | reason
RANKED TOPICS (best first):
1. topic · why now/evidence · sources · slug · angle (one sentence)
VERDICT: GO with topics 1–N | FALLBACK
```

No subagent tool? Do the review as a separate pass with the same instruction, and be harsher than feels natural.

## 3. Return

The reviewer's output verbatim, then one line: `N kept, N dropped. Top topic: <title>.`
On FALLBACK, suggest the brief's refresh queue or an evergreen post about a situation that converts.
Don't invent a topic just to fill the slot.
