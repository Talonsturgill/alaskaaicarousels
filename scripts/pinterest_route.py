#!/usr/bin/env python3
"""Where an Alaska AI pin goes: the page it links to and the board it is saved to.

Owner, December 6th, 2026: "make our Pinterest actually nice". Fifteen pins had gone out since
December 4th and nine of them linked to the home page, the three film pins to the generic films
page, and every pin sat on the one brand board. Pinterest is a search engine (its own Pin guide,
create.pinterest.com/product-features/how-to-create-pins, read December 6th, 2026, asks for "a URL
that drives traffic back to your site" and that each Pin is saved to "one of your related, curated
boards"), so each pin now links to the page that matches it and sits on the board for its subject.

The page, best first, never the home page while a better page exists:
- a deck edition (<date>) with its archive page built links to that page;
- an agency story links to its own story page, else the tracker record it tells, else the tracker;
- a film links to its own watch page (scripts/upload_post_rest.py reads the film's feed record);
- anything else (a velocity post, the weekly roundup, a date with no page) links to the agency
  record it tells when it tells one, else the best matching topic page, else the home page.

The board, by name from the live board list, one board per pin:
- data-centers and land-and-permitting go to Alaska Data Centers;
- power-and-the-grid goes to Alaska Power and Energy;
- research-and-science and maritime, ocean, fisheries and Arctic science go to Alaska Science and
  Ocean Tech;
- state-policy (bills, the governor) goes to AI Policy in Alaska;
- agency spending, police and the Legislature's own purchases go to AI in Alaska Government;
- anything unclear goes to the brand board.

The topic beats and their terms are the site's own (TOPICS in scripts/site_build.py), so a pin
and the topic page it links to always agree. Pure reads of the checkout; never the network.

    python3 scripts/pinterest_route.py <edition_id>      # prints the route as JSON
    python3 scripts/pinterest_route.py film <video_id>   # writes the film's watch page, prints its route
    python3 scripts/pinterest_route.py --self-test
"""
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / 'docs'
LEDGER = ROOT / 'ledger'
SITE = 'https://alaskaaihq.com/'

# Subject boards by their exact names on Pinterest (created by the owner December 6th, 2026).
BOARDS = {
    'data-centers': 'Alaska Data Centers',
    'power': 'Alaska Power and Energy',
    'science': 'Alaska Science and Ocean Tech',
    'policy': 'AI Policy in Alaska',
    'government': 'AI in Alaska Government',
}
TOPIC_SUBJECT = {
    'data-centers': 'data-centers',
    'land-and-permitting': 'data-centers',
    'power-and-the-grid': 'power',
    'research-and-science': 'science',
    'state-policy': 'policy',
    # defense-and-federal and data-sovereignty have topic pages but no board: the brand board.
}
# Maritime, ocean, fisheries and Arctic science (owner, December 6th, 2026) join the science board
# and its topic page, on top of the site's own research terms.
SCIENCE_TERMS = ('maritime', 'ocean', 'fisheries', 'fishery', 'sea ice', 'arctic science',
                 'arctic research', 'marine science', 'oceanograph', 'seafloor', 'earthquake',
                 'tsunami', 'volcan', 'glacier', 'bering sea', 'gulf of alaska', 'whale')
# Consumer and privacy law from the state's own lawyers is state policy too.
POLICY_TERMS = ('attorney general', 'attorneys general', 'department of law', 'consumer protection',
                'privacy law', 'privacy ombudsman')
# The armed services in Alaska, for the defense topic page (it has no board of its own).
DEFENSE_TERMS = ('army', '11th airborne', 'military', 'navy', 'coast guard', 'space force',
                 'national guard')
# How state, local and legislative bodies buy and use AI. Any of these makes it a government pin.
GOVERNMENT_TERMS = ('procurement', 'request for proposals', 'request for information',
                    ' rfp', ' rfi', 'notice of intent to award', 'checkbook', 'purchase order',
                    'police', 'trooper', 'public safety', 'legislative affairs', 'software license',
                    'license purchase', 'state contract', 'contract award', 'sourcewell',
                    'state employee', 'myalaska', 'vendor payment', 'paid insight', 'agency spending')
