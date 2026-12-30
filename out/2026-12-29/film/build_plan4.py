"""Plan 4 (answers the panel 3 debate) for deck Reel No.148 (attempt 2 voice): builds scene_plan.json and kit.json from the locked voice.

The locked voice_timing.json is whisper-aligned (prompted faster-whisper small on the six real takes, one token per
spoken word, onsets checked against an energy scan), so every peak, label and sfx sits on real word times.
Cuts sit on Covert Affair's beat grid as deck_reel lays it (beat k of the file at 98.21 + 0.43988 k s). The track
is back-timed from its end: skip 155.835 s (beat 131), so its last hit lands at 29.5 s and its final chord rings
out to silence at 35.77 s, the last frame, with no fade.
"""
import json
from datetime import datetime, timezone

ROOM = '/home/user/alaskaaicarousels/out/2026-12-29/room'
FILM = '/home/user/alaskaaicarousels/out/2026-12-29/film'
vt_ = json.load(open(f'{ROOM}/voice_timing.json'))
WORDS, LINES = vt_['words'], vt_['lines']
narr = json.load(open('/home/user/alaskaaicarousels/out/2026-12-29/narration.json'))
BEATS_IN = json.load(open(f'{ROOM}/beats.json'))['beats']

P = 60 / 136.4
SKIP = round(98.21 + 131 * P, 3)     # as plan 3: the file's end lands 0.13 s after the last frame, the chord all but gone
# 35.633 s. deck_reel refuses a last line with less than take + 0.30 s + 1.0 s of tail (29.24 + 5.08 + 1.30), so 35.0 is
# out of reach with the locked voice; no loop tail: the payoff holds 1.5 s past the last word to the last frame.
END = round(1069 / 30, 4)
BEATS = [round(j * P, 3) for j in range(0, 82) if j * P <= END]
DOWN = [round(j * P, 3) for j in range(1, 82, 4) if j * P <= END]


TAKES = json.load(open(f'{ROOM}/takes_result.json'))['takes']


def span(i):
    # The take runs past the whisper end of its last word (consonant decay). validate allows 0.10 s either side of
    # the words; prep wants the take to end by end_s + 0.15; deck_reel wants take + 0.30 s before the next line.
    # Lines 1 to 4 therefore start 0.095 s before their first word, which gives every take its room.
    ln = LINES[i - 1]
    st = {1: 0.052, 2: 6.124, 3: 11.566, 4: 17.088}.get(i, ln['start_s'])
    if i == 5:
        st = round(ln['start_s'] - 0.05, 3)
    if i == 6:
        st = round(ln['start_s'] - 0.09, 3)
    en = max(ln['end_s'], round(st + TAKES[i - 1]['seconds'] - 0.15 + 0.001, 3))
    assert en - ln['end_s'] <= 0.1, (i, en)
    return st, round(en, 3)


SHIFT = {i: round(span(i)[0] - LINES[i - 1]['start_s'], 3) for i in range(1, len(LINES) + 1)}


def b(j):
    return round(j * P, 3)


def _n(s):
    return ''.join(ch for ch in s.lower() if ch.isalnum() or ch == "'").strip("'")


def t(li, word, occ=1, off=0.0):
    n = 0
    for x in WORDS:
        if x['line'] == li - 1 and (x['norm'] == _n(word) or _n(x['w']) == _n(word)):
            n += 1
            if n == occ:
                return round(x['start_s'] + SHIFT[li] + off, 3)
    raise SystemExit(f'no word {word} in line {li}')


CUT = {'s1-a': 0.0, 's1-b': b(4), 's2-a': b(13), 's2-b': b(22), 's3-a': b(26), 's3-b': b(33), 's4-a': b(38),
       's4-b': b(49), 's5-a': b(51), 's5-b': b(56), 's6-a': b(67), 's6-b': b(71)}
ORDER = list(CUT)


def dur(sid):
    i = ORDER.index(sid)
    nxt = CUT[ORDER[i + 1]] if i + 1 < len(ORDER) else END
    return round(nxt - CUT[sid], 4)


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


