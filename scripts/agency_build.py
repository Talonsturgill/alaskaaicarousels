#!/usr/bin/env python3
"""The agency AI pages. How Alaska state agencies buy and use AI.

Renders /agency-ai/, one page per verified record, and /agency-ai.json from
two ledgers:

  ledger/agency_ai.json     the verified record. A person or the routine's
                            verification phase writes it, after reading the
                            source. Nothing here invents a word of it.

  ledger/agency_watch.json  what the daily sweep found in the state's own
                            notices and checkbook (scripts/agency_watch.py).

A record can carry a standing payment rule, so its spending total is recomputed
from the checkbook every build. That is how a record keeps itself current
between reviews without anyone retyping a number.

What the sweep found and nobody has reviewed yet is shown too, under its own
heading, as facts copied from the official record and linked to it. A payment
group shows only at 1,000 dollars or more, which keeps small reimbursements to
named individuals off a public page about AI.

site_build.build() calls pages() so every page here goes through the same
punctuation, colon and contraction gates as the rest of the site.
"""

import json
import re
from datetime import date
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
RECORD = REPO / "ledger" / "agency_ai.json"
QUEUE = REPO / "ledger" / "agency_watch.json"
# The agency story lane (scripts/agency_story.py, prompts/agency_story_routine.md).
# A find that became a story is shown on its record, on the index, as its own
# article page under agency-ai/stories/, and in the site's articles list.
STORIES = REPO / "ledger" / "agency_stories.json"
STORY_DIR = REPO / "stories"
# Matches site_build.RAW (this module cannot import site_build).
RAW = "https://raw.githubusercontent.com/Talonsturgill/alaskaaicarousels/main"

SCHEMA_VERSION = "1.0"
PUBLIC_PAYMENT_FLOOR = 1000.0

KINDS = {
    "rfi": "Request for information",
    "rfp": "Request for proposals",
    "contract": "Contract",
    "spending": "Spending",
    "pilot": "Pilot",
    "policy": "Policy",
    "cooperative": "Cooperative contract",
    "regulation": "Regulation",
}
STATUS_LABEL = {"open": "OPEN", "closed": "CLOSED", "awarded": "AWARDED",
                "active": "ACTIVE", "announced": "ANNOUNCED",
                "unknown": "AWARD UNCONFIRMED"}
STATUSES = set(STATUS_LABEL)

CHECKBOOK_URL = "https://checkbook.alaska.gov/"
CHECKBOOK_DATA = "https://stateofalaska.data.socrata.com/d/qdjq-crxc"
# Matches site_build.DATA_LICENSE (this module cannot import site_build).
DATA_LICENSE = "https://creativecommons.org/licenses/by/4.0/"


def load(path, empty):
    try:
        return json.loads(Path(path).read_text())
    except (OSError, ValueError):
        return empty


def payment_matches(rule, p):
    """Same rule as agency_watch.payment_matches, kept in step by validate()."""
    if not rule:
        return False
    for field, want in (("vendor", rule.get("vendor")), ("department", rule.get("department"))):
        if want and want.lower() not in (p.get(field) or "").lower():
            return False
    need = rule.get("description_contains")
    if need and need.lower() not in (p.get("description") or "").lower():
        return False
    return bool(rule.get("vendor") or need)


def validate(record):
    """Fail loudly on a malformed record rather than publish half of one."""
    errs = []
    seen = set()
    for r in record.get("records", []):
        rid = r.get("id", "")
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]{2,80}", rid):
            errs.append(f"bad id {rid!r}")
        if rid in seen:
            errs.append(f"duplicate id {rid}")
        seen.add(rid)
        for k in ("title", "kind", "agency", "status", "summary", "sources",
                  "first_seen", "last_updated", "history"):
            if not r.get(k):
                errs.append(f"{rid} lacks {k}")
        if r.get("kind") not in KINDS:
            errs.append(f"{rid} kind {r.get('kind')!r}")
        if r.get("status") not in STATUSES:
            errs.append(f"{rid} status {r.get('status')!r}")
        for s in r.get("sources", []):
            if not str(s.get("url", "")).startswith(("http://", "https://")):
                errs.append(f"{rid} source without a url")
        for d in r.get("key_dates", []):
            try:
                date.fromisoformat(d["date"])
            except (KeyError, ValueError):
                errs.append(f"{rid} key date {d!r}")
    return errs


