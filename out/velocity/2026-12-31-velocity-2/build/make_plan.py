"""Builds scene_plan.json and kit.json for 2026-12-31-velocity-2 from room/voice_timing.json."""
import json, sys
E = '2026-12-31-velocity-2'
ROOT = '/home/user/velocity-worktree'
vt = json.load(open(f'{ROOT}/out/{E}/room/voice_timing.json'))
nar = json.load(open(f'{ROOT}/out/velocity/{E}/narration.json'))
words = vt['words']
LEN = 35.6
LSTART = [0.056, 5.556, 11.236, 17.05, 23.49, 29.31]


def wt(line, word, occ=1):
    n = 0
    for w in words:
        if w['line'] == line - 1 and w['norm'] == word.lower().replace('-', ''):
            n += 1
            if n == occ:
                return round(w['start_s'], 3)
        if w['line'] == line - 1 and w['w'].lower().strip('.,') == word.lower():
            n += 1
            if n == occ:
                return round(w['start_s'], 3)
    raise SystemExit(f'no word {word} in line {line}')


def lbl(i, carries, text=None, at=None):
    d = {'id': i, 'carries_words': carries}
    if text:
        d['text_on_screen'] = text
    if at is not None:
        d['at_s'] = at
    return d


def snd(what, at, why, kind, gain=-26):
    return {'type': 'sfx', 'what': what, 'at_s': at, 'why': why, 'kind': kind, 'gain_db': gain}


WM = {'cast_id': 'world-model'}
# shot table: id, line, start, purpose, sees, adds, who, verb, peak_word(line,word), angle, move, motivated, carry, transition, caption, extra
S = []


def shot(sid, line, start, purpose, sees, adds, who, verb, pw, angle, move, motiv, carry, trans, cap,
         framing, scene='film', chars=None, props=None, sound=None, hold=None, occ=1, ambient=None):
    pk = wt(line, pw, occ)
    d = {'shot_id': sid, 'line': line, 'start_s': start, 'purpose': purpose, 'what_the_viewer_sees': sees,
         'what_it_adds_beyond_the_words': adds,
         'action': {'who': who, 'verb': verb, 'peak_s': round(pk + 0.05, 3), 'peak_word': pw},
         'characters': chars or [], 'props_and_labels': props or [],
         'camera': {'angle': angle, 'move': move, 'motivated_by': motiv, 'easing': 'standard'},
         'carry_into_next_cut': carry, 'transition': trans, 'sound': sound or [], 'caption_chunk': cap,
         'framing': framing, 'scene': scene}
    if hold:
        d['hold'] = hold
    S.append(d)
    return d


shot('s1-a', 1, 0.0, 'Puts the ten page paper on top of the river city it rebuilds.',
     'From frame 0, an overhead river city in full color with a small ten page paper lying on its middle and 10 PAGES up in big amber type, the pages fanning open on the word.',
     'The paper lies on the city it rebuilds, so the document and the place are one picture, and the number is up before the thumb decides.',
     'paper stack', 'fans its pages open', 'pages', 'close', 'hold with breath', 'The pages are the first number.',
     'The top page lifts off and carries the eye down to the city.', 'cut on action', 'In ten pages',
     'medium close', props=[lbl('lbl-pages', 'ten pages', '10 PAGES', 0.0)],
     sound=[snd('paper flutter as the pages fan', round(wt(1, 'pages') + 0.05, 3), 'The pages fanning are the count.', 'paper', -24)])
shot('s1-b', 1, 1.26, 'Shows the stake, a river city where the water is rising.',
     'Overhead, a silty river bend beside a small grid of houses, the river swelling over its low banks.',
     'Permafrost thaw and flooding together, the two threats the paper names, in one label.',
     'river', 'swells over the low bank', 'flood-threatened', 'overhead', 'slow push', 'Toward the streets the water reaches.',
     'The city shrinks into a window frame on the cut.', 'cut', 'a flood-threatened',
     'wide', hold='moving hold on the rising river', props=[lbl('lbl-threat', 'Kuskokwim city', 'PERMAFROST THAW AND FLOODING', round(wt(1, 'Kuskokwim') + 0.25, 3))])
shot('s1-c', 1, 4.41, 'Answers the hook, the city becomes something you play.',
     'The same city pulled back inside a web browser window, a play button pulsing under it.',
     'The browser chrome and a play button say game before the word lands.',
     'browser window', 'closes its frame around the city', 'browser', 'medium', 'pull back', 'Revealing the window the city now lives in.',
     'The play button dims as the world model grid takes over.', 'cut on action', 'becomes a browser game',
     'medium', sound=[snd('soft pop as the browser frame snaps shut', round(wt(1, 'browser') + 0.05, 3), 'The city becoming a game is the hook answer.', 'pop')])
