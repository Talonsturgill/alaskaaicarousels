#!/usr/bin/env python3
"""aggregate_check.py -- re-derive every AGGREGATE number printed on a slide.

WHY THIS EXISTS
    Run 2026-08-02, slide 04 printed "FIVE STATE POSTINGS, 22 TO 31 JUL". It
    counted a federal Air Force industry day (C22, eielson.af.mil) as a state
    posting, and it contradicted slide 09 of the same deck, which said four.
    qa.py PASSED. copy_sync_check PASSED. claims_check PASSED. A pixel critic
    caught it by reading. The same run's fact-checker had already killed an
    "eight days" span for exactly this class of error, so the run knew the
    failure mode and shipped one into a render anyway.

    The general shape: EVERY on-slide string that aggregates verified claims
    into a NEW number -- a count, a span, a duration, a ratio -- is itself a
    fresh factual assertion. claims_check verifies that each claim has a
    source. copy_sync_check verifies that copy.json matches the render.
    NOTHING re-derived the arithmetic on top of them. This gate does.

WHAT IT DOES
    1. DETECT. Scans every rendered text node (render_report.json, which is
       what the browser actually laid out) for four aggregate shapes:
         count     "FOUR STATE POSTINGS", "Eight kinds", "TWO AIR FORCE NOTICES"
         duration  "21 DAYS", "TWO DAYS EARLIER", "three weeks",
                   "TWENTY MONTHS OLD", "two years" (months and years are
                   counted as CALENDAR months, never as 30-day blocks)
         span      "27 TO 31 JUL"
         ratio     "0 OF 5 FOUND"
    2. REQUIRE a declaration for each detection in out/<date>/aggregates.json.
    3. RE-DERIVE the number from the declared claim ids and FAIL when the
       arithmetic disagrees with the printed string.
    4. CROSS-CHECK the deck against itself: two count declarations over the
       same subject with different numbers is the slide-04-vs-slide-09
       contradiction, and it fails whether or not either one is individually
       derivable.

DECLARATION FORMAT -- out/<date>/aggregates.json
    {"run_date": "2026-08-02", "aggregates": [
      {"kind": "count", "slide": 4, "text": "FOUR STATE POSTINGS, 27 TO 31 JUL",
       "subject": "state postings", "members": ["C16","C17","C18","C19"]},
      {"kind": "span", "slide": 4, "text": "FOUR STATE POSTINGS, 27 TO 31 JUL",
       "from": {"claim": "C16", "date": "2026-07-27"},
       "to":   {"claim": "C19", "date": "2026-07-31"}},
      {"kind": "duration", "slide": 4, "text": "21 DAYS",
       "from": {"claim": "C26", "date": "2026-08-02"},
       "to":   {"claim": "C21", "date": "2026-08-23"}},
      {"kind": "ratio", "slide": 6, "text": "0 OF 5 FOUND", "members": ["C05"],
       "items": ["artificial intelligence","machine learning",
                 "automated speech recognition","ASR","AI"], "found": []},
      {"kind": "from_claim", "slide": 5, "text": "3,967 acres at Eielson",
       "member": "C20"},
      {"kind": "design", "slide": 4, "text": "22 PX = 1 DAY",
       "note": "the deck's printed scale constant, a property of the artwork"}
    ]}

    Any entry may carry "fragment", the exact matched substring it answers for,
    which is how two aggregates inside one rendered string ("3,967 acres at
    Eielson. Four sites") stay independently checkable.

    kind semantics, and what each one has to survive:
      count      len(unique members) must equal the printed number, and every
                 member id must exist in claims.json. When the counted things
                 are enumerated INSIDE one claim, give "items" instead: the
                 item count must equal the printed number AND every item must
                 be findable in the member claims' text.
                 Plus SUBJECT/SOURCE COHERENCE: a count whose printed subject
                 says STATE may not include a federally-sourced claim, and one
                 that says FEDERAL may not include a State of Alaska one. That
                 is the 2026-08-02 defect, decidable from source_url alone.
                 Plus COUPLING: when a count and a span are printed in the same
                 string, the span's endpoints must be members of the count.
      duration   |to.date - from.date| in the printed unit must equal the
                 printed number, and each ISO date must actually appear in its
                 named claim.
      span       the two numbers printed in the string must be the day-of-month
                 of from.date and to.date, and any month token in the string
                 must match one of them.
      ratio      "A OF B" needs len(members) == B, len(found) == A, found a
                 subset of members.
      from_claim the number is NOT derived, it is quoted from ONE claim: the
                 number and the head noun must both be present in that claim's
                 text. Verified, not asserted.
      subset     "NINE OF THE TEN ITEMS ASK ABOUT THE PAYLOAD" -- a count of a
                 SUBSET of one claim's enumerated list, which is the 2026-09-20
                 defect (see below). Two routes, and the gate picks by shape:
                 ROUTE A (an enumeration exists), declare "member", "selected"
                 (1-based indices into the enumeration this gate PARSES out of
                 the claim's own verbatim), "terms" (the words that separate
                 the subset from the remainder) and "predicate" (the printed
                 assertion, in prose). The parsed enumeration's length must
                 equal the printed total, len(selected) must equal the printed
                 subset, and the terms must PARTITION: every selected item has
                 to match at least one term and no unselected item may match
                 any. ROUTE B (the set is real but not enumerated anywhere,
                 "TWO OF 32 PRECINCTS"), declare "member", "basis" and no
                 "selected": both printed numbers must then appear as standalone
                 figures in the claim's own claim/value/verbatim, with
                 enumeration markers "(1)".."(10)" blanked out first, because an
                 item index is an address and not a quantity.
      design     a property of the ARTWORK, not of the world (a printed scale,
                 a grid pitch). Not re-derived; requires a note and is reported
                 under NOT RE-DERIVED so a reader can audit the escape hatch.

WHY `subset` EXISTS (2026-09-20, run No.64, and it cost a whole Phase 8 return)
    Slide 07 printed "Nine of the ten items ask about the payload. The tenth
    asks for coordinates." C27's verbatim enumerates Ordinance 2026-35's ten
    required items and (6) frequency, (7) duration and altitude of individual
    flights, (8) total duration of all flights and (9) maximum total flights
    are FLIGHT questions, not payload questions. Five of ten are payload. Slide
    06 printed those four rows verbatim one swipe earlier, so the deck refuted
    itself in front of the reader.

    Every gate passed it. plan_drift compares the BUILD to the PLAN and the
    dossier's copy block carried the same wrong sentence, so a drift check
    could never have caught it. copy_sync compares copy.json to the render.
    dossier_check checks that every FIGURE in the planned copy is backed by a
    claim, and "nine" was a word. This gate's own RX_RATIO is digits-only and
    has no "the" in it, so "Nine of the ten" was invisible to it as well.
    Only the CLAIM'S VERBATIM could catch it, and the only reader that reaches
    claims.json is the scorer, which found it at the ship gate and capped the
    run at 6.9.

    So the shape now has a detector. A slide that counts a subset of a claim's
    enumerated list ("nine of the ten", "all but one of the six", "every one of
    the ten", "none of the eight") must declare WHICH members of that
    enumeration it means, and the gate re-derives the total from the claim
    rather than from the slide. Note what this does and does not decide: it
    can't judge whether "payload" is the right word for item (3). What it does
    is make the enumeration's own text the thing being counted, print the
    selected items into aggregate_report.json where a critic and the scorer can
    read them, and refuse a selection whose declared separating terms do not
    actually separate it.

KNOWN LIMITS (stated so nobody mistakes a pass for proof)
      - counts fire only at N >= 2. An aggregate of one thing is not an
        aggregation, and "one contract" would otherwise flood the report.
      - subset fires only at N >= 2 for the same reason: "one of the four" is a
        membership statement, not a count of a subset.
      - the enumeration parser reads "(1) ... (2) ..." markers running from 1
        with no gaps, which is how a statute, an ordinance and a Federal
        Register list are written. A claim that enumerates some other way needs
        its items given explicitly as "enumerated".
      - irregular plurals (people, children, criteria) are not detected.
      - duration matches are skipped inside a printed scale legend ("22 PX =
        1 DAY"), which is the only named exemption in the detector.
      - the gate proves the arithmetic, never the editorial judgement. A count
        of four correctly-listed members that are the wrong four members is
        still wrong, and that is what the fact-checker and the critics are for.
      - it applies to CLAIMS-BACKED decks. examples/demo-deck has no claims.json
        and is engine plumbing, so the gate correctly reports that it cannot
        re-derive anything there; do not run it as part of a demo-deck smoke.

USAGE
    python scripts/aggregate_check.py --run-dir out/<date>
    python scripts/aggregate_check.py --run-dir out/<date> \
        --render-report out/<date>/render/render_report.json

    Writes <run-dir>/aggregate_report.json.
    Exit 0 = PASS, 1 = FAIL, 2 = usage / unreadable input.

This script reads only. It never edits a slide, copy.json or claims.json.
"""

