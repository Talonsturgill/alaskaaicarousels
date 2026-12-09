#!/usr/bin/env python3
"""The governor's AI promises. What Governor Jonathan Kreiss-Tomkins promised
on AI and data centers, and what has happened to each promise since.

Renders /governor-ai/ and /governor-ai.json from one ledger:

  ledger/governor_ai.json   the verified record. A person or the routine's
                            Phase 3.56 writes it, after reading the source.
                            Status moves go through `record` below, which
                            refuses a move without a dated https source and
                            refuses IN MOTION, PARTLY DELIVERED or DELIVERED
                            without an official state source.

Each promise names the bills it depends on by their ids in ledger/bills.json,
and the build reads where each bill stands from that ledger, which the bill
tracker cron rewrites twice a day. So the bill lines on the page move every
night with no model call.

`live` in the ledger is the publish switch (owner, December 9th, 2026, the
page goes live only on his yes). While it is false, pages() returns nothing,
so the build, the sitemap and the feed carry no trace of it and the nightly
check can still keep the record current.

    python3 scripts/governor_build.py validate
    python3 scripts/governor_build.py record --pledge ID --status STATUS \
        --date YYYY-MM-DD --url URL --outlet NAME --note TEXT
    python3 scripts/governor_build.py checked --date YYYY-MM-DD --found TEXT --read URL [URL ...]
    python3 scripts/governor_build.py --self-test

site_build.build() calls pages() so this page goes through the same
punctuation, colon and contraction gates as the rest of the site.
"""

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

REPO = Path(__file__).resolve().parent.parent
RECORD = REPO / "ledger" / "governor_ai.json"
BRAND = REPO / "config" / "brand.yaml"
# Matches site_build.DATA_LICENSE (this module can't import site_build).
DATA_LICENSE = "https://creativecommons.org/licenses/by/4.0/"
DATA_LICENSE_LABEL = "CC BY 4.0"
SCHEMA_VERSION = "1.0"
PATH = "governor-ai/"
FEED = "governor-ai.json"
KEEP_CHECKS = 60

STATUS = {
    # key: (badge label, badge tone, scoreboard order)
    "promised": ("PROMISED", "indirect", 0),
    "in_motion": ("IN MOTION", "open", 1),
    "partial": ("PARTLY DELIVERED", "open", 2),
    "delivered": ("DELIVERED", "open", 3),
    "dropped": ("DROPPED", "closed", 4),
}
# A move past PROMISED is an act of state, so it needs the state's own record.
OFFICIAL_HOSTS = ("alaska.gov", "akleg.gov")
NEEDS_OFFICIAL = {"in_motion", "partial", "delivered"}
AREAS = {
    "data-centers": "DATA CENTERS",
    "ai-law": "AI LAW",
    "safety": "SAFETY",
    "state-ai": "STATE USE OF AI",
    "surveillance": "SURVEILLANCE",
}
AREA_HEADING = {
    "data-centers": "Data centers",
    "ai-law": "AI law",
    "safety": "Safety",
    "state-ai": "State use of AI",
    "surveillance": "Surveillance",
}
# Every string a person or the routine writes into the ledger is held to the
# site's house rules here, at the source, so a bad note never reaches a build.
HOUSE_BAD = re.compile(r"[;:–—‘’“”]|[\U0001F000-\U0001FAFF]|\bcannot\b", re.I)


def load(path=RECORD):
    return json.loads(Path(path).read_text())


def is_live():
    try:
        return load().get("live") is True
    except (OSError, ValueError):
        return False


def updated():
    return load().get("updated")


def banned_words():
    try:
        txt = BRAND.read_text()
    except OSError:
        return []
    m = re.search(r"banned_words:\n((?:\s+-\s+\"[^\"]+\"\n)+)", txt)
    return re.findall(r'"([^"]+)"', m.group(1)) if m else []


