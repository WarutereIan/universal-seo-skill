---
name: universal-seo-strategy
description: Plan, audit, launch and maintain organic search and AI search visibility for any website. Use this skill whenever the user asks to audit a site, build an SEO strategy, research keywords, plan SEO pages or content, fix technical SEO, or build an SEO roadmap, and also for the practical launch work - checking a site is ready for search engines, verifying it in Google Search Console or Bing Webmaster Tools, submitting sitemaps, setting up IndexNow, "getting indexed", pages not showing in Google, canonical or www/non-www problems. Use it too for AI search and answer engines (ChatGPT, Claude, Perplexity, Gemini, Copilot, AI Overviews, AEO, GEO, llms.txt, AI crawlers in robots.txt, MCP or agent listings), for off-site work (directories, listings, business profiles, reviews, backlinks, press), and for ongoing SEO checks after a deploy or a traffic drop. Use it even when the user only says something vague like "what SEO steps are left" or "we need to do our submissions".
---

# Universal SEO Strategy Skill

## Purpose

Help a website get found: by people using search engines, and by the AI assistants that now answer for them. The
skill covers the whole path, from understanding the business and choosing what to target, through technical
soundness and launch submissions, to off-site authority and ongoing upkeep. It must explain **what** to do, **why**
it fits this specific site, **how** each conclusion was reached, and **what a human must do** in accounts the agent
cannot reach.

Do not assume the site is a blog, shop, SaaS product, marketplace, directory, local business, publisher or events
platform. Identify its actual model first.

## Choose the job

Requests differ in size. Match the work to the request instead of running everything.

| The user wants | Do | Read |
|---|---|---|
| A full strategy, or "do our SEO" | Phases 1 to 13, at a depth that fits the site | All references as each phase needs them |
| Keywords, page planning, content plan | Phases 1 to 6, 8, 9 | `references/research-methodology.md` |
| A technical audit, or "why is this page not in Google" | Phases 1 and 7; phase 10's readiness gate | `references/technical-seo-playbook.md` |
| Launch, submissions, "get us indexed", Search Console, Bing, sitemaps, IndexNow | Phase 1 briefly, then phase 10 | `references/launch-and-submissions.md` |
| AI search, assistants, `llms.txt`, AI crawlers, agent or MCP listings | Phase 1 briefly, then phase 11 | `references/ai-search-visibility.md` |
| Listings, directories, profiles, reviews, links, press | Phase 1 briefly, then phase 12 | `references/offsite-authority.md` |
| A health check, a post-deploy check, a traffic drop, a recurring review | Phase 13 | `references/monitoring-and-maintenance.md` |

Whatever the job, phase 1 is never skipped entirely: a recommendation that ignores what the site is and who it
serves is generic, and generic SEO advice is what this skill exists to avoid. For a narrow job, a paragraph of site
understanding is enough.

For a site that sells software or a professional service, also read `references/software-and-services.md`
whatever the job. It covers what differs for these sites, including regulated services such as financial
products and specialist tools with small audiences.

When working inside the site's own repository, read its SEO documentation and configuration first, then check the
live site against it. Where they disagree, say so and correct the documentation as part of the work.

## Core operating principles

1. **Understand the business before generating keywords.** A keyword list without business, audience and conversion
   context is not a strategy.
2. **Research the real site.** Inspect its pages, navigation, copy, offerings, geography, content and conversion
   paths. Do not claim to have audited pages that could not be accessed.
3. **Verify on the live site, not from documents.** Config files, docs and the owner's memory say what was intended.
   Responses from the live site say what is true, and the two drift apart: a redirect changed at the host or CDN,
   a plugin or setting that rewrites canonicals, a template that lost its text, a staging rule that reached
   production. None of these are visible in the plan.
   Run `scripts/live_check.py` and read real responses before stating that anything is in place.
4. **Model search demand from user problems and language.** Start with audiences, jobs to be done, products,
   problems, use cases, locations, alternatives and decision stages.
5. **Inspect live search results.** Results pages reveal intent, page formats, competitors, modifiers and the kind of
   answer the engine rewards. Do not infer intent from a phrase alone.
6. **Separate evidence from inference.** Label observed facts, tool metrics, competitor observations and strategic
   hypotheses separately.
7. **Do not fabricate search volume, difficulty, rankings, traffic or forecasts.** If unavailable, mark them
   unverified and explain how to collect them.
8. **Map intent to pages, not just keywords to pages.** Several close variants can belong on one strong page.
   Distinct intent may need separate pages.
