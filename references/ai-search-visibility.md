# AI Search Visibility

How to make a site findable, readable and quotable by AI assistants and answer engines (ChatGPT, Claude,
Perplexity, Gemini, Copilot, Google's AI Overviews and AI Mode). Read this when the request mentions AI search,
"AEO", "GEO", `llms.txt`, AI crawlers, being cited or recommended by an assistant, or an API or MCP server for agents.

This area moves faster than any other part of SEO. Crawler names, what each product reads and which reports exist
change within months. Treat the specifics here as a starting point and confirm them against the vendor's own page
before stating them in a report. Record the date you checked.

Contents:
1. How assistants find a site
2. Crawler access: decide on purpose
3. Make pages readable without JavaScript
4. Write pages an assistant can quote
5. Consistent facts about the organisation
6. `llms.txt`
7. Sites with an API or MCP server for agents
8. What others say about the site
9. Measuring
10. What not to do

## 1. How assistants find a site

Three routes, and a site usually needs all three:

1. **Search indexes.** Most assistants answer live questions by searching, then reading the top results. Google's AI
   features draw on Google's index; Microsoft's and several others draw on Bing's. So being properly indexed in
   Google and Bing (see `launch-and-submissions.md`) is the foundation of AI visibility, not a separate project.
2. **Their own crawlers.** Each vendor runs crawlers for training, for its search index, and for fetching a page
   when a user asks about it. These obey robots.txt.
3. **What they already "know".** Training data and third-party sources: reviews, directories, forums, news,
   Wikipedia and Wikidata, comparison articles. A brand that is described the same way in many independent places
   is the one that gets recommended.

There is no submission form for any of this. Access, readable pages, clear facts and outside mentions are the work.

## 2. Crawler access: decide on purpose

Vendors use separate robots.txt tokens for separate purposes. The split matters because blocking the wrong one
removes the site from answers while doing nothing about training.

| Purpose | Examples (confirm current names) | If blocked |
|---|---|---|
| Training | `GPTBot`, `ClaudeBot`, `CCBot`, `MistralAI-Training`, and the control tokens `Google-Extended` and `Applebot-Extended` | Content is not used to train future models. No effect on search listings. |
| The assistant's search index | `OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`, `MistralAI-Index`, `Meta-WebIndexer`, `Amzn-SearchBot` | The site stops appearing in that assistant's search answers. |
| Fetching for a user | `ChatGPT-User`, `Claude-User`, `Perplexity-User`, `MistralAI-User`, `DuckAssistBot` | The assistant may be unable to open the page when a person asks about it. |
| Classic search, also feeding AI answers | `Googlebot`, `Bingbot`, `Applebot` | The site leaves that search engine entirely. |

Each vendor publishes its list (OpenAI, Anthropic, Perplexity, Apple, Meta, Amazon, Mistral, DuckDuckGo, Common
Crawl). New tokens appear every few months, so read the vendor's page instead of trusting this table.

Notes:
- `Google-Extended` and `Applebot-Extended` are robots.txt controls, not separate crawlers. `Google-Extended`
  covers Gemini training and grounding and does not affect Google Search.
- Google's AI Overviews and AI Mode use the normal Search index and Googlebot. They are controlled by the Search
  rules (`nosnippet`, `max-snippet`, `data-nosnippet`, `noindex`) and by a site-level setting in Search Console that
  opts a site out of them. Check that setting is how the owner wants it.
- Several vendors say their user-fetch agents may not follow robots.txt, because a person asked for the page. Do
  not rely on robots.txt to keep a public page away from them; use a login for anything private.
- A site that wants to be cited should allow the search and user-fetch crawlers. Whether to allow training crawlers
  is a business decision for the owner; lay out the trade-off and let them choose.
- Check for accidental blocks beyond robots.txt: a firewall, CDN bot protection or rate limiter can refuse these
  crawlers while robots.txt welcomes them. Server logs or the CDN's bot report show the truth.

`scripts/live_check.py` lists which of these tokens robots.txt blocks or names.

## 3. Make pages readable without JavaScript

Googlebot renders JavaScript. The AI vendors do not promise that their crawlers do, and in practice most read the
HTML the server returns and little else. So treat server HTML as the requirement: a client-rendered app can be
indexed by Google and still be blank to an assistant.

- Fetch key pages without JavaScript (`curl`, or the script's word counts) and read what comes back.
- Check the home page on its own. It is often routed differently from the rest of the site.
- Fix with server rendering, static generation, or prerendered HTML for crawlers that says the same thing visitors
  see. Whichever it is, keep it generated from the same source as the visible page so the two cannot drift.

## 4. Write pages an assistant can quote

Assistants lift short, self-contained passages. Pages that get cited tend to:

- **Answer first.** The opening sentence under a heading states the answer; detail follows.
- **Use the question as the heading** where people really ask it that way.
- **State concrete facts**: prices with currency, dates, numbers, limits, locations, names. Vague copy cannot be quoted.
- **Stand alone.** A paragraph makes sense when read without the rest of the page (name the product instead of "it").
- **Show their date** and are actually updated. Stale facts get quoted too, and that costs trust.
- **Show who is behind them**: an author, a company, credentials, contact details.
- **Offer something original**: first-hand data, real examples, a worked calculation, a comparison table with sources.
- **Use tables and lists** for comparisons, steps and specifications.
- **Carry structured data** that matches the visible content (Organization, Product, Event, Article and so on). It
  helps machines read facts; it does not earn a citation on its own. Google has retired many rich result types,
  FAQ and HowTo among them, so do not promise a visual result from markup without checking its current gallery.

The same qualities help in classic search. There is no separate "AI copy": a page written for a person in a hurry
is the page an assistant can use.

## 5. Consistent facts about the organisation

Decide one version of these and use it everywhere, on the site and off it: name and spelling, one-sentence
description, category, founding facts, location, contact details, logo, pricing model, and the URL. Put them on the
site in one obvious place (About, footer, Organization markup with `sameAs` links to the real profiles).
Contradictions between sources are what make an assistant hedge or get the brand wrong.

## 6. `llms.txt`

A proposed convention: a Markdown file at `/llms.txt` that introduces the site and links its most useful pages,
sometimes with a longer `/llms-full.txt` holding the text itself.

Be honest about its status: it is a proposal (llmstxt.org). No AI provider has confirmed reading it when
answering, and Google has said plainly that Search ignores such files. It is cheap, harmless and used by some
developer tools and agents, so it is reasonable to add, but it is not a ranking or citation lever and should not
be sold as one. `llms-full.txt` is a convention on top of the proposal, not part of it. If the site has one:

- Follow the current version of the proposal: Markdown, with a single `#` title as the only required part.
- Generate it from the same source as the pages, so it cannot go stale.
- Say only what the site says. Nothing written "for the machines" that visitors would not also see.
- Serve it as text, at the root of the preferred origin, and keep private or draft pages out of it.

## 7. Sites with an API or MCP server for agents

Some sites let an assistant do more than read: search a catalogue, check a price or availability, look up an order.
Where the site has, or should have, such an endpoint:

- Start with read-only tools that return public facts. Buying, paying and anything personal stays with the person.
- Describe each tool in plain language; agents choose tools by their descriptions.
- Make it discoverable: link it from the site, document it on a normal page, and list it where agents look.
- **Registries and directories.** Three kinds, each with its own process:
  - The official MCP Registry (modelcontextprotocol.io/registry). A remote server is described in a `server.json`
    and published with the registry's command-line tool. A name based on the site's domain is proved with a DNS TXT
    record on the domain or a file under `/.well-known/` on it. Community directories copy from this registry, so it
    is the one to do first. It is still in preview and its format has changed, so read the current instructions.
  - Assistant directories, such as the connector directory for Claude and the apps directory for ChatGPT. Each has
    its own review and submission form and its own requirements.
  - Community directories with a form or a claim step.
  The agent prepares the entry and the exact DNS record or file; the owner creates the keys, adds the record and
  publishes from their own account. Never ask for the private key.
- Treat it as part of the site: the same facts, the same canonical URLs, covered by the same monitoring.

Do not recommend building one where a well-structured site and a sitemap already answer the questions people ask.

## 8. What others say about the site

For AI answers this often matters more than anything on the site itself, because assistants lean on independent
sources when asked "what is the best ..." or "is X any good". When a brand is missing from answers, the cause is
more often here than in a technical block.

**Map the sources before recommending anything.** For each question the owner cares about:

1. Search it in the target market (Bing as well as Google, since several assistants draw on Bing) and list the top
   results. Where an assistant can be queried, note the sources it cites.
2. For each result record: who publishes it, whether they sell a competing product, its date, whether the brand
   appears and in what position, and what facts it states about the brand (price, features, limits).
3. Check the site's own page for that exact question: does one exist, how old is it, are its facts and outbound
   links still good, and do other pages link to it? A stale page on the right topic is a common and fixable finding.
4. Sort the results into: independent and worth an accurate correction or a pitch; competitor-owned (they will rank
   themselves first, so move on); and missing (no page covers the question well, which is an opening).
5. Note every outdated fact about the brand. Each one is a task: fix it at the source, and publish one citable page
   of current facts (pricing, key numbers, dates) for writers and assistants to copy from.

Save the table with the date and market. It is the evidence behind the off-site plan and the baseline to compare
against later. Then see `offsite-authority.md` for the work itself: real reviews on the platforms the market uses,
accurate directory and profile entries, mentions in independent articles and comparisons, and answers in the
communities where the audience asks questions.

## 9. Measuring

Rankings do not exist here and answers vary between runs, so measure with care and say so.

- **Referral traffic** from assistant domains in analytics (the ChatGPT, Perplexity, Copilot, Gemini and Claude
  sites). Small numbers, but real visits.
- **Crawler activity** in server or CDN logs, by user agent: are the search and user-fetch crawlers reaching the
  pages, and getting 200s?
- **A fixed prompt set.** Write 10 to 20 questions real customers would ask (category questions, comparisons,
  "how do I ..." in the site's market, and direct questions about the brand). Each month, ask each assistant and
  record: date, assistant and model, whether the brand was mentioned, whether it was linked, what was said, and
  what was wrong. Run each prompt more than once. Report trends, not single answers.
- **Engine reports.** Search Console has a generative AI performance report (clicks, impressions and CTR from AI
  Overviews and AI Mode, by page, country, date and device) and, for sites with enough data, grouped AI queries with
  the share of answers that linked the site. Bing Webmaster Tools has an AI Performance report: citations, cited
  pages, the underlying queries and the site's share of citations, but no clicks. Both are new and changing, so
  describe what the report showed on the day and note its limits.
- **Accuracy.** Wrong answers about the brand are a finding in their own right: trace them to the source page or
  the outside listing that says it, and fix that.

## 10. What not to do

- No text hidden from visitors but written for models, and no instructions to AI systems embedded in pages. It is
  cloaking at best and prompt injection at worst, and vendors filter for it.
- No mass-produced pages aimed at every conceivable question.
- No fake reviews, invented statistics, or self-written "independent" comparisons.
- Do not promise citations, or claim a file or tag guarantees them.
- Do not block AI crawlers by accident and then wonder why the brand is missing from answers.
