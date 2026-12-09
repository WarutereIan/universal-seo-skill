# Monitoring and Maintenance

SEO work decays quietly: a deploy drops a canonical, a setting is lost in a move between environments, a sitemap
keeps listing pages that were removed. This is the routine that catches it. Read it when asked to check on a site's SEO health,
after a deploy that touched SEO, when traffic has dropped, or when setting up a recurring review.

## 1. After every deploy that touches routing, templates, head tags, robots or sitemaps

Run `python3 scripts/live_check.py <domain> <one path per template>` and compare with the last run (keep the
`--json` output with the date). It takes a minute and catches the regressions that matter most:

- A second host or protocol serving the site, or a redirect that became temporary
- A canonical, `og:url` or sitemap URL on the wrong host
- A page template that lost its text for crawlers
- `noindex` or a robots.txt block that leaked from staging
- A sitemap that stopped loading or lists dead or redirecting URLs
- Unknown URLs answering 200

A site with its own documented checks should run those too. Where the documented steps and the live site disagree,
the live site is right and the documentation needs correcting: say so in the report.

## 2. Weekly, for the first month after launch or a migration

- Search Console: verification still valid, sitemaps read, no new spikes in "not indexed" reasons or server errors.
- Bing Webmaster Tools: the same.
- Spot-check one URL per template with URL Inspection.
- Note the first queries and pages earning impressions.

## 3. Monthly

- **Performance:** clicks, impressions, CTR and position by page and by query; brand against non-brand; by country
  and device. Compare with the previous month and the same month last year where it exists.
- **Indexing:** indexed against submitted; new exclusion reasons; pages that dropped out.
- **Opportunities:** pages with impressions and a weak CTR (rewrite the title and description); queries just off the
  first page (improve the page, add internal links); queries with no fitting page (a brief for the content plan).
- **Outcomes:** leads, sales, bookings or sign-ups from organic landing pages, not only visits.
- **AI visibility:** the fixed prompt set and assistant referrals (`ai-search-visibility.md`, section 9).
- **Off-site:** new listings, links and mentions against the tracker.

Write down what changed on the site that month. Without a change log nobody can connect a result to a cause.

## 4. Quarterly

- Recheck every fact on comparison pages and anywhere prices, limits or third-party details are quoted.
- Review content for staleness: dates, screenshots, discontinued features, seasonal pages.
- Crawl the site for broken links, redirect chains, orphan pages and duplicate titles.
- Check Core Web Vitals field data for the main templates.
- Revisit the keyword and page plan against real query data. Drop what is not working; expand what is.
- Confirm the crawler names and robots rules for AI assistants are still current.

## 5. Yearly, and on any change of hands

- Domain and certificate renewals; who holds the registrar and DNS logins.
- Who the verified owners are in Search Console and Bing. Remove people who have left; keep at least two.
- That verification records are still in DNS or on the site.
- That analytics and conversion tracking still fire.

## 6. When traffic drops

Work from the cheapest explanation to the most expensive. Most drops are self-inflicted and visible from outside.

1. **Is it real?** Check tracking first (a broken tag looks like a traffic collapse). Compare Search Console clicks
   with analytics sessions.
2. **What exactly fell?** One page, one template, one country, one device, brand or non-brand? A narrow drop points
   at a page or template; a broad one at the site or the engine.
3. **What changed on the site?** Deploys, migrations, redirects, template edits, robots or canonical changes in the
   days before. Run the live check.
4. **Is anything flagged?** Manual actions and security issues in Search Console; server errors in the crawl stats.
5. **Did the results page change?** A new feature, an AI answer or a competitor taking the click, with the position
   unchanged, shows as falling CTR at a steady rank.
6. **Did the engine change?** Compare the date with confirmed ranking updates. If it lines up, look at which page
   types lost and what the pages that gained do better. There is rarely a quick fix; improve the pages.
7. **Is it seasonal?** Compare with the same weeks a year earlier and with search interest for the topic.

State which of these were checked and which could not be.

## 7. Migrations and redesigns

Treat any change of domain, host, URL structure or platform as a launch: map every old URL to its closest new one
with a permanent redirect, update canonicals, sitemaps, internal links and structured data to the new URLs, keep the
old sitemap available for a while so engines find the redirects, use the engine's change-of-address tool when the
domain changes, and then run the readiness gate again from the top. Take a full baseline first.
