#!/usr/bin/env python3
"""indexnow.py pushes changed URLs to the search engines that accept a push.

A new site's problem is not only where it ranks but how long it waits to be
looked at. Crawlers arrive on their own schedule, and for a publication that
ships something every day, "whenever the crawler next wanders past" is a real
cost: the docket can carry a comment deadline that closes before the page
holding it has been fetched.

IndexNow inverts that. One POST and the URL is queued for fetch in minutes.
Ownership is proved by hosting a file named for the key containing the key,
which scripts/site_build.py writes into docs/ on every build.

BE EXACT ABOUT WHAT THIS BUYS. Google does not participate and this will not
move a Google ranking. Bing, Yandex, Seznam and Naver do participate, and Bing's
index is what Copilot and ChatGPT search read, so this is about being findable
and citable by the answer engines. That is the same reason this site publishes
/llms.txt and a page per decision.

WHO RUNS IT (2026-12-02). Until today nothing did. The key file was served and
this script existed, but no workflow called it, so Bing only ever learned about
a page by crawling. Now:

  * pages.yml runs it after every successful deploy, with --since today and
    --previous pointing at the sitemap that was live before the deploy. That
    sends what changed today plus every page that is brand new, dated or not.
  * indexnow.yml runs it by hand, for a seed of the whole site or of one
    section (--prefix bills/).

THE KEY IS THIS SITE'S OWN. Texas AI Docket has a different key in a different
repository. Nothing is shared between the two publications.

  python scripts/indexnow.py --dry-run          # show what would be sent
  python scripts/indexnow.py                    # submit every sitemap URL
  python scripts/indexnow.py --since 2026-08-01 # only URLs changed on or after
  python scripts/indexnow.py --prefix bills/    # only URLs under a path
  python scripts/indexnow.py --self-test

Reads the BUILT sitemap in docs/ by default, which is exactly what Pages serves
after a deploy. --live reads the published one instead.

Exit 0 unless --strict is passed and the submission fails.
"""

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

HOST = "alaskaaihq.com"
SITE = f"https://{HOST}"
KEY = "a7f3c21e9b8d4e5f6a1c0b3d2e8f7a94"
KEY_FILE = f"{KEY}.txt"
ENDPOINT = "https://api.indexnow.org/IndexNow"
DOCS = Path(__file__).resolve().parents[1] / "docs"

# The protocol caps a single submission at 10000 URLs. This site is two orders
# of magnitude under that, so the cap is a guard rather than a real constraint.
MAX_URLS = 10000

# A previous sitemap smaller than this is not trusted as "what was live". An
# empty or broken fetch would otherwise make every URL look new and send the
# whole site on every deploy, which is the flood the `since` filter prevents.
MIN_PREVIOUS = 100


def parse_sitemap(xml, since=None):
    """Every <loc> in a sitemap, optionally only those whose lastmod is on or
    after a date. An entry with no lastmod is not known to have changed."""
    out = []
    for block in re.findall(r"<url>(.*?)</url>", xml, re.S):
        loc = re.search(r"<loc>(.*?)</loc>", block)
        if not loc:
            continue
        if since:
            mod = re.search(r"<lastmod>(\d{4}-\d{2}-\d{2})", block)
            if not mod or mod.group(1) < since:
                continue
        out.append(loc.group(1).strip())
    return out


def read_live_sitemap():
    with urllib.request.urlopen(f"{SITE}/sitemap.xml", timeout=30) as r:
        return r.read().decode()


def sitemap_urls(since=None, live=False, path=None):
    """URLs from the built sitemap (default), a given file, or the live one."""
    if live:
        return parse_sitemap(read_live_sitemap(), since)
    sm = path or (DOCS / "sitemap.xml")
    return parse_sitemap(sm.read_text(encoding="utf-8"), since)


def new_urls(current, previous):
    """URLs in the current sitemap that the previously published one did not list.

    `since` only catches a URL whose lastmod is today, and a page with no honest
    date carries no lastmod. A brand new page is exactly what a crawler most
    needs to hear about, so a URL that was not live before this deploy is sent
    whether or not it carries a date. Texas AI Docket missed 119 pages this way
    on 2026-12-01, which is why this exists here too.
    """
    if not previous or not Path(previous).exists():
        return []
    try:
        before = set(sitemap_urls(path=Path(previous)))
    except (OSError, UnicodeDecodeError):
        return []
    if len(before) < MIN_PREVIOUS:
        print(f"indexnow: the previous sitemap listed {len(before)} url(s), too few "
              f"to trust, so sending only what changed", file=sys.stderr)
        return []
    return [u for u in current if u not in before]


def merge(*lists):
    """One list, first appearance wins."""
    seen, out = set(), []
    for lst in lists:
        for u in lst:
            if u not in seen:
                seen.add(u)
                out.append(u)
    return out


def under(urls, prefixes):
    if not prefixes:
        return urls
    return [u for u in urls
            if any(u.startswith(f"{SITE}/{p.lstrip('/')}") for p in prefixes)]


def payload(urls):
    return {"host": HOST, "key": KEY,
            "keyLocation": f"{SITE}/{KEY_FILE}",
            "urlList": urls[:MAX_URLS]}


def verify_key():
    """The key file has to be live before a submission means anything. An
    engine that cannot fetch it rejects the batch, and it does so quietly."""
    try:
        with urllib.request.urlopen(f"{SITE}/{KEY_FILE}", timeout=30) as r:
            return r.read().decode().strip() == KEY
    except (urllib.error.URLError, OSError):
        return False


