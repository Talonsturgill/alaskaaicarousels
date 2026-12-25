#!/usr/bin/env python3
"""docket_build.py builds the public Alaska AI Docket site from ledger/docket.json.

The daily routine runs this in Phase 11 (ship) after Phase 3.5 updates the
ledger; docs/ is committed with the run and GitHub Pages serves it. The
script is also the ledger's lint gate: it validates every item against the
schema, checks every date parses, and refuses to emit a page containing
banned punctuation (em or en dashes, curly quotes, emoji).

Design: the site carries the studio's deck language to the web. Dark
arctic night, an aurora that actually drifts, the glowing Alaska
coastline as the hero, door glyphs for the four-rooms access model, gold
reserved for open doors and deadlines, grain over everything. Zero
dependencies, one HTML file, fast.

  python scripts/docket_build.py --date 2026-07-09 [--out docs]

Exit 0 on success, 1 on any validation failure.
"""

import argparse
import base64
import io
import json
import math
import random
import re
import sys
from datetime import date as ddate
from functools import lru_cache
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DEFAULT_DOMAIN = "alaskaaihq.com"
DEFAULT_SITE = f"https://{DEFAULT_DOMAIN}"

KINDS = {"state-land-lease", "federal-lease", "utility-decision", "legislation",
         "regulatory-docket", "procurement", "grant", "other"}
STATUSES = {"open-for-comment", "pending-decision", "decided", "closed", "watching"}
ACCESS = {"open", "indirect", "closed"}
DATE_KINDS = {"deadline", "vote", "decision", "milestone"}

ACCESS_LABEL = {"open": "OPEN TO YOU", "indirect": "INDIRECT", "closed": "CLOSED"}
STATUS_LABEL = {"open-for-comment": "Open for comment", "pending-decision": "Pending decision",
                "decided": "Decided", "closed": "Closed", "watching": "Watching"}
KIND_LABEL = {"state-land-lease": "State land lease", "federal-lease": "Federal lease",
              "utility-decision": "Utility decision", "legislation": "Legislation",
              "regulatory-docket": "Regulatory docket", "procurement": "Procurement",
              "grant": "Grant", "other": "Decision"}
MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]

BANNED = re.compile("[–—‘’“”]|[\U0001F000-\U0001FAFF]")

# ---------- reader copy is about the world, not about us ----------
#
# Every string in this ledger is published. A reader came here to learn when a
# decision lands and whether they get a say, and they have no idea this site is
# generated, so our machinery is not part of their story.
#
# On 2026-07-29 the run that fixed the date-role selector also appended a 160
# word history note to the AIDEA item explaining the fix: which four surfaces
# had shown the wrong date, that the renderer now resolves dates by role, that
# a build gate now gates it, and that no subscriber alert had carried the bad
# date. All true, all useful, all written for the maintainer. It shipped to a
# public tracker that prospective clients read. The correction itself belonged
# there; the incident report did not.
#
# So the engineering account lives where engineers read it, in the comment
# below and in Phase 3.5, and this gate keeps it out of reader copy. When a
# run needs to correct the record, it says what the right answer is and how it
# was verified. It does not narrate the repair.
INTERNAL = re.compile(
    r"\b(?:renderer|selector|build gate|ship gate|lint(?:ed|er)?|"
    r"site_build|docket_build|style_lint|key_dates?|"
    r"subscriber alert|display only|badge|button|"
    r"phase\s*\d|regenerat\w*|this (?:page|site|entry)'s \w+ (?:stat|card))\b",
    re.I)


def fail(msg):
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def parse_date(s, ctx):
    try:
        return ddate.fromisoformat(s)
    except Exception:
        fail(f"{ctx}: bad date {s!r}")


def mon_day(s, today=None):
    """A rail stop's date, as a mono label.

    THE YEAR COMES BACK WHEN IT IS A DIFFERENT ONE (2026-09-12). Pass `today`
    and a date outside its year carries the year. Without it the label is bare,
    which is the house rule and is right for the ordinary case.

    A code review of run No.57 found why this matters. The Navy's Arctic
    authorization runs to September 13th, 2027, and its rail read
    `SEP 14 . SEP 22 . SEP 13`, so the one date rail on the page appeared to
    run BACKWARD by nine days at the point where it actually steps forward by a
    year. A reader has no way to tell a wrap from an error.
    """
    d = ddate.fromisoformat(s)
    out = f"{MONTHS[d.month - 1]} {d.day}"
    if today is not None and d.year != today.year:
        out += f" {d.year}"
    return out


def append_history(item, date, note):
    """The ONLY sanctioned way to add a dated note to a docket item.

    `last_updated` is the field a data consumer pins on to know when a record
    was last verified, and it is meaningless if it can fall behind the item's
    own newest note. On 2026-08-04 gvea-lm6000-turbine-purchase carried
    last_updated 2026-07-30 against a 2026-08-01 history note, so the public
    feed under-reported its own freshness by two days.

    Phase 3.5 edits this ledger by hand, so nothing could have written one
    field without the other; that is exactly why the two drifted. This makes
    the pairing available to any code that ever does it programmatically, and
    docket_dates_check.py enforces the same invariant on the hand-edited file.
    Appending a note and stamping the item are one operation, not two.
    """
    parse_date(date, item.get("id", "<item>"))
    item.setdefault("history", []).append({"date": date, "note": note})
    item["history"].sort(key=lambda h: h["date"])
    item["last_updated"] = max(h["date"] for h in item["history"])
    return item


# American spelling, because this is an Alaska publication written for Alaskans
# and a British form reads as copy that came from somewhere else. Six of these
# reached the live site before anyone noticed, in item titles, and three of the
# six predated the batch that surfaced them. The punctuation gate above was
# watching dashes and quotes and nothing was watching this.
#
# Only forms with no American homograph are listed. "practice" and "licence"
# split on part of speech in British usage and both spellings are valid American
# nouns, so "license" is the safe target and "practise" is the only side worth
# catching.
BRITISH = [
    (re.compile(r"\bprogramme(s)?\b", re.I), "program"),
    (re.compile(r"\blicen(ce|ces|ced)\b", re.I), "license"),
    (re.compile(r"\bpractise(s|d)?\b", re.I), "practice"),
    (re.compile(r"\bfinalis(e|ed|ing)\b", re.I), "finalize"),
    (re.compile(r"\borganis(e|ed|ing|ation|ations)\b", re.I), "organize"),
    (re.compile(r"\brecognis(e|ed|ing)\b", re.I), "recognize"),
    (re.compile(r"\banalys(e|ed|ing)\b", re.I), "analyze"),
    (re.compile(r"\bcentre(s)?\b", re.I), "center"),
    (re.compile(r"\bdefence\b", re.I), "defense"),
    (re.compile(r"\bbehaviour(s|al)?\b", re.I), "behavior"),
    (re.compile(r"\bcolour(s|ed)?\b", re.I), "color"),
    (re.compile(r"\bmodelling\b", re.I), "modeling"),
    (re.compile(r"\bjudgement(s)?\b", re.I), "judgment"),
    (re.compile(r"\bcatalogue(s|d)?\b", re.I), "catalog"),
    (re.compile(r"\btravelled\b", re.I), "traveled"),
]


