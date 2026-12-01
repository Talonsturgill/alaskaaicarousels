#!/usr/bin/env python3
"""Agency AI watch. How Alaska state agencies buy and use AI, read daily from
the state's own records.

WHAT PROBLEM THIS SOLVES. The docket follows AI infrastructure, the land, the
power and the votes. Nothing here was following the other half of the beat,
which is the state itself buying AI: a chatbot on myAlaska, an RFP that asks
vendors to automate Medicaid service authorizations, a Copilot licence. Those
show up first in two places the state publishes for free, and nobody else
reads either one on a schedule.

  Online Public Notices   every RFP, RFI, intent to award and board notice
                          the executive branch posts. An RSS feed of the
                          newest hundred, a detail page per notice, and the
                          solicitation itself as a PDF attachment.

  Checkbook Alaska        line level state payments on the Socrata platform
                          (dataset qdjq-crxc). Vendor, department, amount and
                          the agency's own description of what was bought.

THIS FILE NEVER WRITES THE PUBLISHED RECORD. It writes ledger/agency_watch.json
and nothing else. The verified record is ledger/agency_ai.json, and only the
routine's verification phase or a person edits that, after reading the source.
What the site shows from this file is limited to facts copied from an official
record (a notice's own title and department, a payment's own amount and
description), each linked to that record and labeled as not yet reviewed.

WHY THIS FILE KEEPS HISTORY when docket_watch.py deliberately does not. The
two sources here forget. The RSS feed holds only the newest hundred notices and
the checkbook dataset holds only the current fiscal year, so a match not kept
the day it was seen is gone. Matches are therefore cumulative and keyed by the
source's own id. What is never carried forward is a fetch result: a failed
source is recorded as failed for that run.

BE GENTLE WITH THE NOTICE SITE. It sits behind bot protection that answers a
burst with 403. The RSS feed is one request. Detail pages are fetched only for
new notices that are procurement or already mention AI, spaced out, and the
first 403 ends that part of the run rather than retrying into the wall.
"""

import argparse
import hashlib
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta, timezone

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.path.join(REPO, "ledger", "agency_watch.json")
RECORD = os.path.join(REPO, "ledger", "agency_ai.json")

UA = "AlaskaAI-AgencyWatch/1.0 (+https://alaskaaihq.com; docket@alaskaaihq.com)"
TIMEOUT = 45
RETRY_WAITS = (2, 5)

OPN = "https://aws.state.ak.us/OnlinePublicNotices"
OPN_RSS = OPN + "/Feeds/RSS.aspx"
OPN_VIEW = OPN + "/Notices/View.aspx?id={}"
OPN_ATTACH = OPN + "/Notices/Attachment.aspx?id={}"
OPN_NS = "{http://notice.alaska.gov/}"

SODA_DOMAIN = "https://stateofalaska.data.socrata.com"
SODA_DATASET = "qdjq-crxc"
SODA_ROWS = f"{SODA_DOMAIN}/resource/{SODA_DATASET}.json"
SODA_META = f"{SODA_DOMAIN}/api/views/{SODA_DATASET}.json"
CHECKBOOK_PAGE = "https://checkbook.alaska.gov/"

# Per run limits. Several runs a day, so these are small on purpose.
MAX_VIEWS = 25          # notice detail pages
MAX_ATTACHMENTS = 16    # solicitation PDFs
MAX_PDF_BYTES = 15_000_000
MAX_PDF_PAGES = 80
SPACING = 1.5           # seconds between notice site requests
KEEP_CHECKED = 4000     # notice ids remembered as already read
KEEP_PENDING = 300      # notices still waiting for their detail page

# ---------------------------------------------------------------- classifier
#
# STRONG means the source itself says AI in words a reader would recognise.
# WEAK means automation that is often AI and often is not (OCR, transcription,
# robotic process automation). Weak hits go to the routine's queue and never
# onto the public list by themselves. A false positive costs a reviewer a
# glance. A false negative costs the story, so the strong list errs wide and
# the public list is still only facts copied from the record.

