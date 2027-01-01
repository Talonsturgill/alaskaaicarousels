"""Builds scene_plan.json and kit.json for 2026-12-31-velocity-3 from room/voice_timing.json."""
import json
from pathlib import Path
ROOT = Path('/home/user/velocity-worktree')
ED = '2026-12-31-velocity-3'
E = ROOT / 'out/velocity' / ED
B = E / 'build'
vt = json.load(open(ROOT / f'out/{ED}/room/voice_timing.json'))
LENGTH = 31.5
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


def sfx(what, kind, at, why, gain=-26):
    return dict(type='sfx', what=what, kind=kind, at_s=round(at, 3), why=why, gain_db=gain)


def ch(cid, li, word, verb, obj, obs, entrance='E3', why='Already at work when the cut lands, so the shot opens mid action.', occ=1):
    return dict(cast_id=cid, acts_on_words=word, verb=verb, peak_s=wt(li, word, occ), objective=obj, obstacle=obs,
                entrance=entrance, entrance_why=why)


AIR_OBJ = 'Get guests, freight and flights through with fewer repeat problems'
AIR_OBS = 'Questions and aircraft faults keep coming back'

# line 1: chat
shot('s1', 0, 0.0, 'half', 'the resolved meter', 'fills to just under its halfway mark',
     'Opens on the chat itself so nearly half is a level the viewer watches rise.',
     'A tablet with a web chat open; guest question bubbles scroll up the screen and a meter along the top fills to just short of its HALF tick.',
     'The fill stops short of the tick, which is what nearly means, and the figure is the airline\'s own.',
     'medium', 'slow push in', 'The push follows the meter toward its halfway tick.', framing='medium',
     labels=[lab('lbl-fig', 'guest questions', "THE AIRLINE'S FIGURE", 0, 'questions')],
     sound=[sfx('meter settles pop', 'pop', wt(0, 'half'), 'The meter lands on the word half.')],
     caption='Nearly half of guest questions in Alaska',
     carry='The top question bubble carries into the close up of one chat.')
shot('s2', 0, 2.35, 'resolved', 'the chat assistant', 'answers a guest and stamps the question resolved',
     'Shows what resolved means: one guest question answered inside the chat.',
     'Close on one chat: a guest asks to change a flight, the assistant replies with the options, and a green check stamps RESOLVED on the thread.',
     'The chat belongs to both carriers, Alaska and Hawaiian, named in the header.',
     'insert', 'push in', 'The push follows the reply down to the check.', framing='insert',
     labels=[lab('lbl-both', "Alaska and Hawaiian's", 'ALASKA AND HAWAIIAN', 0, 'hawaiians'),
             lab('lbl-web', 'web chat', 'WEB CHAT', 0, 'web')],
     sound=[sfx('resolved check tick', 'tick', wt(0, 'resolved'), 'The check stamps on the word resolved.')],
     caption="and Hawaiian's web chat got resolved",
     chars=[ch('airline', 0, 'resolved', 'answer the guest in the chat', AIR_OBJ, AIR_OBS)],
     carry='The check mark carries into the highlighter on the review page.', transition='match cut on the bubble')
shot('s3', 0, 4.84, 'says', 'the highlighter', 'sweeps under the airline\'s own sentence',
     'Puts the figure on its source, the airline\'s year in review, so it reads as a claim.',
     'A newsroom page headed YEAR IN REVIEW; a yellow highlighter sweeps under the printed sentence about the web chat, and the dateline reads December 29th.',
     'The exact wording on the page says inquiries, and the date shows the review is two days old.',
     'close', 'tilt down', 'The tilt follows the highlighter along the sentence.', framing='close',
     caption='the airline says',
     carry='The highlighted line slides into the cargo belt.', transition='cut')
# line 2: cargo
shot('s4', 1, 5.93, 'moved', 'the two cargo belts', 'surge forward and merge into one',
     'Makes the two airlines one shipper before the number lands.',
     'Two conveyor belts of plain cargo crates, one plate reading ALASKA and one HAWAIIAN, speed up and feed into a single belt.',
     'The cargo figure belongs to both carriers together, so the belts merge before it is counted.',
     'wide', 'truck right', 'The truck follows the crates to the merge.', framing='wide',
     labels=[lab('lbl-belts', 'two airlines', 'ALASKA / HAWAIIAN', 1, 'airlines')],
     caption='The two airlines moved',
     chars=[ch('airline', 1, 'moved', 'push the freight onto one belt', AIR_OBJ, AIR_OBS)],
     carry='The merged crates stack into the pile behind the number.', transition='J cut')
