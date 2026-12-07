#!/usr/bin/env python3
"""Search checks for the built site (owner, December 6th, 2026, "We have to be
on the first page of Google").

    python3 scripts/seo_check.py docs

Run by .github/workflows/pages.yml before every deploy, by the ask box suite on
every pull request that touches the builder, and by the routine at Phase 11.
Exits 1 on any FAIL and prints each one. WARN lines are printed and do not fail.

Every indexable page (no noindex robots meta)
  FAIL  no <title>, no meta description, no canonical, a canonical that is not
        an absolute https url, two pages sharing a title
  FAIL  not exactly one <h1> outside scripts (the audit found the scanner page
        with three and the videos page with none)
  FAIL  no viewport meta or no <html lang>
  FAIL  a JSON-LD block that does not parse, or a schema url or image that is
        not absolute
  WARN  a title over 60 characters (Google cuts it) or a description under 70

Every article page, archive/<date>/index.html
  FAIL  the publication date has no <time datetime> with a full ISO time and
        offset, or its visible text has no year
  FAIL  no visible "Built by Talon" byline linking to /about/
  FAIL  NewsArticle missing, its author not the Person
        https://alaskaaihq.com/about/#talon, or datePublished or dateModified
        without a time and zone
  FAIL  og:image not served from this site, not declared 1200x675, or the file
        in docs/ not actually 1200x675

The about page must carry the Person node the articles name as author.

Site wide
  FAIL  a page under awesomeproposal/ without noindex (client demos are not
        search results)
  FAIL  sitemap.xml listing a url with no page, or a noindex page
  FAIL  news-sitemap.xml unparsable, an entry without its news tag, or more
        than 1,000 urls, and robots.txt not listing it
"""
import html as htmllib
import json
import re
import struct
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

NEWS_NS = "{http://www.google.com/schemas/sitemap-news/0.9}"
SM_NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
SITE = "https://alaskaaihq.com"
AUTHOR_ID = f"{SITE}/about/#talon"
TITLE_MAX, DESC_MIN = 60, 70
OG_SIZE = (1200, 675)
ARTICLE = re.compile(r"^archive/\d{4}-\d{2}-\d{2}/index\.html$")
ISO_FULL = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?([+-]\d{2}:\d{2}|Z)$")


def tag(s, pat):
    m = re.search(pat, s, re.I | re.S)
    return m.group(1).strip() if m else ""


def meta_prop(s, prop):
    return htmllib.unescape(tag(s, rf'<meta[^>]+property="{re.escape(prop)}"[^>]+content="([^"]*)"'))


def strip_code(s):
    return re.sub(r"<(script|style)\b.*?</\1>", "", s, flags=re.I | re.S)


def ld_nodes(s, fails, rel):
    out = []
    for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try:
            doc = json.loads(raw)
        except ValueError as e:
            fails.append(f"{rel}: JSON-LD does not parse ({e})")
            continue
        stack = [doc]
        while stack:
            n = stack.pop()
            if isinstance(n, list):
                stack.extend(n)
            elif isinstance(n, dict):
                out.append(n)
                stack.extend(v for v in n.values() if isinstance(v, (dict, list)))
    return out


def jpeg_size(path):
    """Width and height from a JPEG's frame header, no imaging library needed."""
    b = path.read_bytes()
    if b[:2] != b"\xff\xd8":
        return None
    i = 2
    while i < len(b) - 9:
        if b[i] != 0xFF:
            i += 1
            continue
        marker = b[i + 1]
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                      0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            h, w = struct.unpack(">HH", b[i + 5:i + 9])
            return w, h
        if marker == 0xFF:
            i += 1
            continue
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        i += 2 + struct.unpack(">H", b[i + 2:i + 4])[0]
    return None


def check_article(root, rel, s, fails):
    body = strip_code(s)
    t = re.search(r'<time datetime="([^"]+)">(.*?)</time>', body, re.S)
    if not t:
        fails.append(f"{rel}: publication date has no <time datetime>")
    else:
        if not ISO_FULL.match(t.group(1)):
            fails.append(f"{rel}: <time datetime={t.group(1)!r}> has no time and zone")
        if not re.search(r"\b(19|20)\d{2}\b", t.group(2)):
            fails.append(f"{rel}: visible date {t.group(2)!r} has no year")
    if not re.search(r'<a [^>]*href="(?:\.\./\.\./|/|https://alaskaaihq\.com/)about/"[^>]*>'
                     r'\s*Built by Talon\s*</a>', body):
        fails.append(f"{rel}: no 'Built by Talon' byline linking to /about/")
    arts = [nd for nd in ld_nodes(s, [], rel) if nd.get("@type") == "NewsArticle"]
    if not arts:
        fails.append(f"{rel}: no NewsArticle schema")
    for a in arts:
        au = a.get("author") or {}
        if not (isinstance(au, dict) and au.get("@type") == "Person"
                and au.get("@id") == AUTHOR_ID):
            fails.append(f"{rel}: NewsArticle author is not the Person {AUTHOR_ID}")
        for k in ("datePublished", "dateModified"):
            if not ISO_FULL.match(str(a.get(k) or "")):
                fails.append(f"{rel}: NewsArticle {k} {a.get(k)!r} has no time and zone")
    og = meta_prop(s, "og:image")
    w, h = meta_prop(s, "og:image:width"), meta_prop(s, "og:image:height")
    if not og.startswith(SITE + "/"):
        fails.append(f"{rel}: og:image {og!r} is not served from {SITE}")
    elif (w, h) != tuple(str(x) for x in OG_SIZE):
        fails.append(f"{rel}: og:image declared {w}x{h}, not {OG_SIZE[0]}x{OG_SIZE[1]}")
    else:
        f = root / og[len(SITE) + 1:]
        size = jpeg_size(f) if f.exists() else None
        if size != OG_SIZE:
            fails.append(f"{rel}: og:image file {og[len(SITE) + 1:]} is "
                         f"{size or 'missing'}, not {OG_SIZE[0]}x{OG_SIZE[1]}")