def britishisms(text):
    """[(found, American form)] for reader-facing copy. Empty when clean."""
    return [(m.group(0), us) for pat, us in BRITISH for m in pat.finditer(text or "")]


# A pin is a claim that a decision happens somewhere. A statewide rule does not,
# and dropping one on Anchorage because the coordinates have to be something is
# a map telling a small lie, the same lie the label placer above refuses to
# tell. Four items carried these: two literally named "Statewide" at Anchorage's
# coordinates, one at the dead centre of the state, and one carbon storage rule
# that governs every Class VI well in Alaska sitting on the commission's office.
#
# An item with no location is fine. It keeps its page, its place in the docket
# and its line in the data, and it simply is not drawn on a map of places.
NOWHERE = re.compile(r"\b(statewide|nationwide|federal[- ]?wide|everywhere|"
                     r"various|multiple sites|n/?a|tbd|unknown)\b", re.I)


def fake_location(loc):
    """Why this location is not a place, or None when it is one."""
    if not loc:
        return None
    name = str(loc.get("name", ""))
    m = NOWHERE.search(name)
    if m:
        return (f"the location is named {name!r}, and {m.group(0)!r} is not a "
                f"place. Drop the location instead, the item keeps its page "
                f"and its row without claiming a spot on the map")
    if loc.get("lat") is None or loc.get("lon") is None:
        return "the location has a name but no coordinates"
    return None


def validate(items):
    seen = set()
    for it in items:
        i = it.get("id", "<missing id>")
        if i in seen:
            fail(f"duplicate id {i}")
        seen.add(i)
        for field in ("id", "title", "kind", "status", "decider", "public_access",
                      "access_note", "summary", "key_dates", "sources",
                      "first_seen", "last_updated", "history"):
            if field not in it:
                fail(f"{i}: missing {field}")
        if it["kind"] not in KINDS:
            fail(f"{i}: bad kind {it['kind']}")
        if it["status"] not in STATUSES:
            fail(f"{i}: bad status {it['status']}")
        if it["public_access"] not in ACCESS:
            fail(f"{i}: bad public_access {it['public_access']}")
        if not it["sources"]:
            fail(f"{i}: needs at least one source")
        for s in it["sources"]:
            if not s.get("url", "").startswith("http"):
                fail(f"{i}: source without a real url")
        for d in it["key_dates"]:
            parse_date(d["date"], i)
            if d.get("kind") not in DATE_KINDS:
                fail(f"{i}: key_date kind {d.get('kind')!r}")
        # Rule 6: the call to action's verb is data, and a closed set. This is
        # a gold button on a public tracker telling a person how to take part,
        # so an unrecognised verb is a build failure and never a page that
        # improvises one.
        if "cta_label" in it and it["cta_label"] not in CTA_LABELS:
            fail(f"{i}: cta_label {it['cta_label']!r}, "
                 f"want one of {sorted(CTA_LABELS)}")
        if "cta_when" in it and it["cta_when"] not in CTA_WHENS:
            fail(f"{i}: cta_when {it['cta_when']!r}, "
                 f"want one of {sorted(CTA_WHENS)}")
        why = fake_location(it.get("location"))
        if why:
            fail(f"{i}: {why}.")

        for label, text in ([("title", it["title"]), ("decider", it["decider"]),
                             ("summary", it["summary"]),
                             ("access_note", it["access_note"])]
                            + [(f"history[{n}]", h["note"])
                               for n, h in enumerate(it["history"])]
                            + [(f"date label {n}", k["label"])
                               for n, k in enumerate(it["key_dates"])]):
            brit = britishisms(text)
            if brit:
                found, us = brit[0]
                fail(f"{i}: {label} uses the British {found!r}, write {us!r}. "
                     f"This is an Alaska publication and a British form reads "
                     f"as copy that came from somewhere else.")

        for label, text in ([("summary", it["summary"]),
                             ("access_note", it["access_note"])]
                            + [(f"history[{n}]", h["note"])
                               for n, h in enumerate(it["history"])]):
            m = INTERNAL.search(text)
            if m:
                fail(f"{i}: {label} talks about our machinery, not the "
                     f"decision ({m.group(0)!r}). Reader copy states the "
                     f"verified answer and its source; it never narrates how "
                     f"the site was built or repaired.")
        parse_date(it["first_seen"], i)
        parse_date(it["last_updated"], i)


# ---------- dates have roles ----------
#
# An item's key_dates are not a bag of timestamps. On 2026-07-21 Phase 3.5
# added the Houston City Council's August 13 vote to the AIDEA item, whose own
# DNR comment window closes August 19. Every surface picked the soonest
# upcoming date of any kind, so a different body's vote on a different question
# won the slot and the page shipped a gold button reading COMMENT NOW, CLOSES
# AUG 13 while the entry's own prose, rail and change notes all said August 19.
# A reader who trusted the button would have believed the window shut six days
# early, on the one publication whose entire product is when it lands and
# whether you get a say.
#
# The schema already carried the answer. kind is the role:
#
#   deadline   the reader must act by this date. This and only this can fill
#              a comment-closes slot.
#   vote       a body votes. May be a DIFFERENT body than this item's decider.
#   decision   the deciding body rules.
#   milestone  context. Never actionable.
#
# So there is no schema change here. The bug was that the selector ignored the
# field the schema already had.

ACTION_KINDS = {"deadline"}
# How a date reads on a chip when it is not an action deadline. "by" is
# deadline language and is reserved for one.
ROLE_PREFIX = {"deadline": "by", "vote": "vote", "decision": "decision",
               "milestone": "next"}


def _future(it, today, kinds=None):
    up = [d for d in it["key_dates"]
          if parse_date(d["date"], it["id"]) >= today
          and (kinds is None or d["kind"] in kinds)]
    up.sort(key=lambda d: d["date"])
    return up[0] if up else None


def next_event(it, today):
    """The soonest upcoming date of ANY kind. A true statement about when this
    item next moves, and a safe sort key. NOT a deadline, and never to be
    rendered with deadline language. See resolve()."""
    return _future(it, today)


# next_date is the name this selector shipped under. It read as "this item's
# date", every surface believed that, and that reading is what put another
# body's vote behind a COMMENT NOW button. Kept as an alias so nothing breaks,
# but new code should say which of the two it means.
next_date = next_event


# ---------- the call to action names the action ----------
#
# Rule 6, added 2026-08-25. The button's VERB was a constant, "COMMENT NOW",
# and its date word was a constant, "CLOSES". Every item whose access is open
# got both, because until now every open item really was a written comment
# window. The Anchorage crime-center ordinance is not: what is open there is a
# public hearing on September 1st, where a person SPEAKS. Rendering that as
# COMMENT NOW, CLOSES SEP 1 tells a reader to file something in writing before
# a date, which is not what the record supports and is the same class of error
# as the August 13th button, a confident sentence about how to participate that
# the item's own sources do not say.
#
# So the verb is data. An item may name its own, and anything that does not is
# byte-identical to what it rendered before. Both halves are closed sets, not
# free text, because this string is read back by scripts/docket_dates_check.py
# and reader copy on a public tracker is not a place for improvisation.
CTA_LABELS = {"COMMENT NOW", "TESTIFY"}
CTA_WHENS = {"CLOSES", "ON"}
CTA_LABEL_DEFAULT = "COMMENT NOW"
CTA_WHEN_DEFAULT = "CLOSES"


