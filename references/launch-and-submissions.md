# Launch Readiness and Submissions

How to get a site into search engines properly: the checks to pass before submitting anything, the submissions
themselves, and what to look at afterwards. Read this for any request about launching, "getting indexed",
Search Console, Bing, sitemaps or IndexNow.

Contents:
1. Who does what
2. The readiness gate (before anything is submitted)
3. Google Search Console
4. Bing Webmaster Tools
5. IndexNow
6. Other engines and channels, by market and site model
7. Business profiles
8. After submitting: what to expect and what to check
9. Reading index statuses
10. What not to do

## 1. Who does what

Submissions happen inside accounts the owner controls, so most of this work is prepared by the agent and done by
the owner. Being exact about the split is what makes the checklist usable.

| Work | Agent | Owner |
|---|---|---|
| Outside-in checks of the live site (`scripts/live_check.py`) | Does | |
| Fixes in the codebase or CMS (canonicals, redirects, sitemap, robots, markup) | Does, where it has access | Approves and deploys |
| DNS records, hosting settings, environment variables | Says exactly what to add and where | Adds them |
| Creating accounts, verifying ownership, submitting sitemaps, requesting indexing | Writes the steps | Does them |
| Reading Search Console or Bing data | Reads exports or screenshots the owner shares, or uses a connected tool | Shares access or exports |
| Listings, profiles, press, partner links | Drafts the text and the tracker | Publishes |

Rules that keep this safe:
- Never ask for passwords, API keys or verification secrets, and never ask the owner to paste them into the
  conversation. A verification code that is public by design (a `google-site-verification` value, an IndexNow key)
  is fine to handle.
- Do not create accounts, submit to a service or publish a listing in the owner's name unless they ask for that
  specific action.
- Do not send the owner's personal details (name, email, phone) to outside services. If a service asks an
  automated client for contact details, stop and ask.
- Report in three groups: **done and verified**, **prepared and waiting for you**, **could not check, and why**.

## 2. The readiness gate

Submitting a sitemap is an invitation to index everything in it. Anything wrong at that moment gets indexed too,
and is slow to undo. Pass this gate first. Run `python3 scripts/live_check.py <domain> --sample all` (every
sitemap URL, sensible up to a few hundred; leave the option off for larger sites) and then go through the list. The
script covers the items marked (script).

**One address for the site**
- [ ] The site answers on one origin. The other three variants (`http`/`https`, with and without `www`) redirect to
      it with a permanent redirect (301 or 308), ideally in one hop. (script)
- [ ] Canonical tags, `og:url`, sitemap URLs, the `Sitemap:` line in robots.txt, structured data URLs, hreflang,
      internal links, feeds and `llms.txt` all use that same origin. (script, for the pages it opens)
- [ ] The origin is set in one place in the code or CMS (one setting, one environment variable) and that setting is
      actually present in production. Usual causes of a mismatch: a domain typed into one template by hand, a
      site-address setting that differs between environments, a CMS or plugin with its own idea of the site URL,
      or a proxy or CDN that changes the host.

Why it matters: the canonical host is what gets submitted. If some pages declare one host and the sitemap
another, the owner is asked to choose an address the site itself contradicts, and engines have to guess. Check the
live responses; do not trust the docs, the config file or what the owner believes the domain to be.

**Only real content**
- [ ] No sample, seed, demo or test content is public and indexable: placeholder products or listings, invented
      entries, lorem ipsum pages, default "hello world" posts, test accounts. (script flags suspicious URLs; the
      real check is a read-through)
- [ ] Structured data describes real things. Fake Event, Product, Review, JobPosting or LocalBusiness markup is
      a spam-policy problem, not just clutter.
- [ ] Push channels (IndexNow, the Indexing API, feeds) are off until the content is real.
- [ ] Nothing expired is presented as current: discontinued products, lapsed offers, closed job postings, ended
      events, withdrawn listings. (script, where the structured data carries a date.) A passed date has two
      possible meanings, so find out which applies before advising: the item is still offered and only the markup
      is stale (correct the markup, keep the page and its sitemap entry), or the item is really over (take it out of
      the sitemap, and make sure the markup does not present it as available).

How to tell sample content from real content when nobody has said: accounts, authors or sellers named as tests;
stock or bundled images where real entries have uploaded ones; data that is too tidy (round prices, identical
descriptions, evenly spaced dates); records the site's own "about" pages never mention; leftover placeholder text.
Report the evidence and ask the owner to confirm item by item. Only they know.

If sample content must stay for now, keep it out: remove it from the sitemap **and** mark it `noindex` (a sitemap
exclusion alone does not stop discovery through links). Say plainly when a launch is blocked on this.

**Crawlers can read it**
- [ ] The important text is in the HTML a crawler receives, not only drawn by JavaScript. (script: word count of the
      home page and sampled pages; compare with the page in a browser.) Check each template separately, the home
      page included: routes are often handled by different code, and one can be missed.
