"""Replan (panel 1) for deck Reel No.148: builds scene_plan.json and kit.json from the locked voice.

Times: `vt()` is the locked voice_timing.json word (syllable estimate, what validate checks). `m()` is the
MEASURED word onset from video_kit prep's alignment of the real takes (film/film.json timing), which pins
every comma to a real pause in the audio (checked against an energy scan: "billed" 2.33, "gets" 3.85,
"pending" 31.43). Faster-whisper base word times were also taken (film/whisper_words.json) but drift on
line 5. Picture events, peaks and sfx sit on m(); validate's windows are met against vt().
"""
import json, sys
from datetime import datetime, timezone

ROOM = '/home/user/alaskaaicarousels/out/2026-12-29/room'
FILM = '/home/user/alaskaaicarousels/out/2026-12-29/film'
vt_ = json.load(open(f'{ROOM}/voice_timing.json'))
WORDS = vt_['words']
LINES = vt_['lines']
MEAS = json.load(open(f'{FILM}/film_measured_timing.json'))['lines']
L = len(LINES)


def _n(s):
    return ''.join(ch for ch in s.lower() if ch.isalnum() or ch == "'").strip("'")


def vt(li, word, occ=1, end=False):
    n = 0
    for x in WORDS:
        if x['line'] == li - 1 and (x['norm'] == _n(word) or _n(x['w']) == _n(word)):
            n += 1
            if n == occ:
                return round(x['end_s'] if end else x['start_s'], 3)
    raise SystemExit(f'no word {word} in line {li}')


def m(li, word, occ=1, off=0.0):
    n = 0
    for x in MEAS[li - 1]['words']:
        if _n(x['w']) == _n(word):
            n += 1
            if n == occ:
                return round(x['s'] + off, 3)
    raise SystemExit(f'no measured word {word} in line {li}')


# Cuts on the music grid (Covert Affair, beats every 0.44 s), each under a spoken word or a J cut.
CUT = {
    's1-a': 0.0, 's1-b': 1.76, 's2-a': 6.60, 's2-b': 9.24, 's3-a': 11.00, 's3-b': 15.84,
    's4-a': 17.16, 's4-b': 19.82, 's5-a': 22.02, 's5-b': 24.20, 's6-a': 28.60, 's6-b': 30.80,
}
ORDER = list(CUT)
END = round(vt_['length_s'] + 1.36, 2)  # deck_reel needs the film to run 1.3 s past the last line's end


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


def ch(cid, words, verb, peak, obj, obs, ent='E1', why=None):
    c = {'cast_id': cid, 'acts_on_words': words, 'verb': verb, 'peak_s': peak, 'objective': obj, 'obstacle': obs, 'entrance': ent}
    if why:
        c['entrance_why'] = why
    return c


def shot(sid, **k):
    s = {'shot_id': sid, 'start_s': CUT[sid], 'duration_s': dur(sid)}
    s.update(k)
    s.setdefault('characters', [])
    s.setdefault('sound', [])
    return s


B_OBJ = 'Know what the 1.65 percent fee charges on 2027 landings and when the bill comes.'
B_OBS = 'The bill for 2027 landings does not come until 2028.'
N_OBJ = 'List the EM projects NMFS intends to support in 2027.'
N_OBS = 'Its support for them is pending availability of staff resources.'
FIND = 'The search bar from frame 0, FEE NOTICE, "AI", 1 MATCH, rides the top of the frame and keeps the question open.'

