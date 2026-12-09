#!/usr/bin/env python3
"""live_check.py: outside-in SEO checks on a live site.

Reads public URLs only and changes nothing. It answers the questions that must be settled before a site is
submitted to search engines, and that are worth re-asking after every deploy that touches SEO:

  1. Does the site answer on one host, and do the other host variants redirect to it?
  2. Do the home page's canonical, og:url and robots rules agree with that host?
  3. Do crawlers get real HTML, or an empty JavaScript shell?
  4. Is robots.txt sane, which AI crawlers does it name, and does the server turn any crawler away?
  5. Do the sitemaps load, use the same host, and list live, indexable, canonical URLs?
  6. Does an unknown URL return 404, or a "soft 404" page with status 200?
  7. Is there any visible sign the site is verified with Google, Bing or Yandex?
  8. Are llms.txt and the IndexNow key file served properly (when they exist)?

Usage:
  python3 live_check.py example.com
  python3 live_check.py example.com /pricing /blog/some-post     # also inspect these pages
  python3 live_check.py example.com --indexnow-key 0123abcd...   # check the IndexNow key file
  python3 live_check.py example.com --sample all --json out.json # open every sitemap URL, save the evidence

Run it on a site you own or have been asked to check. To see what crawlers are served, it asks for pages under
crawler names, which is right with the owner's authority and wrong as a way of probing someone else's site. If the
site refuses the check, it stops and says so; it does not try another identity.

Needs python3 and curl (curl does the fetching, so system proxies and certificates just work).
Exit code: 0 no failures, 1 at least one FAIL, 2 the site could not be reached.

What it cannot see: anything inside Search Console or Bing Webmaster Tools (verification by file, Analytics or
Tag Manager, index coverage, manual actions), field performance data, and pages behind a login. A clean run means
"nothing visibly wrong from outside", not "the site is indexed".
"""
from __future__ import annotations

import argparse
import datetime
import gzip
import json
import os
import random
import re
import shutil
import string
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urlsplit

UA_BOT = "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"
UA_BROWSER = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
              "Chrome/126.0 Safari/537.36")

# robots.txt tokens worth reporting. Purpose matters: blocking a training crawler is a policy choice, blocking a
# search or user-fetch crawler removes the site from that assistant's answers. See references/ai-search-visibility.md.
AI_TOKENS = [
    ("GPTBot", "OpenAI, training"), ("OAI-SearchBot", "OpenAI, search"), ("ChatGPT-User", "OpenAI, user fetch"),
    ("ClaudeBot", "Anthropic, training"), ("Claude-SearchBot", "Anthropic, search"),
    ("Claude-User", "Anthropic, user fetch"), ("PerplexityBot", "Perplexity, search"),
    ("Perplexity-User", "Perplexity, user fetch"), ("Google-Extended", "Google, Gemini training and grounding"),
    ("Applebot-Extended", "Apple, training"), ("CCBot", "Common Crawl"), ("Bytespider", "ByteDance"),
    ("Meta-ExternalAgent", "Meta, training or indexing"), ("Meta-WebIndexer", "Meta, search"),
    ("Amazonbot", "Amazon"), ("Amzn-SearchBot", "Amazon, search"), ("MistralAI-User", "Mistral, user fetch"),
    ("MistralAI-Index", "Mistral, search"), ("DuckAssistBot", "DuckDuckGo, user fetch"),
]
SEARCH_TOKENS = ["Googlebot", "Bingbot"]
VERIFY_META = {
    "google-site-verification": "Google Search Console", "msvalidate.01": "Bing Webmaster Tools",
    "yandex-verification": "Yandex Webmaster", "naver-site-verification": "Naver Search Advisor",
    "baidu-site-verification": "Baidu",
}

# Words in a URL path that usually mean test or placeholder content has reached the sitemap.
# Matched at the start of a path segment only, so /ab-test-calculator and /best-friends-test are left alone.
PLACEHOLDER = re.compile(r"(^|/)(test|testing|sample|dummy|lorem|lorem-ipsum|placeholder|staging|"
                         r"untitled|hello-world|sample-page)([/_.-]|$)", re.I)