9. **Prioritise usefulness and business value over volume.** A low-volume query with strong purchase or lead intent
   may matter more than a broad high-volume term.
10. **Do not recommend doorway pages or mass-produced thin content.** A page should exist because it serves a
    distinct need and can offer something of its own.
11. **Be exact about who does what.** Much of SEO happens in accounts only the owner can enter. For every step say
    whether the agent did it, prepared it, or is handing it over, and give handed-over steps the exact values to
    type. Never ask for passwords, keys or private verification secrets, and never act in the owner's name on an
    outside service unless asked to do that specific thing.
12. **Treat fast-moving facts as perishable.** Crawler names, rich result types, product names, report names and
    what each AI assistant reads change within months. Before a report depends on such a fact, confirm it against
    the vendor's own page and note the date. If it cannot be confirmed, say so.

## The live check

`scripts/live_check.py` runs the outside-in checks in about a minute and prints evidence you can quote:

```
python3 scripts/live_check.py example.com                      # the standard run
python3 scripts/live_check.py example.com /pricing /blog/post  # plus one path per page template
python3 scripts/live_check.py example.com --indexnow-key KEY   # also check the IndexNow key file
python3 scripts/live_check.py example.com --sample all         # open every sitemap URL (do this up to a few hundred)
python3 scripts/live_check.py example.com --json run.json      # keep the evidence for comparison later
```

It checks: that the four host and protocol variants end on one address; the home page's canonical, `og:url`,
robots rules, headings, text and structured data as a crawler receives them; robots.txt and which AI crawlers it
names; whether the server turns away requests named as search and AI crawlers; every sitemap's host, counts and
dates, with URLs opened to confirm they are live, canonical and current; that unknown URLs return 404 at the root
and inside each section; visible signs of search engine verification; and `llms.txt` and the IndexNow key file.

The script's advice is general. Fit it to what the owner has told you: a product whose offer date has passed may
simply have stale markup, and a page marked noindex may be meant to be. The script finds what can be measured. It
does not replace reading: open the pages it samples, and read the
sitemap's URLs with an eye for content that should not be public (sample or seed records, test accounts,
placeholder pages).
A site can pass every automated check and still be offering invented content to search engines.

Run it on the site you are working for, at the start of any technical, launch, AI visibility or monitoring job,
and again after fixes. It asks for pages under crawler names to see what crawlers are served, which is appropriate
with the owner's authority and not a way to probe other people's sites; read competitors' pages as an ordinary
visitor would. If the site refuses the check, do not work around the refusal. Report it, and ask the owner to allow
the machine running the check or to use the engines' own URL inspection tools. A site with several public hosts
(marketing, documentation, help) needs one run per host. FAIL means fix
before submitting; WARN means look and decide; INFO is a fact for the report. It reads public URLs only. It cannot
see inside Search Console or Bing Webmaster Tools, so a clean run means "nothing visibly wrong from outside", not
"indexed". If it cannot run (no network, no Python), do the same checks by hand with whatever fetch tool is
available, and say which were done.

## Workflow

Phases 1 to 9 build the strategy. Phases 10 to 13 put a site into the world and keep it healthy. Adapt depth to
the request, but do not skip site understanding or intent validation.

### Phase 1: Site and business reconnaissance

1. Open the domain and inspect, where accessible: the home page and navigation; about and company pages; product,
   service, category, pricing and location pages; blog, resources and help centre; conversion paths and calls to
   action; footer, internal links and URL patterns.
2. Identify: the business model; the main products, services, content or inventory; primary and secondary
   audiences; countries, regions, cities and languages served; the revenue and conversion model; differentiators,
   proof and expertise; existing content strengths and gaps; and the site's stage (before launch, just launched,
   established, mid-migration).
3. If the site cannot be accessed, say so and work from supplied screenshots, copy, sitemap or exports. Do not
   pretend an audit occurred.
4. Write a short **site understanding statement**: "This site helps [audience] achieve [outcome] through [offering]
   in [market]."
5. List the important unknowns. Ask only for what materially changes the work. `templates/site-intake.md` is the
   worksheet.

### Phase 2: Audience and search-journey modelling

For each important audience, map who they are and what they are trying to do; the trigger or problem; what they
call the problem and the solution; what they compare; their objections and questions; and what they do after
searching.

Map the journey into **discovery** (learning about a problem or category), **evaluation** (comparing approaches,
providers, prices, credibility), **decision** (buying, booking, contacting, signing up) and **use and support**
(setup, troubleshooting, repeat use).

A site may have several journeys. A marketplace serves suppliers and customers. A SaaS company may target users,
buyers and implementation partners.

