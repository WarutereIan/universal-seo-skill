# Off-site Authority

Search engines and AI assistants do not only read a site. They weigh what the rest of the web says about it. None
of this lives in the codebase: it is work for the owner and their team, which the agent plans, drafts and tracks.
Read this when the request is about listings, directories, profiles, reviews, backlinks, press, or "why does nobody
recommend us".

## 1. Start with one set of facts

Before any listing is created, fix the canonical version of:

- Name (exact spelling and capitalisation) and a one-line description
- A 50-word and a 150-word description
- Category, as the market would name it
- Preferred URL (the origin the readiness gate settled on)
- Logo and a square icon
- Contact email, phone, and address if there is a real one
- Founding year, founders, country, and any registration number that is public

Save it as a short fact sheet and reuse it word for word. Every listing that differs is a small contradiction that
engines and assistants have to resolve.

## 2. Work through the layers in order

Earlier layers are cheaper and make the later ones more believable.

**Layer 1: profiles the brand owns**
- Social profiles on the networks the audience uses, each complete and linking to the site.
- Business profiles where eligible (see `launch-and-submissions.md`, section 7).
- Link them from the site (footer, About, `sameAs` in Organization markup) so the connection is two-way.

**Layer 2: listings that already exist for the category**
- Directories and marketplaces buyers in this market actually consult. Find them by searching the category and
  noting which listing sites rank and which ones assistants cite (the source map in `ai-search-visibility.md`,
  section 8, is the method).
- Industry, trade and professional bodies; local chambers and startup ecosystems; app and plugin marketplaces.
- Review platforms that fit the model: software review sites for software, travel and hospitality platforms for
  venues, general review platforms for consumer services, map reviews for local businesses.
- Choose few and relevant over many and generic. A listing nobody visits passes nothing on.

**Layer 3: people who already have a reason to link**
- Customers, partners, suppliers, venues, integrations, investors, alumni and event organisers.
- Anything embeddable the product offers (a booking button, a badge, a widget) is a link each time it is used. Keep
  such links plainly labelled, and use `rel="nofollow"` on widget links that are placed at scale.
- Unlinked mentions: find pages that name the brand without linking, and ask.

**Layer 4: earned coverage**
- A launch or milestone story for the trade and local press of the market.
- Case studies with real numbers and permission, published on the site and offered to the customer to share.
- Original data or research others will cite. This is the most reliable source of links there is.
- Expert comment for journalists and newsletters in the field.
- Talks, podcasts and guest articles where the audience already is.

**Layer 5: reference sources**
- Wikidata and Wikipedia have notability rules. Create nothing there until independent, published sources exist to
  cite, and never write a promotional entry. An item created too early is deleted and makes the next attempt harder.

## 3. Reviews

- Ask real customers, at the moment the product has just worked for them, on the platform that matters in the
  market. Make it one click.
- Reply to reviews, including the bad ones, plainly and without template language.
- Never buy, write, gate or incentivise reviews in ways the platform forbids. Do not add review or rating markup
  for reviews the site wrote about itself.

## 4. Comparison and alternative pages

Useful and often cited, and easy to get wrong.

- Every statement about a competitor is checked against that competitor's own public page, with the date recorded.
- Be fair. Say where the other option is the better choice.
- Recheck on a schedule (quarterly is reasonable) and show the date. Keep unverified drafts unpublished and out of
  the sitemap.

## 5. Links: the line not to cross

- No buying or swapping links that pass ranking credit, no private blog networks, no bulk directory blasts, no
  comment or forum spam. Paid placements and sponsorships carry `rel="sponsored"` (or `nofollow`).
- Judge a link by whether a real person in the audience might follow it. That test also predicts whether engines
  value it.
- Be sceptical of third-party authority scores. They are one vendor's estimate, not something a search engine uses.

## 6. Track it

Use `templates/submission-tracker.csv`. One row per listing, profile or outreach target: what it is, why it matters
to this site, who owns the action, the status, the date, the live URL, and when to recheck. A listing is done when
its live URL is recorded and the facts on it match the fact sheet.

## 7. What the agent does and does not do

The agent finds and ranks the opportunities, drafts every description and pitch from the fact sheet, and keeps the
tracker. The owner creates the accounts, submits, pays where something is paid, and speaks to people. Do not
create profiles, post in communities or contact third parties in the owner's name unless asked to do that
specific thing.
