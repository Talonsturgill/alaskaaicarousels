"""Builds scene_plan.json and kit.json for 2026-12-31-velocity-1 from the locked voice timing."""
import json, sys
from pathlib import Path
ROOT = Path('/home/user/velocity-worktree')
ED = '2026-12-31-velocity-1'
E = ROOT / 'out/velocity' / ED
B = E / 'build'
vt = json.load(open(ROOT / f'out/{ED}/room/voice_timing.json'))
nar = json.load(open(E / 'narration.json'))
LENGTH = 34.9

def wt(li, word, occ=1):
    n = 0
    for w in vt['words']:
        if w['line'] == li and w['norm'] == word.lower():
            n += 1
            if n == occ:
                return w['start_s']
    raise SystemExit(f'no word {word} in line {li}')

L = vt['lines']
lines_meta = [
    dict(accent='spread', claims=["C14", "C18", "C22"]),
    dict(accent='fires', claims=["C16", "C17", "C18"]),
    dict(accent='outweighs', claims=["C22"]),
    dict(accent='thirtieth', claims=["C13", "C14", "C20"]),
    dict(accent='MIT', claims=["C19", "C21"]),
]
MODELS = "models"
# shot table: id, line index, start, peak word (occ), who, verb, purpose, sees, adds, angle, move, motivated, labels, sound, caption, chars, extra
S = []
def shot(sid, li, start, pw, who, verb, purpose, sees, adds, angle, move, motiv, labels=(), sound=(), caption='', chars=(), occ=1, framing=None, hold=None, carry='', transition='cut', ambient=False):
    S.append(dict(sid=sid, li=li, start=start, pw=pw, occ=occ, who=who, verb=verb, purpose=purpose, sees=sees, adds=adds,
                  angle=angle, move=move, motiv=motiv, labels=list(labels), sound=list(sound), caption=caption,
                  chars=list(chars), framing=framing, hold=hold, carry=carry, transition=transition))

def model_char(li, word, verb, occ=1, entrance='E3', why='The models are already on screen at work when the cut lands.'):
    return dict(cast_id='models', acts_on_words=word, verb=verb, peak_s=wt(li, word, occ),
                objective='Call where the fire edge runs tomorrow', obstacle='Only the past days of burn to go on',
                entrance=entrance, entrance_why=why)

def lab(i, words, text, li, word, occ=1, at=None):
    return dict(id=i, carries_words=words, text_on_screen=text, at_s=at if at is not None else wt(li, word, occ))

def sfx(what, kind, at, why, gain=-26):
    return dict(type='sfx', what=what, kind=kind, at_s=round(at, 3), why=why, gain_db=gain)

shot('s1', 0, 0.0, 'models', 'the grid of 64 model cells', 'lights cell by cell in a sweep',
     'Opens on the 64 models themselves so the count is a thing the viewer can see.',
     'An eight by eight grid of teal model cells, each holding a tiny orange burn, lighting in a diagonal sweep.',
     'Each of the 64 cells is a trained checkpoint, and each one holds its own small fire map.',
     'close', 'slow push in', 'The sweep runs toward the centre where the count lands.',
     labels=[lab('lbl-64', 'Sixty four', '64', 0, 'four')],
     sound=[sfx('count lands pop', 'pop', wt(0, 'four'), 'The 64 lands on the word four.')],
     caption='Sixty four AI models', chars=[model_char(0, 'models', 'light up cell by cell', entrance='E3', why='The cells are lit from frame 0 so the film opens mid action.')],
     carry='The sweep of light carries into the map as the fire glow.')
shot('s2', 0, 1.40, 'spread', 'the models', 'draw the next day edge around the fire',
     'Puts the fire on Alaska and shows the models doing their one job, the next day edge.',
     'A map of Alaska with the Canada border line on its east side; an orange burn flares in the Interior and a dashed teal ring runs out ahead of it.',
     'The dashed ring is the forecast edge for tomorrow, drawn beyond today\'s burn.',
     'wide', 'slow push in', 'The push follows the forecast ring as it grows.',
     labels=[lab('lbl-edge', 'one day ahead', 'NEXT DAY EDGE', 0, 'ahead')],
     sound=[sfx('forecast ring whoosh', 'whoosh', wt(0, 'spread'), 'The ring runs out on the word spread.')],
     caption='predict Alaska fire spread', chars=[model_char(0, 'spread', 'draw the dashed next day edge')],
     carry='The dashed teal edge carries into the test tiles.')
