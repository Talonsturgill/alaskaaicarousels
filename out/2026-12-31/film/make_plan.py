"""Builds scene_plan.json and kit.json for the 2026-12-31 deck Reel from the locked voice timing."""
import json
from pathlib import Path
ROOT = Path('/home/user/alaskaaicarousels')
ED = '2026-12-31'
E = ROOT / 'out' / ED
B = E / 'film'
vt = json.load(open(E / 'room/voice_timing.json'))
LENGTH = 36.3  # the last take (30.65 + 4.33) plus the voice tool's 0.30 + 1.0 s tail, rounded up to a frame
COMP = 'V149Block'


def wt(li, word, occ=1):
    n = 0
    for w in vt['words']:
        if w['line'] == li and w['norm'] == word.lower():
            n += 1
            if n == occ:
                return w['start_s']
    raise SystemExit(f'no word {word} in line {li}')


L = vt['lines']
META = [
    dict(accent='twenty-four', claims=['C48']),
    dict(accent='introduced', claims=['C35']),
    dict(accent='five', claims=['C50']),
    dict(accent='thirtieth', claims=['C41', 'C44']),
    dict(accent='sitka', claims=['C23', 'C27']),
    dict(accent='fourteenth', claims=['C37']),
]
S = []


def shot(sid, li, start, pw, who, verb, purpose, sees, adds, angle, move, motiv, labels=(), sound=(), caption='',
         chars=(), occ=1, framing=None, hold=None, carry='', transition='cut'):
    S.append(dict(sid=sid, li=li, start=start, pw=pw, occ=occ, who=who, verb=verb, purpose=purpose, sees=sees, adds=adds,
                  angle=angle, move=move, motiv=motiv, labels=list(labels), sound=list(sound), caption=caption,
                  chars=list(chars), framing=framing, hold=hold, carry=carry, transition=transition))


def ch(cid, li, word, verb, obj, obs, occ=1, entrance='E3', why='Already at work in the frame when the cut lands.'):
    return dict(cast_id=cid, acts_on_words=word, verb=verb, peak_s=wt(li, word, occ), objective=obj, obstacle=obs,
                entrance=entrance, entrance_why=why)


FB_OBJ = 'Set rules for large data centers before any permit is granted'
FB_OBS = 'Its 2005 plan never foresaw AI demand'
CM_OBJ = 'Put their view on the written record before the hearing'
CM_OBS = 'Only a written comment counts until the public hearing'
SK_OBJ = 'Hold off new data centers for a year'


def lab(i, words, text, li=None, word=None, occ=1, at=None):
    d = dict(id=i, carries_words=words, text_on_screen=text)
    if at is not None:
        d['at_s'] = at
    elif word is not None:
        d['at_s'] = wt(li, word, occ)
    return d


def sfx(what, kind, at, why, gain=-26):
    return dict(type='sfx', what=what, kind=kind, at_s=round(at, 3), why=why, gain_db=gain)


shot('s1', 0, 0.0, 'twenty-four', 'the birch comment cube', 'lifts out of the block of 24',
     'Opens on the written record itself as a solid the viewer can count.',
     'A model block of 24 small cubes on a graphite bench in parallel projection, 23 ice blue and one birch, the birch cube lifting clear of the block, under 23 OF 24 at headline size from frame 0.',
     'Each cube is one written comment, and the one birch cube is the single comment that did not back it; the header says the rule is only proposed.',
     'close', 'slow push in', 'The push closes on the block as the count is spoken.',
     labels=[lab('lbl-head', 'Fairbanks data center', 'PROPOSED FAIRBANKS DATA CENTER MORATORIUM'),
             lab('lbl-count', 'twenty-four written', '23 OF 24 WRITTEN COMMENTS')],
     sound=[sfx('cube lift pop', 'pop', wt(0, 'twenty-four'), 'The odd cube lifts out on the word twenty-four.')],
     caption='23 of 24 written',
     chars=[ch('commenters', 0, 'twenty-four', 'set the odd cube apart', CM_OBJ, 'One of the 24 did not agree, and the block shows it', why='The record is on the bench from frame 0, so the film opens mid action.')],
     carry='The ice blue of the cubes carries into the pin over Fairbanks.')
