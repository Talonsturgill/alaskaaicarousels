"""Builds scene_plan.json and kit.json for 2026-12-31-velocity-3 (round 2 story) from room/voice_timing.json."""
import json
from pathlib import Path
ROOT = Path('/home/user/velocity-worktree')
ED = '2026-12-31-velocity-3'
E = ROOT / 'out/velocity' / ED
B = E / 'build2'
vt = json.load(open(ROOT / f'out/{ED}/room/voice_timing.json'))
LENGTH = 27.6
L = vt['lines']


def wt(li, word, occ=1):
    n = 0
    for w in vt['words']:
        if w['line'] == li and w['norm'] == word.lower():
            n += 1
            if n == occ:
                return round(w['start_s'], 3)
    raise SystemExit(f'no word {word} in line {li}')


S = []


def shot(sid, li, start, pw, who, verb, purpose, sees, adds, angle, move, motiv, labels=(), sound=(), caption='',
         chars=(), occ=1, framing=None, hold=None, carry='', transition='cut'):
    S.append(dict(sid=sid, li=li, start=start, pw=pw, occ=occ, who=who, verb=verb, purpose=purpose, sees=sees, adds=adds,
                  angle=angle, move=move, motiv=motiv, labels=list(labels), sound=list(sound), caption=caption,
                  chars=list(chars), framing=framing, hold=hold, carry=carry, transition=transition))


def lab(i, words, text, li, word, occ=1):
    return dict(id=i, carries_words=words, text_on_screen=text, at_s=wt(li, word, occ))


def prop(i, words):
    return dict(id=i, carries_words=words)


def sfx(what, kind, at, why, gain=-26):
    return dict(type='sfx', what=what, kind=kind, at_s=round(at, 3), why=why, gain_db=gain)


def ch(cid, li, word, verb, obj, obs, entrance='E3', why='Already at work when the cut lands, so the shot opens mid action.', occ=1):
    return dict(cast_id=cid, acts_on_words=word, verb=verb, peak_s=wt(li, word, occ), objective=obj, obstacle=obs,
                entrance=entrance, entrance_why=why)


CREW_OBJ = 'Keep the aircraft that carry the cargo fit to fly'
CREW_OBS = 'The same aircraft issue keeps coming back on the brake'
AI_OBJ = 'Find the repeat issue before it comes back again'
AI_OBS = 'It is not given the final say on what it finds'

# line 1: the cargo, and the question
shot('s1', 0, 0.0, 'cargo', 'the cargo box', 'rides up the belt loader and tips into the open hold',
     'Opens on the stake, cargo going aboard, beside a sign-off that waits unsigned.',
     'Dusk on a ramp: a plain white jet with its belly door open, a belt loader carrying cargo boxes up into the hold, and in front a maintenance sign-off sheet on a stand with its FINAL SAY box empty.',
     'The empty FINAL SAY box raises the question before anyone says it: who signs for the aircraft this cargo rides on.',
     'wide', 'slow push in', 'The push follows the box up the belt toward the door.', framing='wide', hold='opening hold while the belt carries boxes up and the question lands',
     labels=[lab('lbl-q', "Alaska and Hawaiian's", 'WHO HAS THE FINAL SAY?', 0, 'hawaiians'), prop('signoff', 'cargo')],
     caption="Alaska and Hawaiian's cargo",
     carry='The box at the top of the belt carries into the close up of the door.', transition='cut on action')
shot('s2', 0, 2.55, 'million', 'the total', 'stamps in over the box rolling into the hold',
     'Puts the exact figure on the cargo itself, one box at the door.',
     'Close on the cargo door: a cargo box tips in off the belt, and 69.7 MILLION POUNDS stamps in large type over the dark hold, with BOTH AIRLINES, TOGETHER under it.',
     'The figure belongs to both carriers together, and the plate under it says so.',
     'close', 'push in', 'The push lands with the stamp.', framing='close',
     labels=[dict(id='lbl-697', carries_words='sixty nine point seven million pounds', text_on_screen='69.7 MILLION POUNDS'),
             dict(id='lbl-both', carries_words="Alaska and Hawaiian's", text_on_screen='BOTH AIRLINES, TOGETHER')],
     sound=[sfx('total stamp', 'hit', wt(0, 'million'), 'The total stamps on the word million.')],
     caption='reached 69.7 million pounds',
     carry='The box in the door carries into the medium on the belly.')