shot('s2-a', 2, 5.67, 'Shows the world model doing its job, rebuilding the city.',
     'A glowing scan box sweeps across a dark grid and house shapes build up behind it out of points.',
     'The rebuild happens in a sweep, block by block, not all at once.',
     'world model', 'sweeps and rebuilds the houses', 'rebuilds', 'close', 'track', 'Following the scan box across the grid.',
     'The last house finishes as a drone crosses the top of frame.', 'cut on action', 'So a world model rebuilds',
     'medium close', chars=[{'cast_id': 'world-model', 'acts_on_words': 'rebuilds', 'verb': 'sweeps the grid and builds houses',
                              'peak_s': round(wt(2, 'rebuilds') + 0.05, 3), 'objective': 'Rebuild the city it was shown.',
                              'obstacle': 'It only has photographs to work from.', 'entrance': 'E1',
                              'entrance_why': 'The model is already at work when the cut lands.'}])
shot('s2-b', 2, 7.56, 'Shows where the model gets the city, photographs from a drone.',
     'A small drone crossing over the river from the side, photo frames dropping from it toward the rooftops.',
     'The photographs fall onto the same rooftops in overlapping frames.',
     'drone', 'drops photo frames on the rooftops', 'drone', 'wide', 'truck', 'Keeping pace with the drone.',
     'The last photo frame lands and breaks into soft color.', 'cut on action', 'from drone imagery',
     'wide')
shot('s2-c', 2, 9.45, 'Shows what a Gaussian splat is, soft colored blobs that add up to a house.',
     'An extreme close view of one roof made of hundreds of soft overlapping colored ellipses that bloom into place.',
     'Up close the house is blobs, not bricks or polygons.',
     'splat cloud', 'blooms into a roof', 'Gaussian', 'insert', 'pull back', 'Backing off until the blobs read as a house.',
     'The blob roof stays as water rises into frame.', 'cut', 'a cloud of Gaussian splats',
     'extreme close')
shot('s3-a', 3, 11.34, 'Shows the obstacle, water passes through the splat city as if it were a ghost.',
     'A side cut of three plain gabled houses drawn in soft splats with dashed outlines, and a bright water line rising from the ground straight up through their walls to the roofs without a ripple.',
     'The houses stay whole and unmoved inside the water, so the picture plainly has no physics, readable with the sound off.',
     'water line', 'rises through the houses without a ripple', 'flood', 'medium', 'hold with breath', 'Letting the wrongness read.',
     'The water freezes mid rise as a second panel slides beside it.', 'cut', "But a picture can't flood",
     'medium')
shot('s3-b', 3, 13.86, 'Shows the fix, the splat picture is coupled to a physics engine.',
     'Two panels side by side, the splat house and a grid of physics particles, a clamp snapping them together.',
     'The physics sits underneath the picture as its own layer of particles.',
     'clamp', 'snaps the two panels together', 'coupled', 'insert', 'push in', 'Toward the joint the voice names.',
     'The joined panel drops into a riverbank cross section.', 'cut on action', 'coupled',
     'close',
     sound=[snd('clamp hit as the panels lock', round(wt(3, 'coupled') + 0.05, 3), 'The coupling is the turn of the story.', 'hit')])
shot('s3-c', 3, 14.49, 'Shows the physics working, the water now pushes the bank and the houses.',
     'A cross section of a riverbank made of particles, the water shoving the bank so it slumps and a house tilts.',
     'Thawed ground gives way under the water, the loss the flood threat means.',
     'riverbank particles', 'slump under the water', 'physics', 'close', 'push in', 'Toward the house that tilts.',
     'The slumped bank settles as four tiles drop over it.', 'cut', 'Material Point Method physics',
     'close', props=[lbl('lbl-mpm', 'Material Point Method', 'MPM PARTICLES', round(wt(3, 'Material') + 0.05, 3))],
     sound=[snd('low rumble as the bank slumps', round(wt(3, 'physics') + 0.05, 3), 'The ground giving way is the stake made physical.', 'rumble')])
shot('s4-a', 4, 17.64, 'Lays out the framework as four parts and lights the first.',
     'Four tiles dropping into a row, each marked with one to four dots, the first tile lighting up.',
     'The first of four tiles lights while the other three wait their turn.',
     'four tiles', 'drop into a row', 'four', 'wide', 'drift', 'Holding the whole row in frame.',
     'The first tile opens out into a viewfinder.', 'cut', 'their four part framework',
     'wide', props=[lbl('lbl-capture', 'capturing the place', 'CAPTURE', round(wt(4, 'starts') + 0.05, 3))])