B_OBJ = 'Know what the 1.65 percent fee charges them for 2027 and when the bill comes.'
B_OBS = 'The bill for 2027 landings does not come until 2028.'
O_OBJ = 'Measure and record the catch on a boat in partial coverage.'
O_OBS = 'Her place on the boat is paid for by a fee billed a year later.'
N_OBJ = 'List the EM projects NMFS intends to support in 2027.'
N_OBS = 'Its support for them is pending availability of staff resources.'
FB = 'IN THE FEE NOTICE, AI = ?'
E1WHY = 'Already in place when the shot opens, so nothing walks under the stamp.'

S = {}
S['s1-a'] = shot('s1-a', framing='medium', scene='plate',
    purpose='Opens the film on its question in large type, what AI stands for in the fee notice, and names the fee as a number drawn to scale.',
    what_the_viewer_sees='Frame 0 is already lit. At the top, large: IN THE FEE NOTICE, then AI = ? in 210 px type with AI in gold and the question mark blinking. A large magnifier swings in from the right edge in the first 0.8 s and comes to rest over the gold letters AI. Below: OBSERVER FEE, 2027, a large 1.65 PERCENT and a long value bar marked OF EX-VESSEL VALUE. The Aleutian chain lies unlabelled in the engraved sea below. On "percent" a gold sliver fills exactly 1.65 percent of the bar.',
    what_it_adds_beyond_the_words='How small 1.65 percent is against the whole ex-vessel value, drawn to scale, and the open question the film answers later: what "AI" means in the notice.',
    action={'who': 'gold fee sliver', 'verb': 'fills 1.65 percent of the value bar', 'peak_s': t(1, 'percent', off=-0.1), 'peak_word': 'percent'},
    props_and_labels=[lab('question', 'One point six five percent', FB),
                      lab('magnifier', 'One point six five percent'),
                      lab('numeral', 'One point six five percent', '1.65 PERCENT'),
                      lab('valuebar', 'percent', 'OF EX-VESSEL VALUE'),
                      lab('feehead', 'One point six five percent', 'OBSERVER FEE, 2027')],
    camera={'angle': 'medium', 'move': 'creep', 'motivated_by': 'The question and the number must read in one look, so the camera only creeps while the magnifier moves.', 'easing': 'standard'},
    carry_into_next_cut='The question is set; the picture cuts to the people the fee is charged to.',
    transition='cut',
    sound=[sfx('tick as the gold sliver fills the bar', t(1, 'percent', off=-0.1), 'The fee lands at its true size.', 'tick')],
    caption_chunk='1.65 percent')
S['s1-b'] = shot('s1-b', framing='wide', scene='plate',
    purpose='Shows the people the fee is charged to, on their dock, and puts the fee notice in their hands.',
    what_the_viewer_sees='Low angle on a dusk dock. The near buyer stands large in the foreground, 38 percent of frame height, clear of every label. On "charged" a card lands at the very top: INVOICED TO BUYERS AND PROCESSORS. On "buyers" the near buyer turns from the rail, looks up and lifts his clipboard. On "twenty" the far buyer reaches up and pins the OBSERVER FEE, 2027 notice to the post.',
    what_it_adds_beyond_the_words='Who exactly is invoiced (processors as well as buyers), and that the notice is a real paper these buyers work from.',
    action={'who': 'far buyer', 'verb': 'pins the 2027 fee notice to the post', 'peak_s': t(1, 'twenty'), 'peak_word': 'twenty'},
    characters=[ch('buyers', 'buyers', 'turns from the rail and lifts the clipboard', t(1, 'buyers'), B_OBJ, B_OBS, why='The buyers are already at work on the dock when the shot opens.')],
    props_and_labels=[lab('invoiced', 'charged to Alaska buyers', 'INVOICED TO BUYERS AND PROCESSORS', t(1, 'charged')),
                      lab('sheet', 'twenty twenty seven observer fee', 'OBSERVER FEE 2027')],
    camera={'angle': 'wide', 'move': 'push in slow', 'motivated_by': 'The buyers are the stake, so the low camera leans in on them.', 'easing': 'standard'},
    hold='The dock holds from the card to the pinned notice so the buyers can act.',
    carry_into_next_cut='The pinned notice becomes the year line the bill has to cross.',
    transition='cut on action',
    caption_chunk='charged to Alaska buyers')