S = {}
S['s1-a'] = shot('s1-a', framing='medium', scene='plate',
    purpose='Names the fee as a number on frame 0, draws it to scale against the value it is taken from, and opens the AI question.',
    what_the_viewer_sees='Frame 0 is already lit: a search bar at the top reads FEE NOTICE, "AI", 1 MATCH with a blinking caret; under it OBSERVER FEE, 2027, a large 1.65 PERCENT and a long value bar marked OF EX-VESSEL VALUE. The Aleutian chain lies unlabelled in the engraved sea below. On "percent" a gold sliver fills exactly 1.65 percent of the bar.',
    what_it_adds_beyond_the_words='How small 1.65 percent is against the whole ex-vessel value, drawn to scale, and the open question the film answers later: the notice holds one "AI".',
    action={'who': 'gold fee sliver', 'verb': 'fills 1.65 percent of the value bar', 'peak_s': m(1, 'percent', off=-0.1), 'peak_word': 'percent'},
    props_and_labels=[lab('findbar', 'One point six five percent', 'FEE NOTICE "AI" 1 MATCH'),
                      lab('numeral', 'One point six five percent', '1.65 PERCENT'),
                      lab('valuebar', 'percent', 'OF EX-VESSEL VALUE'),
                      lab('feehead', 'One point six five percent', 'OBSERVER FEE, 2027')],
    camera={'angle': 'medium', 'move': 'creep', 'motivated_by': 'The number and its scale must read in one look, so the camera only creeps.', 'easing': 'standard'},
    carry_into_next_cut='The search bar stays at the top as the picture cuts to the dock.',
    transition='cut',
    sound=[sfx('tick as the gold sliver fills the bar', m(1, 'percent', off=-0.1), 'The fee lands at its true size.', 'tick')],
    caption_chunk='1.65 percent')
S['s1-b'] = shot('s1-b', framing='wide', scene='plate',
    purpose='Shows the people the fee is invoiced to, on their dock, and the new thing: the 2027 price sheet.',
    what_the_viewer_sees='Low angle on a night dock. Two buyers in watch caps tower against the sky. On "billed" a card lands: INVOICED TO PROCESSORS AND REGISTERED BUYERS. On "buyers" the near buyer lifts a clipboard and looks up. On "prices" the far buyer reaches up and pins a sheet, 2027 STANDARD PRICES, to the post.',
    what_it_adds_beyond_the_words='Who exactly is invoiced (processors as well as registered buyers) and that the price list is a posted sheet those buyers work from.',
    action={'who': 'far buyer', 'verb': 'pins the 2027 price sheet to the post', 'peak_s': m(1, 'prices'), 'peak_word': 'prices'},
    characters=[ch('buyers', 'buyers', 'lifts the clipboard and looks up', m(1, 'buyers'), B_OBJ, B_OBS)],
    props_and_labels=[lab('findbar', 'gets its twenty twenty seven prices', 'FEE NOTICE "AI" 1 MATCH'),
                      lab('invoiced', 'billed to Alaska buyers', 'INVOICED TO PROCESSORS AND REGISTERED BUYERS', m(1, 'billed')),
                      lab('sheet', 'twenty twenty seven prices', '2027 STANDARD PRICES')],
    camera={'angle': 'wide', 'move': 'push in slow', 'motivated_by': 'The buyers are the stake, so the low camera leans in on them.', 'easing': 'standard', 'peak_s': m(1, 'twenty')},
    hold='The dock holds from the clipboard to the pinned sheet so the buyers can act.',
    carry_into_next_cut='The pinned price sheet carries into the scale where the first price is weighed.',
    transition='cut on action',
    caption_chunk='billed to Alaska buyers')
