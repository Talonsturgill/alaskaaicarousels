#!/usr/bin/env python3
"""The Alaska AI bill tracker's collector. Every AI bill in the Legislature, daily.

WHAT THIS IS FOR. The docket tracks AI infrastructure DECISIONS, a lease or a
utility vote, and it carries two bills because those two are decisions about
data centers. Most AI legislation is not infrastructure at all: deepfakes in
elections, AI-made abuse images, how state agencies may use a model, who is
liable when a chatbot talks to a child. Nothing on this site tracked those,
and the Legislature itself publishes every one of them, with sponsor, status,
history and the bill text, through BASIS. This file reads BASIS every morning
and keeps a record of every bill that touches AI, so the site can publish a
page per bill and the daily posts can cover whatever moved.

ONE SOURCE, THE OFFICIAL ONE. Every field written here comes from the Alaska
Legislature's own BASIS service (www.akleg.gov/publicservice/basis) or the
bill text it serves (www.akleg.gov/basis/Bill/Plaintext). No news report, no
third party tracker. A plain English summary is not something a collector can
write, so it lives in a separate file (ledger/bill_summaries.json) written by
the daily routine against the bill text, and the page says which version of
the bill a summary describes.

HOW A BILL GETS ON THE LIST. Three tests, each recorded on the bill so a
reader can see why it is here:

  title     the short or long title names AI, a deepfake, synthetic media,
            an algorithmic or automated decision system, or a data center
  subject   one of the Legislature's own subject tags does the same
  text      the bill text itself uses one of the AI terms (counted from the
            Legislature's plain text, cached per version, so each version is
            read once and never again)

config/bill_tracker.json can add a bill the tests miss or drop one they catch
by mistake, and every such override carries a written reason.

A FAILED READ IS RECORDED AS A FAILED READ. When BASIS does not answer, the
record keeps the last good read, says when it was taken, and records no
movement for the day. A bill that did not visibly move is never reported as
having moved, and a read that failed is never dressed up as a quiet day.

THIS FILE NEVER WRITES THE DOCKET. It writes ledger/bills.json and
ledger/bill_text_scan.json and nothing else, and its self test asserts that.
"""

import argparse
import concurrent.futures as cf
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BILLS = os.path.join(REPO, "ledger", "bills.json")
SCAN = os.path.join(REPO, "ledger", "bill_text_scan.json")
CONFIG = os.path.join(REPO, "config", "bill_tracker.json")

BASIS = "https://www.akleg.gov/publicservice/basis"
TEXT = "https://www.akleg.gov/basis/Bill/Plaintext"
DETAIL = "https://www.akleg.gov/basis/Bill/Detail"
API_VERSION = "1.4"
UA = "AlaskaAI-BillTracker/1.0 (+https://alaskaaihq.com/bills/)"
TIMEOUT = 60
RETRY_WAITS = (3, 10, 30)
# The Legislature asks clients to be gentle, and 1.0 and 1.2 clients that ran
# many queries at once were reported to overwhelm it. Four at a time is well
# inside what its own public tester does.
CONCURRENCY = 2
# How long a movement stays "recent" on the record. The daily posts read the
# last two days; the page shows the last sixty.
MOVE_WINDOW_DAYS = 60

# ------------------------------------------------------------- the AI tests
#
# Precision over recall in the TITLE and SUBJECT tests, because those decide
# what a reader is told is an AI bill. The TEXT test is the recall: a privacy
# bill whose title never says AI but whose section 12 regulates automated
# profiling is caught there, and labelled as caught there.
AI_TERMS = re.compile(
    r"artificial[\s-]+intelligence|\bA\.?I\.?\b(?![\s-]*(?:R\b|RPORT|RCRAFT))"
    r"|deep[\s-]?fakes?|synthetic\s+(?:media|image|video|audio|voice|content)"
    r"|digitally\s+altered|generative\s+(?:AI|model|system)|machine[\s-]+learning"
    r"|large\s+language\s+model|neural\s+network|chat[\s-]?bots?"
    r"|automated\s+decision|algorithmic|algorithms?\b"
    r"|facial\s+recognition"
    # The Legislature's own short titles for the AI abuse image bills say
    # GENERATED and never AI, and the school deepfake bill says IMPERSONATION.
    r"|\bgenerated\s+(?:obscene|child|sexual|image|depiction)"
    r"|digital(?:ly)?\s+(?:impersonat|likeness|forger)|forged\s+digital", re.I)
INFRA_TERMS = re.compile(
    r"data[\s-]+cent(?:er|re)s?|large\s+energy\s+use\s+facilit|hyperscale"
    r"|high[\s-]+performance\s+comput", re.I)
# In a bill's body the bare letters AI turn up inside unrelated words in caps
# and in subsection labels, so the text test uses the spelled out terms only.
TEXT_TERMS = re.compile(
    r"artificial[\s-]+intelligence|deep[\s-]?fakes?"
    r"|synthetic\s+(?:media|image|video|audio|voice|content)"
    r"|generative\s+(?:artificial|AI|model|system)|machine[\s-]+learning"
    r"|large\s+language\s+model|chat[\s-]?bots?|automated\s+decision[\s-]+(?:system|making|tool)"
    r"|algorithmic\s+(?:discrimination|decision|system)|facial\s+recognition"
    r"|data\s+cent(?:er|re)s?", re.I)
# Two hits in the body before a bill qualifies on text alone. One stray
# definition copied from a model act is not a bill about AI.
TEXT_MIN_HITS = 2


def legislature_for(d):
    """The 34th Legislature is 2025 and 2026, and each one is two years."""
    return 34 + (d.year - 2025) // 2


# ------------------------------------------------------------- the network

def _read(url, headers=None):
    h = {"User-Agent": UA, "Accept": "application/json, text/plain, */*"}
    h.update(headers or {})
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return r.read().decode("utf-8", "replace")


def _transient(e):
    if isinstance(e, urllib.error.HTTPError):
        # 520 to 530 are the Cloudflare edge failing to reach the
        # Legislature's own server. 526 is what BASIS answered on November
        # 29th and 30th, 2026, and it came back on its own before.
        return e.code in (408, 425, 429, 500, 502, 503, 504) or 520 <= e.code <= 530
    return isinstance(e, (urllib.error.URLError, TimeoutError, OSError))