shot('s3', 0, 4.35, 'tested', 'the models', 'trace their forecast over the real next day burn',
     'Shows what tested means: the forecast laid over a burn that already happened.',
     'Two burn tiles stacked, each a real next day burn in orange with the models\' dashed teal forecast tracing over it.',
     'A legend tells the two lines apart: orange is the burn that happened, dashed teal is the forecast.',
     'medium', 'tilt down', 'The eye moves from the first tile to the second as the voice crosses the border.',
     labels=[lab('lbl-burn', 'fires', 'ACTUAL BURN', 0, 'fires'), lab('lbl-fc', 'there', 'FORECAST', 0, 'there')],
     caption='tested on fires there and in Canada', chars=[model_char(0, 'tested', 'trace the forecast over the past burn')],
     carry='The burn tiles shrink into the mosaic of the benchmark.')
shot('s4', 1, 7.15, 'draws', 'the benchmark tiles', 'cascade into a mosaic row by row',
     'Shows the benchmark as a real pile of daily images rather than a word.',
     'Seen from overhead, hundreds of small daily burn images fall into a mosaic, row after row.',
     'The benchmark is built from 8,131 daily image tiles, far more pictures than fires.',
     'overhead', 'pull back', 'The pull back reveals how many tiles there are.',
     labels=[lab('lbl-tiles', 'draws on', '8,131 DAILY IMAGE TILES', 1, 'on')],
     caption='So their benchmark draws on', framing='wide',
     carry='The mosaic collapses into the count.', transition='cut')
shot('s5', 1, 9.55, 'fires', 'the fire dots', 'burst out from the count into a field',
     'Turns the count of fires into a crowd of individual burns.',
     'The number 1,115 stamped large, then a field of 1,115 small fire dots bursting out around it.',
     'Every dot is one fire event, so the size of the field is the size of the benchmark.',
     'close', 'push in', 'The push lands on the number as it stamps.',
     labels=[lab('lbl-1115', 'one thousand one hundred fifteen', '1,115', 1, 'fifteen')],
     sound=[sfx('number stamp', 'stamp', wt(1, 'fifteen'), 'The count stamps on the last word of the number.')],
     caption='1,115 fires', carry='The dots drift into a line that becomes the timeline.')
shot('s6', 1, 10.95, 'nineteen', 'the year cursor', 'sweeps from 2015 to 2019 lighting each fire season',
     'Gives the fires their window in time, five fire seasons.',
     'A timeline of five fire seasons with a glowing cursor sweeping from 2015 to 2019, each season flaring as it passes.',
     'The five seasons in between are all in the set, not just the two end years.',
     'medium', 'track right', 'The track follows the cursor along the years.',
     labels=[lab('lbl-2015', 'twenty fifteen', '2015', 1, 'twenty'), lab('lbl-2019', 'twenty nineteen', '2019', 1, 'to')],
     caption='from 2015 to 2019', carry='The last season flare carries into the scale.')
shot('s7a', 2, 13.68, 'report', 'the burn day tiles', 'drop one on another into a short stack',
     'Builds the heavy thing before it is weighed: a short stack of recent burn days.',
     'Close overhead on three daily burn tiles dropping one on top of another, each a day of the same fire growing.',
     'Each tile is one more day of the same fire, so the stack is the fire\'s recent history.',
     'insert', 'push in', 'The push follows each tile as it lands.', framing='insert',
     caption='But the authors report', chars=[dict(cast_id='authors', acts_on_words='report', verb='stack the burn days', peak_s=wt(2, 'report'),
        objective='Learn what drives next day spread', obstacle='Model design looks like it should matter more', entrance='E3', entrance_why='The authors act only through their finding, the stack they weigh.')],
     carry='The stack lifts onto the left pan of the scale.')
shot('s7', 2, 15.20, 'outweighs', 'the stack of burn days', 'drops its pan and tips the scale',
     'Makes the finding physical: recent burn history is the heavier thing.',
     'A beam scale with a stack of past burn day tiles on the left pan and teal model blocks on the right; the left pan drops hard.',
     'Only the last few days of burn sit on the heavy side, a short stack against the whole model.',
     'medium', 'push in', 'The push tightens as the beam starts to tip.',
     labels=[lab('lbl-hist', 'short term fire history', 'PAST DAYS OF BURN', 2, 'history')],
     sound=[sfx('scale drops thud', 'drop', wt(2, 'outweighs'), 'The pan hits bottom on the word outweighs.')],
     caption='fire history outweighs',
     carry='The light teal pan rises into the close up of the blocks.')
shot('s8', 2, 17.05, 'built', 'the model blocks', 'rebuild into a new layout',
     'Shows what architecture means: the way the blocks are wired, changed while the input stays the same.',
     'Close on the teal blocks snapping from stacked layers into a U shape and then a chain, fed by the same burn tile on the left.',
     'Three different wirings eat the same burn history, and the forecast on the right barely moves.',
     'close', 'rack focus', 'Focus racks from the input tile to the rebuilt blocks.', framing='close',
     labels=[lab('lbl-illus', 'the way each model is built', 'ILLUSTRATIVE LAYOUTS', 2, 'way')],
     caption='the way each model is built', chars=[model_char(2, 'built', 'rebuild their wiring', occ=1)],
     carry='The blocks fold shut like a page turning to the calendar.')