ID = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*')
DATE = re.compile(r'\d{4}-\d{2}-\d{2}')
STOP = {'ai', 'and', 'the', 'of', 'for', 'a', 'an', 'to', 'in', 'state', 'alaska'}


def _json(path):
    try:
        return json.loads(Path(path).read_text())
    except (OSError, ValueError):
        return None


def topics():
    """The site's own beats. Empty when site_build can't be read, so nothing routes on a guess."""
    try:
        sys.path.insert(0, str(ROOT / 'scripts'))
        import site_build
        return [t for t in site_build.TOPICS if isinstance(t, dict) and t.get('slug')]
    except Exception:  # a broken site build never stops a pin, it only loses the topic page
        return []


def _flatten(value):
    if isinstance(value, str):
        return [] if value.startswith(('http://', 'https://')) else [value]
    if isinstance(value, list):
        return [s for item in value for s in _flatten(item)]
    if isinstance(value, dict):
        return [s for k, item in value.items()
                if k not in ('edition_id', 'sources', 'platforms', 'track', 'voice', 'format', 'x', 'published')
                for s in _flatten(item)]
    return []


def story_text(edition_id, ledger=LEDGER):
    """(lowercase text that says what the edition is about, explicit beats or None, agency record or None)."""
    edition = edition_id if isinstance(edition_id, str) else ''
    beats, record = None, None
    parts = []
    stories = (_json(Path(ledger) / 'agency_stories.json') or {}).get('stories') or []
    for story in stories:
        if isinstance(story, dict) and story.get('edition_id') == edition:
            record = story.get('record_id') if ID.fullmatch(str(story.get('record_id') or '')) else None
            parts += _flatten({k: v for k, v in story.items() if k != 'record_id'})
    agency = re.fullmatch(r'\d{4}-\d{2}-\d{2}-agency-([a-z0-9-]+)', edition)
    if agency and record is None and (Path(ledger).parent / 'docs' / 'agency-ai' / agency.group(1)).is_dir():
        record = agency.group(1)
    if DATE.fullmatch(edition):
        for entry in (_json(Path(ledger) / 'topics.json') or {}).get('entries') or []:
            if isinstance(entry, dict) and entry.get('run_date') == edition:
                if entry.get('beats'):
                    beats = [b for b in entry['beats'] if isinstance(b, str)]
                parts += _flatten([entry.get(k) for k in ('topic', 'angle', 'entities', 'keywords')])
    for name, key in (('velocity.json', 'posts'), ('weekly_roundups.json', 'roundups')):
        for entry in (_json(Path(ledger) / name) or {}).get(key) or []:
            if isinstance(entry, dict) and entry.get('edition_id') == edition:
                parts += _flatten(entry)
    return ' '.join(parts).lower(), beats, record


def best_topic(text, beats=None, beat_list=None):
    """The site beat this text is most about, by the site's own terms, or None."""
    beat_list = topics() if beat_list is None else beat_list
    slugs = [t['slug'] for t in beat_list]
    if beats:
        known = [b for b in beats if b in slugs]
        if known:
            return known[0]
    hay = ' ' + text + ' '
    scores = []
    for order, topic in enumerate(beat_list):
        terms = tuple(topic.get('terms') or ())
        if topic['slug'] == 'research-and-science':
            terms += SCIENCE_TERMS
        if topic['slug'] == 'state-policy':
            terms += POLICY_TERMS
        if topic['slug'] == 'defense-and-federal':
            terms += DEFENSE_TERMS
        hits = sum(1 for term in terms if term in hay)
        if hits:
            scores.append((-hits, order, topic['slug']))
    return min(scores)[2] if scores else None


