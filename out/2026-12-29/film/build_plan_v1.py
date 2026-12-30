"""Builds scene_plan.json and kit.json for deck Reel No.148 from the locked voice_timing.json."""
import json, sys
from datetime import datetime, timezone

ROOM = '/home/user/alaskaaicarousels/out/2026-12-29/room'
FILM = '/home/user/alaskaaicarousels/out/2026-12-29/film'
vt = json.load(open(f'{ROOM}/voice_timing.json'))
WORDS = vt['words']
LINES = vt['lines']
L = len(LINES)


def w(li, word, occ=1, end=False):
    n = 0
    for x in WORDS:
        if x['line'] == li - 1 and (x['norm'] == word or x['w'].lower().strip(".,'") == word):
            n += 1
            if n == occ:
                return round(x['end_s'] if end else x['start_s'], 3)
    raise SystemExit(f'no word {word} in line {li}')


# Cut times (seconds), each under a spoken word, never on a line start.
CUT = {
    's1-a': 0.0, 's1-b': 1.95, 's2-a': 6.38, 's2-b': 9.28, 's3-a': 11.72, 's4-a': 17.12,
    's4-b': 18.98, 's5-a': 22.12, 's5-b': 23.92, 's6-a': 28.66, 's6-b': 32.85,
}
if len(sys.argv) > 1:  # snapped cut times from a previous snap
    CUT.update(json.load(open(sys.argv[1])))
ORDER = list(CUT)
END = round(vt['length_s'] + 1.36, 2)  # deck_reel wants the last line to end 1.3 s before the film does


def dur(sid):
    i = ORDER.index(sid)
    nxt = CUT[ORDER[i + 1]] if i + 1 < len(ORDER) else END
    return round(nxt - CUT[sid], 3)


def lab(i, carries, text=None, at=None):
    d = {'id': i, 'carries_words': carries}
    if text is not None:
        d['text_on_screen'] = text
    if at is not None:
        d['at_s'] = at
    return d


def sfx(what, at, why, kind, gain=-26):
    return {'type': 'sfx', 'what': what, 'at_s': at, 'why': why, 'kind': kind, 'gain_db': gain}


def shot(sid, **k):
    s = {'shot_id': sid, 'start_s': CUT[sid], 'duration_s': dur(sid)}
    s.update(k)
    s.setdefault('characters', [])
    s.setdefault('sound', [])
    return s


S = {}
S['s1-a'] = shot('s1-a', framing='medium', scene='plate',
    purpose='Names the fee as a number on frame 0 and draws it as the gold waterline closing around Unalaska Island.',
    what_the_viewer_sees='Frame 0 is already lit: an engraved chart of Unalaska Island, a hundred silver waterlines echoing its coast out to sea, and above it a large 1.65 PERCENT numeral. A thin gold isoline sits just off the coast. On "percent" the gold band fills in, sweeping once around the island and closing; on "billed" a small mono tag BILLED TO BUYERS lands under the numeral.',
    what_it_adds_beyond_the_words='The fee drawn to scale as one waterline in a hundred, on a real Aleutian coast, the place the money is landed.',
    action={'who': 'gold waterline', 'verb': 'closes around Unalaska Island', 'peak_s': w(1, 'percent'), 'peak_word': 'percent'},
    props_and_labels=[lab('numeral', 'One point six five percent', '1.65 PERCENT'),
                      lab('goldline', 'percent'),
                      lab('billtag', 'billed to Alaska buyers', 'BILLED TO BUYERS', w(1, 'billed')),
                      lab('placeU', 'Alaska', 'UNALASKA')],
    camera={'angle': 'medium', 'move': 'hold', 'motivated_by': 'The numeral and the gold line are the hook and must read in one look, so the chart holds still.', 'easing': 'standard'},
    carry_into_next_cut='The gold band carries into the gold rule on the notice header.',
    transition='cut on action',
    sound=[sfx('soft hit as the gold waterline closes', w(1, 'percent'), 'The number becomes a line on the coast.', 'hit')],
    caption_chunk='1.65 percent, billed')