shot('s9', 3, 20.17, 'thirtieth', 'the calendar page', 'flips to the release day and takes a stamp',
     'Dates the release so the viewer knows this is news from this week.',
     'A paper calendar page flipping over to December 30th, a red ring stamped around the date.',
     'The record marks it as version 1 of the release.',
     'insert', 'push in', 'The push lands with the stamp.',
     labels=[lab('lbl-date', 'December thirtieth', 'DECEMBER 30TH', 3, 'December'), lab('lbl-v1', 'released', 'VERSION 1', 3, 'team')],
     sound=[sfx('date stamp', 'stamp', wt(3, 'thirtieth'), 'The ring stamps on the date.')],
     caption='So on December 30th', carry='The page lifts away to the code window.')
shot('s10', 3, 21.75, 'models', 'the 64 model cells', 'fly into the checkpoint archive',
     'Shows what was released, the code and the 64 trained models going into one archive.',
     'A code window typing lines of code above, and the 64 teal cells from the opening flying down into an archive box.',
     'The trained models ship as one checkpoint archive of 1.1 GB.',
     'medium', 'tilt down', 'The tilt follows the cells into the archive.', occ=1,
     labels=[lab('lbl-gb', 'trained models', 'CHECKPOINTS, 1.1 GB', 3, 'trained')],
     caption='its code and 64 trained models', chars=[model_char(3, 'models', 'pack into the archive', entrance='E3')],
     carry='The archive box rises into the open network.')
shot('s11', 3, 24.45, 'free', 'the archive lock', 'springs open',
     'Lands the price, nothing, as a lock that opens.',
     'The archive rises to a glowing network node; on free its padlock springs open and the lid lifts.',
     'Anyone online can pull the archive down, no account gate drawn on it.',
     'wide', 'crane up', 'The crane follows the archive up to the network.',
     caption='online for free', carry='The open lid spills five notebooks.')
shot('s12', 4, 26.95, 'notebooks', 'five notebook cards', 'fan out and run their three steps',
     'Shows what the notebooks do, each step drawn as its own small action.',
     'Five notebook cards fanning out, then three pictures lighting in turn: tiles sorting into rows, the model grid learning, a forecast traced over a burn.',
     'The three steps are the whole pipeline, from raw tiles to a tested model.',
     'medium', 'pull back', 'The pull back makes room for the three steps.',
     caption='Now five Kaggle notebooks', carry='The last step card slides behind the release record.')
shot('s13', 4, 30.80, 'MIT', 'the license stamp', 'hits the release record',
     'Answers the hook: the 64 models are now anyone\'s to reuse.',
     'The release record card over the grid of 64 model cells, with rows of pictograms for the code, the 64 models and the five notebooks; a MIT LICENSE stamp hits it and holds.',
     'The record is version 1, and the license is what makes reuse legal.',
     'close', 'hold then settle', 'The hold keeps the answer still, then the card lifts to return to the opening grid.',
     labels=[lab('lbl-card', 'free to reuse', 'RELEASE RECORD, VERSION 1', 4, 'free'), lab('lbl-rows', 'free to reuse', 'CODE, 64 TRAINED MODELS, FIVE NOTEBOOKS', 4, 'reuse')],
     sound=[sfx('license chime', 'chime', wt(4, 'MIT'), 'The chime marks the payoff stamp.', gain=-24)],
     caption='free to reuse, MIT License', hold='Payoff hold of 2.5 s on the MIT LICENSE stamp, from the word MIT to 34.6 s, before the card lifts.',
     carry='The card lifts and the grid of 64 cells settles into the opening frame.')

TR={'s2':'match cut on the teal glow','s4':'J cut','s5':'cut on action','s6':'match cut on the dots','s7':'J cut','s8':'cut on action','s9':'J cut','s11':'cut on action','s12':'J cut','s13':'match cut on the cards'}
for s_ in S:
    s_['transition']=TR.get(s_['sid'],'cut')
ST=json.load(open(B/'starts.json')) if (B/'starts.json').exists() else {}
for s_ in S:
    if s_['sid'] in ST: s_['start']=ST[s_['sid']]