def official(url):
    host = (urlparse(url).hostname or "").lower()
    return any(host == h or host.endswith("." + h) for h in OFFICIAL_HOSTS)


def _prose(rec):
    """Every authored string in the record, with where it sits."""
    out = []
    o = rec.get("official") or {}
    out.append(("official.note", o.get("note", "")))
    out.append(("clock.note", (rec.get("clock") or {}).get("note", "")))
    for p in rec.get("pledges", []):
        pid = p.get("id", "?")
        for k in ("title", "promise", "standing"):
            out.append((f"{pid}.{k}", p.get(k, "")))
        for i, h in enumerate(p.get("history", [])):
            out.append((f"{pid}.history[{i}]", h.get("note", "")))
    for i, c in enumerate(rec.get("checks", [])):
        out.append((f"checks[{i}]", c.get("found", "")))
    return out


def validate(rec, bill_ids=None):
    """Fail loudly on a malformed record rather than publish half of one."""
    errs = []
    if not isinstance(rec.get("live"), bool):
        errs.append("live must be true or false")
    o = rec.get("official") or {}
    for k in ("name", "office", "took_office", "sources"):
        if not o.get(k):
            errs.append(f"official lacks {k}")
    seen = set()
    for p in rec.get("pledges", []):
        pid = p.get("id", "")
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]{2,60}", pid):
            errs.append(f"bad id {pid!r}")
        if pid in seen:
            errs.append(f"duplicate id {pid}")
        seen.add(pid)
        for k in ("area", "title", "promise", "status", "standing", "sources", "history"):
            if not p.get(k):
                errs.append(f"{pid} lacks {k}")
        if p.get("area") not in AREAS:
            errs.append(f"{pid} area {p.get('area')!r}")
        if p.get("status") not in STATUS:
            errs.append(f"{pid} status {p.get('status')!r}")
        for s in p.get("sources", []) + ([p["quote"]] if p.get("quote") else []):
            if not str(s.get("url", "")).startswith("https://"):
                errs.append(f"{pid} source without an https url")
        hist = p.get("history", [])
        for h in hist:
            try:
                date.fromisoformat(h.get("date", ""))
            except ValueError:
                errs.append(f"{pid} history date {h.get('date')!r}")
            if h.get("status") not in STATUS:
                errs.append(f"{pid} history status {h.get('status')!r}")
            if not str(h.get("url", "")).startswith("https://"):
                errs.append(f"{pid} history entry without an https source")
        if hist and hist[-1].get("status") != p.get("status"):
            errs.append(f"{pid} status {p.get('status')} doesn't match its last history entry")
        moved = [h for h in hist if h.get("status") in NEEDS_OFFICIAL]
        for h in moved:
            if not official(h.get("url", "")):
                errs.append(f"{pid} moved to {h['status']} on {h.get('date')} without an official state source")
        if bill_ids is not None:
            for b in p.get("bills", []):
                if b not in bill_ids:
                    errs.append(f"{pid} names bill {b} that ledger/bills.json doesn't hold")
    words = banned_words()
    wre = re.compile(r"\b(" + "|".join(map(re.escape, words)) + r")\b", re.I) if words else None
    for where, text in _prose(rec):
        bad = HOUSE_BAD.findall(text or "")
        if bad:
            errs.append(f"{where} breaks house style with {sorted(set(bad))}")
        if wre and wre.search(text or ""):
            errs.append(f"{where} uses a banned word ({wre.search(text).group(0)})")
    return errs


# ---------- page ----------

def _days_in_office(rec, today):
    try:
        start = date.fromisoformat(rec["official"]["took_office"])
    except (KeyError, ValueError):
        return None
    return max(0, (today - start).days + 1)


def _src_list(sources, esc, house, pretty):
    return "".join(
        f'<li><p><a class="proselink" href="{esc(s["url"])}" rel="noopener">'
        f'{esc(house(s.get("outlet")) or "source")}</a></p>'
        + (f'<div class="cmeta"><span class="d">{esc(pretty(s["date"]))}</span></div>'
           if s.get("date") else "")
        + "</li>" for s in sources)


