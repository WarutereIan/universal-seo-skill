"""Offline checks for live_check.py. No network. Run: python3 scripts/test_live_check.py"""
import contextlib
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import live_check as L  # noqa: E402

# Default ports are the same origin as no port.
assert L.origin("https://www.example.com:443/a") == "https://www.example.com"
assert L.origin("http://Example.com:80/") == "http://example.com"
assert L.origin("https://example.com:8443/") == "https://example.com:8443"

# Sitemaps: XML, plain text, and things that are neither.
xml = (b'<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
       b"<url><loc>https://example.com/a</loc><lastmod>2026-01-02</lastmod></url></urlset>")
assert L.parse_sitemap(L.Resp(200, {}, xml, "u")) == ("urlset", [("https://example.com/a", "2026-01-02")])
text = b"https://example.com/\nhttps://example.com/pricing\n"
assert L.parse_sitemap(L.Resp(200, {}, text, "u")) == (
    "urlset", [("https://example.com/", ""), ("https://example.com/pricing", "")])
assert L.parse_sitemap(L.Resp(200, {}, b"<html><body>not a sitemap</body></html>", "u")) is None

# Test-content pattern: start of a path segment only.
hit = lambda path: bool(L.PLACEHOLDER.search(path))
assert hit("/products/test-product") and hit("/sample-page") and hit("/staging/x")
assert not hit("/ab-test-significance-calculator") and not hit("/blog/best-friends-test") and not hit("/demo")

# robots.txt groups.
groups = L.robots_groups("User-agent: *\nDisallow: /app/\n\nUser-agent: GPTBot\nUser-agent: CCBot\nDisallow: /\n")
assert L.robots_state(groups, "GPTBot") == "blocked" and L.robots_state(groups, "CCBot") == "blocked"
assert L.robots_state(groups, "OAI-SearchBot") == "default" and L.robots_state(groups, "*") == "named"

# Page parsing: canonical, noindex, words, JSON-LD types, dates that have passed.
html = ('<html><head><title> A  page </title><link rel="canonical" href="https://example.com/a">'
        '<meta name="robots" content="noindex,follow">'
        '<script type="application/ld+json">{"@type":"Product","offers":{"@type":"Offer",'
        '"priceValidUntil":"2020-01-01"}}</script></head><body><h1>Hi</h1><p>one two three</p>'
        "<script>ignored words here</script></body></html>")
page = L.Page(html)
assert page.title == "A page" and page.canonical == ["https://example.com/a"] and page.h1 == 1
assert page.noindex({}) and page.words == 4
assert page.types()[0] == ["Product", "Offer"] and page.expired() == "offer valid until 2020-01-01"
assert L.Page("<html><body><p>x</p></body></html>").expired() == ""

# A site that refuses the check: stop and say so. Never try another identity.
calls = []


def refuse(url, ua=None, limit=8):
    calls.append(ua)
    return [L.Resp(403, {}, b"", url)]


L.follow = refuse
out = io.StringIO()
with contextlib.redirect_stdout(out):
    assert L.check_hosts("example.com") == ""
assert set(calls) == {None} and "does not try another" in out.getvalue()

print("live_check: all offline checks pass")