def spending(rec, payments):
    rows = [p for p in payments if payment_matches(rec.get("payment_match"), p)]
    rows.sort(key=lambda p: (p["date"], p["key"]))
    return rows, round(sum(p["amount"] for p in rows), 2)


def money(x):
    return f"${x:,.2f}"


def fmt_date(iso):
    try:
        d = date.fromisoformat(iso)
    except (TypeError, ValueError):
        return iso or ""
    return f"{d.strftime('%B')} {d.day}, {d.year}"


# What Alaska AI already covered (scripts/coverage.py, owner December 2nd,
# 2026). A record or a find that a deck, story or video already told carries
# that story here, so nobody reading this tracker takes it for a new lead.
_COV = {}


def cov_hits(key):
    if "rec" not in _COV:
        try:
            import coverage
            _COV["rec"] = coverage.compute()
        except Exception as e:  # a coverage fault never stops the tracker
            print(f"agency coverage: skipped, {e}")
            _COV["rec"] = {"covered": {}}
    hits = _COV["rec"].get("covered", {}).get(key) or []
    return [{k: h[k] for k in ("format", "date", "title", "url")}
            for h in sorted(hits, key=lambda h: (h["date"], h["story"]), reverse=True)]


def payment_group_key(g):
    raw = "|".join((g.get("vendor") or "", g.get("department") or "",
                    g.get("description") or "")).lower()
    import hashlib
    return "payments:" + hashlib.sha256(raw.encode()).hexdigest()[:16]

def unreviewed(queue, record):
    """What the sweep found that no record covers yet, public facts only."""
    recs = record.get("records", [])
    have = {n for r in recs for n in r.get("notice_ids", [])}
    rules = [r.get("payment_match") for r in recs if r.get("payment_match")]
    not_ai = record.get("not_ai", {})
    skip_n = set(not_ai.get("notices", []))
    skip_p = set(not_ai.get("payments", []))
    notices = [n for n in queue.get("notices", [])
               if n["tier"] == "strong" and n["id"] not in have and n["id"] not in skip_n]
    groups = {}
    for p in queue.get("payments", []):
        if p["tier"] != "strong" or p["key"] in skip_p:
            continue
        if any(payment_matches(rule, p) for rule in rules + not_ai.get("payment_rules", [])):
            continue
        g = groups.setdefault((p["vendor"], p["department"], p["description"]),
                              {"vendor": p["vendor"], "department": p["department"],
                               "division": p.get("division", ""),
                               "description": p["description"], "count": 0,
                               "total": 0.0, "first": p["date"], "last": p["date"]})
        g["count"] += 1
        g["total"] = round(g["total"] + p["amount"], 2)
        g["first"], g["last"] = min(g["first"], p["date"]), max(g["last"], p["date"])
    pays = sorted((g for g in groups.values() if g["total"] >= PUBLIC_PAYMENT_FLOOR),
                  key=lambda g: -g["total"])
    return notices, pays

