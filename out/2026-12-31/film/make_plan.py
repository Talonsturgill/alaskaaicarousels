"""Builds scene_plan.json and kit.json for the 2026-12-31 deck Reel from the locked voice timing."""
import json
from pathlib import Path
ROOT = Path('/home/user/alaskaaicarousels')
ED = '2026-12-31'
E = ROOT / 'out' / ED
B = E / 'film'
vt = json.load(open(E / 'room/voice_timing.json'))
LENGTH = 36.4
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
SK_OBJ = 'Hold off large data centers for a year'
SK_OBS = 'A first reading is not final approval'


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
     'A model block of 24 small cubes on a graphite bench in parallel projection, 23 ice blue and one birch, the birch cube lifting clear of the block.',
     'Each cube is one written comment, and the one birch cube is the single comment that did not back it.',
     'close', 'slow push in', 'The push closes on the block as the count is spoken.',
     labels=[lab('lbl-head', 'data center', 'FAIRBANKS DATA CENTER MORATORIUM'),
             lab('lbl-count', 'written', '23 OF 24 WRITTEN COMMENTS', 0, 'written')],
     sound=[sfx('cube lift pop', 'pop', wt(0, 'twenty-four'), 'The odd cube lifts out on the word twenty-four.')],
     caption='23 of 24 written',
     chars=[ch('commenters', 0, 'twenty-four', 'set the odd cube apart', CM_OBJ, CM_OBS, why='The record is on the bench from frame 0, so the film opens mid action.')],
     carry='The ice blue of the cubes carries into the pin over Fairbanks.')
shot('s2', 0, 1.90, 'fairbanks', 'the Fairbanks pin', 'drops onto the Interior of the Alaska map',
     'Puts the record in one place, the borough that wrote the moratorium.',
     'A graphite map of Alaska from the gazetteer with one ice blue pin dropping onto Fairbanks and a ring spreading on the land.',
     'The pin sits in the Interior, far from the coast cities, and the title names the rule under review.',
     'wide', 'slow push in', 'The push follows the pin toward Fairbanks.',
     labels=[lab('lbl-moratorium', 'data center', 'PROPOSED DATA CENTER MORATORIUM', 0, 'center')],
     sound=[sfx('pin drop', 'drop', wt(0, 'fairbanks'), 'The pin lands on the word Fairbanks.')],
     caption='Fairbanks data center comments',
     chars=[ch('fairbanks', 0, 'fairbanks', 'mark its place on the map', FB_OBJ, FB_OBS, entrance='E1', why='The borough is named here for the first time, so it enters with its pin.')],
     carry='The pin ring becomes the bench pool under the unpacked cubes.')
shot('s3', 0, 3.60, 'backed', 'the 23 ice cubes', 'unpack into a row under their wording',
     'Shows what the 23 said in the staff count\'s own words, kept whole.',
     'The block unpacks: 23 ice cubes line up in two rows on the lit bench under a two part label, and the birch cube sits alone at the end.',
     'The wording is the staff count\'s, moratorium or opposed data centers, so the 23 are not all one opinion.',
     'medium', 'truck right', 'The truck follows the row as it forms.',
     labels=[lab('lbl-support', 'pause', 'SUPPORTED THE MORATORIUM', 0, 'pause'),
             lab('lbl-oppose', 'opposed data centers', 'OR OPPOSED DATA CENTERS', 0, 'opposed')],
     caption='backed the pause or opposed data centers',
     chars=[ch('commenters', 0, 'backed', 'line up their 23 cubes', CM_OBJ, CM_OBS)],
     carry='The row of cubes squares up into the edge of the ordinance page.')