def fetch(url, headers=None, sleep=time.sleep):
    last = None
    for wait in (0,) + RETRY_WAITS:
        if wait:
            sleep(wait)
        try:
            return _read(url, headers)
        except Exception as e:  # noqa: BLE001 - re-raised below unless transient
            if not _transient(e):
                raise
            last = e
    raise last


class BasisFault(Exception):
    """BASIS answered, and the answer was an error, like a session that does
    not exist yet. That is information, not an outage."""


def _faults(body):
    out = re.findall(r'"Error"\s*:\s*\{\s*"Code"\s*:\s*"([^"]*)"\s*,\s*"Description"\s*:\s*"([^"]*)"', body)
    out += re.findall(r"<Error\b[^>]*>\s*<Code>([^<]*)</Code>\s*<Description>([^<]*)</Description>", body)
    return out


def basis(endpoint, session, query=None, rng=None):
    url = f"{BASIS}/{endpoint}?minifyresult=false&json=true&session={session}"
    headers = {"X-Alaska-Legislature-Basis-Version": API_VERSION}
    if query:
        headers["X-Alaska-Legislature-Basis-Query"] = query
    if rng:
        headers["X-Alaska-Query-ResultRange"] = rng
    body = fetch(url, headers)
    faults = _faults(body)
    if faults:
        raise BasisFault("; ".join(f"{c} {d}" for c, d in faults))
    try:
        data = json.loads(body)
    except json.JSONDecodeError as e:
        raise BasisFault(f"unreadable answer ({e.msg})") from e
    return (data or {}).get("Basis") or {}


def bill_text(session, number, version):
    """The Legislature's plain text of one version, line numbers removed."""
    m = re.match(r"([A-Z]{2,4})\s*0*(\d+)", number.upper())
    code = f"{m.group(1)}{m.group(2).zfill(4)}{version}"
    raw = fetch(f"{TEXT}/{session}?Hsid={code}")
    lines = []
    for line in raw.splitlines():
        line = re.sub(r"^\s*\d{1,3}\s", "", line).rstrip()
        if line.strip():
            lines.append(line.strip())
    return " ".join(lines)


# ------------------------------------------------------------- shaping

def norm_number(s):
    """'HB   16' and 'HB16' and 'hb 16' are all HB 16."""
    m = re.match(r"\s*([A-Za-z]{2,4})\s*0*(\d+)", s or "")
    return f"{m.group(1).upper()} {int(m.group(2))}" if m else (s or "").strip()


def slug(session, number):
    return f"{session}-{number.lower().replace(' ', '-')}"


def detail_url(session, number):
    prefix, n = number.split()
    # BASIS pads the root to the width it stores, eg "HB  16". The detail page
    # takes the unpadded form too, and the unpadded form is the one that
    # survives being copied out of a page.
    return f"{DETAIL}/{session}?Root={prefix}{n}"


def _member(sp):
    m = sp.get("SponsoringMember") or {}
    if m:
        chamber = "Representative" if m.get("Chamber") == "H" else "Senator"
        name = " ".join(x for x in (m.get("FirstName"), m.get("LastName")) if x)
        return {"name": name.strip(), "title": chamber, "party": (m.get("Party") or "").strip(),
                "district": (m.get("District") or "").strip(), "prime": bool(sp.get("isPrime"))}
    c = sp.get("SponsoringCommittee") or {}
    name = (c.get("Name") or sp.get("Requestor") or sp.get("Name") or "").strip()
    if name:
        return {"name": name.title(), "title": "Committee", "party": "", "district": "",
                "prime": bool(sp.get("isPrime"))}
    return None


def shape(session, b):
    """One BASIS bill, reduced to what the record publishes."""
    number = norm_number(b.get("BillNumber"))
    versions = []
    for v in b.get("Versions") or []:
        versions.append({
            "letter": (v.get("VersionLetter") or "").strip(),
            "name": (v.get("Name") or "").strip(),
            "title": (v.get("Title") or "").strip().strip('"').strip(),
            "introduced": (v.get("IntroDate") or "")[:10] or None,
            "passed_house": (v.get("PassedHouse") or "")[:10] or None,
            "passed_senate": (v.get("PassedSenate") or "")[:10] or None,
            "pdf": v.get("Url") or None,
        })
    versions.sort(key=lambda v: v["letter"])
    actions = []
    for a in b.get("Actions") or []:
        actions.append({
            "date": (a.get("JrnDate") or "")[:10],
            "chamber": (a.get("Chamber") or "").strip(),
            "text": " ".join((a.get("Text") or "").split()),
            "code": (a.get("Code") or "").strip(),
            "seq": (a.get("Seq") or "").strip(),
        })
    actions.sort(key=lambda a: (a["date"], a["seq"]))
    meetings = []
    for m in (b.get("Meetings") or []) + (b.get("AllMeetings") or []):
        when = (m.get("MeetingDate") or "")[:10]
        if not when:
            continue
        rec = {"date": when, "time": (m.get("MeetingTime") or "")[:5],
               "committee": (m.get("MeetingTitle") or m.get("MeetingSponsor") or "").strip(),
               "chamber": (m.get("Chamber") or "").strip(),
               "where": (m.get("Location") or "").strip(),
               "canceled": bool(m.get("MeetingCanceled")),
               "postponed": bool(m.get("MeetingPostponed")),
               "url": m.get("Url") or None}
        if rec not in meetings:
            meetings.append(rec)
    meetings.sort(key=lambda m: (m["date"], m["time"]))
    cc = b.get("CurrentCommittee") or {}
    sponsors = [s for s in (_member(sp) for sp in b.get("Sponsors") or []) if s]
    long_title = (b.get("FullTitle") or "").strip().strip('"').strip()
    if not long_title and versions:
        long_title = versions[-1]["title"]
    return {
        "id": slug(session, number),
        "session": int(session),
        "number": number,
        "name": (b.get("BillName") or "").strip() or number,
        "short_title": " ".join((b.get("ShortTitle") or "").split()),
        "long_title": long_title,
        "status": " ".join((b.get("StatusText") or "").split()),
        "status_code": (b.get("StatusCode") or "").strip(),
        "status_date": (b.get("StatusDate") or "")[:10] or None,
        "committee": ({"code": (cc.get("Code") or "").strip(),
                       "name": " ".join((cc.get("Name") or "").split()).title(),
                       "chamber": (cc.get("Chamber") or "").strip()} if cc else None),
        "subjects": sorted({" ".join(s.split()) for s in b.get("Subjects") or [] if s}),
        "sponsors": sponsors,
        "versions": versions,
        "fiscal_notes": [{"name": f.get("Name"), "preparer": f.get("Preparer"),
                          "date": f.get("PublishedDate"), "impact": f.get("FiscalImpact"),
                          "pdf": f.get("Url")} for f in b.get("FiscalNotes") or []],
        "actions": actions,
        "meetings": meetings,
        "vetoed": bool(b.get("Vetoed")),
        "url": detail_url(session, number),
    }