S['s1-b'] = shot('s1-b', framing='close', scene='plate',
    purpose='Shows who gets billed and that the new thing is the 2027 price list, on the notice itself.',
    what_the_viewer_sees='A paper notice page lies over the darkened chart: FEDERAL REGISTER, DECEMBER 29TH in mono at the top, a gold rule, and an addressee line. On "buyers" the line PROCESSORS AND REGISTERED BUYERS underlines itself in silver; on "prices" the title 2027 STANDARD EX-VESSEL PRICES stamps onto the page.',
    what_it_adds_beyond_the_words='The source and its date, and that processors are billed alongside registered buyers.',
    action={'who': 'notice title', 'verb': 'stamps onto the page', 'peak_s': w(1, 'prices'), 'peak_word': 'prices'},
    props_and_labels=[lab('fr', 'Alaska buyers', 'FEDERAL REGISTER, DECEMBER 29TH'),
                      lab('addr', 'Alaska buyers', 'PROCESSORS AND REGISTERED BUYERS', w(1, 'buyers')),
                      lab('title', 'twenty twenty seven prices', '2027 STANDARD EX-VESSEL PRICES', w(1, 'prices') + 0.13)],
    camera={'angle': 'close', 'move': 'push in slow', 'motivated_by': 'The eye moves from the source line down to the addressee, so the camera leans toward the page.', 'easing': 'standard', 'peak_s': w(1, 'gets')},
    hold='The page holds from the addressee line to the stamped title so both read.',
    carry_into_next_cut='The stamped 2027 title carries into the two price boxes.',
    transition='cut on action',
    caption_chunk='gets its 2027 prices')
S['s2-a'] = shot('s2-a', framing='medium', scene='plate',
    purpose='Puts the halibut price on screen exactly, boxed on its own with its weight basis.',
    what_the_viewer_sees='Two price boxes sit apart on the plate, HALIBUT on the left and SABLEFISH on the right, both empty. On "five" $9.05 drops into the halibut box and seats with a small kick; on "gutted" a tag HEADED AND GUTTED lands under it.',
    what_it_adds_beyond_the_words='The two prices are kept in separate boxes because they are on different weight bases, and both are Alaska-wide.',
    action={'who': 'halibut price', 'verb': 'drops into its box', 'peak_s': w(2, 'five'), 'peak_word': 'five'},
    props_and_labels=[lab('boxH', "halibut's", 'HALIBUT'), lab('boxS', 'sablefish', 'SABLEFISH'),
                      lab('pH', 'nine oh five', '$9.05'),
                      lab('hg', 'headed and gutted', 'HEADED AND GUTTED', w(2, 'gutted')),
                      lab('akwide', "halibut's set", 'ALASKA-WIDE, 2027')],
    camera={'angle': 'medium', 'move': 'hold', 'motivated_by': 'Both empty boxes have to read before the first price lands, so the frame holds.', 'easing': 'standard'},
    hold='The halibut box holds its price and tag so both read before the camera moves on.',
    carry_into_next_cut='The empty sablefish box carries the eye to the right.',
    transition='cut on action',
    sound=[sfx('stamp as the halibut price seats', w(2, 'five'), 'The exact number lands.', 'stamp')],
    caption_chunk='halibut $9.05')
S['s2-b'] = shot('s2-b', framing='medium close', scene='plate',
    purpose='Puts the sablefish price on screen exactly, with its own weight basis, apart from halibut.',
    what_the_viewer_sees='Closer on the sablefish box, the halibut box still at the left edge. On "three" $2.33 drops into the sablefish box; on "weight" a tag ROUND WEIGHT lands under it, while the halibut box keeps HEADED AND GUTTED.',
    what_it_adds_beyond_the_words='Round weight against headed and gutted, so the two numbers are not compared as if they were the same unit.',
    action={'who': 'sablefish price', 'verb': 'drops into its box', 'peak_s': w(2, 'three'), 'peak_word': 'three'},
    props_and_labels=[lab('boxS', 'sablefish'), lab('pS', 'two thirty three', '$2.33'),
                      lab('rw', 'round weight', 'ROUND WEIGHT', w(2, 'weight'))],
    camera={'angle': 'close', 'move': 'truck right', 'motivated_by': 'The second price is the new information, so the camera tracks to its box.', 'easing': 'standard', 'peak_s': w(2, 'two')},
    carry_into_next_cut='The price boxes give way to the year line that bills them.',
    transition='cut',
    caption_chunk='sablefish $2.33')