shot('s2', 0, 1.51, 'fairbanks', 'the Fairbanks pin', 'falls half a second and lands on the Interior of the Alaska map',
     'Puts the record in one place, the borough that wrote the moratorium.',
     'A graphite map of Alaska from the gazetteer; one ice blue pin falls from above the frame and lands on Fairbanks on its word, a ring spreads over the Interior, and 23 OF 24 stays at headline size above it.',
     'The pin sits in the Interior, far from the coast cities, while the count holds on screen past three seconds.',
     'wide', 'slow push in', 'The push follows the ring out from the pin toward Fairbanks.',
     labels=[lab('lbl-fbk', 'Fairbanks', 'FAIRBANKS', 0, 'fairbanks', at=round(wt(0, 'fairbanks') + 0.2, 3))],
     sound=[sfx('pin drop', 'drop', wt(0, 'fairbanks'), 'The pin lands on the word Fairbanks.')],
     caption='Fairbanks data center comments',
     chars=[ch('fairbanks', 0, 'fairbanks', 'land its pin on the Interior', 'Show the viewer where the rule would apply', 'Fairbanks is one borough on a very large map', entrance='E1', why='The borough is named here for the first time, so it enters with its pin.')],
     carry='The pin ring becomes the overhead grid of cubes.')
shot('s3', 0, 3.60, 'opposed', 'the 23 ice comment tiles', 'close ranks into one block and leave the birch tile outside',
     'Shows the 23 as one group and the one comment outside it, from straight above.',
     'Straight down on the bench: the block unpacks, its top layer lifting off and landing beside the bottom one as 24 tiles, then on opposed the 23 ice tiles slide together into one block and the birch tile sits alone outside it.',
     'From above the count becomes a shape: one solid group of 23 and one tile apart, with 23 OF 24 WRITTEN COMMENTS kept whole above it.',
     'overhead', 'truck right', 'The truck drifts with the top layer as it lands beside the bottom one.', framing='overhead',
     labels=[lab('lbl-count2', 'twenty-four written', '23 OF 24 WRITTEN COMMENTS')],
     caption='backed the pause or opposed data centers',
     chars=[ch('commenters', 0, 'opposed', 'close their 23 tiles into one block', CM_OBJ, 'Their 23 comments do not all say the same thing, so the wording stays whole')],
     hold='Moving hold on the closed block of 23 and the lone birch tile while the wording is spoken, the truck still moving.',
     carry='The closed block of tiles squares up into the edge of the ordinance page.')
shot('s4', 1, 7.27, 'introduced', 'the borough stamp', 'strikes INTRODUCED onto the ordinance page',
     'Shows where the ordinance really is: introduced, a step before any vote.',
     'Close on a paper ordinance page titled DATA CENTER MORATORIUM; an ink stamp strikes INTRODUCED at an angle, then a blue tab printed REVISED folds out of the margin.',
     'The revised tab shows this is a second version of the page, still a proposal.',
     'insert', 'push in', 'The push lands with the stamp.', framing='insert',
     labels=[lab('lbl-rev', 'revised form', 'REVISED', 1, 'revised')],
     sound=[sfx('ink stamp', 'stamp', wt(1, 'introduced'), 'The stamp strikes on the word introduced.')],
     caption='only introduced it, in revised form',
     chars=[ch('fairbanks', 1, 'introduced', 'stamp its ordinance introduced', 'Put the rule formally in front of its Assembly', 'Introduction is not a vote, so nothing is in force yet', why='The borough acts only through its stamp on its own page.')],
     hold='Moving hold on the stamped page while the REVISED tab unfolds and the date is spoken, the push still moving.',
     carry='The page lays down flat as the start of the calendar strip.', transition='J cut')
shot('s5', 1, 11.11, 'seventeenth', 'the December 17th day tile', 'rises and lights at the head of a 29 day strip',
     'Dates the introduction and shows the road of days it started.',
     'Straight down on a strip of 29 day tiles in rows of seven; the first tile, 17, rises and lights; the tiles up to today are solid and the rest of the road is drawn in dashed outline.',
     'One tile per day: the solid run is the two weeks already gone, the dashed run the days still ahead.',
     'overhead', 'track left', 'The track runs along the strip from the first tile.', framing='wide',
     labels=[lab('lbl-dec17', 'December seventeenth', 'DEC 17TH', at=11.85)],
     caption='on December 17th',
     chars=[ch('fairbanks', 1, 'seventeenth', 'raise the first day tile', 'Start the clock on its revised ordinance', 'Every step after introduction takes its own date')],
     carry='The lit tile turns into the spine of the plan binder.', transition='cut on action')