# A resolution that only suspends the Uniform Rules for another bill names that
# bill's subject in its title, so it would ride in on a tracked bill's terms. It
# is floor procedure, not a measure, and the bill it serves has its own page.
PROCEDURAL = re.compile(r"^\s*SUSPEND(?:ING)?\s+(?:RULES\b.*\bUNIFORM RULES|UNIFORM RULES)", re.I)

# The journal lines a reader learns nothing from. Fiscal note filings, the
# member lists under a committee report, cosponsor additions, bare referral
# codes, and the clerk's bookkeeping. They stay in the record and in the feed's
# raw history, but they are not moves and they are not shown as history.
NOISE = re.compile(
    r"^\s*(?:FN(?:\d+|\(S\))\s*:?|(?:DP|DNP|NR|AM|AMD)\s*:|(?:CROSS\s+|CO-?)SPONSOR\(?S?\)?\s*:"
    r"|REMOVED AS (?:CROSS\s+|CO-?)SPONSOR|EFFECTIVE DATE|MANIFEST ERROR|\.\.\.CHANGES TITLE"
    r"|VERSION\s*:|TITLE CHANGE\s*:|LEG FINANCE APPROPRIATION|MOVED TO BOTTOM OF CALENDAR"
    r"|PREFILE RELEASED)", re.I)
# A line that is nothing but names or committee codes, a continuation of the
# list above it, like "JUD, FIN" or "YUNDT, CRONK, KAUFMAN".
NAME_LIST = re.compile(r"^\s*[A-Z][A-Z.' -]*(?:\s*,\s*[A-Z][A-Z.' -]*)+\s*,?\s*$")


# One bare surname on its own line, the tail of a member list or a roll call.
LONE_NAME = re.compile(r"^\s*[A-Z][A-Z.'-]+\s*$")
LONE_OK = {"PASSED", "FAILED", "VETOED", "WITHDRAWN", "TABLED", "ADOPTED", "SIGNED"}


def milestone(text):
    """True when a journal line is worth a reader's attention."""
    t = (text or "").strip()
    if LONE_NAME.match(t) and t.upper() not in LONE_OK:
        return False
    return bool(t) and not NOISE.search(t) and not NAME_LIST.match(t)


def classify(rec, text_hits=0, overrides=None):
    """Why a bill is on the list, or None when it is not."""
    overrides = overrides or {}
    why, kind = [], None
    blob_title = f"{rec['short_title']} {rec['long_title']}"
    ov = overrides.get(rec["id"])
    if PROCEDURAL.search(rec["short_title"] or "") or PROCEDURAL.search(rec["long_title"] or ""):
        if not (ov and ov.get("include")):
            return None
    if AI_TERMS.search(blob_title):
        why.append("title")
        kind = "ai"
    if any(AI_TERMS.search(s) for s in rec["subjects"]):
        why.append("subject")
        kind = "ai"
    if INFRA_TERMS.search(blob_title) or any(INFRA_TERMS.search(s) for s in rec["subjects"]):
        why.append("title" if INFRA_TERMS.search(blob_title) else "subject")
        kind = kind or "infrastructure"
    if text_hits >= TEXT_MIN_HITS:
        why.append("text")
        kind = kind or "touches-ai"
    if ov and ov.get("exclude"):
        return None
    if ov and ov.get("include"):
        why.append("editor")
        kind = ov.get("kind") or kind or "ai"
    if not why:
        return None
    return {"kind": kind, "why": sorted(set(why))}


def stage(rec, today):
    """Where a bill stands, in five words a reader can act on, and why.

    Read only from the Legislature's own fields. The order matters, because a
    vetoed bill also passed both chambers and a law also passed the House."""
    st = (rec.get("status") or "").upper()
    sess = rec.get("session") or 0
    vs = rec.get("versions") or []
    both = any(v.get("passed_house") for v in vs) and any(v.get("passed_senate") for v in vs)
    one = any(v.get("passed_house") or v.get("passed_senate") for v in vs)
    if st.startswith("CHAPTER") or " SLA " in f" {st} ":
        return "law"
    if st.startswith("LEGIS RESOLVE") or st.startswith("RESOLVE"):
        return "adopted"
    if rec.get("vetoed") or "VETO" in st:
        return "vetoed"
    second_year = 2025 + (sess - 34) * 2 + 1
    over = legislature_for(today) > sess or (today.year == second_year and today.month >= 6)
    if both:
        return "passed"
    if over:
        return "ended"
    if one:
        return "one-chamber"
    return "committee"


def latest_version(rec):
    return rec["versions"][-1]["letter"] if rec["versions"] else None


# ------------------------------------------------------------- next hearing

def next_hearing(rec, committee_meetings, today):
    """The next date this bill is in a room, and how sure the record is.

    A meeting attached to the bill itself is a SCHEDULED HEARING of this bill.
    Without one, the next meeting of the committee holding it is the soonest it
    could be heard, which is worth publishing and never worth calling a hearing.
    """
    iso = today.isoformat()
    own = [m for m in rec.get("meetings") or []
           if m["date"] >= iso and not m["canceled"]]
    if own:
        m = own[0]
        return {"date": m["date"], "time": m["time"], "where": m["where"],
                "committee": m["committee"], "basis": "scheduled", "url": m["url"]}
    cc = rec.get("committee") or {}
    if cc.get("code"):
        for m in committee_meetings:
            if (m["sponsor"] == cc["code"] and m["chamber"] == cc.get("chamber")
                    and m["date"] >= iso and not m["canceled"]):
                return {"date": m["date"], "time": m["time"], "where": m["where"],
                        "committee": cc.get("name") or m["title"],
                        "basis": "committee-meets", "url": m["url"]}
    return None