shot('s4', 1, 7.20, 'introduced', 'the borough stamp', 'strikes INTRODUCED onto the ordinance page',
     'Shows where the ordinance really is: introduced, a step before any vote.',
     'Close on a paper ordinance page, ORDINANCE 2026-42, with an ink stamp striking INTRODUCED at an angle, then a REVISED tab folding out on the margin.',
     'The ordinance number and the revised tab show this is the second version, still a proposal.',
     'insert', 'push in', 'The push lands with the stamp.', framing='insert',
     labels=[lab('lbl-ord', 'revised form', 'REVISED ORDINANCE 2026-42', 1, 'revised')],
     sound=[sfx('ink stamp', 'stamp', wt(1, 'introduced'), 'The stamp strikes on the word introduced.')],
     caption='only introduced it, in revised form',
     chars=[ch('fairbanks', 1, 'introduced', 'stamp its ordinance introduced', FB_OBJ, FB_OBS, entrance='E3', why='The borough acts only through its stamp on its own page.')],
     carry='The page lays down flat as the start of the calendar strip.', transition='J cut')
shot('s5', 1, 10.30, 'seventeenth', 'the December 17th day tile', 'rises out of the calendar strip',
     'Dates the introduction and shows how far the hearing still sits ahead.',
     'Straight down on a strip of 29 day tiles; the first tile rises and lights while the far end carries a tall JANUARY 14TH tile under a dashed cube.',
     'One tile per day, so the distance to January 14th is four weeks of tiles.',
     'overhead', 'track left', 'The track runs along the strip from the first tile.', framing='wide',
     labels=[lab('lbl-dec17', 'December seventeenth', 'INTRODUCED DEC 17TH', at=11.85)],
     caption='on December 17th',
     chars=[ch('fairbanks', 1, 'seventeenth', 'raise the first day tile', FB_OBJ, FB_OBS)],
     carry='The lit tile turns into the spine of the plan binder.', transition='cut on action')
shot('s6', 2, 12.50, 'updated', 'the 2005 comprehensive plan binder', 'lifts off the shelf and sheds its dust',
     'Gives the borough\'s own reason a body: an old plan on a shelf.',
     'A binder marked COMPREHENSIVE PLAN lifting off a graphite shelf, dust falling from its top edge, a tab reading LAST UPDATED swinging out.',
     'The plan is the borough\'s land use rulebook, and the dust says how long it has sat.',
     'medium', 'tilt up', 'The tilt follows the binder up off the shelf.',
     labels=[lab('lbl-plan', 'plan', 'COMPREHENSIVE PLAN', 2, 'plan')],
     caption='the borough says its plan was last updated',
     chars=[ch('fairbanks', 2, 'updated', 'pull its old plan off the shelf', FB_OBJ, FB_OBS)],
     carry='The binder tab becomes the 2005 tick on the year ruler.', transition='J cut')
shot('s7', 2, 15.91, 'five', 'the 2005 marker', 'stamps onto the year ruler',
     'Pins the plan to its year on a ruler that runs on to today.',
     'Close on a year ruler; a snow white 2005 marker stamps down at its left end and the long empty run of years after it lights up.',
     'The empty run after the marker is every year the plan went without an update.',
     'close', 'track right', 'The track runs from the 2005 marker along the empty years.',
     labels=[lab('lbl-2005', 'two thousand five', '2005 PLAN')],
     caption='in 2005',
     carry='The lit run of years leads the eye to the curve at its right end.', transition='cut on action')
shot('s7b', 2, 17.10, 'grew', 'the AI demand curve', 'climbs past the end of the ruler',
     'Shows the thing the plan never saw coming, growing after it.',
     'Insert on the right end of the ruler; an ice blue curve labelled AI DEMAND climbs steeply off the top of the last years.',
     'The curve is drawn for scale only and carries no data, which the label says.',
     'insert', 'tilt up', 'The tilt rides the curve as it climbs.', framing='insert',
     labels=[lab('lbl-ai', 'AI demand', 'AI DEMAND, ILLUSTRATIVE', 2, 'demand')],
     caption='before AI demand grew',
     carry='The ruler turns on end into the permit counter.', transition='cut on action')