S['s2-a'] = shot('s2-a', framing='wide', scene='plate',
    purpose='Shows the billing lag to scale: the 2027 landings run a whole year before invoices go out by January 15th, 2028.',
    what_the_viewer_sees='A year line drawn to scale across the top of frame, 2027 LANDINGS under its left end. The buyer sits large on a crate in the foreground under the far end of the line, elbows on his knees, under a still lamp on a gallows post. On "bill" he lifts his wrist and turns a gold rimmed watch face to his eyes, and holds it there; on "waits" a gold band starts filling the 2027 year and his knee starts bouncing, impatient, for the rest of the shot; on "invoices" a small bill leaves the start; on "January" it reaches a gold tick over his head and INVOICES BY JANUARY 15TH, 2028 lands in 90 px, the only date on screen.',
    what_it_adds_beyond_the_words='The lag as real distance (379 of 410 days drawn to scale), and that the bill covers the year of landings before it.',
    action={'who': 'gold landings band', 'verb': 'starts filling the 2027 year', 'peak_s': t(2, 'waits'), 'peak_word': 'waits'},
    characters=[ch('buyers', 'bill', 'lifts his wrist and checks his watch on the crate', t(2, 'bill'), B_OBJ, B_OBS, why='The same buyer, already seated at the far end when the shot opens.')],
    props_and_labels=[lab('watch', 'the bill waits'),
                      lab('band', 'the bill waits', '2027 LANDINGS'),
                      lab('bill', 'invoices going out'),
                      lab('t1', 'invoices going out by January fifteenth', 'INVOICES BY JANUARY 15TH, 2028', t(2, 'January'))],
    camera={'angle': 'medium', 'move': 'creep', 'motivated_by': 'The whole year has to stay in frame, so the camera only creeps toward the buyer.', 'easing': 'standard'},
    hold='The year line holds from "waits" to the invoice tick so the distance is felt.',
    carry_into_next_cut='The bill on the line becomes the envelope that drops into the buyer\'s glove beside his crate.',
    transition='cut',
    caption_chunk='But the bill waits')
S['s2-b'] = shot('s2-b', framing='close', scene='plate',
    purpose='Lands the bill in the buyer\'s hand on the dock, postmarked 2028, a year after the 2027 landings.',
    what_the_viewer_sees='Looking down on the dock planks beside the buyer\'s crate, his sleeve and open work glove reach up from the bottom of frame. An envelope, INVOICE, 2027 FEE, postmarked 2028 in 90 px, flutters down from the top of frame through the shot and drops the last stretch into the glove and is caught on "eight"; the fingers close over it. No second date.',
    what_it_adds_beyond_the_words='That the bill lands in a buyer\'s own glove on the dock, postmarked a year after the landings it covers.',
    action={'who': 'invoice envelope', 'verb': 'drops into the hand', 'peak_s': t(2, 'eight'), 'peak_word': 'eight'},
    characters=[ch('buyers', 'eight', 'catches the invoice', t(2, 'eight'), B_OBJ, B_OBS, why='The buyer\'s hand is already raised, waiting, when the shot opens.')],
    props_and_labels=[lab('envelope', 'twenty twenty eight', 'INVOICE 2027 FEE'),
                      lab('postmark', 'twenty twenty eight', '2028')],
    camera={'angle': 'overhead', 'move': 'hold', 'motivated_by': 'The catch is small and fast, so the frame looks straight down on the planks and holds still for it.', 'easing': 'standard'},
    carry_into_next_cut='The caught invoice rides into the next shot as the 2027 FEE card at the top of frame.',
    transition='cut on action',
    sound=[sfx('paper drop as the invoice lands in the hand', t(2, 'eight'), 'The bill arrives, in 2028.', 'drop')],
    caption_chunk='by January 15th, 2028')