# Asking for the home page under these names shows whether a firewall or CDN turns a crawler away regardless of what
# robots.txt says. A refusal here is certain; a 200 is not proof, because real crawlers are also checked by IP address.
PROBE_AGENTS = [
    ("Bingbot", "Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)"),
    ("GPTBot", "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; GPTBot/1.2; +https://openai.com/gptbot)"),
    ("OAI-SearchBot", "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; OAI-SearchBot/1.0; "
                      "+https://openai.com/searchbot)"),
    ("ChatGPT-User", "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; ChatGPT-User/1.0; "
                     "+https://openai.com/bot)"),
    ("ClaudeBot", "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; ClaudeBot/1.0; "
                  "+claudebot@anthropic.com)"),
    ("PerplexityBot", "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; PerplexityBot/1.0; "
                      "+https://perplexity.ai/perplexitybot)"),
]

RESULTS: list[dict] = []
COUNTS = {"PASS": 0, "WARN": 0, "FAIL": 0, "INFO": 0}


def say(level: str, msg: str) -> None:
    COUNTS[level] += 1
    RESULTS.append({"level": level, "message": msg})
    print(f"  {level:<4}  {msg}")


def section(title: str) -> None:
    RESULTS.append({"section": title})
    print(f"\n{title}")


class Resp:
    def __init__(self, status=0, headers=None, body=b"", url="", error=""):
        self.status, self.headers, self.body, self.url, self.error = status, headers or {}, body, url, error

    @property
    def ctype(self) -> str:
        return self.headers.get("content-type", "").split(";")[0].strip().lower()

    @property
    def text(self) -> str:
        return self.body.decode("utf-8", "replace")


def fetch(url: str, ua: str = UA_BOT, timeout: int = 30) -> Resp:
    """One request, no redirect following (hops are followed by hand so each one can be reported)."""
    with tempfile.TemporaryDirectory() as tmp:
        hdr, out = os.path.join(tmp, "h"), os.path.join(tmp, "b")
        cmd = ["curl", "-sS", "-m", str(timeout), "--compressed", "--max-filesize", "62000000",
               "-A", ua, "-D", hdr, "-o", out, "-w", "%{http_code}", url]
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout + 10)
        except (subprocess.TimeoutExpired, OSError) as e:
            return Resp(url=url, error=str(e))
        if p.returncode != 0:
            return Resp(url=url, error=(p.stderr or "").strip().splitlines()[-1:][0] if p.stderr.strip() else "curl failed")
        headers: dict[str, str] = {}
        try:
            raw = open(hdr, "rb").read().decode("latin-1")
            blocks = [b for b in re.split(r"\r?\n\r?\n", raw) if b.strip()]
            for line in (blocks[-1] if blocks else "").splitlines()[1:]:  # last block: skip any proxy CONNECT reply
                if ":" in line:
                    k, v = line.split(":", 1)
                    headers[k.strip().lower()] = v.strip()
            body = open(out, "rb").read() if os.path.exists(out) else b""
        except OSError as e:
            return Resp(url=url, error=str(e))
        status = int(p.stdout.strip() or 0)
        return Resp(status, headers, body, url)


def follow(url: str, ua: str = UA_BOT, limit: int = 8) -> list[Resp]:
    """The chain of responses from url to its final destination."""
    chain: list[Resp] = []
    while len(chain) < limit:
        r = fetch(url, ua)
        chain.append(r)
        loc = r.headers.get("location")
        if r.error or r.status not in (301, 302, 303, 307, 308) or not loc:
            break
        url = loc if re.match(r"https?://", loc) else origin(url) + (loc if loc.startswith("/") else "/" + loc)
    return chain


def origin(url: str) -> str:
    s = urlsplit(url)
    host = s.netloc.lower()
    if (s.scheme, host.rsplit(":", 1)[-1]) in (("https", "443"), ("http", "80")):
        host = host.rsplit(":", 1)[0]  # https://example.com:443 is the same origin as https://example.com
    return f"{s.scheme}://{host}"