def dataset(today, site_url, record, queue):
    pays = queue.get("payments", [])
    items = []
    for r in record.get("records", []):
        rows, total = spending(r, pays)
        items.append(dict(r, url=f"{site_url}/agency-ai/{r['id']}/",
                          coverage=cov_hits(f"record:{r['id']}"),
                          **({"checkbook_payments": [
                              {k: p[k] for k in ("date", "department", "division", "vendor",
                                                 "description", "amount")} for p in rows],
                              "checkbook_total": total} if r.get("payment_match") else {})))
    n, p = unreviewed(queue, record)
    return {
        "name": "Alaska Agency AI Tracker",
        "description": ("How Alaska state agencies buy and use AI. Solicitations, "
                        "contracts, pilots, policies and payments, each checked "
                        "against the state's own record."),
        "version": SCHEMA_VERSION,
        "updated": today.isoformat(),
        "canonical": f"{site_url}/agency-ai.json",
        "page": f"{site_url}/agency-ai/",
        "publisher": "Alaska AI",
        "attribution": "Alaska AI, https://alaskaaihq.com",
        "spatial_coverage": "Alaska, United States",
        "sources_swept_daily": [
            "Alaska Online Public Notices, https://aws.state.ak.us/OnlinePublicNotices/",
            f"Checkbook Alaska expense details, {CHECKBOOK_DATA}",
        ],
        "last_sweep": queue.get("generated"),
        "checkbook_rows_updated": (queue.get("sources") or {}).get("checkbook_rows_updated"),
        "count": len(items),
        "records": items,
        "coverage_note": ("coverage lists the Alaska AI stories that already told a "
                          "record or a find. A lead with coverage is not new. The full "
                          f"join of stories to leads is {site_url}/coverage.json."),
        "unreviewed": {
            "note": ("Found by the daily sweep in an official record and not yet "
                     "reviewed. Facts are copied from the source and linked to it."),
            "notices": [dict({k: x.get(k) for k in ("id", "url", "title", "department",
                                                     "category", "published", "terms",
                                                     "first_seen")},
                             coverage=cov_hits(f"notice:{x.get('id')}")) for x in n],
            "payments": [dict(g, key=payment_group_key(g),
                              coverage=cov_hits(payment_group_key(g))) for g in p],
        },
    }


def lane_stories():
    """Published stories from the agency story lane whose slides shipped, newest
    first. A story whose files are not on disk yet is left out rather than
    published as a page of broken images."""
    led = load(STORIES, {})
    out = []
    for st in led.get("stories", []):
        if st.get("by") != "agency-lane":
            continue
        if not (STORY_DIR / st["edition_id"] / "slide-01.webp").exists():
            continue
        out.append(st)
    out.sort(key=lambda st: (st.get("published", ""), st["edition_id"]), reverse=True)
    return out


def stories_by_record():
    """Every story on a record, by the lane or by the daily carousel."""
    led = load(STORIES, {})
    lane = {st["edition_id"] for st in lane_stories()}
    out = {}
    for st in led.get("stories", []):
        if st.get("by") == "agency-lane" and st["edition_id"] not in lane:
            continue
        if st.get("by") == "daily" and not (REPO / "runs" / st["edition_id"]).is_dir():
            continue
        out.setdefault(st.get("record_id"), []).append(st)
    return out


def story_href(st, prefix):
    if st.get("by") == "daily":
        return f"{prefix}archive/{st['edition_id']}/"
    return f"{prefix}agency-ai/stories/{st['edition_id']}/"


def _story_list(stories, prefix, esc, house):
    return "".join(
        f'<li><p><a class="proselink" href="{story_href(st, prefix)}">'
        f'{esc(house(st["headline"]))}</a></p><div class="cmeta"><span class="d">'
        f'{esc(fmt_date(st.get("published")))}</span></div></li>' for st in stories)