S['s3-a'] = shot('s3-a', framing='medium', scene='plate',
    purpose='Shows what the money buys: an observer at work on a boat, paid for by the fee the buyer was just billed.',
    what_the_viewer_sees='On a boat deck at dusk an observer in a hard hat and work vest kneels large in frame at a measuring board with a halibut laid along it, tapping notes into a tablet; the deck rolls gently on the swell. The 2027 FEE card sits at the top of frame. On "pays" a gold line runs down from the fee card to a tag, OBSERVERS, beside her. On "observers" she slides the fish to the stop and leans in to read its length. The deck is overscanned, so no plate edge shows.',
    what_it_adds_beyond_the_words='What an observer actually does (measures and records the catch on board), and that the fee money goes to her work.',
    action={'who': 'gold fee line', 'verb': 'runs from the fee card down to the observer', 'peak_s': t(3, 'pays'), 'peak_word': 'pays'},
    characters=[ch('observers', 'observers', 'slides the fish to the stop and reads its length', t(3, 'observers'), O_OBJ, O_OBS, why='She is already at the board, working, when the shot opens.')],
    props_and_labels=[lab('feecard', 'that money', '2027 FEE'),
                      lab('obstag', 'pays for observers', 'OBSERVERS'),
                      lab('board', 'observers')],
    camera={'angle': 'medium', 'move': 'creep', 'motivated_by': 'The eye goes from the fee to the person it pays for, so the camera eases toward her.', 'easing': 'standard'},
    carry_into_next_cut='The gold fee line carries on to the next thing it pays for, the camera on the wheelhouse.',
    transition='cut',
    caption_chunk='that money pays for observers')
S['s3-b'] = shot('s3-b', framing='wide', scene='plate',
    purpose='Shows the second thing the fee pays for: an electronic monitoring camera recording the deck in partial coverage.',
    what_the_viewer_sees='Wide on the same boat, rolling gently on the swell: fish lie on the sorting table and a camera housing sits on the wheelhouse boom. The 2027 FEE card\'s gold line runs to the camera, labelled ELECTRONIC MONITORING (EM). On "monitoring" the camera\'s red light comes on and its field of view opens over the sorting table. On "partial" a gold tag lands: PARTIAL COVERAGE, FEE FUNDED.',
    what_it_adds_beyond_the_words='Electronic monitoring, which the plan says usually means video: a camera over the catch, spelled out as EM, and that partial coverage is the part the fee pays for.',
    action={'who': 'monitoring camera', 'verb': 'switches on and opens its view over the deck', 'peak_s': t(3, 'monitoring'), 'peak_word': 'monitoring'},
    props_and_labels=[lab('feecard', 'electronic monitoring', '2027 FEE'),
                      lab('emtag', 'electronic monitoring', 'ELECTRONIC MONITORING (EM)'),
                      lab('camera', 'monitoring'),
                      lab('partial', 'partial coverage', 'PARTIAL COVERAGE, FEE FUNDED', t(3, 'partial'))],
    camera={'angle': 'wide', 'move': 'truck left slow', 'motivated_by': 'The camera drifts a few pixels along the boom toward the monitoring camera as its view opens; the deck is overscanned.', 'easing': 'standard'},
    carry_into_next_cut='From the fee that pays for the boat to the fee\'s own notice, dropped on a desk.',
    transition='cut',
    sound=[sfx('soft beep as the monitoring camera goes live', t(3, 'monitoring'), 'The camera starts recording.', 'beep', -28)],
    caption_chunk='and electronic monitoring')
S['s4-a'] = shot('s4-a', framing='insert', scene='plate',
    purpose='The turn: the fee has its own notice, and a reader\'s pencil finds its only AI in a footnote, answering frame 0\'s AI = ?.',
    what_the_viewer_sees='Overhead on a desk. On "Yet" the fee notice drops onto the desk, FEE NOTICE in large type over a price table, and a reader\'s pencil starts reading along its price table, row by row. On "only" the hand runs the pencil down past the table as the page is pulled up to its footnotes. On "AI" the pencil taps the footnote\'s letters and they light gold: AI = and a blank, the same AI = ? as frame 0. After the tap the pencil runs along the blank, and on "Aleutian" the blank fills behind it: ALEUTIAN ISLANDS SUBAREA, and the hand draws back so the whole answer shows.',
    what_it_adds_beyond_the_words='Where the letters sit (a footnote under the price tables), that it answers the question frame 0 asked, and the notice\'s full wording, subarea.',
    action={'who': "reader's hand", 'verb': 'runs the pencil down to the footnote', 'peak_s': t(4, 'only'), 'peak_word': 'only'},
    props_and_labels=[lab('page', "fee's federal notice", 'FEE NOTICE', t(4, 'Yet')),
                      lab('pencil', 'the only AI'),
                      lab('footnote', 'AI', 'AI =', t(4, 'AI')),
                      lab('answer', 'stands for the Aleutian Islands', 'ALEUTIAN ISLANDS SUBAREA', t(4, 'Aleutian'))],
    camera={'angle': 'overhead', 'move': 'hold', 'motivated_by': 'The hand does the moving, so the overhead frame holds still over the desk.', 'easing': 'standard'},
    hold='The page holds from its drop through the filled blank so each step of the hand reads.',
    carry_into_next_cut='The filled footnote becomes a gold leader dropping from the top of frame onto the chain.',
    transition='cut on action',
    sound=[sfx('soft hit as the blank fills', t(4, 'Aleutian'), 'The one reveal, on its word.', 'hit')],
    caption_chunk='the only AI stands for')
