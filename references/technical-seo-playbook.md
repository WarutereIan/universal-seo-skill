# Technical SEO Playbook

A practical audit checklist, not a claim that every item applies to every site. Mark each item
**Pass / Issue / Not checked / N/A**, and for every issue record the URL or template, the evidence, the severity,
the owner and the fix.

Start with `python3 scripts/live_check.py <domain> <a path per template>`. It settles sections 2 and 3 and parts of
4, 5 and 8 from outside in about a minute, and its output is evidence you can quote. Everything it cannot see
(Search Console data, field performance, pages behind a login) stays "Not checked" until someone looks.

Contents:
1. Access and baseline
2. One address for the site
3. Crawling and indexing
4. Rendering and JavaScript
5. Sitemaps and robots.txt
6. On-page
7. Architecture and internal links
8. Structured data
9. Performance and mobile
10. Local and international
11. AI crawler access
12. Migrations and changes
13. Severity model

## 1. Access and baseline
- Confirm who owns the domain, DNS, hosting, the CMS or repository, Search Console, Bing Webmaster Tools and analytics.
- Record current organic clicks, impressions, CTR, average position, landing sessions and conversions, with the date.
- Record sitemap URLs, indexed page count and any known migrations.
- Note how the site is built and deployed: framework, rendering model, where head tags, redirects, robots.txt and
  sitemaps are generated, and which settings or environment variables they depend on.

## 2. One address for the site
- Exactly one origin serves the site. `http` and `https`, with and without `www`, all reach it by a permanent
  redirect (301 or 308), ideally in one hop.
- Canonical tags, `og:url`, sitemap URLs, robots.txt `Sitemap:` lines, structured data, hreflang and internal links
  all use that origin, on every template. Check each template, not one representative page.
- The origin comes from one setting, and production actually has it. When one page disagrees with the others,
  look for a domain typed into a template, a setting that differs between environments, a CMS or plugin with its
  own site URL, or a proxy that changes the host.
- Trailing slashes, letter case and `index.html` variants resolve to one form.
- Tracking and filter parameters do not create indexable duplicates.
- Preview, staging and old domains are redirected, blocked by a login, or `noindex`.

Verify this on the live site. Documentation and config files say what was intended; responses say what is true.

## 3. Crawling and indexing
- Important pages return 200. Find redirect chains, loops, 404s, soft 404s and orphan pages.
- Unknown URLs return 404 or 410, at the root and within each section (the script tests both). A single-page app
  that answers 200 for every path creates soft 404s at scale.
- Expired items (discontinued products, lapsed offers, closed job postings, ended events) leave the sitemap, and
  their markup stops describing them as available.
- `noindex` (meta robots or `X-Robots-Tag`) is on the pages that should have it and no others. A `noindex` only
  works when the page can be crawled; a robots.txt block hides it from the crawler.
- A robots.txt block stops crawling, not indexing: a blocked URL that others link to can still appear, without content.
- Each page has one canonical, absolute, pointing at itself or its true primary version, and it does not
  contradict the redirect or the sitemap. Check it in the server HTML and again in the rendered page: a client-side
  app can replace a correct canonical with one built from its own configured address.
- No sample, test or placeholder content is indexable.
- Use URL Inspection on a representative URL of each template when Search Console access exists.

## 4. Rendering and JavaScript
- The main heading, text and links of each template are present in the HTML the server returns. Fetch without
  JavaScript and read the result.
- Google renders JavaScript, but later than it crawls; many other crawlers, including most AI crawlers, should be
  assumed not to. Server rendering, static generation or hydration of server HTML is the durable answer.
- Serving prerendered HTML to crawlers only is a workaround Google tolerates rather than recommends. If it is in
  use: the crawler page must say what visitors see (same title, headings, text, prices, links), it should be built
  from the same data and content files so it cannot drift, and the list of crawlers it is served to must be kept
  current.
- Check for templates the workaround misses. Any route served by a different mechanism from the rest (a static
  file, a separate app, a cached page) can fall outside it.
- Links are real `<a href>` elements, not click handlers.
- Lazy-loaded content does not depend on scrolling or interaction to appear.