def read_meetings(session, today):
    """Upcoming committee meetings, ninety days out."""
    end = today + timedelta(days=90)
    try:
        data = basis("meetings", session,
                     query=f"meetings;startdate={today.isoformat()};enddate={end.isoformat()}")
    except BasisFault:
        # A date filter BASIS will not take is not a reason to go without a
        # calendar. Read the whole session's meetings and filter here.
        data = basis("meetings", session)
    out = []
    for m in data.get("Meetings") or []:
        if not (today.isoformat() <= (m.get("MeetingDate") or "")[:10] <= end.isoformat()):
            continue
        out.append({"date": (m.get("MeetingDate") or "")[:10],
                    "time": (m.get("MeetingTime") or "")[:5],
                    "sponsor": (m.get("MeetingSponsor") or "").strip(),
                    "chamber": (m.get("Chamber") or "").strip(),
                    "title": (m.get("MeetingTitle") or "").strip(),
                    "where": (m.get("Location") or "").strip(),
                    "canceled": bool(m.get("MeetingCanceled")),
                    "url": m.get("Url") or None})
    out.sort(key=lambda m: (m["date"], m["time"]))
    return out


# ------------------------------------------------------------- movement

# A MAJOR move is one the video pipeline may cover as well as the decks: a bill
# passing a chamber, passing the Legislature, becoming law or being vetoed.
# Everything else (introduction, referral, a hearing being set, a new version)
# is ROUTINE and feeds the decks only. The owner's split, November 30th, 2026.
# A hearing that draws news coverage also earns a video, and news coverage is
# something only the video run can judge, so hearings stay routine here and
# that run decides from what the outlets wrote.
MAJOR_ACTION = re.compile(
    r"\bPASSED\b|\bFAILED\b|TRANSMITTED TO GOV|SIGNED INTO LAW|BECAME LAW"
    r"|\bCHAPTER\s+\d+|\bVETO|\bCONCUR|LEGIS RESOLVE|FINAL PASSAGE"
    r"|AWAITING TRANSMITTAL", re.I)
MAJOR_STATUS = re.compile(r"^CHAPTER|SLA\b|VETO|LEGIS RESOLVE|TRANSMITTED|AWAITING TRANS", re.I)


def weigh(m):
    if m["kind"] == "action" and MAJOR_ACTION.search(m.get("note") or ""):
        return "major"
    if m["kind"] == "status" and MAJOR_STATUS.search(m.get("note") or ""):
        return "major"
    return "routine"


def moves(prev, cur, today):
    """What changed on a bill since the last good read, as dated events.

    Each move names its kind so a reader of the feed can tell a hearing being
    set from a bill being signed, and carries the Legislature's own words."""
    out = []
    iso = today.isoformat()
    if prev is None:
        out.append({"date": iso, "kind": "new",
                    "note": f"{cur['number']} joined the tracker"})
        return out
    if prev.get("seeded"):
        # The seed was filled by hand from the journals before the first full
        # read. Its history is shorter than BASIS's by design, so the first
        # real read would otherwise report every older action as news.
        return out
    seen = {(a["date"], a["seq"], a["text"]) for a in prev.get("actions") or []}
    for a in cur.get("actions") or []:
        if (a["date"], a["seq"], a["text"]) not in seen and milestone(a["text"]):
            out.append({"date": a["date"] or iso, "kind": "action", "note": a["text"],
                        "chamber": a["chamber"]})
    if prev.get("status") != cur.get("status"):
        out.append({"date": cur.get("status_date") or iso, "kind": "status",
                    "note": cur["status"], "was": prev.get("status")})
    if latest_version(prev) != latest_version(cur) and latest_version(cur):
        out.append({"date": iso, "kind": "version",
                    "note": f"version {latest_version(cur)} posted"})
    ph, ch = (prev.get("next_hearing") or {}), (cur.get("next_hearing") or {})
    if ch.get("basis") == "scheduled" and (ph.get("date"), ph.get("basis")) != (ch.get("date"), ch.get("basis")):
        out.append({"date": iso, "kind": "hearing",
                    "note": f"hearing set for {ch['date']} in {ch['committee']}"})
    return out


# ------------------------------------------------------------- the build

def _load(path, default):
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return default


def scan_text(session, rec, scan, failed):
    """Read one version's text once, ever, and keep only the counts and the
    sentences that matched. The text itself stays with the Legislature."""
    ver = latest_version(rec)
    if not ver:
        return scan.get(f"{rec['id']}-?")
    key = f"{rec['id']}-{ver.lower()}"
    if key in scan:
        return scan[key]
    try:
        text = bill_text(session, rec["number"], ver)
    except Exception as e:  # noqa: BLE001 - recorded, never raised
        failed.append({"source": f"text {rec['number']} {ver}", "error": str(e)[:160]})
        return None
    hits = [m.group(0).lower() for m in TEXT_TERMS.finditer(text)]
    lines = []
    if hits:
        for sent in re.split(r"(?<=[.;])\s+", text):
            if TEXT_TERMS.search(sent) and len(lines) < 4:
                lines.append(sent[:400])
    scan[key] = {"hits": len(hits), "terms": sorted(set(hits)),
                 "lines": lines, "chars": len(text),
                 "sha1": hashlib.sha1(text.encode()).hexdigest()[:12],
                 "read": date.today().isoformat()}
    return scan[key]


BILL_QUERY = "bills,sponsors,actions,subjects,versions;fulltext=urlonly,fiscalnotes"