S['s2-a'] = shot('s2-a', framing='medium', scene='plate',
    purpose='Puts the halibut price on screen exactly, on its weight basis, as a buyer weighs the fish.',
    what_the_viewer_sees='A dock scale with a dial. The buyer lowers a halibut with its head cut off square into the pan on "nine"; the gold needle swings. On "five" a card seats: HALIBUT, $9.05, HEADED AND GUTTED WEIGHT, ALASKA-WIDE. On "gutted" a gold line traces the square cut where the head was.',
    what_it_adds_beyond_the_words='What headed and gutted looks like (the head is gone) and that the price is one Alaska-wide figure.',
    action={'who': 'halibut price card', 'verb': 'seats beside the scale', 'peak_s': m(2, 'five'), 'peak_word': 'five'},
    characters=[ch('buyers', 'nine', 'lowers the headed halibut into the pan', m(2, 'nine'), B_OBJ, B_OBS)],
    props_and_labels=[lab('findbar', "halibut's set", 'FEE NOTICE "AI" 1 MATCH'),
                      lab('pH', 'nine oh five', '$9.05'),
                      lab('basisH', 'headed and gutted', 'HEADED AND GUTTED WEIGHT, ALASKA-WIDE'),
                      lab('cutline', 'gutted', None, m(2, 'gutted'))],
    camera={'angle': 'medium', 'move': 'hold', 'motivated_by': 'The fish, the needle and the price have to read together, so the frame holds.', 'easing': 'standard'},
    carry_into_next_cut='The halibut price shrinks into a small box at the top left of the next shot.',
    transition='cut on action',
    sound=[sfx('stamp as the halibut price seats', m(2, 'five'), 'The exact number lands.', 'stamp')],
    caption_chunk="halibut's set at $9.05")
S['s2-b'] = shot('s2-b', framing='overhead', scene='plate',
    purpose='Puts the sablefish price on screen exactly, on its own weight basis, apart from halibut.',
    what_the_viewer_sees='Straight down into a fish tote on the dock: three whole sablefish, heads and tails on. The halibut price sits in its own small box at the top left. On "three" a card seats: SABLEFISH, $2.33, ROUND WEIGHT, ALASKA-WIDE. On "round" a silver line runs all the way around one whole fish.',
    what_it_adds_beyond_the_words='Round weight means the whole fish, head on, so $2.33 and $9.05 are on different bases and are not compared.',
    action={'who': 'sablefish price card', 'verb': 'seats over the tote', 'peak_s': m(2, 'three'), 'peak_word': 'three'},
    props_and_labels=[lab('findbar', 'sablefish', 'FEE NOTICE "AI" 1 MATCH'),
                      lab('pHsmall', 'sablefish', 'HALIBUT $9.05 HEADED AND GUTTED WEIGHT'),
                      lab('pS', 'two thirty three', '$2.33'),
                      lab('basisS', 'round weight', 'ROUND WEIGHT, ALASKA-WIDE'),
                      lab('wholering', 'round', None, m(2, 'round'))],
    camera={'angle': 'overhead', 'move': 'arc slow', 'motivated_by': 'Looking down into the tote shows the whole fish, and the slow turn keeps the still tote alive.', 'easing': 'standard'},
    carry_into_next_cut='The dock carries into the year line under the waiting buyer.',
    transition='cut',
    caption_chunk='sablefish $2.33')
S['s3-a'] = shot('s3-a', framing='wide', scene='plate',
    purpose='Shows the billing lag to scale: prices start January 1st, 2027, invoices go out by January 15th, 2028.',
    what_the_viewer_sees='A year line drawn to scale across the frame: JANUARY 1ST, 2027, PRICES START at the left, FEBRUARY 15TH, 2028, FEES DUE at the far right. Below, the buyer sits on a crate. On "waits" he checks the time and a gold band starts filling 2027 LANDINGS; on "invoices" a small bill leaves the start; on "January" it reaches a gold tick, INVOICES SENT BY JANUARY 15TH, 2028, and the buyer looks up.',
    what_it_adds_beyond_the_words='The lag as real distance (379 of 410 days), the start and due dates, and that the bill covers the prior year of landings.',
    action={'who': 'gold landings band', 'verb': 'starts filling the 2027 year', 'peak_s': m(3, 'waits'), 'peak_word': 'waits'},
    characters=[ch('buyers', 'waits', 'checks the time on the crate', m(3, 'waits'), B_OBJ, B_OBS)],
    props_and_labels=[lab('findbar', 'But the bill waits', 'FEE NOTICE "AI" 1 MATCH'),
                      lab('t0', 'But the bill waits', 'JANUARY 1ST, 2027 PRICES START'),
                      lab('band', 'the bill waits', '2027 LANDINGS'),
                      lab('t1', 'invoices going out by January fifteenth, twenty twenty eight', 'INVOICES SENT BY JANUARY 15TH, 2028', m(3, 'January')),
                      lab('t2', 'twenty twenty eight', 'FEBRUARY 15TH, 2028 FEES DUE')],
    camera={'angle': 'wide', 'move': 'creep', 'motivated_by': 'The whole year has to stay in frame, so the camera only creeps toward the buyer.', 'easing': 'standard'},
    hold='The year line holds from "waits" to the invoice tick so the distance is felt.',
    carry_into_next_cut='The bill on the line becomes the envelope that drops into the buyer\'s hand.',
    transition='cut',
    sound=[],
    caption_chunk='But the bill waits')
