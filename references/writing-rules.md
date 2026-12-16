# Writing rules

## Title rule: name the frustration, then the query

Readers of lead-gen niches are usually worried, annoyed, or months into a problem. The title
should sound like what they'd type into Google or post on Reddit at 11pm, followed by the
phrase that ranks.

`<the question/feeling they already have>? <the query as typed + promise of a concrete answer>`

Real examples that worked:
- "What Is Taking AIMA So Long? What 'Waiting for Decision' Really Means"
- "Did AIMA Lose My Application? Every Portal Status Decoded"
- "AIMA Won't Answer? The Number, Email and Form That Get a Reply"
- "Approved Months Ago, Still No Card: The Printing Backlog Explained"

Not: "Portal Status Stages Explained: What Each Label Means" (textbook heading).

The failure this fixes: a page sat at **position 2 for a query with 5,500 impressions and got
0 clicks**, because no title said "what 'waiting for decision' means". Another ranked #4 for
"residence permit e-gates" with 0 clicks. **The title has to contain the query the way people type it.**

Guardrails:
1. The first paragraph answers the title's question straight. Never a hook the body doesn't deliver on.
2. Fear is fine, panic isn't. The title says *I know what you're worried about*; the post
   calms them and tells them what to do.
3. Title tag ≤ 60–65 characters with the hook first; the H1 can be longer.
4. If the title says something dramatic, it must be true and sourced.

## Structure

- Meta title 50–60 chars, description 150–160 chars, canonical URL, OpenGraph.
- 40-word direct answer right under the H1.
- 5–7 H2s, each with an `id` and a table-of-contents entry; 2+ substantial paragraphs each.
- Concrete specifics in plain sentences: figures, deadlines, form names, legal article
  numbers, where applicable a short list or table an AI engine can quote verbatim.
- FAQ section (4–5 Qs, each a complete standalone answer) + FAQPage JSON-LD.
  Step-by-step guides can use HowTo schema instead.
- 3 related posts (verified slugs), 8–12 min read, no emojis, no "In this article we'll explore".

## Write to be cited by AI answers

AI Overviews, ChatGPT and Perplexity answer many factual queries inline, so a page can rank and
still get no clicks. On the reference site clicks fell 26% while average position *improved*.
So:
- Lead every section with the answer in 1–2 sentences, then explain.
- State what a thing *is* before the nuance.
- Give anything quotable a source.
- AI referrals often show up as "Direct" in analytics; don't read a drop in referrals as a drop in readers.

## Write for the person who converts, not the biggest keyword

From the reference site's lead data:
- **126 of 127 enquiries happened in the first visit: ~4 minutes, 2 pages.** The landing post
  *is* the funnel. Each post needs its own clear next step to the lead form.
- **Specific procedural situations** ("stuck at step X", "can I travel while waiting",
  "approved but nothing arrived") converted at 4–7%; local office pages at up to 12.5%.
- Broad comparison / lifestyle / "best X for Y" posts got thousands of impressions, ~0.1% CTR
  and **zero leads**. Don't write them unless the brief says otherwise.
- Standalone "hire a professional" posts had almost no search demand. Put the CTA *inside*
  the situation posts, at the point where the reader realises they need help.

## Clusters and duplicates

- Every post links up to its pillar and across to 2–3 related posts.
- Before writing, search the existing posts for the same *intent*, not just the slug. If an
  existing page covers it, refresh that page instead.
- If several thin posts compete for one query, merge them into one pillar and 301-redirect
  the rest (the reference site merged 4 family-reunification guides into one).

## Sources

- 1–2 short verbatim quotes (<40 words) from the actual Reddit thread / article / decree,
  linked in the same sentence. If you can't open the source, paraphrase and link; never invent a quote.
- **Date check:** before writing anything with a deadline, a pending decision or "by [date]",
  search with today's date. If it's already happened, change the angle or drop it.

## Regulated niches (legal, immigration, medical, financial)

If the site isn't a licensed professional, it must not read like one:
- Say clearly the content is general information, not advice; keep a visible disclaimer
  site-wide, e.g.: *"This page shares general information. It is not a law firm and does not
  provide legal advice. For advice on your specific case, consult a qualified lawyer."*
- Don't answer individual questions (whether someone qualifies, which route to take, what to submit).
  The answer is "get advice from a qualified professional", which is where the referral comes in.
- No guarantees or outcome claims ("we'll get you approved", "you will win", "best route for you").
- Be careful with timelines: say where a figure comes from and that it varies.
- Nothing that makes the site look like an official/government source.
- Lead forms/quizzes give no verdict ("you qualify"); everyone gets the same "we'll review it" confirmation.
- If you receive referral fees, say so on the site.
- Have the partner professional review positioning copy before launch.