def sweep_session(session, today, prev_bills, scan, overrides, out, text_budget):
    """One legislature. Returns {id: record} for every AI bill in it, or None
    when the session could not be read at all."""
    try:
        listing = basis("bills", session, query="bills,subjects,versions;fulltext=urlonly")
    except BasisFault as e:
        if re.search(r"Invalid Session", str(e), re.I):
            out["sessions"][str(session)] = {"state": "not-open", "note": str(e)}
            return {}
        out["failed"].append({"source": f"basis bills {session}", "error": str(e)[:200]})
        return None
    except Exception as e:  # noqa: BLE001
        out["failed"].append({"source": f"basis bills {session}", "error": str(e)[:200]})
        return None
    rows = listing.get("Bills") or []
    out["sessions"][str(session)] = {"state": "read", "bills": len(rows)}

    # Pass one, cheap. Titles and subjects decide most of it.
    shaped = [shape(session, b) for b in rows]
    # Pass two, the text. Every version is read once, ever, so after the first
    # sweep this is a handful of fetches a day. A budget keeps one day's run
    # bounded when a whole new legislature lands at once; whatever is left is
    # read tomorrow, and the record says how much is outstanding.
    todo = [r for r in shaped if latest_version(r)
            and f"{r['id']}-{latest_version(r).lower()}" not in scan]
    budget = todo[:text_budget]
    with cf.ThreadPoolExecutor(CONCURRENCY) as pool:
        list(pool.map(lambda r: scan_text(session, r, scan, out["failed"]), budget))
    out["sessions"][str(session)]["text_unread"] = max(0, len(todo) - len(budget))

    found = {}
    for r in shaped:
        key = f"{r['id']}-{(latest_version(r) or '?').lower()}"
        s = scan.get(key) or {}
        c = classify(r, s.get("hits", 0), overrides)
        if c:
            found[r["id"]] = (r, c, s)

    # Pass three, the detail, only for the bills on the list.
    def detail(item):
        rid, (r, c, s) = item
        try:
            data = basis("bills", session, query=BILL_QUERY.replace(
                "bills,", f"bills;bill={r['number']},", 1))
            rows = data.get("Bills") or []
            full = next((b for b in rows if norm_number(b.get("BillNumber")) == r["number"]), None)
            if full:
                return rid, shape(session, full), c, s
        except Exception as e:  # noqa: BLE001
            out["failed"].append({"source": f"basis detail {r['number']}", "error": str(e)[:160]})
        prev = prev_bills.get(rid)
        if prev:
            # The list read worked and the detail did not. Keep the detail we
            # had, take the status from today's list, and say so on the bill.
            merged = dict(prev)
            for k in ("status", "status_code", "status_date", "short_title", "subjects", "versions"):
                merged[k] = r[k]
            merged["detail_stale"] = True
            return rid, merged, c, s
        r["detail_stale"] = True
        return rid, r, c, s

    with cf.ThreadPoolExecutor(CONCURRENCY) as pool:
        results = list(pool.map(detail, sorted(found.items())))
    recs = {}
    for rid, rec, c, s in results:
        if not rec.get("detail_stale"):
            rec.pop("detail_stale", None)
        rec["tracked_because"] = c["why"]
        ov = overrides.get(rid) or {}
        if ov.get("reason") and "editor" in c["why"]:
            rec["editor_reason"] = ov["reason"]
        rec["kind"] = c["kind"]
        rec["text_terms"] = (s or {}).get("terms", [])
        rec["text_lines"] = (s or {}).get("lines", [])
        recs[rid] = rec
    return recs


def build(today=None, sessions=None, text_budget=1200):
    today = today or date.today()
    cfg = _load(CONFIG, {})
    overrides = cfg.get("overrides", {})
    prev = _load(BILLS, {})
    prev_bills = {b["id"]: b for b in prev.get("bills", [])}
    scan = _load(SCAN, {})
    if sessions is None:
        cur = legislature_for(today)
        # The one before, so a reader can see how the last legislature
        # treated AI, and the one after, so prefiled bills arrive the day the
        # Legislature releases them instead of the day it convenes.
        sessions = [cur - 1, cur, cur + 1] if today.month in (11, 12, 1) else [cur - 1, cur]
        sessions = sorted({s for s in sessions if s >= 34})

    out = {
        "generated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "for_date": today.isoformat(),
        "source": "Alaska State Legislature, BASIS (www.akleg.gov)",
        "sessions": {},
        "failed": [],
    }

    meetings = {}
    by_id = {}
    read_ok = []
    for s in sessions:
        recs = sweep_session(s, today, prev_bills, scan, overrides, out, text_budget)
        if recs is None:
            continue
        read_ok.append(s)
        if recs and out["sessions"].get(str(s), {}).get("state") == "read":
            try:
                meetings[s] = read_meetings(s, today)
            except Exception as e:  # noqa: BLE001
                out["failed"].append({"source": f"basis meetings {s}", "error": str(e)[:200]})
        by_id.update(recs)

    bills = []
    for rid in sorted(set(by_id) | set(prev_bills), key=_sort_key):
        p = prev_bills.get(rid)
        if rid in by_id:
            rec = by_id[rid]
            sess = rec["session"]
            rec["next_hearing"] = next_hearing(rec, meetings.get(sess, []), today)
            rec["first_seen"] = (p or {}).get("first_seen") or today.isoformat()
            mv = moves(p, rec, today)
            hist = list((p or {}).get("moves") or []) + mv
            cutoff = (today - timedelta(days=MOVE_WINDOW_DAYS)).isoformat()
            rec["moves"] = [m for m in hist if m["date"] >= cutoff][-40:]
            rec["last_read"] = out["generated"]
            rec.pop("seeded", None)
            rec.pop("seed_sources", None)
            rec["last_changed"] = (mv and today.isoformat()) or (p or {}).get("last_changed") or today.isoformat()
            bills.append(rec)
        elif p and p["session"] not in read_ok:
            # Its session was not read today. Keep it exactly as it was; the
            # page prints last_read, so nobody mistakes it for fresh.
            p = dict(p)
            if p.get("next_hearing") and p["next_hearing"]["date"] < today.isoformat():
                p["next_hearing"] = None
            bills.append(p)
        elif p and p["session"] in read_ok and rid not in by_id:
            # Its session WAS read and it no longer qualifies (an override, or
            # a version whose text dropped the AI language). Kept, marked, so
            # a page that existed yesterday does not vanish without a word.
            p = dict(p, dropped=today.isoformat())
            bills.append(p)
    for b in bills:
        b["stage"] = stage(b, today) if not b.get("seeded") else b.get("stage")
    out["bills"] = bills
    out["count"] = sum(1 for b in bills if not b.get("dropped"))
    out["last_success"] = (out["generated"] if read_ok
                           else prev.get("last_success"))
    out["moved"] = sorted(
        ({"id": b["id"], "number": b["number"], "short_title": b["short_title"],
          "page": f"https://alaskaaihq.com/bills/{b['id']}/", "url": b["url"],
          **m, "weight": weigh(m)}
         for b in bills for m in b.get("moves") or []
         if m["date"] >= (today - timedelta(days=2)).isoformat() and m["kind"] != "new"),
        key=lambda m: (m["date"], m["id"]), reverse=True)
    return out, scan


