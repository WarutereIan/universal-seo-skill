# Software and Service Businesses

Read this alongside the phases the job uses when the site sells software or a professional service: SaaS and
other business software, developer tools, platforms, agencies and consultancies. Sections 7 and 8 cover two
harder cases: regulated services (financial, health, legal, insurance) and specialist tools with small audiences
(monitoring and evaluation, laboratory, compliance, sector-specific systems). Nothing here replaces the main
workflow; it says where these sites differ from a shop or a publisher.

Contents:
1. What is different
2. The site is several sites
3. Finding demand when volumes are small
4. Pages that earn their place
5. Structured data
6. Off-site and AI answers
7. Regulated services
8. Specialist tools with small audiences
9. Measuring

## 1. What is different

- **The value is in few, serious searches.** A query searched fifty times a month by people choosing a system can
  be worth more than one searched fifty thousand times. Volume-led prioritising picks the wrong targets here.
- **Several people decide.** The person who will use it, the person who pays, and often IT, security, compliance
  or procurement. Each searches for different things and needs a different page.
- **The buying cycle is long.** A visit rarely converts the same day. The conversion to count is a trial, a demo
  request, a sign-up or an enquiry, followed through to qualified leads where the owner can share that.
- **The product sits behind a login.** What search engines can see is the marketing site, the documentation and
  whatever is written about the product elsewhere.
- **Buyers ask assistants.** "What is the best tool for X" is now asked of AI assistants as often as of search
  engines, and the answers lean on review sites and comparison articles.

## 2. The site is several sites

Software companies usually run more than one host: the marketing site, the application, documentation, a help
centre, a status page, a blog, sometimes a community or a developer portal. Treat each on purpose.

| Property | In search? | Notes |
|---|---|---|
| Marketing site | Yes | The preferred address everything else points back to. |
| Documentation, help centre, API reference | Usually yes | Often the best-performing content. Needs its own sitemap and canonicals. If a third-party tool hosts it, use a custom domain, and check what that tool does to titles, canonicals and indexing. |
| Application, dashboard, login, sign-up steps | No | Keep it out with a login wall or `noindex`. A robots.txt block alone does not stop the login page being listed. |
| Status page, changelog | Either | Harmless when indexed. A changelog shows the product is alive, which buyers and assistants both notice. |
| Staging, preview, demo and sandbox hosts | No | Behind a login or `noindex`. These leak more often than any other kind of page. |
| Blog on a subdomain or a hosted platform | Yes | A folder on the main site is simpler to keep consistent; do not recommend moving an established one without a migration plan. |

Run `scripts/live_check.py` once for each public host; it checks one host at a time. A Search Console Domain
property covers all of them in one place. Check that application URLs, with their IDs and query strings, have not
ended up in a sitemap.

## 3. Finding demand when volumes are small

Keyword tools report little or nothing for specialist software terms. That is not evidence of no demand.

- **Start from the buyer's words, not the tool's.** Sales calls, demo questions, support tickets, tender and
  procurement documents, job adverts for the roles that use the product, and the questions asked in the field's
  communities.
- **Search the phrases anyway.** A results page full of vendors and comparison lists is evidence of commercial
  demand even when the tool shows no volume.
- **Use first-party data early.** Search Console impressions, once they exist, are the best volume source this
  kind of site will get.
- **Label honestly.** Mark these clusters as "demand evidenced by customer language and results pages; volume
  unverified". Do not pad the plan with broad, high-volume terms to make it look bigger.

Query families that recur for software and services:

| Family | Example shape | Usual page |
|---|---|---|
| Category | "[category] software", "[category] platform for [audience]" | Product or category page |
| Problem | "how to [task]", "[problem] in [process]" | Guide that leads to the product |
| Comparison | "[rival] alternative", "[product] vs [rival]", "best [category] tools" | Comparison page (see `offsite-authority.md`, section 4) |
| Use case, role, industry | "[category] for [industry or role]" | Only where there is real proof for that audience |
| Integration | "[product] [other tool] integration" | Only for integrations that exist and are documented |
| Template, calculator, checklist | "[document] template", "[metric] calculator" | A genuinely usable tool or file |
| Brand | "[product] pricing", "[product] login", "[product] reviews", "is [product] secure" | Pricing, trust and help pages |
| Support | "how to [do thing] in [product]" | Documentation |

## 4. Pages that earn their place

- **Pricing.** A real page with real numbers, readable without JavaScript. "Contact us" is a legitimate choice for
  enterprise deals, but say what the price depends on. Missing pricing is the most common reason an assistant
  quotes a wrong or old figure.
- **Product and feature pages** that show the product: screenshots, a short video, the actual workflow.
- **Security, privacy and compliance.** Where data is hosted, certifications that are actually held, the
  sub-processors, how to report a problem. Buyers' security reviewers search for this.
- **Customer stories** with a named customer, numbers and permission.
- **Documentation** that answers "how do I" in the product's own terms.
- **Comparison and alternative pages**, fair, dated and rechecked.
- **Integrations**, one page each only where there is something to say.
- **A glossary or method guides** where the field has its own vocabulary and the company has real expertise in it.
  Not a hundred dictionary definitions.