shot('s5', 1, 7.75, 'pounds', 'the crate pile', 'thuds down to the floor behind the total',
     'Gives the number its weight as a pile of crates, then stamps the exact figure.',
     'Crates stack into a tall pile, then 69.7 MILLION POUNDS stamps in large type in front of it and holds.',
     'The pile is both airlines\' freight together, and the plate under it says so.',
     'close', 'push in', 'The push lands with the stamp.', framing='close',
     labels=[lab('lbl-697', 'sixty nine point seven million pounds', '69.7 MILLION POUNDS', 1, 'million'),
             lab('lbl-both2', 'cargo', 'BOTH AIRLINES, TOGETHER', 1, 'cargo')],
     sound=[sfx('total stamp', 'stamp', wt(1, 'million'), 'The total stamps on the word million.')],
     caption='69.7 million pounds of cargo',
     carry='The crates lift off as freight arrows over the map.', transition='cut on action')
shot('s6', 1, 10.15, 'within', 'the freight arrows', 'fly into, out of and across Alaska',
     'Shows the three directions the cargo went, on a true map of the state.',
     'Overhead map of Alaska; one amber arrow flies in from the south, one flies out to the east, and three short arrows link towns inside the state.',
     'The arrows between towns inside the state are freight that never leaves Alaska, drawn as illustrative routes.',
     'overhead', 'slow push in', 'The push follows the arrows inland.', framing='overhead',
     labels=[lab('lbl-routes', 'within Alaska', 'ILLUSTRATIVE ROUTES', 1, 'alaska')],
     caption='to, from and within Alaska',
     carry='The arrow heads turn into the calendar light.', transition='match cut on the arrows')
# line 3: pilots
shot('s7', 2, 12.83, 'pilots', 'the calendar light', 'runs from July along to December',
     'Dates the route tool so the viewer knows it has run for months.',
     'Twelve month cards in two rows; JUL lights amber, then the light runs along AUG to DEC.',
     'Six months of the year sit lit, from July to the review in December.',
     'insert', 'track right', 'The track follows the light along the months.', framing='insert',
     labels=[lab('lbl-jul', 'July', 'JUL', 2, 'july')],
     caption='And since July',
     carry='The lit DEC card becomes the glow of the cockpit window.', transition='J cut')
shot('s8', 2, 14.25, 'fly', 'the pilot', 'eases the throttles forward, then taps the iPad',
     'Puts the pilots in their seat doing the job the tool supports.',
     'Side view inside a cockpit: a pilot in a headset eases the throttles forward as cloud streams past the window, then taps the iPad mounted by the window.',
     'The iPad is the pilot\'s own flight bag, clipped beside the window.',
     'medium', 'push in', 'The push follows the pilot\'s hand to the iPad.', framing='medium',
     caption='the pilots who fly for Alaska Airlines',
     chars=[ch('pilots', 2, 'fly', 'ease the throttles forward', 'Fly the route that suits the day', 'Weather moves across the planned line')],
     carry='The iPad glow fills the next frame.', transition='cut on action')
shot('s9', 2, 16.55, 'route', 'the route intelligence', 'redraws the route around a storm cell',
     'Shows the AI doing its job on the iPad: it redraws a route around weather.',
     'Close on the iPad: a straight planned route, a storm cell drifting onto it, a scan ring pulsing, then a new teal route curving around the storm.',
     'The airline says the tool supports operations and fuel efficiency, shown on screen with no savings number.',
     'insert', 'push in', 'The push follows the new route as it draws.', framing='insert',
     labels=[lab('lbl-fuel', 'on their iPads', 'SUPPORTS OPERATIONS AND FUEL EFFICIENCY', 2, 'on')],
     caption='AI powered route intelligence',
     chars=[ch('airline', 2, 'route', 'redraw the route around the storm', AIR_OBJ, AIR_OBS)],
     carry='The teal route line carries into the hangar floor line.', transition='cut')