def _sort_key(rid):
    m = re.match(r"(\d+)-([a-z]+)-(\d+)", rid)
    return (-int(m.group(1)), m.group(2), int(m.group(3))) if m else (0, rid, 0)


def write(out, scan):
    with open(BILLS, "w") as f:
        json.dump(out, f, indent=1, sort_keys=False)
        f.write("\n")
    with open(SCAN, "w") as f:
        json.dump(scan, f, indent=1, sort_keys=True)
        f.write("\n")


# ------------------------------------------------------------- self test
#
# Hermetic. Every network call is replaced with a recorded answer, so the gate
# goes red on a regression in this file and never on the Legislature's
# maintenance window.

def _fixture_bill(num, short, full, subjects, status, sdate, actions, versions,
                  meetings=(), committee=None, prime=("Jane", "Doe", "S")):
    return {
        "BillNumber": num, "BillName": num.replace("  ", " "), "ShortTitle": short,
        "FullTitle": f' "{full}"', "StatusText": status, "StatusDate": sdate,
        "StatusCode": "002", "Subjects": list(subjects),
        "Sponsors": [{"SponsoringMember": {"FirstName": prime[0], "LastName": prime[1],
                                           "Chamber": prime[2], "Party": "R", "District": "D"},
                      "isPrime": True}],
        "Versions": [{"VersionLetter": v, "Title": f'"{full}"', "Name": num,
                      "IntroDate": "2025-01-22", "Url": f"https://x/{v}.PDF"} for v in versions],
        "Actions": [{"Text": t, "Chamber": "S", "JrnDate": d, "Code": "001", "Seq": f"{i:04d}"}
                    for i, (d, t) in enumerate(actions)],
        "Meetings": list(meetings), "AllMeetings": [],
        **({"CurrentCommittee": committee} if committee else {}),
        "FiscalNotes": [], "Vetoed": False,
    }


