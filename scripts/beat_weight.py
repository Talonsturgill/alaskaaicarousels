#!/usr/bin/env python3
"""Beat weight for story selection (owner, December 6th, 2026).

The owner approved this from the view scorecard read on December 6th: maritime stories scored
1.83 times the account average and science 1.59, while straight government policy scored 0.30
over 65 posts and energy and data centers 0.36. So selection leans toward what works, with the
lift read from ledger/views/scorecard.json at run time and never typed in here, so it moves as
the scorecard moves.

How a candidate is ranked, in this order:
1. Verification first. A candidate whose lead fact is not verified against its primary source
   is never ranked to lead, however well its beat does.
2. Newsworthiness next. The routine scores each candidate's editorial strength from 0 to 10 on
   its own criteria (Alaska impact, freshness, visual potential, would an Alaskan send it on).
3. Beat weight decides close calls. A beat's lift is shrunk toward 1.0 by its sample size
   (shrunk = 2 ** (log2(lift) * n / (n + SHRINK))) and turned into at most BONUS_CAP editorial
   points either way, so a maritime or science story wins a near tie and a big policy story
   with a clear editorial lead still leads.
4. Straight government policy leads only with a concrete number or a date still ahead. A
   government_policy candidate with neither in its text (or its "number" and "date_ahead"
   fields) is held out of the lead and kept as a runner-up.

Follows come first (owner, December 8th, 2026: growth is followers). Once the scorecard's follows
table counts at least MIN_FOLLOWS new follows, a beat's lift is its follow lift (follows its posts
earned against what their platforms earn on average), shrunk the same way. A beat the follows
table hasn't measured on at least 3 posts falls back to its view lift. The view read on December
6th had government policy at 0.28 and business at 0.34, while those two beats earned about 15 of the 40
follows counted on December 8th.

Local stakes outrank the beat (owner, December 9th, 2026: "the story matters. It's relevance
matters. Timing matters"). A candidate that names its `stakes` (what it touches in Alaskans' lives
now, the list is STAKES in scripts/velocity.py: money, power and energy bills, jobs, schools, land,
fish and resources, a local fight) gains STAKES_BONUS points, more than any beat can move, and a
down-weighted beat never counts against it. The view read had energy and data centers at 0.36, but
a plain photo post on the Cook Inlet power link, Alaskans' power costs, reached 25,177 on Facebook
on December 7th, the best post of that week, so the beat's low lift must not steer the picker away
from a local-stakes energy story. With --velocity, a candidate with no stakes, or whose
`source_date` is outside the five day window, is never ranked to lead.

The beat is read from the candidate's text with the same word lists scripts/view_tracker.py
uses to label posts (config/view_tracker.json), so selection and the scorecard speak of the
same beats. A missing or unreadable scorecard means every beat weighs 1.0 and the run goes on.

Usage:
  python3 scripts/beat_weight.py table
  python3 scripts/beat_weight.py rank --file out/<date>/candidates.json [--today YYYY-MM-DD] [--velocity]
  python3 scripts/beat_weight.py --self-test

candidates.json is a list of
  {"id": "...", "headline": "...", "summary": "...", "editorial": 0-10, "verified": true,
   "beat": "optional, overrides the read", "number": "optional hard number",
   "date_ahead": "optional YYYY-MM-DD", "stakes": ["power", ...], "who": "one sentence",
   "source_date": "YYYY-MM-DD"}
rank prints the candidates best first with each one's beat, weight, score and why, as JSON.
"""
import argparse
import json
import math
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / 'scripts'))

SCORECARD = REPO / 'ledger' / 'views' / 'scorecard.json'
CONFIG = REPO / 'config' / 'view_tracker.json'
SHRINK = 10          # a beat with 10 scored posts keeps half its measured log lift
BONUS_CAP = 1.0      # beat weight moves a candidate at most one editorial point either way
MIN_FOLLOWS = 10     # follows the scorecard must count before beats are weighed by follows
POLICY = 'government_policy'
STAKES_BONUS = 1.5   # local stakes now weigh more than any beat (BONUS_CAP) can move a story
FRESH_DAYS = 5       # the five day rule, as scripts/velocity.py FRESH_DAYS
MONTHS = ('january', 'february', 'march', 'april', 'may', 'june', 'july', 'august', 'september',
          'october', 'november', 'december')