BUYING = ('contract', 'license', 'subscription', ' paid ', 'purchase', 'checkbook', 'payment')


def is_government(text, record=None, topic=None):
    """An agency story, any agency-spending term, or the Legislature buying something for itself
    when the story is not plainly about another beat (a data center bill names contracts too)."""
    hay = ' ' + text + ' '
    return (bool(record) or any(term in hay for term in GOVERNMENT_TERMS)
            or (topic in (None, 'state-policy') and 'legislat' in hay
                and any(term in hay for term in BUYING)))


def agency_record(text, root=DOCS):
    """The agency tracker record a story tells: all but at most one distinctive word of its ID (and
    never fewer than two) are in the text, and no other record fits as well."""
    found = []
    folder = Path(root) / 'agency-ai'
    for page in sorted(folder.glob('*/index.html')) if folder.is_dir() else []:
        slug = page.parent.name
        if not ID.fullmatch(slug) or slug == 'stories':
            continue
        words = [w for w in slug.split('-') if w not in STOP]
        hits = sum(1 for w in words if re.search(r'\b' + re.escape(w), text))
        if len(words) >= 2 and hits >= max(2, len(words) - 1):
            found.append((-hits / len(words), slug))
    found.sort()
    # One clear best record, or none: two records that fit equally well is a guess.
    if found and (len(found) == 1 or found[0][0] < found[1][0]):
        return found[0][1]
    return None


def route(edition_id, docs=DOCS, ledger=LEDGER, beat_list=None):
    """{'link', 'subject', 'board_name', 'topic', 'why'} for an edition of the deck repository."""
    edition = edition_id if isinstance(edition_id, str) else ''
    docs, ledger = Path(docs), Path(ledger)
    text, beats, record = story_text(edition, ledger)
    beat_list = topics() if beat_list is None else beat_list
    topic = best_topic(text, beats, beat_list)
    government = is_government(text, record, topic) or '-agency-' in edition
    if record is None and government:
        record = agency_record(text, docs)
    subject = 'government' if government else TOPIC_SUBJECT.get(topic)
    if DATE.fullmatch(edition) and (docs / 'archive' / edition / 'index.html').is_file():
        link, why = SITE + 'archive/' + edition + '/', 'the edition page'
    elif (re.fullmatch(r'\d{4}-\d{2}-\d{2}-agency-[a-z0-9-]+', edition)
          and (docs / 'agency-ai' / 'stories' / edition / 'index.html').is_file()):
        link, why = SITE + 'agency-ai/stories/' + edition + '/', 'the agency story page'
    elif record and (docs / 'agency-ai' / record / 'index.html').is_file():
        link, why = SITE + 'agency-ai/' + record + '/', 'the agency record it tells'
    elif government and (docs / 'agency-ai' / 'index.html').is_file():
        link, why = SITE + 'agency-ai/', 'the agency tracker'
    elif topic and (docs / 'topics' / topic / 'index.html').is_file():
        link, why = SITE + 'topics/' + topic + '/', 'the matching topic page'
    else:
        link, why = SITE, 'no page matches better'
    return {'link': link, 'subject': subject, 'board_name': BOARDS.get(subject), 'topic': topic,
            'why': why}


def film_route(text, beat_list=None):
    """Subject and topic for a film from its feed record text (title, caption, topic, entities)."""
    text = (text or '').lower()
    topic = best_topic(text, None, beat_list)
    subject = 'government' if is_government(text, None, topic) else TOPIC_SUBJECT.get(topic)
    return {'subject': subject, 'board_name': BOARDS.get(subject), 'topic': topic}