def story_page(today, site_url, st, rec, queue, page, esc, house, join=""):
    prefix = "../../../"
    eid = st["edition_id"]
    canonical = f"{site_url}/agency-ai/stories/{eid}/"
    base = f"{RAW}/stories/{eid}"
    n = int(st.get("slides") or 0)
    slides = "".join(
        f'<img src="{base}/slide-{i:02d}.webp" width="1080" height="1350" '
        f'alt="{esc(house(st["headline"]))}, slide {i} of {n}" loading="lazy" '
        f'style="width:100%;height:auto;display:block;margin:0 0 18px">'
        for i in range(1, n + 1)
        if (STORY_DIR / eid / f"slide-{i:02d}.webp").exists())
    # Set for reading like a deck article (owner, December 5th, 2026), the first
    # paragraph as the lede, and no fade-in on text a reader is meant to read.
    paras = [house(p) for p in st.get("body", []) if house(p)]
    lede = ' class="lede"'
    body_ps = ('<div class="read">' + "".join(
        f'<p{lede if i == 0 and len(paras) > 1 else ""}>{esc(p)}</p>'
        for i, p in enumerate(paras)) + '</div>') if paras else ""
    pdf = (f'<a class="cta gold" href="{base}/carousel.pdf">DOWNLOAD THE PDF</a>'
           if (STORY_DIR / eid / "carousel.pdf").exists() else "")
    rec_link = (f'<a class="cta ghost" href="{prefix}agency-ai/{esc(rec["id"])}/">THE FULL RECORD</a>'
                if rec else "")
    srcs = _srcs(rec, esc, house) if rec else ""
    body = f"""<article class="art"><div class="hero arthead">
<div class="top"><span class="chip kind">AGENCY AI</span>
<span class="chip">{esc(fmt_date(st.get("published"))).upper()}</span></div>
<h1>{esc(house(st["headline"]))}</h1>
<p class="tag">{esc(house(st["dek"]))}</p>
{('<div class="who">' + esc(house(rec["agency"])).upper() + '</div>') if rec else ''}
</div>
{body_ps}
<div data-reveal style="max-width:720px;margin:28px auto">{slides}</div>
<div class="ctarow" data-reveal>{pdf} {rec_link}</div>
{('<h2 data-reveal>Sources</h2><p class="sub" data-reveal>Every document a fact in this story was checked against.</p><ol class="claims" data-reveal>' + srcs + '</ol>') if srcs else ''}
<h2 data-reveal>How this story was found</h2>
<p class="prose" data-reveal>Alaska AI reads the state's public notices and checkbook several
times a day. This story began as a new entry in that sweep. Every fact in it was checked
against the official record before it was published.</p>
<div class="ctarow" data-reveal><a class="cta ghost" href="{prefix}agency-ai/">EVERY AGENCY AI RECORD</a></div>
{join}</article>"""
    org = {"@type": "Organization", "@id": f"{site_url}/#org",
           "name": "Alaska AI", "url": f"{site_url}/"}
    ld = {
        "@context": "https://schema.org", "@type": "NewsArticle",
        "headline": house(st["headline"])[:110], "description": house(st["dek"]),
        "url": canonical, "datePublished": st.get("published"),
        "dateModified": st.get("published"), "inLanguage": "en-US",
        "image": [f"{base}/og.jpg" if (STORY_DIR / eid / "og.jpg").exists()
                  else f"{base}/slide-01.webp"],
        "author": org, "publisher": org,
        "citation": [{"@type": "CreativeWork", "name": house(s.get("outlet")) or "source",
                      "url": s["url"]} for s in (rec or {}).get("sources", [])],
    }
    desc = house(st["dek"])[:155]
    kw = {}
    if (STORY_DIR / eid / "og.jpg").exists():
        kw = {"og_image": f"{base}/og.jpg", "og_size": (1080, 1350), "og_type": "article"}
    return page(f"{house(st['headline'])} - Alaska AI", desc, body, prefix,
                "agencies", today, site_url, f"agency-ai/stories/{eid}/", ld=ld,
                crumbs=[("Alaska AI", ""), ("Agencies and AI", "agency-ai/"),
                        (house(st["headline"]), f"agency-ai/stories/{eid}/")], **kw)


def _srcs(rec, esc, house):
    return "".join(
        f'<li><p><a class="proselink" href="{esc(s["url"])}" rel="noopener">'
        f'{esc(house(s.get("outlet")) or "source")}</a></p>'
        f'<div class="cmeta"><span class="d">{esc(s.get("date", ""))}</span></div></li>'
        for s in rec.get("sources", []))

def _dates(rec, esc, house):
    rows = sorted(rec.get("key_dates", []), key=lambda d: d["date"])
    return "".join(f'<li><p><strong>{esc(fmt_date(d["date"]))}</strong> '
                   f'{esc(house(d["label"]))}</p></li>' for d in rows)

def _covered_line(hits, esc, house):
    if not hits:
        return ""
    h = hits[0]
    return (f'<p>Alaska AI already covered this in <a class="proselink" href="{esc(h["url"])}">'
            f'{esc(house(h["title"]) or "a story")}</a>, {esc(fmt_date(h["date"]))}.</p>')