shot('s3', 0, 5.2, 'from', 'the next cargo box', 'tips off the belt into the hold',
     'Lands one more box, then moves the film from the cargo to the aircraft.',
     'Medium on the belly: the next box tips into the hold, then the camera trucks left along the belly toward the wing.',
     'The belt keeps feeding the hold, so this aircraft is about to fly the cargo.',
     'medium', 'truck left', 'The truck follows the belly toward the wing.', framing='medium',
     caption='to, from',
     carry='The truck along the belly carries into the wide of the wing and gear.', transition='cut on action')
shot('s4', 0, 6.45, 'alaska', 'the belly beacon', 'starts flashing red over the main gear',
     'Carries the eye from the cargo hold to the gear and its wheels, the part the story turns on.',
     'Low and wide under the wing: the main gear and engine, snow mountains behind the ramp, and the red belly beacon starts flashing, the same jet at the same dusk.',
     'The snow mountains behind the ramp put the aircraft in Alaska.',
     'wide', 'truck left', 'The truck carries on from the belly to the gear.', framing='wide',
     caption='and within Alaska',
     carry='The main wheel carries, same place in frame, into the hangar.', transition='cut', occ=2)
# line 2: the AI finds the repeat issue
shot('s5', 1, 8.15, 'teams', 'the hangar floodlights', 'snap on over the main wheel',
     'Moves the same wheel into the hangar where the maintenance teams work.',
     'The same wheel, now inside a hangar: rows of floodlights snap on one after another over the gear and the brake behind it.',
     'It is the hangar, a night shift of lights coming on, the place the crews work.',
     'insert', 'push in', 'The push follows the lights in toward the brake.', framing='insert',
     labels=[lab('lbl-hangar', 'maintenance teams', 'IN THE HANGAR', 1, 'airlines')],
     caption='Now maintenance teams at Alaska Airlines',
     carry='The lit brake behind the wheel carries into the close up of the brake.', transition='match cut on the wheel')
shot('s6', 1, 10.4, 'repeat', 'the AI scan', 'sweeps the brake, lights three old write ups on one spot and pins a REPEAT flag',
     'Shows the AI doing its job for three seconds, finding the same issue come back.',
     'Close on the brake stack: a teal scan line sweeps across it, three faded write up tags light on the same spot one after another, a line links them, and a teal REPEAT flag pins onto the brake.',
     'Three earlier write ups on one spot is what repeat means, and the flag goes on the real part.',
     'close', 'slow push in', 'The push follows the scan onto the flagged spot.', framing='close',
     labels=[prop('flag', 'repeat'), lab('lbl-third', 'sooner', 'SAME SPOT, THIRD TIME', 1, 'sooner')],
     sound=[sfx('flag pin beep', 'beep', wt(1, 'repeat'), 'The flag pins on the word repeat.')],
     caption='use AI to find repeat aircraft issues',
     chars=[ch('ai', 1, 'repeat', 'pin the repeat flag on the brake', AI_OBJ, AI_OBS)],
     carry='The REPEAT flag carries into the next shot and rides onto the sign-off sheet.', transition='match cut on the flag')
# line 3: but the AI does not decide
shot('s7', 2, 13.8, 'final', 'the REPEAT flag', 'lifts off the brake and docks on the sign-off sheet above the empty final box',
     'Shows the limit: the flag lands in its own row and the final box stays empty.',
     'Medium: the teal flag lifts off the brake and rides onto the sign-off sheet clipped beside the gear; it docks in the FOUND BY AI row, and the FINAL SAY box under it stays empty.',
     'The sheet has three rows, found, reviewed and final, and the AI fills only the first.',
     'medium', 'tilt up', 'The tilt follows the flag up onto the sheet.', framing='medium',
     labels=[lab('lbl-notdec', 'what it finds', 'FLAGGED, NOT DECIDED', 2, 'finds'), prop('signoff', 'final say')],
     sound=[sfx('flag docks tick', 'tick', wt(2, 'final'), 'The flag docks on the word final.')],
     caption="But the AI doesn't get the final say",
     chars=[ch('ai', 2, 'final', 'dock the flag on the sign-off sheet', AI_OBJ, AI_OBS)],
     carry='The sheet on the gear carries into the wide where the mechanic walks up to it.')