def build_watch_page(video_id, root=ROOT):
    """Write docs/watch/<video_id>/index.html for a film already in docs/videos/videos.json.

    The film routine runs this inside its clone of this repository right after it adds the film to
    the feed (alaska-ai-weekly scripts/publish_feed.py), so the film's own page is live the same
    run and the film's pin can link to it. It is the page site_build.py makes, stamped with the
    date the committed site was built for, and it passes the same copy gates; the next full build
    rewrites it in place. Returns the route for the film's pin."""
    sys.path.insert(0, str(Path(root) / 'scripts'))
    import site_build
    from datetime import date
    if not re.fullmatch(r'[A-Za-z0-9._-]+', video_id or '') or video_id.startswith('.'):
        raise ValueError('watch page ID must be a plain slug')
    videos = {v['id']: v for v in site_build.load_videos()}
    if video_id not in videos:
        raise ValueError('film %s is not in docs/videos/videos.json' % video_id)
    video = videos[video_id]
    docs = Path(root) / 'docs'
    stamp = re.search(r'<!-- UPDATED (\d{4}-\d{2}-\d{2})', (docs / 'index.html').read_text()
                      if (docs / 'index.html').is_file() else '')
    today = date.fromisoformat(stamp.group(1) if stamp else video['date'][:10])
    site_build.THIS_YEAR = today.year  # build() sets this before any page, so the dates read the same
    run_dates = {p.parent.name for p in (docs / 'archive').glob('*/index.html') if DATE.fullmatch(p.parent.name)}
    html = site_build.watch_page(today, site_build.db.DEFAULT_SITE, video, run_dates)
    rel = 'watch/%s/index.html' % video_id
    bad = site_build.db.BANNED.findall(site_build.news_headlines.authored_html(html))
    if bad:
        raise ValueError('banned punctuation on the watch page %r' % bad[:8])
    site_build.prose_colon_gate(rel, html)
    site_build.contraction_gate(rel, html)
    target = docs / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html)
    text = ' '.join(_flatten([video.get(k) for k in ('title', 'caption', 'topic', 'entities')]))
    return dict(film_route(text), watch_page='watch/%s/' % video_id)


def board_key(name):
    return re.sub(r'[^a-z0-9]', '', name.lower()) if isinstance(name, str) else ''


def pick_board(response, subject, brand=None):
    """(board_id, board_name) for this subject from the live board list, else the brand board.

    `brand` is the brand board's (id, name) from pick_pinterest_board. A subject board counts only
    when exactly one live board carries its name, so a renamed or doubled board falls back."""
    boards = response.get('boards') if isinstance(response, dict) else None
    name = BOARDS.get(subject)
    if name and isinstance(boards, list):
        hits = [b for b in boards if isinstance(b, dict) and board_key(b.get('name')) == board_key(name)
                and re.fullmatch(r'[0-9]{1,32}', str(b.get('id', '')))]
        if len(hits) == 1:
            return str(hits[0]['id']), hits[0]['name']
    return brand if brand else (None, None)


