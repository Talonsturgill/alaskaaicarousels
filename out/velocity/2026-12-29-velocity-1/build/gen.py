import json, sys
E = '2026-12-29-velocity-1'
R = '/home/user/velocity-worktree'
VT = json.load(open(f'{R}/out/{E}/room/voice_timing.json'))
W = VT['words']
LINES = VT['lines']
def wt(li, word, occ=1):
    n = 0
    for w in W:
        if w['line'] == li and w['w'].strip('.,').lower() == word.lower():
            n += 1
            if n == occ: return round(w['start_s'], 2)
    raise KeyError(word)
L = len(LINES); LEN = VT['length_s']
FT = json.load(open(f'{R}/out/velocity/{E}/build/film.json'))['timing']['lines']
def mt(li, word, occ=1):
    n = 0
    for w in FT[li]['words']:
        if w['w'].strip('.,').lower() == word.lower():
            n += 1
            if n == occ: return round(w['s'], 2)
    raise KeyError(word)
# shot table: id, line index, start, angle, framing, component, purpose, sees, adds, action(who, verb, peak_word, line, occ),
# characters [(cast, verb, word, entrance, why)], labels [(id, carries, text, at_word|None, at_s_off)], sound [(kind, what, word, why)], hold
cuts = json.load(open(f'{R}/out/velocity/{E}/build/cuts.json')) if __import__('os').path.exists(f'{R}/out/velocity/{E}/build/cuts.json') else None
S = [
 dict(id='s1a', li=0, start=0.0, angle='wide', framing='wide', comp='V1Table',
      purpose='open on the model grid going dark so the stake is a blackout from the first second',
      sees='a planner behind a long table holds a power block while a long thin chain of lit bulbs runs across it to small houses on its spurs, and one stretch blinks out with the windows of its two houses',
      adds='the model is a physical long thin chain on a table and when a stretch fails the houses at its end lose their lights, so the stake is people in the dark',
      action=('a stretch of the model grid', 'blinks out red then dark', 'blackout', 0, 1),
      chars=[('planner', 'turns to the dark stretch', 'blackout', 'E1', 'he is already mid task at his table when the film opens', 0.25)],
      labels=[('grid_label', 'Railbelt', 'MODEL GRID BASED ON THE RAILBELT, 1,102 BUSES', ('Railbelt', 0, 1)), ('table_grid', 'model', None, None)],
      sound=[('hit', 'a low thump as the stretch of bulbs blinks out', ('blackout', 0, 1), 'the outage is the stake and it lands on its word', 0.0)],
      move='slow push in', motivated='the planner leans toward the failed stretch', hold='moving hold while the stretch goes dark and the label lands', caption='One blackout model based on the Railbelt'),
 dict(id='s1b', li=0, start=3.0, angle='close', framing='close', comp='V1Hand',
      purpose='show the planner acting, setting new power down on one bus and the lights holding',
      sees='the planner leans in from behind the table and sets a small solar and wind block on a dark bulb, the bulbs and two houses beside it come back on and a red blackout risk bar shortens',
      adds='new generation is a block placed at one bus and the blackout risk bar shrinks with it',
      action=('the planner', 'sets a power block on one bus', 'add', 0, 1),
      chars=[('planner', 'sets the block down', 'add', 'E3', 'a hard cut into a closer framing while he is already reaching across the table', 0.0)],
      labels=[('risk_bar', 'shifts', 'BLACKOUT RISK', ('shifts', 0, 1))],
      sound=[('pop', 'a click as the block seats on the bus', ('add', 0, 1), 'the placement is the act that changes the grid', 0.0)],
      move='hold', motivated='the hand carries the motion', caption='finds where you add power shifts'),
 dict(id='s1c', li=0, start=5.45, angle='insert', framing='insert', comp='V1Bars',
      purpose='answer the hook with the size of the difference between two sites',
      sees='the planner notebook with two teal bars for two sites where the second bar runs out to nearly three times the first, no hand on the page',
      adds='the comparison is one site against another on the same notebook page and the gap in length is visible',
      action=('the second site bar', 'runs out and locks as NEARLY THREEFOLD stamps beside it', 'threefold', 0, 1),
      chars=[],
      labels=[('threefold_label', 'threefold', 'NEARLY THREEFOLD', None), ('bars', 'risk', 'DROP IN BLACKOUT RISK', None)],
      sound=[], move='hold', motivated='the bar is the only thing moving', caption='the drop in risk nearly threefold'),
 dict(id='s2', li=1, start=7.6, angle='overhead', framing='overhead', comp='V1Over',
      purpose='turn the story to every site helping by showing blocks set down all along the grid',
      sees='straight down on the table the planner, his head and shoulders at the bottom of frame, reaches across and sets blocks at site after site along the chain and green arrows point down at each one',
      adds='the sites spread along the whole chain and spurs and each block carries a falling risk arrow',
      action=('the planner', 'sets block after block along the chain', 'tried', 1, 1),
      chars=[('planner', 'places blocks along the chain', 'tried', 'E3', 'cut on the action of the next placement', 0.0)],
      labels=[('risk_arrows', 'cut', None, ('cut', 1, 1)), ('model_scope', 'blackout', 'ON THE MODEL GRID', ('blackout', 1, 1))],
      sound=[], move='hold', motivated='the hand moves along the chain', hold='moving hold while block after block lands and the arrows turn down', caption='Yet every site they tried cut the risk'),
 dict(id='s3a', li=2, start=12.0, angle='medium', framing='medium', comp='V1Guess',
      purpose='introduce the machine learning model as a forecaster guessing whether one outage spreads',
      sees='a boxy machine learning model powers on with its test board on machine, holds up a SPREADS card beside a small test network where one line trips and red runs through it',
      adds='the model makes its guess before the failure plays out on a generic test network with no grid named',
      action=('one test line', 'trips and red runs through the network', 'spread', 2, 1),
      chars=[('ml_model', 'holds up its guess card', 'guesses', 'E3', 'a hard cut on when as its lens and board switch on, the guess card rising on guesses', 0.0)],
      labels=[('line_out', 'outages', 'ONE LINE OUT', ('outages', 2, 1))],
      sound=[('hit', 'a crackle thump as the test line trips', ('outages', 2, 1), 'the trip is the failure the model must guess about', 0.0)],
      move='hold', motivated='the failure moves across the board', caption='machine learning guesses what spreads'),
 dict(id='s3b', li=2, start=15.4, angle='close', framing='close', comp='V1Shrug', tr='cut on action',
      purpose='show the model unable to choose between spreads and stays',
      sees='close on the model weighing a SPREADS card against a STAYS card and shrugging',
      adds='the model holds both answers at once and its lens dims when it shrugs',
      action=('the model', 'shrugs with both cards up', 'chance', 2, 1),
      chars=[('ml_model', 'shrugs', 'chance', 'E3', 'cut into the close on the weighing gesture', 0.0)],
      labels=[('guess_cards', 'better', None, None)],
      sound=[], move='hold', motivated='the cards trade places', caption='only a bit better than chance'),
 dict(id='s4', li=3, start=17.45, angle='insert', framing='insert', comp='V1Score',
      purpose='put the five methods on the score scale right beside chance',
      sees='a prediction score ruler runs from chance at 0.5 to 1.0 marked PERFECT, five small method robots drop onto it and pile up together over 0.61 then a chance post rises at 0.5',
      adds='the AUROC scale itself with the five methods piled in one spot just past the chance post',
      action=('five method markers', 'drop and land together on the ruler', 'land', 3, 1),
      chars=[],
      labels=[('score_061', 'six', '0.61', ('six', 3, 1)), ('chance_post', 'chance', 'CHANCE 0.5', ('chance', 3, 1)), ('ruler', 'methods', 'PREDICTION SCORE, AUROC', None), ('ruler_end', 'point', '1.0 PERFECT', None)],
      sound=[('drop', 'a falling tone as the five markers hit the ruler', ('land', 3, 1), 'the markers landing together is the cluster', 0.0)],
      move='hold', motivated='the markers carry the motion', hold='moving hold on the ruler as the pile, 0.61 and chance land in turn', caption='Five methods all land near point six one'),
 dict(id='s5a', li=4, start=22.4, angle='wide', framing='wide', comp='V1Mesh', tr='cut on action',
      purpose='set a separate grid down so the next number never sits on the Railbelt model',
      sees='the planner slides a second dark card across his table with his hand and a violet meshed web lights under a SEPARATE 800-BUS GRID header',
      adds='a different meshed web on its own card with its own bus count',
      action=('the planner', 'sets the separate grid card down', 'separate', 4, 1),
      chars=[('planner', 'slides the card into place', 'separate', 'E1', 'he is already sliding the card when the cut lands under Still', 0.0)],
      labels=[('mesh_header', 'grid', 'SEPARATE 800-BUS GRID', ('grid', 4, 1))],
      sound=[('paper', 'a paper slide as the card lands on the table', ('separate', 4, 1), 'the card landing sets the new grid apart', 0.0)], move='hold', motivated='the card slides into frame', caption='Still, on a separate grid,'),
 dict(id='s5b', li=4, start=24.6, angle='medium', framing='medium', comp='V1Mesh',
      purpose='show the graph model reading the separate mesh and scoring how bad an outage gets',
      sees='a violet graph model points at the meshed card as its nodes light in a sweep and one red outage swells then 0.94 lands on the card',
      adds='the cost is drawn as the size of one red patch and the score sits on the separate card only',
      action=('one outage on the mesh', 'swells to its cost', 'bad', 4, 1),
      chars=[('graph_model', 'reaches out and reads the mesh', 'learned', 'E1', 'the graph model is already standing at the separate card when the cut lands', 0.0)],
      labels=[('score_094', 'nine', '0.94', ('nine', 4, 1))],
      sound=[],
      move='hold', motivated='the sweep of lit nodes carries the eye', hold='moving hold on the separate card until 0.94 lands', caption='a graph model learned how bad it gets'),
 dict(id='s6', li=5, start=29.35, angle='wide', framing='wide', comp='V1Table', tr='match cut',
      purpose='return to the table so the results read as early and the film loops',
      sees='back at the long table the planner holds a fresh block over the lit chain while the authors hand, in a grey sleeve, presses a rubber stamp and lifts it to show PRELIMINARY on the conference paper card',
      adds='the results card names a conference paper posted December 27th and the stamp marks it preliminary',
      action=('the authors hand', 'stamps the paper card PRELIMINARY', 'early', 5, 1),
      chars=[('planner', 'lifts the fresh block to test next', 'test', 'E1', 'he never left his table', 0.0), ('authors', 'press the PRELIMINARY stamp onto their paper card', 'early', 'E1', 'their hand is already over the card holding the stamp when the shot opens', 0.0)],
      labels=[('table_grid', 'test', None, None), ('paper_card', 'results', 'CONFERENCE PAPER, POSTED DECEMBER 27TH', None), ('stamp', 'early', 'PRELIMINARY', None)],
      sound=[('stamp', 'a stamp thump with a paper slap', ('early', 5, 1), 'the stamp is the honest limit on every result', 0.0)],
      move='hold', motivated='the stamp carries the motion', caption='call these early results', hold='payoff hold on the stamped card, then the card leaves before the credit and the lit grid holds into the loop'),
]
if cuts:
    for s in S: s['start'] = cuts.get(s['id'], s['start'])