shot('s6', 2, 12.55, 'updated', 'the comprehensive plan binder', 'lifts off the shelf, sheds its dust and unfolds its LAST UPDATED tab',
     'Gives the borough\'s own reason a body: an old plan on a shelf.',
     'A binder marked COMPREHENSIVE PLAN lifting off a graphite shelf, dust falling from its top edge, a white tab printed LAST UPDATED unfolding from its edge as it rises.',
     'The plan is the borough\'s land use rulebook, and the dust says how long it has sat.',
     'medium', 'tilt up', 'The tilt follows the binder up off the shelf.',
     labels=[lab('lbl-plan', 'plan', 'COMPREHENSIVE PLAN', 2, 'plan'),
             dict(id='lbl-tab', carries_words='last updated', text_on_screen='LAST UPDATED')],
     caption='the borough says its plan was last updated',
     chars=[ch('fairbanks', 2, 'updated', 'pull its old plan off the shelf', 'Show why new rules are needed now', 'The plan it would lean on predates the demand it must answer')],
     carry='The binder tab becomes the 2005 tick on the year ruler.', transition='J cut')
shot('s7', 2, 15.91, 'five', 'the 2005 marker', 'stamps onto the left end of the year ruler',
     'Pins the plan to its year on a ruler that runs on to today.',
     'Close on the left end of a year ruler; a snow white 2005 marker stamps down and the first years after it light up as the camera trucks right along the ruler.',
     'The ruler starts at the plan\'s year, so everything to its right is time the plan never covered.',
     'close', 'track right', 'The track runs from the 2005 marker along the ruler.', framing='close',
     labels=[lab('lbl-2005', 'two thousand five', '2005')],
     caption='in 2005',
     carry='The same ruler pulls back to its full length.', transition='cut on action')
shot('s7b', 2, 17.10, 'grew', 'the AI demand curve', 'climbs off the ruler after 2005',
     'Shows the thing the plan never saw coming, growing after it.',
     'The same ruler pulled back to its whole length, 2005 at the left and NOW at the right; an ice blue curve labelled AI DEMAND climbs steeply off its last years.',
     'The curve starts well after the 2005 end of the ruler and is drawn for scale only, which its label says.',
     'wide', 'pull back', 'The pull back reveals the whole ruler before the curve climbs.', framing='wide',
     labels=[lab('lbl-ai', 'AI demand', 'AI DEMAND, ILLUSTRATIVE, NOT DATA', 2, 'demand'),
             dict(id='lbl-now', carries_words='two thousand five', text_on_screen='NOW')],
     caption='before AI demand grew',
     carry='The ruler turns on end into the permit counter.', transition='cut on action')
shot('s8', 3, 18.79, 'permits', 'the moratorium bar', 'swings down across the permit slot',
     'Shows what the pause does in practice: no new permit goes through for a big one.',
     'Front on, permit cards ride a belt toward a slot in a counter; a permit red bar swings down across the slot mouth, the large white cards queue against it and the small grey cards pass under it.',
     'The bar is set at a height, so only the large cards stop: the rule has a size line.',
     'medium', 'push in', 'The push follows the queued card to the bar.',
     labels=[dict(id='lbl-permits', carries_words='permits', text_on_screen='PERMITS'),
             lab('lbl-large', 'large data centers', 'LARGE DATA CENTERS', 3, 'large')],
     sound=[sfx('bar drop hit', 'hit', wt(3, 'permits'), 'The bar hits the counter on the word permits.')],
     caption='pause on permits for large data centers',
     chars=[ch('fairbanks', 3, 'permits', 'drop its bar across the permit slot', 'Stop large data center permits while it writes rules', 'The bar has to let every smaller permit through')],
     carry='The red bar tips over into the length of the time volume.', transition='J cut')
