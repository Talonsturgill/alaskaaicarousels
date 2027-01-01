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

def mc(li, word, verb, objective, obstacle, why, occ=1, entrance='E1'):
    return dict(cast_id='models', acts_on_words=word, verb=verb, peak_s=wt(li, word, occ),
                objective=objective, obstacle=obstacle, entrance=entrance, entrance_why=why)

shot('s1', 0, 0.0, 'models', 'the 64 model cells on the right pan', 'light cell by cell while the beam rocks',
     'Opens on the film\'s question: the 64 models on one pan of a balance, the fire\'s own burn history on the other.',
     'A beam balance, still rocking: a short stack of daily burn tiles on the left pan, an eight by eight grid of teal model cells lighting in a sweep on the right pan.',
     'The scale sets up the contest the film settles later, model against the fire\'s recent burn days.',
     'medium', 'slow push in', 'The push closes on the rocking beam as the count lands over the model pan.',
     labels=[lab('lbl-64', 'Sixty four', '64', 0, 'four')],
     sound=[sfx('count lands pop', 'pop', wt(0, 'four'), 'The 64 lands on the word four.')],
     caption='Sixty four AI models',
     chars=[mc(0, 'models', 'light up cell by cell on the right pan', 'Outweigh the fire\'s own history on the scale', 'A stack of past burn days sits on the other pan', 'The grid is on its pan and mid sweep in frame 0, so the film opens on the models at work.')],
     carry='The teal glow of the model pan carries into the forecast ring on the map.')
shot('s2', 0, 1.27, 'spread', 'the forecast ring', 'runs out ahead of the burn',
     'Puts the fire on Alaska and shows the one job the models do, the next day edge.',
     'A map of Alaska with the Canada border line on its east side; an orange burn flares in the Interior and a dashed teal ring runs out ahead of it.',
     'The dashed ring is the forecast edge for tomorrow, drawn beyond today\'s burn.',
     'wide', 'slow push in', 'The push follows the forecast ring as it grows.',
     labels=[lab('lbl-edge', 'one day ahead', 'NEXT DAY EDGE', 0, 'ahead')],
     sound=[sfx('forecast ring whoosh', 'whoosh', wt(0, 'spread'), 'The ring runs out on the word spread.')],
     caption='predict Alaska fire spread',
     carry='The dashed teal edge carries into the dashed traces on the test tiles.')
shot('s3', 0, 4.19, 'tested', 'the models', 'trace their forecast over the real next day burn',
     'Shows what tested means: the forecast laid over a burn that already happened.',
     'Two burn tiles stacked, each a real next day burn in orange, with the models\' dashed teal forecast already tracing over the first.',
     'A legend tells the two lines apart: orange is the burn that happened, dashed teal is the forecast.',
     'medium', 'tilt down', 'The eye moves from the first tile to the second as the voice crosses the border.',
     labels=[lab('lbl-burn', 'fires', 'ACTUAL BURN', 0, 'fires'), lab('lbl-fc', 'there', 'FORECAST', 0, 'there')],
     caption='tested on fires there and in Canada',
     chars=[mc(0, 'tested', 'trace the forecast over the real burn', 'Match the edge the fire really reached', 'The real burn edge is ragged and the trace is smooth', 'The teal trace is already drawing on the first tile in the first frame of the shot.')],
     carry='The two test tiles shrink into their slots in the benchmark mosaic, on screen in its first frame.')
shot('s4', 1, 7.11, 'draws', 'the benchmark tiles', 'cascade into a mosaic row by row',
     'Shows the benchmark as a real pile of daily images rather than a word.',
     'Seen from overhead, the two test tiles shrink into a mosaic whose top rows are laid, and hundreds more daily burn images fall in row after row.',
     'The benchmark is built from 8,131 daily image tiles, far more pictures than fires.',
     'overhead', 'pull back', 'The pull back reveals how many tiles there are.',
     labels=[lab('lbl-tiles', 'draws on', '8,131 DAILY IMAGE TILES', 1, 'on')],
     caption='So their benchmark draws on', framing='wide',
     carry='The full mosaic is on screen in the next shot\'s first frame and collapses into the count.')
shot('s5', 1, 9.55, 'fires', 'the fire dots', 'burst out from the count into a field',
     'Turns the count of fires into a crowd of individual burns.',
     'The mosaic from the last shot collapses into the centre, the number 1,115 stamps there, and a field of 1,115 small fire dots bursts out around it.',
     'Every dot is one fire event, so the size of the field is the size of the benchmark.',
     'close', 'push in', 'The push lands on the number as it stamps.',
     labels=[lab('lbl-1115', 'one thousand one hundred fifteen', '1,115', 1, 'fifteen')],
     sound=[sfx('number stamp', 'stamp', wt(1, 'fifteen'), 'The count stamps on the last word of the number.')],
     caption='1,115 fires', carry='The dot field is on screen in the next first frame and pours down onto the timeline.')