class Page(HTMLParser):
    """The handful of things an SEO check needs from a page's HTML."""
    SKIP = {"script", "style", "noscript", "template", "svg"}

    def __init__(self, html: str):
        super().__init__(convert_charrefs=True)
        self.title, self.meta, self.canonical, self.h1 = "", {}, [], 0
        self.hreflang, self.jsonld, self.words, self.links = 0, [], 0, 0
        self._in, self._skip, self._buf = "", 0, []
        try:
            self.feed(html)
        except Exception:  # broken markup: keep what was parsed
            pass

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag in self.SKIP:
            self._skip += 1
            if tag == "script" and "ld+json" in a.get("type", "").lower():
                self._in, self._buf = "jsonld", []
        elif tag == "title" and not self.title:
            self._in, self._buf = "title", []
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            if key:
                self.meta.setdefault(key, a.get("content", ""))
        elif tag == "link":
            rel = a.get("rel", "").lower().split()
            if "canonical" in rel:
                self.canonical.append(a.get("href", ""))
            if "alternate" in rel and a.get("hreflang"):
                self.hreflang += 1
        elif tag == "h1":
            self.h1 += 1
        elif tag == "a" and a.get("href"):
            self.links += 1

    def handle_endtag(self, tag):
        if tag in self.SKIP and self._skip:
            self._skip -= 1
            if tag == "script" and self._in == "jsonld":
                self.jsonld.append("".join(self._buf))
                self._in = ""
        elif tag == "title" and self._in == "title":
            self.title, self._in = " ".join("".join(self._buf).split()), ""

    def handle_data(self, data):
        if self._in in ("title", "jsonld"):
            self._buf.append(data)
        if not self._skip and self._in != "title":
            self.words += len(data.split())

    def types(self) -> tuple[list[str], int]:
        """schema.org types found in JSON-LD, and how many blocks failed to parse."""
        found: list[str] = []
        bad = 0

        def walk(node):
            if isinstance(node, dict):
                t = node.get("@type")
                for x in (t if isinstance(t, list) else [t]):
                    if isinstance(x, str) and x not in found:
                        found.append(x)
                for v in node.values():
                    walk(v)
            elif isinstance(node, list):
                for v in node:
                    walk(v)

        for block in self.jsonld:
            try:
                walk(json.loads(block))
            except ValueError:
                bad += 1
        return found, bad

    def expired(self) -> str:
        """What the page's own structured data says has run out, as 'kind date', else ''.

        Covers the dated types sites of any kind publish: an Event that has ended, a JobPosting past its
        validThrough, an Offer past its priceValidUntil. Only top-level items count, so a listing page that
        mentions old entries is not mistaken for one.
        """
        today = datetime.date.today().isoformat()

        def past(value) -> str:
            when = str(value or "")[:10]
            return when if re.match(r"\d{4}-\d{2}-\d{2}$", when) and when < today else ""

        for block in self.jsonld:
            try:
                data = json.loads(block)
            except ValueError:
                continue
            items = data if isinstance(data, list) else [data]
            items += [g for d in items if isinstance(d, dict) for g in (d.get("@graph") or []) if isinstance(g, dict)]
            for node in items:
                if not isinstance(node, dict):
                    continue
                t = node.get("@type")
                kinds = [x for x in (t if isinstance(t, list) else [t]) if isinstance(x, str)]
                if any(k.endswith("Event") for k in kinds):
                    when = past(node.get("endDate") or node.get("startDate"))
                    if when:
                        return f"event ended {when}"
                if "JobPosting" in kinds and past(node.get("validThrough")):
                    return f"job posting closed {past(node.get('validThrough'))}"
                offers = node.get("offers")
                for offer in (offers if isinstance(offers, list) else [offers]):
                    if isinstance(offer, dict) and past(offer.get("priceValidUntil")):
                        return f"offer valid until {past(offer.get('priceValidUntil'))}"
        return ""

    def noindex(self, headers: dict[str, str]) -> bool:
        rules = ",".join([self.meta.get("robots", ""), self.meta.get("googlebot", ""), headers.get("x-robots-tag", "")])
        return "noindex" in rules.lower() or re.search(r"\bnone\b", rules.lower()) is not None


def same_url(a: str, b: str) -> bool:
    norm = lambda u: re.sub(r"/$", "", u.split("#")[0].strip())
    return norm(a) == norm(b)


# ---------------------------------------------------------------------------------------------------------------------