S['s3-b'] = shot('s3-b', framing='close', scene='plate',
    purpose='Lands the bill on the buyer, with its due date, a year after the prices start.',
    what_the_viewer_sees='Close and low on the buyer\'s shoulder and raised hand. An envelope, INVOICE, 2027 FEE, with a red box DUE BY FEBRUARY 15TH, 2028, drops from above and is caught on "eight".',
    what_it_adds_beyond_the_words='The due date, February 15th, 2028, a month after the invoices.',
    action={'who': 'invoice envelope', 'verb': 'drops into the hand', 'peak_s': m(3, 'eight'), 'peak_word': 'eight'},
    characters=[ch('buyers', 'eight', 'catches the invoice', m(3, 'eight'), B_OBJ, B_OBS, ent='E1')],
    props_and_labels=[lab('envelope', 'twenty twenty eight', 'INVOICE, 2027 FEE'),
                      lab('due', 'twenty twenty eight', 'DUE BY FEBRUARY 15TH, 2028')],
    camera={'angle': 'close', 'move': 'hold', 'motivated_by': 'The catch is small and fast, so the close frame holds still for it.', 'easing': 'standard'},
    carry_into_next_cut='From the bill in hand back to the notice the search ran on.',
    transition='cut on action',
    sound=[sfx('paper drop as the invoice lands in the hand', m(3, 'eight'), 'The bill arrives, in 2028.', 'drop')],
    caption_chunk='twenty twenty eight')
S['s4-a'] = shot('s4-a', framing='insert', scene='plate',
    purpose='Runs the search from frame 0: the only AI in the fee notice is a footnote in its price tables.',
    what_the_viewer_sees='The search bar from frame 0, big, over a page of the fee notice: FEE NOTICE, TABLE 1, rows of a price table, and a footnote line under it, 3 AI = and a blank. On "AI" the bar turns gold, the result reads 1 MATCH, FOOTNOTE, and the letters AI in the footnote light gold. From "stands" the camera creeps toward the blank.',
    what_it_adds_beyond_the_words='Where the letters sit, a footnote in the price tables, and that it is the search result from frame 0.',
    action={'who': 'search bar', 'verb': 'jumps to the footnote match', 'peak_s': m(4, 'AI'), 'peak_word': 'AI'},
    props_and_labels=[lab('findbar', 'the only AI in the fee notice', '1 MATCH, FOOTNOTE'),
                      lab('footnote', 'AI', 'AI ='),
                      lab('table', 'fee notice', 'FEE NOTICE, TABLE 1')],
    camera={'angle': 'insert', 'move': 'creep', 'motivated_by': 'The answer is in the blank, so the camera creeps toward it on "stands".', 'easing': 'standard', 'peak_s': m(4, 'for')},
    carry_into_next_cut='The blank fills on the cut and the footnote rides up into the next frame.',
    transition='cut on action',
    caption_chunk='the only AI in the fee notice')