import argparse
import datetime as _dt
import json
import re
import sys
from pathlib import Path

NUMWORD = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
           "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11,
           "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15,
           "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19,
           "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50}
# A DECIMAL IS ONE NUMBER (2026-12-24, No.143). The digit form ended at the
# decimal point and `\b` matches between "." and a digit, so "3.7 miles" and
# "7.7 miles" both detected as "7 miles", and one slide printing both was failed
# as AMBIGUOUS over two phrases that read differently. _DIGITS takes the whole
# token, fraction included, and never starts inside one ("3.7" yields no "7",
# "15,141" no "141"). A decimal keeps its value (parse_number returns a float),
# so it is still detected and still checked: a decimal count can never equal a
# number of member claims, and a from_claim decimal must appear in its claim.
_DIGITS = r"(?<!\d[.,])\d[\d,]*(?:\.\d+)?"
_NUM = r"(?:" + _DIGITS + r"|" + "|".join(sorted(NUMWORD, key=len, reverse=True)) + r")"

UNIT_DAYS = {"day": 1, "days": 1, "week": 7, "weeks": 7}
# CALENDAR UNITS (2026-09-17, run No.61). Months and years were not in the
# duration detector, so "THE MANDATORY AI RULE IS TWENTY MONTHS OLD" -- a real
# derivation off a real effective date -- was detected as a COUNT of twenty
# things called months, which no honest declaration can satisfy: there is no
# claim enumerating twenty months and there never will be. The only shape that
# cleared the gate was `design`, the artwork escape hatch, for a fact about the
# world. A gate that can only be satisfied by misfiling a claim is a gate that
# teaches runs to misfile claims. These are counted in MONTHS, not days, because
# a month is not 30 days and a year is not 365.
UNIT_MONTHS = {"month": 1, "months": 1, "year": 12, "years": 12}
RX_DURATION = re.compile(r"(?i)\b(" + _NUM + r")\s+(days?|weeks?|months?|years?)\b")
# THOUSANDS SEPARATORS ARE ONE NUMBER (2026-10-10, No.83). The digits-only form
# read "15,141 of 77,227" as "141 of 77" (a word boundary sits after the comma),
# a subset no declaration can make true, on the deck's own headline.
_NUMG = r"(?:\d{1,3}(?:,\d{3})+|\d+)"
RX_RATIO = re.compile(r"(?i)(?<!\w)(?!(?<=\d,)\d{3}(?!\d))(" + _NUMG + r")\s+of\s+(" + _NUMG + r")(?!\w|,\d{3}(?!\d))")
# Pinned on import: a grouped number is one number, a numeral inside an
# alphanumeric token ("PAGE A15 of 20", "15 of 20B") is not a ratio, and a comma
# is refused only where it is a real thousands group, so a compact list
# ("1 of 2,3 of 4") still yields both ratios (Codex, PR #425).
assert [m.groups() if m else None for m in map(RX_RATIO.search, (
    "15,141 of 77,227 voters", "PAGE A15 of 20", "15 of 20B", "59 of 3,256."))] == [
    ("15,141", "77,227"), None, None, ("59", "3,256")], "RX_RATIO boundary regression"
assert [m.groups() for m in RX_RATIO.finditer("1 of 2,3 of 4 precincts")] == [("1", "2"), ("3", "4")], \
    "RX_RATIO comma-list regression"
assert [m.groups() for m in RX_RATIO.finditer("x 15,141 of 20B, 141 of 77")] == [("141", "77")], \
    "RX_RATIO thousands-tail regression"
RX_SPAN = re.compile(r"(?i)\b(\d{1,2})\s+to\s+(\d{1,2})\b")
RX_COUNT = re.compile(r"(?i)\b(" + _NUM + r")\s+((?:[a-z][a-z-]*\s+){0,2}[a-z][a-z-]*s)\b")
RX_SLIDE_COUNTER = re.compile(r"^\d{1,2}\s*/\s*\d{1,2}$")
RX_SCALE_LEGEND = re.compile(r"(?i)\bpx\s*=")

# SUBSET OF AN ENUMERATION (2026-09-20). Deliberately its own number pattern,
# local to this detector, so nothing above changes behaviour: it adds the
# compound tens ("thirty six") because "Two of thirty six days carry no
# reading" is a real shipped string and the bare word list reads it as
# "two of thirty".
_TENS = ("twenty", "thirty", "forty", "fifty")
_NUMC = (r"(?:" + _DIGITS +
         r"|(?:" + "|".join(_TENS) + r")[\s\-](?:one|two|three|four|five|six|"
         r"seven|eight|nine)"
         r"|" + "|".join(sorted(NUMWORD, key=len, reverse=True)) + r")")
# "OUT OF" AND A BARE "ALL TEN" ARE THE SAME ASSERTION (Codex, PR #391, fourth
# pass). The first grammar required an "of the" construction, so "Nine out of
# ten items" and "All ten items ask about the payload" both walked past it into
# the ordinary count detector, which checks that a number is DETECTED and never
# what the items are.
_OF = r"(?:out\s+of|of)\s+(?:the\s+)?"
RX_SUBSET = re.compile(r"(?i)\b(" + _NUMC + r")\s+" + _OF + r"(" + _NUMC + r")\b")
RX_ALLBUT = re.compile(r"(?i)\ball\s+but\s+(" + _NUMC + r")\s+" + _OF
                       + r"(" + _NUMC + r")\b")
RX_QUANT = re.compile(r"(?i)\b(every\s+one|each\s+one|not\s+one|none|all)\s+"
                      r"(?:" + _OF + r"|the\s+)?(" + _NUMC + r")\b")
# An item index is an ADDRESS, not a quantity. Blanked out of a claim before
# any number is read out of it, for the same reason dossier_check blanks a
# statute citation: otherwise C27's "(9) Maximum total flights" makes the
# figure 9 look verified by the very claim that refutes it.
RX_ENUM_MARK = re.compile(r"\(\s*(\d{1,2})\s*\)")
# THE WHOLE NUMERIC TOKEN, decimal point and all, and then only integers are
# kept (Codex, PR #391). The first cut ended the match at a dot, so "0.01
# inches" donated a standalone 0, "57.5" donated 57 and "2.0" donated 2, and
# Route B could borrow a printed figure from an unrelated decimal.
RX_BARE_NUM = re.compile(r"(?<![A-Za-z0-9.,])(\d[\d,]*(?:\.\d+)?)(?![A-Za-z0-9])")
_ONES = ("one", "two", "three", "four", "five", "six", "seven", "eight", "nine")
RX_COMPOUND_TEN = re.compile(r"(?i)\b(" + "|".join(_TENS) + r")[\s\-](" +
                             "|".join(_ONES) + r")\b")
RX_NUMWORD = re.compile(r"(?i)\b(" + "|".join(NUMWORD) + r")\b")
# An enumerated item's separating punctuation, and then a conjunction as a
# WORD. `strip(" ;.,and")` is a CHARACTER SET, so it ate the tail off "Borough
# land" and "Flight duration" (Codex, PR #391), which both corrupts the
# receipts printed in the report and makes a legitimate separating term miss.
RX_ITEM_EDGE = re.compile(r"^[\s;:.,\-]+|[\s;:.,\-]+$")
RX_ITEM_CONJ = re.compile(r"(?i)^(?:and|or)\b\s*|\s*\b(?:and|or)$")
# The inflection policy for a separating term, stated rather than implied: a
# term matches its item as a WHOLE WORD (or whole phrase), optionally carrying
# one plural or participle suffix, so `chemical` finds "chemicals" and `flare`
# finds "flares" while `air` does NOT find "repairs" and `land` does NOT find
# "island" (Codex, PR #391).
_INFLECT = r"(?:s|es|ed|ing)?"

# Words that end in "s" without being a plural noun, so the count detector does
# not fire on "less time" or "this month".
STOP_PLURAL = set("""as is this its us was has does says gets goes across always
business less unless press class glass plus thus perhaps yes news series species
process access address progress witness illness bass gas mass pass loss boss
miss dismiss discuss focus bonus status campus virus census""".split())