S['s3-a'] = shot('s3-a', framing='wide', scene='plate',
    purpose='Shows the billing lag: prices start January 1st, 2027, but the invoice tick sits a year later.',
    what_the_viewer_sees='A gold track runs across the engraved shelf off Port Moller, starting at a tick JANUARY 1ST, 2027, PRICES START. On "waits" a small bill tag starts walking the track; on "invoices" the track runs on past the year; on "January" a tick lands at JANUARY 15TH, 2028, INVOICES; on "eight" a last tick lands at FEBRUARY 15TH, 2028, FEES DUE.',
    what_it_adds_beyond_the_words='The start date, the due date and the year in between, so the lag reads as distance on a line.',
    action={'who': 'bill tag', 'verb': 'starts walking the gold track', 'peak_s': w(3, 'waits'), 'peak_word': 'waits'},
    props_and_labels=[lab('t0', 'But the bill waits', 'JANUARY 1ST, 2027', None),
                      lab('t0b', 'But the bill waits', 'PRICES START'),
                      lab('trackrun', 'invoices going out', '2027 LANDINGS', w(3, 'invoices')),
                      lab('t1', 'January fifteenth, twenty twenty eight', 'JANUARY 15TH, 2028  INVOICES', w(3, 'january')),
                      lab('t2', 'twenty twenty eight', 'FEBRUARY 15TH, 2028  FEES DUE', w(3, 'eight')),
                      lab('placeP', 'bill', 'PORT MOLLER')],
    camera={'angle': 'wide', 'move': 'track right', 'motivated_by': 'The camera follows the bill tag along the year so the distance is felt.', 'easing': 'standard', 'peak_s': w(3, 'fifteenth')},
    hold='The track holds from January 15th, 2028 to the cut so both dates read.',
    carry_into_next_cut='The gold track ends where the notice page begins.',
    transition='cut',
    sound=[sfx('tick as the invoice date lands', w(3, 'january'), 'The bill finally arrives on the line.', 'tick')],
    caption_chunk='invoices by January 15th, 2028')
S['s4-a'] = shot('s4-a', framing='close', scene='plate',
    purpose='Shows the turn: the only AI in the fee notice is an abbreviation in its own key.',
    what_the_viewer_sees='Close on the fee notice page, its abbreviation key in mono. On "AI" the two letters AI light up silver in the key; on "notice" a margin tag FEE NOTICE lands beside the page, while a strip below reads ARTIFICIAL INTELLIGENCE: NOT IN THE NOTICE.',
    what_it_adds_beyond_the_words='Where the letters sit, an abbreviation key, and that the phrase artificial intelligence is absent.',
    action={'who': 'letters AI', 'verb': 'light up in the key', 'peak_s': w(4, 'ai'), 'peak_word': 'AI'},
    props_and_labels=[lab('key', 'AI', 'AI'),
                      lab('notag', 'fee notice', 'FEE NOTICE', w(4, 'notice')),
                      lab('absent', 'the only AI', 'ARTIFICIAL INTELLIGENCE: NOT IN THE NOTICE')],
    camera={'angle': 'insert', 'move': 'hold', 'motivated_by': 'Two letters are the whole point, so the insert holds still on them.', 'easing': 'standard'},
    carry_into_next_cut='The lit AI carries into the legend box at the top of the chain map.',
    transition='cut on action',
    caption_chunk='the only AI in the fee notice')
S['s4-b'] = shot('s4-b', framing='wide', scene='plate',
    purpose='Decodes the abbreviation on the map: AI is the Aleutian Islands subarea, the whole chain.',
    what_the_viewer_sees='Pulled back to the whole Aleutian chain wrapped in its merged waterlines, a legend box at the top reading AI = ALEUTIAN ISLANDS SUBAREA. On "Aleutian" a silver leader draws from the box down to the chain; on "Islands" the label ALEUTIAN ISLANDS lands at its gazetteer point.',
    what_it_adds_beyond_the_words='The size and place of the subarea, a chain of islands far west, plotted on a real chart.',
    action={'who': 'leader line', 'verb': 'draws down to the chain', 'peak_s': w(4, 'aleutian'), 'peak_word': 'Aleutian'},
    props_and_labels=[lab('legend', 'stands for the Aleutian Islands subarea', 'AI = ALEUTIAN ISLANDS SUBAREA', None),
                      lab('placeA', 'Aleutian Islands', 'ALEUTIAN ISLANDS', w(4, 'islands'))],
    camera={'angle': 'wide', 'move': 'pull back', 'motivated_by': 'The abbreviation means a whole region, so the camera pulls back to show all of it.', 'easing': 'decel', 'peak_s': w(4, 'subarea')},
    carry_into_next_cut='The legend box gives way to the plan page.',
    transition='cut',
    sound=[sfx('pop as the leader reaches the chain', w(4, 'aleutian'), 'The letters land on a place.', 'pop')],
    caption_chunk='the Aleutian Islands subarea')