## 5. Sitemaps and robots.txt
- Sitemaps load, parse, and list only final, indexable, canonical URLs on the preferred origin. At most 50,000 URLs
  and 50 MB uncompressed per file; an index file for more.
- `lastmod` is the real date of the last meaningful change, or absent. Engines stop trusting it when every URL
  carries today's date. `priority` and `changefreq` are ignored by Google.
- New or changed page types appear in the sitemap automatically, without someone editing a list.
- robots.txt returns 200 as plain text, is under 500 KiB, names the sitemap by full URL, and blocks only what should
  not be crawled (private areas, internal search, endless filter combinations).
- Check robots.txt on production and on staging. Each should be right for its own purpose.

## 6. On-page
- Unique, descriptive title on every page; a meta description that accurately summarises it.
- One clear main heading and a logical order of subheadings.
- Descriptive, stable URLs.
- Content that answers the intent fully and is distinct from other pages on the site.
- Alt text on images that carry information; empty alt on decorative ones.
- Descriptive anchor text and contextual internal links.
- Social tags (`og:title`, `og:description`, `og:image`, `og:url`) so shared links look right.
- No keyword stuffing or repeated boilerplate.

## 7. Architecture and internal links
- Every important page is reachable through crawlable links within a few clicks of the home page.
- Logical groupings, with related pages linking to one another.
- Breadcrumbs where the site has depth.
- Pagination is crawlable, and each page of a list has its own canonical.
- Filters and sorting do not create an unbounded number of URLs. Control them deliberately with canonical,
  `noindex` or robots rules, knowing what each one does and does not do.

## 8. Structured data
- Use only types that match what is visibly on the page, and keep them accurate and current.
- Valid JSON-LD that parses (the script reports blocks that do not), validated with the Rich Results Test and the
  Schema Markup Validator.
- Never fabricate ratings, reviews, prices, availability, events, addresses or credentials.
- Google retires rich result types regularly. FAQ and HowTo results are gone, and several others were withdrawn
  in 2025 and 2026. Before promising a visual result from markup, check Google's current search gallery. The
  markup can still be worth keeping as plain facts for other readers.
- Structured data does not guarantee a rich result or a ranking gain.

## 9. Performance and mobile
- Judge Core Web Vitals on field data where it exists, at the 75th percentile: LCP within 2.5 seconds, INP within
  200 milliseconds, CLS within 0.1. Lab tests help diagnose; they are not the measure.
- Mobile layout, navigation, forms, buttons, overlays and interstitials all work at phone width.
- Images have dimensions, modern formats, compression and responsive sources. Do not lazy-load the main image
  above the fold.
- Server response is fast and stable; repeated 5xx errors slow crawling.

## 10. Local and international
- Local pages reflect genuine service coverage with unique local information. No fake offices, no doorway pages.
- Name, address, phone, hours and service area are accurate and identical everywhere they appear.
- Separate URLs per language or region, with `hreflang` only where genuine alternates exist, each version
  referencing the others and itself, and canonicals that agree.

## 11. AI crawler access
- robots.txt reflects a deliberate choice for each kind of AI crawler: training, search index, and user fetch.
- No firewall, CDN rule or rate limit refuses crawlers that robots.txt allows.
- Details and current names: `ai-search-visibility.md`.

## 12. Migrations and changes
- Inventory old URLs and map each to the closest relevant new URL. Not everything to the home page.
- Permanent redirects for permanent moves.
- Update internal links, canonicals, sitemaps and structured data to the new URLs.
- Preserve useful content and the pages that have backlinks.
- Use the engine's change-of-address tool when the domain itself changes.
- Baseline before, monitor after: Search Console, server logs, traffic and conversions.

## 13. Severity model
- **Critical:** blocks crawling or indexing, splits the site across hosts, exposes test content to the index, or
  breaks core revenue pages.
- **High:** affects an important template, creates duplicates at scale, or hides content from crawlers.
- **Medium:** weakens relevance, internal linking, metadata or performance on valuable pages.
- **Low:** minor improvements with limited effect.

Every finding should include: URL or template, evidence, impact, recommended fix, owner, and how the fix will be
verified.