S['s4-b'] = shot('s4-b', framing='wide', scene='plate',
    purpose='Fills the blank once, on "Aleutian", and puts the name on the chain that sat unlabelled under frame 0.',
    what_the_viewer_sees='On the cut the footnote types out in full at the top, AI = ALEUTIAN ISLANDS SUBAREA, under FEE NOTICE, TABLE 1 FOOTNOTE, and the camera pulls back over the same engraved chain as frame 0. On "Islands" a gold leader runs down to the gazetteer point and the label ALEUTIAN ISLANDS lands there. Nothing is ringed or shaded.',
    what_it_adds_beyond_the_words='The source line of the footnote, and that the map under the opening number was the answer all along: the islands far west.',
    action={'who': 'footnote', 'verb': 'types out its blank in full', 'peak_s': round(CUT['s4-b'] + 0.05, 3), 'peak_word': 'Aleutian'},
    props_and_labels=[lab('footnote', 'stands for the Aleutian Islands subarea', 'AI = ALEUTIAN ISLANDS SUBAREA'),
                      lab('source', 'Aleutian Islands subarea', 'FEE NOTICE, TABLE 1 FOOTNOTE'),
                      lab('placeA', 'Aleutian Islands', 'ALEUTIAN ISLANDS', m(4, 'Islands'))],
    camera={'angle': 'wide', 'move': 'pull back', 'motivated_by': 'The letters are a place, so the camera pulls back to find it.', 'easing': 'decel', 'peak_s': m(4, 'subarea')},
    carry_into_next_cut='The fee notice, now decoded, carries into the desk where it is stamped.',
    transition='cut',
    sound=[sfx('soft hit as the blank fills', round(CUT['s4-b'] + 0.05, 3), 'The one reveal, on its word.', 'hit')],
    caption_chunk='the Aleutian Islands subarea')
S['s5-a'] = shot('s5-a', framing='medium', scene='plate',
    purpose='Closes the notice on AI and brings in the other document, carried by the agency that wrote it.',
    what_the_viewer_sees='The fee notice on a dark desk. On "artificial" a gold stamp hits it: ARTIFICIAL INTELLIGENCE: NOT IN THE NOTICE. The NMFS official walks in from the right with a page and on "project" sets it down beside the notice: NMFS, FINAL 2027 ANNUAL DEPLOYMENT PLAN.',
    what_it_adds_beyond_the_words='That the notice never names artificial intelligence, and the second document by its title.',
    action={'who': 'NMFS official', 'verb': 'sets the plan down beside the notice', 'peak_s': m(5, 'project'), 'peak_word': 'project'},
    characters=[ch('nmfs', 'project', 'carries the plan in and sets it down', m(5, 'project'), N_OBJ, N_OBS, ent='E2',
                   why='The official walks in from the right because the plan is a different document arriving from a different office.')],
    props_and_labels=[lab('stamp', 'artificial kind', 'ARTIFICIAL INTELLIGENCE: NOT IN THE NOTICE', m(5, 'artificial')),
                      lab('notice', 'artificial kind', 'FEE NOTICE'),
                      lab('plan', 'a project', 'FINAL 2027 ANNUAL DEPLOYMENT PLAN')],
    camera={'angle': 'medium', 'move': 'hold', 'motivated_by': 'Both documents and the official must share one frame, so it holds.', 'easing': 'standard'},
    carry_into_next_cut='The plan page carries into its own close-up.',
    transition='cut on action',
    sound=[sfx('stamp as artificial intelligence is ruled out of the notice', m(5, 'artificial'), 'The notice is closed on AI.', 'stamp')],
    caption_chunk='the artificial kind is a project')