def check_hosts(host: str) -> str:
    """Every scheme and host variant should end on one origin, in one permanent hop."""
    section("1. Hosts and redirects")
    bare = re.sub(r"^www\.", "", host)
    variants = [f"https://{bare}/", f"https://www.{bare}/", f"http://{bare}/", f"http://www.{bare}/"]
    chains = {v: follow(v) for v in variants}
    ends = {v: c[-1] for v, c in chains.items()}
    live = {v: e for v, e in ends.items() if not e.error and e.status == 200}
    start = f"https://{host}/"
    main = ends.get(start) or ends[variants[0]]
    if main.error or main.status != 200:
        other = next(iter(live.values()), None)
        if not other:
            say("FAIL", f"{start} did not load ({main.error or main.status}). Nothing else can be checked.")
            if not main.error and main.status in (401, 403, 404, 406, 429, 503):
                print("        A site with bot protection often refuses a request that only claims to be a search\n"
                      "        crawler, which is the protection working as intended. This check does not try another\n"
                      "        way in. If the site is yours, allow the machine running the check in the firewall or\n"
                      "        CDN, or use URL Inspection in Search Console and Bing Webmaster Tools, which fetch as\n"
                      "        the real crawlers.")
            return ""
        main = other
    preferred = origin(main.url)
    say("INFO", f"The site lives at {preferred}")
    for v, chain in chains.items():
        end = chain[-1]
        if end.error:
            # A www name that does not exist is normal for a subdomain; a bare name that fails is worth a look.
            say("INFO" if "//www." in v and f"//www.{bare}" != f"//{host}" else "WARN", f"{v} did not answer: {end.error}")
            continue
        hops = len(chain) - 1
        if origin(end.url) != preferred:
            say("FAIL", f"{v} ends on {origin(end.url)} (status {end.status}), a second copy of the site. "
                        f"Redirect it to {preferred}.")
        elif hops == 0:
            say("PASS", f"{v} is the preferred address")
        else:
            temp = [str(r.status) for r in chain[:-1] if r.status in (302, 303, 307)]
            if temp:
                say("WARN", f"{v} redirects with a temporary status ({', '.join(temp)}). Use 301 or 308.")
            elif hops > 1:
                say("WARN", f"{v} takes {hops} hops to reach {preferred}. One hop is better.")
            else:
                say("PASS", f"{v} redirects to {preferred} ({chain[0].status})")
    return preferred


def describe(url: str, r: Resp, p: Page, preferred: str, expect_self_canonical: bool = True) -> None:
    say("INFO", f"Title: {p.title[:90] or '(none)'}")
    if not p.title:
        say("FAIL", "No <title>.")
    desc = p.meta.get("description", "")
    say("PASS" if desc else "WARN", f"Meta description: {desc[:90] if desc else 'missing'}")
    if p.noindex(r.headers):
        say("FAIL", f"noindex is set on {url} (meta robots or X-Robots-Tag). It will not be indexed.")
    if not p.canonical:
        say("WARN", "No canonical link.")
    elif len(set(p.canonical)) > 1:
        say("FAIL", f"More than one canonical link: {', '.join(sorted(set(p.canonical)))}")
    else:
        c = p.canonical[0]
        if not re.match(r"https?://", c):
            say("WARN", f"Canonical is not an absolute URL: {c}")
        elif origin(c) != preferred:
            say("FAIL", f"Canonical points at another host: {c} (the site lives at {preferred})")
        elif expect_self_canonical and not same_url(c, url):
            say("WARN", f"Canonical is a different URL: {c}")
        else:
            say("PASS", f"Canonical: {c}")
    og = p.meta.get("og:url", "")
    if og and re.match(r"https?://", og) and origin(og) != preferred:
        say("WARN", f"og:url points at another host: {og}")
    say("PASS" if p.h1 == 1 else "WARN", f"{p.h1} h1 heading(s), about {p.words} words and {p.links} links in the HTML")
    types, bad = p.types()
    say("INFO", f"Structured data types: {', '.join(types) if types else 'none'}")
    if bad:
        say("FAIL", f"{bad} JSON-LD block(s) do not parse as JSON.")
    if p.hreflang:
        say("INFO", f"{p.hreflang} hreflang alternate link(s)")


def check_home(preferred: str) -> Page | None:
    section("2. Home page")
    url = preferred + "/"
    bot, human = fetch(url, UA_BOT), fetch(url, UA_BROWSER)
    if bot.error or bot.status != 200:
        say("FAIL", f"{url} returned {bot.error or bot.status} to a search crawler.")
        return None
    p = Page(bot.text)
    describe(url, bot, p, preferred)
    if p.words < 60:
        say("WARN", "Very little text in the HTML a crawler gets. If the page is built by JavaScript, most AI "
                    "crawlers will see nothing and Google will index it late. Check the rendered page.")
    if not human.error and human.status == 200:
        h = Page(human.text)
        if abs(h.words - p.words) > max(80, 0.5 * max(h.words, p.words)):
            say("INFO", f"Crawlers get different HTML from browsers ({p.words} words against {h.words}). "
                        "That is fine when the content is the same after rendering; compare the two by eye.")
    return p


def robots_groups(text: str) -> list[tuple[list[str], list[tuple[str, str]]]]:
    groups, agents, rules, in_rules = [], [], [], False
    for raw in text.splitlines():
        line = raw.split("#")[0].strip()
        if ":" not in line:
            continue
        k, v = [x.strip() for x in line.split(":", 1)]
        k = k.lower()
        if k == "user-agent":
            if in_rules:
                groups.append((agents, rules))
                agents, rules, in_rules = [], [], False
            agents.append(v.lower())
        elif k in ("allow", "disallow"):
            in_rules = True
            rules.append((k, v))
    if agents:
        groups.append((agents, rules))
    return groups