def cta_words(it):
    """The verb and the date word for this item's call to action."""
    label = it.get("cta_label") or CTA_LABEL_DEFAULT
    when = it.get("cta_when") or CTA_WHEN_DEFAULT
    return label, when


def cta_html(it, r, esc, mon_day, cls):
    """The call to action, one implementation for both surfaces. site_build.py
    had its own copy of this string, which is how the verb came to be wrong in
    two files at once."""
    if not r["cta"]:
        return ""
    label, when = cta_words(it)
    tail = (f' &middot; {when} {mon_day(r["deadline"]["date"]).upper()}'
            if r["deadline"] else "")
    return (f'<div class="ctarow act"><a class="cta {cls}" '
            f'href="{esc(it["sources"][0]["url"])}" rel="noopener">'
            f'{label}{tail}</a></div>')


def action_deadline(it, today):
    """The deadline for the action THIS item asks the reader to take, or None.
    Rule 3: None means render no date. Never fall back to a nearby one."""
    return _future(it, today, ACTION_KINDS)


def had_action_deadline(it):
    """True when an action deadline was ever recorded, whether or not it has
    passed. Distinguishes an expired window (degrade, the site must not keep
    soliciting comment) from one whose close date was never published
    (keep the call to action, show no date)."""
    return any(d["kind"] in ACTION_KINDS for d in it["key_dates"])


def resolve(it, today):
    """The single resolved value per role for one item. Every surface reads
    this and nothing else, so the badge, the header, the closing-soon strip,
    the call to action, the homepage and the subscriber email cannot drift
    apart (rule 5). Returns:

      deadline   the action deadline, or None
      event      the soonest upcoming date of any kind, or None
      headline   what this item's chrome shows: the action deadline when it
                 has one, else the next event, honestly prefixed
      access     effective public access
      status     effective status
      expired    the action deadline is in the past
      cta        whether an action call to action may render at all
    """
    dl = action_deadline(it, today)
    ev = next_event(it, today)
    access, status = it["public_access"], it["status"]

    # Rule 4: status follows the deadline, automatically. A published close
    # date that has passed means no comment path exists NOW, which is exactly
    # what public_access closed means under this repo's four-rooms model. The
    # ledger keeps saying open-for-comment until Phase 3.5 next runs; the page
    # stops saying it the morning the window shuts, with nobody in the loop.
    # This is the same shape a human recorded by hand for the STAK lease once
    # its window closed: pending-decision, closed.
    expired = status == "open-for-comment" and had_action_deadline(it) and dl is None
    if expired:
        access, status = "closed", "pending-decision"

    open_now = access == "open" and status == "open-for-comment"
    return {
        "deadline": dl,
        "event": ev,
        "headline": dl or ev,
        "access": access,
        "status": status,
        "expired": expired,
        # Rule 3: an open window whose close date was never published still
        # deserves its call to action. It just does not get a date.
        "cta": open_now and bool(it["sources"]),
    }


def chip_html(r, today=None):
    """The date chip. Its prefix comes from the role of the date it shows, so
    "by" can never again be stuck on another body's vote.

    `today` is optional and only decides whether a cross-year date carries its
    year, per mon_day."""
    d = r["headline"]
    if not d:
        return f'<span class="chip" style="color:var(--mute)">{esc(STATUS_LABEL[r["status"]])}</span>'
    return (f'<span class="chip days" data-date="{d["date"]}">'
            f'{ROLE_PREFIX[d["kind"]]} {mon_day(d["date"], today)}</span>')


def nearest_headline(items, today):
    """The docket-wide NEXT DATE stat. It reads the same resolved headline the
    closing-soon cards read, so the page header and the marquee card cannot
    disagree (rule 5). This understates by design: on 2026-07-29 it shows the
    AIDEA comment close, AUG 19, and not the Houston City Council's AUG 13
    vote, which is genuinely sooner but is a different body on a different
    question and is not what this page is asking anyone to act on. That vote
    stays fully visible on its item's timeline rail."""
    ds = sorted((d for d in (resolve(it, today)["headline"] for it in items) if d),
                key=lambda d: d["date"])
    return ds[0] if ds else None


def open_count(items, today):
    """How many doors are open RIGHT NOW, not how many the ledger last said
    were open. Counts the resolved access so the stat drops the morning a
    comment window shuts."""
    return sum(1 for it in items if resolve(it, today)["access"] == "open")


def home_cards(dated, today, n=3):
    """The homepage's card set. SELECTION prefers every open door; ORDER stays
    the order of the dates the cards print.

    Why this is not just dated[:n] (2026-08-05). The stat directly above these
    cards counts open doors with open_count(), and the cards were selected by
    soonest date alone, so the two disagreed the moment a milestone outranked a
    door. On 2026-08-05 the homepage said 02 DOORS OPEN TO YOU and showed one,
    because two Aug 10 milestones (an Air Force proposal date and a legislative
    convening) sat ahead of the Aug 28 Dixon Glacier comment close. A milestone
    is context and a door is the only thing on this page a reader can act on,
    so a door never loses a slot to one. The maintainer counted the cards and
    caught it, which is the check this function replaces.

    Selection and order are two different questions, and the first version of
    this function answered both with one list. Returning the doors first put
    AUG 19, AUG 28, AUG 10 under a heading that promises the nearest deadlines,
    and docket_dates_check caught it, correctly. That gate has been standing
    since 2026-07-21 against exactly this, a card strip whose printed dates run
    out of order under that heading. So choose door-first, then hand the chosen
    set back in `dated` order, which is date order. Both readings survive: the
    doors are all there for the stat to be true, and the dates climb for the
    heading to be true.
    """
    door = [it for it in dated if resolve(it, today)["access"] == "open"]
    rest = [it for it in dated if it not in door]
    chosen = {id(it) for it in (door + rest)[:n]}
    return [it for it in dated if id(it) in chosen]


def _decolon(text):
    """Remove colons from prose the way prose_colon_gate counts them.

    The gate exempts exactly two things, clock times and URLs, then fails the
    build on any colon left over. Replacing ": " was not the same rule: copy
    like "SB 250:the vote" or a bare "Note:x" sailed through and took the
    nightly ship down with sys.exit(1) at the gate. Match the gate's own
    exemptions instead of approximating them."""
    keep = re.compile(r"https?://\S+|\d{1,2}:\d{2}")
    out, at = [], 0
    for m in keep.finditer(text):
        out.append(re.sub(r"\s*:\s*", ", ", text[at:m.start()]))
        out.append(m.group(0))
        at = m.end()
    out.append(re.sub(r"\s*:\s*", ", ", text[at:]))
    return "".join(out)