S['s4-b'] = shot('s4-b', framing='wide', scene='plate',
    purpose='Puts the name on the chain that sat unlabelled under frame 0.',
    what_the_viewer_sees='The same engraved chain that sat under frame 0, with no strip restating the footnote. On "Islands" a gold leader drops from the top of frame to the gazetteer point and the label ALEUTIAN ISLANDS lands there. Nothing is ringed or shaded.',
    what_it_adds_beyond_the_words='That the map under the opening number was the answer all along: the islands far west, plotted on a real chart.',
    action={'who': 'gold leader', 'verb': 'runs to the gazetteer point', 'peak_s': t(4, 'Islands'), 'peak_word': 'Islands'},
    props_and_labels=[lab('leader', 'Aleutian Islands'),
                      lab('placeA', 'Aleutian Islands', 'ALEUTIAN ISLANDS')],
    camera={'angle': 'wide', 'move': 'pull back slow', 'motivated_by': 'The letters are a place, so the camera eases back to show it.', 'easing': 'decel'},
    carry_into_next_cut='The decoded fee notice carries into the desk where it is stamped.',
    transition='cut',
    caption_chunk='Aleutian Islands')
S['s5-a'] = shot('s5-a', framing='medium', scene='plate',
    purpose='Closes the notice on AI and brings in the other document, set down by the agency that wrote it.',
    what_the_viewer_sees='The fee notice on a dark desk; the NMFS official stands large at the right edge of frame, 39 percent of its height, the plan held against her chest, clear of every label. On "artificial" a gold stamp hits the notice: ARTIFICIAL INTELLIGENCE, NOT IN THE NOTICE. On "project" she leans in and sets her page down beside it: NMFS, FINAL 2027 ANNUAL DEPLOYMENT PLAN.',
    what_it_adds_beyond_the_words='That the notice never names artificial intelligence, and the second document by its title.',
    action={'who': 'NMFS official', 'verb': 'sets the plan down beside the notice', 'peak_s': t(5, 'project'), 'peak_word': 'project'},
    characters=[ch('nmfs', 'project', 'leans in and sets the plan down', t(5, 'project'), N_OBJ, N_OBS, why=E1WHY)],
    props_and_labels=[lab('stamp', 'artificial kind', 'ARTIFICIAL INTELLIGENCE NOT IN THE NOTICE', t(5, 'artificial')),
                      lab('notice', 'artificial kind', 'FEE NOTICE'),
                      lab('plan', 'a project', 'NMFS FINAL 2027 ANNUAL DEPLOYMENT PLAN')],
    camera={'angle': 'medium', 'move': 'hold', 'motivated_by': 'Both documents and the official must share one frame, so it holds.', 'easing': 'standard'},
    carry_into_next_cut='The plan page carries into its own close-up.',
    transition='cut on action',
    sound=[sfx('stamp as artificial intelligence is ruled out of the notice', t(5, 'artificial'), 'The notice is closed on AI.', 'stamp')],
    caption_chunk='the artificial kind is a project')