def _bill_lines(p, bills_by_id, bill_label, bill_name, esc, prefix):
    rows = []
    for bid in p.get("bills", []):
        b = bills_by_id.get(bid)
        if not b:
            continue
        label, tone = bill_label(b)
        rows.append(
            f'<li><p><a class="proselink" href="{prefix}bills/{esc(bid)}/">{esc(b["number"])}</a> '
            f'{esc(bill_name(b))}</p>'
            f'<div class="cmeta"><span class="badge b-{tone}">{esc(label)}</span></div></li>')
    return "".join(rows)


def _card(p, bills_by_id, bill_label, bill_name, esc, house, pretty, prefix):
    label, tone, _ = STATUS[p["status"]]
    q = p.get("quote")
    quote = (f'<blockquote class="govq"><p>&quot;{esc(house(q["text"]))}&quot;</p>'
             f'<div class="cmeta"><span class="d">{esc(house(q["outlet"]))}, '
             f'{esc(pretty(q["date"]))}</span></div></blockquote>') if q else ""
    bills = _bill_lines(p, bills_by_id, bill_label, bill_name, esc, prefix)
    hist = "".join(
        f'<li><p>{esc(house(h["note"]))}</p><div class="cmeta"><span class="d">'
        f'{esc(pretty(h["date"]))}</span> <a class="proselink" href="{esc(h["url"])}" '
        f'rel="noopener">source</a></div></li>' for h in reversed(p.get("history", [])))
    return f"""<article class="item a-{tone}" id="{esc(p["id"])}" data-reveal>
  <div class="body">
    <div class="top">
      <span class="badge b-{tone}">{label}</span>
      <span class="chip kind">{AREAS[p["area"]]}</span>
    </div>
    <h3>{esc(house(p["title"]))}</h3>
    <p><strong>The promise.</strong> {esc(house(p["promise"]))}</p>
    {quote}
    <p><strong>Where it stands.</strong> {esc(house(p["standing"]))}</p>
    {('<div class="who">BILLS IT DEPENDS ON</div><ol class="claims govbills">' + bills + '</ol>') if bills else ''}
    <details class="govmore"><summary>History and sources</summary>
      <ol class="claims">{hist}</ol>
      <ol class="claims">{_src_list(p["sources"], esc, house, pretty)}</ol>
    </details>
  </div>
</article>"""


EXTRA_CSS = """
.govboard{display:flex;flex-wrap:wrap;gap:8px;margin:22px 0 4px;}
.govboard a{width:30px;height:30px;border-radius:50%;border:1px solid rgba(141,162,190,.45);
display:block;transition:transform .2s ease;}
.govboard a:hover{transform:scale(1.12);}
.govboard a.s-promised{background:rgba(141,162,190,.12);}
.govboard a.s-in_motion{background:rgba(255,199,44,.55);border-color:var(--gold);}
.govboard a.s-partial{background:linear-gradient(90deg,var(--green) 50%,rgba(60,230,180,.12) 50%);border-color:var(--green);}
.govboard a.s-delivered{background:var(--green);border-color:var(--green);}
.govboard a.s-dropped{background:rgba(242,164,58,.35);border-color:var(--amber);}
.govq{margin:14px 0;padding:10px 0 10px 16px;border-left:2px solid var(--gold);}
.govq p{font-style:italic;}
.govbills{margin-top:6px;}
.govmore{margin-top:12px;}
.govmore summary{cursor:pointer;color:var(--gold);letter-spacing:.06em;font-size:13px;}
"""