# line 4: maintenance
shot('s10', 3, 20.07, 'maintain', 'the mechanic', 'turns a wrench inside the engine cowling',
     'Puts the maintenance crews at the aircraft before the AI helps them.',
     'A hangar at night: an unmarked gray engine with its fan turning slowly, a mechanic in a cap and vest turning a wrench under a work light.',
     'The engine is bare metal with no markings, one of many the crews keep flying.',
     'wide', 'slow push in', 'The push closes on the mechanic\'s hands.', framing='wide',
     caption='And the crews who maintain',
     chars=[ch('crews', 3, 'maintain', 'turn the wrench on the engine', 'Keep every aircraft flying', 'The same fault can come back')],
     carry='The work light sweeps into the log scan.', transition='J cut')
shot('s11', 3, 21.56, 'repeat', 'the maintenance AI', 'scans the log and links the rows that repeat',
     'Shows the AI doing its job: reading the log and finding the fault that keeps coming back.',
     'A maintenance log on screen; a teal scan bar sweeps down the rows and three rows with the same part icon light amber and link.',
     'The linked rows are the same part written up on different days.',
     'insert', 'tilt down', 'The tilt follows the scan bar down the log.', framing='insert',
     labels=[lab('lbl-log', 'use AI', 'MAINTENANCE LOG', 3, 'use')],
     sound=[sfx('match beep', 'beep', wt(3, 'repeat'), 'The repeat rows light on the word repeat.')],
     caption='its planes also use AI to find repeat',
     chars=[ch('airline', 3, 'repeat', 'link the repeat rows in the log', AIR_OBJ, AIR_OBS)],
     carry='The amber link line drops onto the timeline below.', transition='cut')
shot('s11b', 3, 23.76, 'sooner', 'the AI flag', 'jumps back to an earlier day on the timeline',
     'Shows what sooner means: the fault is caught days before it would have been.',
     'A day by day timeline of one aircraft; three amber write up marks sit along it and a teal flag jumps from the last mark back to the first.',
     'Sooner is measured in days on the aircraft\'s own history, drawn as an illustrative timeline.',
     'close', 'track left', 'The track follows the flag back along the days.', framing='close',
     labels=[lab('lbl-time', 'aircraft issues', 'ILLUSTRATIVE TIMELINE', 3, 'issues')],
     caption='aircraft issues sooner',
     chars=[ch('airline', 3, 'sooner', 'flag the fault on an earlier day', AIR_OBJ, AIR_OBS)],
     carry='The amber marks carry onto the tablet in the mechanic\'s hands.', transition='cut on action')
# line 5: people decide
shot('s12', 4, 25.80, 'review', 'the employee', 'checks each flagged row against the part in her hand',
     'Hands the result back to a person who checks it against the real part.',
     'Close on a mechanic holding the flagged part beside the tablet, her finger touching each amber row in turn.',
     'The check happens with the part in hand, not on the screen alone.',
     'close', 'rack focus', 'Focus racks from the part to the flagged rows.', framing='close',
     caption='But employees still review',
     chars=[ch('employees', 4, 'review', 'check each flagged row by hand', 'Decide whether the fix is right', 'The screen only flags, it can be wrong')],
     carry='The tablet lifts into the same framing as the opening chat.', transition='J cut')
shot('s13', 4, 27.72, 'final', 'the employee\'s hand', 'stamps the decision onto the flagged result',
     'Answers the hook: a person, not the screen, makes the final call.',
     'The tablet from the opening, now showing the flagged log; a hand brings down a red stamp reading DECIDED BY STAFF, it holds, the dateline reads December 29th, then the screen scrolls back to the web chat and its meter.',
     'The stamp is a person\'s mark on the AI\'s result, and the review that says so is dated.',
     'medium', 'hold then settle', 'The hold keeps the stamp still, then the screen scrolls back to the opening chat.', framing='medium',
     labels=[lab('lbl-rev', 'the airline says', "THE AIRLINE'S REVIEW, DECEMBER 29TH", 4, 'airline')],
     sound=[sfx('decision stamp', 'stamp', wt(4, 'final'), 'The stamp lands on the word final.', gain=-24)],
     caption='make the final decisions, the airline says',
     chars=[ch('employees', 4, 'final', 'stamp the decision', 'Decide whether the fix is right', 'The screen only flags, it can be wrong',
               entrance='E1', why='The same mechanic is still at the bench; only her hand reaches in.')],
     hold='Payoff hold of 2.5 s on the DECIDED BY STAFF stamp, from 28.4 s to 30.9 s, before the screen scrolls back.',
     carry='The screen scrolls back to the web chat meter of frame 0.', transition='J cut')

ST = json.load(open(B / 'starts.json')) if (B / 'starts.json').exists() else {}
for s_ in S:
    if s_['sid'] in ST:
        s_['start'] = ST[s_['sid']]