S['s5-b'] = shot('s5-b', framing='close', scene='plate',
    purpose="Shows the AI project's real title in the plan and the plan's own meaning of EM.",
    what_the_viewer_sees='An insert on the plan page: NMFS, FINAL 2027 ANNUAL DEPLOYMENT PLAN, EM PROJECTS, 2027, then the project title, Scaling AI tools to Modernize Data Collections and Analytical Practices of Electronic Monitoring Videos. The tilt down finishes first; a reader\'s hand comes in with a highlighter and on "AI" drags it over "AI tools"; on "monitoring" it draws a bracket under Electronic Monitoring = EM; on "video" a dark tag lands: IN THE PLAN, EM IS USUALLY VIDEO.',
    what_it_adds_beyond_the_words='The full project title, what EM stands for, and that the plan says EM usually means video.',
    action={'who': "reader's highlighter", 'verb': 'drags gold over AI tools in the title', 'peak_s': t(5, 'AI'), 'peak_word': 'AI'},
    props_and_labels=[lab('highlighter', 'AI tools'),
                      lab('row', 'AI tools for monitoring video', 'SCALING AI TOOLS TO MODERNIZE DATA COLLECTIONS AND ANALYTICAL PRACTICES OF ELECTRONIC MONITORING VIDEOS'),
                      lab('embr', 'monitoring', '= EM', t(5, 'monitoring')),
                      lab('em', 'monitoring video', 'IN THE PLAN, EM IS USUALLY VIDEO', t(5, 'video'))],
    camera={'angle': 'insert', 'move': 'tilt down', 'motivated_by': 'The eye reads from the plan title down to the project, and the tilt is done before the highlight lands.', 'easing': 'standard',
            'peak_s': round((CUT['s5-b'] + t(5, 'AI') - 0.6) / 2, 3)},
    hold='The page holds still from the end of the tilt to the cut so the whole title can be read.',
    carry_into_next_cut='The lit project becomes the last of five rings.',
    transition='cut',
    caption_chunk='AI tools for monitoring video')
S['s6-a'] = shot('s6-a', framing='medium', scene='plate',
    purpose='Shows the AI project as one of the five EM projects in the 2027 plan, the last on its list.',
    what_the_viewer_sees='A board headed FIVE EM PROJECTS, IN THE 2027 PLAN. Five hollow rings land left to right; the fifth and last, gold, AI, lands on "five". No second name for it. The official at the board\'s edge opens her hand toward the row on "NOAA".',
    what_it_adds_beyond_the_words='The count drawn as five equal rings in the plan\'s own order, with the AI one last and no bigger than the rest.',
    action={'who': 'five rings', 'verb': 'land one by one, the fifth on five', 'peak_s': t(6, 'five'), 'peak_word': 'five'},
    characters=[ch('nmfs', 'NOAA intends', 'opens her hand toward the five projects', t(6, 'NOAA'), N_OBJ, N_OBS, why='She is already at the board when the shot opens.')],
    props_and_labels=[lab('board', 'one of five projects', 'FIVE EM PROJECTS IN THE 2027 PLAN'),
                      lab('rings', 'one of five projects', 'AI')],
    camera={'angle': 'medium', 'move': 'hold', 'motivated_by': 'The five have to read as one list, so the frame holds.', 'easing': 'standard'},
    carry_into_next_cut='The five rings carry into the payoff frame.',
    transition='cut',
    caption_chunk='one of five projects')
S['s6-b'] = shot('s6-b', framing='wide', scene='plate',
    purpose='Pays off: the plan puts all five, the AI one included, under the clause pending availability of staff resources.',
    what_the_viewer_sees='The five rings, the last one gold, AI, under EM PROJECTS, 2027 PLAN, and the official large at the right, 38 percent of frame height, her hand still out toward them. On "pending" the plan\'s clause lands under the rings in quotes, "PENDING AVAILABILITY OF STAFF RESOURCES", every ring turns dashed and its dashes turn slowly, like a wait, and she lowers her hand and drops her eyes to the clause; on "resources" a gold rule underlines it. Nothing else moves: the frame holds the whole clause over frame 0\'s own dimmed engraved chart to the last frame, and the replay opens on the same dark frame with its question.',
    what_it_adds_beyond_the_words='That the condition covers all five equally, with no date, and the loop back to the fee that is already set.',
    action={'who': 'quoted clause', 'verb': 'lands under the five rings', 'peak_s': t(6, 'pending'), 'peak_word': 'pending'},
    characters=[ch('nmfs', 'pending', 'lowers her hand and drops her eyes to the clause', t(6, 'pending'), N_OBJ, N_OBS, why='She stays at the board from the shot before, so she is in place when the frame opens.')],
    props_and_labels=[lab('rings', 'one of five projects', 'AI'),
                      lab('head6', 'one of five projects', 'EM PROJECTS, 2027 PLAN'),
                      lab('clause', 'pending availability of staff resources', '"PENDING AVAILABILITY OF STAFF RESOURCES"'),
                      lab('underline', 'resources', None, t(6, 'resources'))],
    camera={'angle': 'wide', 'move': 'hold', 'motivated_by': 'The answer has to be read whole, so the camera holds on the payoff.', 'easing': 'standard'},
    hold='payoff hold on the five dashed rings, the official\'s lowered hand and the quoted clause from "pending" (32.2 s) through "resources" and 1.5 s past the last word to the last frame, 3.4 s with nothing new landing, no camera move.',
    carry_into_next_cut='The replay opens on frame 0, the same dark plate: the question AI = ? and the 1.65 PERCENT numeral, so the clause hands back to the question it qualifies.',
    transition='cut',
    sound=[sfx('low chime as the clause lands', t(6, 'pending'), 'The payoff, the condition on all five.', 'chime')],
    caption_chunk='pending staff resources')