MONTHS = {"jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6, "jul": 7,
          "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12}

# Host coherence. "FIVE STATE POSTINGS" shipped with a member sourced at
# eielson.af.mil. A count whose printed subject says STATE cannot be built out
# of federally-sourced claims, and vice versa, and that is decidable from the
# source_url alone.
RX_FEDERAL_HOST = re.compile(r"(?i)(\.mil$|\.mil\b|\bsam\.gov\b|\bsenate\.gov\b|"
                             r"\bhouse\.gov\b|\bcongress\.gov\b|\bwhitehouse\.gov\b|"
                             r"\bfederalregister\.gov\b|\bgsa\.gov\b|\bnoaa\.gov\b|"
                             r"\busgs\.gov\b|\bdoi\.gov\b|\bfaa\.gov\b|\bnsf\.gov\b)")
RX_STATE_HOST = re.compile(r"(?i)(\bstate\.ak\.us\b|\balaska\.gov\b|\bakleg\.gov\b|"
                           r"\b[a-z0-9.-]*\.ak\.us\b)")


# ------------------------------------------------- site-wide aggregates
#
# The slide gates above re-derive numbers printed on a DECK. The site prints
# aggregates too, and it got the same class of error: "source documents" was
# computed three times with two different definitions. home_page summed
# len(it["sources"]) and published 47, while docket_answers and data_page
# counted distinct URLs and published 43. Same label, same question, two
# answers, because four documents are cited by more than one decision.
#
# One definition now lives in site_build.source_doc_count. This asserts the
# BUILT PAGES agree with it, which catches a reintroduced second computation
# and a stale docs/ in the same pass.

RX_SITE_SRC_DOCS = re.compile(r"(\d+)\s+source\s+documents")


def site_aggregates(docs_dir="docs", ledger="ledger/docket.json"):
    """Every page that prints a docket aggregate must print the one value the
    helper derives. Returns (fails, report)."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import site_build as sb

    fails, seen = [], {}
    try:
        items = json.loads(Path(ledger).read_text())["items"]
    except (OSError, ValueError, KeyError) as e:
        return ["SITE: cannot read %s: %s" % (ledger, e)], {}
    want = sb.source_doc_count(items)

    root = Path(docs_dir)
    if not root.is_dir():
        return ["SITE: %s is not a directory" % docs_dir], {}
    for f in sorted(root.rglob("*.html")):
        text = re.sub(r"<[^>]+>", " ", f.read_text(errors="replace"))
        for got in set(RX_SITE_SRC_DOCS.findall(text)):
            rel = str(f.relative_to(root))
            seen.setdefault(rel, set()).add(int(got))
            if int(got) != want:
                fails.append(
                    "SITE: %s prints %s source documents, the docket holds %d "
                    "distinct source URLs. One definition lives in "
                    "site_build.source_doc_count; either a second computation "
                    "came back or docs/ is stale." % (rel, got, want))
    return fails, {"expected": want,
                   "pages": {k: sorted(v) for k, v in seen.items()}}


# ---------------------------------------------------------------- utilities

def norm(s):
    return re.sub(r"[^a-z0-9]+", "", (s or "").lower())


def parse_number(tok):
    t = (tok or "").strip().lower().replace(",", "")
    if t.isdigit():
        return int(t)
    if re.fullmatch(r"\d+\.\d+", t):
        return float(t)          # a decimal is one number, never its tail
    return NUMWORD.get(t)


def parse_number_c(tok):
    """parse_number, plus the compound tens ("thirty six" -> 36)."""
    t = re.sub(r"[\s\-]+", " ", (tok or "").strip().lower())
    parts = t.split(" ")
    if len(parts) == 2 and parts[0] in _TENS and parts[1] in NUMWORD:
        return NUMWORD[parts[0]] + NUMWORD[parts[1]]
    return parse_number(t)


def clean_item(s):
    """One enumerated item, with its separating punctuation and its trailing
    conjunction removed IN THAT ORDER and as words."""
    s = re.sub(r"\s+", " ", s or "").strip()
    s = RX_ITEM_EDGE.sub("", s)
    s = RX_ITEM_CONJ.sub("", s)
    return RX_ITEM_EDGE.sub("", s).strip()


def term_matches(term, item):
    """Does a declared separating term occur in this item, as a whole word or
    whole phrase, allowing one inflection on its last word? See _INFLECT."""
    parts = [re.escape(w) for w in re.findall(r"[a-z0-9]+", (term or "").lower())]
    if not parts:
        return False
    pat = (r"(?<![a-z0-9])" + r"[^a-z0-9]+".join(parts) + _INFLECT + r"(?![a-z0-9])")
    return re.search(pat, (item or "").lower()) is not None


def parse_enumeration(text):
    """['Type of chemicals...', ...] for a "(1) ... (2) ..." enumeration.

    Requires the markers to run 1, 2, 3 ... with no gaps and no repeats, which
    is how an ordinance, a statute and a Federal Register list are written, and
    which is also what makes a stray "(2)" inside prose harmless: it will not
    form a complete run.

    A COMPLETED RUN IS KEPT, NOT DISCARDED (Codex, PR #391). The first cut
    cleared `run` on any marker that was neither the next index nor a fresh
    (1), so an ordinance that follows its own ten-item list with a cross
    reference to subsection (9) reported as having NO enumeration at all, and
    Route B would then let that claim skip the item-by-item check entirely.
    Every completed run is now recorded with the position that ended it, which
    also stops the last item swallowing the trailing cross reference, and the
    longest one wins (ties go to the later, which is the one a reader has just
    been shown). Returns [] when there is no run of two or more."""
    text = text or ""
    marks = [(m.start(), m.end(), int(m.group(1))) for m in RX_ENUM_MARK.finditer(text)]
    runs, run = [], []
    for start, end, n in marks:
        if n == len(run) + 1:
            run.append((start, end))
            continue
        if run:
            runs.append((run, start))
        run = [(start, end)] if n == 1 else []
    if run:
        runs.append((run, len(text)))
    runs = [r for r in runs if len(r[0]) >= 2]
    if not runs:
        return []
    # The longest run wins, AND A TIE GOES TO THE LATER ONE, which is what the
    # paragraph above promises and what bare max() did not do: max() returns
    # the FIRST maximal element (Codex, PR #391). The run's own start offset is
    # the tiebreak, so the rule is the documented one.
    run, stop = max(runs, key=lambda r: (len(r[0]), r[0][0][0]))
    items = []
    for i, (_start, end) in enumerate(run):
        end_at = run[i + 1][0] if i + 1 < len(run) else stop
        items.append(clean_item(text[end:end_at]))
    return items


def claim_figures(claim):
    """Every standalone figure in a claim's VERIFIED fields, as ints.

    Enumeration markers are blanked first (an index is an address), and notes
    are excluded (the fact-checker reasoning is not the fact-checker
    verifying, per dossier_check's 2026-09-07 rule).

    A COMPOUND TEN IS ONE FIGURE (Codex, PR #391). The first cut read "thirty
    two precincts" as {2, 30, 32}, so Route B would ratify a printed "Two of 30
    precincts" against a claim in which neither figure stands alone. The
    compounds are read first and their spans are blanked before the single
    words are scanned, so only 32 survives."""
    out = set()
    for f in ("claim", "value", "verbatim"):
        txt = RX_ENUM_MARK.sub(" ", str(claim.get(f) or ""))
        for tok in RX_BARE_NUM.findall(txt):
            if "." in tok:
                continue                 # a decimal is not a standalone figure
            v = parse_number(tok)
            if v is not None:
                out.add(v)
        for m in RX_COMPOUND_TEN.finditer(txt):
            out.add(NUMWORD[m.group(1).lower()] + NUMWORD[m.group(2).lower()])
        for w in RX_NUMWORD.findall(RX_COMPOUND_TEN.sub(" ", txt)):
            out.add(NUMWORD[w.lower()])
    return out


def singular(noun):
    n = (noun or "").lower().strip()
    if n.endswith("ies") and len(n) > 4:
        return n[:-3] + "y"
    if n.endswith("s") and not n.endswith("ss"):
        return n[:-1]
    return n


def parse_iso(s):
    try:
        return _dt.date(*[int(x) for x in str(s).strip()[:10].split("-")])
    except Exception:
        return None


def date_renderings(d):
    """Every spelling of an ISO date this house actually prints, so a declared
    endpoint can be proven to live inside its claim's own text."""
    mon_abbr = [k for k, v in MONTHS.items() if v == d.month][0]
    mon_full = _dt.date(d.year, d.month, 1).strftime("%B").lower()
    out = {
        "%04d-%02d-%02d" % (d.year, d.month, d.day),
        "%d/%d/%d" % (d.month, d.day, d.year),
        "%02d/%02d/%d" % (d.month, d.day, d.year),
        "%s %d, %d" % (mon_full, d.day, d.year),
        "%s %d %d" % (mon_full, d.day, d.year),
        "%s %d" % (mon_full, d.day),
        "%d %s %d" % (d.day, mon_abbr, d.year),
        "%d %s" % (d.day, mon_abbr),
        "%s %d" % (mon_abbr, d.day),
    }
    return {norm(x) for x in out}


# ---------------------------------------------------------------- detection

def rendered_strings(render_report):
    """[(slide_no, string)] for every rendered text node and canvas string."""
    out = []
    for s in render_report.get("slides", []):
        m = re.search(r"slide-(\d+)", s.get("file", ""))
        if not m:
            continue
        n = int(m.group(1))
        nodes = list(s.get("text_nodes") or [])
        for node in nodes:
            # render.py's node "lines" field holds LAYOUT RECTS, not strings;
            # the laid-out text is node["text"] (line breaks arrive as bare
            # concatenation, which is why the count detector ignores N < 2 and
            # a glued "documentprints" cannot fire).
            # READ `full`, NOT `text` (Codex, PR #391, fourth pass). render.py
            # caps node["text"] at EIGHTY characters for display and carries
            # the whole one-line textContent in node["full"] at 400, which is
            # what copy_sync_check already compares against. This gate was
            # reading the display string, so every assertion past character 80
            # of a paragraph was invisible to it -- including THIS RUN'S OWN
            # payoff sentence, "Every one of the ten items asks about the
            # payload, the pyrotechnics or the flight", which begins at
            # character 148 of slide 07's body. The regexes were never the
            # reason that sentence went unchecked; the gate could not see it.
            txt = node.get("full") or node.get("text", "")
            out.append((n, re.sub(r"\s+", " ", str(txt)).strip()))
        for c in (s.get("canvas_text") or []):
            txt = c.get("text", "") if isinstance(c, dict) else str(c)
            out.append((n, re.sub(r"\s+", " ", str(txt)).strip()))
    return out


def detect(strings):
    """Return [{slide, kind, fragment, text, n, ...}] aggregate assertions."""
    hits = []
    seen = set()
    for slide, text in strings:
        if not text or RX_SLIDE_COUNTER.match(text):
            continue
        spans = []  # (start, end) already claimed by a stronger kind

        def overlaps(m):
            return any(not (m.end() <= a or m.start() >= b) for a, b in spans)

        for m in RX_DURATION.finditer(text):
            if RX_SCALE_LEGEND.search(text):
                continue
            n = parse_number(m.group(1))
            if n is None:
                continue
            hits.append({"slide": slide, "kind": "duration", "fragment": m.group(0), "at": m.start(),
                         "text": text, "n": n, "unit": m.group(2).lower()})
            spans.append((m.start(), m.end()))
        for m in RX_RATIO.finditer(text):
            hits.append({"slide": slide, "kind": "ratio", "fragment": m.group(0), "at": m.start(),
                         "text": text, "n": int(m.group(1).replace(",", "")), "of": int(m.group(2).replace(",", ""))})
            spans.append((m.start(), m.end()))
        # SUBSET before span and count, so "Nine of the ten items" claims the
        # whole phrase and the count detector does not also fire on "ten items".
        # After ratio, and skipped when ratio already took it, so the digits-only
        # "0 OF 5 FOUND" shape keeps the semantics it has always had.
        for m in RX_ALLBUT.finditer(text):
            if overlaps(m):
                continue
            k, tot = parse_number_c(m.group(1)), parse_number_c(m.group(2))
            if k is None or tot is None or k < 0 or tot < 1:
                continue
            # RESERVE THE WHOLE ALL-BUT SPAN, WHATEVER HAPPENS NEXT (Codex,
            # PR #391). The first cut skipped without claiming the match when
            # the subset came to fewer than two members, and RX_SUBSET then
            # reinterpreted the phrase NESTED INSIDE it with the opposite
            # meaning: "All but nine of the ten items" is ONE item, and the
            # gate went looking for a nine-item subset.
            spans.append((m.start(), m.end()))
            if k > tot:
                hits.append({"slide": slide, "kind": "subset", "fragment": m.group(0), "at": m.start(),
                             "text": text, "n": tot - k, "of": tot, "impossible": True})
                continue
            n = tot - k
            if n == 1:
                continue                 # one member is membership, not a count
            hits.append({"slide": slide, "kind": "subset", "fragment": m.group(0), "at": m.start(),
                         "text": text, "n": n, "of": tot})
        for m in RX_QUANT.finditer(text):
            if overlaps(m):
                continue
            tot = parse_number_c(m.group(2))
            if tot is None or tot < 2:
                continue
            word = re.sub(r"\s+", " ", m.group(1).strip().lower())
            n = 0 if word in ("none", "not one") else tot
            hits.append({"slide": slide, "kind": "subset", "fragment": m.group(0), "at": m.start(),
                         "text": text, "n": n, "of": tot})
            spans.append((m.start(), m.end()))
        for m in RX_SUBSET.finditer(text):
            if overlaps(m):
                continue
            n, tot = parse_number_c(m.group(1)), parse_number_c(m.group(2))
            if n is None or tot is None or tot < 1:
                continue
            # N > TOTAL IS A FAILING ASSERTION, NOT A SHAPE TO HAND ON (Codex,
            # PR #391). The first cut skipped it, so "Twelve of the ten items"
            # fell through to the ordinary count detector, which reads only
            # "ten items", matched a ten-member count declaration and PASSED.
            # No declaration can ever make it true, so it is reported here.
            if n > tot:
                hits.append({"slide": slide, "kind": "subset", "fragment": m.group(0), "at": m.start(),
                             "text": text, "n": n, "of": tot, "impossible": True})
                spans.append((m.start(), m.end()))
                continue
            # N < 2 is membership ("one of the four"), not a counted subset.
            if n < 2:
                continue
            hits.append({"slide": slide, "kind": "subset", "fragment": m.group(0), "at": m.start(),
                         "text": text, "n": n, "of": tot})
            spans.append((m.start(), m.end()))
        for m in RX_SPAN.finditer(text):
            if overlaps(m):
                continue
            hits.append({"slide": slide, "kind": "span", "fragment": m.group(0), "at": m.start(),
                         "text": text, "from_n": int(m.group(1)), "to_n": int(m.group(2))})
            spans.append((m.start(), m.end()))
        for m in RX_COUNT.finditer(text):
            if overlaps(m):
                continue
            n = parse_number(m.group(1))
            noun = m.group(2).split()[-1].lower()
            # "n < 2" is the singular rule ("one item"); a decimal is a
            # measurement, never singular, so "1.7 miles" is still detected.
            if (n is None or (isinstance(n, int) and n < 2)
                    or noun in STOP_PLURAL or len(noun) < 4):
                continue
            hits.append({"slide": slide, "kind": "count", "fragment": m.group(0), "at": m.start(),
                         "text": text, "n": n, "subject": m.group(2).lower()})
            spans.append((m.start(), m.end()))

    uniq = []
    for h in hits:
        # TWO OCCURRENCES ARE TWO ASSERTIONS (Codex, PR #391). Keying on the
        # fragment TEXT collapsed "Two of the four items name the air and the
        # land. Two of the four items name the dock and the roads." into one
        # hit, so one correct declaration covered it and the second assertion
        # was never detected, let alone verified. The offset distinguishes two
        # occurrences while still collapsing the same span caught twice, which
        # is what this dedupe was for.
        key = (h["slide"], h["kind"], h.get("at"), norm(h["fragment"]), norm(h["text"]))
        if key in seen:
            continue
        seen.add(key)
        uniq.append(h)
    return uniq


# ------------------------------------------------------------ re-derivation

def claim_blob(claim):
    parts = [claim.get(k, "") for k in
             ("claim", "value", "verbatim", "date_of_source", "notes")]
    return norm(" ".join(str(p) for p in parts))


def check_endpoint(ep, claims, label, fails, where):
    """An endpoint is {claim, date}. The claim must exist and its own text must
    carry that date in some spelling, so an endpoint cannot be invented."""
    if not isinstance(ep, dict):
        fails.append("%s: '%s' is missing or malformed" % (where, label))
        return None
    cid = str(ep.get("claim", "")).strip()
    d = parse_iso(ep.get("date"))
    if d is None:
        fails.append("%s: %s.date %r is not an ISO date" % (where, label, ep.get("date")))
        return None
    if cid not in claims:
        fails.append("%s: %s.claim %r is not in claims.json" % (where, label, cid))
        return None
    blob = claim_blob(claims[cid])
    if not any(r in blob for r in date_renderings(d)):
        fails.append("%s: %s.date %s does not appear anywhere in claim %s "
                     "(%s). An endpoint has to come from its claim."
                     % (where, label, d.isoformat(), cid,
                        str(claims[cid].get("value", ""))[:60]))
        return None
    return d


def host_class(claim):
    url = str(claim.get("source_url", ""))
    if RX_STATE_HOST.search(url):
        return "state"
    if RX_FEDERAL_HOST.search(url):
        return "federal"
    return None


def check_items(items, members, claims, fails, where):
    """Each enumerated item has to be findable in the text of the claims the
    count rests on, so a list cannot grow an extra member on the slide."""
    blob = " ".join(claim_blob(claims[c]) for c in members if c in claims)
    for it in items:
        if norm(it) and norm(it) not in blob:
            fails.append("%s: item %r is not in the text of the declared claim(s) "
                         "%s, so the count includes something they do not say."
                         % (where, it, ", ".join(members) or "none"))


def parse_subset_phrase(text):
    """(n, total) read out of an 'N of M' phrase in the text, or (None, None).

    This is what the SLIDE says. A declaration's own "n"/"of" never replace it;
    see verify_subset."""
    for rx in (RX_ALLBUT, RX_QUANT, RX_SUBSET):
        m = rx.search(text or "")
        if not m:
            continue
        if rx is RX_QUANT:
            t = parse_number_c(m.group(2))
            w = re.sub(r"\s+", " ", m.group(1).strip().lower())
            if t is None:
                continue
            return (0 if w in ("none", "not one") else t), t
        a, b = parse_number_c(m.group(1)), parse_number_c(m.group(2))
        if a is None or b is None:
            continue
        return (b - a if rx is RX_ALLBUT else a), b
    return None, None


def verify_subset(decl, claims, fails, warns, where, text):
    """A count of a SUBSET of one claim's enumerated list. See the module
    docstring's `subset` entry and the 2026-09-20 note for why this exists."""
    # A DECLARED NUMBER CORROBORATES THE PRINTED ONE, IT NEVER REPLACES IT
    # (Codex, PR #391). The first cut returned "n" and "of" unread when both
    # were present, so a rendered "Nine of the ten" could be covered by a
    # declaration carrying n 5 / of 10 with five correctly selected items and
    # the gate returned PASS while its own detection had recorded 9 of 10.
    # Explicit numbers stay useful for a fragment with no N-of-M phrase in it
    # ("Four ask about the flight"), which is the only case they now decide.
    pn, ptot = parse_subset_phrase(text)
    dn, dtot = decl.get("n"), decl.get("of")
    if pn is None:
        n, tot = dn, dtot
    else:
        n, tot = pn, ptot
        for got, want, label in ((dn, pn, "n"), (dtot, ptot, "of")):
            if got is None:
                continue
            try:
                got = int(got)
            except (TypeError, ValueError):
                fails.append("%s: %r is not a whole number" % (where, decl.get(label)))
                continue
            if got != want:
                fails.append("%s: the declaration says %s %d and the slide prints "
                             "%d. A declared figure corroborates the printed one, "
                             "it never replaces it; the printed string is the "
                             "assertion being judged." % (where, label, got, want))
    if n is None or tot is None:
        fails.append("%s: no printed 'N of the M' found; give explicit \"n\" and "
                     "\"of\"" % where)
        return
    if n > tot:
        fails.append("%s: prints a subset of %d out of a total of %d, which no "
                     "declaration can make true." % (where, n, tot))
        return
    cid = str(decl.get("member", decl.get("claim", ""))).strip()
    if cid not in claims:
        fails.append("%s: member %r is not in claims.json. A subset is a subset "
                     "OF something, and the something is a claim." % (where, cid))
        return
    claim = claims[cid]

    selected = decl.get("selected")
    if selected is None:
        # ROUTE B. The set is real but nothing enumerates it, so the only thing
        # left to verify is that BOTH printed figures come from the claim.
        basis = str(decl.get("basis", "")).strip()
        if len(basis) < 40:
            fails.append("%s: a subset with no \"selected\" list opts out of the "
                         "item-by-item check, so it needs a real \"basis\" saying "
                         "why the set is not enumerated anywhere" % where)
        figs = claim_figures(claim)
        enum = parse_enumeration(str(claim.get("verbatim") or ""))
        if len(enum) >= 2:
            fails.append("%s: claim %s DOES enumerate %d item(s) in its verbatim, "
                         "so this has to name which ones it counts (\"selected\") "
                         "rather than take the not-enumerated route."
                         % (where, cid, len(enum)))
        for want, label in ((n, "subset"), (tot, "total")):
            if want not in figs:
                fails.append("%s: the %s figure %d is not in claim %s's own "
                             "claim/value/verbatim, so the slide is deriving it "
                             "and not quoting it. Enumeration markers are blanked "
                             "before this read, because an item index is an "
                             "address and not a quantity." % (where, label, want, cid))
        return

    # ROUTE A. The gate parses the enumeration out of the claim itself, so the
    # printed total is re-derived from the source rather than trusted.
    enum = parse_enumeration(str(claim.get("verbatim") or ""))
    source = "claim %s's verbatim" % cid
    if not enum:
        enum = [str(x) for x in (decl.get("enumerated") or [])]
        source = "the declaration's own \"enumerated\" list"
        if not enum:
            fails.append("%s: claim %s carries no \"(1) .. (N)\" enumeration, so "
                         "the items have to be given as \"enumerated\"" % (where, cid))
            return
        check_items(enum, [cid], claims, fails, where)
    if len(enum) != tot:
        fails.append("%s: prints a total of %d but %s enumerates %d item(s). The "
                     "total is re-derived from the claim, never from the slide."
                     % (where, tot, source, len(enum)))
        return
    # A STRING IS NOT A LIST, and Python will iterate one without complaining
    # (Codex, PR #391). `selected: "12"` became the characters '1' and '2', so a
    # typed-out declaration validated a printed two-item subset by accident, and
    # int() silently truncated 2.9 to 2. The schema says a list of whole item
    # numbers, so anything else is refused rather than coerced.
    if not isinstance(selected, (list, tuple)) or any(
            isinstance(i, bool) or not isinstance(i, int) for i in selected):
        fails.append("%s: \"selected\" must be a LIST of 1-based whole item "
                     "numbers, got %r. A string is iterated character by "
                     "character and a fraction is truncated, so neither is "
                     "accepted." % (where, selected))
        return
    idx = sorted(set(selected))
    bad = [i for i in idx if i < 1 or i > len(enum)]
    if bad:
        fails.append("%s: \"selected\" names item(s) %s and the enumeration runs "
                     "1 to %d" % (where, ", ".join(str(b) for b in bad), len(enum)))
        return
    if len(idx) != n:
        fails.append("%s: prints %d but selects %d of the %d enumerated item(s) "
                     "(%s). Re-read the enumeration or rewrite the slide."
                     % (where, n, len(idx), len(enum),
                        ", ".join(str(i) for i in idx) or "none"))
    terms = [str(t).strip().lower() for t in (decl.get("terms") or []) if str(t).strip()]
    if not terms:
        fails.append("%s: a selected subset needs \"terms\", the words that "
                     "separate it from the remainder inside the enumeration's own "
                     "text. Without them nothing checks that the selection means "
                     "what the slide says it means." % where)
        return
    if len(str(decl.get("predicate", "")).strip()) < 8:
        fails.append("%s: give the \"predicate\", in prose: what the selected "
                     "items are being said to have in common" % where)
    for i in idx:
        if not any(term_matches(t, enum[i - 1]) for t in terms):
            fails.append("%s: item (%d) %r is counted in the subset but matches "
                         "NONE of the declared terms (%s). This is the 2026-09-20 "
                         "defect exactly: four flight questions were counted as "
                         "payload questions."
                         % (where, i, enum[i - 1][:70], ", ".join(terms)))
    for i, item in enumerate(enum, 1):
        if i in idx:
            continue
        hit = [t for t in terms if term_matches(t, item)]
        if hit:
            fails.append("%s: item (%d) %r is LEFT OUT of the subset but matches "
                         "the declared term(s) %s, so the terms do not separate "
                         "the subset from the remainder."
                         % (where, i, item[:70], ", ".join(hit)))
    decl["_selected_items"] = [{"i": i, "text": enum[i - 1]} for i in idx]
    decl["_remainder_items"] = [{"i": i, "text": t} for i, t in enumerate(enum, 1)
                                if i not in idx]


def verify(decl, claims, fails, warns):
    kind = decl.get("kind")
    where = "S%s %r [%s]" % (decl.get("slide", "?"), str(decl.get("text", ""))[:48], kind)
    # A declaration may name the exact FRAGMENT it covers, which is what gets
    # its arithmetic read, so two aggregates inside one rendered string
    # ("3,967 acres at Eielson. Four sites") stay independently checkable.
    text = str(decl.get("fragment") or decl.get("text", ""))

    if kind == "count":
        members = [str(x) for x in (decl.get("members") or [])]
        items = [str(x) for x in (decl.get("items") or [])]
        n = decl.get("n")
        if n is None:
            m = RX_COUNT.search(text)
            n = parse_number(m.group(1)) if m else None
        if n is None:
            fails.append("%s: no printed number found; give an explicit \"n\"" % where)
            return
        missing = [c for c in members if c not in claims]
        if missing:
            fails.append("%s: member(s) not in claims.json: %s" % (where, ", ".join(missing)))
        if items:
            # The counted things are enumerated INSIDE one or more claims.
            uniq_items = []
            for it in items:
                if it not in uniq_items:
                    uniq_items.append(it)
            if len(uniq_items) != n:
                fails.append("%s: prints %s but enumerates %d distinct item(s) (%s)"
                             % (where, n, len(uniq_items), ", ".join(uniq_items) or "none"))
            check_items(uniq_items, members, claims, fails, where)
            if not members:
                fails.append("%s: enumerated items need at least one member claim "
                             "they can be read out of" % where)
        else:
            uniq = sorted(set(members))
            if len(uniq) != n:
                fails.append("%s: prints %s but declares %d distinct member claim(s) "
                             "(%s). Re-derive the number or name the missing claim."
                             % (where, n, len(uniq), ", ".join(uniq) or "none"))
        # subject / source coherence
        subj = str(decl.get("subject") or text).lower()
        if re.search(r"(?<!united )\bstate\b", subj):
            for c in members:
                if c in claims and host_class(claims[c]) == "federal":
                    fails.append("%s: the printed subject says STATE but member %s is "
                                 "sourced federally (%s). This is the 2026-08-02 "
                                 "defect exactly." % (where, c, claims[c].get("source_url")))
        if re.search(r"\bfederal\b", subj):
            for c in members:
                if c in claims and host_class(claims[c]) == "state":
                    fails.append("%s: the printed subject says FEDERAL but member %s is "
                                 "sourced from the State of Alaska (%s)."
                                 % (where, c, claims[c].get("source_url")))

    elif kind == "duration":
        m = RX_DURATION.search(text)
        n = decl.get("n", parse_number(m.group(1)) if m else None)
        unit = decl.get("unit", (m.group(2).lower() if m else "days"))
        if n is None:
            fails.append("%s: no printed duration found; give an explicit \"n\"" % where)
            return
        a = check_endpoint(decl.get("from"), claims, "from", fails, where)
        b = check_endpoint(decl.get("to"), claims, "to", fails, where)
        if a is None or b is None:
            return
        if unit in UNIT_MONTHS:
            # COMPLETED calendar months between the two dates, which is what
            # "twenty months old" means in English: the month index difference,
            # less one when the later date has not yet reached the earlier
            # date's day of the month.
            lo, hi = (a, b) if a <= b else (b, a)
            months = (hi.year * 12 + hi.month) - (lo.year * 12 + lo.month)
            if hi.day < lo.day:
                months -= 1
            per = UNIT_MONTHS[unit]
            if months % per or months // per != n:
                got = months / per if months % per else months // per
                fails.append("%s: prints %s %s but %s to %s re-derives to %s %s"
                             % (where, n, unit, a.isoformat(), b.isoformat(), got, unit))
            return
        days = abs((b - a).days)
        per = UNIT_DAYS.get(unit, 1)
        if days % per or days // per != n:
            got = days / per if days % per else days // per
            fails.append("%s: prints %s %s but %s to %s re-derives to %s %s"
                         % (where, n, unit, a.isoformat(), b.isoformat(), got, unit))

    elif kind == "span":
        a = check_endpoint(decl.get("from"), claims, "from", fails, where)
        b = check_endpoint(decl.get("to"), claims, "to", fails, where)
        if a is None or b is None:
            return
        m = RX_SPAN.search(text)
        if not m:
            fails.append("%s: no printed 'X TO Y' span found in the text" % where)
            return
        lo, hi = int(m.group(1)), int(m.group(2))
        if (lo, hi) != (a.day, b.day):
            fails.append("%s: prints %d TO %d but the declared endpoints are "
                         "%s and %s (days %d and %d)"
                         % (where, lo, hi, a.isoformat(), b.isoformat(), a.day, b.day))
        for tok in re.findall(r"(?i)\b(%s)\b" % "|".join(MONTHS), text):
            mon = MONTHS[tok.lower()]
            if mon not in (a.month, b.month):
                fails.append("%s: prints month %s but the endpoints are in %s and %s"
                             % (where, tok.upper(), a.isoformat()[:7], b.isoformat()[:7]))
        if b < a:
            fails.append("%s: declared span runs backwards (%s to %s)"
                         % (where, a.isoformat(), b.isoformat()))

    elif kind == "ratio":
        m = RX_RATIO.search(text)
        if not m:
            fails.append("%s: no printed 'A OF B' found in the text" % where)
            return
        a, b = int(m.group(1).replace(",", "")), int(m.group(2).replace(",", ""))
        members = [str(x) for x in (decl.get("members") or [])]
        items = [str(x) for x in (decl.get("items") or [])]
        found = [str(x) for x in (decl.get("found") or [])]
        universe = items or members
        if len(set(universe)) != b:
            fails.append("%s: prints OF %d but declares %d distinct %s"
                         % (where, b, len(set(universe)), "item(s)" if items else "member(s)"))
        if len(set(found)) != a:
            fails.append("%s: prints %d found but declares %d"
                         % (where, a, len(set(found))))
        stray = [f for f in found if f not in universe]
        if stray:
            fails.append("%s: found entr(ies) not in the declared set: %s"
                         % (where, ", ".join(stray)))
        missing = [c for c in members if c not in claims]
        if missing:
            fails.append("%s: member(s) not in claims.json: %s" % (where, ", ".join(missing)))
        if items:
            if not members:
                fails.append("%s: enumerated items need at least one member claim "
                             "they can be read out of" % where)
            check_items(items, members, claims, fails, where)
        # A RATIO OVER A CLAIM'S OWN ENUMERATION IS A SUBSET ASSERTION WEARING
        # THE DIGIT FORM (Codex, PR #391). RX_RATIO is digits-only and runs
        # first, so it claims the span of "9 of 10 items ask about the
        # payload" and verify_subset never sees it. Codex demonstrated that
        # string passing as a `ratio` against C27's real enumeration with the
        # WRONG first nine, verdict PASS, because ratio proves the ARITHMETIC
        # and nothing else: it never reads a predicate or a separating term.
        # That is this gate's own defect, in digits. So when the counted
        # universe IS one claim's parsed enumeration, the ratio kind is
        # refused and the assertion has to go through verify_subset.
        uniq_members = sorted(set(members))
        if len(uniq_members) == 1 and uniq_members[0] in claims and a < b:
            enum = parse_enumeration(str(claims[uniq_members[0]].get("verbatim") or ""))
            if len(enum) == b:
                fails.append(
                    "%s: claim %s ENUMERATES its %d item(s), and this counts %d of "
                    "them, so it is a subset assertion and not a search result. "
                    "Declare it as kind 'subset': 'ratio' proves the arithmetic "
                    "and never reads a predicate or a separating term, which is "
                    "how 'Nine of the ten items ask about the payload' shipped on "
                    "2026-09-20. The digit form is the same assertion."
                    % (where, uniq_members[0], len(enum), a))

    elif kind == "from_claim":
        cid = str(decl.get("member", decl.get("claim", ""))).strip()
        if cid not in claims:
            fails.append("%s: member %r is not in claims.json" % (where, cid))
            return
        blob = claim_blob(claims[cid])
        m = (RX_COUNT.search(text) or RX_DURATION.search(text) or RX_RATIO.search(text)
             or RX_SPAN.search(text))
        if not m:
            fails.append("%s: no number found in the text to verify" % where)
            return
        n = parse_number(m.group(1))
        if isinstance(n, float):
            # A decimal is matched as its printed token, with its point, in the
            # claim's own text: norm() drops the point, so "3.7" would
            # otherwise be found inside "137" or "2.37".
            raw = " ".join(str(claims[cid].get(k, "")) for k in
                           ("claim", "value", "verbatim", "date_of_source", "notes"))
            tok = m.group(1).replace(",", "")
            ok = re.search(r"(?<![\d.])" + re.escape(tok) + r"(?!\.?\d)", raw.replace(",", ""))
            if not ok:
                fails.append("%s: the number %s is not present in claim %s, so it is "
                             "not quoted from it." % (where, tok, cid))
            n = None             # checked; skip the integer word-form test
        wordforms = {str(n), "%d" % n} if n is not None else set()
        for w, v in NUMWORD.items():
            if n is not None and v == n:
                wordforms.add(w)
        if n is not None and not any(norm(w) in blob for w in wordforms):
            fails.append("%s: the number %s is not present in claim %s, so it is "
                         "not quoted from it. Use kind 'count'/'duration' and "
                         "declare the members it is derived from." % (where, n, cid))
        noun = None
        mc = RX_COUNT.search(text)
        if mc:
            noun = singular(mc.group(2).split()[-1])
        if noun and len(noun) >= 4 and norm(noun) not in blob:
            # A paraphrase ("kinds" for the claim's "classes") is legitimate, so
            # this is a warn: the NUMBER is the thing this gate proves.
            warns.append("%s: the noun %r does not appear in claim %s; check that "
                         "the number is being attached to what the claim actually "
                         "counts." % (where, noun, cid))

    elif kind == "clock_duration":
        # {"from": {"claim", "time": "11:54 a.m.", "utc_offset": -9},
        #  "to":   {"claim", "time": "8:15 p.m.",  "utc_offset": -5}, "n": 261}
        # Same calendar day. Each printed clock time has to appear in its own
        # claim, so an endpoint can't be invented; minutes are computed in UTC
        # so a time-zone conversion is part of the arithmetic, not a guess.
        n = decl.get("n")
        mins = []
        for label in ("from", "to"):
            ep = decl.get(label)
            if not isinstance(ep, dict):
                fails.append("%s: '%s' is missing or malformed" % (where, label)); return
            cid = str(ep.get("claim", "")).strip()
            if cid not in claims:
                fails.append("%s: %s.claim %r is not in claims.json" % (where, label, cid)); return
            m = re.match(r"(?i)^\s*(\d{1,2}):(\d{2})\s*([ap])\.?m\.?\s*$", str(ep.get("time", "")))
            if not m:
                fails.append("%s: %s.time %r is not a clock time like '11:54 a.m.'" % (where, label, ep.get("time"))); return
            hh, mm, ap = int(m.group(1)) % 12, int(m.group(2)), m.group(3).lower()
            spell = "%d:%02d" % (int(m.group(1)), mm)
            if spell not in str(claims[cid].get("claim", "")) + " " + str(claims[cid].get("verbatim", "")) + " " + str(claims[cid].get("value", "")):
                fails.append("%s: %s.time %s does not appear in claim %s. An endpoint has to come from its claim." % (where, label, spell, cid)); return
            try:
                off = float(ep.get("utc_offset"))
            except (TypeError, ValueError):
                fails.append("%s: %s.utc_offset is required (hours, e.g. -9 for AKST)" % (where, label)); return
            mins.append((hh + (12 if ap == "p" else 0)) * 60 + mm - off * 60)
        got = mins[1] - mins[0]
        if n is None or int(n) != got:
            fails.append("%s: prints %s minutes but the two clock times re-derive to %s minutes" % (where, n, got))

    elif kind == "sum":
        # {"members": ["C16", "C17"], "n": 827}: the first number in each
        # member claim's `value` must add up to the printed number.
        n = decl.get("n")
        total = 0
        for cid in decl.get("members", []):
            cid = str(cid).strip()
            if cid not in claims:
                fails.append("%s: member %r is not in claims.json" % (where, cid)); return
            mm = re.search(r"\d[\d,]*(?:\.\d+)?", str(claims[cid].get("value", "")))
            if not mm:
                fails.append("%s: member %s carries no number in its value" % (where, cid)); return
            total += float(mm.group(0).replace(",", ""))
        if len(decl.get("members", [])) < 2:
            fails.append("%s: a sum needs at least two members" % where)
        elif n is None or float(n) != total:
            fails.append("%s: prints %s but the members sum to %s" % (where, n, total))

    elif kind == "subset":
        verify_subset(decl, claims, fails, warns, where, text)

    elif kind == "design":
        note = str(decl.get("note", "")).strip()
        if len(note) < 20:
            fails.append("%s: kind 'design' opts a number out of re-derivation, so "
                         "it needs a real note saying why it is a property of the "
                         "artwork and not of the world" % where)

    else:
        fails.append("%s: unknown kind %r "
                     "(count|duration|span|ratio|subset|from_claim|design|clock_duration|sum)"
                     % (where, kind))


def covers(decl, hit):
    """A declaration covers a detection when they sit on the same slide and the
    detected fragment is inside the declared string. 'design' and 'from_claim'
    cover any kind (they are the two ways of saying "this number is not derived
    from several claims"); every other kind must match the detected kind, so a
    count declaration can never quietly stand in for a span."""
    try:
        if int(decl.get("slide", -1)) != hit["slide"]:
            return False
    except (TypeError, ValueError):
        return False
    frag = decl.get("fragment")
    if frag:
        if norm(frag) != norm(hit["fragment"]):
            return False
    elif norm(hit["fragment"]) not in norm(decl.get("text", "")):
        return False
    if decl.get("kind") in ("design", "from_claim"):
        # ...EXCEPT a subset. "Nine of the ten items ask about the payload" is
        # never a property of the artwork, and `from_claim`'s number test is a
        # substring test that C27's own "(9)" would have satisfied. A subset
        # assertion is declared as a subset or it is not declared (2026-09-20).
        return hit["kind"] != "subset"
    # A SUBSET DECLARATION MAY ANSWER FOR A RATIO DETECTION, never the reverse.
    # RX_RATIO is digits-only and claims the span of "9 of 10 items ask about
    # the payload" before the subset detector sees it, so the honest author who
    # reaches for kind 'subset' there has to be able to (Codex, PR #391).
    # Subset obligations are strictly stronger than ratio's, so this is a
    # tightening in the only direction it travels.
    if decl.get("kind") == "subset" and hit["kind"] == "ratio":
        return True
    # A CLOCK DURATION OR A SUM answers for a count or duration detection
    # (2026-11-18, No.118). "261 minutes" between two clock times and "827
    # flights" as 670 plus 157 are both detected as counts, and a count's
    # members rule can't express either. Both kinds re-derive the number, so
    # this never lets a number through unchecked.
    if decl.get("kind") in ("clock_duration", "sum") and hit["kind"] in ("count", "duration"):
        return True
    return decl.get("kind") == hit["kind"]


def cross_check(decls, fails):
    """Slide 04 said five state postings, slide 09 said four. Two counts over
    the same subject with different numbers is a contradiction inside one deck,
    and neither one has to be individually wrong for the deck to be."""
    by_subject = {}
    for d in decls:
        if d.get("kind") != "count":
            continue
        subj = norm(d.get("subject") or "")
        if not subj:
            continue
        n = d.get("n")
        if n is None:
            m = RX_COUNT.search(str(d.get("text", "")))
            n = parse_number(m.group(1)) if m else None
        if n is None:
            continue
        by_subject.setdefault(subj, []).append((n, d.get("slide"), sorted(set(d.get("members") or []))))
    # A count and a span printed in the SAME string describe the same set:
    # "FOUR STATE POSTINGS, 27 TO 31 JUL". The shipped 2026-08-02 defect put a
    # 22 JUL federal event on the span while the honest count held four state
    # postings, so the endpoints have to be members of the count.
    counts = [d for d in decls if d.get("kind") == "count"]
    for d in decls:
        if d.get("kind") != "span":
            continue
        for c in counts:
            if c.get("slide") != d.get("slide") or norm(c.get("text")) != norm(d.get("text")):
                continue
            members = set(str(x) for x in (c.get("members") or []))
            if not members:
                continue
            for label in ("from", "to"):
                ep = d.get(label) or {}
                cid = str(ep.get("claim", ""))
                if cid and cid not in members:
                    fails.append("COUPLING: S%s %r prints a count and a span in one "
                                 "string, but the span's %s endpoint %s is not one of "
                                 "the counted members (%s). The span has to run over "
                                 "the things being counted."
                                 % (d.get("slide"), str(d.get("text"))[:48], label, cid,
                                    ", ".join(sorted(members))))

    for subj, rows in by_subject.items():
        nums = {r[0] for r in rows}
        if len(nums) > 1:
            fails.append("CONTRADICTION: subject %r is counted as %s on slides %s. "
                         "One deck, one number." %
                         (subj, " and ".join(str(n) for n in sorted(nums)),
                          ", ".join(str(r[1]) for r in rows)))
        elif len(rows) > 1:
            sets = {tuple(r[2]) for r in rows}
            if len(sets) > 1:
                fails.append("CONTRADICTION: subject %r is counted %d on slides %s but "
                             "from different member claims %s."
                             % (subj, rows[0][0], ", ".join(str(r[1]) for r in rows),
                                " vs ".join(str(list(s)) for s in sets)))


# ------------------------------------------------------------------- driver

def run(run_dir, render_report_path=None, aggregates_path=None, claims_path=None):
    run_dir = Path(run_dir)
    rr_path = Path(render_report_path) if render_report_path else None
    if rr_path is None:
        for cand in (run_dir / "render" / "render_report.json", run_dir / "render_report.json"):
            if cand.exists():
                rr_path = cand
                break
    if rr_path is None or not rr_path.exists():
        return 2, {"error": "render_report.json not found under %s" % run_dir}
    ag_path = Path(aggregates_path) if aggregates_path else run_dir / "aggregates.json"
    cl_path = Path(claims_path) if claims_path else run_dir / "claims.json"

    try:
        rr = json.loads(rr_path.read_text())
    except (OSError, ValueError) as e:
        return 2, {"error": "cannot read %s: %s" % (rr_path, e)}
    claims = {}
    if cl_path.exists():
        try:
            cj = json.loads(cl_path.read_text())
            for c in cj.get("claims", []):
                # Key by BOTH the fact-checker's "claim_id" and the shorter
                # "id" some emitters use, so a member id resolves whichever
                # field the claim was written with. A run whose claims.json
                # carried only "claim_id" (no "id") silently keyed every claim
                # under "None" and every member/from_claim lookup missed while
                # claims_check stayed green (2026-08-18). Register every name a
                # claim answers to; do not overwrite an already-registered key.
                for key in (c.get("id"), c.get("claim_id")):
                    if key is None:
                        continue
                    claims.setdefault(str(key), c)
        except ValueError as e:
            return 2, {"error": "cannot read %s: %s" % (cl_path, e)}

    hits = detect(rendered_strings(rr))
    fails, warns = [], []

    decls = []
    if ag_path.exists():
        try:
            aj = json.loads(ag_path.read_text())
        except ValueError as e:
            return 2, {"error": "cannot read %s: %s" % (ag_path, e)}
        decls = aj.get("aggregates", aj if isinstance(aj, list) else [])
        if not isinstance(decls, list):
            return 2, {"error": "%s: 'aggregates' must be a list" % ag_path}
    elif hits:
        # A check that cannot look is a FAIL, never a stale pass (the
        # caption_check --ledger precedent, 2026-07-2x).
        fails.append("DECLARATION: %d aggregate assertion(s) are printed on the "
                     "slides but %s does not exist. Every number a slide derives "
                     "from claims has to be declared and re-derivable."
                     % (len(hits), ag_path))

    if not claims and hits:
        fails.append("CLAIMS: %s not found, so no aggregate can be re-derived." % cl_path)

    # AN IMPOSSIBLE SUBSET IS REPORTED WHETHER OR NOT ANYONE DECLARED IT
    # (Codex, PR #391). "Twelve of the ten items" counts more members than the
    # set has, and no declaration can make it true, so it does not get to be a
    # missing-paperwork finding. It is also the shape the count detector used
    # to be handed, where only "ten items" was read and the numerator was
    # ignored.
    for h in hits:
        if h.get("impossible"):
            fails.append("IMPOSSIBLE subset on S%d: %r (in %r) counts %d of a set "
                         "of %d. Re-read the claim's enumeration or rewrite the "
                         "slide; no declaration can make this true."
                         % (h["slide"], h["fragment"], h["text"][:70],
                            h["n"], h["of"]))

    used = [False] * len(decls)
    covered = {}
    undeclared = []
    for h in hits:
        idx = [i for i, d in enumerate(decls) if isinstance(d, dict) and covers(d, h)]
        if not idx:
            if ag_path.exists() and not h.get("impossible"):
                undeclared.append(h)
            continue
        for i in idx:
            used[i] = True
            covered.setdefault(i, []).append(h)
    for h in undeclared:
        fails.append("UNDECLARED %s on S%d: %r (in %r). An aggregate is a fresh "
                     "factual assertion; declare it in %s with the claims it is "
                     "derived from, or rewrite the slide."
                     % (h["kind"], h["slide"], h["fragment"], h["text"][:70], ag_path.name))
    for i, d in enumerate(decls):
        if not used[i] and isinstance(d, dict):
            warns.append("STALE declaration, no rendered string matches it: S%s %r [%s]"
                         % (d.get("slide", "?"), str(d.get("text", ""))[:50], d.get("kind")))
    # ONE DECLARATION ANSWERS FOR ONE PRINTED PHRASE (Codex, PR #391). Without
    # "fragment" a declaration covers every detection whose fragment sits inside
    # its text, and verify() then reads that text with a single .search(), which
    # finds the FIRST phrase only. So a node printing "Two of the four items
    # name air. Three of the four items name land." was covered twice by one
    # declaration and checked once, and the second assertion was never verified
    # at all. The declaration has to say which phrase it answers for.
    for i, hs in covered.items():
        # By OCCURRENCE, not by text. Two identical phrases in one node are two
        # assertions, and "fragment" cannot tell them apart because it matches
        # on text, so it is no escape here: a declaration covering more than one
        # occurrence is refused whether or not it carries one. The cure is one
        # declaration per assertion, and where the two read identically, a slide
        # that says them differently.
        # WITHIN ONE NODE. A number printed in four places on a slide is one
        # assertion said four times, correctly answered by one declaration, and
        # verify() reads the same thing for each. The defect is two occurrences
        # inside ONE rendered string, because verify() reads that string with a
        # single .search() and sees only the first.
        per_node = {}
        for h in hs:
            per_node.setdefault(norm(h["text"]), set()).add(
                (h.get("at"), norm(h["fragment"])))
        occ = max(per_node.values(), key=len) if per_node else set()
        if len(occ) < 2:
            continue
        hs = [h for h in hs if (h.get("at"), norm(h["fragment"])) in occ]
        frags = sorted({repr(h["fragment"]) for h in hs})
        fails.append("AMBIGUOUS declaration on S%s: %r covers %d printed "
                     "assertion(s) (%s) and is checked against only one of them. "
                     "Declare each separately with its own exact \"fragment\"; "
                     "where two read identically, rewrite the slide so they do "
                     "not."
                     % (decls[i].get("slide", "?"),
                        str(decls[i].get("text", ""))[:60], len(occ),
                        "; ".join(frags[:4])))

    for d in decls:
        if isinstance(d, dict):
            verify(d, claims, fails, warns)
        else:
            fails.append("DECLARATION: entry is not an object: %r" % (d,))
    cross_check([d for d in decls if isinstance(d, dict)], fails)

    not_rederived = [{"slide": d.get("slide"), "text": d.get("text"), "note": d.get("note")}
                     for d in decls if isinstance(d, dict) and d.get("kind") == "design"]
    # The enumeration, split the way the slide says it splits, written into the
    # report so a critic and the scorer can read the items rather than the
    # number. That is the part of this no machine can decide.
    subsets = [{"slide": d.get("slide"), "fragment": d.get("fragment") or d.get("text"),
                "member": d.get("member") or d.get("claim"),
                "predicate": d.get("predicate"), "terms": d.get("terms"),
                "selected": d.pop("_selected_items", None),
                "remainder": d.pop("_remainder_items", None)}
               for d in decls if isinstance(d, dict) and d.get("kind") == "subset"]

    rep = {
        "run_dir": str(run_dir),
        "render_report": str(rr_path),
        "aggregates_file": str(ag_path),
        "detected": len(hits),
        "declared": len(decls),
        "detections": hits,
        "not_rederived": not_rederived,
        "subsets": subsets,
        "fails": fails,
        "warns": warns,
        "verdict": "FAIL" if fails else "PASS",
    }
    return (1 if fails else 0), rep


def main():
    ap = argparse.ArgumentParser(
        description="Re-derive every aggregate number printed on a slide.")
    ap.add_argument("--run-dir")
    ap.add_argument("--site", action="store_true",
                    help="check the BUILT SITE's docket aggregates instead of "
                         "a deck; needs no run dir")
    ap.add_argument("--render-report")
    ap.add_argument("--aggregates")
    ap.add_argument("--claims")
    ap.add_argument("--report", help="where to write aggregate_report.json "
                                     "(default <run-dir>/aggregate_report.json)")
    ap.add_argument("--json", action="store_true", help="print the report as JSON")
    args = ap.parse_args()

    if args.site:
        fails, rep = site_aggregates()
        if args.json:
            print(json.dumps({"fails": fails, **rep}, indent=2))
        else:
            for f in fails:
                print("FAIL:", f)
            print("aggregate_check --site: %s -- %d page(s) print the docket "
                  "source count, expected %s"
                  % ("FAIL" if fails else "PASS",
                     len(rep.get("pages", {})), rep.get("expected")))
        return 1 if fails else 0

    if not args.run_dir:
        ap.error("--run-dir is required unless --site is given")
    code, rep = run(args.run_dir, args.render_report, args.aggregates, args.claims)
    if code == 2:
        print("aggregate_check: %s" % rep.get("error"), file=sys.stderr)
        return 2

    out = Path(args.report) if args.report else Path(args.run_dir) / "aggregate_report.json"
    try:
        out.write_text(json.dumps(rep, indent=2))
    except OSError as e:
        print("aggregate_check: cannot write %s: %s" % (out, e), file=sys.stderr)

    if args.json:
        print(json.dumps(rep, indent=2))
        return code
    for f in rep["fails"]:
        print("FAIL:", f)
    for w in rep["warns"]:
        print("warn:", w)
    for d in rep["not_rederived"]:
        print("not re-derived (design): S%s %r -- %s"
              % (d.get("slide"), d.get("text"), d.get("note")))
    for s in rep.get("subsets", []):
        print("subset: S%s %r [%s] %s"
              % (s.get("slide"), s.get("fragment"), s.get("member"),
                 s.get("predicate")))
        for it in (s.get("selected") or []):
            print("    IN  (%s) %s" % (it["i"], it["text"][:88]))
        for it in (s.get("remainder") or []):
            print("    out (%s) %s" % (it["i"], it["text"][:88]))
    print("aggregate_check: %s -- %d aggregate assertion(s) detected, %d declared -> %s"
          % (rep["verdict"], rep["detected"], rep["declared"], out))
    return code


if __name__ == "__main__":
    sys.exit(main())