shot('s8', 3, 18.65, 'permits', 'the moratorium bar', 'drops across the permit slot',
     'Shows what the pause does in practice: no new permit goes through for a big one.',
     'Front on, permit cards feed toward a slot in a counter; a permit red bar drops across the slot and the next card stops against it.',
     'Only the large cards stop, the small ones still pass, so the rule has a size line.',
     'medium', 'push in', 'The push follows the card to the bar.',
     labels=[lab('lbl-large', 'large data centers', 'LARGE DATA CENTERS ONLY', 3, 'large')],
     sound=[sfx('bar drop hit', 'hit', wt(3, 'permits'), 'The bar hits the counter on the word permits.')],
     caption='pause on permits for large data centers',
     chars=[ch('fairbanks', 3, 'permits', 'drop its bar across the permit slot', FB_OBJ, FB_OBS)],
     carry='The red bar tips over into the length of the time volume.', transition='J cut')
shot('s9', 3, 21.30, 'thirtieth', 'the moratorium volume', 'extrudes along the months to its end date',
     'Makes the length of the pause a solid the viewer can measure.',
     'A month ruler from now out to mid 2028; an ice blue volume extrudes from NOW and stops at a tick marked JUNE 30TH, 2028.',
     'At one ruler step a month, the volume runs about 18 months from now.',
     'wide', 'track right', 'The track runs with the leading face of the volume.', framing='wide',
     labels=[lab('lbl-end', 'June thirtieth twenty twenty-eight', 'JUNE 30TH, 2028', 3, 'twenty-eight')],
     caption='would run through June 30th, 2028',
     carry='The volume shrinks to a pin as the map comes back.', transition='cut on action')
shot('s10', 4, 24.45, 'sitka', 'the Sitka pin', 'drops onto the Southeast coast',
     'Widens the story to a second town moving on the same question.',
     'The Alaska map again, closer on the Southeast; the Fairbanks pin stays lit in the Interior and a birch colored pin drops onto Sitka.',
     'Sitka sits on the Southeast coast, far from the Interior, and its news is credited to the radio station that reported it.',
     'wide', 'pan right', 'The pan carries the eye from Fairbanks down to Sitka.', framing='medium wide',
     labels=[lab('lbl-kcaw', 'Raven Radio', 'PER RAVEN RADIO, KCAW', 4, 'radio')],
     sound=[sfx('second pin drop', 'drop', wt(4, 'sitka'), 'The second pin lands on the word Sitka.')],
     caption='Raven Radio says Sitka',
     chars=[ch('sitka', 4, 'sitka', 'mark its place on the coast', SK_OBJ, SK_OBS, entrance='E1', why='Sitka is named here for the first time, so it enters with its pin.')],
     carry='The Sitka pin becomes the start of its own short ruler.', transition='J cut')
shot('s11', 4, 26.90, 'ban', 'the Sitka one year bar', 'extends to one year with an open end',
     'Shows Sitka\'s step as shorter and not yet final.',
     'A short birch bar extends one year along a ruler, its far end dashed and open; a FIRST READING stamp strikes above it and a DEC 29TH tick lights under its start.',
     'The open dashed end shows the ban still needs its final vote.',
     'close', 'push in', 'The push settles on the open end of the bar.',
     labels=[lab('lbl-ord2', 'first', 'SITKA ORD 26-32', 4, 'first'),
             lab('lbl-first', 'first reading', 'FIRST READING', 4, 'reading'),
             lab('lbl-dec29', 'December twenty-ninth', 'DEC 29TH', 4, 'twenty-ninth')],
     caption='approved a one year ban on first reading',
     chars=[ch('sitka', 4, 'ban', 'extend its one year bar', SK_OBJ, SK_OBS)],
     carry='The ruler turns back into the Fairbanks calendar strip.', transition='J cut')
shot('s12', 5, 30.85, 'set', 'the January 7th tile', 'lights as the committee step',
     'Shows the step that comes before the hearing, the Committee of the Whole.',
     'The calendar strip in parallel projection; a marker travels along the tiles and the JANUARY 7TH tile lights, the tall JANUARY 14TH tile waiting a week further on.',
     'The committee meets first, a week before the public gets its hearing.',
     'medium', 'track right', 'The track follows the marker along the tiles.',
     labels=[lab('lbl-jan7', 'Fairbanks', 'COMMITTEE OF THE WHOLE, JAN 7TH', 5, 'fairbanks')],
     caption='Then the Fairbanks pause is set',
     chars=[ch('fairbanks', 5, 'set', 'send its ordinance to committee', FB_OBJ, FB_OBS)],
     carry='The marker reaches the foot of the tall hearing tile.', transition='cut on action')