MONTH_ABBR = {m[:3]: i + 1 for i, m in enumerate(MONTHS)}
MONTH_DAY = re.compile(r'\b(' + '|'.join(m[:3] for m in MONTHS) + r')[a-z]*\.?\s+(\d{1,2})(?:st|nd|rd|th)?'
                       r'(?:,?\s+(\d{4}))?\b', re.I)
ISO_DATE = re.compile(r'\b(20\d\d)-(\d\d)-(\d\d)\b')


def load_json(path):
    try:
        return json.loads(Path(path).read_text())
    except (OSError, ValueError):
        return None


def beat_lists(config=None):
    config = config if config is not None else load_json(CONFIG) or {}
    return config.get('beats') or {}


def weights(card=None, min_samples=3):
    """{beat: {"lift", "n", "weight", "bonus", "basis"}} from the scorecard: the follows table
    when it has enough follows, the cross-platform view table otherwise."""
    card = card if card is not None else load_json(SCORECARD)
    views = ((card or {}).get('overall') or {}).get('beat') or {}
    follows = (card or {}).get('follows') or {}
    by_follows = {}
    try:
        if float(follows.get('total') or 0) >= MIN_FOLLOWS:
            by_follows = {b: r for b, r in ((follows.get('levers') or {}).get('beat') or {}).items()
                          if int(r.get('n') or 0) >= min_samples}
    except (TypeError, ValueError, AttributeError):
        by_follows = {}
    out = {}
    for beat in set(views) | set(by_follows):
        try:
            if beat in by_follows:
                lift, n, basis = float(by_follows[beat]['lift']), int(by_follows[beat]['n']), 'follows'
            else:
                row = views[beat]
                lift, n, basis = float(row['weighted_lift']), int(row['n']), 'views'
        except (KeyError, TypeError, ValueError):
            continue
        if n < min_samples or lift <= 0:
            weight = 1.0
        else:
            weight = 2 ** (math.log2(lift) * n / (n + SHRINK))
        bonus = max(-BONUS_CAP, min(BONUS_CAP, math.log2(weight)))
        out[beat] = {'lift': lift, 'n': n, 'weight': round(weight, 3), 'bonus': round(bonus, 3),
                     'basis': basis}
    return out


def beat_of(text, lists=None):
    import view_tracker
    return view_tracker.beat_of(text, lists if lists is not None else beat_lists())


def dates_ahead(text, today):
    found = []
    for month, day, year in MONTH_DAY.findall(text or ''):
        try:
            when = date(int(year) if year else today.year, MONTH_ABBR[month[:3].lower()], int(day))
        except ValueError:
            continue
        if not year and when < today and (today - when).days > 180:
            when = when.replace(year=today.year + 1)      # "January 12th" read in December
        if when > today:
            found.append(when.isoformat())
    for year, month, day in ISO_DATE.findall(text or ''):
        try:
            when = date(int(year), int(month), int(day))
        except ValueError:
            continue
        if when > today:
            found.append(when.isoformat())
    return found


def hard_numbers(text):
    """Hard numbers anywhere in the text, read the way scripts/caption_gate.py reads an opener."""
    import caption_gate
    # A date is not a concrete number here: a past date does not let policy lead, and a date
    # still ahead is counted by dates_ahead().
    text = ISO_DATE.sub(' ', MONTH_DAY.sub(' ', text or ''))
    tokens = [t for t in text.split() if not re.fullmatch(r'(?:19|20)\d\d[.,]?', t)]
    return [caption_gate._bare(t) for i, t in enumerate(tokens)
            if caption_gate.is_hard_number(t, tokens[i - 1] if i else '',
                                           tokens[i + 1] if i + 1 < len(tokens) else '')]


def stakes_of(cand):
    """The candidate's valid stakes, from the list in scripts/velocity.py."""
    import velocity
    raw = cand.get('stakes')
    raw = [raw] if isinstance(raw, str) else (raw or [])
    return [k for k in raw if k in velocity.STAKES]