S['s5-b'] = shot('s5-b', framing='close', scene='plate',
    purpose="Shows the AI project's real title in the plan and the plan's own meaning of EM.",
    what_the_viewer_sees='Close on the plan page: NMFS, FINAL 2027 ANNUAL DEPLOYMENT PLAN, EM PROJECTS NMFS INTENDS TO SUPPORT IN 2027, then PROJECT: Scaling AI tools to Modernize Data Collections and Analytical Practices of Electronic Monitoring Videos. On "AI" a gold highlight runs over "AI tools"; on "monitoring" a bracket marks Electronic Monitoring = EM; on "video" a dark tag lands under the title: EM IN THE PLAN: USUALLY VIDEO.',
    what_it_adds_beyond_the_words='The full project title, what EM stands for, and that the plan says EM usually means video.',
    action={'who': 'gold highlight', 'verb': 'runs over AI tools in the title', 'peak_s': m(5, 'AI'), 'peak_word': 'AI'},
    props_and_labels=[lab('row', 'AI tools for monitoring video', 'SCALING AI TOOLS TO MODERNIZE DATA COLLECTIONS AND ANALYTICAL PRACTICES OF ELECTRONIC MONITORING VIDEOS'),
                      lab('embr', 'monitoring', '= EM', m(5, 'monitoring')),
                      lab('em', 'monitoring video', 'EM IN THE PLAN: USUALLY VIDEO', m(5, 'video'))],
    camera={'angle': 'close', 'move': 'tilt down slow', 'motivated_by': 'The eye reads from the plan title down to the project row.', 'easing': 'standard', 'peak_s': m(5, 'tools')},
    hold='The page holds from "AI" to the cut so the whole title can be read.',
    carry_into_next_cut='The lit project becomes one of five rings.',
    transition='cut',
    caption_chunk='AI tools for monitoring video')
S['s6-a'] = shot('s6-a', framing='overhead', scene='plate',
    purpose='Shows the AI project as one of the five EM projects NMFS intends to support.',
    what_the_viewer_sees='From above, a board headed EM PROJECTS NMFS INTENDS TO SUPPORT IN 2027. Five hollow rings land left to right, the fifth on "five"; the middle one is gold, AI. On "projects" it is named, AI TOOLS FOR EM VIDEO. The official at the right presents the row on "NOAA".',
    what_it_adds_beyond_the_words='The count drawn as five equal rings, with the AI one no bigger than the rest.',
    action={'who': 'five rings', 'verb': 'land one by one, the fifth on five', 'peak_s': m(6, 'five'), 'peak_word': 'five'},
    characters=[ch('nmfs', 'NOAA intends', 'presents the five projects', m(6, 'NOAA'), N_OBJ, N_OBS, ent='E1')],
    props_and_labels=[lab('board', 'one of five projects', 'EM PROJECTS NMFS INTENDS TO SUPPORT IN 2027'),
                      lab('rings', 'one of five projects', 'AI'),
                      lab('ainame', 'projects', 'AI TOOLS FOR EM VIDEO', m(6, 'projects'))],
    camera={'angle': 'overhead', 'move': 'arc slow', 'motivated_by': 'Seen from above the five read as one list, and the slow turn keeps it alive.', 'easing': 'standard'},
    carry_into_next_cut='The five rings carry into the payoff frame.',
    transition='cut',
    caption_chunk='one of five projects')
S['s6-b'] = shot('s6-b', framing='medium', scene='plate',
    purpose='Pays off: the plan puts all five, the AI one included, under the clause pending availability of staff resources.',
    what_the_viewer_sees='The five rings, the gold AI one in the middle, under 2027 EM PROJECTS, NMFS PLAN. On "pending" the plan\'s clause lands under them in quotes, "PENDING AVAILABILITY OF STAFF RESOURCES", and every ring turns dashed; on "resources" a gold rule underlines it. The frame holds the whole clause past its last word, then settles back into frame 0: the search bar, 1.65 PERCENT and the chain.',
    what_it_adds_beyond_the_words='That the condition covers all five equally, and the loop back to the fee that is already set.',
    action={'who': 'quoted clause', 'verb': 'lands under the five rings', 'peak_s': m(6, 'pending'), 'peak_word': 'pending'},
    props_and_labels=[lab('rings', 'one of five projects', 'AI'),
                      lab('clause', 'pending availability of staff resources', '"PENDING AVAILABILITY OF STAFF RESOURCES"'),
                      lab('underline', 'resources', None, m(6, 'resources')),
                      lab('findbar', 'pending availability of staff resources', 'FEE NOTICE "AI" 1 MATCH'),
                      lab('numeral', 'pending availability of staff resources', '1.65 PERCENT')],
    camera={'angle': 'medium', 'move': 'hold', 'motivated_by': 'The answer has to be read whole, so the camera holds on the payoff.', 'easing': 'standard'},
    hold='payoff hold on the five dashed rings and the quoted clause from "pending" through "resources" and on past it, no camera move; only the last 0.6 s settles into frame 0.',
    carry_into_next_cut='The last frame is frame 0: the search bar, the 1.65 PERCENT numeral, the empty value bar and the unlabelled chain.',
    transition='cut',
    sound=[sfx('low chime as the clause lands', m(6, 'pending'), 'The payoff, the condition on all five.', 'chime')],
    caption_chunk='pending staff resources')

