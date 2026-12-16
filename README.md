# lead-gen-blog: a Claude Code skill

The blog process behind a Portuguese immigration-help site, written up as a Claude Code skill
so it can be reused on other lead-generation sites. It researches topics from Reddit, news and
official sources, has an independent reviewer rank them, checks Search Console, and
writes posts that rank, get cited by AI answers and turn readers into enquiries. It also
includes the monthly analysis that decides *what* to write.

## Install

```bash
git clone https://github.com/hexgeta/lead-gen-blog-skill ~/.claude/skills/lead-gen-blog
```

Then open Claude Code in your site's repo and say: **"set up the lead-gen blog skill for this site"**.
It asks a few questions (niche, target reader, sources, compliance limits) and writes
`docs/blog-config.md`. After that:

- "write today's blog posts": research → review → 0–3 posts
- "what should I write about?": research and ranking only
- "here's my Search Console export, what should I fix?": runs `scripts/gsc_buckets.py`
- "build the content brief": the monthly leads + search analysis

Works on code-repo sites (posts committed as files) and CMS sites like WordPress or
Webflow (posts saved as drafts for you to paste or publish).

## What you can ignore at first

- **New site (under ~3 months of Search Console data):** skip the Search Console step,
  `gsc_buckets.py` and the monthly analysis. Fill in the content brief by hand instead.
- **Not a legal/medical/financial niche:** skip the "Regulated niches" rules.
- **Not running it on a schedule:** ignore the once-a-day push limits.

The skill checks the site's maturity during setup and skips these steps itself.

## What's inside

| File | What it is |
|---|---|
| `SKILL.md` | The workflow, with a router for each kind of request |
| `references/writing-rules.md` | Title rule, structure, writing for AI answers, compliance for regulated niches |
| `references/research-sources.md` | Search queries for Reddit, news, official sources |
| `references/monthly-analysis.md` | How to turn leads + analytics + GSC into the brief |
| `references/content-brief-template.md` | The brief the daily loop follows |
| `references/blog-config-template.md` | Per-site settings the skill fills in on first run |
| `scripts/gsc_buckets.py` | GSC CSV export → retitle / refresh / new-post buckets (no dependencies) |

## Lessons it's built on

1. **Specific situations convert; broad topics don't.** "I'm stuck at step X" posts converted
   at 4–7%; comparison and lifestyle posts got thousands of impressions and zero leads.
2. **Retitle before you write.** A page at position 2 for a 5,500-impression query got 0 clicks
   until its title contained the query as people type it.
3. **More posts eventually hurt.** Clicks fell while post count rose, so the daily autopilot was
   paused. Watch clicks per post and switch to refreshing when the line goes flat.
4. **The post is the funnel.** Almost every enquiry came in the first visit, ~4 minutes, 2
   pages, so every post needs its own clear next step.
5. **Regulated niche = careful wording.** General information only, no guarantees, no
   individual advice; the referral is the answer to "what should I do?".

## Running it on a schedule

It works unattended (`claude -p "run the lead-gen-blog skill"` from cron), but if the site
builds on Vercel/Netlify, push at most once a day; every push is a paid build.
