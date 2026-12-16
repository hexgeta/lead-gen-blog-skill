# lead-gen-blog: Claude Code skills for lead-gen blogs

The blog process behind a Portuguese immigration-help site, split into six Claude Code skills
you can use together or one at a time on any lead-generation site.

| Skill | Use it for | Works alone? |
|---|---|---|
| `lead-gen-blog` | Site setup + the full daily run (chains the others) | Needs the others |
| `blog-topic-research` | "What should I write about?": Reddit, news, official sources → independent review → ranked topics | Yes |
| `blog-post-writer` | Write or refresh one post that ranks, gets cited by AI answers and converts; publish as a commit or CMS draft | Yes |
| `search-console-fixes` | GSC export → pages to retitle / expand. The cheapest SEO wins | Yes (needs ~3 months of data) |
| `content-brief` | Monthly: leads + analytics + GSC → what converts, what to stop, refresh queue | Yes |
| `regulated-niche-copy` | Compliance check for legal/immigration/medical/finance copy (posts, landing pages, forms, ads) | Yes |

Each skill's `SKILL.md` starts with what it needs, what it produces and what to do if an input
is missing, so any Claude session can pick it up cold. Skills share two files in the site repo
when they exist: `docs/blog-config.md` (site settings, created by `lead-gen-blog` setup) and
`docs/content-brief.md` (created by `content-brief`). Without them, each skill asks only for the
few things it needs.

## Install

**Everything, as a plugin** (inside Claude Code):
```
/plugin marketplace add hexgeta/lead-gen-blog-skill
/plugin install lead-gen-blog@lead-gen-blog
```

**Only the skills you want** (copy the folders):
```bash
git clone https://github.com/hexgeta/lead-gen-blog-skill /tmp/lgb
cp -r /tmp/lgb/skills/search-console-fixes ~/.claude/skills/      # repeat per skill
```
Use `.claude/skills/` inside a site repo instead of `~/.claude/skills/` to scope a skill to that site.

## Start

In the site's repo: **"set up the lead-gen blog skill for this site"**. It asks a few questions and
writes `docs/blog-config.md`. Then:
- "write today's blog posts" → full run, 0–3 posts
- "what should I write about?" / "write a post about X" / "here's my Search Console export" /
  "build the content brief" / "check this page is compliant" → the single skill

Works on code-repo sites (posts committed as files) and CMS sites like WordPress or Webflow
(posts saved as drafts).

**New site?** Skip `search-console-fixes` and the data half of `content-brief` until you have
~3 months of search data; setup records this and the full run skips them itself.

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

It works unattended (`claude -p "run the lead-gen-blog daily run"` from cron), but if the site
builds on Vercel/Netlify, push at most once a day; every push is a paid build.