def rank(candidates, today=None, table=None, lists=None, velocity_lane=False):
    today = today or datetime.now(timezone.utc).date()
    table = weights() if table is None else table
    lists = beat_lists() if lists is None else lists
    ranked = []
    for cand in candidates:
        text = ' '.join(str(cand.get(k) or '') for k in ('headline', 'summary', 'angle'))
        beat = cand.get('beat') or beat_of(text, lists)
        row = table.get(beat, {'lift': None, 'n': 0, 'weight': 1.0, 'bonus': 0.0})
        editorial = float(cand.get('editorial') or 0)
        verified = cand.get('verified') is True
        numbers = ([str(cand['number'])] if cand.get('number') else []) + hard_numbers(text)
        ahead = ([str(cand['date_ahead'])] if cand.get('date_ahead')
                 and str(cand['date_ahead']) > today.isoformat() else []) + dates_ahead(text, today)
        why, can_lead = [], verified
        if not verified:
            why.append('not verified against its primary source, never the lead')
        stakes = stakes_of(cand)
        bonus = row['bonus']
        if stakes:
            if bonus < 0:
                why.append('%s beat lift %.2f not counted against a story with local stakes'
                           % (beat, row['lift']))
            bonus = max(0.0, bonus) + STAKES_BONUS
            why.append('local stakes (%s), %+.2f points' % (', '.join(stakes), STAKES_BONUS))
        elif velocity_lane:
            can_lead = False
            why.append('no stated local stake (money, power, jobs, schools, land, fish and resources, '
                       'a local fight), never a velocity post')
        if velocity_lane:
            try:
                age = (today - date.fromisoformat(str(cand.get('source_date')))).days
            except ValueError:
                age = None
            if age is None or not -1 <= age <= FRESH_DAYS:
                can_lead = False
                why.append('source_date %s is outside the %d day window, timing matters'
                           % (cand.get('source_date'), FRESH_DAYS))
        if beat == POLICY and not numbers and not ahead:
            can_lead = False
            why.append('straight government policy with no concrete number and no date still ahead')
        if row['bonus'] and not (stakes and row['bonus'] < 0):
            why.append('%s beat %s lift %.2f over %d posts, %+.2f points' % (
                beat, row.get('basis', 'views'), row['lift'], row['n'], row['bonus']))
        ranked.append({'id': cand.get('id'), 'headline': cand.get('headline'), 'beat': beat,
                       'editorial': editorial, 'beat_weight': row['weight'], 'beat_bonus': row['bonus'],
                       'stakes': stakes, 'score': round(editorial + bonus, 3), 'can_lead': can_lead,
                       'number': numbers[0] if numbers else None, 'date_ahead': ahead[0] if ahead else None,
                       'why': why})
    ranked.sort(key=lambda r: (not r['can_lead'], -r['score'], -r['editorial']))
    return ranked