S['s5-a'] = shot('s5-a', framing='medium', scene='plate',
    purpose='Moves to a different document, the deployment plan, where the artificial kind actually is.',
    what_the_viewer_sees='A second page, FINAL 2027 ANNUAL DEPLOYMENT PLAN, NMFS, drops onto the plate beside the dimmed fee notice and seats on "kind".',
    what_it_adds_beyond_the_words='The name of the second document and that it is a separate page from the fee notice.',
    action={'who': 'deployment plan page', 'verb': 'drops beside the fee notice', 'peak_s': w(5, 'kind'), 'peak_word': 'kind'},
    props_and_labels=[lab('plan', 'a project', 'FINAL 2027 ANNUAL DEPLOYMENT PLAN'),
                      lab('notdim', 'artificial kind', 'FEE NOTICE')],
    camera={'angle': 'medium', 'move': 'hold', 'motivated_by': 'Both pages must be seen side by side, so the frame holds.', 'easing': 'standard'},
    carry_into_next_cut='The plan page carries into its project row.',
    transition='cut on action',
    caption_chunk='the artificial kind')
S['s5-b'] = shot('s5-b', framing='close', scene='plate',
    purpose="Shows the AI project row inside the plan, with the plan's own meaning of EM, video.",
    what_the_viewer_sees="Close on the plan page. On \"different\" a silver bracket separates it from the fee notice's edge, DIFFERENT DOCUMENT; on \"NMFS\" the project row lights: SCALING AI TOOLS ... ELECTRONIC MONITORING VIDEOS; on \"video\" a margin note lands, EM IN THE PLAN: VIDEO.",
    what_it_adds_beyond_the_words="The project's real title and the plan's own meaning of EM, video.",
    action={'who': 'project row', 'verb': 'lights in the plan', 'peak_s': w(5, 'different'), 'peak_word': 'different'},
    props_and_labels=[lab('diff', 'different', 'DIFFERENT DOCUMENT', w(5, 'different') + 0.14),
                      lab('row', 'AI tools for monitoring video', 'SCALING AI TOOLS', w(5, 'nmfs')),
                      lab('em', 'monitoring video', 'EM IN THE PLAN: VIDEO', w(5, 'video'))],
    camera={'angle': 'close', 'move': 'tilt down slow', 'motivated_by': 'The eye reads from the page title down to the project row.', 'easing': 'standard', 'peak_s': w(5, 'tools')},
    hold='The row holds lit from NMFS to the cut so the title can be read.',
    carry_into_next_cut='The lit row becomes one of five rings.',
    transition='cut',
    caption_chunk='a different NMFS plan')
S['s6-a'] = shot('s6-a', framing='medium wide', scene='plate',
    purpose='Pays off: the AI project is one of five rings, all under the clause pending availability of staff resources.',
    what_the_viewer_sees='The quiet open Gulf south of Kodiak Island, its waterlines thinning to dark. On "five" five hollow silver rings stand in a row, one marked AI TOOLS FOR EM VIDEO. On "pending" the plan\'s clause lands under them in quotes, "PENDING AVAILABILITY OF STAFF RESOURCES", and the rings turn dashed. No date sits beside it.',
    what_it_adds_beyond_the_words='That the condition covers all five, and that the plan gives it no date.',
    action={'who': 'quoted clause', 'verb': 'lands under the five rings', 'peak_s': w(6, 'pending'), 'peak_word': 'pending'},
    props_and_labels=[lab('rings', 'one of five projects', 'AI TOOLS FOR EM VIDEO', w(6, 'five')),
                      lab('clause', 'pending availability of staff resources', '"PENDING AVAILABILITY OF STAFF RESOURCES"'),
                      lab('placeK', 'NOAA intends to support', 'KODIAK ISLAND')],
    camera={'angle': 'medium', 'move': 'hold', 'motivated_by': 'The answer has to be read whole, so the camera holds on the payoff.', 'easing': 'standard'},
    hold='payoff hold on the five rings and the quoted clause, no camera move, from "five" to the cut.',
    carry_into_next_cut='The dashed rings echo the waterlines the loop returns to.',
    transition='cut',
    sound=[sfx('low chime as the clause lands', w(6, 'pending'), 'The payoff, the condition on all five.', 'chime')],
    caption_chunk='pending staff resources')
