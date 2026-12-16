---
name: blog-post-writer
description: Write, or refresh, one SEO blog post for a lead-gen site so it ranks, gets cited by AI answers (Google AI Overviews, ChatGPT, Perplexity) and turns readers into enquiries, then publish it as a repo commit or a CMS draft. Use when the user says "write a post about X", "refresh/rewrite this post", "improve this article", or after topic research.
---

# Blog post writer

**Works alone.** Input: a topic (or an existing post to refresh). Output: a published commit, a
CMS draft, or `drafts/YYYY-MM-DD-<slug>.md`.
Read `docs/blog-config.md` and `docs/content-brief.md` if they exist. Without them, ask only for:
target reader, where the lead form is, and whether the niche is regulated.
Read `references/writing-rules.md` before writing.

## Write: checklist

- [ ] Searched the main query and read the top 3–5 results: what they all cover (you must too),
      what they miss or have let go stale (your angle). Can't beat page 1? Pick a narrower angle.
- [ ] Format matches the search intent: how-to, checklist, status decoder, explainer, comparison.
- [ ] Title: frustration first, then the query as people type it. Title tag ≤ 65 chars, hook first.
- [ ] ~40-word direct answer under the H1; every H2 opens with its answer.
- [ ] 5–7 H2s with real specifics (figures, deadlines, form names, article numbers).
- [ ] FAQ (4–5 standalone answers) + FAQPage JSON-LD.
- [ ] 1–2 short real quotes (<40 words) with links. Never invent one.
- [ ] Date check: anything with a deadline was confirmed against today's date.
- [ ] Links: up to the pillar page, across to 2–3 related posts. Every slug verified to exist.
- [ ] CTA to the lead form where the reader realises they need help, plus at the end.
- [ ] Regulated niche → also apply the `regulated-niche-copy` skill.

Refreshing an existing post: keep the URL. Improve the title, answer and sections using the same
checklist, and add an "Updated <date>" line only if the content really changed.

## Publish

**Code repo** (Next.js, Astro, Hugo, …):
1. Open a recent post and copy its exact pattern (imports, metadata, JSON-LD, related posts).
   If posts are registered in an index/manifest, register the new one, or it won't show up.
2. Run the manifest/sitemap script if there is one, then the build. Fix failures.
3. Commit only your files, with a guard against deletions:
   ```bash
   git add <your files>
   git diff --cached --diff-filter=D --quiet || { echo "ABORT: staged deletions"; git reset; exit 1; }
   git commit -m "blog: <title>"
   ```
4. Push only if the user/config allows it. Hosts that bill per build (Vercel, Netlify): a
   scheduled job pushes at most once a day.

**CMS** (WordPress, Webflow, Ghost, …): with API access, publish as a **draft** and return its
link. Without it, write `drafts/YYYY-MM-DD-<slug>.md` with the title tag, meta description, slug,
category, body, FAQ and the JSON-LD in a code block.

Log: append `YYYY-MM-DD | new/refresh | slug | target query` to `data/blog-log.md`.