def index_page(today, site_url, rec, bills_by_id, bill_label, bill_name, page, esc, house, pretty):
    prefix = "../"
    o = rec["official"]
    pledges = rec["pledges"]
    order = {k: v[2] for k, v in STATUS.items()}
    n = {k: sum(1 for p in pledges if p["status"] == k) for k in STATUS}
    moving = n["in_motion"] + n["partial"]
    days = _days_in_office(rec, today)
    checks = rec.get("checks") or []
    last = checks[-1] if checks else None
    board = "".join(
        f'<a class="s-{p["status"]}" href="#{esc(p["id"])}" '
        f'title="{esc(house(p["title"]))} &middot; {STATUS[p["status"]][0]}" '
        f'aria-label="{esc(house(p["title"]))}, {STATUS[p["status"]][0].lower()}"></a>'
        for p in pledges)
    groups = []
    for area in AREAS:
        ps = sorted((p for p in pledges if p["area"] == area),
                    key=lambda p: -order[p["status"]])  # stable, so ledger order breaks ties
        if ps:
            groups.append(f'<h2 data-reveal>{AREA_HEADING[area]}</h2>'
                          + "".join(_card(p, bills_by_id, bill_label, bill_name, esc, house, pretty, prefix)
                                    for p in ps))
    last_line = (f'Last checked against the governor&#39;s office and the Legislature on '
                 f'{esc(pretty(last["date"]))}. {esc(house(last["found"]))}') if last else ""
    clock = rec.get("clock") or {}
    clock_src = "".join(f' <a class="proselink" href="{esc(s["url"])}" rel="noopener">'
                        f'{esc(house(s["outlet"]))}</a>' for s in clock.get("sources", []))
    watch = ", ".join(f'<a class="proselink" href="{esc(s["url"])}" rel="noopener">'
                      f'{esc(house(s["outlet"]))}</a>' for s in rec.get("watch_sources", []))
    last_name = o["name"].split()[-1]
    body = f"""<div class="hero" style="min-height:auto;padding-top:9vh">
<h1>The governor&#39;s <em>AI</em> promises</h1>
<p class="tag">Governor {esc(o["name"])} ran on {len(pledges)} promises about AI and data
centers. This page tracks each one against what his office and the Legislature actually do,
checked every night from the official record.</p>
<div class="statrow">
  <div class="stat"><div class="n">{len(pledges):02d}</div><div class="l">PROMISES</div></div>
  <div class="stat"><div class="n g">{moving:02d}</div><div class="l">IN MOTION</div></div>
  <div class="stat"><div class="n g">{n["delivered"]:02d}</div><div class="l">DELIVERED</div></div>
  {f'<div class="stat"><div class="n">{days:02d}</div><div class="l">DAYS IN OFFICE</div></div>' if days else ''}
</div>
<div class="govboard" aria-label="Each promise, colored by where it stands">{board}</div>
</div>
{f'<p class="sub" data-reveal>{last_line}</p>' if last_line else ''}
<div class="prose" data-reveal><p>{esc(house(o.get("note", "")))}</p>
<p>{esc(house(clock.get("note", "")))}{clock_src}</p></div>
{"".join(groups)}
<h2 data-reveal>How each promise is scored</h2>
<div class="prose" data-reveal><p>Every promise starts as PROMISED, in Governor
{esc(last_name)}&#39;s own words from his campaign platform. It moves to IN MOTION only when
the state&#39;s own record shows an act toward it, like a bill his office files, an
administrative order or a proposed agency rule. It moves to DELIVERED when a law is signed or
an order takes effect, and to PARTLY DELIVERED when only some of it does. It moves to
DROPPED only when he or his office says so on the record.</p>
<p>Every move carries its date and links the official document behind it. The tracker
doesn&#39;t grade him, publish odds or guess at motives. Each night it reads {watch}, and the
bill lines under each promise update from the <a class="proselink" href="../bills/">AI bill
tracker</a> on their own.</p></div>
<div class="about-line" data-reveal><p>The data behind this page is public at
<a href="../{FEED}" style="color:var(--blue);text-decoration:none">{FEED}</a>,
reusable under {DATA_LICENSE_LABEL} with attribution.</p></div>
<div class="ctarow" data-reveal><a class="cta ghost" href="../bills/">ALL AI BILLS</a>
<a class="cta ghost" href="../docket/">AI INFRASTRUCTURE DOCKET</a></div>"""
    qa = [(f"What did Governor {o['name']} promise on AI and data centers?",
           f"He promised {len(pledges)} things. "
           + " ".join(house(p["title"]) + "." for p in pledges)),
          (f"Has Governor {o['name']} paused data centers in Alaska?",
           next((house(p["standing"]) for p in pledges if p["id"] == "data-center-pause"),
                "Not yet."))]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Dataset", "@id": f"{site_url}/{PATH}#dataset",
         "name": "Alaska Governor AI Promise Tracker",
         "description": f"What Governor {o['name']} promised on AI and data centers, and where each promise stands, checked nightly against the official record.",
         "url": f"{site_url}/{PATH}", "license": DATA_LICENSE,
         "creator": {"@type": "Organization", "@id": f"{site_url}/#org", "name": "Alaska AI", "url": f"{site_url}/"},
         "publisher": {"@type": "Organization", "@id": f"{site_url}/#org", "name": "Alaska AI", "url": f"{site_url}/"},
         "isAccessibleForFree": True, "spatialCoverage": "Alaska, United States",
         "dateModified": (last or {}).get("date") or today.isoformat(),
         "distribution": [{"@type": "DataDownload", "encodingFormat": "application/json",
                           "contentUrl": f"{site_url}/{FEED}"}]},
        {"@type": "FAQPage", "@id": f"{site_url}/{PATH}#faq",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}]}
    return page(f"Governor {o['name']} AI Promises Tracker - Alaska AI",
                f"Every AI and data center promise Governor {o['name']} made, and where "
                f"each stands. Checked nightly against the governor's office and the Legislature.",
                body, prefix, "governor", today, site_url, PATH, ld=ld,
                crumbs=[("Alaska AI", ""), ("Governor's AI promises", PATH)],
                extra_css=EXTRA_CSS)