S['s6-b'] = shot('s6-b', framing='medium', scene='plate',
    purpose='Closes the loop on the opening chart so the replay starts where the film began.',
    what_the_viewer_sees='Back on the Unalaska chart and the 1.65 PERCENT numeral, the gold band settling back to its thin isoline on "resources", the same state as frame 0.',
    what_it_adds_beyond_the_words='The settled money side, the gold waterline, set against the unsettled rings just seen.',
    action={'who': 'gold waterline', 'verb': 'settles to its thin isoline', 'peak_s': round(w(6, 'resources') + 0.14, 3), 'peak_word': 'resources'},
    props_and_labels=[lab('numeral', 'resources', '1.65 PERCENT'), lab('goldline', 'resources'), lab('placeU', 'resources', 'UNALASKA')],
    camera={'angle': 'medium', 'move': 'hold', 'motivated_by': 'The loop needs the exact framing of frame 0, so the camera holds.', 'easing': 'standard'},
    carry_into_next_cut='The last frame is frame 0: the same chart, numeral and thin gold isoline.',
    transition='cut',
    caption_chunk='resources')

LINE_SHOTS = {1: ['s1-a', 's1-b'], 2: ['s2-a', 's2-b'], 3: ['s3-a'], 4: ['s4-a', 's4-b'], 5: ['s5-a', 's5-b'], 6: ['s6-a', 's6-b']}
ACCENT = {1: 'percent', 2: 'five', 3: 'waits', 4: 'ai', 5: 'different', 6: 'pending'}
ACCENT_SHOW = {1: 'percent', 2: 'five', 3: 'waits', 4: 'AI', 5: 'different', 6: 'pending'}
narr = json.load(open('/home/user/alaskaaicarousels/out/2026-12-29/narration.json'))
BEATS = [
    ('b1', 'The 1.65 percent observer fee billed to Alaska buyers gets its 2027 prices.', 'THEREFORE'),
    ('b2', 'So halibut is set at $9.05 headed and gutted and sablefish at $2.33 round weight.', 'BUT'),
    ('b3', 'But the bill waits, with invoices going out by January 15th, 2028.', 'BUT'),
    ('b4', 'Yet the only AI in the fee notice stands for the Aleutian Islands subarea.', 'THEREFORE'),
    ('b5', 'So the artificial kind is a project in a different NMFS plan on AI tools for monitoring video.', 'BUT'),
    ('b6', 'But it is one of five projects NOAA intends to support, pending availability of staff resources.', 'END'),
]
beats = []
for i, (bid, summ, link) in enumerate(BEATS, start=1):
    ln = LINES[i - 1]
    beats.append({'beat_id': bid, 'summary': summ, 'link_to_next': link, 'lines': [{
        'line_id': f'l{i}', 'text': ln['text'], 'start_s': ln['start_s'], 'end_s': ln['end_s'],
        'accent_word': ACCENT_SHOW[i], 'accent_word_s': w(i, ACCENT[i]), 'claim_ids': narr['claims_by_line'][i - 1],
        'shots': [S[s] for s in LINE_SHOTS[i]]}]})