def self_test():
    print("the bill tracker")
    ok = [True]

    def check(label, cond, detail=""):
        print(f"  {'PASS' if cond else 'FAIL'}  {label}{'  ' + detail if detail else ''}")
        if not cond:
            ok[0] = False

    sb2 = _fixture_bill("SB   2", "AI, DEEPFAKES, CYBERSECURITY, DATA XFERS",
                        "An Act relating to artificial intelligence and deepfakes", [],
                        "(S) STA", "2025-01-22", [("2025-01-22", "READ THE FIRST TIME - REFERRALS")], "A",
                        committee={"Code": "STA", "Name": "STATE AFFAIRS", "Chamber": "S"})
    hb9 = _fixture_bill("HB   9", "CONSUMER DATA PRIVACY",
                        "An Act relating to consumer data", ["PRIVACY"],
                        "(H) FIN", "2026-05-12", [("2026-05-12", "REFERRED TO FINANCE")], "AB")
    hb7 = _fixture_bill("HB   7", "MOOSE HUNTING", "An Act relating to moose", ["GAME"],
                        "(H) RES", "2025-02-01", [("2025-02-01", "READ THE FIRST TIME")], "A")
    hb12 = _fixture_bill("HB  12", "LARGE ENERGY USE FACILITIES",
                         "An Act relating to data centers and large energy use facilities",
                         ["UTILITIES"], "(H) ENE", "2026-01-20",
                         [("2026-01-20", "READ THE FIRST TIME")], "A")
    hb14 = _fixture_bill("HB  14", "AIRPORT FEES", "An Act relating to airport fees",
                         ["AVIATION"], "(H) TRA", "2026-01-20",
                         [("2026-01-20", "READ THE FIRST TIME")], "A")
    texts = {
        "SB0002A": "1 An Act relating to artificial intelligence.\n2 A deepfake is ...",
        "HB0009B": ("1 Sec. 1. A controller may not use artificial intelligence to profile.\n"
                    "2 Sec. 2. Artificial intelligence means a machine based system."),
        "HB0007A": "1 Moose may be hunted in season. AIRCRAFT may not be used.",
        "HB0012A": "1 A data center is a facility.",
        "HB0014A": "1 AI. Airport fees are set by the commissioner.",
    }
    meetings_fixture = {"Basis": {"Meetings": [
        {"MeetingDate": "2027-01-28", "MeetingTime": "15:30:00", "MeetingSponsor": "STA",
         "Chamber": "S", "MeetingTitle": "STATE AFFAIRS", "Location": "BUTROVICH 205",
         "MeetingCanceled": False, "Url": "https://x/m1"}]}}

    calls = []

    def fake_read(url, headers=None):
        calls.append((url, dict(headers or {})))
        if "/Plaintext/" in url:
            code = url.rsplit("Hsid=", 1)[1]
            if code in texts:
                return texts[code]
            raise urllib.error.HTTPError(url, 404, "Not Found", None, None)
        if "/meetings" in url:
            return json.dumps(meetings_fixture)
        if "session=35" in url:
            return '{"Basis":{"Error":{"Code":"BaoSystemFault","Description":"Invalid Session Number."},}}'
        q = (headers or {}).get("X-Alaska-Legislature-Basis-Query", "")
        m = re.search(r"bills;bill=([A-Z]+ \d+)", q)
        rows = [sb2, hb9, hb7, hb12, hb14]
        if m:
            rows = [b for b in rows if norm_number(b["BillNumber"]) == m.group(1)]
        return json.dumps({"Basis": {"Bills": rows}})

    global _read, BILLS, SCAN, CONFIG
    real = (_read, BILLS, SCAN, CONFIG)
    import tempfile
    tmp = tempfile.mkdtemp()
    BILLS, SCAN, CONFIG = (os.path.join(tmp, "bills.json"), os.path.join(tmp, "scan.json"),
                           os.path.join(tmp, "cfg.json"))
    with open(CONFIG, "w") as f:
        json.dump({"overrides": {}}, f)
    _read = fake_read
    try:
        out, scan = build(date(2026, 12, 1), sessions=[34, 35])
        write(out, scan)
        ids = [b["id"] for b in out["bills"]]

        print("it finds the AI bills and only the AI bills")
        check("a bill with AI in its title is on the list", "34-sb-2" in ids, str(ids))
        sb = next(b for b in out["bills"] if b["id"] == "34-sb-2")
        check("and says the title is why", "title" in sb["tracked_because"], str(sb["tracked_because"]))
        check("a bill whose text regulates AI is on the list though its title never says so",
              "34-hb-9" in ids)
        hb = next(b for b in out["bills"] if b["id"] == "34-hb-9")
        check("and is labelled as caught by its text", hb["tracked_because"] == ["text"]
              and hb["kind"] == "touches-ai", f"{hb['tracked_because']} {hb['kind']}")
        check("the text is read from the newest version", "34-hb-9-b" in scan, str(sorted(scan)))
        check("a data center bill is on the list as infrastructure",
              "34-hb-12" in ids and next(b for b in out["bills"] if b["id"] == "34-hb-12")["kind"] == "infrastructure")
        check("AIRCRAFT in capitals does not make a moose bill an AI bill", "34-hb-7" not in ids)
        check("nor does one stray AI in a body", "34-hb-14" not in ids)

        print("it carries what a page needs, from the Legislature's own record")
        check("the prime sponsor", sb["sponsors"] and sb["sponsors"][0]["name"] == "Jane Doe"
              and sb["sponsors"][0]["title"] == "Senator", str(sb["sponsors"]))
        check("the status and its date", sb["status"] == "(S) STA" and sb["status_date"] == "2025-01-22")
        check("the history", sb["actions"][0]["text"] == "READ THE FIRST TIME - REFERRALS")
        check("the official page", sb["url"] == f"{DETAIL}/34?Root=SB2", sb["url"])
        check("the long title without its quote marks",
              sb["long_title"] == "An Act relating to artificial intelligence and deepfakes", sb["long_title"])
        nh = sb.get("next_hearing") or {}
        check("the committee's next meeting, labelled as a committee meeting and not a hearing",
              nh.get("date") == "2027-01-28" and nh.get("basis") == "committee-meets", str(nh))

        print("where a bill stands")
        check("a 34th Legislature bill still in committee in December 2026 did not pass",
              sb["stage"] == "ended", sb["stage"])
        check("the same bill in March 2026 was still alive",
              stage(sb, date(2026, 3, 1)) == "committee", stage(sb, date(2026, 3, 1)))
        check("a chapter number is a law", stage(dict(sb, status="CHAPTER 9 SLA 26"), date(2026, 12, 1)) == "law")
        check("a veto is a veto", stage(dict(sb, status="VETOED", vetoed=True), date(2026, 12, 1)) == "vetoed")

        print("a seeded record is replaced without inventing news")
        seeded = dict(sb, seeded=True, actions=sb["actions"][:0])
        check("the first full read of a seeded bill reports no moves",
              moves(seeded, sb, date(2026, 12, 1)) == [])

        print("a legislature that does not exist yet is not an outage")
        check("session 35 is recorded as not open", out["sessions"].get("35", {}).get("state") == "not-open",
              str(out["sessions"].get("35")))
        check("and nothing failed because of it", not any("35" in f["source"] for f in out["failed"]),
              str(out["failed"]))

        print("movement")
        check("a first read is not reported as movement to the posts", out["moved"] == [], str(out["moved"]))
        sb2["Actions"].append({"Text": "HEARD & HELD", "Chamber": "S", "JrnDate": "2026-12-02",
                               "Code": "002", "Seq": "0100"})
        sb2["StatusText"] = "(S) JUD"
        sb2["StatusDate"] = "2026-12-02"
        sb2["Meetings"] = [{"MeetingDate": "2026-12-09", "MeetingTime": "13:30:00",
                            "MeetingTitle": "JUDICIARY", "Chamber": "S", "Location": "BELTZ 105",
                            "MeetingCanceled": False, "Url": "https://x/m2"}]
        out2, scan2 = build(date(2026, 12, 2), sessions=[34, 35])
        sb_b = next(b for b in out2["bills"] if b["id"] == "34-sb-2")
        kinds = sorted({m["kind"] for m in out2["moved"] if m["id"] == "34-sb-2"})
        check("a new action, a new status and a scheduled hearing are each a move",
              kinds == ["action", "hearing", "status"], str(kinds))
        check("a scheduled hearing outranks the committee's calendar",
              (sb_b["next_hearing"] or {}).get("basis") == "scheduled", str(sb_b["next_hearing"]))
        check("committee and hearing moves are routine, for the decks only",
              all(m["weight"] == "routine" for m in out2["moved"]), str([m["weight"] for m in out2["moved"]]))
        check("passing a chamber is major, for the videos too",
              weigh({"kind": "action", "note": "PASSED Y39 N0 E1"}) == "major")
        check("a referral is routine", weigh({"kind": "action", "note": "REFERRED TO FINANCE"}) == "routine")
        check("a chapter number is major", weigh({"kind": "status", "note": "CHAPTER 9 SLA 26"}) == "major")
        check("a veto is major", weigh({"kind": "action", "note": "VETOED"}) == "major")
        check("a bill that did not move does not appear", not any(m["id"] == "34-hb-12" for m in out2["moved"]))
        check("text already read is not fetched again",
              sum(1 for u, _ in calls if "/Plaintext/" in u and "SB0002A" in u) == 1)
        write(out2, scan2)

        print("a bad day is recorded as a bad day")
        _read = lambda url, headers=None: (_ for _ in ()).throw(
            urllib.error.HTTPError(url, 526, "Invalid SSL certificate", None, None))
        global RETRY_WAITS
        rw, RETRY_WAITS = RETRY_WAITS, ()
        try:
            bad, _ = build(date(2026, 12, 3), sessions=[34])
        finally:
            RETRY_WAITS = rw
        check("the failure is named", any(f["source"] == "basis bills 34" for f in bad["failed"]),
              str(bad["failed"]))
        check("the last good record is kept, not emptied",
              len(bad["bills"]) == len(out2["bills"]), f"{len(bad['bills'])} vs {len(out2['bills'])}")
        check("and the date of that last good read is kept with it",
              bad["last_success"] == out2["generated"], str(bad["last_success"]))
        check("nothing is reported as moving on a day nobody could look",
              not any(m["date"] == "2026-12-03" for m in bad["moved"]), str(bad["moved"]))
        check("a 526 from the edge counts as an outage worth retrying",
              _transient(urllib.error.HTTPError("u", 526, "x", None, None)))
        check("a 404 does not", not _transient(urllib.error.HTTPError("u", 404, "x", None, None)))

        print("an editor override needs a reason and wins")
        with open(CONFIG, "w") as f:
            json.dump({"overrides": {"34-hb-12": {"exclude": True, "reason": "test"}}}, f)
        _read = fake_read
        out3, _ = build(date(2026, 12, 4), sessions=[34])
        hb12r = next((b for b in out3["bills"] if b["id"] == "34-hb-12"), {})
        check("an excluded bill is marked dropped rather than silently deleted",
              hb12r.get("dropped") == "2026-12-04", str(hb12r.get("dropped")))
        check("and is not counted", out3["count"] == len(out3["bills"]) - 1)

        print("floor procedure and clerk bookkeeping stay out")
        rules = {"id": "34-hcr-28", "short_title": "SUSPEND UNIFORM RULES FOR SB 250",
                 "long_title": "Suspending Rules 24(c), 35, 41(b), and 42(e), Uniform Rules of the "
                               "Alaska State Legislature, concerning Senate Bill No. 250, relating "
                               "to data centers", "subjects": []}
        check("a rules suspension resolution is not a tracked measure",
              classify(rules, 3, {}) is None)
        check("unless an editor adds it", classify(rules, 0, {"34-hcr-28": {"include": True}}) is not None)
        for line in ("FN17: INDETERMINATE(COR)", "DP: UNDERWOOD, EISCHEID, VANCE", "NR: MINA",
                     "COSPONSOR(S): GALVIN", "CROSS SPONSOR(S): MERRICK, STEDMAN", "JUD, FIN",
                     "YUNDT, CRONK, KAUFMAN", "EFFECTIVE DATE(S) SAME AS PASSAGE",
                     "FN(S) ATTACHED TO APPROP. BILL HB 263", "RAUSCHER"):
            check(f"not a milestone, {line}", not milestone(line))
        for line in ("READ THE FIRST TIME - REFERRALS", "PASSED Y39 N1", "REFERRED TO JUDICIARY",
                     "TRANSMITTED TO GOVERNOR", "IN FINANCE", "AM NO 3 FAILED Y12 N27",
                     "JUD RPT CS(JUD) 5DP 1NR 1AM", "PASSED",
                     "LAW W/O GOVERNOR SIGNATURE 6/18 CHAPTER 9 SLA 26"):
            check(f"a milestone, {line}", milestone(line))
        fn = moves({"actions": [], "status": "x", "versions": []},
                   {"actions": [{"date": "2026-12-03", "seq": "1", "text": "FN1: ZERO(LAW)", "chamber": "H"}],
                    "status": "x", "versions": []}, date(2026, 12, 4))
        check("a fiscal note filing is not reported as a move", fn == [], str(fn))

        print("the requests are the ones the Legislature documents")
        h = next(hd for u, hd in calls if "/bills" in u)
        check("every BASIS request names the API version",
              h.get("X-Alaska-Legislature-Basis-Version") == API_VERSION, str(h))

        print("it cannot touch the docket")
        src = open(os.path.abspath(__file__)).read().split("def self_test", 1)[0]
        writes = set(re.findall(r'open\(\s*([A-Za-z_]+)\s*,\s*["\']w', src))
        check("the only files it opens for writing are its own two", writes <= {"BILLS", "SCAN"}, str(writes))
        check("it never names the docket ledger", "docket.json" not in src)
    finally:
        _read, BILLS, SCAN, CONFIG = real

    print()
    print("self-test clean" if ok[0] else "self-test FAILED")
    return 0 if ok[0] else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--write", action="store_true", help="write ledger/bills.json")
    ap.add_argument("--session", type=int, action="append",
                    help="legislature number to read, repeatable (default, the current one and its neighbours)")
    ap.add_argument("--date", default=None, help="the Anchorage date this read is for")
    ap.add_argument("--text-budget", type=int, default=1200)
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    today = date.fromisoformat(args.date) if args.date else None
    out, scan = build(today, args.session, args.text_budget)
    if args.write:
        write(out, scan)
        print(f"wrote {BILLS}")
    print(f"{out['count']} AI bills on record, {len(out['moved'])} moves in the last two days, "
          f"{len(out['failed'])} reads failed")
    for s, st in out["sessions"].items():
        print(f"  SESSION {s}  {st}")
    for f in out["failed"][:20]:
        print(f"  FAILED {f['source']}  {f['error'][:100]}")
    for b in out["bills"]:
        nh = b.get("next_hearing") or {}
        print(f"  {b['number']:<7} {b['session']}  {b['kind']:<14} {b['status'][:22]:<22} "
              f"{','.join(b.get('tracked_because') or [])}  {nh.get('date', '')}")
    for m in out["moved"][:20]:
        print(f"  MOVED {m['number']:<7} {m['date']}  {m['kind']:<8} {m['note'][:70]}")
    # A failed read is reported, retried tomorrow and shown on the page. It is
    # not a failed job, because a red job on the Legislature's outage teaches
    # everyone to ignore the job.
    return 0


if __name__ == "__main__":
    sys.exit(main())