- [ ] If crawlers are served prerendered HTML, it says the same thing visitors see.
- [ ] Unknown URLs return 404 or 410, not a 200 page, at the root and inside every section. Sections are often
      routed separately, so one can be right while another is not. (script)
- [ ] The canonical is still correct after JavaScript runs. A client-side app can overwrite a correct server
      canonical with its own configured address; check the rendered page in a browser.
- [ ] Production is not blocked by robots.txt or `noindex`. Staging and preview hosts are blocked or behind a login.
      (script, for production)

**The sitemap is worth submitting**
- [ ] It loads, parses, and lists only final, live, indexable, canonical URLs on the preferred origin. (script)
- [ ] `lastmod` is either the true date the page last changed or absent. (script flags identical dates)
- [ ] robots.txt names it with a full URL. (script)
- [ ] Private, thin, filtered and duplicate URLs are not in it.

**If the launch replaces an existing site**
- [ ] The old site's URLs are listed (its sitemap, plus the landing pages from analytics) and each one redirects
      permanently, in one hop, to its closest new equivalent. Not everything to the home page.
- [ ] A dated baseline of the old site's search performance is saved, so the move can be judged afterwards.
- [ ] `monitoring-and-maintenance.md`, section 7, covers the rest. Lost redirects are the usual way a relaunch
      loses its search traffic, and the live check does not test them.

**Trust basics**
- [ ] Contact details, the company name and the legal pages hold real, final facts. No visible placeholders.
- [ ] HTTPS works on every variant with a valid certificate.
- [ ] Analytics and conversion tracking are in place, so there is a baseline from day one.

Give a verdict: **ready**, **ready after these fixes** (list them), or **not ready** (say what blocks it).

## 3. Google Search Console

1. **Add the property.** Prefer a **Domain property**: it covers every subdomain and both protocols in one view, and
   it is verified with a DNS record at the domain's DNS host. A **URL-prefix property** covers one exact origin and
   can be verified with an HTML file, a meta tag, Google Analytics, Google Tag Manager or DNS. If the owner cannot
   edit DNS, use a URL-prefix property on the preferred origin.
2. **Verify.** Tell the owner the exact record type and where it goes (the DNS host, which is not always the
   registrar or the web host). The record, tag or file must stay in place for good: removing it later loses
   verification. If the site supports a verification meta tag through a setting, note the setting's name.
3. **Add a second owner** so access does not depend on one person.
4. **Submit the sitemap** by its full URL on the preferred origin. Submit the index file; the children follow.
   After a day or two each one should read "Success" with a discovered-URL count that matches the live sitemap.
5. **Inspect one URL of each template** (home, a category or listing, a detail page, an article, a help page):
   run the live test and look at the crawled HTML and screenshot. The page's main heading and text should be
   there, and the detected structured data should match the page.
6. **Run the Rich Results Test** on one URL per structured data type and fix errors. Warnings are optional fields.
7. **Request indexing** for a handful of the most important pages. There is a daily quota, and asking again for an
   unchanged URL does nothing.
8. **Connect** Search Console to the analytics property, and leave email alerts on.
9. **Check the AI setting.** Search Console's settings include a site-level control that keeps a site out of
   Google's AI Overviews and AI Mode. Make sure it is set the way the owner intends. It is separate from
   `Google-Extended` in robots.txt, which only concerns Gemini training and grounding.
10. **Note the AI report.** Search Console has a report for clicks and impressions from Google's generative AI
    features. Record a baseline once data appears.

Things people still do that no longer work: pinging a sitemap URL (the endpoint is retired), tuning `<priority>`
and `<changefreq>` (ignored), and resubmitting an unchanged sitemap every day (no effect).

## 4. Bing Webmaster Tools

Bing matters more than its share of searches suggests, because other products lean on its index: Microsoft
Copilot, and much of DuckDuckGo. Which other engines and assistants draw on it changes; confirm before naming them
in a report.

1. **Add the site.** Importing from Google Search Console is the fastest route: imported sites are verified
   automatically. Otherwise verify with the XML file, the meta tag, a DNS record, or the domain provider
   integration Bing offers.
2. **Submit the same sitemap URL.**
3. **Inspect** one URL per template, as for Google.
4. **Turn on IndexNow** (below) if the platform supports it or the site can send it.
5. **Open the AI Performance report** and record a baseline: how often the site is cited in Copilot and Bing's AI
   answers, which pages, and for which underlying queries. It reports citations, not clicks.

## 5. IndexNow

A way to tell participating engines "this URL changed" the moment it happens. Bing, Yandex, Naver, Seznam and Yep
take part, among others, and a URL sent to one is shared with the rest. Google is not a participant; it relies on
crawling and the sitemap. The current list and the protocol are at indexnow.org.

- **Key:** generate one, and serve it as a text file at the root of the preferred origin (`/{key}.txt`, containing
  only the key). The key is public by design.
- **Host must match.** The `host` in each submission, the key file's location and every submitted URL must be on the
  same origin, and that origin must be the preferred one. A key file that only loads after a redirect is a common
  cause of rejected submissions. `live_check.py --indexnow-key KEY` checks the file.