shot('s9', 3, 21.19, 'thirtieth', 'the moratorium volume', 'extrudes from the hearing to its end date',
     'Makes the length of the pause a solid the viewer can measure.',
     'Seen high and wide on a month floor: an ice blue volume extrudes from a post marked IF ADOPTED at the January 14th hearing and stops at a white end post, JUNE 30TH, 2028.',
     'One floor tick a month: the pause would start only if adopted and run about eighteen months from there.',
     'wide', 'track right', 'The track runs with the leading face of the volume.', framing='wide',
     labels=[dict(id='lbl-would', carries_words='would run through', text_on_screen='WOULD RUN THROUGH'),
             dict(id='lbl-adopt', carries_words='would', text_on_screen='IF ADOPTED'),
             lab('lbl-end', 'June thirtieth twenty twenty-eight', 'JUNE 30TH, 2028', 3, 'twenty-eight')],
     caption='would run through June 30th, 2028',
     carry='The volume shrinks to a pin as the map comes back.', transition='cut on action')
shot('s10', 4, 24.55, 'sitka', 'the Sitka pin', 'drops onto the Southeast coast',
     'Widens the story to a second town moving on the same question.',
     'A close, low framing on the Southeast coast, not the whole state: the camera tilts down the coastline and a birch pin drops onto Sitka under the credit RAVEN RADIO (KCAW).',
     'Sitka sits on the outer coast far from the Interior, and its news is credited to the station that reported it.',
     'close', 'tilt down', 'The tilt follows the coast down to Sitka.', framing='medium close',
     labels=[lab('lbl-kcaw', 'Raven Radio', 'RAVEN RADIO (KCAW)', 4, 'radio')],
     caption='Raven Radio says Sitka',
     chars=[ch('sitka', 4, 'sitka', 'mark its place on the coast', SK_OBJ, 'Its assembly still needs more than one reading', entrance='E1', why='Sitka is named here for the first time, so it enters with its pin.')],
     carry='The Sitka pin becomes the start of its own dashed ruler.', transition='J cut')
shot('s11', 4, 25.99, 'ban', 'the Sitka one year bar', 'extends twelve dashed months along its ruler',
     'Shows the length of Sitka\'s step and that it is not final.',
     'A birch bar drawn entirely in dashed outline extends along a ruler of twelve equal month ticks under ONE YEAR BAN.',
     'Every month of the bar is dashed in one style, because a first reading is not final approval.',
     'close', 'push in', 'The push settles on the dashed bar as it reaches a year.', framing='close',
     labels=[lab('lbl-year', 'one year ban', 'ONE YEAR BAN', 4, 'one')],
     caption='approved a one year ban',
     chars=[ch('sitka', 4, 'ban', 'extend its dashed one year bar', SK_OBJ, 'A first reading approval can still change before it is final')],
     carry='The dashed bar folds down into the Sitka page on the bench.', transition='J cut')
shot('s11b', 4, 27.43, 'reading', 'the Sitka stamp', 'strikes FIRST READING DEC 29TH beside the Fairbanks page',
     'Stages the contrast: Sitka has taken a first vote, Fairbanks has only introduced its rule.',
     'Straight down on two pages on the bench: the Fairbanks page already carries its red INTRODUCED stamp, and a dashed birch stamp, FIRST READING DEC 29TH, strikes the Sitka page on the word reading.',
     'Side by side the two stamps show how far each town has gone: Sitka one vote along and not final, Fairbanks not yet voting.',
     'overhead', 'slow truck', 'The slow truck keeps both pages in frame as the stamp lands.', framing='overhead',
     labels=[dict(id='lbl-first', carries_words='first reading', text_on_screen='FIRST READING DEC 29TH'),
             dict(id='lbl-towns', carries_words='Sitka', text_on_screen='FAIRBANKS SITKA')],
     sound=[sfx('ink stamp', 'stamp', wt(4, 'reading'), 'The Sitka stamp strikes on the word reading.')],
     caption='on first reading, December 29th',
     chars=[ch('sitka', 4, 'reading', 'stamp its page first reading', 'Get its ban through the first of its votes', 'The date it stamps is a first reading, not final adoption')],
     carry='The Fairbanks page lifts off the bench onto the calendar strip.', transition='cut on action')