def self_test():
    import tempfile
    beat_list = [{'slug': 'data-centers', 'terms': ('data center', 'gigawatt')},
                 {'slug': 'power-and-the-grid', 'terms': ('railbelt', 'turbine', 'gigawatt')},
                 {'slug': 'research-and-science', 'terms': ('uaf', 'seismic')},
                 {'slug': 'state-policy', 'terms': ('governor', 'legislature')},
                 {'slug': 'defense-and-federal', 'terms': ('jber',)}]
    with tempfile.TemporaryDirectory() as root:
        docs, ledger = Path(root) / 'docs', Path(root) / 'ledger'
        for page in ('archive/2026-12-05', 'topics/power-and-the-grid', 'topics/research-and-science',
                     'topics/state-policy', 'agency-ai', 'agency-ai/legislature-vimeo-ai-captioning'):
            (docs / page).mkdir(parents=True)
            (docs / page / 'index.html').write_text('x')
        ledger.mkdir()
        (ledger / 'topics.json').write_text(json.dumps({'entries': [
            {'run_date': '2026-12-05', 'topic': 'A Railbelt turbine', 'keywords': []},
            {'run_date': '2026-12-04', 'topic': 'UAF seismic model', 'beats': ['research-and-science']}]}))
        (ledger / 'velocity.json').write_text(json.dumps({'posts': [
            {'edition_id': '2026-12-05-velocity-3', 'headline': "The Alaska Legislature's AI captions",
             'angle': 'The Legislature paid for a Vimeo AI captioning license, state checkbook',
             'entities': ['Legislative Affairs', 'Vimeo']},
            {'edition_id': '2026-12-05-velocity-1', 'headline': 'Earthquake AI at the Alaska Earthquake Center',
             'keywords': ['seismic']},
            {'edition_id': '2026-12-05-velocity-2', 'headline': 'A chat app sale hearing'}]}))
        (ledger / 'agency_stories.json').write_text(json.dumps({'stories': [
            {'edition_id': '2026-12-03', 'record_id': 'troopers-closure-intelligence-license'}]}))

        def r(edition):
            return route(edition, docs, ledger, beat_list)
        deck = r('2026-12-05')
        assert deck['link'] == SITE + 'archive/2026-12-05/' and deck['subject'] == 'power', deck
        gov = r('2026-12-05-velocity-3')
        assert gov['subject'] == 'government', gov
        assert gov['link'] == SITE + 'agency-ai/legislature-vimeo-ai-captioning/', gov
        quake = r('2026-12-05-velocity-1')
        assert quake['subject'] == 'science' and quake['link'] == SITE + 'topics/research-and-science/', quake
        tracker = route('2026-12-05-velocity-3', docs / 'none', ledger, beat_list)
        assert tracker['link'] == SITE and tracker['subject'] == 'government', tracker
        unclear = r('2026-12-05-velocity-2')
        assert unclear['subject'] is None and unclear['link'] == SITE, unclear  # nothing better exists
        no_page = r('2026-12-04')  # explicit beats, no archive page: the topic page
        assert no_page['link'] == SITE + 'topics/research-and-science/' and no_page['subject'] == 'science', no_page
        story = r('2026-12-03')  # an agency story from the daily deck, page not built here
        assert story['subject'] == 'government', story
        lane = r('2026-12-06-agency-legislature-vimeo-ai-captioning')
        assert lane['link'] == SITE + 'agency-ai/legislature-vimeo-ai-captioning/', lane
        assert r('2026-12-06-agency-unknown')['link'] == SITE + 'agency-ai/'
    boards = {'boards': [{'id': '1', 'name': 'Alaska AI'}, {'id': '5', 'name': 'AI in Alaska Government'},
                         {'id': '6', 'name': 'Alaska Power and Energy'}, {'id': '7', 'name': 'Alaska Power and Energy'}]}
    assert pick_board(boards, 'government', ('1', 'Alaska AI')) == ('5', 'AI in Alaska Government')
    assert pick_board(boards, 'power', ('1', 'Alaska AI')) == ('1', 'Alaska AI')  # doubled name: brand
    assert pick_board(boards, None, ('1', 'Alaska AI')) == ('1', 'Alaska AI')
    assert film_route('Alaska State Troopers bought an AI license', beat_list)['subject'] == 'government'
    assert film_route('The Legislative Council renewed its Westlaw contract', beat_list)['subject'] == 'government'
    assert film_route('The Legislature put a data center contract in a gigawatt bill', beat_list)['subject'] == 'data-centers'
    assert film_route('The Legislature passed a bill the governor signed', beat_list)['subject'] == 'policy'
    assert film_route('Railbelt turbines and AI load', beat_list)['board_name'] == 'Alaska Power and Energy'
    real = topics()
    assert {t['slug'] for t in real} >= set(TOPIC_SUBJECT), 'site_build TOPICS lost a beat the boards use'
    print('pinterest_route self-test OK')
    return 0


def main(argv):
    if argv[1:] == ['--self-test']:
        return self_test()
    if len(argv) == 3 and argv[1] == 'film':
        print(json.dumps(build_watch_page(argv[2]), indent=1))
        return 0
    if len(argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    print(json.dumps(route(argv[1]), indent=1))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
