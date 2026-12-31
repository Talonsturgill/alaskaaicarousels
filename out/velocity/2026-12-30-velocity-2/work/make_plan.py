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
C = {'s1b': 2.2, 's2a': wt(1, 'there\'s') if False else 6.82, 's2b': 8.55, 's3a': wt(2, 'parents'), 's3b': 13.55,
     's4a': wt(3, 'the'), 's4b': 19.3, 's5a': wt(4, 'courts'), 's5b': 27.3}

shots = {}
shots['l1'] = [
    shot("s1-a", 0.0, C['s1b'], "Opens in a teen's Alaska bedroom at midnight, her phone lighting the room as the treasury stake lands.",
         "Frame 0 is lit and moving: a small bedroom at winter midnight, blue snowlight through the window, spruce and falling snow outside, a warm lamp in the hall through the open door. A teen in a hoodie sits on her bed with her phone; on \"treasury\" its screen wakes and throws a pale glow over her. On \"due\" the plate ALASKA'S TREASURY GAINS, FROM SNAP'S SETTLEMENT lands at the top.",
         "Where this money starts: a phone app in an ordinary Alaska home, and that it reaches the state's treasury through a settlement.",
         "the teen's phone", "wakes and throws its glow over the room", 0, "treasury", [],
         [lab("phone", "from Snap"), lab("stake", "Alaska's treasury", "ALASKA'S TREASURY GAINS", wt(0, 'due')),
          lab("deal", "from Snap", "FROM SNAP'S SETTLEMENT")],
         "wide", "creep", "A slow creep toward the bed keeps the phone glow the one focal point.",
         "The phone's pale glow carries into the ledger lit by the same pale light.",
         [], "Alaska's treasury is due", "wide", "room"),
    shot("s1-b", C['s1b'], C['s2a'], "The state treasury ledger lands the total and fills its eight yearly lines one by one.",
         "Insert on a ledger page headed STATE OF ALASKA TREASURY, SNAP SETTLEMENT. On \"million\" the exact total $1,690,455.26 stamps in at 90 px. From \"paid\" the eight yearly lines write themselves in one at a time, FIRST $208,622.25 and then $211,690.43 on each line after, the eighth on \"eight\". On \"years\" EIGHT YEARLY PAYMENTS lands under them.",
         "That the money is not one cheque: the exact first payment and the seven equal ones after it, line by line.",
         "the treasury ledger", "stamps the total", 0, "million", [],
         [lab("ledger", "Alaska's treasury", "STATE OF ALASKA TREASURY"),
          lab("total", "one point six nine million dollars", "$1,690,455.26"),
          lab("rows", "paid over eight years", "$211,690.43", wt(0, 'eight')),
          lab("first", "paid", "$208,622.25"),
          lab("yearly", "eight years", "EIGHT YEARLY PAYMENTS", wt(0, 'years'))],
         "insert", "push", "The push follows the lines filling down the page.",
         "The ledger's last line gives way to the phone in her hands.",
         [snd("hit as the total stamps onto the ledger", wt(0, 'million'), "The number lands on its word.", "hit")],
         "one point six nine million", "insert", "ledger"),
]
shots['l2'] = [
    shot("s2-a", C['s2a'], C['s2b'], "Closes on the teen as the catch reaches her: she lifts the phone closer and leans in.",
         "Medium close on the teen on her bed, the phone glow on her face from below and the blue window behind her. On \"catch\" she lifts the phone closer and leans in. On \"teens\" AGE RULES WITHIN A YEAR lands at the top.",
         "When the rules arrive: the age framework is due within one year of the start date.",
         "the teen", "lifts the phone closer and leans in", 1, "catch",
         [teen("catch", "lifts the phone closer and leans in", 1, "catch",
               "She was already on her bed in the opening wide; this is the same girl closer, not a new entrance.",
               eyeline="down at her phone")],
         [lab("rules", "catch for teens", "AGE RULES WITHIN A YEAR", wt(1, 'teens'))],
         "close", "push", "A small push follows her lean toward the screen.",
         "Her eyeline drops into the screen she is looking at.",
         [], "But there's a catch", "medium close", "room"),
    shot("s2-b", C['s2b'], C['s3a'], "Her screen: the predicted age card beats the birth date she typed and takes the deciding mark.",
         "Point of view on her phone, an invented plain interface: a field BIRTH DATE TYPED with masked dots and a card PREDICTED AGE below it. On \"predicted\" the predicted age card fills its meter. On \"beat\" the DECIDES mark jumps from the birth date field to the predicted age card and the birth date field greys out. On \"birth\" ONLY WHEN THEY DIFFER lands under them.",
         "The condition the line leaves out: the predicted age wins only when it differs from the typed birth date.",
         "the predicted age card", "takes the deciding mark from the birth date", 1, "beat", [],
         [lab("screen", "a predicted age", "PREDICTED AGE"),
          lab("typed", "the birth date they typed in", "BIRTH DATE TYPED"),
          lab("decides", "beat", "DECIDES"),
          lab("differ", "birth date", "ONLY WHEN THEY DIFFER", wt(1, 'birth'))],
         "pov", "drift", "The cards do the moving, so the camera only drifts with her hands.",
         "The phone's glow carries into the parent's phone glow in the hall.",
         [snd("pop as the deciding mark jumps to the predicted age", wt(1, 'beat'), "The predicted age overrules the typed date.", "pop")],
         "predicted age can beat", "insert", "phone"),
]
shots['l3'] = [
    shot("s3-a", C['s3a'], C['s3b'], "Reverses into the warm hall, where the parent raises her own phone for the check.",
         "Reverse angle: the warm lamp-lit hall outside the teen's door, a parent in a cardigan with her own phone. On \"check\" she raises the phone to answer it. On \"too\" PARENT OR GUARDIAN lands at the top.",
         "That the check falls on the adult who supervises, a parent or guardian, at home with her own phone.",
         "the parent", "raises her phone to answer the check", 2, "check",
         [parent("check", "raises her phone to answer the check", 2, "check",
                 "The hall lamp was lit behind the teen's door from frame 0; the parent is found there, not walked in.")],
         [lab("guardian", "parents", "PARENT OR GUARDIAN", wt(2, 'too'))],
         "reverse", "creep", "A creep toward the warm doorway keeps her and her phone the focus.",
         "Her phone screen carries into the insert of that screen.",
         [], "But parents get a check", "medium", "hall"),
    shot("s3-b", C['s3b'], C['s4a'], "The age prediction model does its job on the parent's screen and settles on eighteen or older.",
         "Insert on the parent's phone: a plain panel AGE PREDICTION MODEL. On \"models\" the model starts reading: a needle runs along an age scale while three reading bars pulse. On \"eighteen\" the needle settles inside the zone 18 OR OLDER and the zone lights.",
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
         "The falling snow carries back to the snow outside her bedroom window.",
         [], "courts must approve", "wide", "court"),
    shot("s5-b", C['s5b'], LENGTH, "The payoff returns to her bedroom: the calendar flips to the start date and the phone still glows.",
         "The opening framing again: the teen on her bed with the glowing phone, the blue window and the warm hall. On \"February\" the wall calendar beside the window flips to FEBRUARY 1, 2027. On \"twenty\" she glances up at it, then back to her phone. The plates clear and the frame settles into frame 0.",
         "The date the deal is set to take effect, on her own wall, and that she and her phone are where it all lands.",
         "the wall calendar", "flips to the start date", 4, "february",
         [teen("twenty", "glances up at the calendar", 4, "twenty",
               "Same girl, same bed and framing as frame 0; the payoff returns to her, she does not re-enter.",
               eyeline="up and left, at the calendar")],
         [lab("calendar", "February first, twenty twenty seven", "FEBRUARY 1, 2027"),
          lab("phone", "the start")],
         "wide", "pull", "A small pull back settles to the exact framing of frame 0 for the loop.",
         "The last frame is frame 0: the teen, the glowing phone, the snow in the window.",
         [snd("chime as the calendar page flips to the start date", wt(4, 'february'), "The start date lands.", "chime")],
         "set for Feb 1, 2027", "wide", "room",
         hold="payoff hold from \"February\" to the end on the calendar and the glowing phone"),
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
    "film_id": "velocity-2026-12-30-2-phone-glow-at-home",
    "edition": "2026-12-30-velocity-2", "fps": 30, "planned_utc": "2026-12-31T09:40:00Z",
    "proposition": "Alaska's treasury is due $1,690,455.26 from Snap over eight years, and the same settlement lets a teen's predicted age overrule her typed birth date, tests parents with Snap's age prediction models and orders an on-device nudity check the agreement says may flag a lot by mistake, all waiting on court approval and set to start February 1st, 2027.",
    "payoff_frame": "Back in the teen's bedroom at midnight in frame 0's framing: the wall calendar flipped to FEBRUARY 1, 2027 beside the snowy window and her phone still glowing in her hands, held from \"February\" and settling into frame 0.",
    "hook_question": "When does Snap's money reach Alaska's treasury, and what does it change on an Alaska teen's phone?",
    "hook_answered_at_s": wt(4, 'february'),
    "voice": {"sha256": T['voice_sha256'], "timing": "room/voice_timing.json", "lead_s": T['lead_s'], "gap_s": T['gap_s']},
    "stake": {"words": "Alaska's treasury", "on_screen_s": wt(0, 'due'), "shot_id": "s1-a"},
    "protagonist": {"cast_id": "teen", "named_in_line": "l2", "objective": TEEN_OBJ, "obstacle": TEEN_OBS},
    "cast": [{"cast_id": "teen", "role": "an Alaska teen on her bed at midnight with her phone (drawn for this story, fully clothed, no likeness)",
              "named_in_line": "l2", "named_words": "teens"},
             {"cast_id": "parent", "role": "her parent in the lamp-lit hall with her own phone (drawn, no likeness)",
              "named_in_line": "l3", "named_words": "parents"}],
    "key_idea_metaphors": {"candidates": [
        "the treasury ledger filling eight yearly lines: the money as a schedule, never a lump sum",
        "one phone glowing in a dark Alaska bedroom: every rule in the deal lands on that screen",
        "a courthouse door with an empty approval box: the whole deal waiting on a signature"],
        "chosen": "the phone glow at home carries the film (frame 0, the age card, the flagged tiles, the payoff), the ledger carries the money and the empty box carries the wait; chosen because the stake for an Alaskan is a phone in their own house"},
    "notes": "Weighed three metaphors (key_idea_metaphors). Every shot is the custom V2Phone component. No map. The phone interface is invented and plain: no Snapchat logo, ghost, copy or yellow brand look, and the film draws its own 48 px ILLUSTRATION tag on every frame (kit tag off). No skin, no nudity, no suggestive image: the detection is a plain gray blurred tile with a warning mark, and the fish and snowman tiles are flagged by mistake. No face scan is drawn. Word times are the room's lock.",
    "beats": beats,
    "music": old or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": True},
    "ending": {"last_line_id": "l5", "loops_to_frame_0": "The last frame settles on frame 0: the teen on her bed with her glowing phone, the snow in the window and the warm hall lamp, the plates gone."},
    "length_s": LENGTH,
}
for l in lines:
    for s_ in l['shots']:
        if s_['shot_id'] in ('s5-b', 's2-a'):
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