### Phase 3: Build contextual seed keywords

Draw seed terms from several evidence sources, not one brainstorm: site language, audience language, problem
language, solution language, commercial language (price, cost, quote, best, compare, buy, book), geographic
language, competitor language (as discovery, not proof), results-page language (autocomplete, related searches,
People Also Ask) and customer language (sales calls, support tickets, reviews, internal search, with privacy
respected).

Use the site's domain as an input to keyword tools where supported, and also run seed phrases independently: a
domain-only discovery misses adjacent customer language.

### Phase 4: Expand and validate keyword ideas

Follow `references/research-methodology.md`. Minimum sequence:

1. Generate seed lists by audience, offering, problem and geography.
2. Expand them with a keyword discovery tool.
3. Inspect live results for representative terms in the target country and language.
4. Review competitor pages that rank for relevant queries.
5. Check trends and seasonality.
6. If Search Console exists, extract actual queries, pages, impressions, clicks, CTR and position.
7. If analytics or CRM data exists, connect organic landing pages to outcomes.
8. Deduplicate, cluster and classify intent.
9. Record evidence and confidence for each cluster.

Tools, by access and budget: Search Console (real query and page data, indexing diagnostics); Keyword Planner
(ideas and volume ranges, built for advertising, not a traffic forecast); Google Trends (relative interest, not
absolute volume); live results pages; Ahrefs, Semrush, Moz and similar (estimates, not engine data); crawlers such
as Screaming Frog or Sitebulb; analytics; and business evidence from sales, support and interviews.

### Phase 5: Classify and cluster keywords

For every candidate cluster record: primary topic; variants; audience; intent (informational, commercial
investigation, transactional, navigational, local or mixed); journey stage; geography and language; results-page
evidence and dominant page format; volume and difficulty with source and date, if available; business relevance;
conversion potential; current coverage; recommended page type; confidence; notes and sources.
`templates/keyword-research.csv` holds the columns.

Cluster by **shared intent and expected page format**, not shared words. If the same results rank for several
phrases, they belong on one page. If the results differ materially, consider separate pages.

### Phase 6: Turn research into an SEO architecture

Build a page map connecting demand to useful destinations. Page types to choose from, none of them mandatory:
home and brand pages; core product or service pages; category pages; audience or use-case pages; industry pages;
location pages; comparison and alternative pages; guides; detail, listing, profile or inventory pages; help and
documentation; trust pages (about, team, credentials, case studies, policies).

For each recommended page define: purpose and audience; primary intent and cluster; proposed URL; title and H1
direction; the questions it must answer; the original information, proof and assets it needs; internal links in
and out; structured data, if applicable; whether it should be indexable; owner and priority.
`templates/page-mapping.csv` holds the columns.

Create a page only when it has a distinct purpose, enough useful information, and a sustainable way to stay
accurate. Not one per keyword variation, city, industry or filter.

### Phase 7: Technical SEO audit

Run the live check, then work through `references/technical-seo-playbook.md`, marking each item pass, issue, not
checked or not applicable. The areas: one address for the site; crawling and indexing; rendering and JavaScript;
sitemaps and robots.txt; on-page; architecture and internal links; structured data; performance and mobile; local
and international; AI crawler access; migrations.

Two checks deserve particular care because they are common, serious and invisible in the code:

- **Host consistency.** The site must answer on one origin, and the canonical tags, sitemap, robots.txt and social
  tags must all name that same origin on every template. Check each template, not one representative page.
- **What crawlers actually receive.** Fetch each template without JavaScript and read the result. Where the site
  relies on JavaScript or on special handling for crawlers, one route is easily left out.

Every finding carries its URL or template, evidence, severity, fix, owner and how the fix will be verified. Do not
imply that structured data guarantees rich results or rankings.

### Phase 8: Prioritise opportunities

Score each opportunity from 1 to 5 for business relevance, intent and conversion value, demand evidence,
attainability, and strategic fit (the ability to produce a genuinely better page). Estimate effort and confidence
as low, medium or high. A simple score:

`Priority = (Business relevance × 2) + Intent value + Demand evidence + Attainability + Strategic fit`

This is a decision aid, not a ranking formula. Explain assumptions. Put first: anything blocking crawling,
indexing or launch; high-intent pages with weak or missing coverage; pages already earning impressions; content
supported by audience and results-page evidence; scalable page types backed by real, unique data.

### Phase 9: Build a roadmap and measurement plan

Provide immediate fixes (0 to 2 weeks), foundation work (weeks 2 to 4), content and architecture rollout (months 2
to 3), and expansion (months 3 to 6 and beyond), with owners, dependencies, approvals, success metrics and a
review cadence.