def robots_state(groups, token: str) -> str:
    """named-blocked, named-open, or default (falls under *)."""
    for agents, rules in groups:
        if token.lower() in agents:
            shut = ("disallow", "/") in rules and not any(k == "allow" and v == "/" for k, v in rules)
            return "blocked" if shut else "named"
    return "default"


def check_robots(preferred: str) -> list[str]:
    section("3. robots.txt")
    r = fetch(preferred + "/robots.txt")
    if r.error or r.status >= 500:
        say("FAIL", f"robots.txt returned {r.error or r.status}. Search engines may stop crawling until it loads.")
        return []
    if r.status == 404:
        say("WARN", "No robots.txt (404). Everything may be crawled, and no sitemap is announced.")
        return []
    if r.status != 200 or "<html" in r.text[:2000].lower():
        say("FAIL", f"robots.txt is not a plain text file (status {r.status}, {r.ctype or 'no content type'}).")
        return []
    say("PASS", f"robots.txt loads ({len(r.body)} bytes)")
    if len(r.body) > 500 * 1024:
        say("WARN", "robots.txt is over 500 KiB. Google ignores the part after that.")
    groups = robots_groups(r.text)
    star = robots_state(groups, "*")
    if star == "blocked":
        say("FAIL", "robots.txt blocks the whole site for every crawler (User-agent: * with Disallow: /).")
    for t in SEARCH_TOKENS:
        if robots_state(groups, t) == "blocked":
            say("FAIL", f"robots.txt blocks {t} from the whole site.")
    blocked = [f"{t} ({why})" for t, why in AI_TOKENS if robots_state(groups, t) == "blocked"
               or (robots_state(groups, t) == "default" and star == "blocked")]
    named = [t for t, _ in AI_TOKENS if robots_state(groups, t) == "named"]
    say("INFO", f"AI crawlers blocked: {', '.join(blocked) if blocked else 'none'}")
    say("INFO", f"AI crawlers given their own rules: {', '.join(named) if named else 'none'}; "
                "the rest follow the rules for *")
    maps = [v.strip() for line in r.text.splitlines() if line.lower().startswith("sitemap:")
            for v in [line.split(":", 1)[1]]]
    if not maps:
        say("WARN", "robots.txt names no sitemap. Add a Sitemap: line with the full URL.")
    for m in maps:
        if origin(m) != preferred:
            say("FAIL", f"Sitemap line points at another host: {m}")
        else:
            say("PASS", f"Sitemap: {m}")
    return maps


def check_crawler_access(preferred: str, home: Page | None) -> None:
    """Does the server answer named crawlers the way it answers Googlebot?"""
    base = home.words if home else 0
    refused, thin, fine = [], [], []
    for name, ua in PROBE_AGENTS:
        r = fetch(preferred + "/", ua)
        if r.error or r.status != 200:
            refused.append(f"{name} ({r.error or r.status})")
        elif base >= 60 and Page(r.text).words < 0.5 * base:
            thin.append(name)
        else:
            fine.append(name)
    if refused:
        say("WARN", f"The server turned away requests named as: {', '.join(refused)}. Check the firewall, CDN or bot "
                    "protection: it may be blocking crawlers that robots.txt allows.")
    if thin:
        say("WARN", f"These crawlers get much less text than Googlebot on the home page: {', '.join(thin)}. "
                    "If crawlers are served prerendered HTML, the list of crawlers may be out of date.")
    if fine:
        say("PASS" if not refused and not thin else "INFO",
            f"Home page answers 200, with as much text as Googlebot gets, for: {', '.join(fine)}")


def parse_sitemap(r: Resp):
    body = r.body
    if body[:2] == b"\x1f\x8b":
        try:
            body = gzip.decompress(body)
        except OSError:
            return None
    try:
        root = ET.fromstring(body)
    except ET.ParseError:
        # A sitemap may also be a plain text file with one URL per line.
        lines = [ln.strip() for ln in body.decode("utf-8", "replace").splitlines() if ln.strip()]
        if lines and all(re.match(r"https?://\S+$", ln) for ln in lines):
            return "urlset", [(ln, "") for ln in lines]
        return None
    tag = lambda e: e.tag.rsplit("}", 1)[-1]
    kind = tag(root)
    if kind not in ("urlset", "sitemapindex"):
        return None  # well-formed XML or HTML that is not a sitemap
    entries = []
    for node in root:
        loc = lastmod = ""
        for child in node:
            if tag(child) == "loc":
                loc = (child.text or "").strip()
            elif tag(child) == "lastmod":
                lastmod = (child.text or "").strip()
        if loc:
            entries.append((loc, lastmod))
    return kind, entries


