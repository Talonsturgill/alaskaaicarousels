#!/usr/bin/env python3
"""What Alaska AI has already covered, and what its trackers found that it has not.

Owner, December 2nd, 2026, on a call: the trackers should "actually know what we
cover and don't cover", with "some kind of like middle point in between the
tracker and the video pipelines". And: "I don't want every single video to be
just about what the bill tracker says, but the bill tracker should probably have
some kind of insight into the stories that we cover and vice versa."

This is that middle point. It reads, and never writes, every place Alaska AI
records what it published:

  ledger/topics.json         every daily carousel (only runs that shipped to runs/)
  ledger/agency_stories.json the agency story lane, and daily decks it recorded
  ledger/velocity.json       the velocity lane's three daily posts
  docs/videos/videos.json    every Dispatch video on alaskaaihq.com/videos
                             (written by alaska-ai-weekly scripts/publish_feed.py)

and every place a tracker records a lead:

  ledger/agency_ai.json      verified agency AI records       key record:<id>
  ledger/agency_watch.json   unreviewed notices and payments  key notice:<id>,
                                                              payments:<hash>
  ledger/bills.json          the Alaska AI bill tracker       key bill:<id>

The keys are the agency story lane's own keys (scripts/agency_story.py), so the
lane can skip anything this file says a carousel or a video already told.

A story covers a lead only on a specific signal, never on a shared topic word:

  explicit     config/coverage_links.json says so, or the lane recorded it
  notice       the state notice number appears in the story
  source       a source URL that belongs to that record alone is in the story
  amount       the exact checkbook figure, to the cent, plus the vendor or agency
  vendor       the payment's vendor plus its own description phrase
  bill         the bill number (SB 2, HB 259, Senate Bill 2), inside its session

config/coverage_links.json can also unlink a false match ("not"), and that wins.

  python3 scripts/coverage.py leads [--days 30]   uncovered leads, newest first
  python3 scripts/coverage.py check <key>         is this lead covered, and by what
  python3 scripts/coverage.py build [--out FILE]  write the public coverage.json
  python3 scripts/coverage.py --self-test         hermetic checks, run in CI

The site build publishes the result at alaskaaihq.com/coverage.json, and the
agency AI feed and the bill feed carry each lead's coverage beside it.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SITE = "https://alaskaaihq.com"
AKST = timezone(timedelta(hours=-9))
FRESH_DAYS = 14

# Source URLs every checkbook or notice record shares. They say where the data
# lives, not which record a story is about, so they never count as a match.
GENERIC_SOURCES = (
    "stateofalaska.data.socrata.com/d/qdjq-crxc",
    "checkbook.alaska.gov",
    "aws.state.ak.us/onlinepublicnotices/",
    "notice.alaska.gov/",
    "akleg.gov",
)

BILL_WORDS = {
    "SB": ("SB", "S.B.", "Senate Bill"),
    "HB": ("HB", "H.B.", "House Bill"),
    "SCR": ("SCR", "S.C.R.", "Senate Concurrent Resolution"),
    "HCR": ("HCR", "H.C.R.", "House Concurrent Resolution"),
    "SJR": ("SJR", "S.J.R.", "Senate Joint Resolution"),
    "HJR": ("HJR", "H.J.R.", "House Joint Resolution"),
    "SR": ("SR", "Senate Resolution"),
    "HR": ("HR", "House Resolution"),
}


def load(path, empty):
    try:
        return json.loads(Path(path).read_text())
    except (OSError, ValueError):
        return empty


def akdate(now=None):
    return (now or datetime.now(timezone.utc)).astimezone(AKST).date()


def group_key(vendor, department, description):
    """Same key as agency_story.group_key, so the two files agree on a payment group."""
    raw = "|".join((vendor or "", department or "", description or "")).lower()
    return "payments:" + hashlib.sha256(raw.encode()).hexdigest()[:16]


def payment_matches(rule, p):
    """Same rule as agency_watch, agency_build and agency_story."""
    if not rule:
        return False
    for field, want in (("vendor", rule.get("vendor")), ("department", rule.get("department"))):
        if want and want.lower() not in (p.get(field) or "").lower():
            return False
    need = rule.get("description_contains")
    if need and need.lower() not in (p.get("description") or "").lower():
        return False
    return bool(rule.get("vendor") or need)


def norm(s):
    return re.sub(r"\s+", " ", (s or "").replace("’", "'")).lower()


def flat(v):
    if v is None:
        return []
    if isinstance(v, str):
        return [v]
    if isinstance(v, dict):
        return [x for val in v.values() for x in flat(val)]
    if isinstance(v, (list, tuple)):
        return [x for item in v for x in flat(item)]
    return [str(v)]


def money_forms(total):
    """The exact ways a story writes a checkbook figure: to the cent, or to the
    dollar with commas. Never rounded to thousands, which many figures share."""
    if not total or total < 1000:
        return []
    forms = {f"{total:,.2f}", f"{total:.2f}"}
    if abs(total - round(total)) < 0.005:
        forms.add(f"{int(round(total)):,}")
    return sorted(forms)


# ---------------------------------------------------------------- stories

def stories(repo=REPO):
    """Every published Alaska AI item, one list, newest first."""
    out = []
    topics = load(repo / "ledger" / "topics.json", {}).get("entries", [])
    for e in topics:
        d = e.get("run_date")
        if not d or not (repo / "runs" / d).is_dir():
            continue  # a ledger line whose deck never shipped is not coverage
        out.append({
            "id": f"carousel:{d}", "format": "carousel", "date": d,
            "title": e.get("headline") or e.get("topic") or "",
            "url": f"{SITE}/archive/{d}/",
            "text": [e.get(k) for k in ("topic", "angle", "headline")]
                    + flat(e.get("entities")) + flat(e.get("keywords")),
            "sources": flat(e.get("sources_lead")) + flat(e.get("sources")),
            "explicit": flat(e.get("covers")),
        })
    lane = load(repo / "ledger" / "agency_stories.json", {})
    for st in lane.get("stories", []):
        eid = st.get("edition_id")
        if not eid:
            continue
        keys = flat(st.get("keys"))
        if st.get("record_id"):
            keys.append(f"record:{st['record_id']}")
        if st.get("by") == "daily":
            # The same deck as the carousel entry. Add the lane's links to it.
            for s in out:
                if s["id"] == f"carousel:{eid}":
                    s["explicit"] = sorted(set(s["explicit"]) | set(keys))
                    break
            continue
        if not (repo / "stories" / eid / "slide-01.webp").exists():
            continue  # recorded but its slides are not live yet
        out.append({
            "id": f"story:{eid}", "format": "agency story", "date": st.get("published") or eid[:10],
            "title": st.get("headline") or "", "url": f"{SITE}/agency-ai/stories/{eid}/",
            "text": [st.get("headline"), st.get("dek")] + flat(st.get("body")),
            "sources": [], "explicit": sorted(set(keys)),
        })
    # The velocity lane (scripts/velocity.py): three fresh posts a day, social only, so the
    # link is the site home and the source list is the post's own.
    for p in load(repo / "ledger" / "velocity.json", {}).get("posts", []):
        eid = p.get("edition_id")
        if not eid:
            continue
        out.append({
            "id": f"velocity:{eid}", "format": "velocity", "date": p.get("published") or eid[:10],
            "title": p.get("headline") or "", "url": f"{SITE}/",
            "text": [p.get("headline"), p.get("angle")] + flat(p.get("entities")) + flat(p.get("keywords")),
            "sources": flat(p.get("sources")), "explicit": flat(p.get("covers")),
        })
    vids = load(repo / "docs" / "videos" / "videos.json", {}).get("videos", [])
    for v in vids:
        vid, d = v.get("id"), v.get("date")
        if not vid or not d:
            continue
        out.append({
            "id": f"video:{vid}", "format": "video", "date": d,
            "title": v.get("title") or "", "url": f"{SITE}/videos/#{vid}",
            "text": [v.get("title"), v.get("caption"), v.get("topic")] + flat(v.get("entities")),
            "sources": flat(v.get("sources")), "explicit": flat(v.get("covers")),
        })
    out.sort(key=lambda s: (s["date"], s["id"]), reverse=True)
    return out


# ---------------------------------------------------------------- leads

def leads(repo=REPO):
    """Every lead the trackers hold, with what identifies it in a story."""
    record = load(repo / "ledger" / "agency_ai.json", {})
    queue = load(repo / "ledger" / "agency_watch.json", {})
    pays = queue.get("payments", [])
    out = []
    recs = record.get("records", [])
    for r in recs:
        rows = [p for p in pays if payment_matches(r.get("payment_match"), p)]
        total = round(sum(p.get("amount", 0) for p in rows), 2)
        rule = r.get("payment_match") or {}
        out.append({
            "key": f"record:{r['id']}", "type": "agency record",
            "title": r.get("title"), "agency": r.get("agency"),
            "amount": total or None, "date": r.get("first_seen"),
            "url": f"{SITE}/agency-ai/{r['id']}/",
            "source": (r.get("sources") or [{}])[0].get("url"),
            "notices": [str(n) for n in r.get("notice_ids", [])],
            "own_sources": [s.get("url") for s in r.get("sources", []) if s.get("url")],
            "vendor": rule.get("vendor"), "phrase": rule.get("description_contains"),
            "money": money_forms(total),
            "activity": max([p.get("first_seen") or "" for p in rows] or [""]) or None,
        })
    have = {str(n) for r in recs for n in r.get("notice_ids", [])}
    not_ai = record.get("not_ai", {})
    skip_n = {str(n) for n in not_ai.get("notices", [])}
    for n in queue.get("notices", []):
        nid = str(n.get("id"))
        if n.get("tier") != "strong" or nid in have or nid in skip_n:
            continue
        out.append({
            "key": f"notice:{nid}", "type": "state notice", "title": n.get("title"),
            "agency": n.get("department"), "amount": None, "date": n.get("first_seen"),
            "url": f"{SITE}/agency-ai/", "source": n.get("url"),
            "notices": [nid], "own_sources": [n.get("url")] if n.get("url") else [],
            "vendor": None, "phrase": None, "money": [], "activity": n.get("first_seen"),
        })
    rules = [r.get("payment_match") for r in recs if r.get("payment_match")]
    skip_p = set(not_ai.get("payments", []))
    groups = {}
    for p in pays:
        if p.get("tier") != "strong" or p.get("key") in skip_p:
            continue
        if any(payment_matches(rule, p) for rule in rules + not_ai.get("payment_rules", [])):
            continue
        k = group_key(p.get("vendor"), p.get("department"), p.get("description"))
        g = groups.setdefault(k, {"key": k, "type": "checkbook payment",
                                  "title": p.get("description"), "agency": p.get("department"),
                                  "vendor": p.get("vendor"), "phrase": p.get("description"),
                                  "amount": 0.0, "date": p.get("first_seen"),
                                  "url": f"{SITE}/agency-ai/", "source": None,
                                  "notices": [], "own_sources": [], "activity": None})
        g["amount"] = round(g["amount"] + p.get("amount", 0), 2)
        g["date"] = min(filter(None, [g["date"], p.get("first_seen")]), default=None)
        g["activity"] = max(filter(None, [g["activity"], p.get("first_seen")]), default=None)
    for g in groups.values():
        g["money"] = money_forms(g["amount"])
        if g["amount"] >= 1000:
            out.append(g)
    bills = load(repo / "ledger" / "bills.json", {}).get("bills", [])
    for b in bills:
        out.append({
            "key": f"bill:{b['id']}", "type": "bill", "title": f"{b.get('number')} {b.get('short_title') or ''}".strip(),
            "agency": "Alaska Legislature", "amount": None,
            "date": b.get("status_date"), "url": f"{SITE}/bills/{b['id']}/",
            "source": b.get("url"), "number": b.get("number"), "session": b.get("session"),
            "notices": [], "own_sources": [], "vendor": None, "phrase": None, "money": [],
            "activity": b.get("status_date"),
        })
    return out


def bill_regex(number):
    m = re.match(r"\s*([A-Z]+)\s*(\d+)\s*$", number or "")
    if not m or m.group(1) not in BILL_WORDS:
        return None
    words = "|".join(re.escape(w).replace(r"\ ", r"\s+") for w in BILL_WORDS[m.group(1)])
    return re.compile(rf"(?<![A-Za-z0-9])(?:CS)?(?:{words})\s*{m.group(2)}(?![0-9])", re.I)


def session_years(session):
    """The 34th Legislature sat 2025 to 2026, and each one after it two years on.
    A story counts toward a bill only from its session's first January to the
    June after it ends, so SB 2 of a later Legislature is not SB 2 of this one."""
    try:
        start = 2025 + 2 * (int(session) - 34)
    except (TypeError, ValueError):
        return None
    return date(start, 1, 1), date(start + 2, 6, 30)


def why_covered(story, lead):
    """The signal by which story covers lead, or None. Specific signals only."""
    if lead["key"] in story["explicit"]:
        return "explicit"
    body = norm(" ".join(x for x in story["text"] if x))
    srcs = [norm(u) for u in story["sources"]]
    if lead["type"] == "bill":
        rx = bill_regex(lead.get("number"))
        win = session_years(lead.get("session"))
        if rx and rx.search(" ".join(x for x in story["text"] if x)):
            if not win or win[0].isoformat() <= story["date"] <= win[1].isoformat():
                return "bill"
        return None
    for n in lead["notices"]:
        if len(n) >= 5 and re.search(rf"(?<![0-9]){re.escape(n)}(?![0-9])", body + " " + " ".join(srcs)):
            return "notice"
    for u in lead["own_sources"]:
        nu = norm(u).rstrip("/")
        if nu and not any(g in nu for g in GENERIC_SOURCES) and any(nu in s for s in srcs):
            return "source"
    who = [w for w in (lead.get("vendor"), lead.get("agency")) if w and len(w) >= 5]
    if lead["money"] and any(norm(w) in body for w in who):
        if any(re.search(rf"(?<![0-9.,]){re.escape(m)}(?![0-9])", body) for m in lead["money"]):
            return "amount"
    v, ph = lead.get("vendor"), lead.get("phrase")
    if v and ph and len(v) >= 5 and len(ph) >= 5 and norm(v) in body and norm(ph) in body:
        return "vendor"
    return None


def compute(repo=REPO, today=None):
    today = today or akdate()
    links = load(repo / "config" / "coverage_links.json", {})
    extra = {}
    for l in links.get("links", []):
        extra.setdefault(l.get("story"), set()).add(l.get("lead"))
    deny = {(l.get("story"), l.get("lead")) for l in links.get("not", [])}
    sts = stories(repo)
    for s in sts:
        s["explicit"] = sorted(set(s["explicit"]) | extra.get(s["id"], set()))
    lds = leads(repo)
    covered, by_story = {}, {}
    for ld in lds:
        for s in sts:
            if (s["id"], ld["key"]) in deny:
                continue
            how = why_covered(s, ld)
            if how:
                covered.setdefault(ld["key"], []).append(
                    {"story": s["id"], "format": s["format"], "date": s["date"],
                     "title": s["title"], "url": s["url"], "how": how})
                by_story.setdefault(s["id"], []).append(ld["key"])
    fresh_from = (today - timedelta(days=FRESH_DAYS)).isoformat()
    open_leads, updates = [], []
    for ld in lds:
        pub = {k: ld.get(k) for k in ("key", "type", "title", "agency", "amount", "date",
                                       "url", "source")}
        if ld["key"] not in covered:
            pub["fresh"] = bool(ld.get("date") and ld["date"] >= fresh_from)
            open_leads.append(pub)
            continue
        last = max(c["date"] for c in covered[ld["key"]])
        if ld.get("activity") and ld["activity"] > last:
            newest = max(covered[ld["key"]], key=lambda c: c["date"])
            updates.append(dict(pub, last_story=newest["url"], last_story_date=last,
                                new_activity=ld["activity"]))
    open_leads.sort(key=lambda x: (x.get("fresh"), x.get("date") or ""), reverse=True)
    updates.sort(key=lambda x: x.get("new_activity") or "", reverse=True)
    return {
        "name": "Alaska AI coverage",
        "description": ("What Alaska AI has published, which tracker leads each story "
                        "covers, and which leads no story has covered yet."),
        "updated": today.isoformat(),
        "canonical": f"{SITE}/coverage.json",
        "how_to_use": ("A lead under covered is not new. Do not run it again as news. "
                       "It returns only under updates, when its record or bill has moved "
                       "since the last story, and then only framed as an update. Leads "
                       "under leads are uncovered tracker finds. They are one input among "
                       "many for story selection, never the whole slate."),
        "stories": [{"id": s["id"], "format": s["format"], "date": s["date"],
                     "title": s["title"], "url": s["url"],
                     "covers": sorted(set(by_story.get(s["id"], [])))}
                    for s in sts if by_story.get(s["id"])],
        "covered": covered,
        "updates": updates,
        "leads": open_leads,
        "counts": {"stories": len(sts), "leads": len(lds),
                   "covered": len(covered), "open": len(open_leads)},
    }


def covered_keys(repo=REPO):
    """Every lead key a published carousel, video or story already told."""
    try:
        return set(compute(repo)["covered"])
    except Exception:  # never let a coverage fault stop a tracker
        return set()


# ---------------------------------------------------------------- self-test

def self_test():
    import tempfile
    fails = []

    def check(cond, msg):
        if not cond:
            fails.append(msg)

    with tempfile.TemporaryDirectory() as td:
        r = Path(td)
        for d in ("ledger", "config", "runs/2026-12-01", "runs/2026-10-01",
                  "docs/videos", "stories/2026-12-03-agency-x"):
            (r / d).mkdir(parents=True)
        (r / "stories/2026-12-03-agency-x/slide-01.webp").write_bytes(b"x")
        (r / "ledger/topics.json").write_text(json.dumps({"entries": [
            {"run_date": "2026-12-01", "headline": "Free to schools. $498,946.90 from the General Fund.",
             "topic": "Department of Education and Early Development paid Insight Public Sector Inc $498,946.90",
             "entities": ["Insight Public Sector Inc"], "keywords": [], "sources_lead":
             "https://stateofalaska.data.socrata.com/d/qdjq-crxc"},
            {"run_date": "2026-10-01", "headline": "The deepfake bill",
             "topic": "Senate Bill 2 on deepfakes", "entities": ["SB 2"]},
            {"run_date": "2026-09-01", "headline": "Never shipped", "topic": "HB 259"},
        ]}))
        (r / "ledger/agency_ai.json").write_text(json.dumps({"records": [
            {"id": "deed-ai", "title": "DEED AI Ready", "agency": "Department of Education and Early Development",
             "payment_match": {"vendor": "Insight Public Sector", "department": "Education",
                               "description_contains": "AI Ready"},
             "sources": [{"url": "https://stateofalaska.data.socrata.com/d/qdjq-crxc"}],
             "notice_ids": [], "first_seen": "2026-12-01"},
            {"id": "rfi", "title": "myAlaska RFI", "agency": "Department of Administration",
             "notice_ids": [221842], "sources": [{"url": "http://notice.alaska.gov/221842"}],
             "first_seen": "2026-11-30"},
            {"id": "copilot", "title": "Copilot", "agency": "Department of Administration",
             "notice_ids": [], "sources": [{"url": "https://example.org/copilot-memo"}],
             "first_seen": "2026-11-25"},
        ], "not_ai": {}}))
        (r / "ledger/agency_watch.json").write_text(json.dumps({"payments": [
            {"key": "a", "vendor": "Insight Public Sector Inc", "department": "Department of Education",
             "description": "FY27 AI Ready Program- Minecraft Licenses", "amount": 498946.90,
             "tier": "strong", "first_seen": "2026-12-01", "date": "2026-11-18"},
            {"key": "b", "vendor": "Carahsoft", "department": "Department of Administration",
             "description": "Chatbot support", "amount": 5000.0, "tier": "strong",
             "first_seen": "2026-12-02", "date": "2026-11-20"},
        ], "notices": [{"id": 300001, "tier": "strong", "title": "AI RFP", "first_seen": "2026-12-02"}]}))
        (r / "ledger/bills.json").write_text(json.dumps({"bills": [
            {"id": "34-sb-2", "number": "SB 2", "session": 34, "status_date": "2025-01-22"},
            {"id": "34-sb-250", "number": "SB 250", "session": 34, "status_date": "2026-05-17"},
            {"id": "34-hb-259", "number": "HB 259", "session": 34, "status_date": "2026-01-20"},
        ]}))
        (r / "docs/videos/videos.json").write_text(json.dumps({"videos": [
            {"id": "dispatch-2026-11-29", "date": "2026-11-29", "title": "The ask",
             "caption": "The state asked vendors about agentic AI in notice 221842."},
            {"id": "dispatch-2026-11-28", "date": "2026-11-28", "title": "Copilot",
             "caption": "Copilot memo", "covers": ["record:copilot"]},
        ]}))
        (r / "ledger/agency_stories.json").write_text(json.dumps({"stories": [
            {"edition_id": "2026-12-01", "record_id": "deed-ai", "by": "daily",
             "published": "2026-12-01", "headline": "Free to schools."},
            {"edition_id": "2026-12-03-agency-x", "by": "agency-lane", "published": "2026-12-03",
             "headline": "Chatbot", "keys": ["notice:300001"]},
        ]}))
        (r / "config/coverage_links.json").write_text(json.dumps({"links": [], "not": [
            {"story": "carousel:2026-10-01", "lead": "bill:34-sb-250"}]}))
        cov = compute(r, today=date(2026, 12, 3))
        c = cov["covered"]
        check("record:deed-ai" in c, "DEED record covered by the Dec 1 deck")
        check({x["how"] for x in c.get("record:deed-ai", [])} == {"explicit"},
              "DEED cover comes from the lane's explicit daily record")
        check(c.get("record:rfi", [{}])[0].get("how") == "notice", "notice number links the RFI")
        check(c.get("record:copilot", [{}])[0].get("how") == "explicit", "video covers field links")
        check("notice:300001" in c, "lane story covers its notice")
        check("bill:34-sb-2" in c, "Senate Bill 2 matches SB 2")
        check("bill:34-sb-250" not in c, "SB 2 never matches SB 250")
        check("bill:34-hb-259" not in c, "an unshipped run is not coverage")
        open_keys = {x["key"] for x in cov["leads"]}
        check("bill:34-hb-259" in open_keys and "bill:34-sb-250" in open_keys, "uncovered bills listed")
        pay_b = group_key("Carahsoft", "Department of Administration", "Chatbot support")
        check(pay_b in open_keys, "uncovered payment group listed")
        check(not any(x["key"] == "record:deed-ai" for x in cov["leads"]), "covered not listed as lead")
        # amount signal on its own, without the lane record
        led = json.loads((r / "ledger/agency_stories.json").read_text())
        led["stories"] = led["stories"][1:]
        (r / "ledger/agency_stories.json").write_text(json.dumps(led))
        c2 = compute(r, today=date(2026, 12, 3))["covered"]
        check(c2.get("record:deed-ai", [{}])[0].get("how") in ("amount", "vendor"),
              "the exact figure plus vendor links the DEED record without the lane")
        check(bill_regex("SB 2").search("CSSB 2(STA)") is not None, "committee substitute form")
        check(bill_regex("HB 47").search("HB 470") is None, "HB 47 never matches HB 470")
        check(money_forms(498946.90) == ["498,946.90", "498946.90"], "money forms")
    if fails:
        print("coverage self-test FAILED:\n  " + "\n  ".join(fails))
        return 1
    print("coverage self-test passed")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    p = sub.add_parser("leads")
    p.add_argument("--days", type=int, default=30)
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("check")
    p.add_argument("key")
    p = sub.add_parser("build")
    p.add_argument("--out", default=str(REPO / "docs" / "coverage.json"))
    a = ap.parse_args(argv)
    if a.self_test:
        return self_test()
    cov = compute()
    if a.cmd == "build":
        Path(a.out).write_text(json.dumps(cov, indent=1, ensure_ascii=False) + "\n")
        print(f"wrote {a.out}: {cov['counts']}")
        return 0
    if a.cmd == "check":
        hits = cov["covered"].get(a.key)
        if not hits:
            print(f"{a.key}: NOT COVERED")
            return 1
        for h in hits:
            print(f"{a.key}: COVERED by {h['format']} {h['date']} ({h['how']}) {h['title']} {h['url']}")
        return 0
    if a.cmd == "leads":
        since = (akdate() - timedelta(days=a.days)).isoformat()
        rows = [x for x in cov["leads"] if (x.get("date") or "") >= since]
        if a.json:
            print(json.dumps({"leads": rows, "updates": cov["updates"]}, indent=1))
            return 0
        print(f"UNCOVERED TRACKER LEADS, last {a.days} days. One input among many, never the slate.")
        for x in rows:
            amt = f" ${x['amount']:,.2f}" if x.get("amount") else ""
            print(f"  {'NEW ' if x.get('fresh') else '    '}{x['key']}  {x['date']}  {x['type']}{amt}  {x['title']}  {x['url']}")
        if cov["updates"]:
            print("COVERED BEFORE, MOVED SINCE (update framing only):")
            for x in cov["updates"]:
                print(f"  {x['key']}  moved {x['new_activity']}  last story {x['last_story_date']} {x['last_story']}")
        print(f"COVERED (not new): {len(cov['covered'])} leads. See coverage.py check <key>.")
        return 0
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
