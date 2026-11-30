# Technical SEO Playbook

This is a practical audit checklist, not a claim that every item applies to every site. Mark each item **Pass / Issue / Not checked / N/A**, add evidence, severity, owner, and proposed fix.

## 1. Access and baseline
- Confirm domain/property ownership in Google Search Console.
- Confirm analytics property and conversion events.
- Record current organic clicks, impressions, CTR, average position, landing sessions, and conversions.
- Record sitemap URLs, indexed page count, and known migrations.
- Confirm staging environments are blocked from indexing and production is not accidentally blocked.

## 2. Crawl and indexation
- Check robots.txt for unintended disallow rules.
- Check XML sitemap validity, canonical URLs, status codes, and last-modified accuracy.
- Ensure important indexable pages return 200.
- Identify redirect chains, loops, 404s, soft 404s, and orphan pages.
- Check meta robots and X-Robots-Tag directives.
- Ensure canonicals point to the preferred URL and are not contradictory.
- Review duplicate content from parameters, filters, sorting, tracking parameters, trailing slashes, and alternate hostnames.
- Use Search Console URL Inspection on representative templates.

## 3. Rendering and mobile
- Confirm core content and links are available to crawlers after rendering.
- Test important pages with URL Inspection and rendered HTML.
- Check mobile layout, navigation, forms, buttons, overlays, and interstitials.
- Check Core Web Vitals using field data where available; lab tests help diagnose but are not the same as field data.
- Review image dimensions, modern formats, compression, responsive sources, and lazy loading.
- Avoid lazy-loading above-the-fold hero/LCP images.

## 4. On-page
- Unique, descriptive title tags.
- Useful meta descriptions that accurately summarise the page.
- One clear main heading and logical subheadings.
- Descriptive, stable URLs.
- Content that answers the intent fully and distinctly.
- Useful alt text for informative images; empty alt for decorative images.
- Descriptive anchor text and contextual internal links.
- Breadcrumbs where useful.
- No keyword stuffing or repetitive boilerplate.

## 5. Architecture and internal links
- Important pages reachable through crawlable links.
- Logical topical groupings and navigation.
- Related pages link to one another naturally.
- No important orphan pages.
- Pagination is crawlable where needed.
- Faceted navigation does not create uncontrolled URL explosions.
- Use canonical/noindex/robots controls carefully; robots blocking alone does not guarantee deindexation.

## 6. Structured data
- Add only schema types appropriate to visible page content.
- Keep structured data accurate, current, and consistent with the page.
- Validate syntax and eligibility.
- Never fabricate ratings, reviews, prices, availability, events, addresses, or credentials.
- Structured data does not guarantee rich results or ranking improvements.

## 7. Local and international
- Local pages reflect genuine service coverage and unique local information.
- Business name, address, phone, opening hours, and service area are accurate where relevant.
- Do not create fake offices or doorway location pages.
- Use language-specific URLs and `hreflang` only when the site has genuine alternate language/region versions.
- Ensure canonicals and `hreflang` references are mutually consistent.

## 8. Migrations and changes
- Inventory old URLs and map them to the closest relevant new URLs.
- Use permanent redirects for permanently moved pages.
- Update internal links, canonicals, sitemaps, and structured data.
- Preserve useful content and backlinks.
- Monitor Search Console, server logs, traffic, and conversions after launch.
- Do not redirect every old URL to the homepage.

## 9. Severity model
- **Critical:** blocks crawling/indexing or breaks core revenue pages.
- **High:** affects important page templates, duplicates, or significant discoverability.
- **Medium:** weakens relevance, internal linking, metadata, or performance on valuable pages.
- **Low:** minor enhancements with limited impact.

Every finding should include: URL/template, evidence, impact, recommended fix, owner, and verification method.