shot('s4-b', 4, 19.53, 'Shows the first part, capturing the real place.',
     'A camera viewfinder over the riverbank and houses, the shutter flashing and frames stacking in the corner.',
     'Capture means the ground, the houses and the water line all at once.',
     'viewfinder', 'flashes and stacks frames', 'capturing', 'pov', 'hold with breath', 'The viewer looks through the capture.',
     'The stacked frames fold into cards that fly right.', 'cut on action', 'capturing the place',
     'medium')
shot('s4-c', 4, 20.79, 'Shows the second part, knowledge kept under rules.',
     'Small picture cards of river, houses and fish flying into a box, the lid closing and a seal pressing down.',
     'The knowledge goes in only under a seal, so use of it is governed.',
     'seal', 'presses down on the knowledge box', 'governance', 'close', 'push in', 'Toward the seal.',
     'The seal holds as a player reaches into frame.', 'cut', 'then encoding knowledge',
     'close', props=[lbl('lbl-encode', 'encoding knowledge', 'ENCODE', round(wt(4, 'knowledge') + 0.05, 3))],
     sound=[snd('stamp as the seal presses', round(wt(4, 'governance') + 0.05, 3), 'Governance is the seal on the box.', 'stamp')])
shot('s5-a', 5, 23.94, 'Shows the protagonist acting, the player sets the two dials.',
     'The player at a screen showing the city, reaching to two dials marked flood and warming, the needles swinging.',
     'Two separate dials, so flood and warming move on their own.',
     'player', 'reaches and turns the dials', 'sets', 'medium', 'hold with breath', 'The player does the work.',
     'The screen behind her fills the frame on the cut.', 'cut', 'Now a player sets the dials',
     'medium wide', scene='desk',
     chars=[{'cast_id': 'reader', 'acts_on_words': 'sets', 'verb': 'reaches to the flood dial',
             'peak_s': round(wt(5, 'sets') + 0.05, 3), 'objective': 'Find out which places stay reachable.',
             'obstacle': 'Rising water and thaw she can only guess at.', 'entrance': 'E1',
             'entrance_why': 'She is already at the screen when the cut lands.'}],
     props=[lbl('lbl-flood', 'flood', 'FLOOD', round(wt(5, 'flood') + 0.05, 3)),
            lbl('lbl-warm', 'warming', 'WARMING', round(wt(5, 'warming') + 0.05, 3))])
shot('s5-b', 5, 26.46, 'Shows what the dial does to the rebuilt city in the browser.',
     'A browser window with the rebuilt city seen at an angle, water spreading into the low streets as the dial turns.',
     'The scenarios are already computed, so the browser just plays them.',
     'browser city', 'floods its low streets', 'city', 'medium', 'push in', 'Toward the streets going under.',
     'The water stops at the street edge as the player leans in.', 'cut', 'right in a web browser',
     'medium', props=[lbl('lbl-pre', 'web browser', 'PRECOMPUTED SCENARIOS', round(wt(5, 'browser') + 0.05, 3))])
shot('s6-a', 6, 29.61, 'Shows the player reading the result, her question about to be answered.',
     'The player leaning toward the screen, looking at the city.',
     'Her lean says the answer is on the map, not in a number.',
     'player', 'leans in and looks', 'learns', 'close', 'push in', 'Toward her eyeline.',
     'Her eyeline leads down into the overhead map.', 'cut', 'So the player learns',
     'medium close', scene='desk',
     chars=[{'cast_id': 'reader', 'acts_on_words': 'learns', 'verb': 'leans in to the screen',
             'peak_s': round(wt(6, 'learns') + 0.05, 3), 'objective': 'Read which places stay reachable.',
             'obstacle': 'The water keeps moving with the dials.', 'entrance': 'E1',
             'entrance_why': 'She is still at the screen from the last desk shot.'}])
shot('s6-b', 6, 30.87, 'Pays off the game, routes to key destinations go green or red as the water moves.',
     'Overhead, the river city with small destination markers, route lines tracing green to most and one turning red under water, then the water drains and the ten pages settle back onto the city with 10 PAGES up, the first frame again.',
     'One route is cut off while the others hold, the answer the player came for.',
     'routes', 'trace to the destinations and one turns red', 'reachable', 'overhead', 'hold with breath',
     'The answer needs a still eye, then the water settles back.',
     'The pages settle back over the city, the first frame again.', 'hard cut, end', 'key destinations still reachable',
     'wide', hold='payoff, the reachable and cut off routes held still 2.5 seconds from reachable before the loop move',
     props=[lbl('lbl-dest', 'key destinations', None, None),
            lbl('lbl-cut', 'reachable', 'CUT OFF', round(wt(6, 'dials') + 0.05, 3))],
     sound=[snd('chime as the routes resolve', round(wt(6, 'reachable') + 0.05, 3), 'The payoff is the answer to the question.', 'chime', -24)])