shot('s12', 5, 30.79, 'set', 'the Fairbanks ordinance page', 'rides the January strip until the hearing tile rises',
     'Shows the ordinance moving on toward the day the public is heard.',
     'The January calendar strip in a low front view: the small white ordinance page with its red band hops along the day tiles and, on set, the last tile rises tall and white.',
     'The page is the same ordinance stamped in December, now carried toward its hearing day.',
     'medium', 'track right', 'The track follows the page along the tiles.',
     labels=[lab('lbl-fb2', 'Fairbanks', 'FAIRBANKS', 5, 'fairbanks')],
     caption='Then the Fairbanks pause is set',
     chars=[ch('fairbanks', 5, 'set', 'carry its ordinance to the hearing tile', 'Bring the revised ordinance to a public hearing', 'The public has had only written comments so far')],
     carry='The page reaches the foot of the tall hearing tile.', transition='cut on action')
shot('s13', 5, 32.90, 'fourteenth', 'the ordinance page', 'lands on the January 14th tile beside the block of 24',
     'Answers the hook: the ordinance goes to a public hearing on January 14th.',
     'The block of 24 cubes on the bench, the January strip running off to the lower left; the white ordinance page, a flat slab no cube resembles, drops and lands on the tall hearing tile under PUBLIC HEARING JAN 14TH, and holds.',
     'The landed page is the ordinance, not a 25th comment; the date says when the public speaks in person.',
     'wide', 'push in, then hold', 'The push arrives at the opening framing on fourteenth and holds the answer still to the last frame.',
     labels=[lab('lbl-hearing', 'public hearing', 'PUBLIC HEARING', 5, 'hearing'),
             lab('lbl-jan14', 'January fourteenth', 'JAN 14TH', 5, 'january')],
     sound=[sfx('hearing chime', 'chime', wt(5, 'fourteenth'), 'The chime marks the payoff landing.', gain=-24)],
     caption='for a public hearing on January 14th',
     chars=[ch('fairbanks', 5, 'fourteenth', 'land its ordinance on the hearing day', 'Open its ordinance to the public in person', 'The hearing comes before any vote to adopt')],
     hold='Payoff hold of 1.8 s from the word fourteenth to the last frame: the ordinance page landed on JAN 14TH beside the block of 24, no camera move.',
     carry='The held frame is the opening framing of the block of 24, so the loop returns to frame 0.', transition='match cut on the block')

ST = json.load(open(B / 'starts.json')) if (B / 'starts.json').exists() else {}
for s_ in S:
    if s_['sid'] in ST:
        s_['start'] = ST[s_['sid']]
SUMS = [
    'Twenty-three of twenty-four written comments supported the Fairbanks moratorium or opposed data centers, a lopsided record.',
    'BUT the ordinance is only introduced, in revised form on December 17th, so no vote has happened despite that record.',
    'BUT the borough still has its reason to press on: its comprehensive plan was last updated in 2005, before AI demand grew.',
    'THEREFORE the proposed pause on permits for large data centers would run through June 30th, 2028, if adopted.',
    'BUT by contrast Sitka has already voted: KCAW reports a one year ban approved on first reading December 29th, while Fairbanks has only introduced its rule.',
    'THEREFORE, as the next step the locked voice names with Then (a step in sequence, not caused by Sitka), the Fairbanks pause goes to a public hearing on January 14th.',
]
beats = []
links = ['BUT', 'BUT', 'THEREFORE', 'BUT', 'THEREFORE', 'END']
bsum = json.load(open(E / 'room/beats.json'))
for i, l in enumerate(L):
    shots = [s for s in S if s['li'] == i]
    lo = []
    for s in shots:
        idx = S.index(s)
        end = S[idx + 1]['start'] if idx + 1 < len(S) else LENGTH
        pk = wt(i, s['pw'], s['occ'])
        fs, fe = round(s['start'] * 30), round(end * 30)
        sh = {
            'shot_id': s['sid'], 'start_s': round(fs / 30, 4), 'duration_s': round((fe - fs) / 30, 4),
            'purpose': s['purpose'], 'what_the_viewer_sees': s['sees'], 'what_it_adds_beyond_the_words': s['adds'],
            'action': {'who': s['who'], 'verb': s['verb'], 'peak_s': pk, 'peak_word': s['pw']},
            'characters': s['chars'], 'props_and_labels': s['labels'],
            'camera': {'angle': s['angle'], 'move': s['move'], 'motivated_by': s['motiv'], 'easing': 'standard'},
            'carry_into_next_cut': s['carry'], 'transition': s['transition'], 'sound': s['sound'],
            'caption_chunk': s['caption'], 'scene': 'bench',
        }
        if s['framing']:
            sh['framing'] = s['framing']
        if s['hold']:
            sh['hold'] = s['hold']
        lo.append(sh)
    m = META[i]
    line = {'line_id': f'l{i+1}', 'text': l['text'], 'start_s': l['start_s'], 'end_s': l['end_s'],
            'accent_word': m['accent'], 'accent_word_s': wt(i, m['accent']), 'claim_ids': m['claims'], 'shots': lo}
    beats.append({'beat_id': f'b{i+1}', 'summary': SUMS[i], 'link_to_next': links[i], 'lines': [line]})