def submit(urls):
    body = json.dumps(payload(urls)).encode()
    req = urllib.request.Request(
        ENDPOINT, data=body, method="POST",
        headers={"content-type": "application/json; charset=utf-8",
                 "user-agent": f"{HOST} IndexNow submitter"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.status


def self_test():
    failures = 0

    def ok(label, cond, extra=""):
        nonlocal failures
        print(f"  {'ok  ' if cond else 'FAIL'}  {label}{'' if cond else '  ' + str(extra)}")
        if not cond:
            failures += 1

    ok("the key is 32 hex characters", re.fullmatch(r"[0-9a-f]{32}", KEY) is not None, KEY)
    ok("the key file is named for the key", KEY_FILE == f"{KEY}.txt")
    b = payload(["https://alaskaaihq.com/a/"])
    ok("the payload names this host", b["host"] == "alaskaaihq.com")
    ok("...and where the key is served", b["keyLocation"] == f"{SITE}/{KEY_FILE}")
    ok("a submission is capped at the protocol ceiling",
       len(payload([f"u{i}" for i in range(MAX_URLS + 5)])["urlList"]) == MAX_URLS)

    xml = ("<urlset><url><loc>https://x/a/</loc><lastmod>2026-08-10</lastmod></url>"
           "<url><loc>https://x/b/</loc><lastmod>2026-08-01T00:00:00Z</lastmod></url>"
           "<url><loc>https://x/c/</loc></url></urlset>")
    ok("every url is read", len(parse_sitemap(xml)) == 3)
    ok("since keeps only what changed on or after it",
       parse_sitemap(xml, "2026-08-05") == ["https://x/a/"], parse_sitemap(xml, "2026-08-05"))
    ok("an undated entry is not counted as changed",
       "https://x/c/" not in parse_sitemap(xml, "2026-08-05"))

    import tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".xml", delete=False) as fh:
        fh.write("<urlset>" + "".join(f"<url><loc>https://x/{i}/</loc></url>"
                                      for i in range(MIN_PREVIOUS))
                 + "<url><loc>https://x/a/</loc></url></urlset>")
    prev = Path(fh.name)
    try:
        cur = ["https://x/a/", "https://x/c/", "https://x/0/"]
        ok("a url the previous sitemap did not list is new",
           new_urls(cur, prev) == ["https://x/c/"], new_urls(cur, prev))
        prev.write_text("<urlset><url><loc>https://x/a/</loc></url></urlset>")
        ok("...but a previous sitemap too small to trust adds nothing",
           new_urls(cur, prev) == [])
        ok("...nor does one that could not be fetched",
           new_urls(cur, Path("/nonexistent/sitemap.xml")) == [])
    finally:
        prev.unlink()
    ok("merge keeps each url once, in order", merge(["a", "b"], ["b", "c"]) == ["a", "b", "c"])
    ok("prefix keeps only urls under the path",
       under([f"{SITE}/bills/x/", f"{SITE}/docket/y/"], ["bills/"]) == [f"{SITE}/bills/x/"])

    real = DOCS / "sitemap.xml"
    if real.exists():
        urls = sitemap_urls()
        ok("the real sitemap parses", len(urls) > 50, len(urls))
        ok("...and every url in it is on this host",
           all(u.startswith(f"{SITE}/") for u in urls))

    print("\nindexnow self-test: " + ("all passed" if not failures else f"{failures} FAILED"))
    return 0 if not failures else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", help="only URLs with lastmod on or after this date")
    ap.add_argument("--previous", metavar="SITEMAP",
                    help="the sitemap that was live before this deploy; URLs absent "
                         "from it are sent too")
    ap.add_argument("--prefix", action="append", default=[], metavar="PATH",
                    help="only URLs under this path, such as bills/ (repeatable)")
    ap.add_argument("--live", action="store_true",
                    help="read the published sitemap instead of docs/sitemap.xml")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--strict", action="store_true",
                    help="exit nonzero if the submission fails (default is to warn)")
    a = ap.parse_args()
    if a.self_test:
        return self_test()

    try:
        urls = sitemap_urls(a.since, live=a.live)
        if a.previous:
            urls = merge(urls, new_urls(sitemap_urls(live=a.live), a.previous))
        urls = under(urls, a.prefix)
    except (urllib.error.URLError, OSError) as e:
        print(f"indexnow: could not read the sitemap ({type(e).__name__})",
              file=sys.stderr)
        return 1 if a.strict else 0
    if not urls:
        print("indexnow: nothing to submit")
        return 0

    if a.dry_run:
        print(f"would submit {len(urls)} urls to {ENDPOINT}")
        for u in urls[:10]:
            print(f"  {u}")
        if len(urls) > 10:
            print(f"  ... and {len(urls) - 10} more")
        return 0

    if not verify_key():
        print(f"indexnow: {SITE}/{KEY_FILE} is not live or does not match, so a "
              f"submission would be rejected. Deploy the site first.",
              file=sys.stderr)
        return 1 if a.strict else 0

    try:
        status = submit(urls)
    except urllib.error.HTTPError as e:
        print(f"indexnow: submission refused, HTTP {e.code}", file=sys.stderr)
        return 1 if a.strict else 0
    except (urllib.error.URLError, OSError) as e:
        print(f"indexnow: submission failed ({type(e).__name__})", file=sys.stderr)
        return 1 if a.strict else 0
    # 200 accepted, 202 accepted but key validation still pending.
    print(f"indexnow: submitted {len(urls)} urls, HTTP {status}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
