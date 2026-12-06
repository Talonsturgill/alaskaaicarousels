#!/usr/bin/env python3
"""Search checks for the built site (owner, December 6th, 2026, "We have to be
on the first page of Google").

    python3 scripts/seo_check.py docs

Every indexable page (no noindex robots meta) must have a <title>, a meta
description and a canonical link, and no two indexable pages may share a
title. news-sitemap.xml must parse, hold only Google News entries and list no
more than 1,000 URLs. Exits 1 on any failure and prints each one."""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

SKIP_DIRS = {"awesomeproposal", "assets", "videos"}
NEWS_NS = "{http://www.google.com/schemas/sitemap-news/0.9}"
SM_NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"


def tag(s, pat):
    m = re.search(pat, s, re.I | re.S)
    return m.group(1).strip() if m else ""


def main(root):
    root = Path(root)
    fails, titles, n = [], {}, 0
    for p in sorted(root.rglob("*.html")):
        rel = p.relative_to(root)
        if rel.parts and rel.parts[0] in SKIP_DIRS:
            continue
        s = p.read_text(errors="replace")
        if "<html" not in s[:2000].lower():
            continue  # verification files and fragments
        if re.search(r'<meta[^>]+name="robots"[^>]+noindex', s, re.I):
            continue
        if re.search(r'<meta[^>]+http-equiv="refresh"', s, re.I):
            continue  # redirect stubs
        n += 1
        t = tag(s, r"<title>(.*?)</title>")
        d = tag(s, r'<meta[^>]+name="description"[^>]+content="([^"]*)"')
        c = tag(s, r'<link[^>]+rel="canonical"[^>]+href="([^"]*)"')
        if not t:
            fails.append(f"{rel}: no title")
        if not d:
            fails.append(f"{rel}: no meta description")
        if not c:
            fails.append(f"{rel}: no canonical")
        if t:
            titles.setdefault(t, []).append(str(rel))
    for t, pages in titles.items():
        if len(pages) > 1:
            fails.append(f"duplicate title {t!r}: {', '.join(pages[:4])}")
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
    for f in fails:
        print("FAIL", f)
    print(f"seo_check: {n} indexable pages, {len(fails)} problems")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "docs"))