shot('s6', 1, 10.85, 'nineteen', 'the year cursor', 'sweeps from 2015 to 2019 lighting each fire season',
     'Gives the fires their window in time, five fire seasons.',
     'The fire dots pour onto a timeline of five fire seasons; a glowing cursor sweeps from 2015 to 2019, each season flaring and each end year lighting only as the cursor reaches it.',
     'The five seasons in between are all in the set, not just the two end years.',
     'medium', 'track right', 'The track follows the cursor along the years.',
     labels=[lab('lbl-2015', 'twenty fifteen', '2015', 1, 'twenty'), lab('lbl-2019', 'twenty nineteen', '2019', 1, 'twenty', occ=2)],
     caption='from 2015 to 2019', carry='The last season flare carries into the first burn tile, already on screen in the next shot.')
shot('s7a', 2, 13.68, 'report', 'the burn day tiles', 'drop one on another into a short stack',
     'Builds the heavy thing before it is weighed: a short stack of recent burn days.',
     'Close overhead on daily burn tiles of one fire: the first already down at the cut, two more dropping on top, each day\'s burn a little bigger.',
     'Each tile is one more day of the same fire, so the stack is the fire\'s recent history.',
     'insert', 'push in', 'The push follows each tile as it lands.', framing='insert',
     caption='But the authors report',
     carry='The stack moves onto the left pan of the balance.')
shot('s7', 2, 15.20, 'outweighs', 'the stack of burn days', 'drops its pan and tips the scale',
     'Answers the hook: the fire\'s recent burn history is the heavier thing.',
     'The balance from the opening: the stack of past burn day tiles on the left pan, the 64 model cells on the right; on outweighs the left pan drops hard and the model pan rises.',
     'Only the last few days of burn sit on the heavy side, a short stack against all 64 models.',
     'medium', 'push in', 'The push tightens as the beam starts to tip.',
     labels=[lab('lbl-hist', 'short term fire history', 'PAST DAYS OF BURN', 2, 'history')],
     sound=[sfx('scale drops thud', 'drop', wt(2, 'outweighs'), 'The pan hits bottom on the word outweighs.')],
     caption='fire history outweighs',
     carry='The raised model pan stays on screen and the camera closes on it.')
shot('s8', 2, 17.05, 'built', 'the 64 model cells', 'rewire into new layouts on the raised pan',
     'Shows with the sound off what architecture means and that rebuilding it does not tip the scale back.',
     'Close on the raised model pan: the 64 cells regroup from a grid into two towers, a U and two rings, the pan bobs and settles high each time, and the heavy burn pan stays down at lower left.',
     'However the cells are wired, the model pan stays the lighter one; the layouts are drawn, not the study\'s.',
     'close', 'push in', 'The push holds the raised pan in the centre while the cells rewire.', framing='close',
     labels=[lab('lbl-design', 'model architecture', 'MODEL DESIGN', 2, 'model'), lab('lbl-light', 'the way each model is built', 'REWIRED, STILL LIGHTER', 2, 'way')],
     caption='the way each model is built',
     chars=[mc(2, 'built', 'rewire their cells into new layouts', 'Tip the scale back their way', 'The pan of burn history stays heavier after every rewiring', 'The cells sit on the raised pan in the first frame, carried from the scale.', occ=1)],
     carry='The model pan folds away behind the calendar page, which is whole in the next first frame.')
shot('s9', 3, 20.25, 'thirtieth', 'the calendar page', 'flips to the release day and takes a stamp',
     'Dates the release so the viewer knows this is news from this week.',
     'A paper calendar page flipping over to December 30th, a red ring stamped around the date.',
     'The record marks it as version 1 of the release.',
     'insert', 'push in', 'The push lands with the stamp.',
     labels=[lab('lbl-date', 'December thirtieth', 'DECEMBER 30TH', 3, 'December'), lab('lbl-v1', 'released', 'VERSION 1', 3, 'team')],
     sound=[sfx('date stamp', 'stamp', wt(3, 'thirtieth'), 'The ring stamps on the date.')],
     caption='So on December 30th', carry='The ringed page is on screen in the next first frame and lifts away off the code window.')
shot('s10', 3, 21.71, 'models', 'the 64 model cells', 'fly into the checkpoint archive',
     'Shows what was released, the code and the 64 trained models going into one archive.',
     'The ringed calendar page lifts off a code window already typing, and the 64 teal cells from the opening fly down into an archive box.',
     'The trained models ship as one checkpoint archive of 1.1 GB.',
     'medium', 'tilt down', 'The tilt follows the cells into the archive.', occ=1,
     labels=[lab('lbl-gb', 'trained models', 'CHECKPOINTS, 1.1 GB', 3, 'trained')],
     caption='its code and 64 trained models',
     chars=[mc(3, 'models', 'fly into the checkpoint archive', 'Ship as one download', 'Sixty four separate checkpoints have to fit in one archive', 'The 64 cells wait beside the archive in the first frame of the shot.')],
     carry='The archive box rises into the open network.')
shot('s11', 3, 24.63, 'free', 'the archive lock', 'springs open',
     'Lands the price, nothing, as a lock that opens.',
     'The archive rises to a glowing network node; on free its padlock springs open and the lid lifts.',
     'Anyone online can pull the archive down, no account gate drawn on it.',
     'wide', 'crane up', 'The crane follows the archive up to the network.',
     caption='online for free', carry='The open box is on screen in the next first frame with the five notebooks rising out of it.')
