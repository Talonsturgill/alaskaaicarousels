"""scene_plan.json and kit.json for 2026-12-30-velocity-2 (PHONE GLOW AT HOME), from the locked voice_timing.json."""
import json, os
ROOT = '/home/user/velocity-worktree'
E = ROOT + '/out/velocity/2026-12-30-velocity-2'
T = json.load(open(ROOT + '/out/2026-12-30-velocity-2/room/voice_timing.json'))
LENGTH = 31.5


def wt(line, word, occ=1):
    n = 0
    for w in T['words']:
        if w['line'] == line and w['norm'] == word.lower():
            n += 1
            if n == occ:
                return round(w['start_s'], 3)
    raise SystemExit('no word %s in line %d' % (word, line))


def snd(what, at, why, kind, gain=-26):
    return {"type": "sfx", "what": what, "at_s": round(at, 3), "why": why, "kind": kind, "gain_db": gain}


def lab(i, carries, text=None, at=None):
    d = {"id": i, "carries_words": carries}
    if text:
        d["text_on_screen"] = text
    if at is not None:
        d["at_s"] = round(at, 3)
    return d


TEEN_OBJ = "Keep her own account working on her phone at midnight, the way she set it up."
TEEN_OBS = "The settlement's age rules can overrule the birth date she typed, and its new check can flag her harmless photos."
PAR_OBJ = "Supervise her teen's account from her own phone in the hall."
PAR_OBS = "Snap's age prediction models must first test that she is eighteen or older before she can supervise."


def teen(acts, verb, line, word, why, occ=1, eyeline=None):
    c = {"cast_id": "teen", "acts_on_words": acts, "verb": verb, "peak_s": wt(line, word, occ),
         "objective": TEEN_OBJ, "obstacle": TEEN_OBS, "entrance": "E1", "entrance_why": why}
    if eyeline:
        c["eyeline"] = eyeline
    return c


def parent(acts, verb, line, word, why):
    return {"cast_id": "parent", "acts_on_words": acts, "verb": verb, "peak_s": wt(line, word),
            "objective": PAR_OBJ, "obstacle": PAR_OBS, "entrance": "E1", "entrance_why": why,
            "eyeline": "down at her phone"}


def shot(sid, start, end, purpose, sees, adds, who, verb, pl, pw, chars, props, angle, move, motivated, carry,
         sound, caption, framing, scene, hold=None, occ=1):
    s = {"shot_id": sid, "start_s": round(start, 3), "duration_s": round(end - start, 3), "framing": framing,
         "scene": scene, "purpose": purpose, "what_the_viewer_sees": sees, "what_it_adds_beyond_the_words": adds,
         "action": {"who": who, "verb": verb, "peak_s": wt(pl, pw, occ), "peak_word": pw},
         "characters": chars, "props_and_labels": props,
         "camera": {"angle": angle, "move": move, "motivated_by": motivated, "easing": "standard"},
         "carry_into_next_cut": carry, "transition": "cut", "sound": sound, "caption_chunk": caption}
    if hold:
        s["hold"] = hold
    return s


# cut points (J cuts: a new scene starts under a word 0.15 to 0.3 s into its line)
# every cut on a beat of the logged track (creo_showdown, 73.2 bpm): 2.91, 7.01, 8.65, 11.93, 13.57, 17.67, 19.31, 23.41, 26.69
C = {'s1b': 2.91, 's2a': 7.01, 's2b': 8.65, 's3a': 11.93, 's3b': 13.57,
     's4a': 17.67, 's4b': 19.31, 's5a': 23.41, 's5b': 26.69}

