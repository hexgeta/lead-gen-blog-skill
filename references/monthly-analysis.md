# Monthly analysis: build the content brief

The daily loop is only as good as the brief that steers it. Once a month, connect three
data sets and rewrite `docs/content-brief.md` (template: `content-brief-template.md`).
Save the full analysis as `docs/insights/YYYY-MM-DD.md` and keep the brief short and directive.

## Inputs

1. **Leads** (CRM / form submissions / quiz table): date, landing page, source, and the
   answers that describe the person's situation.
2. **Site analytics** (Plausible, GA, etc.): landing-page visitors, conversion rate per landing page.
3. **Search Console**, last 3 months: queries and pages with clicks, impressions, CTR, position.

Never filter or score leads by name, nationality or ethnicity, and keep personal data out of the brief.

## Questions to answer

**1. How does a lead happen?**
- Same session or after several visits? How many pages, how many minutes?
  (Reference site: 126/127 in the first visit, ~4 min, 2 pages, so the landing post is the funnel.)
- Top landing pages of people who enquired. Often 2 pages produce ~40% of leads.
- **Conversion rate per landing page** (≥15 visitors). Which *page types* convert 2–3× better?

**2. Who is the lead?** What situation are they in and how urgent is it? Answers like "other",
or a field that's always left empty, point to a situation the site doesn't name yet: write for it.

**3. Search demand by theme.** Group GSC queries into 6–10 themes with keyword rules and make
a table: clicks, impressions, CTR, leads, verdict (core / under-served / stop).
Typical finding: one theme has huge impressions, ~0.1% CTR and 0 leads. Stop writing it.

**4. Unmet demand.** Queries with high impressions, a top-10 position and ~0 clicks
(`scripts/gsc_buckets.py` prints these). Each is a retitle.

**5. What's decaying or rising.** Compare this period's landing visitors and GSC impressions
with the previous one. Check pages that suddenly lost all impressions for indexing problems.

**6. Clicks vs. position.** Clicks down while position is flat or improving means AI answers
are taking the clicks: write to be cited and answer in the title. Clicks down along with
position means a ranking problem: refresh the content.

## Output: rewrite the brief

- What converts: page types ranked by conversion, with the numbers
- What doesn't convert: themes to stop
- The title rule, plus this month's failing titles as examples
- Refresh queue: specific URLs + the query each should answer, ordered by clicks left on the table
- Net-new ideas backed by demand (query + impressions)
- Pending checks: e.g. "on <date>, compare retitled pages' positions to this baseline; revert any that fell >2 positions"