def house(text):
    """House style, applied to text this generator pulls out of a run.

    Slide copy is written to the house rules, but claims.json quotes sources
    verbatim and a source is free to use an em dash and curly quotes. Those
    would fail the punctuation gate and take the whole build down, so they are
    normalized here rather than left to break a ship at midnight."""
    if not text:
        return ""
    for bad, good in (("—", ", "), ("–", ", "),
                      ("‘", "'"), ("’", "'"),
                      ("“", '"'), ("”", '"')):
        text = text.replace(bad, good)
    text = BANNED.sub("", text)                 # anything left (emoji) goes
    text = " ".join(_decolon(text).split())
    # A dash sitting between spaces leaves "a , b" once it becomes a comma.
    text = re.sub(r"\s+([,.;])", r"\1", text)
    return text.rstrip(" ,:")

def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


# ---------- grain tile (seeded, like AK.grainTile) ----------

def grain_data_uri(size=110, strength=26, seed=11):
    try:
        from PIL import Image
    except ImportError:
        return ""
    rng = random.Random(seed)
    im = Image.new("L", (size, size))
    im.putdata([128 + rng.randint(-strength, strength) for _ in range(size * size)])
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


# ---------- Alaska map (Albers equal-area conic, the house projection) ----------

def albers(lon, lat, lon0=-154.0, p1=55.0, p2=65.0, lat0=63.0):
    rad = math.radians
    n = (math.sin(rad(p1)) + math.sin(rad(p2))) / 2.0
    C = math.cos(rad(p1)) ** 2 + 2.0 * n * math.sin(rad(p1))
    rho0 = math.sqrt(C - 2.0 * n * math.sin(rad(lat0))) / n
    rho = math.sqrt(max(0.0, C - 2.0 * n * math.sin(rad(lat)))) / n
    dlon = ((lon - lon0 + 540.0) % 360.0) - 180.0
    th = n * rad(dlon)
    return rho * math.sin(th), rho0 - rho * math.cos(th)