# fix the label time of the MIT stamp to its own word after the action (one signal per word)
beats = []
links = ['THEREFORE', 'BUT', 'THEREFORE', 'THEREFORE', 'END']
bsum = json.load(open(E / 'beats.json'))['beats']
for i, l in enumerate(L):
    shots = [s for s in S if s['li'] == i]
    lo = []
    for k, s in enumerate(shots):
        idx = S.index(s)
        end = S[idx + 1]['start'] if idx + 1 < len(S) else LENGTH
        pk = wt(i, s['pw'], s['occ'])
        sh = {
            'shot_id': s['sid'], 'start_s': round(s['start'], 3), 'duration_s': round(end - s['start'], 3),
            'purpose': s['purpose'], 'what_the_viewer_sees': s['sees'], 'what_it_adds_beyond_the_words': s['adds'],
            'action': {'who': s['who'], 'verb': s['verb'], 'peak_s': pk, 'peak_word': s['pw']},
            'characters': s['chars'], 'props_and_labels': s['labels'],
            'camera': {'angle': s['angle'], 'move': s['move'], 'motivated_by': s['motiv'], 'easing': 'standard'},
            'carry_into_next_cut': s['carry'], 'transition': s['transition'], 'sound': s['sound'], 'caption_chunk': s['caption'],
            'scene': 'lab',
        }
        if s['framing']: sh['framing'] = s['framing']
        if s['hold']: sh['hold'] = s['hold']
        lo.append(sh)
    m = lines_meta[i]
    ADJ = {0: (0.13, 6.50), 1: (6.935, 12.90), 2: (13.355, 19.53), 3: (19.965, 26.00), 4: (26.75, 33.06)}
    line = {'line_id': f'l{i+1}', 'text': l['text'], 'start_s': ADJ[i][0], 'end_s': ADJ[i][1],
            'accent_word': m['accent'], 'accent_word_s': wt(i, m['accent']), 'claim_ids': m['claims'], 'shots': lo}
    beats.append({'beat_id': f'b{i+1}', 'summary': bsum[i]['summary'], 'link_to_next': links[i], 'lines': [line]})

old = {}
pp = E / 'scene_plan.json'
if pp.exists():
    old = json.load(open(pp)).get('music', {})
plan = {
    'film_id': ED, 'edition': ED, 'fps': 30, 'kit': str(B / 'kit.json'),
    'proposition': 'Sixty four AI models that forecast next day fire spread in Alaska and Canada are now free to reuse.',
    'payoff_frame': json.load(open(E / 'beats.json'))['payoff_frame'],
    'hook_question': 'Can a machine call where an Alaska fire runs tomorrow?',
    'hook_answered_at_s': wt(4, 'MIT'),
    'voice': {'sha256': vt['voice_sha256'], 'timing': str(ROOT / f'out/{ED}/room/voice_timing.json'), 'lead_s': 0.15, 'gap_s': 0.3},
    'stake': {'words': 'Alaska fire', 'on_screen_s': wt(0, 'fire'), 'shot_id': 's2'},
    'protagonist': {'cast_id': 'models', 'named_in_line': 'l1', 'objective': 'Call where the fire edge runs tomorrow', 'obstacle': 'Only the past days of burn to go on'},
    'cast': [{'cast_id': 'models', 'role': 'the 64 trained forecast models', 'named_in_line': 'l1', 'named_words': 'AI models'},
             {'cast_id': 'authors', 'role': 'the benchmark authors', 'named_in_line': 'l3', 'named_words': 'authors'}],
    'beats': beats,
    'music': old or {'track_id': 'tbd', 'in_at_frame': 0, 'ending': "The track's real ending lands on the last frame.", 'edits_on_downbeats': False},
    'ending': {'last_line_id': 'l5', 'loops_to_frame_0': 'The release card lifts and the grid of 64 model cells settles into the same dim sweep state as frame 0.'},
    'length_s': LENGTH,
    'key_idea_metaphors': ['a beam scale for what weighs more', 'a calendar stamp for the release day', 'a padlock opening for free'],
}
json.dump(plan, open(pp, 'w'), indent=1)

# kit: one anchor chip per shot, events on each shot's peak word
props, events = [], []
for s in S:
    props.append({'id': 'e' + s['sid'], 'type': 'chip', 'x': -400, 'y': -400, 'args': {'text': ' '}})
    at = {'line': f"l{s['li']+1}", 'word': s['pw']}
    if s['occ'] > 1: at['occurrence'] = s['occ']
    events.append({'prop': 'e' + s['sid'], 'act': 'show', 'at': at})
kit = {'scenes': {'lab': {'set': 'office', 'set_args': {}, 'actors': [], 'props': props, 'events': events}},
       'shots': {s['sid']: {'scene': 'lab', 'component': 'V1Fire'} for s in S},
       'captions': True, 'tag': 'ILLUSTRATION', 'grade': {'warmth': 0.05, 'vignette': 0.45, 'grain': 0.04, 'bloom': 0.4}}
json.dump(kit, open(B / 'kit.json', 'w'), indent=1)
print('ok', len(S), 'shots')