# line 4: employees review
shot('s8', 3, 17.5, 'review', 'the mechanic', 'raises her flashlight onto the flagged brake',
     'Puts the person on the job the AI handed over: checking the real part.',
     'Wide in the hangar: a mechanic in a hi vis jacket, both arms drawn to the shoulder, crouches at the wheel and raises a flashlight onto the flagged brake while holding the sign-off sheet.',
     'She checks the part itself, not the screen, with the light on the spot the flag marked.',
     'wide', 'slow push in', 'The push follows her light to the brake.', framing='wide',
     caption='Instead, employees review',
     chars=[ch('crew', 3, 'review', 'check the flagged brake with the flashlight', CREW_OBJ, CREW_OBS)],
     carry='Her light on the brake carries into the close of her hand on the sheet.', transition='J cut')
shot('s9', 3, 19.1, 'review', 'the mechanic', 'runs her pen from the REPEAT flag down to REVIEWED and ticks it',
     'Shows the review as work by a person: her pen checks the flag, then ticks the row.',
     'Close over her shoulder: her gloved hand, on an arm from her shoulder, holds a pen beside the REPEAT flag on the sheet, then moves down and ticks the REVIEWED row, with the brake soft behind.',
     'The review is a tick by a person under the AI flag, and the source is the airline\'s own review of December 29th.',
     'close', 'rack focus', 'The rack follows her pen from the flag to the REVIEWED row.', framing='close',
     labels=[lab('lbl-src', 'the airline says in its year in review', "THE AIRLINE'S REVIEW, DECEMBER 29TH", 3, 'airline')],
     caption='the airline says in its year in review',
     chars=[ch('crew', 3, 'review', 'tick the REVIEWED row', CREW_OBJ, CREW_OBS, occ=2)], occ=2,
     carry='The sheet with its ticked row carries into the insert of the final box.')
# line 5: people decide
shot('s10', 4, 22.75, 'final', 'the mechanic', 'stamps DECIDED BY CREW into the empty final box',
     'Answers the hook: a person fills the box the AI could not.',
     'Insert on the sign-off sheet: her arm comes down from her shoulder at the frame edge with a rubber stamp and presses an opaque red DECIDED BY CREW mark into the FINAL SAY box, under the teal flag.',
     'The AI flag stays on the sheet above the stamp: it found the issue, a person decided it.',
     'insert', 'hold', 'The hold keeps the box still for the stamp.', framing='insert',
     labels=[prop('stamp', 'final decisions')],
     sound=[sfx('decision stamp', 'stamp', wt(4, 'final'), 'The stamp lands on the word final.')],
     caption='People still make the final decisions',
     chars=[ch('crew', 4, 'final', 'stamp the final box', CREW_OBJ, CREW_OBS, entrance='E1',
               why='Her arm reaches in from the shoulder at the frame edge, so the stamp is seen arriving.')],
     carry='The stamped sheet carries into the wide back on the ramp.', transition='cut on the sheet')
shot('s11', 4, 25.0, 'issues', 'the next cargo box', 'tips into the hold beside the signed sheet',
     'Holds the answer beside the cargo it protects and settles into the opening frame.',
     'Back to the opening wide at dusk: the jet, the belt loader and its cargo boxes, and the sign-off sheet on its stand now carrying the red DECIDED BY CREW stamp.',
     'The same opening picture, now signed, closes the loop on the question.',
     'wide', 'hold', 'The hold keeps the answer still for the payoff.', framing='wide',
     labels=[prop('signoff', 'those aircraft issues')],
     caption='on those aircraft issues',
     hold='payoff hold: 2.6 s still on the signed sheet beside the cargo, no camera move',
     carry='The belt, boxes and sheet settle into frame 0.')

ST = json.load(open(B / 'starts.json')) if (B / 'starts.json').exists() else {}
for s_ in S:
    if s_['sid'] in ST:
        s_['start'] = ST[s_['sid']]