shots = {}
shots['l1'] = [
    shot("s1-a", 0.0, C['s1b'], "Opens on the state treasury ledger taking Snap's settlement payment, moving from frame 0.",
         "Frame 0 is moving: a night desk in the treasury office, a snowy window and a wall calendar on DEC behind it, the open ledger STATE OF ALASKA TREASURY under a warm lamp. A pale green payment slip SNAP SETTLEMENT with $1,690,455.26 on it is already travelling onto the ledger from frame 0 and lands flat on it on \"treasury\". On \"is\" the plate ALASKA'S TREASURY GAINS lands at the top.",
         "That the money is a real payment the state's own ledger takes in, the exact amount on the slip, from the settlement and not a fine on paper.",
         "the treasury ledger", "takes in Snap's payment slip", 0, "treasury", [],
         [lab("slip", "one point six nine million dollars from Snap", "$1,690,455.26"),
          lab("deal", "from Snap", "SNAP SETTLEMENT"),
          lab("ledger", "Alaska's treasury", "STATE OF ALASKA TREASURY"),
          lab("stake", "Alaska's treasury", "ALASKA'S TREASURY GAINS", wt(0, 'is'))],
         "wide", "creep", "A slow creep toward the ledger follows the slip as it lands.",
         "The amount on the slip carries into the same amount written into the ledger, closer.",
         [snd("paper whoosh as the slip lands on the ledger", wt(0, 'treasury'), "The treasury takes the payment.", "whoosh", -30)],
         "Alaska's treasury is due", "wide", "desk"),
    shot("s1-b", C['s1b'], C['s2a'], "The state treasury ledger lands the total and fills its eight yearly lines one by one.",
         "Cut in on the ledger page headed STATE OF ALASKA TREASURY. On \"million\" the exact total $1,690,455.26 stamps in at 90 px. From \"paid\" the eight yearly lines write themselves in one at a time, FIRST $208,622.25 and then $211,690.43 on each line after, the eighth on \"eight\". On \"years\" the ledger's own double rule and EIGHT YEARLY PAYMENTS are written in under them, in the ledger's red ink.",
         "That the money is not one cheque: the exact first payment and the seven equal ones after it, line by line.",
         "the treasury ledger", "stamps the total", 0, "million", [],
         [lab("ledger", "Alaska's treasury", "STATE OF ALASKA TREASURY"),
          lab("total", "one point six nine million dollars", "$1,690,455.26"),
          lab("rows", "paid over eight years", "$211,690.43", wt(0, 'eight')),
          lab("first", "paid", "$208,622.25"),
          lab("yearly", "eight years", "EIGHT YEARLY PAYMENTS", wt(0, 'years'))],
         "insert", "push", "The push follows the lines filling down the page.",
         "The pale page gives way to the pale lit screen of a phone on a blanket, in the same place in the frame.",
         [snd("hit as the total stamps onto the ledger", wt(0, 'million'), "The number lands on its word.", "hit")],
         "one point six nine million", "insert", "ledger"),
]
shots['l2'] = [
    shot("s2-a", C['s2a'], C['s2b'], "Close on her lit phone on the blanket as the catch arrives, then the camera finds the teen picking it up.",
         "Close on a phone lying lit on a blanket in a dark bedroom, two hands at its sides. On \"catch\" an alert card pops onto its screen and the phone buzzes. On \"teens\" the camera rises to reveal the teen on her bed, a dark-haired girl in a berry hoodie with a real face, as she lifts the phone to read it, the snowy window behind her. On \"as\" AGE RULES WITHIN A YEAR lands at the top.",
         "Who the catch lands on, a teen at home at night with her own phone, and when the age rules arrive: within one year of the start date.",
         "her phone", "lights with an alert", 1, "catch",
         [dict(teen("teens", "lifts her phone to read the alert", 1, "teens",
               "Camera reveal: the camera rises from the phone to the girl on the word that names her, teens.",
               eyeline="down at her phone"), entrance="E2")],
         [lab("alert", "catch", None, wt(1, 'catch')),
          lab("rules", "catch for teens", "AGE RULES WITHIN A YEAR", wt(1, 'as'))],
         "close", "pull", "The camera rises from the phone to her face because the line names who it is for.",
         "Her eyeline drops into the screen she is reading.",
         [], "But there's a catch", "close", "bed"),
    shot("s2-b", C['s2b'], C['s3a'], "Her screen: the predicted age card beats the birth date she typed and takes the deciding mark.",
         "Point of view on her phone in her hands, an invented plain interface: a field BIRTH DATE TYPED with masked dots and a card PREDICTED AGE below it. On \"age\" the predicted age card fills its meter. On \"beat\" the DECIDES mark jumps from the birth date field to the predicted age card and an orange line strikes the typed date. On \"birth\" ONLY WHEN THEY DIFFER lands under them.",
         "The condition the line leaves out: the predicted age wins only when it differs from the typed birth date.",
         "the predicted age card", "takes the deciding mark from the birth date", 1, "beat", [],
         [lab("screen", "a predicted age", "PREDICTED AGE", wt(1, 'age')),
          lab("typed", "the birth date they typed in", "BIRTH DATE TYPED"),
          lab("decides", "beat", "DECIDES"),
          lab("differ", "birth date", "ONLY WHEN THEY DIFFER", wt(1, 'birth'))],
         "pov", "drift", "The cards do the moving, so the camera only drifts with her hands.",
         "Her lit screen cuts to another lit phone screen in the same place in the frame, the parent's, held low in the hall.",
         [snd("pop as the deciding mark jumps to the predicted age", wt(1, 'beat'), "The predicted age overrules the typed date.", "pop")],
         "predicted age can beat", "insert", "phone"),
]
shots['l3'] = [
    shot("s3-a", C['s3a'], C['s3b'], "Opens on the parent's phone held low in the warm hall, then finds the parent, who raises it for the check.",
         "Close on a phone held low in two hands in a warm lamp-lit hall. On \"parents\" the camera rises to the parent: a woman with a dark bob and one gray streak, reading glasses and a red flannel shirt, the teen's blue-lit door behind her. On \"check\" she raises the phone to read it. On \"too\" PARENT OR GUARDIAN lands at the top.",
         "That the check falls on the adult who supervises, a parent or guardian, at home with her own phone.",
         "the parent", "raises her phone to answer the check", 2, "check",
         [dict(parent("check", "raises her phone to answer the check", 2, "check",
                 "Camera reveal: the camera rises from her phone to her face on the word that names her, parents."), entrance="E2")],
         [lab("guardian", "parents", "PARENT OR GUARDIAN", wt(2, 'too'))],
         "reverse", "pull", "The camera rises from the phone to her face because the line names who is checked.",
         "Her phone screen carries into the insert of that screen.",
         [], "But parents get a check", "medium", "hall"),
    shot("s3-b", C['s3b'], C['s4a'], "The age prediction model does its job on the parent's screen and settles on eighteen or older.",
         "Insert on the parent's phone: a plain panel AGE PREDICTION MODEL. On \"models\" the model starts reading: a needle runs along an age scale while three reading bars pulse. On \"eighteen\" the needle settles inside the zone and 18 OR OLDER lights at 96 px.",
         "What the test is for: the parent's side of the scale must land past eighteen before she supervises.",
         "the age prediction model", "settles its needle in the 18 or older zone", 2, "eighteen", [],
         [lab("model", "age prediction models", "AGE PREDICTION MODEL", wt(2, 'models')),
          lab("zone", "eighteen or older", "18 OR OLDER")],
         "insert", "push", "A slow push follows the needle to its zone.",
         "The lit panel gives way to the lit page of the agreement.",
         [], "tests if 18 or older", "insert", "phone"),
]
shots['l4'] = [
    shot("s4-a", C['s4a'], C['s4b'], "The settlement page: a highlighter marks the new check and its deadline.",
         "Insert on a page headed SETTLEMENT AGREEMENT under the desk lamp. On \"says\" a yellow highlighter runs under the words PRIVACY-SAFE, ON-DEVICE FEATURES. On \"new\" WITHIN 18 MONTHS lands beside it.",
         "That the check runs on the phone itself and is due within eighteen months, both the agreement's own words.",
         "the highlighter", "runs under the agreement's words", 3, "says", [],
         [lab("page", "the deal", "SETTLEMENT AGREEMENT"),
          lab("quote", "the deal says", "PRIVACY-SAFE, ON-DEVICE FEATURES"),
          lab("months", "new", "WITHIN 18 MONTHS", wt(3, 'new'))],
         "insert", "drift", "The highlighter does the moving, so the camera only drifts on the page.",
         "The page's yellow line gives way to the scan line on the teen's phone.",
         [], "the deal says", "insert", "doc"),
    shot("s4-b", C['s4b'], C['s5a'], "Overhead on her phone: the check scans her photos and flags a plain gray tile, then a fish and a snowman by mistake.",
         "Overhead on the phone lying on the blanket, a grid of her photo tiles: the northern lights, a spruce, a sled, a fish, a mug, a dog, the moon, a snowman and one plain gray blurred tile. On \"check\" a scan line sweeps the grid. On \"flag\" the gray tile takes a warning mark. On \"lot\" the fish and the snowman take warning marks too. On \"mistake\" SIGNIFICANT FALSE POSITIVE RATE lands above, the agreement's own words.",
         "What by mistake looks like: harmless pictures, a fish and a snowman, caught by the same flag, in the agreement's words.",
         "the nudity check", "flags the gray tile", 3, "flag", [],
         [lab("tiles", "teen phones"), lab("scan", "check", None, wt(3, 'check')),
          lab("fish", "a lot", None, wt(3, 'lot')),
          lab("rate", "by mistake", "SIGNIFICANT FALSE POSITIVE RATE", wt(3, 'mistake'))],
         "overhead", "creep", "A creep over the grid keeps the tiles the focus while the marks land.",
         "The warning marks give way to the courthouse notice.",
         [snd("beep as the warning mark lands on the gray tile", wt(3, 'flag'), "The check flags its first tile.", "beep")],
         "may flag a lot by mistake", "overhead", "tiles"),
]
shots['l5'] = [
    shot("s5-a", C['s5a'], C['s5b'], "A snowy courthouse door at night, where the approval box on the settlement notice is still empty.",
         "Wide on a courthouse door in falling snow, its lamp warm. A notice SETTLEMENT is pinned on the door with an empty box. On \"approve\" the empty box draws its outline. On \"state\" COURT APPROVAL STILL NEEDED lands at the top.",
         "That nothing pays or starts until a court in each state signs off, and that the box is still empty tonight.",
         "the approval box", "draws its empty outline", 4, "approve", [],
         [lab("notice", "courts", "SETTLEMENT"),
          lab("box", "approve"),
          lab("needed", "each signing state", "COURT APPROVAL STILL NEEDED", wt(4, 'state'))],
         "wide", "push", "A slow push toward the door brings the notice up.",
         "The falling snow carries into the snow in the treasury window, and the pinned paper into the slip on the ledger.",
         [], "courts must approve", "wide", "court"),
    shot("s5-b", C['s5b'], LENGTH, "The payoff returns to frame 0's treasury desk: the wall calendar flips to the start date while the slip waits.",
         "Frame 0's treasury desk again: the ledger, the SNAP SETTLEMENT slip with $1,690,455.26 waiting at its starting place, the snowy window and the wall calendar on DEC. On \"February\" the calendar flips to FEB 1. On \"first\" FEBRUARY 1ST, 2027 lands at the top. The plate clears and the frame settles into frame 0, the slip ready to travel onto the ledger again.",
         "The date the deal is set to take effect, on the treasury's own wall beside the money that waits for it.",
         "the wall calendar", "flips to the start date", 4, "february", [],
         [lab("calendar", "February first, twenty twenty seven", "FEBRUARY 1ST, 2027", wt(4, 'first')),
          lab("slip", "the start", "$1,690,455.26"),
          lab("ledger", "the start", "STATE OF ALASKA TREASURY")],
         "wide", "pull", "A small pull back settles to the exact framing of frame 0 for the loop.",
         "The last frame is frame 0: the treasury ledger, the slip at its start, the snow in the window.",
         [snd("chime as the calendar page flips to the start date", wt(4, 'february'), "The start date lands.", "chime")],
         "set for Feb 1st, 2027", "wide", "desk",
         hold="payoff hold from \"February\" to the end on the calendar and the waiting slip"),
]