# snap every cut onto the track's beat grid (the real-ending cut of the bed sets the grid), keeping
# each cut after the previous shot's peak and at least 0.2 s before its own peak
import os as _os
_MF = f'{ROOT}/out/velocity/{E}/build/music.json'
if _os.path.exists(_MF):
    _m = json.load(open(_MF))
    _beats = _m.get('beats') or []
    _down = set(_m.get('downbeats') or [])
    for i in range(1, len(S)):
        st = S[i]['start_s']
        lo = S[i - 1]['action']['peak_s'] + 0.2
        hi = S[i]['action']['peak_s'] - 0.2
        cands = [bt for bt in _beats if lo <= bt <= hi]
        if S[i]['shot_id'] == 's5-a':   # the player is on screen as the voice names her
            cands = [bt for bt in cands if bt <= wt(5, 'player')] or cands
        if S[i]['shot_id'] == 's4-c':   # a short capture shot, so lengths vary inside every 10 s window
            cands = [bt for bt in cands if bt <= wt(4, 'then')] or cands
        if cands:
            S[i]['start_s'] = min(cands, key=lambda bt: (abs(bt - st) - (0.1 if bt in _down else 0)))
# durations and line grouping (every cut on a whole frame)
for s in S:
    s['start_s'] = round(round(s['start_s'] * 30) / 30, 3)
NUDGE = {'s3-b': 1}   # one frame, so the short shots are under half the longest in every 10 s window
for s in S:
    if s['shot_id'] in NUDGE:
        s['start_s'] = round((round(s['start_s'] * 30) + NUDGE[s['shot_id']]) / 30, 3)
for i, s in enumerate(S):
    end = S[i + 1]['start_s'] if i + 1 < len(S) else LEN
    s['duration_s'] = round(end - s['start_s'], 3)
beats_src = json.load(open(f'{ROOT}/out/velocity/{E}/beats.json'))['beats']
ACC = {1: 'flood-threatened', 2: 'rebuilds', 3: 'coupled', 4: 'capturing', 5: 'sets', 6: 'reachable'}
beats = []
for bi, b in enumerate(beats_src):
    ln = bi + 1
    L = vt['lines'][bi]
    lw = [w for w in words if w['line'] == bi]
    shots = [{k: v for k, v in s.items() if k != 'line'} for s in S if s['line'] == ln]
    beats.append({'beat_id': b['id'], 'summary': b['summary'], 'link_to_next': b.get('link_to_next') or 'END',
                  'lines': [{'line_id': f'l{ln}', 'text': L['text'], 'start_s': LSTART[bi],
                             'end_s': round(max(lw[-1]['end_s'], LSTART[bi] + L['seconds'] - 0.15 + 0.001), 3), 'accent_word': ACC[ln], 'accent_word_s': wt(ln, ACC[ln]),
                             'claim_ids': nar['claims_by_line'][str(ln)], 'shots': shots}]})
plan = {
    'film_id': 'velocity-2026-12-31-2', 'edition': E, 'fps': 30, 'planned_utc': vt['locked_utc'],
    'proposition': 'A ten page paper turns a flood-threatened river city into a browser game where a player checks which places stay reachable.',
    'payoff_frame': beats_src and json.load(open(f'{ROOT}/out/velocity/{E}/beats.json'))['payoff_frame'],
    'hook_question': 'How does a flooding river city become a game?',
    'hook_answered_at_s': S[2]['action']['peak_s'],
    'voice': {'sha256': vt['voice_sha256'], 'timing': 'room/voice_timing.json', 'lead_s': 0.15, 'gap_s': 0.3},
    'stake': {'words': 'flood-threatened', 'on_screen_s': round(wt(1, 'flood-threatened') + 0.05, 3), 'shot_id': 's1-b'},
    'protagonist': {'cast_id': 'reader', 'named_in_line': 'l5', 'objective': 'Find out whether key destinations stay reachable.',
                    'obstacle': 'Flood and warming she can set but not stop.'},
    'cast': [{'cast_id': 'world-model', 'role': 'the model that rebuilds the city', 'named_in_line': 'l2', 'named_words': 'world model'},
             {'cast_id': 'reader', 'role': 'the player', 'named_in_line': 'l5', 'named_words': 'player'}],
    'key_idea_metaphors': {'candidates': ['a paper laid over the city it rebuilds', 'a ghost town water passes through',
                                          'a sealed box for knowledge'], 'chosen': 'a ghost town water passes through'},
    'notes': 'Weighed three pictures for the key idea and chose the ghost town water passes through, because it shows the turn of the story (the picture has no physics) in one image, where the paper and the sealed box only label parts. No town is named or mapped: the city is drawn generic and tagged ILLUSTRATION, and no map is used. The kit tag chip is hidden and V2Film draws ILLUSTRATION at 50 px on every frame, because the kit chip letters measure about 16 px.',
    'beats': beats,
    'music': {'track_id': 'tbd', 'in_at_frame': 0, 'ending': 'The track\'s real ending lands on the last frame.', 'edits_on_downbeats': True},
    'ending': {'last_line_id': 'l6', 'loops_to_frame_0': 'The paper pages settle back over the river city, the first frame again.'},
    'length_s': LEN,
}
old = None
try:
    old = json.load(open(f'{ROOT}/out/velocity/{E}/scene_plan.json'))