def dataset(today, site_url, rec):
    o = rec["official"]
    return {
        "name": "Alaska Governor AI Promise Tracker",
        "description": f"What Governor {o['name']} promised on AI and data centers, and where each promise stands.",
        "version": SCHEMA_VERSION,
        "updated": rec.get("updated") or today.isoformat(),
        "canonical": f"{site_url}/{FEED}",
        "page": f"{site_url}/{PATH}",
        "license": DATA_LICENSE,
        "license_label": DATA_LICENSE_LABEL,
        "attribution": "Alaska AI, https://alaskaaihq.com",
        "official": o,
        "statuses": {k: v[0] for k, v in STATUS.items()},
        "pledges": [dict(p, url=f"{site_url}/{PATH}#{p['id']}") for p in rec["pledges"]],
        "last_check": (rec.get("checks") or [None])[-1],
    }


def pages(today, site_url, page, esc, house, fail, pretty, bills, bill_label, bill_name):
    """(pages, feed, live). Empty while the ledger's live switch is off."""
    rec = load()
    by_id = {b["id"]: b for b in bills}
    errs = validate(rec, set(by_id))
    if errs:
        fail("ledger/governor_ai.json is malformed. " + "; ".join(errs[:8]))
    if not rec.get("live"):
        return {}, None, False
    html = index_page(today, site_url, rec, by_id, bill_label, bill_name, page, esc, house, pretty)
    return {f"{PATH}index.html": html}, json.dumps(dataset(today, site_url, rec), indent=2), True


# ---------- writing the record ----------

def _save(rec, path=RECORD):
    Path(path).write_text(json.dumps(rec, indent=2, ensure_ascii=False) + "\n")