STRONG_TERMS = [
    ("artificial intelligence", r"artificial[\s-]+intelligen\w*"),
    ("machine learning", r"machine[\s-]+learning"),
    ("generative AI", r"generative\s+(?:ai|a\.i\.|artificial|model|tools?)"),
    ("agentic", r"\bagentic\b"),
    ("chatbot", r"\bchat[\s-]?bots?\b"),
    ("large language model", r"large[\s-]+language[\s-]+models?"),
    ("LLM", r"(?-i:\bLLMs?\b)"),
    ("Copilot", r"\bco-?pilot\b"),
    ("ChatGPT", r"\bchat\s?gpt\b"),
    ("OpenAI", r"\bopen\s?ai\b"),
    ("Anthropic", r"\banthropic\b"),
    ("computer vision", r"computer[\s-]+vision"),
    ("natural language processing", r"natural[\s-]+language[\s-]+processing"),
    ("neural network", r"neural[\s-]+net\w*"),
    ("deep learning", r"deep[\s-]+learning"),
    ("facial recognition", r"facial[\s-]+recognition"),
    ("predictive model", r"predictive\s+(?:model\w*|analytic\w*)"),
    ("intelligent automation", r"intelligent\s+(?:automation|document\s+processing)"),
    ("Palantir", r"\bpalantir\b"),
    ("C3 AI", r"\bc3\.?\s?ai\b"),
    # Upper case only, so Ai as a name or "said" in a run of caps text is not
    # read as the initials. The lookarounds keep NIKOLAI-, TAIL and AIR out.
    ("AI", r"(?-i:(?<![A-Za-z0-9])(?:AI|A\.I\.)(?![A-Za-z0-9]))"),
]
WEAK_TERMS = [
    ("automated decisioning", r"automat\w*\s+decision\w*"),
    ("robotic process automation", r"robotic\s+process\s+automation|\bRPA\b"),
    ("optical character recognition", r"optical\s+character\s+recognition|(?-i:\bOCR\b)"),
    ("speech to text", r"speech[\s-]+to[\s-]+text|speech\s+recognition|voice\s+recognition"),
    ("automated license plate reader", r"license\s+plate\s+read\w*|(?-i:\bALPR\b)"),
    ("UiPath", r"\buipath\b"),
    ("Automation Anywhere", r"automation\s+anywhere"),
]
_STRONG = [(lab, re.compile(rx, re.I)) for lab, rx in STRONG_TERMS]
_WEAK = [(lab, re.compile(rx, re.I)) for lab, rx in WEAK_TERMS]


def classify(text):
    """(tier, terms, first_match_offset). tier is strong, weak or None."""
    text = text or ""
    strong, weak, first = [], [], None
    for lab, rx in _STRONG:
        m = rx.search(text)
        if m:
            strong.append(lab)
            first = m.start() if first is None else min(first, m.start())
    for lab, rx in _WEAK:
        m = rx.search(text)
        if m:
            weak.append(lab)
            if not strong:
                first = m.start() if first is None else min(first, m.start())
    if strong:
        return "strong", strong + weak, first
    if weak:
        return "weak", weak, first
    return None, [], None