PLEN = 35.0
ends = [S[i + 1]['start'] for i in range(len(S) - 1)] + [PLEN]
claims = [["C05", "C06"], ["C05", "C06"], ["C08", "C09", "C14"], ["C09", "C14"], ["C10"], ["C12"]]
accent = [('nearly', 1), ('tried', 1), ('chance', 1), ('land', 1), ('separate', 1), ('early', 1)]
lines = []
for li, ln in enumerate(LINES):
    lw = [w for w in W if w['line'] == li]
    lines.append(dict(line_id=f'l{li+1}', text=ln['text'], start_s=round(lw[0]['start_s'], 3), end_s=round(lw[-1]['end_s'], 3),
                      accent_word=accent[li][0], accent_word_s=wt(li, *accent[li]), claim_ids=claims[li], shots=[]))
kit_shots = {}
OBJ = {'planner': ('find where new power lowers blackout risk most', 'the drop in risk changes nearly threefold from site to site'),
       'ml_model': ('tell before an outage whether the failure will spread', 'whether a failure spreads is close to unpredictable, five methods near 0.61'),
       'graph_model': ('learn how much an outage will cost on a separate meshed grid', 'it has only the grid state before the outage to go on'),
       'authors': ('report what their model work found', 'the results are early and need testing')}
for i, s in enumerate(S):
    st = round(s['start'], 3); du = round(ends[i] - st, 3)
    who, verb, pw, pl, po = s['action']
    pk = mt(pl, pw, po)
    chars = []
    for (cid, v, word, ent, why, off) in s['chars']:
        c = dict(cast_id=cid, acts_on_words=word, verb=v, peak_s=mt(s['li'], word), objective=OBJ[cid][0], obstacle=OBJ[cid][1], entrance=ent, entrance_why=why)
        chars.append(c)
    props = []
    for lab in s['labels']:
        pid, carries, text = lab[0], lab[1], lab[2]
        p = dict(id=pid, carries_words=carries)
        if text: p['text_on_screen'] = text
        if len(lab) > 3 and lab[3]:
            p['at_s'] = mt(lab[3][1], lab[3][0], lab[3][2])
        elif len(lab) > 4:
            p['at_s'] = lab[4]
        props.append(p)
    sound = []
    for (kind, what, wd, why, off) in s['sound']:
        sound.append(dict(type='sfx', kind=kind, what=what, at_s=mt(wd[1], wd[0], wd[2]), why=why, gain_db=-27))
    shot = dict(shot_id=s['id'], start_s=st, duration_s=du, purpose=s['purpose'], what_the_viewer_sees=s['sees'],
                what_it_adds_beyond_the_words=s['adds'], action=dict(who=who, verb=verb, peak_s=pk, peak_word=pw),
                characters=chars, props_and_labels=props,
                camera=dict(angle=s['angle'], move=s['move'], motivated_by=s['motivated'], easing='ease in out'),
                carry_into_next_cut='the model grid and the planner table' if s['id'] in ('s6', 's1a') else 'the eye stays on the moving part',
                transition=s.get('tr','cut'), sound=sound, caption_chunk=s['caption'], framing=s['framing'], scene='studio')
    if s.get('hold'): shot['hold'] = s['hold']
    lines[s['li']]['shots'].append(shot)
    ev_word = pw if pl == s['li'] else pw
    kit_shots[s['id']] = dict(scene='studio', component=s['comp'], angle=s['angle'] if s['angle'] in ('overhead',) else None,
                              events=[dict(prop='anchor', act='show', at=dict(line=f'l{pl+1}', word=pw, **({'occurrence': po} if po > 1 else {})))])
    if kit_shots[s['id']]['angle'] is None: del kit_shots[s['id']]['angle']