shot('s13', 5, 32.90, 'fourteenth', 'the 25th cube', 'lands on the January 14th tile beside the block',
     'Answers the hook: the next entry in the record is made in person on January 14th.',
     'The block of 24 cubes on the bench with the calendar strip running off to the lower left; the dashed 25th cube drops, turns solid and lands on the tall JANUARY 14TH tile.',
     'The 25th cube is not a comment count; it stands for the public\'s turn at the hearing, and the label says when.',
     'wide', 'hold then settle', 'The hold keeps the answer still, then the camera settles back to the opening framing.',
     labels=[lab('lbl-hearing', 'public hearing', 'PUBLIC HEARING, JAN 14TH', 5, 'hearing')],
     sound=[sfx('hearing chime', 'chime', wt(5, 'fourteenth'), 'The chime marks the payoff landing.', gain=-24)],
     caption='for a public hearing on January 14th',
     chars=[ch('fairbanks', 5, 'fourteenth', 'open its record to the public', FB_OBJ, FB_OBS)],
     hold='Payoff hold of 3.2 s from the word hearing to the last frame, the 25th cube landed on JANUARY 14TH, before the camera settles.',
     carry='The camera settles into the opening close on the block of 24.', transition='match cut on the block')

ST = json.load(open(B / 'starts.json')) if (B / 'starts.json').exists() else {}
for s_ in S:
    if s_['sid'] in ST:
        s_['start'] = ST[s_['sid']]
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
    beats.append({'beat_id': f'b{i+1}', 'summary': bsum['beats'][i]['summary'], 'link_to_next': links[i], 'lines': [line]})

old = {}
pp = B / 'scene_plan.json'
if pp.exists():
    old = json.load(open(pp)).get('music', {})
plan = {
    'film_id': f'{ED}-deck-reel', 'edition': ED, 'fps': 30, 'kit': str(B / 'kit.json'),
    'proposition': json.load(open(E / 'room/brief.json'))['proposition'],
    'payoff_frame': bsum['payoff_frame'],
    'hook_question': 'If 23 of 24 written comments backed it, when does the public get its say?',
    'hook_answered_at_s': wt(5, 'fourteenth'),
    'voice': {'sha256': vt['voice_sha256'], 'timing': str(E / 'room/voice_timing.json'), 'lead_s': 0.15, 'gap_s': 0.3},
    'stake': {'words': 'Fairbanks data', 'on_screen_s': 0.0, 'shot_id': 's1'},
    'protagonist': {'cast_id': 'fairbanks', 'named_in_line': 'l1', 'objective': FB_OBJ, 'obstacle': FB_OBS},
    'cast': [{'cast_id': 'fairbanks', 'role': 'the Fairbanks North Star Borough, which wrote the moratorium', 'named_in_line': 'l1', 'named_words': 'Fairbanks'},
             {'cast_id': 'commenters', 'role': 'the 24 people who sent written comments', 'named_in_line': 'l1', 'named_words': 'comments'},
             {'cast_id': 'sitka', 'role': 'the Sitka Assembly, moving on its own ban', 'named_in_line': 'l5', 'named_words': 'Sitka'}],
    'beats': beats,
    'music': old or {'track_id': 'tbd', 'in_at_frame': 0, 'ending': "The track's real ending lands on the last frame.", 'edits_on_downbeats': False},
    'ending': {'last_line_id': 'l6', 'loops_to_frame_0': 'The camera settles back to the close on the block of 24 cubes with the birch cube, the same framing as frame 0.'},
    'length_s': LENGTH,
    'key_idea_metaphors': ['a block of 24 cubes for the written record', 'a calendar strip of day tiles for the road to the hearing',
                           'a red bar across a permit slot for the pause', 'a dusty binder for the 2005 plan'],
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