- **Send changes, not the site.** Submit a URL when it is published, materially changed or removed. Do not replay
  the whole sitemap on a timer.
- **Production only, real content only.** Keep it switched off on staging and local environments, and off on
  production while the content is still sample data.
- **Limits:** up to 10,000 URLs in one request; the key is 8 to 128 characters (letters, digits and dashes).
- **Check it works:** 200 means accepted; 202 means accepted while the key is still being checked; 403 means the key
  file was not found or did not match; 422 means a URL did not belong to the host; 429 means too many requests.
  Bing Webmaster Tools shows the URLs it received.
- Many platforms (WordPress plugins, some hosts and CDNs, several site builders) send IndexNow for you. Check before
  building it.

## 6. Other engines and channels, by market and site model

Only where the site genuinely serves that market or fits that model. Skipping these is the normal case.

| Where | When it applies |
|---|---|
| Yandex Webmaster | Audiences in Russia and neighbouring markets |
| Naver Search Advisor | South Korea |
| Baidu Search Resource Platform | Mainland China (expect local hosting and licensing requirements) |
| Seznam Webmaster | Czech Republic |
| Google Merchant Center (free listings) | Shops with a product feed |
| Google Publisher Center / news sitemaps | News publishers |
| Indexing API | Only job postings and live-stream pages; not a general indexing shortcut |
| Video and image sitemaps | Sites whose value is in media |
| App stores, plugin and extension marketplaces | Products with an app or integration |
| Agent and MCP registries | Sites with an API or MCP server for AI agents (see `ai-search-visibility.md`) |

DuckDuckGo has no submission step: it draws largely on Bing. Brave Search has no webmaster console, only a page
for asking it to fetch a URL again. Most other small engines draw on Google's or Bing's index.

## 7. Business profiles

- **Google Business Profile** is for businesses that meet customers in person, at a location or within a service
  area. A purely online business is not eligible, and a profile created with a fake or virtual address risks
  suspension. Check eligibility before recommending it.
- **Bing Places for Business** and **Apple Business** (the former Apple Business Connect) do the same job for
  their maps. Bing can import a Google profile.
- These products are renamed and moved often. Search for the current name and address before sending the owner to one.
- Use exactly the same name, address, phone, URL and description everywhere. Inconsistency is what weakens these.

## 8. After submitting

Set expectations in the report. Indexing takes days to weeks, not hours, and not every URL is indexed.

| When | Look at |
|---|---|
| Day 1 to 3 | Verification still green. Sitemaps read without errors, with the right URL counts. |
| Week 1 | Pages starting to appear in the indexing report. URL Inspection on anything important that is missing. |
| Week 2 to 4 | First impressions and queries in Performance. Rich result reports for the markup in use. Any "not indexed" reasons (section 9). |
| Month 2 on | Move to the monthly review in `monitoring-and-maintenance.md`. |

Save a dated baseline at each point (screenshots or exports). Without it nobody can tell later what changed.

## 9. Reading index statuses

The owner will send these. What each usually means and what to do:

| Status | Usual meaning | Response |
|---|---|---|
| Discovered, currently not indexed | Known but not crawled yet. Common on new or large sites. | Wait; strengthen internal links to the page; make sure the server is fast and stable. |
| Crawled, currently not indexed | Crawled and judged not worth indexing (thin, duplicate, low demand). | Improve or merge the page. Requesting indexing again will not change the verdict. |
| Duplicate, Google chose a different canonical | Another URL looks like the same page. | Check canonicals, host consistency, parameters; make the pages distinct or accept the choice. |
| Alternate page with proper canonical tag | A non-canonical variant, handled correctly. | Nothing, unless the wrong URL is the canonical. |
| Page with redirect | A redirecting URL was found. | Nothing, unless it is listed in the sitemap or linked internally: point those at the final URL. |
| Excluded by noindex | The page says not to index it. | Fine if intended. If not, remove the directive and check the template. |
| Blocked by robots.txt | Crawling is disallowed. | Fine if intended. Note that a blocked page can still be indexed without content if linked. |
| Soft 404 | The page loads with 200 but looks empty or like an error. | Return a real 404, or give the page real content. |
| Not found (404) | A removed or mistyped URL. | Redirect it if there is a true replacement; otherwise leave it. |
| Server error (5xx) | The server failed during a crawl. | Check hosting logs and stability first; crawling slows down when errors repeat. |

## 10. What not to do

- Do not submit while the readiness gate is failing "to get the clock started". It starts the wrong clock.
- Do not use paid "submit to 500 search engines" services. There are a handful of engines that matter and each is
  listed above.
- Do not request indexing in bulk through unofficial tools or the Indexing API for page types it does not cover.
- Do not remove the verification record once the site is verified.
- Do not treat structured data, a sitemap or IndexNow as a ranking lever. They help discovery and presentation;
  they do not make a weak page rank.