L = T['lines']
ids = ['l1', 'l2', 'l3', 'l4', 'l5']
accents = [('million', 0), ('beat', 1), ('eighteen', 2), ('flag', 3), ('february', 4)]
claims = [["C03", "C05", "C06"], ["C10", "C09"], ["C11"], ["C14", "C15"], ["C18", "C08"]]
lines = []
for i, lid in enumerate(ids):
    ln = L[i]
    aw, ai = accents[i]
    lines.append({"line_id": lid, "text": ln['text'], "start_s": ln['start_s'], "end_s": ln['end_s'],
                  "accent_word": aw, "accent_word_s": wt(ai, aw), "claim_ids": claims[i], "shots": shots[lid]})
B = json.load(open(ROOT + '/out/2026-12-30-velocity-2/room/beats.json'))['beats']
beats = [{"beat_id": B[i]['id'], "summary": B[i]['summary'], "link_to_next": B[i].get('link_to_next') or 'END',
          "lines": [lines[i]]} for i in range(5)]
old = {}
try:
    p = json.load(open(E + '/scene_plan.json'))
    if p.get('music', {}).get('track_id', 'tbd') != 'tbd':
        old = p['music']
except Exception:
    pass
plan = {
    "film_id": "velocity-2026-12-30-2-treasury-ledger-and-phone",
    "edition": "2026-12-30-velocity-2", "fps": 30, "planned_utc": "2026-12-31T11:30:00Z",
    "proposition": "Alaska's treasury is due $1,690,455.26 from Snap over eight years, and the same settlement lets a teen's predicted age overrule her typed birth date, tests parents with Snap's age prediction models and orders an on-device nudity check the agreement says may flag a lot by mistake, all waiting on court approval and set to start February 1st, 2027.",
    "payoff_frame": "Back on frame 0's treasury desk: the wall calendar flipped to FEB 1 and the plate FEBRUARY 1ST, 2027 beside the snowy window, the SNAP SETTLEMENT slip with $1,690,455.26 waiting at its start on the ledger, held from \"February\" and settling into frame 0.",
    "hook_question": "When does Snap's money reach Alaska's treasury, and what does it change on an Alaska teen's phone?",
    "hook_answered_at_s": wt(4, 'february'),
    "voice": {"sha256": T['voice_sha256'], "timing": "room/voice_timing.json", "lead_s": T['lead_s'], "gap_s": T['gap_s']},
    "stake": {"words": "Alaska's treasury", "on_screen_s": wt(0, 'is'), "shot_id": "s1-a"},
    "protagonist": {"cast_id": "teen", "named_in_line": "l2", "objective": TEEN_OBJ, "obstacle": TEEN_OBS},
    "cast": [{"cast_id": "teen", "role": "an Alaska teen on her bed at night with her phone: dark hair with a side part, a berry hoodie, a real face (drawn for this story, fully clothed, no likeness)",
              "named_in_line": "l2", "named_words": "teens"},
             {"cast_id": "parent", "role": "her parent in the lamp-lit hall with her own phone: a dark bob with one gray streak, reading glasses, a red flannel shirt (drawn for this story, no likeness)",
              "named_in_line": "l3", "named_words": "parents"}],
    "key_idea_metaphors": {"candidates": [
        "the treasury ledger filling eight yearly lines: the money as a schedule, never a lump sum",
        "one phone glowing in a dark Alaska bedroom: every rule in the deal lands on that screen",
        "a courthouse door with an empty approval box: the whole deal waiting on a signature"],
        "chosen": "the treasury ledger opens and closes the film (frame 0 and the payoff) because the stake is Alaska's money, the phone at home carries every rule (her alert, the age card, the parent's check, the flagged tiles) and the empty box carries the wait; chosen because the stake for an Alaskan is a phone in their own house"},
    "notes": "Weighed three metaphors (key_idea_metaphors). Every shot is the custom V2Phone component. No map. Round 2 (judge fixes): frame 0 is the treasury ledger taking the Snap payment slip, moving from the first frame, and the stake plate lands on \"is\" with 0.9 s on screen before the cut; the teen is first seen on \"teens\" by a camera reveal (E2) and the parent on \"parents\" (E2); both are drawn solid with faces; 18 OR OLDER is 96 px; the typed birth date keeps full contrast; the track is picked again for a real ending; the payoff returns to frame 0's desk for the loop. The phone interface is invented and plain: no Snapchat logo, ghost, copy or yellow brand look, and the film draws its own 48 px ILLUSTRATION tag on every frame (kit tag off). No skin, no nudity, no suggestive image: the detection is a plain gray blurred tile with a warning mark, and the fish and snowman tiles are flagged by mistake. No face scan is drawn. Word times are the room's lock.",
    "beats": beats,
    "music": old or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": True},
    "ending": {"last_line_id": "l5", "loops_to_frame_0": "The last frame settles on frame 0: the treasury ledger under the lamp, the SNAP SETTLEMENT slip at its starting place, the snow in the window, the plate gone; frame 0 then carries the slip onto the ledger again."},
    "length_s": LENGTH,
}
for l in lines:
    for s_ in l['shots']:
        if s_['shot_id'] in ('s5-b', 's1-b'):
            s_['transition'] = 'match cut'
json.dump(plan, open(E + '/scene_plan.json', 'w'), indent=1)
pk = sorted({s['action']['peak_s'] for l in lines for s in l['shots']} |
            {c['peak_s'] for l in lines for s in l['shots'] for c in s['characters']})
kit = {"scenes": {"room": {"set": "office", "set_args": {}, "actors": [],
                           "props": [{"id": "beat", "type": "chip", "x": -400, "y": -400, "args": {"text": " ", "fill": "#000000"}}],
                           "events": [{"prop": "beat", "act": "show", "at": {"s": p}} for p in pk]}},
       "shots": {s['shot_id']: {"scene": "room", "component": "V2Phone"} for l in lines for s in l['shots']},
       "captions": True, "tag": "",
       "grade": {"warmth": 0.0, "vignette": 0.3, "grain": 0.05, "bloom": 0.25}}
json.dump(kit, open(E + '/kit.json', 'w'), indent=1)
print('wrote plan and kit')