def check_sitemaps(preferred: str, maps: list[str], sample: int, limit: int) -> list[str]:
    section("4. Sitemaps")
    if not maps:
        for guess in ("/sitemap.xml", "/sitemap_index.xml"):
            if fetch(preferred + guess).status == 200:
                maps = [preferred + guess]
                say("INFO", f"Found {maps[0]} (not announced in robots.txt)")
                break
    if not maps:
        say("WARN", "No sitemap found at /sitemap.xml or /sitemap_index.xml, so there is nothing to submit. "
                    "A small, well-linked site can do without one; anything larger should have one.")
        return []
    files: list[tuple[str, list[tuple[str, str]]]] = []
    queue, seen = list(maps), set()
    while queue and len(seen) < limit:
        url = queue.pop(0)
        if url in seen:
            continue
        seen.add(url)
        r = fetch(url)
        parsed = None if r.error or r.status != 200 else parse_sitemap(r)
        if not parsed:
            say("FAIL", f"{url} did not load as XML (status {r.error or r.status}, {r.ctype or 'no content type'}).")
            continue
        kind, entries = parsed
        if kind == "sitemapindex":
            say("PASS", f"{url} is an index of {len(entries)} sitemap(s)")
            queue.extend(loc for loc, _ in entries)
        else:
            files.append((url, entries))
            if len(entries) > 50000:
                say("FAIL", f"{url} lists {len(entries)} URLs. The limit is 50,000 per file.")
            else:
                say("PASS" if entries else "WARN", f"{url}: {len(entries)} URL(s)")
    if queue:
        say("INFO", f"Stopped after {limit} sitemap files; {len(queue)} more were not read (raise --max-sitemaps).")
    urls = [(loc, lm) for _, entries in files for loc, lm in entries]
    if not urls:
        return []
    say("INFO", f"{len(urls)} URL(s) in {len(files)} sitemap file(s)")
    wrong = [loc for loc, _ in urls if origin(loc) != preferred]
    if wrong:
        say("FAIL", f"{len(wrong)} sitemap URL(s) use another host, e.g. {wrong[0]}. Every URL must use {preferred}.")
    else:
        say("PASS", f"Every sitemap URL uses {preferred}")
    odd = [loc for loc, _ in urls if PLACEHOLDER.search(urlsplit(loc).path)]
    if odd:
        say("WARN", f"{len(odd)} sitemap URL(s) look like test or placeholder content, e.g. {odd[0]}. "
                    "Check that no sample data is being offered to search engines.")
    dated = [lm for _, lm in urls if lm]
    if not dated:
        say("INFO", "No lastmod dates. Fine, but a truthful lastmod helps engines find changed pages.")
    elif len(urls) >= 10 and len(set(d[:10] for d in dated)) == 1:
        say("WARN", f"Every lastmod is the same day ({dated[0][:10]}). Engines ignore lastmod unless it is the "
                    "real date the page last changed.")
    else:
        say("INFO", f"lastmod on {len(dated)} of {len(urls)} URL(s)")
    # Sample across files so every template gets looked at, not only the first file.
    picks: list[str] = []
    for i in range(max(len(e) for _, e in files)):
        for _, entries in files:
            if i < len(entries) and len(picks) < sample:
                picks.append(entries[i][0])
        if len(picks) >= sample:
            break
    whole = len(picks) == len(urls)
    print(f"  Opening {'all ' if whole else ''}{len(picks)} sitemap URL(s):")
    quiet = len(picks) > 12  # a long run prints only what needs attention, then a count
    good = stale = 0
    with ThreadPoolExecutor(max_workers=6) as pool:
        fetched = list(pool.map(fetch, picks))
    for u, r in zip(picks, fetched):
        if r.error or r.status != 200:
            extra = f" to {r.headers.get('location')}" if r.headers.get("location") else ""
            say("FAIL", f"{u} returns {r.error or r.status}{extra}. A sitemap should list only live final URLs.")
            continue
        p = Page(r.text)
        past = p.expired()
        if past:
            stale += 1
        if p.noindex(r.headers):
            say("FAIL", f"{u} is in the sitemap but set to noindex.")
        elif p.canonical and not same_url(p.canonical[0], u):
            say("WARN", f"{u} is in the sitemap but its canonical is {p.canonical[0]}")
        elif p.words < 60:
            say("WARN", f"{u} loads, but a crawler gets only about {p.words} words of text.")
        elif past and not quiet:
            say("WARN", f"{u} is in the sitemap, and its structured data carries a date that has passed ({past}). "
                        "Either the markup is stale or the item is over.")
        else:
            good += 1
            if not quiet:
                types, _ = p.types()
                say("PASS", f"{u} (200, self canonical, {p.words} words, "
                            f"{', '.join(types[:4]) or 'no structured data'})")
    if quiet:
        say("PASS", f"{good} of {len(picks)} opened URL(s) load with a self canonical and real text")
    if stale and (quiet or stale > 1):
        say("WARN", f"{stale} of {len(picks)} opened URL(s) carry structured data with a date that has passed "
                    "(an event's end, a job posting's closing date, an offer's price date). Check which case each "
                    "is: if the thing is still offered, the markup is stale and needs the date corrected; if it is "
                    "really over, take it out of the sitemap and stop the markup presenting it as current.")
    return [loc for loc, _ in urls]