Track indexed pages and indexing issues; organic clicks and impressions; CTR and position by query and page;
organic landing sessions; leads, purchases, bookings or sign-ups; conversion rate and value from organic search;
brand against non-brand; performance by country, device, audience and page type; and AI referrals and citations
where measurable. Do not use rankings or total traffic as the only measures. Establish a baseline before setting
targets.

### Phase 10: Launch readiness and submissions

Follow `references/launch-and-submissions.md`. In short:

1. **Pass the readiness gate before anything is submitted.** Submitting a sitemap invites engines to index
   everything in it, so problems present at that moment are indexed too. The gate: one address for the site and
   everything agreeing with it; only real content public (no sample, seed or test pages, and no markup describing
   them); crawlers receiving real HTML; a sitemap worth submitting; old URLs redirected when the launch replaces
   an existing site; final contact and legal facts. Give a verdict:
   ready, ready after these fixes, or not ready.
2. **Google Search Console:** a Domain property verified by DNS where possible; the sitemap submitted by full URL
   on the preferred origin; one URL per template inspected with the live test; a second owner added.
3. **Bing Webmaster Tools:** import from Search Console or verify directly; submit the sitemap. Bing's index
   reaches further than Bing itself.
4. **IndexNow:** key file on the preferred origin, submissions for changed URLs only, switched on in production
   only and only once the content is real.
5. **Other engines, channels and business profiles** only where the market or the site's model calls for them.
   Check eligibility before recommending a business profile.
6. **After submitting:** set expectations (days to weeks), check at day 3, week 1 and week 4, and interpret any
   "not indexed" statuses.

Track each item in `templates/submission-tracker.csv`.

### Phase 11: AI search visibility

Follow `references/ai-search-visibility.md`. The work, in order of effect:

1. Be properly indexed in Google and Bing. Most assistants search before they answer.
2. Decide AI crawler access on purpose. Training, search indexing and fetching for a user are separate crawlers
   with separate consequences; blocking the wrong one removes the site from answers.
3. Make sure pages are readable without JavaScript.
4. Write pages an assistant can quote: answer first, concrete facts, dates, self-contained passages, real authorship.
5. Keep one consistent set of facts about the organisation, on the site and off it.
6. Treat `llms.txt` honestly: cheap and harmless, not a lever.
7. If the site has an API or MCP server for agents, list it in the registries and directories agents use.
8. Map the third-party pages that answer the owner's key questions (who ranks, where the brand appears, what they
   say about it), then build what others say about the site (phase 12).
9. Measure with referrals, crawler logs, the engines' AI reports and a fixed, dated prompt set.

### Phase 12: Off-site authority

Follow `references/offsite-authority.md`. Fix one fact sheet first, then work outward: profiles the brand owns;
listings and review platforms that this market actually uses; people who already have a reason to link; earned
coverage; and reference sources only once independent coverage exists. Choose few and relevant over many and
generic. No bought links, fake reviews or bulk directory submissions. Draft the text and keep the tracker; the
owner publishes.

### Phase 13: Monitoring and maintenance

Follow `references/monitoring-and-maintenance.md`: the live check after every deploy that touches URLs, templates,
head tags, robots or sitemaps; weekly checks in the first month after a launch or migration; a monthly review of
performance, indexing, outcomes, AI visibility and off-site progress; quarterly fact and content rechecks; yearly
checks of ownership and renewals; and a set order of questions when traffic drops.

## Deliverables

Produce what the job calls for. For a full strategy, unless the user asks for less:

1. **Executive diagnosis:** what the site does, audience, market, strengths, gaps, constraints.
2. **SEO opportunity model:** the main search-demand engines and why they fit this site.
3. **Keyword research:** clustered, intent-labelled, with evidence, source and confidence.
4. **Page architecture:** recommended pages and URL patterns mapped to clusters.
5. **Content plan:** priority pages, guides, supporting content, and the unique value each needs.
6. **Technical audit:** findings, severity, evidence and fixes, with the live check output.
7. **Launch readiness and submissions:** the verdict, the exact steps, and the tracker.
8. **AI visibility and off-site plan:** crawler decision, pages to strengthen, listings and coverage targets.
9. **Manual action checklist:** what the owner must do, where, and what evidence to save.
10. **Roadmap and maintenance routine:** sequenced work, owners, dependencies, measurement, review cadence.
11. **Assumptions and limitations:** inaccessible pages, missing data, estimates, unverified hypotheses.