beats_def = [('B1', [0], 'In a grid model based on the Alaska Railbelt, one site\'s blackout benefit can be nearly threefold another\'s.', 'BUT'),
             ('B2', [1], 'Yet every candidate site on that model grid still lowers blackout risk.', 'BUT'),
             ('B3', [2, 3], 'But for machine learning, whether a single failure spreads is close to unpredictable, with five methods near 0.61 where 0.5 is chance.', 'BUT'),
             ('B4', [4], 'Still, what a failure costs is more learnable, reaching 0.94 on a separate 800-bus grid.', 'BUT'),
             ('B5', [5], 'But the authors call these results preliminary, a reason to test graph models next.', 'END')]
beats = [dict(beat_id=b, summary=sm, link_to_next=lk, lines=[lines[i] for i in ls]) for (b, ls, sm, lk) in beats_def]
old = {}
try:
    old = json.load(open(f'{R}/out/velocity/{E}/build/scene_plan.json')).get('music', {})
except Exception:
    pass
plan = dict(film_id=f'{E}-film', edition=E, fps=30,
            proposition='In a blackout model based on the Alaska Railbelt, where new power connects shifts the drop in risk nearly threefold, while machine learning can barely tell which outages will spread.',
            payoff_frame='Back at the planner table the model grid and its houses are lit, the authors hand stamps the conference paper card PRELIMINARY, and the frame settles into frame 0 for the loop.',
            hook_question='Does it change anything where new power plugs into the grid?',
            hook_answered_at_s=mt(0, 'threefold'),
            voice=dict(sha256=VT['voice_sha256'], timing='voice_timing.json', lead_s=VT['lead_s'], gap_s=VT['gap_s']),
            stake=dict(words='blackout', on_screen_s=mt(0, 'blackout'), shot_id='s1a'),
            protagonist=dict(cast_id='planner', named_in_line='l1', objective='find where new power lowers blackout risk most', obstacle='the drop in risk changes nearly threefold from site to site and outages are hard to forecast'),
            cast=[dict(cast_id='planner', role='the grid planner at the model table who sets new power, and each grid he tests, down on his table', named_in_line='l1', named_words='you'),
                  dict(cast_id='ml_model', role='the machine learning forecaster', named_in_line='l3', named_words='machine learning'),
                  dict(cast_id='graph_model', role='the graph model on the separate grid', named_in_line='l5', named_words='graph model'),
                  dict(cast_id='authors', role='the paper authors, seen as one hand that stamps their own results preliminary', named_in_line='l6', named_words='the authors')],
            beats=beats,
            music=old or dict(track_id='tbd', in_at_frame=0, ending='The track\'s real ending lands on the last frame.', edits_on_downbeats=True, real_ending=True),
            ending=dict(last_line_id='l6', loops_to_frame_0='the planner holds a fresh block over the lit model grid on the table exactly as in frame 0'),
            length_s=PLEN,
            key_idea_metaphors={'candidates': ['a planner setting power blocks on a long thin model grid on a table', 'a forecaster holding up a guess card before an outage plays out', 'a score ruler with chance at one end'], 'chosen': 'the planner table with the forecaster as its second character'},
            notes='Weighed three pictures for the key idea. Every number on screen is spoken or in the signed claims. 0.94 sits only on its own card marked SEPARATE 800-BUS GRID. The 0.61 beat shows a generic test network and the score ruler and carries no Railbelt label. Sites on the table are illustrative and never counted. No map is drawn.')
json.dump(plan, open(f'{R}/out/velocity/{E}/build/scene_plan.json', 'w'), indent=1)
kit = dict(scenes=dict(studio=dict(set='office', set_args={}, actors=[], props=[dict(id='anchor', type='chip', x=-400, y=-400, args=dict(text='.', fill='#000000'))], events=[])),
           shots=kit_shots, captions=True, tag='', grade=dict(warmth=0.04, vignette=0.4, grain=0.04, bloom=0.4))
json.dump(kit, open(f'{R}/out/velocity/{E}/build/kit.json', 'w'), indent=1)
print('ok', len(S), 'shots', [(s['id'], s['start']) for s in S])