def _record_card(rec, total, prefix, esc, house):
    amt = (f'<div class="who">CHECKBOOK TOTAL &middot; {esc(money(total))}</div>'
           if rec.get("payment_match") else "")
    return f"""<article class="item a-indirect" id="{esc(rec["id"])}" data-reveal>
  <div class="body">
    <div class="top">
      <span class="chip kind">{esc(KINDS[rec["kind"]]).upper()}</span>
      <span class="chip">{STATUS_LABEL[rec["status"]]}</span>
      {'<span class="chip">COVERED</span>' if cov_hits("record:" + rec["id"]) else ''}
    </div>
    <h3><a class="proselink" href="{prefix}{esc(rec["id"])}/">{esc(house(rec["title"]))}</a></h3>
    <div class="who">{esc(house(rec["agency"])).upper()}</div>
    {amt}
    <p>{esc(house(rec["summary"]))}</p>
    <div class="ctarow"><a class="cta ghost sm" href="{prefix}{esc(rec["id"])}/">THE FULL RECORD</a></div>
  </div>
</article>"""

def index_page(today, site_url, record, queue, page, esc, house):
    recs = sorted(record.get("records", []),
                  key=lambda r: r.get("last_updated", ""), reverse=True)
    pays = queue.get("payments", [])
    totals = {r["id"]: spending(r, pays)[1] for r in recs}
    spent = round(sum(totals.values()), 2)
    agencies = len({house(r["agency"]) for r in recs})
    n_new, p_new = unreviewed(queue, record)
    cards = "".join(_record_card(r, totals[r["id"]], "", esc, house) for r in recs)
    told = [st for sts in stories_by_record().values() for st in sts]
    told.sort(key=lambda st: (st.get("published", ""), st["edition_id"]), reverse=True)
    story_block = (f'<h2 data-reveal>The stories</h2><p class="sub" data-reveal>What the '
                   f'record turned up, written up and checked against the source.</p>'
                   f'<ol class="claims" data-reveal>{_story_list(told, "../", esc, house)}</ol>'
                   ) if told else ""

    new_rows = "".join(
        f'<li><p><a class="proselink" href="{esc(n["url"])}" rel="noopener">'
        f'{esc(house(n["title"]))}</a></p><div class="cmeta"><span class="d">'
        f'{esc(house(n["department"]))} &middot; posted {esc(fmt_date(n["published"]))}'
        f'</span></div>{_covered_line(cov_hits("notice:" + str(n["id"])), esc, house)}</li>'
        for n in n_new)
    new_rows += "".join(
        f'<li><p>{esc(house(g["department"]))} paid {esc(house(g["vendor"]))} '
        f'{esc(money(g["total"]))} in {g["count"]} '
        f'{"payment" if g["count"] == 1 else "payments"} between '
        f'{esc(fmt_date(g["first"]))} and {esc(fmt_date(g["last"]))}, described in the '
        f'checkbook as &quot;{esc(house(g["description"]))}&quot;</p>'
        f'<div class="cmeta"><span class="d"><a class="proselink" href="{CHECKBOOK_DATA}" '
        f'rel="noopener">Checkbook Alaska</a></span></div>'
        f'{_covered_line(cov_hits(payment_group_key(g)), esc, house)}</li>' for g in p_new)
    new_block = (f'<h2 data-reveal>Spotted, not yet reviewed</h2>'
                 f'<p class="sub" data-reveal>The daily sweep found these in an official '
                 f'record. Each line is copied from that record and links to it. They '
                 f'join the record above once someone has read the source in full.</p>'
                 f'<ol class="claims" data-reveal>{new_rows}</ol>') if new_rows else ""

    sweep = queue.get("generated", "")
    sweep_day = fmt_date(sweep[:10]) if sweep else "not yet run"
    cb = (queue.get("sources") or {}).get("checkbook_rows_updated")
    cb_line = f" The state last refreshed its checkbook data on {fmt_date(cb)}." if cb else ""
    body = f"""<div class="hero" style="min-height:auto;padding-top:9vh">
<h1>Alaska agencies and <em>AI</em></h1>
<p class="tag">How Alaska state agencies buy and use AI. Requests for proposals, contracts,
pilots, policies and payments, read every day from the state's own notices and checkbook.</p>
<div class="statrow">
  <div class="stat"><div class="n">{len(recs):02d}</div><div class="l">ON THE RECORD</div></div>
  <div class="stat"><div class="n g">{esc(money(spent))}</div><div class="l">AI PAYMENTS FOUND</div></div>
  <div class="stat"><div class="n">{agencies:02d}</div><div class="l">AGENCIES</div></div>
</div>
</div>
{story_block}
<h2 data-reveal>On the record</h2>
<p class="sub" data-reveal>Each entry was checked against the document it cites. Spending
totals are recomputed from the state checkbook on every update.</p>
{cards}
{new_block}
<h2 data-reveal>How this is kept current</h2>
<p class="prose" data-reveal>Several times a day an automated sweep reads every new notice on
Alaska Online Public Notices, opens the solicitation behind each procurement notice, and
queries the state checkbook for payments whose description or vendor names AI. Matches are
saved even after the state's own feed or fiscal year rolls past them. Before anything joins the
record above, the full source is read and the plain English summary is checked against it.
The last sweep ran on {esc(sweep_day)}.{cb_line}</p>
<p class="prose" data-reveal>The data behind this page is public at
<a class="proselink" href="../agency-ai.json">agency-ai.json</a>.</p>
<div class="ctarow" data-reveal><a class="cta ghost" href="../docket/">THE AI INFRASTRUCTURE DOCKET</a></div>"""
    org = {"@type": "Organization", "@id": f"{site_url}/#org",
           "name": "Alaska AI", "url": f"{site_url}/"}
    ld = {
        "@context": "https://schema.org", "@type": "Dataset",
        "name": "Alaska Agency AI Tracker",
        "description": "How Alaska state agencies buy and use AI, checked daily against official records.",
        "url": f"{site_url}/agency-ai/", "dateModified": today.isoformat(),
        "spatialCoverage": "Alaska, United States", "isAccessibleForFree": True,
        # Search Console (Dec 1) flagged this Dataset for a missing creator and
        # license. Same typed org pointer and licence as site_build's datasets.
        "creator": org, "publisher": org, "license": DATA_LICENSE,
        "distribution": [{"@type": "DataDownload", "encodingFormat": "application/json",
                          "contentUrl": f"{site_url}/agency-ai.json"}],
    }
    return page("Alaska Agencies and AI - What the State Buys and Uses",
                "How Alaska state agencies buy and use AI. Contracts, pilots, policies and "
                "payments, read daily from the state's own records.",
                body, "../", "agencies", today, site_url, "agency-ai/", ld=ld,
                crumbs=[("Alaska AI", ""), ("Agencies and AI", "agency-ai/")])