links = ['AND THEN', 'THEREFORE', 'AND THEN', 'BUT', 'END']
bm = json.load(open(E / 'beats.json'))
bl = [b.get('link_to_next') or 'END' for b in bm['beats']]
links = bl
ACC = ['half', 'million', 'intelligence', 'repeat', 'final']
CL = [['C01', 'C02'], ['C08'], ['C03'], ['C04', 'C05'], ['C05']]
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
              'caption_chunk': s['caption'], 'scene': 'air'}
        if s['framing']:
            sh['framing'] = s['framing']
        if s['hold']:
            sh['hold'] = s['hold']
        lo.append(sh)
    line = {'line_id': f'l{i+1}', 'text': l['text'], 'start_s': l['start_s'], 'end_s': l['end_s'],
            'accent_word': ACC[i], 'accent_word_s': wt(i, ACC[i]), 'claim_ids': CL[i], 'shots': lo}
    lk = links[i] if i < len(L) - 1 else 'END'
    beats.append({'beat_id': f'b{i+1}', 'summary': bm['beats'][i]['summary'], 'link_to_next': lk, 'lines': [line]})

pp = E / 'scene_plan.json'
old = json.load(open(pp)).get('music', {}) if pp.exists() else {}
plan = {
    'film_id': ED, 'edition': ED, 'fps': 30, 'kit': str(B / 'kit.json'),
    'proposition': 'Alaska Airlines says its web chat resolved nearly half of guest questions and its pilots and mechanics now work with AI, while employees make the final decisions.',
    'payoff_frame': bm['payoff_frame'],
    'hook_question': 'If a chat and AI tools now handle so much at the airline, who makes the final call?',
    'hook_answered_at_s': wt(4, 'final'),
    'voice': {'sha256': vt['voice_sha256'], 'timing': str(ROOT / f'out/{ED}/room/voice_timing.json'), 'lead_s': 0.15, 'gap_s': 0.3},
    'stake': {'words': 'guest questions', 'on_screen_s': wt(0, 'questions'), 'shot_id': 's1'},
    'protagonist': {'cast_id': 'airline', 'named_in_line': 'l1', 'objective': AIR_OBJ, 'obstacle': AIR_OBS},
    'cast': [{'cast_id': 'airline', 'role': 'the airline and its tools, Alaska and Hawaiian', 'named_in_line': 'l1', 'named_words': 'airline'},
             {'cast_id': 'pilots', 'role': 'the pilots who fly for Alaska Airlines', 'named_in_line': 'l3', 'named_words': 'pilots'},
             {'cast_id': 'crews', 'role': 'the maintenance crews', 'named_in_line': 'l4', 'named_words': 'crews'},
             {'cast_id': 'employees', 'role': 'the employees who decide', 'named_in_line': 'l5', 'named_words': 'employees'}],
    'beats': beats,
    'music': old or {'track_id': 'tbd', 'in_at_frame': 0, 'ending': "The track's real ending lands on the last frame.", 'edits_on_downbeats': False},
    'ending': {'last_line_id': 'l5', 'loops_to_frame_0': 'The tablet screen scrolls back to the web chat with its question bubbles and empty meter, the same tablet framing as frame 0.'},
    'length_s': LENGTH,
    'key_idea_metaphors': ['a meter that stops short of half for nearly half', 'two belts merging for two airlines together', 'a stamp for the final decision'],
}
json.dump(plan, open(pp, 'w'), indent=1)

props, events = [], []
for s in S:
    props.append({'id': 'e' + s['sid'], 'type': 'chip', 'x': -400, 'y': -400, 'args': {'text': ' '}})
    at = {'line': f"l{s['li']+1}", 'word': s['pw']}
    if s['occ'] > 1:
        at['occurrence'] = s['occ']
    events.append({'prop': 'e' + s['sid'], 'act': 'show', 'at': at})
kit = {'scenes': {'air': {'set': 'office', 'set_args': {}, 'actors': [], 'props': props, 'events': events}},
       'shots': {s['sid']: {'scene': 'air', 'component': 'V3Air'} for s in S},
       'captions': True, 'tag': 'ILLUSTRATION', 'grade': {'warmth': 0.04, 'vignette': 0.4, 'grain': 0.04, 'bloom': 0.35}}
json.dump(kit, open(B / 'kit.json', 'w'), indent=1)
print('ok', len(S), 'shots')