def self_test():
    card = {'overall': {'beat': {
        'maritime_arctic': {'n': 10, 'weighted_lift': 1.83},
        'science_climate': {'n': 38, 'weighted_lift': 1.59},
        'government_policy': {'n': 65, 'weighted_lift': 0.30},
        'energy_data_centers': {'n': 30, 'weighted_lift': 0.36},
        'education': {'n': 2, 'weighted_lift': 0.10}}}}
    table = weights(card)
    assert table['maritime_arctic']['bonus'] > 0 and table['science_climate']['bonus'] > 0, table
    assert table['government_policy']['bonus'] == -1.0, table
    assert table['education']['weight'] == 1.0, table        # too few posts to count
    lists = {'government_policy': ['legislature', 'bill', 'governor', 'policy'],
             'maritime_arctic': ['vessel', 'arctic', 'saildrone', 'coast guard'],
             'science_climate': ['glacier', 'usgs', 'study']}
    today = date(2026, 12, 6)
    close = [{'id': 'policy', 'headline': 'The governor signs an AI policy for the legislature',
              'summary': 'The bill sets 12 new rules.', 'editorial': 7.5, 'verified': True},
             {'id': 'boat', 'headline': 'An uncrewed Saildrone vessel crosses the Arctic Circle',
              'summary': 'Three months at sea.', 'editorial': 7.2, 'verified': True}]
    order = [r['id'] for r in rank(close, today, table, lists)]
    assert order == ['boat', 'policy'], order                 # maritime wins a close call
    big = [dict(close[0], editorial=9.0), close[1]]
    assert rank(big, today, table, lists)[0]['id'] == 'policy'  # a big policy story still leads
    bare = [{'id': 'bare', 'headline': 'The legislature talks about AI policy', 'summary': 'A governor bill.',
             'editorial': 9.5, 'verified': True}, close[1]]
    out = rank(bare, today, table, lists)
    assert out[0]['id'] == 'boat' and not out[1]['can_lead'], out
    dated = [dict(bare[0], summary='A hearing on the governor bill is set for January 12th.'), close[1]]
    assert rank(dated, today, table, lists)[0]['id'] == 'bare'  # a date still ahead lets it lead
    past = [dict(bare[0], summary='The governor bill hearing was November 12th.'), close[1]]
    assert rank(past, today, table, lists)[0]['id'] == 'boat'
    unverified = [dict(close[1], editorial=9.9, verified=False), close[0]]
    assert rank(unverified, today, table, lists)[0]['id'] == 'policy'
    assert weights({}) == {} and weights({'overall': None}) == {}
    # follows outrank views once the scorecard counts enough of them
    card['follows'] = {'total': 40, 'levers': {'beat': {
        'government_policy': {'n': 34, 'follows': 9.0, 'expected': 6.0, 'lift': 1.43},
        'science_climate': {'n': 15, 'follows': 0.0, 'expected': 4.0, 'lift': 0.2},
        'education': {'n': 2, 'follows': 1.0, 'expected': 0.1, 'lift': 1.8}}}}
    table = weights(card)
    assert table['government_policy']['basis'] == 'follows' and table['government_policy']['bonus'] > 0, table
    assert table['science_climate']['bonus'] < 0, table
    assert table['maritime_arctic']['basis'] == 'views', table   # not in the follows table
    assert table['education']['basis'] == 'views', table         # too few posts measured for follows
    card['follows']['total'] = 5
    assert weights(card)['government_policy']['basis'] == 'views'  # too few follows yet
    assert rank(close, today, {}, lists)[0]['id'] == 'policy'   # no scorecard, editorial alone
    # Local stakes outrank the beat (owner, December 9th, 2026). The Cook Inlet power link, a
    # down-weighted energy story, beats a maritime story of equal news value once it names stakes.
    card = {'overall': {'beat': {'maritime_arctic': {'n': 10, 'weighted_lift': 1.83},
                                 'energy_data_centers': {'n': 30, 'weighted_lift': 0.36}}}}
    table = weights(card)
    lists = dict(lists, energy_data_centers=['power', 'gas', 'data center', 'transmission'])
    power = {'id': 'cook-inlet', 'headline': 'A 70 mile power link under Cook Inlet', 'editorial': 7.0,
             'verified': True, 'summary': 'Chugach and HEA customers on the Kenai pay for the gas shortfall.',
             'source_date': '2026-12-05'}
    boat = dict(close[1], editorial=7.0, source_date='2026-12-05', stakes=['fish_and_resources'])
    assert rank([dict(power), dict(boat, stakes=None)], today, table, lists)[0]['id'] == 'boat'
    out = rank([dict(power, stakes=['power']), dict(boat, stakes=None)], today, table, lists)
    assert out[0]['id'] == 'cook-inlet' and out[0]['score'] >= 7.0 + STAKES_BONUS, out
    gov = {'id': 'governor', 'headline': 'The governor names an AI adviser', 'summary': '1 adviser.',
           'editorial': 9.0, 'verified': True, 'source_date': '2026-12-05'}
    out = rank([gov, dict(power, stakes=['power'])], today, table, lists, velocity_lane=True)
    assert out[0]['id'] == 'cook-inlet' and not out[1]['can_lead'], out    # 48 views, no stake
    stale = dict(power, stakes=['power'], source_date='2026-11-20')
    assert not rank([stale], today, table, lists, velocity_lane=True)[0]['can_lead']
    print('beat_weight self-test OK')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--self-test', action='store_true')
    sub = ap.add_subparsers(dest='cmd')
    sub.add_parser('table', help='print each beat weight from the live scorecard')
    r = sub.add_parser('rank', help='rank candidates, best first')
    r.add_argument('--file', required=True, type=Path)
    r.add_argument('--today', help='Alaska date, YYYY-MM-DD (default: today UTC)')
    r.add_argument('--velocity', action='store_true',
                   help='the velocity lane: no lead without local stakes and a fresh source_date')
    a = ap.parse_args(argv)
    if a.self_test:
        self_test()
        return 0
    if a.cmd == 'table':
        table = weights()
        if not table:
            print('no scorecard beat table on file, every beat weighs 1.0')
        for beat, row in sorted(table.items(), key=lambda item: -item[1]['weight']):
            print('%-22s %-7s lift %.2f  n %3d  weight %.2f  %+.2f points' % (
                beat, row['basis'], row['lift'], row['n'], row['weight'], row['bonus']))
        return 0
    if a.cmd == 'rank':
        candidates = json.loads(a.file.read_text())
        today = date.fromisoformat(a.today) if a.today else None
        print(json.dumps(rank(candidates, today, velocity_lane=a.velocity), indent=1, ensure_ascii=False))
        return 0
    ap.print_help()
    return 2


if __name__ == '__main__':
    sys.exit(main())