shot('s12', 4, 26.82, 'notebooks', 'five notebook cards', 'rise out of the open archive and fan out',
     'Shows what the notebooks do, each step drawn as its own small action.',
     'Five notebook cards rising out of the open archive box and fanning out, then three pictures lighting in turn: tiles sorting into rows, the model grid learning, a forecast traced over a burn.',
     'The three steps are the whole pipeline, from raw tiles to a tested model.',
     'medium', 'pull back', 'The pull back makes room for the three steps.',
     caption='Now five Kaggle notebooks', carry='The last step card slides behind the release record, and the balance is already in the next first frame.')
shot('s13', 4, 30.80, 'MIT', 'the license stamp', 'hits the release record',
     'Brings the balance back to close the question, then stamps the release anyone can reuse.',
     'The balance from the opening, still tipped with the burn history pan down and the 64 model cells up, above the release record card listing the code, the 64 models and the five notebooks; a MIT LICENSE stamp hits the card and holds.',
     'The answer stays on screen while the license makes reuse legal.',
     'close', 'hold then settle', 'The hold keeps the answer still, then the card drops away and the balance rises back to the opening framing.',
     labels=[lab('lbl-card', 'free to reuse', 'RELEASE RECORD, VERSION 1', 4, 'free'), lab('lbl-rows', 'free to reuse', 'CODE, 64 TRAINED MODELS, FIVE NOTEBOOKS', 4, 'reuse')],
     sound=[sfx('license chime', 'chime', wt(4, 'MIT'), 'The chime marks the payoff stamp.', gain=-24)],
     caption='free to reuse, MIT License', hold='Payoff hold of 2.5 s from the word MIT to 34.6 s: the balance stays tipped to the burn history pan and the MIT LICENSE stamp sits still on the release record, before the card drops away.',
     carry='The card drops away and the balance with its 64 model cells rises into the same rocking state as frame 0.')

TR={'s2':'match cut on the teal glow','s4':'J cut','s5':'cut on action','s6':'match cut on the dots','s7':'J cut','s8':'match cut on the model pan','s9':'J cut','s11':'cut on action','s12':'J cut','s13':'match cut on the cards'}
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
old = json.load(open(B / 'c1' / 'scene_plan.json')).get('music', {})
plan = {
    'film_id': ED, 'edition': ED, 'fps': 30, 'kit': str(B / 'kit.json'),
    'proposition': "In calling tomorrow's fire edge the fire's own recent history counts for more than model design, and all 64 models are now free to reuse.",
    'payoff_frame': json.load(open(E / 'beats.json'))['payoff_frame'],
    'hook_question': "What counts more in calling tomorrow's fire edge, the model or the fire's own history?",
    'hook_answered_at_s': wt(2, 'outweighs'),
    'voice': {'sha256': vt['voice_sha256'], 'timing': str(ROOT / f'out/{ED}/room/voice_timing.json'), 'lead_s': 0.15, 'gap_s': 0.3},
    'stake': {'words': 'Alaska fire', 'on_screen_s': wt(0, 'fire'), 'shot_id': 's2'},
    'protagonist': {'cast_id': 'models', 'named_in_line': 'l1', 'objective': 'Call where the fire edge runs tomorrow', 'obstacle': 'Only the past days of burn to go on'},
    'cast': [{'cast_id': 'models', 'role': 'the 64 trained forecast models', 'named_in_line': 'l1', 'named_words': 'AI models'}],
    'beats': beats,
    'music': old or {'track_id': 'tbd', 'in_at_frame': 0, 'ending': "The track's real ending lands on the last frame.", 'edits_on_downbeats': False},
    'ending': {'last_line_id': 'l5', 'loops_to_frame_0': 'The release card drops away and the balance rises back to the opening framing, beam level and rocking, its 64 model cells in the same sweep state as frame 0.'},
    'length_s': LENGTH,
    'key_idea_metaphors': [
        'PICKED: a beam balance, burn history on one pan and the 64 models on the other; it tips to history on outweighs',
        'a tug of war, a rope of burn day tiles pulling the forecast ring away from a team of model cells',
        'footprints, the fire\'s last days of burn printed on the map leading the forecast ring while a model blueprint sits unused beside it',
    ],
    'notes': ('Key idea: short term fire history outweighs model architecture (C22). Three candidate pictures are in key_idea_metaphors. '
              'The balance is picked because the claim\'s own verb is outweighs, so the picture says the finding literally and reads with the sound off; '
              'it can ask the question at frame 0 (both pans loaded, beam rocking), answer it on the word outweighs (history pan drops), prove it in s8 '
              '(the model pan stays up however its cells are rewired) and close the film tipped the same way before the loop. '
              'The tug of war needs a winner moment that reads as motion, not weight, and the footprints need a map that repeats s2. '
              'No accuracy figure is shown or implied anywhere; the scale shows only which side the authors report as heavier.'),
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