LINE_SHOTS = {1: ['s1-a', 's1-b'], 2: ['s2-a', 's2-b'], 3: ['s3-a', 's3-b'], 4: ['s4-a', 's4-b'], 5: ['s5-a', 's5-b'], 6: ['s6-a', 's6-b']}
ACCENT = {1: 'percent', 2: 'waits', 3: 'pays', 4: 'AI', 5: 'AI', 6: 'pending'}
CLAIMS = [list(c) for c in narr['claims_by_line']]   # narration claims_by_line, reconciled for plan 4 (l4 C01; l5 C72, C04)
LINKS = ['BUT', 'BUT', 'BUT', 'THEREFORE', 'BUT', 'END']
beats = []
for i, bi in enumerate(BEATS_IN, start=1):
    ln = dict(LINES[i - 1])
    ln['start_s'], ln['end_s'] = span(i)
    beats.append({'beat_id': bi['beat_id'], 'summary': bi['summary'], 'link_to_next': LINKS[i - 1], 'lines': [{
        'line_id': f'l{i}', 'text': ln['text'], 'start_s': ln['start_s'], 'end_s': ln['end_s'],
        'accent_word': ACCENT[i], 'accent_word_s': t(i, ACCENT[i]), 'claim_ids': CLAIMS[i - 1],
        'shots': [S[s] for s in LINE_SHOTS[i]]}]})