except Exception:
    pass
import os
MF = f'{ROOT}/out/velocity/{E}/build/music.json'
if old and old.get('music', {}).get('track_id') not in (None, 'tbd'):
    json.dump(old['music'], open(MF, 'w'), indent=1)
if os.path.exists(MF):
    plan['music'] = json.load(open(MF))
json.dump(plan, open(f'{ROOT}/out/velocity/{E}/scene_plan.json', 'w'), indent=1)

# kit
def ev(prop, act, line, word, occ=1, args=None):
    d = {'prop': prop, 'act': act, 'at': {'line': f'l{line}', 'word': word}}
    if occ > 1:
        d['at']['occurrence'] = occ
    if args:
        d['args'] = args
    return d

film_events = [ev('beat', 'show', 1, 'pages'), ev('beat', 'show', 1, 'flood-threatened'), ev('beat', 'show', 1, 'browser'),
               ev('beat', 'show', 2, 'rebuilds'), ev('beat', 'show', 2, 'drone'), ev('beat', 'show', 2, 'Gaussian'),
               ev('beat', 'show', 3, 'flood'), ev('beat', 'show', 3, 'coupled'), ev('beat', 'show', 3, 'physics'),
               ev('beat', 'show', 4, 'four'), ev('beat', 'show', 4, 'capturing'), ev('beat', 'show', 4, 'governance'),
               ev('beat', 'show', 5, 'city', 1), ev('beat', 'show', 6, 'reachable')]
kit = {
    'scenes': {
        'film': {'set': 'office', 'set_args': {}, 'actors': [],
                 'props': [{'id': 'beat', 'type': 'chip', 'x': -900, 'y': -900, 'args': {'text': ' ', 'fill': '#000000'}}],
                 'events': film_events},
        'desk': {'set': 'office', 'set_args': {},
                 'actors': [{'id': 'p', 'cast': 'reader', 'x': 300, 'facing': 1, 'speaks': False, 'emotion': 'worried'}],
                 'props': [{'id': 'gf', 'type': 'gauge', 'x': 330, 'y': 560, 'args': {'min': 0, 'max': 10, 'value': 8, 'label': 'FLOOD'}},
                           {'id': 'gw', 'type': 'gauge', 'x': 560, 'y': 560, 'args': {'min': 0, 'max': 10, 'value': 7, 'label': 'WARMING'}}],
                 'events': [{'actor': 'p', 'gesture': 'reach', 'at': {'line': 'l5', 'word': 'sets'}, 'target': 'prop:gf.center'},
                            ev('gf', 'swing', 5, 'flood'), ev('gw', 'swing', 5, 'warming'),
                            {'actor': 'p', 'gesture': 'lean', 'at': {'line': 'l6', 'word': 'learns'}}]},
    },
    'shots': {},
    'captions': True, 'tag': '',
    'grade': {'warmth': 0.05, 'vignette': 0.45, 'grain': 0.05, 'bloom': 0.35},
}
for s in S:
    if s['scene'] == 'film':
        kit['shots'][s['shot_id']] = {'scene': 'film', 'component': 'V2Film'}
    else:
        kit['shots'][s['shot_id']] = {'scene': 'desk', 'component': 'V2Film', 'subject': 'actor:p.chest'}
json.dump(kit, open(f'{ROOT}/out/velocity/{E}/kit.json', 'w'), indent=1)
print('shots', len(S), 'len', LEN)