LINE_SHOTS = {1: ['s1-a', 's1-b'], 2: ['s2-a', 's2-b'], 3: ['s3-a', 's3-b'], 4: ['s4-a', 's4-b'], 5: ['s5-a', 's5-b'], 6: ['s6-a', 's6-b']}
ACCENT = {1: 'percent', 2: 'five', 3: 'waits', 4: 'AI', 5: 'AI', 6: 'pending'}
narr = json.load(open('/home/user/alaskaaicarousels/out/2026-12-29/narration.json'))
CLAIMS = [list(c) for c in narr['claims_by_line']]
CLAIMS[2] = CLAIMS[2] + ['C05', 'C07']          # fact-checker f3: the start and due dates on screen in l3
CLAIMS[3] = CLAIMS[3] + ['C01']                  # FEE NOTICE, TABLE 1 is the C01 notice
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
        'accent_word': ACCENT[i], 'accent_word_s': vt(i, ACCENT[i]), 'claim_ids': CLAIMS[i - 1],
        'shots': [S[s] for s in LINE_SHOTS[i]]}]})

plan = {
    'film_id': 'deck-reel-148-one-match', 'edition': '2026-12-29', 'fps': 30,
    'planned_utc': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    'proposition': "NMFS has set the 2027 standard prices behind Alaska's 1.65 percent observer fee and its billing dates, while the AI project in its 2027 plan, an EM video project, waits pending availability of staff resources.",
    'payoff_frame': 'The five hollow project rings of the 2027 deployment plan, the AI one gold, sit dashed under the plan\'s own quoted clause, "Pending availability of staff resources", held past the last word, then the frame settles into frame 0: the search bar, 1.65 PERCENT and the unlabelled chain.',
    'hook_question': 'What is the one "AI" the search finds in the fee notice?',
    'hook_answered_at_s': round(CUT['s4-b'] + 0.05, 3),
    'voice': {'sha256': vt_['voice_sha256'], 'timing': 'room/voice_timing.json', 'lead_s': vt_['lead_s'], 'gap_s': vt_['gap_s']},
    'stake': {'words': 'billed', 'on_screen_s': m(1, 'billed'), 'shot_id': 's1-b'},
    'protagonist': {'cast_id': 'buyers', 'named_in_line': 'l1', 'objective': B_OBJ,
                    'obstacle': 'The bill for 2027 arrives in 2028, and the one AI in the notice is not the AI they hear promised.'},
    'cast': [{'cast_id': 'buyers', 'role': 'processors and registered buyers the fee is invoiced to', 'named_in_line': 'l1', 'named_words': 'Alaska buyers'},
             {'cast_id': 'nmfs', 'role': 'the NMFS official, the agency that writes the deployment plan (no real likeness)', 'named_in_line': 'l5', 'named_words': 'NMFS'}],
    'key_idea_metaphors': {'candidates': ['a search bar that finds one "AI" in the fee notice, opened on frame 0 and run on "AI"',
                                          'the billing lag as a bill crossing a year line drawn to scale, caught by the buyer',
                                          'the five EM projects as five equal hollow rings that turn dashed under one quoted clause'],
                           'chosen': 'the search bar opens and closes the film; the dashed rings are the payoff'},
    'notes': ('Weighed three pictures for the key idea (see key_idea_metaphors). Replan after panel 1. Peaks, label times and sfx sit on '
              'MEASURED word onsets (video_kit prep alignment of the real takes, checked against the audio pauses), not on the '
              'syllable estimate; where the two differ by more than 0.3 s (l1 "percent" and "billed", l6 "pending") the measured time rules the '
              'picture and the line is noted. The only map is the chain plate computed from the npacific DEM; its one label, ALEUTIAN '
              'ISLANDS, is the gazetteer point through akProject (film/map_chain.json), owned by C72, with no ring, fill or outline. The 1.65 '
              'percent is drawn to scale as a gold sliver of a value bar; nothing says one in a hundred. No per pound, no cameras, nothing '
              'reviewing anything, no plan date, no budget, the fee never tied to AI. Figures are engraved silhouettes, no real likeness. A hanging work light sways over the dock, scale, year line, search page and ring board, so the holds keep live motion without a camera drift. The loop dims the payoff out, then fades frame 0 in, so no text is double exposed.'),
    'beats': beats,
    'music': {'track_id': 'tbd', 'in_at_frame': 0, 'ending': "The track's real ending lands on the last frame.", 'edits_on_downbeats': True},
    'ending': {'last_line_id': f'l{L}', 'loops_to_frame_0': 'The payoff settles into frame 0: the search bar FEE NOTICE "AI" 1 MATCH, the 1.65 PERCENT numeral, the empty value bar and the unlabelled chain, the exact framing and state of frame 0, so the replay starts on the same frame.'},
    'length_s': END,
}
if len(sys.argv) > 2:
    plan['music'] = json.load(open(sys.argv[2]))['music']