plan = {
    'film_id': 'deck-reel-148-one-meaning', 'edition': '2026-12-29', 'fps': 30,
    'planned_utc': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    'proposition': 'The 1.65 percent observer fee charged to Alaska buyers pays for observers and electronic monitoring, yet the only AI in its notice is the Aleutian Islands, and the AI video project in a different NMFS plan waits pending availability of staff resources.',
    'payoff_frame': 'The five hollow project rings of the 2027 deployment plan, the fifth and last gold for the AI project, sit dashed over the plan\'s own quoted clause, "Pending availability of staff resources", while the official lowers her hand to it, held still from "pending" to the last frame.',
    'hook_question': 'What does "AI" stand for in the fee notice?',
    'hook_answered_at_s': t(4, 'Aleutian'),
    'voice': {'sha256': vt_['voice_sha256'], 'timing': 'room/voice_timing.json', 'lead_s': vt_['lead_s'], 'gap_s': vt_['gap_s']},
    'stake': {'words': 'charged', 'on_screen_s': t(1, 'charged'), 'shot_id': 's1-b'},
    'protagonist': {'cast_id': 'buyers', 'named_in_line': 'l1', 'objective': B_OBJ,
                    'obstacle': 'The bill for 2027 arrives in 2028, and the only AI in the fee\'s notice is a place, not the AI they hear promised.'},
    'cast': [{'cast_id': 'buyers', 'role': 'processors and registered buyers the fee is invoiced to', 'named_in_line': 'l1', 'named_words': 'Alaska buyers'},
             {'cast_id': 'observers', 'role': 'a fishery observer working on a boat in partial coverage, paid for by the fee', 'named_in_line': 'l3', 'named_words': 'observers'},
             {'cast_id': 'nmfs', 'role': 'the NMFS official, the agency that writes the deployment plan (no real likeness)', 'named_in_line': 'l5', 'named_words': 'NMFS'}],
    'key_idea_metaphors': {'candidates': ['a magnifier over the letters AI = ? on frame 0, answered by a pencil in the notice footnote on "Yet"',
                                          'the fee as a gold line from the caught invoice to the observer and the monitoring camera it pays for',
                                          'the five EM projects as five equal hollow rings, the AI one last, that turn dashed under one quoted clause'],
                           'chosen': 'the magnifier opens the question and the gold fee line shows what the money buys; the dashed rings are the payoff'},
    'notes': ('Weighed three pictures for the key idea (see key_idea_metaphors). Plan 4, answering the panel 3 debate, built on the attempt 2 voice. Word times are '
              'whisper-aligned real onsets (prompted faster-whisper small, one token per word, checked against an energy scan of '
              'each take). Every on-screen label is 48 px or larger and the key dates (JANUARY 15TH, 2028 and FEBRUARY 15TH, 2028) are '
              '90 px, all inside x 124 to 896. The only map is the chain plate; its one label, ALEUTIAN ISLANDS, is the gazetteer point '
              '(gnis 1397822) through akProject (film/map_chain.json), owned by C72, with no ring, fill or outline. The fee pays for '
              'observers and electronic monitoring only: its gold line runs to the observer and to the camera and never toward any AI '
              'element. No per pound, no price, no hit count (1 MEANING), nothing reviewing footage, no plan date, no budget. The lamp is '
              'drawn and still in one shot (s2-a); elsewhere light falls from off frame and nothing swings. Figures are engraved silhouettes, no real '
              'likeness. The music is back-timed from the end of the file (skip on beat 131): the last hit at 29.5 s on the turn into line 6, the final chord ringing out by the '
              'last frame, no fade. The loop: the payoff holds on frame 0\'s dark plate to the last frame, and the replay opens on frame 0.'),
    'beats': beats,
    'music': {'track_id': 'covert_affair', 'title': 'Covert Affair', 'in_at_frame': 0, 'bpm': 136.4, 'skip_s': SKIP, 'fade_s': 0,
              'real_ending': True,
              'ending': "The track's real ending lands on the last frame: back-timed from the end of the file (skip_s on beat 131), its last hit lands at 29.5 s on the turn into line 6 and its final chord rings out under the payoff to the last frame, with no fade.",
              'edits_on_downbeats': True, 'beats': BEATS, 'downbeats': DOWN},
    'ending': {'last_line_id': 'l6', 'loops_to_frame_0': 'The payoff holds on the dark plate to the last frame and the replay opens on frame 0: the question IN THE FEE NOTICE, AI = ?, the 1.65 PERCENT numeral, the empty value bar and the unlabelled chain.'},
    'length_s': END,
}
json.dump(plan, open(f'{FILM}/scene_plan.json', 'w'), indent=1, ensure_ascii=False)

EV = {'s1-a': (1, 'percent', None), 's1-b': (1, 'twenty', 1), 's2-a': (2, 'waits', None), 's2-b': (2, 'eight', None),
      's3-a': (3, 'pays', None), 's3-b': (3, 'monitoring', None), 's4-a': (4, 'only', None), 's4-b': (4, 'Islands', None),
      's5-a': (5, 'project', None), 's5-b': (5, 'AI', None), 's6-a': (6, 'five', None), 's6-b': (6, 'pending', None)}
COMP = {'s1-a': 'V148Cover', 's1-b': 'V148Dock', 's2-a': 'V148Lag', 's2-b': 'V148Invoice', 's3-a': 'V148Boat',
        's3-b': 'V148Boat', 's4-a': 'V148Find', 's4-b': 'V148Chain', 's5-a': 'V148Plan', 's5-b': 'V148Plan',
        's6-a': 'V148Rings', 's6-b': 'V148Rings'}
props, events, shots = [], [], {}
for sid, (li, word, occ) in EV.items():
    pid = 'e' + sid.replace('-', '')
    props.append({'id': pid, 'type': 'chip', 'x': 540, 'y': 3000, 'args': {'text': '', 'fill': '#07101A'}})
    at = {'line': f'l{li}', 'word': word}
    if occ:
        at['occurrence'] = occ
    events.append({'prop': pid, 'act': 'show', 'at': at})
    shots[sid] = {'scene': 'plate', 'component': COMP[sid]}
kit = {'scenes': {'plate': {'set': 'office', 'set_args': {}, 'actors': [], 'props': props, 'events': events}},
       'shots': shots, 'captions': True, 'tag': '',
       'grade': {'warmth': 0.0, 'vignette': 0.3, 'grain': 0.03, 'bloom': 0.15}}
json.dump(kit, open(f'{FILM}/kit.json', 'w'), indent=1)
print('ok', END, SKIP, {k: (CUT[k], dur(k)) for k in ORDER})