def main(root):
    root = Path(root)
    fails, warns, titles, n = [], [], {}, 0
    indexable, noindexed = set(), set()
    for p in sorted(root.rglob("*.html")):
        rel = p.relative_to(root).as_posix()
        s = p.read_text(errors="replace")
        if "<html" not in s[:2000].lower():
            continue  # verification files and fragments
        if re.search(r'<meta[^>]+http-equiv="refresh"', s, re.I):
            continue  # redirect stubs
        noindex = bool(re.search(r'<meta[^>]+name="robots"[^>]+noindex', s, re.I))
        url = SITE + "/" + (rel[:-len("index.html")] if rel.endswith("index.html") else rel)
        if rel.startswith("awesomeproposal/"):
            if not noindex:
                fails.append(f"{rel}: client proposal page is indexable, add noindex")
            noindexed.add(url)
            continue
        if noindex:
            noindexed.add(url)
            continue
        indexable.add(url)
        n += 1
        t = htmllib.unescape(tag(s, r"<title>(.*?)</title>"))
        d = htmllib.unescape(tag(s, r'<meta[^>]+name="description"[^>]+content="([^"]*)"'))
        c = tag(s, r'<link[^>]+rel="canonical"[^>]+href="([^"]*)"')
        if not t:
            fails.append(f"{rel}: no title")
        elif len(t) > TITLE_MAX:
            warns.append(f"{rel}: title is {len(t)} characters, over {TITLE_MAX}")
        if not d:
            fails.append(f"{rel}: no meta description")
        elif len(d) < DESC_MIN:
            warns.append(f"{rel}: description is {len(d)} characters, under {DESC_MIN}")
        if not c:
            fails.append(f"{rel}: no canonical")
        elif not c.startswith("https://"):
            fails.append(f"{rel}: canonical {c!r} is not an absolute https url")
        if t:
            titles.setdefault(t, []).append(rel)
        h1 = len(re.findall(r"<h1[\s>]", strip_code(s), re.I))
        if h1 != 1:
            fails.append(f"{rel}: {h1} <h1> elements, want exactly 1")
        if not re.search(r'<meta[^>]+name="viewport"', s, re.I):
            fails.append(f"{rel}: no viewport meta")
        if not re.search(r'<html[^>]+lang="[a-z]', s[:2000], re.I):
            fails.append(f"{rel}: <html> has no lang")
        for node in ld_nodes(s, fails, rel):
            for k in ("url", "image", "logo"):
                v = node.get(k)
                if isinstance(v, str) and v and not v.startswith(("http://", "https://")):
                    fails.append(f"{rel}: schema {k} {v!r} is not absolute")
        if ARTICLE.match(rel):
            check_article(root, rel, s, fails)
    for t, pages in titles.items():
        if len(pages) > 1:
            fails.append(f"duplicate title {t!r}: {', '.join(pages[:4])}")

    about = root / "about" / "index.html"
    if about.exists():
        nodes = ld_nodes(about.read_text(errors="replace"), fails, "about/index.html")
        if not any(nd.get("@type") == "Person" and nd.get("@id") == AUTHOR_ID for nd in nodes):
            fails.append(f"about/index.html: no Person node with @id {AUTHOR_ID}")

    sm = root / "sitemap.xml"
    if sm.exists():
        try:
            for u in ET.parse(sm).getroot().findall(f"{SM_NS}url"):
                loc = (u.findtext(f"{SM_NS}loc") or "").strip()
                if loc in noindexed:
                    fails.append(f"sitemap.xml lists a noindex page: {loc}")
                elif loc.startswith(SITE + "/") and loc not in indexable:
                    tail = loc[len(SITE) + 1:]
                    if not (root / tail).is_file() and not (root / tail / "index.html").is_file():
                        fails.append(f"sitemap.xml lists a url with no page: {loc}")
        except ET.ParseError as e:
            fails.append(f"sitemap.xml does not parse: {e}")
    ns = root / "news-sitemap.xml"
    if not ns.exists():
        fails.append("news-sitemap.xml missing")
    else:
        try:
            urls = ET.parse(ns).getroot().findall(f"{SM_NS}url")
            if len(urls) > 1000:
                fails.append(f"news-sitemap.xml has {len(urls)} URLs, over 1,000")
            for u in urls:
                if u.find(f"{NEWS_NS}news") is None:
                    fails.append(f"news-sitemap.xml entry without news tag: {u.findtext(f'{SM_NS}loc')}")
        except ET.ParseError as e:
            fails.append(f"news-sitemap.xml does not parse: {e}")
    robots = root / "robots.txt"
    if robots.exists() and "news-sitemap.xml" not in robots.read_text():
        fails.append("robots.txt does not list news-sitemap.xml")
    for w in warns:
        print("WARN", w)
    for f in fails:
        print("FAIL", f)
    print(f"seo_check: {n} indexable pages, {len(fails)} problems, {len(warns)} warnings")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "docs"))