old = {}
pp = B / 'scene_plan.json'
if pp.exists():
    old = json.load(open(pp)).get('music', {})
plan = {
    'film_id': f'{ED}-deck-reel', 'edition': ED, 'fps': 30, 'kit': str(B / 'kit.json'),
    'proposition': json.load(open(E / 'room/brief.json'))['proposition'],
    'payoff_frame': 'The white ordinance page lands on the tall JANUARY 14TH tile beside the block of 24 under PUBLIC HEARING JAN 14TH, and holds to the last frame in the opening framing.',
    'hook_question': '23 of 24 written comments backed it or opposed data centers, so what happens next to the Fairbanks pause?',
    'hook_answered_at_s': wt(5, 'fourteenth'),
    'voice': {'sha256': vt['voice_sha256'], 'timing': str(E / 'room/voice_timing.json'), 'lead_s': 0.15, 'gap_s': 0.3},
    'stake': {'words': 'Fairbanks data', 'on_screen_s': 0.0, 'shot_id': 's1'},
    'protagonist': {'cast_id': 'fairbanks', 'named_in_line': 'l1', 'objective': FB_OBJ, 'obstacle': FB_OBS},
    'cast': [{'cast_id': 'fairbanks', 'role': 'the Fairbanks North Star Borough, which wrote the moratorium', 'named_in_line': 'l1', 'named_words': 'Fairbanks'},
             {'cast_id': 'commenters', 'role': 'the 24 people who sent written comments', 'named_in_line': 'l1', 'named_words': 'comments'},
             {'cast_id': 'sitka', 'role': 'the Sitka Assembly, moving on its own ban', 'named_in_line': 'l5', 'named_words': 'Sitka'}],
    'beats': beats,
    'music': old or {'track_id': 'tbd', 'in_at_frame': 0, 'ending': "The track's real ending lands on the last frame.", 'edits_on_downbeats': False},
    'ending': {'last_line_id': 'l6', 'loops_to_frame_0': 'The last shot ends held in the same framing as frame 0 on the block of 24 cubes with the birch cube, so the loop cuts back to the block.'},
    'length_s': LENGTH,
    'key_idea_metaphors': ['a block of 24 cubes for the written record', 'a calendar strip of day tiles for the road to the hearing',
                           'a red bar across a permit slot for the pause', 'a dusty binder for the 2005 plan',
                           'an ordinance page carried from its stamp to its hearing day'],
    'notes': 'Round 2 answers the room first look (room/notes_in/merged.md, debate.json). Length 36.3 s: the last take needs 0.30 s plus 1.0 s of tail in the voice tool, so length_l3 stays lost by 1.3 s without a new voice.',
}
json.dump(plan, open(pp, 'w'), indent=1)

props, events = [], []
for s in S:
    props.append({'id': 'e' + s['sid'], 'type': 'chip', 'x': -400, 'y': -400, 'args': {'text': ' '}})
    at = {'line': f"l{s['li']+1}", 'word': s['pw']}
    if s['occ'] > 1:
        at['occurrence'] = s['occ']
    events.append({'prop': 'e' + s['sid'], 'act': 'show', 'at': at})
kit = {'scenes': {'bench': {'set': 'office', 'set_args': {}, 'actors': [], 'props': props, 'events': events}},
       'shots': {s['sid']: {'scene': 'bench', 'component': COMP} for s in S},
       'captions': True, 'tag': 'ILLUSTRATION', 'grade': {'warmth': 0.0, 'vignette': 0.4, 'grain': 0.04, 'bloom': 0.3}}
json.dump(kit, open(B / 'kit.json', 'w'), indent=1)
print('ok', len(S), 'shots')