def alaska_paths(max_points=3000, keep_rings=16):
    geo = json.loads((REPO / "assets/geo/alaska-state.geo.json").read_text())
    g = geo["features"][0]["geometry"]
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    rings = sorted((r[0] for r in polys), key=len, reverse=True)[:keep_rings]
    total = sum(len(r) for r in rings)
    step = max(1, total // max_points)
    out = []
    for r in rings:
        pts = [albers(lon, lat) for lon, lat in r[::step]]
        if len(pts) >= 8:
            out.append(pts)
    return out


def graticule_paths(lon_step=10, lat_step=5):
    paths = []
    for lon in range(-180, -125, lon_step):
        paths.append([albers(lon, lat / 2.0) for lat in range(102, 145)])
    for lat in range(50, 75, lat_step):
        paths.append([albers(lon / 2.0, lat) for lon in range(-360, -249, 2)])
    return paths


def fit_transform(paths, w, h, pad):
    xs = [p[0] for path in paths for p in path]
    ys = [p[1] for path in paths for p in path]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    s = min((w - 2 * pad) / (x1 - x0), (h - 2 * pad) / (y1 - y0))
    ox = (w - (x1 - x0) * s) / 2.0
    oy = (h - (y1 - y0) * s) / 2.0
    def T(p):
        return ((p[0] - x0) * s + ox, h - ((p[1] - y0) * s + oy))
    return T


def path_d(paths, T, close=True):
    z = " Z" if close else ""
    return " ".join(
        "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in (T(p) for p in path)) + z
        for path in paths)


PIN_COLOR = {"open": "#3ce6b4", "indirect": "#8da2be", "closed": "#f2a43a"}

# The transmission backbone, drawn under the pins. Almost every decision on this
# docket is really a decision about this grid, so without it the pins look like
# a coincidence: four of them cluster on the Railbelt because that is where the
# power is, and the map should say so rather than leave the reader to know it.
#
# Three weights, because the difference between a 69 kV line and the 230 kV
# Anchorage ring is the difference between serving a town and carrying a load.
GRID_TIERS = [("t1", 69.0, 138.0), ("t2", 138.0, 230.0), ("t3", 230.0, 1e9)]


LAYER_FILES = {
    "grid": "ak-transmission-69kv.geo.json",
    "gen": "ak-generation-20mw.geo.json",
    "taps": "ak-taps.geo.json",
}


@lru_cache(maxsize=None)
def layer_data(name):
    """A layer's asset, or None. Cached: one build asked for the same three
    files seven times, parsing each from disk on every call. A missing context layer must never break the
    docket, so every caller treats absence as "do not draw and do not offer"."""
    src = REPO / "assets/geo" / LAYER_FILES[name]
    if not src.exists():
        return None
    try:
        return json.loads(src.read_text())
    except (ValueError, OSError):
        return None


def available_layers():
    """Which layers can actually be drawn. The page asks before it offers a
    toggle for something that would not appear."""
    return [k for k in ("grid", "gen", "taps") if layer_data(k)]


def _polyline(segs, T):
    return " ".join("M" + " L".join("%.1f,%.1f" % T(albers(x, y)) for x, y in seg)
                    for seg in segs if len(seg) >= 2)


def grid_paths(T):
    """Transmission projected through the map's own transform, split into voltage
    tiers so weight can carry voltage."""
    d = layer_data("grid")
    if not d:
        return []
    lines = d.get("lines", [])
    out = []
    for tier, lo, hi in GRID_TIERS:
        segs = [L["pts"] for L in lines if lo <= L.get("kv", 0) < hi]
        if segs:
            out.append((tier, _polyline(segs, T)))
    return out


def taps_path(T):
    d = layer_data("taps")
    return _polyline(d.get("lines", []), T) if d else ""


def generation_marks(T):
    """Plants as circles with area proportional to nameplate capacity, which is
    the honest encoding: doubling the megawatts doubles the ink, where doubling
    the radius would quadruple it and overstate the big plants.

    Floored at 3.2 so the smallest kept plant is still a target a thumb can hit
    on a phone, since most readers are on one."""
    d = layer_data("gen")
    if not d:
        return ""
    out = []
    for p in d.get("plants", []):
        x, y = T(albers(p["at"][0], p["at"][1]))
        # Scaled so the biggest plant in Alaska, Sullivan at 309 MW, lands near
        # 16px rather than 24. At 24 the Cook Inlet plants merged into one beige
        # mass that swallowed two pins, which is the opposite of informative.
        r = max(2.8, 0.92 * math.sqrt(p.get("mw", 0)))
        out.append('<g class="mk" data-x="%.1f" data-y="%.1f" transform="translate(%.1f,%.1f)">'
                   '<circle class="gen" cx="0" cy="0" r="%.1f"><title>%s, %g MW, %s</title>'
                   '</circle></g>'
                   % (x, y, x, y, r, esc(p.get("n", "")), p.get("mw", 0), esc(p.get("src", ""))))
    return "".join(out)


def map_svg(ordered_items, today=None, w=1000, h=620):
    located = [(n, it) for n, it
               in enumerate((i for i in ordered_items if i.get("location")), 1)]
    coast = alaska_paths()
    T = fit_transform(coast, w, h, 44)
    coast_d = path_d(coast, T)
    grat_d = path_d(graticule_paths(), T, close=False)

    # THE DOT NEVER MOVES. It sits on the projected coordinate and nothing is
    # allowed to nudge it, because a pin that has drifted for the sake of tidy
    # spacing is a map telling a small lie. Only the LABEL is placed for
    # legibility, and any label that had to move is tethered to its dot by a
    # visible line, which is how a paper atlas has always handled this.
    #
    # What this replaced: a relaxation pass that pushed every pin apart to a
    # 34px floor. At this scale 1px is about 3.7 km, so that floor was 125 km.
    # Two docket items sharing one coordinate ended up drawn 78 miles apart.
    anchors = [T(albers(it["location"]["lon"], it["location"]["lat"])) for _, it in located]

    # Items at one coordinate are ONE place, so they get one dot carrying every
    # number, rather than being spread out to look like several places.
    groups = []   # (x, y, [(n, item), ...])
    for (n, it), (x, y) in zip(located, anchors):
        for g in groups:
            if math.hypot(g[0] - x, g[1] - y) < 2.0:
                g[2].append((n, it))
                break
        else:
            groups.append((x, y, [(n, it)]))

    # Label placement. Width comes from how many numbers the badge carries AND
    # how wide the widest of them is. The slot used to be a flat 15.0 px, which
    # is narrower than two digits of the face the badge actually sets: .pinnum is
    # JBMono at 13.5px and JetBrains Mono advances 0.6em, so a two-digit number
    # measures 16.2 px and two of them abutted with no gap at all. On the phone
    # map that rendered items 13 and 15 as the single number 1315. A slot has to
    # be at least as wide as the thing standing in it.
    # The gap is also the TAP TARGET, which is why it is 9.0 and not the 5.0 it
    # shipped at until 2026-09-09. On a shared-coordinate badge each number is
    # its own link, and a link's slot is the only ground it may claim, because
    # anything wider steals the tap belonging to the number beside it. Measured
    # on a 390px phone that day, a one-digit slot gave a 9 by 19 CSS px target
    # and a two-digit slot 17 by 19, against a finger that needs about 44. The
    # slot is now the full 28-unit height of the badge and four units wider.
    PIN_CH = 8.1        # JBMono advance at the 13.5px set in .pinnum
    PIN_GAP = 9.0       # visible air between neighbouring numbers, and the tap
    def slot_w(g):
        return PIN_CH * max(len(str(n)) for n, _ in g[2]) + PIN_GAP
    def badge_w(g):
        return 28.0 if len(g[2]) == 1 else 20.0 + slot_w(g) * len(g[2])
    # A displaced label has to clear its own dot, or the badge covers the dot and
    # the tether it is meant to disclose, and the reader is back to trusting a
    # badge that has quietly moved. LEAD_MIN is measured from the dot, so at a
    # badge radius of 14 there is always visible tether between the two.
    LEAD_MIN = 27.0
    # the highest a badge's centre may sit: the coast's top edge plus half a badge
    BADGE_TOP = min(T(p)[1] for ring in coast for p in ring) + 14.0
    # LABELS PART SIDEWAYS BEFORE THEY PART UP OR DOWN (2026-10-18). Height is
    # the scarce axis of the phone fit: a landscape phone gives the map a 702 by
    # 219 px frame in which Alaska fills only about a third of the width, and the
    # marks scale about four times faster than the map there, so every unit a
    # badge is pushed above or below its dot costs the state height while width
    # is spare. A push straight along the line between two labels made the
    # settled layout depend on the order of the groups, which is the docket's
    # numbering and so changes with the build date: the same ledger built at
    # 2026-07-25 left Alaska at 65 percent of that frame and at 2026-10-18 at 48
    # (Soldotna's badge 58 units under its dot, Fairbanks's 50 over it, no zoom
    # above the 0.28 floor fitting both). So a collision is resolved along the
    # separating direction with its vertical part damped by PUSH_Y. Distance is
    # still measured as a true circle, so every badge still clears every other.
    # Measured with the page's own fit over every build date July 25th to
    # October 18th, and at three of them with each located item dropped in
    # turn: at 0.1 the landscape height fill never fell below 65 percent (the
    # floor is 55). At 1.0 it fell to 48 on 12 of 29 sampled dates, and at 0.3
    # one dropped item still left it at 48. The portrait phones, which are bound
    # by width, kept 93 to 97 percent of it.
    PUSH_Y = 0.1
    labels = [[g[0], g[1]] for g in groups]
    for _ in range(12):
        for _ in range(40):                       # push labels off each other
            moved = False
            for a in range(len(groups)):
                for b in range(a + 1, len(groups)):
                    need = (badge_w(groups[a]) + badge_w(groups[b])) / 2.0 + 6.0
                    dx = labels[b][0] - labels[a][0]; dy = labels[b][1] - labels[a][1]
                    dist = max(0.001, math.hypot(dx, dy))
                    if dist < need:
                        push = (need - dist) / 2.0
                        sep = max(0.001, math.hypot(dx, dy * PUSH_Y))
                        ux, uy = dx / sep, dy * PUSH_Y / sep
                        if abs(dx) < 1 and abs(dy) < 1: ux, uy = 0.0, 1.0
                        labels[a][0] -= ux * push; labels[a][1] -= uy * push
                        labels[b][0] += ux * push; labels[b][1] += uy * push
                        moved = True
            if not moved:
                break
        # then push any label that moved at all out far enough to be readable
        for i, g in enumerate(groups):
            dx = labels[i][0] - g[0]; dy = labels[i][1] - g[1]
            dist = math.hypot(dx, dy)
            if 0.5 < dist < LEAD_MIN:
                ux, uy = dx / dist, dy / dist
                labels[i][0] = g[0] + ux * LEAD_MIN
                labels[i][1] = g[1] + uy * LEAD_MIN
        # NO BADGE RISES ABOVE THE STATE (2026-10-05). A displaced label may not
        # climb past the coastline's northern edge, because the phone fit frames
        # the union of the coast and every badge's reach, and one badge hung
        # over the Beaufort Sea makes that union taller than the state. The
        # Prudhoe Bay item landed 14 units from the North Slope pin already
        # there, relaxation pushed its badge 44 units up, and on a landscape
        # phone the home view zoomed out until Alaska filled 24 percent of the
        # frame (tests/mobile_docket_map.js, iPhone 13 landscape). A clamped
        # label keeps its tether length by moving sideways instead.
        for i, g in enumerate(groups):
            dx = labels[i][0] - g[0]; dy = labels[i][1] - g[1]
            if math.hypot(dx, dy) > 0.5 and labels[i][1] < BADGE_TOP:
                labels[i][1] = BADGE_TOP
                dy = BADGE_TOP - g[1]
                side = math.sqrt(max(0.0, LEAD_MIN * LEAD_MIN - dy * dy))
                if abs(dx) < side:
                    labels[i][0] = g[0] + (1.0 if dx >= 0 else -1.0) * side

    # A BADGE THAT SETS THE PHONE FRAME'S HEIGHT LOOKS FOR A SHORTER SPOT
    # (2026-10-15, No.87). The phone fit frames the coast and every badge's
    # reach, and it scales the reach by the mark scale while the dots scale only
    # by the zoom, so on a short landscape frame a badge hung far below (or
    # above) its dot is what shrinks the state. One Enstar item opening for
    # comment renumbered the badges, the relaxation settled with a Southcentral
    # badge 52 units under its dot, and Alaska fell from 57 to 52 percent of an
    # iPhone 13 landscape frame (tests/mobile_docket_map.js). So, after the
    # relaxation: for every displaced badge, try the other tethered spots
    # around its dot (any angle, tethers up to 2.2 times
    # as long), and move one only when the spot is clear of every other badge,
    # under BADGE_TOP, the frame's vertical need strictly shrinks and its
    # horizontal need (what binds a portrait phone) does not grow. Dots never
    # move and every moved badge keeps its disclosed tether. KK and MS approximate the
    # zoom and mark scale of that landscape fit, read off the measured fill of
    # its 702 by 219 px frame: about 0.3 and 1.5.
    KK, MS = 0.3, 1.5
    coast_y0 = min(T(p)[1] for ring in coast for p in ring)
    coast_y1 = max(T(p)[1] for ring in coast for p in ring)
    def vneed(ls):
        lo, hi = coast_y0 * KK, coast_y1 * KK
        for (gx, gy, _m), (lx, ly) in zip(groups, ls):
            up = max(DOT_R0, gy - ly + 14.0); dn = max(DOT_R0, ly - gy + 14.0)
            lo = min(lo, gy * KK - up * MS); hi = max(hi, gy * KK + dn * MS)
        return hi - lo
    DOT_R0 = 3.4
    coast_x0 = min(T(p)[0] for ring in coast for p in ring)
    coast_x1 = max(T(p)[0] for ring in coast for p in ring)
    def hneed(ls, kk=KK, ms=MS):         # a portrait phone is bound by WIDTH, so this must never grow
        lo, hi = coast_x0 * kk, coast_x1 * kk
        for g, (lx, ly) in zip(groups, ls):
            hw = badge_w(g) / 2.0
            lf = max(DOT_R0, g[0] - lx + hw); rt = max(DOT_R0, lx - g[0] + hw)
            lo = min(lo, g[0] * kk - lf * ms); hi = max(hi, g[0] * kk + rt * ms)
        return hi - lo
    def free(i, c, ls):
        if c[1] < BADGE_TOP:
            return False
        for j in range(len(groups)):
            if j != i and math.hypot(ls[j][0] - c[0], ls[j][1] - c[1]) < (badge_w(groups[i]) + badge_w(groups[j])) / 2.0 + 6.0:
                return False
        return True
    for _ in range(len(groups)):
        base = vneed(labels); hbase = hneed(labels)
        best = None
        for i, g in enumerate(groups):
            dx = labels[i][0] - g[0]; dy = labels[i][1] - g[1]
            L = math.hypot(dx, dy)
            if L <= 0.5:
                continue
            for f in (1.0, 1.4, 1.8, 2.2):
                for deg in range(0, 360, 15):
                    t = math.radians(deg)
                    c = (g[0] + math.cos(t) * L * f, g[1] - math.sin(t) * L * f)
                    if not free(i, c, labels):
                        continue
                    trial = [list(l) for l in labels]; trial[i] = [c[0], c[1]]
                    v = vneed(trial)
                    if v < base - 0.5 and hneed(trial) <= hbase + 0.01 and (best is None or v < best[0]):
                        best = (v, i, c)
        if best is None:
            break
        labels[best[1]] = [best[2][0], best[2][1]]

    # AND THE SAME SEARCH FOR WIDTH (2026-12-25, No.143). A portrait phone 320
    # px wide is bound by width, and a badge hung far east or west of its dot
    # sets that frame the way a low badge sets a landscape one. One Eielson
    # date moving the item up the list renumbered the badges and left three
    # pins off a Galaxy S9+ frame. So a displaced badge may also move to a
    # tethered spot that strictly shrinks the horizontal need while the
    # vertical need does not grow. The need is read at the narrow phone's own
    # fit, the 0.28 zoom floor with the badge at its 24 px floor (a mark scale
    # of about 1.45 in a 288 px frame), and the landscape width may not grow
    # either. Dots never move.
    PK, PM = 0.28, 1.45
    for _ in range(len(groups)):
        base = hneed(labels, PK, PM); vbase = vneed(labels); lbase = hneed(labels)
        best = None
        for i, g in enumerate(groups):
            dx = labels[i][0] - g[0]; dy = labels[i][1] - g[1]
            L = math.hypot(dx, dy)
            if L <= 0.5:
                continue
            # Shorter tethers too, down to LEAD_MIN, because a badge pushed far
            # out by the relaxation is the one that sets the width.
            for f in (0.3, 0.45, 0.6, 0.8, 1.0, 1.4, 1.8, 2.2):
                if L * f < LEAD_MIN:
                    continue
                for deg in range(0, 360, 15):
                    t = math.radians(deg)
                    c = (g[0] + math.cos(t) * L * f, g[1] - math.sin(t) * L * f)
                    if not free(i, c, labels):
                        continue
                    trial = [list(l) for l in labels]; trial[i] = [c[0], c[1]]
                    hv = hneed(trial, PK, PM)
                    if (hv < base - 0.5 and vneed(trial) <= vbase + 0.01 and hneed(trial) <= lbase + 0.01
                            and (best is None or hv < best[0])):
                        best = (hv, i, c)
        if best is None:
            break
        labels[best[1]] = [best[2][0], best[2][1]]

    # Three layers, because a dot hidden under a NEIGHBOUR's badge is just as
    # useless as one hidden under its own. Tethers at the back, badges over
    # them, and the dots last so nothing can ever cover the one mark on this
    # map that is telling the literal truth about where something is.
    #
    # Every mark is emitted as a MARKER: a <g class="mk"> that carries its map
    # coordinate in data-x and data-y and draws its contents around its own
    # origin. Geometry lives in a separate group that the zoom scales, markers
    # get repositioned instead of resized. Without that, fitting the view to the
    # pins on a phone would blow the badges up to the size of boroughs, and on a
    # 390px screen the marks also have to be scaled UP rather than down.
    #
    # With no script the transform below is already the correct unzoomed
    # position, so the map is complete and clickable before anything runs.
    # HOW FAR A MARK'S INK REACHES PAST ITS OWN ANCHOR, measured and carried
    # rather than guessed at the other end (2026-09-09). The fit routine in
    # site_build has to leave room for a badge that is drawn at an offset from
    # the dot it belongs to, and it used to reserve a flat 45 units on all four
    # sides for it. That number was only ever true of the marks that existed
    # when it was written. A three-member badge is 71 units wide, so its half
    # width plus a 27-unit tether reaches 64 to the side, and widening the tap
    # slots on 2026-09-09 pushed the two-member badges past 45 as well. Three
    # pins then hung off the frame on a narrow phone and a landscape one, which
    # is a thing the fit can't notice, because a constant can't be wrong in a
    # way that a constant can detect.
    #
    # So each pin marker states its OWN reach, left, right, up and down, in
    # unzoomed units and asymmetric because the geometry is. A wide badge hung
    # to the west reserves width to the west and nothing to the east. Marks are
    # repositioned rather than resized, so these are the true extents at every
    # zoom once multiplied by the mark scale.
    def mk(layer, x, y, body, cls="", ink=None):
        d = f' data-ink="{ink[0]:.1f},{ink[1]:.1f},{ink[2]:.1f},{ink[3]:.1f}"' if ink else ""
        layer.append(f'<g class="mk{(" " + cls) if cls else ""}" data-x="{x:.1f}" '
                     f'data-y="{y:.1f}"{d} transform="translate({x:.1f},{y:.1f})">{body}</g>')

    # The dot on the anchor is r 3.4, so a mark never reserves less than that
    # even when its badge sits entirely to one side. The open-window pulse
    # animates out to r 26 and is deliberately NOT counted: it is a fading
    # decorative halo, and reserving for it on every live pin would shrink
    # Alaska for ink that is transparent most of the time.
    DOT_R = 3.4

    def ink_reach(ox, oy, hx, hy):
        return (max(DOT_R, hx - ox), max(DOT_R, hx + ox),
                max(DOT_R, hy - oy), max(DOT_R, hy + oy))

    # A pulsing pin promises the reader a comment window is open RIGHT NOW, so
    # it reads the resolved access, not the ledger's. Without today it cannot
    # resolve and falls back to the stored value.
    def acc(it):
        return resolve(it, today)["access"] if today else it["public_access"]

    leads, badges, dots = [], [], []
    for g, (lx, ly) in zip(groups, labels):
        ax, ay, members = g
        first = members[0][1]
        c = PIN_COLOR[acc(first)]
        ox, oy = lx - ax, ly - ay          # badge offset, constant in screen units
        # The status classes ride on the tether and the dot as well as the badge,
        # so a filter that dims a pin dims the whole mark rather than leaving an
        # orphan dot and a line pointing at nothing.
        acls = "pinmk " + " ".join(sorted({"a-" + acc(it) for _, it in members}))
        # Any member being open earns the pulse, so a live decision still reads
        # as live when it shares a coordinate with a settled one.
        if any(acc(it) == "open" for _, it in members):
            mk(leads, ax, ay,
               f'<circle cx="0" cy="0" r="8" fill="none" stroke="{PIN_COLOR["open"]}" '
               f'stroke-width="1.6" opacity="0.8">'
               f'<animate attributeName="r" values="8;26" dur="2.8s" repeatCount="indefinite"/>'
               f'<animate attributeName="opacity" values="0.8;0" dur="2.8s" repeatCount="indefinite"/>'
               f'</circle>', cls=acls, ink=(8.8, 8.8, 8.8, 8.8))
        # The tether and the dot exist only when the label had to move. An
        # undisplaced badge is already sitting on the coordinate, so a dot under
        # it would just collide with its own number.
        if math.hypot(ox, oy) > 3.0:
            # The tether runs from the dot to the badge, so it reaches exactly
            # as far as the offset and only in that direction.
            mk(leads, ax, ay, f'<line class="pinlead" x1="0" y1="0" x2="{ox:.1f}" '
                              f'y2="{oy:.1f}" stroke="{c}"/>', cls=acls,
               ink=ink_reach(ox / 2.0, oy / 2.0, abs(ox) / 2.0, abs(oy) / 2.0))
            mk(dots, ax, ay, f'<circle class="pindot" cx="0" cy="0" r="3.4" fill="{c}"/>',
               cls=acls, ink=(DOT_R, DOT_R, DOT_R, DOT_R))
        if len(members) == 1:
            n, it = members[0]
            # r 17 and not r 14 for the hit ring, which is the drawn badge's own
            # radius. The collision solver holds single badges at least 34 units
            # apart centre to centre, so two 17-unit rings meet and never
            # overlap, and the target grows from about 30 to about 36 CSS px on
            # a phone without any pin claiming ground next door.
            body = (f'<a href="#{esc(it["id"])}" aria-label="{esc(it["title"])}">'
                    f'<circle class="pintap" cx="{ox:.0f}" cy="{oy:.0f}" r="17" '
                    f'fill="transparent" pointer-events="all"/>'
                    f'<circle class="pinbadge" cx="{ox:.0f}" cy="{oy:.0f}" r="14" fill="#050b16" '
                    f'stroke="{c}" stroke-width="2.6"/><text x="{ox:.0f}" y="{oy + 5:.0f}" '
                    f'text-anchor="middle" class="pinnum" fill="{c}">{n}</text></a>')
            # The hit ring at r 17 is the widest thing here. The drawn badge is
            # r 14 under a 2.6 stroke, so its ink stops at 15.3.
            mk(badges, ax, ay, body, cls=acls, ink=ink_reach(ox, oy, 17.0, 17.0))
        else:
            bw = badge_w(g)
            x0 = ox - bw / 2.0
            parts = [f'<rect x="{x0:.0f}" y="{oy - 14:.0f}" width="{bw:.0f}" height="28" rx="14" '
                     f'fill="#050b16" stroke="{c}" stroke-width="2.6"/>',
                     # No colon and no item titles in here. This is visible prose to
                     # the build's colon gate, and a title can carry a colon of its own.
                     f'<title>{len(members)} decisions at '
                     f'{esc(first["location"]["name"])}</title>']
            sw = slot_w(g)
            for i, (n, it) in enumerate(members):
                tx = x0 + 10.0 + sw * i + sw / 2.0
                # The hit rect comes FIRST and inside the anchor, so the link
                # owns its whole slot rather than the glyph alone. fill is a
                # colour and not none, and pointer-events is forced, because a
                # shape with no paint is not hit-tested under the default
                # visiblePainted and the target would silently stay the glyph.
                parts.append(
                    f'<a href="#{esc(it["id"])}" aria-label="{esc(it["title"])}">'
                    f'<rect class="pintap" x="{tx - sw / 2.0:.1f}" y="{oy - 14:.0f}" '
                    f'width="{sw:.1f}" height="28" fill="transparent" '
                    f'pointer-events="all"/>'
                    f'<text x="{tx:.0f}" y="{oy + 5:.0f}" text-anchor="middle" class="pinnum" '
                    f'fill="{PIN_COLOR[acc(it)]}">{n}</text></a>')
            # The pill is bw wide and 28 tall, centred on the offset, and its
            # 2.6 stroke straddles that edge, so the ink stops 1.3 outside it.
            mk(badges, ax, ay, "".join(parts), cls=acls,
               ink=ink_reach(ox, oy, bw / 2.0 + 1.3, 15.3))
    pins = leads + badges + dots
    grid = "".join(f'<path class="gx gx-{tier}" d="{d}"/>' for tier, d in grid_paths(T))
    _taps_d = taps_path(T)
    taps = f'<path class="tp" d="{_taps_d}"/>' if _taps_d else ""
    gen = generation_marks(T)
    caption = "".join(
        f'<a class="mapkey" href="#{esc(it["id"])}"><b class="k-{acc(it)}">{n}</b>'
        f'<span>{esc(it["location"]["name"])}</span></a>'
        for n, it in located)
    svg = f"""<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Map of Alaska with every tracked decision pinned">
<defs>
  <filter id="coastglow" x="-20%" y="-20%" width="140%" height="140%">
    <feGaussianBlur stdDeviation="5" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <radialGradient id="landfill" cx="60%" cy="30%" r="90%">
    <stop offset="0%" stop-color="#0d2038"/><stop offset="100%" stop-color="#081426"/>
  </radialGradient>
</defs>
<g id="mzoom">
  <path d="{grat_d}" fill="none" stroke="rgba(110,165,255,0.07)" stroke-width="1"/>
  <path class="coast" d="{coast_d}" fill="url(#landfill)" stroke="#5ac8f0" stroke-width="1.5" filter="url(#coastglow)"/>
  <g class="lyr lyr-taps" aria-hidden="true">{taps}</g>
  <g class="lyr lyr-grid" aria-hidden="true">{grid}</g>
</g>
<g class="lyr lyr-gen">{gen}</g>
{''.join(pins)}
</svg>"""
    return svg, caption


# ---------- door glyphs (the four rooms, from slide 8) ----------

def door_svg(access):
    if access == "open":
        return """<svg class="door" viewBox="0 0 44 56" aria-hidden="true">
<polygon points="30,6 44,50 10,46" fill="rgba(255,199,44,0.13)"/>
<rect x="7" y="4" width="26" height="48" rx="2" fill="none" stroke="#ffc72c" stroke-width="2.4"/>
<polygon points="9,6 22,12 22,48 9,50" fill="#12233a" stroke="#ffc72c" stroke-width="1.6"/>
<rect x="24" y="12" width="7" height="36" fill="#ffda6e" opacity="0.55"/>
</svg>"""
    if access == "closed":
        return """<svg class="door" viewBox="0 0 44 56" aria-hidden="true">
<rect x="7" y="4" width="26" height="48" rx="2" fill="none" stroke="#f2a43a" stroke-width="2"/>
<rect x="10" y="7" width="20" height="42" fill="#141311" stroke="#8a6030" stroke-width="1.2"/>
<circle cx="26" cy="30" r="2" fill="#f2a43a"/>
<line x1="7" y1="4" x2="33" y2="52" stroke="#f2a43a" stroke-width="1.2" opacity="0.5"/>
</svg>"""
    return """<svg class="door" viewBox="0 0 44 56" aria-hidden="true">
<rect x="7" y="4" width="26" height="48" rx="2" fill="none" stroke="#8da2be" stroke-width="2"/>
<rect x="10" y="7" width="20" height="42" fill="#0c1c30" stroke="#3a5f84" stroke-width="1.2"/>
<circle cx="26" cy="30" r="2" fill="#8da2be"/>
</svg>"""


# ---------- page assembly ----------

def rail_html(it, today):
    stops = []
    dates = sorted(it["key_dates"], key=lambda x: x["date"])
    all_past = all(parse_date(d["date"], it["id"]) < today for d in dates)
    today_placed = all_past  # if all past, TODAY caps the rail at the end
    for d in dates:
        dd = parse_date(d["date"], it["id"])
        cls = "future" if dd >= today else "past"
        if d["kind"] in ("deadline", "vote"):
            cls += " hard"
        if not today_placed and dd >= today:
            stops.append('<div class="stop now" aria-hidden="true"><span class="dot"></span>'
                         '<span class="d">TODAY</span></div>')
            today_placed = True
        stops.append(
            f'<div class="stop {cls}"><span class="dot"></span>'
            f'<span class="d">{mon_day(d["date"], today)}</span>'
            f'<span class="l">{esc(d["label"])}</span></div>')
    if dates and all_past:
        stops.append('<div class="stop now" aria-hidden="true"><span class="dot"></span>'
                     '<span class="d">TODAY</span></div>')
    solo = ' solo' if len(stops) == 1 else ''
    return f'<div class="rail{solo}">{"".join(stops)}</div>'


def item_html(it, today, num, prefix=""):
    """One docket entry. `prefix` is the path from the rendering page to
    /docket/, so the entry can link to that decision's own canonical page.
    Empty on the docket page itself, which already sits at /docket/."""
    r = resolve(it, today)
    chip = chip_html(r, today)
    srcs = " &middot; ".join(
        f'<a href="{esc(s["url"])}" rel="noopener">{esc(s["outlet"])}</a>' for s in it["sources"])
    hist = it["history"][-1] if it["history"] else None
    hist_html = (f'<div class="hist">{esc(hist["date"])} &middot; {esc(hist["note"])}</div>' if hist else "")
    # Rule 2: this label reads its own action's deadline and nothing else.
    # Rule 3: no deadline, no date. A call to action with no date is fine;
    # one with a confident wrong date is the thing being fixed here.
    # Rule 6: the verb comes from the item, because not every open room is a
    # written comment window.
    act = cta_html(it, r, esc, lambda v: mon_day(v, today), "gold sm")
    act_line = f"    {act}\n" if act else ""
    hist_line = f"    {hist_html}\n" if hist_html else ""
    return f"""<article class="item a-{r["access"]}" id="{esc(it["id"])}" data-reveal>
  <div class="doorcol">{door_svg(r["access"])}<span class="num">{num:02d}</span></div>
  <div class="body">
    <div class="top">
      <span class="badge b-{r["access"]}">{ACCESS_LABEL[r["access"]]}</span>
      <span class="chip kind">{esc(KIND_LABEL[it["kind"]]).upper()}</span>
      {chip}
    </div>
    <h3><a class="proselink" href="{prefix}{esc(it["id"])}/">{esc(it["title"])}</a></h3>
    <div class="who">DECIDES &middot; {esc(it["decider"]).upper()}</div>
    <p>{esc(it["summary"])}</p>
    <div class="access">{esc(it["access_note"])}</div>
    {rail_html(it, today)}
{act_line}    <div class="srcs">Sources &middot; {srcs}</div>
{hist_line}    <div class="ctarow"><a class="cta ghost sm" href="{prefix}{esc(it["id"])}/">
      THE FULL RECORD ON THIS DECISION</a></div>
  </div>
</article>"""


def card_html(it, today, prefix=""):
    r = resolve(it, today)
    d = r["headline"]
    # Rule 3 again: with no resolved date the card keeps its headline and its
    # status and simply carries no date, rather than borrowing a nearby one.
    when = (f'<div class="big" data-days="{d["date"]}">{mon_day(d["date"], today)}</div>'
            f'<div class="when chip days" data-date="{d["date"]}">'
            f'{ROLE_PREFIX[d["kind"]]} {mon_day(d["date"], today)}</div>') if d else ""
    who = esc(d["label"]).upper() if d else esc(STATUS_LABEL[r["status"]]).upper()
    return f"""<a class="card a-{r["access"]}" href="{prefix}#{esc(it["id"])}" data-reveal>
  <div class="cardtop"><span class="badge b-{r["access"]}">{ACCESS_LABEL[r["access"]]}</span></div>
  {when}
  <h3>{esc(it["title"])}</h3>
  <div class="who">{who}</div>
</a>"""




POLARIS = ('<svg class="polaris" viewBox="-10 -10 20 20" aria-hidden="true">'
           '<path d="M0,-9 L2.2,-2.2 L9,0 L2.2,2.2 L0,9 L-2.2,2.2 L-9,0 L-2.2,-2.2 Z" fill="#ffc72c"/></svg>')




def main():
    # This module is the shared library: projection, date roles, docket
    # components, house style and the gates. It builds no page of its own.
    # The retired single-page build() lived here with its own CSS and JS,
    # 290 lines forked from the live ones and drifted, so a maintainer could
    # edit the wrong stylesheet and change nothing on the site. Deleted; the
    # CLI has delegated to site_build since, and still does.
    import site_build
    site_build.main()


if __name__ == "__main__":
    main()