def check_not_found(preferred: str, urls: list[str]) -> None:
    """Unknown URLs should return 404, at the root and inside each section (sections are often routed separately)."""
    section("5. Unknown URLs")
    firsts = Counter(parts[0] for parts in (urlsplit(u).path.strip("/").split("/") for u in urls) if len(parts) > 1)
    prefixes = ["/"] + [f"/{name}/" for name, n in firsts.most_common(8) if n >= 2]
    junk = "".join(random.choice(string.ascii_lowercase) for _ in range(14)) + "-live-check"
    ok, soft, masked, other = [], [], [], []
    for prefix in prefixes:
        r = fetch(preferred + prefix + junk)
        if r.error:
            other.append(f"{prefix} ({r.error})")
        elif r.status in (404, 410):
            ok.append(prefix)
        elif r.status == 200:
            (masked if Page(r.text).noindex(r.headers) else soft).append(prefix)
        else:
            other.append(f"{prefix} ({r.status} {r.headers.get('location', '')})".replace(" )", ")"))
    if ok:
        say("PASS", f"An unknown URL returns 404 under: {', '.join(ok)}")
    if soft:
        say("FAIL", f"An unknown URL returns 200 (a soft 404) under: {', '.join(soft)}. Mistyped and removed URLs "
                    "there can be indexed as pages. Return 404, or at least noindex.")
    if masked:
        say("WARN", f"An unknown URL returns 200 with noindex under: {', '.join(masked)}. A real 404 status is "
                    "clearer to crawlers.")
    if other:
        say("INFO", f"An unknown URL returned something else under: {', '.join(other)}")


def dns_txt(name: str, use_doh: bool) -> list[str] | None:
    if shutil.which("dig"):
        try:
            p = subprocess.run(["dig", "+short", "+time=4", "+tries=1", "TXT", name],
                               capture_output=True, text=True, timeout=12)
            if p.returncode == 0 and p.stdout.strip() and "timed out" not in p.stdout:
                return [line.replace('" "', "").strip('"') for line in p.stdout.splitlines()]
        except (subprocess.TimeoutExpired, OSError):
            pass
    if not use_doh:
        return None
    r = fetch(f"https://dns.google/resolve?name={name}&type=TXT", timeout=15)
    try:
        return [a.get("data", "").strip('"') for a in json.loads(r.text).get("Answer", [])]
    except ValueError:
        return None


def check_verification(preferred: str, host: str, home: Page | None, use_doh: bool) -> None:
    section("6. Signs of search engine verification")
    seen: dict[str, list[str]] = {}
    if home:
        for key, name in VERIFY_META.items():
            if home.meta.get(key):
                seen.setdefault(name, []).append("meta tag")
    bing = fetch(preferred + "/BingSiteAuth.xml")
    if bing.status == 200 and b"<users>" in bing.body:
        seen.setdefault("Bing Webmaster Tools", []).append("BingSiteAuth.xml")
    txt = dns_txt(re.sub(r"^www\.", "", host), use_doh)
    if txt is None:
        say("INFO", "DNS TXT records were not read (no dig, and the public DNS lookup was skipped or failed).")
    else:
        for rec in txt:
            if rec.startswith("google-site-verification="):
                if "DNS TXT record" not in seen.setdefault("Google Search Console", []):
                    seen["Google Search Console"].append("DNS TXT record")
            if rec.startswith("yandex-verification"):
                seen.setdefault("Yandex Webmaster", []).append("DNS TXT record")
    for name in ("Google Search Console", "Bing Webmaster Tools"):
        if name in seen:
            say("PASS", f"{name}: {', '.join(seen[name])} found")
        else:
            say("INFO", f"{name}: no sign of verification. It may still be verified by a method that cannot be seen "
                        "from outside (an uploaded file, Analytics, Tag Manager, a CNAME record, or an import).")
    for name, how in seen.items():
        if name not in ("Google Search Console", "Bing Webmaster Tools"):
            say("INFO", f"{name}: {', '.join(how)} found")