plan = {
    'film_id': 'deck-reel-148-hundred-waterlines', 'edition': '2026-12-29', 'fps': 30,
    'planned_utc': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    'proposition': "NMFS has set the 2027 standard prices behind Alaska's 1.65 percent observer fee and its billing dates, while the AI project in its 2027 plan, an EM video project, waits pending availability of staff resources.",
    'payoff_frame': 'The five hollow project rings of the 2027 deployment plan sit under the plan\'s own quoted clause, "Pending availability of staff resources", with no date beside it, then the frame loops to the opening 1.65 percent waterline.',
    'hook_question': 'What will the 1.65 percent fee be charged on in 2027?',
    'hook_answered_at_s': w(2, 'five'),
    'voice': {'sha256': vt['voice_sha256'], 'timing': 'room/voice_timing.json', 'lead_s': vt['lead_s'], 'gap_s': vt['gap_s']},
    'stake': {'words': 'billed', 'on_screen_s': w(1, 'billed'), 'shot_id': 's1-a'},
    'protagonist': {'cast_id': 'buyers', 'named_in_line': 'l1', 'objective': 'Know what the 1.65 percent fee will charge on 2027 landings and when the bill comes.',
                    'obstacle': 'The bill for 2027 arrives in 2028, and the only AI in the program is a plan project still pending staff.'},
    'cast': [{'cast_id': 'buyers', 'role': 'processors and registered buyers who pay the fee', 'named_in_line': 'l1', 'named_words': 'Alaska buyers'}],
    'key_idea_metaphors': {'candidates': ['the fee as one gold waterline in a hundred around a real coast',
                                          'the billing lag as a bill tag walking a year-long gold track',
                                          'the AI projects as five hollow rings under one quoted clause'],
                           'chosen': 'the gold waterline opens and closes the film; the hollow rings are the payoff'},
    'notes': 'Weighed three pictures for the key idea (see key_idea_metaphors). Charts are computed from the committed npacific DEM (land mask, exact distance waterlines at 6 px pitch), every place label plotted through the akProject conic from assets/geo/ak-gazetteer.json. No price is drawn at a place; prices are Alaska-wide. No per pound, no cameras, nothing reviewing anything, no plan date.',
    'beats': beats,
    'music': {'track_id': 'tbd', 'in_at_frame': 0, 'ending': "The track's real ending lands on the last frame.", 'edits_on_downbeats': True},
    'ending': {'last_line_id': f'l{L}', 'loops_to_frame_0': 'Graphic match: the last shot returns to the Unalaska chart with the 1.65 PERCENT numeral and the thin gold isoline, the exact framing and state of frame 0, so the replay starts on the same frame.'},
    'length_s': END,
}
if len(sys.argv) > 2:
    plan['music'] = json.load(open(sys.argv[2]))['music']
json.dump(plan, open(f'{FILM}/scene_plan.json', 'w'), indent=1, ensure_ascii=False)

# kit.json: one scene, invisible chips that carry each shot's event (the custom components draw everything).
EV = {'s1-a': (1, 'percent'), 's1-b': (1, 'prices'), 's2-a': (2, 'five'), 's2-b': (2, 'three'), 's3-a': (3, 'waits'),
      's4-a': (4, 'AI'), 's4-b': (4, 'Aleutian'), 's5-a': (5, 'kind'), 's5-b': (5, 'different'), 's6-a': (6, 'pending'),
      's6-b': (6, 'resources')}
COMP = {'s1-a': 'V148Cover', 's1-b': 'V148Notice', 's2-a': 'V148Price', 's2-b': 'V148Price', 's3-a': 'V148Lag',
        's4-a': 'V148Abbrev', 's4-b': 'V148Chain', 's5-a': 'V148Plan', 's5-b': 'V148Plan', 's6-a': 'V148Rings', 's6-b': 'V148Cover'}
props, events, shots = [], [], {}
for i, (sid, (li, word)) in enumerate(EV.items()):
    pid = 'e' + sid.replace('-', '')
    props.append({'id': pid, 'type': 'chip', 'x': 540, 'y': 3000, 'args': {'text': '', 'fill': '#07101A'}})
    events.append({'prop': pid, 'act': 'show', 'at': {'line': f'l{li}', 'word': word}})
    shots[sid] = {'scene': 'plate', 'component': COMP[sid]}
kit = {'scenes': {'plate': {'set': 'office', 'set_args': {}, 'actors': [], 'props': props, 'events': events}},
       'shots': shots, 'captions': False, 'tag': '',
       'grade': {'warmth': 0.0, 'vignette': 0.3, 'grain': 0.03, 'bloom': 0.15}}
json.dump(kit, open(f'{FILM}/kit.json', 'w'), indent=1)
print('ok', END)