json.dump(plan, open(f'{FILM}/scene_plan.json', 'w'), indent=1, ensure_ascii=False)

# kit.json: one scene, invisible chips that carry each shot's event (the custom components draw everything).
EV = {'s1-a': (1, 'percent'), 's1-b': (1, 'prices'), 's2-a': (2, 'five'), 's2-b': (2, 'three'), 's3-a': (3, 'January'),
      's3-b': (3, 'eight'), 's4-a': (4, 'AI'), 's4-b': (4, 'Islands'), 's5-a': (5, 'project'), 's5-b': (5, 'AI'),
      's6-a': (6, 'five'), 's6-b': (6, 'pending')}
COMP = {'s1-a': 'V148Cover', 's1-b': 'V148Dock', 's2-a': 'V148Scale', 's2-b': 'V148Tote', 's3-a': 'V148Lag',
        's3-b': 'V148Invoice', 's4-a': 'V148Find', 's4-b': 'V148Chain', 's5-a': 'V148Plan', 's5-b': 'V148Plan',
        's6-a': 'V148Rings', 's6-b': 'V148Rings'}
props, events, shots = [], [], {}
for sid, (li, word) in EV.items():
    pid = 'e' + sid.replace('-', '')
    props.append({'id': pid, 'type': 'chip', 'x': 540, 'y': 3000, 'args': {'text': '', 'fill': '#07101A'}})
    events.append({'prop': pid, 'act': 'show', 'at': {'line': f'l{li}', 'word': word}})
    shots[sid] = {'scene': 'plate', 'component': COMP[sid]}
kit = {'scenes': {'plate': {'set': 'office', 'set_args': {}, 'actors': [], 'props': props, 'events': events}},
       'shots': shots, 'captions': True, 'tag': '',
       'grade': {'warmth': 0.0, 'vignette': 0.3, 'grain': 0.03, 'bloom': 0.15}}
json.dump(kit, open(f'{FILM}/kit.json', 'w'), indent=1)
print('ok', END)