def check_ai_files(preferred: str, key: str | None) -> None:
    section("7. Files for AI assistants and IndexNow")
    for path in ("/llms.txt", "/llms-full.txt"):
        r = fetch(preferred + path)
        if r.status == 200 and "<html" in r.text[:2000].lower():
            say("WARN", f"{path} returns an HTML page with status 200, not a text file (see check 5).")
        elif r.status == 200:
            ok = r.text.lstrip().startswith("#")
            say("PASS" if ok else "WARN", f"{path} is served ({len(r.body)} bytes, {r.ctype})"
                + ("" if ok else ". It should be Markdown that starts with a # title."))
        else:
            say("INFO", f"{path}: not present ({r.error or r.status}). Optional.")
    if key:
        r = fetch(f"{preferred}/{key}.txt")
        if r.status == 200 and r.text.strip() == key:
            say("PASS", f"IndexNow key file is served at {preferred}/{key}.txt and matches the key")
        else:
            say("FAIL", f"IndexNow key file {preferred}/{key}.txt did not return the key (status {r.error or r.status}). "
                        "Engines will reject submissions until it does.")
    else:
        say("INFO", "IndexNow key file not checked (pass --indexnow-key KEY to check it).")


def check_pages(preferred: str, paths: list[str]) -> None:
    section("8. Pages you asked about")
    for path in paths:
        url = path if re.match(r"https?://", path) else preferred + (path if path.startswith("/") else "/" + path)
        print(f"  {url}")
        chain = follow(url)
        r = chain[-1]
        if len(chain) > 1:
            say("WARN", f"Redirects to {r.url} ({', '.join(str(c.status) for c in chain[:-1])})")
        if r.error or r.status != 200:
            say("FAIL", f"Returned {r.error or r.status}")
            continue
        describe(r.url, r, Page(r.text), preferred)


def main() -> int:
    ap = argparse.ArgumentParser(description="Outside-in SEO checks on a live site. Reads public URLs only.")
    ap.add_argument("site", help="domain or URL, e.g. example.com or https://www.example.com")
    ap.add_argument("paths", nargs="*", help="extra pages to inspect, e.g. /pricing")
    ap.add_argument("--indexnow-key", help="check that /KEY.txt is served and holds the key")
    ap.add_argument("--sample", default=6, type=lambda v: 10**9 if v == "all" else int(v),
                    help="how many sitemap URLs to open: a number, or 'all' (default 6). Use 'all' on a site "
                         "with up to a few hundred URLs")
    ap.add_argument("--max-sitemaps", type=int, default=30, help="how many sitemap files to read (default 30)")
    ap.add_argument("--no-dns", action="store_true",
                    help="do not fall back to a public DNS-over-HTTPS lookup for TXT records")
    ap.add_argument("--json", metavar="FILE", help="also write the results to FILE as JSON")
    args = ap.parse_args()
    if not shutil.which("curl"):
        print("curl is needed and was not found.", file=sys.stderr)
        return 2
    host = urlsplit(args.site if "//" in args.site else "//" + args.site).netloc.lower()
    print(f"Live SEO check: {host}")
    preferred = check_hosts(host)
    if not preferred:
        return 2
    home = check_home(preferred)
    maps = check_robots(preferred)
    check_crawler_access(preferred, home)
    urls = check_sitemaps(preferred, maps, args.sample, args.max_sitemaps)
    check_not_found(preferred, urls)
    check_verification(preferred, host, home, not args.no_dns)
    check_ai_files(preferred, args.indexnow_key)
    if args.paths:
        check_pages(preferred, args.paths)
    print(f"\nSummary: {COUNTS['FAIL']} fail, {COUNTS['WARN']} warn, {COUNTS['PASS']} pass, {COUNTS['INFO']} info")
    print("FAIL: fix before submitting the site. WARN: look at it and decide. INFO: a fact for the report.")
    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump({"site": host, "preferred_origin": preferred, "counts": COUNTS, "results": RESULTS}, f, indent=2)
    return 1 if COUNTS["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