def record(rec, pledge, status, day, url, outlet, note):
    """Move a promise, with the source that moved it. Returns the errors."""
    if status not in STATUS:
        return [f"status must be one of {', '.join(STATUS)}"]
    if not url.startswith("https://"):
        return ["a move needs an https source"]
    if status in NEEDS_OFFICIAL and not official(url):
        return [f"{status} needs the state's own record ({' or '.join(OFFICIAL_HOSTS)}), not {url}"]
    try:
        date.fromisoformat(day)
    except ValueError:
        return [f"bad date {day!r}"]
    p = next((x for x in rec["pledges"] if x["id"] == pledge), None)
    if not p:
        return [f"no promise with id {pledge}"]
    p["history"].append({"date": day, "status": status, "note": note, "url": url})
    p["history"].sort(key=lambda h: h["date"])
    p["status"] = p["history"][-1]["status"]
    if not any(s["url"] == url for s in p["sources"]):
        p["sources"].append({"outlet": outlet, "url": url, "date": day})
    rec["updated"] = max(rec.get("updated", ""), day)
    return validate(rec)


def checked(rec, day, found, read):
    try:
        date.fromisoformat(day)
    except ValueError:
        return [f"bad date {day!r}"]
    if not read or not all(u.startswith("https://") for u in read):
        return ["a check names the https sources it read"]
    rec.setdefault("checks", []).append({"date": day, "by": "routine", "found": found, "read": read})
    rec["checks"] = rec["checks"][-KEEP_CHECKS:]
    rec["updated"] = max(rec.get("updated", ""), day)
    return validate(rec)


def self_test():
    import copy
    base = load()
    assert not validate(base), validate(base)
    r = copy.deepcopy(base)
    pid = r["pledges"][0]["id"]
    assert record(r, pid, "delivered", "2027-02-01", "https://www.adn.com/x", "ADN", "Signed.")
    assert r["pledges"][0]["status"] == "promised", "a refused move must not change the record"
    assert not record(r, pid, "in_motion", "2027-02-01",
                      "https://www.akleg.gov/basis/Bill/Detail/35?Root=SB%201", "Alaska Legislature",
                      "His office filed a bill to pause new data centers.")
    assert r["pledges"][0]["status"] == "in_motion"
    assert record(r, pid, "in_motion", "2027-02-02", "https://gov.alaska.gov/x", "Office of the Governor",
                  "Bad note; with a semicolon.")
    r = copy.deepcopy(base)
    assert checked(r, "2026-12-10", "Nothing new.", ["http://x"])
    assert not checked(r, "2026-12-10", "Nothing new.", ["https://gov.alaska.gov/newsroom/"])
    assert official("https://gov.alaska.gov/a") and official("https://www.akleg.gov/b")
    assert not official("https://alaska.gov.evil.example/c")
    print("governor_build self-test ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", choices=("validate", "record", "checked"))
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--pledge")
    ap.add_argument("--status")
    ap.add_argument("--date")
    ap.add_argument("--url")
    ap.add_argument("--outlet", default="")
    ap.add_argument("--note", default="")
    ap.add_argument("--found", default="")
    ap.add_argument("--read", nargs="*", default=[])
    a = ap.parse_args()
    if a.self_test:
        self_test()
        return 0
    rec = load()
    if a.cmd in (None, "validate"):
        try:
            bills = {b["id"] for b in json.loads((REPO / "ledger/bills.json").read_text())["bills"]}
        except (OSError, ValueError, KeyError):
            bills = None
        errs = validate(rec, bills)
        print("\n".join(errs) or f"governor_ai.json valid, live is {rec.get('live')}")
        return 1 if errs else 0
    if a.cmd == "record":
        errs = record(rec, a.pledge, a.status, a.date or "", a.url or "", a.outlet, a.note)
    else:
        errs = checked(rec, a.date or "", a.found, a.read)
    if errs:
        print("refused. " + "; ".join(errs))
        return 1
    _save(rec)
    print("recorded")
    return 0


if __name__ == "__main__":
    sys.exit(main())