def record_page(today, site_url, rec, queue, page, esc, house):
    prefix = "../../"
    rows, total = spending(rec, queue.get("payments", []))
    canonical = f"{site_url}/agency-ai/{rec['id']}/"
    pay_block = ""
    if rec.get("payment_match"):
        lines = "".join(
            f'<li><p><strong>{esc(fmt_date(p["date"]))}</strong> {esc(money(p["amount"]))} to '
            f'{esc(house(p["vendor"]))}, &quot;{esc(house(p["description"]))}&quot;</p></li>'
            for p in rows)
        pay_block = (f'<h2 data-reveal>Payments in the state checkbook</h2>'
                     f'<p class="sub" data-reveal>{len(rows)} '
                     f'{"payment" if len(rows) == 1 else "payments"} totaling '
                     f'{esc(money(total))}, recomputed from '
                     f'<a class="proselink" href="{CHECKBOOK_DATA}" rel="noopener">Checkbook Alaska</a> '
                     f'on every update.</p><ol class="claims" data-reveal>{lines}</ol>')
    detail = "".join(f'<p class="prose" data-reveal>{esc(house(p))}</p>'
                     for p in rec.get("detail", []))
    hist = "".join(f'<li><p><strong>{esc(h["date"])}</strong> {esc(house(h["note"]))}</p></li>'
                   for h in rec.get("history", []))
    dates = _dates(rec, esc, house)
    told = stories_by_record().get(rec["id"], [])
    # A Dispatch video or a carousel that told this record without a ledger
    # entry still counts, so the page says so (scripts/coverage.py).
    told_urls = {f"{site_url}/{story_href(st, '')}" for st in told}
    also = "".join(
        f'<li><p><a class="proselink" href="{esc(h["url"])}">{esc(house(h["title"]) or "a story")}'
        f'</a></p><div class="cmeta"><span class="d">{esc(fmt_date(h["date"]))} &middot; '
        f'{esc(h.get("format", "story")).upper()}</span></div></li>'
        for h in cov_hits(f"record:{rec['id']}") if h.get("url") and h["url"] not in told_urls)
    story_block = (f'<h2 data-reveal>The story</h2><ol class="claims" data-reveal>'
                   f'{_story_list(told, prefix, esc, house)}{also}</ol>') if (told or also) else ""
    body = f"""<div class="hero" style="min-height:auto;padding-top:9vh">
<div class="top">
  <span class="chip kind">{esc(KINDS[rec["kind"]]).upper()}</span>
  <span class="chip">{STATUS_LABEL[rec["status"]]}</span>
</div>
<h1 style="font-size:clamp(30px,4.4vw,52px);margin-top:14px">{esc(house(rec["title"]))}</h1>
<p class="tag">{esc(house(rec["summary"]))}</p>
<div class="who">{esc(house(rec["agency"])).upper()}{(" &middot; " + esc(house(rec["division"])).upper()) if rec.get("division") else ""}</div>
</div>
{story_block}
{detail}
{pay_block}
{('<h2 data-reveal>Key dates</h2><ol class="claims" data-reveal>' + dates + '</ol>') if dates else ''}
<h2 data-reveal>Sources</h2>
<p class="sub" data-reveal>Every document a fact on this page was checked against.</p>
<ol class="claims" data-reveal>{_srcs(rec, esc, house)}</ol>
<h2 data-reveal>How this record moved</h2>
<ol class="claims" data-reveal>{hist}</ol>
<h2 data-reveal>Cite this</h2>
<p class="prose" data-reveal>Alaska AI, {esc(house(rec["title"]))}. Tracked since
{esc(fmt_date(rec["first_seen"]))}, last checked {esc(fmt_date(rec["last_updated"]))}.
<a class="proselink" href="{canonical}">{canonical}</a></p>
<div class="ctarow" data-reveal><a class="cta ghost" href="{prefix}agency-ai/">EVERY AGENCY AI RECORD</a></div>"""
    ld = {
        "@context": "https://schema.org", "@type": "Report",
        "headline": house(rec["title"]), "description": house(rec["summary"]),
        "url": canonical, "datePublished": rec["first_seen"],
        "dateModified": rec["last_updated"], "inLanguage": "en-US",
        "about": {"@type": "GovernmentOrganization", "name": house(rec["agency"])},
        "citation": [{"@type": "CreativeWork", "name": house(s.get("outlet")) or "source",
                      "url": s["url"]} for s in rec.get("sources", [])],
    }
    desc = f"{house(rec['title'])}. {house(rec['summary'])}"[:155]
    return page(f"{house(rec['title'])} - Alaska Agencies and AI", desc, body, prefix,
                "agencies", today, site_url, f"agency-ai/{rec['id']}/", ld=ld,
                crumbs=[("Alaska AI", ""), ("Agencies and AI", "agency-ai/"),
                        (house(rec["title"]), f"agency-ai/{rec['id']}/")])

def pages(today, site_url, page, esc, house, fail, join=""):
    # join is site_build.telegram_join_html(), the Telegram join line that closes every article
    # (owner, December 6th, 2026). Passed in because this module cannot import site_build.
    record = load(RECORD, {"records": []})
    queue = load(QUEUE, {})
    errs = validate(record)
    if errs:
        fail("ledger/agency_ai.json is malformed. " + "; ".join(errs[:8]))
    out = {"agency-ai/index.html": index_page(today, site_url, record, queue, page, esc, house)}
    for rec in record.get("records", []):
        out[f"agency-ai/{rec['id']}/index.html"] = record_page(
            today, site_url, rec, queue, page, esc, house)
    by_id = {r["id"]: r for r in record.get("records", [])}
    for st in lane_stories():
        out[f"agency-ai/stories/{st['edition_id']}/index.html"] = story_page(
            today, site_url, st, by_id.get(st.get("record_id")), queue, page, esc, house, join)
    feed = json.dumps(dataset(today, site_url, record, queue), indent=2)
    return out, feed, record.get("records", [])

if __name__ == "__main__":
    import sys
    errs = validate(load(RECORD, {"records": []}))
    print("\n".join(errs) or "agency_ai.json valid")
    sys.exit(1 if errs else 0)
