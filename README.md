# Universal SEO Strategy Skill

A skill for Claude that plans, audits, launches and maintains search visibility for any website: classic search
engines and the AI assistants that answer on top of them.

## What it covers

| Area | Where |
|---|---|
| Strategy: site understanding, audiences, keywords, page architecture, roadmap | `SKILL.md`, `references/research-methodology.md` |
| Technical audit | `references/technical-seo-playbook.md` |
| Launch readiness and submissions (Search Console, Bing, IndexNow, business profiles) | `references/launch-and-submissions.md` |
| AI search visibility (AI crawlers, quotable pages, `llms.txt`, agent listings) | `references/ai-search-visibility.md` |
| Off-site authority (profiles, listings, reviews, links, coverage) | `references/offsite-authority.md` |
| Monitoring, traffic drops, migrations | `references/monitoring-and-maintenance.md` |
| Software and service businesses, regulated services, specialist tools | `references/software-and-services.md` |
| Worksheets, trackers and report outline | `templates/` |
| Outside-in checks of a live site | `scripts/live_check.py` |

## Install

Copy this folder into a skills directory Claude reads, keeping the folder name:

```
~/.claude/skills/universal-seo-strategy/        # for you, in every project
<project>/.claude/skills/universal-seo-strategy/  # for one project, shared with the team
```

## The live check on its own

The script is useful without the skill. It needs `python3` and `curl`, reads public URLs only, and changes nothing.
Run it on a site you own or have been asked to check. If a site refuses it, it stops and says so.

```
python3 scripts/live_check.py example.com
python3 scripts/live_check.py example.com /pricing /blog/some-post --json run.json
```

It reports whether the site answers on one address, whether canonicals and sitemaps agree with it, what crawlers
receive without JavaScript, what robots.txt says to search and AI crawlers, whether sitemap URLs are live and
canonical, whether unknown URLs return 404, and any visible sign of search engine verification. Exit code 1 means
at least one failure.

## Keeping it current

Search engines and AI vendors rename products, retire features and add crawlers every few months. The skill tells
Claude to confirm such facts against the vendor's own page before relying on them. When you notice something out
of date in a reference file, correct it there; `SKILL.md` deliberately holds the method and leaves the perishable
detail to the references.