The failure to avoid is the template stamped out for every city, industry, integration and rival with one
paragraph changed. Each page needs something only it can say.

## 5. Structured data

- `Organization` on the site, with `sameAs` links to the real profiles.
- `SoftwareApplication` (or `WebApplication`) on the product or pricing page, with offers that match the visible
  prices exactly.
- `BreadcrumbList`, and `Article` or `TechArticle` on guides and documentation.
- No star ratings for reviews the company collected about itself and published on its own site. Ratings belong
  with genuine, attributable reviews, and the rules on this are strict.
- Check Google's current gallery before promising a visual result; the supported types change.

## 6. Off-site and AI answers

Where software buyers and assistants look, beyond the general list in `offsite-authority.md`:

- **Software review platforms** for the category, and the product's page on each: correct category, current
  pricing and description, recent genuine reviews.
- **Marketplaces and partner directories** of the products it integrates with. Each listing is a link and a
  place buyers browse.
- **App stores**, if there is a mobile app: the listing is a search result in its own right.
- **Developer surfaces**, if developers are an audience: public repositories, package registries, API directories.
- **"Best of" and comparison articles** that rank for the category. Map them first
  (`ai-search-visibility.md`, section 8).
- **Communities** where practitioners ask each other what they use.
- **One citable facts page**: what the product is, who it is for, pricing, where it is available, key numbers,
  with a date. It is what writers and assistants copy from.

## 7. Regulated services

Financial services, payments, lending, insurance, investment, health and legal services. Search engines hold
these to a higher standard because bad information costs people money or health, and regulators hold the
company to one as well. SEO work has to fit inside both.

- **Say who is behind the site.** Legal entity, registration, the regulator and licence or authorisation number
  where one applies, physical address, and how to complain. On every page's footer or one click away.
- **Show who wrote and who checked.** Named authors with relevant credentials, a reviewer where the topic needs
  one, sources, and the date last reviewed.
- **State costs and risks plainly and keep them current.** Fees, rates, limits, eligibility and risk warnings in
  the page text, dated. Stale figures are a compliance problem as well as an SEO one.
- **Build compliance review into the plan.** Every page brief, title, description, comparison and claim needs
  sign-off from whoever is responsible for regulated communications before it is published. Put that step and
  its owner in the roadmap, and expect it to take time.
- **Do not write regulated claims as fact.** Returns, guarantees, "best rate", "no fees", "instant", safety of
  funds, comparisons with named competitors and customer testimonials are often restricted. Draft them as
  questions for the owner and mark them for review.
- **Target only where the company may operate.** Ask which countries it is licensed or permitted in. Separate
  pages per market where terms differ, `hreflang` where genuine alternates exist, and no pages aimed at markets
  it cannot serve.
- **Keep the transactional part out of search.** Login, onboarding, account and payment pages are `noindex` or
  behind a login.
- **Watch for impersonation.** Look at the results for the brand name with "login", "support", "customer care"
  and "app". Fake support numbers, lookalike domains and copied apps are common in this sector. Publish the
  official contact channels clearly, and tell the owner what was found.
- **Correct wrong facts at the source.** Assistants repeating an old fee or a wrong limit is a real risk here;
  the facts page and the source map matter more than usual.

The agent's role is to plan and draft. It does not decide what a regulated firm may say.

## 8. Specialist tools with small audiences

Products for a narrow professional field: monitoring and evaluation for development programmes, laboratory or
clinical systems, compliance and audit tools, software for one industry's process.

- **Expect almost no search volume, and plan for it.** The whole market may be a few thousand organisations.
  Success is being the obvious answer for a small set of exact questions, and being present where the field
  already gathers.
- **Use the field's vocabulary exactly.** Its acronyms, frameworks, standards and document types, as
  practitioners write them. Ask the owner for the terms; do not guess them from general knowledge.
- **Know who buys.** Often an organisation spending someone else's money (a funder, a ministry, a head office),
  with procurement rules, tenders and required standards. Pages that answer a procurement checklist (security,
  data ownership, hosting location, standards supported, training, pricing model) do real work.
- **Publish what practitioners use.** Method guides, worked examples, templates and reference material in the
  field's own formats earn links from the sector's resource lists, which is where its links come from.
- **Integrate with the field's standard tools** and document each integration.
- **Go where the field is.** Sector directories and resource hubs, professional associations, community forums
  and mailing lists, conferences, standards bodies, and the publications practitioners read. A general software
  directory matters less than one list the sector trusts.
- **Languages and countries.** These audiences are often spread across many countries. Translate only what will
  be maintained, and start with the pages buyers need (product, pricing, security) before the blog.
- **Case studies need care.** Name the client only with permission, and never expose data about the people the
  client serves.

## 9. Measuring

- Trials, demo requests, sign-ups and enquiries by landing page, not sessions.
- Qualified leads and pipeline from organic and from assistant referrals, where the owner can connect them.
- Brand against non-brand queries: growth in non-brand is the real test.
- Documentation and help traffic separately from marketing traffic; they answer different questions.
- For long cycles, leading indicators in between: impressions for the target clusters, pricing-page views,
  returning visitors, mentions in the source map.
- Small numbers move slowly and noisily. Report trends over a quarter, and say when a change is too small to read.