links = ['BUT', 'BUT', 'BUT', 'BUT', 'END']
ACC = ['million', 'repeat', 'final', 'review', 'final']
CL = [['C08'], ['C04', 'C05'], ['C05'], ['C01', 'C05'], ['C05']]
bm = json.load(open(E / 'beats.json'))
beats = []
for i, l in enumerate(L):
    lo = []
    for s in [s for s in S if s['li'] == i]:
        idx = S.index(s)
        end = S[idx + 1]['start'] if idx + 1 < len(S) else LENGTH
        pk = wt(i, s['pw'], s['occ'])
        sh = {'shot_id': s['sid'], 'start_s': round(s['start'], 3), 'duration_s': round(end - s['start'], 3),
              'purpose': s['purpose'], 'what_the_viewer_sees': s['sees'], 'what_it_adds_beyond_the_words': s['adds'],
              'action': {'who': s['who'], 'verb': s['verb'], 'peak_s': pk, 'peak_word': s['pw']},
              'characters': s['chars'], 'props_and_labels': s['labels'],
              'camera': {'angle': s['angle'], 'move': s['move'], 'motivated_by': s['motiv'], 'easing': 'standard'},
              'carry_into_next_cut': s['carry'], 'transition': s['transition'], 'sound': s['sound'],
              'caption_chunk': s['caption'], 'scene': 'crew'}
        if s['framing']:
            sh['framing'] = s['framing']
        if s['hold']:
            sh['hold'] = s['hold']
        lo.append(sh)
    line = {'line_id': f'l{i+1}', 'text': l['text'], 'start_s': l['start_s'], 'end_s': l['end_s'],
            'accent_word': ACC[i], 'accent_word_s': wt(i, ACC[i]), 'claim_ids': CL[i], 'shots': lo}
    beats.append({'beat_id': f'b{i+1}', 'summary': bm['beats'][i]['summary'], 'link_to_next': links[i] if i < len(L) - 1 else 'END', 'lines': [line]})

pp = E / 'scene_plan.json'
old = json.load(open(pp)).get('music', {}) if pp.exists() else {}
plan = {
    'film_id': ED, 'edition': ED, 'fps': 30, 'kit': str(B / 'kit.json'),
    'proposition': "Alaska Airlines' maintenance teams now use AI to find repeat aircraft issues sooner, and the airline says employees review the results and make the final decisions.",
    'payoff_frame': bm['payoff_frame'],
    'hook_question': bm['hook_question'],
    'hook_answered_at_s': wt(4, 'final'),
    'voice': {'sha256': vt['voice_sha256'], 'timing': str(ROOT / f'out/{ED}/room/voice_timing.json'), 'lead_s': 0.15, 'gap_s': 0.3},
    'stake': {'words': 'cargo', 'on_screen_s': 0.0, 'shot_id': 's1'},
    'protagonist': {'cast_id': 'crew', 'named_in_line': 'l2', 'objective': CREW_OBJ, 'obstacle': CREW_OBS},
    'cast': [{'cast_id': 'crew', 'role': 'the maintenance mechanic, one of the employees who review and decide', 'named_in_line': 'l2', 'named_words': 'maintenance teams'},
             {'cast_id': 'ai', 'role': 'the maintenance AI, drawn as a teal scan and flag', 'named_in_line': 'l2', 'named_words': 'AI'}],
    'beats': beats,
    'music': old or {'track_id': 'tbd', 'in_at_frame': 0, 'ending': "The track's real ending lands on the last frame.", 'edits_on_downbeats': False},
    'ending': {'last_line_id': 'l5', 'loops_to_frame_0': 'The wide settles on the same jet, belt loader, cargo boxes and sign-off sheet as frame 0, with the sheet now stamped.'},
    'length_s': LENGTH,
    'key_idea_metaphors': bm['key_idea_metaphors'],
    'notes': 'Key idea weighed three pictures (beats.json key_idea_metaphors): A the object chain cargo to aircraft to part to AI flag to a mechanic who decides, B a two-key console, C a workbench clock. Picked A for the reason written there.',
}
json.dump(plan, open(pp, 'w'), indent=1)

props, events = [], []
for s in S:
    props.append({'id': 'e' + s['sid'], 'type': 'chip', 'x': -400, 'y': -400, 'args': {'text': ' '}})
    at = {'line': f"l{s['li']+1}", 'word': s['pw']}
    at['occurrence'] = s['occ']
    events.append({'prop': 'e' + s['sid'], 'act': 'show', 'at': at})
kit = {'scenes': {'crew': {'set': 'office', 'set_args': {}, 'actors': [], 'props': props, 'events': events}},
       'shots': {s['sid']: {'scene': 'crew', 'component': 'V3Crew'} for s in S},
       'captions': True, 'tag': 'ILLUSTRATION', 'grade': {'warmth': 0.04, 'vignette': 0.35, 'grain': 0.04, 'bloom': 0.3}}
json.dump(kit, open(B / 'kit.json', 'w'), indent=1)
print('ok', len(S), 'shots')