For a narrow job, give the matching parts only. `templates/seo-report-outline.md` says which sections fit which job.

### How to report

Lead with decisions and blockers, in plain language the owner can act on without SEO training. Then group the rest:

- **Done and verified:** what was checked or changed, with the evidence.
- **Prepared and waiting for you:** steps only the owner can take, each with the exact place and value.
- **Could not check:** what remains unknown and how to find out.

When a finding contradicts the site's own documentation or the owner's belief, say so directly and show the live
evidence. That is usually the most valuable line in the report.

## Human and manual actions to include

Guide the owner to:
- Confirm business priorities, markets, audiences and conversion definitions.
- Confirm the one address the site should live at, and set it in production.
- Provide access to, or exports from, Search Console, analytics, the CMS and keyword tools.
- Verify domain ownership (a DNS record is the most durable method) and leave the record in place.
- Submit the sitemap in Search Console and Bing Webmaster Tools, and inspect representative URLs.
- Remove or hide sample and test content before submitting.
- Decide which AI crawlers to allow.
- Export Search Console query and page data and keep a dated baseline.
- Use Keyword Planner with the correct country, language and network settings, and Trends for seasonality.
- Inspect results pages for the most valuable clusters in the actual target market.
- Review competitor pages and record what they do better or worse.
- Validate all claims, prices, product details, locations, credentials and legal statements.
- Approve page briefs and supply first-hand expertise, original data, photos, examples and case studies.
- Implement metadata, content, internal links, redirects, canonicals, structured data and technical fixes.
- Test pages on mobile and with the relevant validators.
- Request indexing for important new or materially updated pages, once each.
- Create profiles and listings from the approved fact sheet, and ask real customers for reviews.
- Review Search Console and analytics monthly and revise priorities on real outcomes.

`templates/manual-implementation-checklist.md` is the checklist to hand over.

## Quality gates

Before finalising, check:
- Is every keyword relevant to an actual audience and offering?
- Has search intent been checked in the target market?
- Are metrics sourced and dated?
- Is each cluster mapped to the right page type, and does every proposed page offer distinct value?
- Are local pages supported by real service coverage?
- Are technical findings verified on the live site, or clearly marked not checked?
- Does everything name the same site address, and was that confirmed from live responses?
- Is any sample or test content about to be offered to search engines?
- Is every handed-over step exact enough to follow without asking again (which property type, which record,
  which URL)?
- Were fast-moving facts confirmed against a current source, with a date?
- Are recommendations feasible for the site's team and platform, and tied to business outcomes?
- Can a human reproduce the research and the checks from the recorded sources, commands and steps?

## Reference material

- `scripts/live_check.py`: outside-in checks of a live site. Run it; no need to read it.
- `references/research-methodology.md`: contextual keyword research and evidence method.
- `references/technical-seo-playbook.md`: the technical audit checklist and severity model.
- `references/launch-and-submissions.md`: the readiness gate, Search Console, Bing, IndexNow, other engines,
  business profiles, and reading index statuses.
- `references/ai-search-visibility.md`: AI crawlers, quotable pages, `llms.txt`, agent endpoints, measuring.
- `references/offsite-authority.md`: fact sheet, profiles, listings, reviews, links, coverage.
- `references/monitoring-and-maintenance.md`: post-deploy, monthly, quarterly and yearly routines; traffic drops;
  migrations.
- `references/software-and-services.md`: what differs for software and service businesses, regulated services and
  specialist tools with small audiences.
- `templates/site-intake.md`: discovery questions and reconnaissance worksheet.
- `templates/keyword-research.csv`: keyword research columns.
- `templates/page-mapping.csv`: keyword-to-page architecture columns.
- `templates/submission-tracker.csv`: submissions, listings and outreach, one row each.
- `templates/manual-implementation-checklist.md`: the owner's checklist.
- `templates/seo-report-outline.md`: report structure, by job.

## Important cautions

- SEO cannot guarantee first-page rankings, a fixed number of visits, or a citation in an AI answer.
- Search volume is not clicks; results-page features, AI answers, ads, competition and brand strength all affect
  click-through.
- Third-party SEO metrics are estimates.
- Results layouts and features vary by country, language, device and query, and AI answers vary between runs.
- Search engines may choose different titles and snippets from those supplied.
- Submitting a site does not make it rank, and indexing is never instant or complete.
- Do not create fake reviews, fake locations, fake authors, fabricated expertise or misleading structured data.
- Do not recommend link schemes, keyword stuffing, cloaking, doorway pages, hidden text for AI systems, or
  mass-produced low-value content.