def excerpt(text, at, width=220):
    """The source's own words around the first match, for the reviewer.
    Callers collapse whitespace before classifying, so the offset holds."""
    if at is None:
        return ""
    text = text or ""
    lo = max(0, min(at, len(text)) - width // 2)
    snip = text[lo:lo + width]
    return ("..." if lo else "") + snip + ("..." if lo + width < len(text) else "")


# ---------------------------------------------------------------- fetching

def _transient(e):
    if isinstance(e, urllib.error.HTTPError):
        return e.code in (408, 425, 429, 500, 502, 503, 504)
    return isinstance(e, (urllib.error.URLError, TimeoutError, OSError))


def _read(url, limit=None):
    req = urllib.request.Request(url, headers={"User-Agent": UA,
                                               "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return r.read(limit) if limit else r.read()


def fetch(url, sleep=time.sleep, limit=None):
    last = None
    for wait in (0,) + RETRY_WAITS:
        if wait:
            sleep(wait)
        try:
            return _read(url, limit) if limit else _read(url)
        except Exception as e:  # noqa: BLE001
            if not _transient(e):
                raise
            last = e
    raise last


def _err(e):
    if isinstance(e, urllib.error.HTTPError):
        return f"HTTP {e.code}"
    return f"{type(e).__name__}: {e}"[:200]


# ---------------------------------------------------------------- notices

def parse_rss(xml_bytes):
    root = ET.fromstring(xml_bytes)
    items = []
    for it in root.iter("item"):
        def t(tag):
            el = it.find(tag)
            return (el.text or "").strip() if el is not None else ""
        link = t("link") or t("guid")
        m = re.search(r"(\d{5,})\s*$", link)
        if not m:
            continue
        items.append({
            "id": int(m.group(1)),
            "title": t("title"),
            "category": t("category"),
            "published": _rss_date(t("pubDate")),
            "event_date": t(OPN_NS + "eventDate"),
            "description": re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t("description"))).strip(),
        })
    return items


def _rss_date(s):
    for fmt in ("%a, %d %b %Y %H:%M:%S %Z", "%a, %d %b %Y %H:%M:%S %z",
                "%a, %d %b %Y %H:%M:%S"):
        try:
            return datetime.strptime(s.strip(), fmt).date().isoformat()
        except ValueError:
            pass
    return s.strip()


def _span(html, sid):
    m = re.search(r'id="contentMain_%s"[^>]*>(.*?)</span>' % sid, html, re.S)
    if not m:
        return ""
    txt = re.sub(r"<br\s*/?>", "\n", m.group(1), flags=re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    import html as _h
    return re.sub(r"[ \t\r\f\v]+", " ", _h.unescape(txt)).strip()


def _us_date(s):
    m = re.search(r"(\d{1,2})/(\d{1,2})/(\d{4})", s or "")
    if not m:
        return ""
    return date(int(m.group(3)), int(m.group(1)), int(m.group(2))).isoformat()


def parse_view(html):
    """A notice detail page, or None when the id has no notice behind it."""
    title = _span(html, "lblTitle")
    if not title:
        return None
    return {
        "title": title,
        "body": _span(html, "lblBody"),
        "department": _span(html, "lblDepartment"),
        "category": _span(html, "lblCategory"),
        "subcategory": _span(html, "lblSubCategory"),
        "project": _span(html, "lblProjectNumber"),
        "published": _us_date(_span(html, "lblPublishDate")),
        "archive": _us_date(_span(html, "lblArchiveDate")),
        "attachments": sorted({int(a) for a in re.findall(r'Attachment\.aspx\?id=(\d+)', html)}),
    }


def pdf_text(data):
    """Text of a PDF, or None when this box can't read one. Lazy import, so
    the self test and a runner without pdfminer still work."""
    try:
        from pdfminer.high_level import extract_text
    except ImportError:
        return None
    try:
        return extract_text(io.BytesIO(data), maxpages=MAX_PDF_PAGES)
    except Exception:  # noqa: BLE001
        return ""


def sweep_notices(prev, today, out, sleep=time.sleep):
    notices = {n["id"]: n for n in prev.get("notices", [])}
    checked = set(prev.get("checked_ids", []))
    # Notices the feed showed but the site wouldn't open yet. Kept with what
    # the feed said about them, so a notice that scrolls out of the newest
    # hundred before the site lets us in is still read later, and the
    # routine can read it itself in the meantime.
    pending = {p["id"]: p for p in prev.get("pending", []) if p["id"] not in checked}

    def finish():
        out["notices"] = sorted(notices.values(), key=lambda n: -n["id"])
        out["checked_ids"] = sorted(checked, reverse=True)[:KEEP_CHECKED]
        out["pending"] = sorted((p for p in pending.values() if p["id"] not in checked),
                                key=lambda p: -p["id"])[:KEEP_PENDING]
    try:
        items = parse_rss(fetch(OPN_RSS, sleep=sleep))
    except Exception as e:  # noqa: BLE001
        out["failed"].append({"source": "opn-rss", "error": _err(e)})
        finish()
        return
    out["sources"]["opn_rss"] = {"ok": True, "items": len(items),
                                 "newest_id": max((i["id"] for i in items), default=None)}

    # What deserves a detail page. A procurement notice always, because the
    # RSS description is cut short and the solicitation is where the AI
    # language lives. Anything else only if its own title or summary already
    # says AI.
    for it in items:
        if it["id"] in checked or it["id"] in pending:
            continue
        tier, terms, _ = classify(it["title"] + " " + it["description"])
        if it["category"] == "Procurement" or tier:
            pending[it["id"]] = dict(it, feed_tier=tier, feed_terms=terms,
                                     queued=today.isoformat())
        else:
            checked.add(it["id"])

    views = atts = 0
    blocked = att_blocked = False
    for it in sorted(pending.values(), key=lambda i: -i["id"]):
        if views >= MAX_VIEWS or blocked:
            break
        # Once the PDFs are spent, a procurement notice would only be viewed
        # and put back. Leave it for the next run and keep the views for
        # notices that can be finished today.
        if it.get("category") == "Procurement" and (atts >= MAX_ATTACHMENTS or att_blocked):
            continue
        if views:
            sleep(SPACING)
        views += 1
        try:
            v = parse_view(fetch(OPN_VIEW.format(it["id"]), sleep=sleep).decode("utf-8", "replace"))
        except urllib.error.HTTPError as e:
            out["failed"].append({"source": "opn-view", "id": it["id"], "error": _err(e)})
            if e.code == 403:
                blocked = True
            continue
        except Exception as e:  # noqa: BLE001
            out["failed"].append({"source": "opn-view", "id": it["id"], "error": _err(e)})
            continue
        if v is None:
            checked.add(it["id"])
            continue
        unread = False
        text = " ".join(" ".join([v["title"], v["body"]]).split())
        tier, terms, at = classify(text)
        where, snip = "notice", excerpt(text, at)
        # The solicitation itself, for procurement only.
        if v["category"] == "Procurement":
            for aid in v["attachments"][:3]:
                if atts >= MAX_ATTACHMENTS or att_blocked:
                    unread = True
                    break
                atts += 1
                sleep(SPACING)
                try:
                    data = fetch(OPN_ATTACH.format(aid), sleep=sleep, limit=MAX_PDF_BYTES)
                except urllib.error.HTTPError as e:
                    out["failed"].append({"source": "opn-attachment", "id": aid, "error": _err(e)})
                    att_blocked = att_blocked or e.code == 403
                    unread = True
                    continue
                except Exception as e:  # noqa: BLE001
                    out["failed"].append({"source": "opn-attachment", "id": aid, "error": _err(e)})
                    unread = True
                    continue
                if not data.startswith(b"%PDF"):
                    continue
                txt = pdf_text(data)
                if txt is None:
                    out["failed"].append({"source": "opn-attachment", "id": aid,
                                          "error": "pdfminer.six not installed"})
                    unread = True
                    continue
                txt = " ".join(txt.split())
                at_tier, at_terms, at_at = classify(txt)
                if at_tier and (tier is None or (tier == "weak" and at_tier == "strong")):
                    tier, where, snip = at_tier, f"attachment {aid}", excerpt(txt, at_at)
                terms = sorted(set(terms) | set(at_terms))
        # A solicitation the site wouldn't hand over stays pending, unless the
        # notice already says AI on its own, in which case it is recorded now
        # and the PDF is read on a later run.
        if not unread or tier:
            checked.add(it["id"])
        if not tier:
            continue
        old = notices.get(it["id"], {})
        notices[it["id"]] = {
            "id": it["id"],
            "url": f"http://notice.alaska.gov/{it['id']}",
            "title": v["title"],
            "department": v["department"],
            "category": v["category"],
            "subcategory": v["subcategory"],
            "project": v["project"],
            "published": v["published"] or it["published"],
            "archive": v["archive"],
            "attachments": v["attachments"],
            "tier": tier,
            "terms": terms,
            "found_in": where,
            "excerpt": snip,
            "first_seen": old.get("first_seen", today.isoformat()),
        }
    out["sources"]["opn_view"] = {"fetched": views, "attachments": atts,
                                  "blocked": blocked, "attachments_blocked": att_blocked}
    finish()
    out["sources"]["opn_pending"] = len(out["pending"])


# ---------------------------------------------------------------- payments

# What the checkbook query asks Socrata for. Wide and cheap; classify() does
# the real deciding with word boundaries Socrata's LIKE can't express.
DESC_LIKES = ["% AI %", "AI %", "% AI", "%(AI)%", "% AI/%", "%/AI %", "% AI-%",
              "%A.I.%", "%ARTIFICIAL%", "%MACHINE LEARN%", "%CHATBOT%",
              "%CHAT BOT%", "%COPILOT%", "%CO-PILOT%", "%CHATGPT%", "%OPENAI%",
              "%GENERATIVE%", "%LLM%", "%LANGUAGE MODEL%", "%COMPUTER VISION%",
              "%NEURAL%", "%DEEP LEARN%", "%AGENTIC%", "%PREDICTIVE%",
              "%FACIAL RECOG%", "%SPEECH TO TEXT%",
              "%ROBOTIC PROCESS%", "%LICENSE PLATE READ%"]
VENDOR_LIKES = ["%OPENAI%", "%ANTHROPIC%", "%PALANTIR%", "%C3 AI%", "%C3.AI%",
                "%SCALE AI%", "%DATAROBOT%", "%UIPATH%", "%AUTOMATION ANYWHERE%",
                "%OTTER.AI%", "%GRAMMARLY%", "%COHERE%", "% AI INC%", "% AI LLC%",
                "% AI, %"]


def soql_where(since):
    def q(s):
        return "'" + s.replace("'", "''") + "'"
    ors = [f"upper(description) like {q(p)}" for p in DESC_LIKES]
    ors += [f"upper(expense_description) like {q(p)}" for p in DESC_LIKES[8:]]
    ors += [f"upper(vendor_name) like {q(p)}" for p in VENDOR_LIKES]
    return f"transaction_date >= '{since}T00:00:00' AND ({' OR '.join(ors)})"


def payment_key(row):
    raw = "|".join(str(row.get(k, "")) for k in
                   ("transaction", "check_number", "transaction_date", "amount",
                    "vendor_name", "description", "dept", "invoice_number"))
    return hashlib.sha1(raw.encode()).hexdigest()[:16]


def sweep_payments(prev, today, out, sleep=time.sleep):
    payments = {p["key"]: p for p in prev.get("payments", [])}
    try:
        meta = json.loads(fetch(SODA_META, sleep=sleep))
        upd = meta.get("rowsUpdatedAt")
        if upd:
            out["sources"]["checkbook_rows_updated"] = datetime.fromtimestamp(
                int(upd), timezone.utc).date().isoformat()
    except Exception as e:  # noqa: BLE001
        out["failed"].append({"source": "checkbook-meta", "error": _err(e)})
    since = (today - timedelta(days=500)).isoformat()
    rows, offset = [], 0
    try:
        while True:
            qs = urllib.parse.urlencode({
                "$where": soql_where(since),
                "$order": "transaction_date DESC",
                "$limit": 2000, "$offset": offset})
            page = json.loads(fetch(f"{SODA_ROWS}?{qs}", sleep=sleep))
            rows += page
            if len(page) < 2000 or offset > 20000:
                break
            offset += 2000
    except Exception as e:  # noqa: BLE001
        out["failed"].append({"source": "checkbook", "error": _err(e)})
        out["payments"] = sorted(payments.values(), key=lambda p: (p["date"], p["key"]), reverse=True)
        return
    kept = 0
    for r in rows:
        text = " ".join(str(r.get(k) or "") for k in ("description", "vendor_name", "alias_dba"))
        tier, terms, _ = classify(text)
        if not tier:
            continue
        key = payment_key(r)
        old = payments.get(key, {})
        try:
            amount = round(float(r.get("amount") or 0), 2)
        except ValueError:
            continue
        payments[key] = {
            "key": key,
            "date": (r.get("transaction_date") or "")[:10],
            "fy": r.get("fy", ""),
            "department": r.get("department_name", ""),
            "division": r.get("division_name", ""),
            "vendor": (r.get("vendor_name") or "").strip(),
            "description": " ".join((r.get("description") or "").split()),
            "expense_type": r.get("expense_type", ""),
            "amount": amount,
            "tier": tier,
            "terms": terms,
            "first_seen": old.get("first_seen", today.isoformat()),
        }
        kept += 1
    out["sources"]["checkbook"] = {"ok": True, "rows_scanned": len(rows), "matched": kept}
    out["payments"] = sorted(payments.values(), key=lambda p: (p["date"], p["key"]), reverse=True)


# ---------------------------------------------------------------- candidates

def load_record(path=RECORD):
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, ValueError):
        return {"records": []}


def payment_matches(rule, p):
    """A record's standing rule for which checkbook lines belong to it."""
    if not rule:
        return False
    for field, want in (("vendor", rule.get("vendor")), ("department", rule.get("department"))):
        if want and want.lower() not in (p.get(field) or "").lower():
            return False
    need = rule.get("description_contains")
    if need and need.lower() not in (p.get("description") or "").lower():
        return False
    return bool(rule.get("vendor") or need)


def candidates(out, record):
    recs = record.get("records", [])
    have_notices = {n for r in recs for n in r.get("notice_ids", [])}
    rules = [r.get("payment_match") for r in recs if r.get("payment_match")]
    ignored = set(record.get("not_ai", {}).get("notices", []))
    ignored_pay = set(record.get("not_ai", {}).get("payments", []))
    not_rules = record.get("not_ai", {}).get("payment_rules", [])
    cands = []
    for n in out["notices"]:
        if n["id"] in have_notices or n["id"] in ignored:
            continue
        cands.append({"type": "notice", "id": n["id"], "tier": n["tier"],
                      "title": n["title"], "department": n["department"],
                      "url": n["url"], "terms": n["terms"],
                      "first_seen": n["first_seen"]})
    for p in out.get("pending", []):
        if p["id"] in ignored or p["id"] in have_notices:
            continue
        cands.append({"type": "unread_notice", "id": p["id"], "tier": p.get("feed_tier") or "unread",
                      "title": p["title"], "category": p["category"],
                      "url": f"http://notice.alaska.gov/{p['id']}",
                      "terms": p.get("feed_terms") or [], "first_seen": p.get("queued")})
    groups = {}
    for p in out["payments"]:
        if (p["key"] in ignored_pay or any(payment_matches(rule, p) for rule in rules)
                or any(payment_matches(rule, p) for rule in not_rules)):
            continue
        g = groups.setdefault((p["vendor"], p["department"], p["description"]),
                              {"type": "payments", "tier": p["tier"], "vendor": p["vendor"],
                               "department": p["department"], "description": p["description"],
                               "count": 0, "total": 0.0, "first": p["date"], "last": p["date"],
                               "keys": [], "terms": p["terms"], "first_seen": p["first_seen"]})
        g["count"] += 1
        g["total"] = round(g["total"] + p["amount"], 2)
        g["first"], g["last"] = min(g["first"], p["date"]), max(g["last"], p["date"])
        g["keys"].append(p["key"])
        g["first_seen"] = min(g["first_seen"], p["first_seen"])
    cands += sorted(groups.values(), key=lambda g: -g["total"])
    return cands


def build(today=None, prev=None, record=None, sleep=time.sleep):
    today = today or datetime.now(timezone(timedelta(hours=-9))).date()
    prev = prev if prev is not None else load_record(QUEUE)
    record = record if record is not None else load_record(RECORD)
    out = {
        "generated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "for_date": today.isoformat(),
        "sources": {},
        "failed": [],
    }
    sweep_notices(prev, today, out, sleep=sleep)
    sweep_payments(prev, today, out, sleep=sleep)
    out["candidates"] = candidates(out, record)
    out["counted"] = {
        "notices": len(out["notices"]),
        "payments": len(out["payments"]),
        "candidates": len(out["candidates"]),
        "strong_candidates": sum(1 for c in out["candidates"] if c["tier"] == "strong"),
        "unread_notices": len(out.get("pending", [])),
    }
    return out


# ---------------------------------------------------------------- self test

FIXTURE_RSS = """<?xml version="1.0" encoding="utf-8"?><rss version="2.0" xmlns:opn="http://notice.alaska.gov/"><channel><title>Alaska Online Public Notices</title>
<item><title>RFI 02-999-27 Agentic AI for permits</title><link>http://notice.alaska.gov/300003</link><guid>http://notice.alaska.gov/300003</guid><category>Procurement</category><pubDate>Mon, 30 Nov 2026 09:00:00 GMT</pubDate><description><![CDATA[The Department seeks information......]]></description></item>
<item><title>RFP 2027-0100-0001 Snow removal, Fairbanks</title><link>http://notice.alaska.gov/300002</link><guid>http://notice.alaska.gov/300002</guid><category>Procurement</category><pubDate>Mon, 30 Nov 2026 08:00:00 GMT</pubDate><description><![CDATA[Snow removal services......]]></description></item>
<item><title>Board of Fisheries meeting</title><link>http://notice.alaska.gov/300001</link><guid>http://notice.alaska.gov/300001</guid><category>Boards and Commissions</category><pubDate>Mon, 30 Nov 2026 07:00:00 GMT</pubDate><description><![CDATA[The board will meet......]]></description></item>
<item><title>Regulation notice on AI use in hiring</title><link>http://notice.alaska.gov/299999</link><guid>http://notice.alaska.gov/299999</guid><category>Regulations</category><pubDate>Sun, 29 Nov 2026 07:00:00 GMT</pubDate><description><![CDATA[Proposed changes......]]></description></item>
<item><title>RFP 2027-0200-0002 Records scanning</title><link>http://notice.alaska.gov/299998</link><guid>http://notice.alaska.gov/299998</guid><category>Procurement</category><pubDate>Sun, 29 Nov 2026 06:00:00 GMT</pubDate><description><![CDATA[Scanning......]]></description></item>
</channel></rss>"""


def _view(title, body, dept="Administration", cat="Procurement", atts=()):
    a = "".join(f'<a href="Attachment.aspx?id={x}">file</a>' for x in atts)
    return (f'<span id="contentMain_lblTitle">{title}</span>'
            f'<span id="contentMain_lblBody">{body}</span>'
            f'<span id="contentMain_lblDepartment">{dept}</span>'
            f'<span id="contentMain_lblCategory">{cat}</span>'
            f'<span id="contentMain_lblSubCategory">Request for Information</span>'
            f'<span id="contentMain_lblPublishDate">11/30/2026</span>'
            f'<span id="contentMain_lblArchiveDate">12/30/2026</span>{a}')


FIXTURE_VIEWS = {
    300003: _view("RFI 02-999-27 Agentic AI for permits",
                  "The State seeks agentic AI modules for permit intake.", atts=(9001,)),
    300002: _view("RFP 2027-0100-0001 Snow removal, Fairbanks", "Plow the lots.",
                  dept="Transportation and Public Facilities", atts=(9002,)),
    299999: _view("Regulation notice on AI use in hiring",
                  "Proposed rule on artificial intelligence in hiring.", cat="Regulations"),
    299998: _view("RFP 2027-0200-0002 Records scanning", "Scan paper records.",
                  dept="Health", atts=(9003,)),
}
FIXTURE_ROWS = [
    {"fy": "2026", "transaction_date": "2026-09-22T00:00:00.000", "department_name": "Department of Administration",
     "division_name": "Office of Information Technology", "vendor_name": "Carahsoft Technology Corporation",
     "description": "MyAlaska Support and AI Chatbot", "amount": "5511.16", "transaction": "T1", "check_number": "1"},
    {"fy": "2026", "transaction_date": "2026-08-11T00:00:00.000", "department_name": "Department of Transportation",
     "vendor_name": "City Of Nikolai", "description": "NIKOLAI-AIRPORT LEASE", "amount": "347.40",
     "transaction": "T2", "check_number": "2"},
    {"fy": "2026", "transaction_date": "2026-08-18T00:00:00.000", "department_name": "Department of Revenue",
     "vendor_name": "Scan Co", "description": "OCR conversion of files", "amount": "900", "transaction": "T3",
     "check_number": "3"},
]


def self_test():
    print("agency AI watch")
    ok = [True]

    def check(label, cond, detail=""):
        print(f"  {'PASS' if cond else 'FAIL'}  {label}{'  ' + detail if detail else ''}")
        if not cond:
            ok[0] = False

    print("the classifier reads AI the way a reader would")
    check("artificial intelligence is strong", classify("use of artificial intelligence")[0] == "strong")
    check("AI as initials is strong", classify("MyAlaska Support and AI Chatbot")[0] == "strong")
    check("the letters inside a place name are not", classify("NIKOLAI-AIRPORT LEASE")[0] is None)
    check("nor AIR, TAIL or a name", classify("AIR TAXI TAIL Ai Nguyen")[0] is None)
    check("lower case 'ai' in a word is not", classify("the main domain said")[0] is None)
    check("OCR alone is weak", classify("OCR conversion of files")[0] == "weak")
    check("a court reporter's transcript is not AI", classify("SOA V BAKER Transcription/Record")[0] is None)
    check("LLM only in capitals", classify("LLM services")[0] == "strong"
          and classify("Kellmer llm")[0] is None)

    global fetch
    real = fetch
    calls = []
    pdfs = {9001: b"%PDF-1.4 permits", 9002: b"%PDF-1.4 plows", 9003: b"%PDF-1.4 scanning"}

    def fake(url, sleep=None, limit=None):
        calls.append(url)
        if url == OPN_RSS:
            return FIXTURE_RSS.encode()
        m = re.search(r"View\.aspx\?id=(\d+)", url)
        if m:
            return FIXTURE_VIEWS.get(int(m.group(1)), "<html>empty</html>").encode()
        m = re.search(r"Attachment\.aspx\?id=(\d+)", url)
        if m:
            return pdfs[int(m.group(1))]
        if url == SODA_META:
            return json.dumps({"rowsUpdatedAt": 1794182400}).encode()
        if url.startswith(SODA_ROWS):
            return json.dumps(FIXTURE_ROWS).encode()
        raise urllib.error.HTTPError(url, 404, "nf", None, None)

    global pdf_text
    real_pdf = pdf_text
    pdf_text = lambda data: ("Section 4. The contractor may propose machine learning "
                             "to triage records.") if data.endswith(b"scanning") else "Plow."
    fetch = fake
    record = {"records": [{"id": "x", "notice_ids": [],
                           "payment_match": {"vendor": "Carahsoft",
                                             "description_contains": "AI Chatbot"}}]}
    try:
        out = build(date(2026, 11, 30), prev={}, record=record, sleep=lambda s: None)
    finally:
        fetch = real

    ids = {n["id"]: n for n in out["notices"]}
    print("public notices")
    check("an AI procurement notice is found from its own text", 300003 in ids, str(sorted(ids)))
    check("a non procurement notice that says AI is found", 299999 in ids)
    check("a board notice with no AI is never opened",
          not any("id=300001" in c for c in calls), str([c[-12:] for c in calls]))
    check("a procurement notice is read down to its solicitation",
          any("Attachment.aspx?id=9003" in c for c in calls))
    check("and an AI clause buried in the PDF is caught", ids.get(299998, {}).get("found_in") == "attachment 9003",
          str(ids.get(299998, {}).get("found_in")))
    check("snow removal stays out", 300002 not in ids)
    check("every id read is remembered so it is not read again",
          {300001, 300002, 300003, 299998, 299999} <= set(out["checked_ids"]))

    print("checkbook payments")
    keys = {p["vendor"]: p for p in out["payments"]}
    check("the chatbot payment is kept", "Carahsoft Technology Corporation" in keys)
    check("an airport lease in Nikolai is not", "City Of Nikolai" not in keys)
    check("OCR is kept as weak", keys.get("Scan Co", {}).get("tier") == "weak")
    check("a payment already on the record is not a candidate",
          not any(c.get("vendor", "").startswith("Carahsoft") for c in out["candidates"]))
    check("a new notice is a candidate", any(c.get("id") == 300003 for c in out["candidates"]))

    print("history survives a forgetful source")
    fetch = fake
    FIXTURE_ROWS_SAVE = list(FIXTURE_ROWS)
    FIXTURE_ROWS.clear()
    calls.clear()
    try:
        again = build(date(2026, 12, 1), prev=out, record=record, sleep=lambda s: None)
    finally:
        fetch = real
        FIXTURE_ROWS.extend(FIXTURE_ROWS_SAVE)
    check("a payment that rolled out of the dataset is still kept",
          any(p["vendor"].startswith("Carahsoft") for p in again["payments"]))
    check("and keeps the day it was first seen",
          next(p for p in again["payments"] if p["vendor"].startswith("Carahsoft"))["first_seen"] == "2026-11-30")
    check("no notice page is fetched twice", not any("View.aspx" in c for c in calls), str(calls))

    print("a bad day is recorded as a bad day")
    fetch = lambda url, sleep=None, limit=None: (_ for _ in ()).throw(urllib.error.URLError("down"))
    try:
        bad = build(date(2026, 12, 2), prev=out, record=record, sleep=lambda s: None)
    finally:
        fetch = real
    srcs = {f["source"] for f in bad["failed"]}
    check("each failed source is named", {"opn-rss", "checkbook"} <= srcs, str(srcs))
    check("and what was already found is not thrown away",
          len(bad["notices"]) == len(out["notices"]) and len(bad["payments"]) == len(out["payments"]))

    print("a 403 stops the notice site, it does not hammer it")
    hits = []

    def walled(url, sleep=None, limit=None):
        hits.append(url)
        if url == OPN_RSS:
            return FIXTURE_RSS.encode()
        if "View.aspx" in url:
            raise urllib.error.HTTPError(url, 403, "Forbidden", None, None)
        raise urllib.error.URLError("x")
    fetch = walled
    try:
        build(date(2026, 12, 3), prev={}, record=record, sleep=lambda s: None)
    finally:
        fetch = real
    check("one detail request then stop", sum("View.aspx" in h for h in hits) == 1, str(len(hits)))
    fetch = walled
    try:
        walled_out = build(date(2026, 12, 3), prev={}, record=record, sleep=lambda s: None)
    finally:
        fetch = real
    check("and every notice it couldn't open is kept to read later",
          {300003, 300002, 299999, 299998} <= {p["id"] for p in walled_out["pending"]},
          str([p["id"] for p in walled_out["pending"]]))
    check("which the routine sees as unread candidates",
          sum(c["type"] == "unread_notice" for c in walled_out["candidates"]) == 4)
    fetch = fake
    try:
        later = build(date(2026, 12, 4), prev=walled_out, record=record, sleep=lambda s: None)
    finally:
        fetch = real
    try:
        report(walled_out)
        report(out)
        printed = True
    except Exception as e:  # noqa: BLE001
        printed = repr(e)
    check("the run log prints every kind of candidate", printed is True, str(printed))
    check("once the site lets us in, the backlog is read and cleared",
          not later["pending"] and 300003 in {n["id"] for n in later["notices"]},
          str([p["id"] for p in later["pending"]]))

    pdf_text = real_pdf

    print("it can't touch the published record")
    whole = open(os.path.abspath(__file__)).read()
    src = whole.split("def self_test", 1)[0] + whole.split("\ndef main", 1)[1]
    writes = re.findall(r'open\(\s*([A-Za-z_]+)\s*,\s*["\']w', src)
    check("the only file it opens for writing is its own queue", writes == ["QUEUE"], str(writes))

    print()
    print("self-test clean" if ok[0] else "self-test FAILED")
    return 0 if ok[0] else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--write", action="store_true", help="write ledger/agency_watch.json")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    out = build()
    if args.write:
        with open(QUEUE, "w") as f:
            json.dump(out, f, indent=1)
            f.write("\n")
        print(f"wrote {QUEUE}")
    print(json.dumps(out["sources"]))
    print(f"{out['counted']}")
    for f in out["failed"][:20]:
        print(f"  FAILED {f}")
    report(out)
    # Informs a review, never gates a build. A partial day still exits 0 so
    # the commit of what was found is never skipped.
    return 0


def report(out):
    """The run log. Every candidate type has its own line, so a new type
    can't take the job down after the queue is written (2026-11-30, the
    first live sweep died here on an unread notice and never committed)."""
    for c in out["candidates"][:30]:
        if c["type"] == "notice":
            print(f"  NOTICE {c['tier']:<6} {c['id']} {c['department'][:30]:<30} {c['title'][:70]}")
        elif c["type"] == "unread_notice":
            print(f"  UNREAD {c['id']} {c.get('category', '')[:14]:<14} {c['title'][:70]}")
        else:
            print(f"  PAID   {c['tier']:<6} ${c['total']:>11,.2f} x{c['count']} {c['department'][:28]:<28} "
                  f"{c['vendor'][:30]:<30} {c['description'][:60]}")


if __name__ == "__main__":
    sys.exit(main())
