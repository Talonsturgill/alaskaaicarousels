"""Builds scene_plan.json and kit.json for 2026-12-25-velocity-1 from the locked voice timing."""
import json, sys
from pathlib import Path
E = "2026-12-25-velocity-1"
R = Path("/home/user/velocity-worktree")
T = json.loads((R / f"out/{E}/room/voice_timing.json").read_text())
N = json.loads((R / f"out/velocity/{E}/narration.json").read_text())
B = R / f"out/velocity/{E}/build"
old = {}
if (B / "scene_plan.json").exists():
    old = json.loads((B / "scene_plan.json").read_text()).get("music", {})
L = T["lines"]
LEN = 34.45  # deck_reel lays the last line to end by total - 1.0 s: take end 33.12 + 0.3 + 1.0

def W(line, word, occ=1):
    n = 0
    for w in T["words"]:
        if w["line"] == line and w["norm"] == word.lower():
            n += 1
            if n == occ:
                return w["start_s"]
    raise SystemExit(f"no word {word} in line {line}")

def sfx(kind, what, at, why):
    return [{"type": "sfx", "kind": kind, "what": what, "at_s": at, "why": why, "gain_db": -26}]

def lab(i, words, text=None, at=None):
    d = {"id": i, "carries_words": words}
    if text: d["text_on_screen"] = text
    if at is not None: d["at_s"] = at
    return d

def ch(cid, words, verb, peak, obj, obs, why):
    return {"cast_id": cid, "acts_on_words": words, "verb": verb, "peak_s": peak, "objective": obj,
            "obstacle": obs, "entrance": "E1", "entrance_why": why}

SH = []
def shot(line, sid, a, b, purpose, sees, adds, who, verb, peak, pword, angle, move, mot, carry, cap,
         chars=(), props=(), sound=(), framing=None, hold=None, transition="cut on action"):
    s = {"shot_id": sid, "start_s": a, "duration_s": round(b - a, 3), "purpose": purpose,
         "what_the_viewer_sees": sees, "what_it_adds_beyond_the_words": adds,
         "action": {"who": who, "verb": verb, "peak_s": peak, "peak_word": pword},
         "characters": list(chars), "props_and_labels": list(props),
         "camera": {"angle": angle, "move": move, "motivated_by": mot, "easing": "ease in out"},
         "carry_into_next_cut": carry, "transition": transition, "sound": list(sound), "caption_chunk": cap,
         "scene": "film", "framing": framing or angle}
    if hold: s["hold"] = hold
    SH.append((line, s, pword))
    return s

# Round 2: the bed is Funk City's real ending (deck_reel.ending_offset gives skip 242.05 s for 34.45 s), so the
# beat grid is deck_reel.beat_grid at that skip, and every cut sits on one of its beats.
GRID = json.loads((B / "grid_r2.json").read_text())
BT = GRID["beats"]
C = [0.0, 1.18, 3.64, 6.92, 9.38, 11.02, 12.66, 16.3, 18.4, 21.68, 23.32, 27.42, 29.06, LEN]
assert sum(min(abs(c - b) for b in BT) < 0.011 for c in C[1:-1]) >= 11, "cuts off the grid"  # 16.3 is off grid: s4a must start inside l4
TESTER = ("Pass the DMV knowledge test from the kitchen table.", "A camera that flags every move.")
MON = ("Watch the test taker and log what it sees.", "It only sees still frames.")
REV = ("Decide why the test was disqualified.", "Only the frames the camera kept.")

shot(0, "s1a", C[0], C[1], "Opens on the two flags that decide an at home test.",
     "Two flag poles over a strip of webcam photos; both pennants snap up on violations.",
     "A strip of webcam photos under two empty flag poles, the record a flag is raised on.",
     "two pennants", "snap up the poles", W(0, "violations") + 0.1, "violations", "insert", "truck left",
     "The strip of photos runs left like time passing.", "The raised pennants lead the eye to the kitchen.",
     "Two violations", props=[lab("lbl-two", "Two violations", "TWO VIOLATIONS"), lab("lbl-test", "DMV test", "AT HOME DMV TEST")])
shot(0, "s1b", C[1], C[2], "Puts the stake on a real person at a kitchen table in Alaska.",
     "Over the shoulder of a test taker at a kitchen table, a red FAIL stamp slams onto the laptop.",
     "A kitchen window onto spruce and mountains, the laptop question screen, the knowledge test name.",
     "red stamp", "slams onto the laptop screen", W(0, "fail") + 0.1, "fail", "wide", "slow push in",
     "Toward the screen the stamp hits.", "The stamp's red carries into the red ink of the date stamp.",
     "fail the DMV test",
     chars=[ch("reader", "testing at home", "leans toward the laptop", W(0, "testing") + 0.12, *TESTER,
               "Already seated mid test, the hook starts inside the session.")],
     props=[lab("lbl-fail", "fail", "FAIL")],
     sound=sfx("stamp", "rubber stamp hit on the laptop", W(0, "fail") + 0.1, "The FAIL stamp is the stake."))
shot(0, "s1c", C[2], C[3], "Shows the rule comes from the state's own written amendment.",
     "Amendment One on paper; the automatic failure sentence highlights, then a red DEC 23 stamp lands.",
     "The amendment's own sentence on paper and the Department of Administration letterhead.",
     "date stamp", "lands on the amendment", W(0, "23rd") + 0.08, "23rd", "close", "slow push in",
     "Into the line the state wrote.", "The page's highlighted line hands off to the laptop lens.",
     "wrote December 23rd",
     props=[lab("lbl-amend", "DMV test", "AMENDMENT ONE", W(0, "test") + 0.2), lab("lbl-dec", "December 23rd", "DEC 23")],
     hold="the amendment page reads while the voice names it")
shot(1, "s2a", C[3], C[4], "Shows the watcher is the laptop camera, not a person.",
     "Extreme close on the laptop webcam; the lens focuses and its red recording light ignites on recorded.",
     "The webcam lens and its recording light, the device doing the watching.",
     "AI webcam", "ignites its recording light", W(1, "recorded") + 0.1, "recorded", "insert", "slow push in",
     "Into the lens as it starts recording.", "The red light carries into the balance.",
     "more AI recorded",
     chars=[ch("monitor", "AI recorded", "focuses and records", W(1, "recorded") + 0.1, *MON,
               "The lens is already in place on the bezel.")],
     props=[lab("lbl-cam", "the watching", "WEBCAM", W(1, "watching") + 0.12)])
shot(1, "s2b", C[4], C[5], "Shows who is watching at the kitchen table, and who is not.",
     "Reverse angle across the kitchen table: the webcam's amber view cone holds the test taker, and on human a light finds the empty chair beside the table.",
     "No proctor sits beside an at home test taker: the chair is empty and the camera's view cone does the watching.",
     "light", "finds the empty chair", W(1, "human") + 0.08, "human", "reverse", "hold",
     "The light does the moving.", "The view cone carries into the camera's own view in the next shot.",
     "a human person",
     props=[lab("chair", "a human person")])
shot(2, "s3a", C[5], C[6], "Shows what the camera keeps: a still photo, not a recording.",
     "The webcam's view of the test taker freezes with a white flash into a bordered still photo.",
     "The webcam's own view of the kitchen and a still photo frame, static images only, no recording badge.",
     "webcam", "snaps a still photo", W(2, "photo") + 0.1, "photo", "pov", "hold",
     "We see through the camera.", "The photo shrinks into the strip.",
     "a photo is taken",
     chars=[ch("monitor", "photo is taken", "snaps the photo", W(2, "photo") + 0.1, *MON,
               "The camera is already watching from the last shot.")],
     sound=sfx("tick", "camera shutter tick", W(2, "photo") + 0.1, "The photo is the monitor's act."))
shot(2, "s3b", C[6], C[7], "Turns the photos into a timeline where a flag can land.",
     "A strip of still photos runs left, a bracket marks the spacing, and an amber flag plants on one frame.",
     "The spacing bracket between photos and an amber warning flag, the first strike.",
     "amber flag", "plants on a frame", W(2, "answer") + 0.07, "answer", "wide", "truck left",
     "The strip moves as the test runs.", "The amber flag is still up as the red one comes.",
     "25 to 30 seconds", hold="the strip runs so the spacing reads",
     chars=[ch("monitor", "answer the questions", "flags a frame", W(2, "answer") + 0.07, *MON,
               "The monitor keeps the strip it just started.")],
     props=[lab("lbl-gap", "photo", "STILLS, NOT VIDEO", W(2, "thirty") + 0.06),
            lab("lbl-warn", "answer the questions", "WARNING", W(2, "answer") + 0.2)])
shot(3, "s4a", C[7], C[8], "Lands the second flag, the one that fails the test.",
     "Close on two frames; a red flag slams onto the second frame beside the amber one.",
     "The red second flag beside the amber first one and the automatic failure label.",
     "red flag", "slams onto the second frame", W(3, "still") + 0.12, "Still", "close", "hold",
     "The flag strike is the event.", "The red frame is the one the loop picks up.",
     "in this update",
     chars=[ch("monitor", "Still", "slams the second flag", W(3, "still") + 0.12, *MON,
               "Same monitor, same strip.")],
     props=[lab("lbl-auto", "in this update", "AUTOMATIC FAILURE", W(3, "update") + 0.05)],
     sound=sfx("hit", "flag strike hit", W(3, "still") + 0.12, "The second flag is the failure."),
     framing="close")
shot(3, "s4b", C[8], C[9], "Shows the new possible step: a person can look at why.",
     "A dotted loop draws from the red flagged frame to a reviewer's monitor; the reviewer turns to it.",
     "A dotted, optional loop to a reviewer's screen, and that this review is new in Amendment One.",
     "dotted loop", "draws to the reviewer's monitor", W(3, "review") + 0.12, "review", "wide", "hold",
     "The loop is the event, so the frame holds still.", "The reviewer's monitor glow carries into the grid of tests.",
     "a person can review",
     chars=[ch("official", "a person", "turns to the monitor", W(3, "person") + 0.1, *REV,
               "The reviewer sits at the desk when we arrive.")],
     props=[lab("lbl-new", "in this update", "NEW IN AMENDMENT ONE", W(3, "disqualified") + 0.1)],
     hold="slow build of the dotted loop")
shot(4, "s5a", C[9], C[10], "Shows that the reviewed session is one of many the rule reaches.",
     "The camera cranes up off the reviewer's flagged screen until it is one laptop tile in a field of sessions lighting up in a wave.",
     "The reviewed session is one tile among many, so the review answer reaches every session the state counts; illustrative, not to scale.",
     "laptop tiles", "light up in a wave", W(4, "counts") + 0.08, "counts", "overhead", "crane up",
     "Rising off the one reviewed session to see the whole field.", "The lit field stays under the number.",
     "the state counts",
     props=[lab("lbl-scale", "online tests", "NOT TO SCALE")])
shot(4, "s5b", C[10], C[11], "Pins the exact count the state wrote on a living field of sessions.",
     "Rows of laptop sessions roll up the frame, each screen flashing as its webcam photo is taken, and 9,645 lands whole above them.",
     "The sessions keep running and photographing under the figure, plus the year tag and the knowledge test type.",
     "9,645 figure", "lands above the rolling sessions", W(4, "five") + 0.07, "five", "medium", "slow push in",
     "Closer to the field as the count lands.", "The rolling rows fold toward the calendar wall.",
     "9,645 online tests",
     props=[lab("lbl-n", "nine thousand six hundred forty five", "9,645"),
            lab("lbl-kind", "online tests", "KNOWLEDGE TESTS"),
            lab("lbl-yr", "twenty twenty six", "IN 2026", W(4, "twenty", 1) + 0.08)],
     sound=sfx("pop", "number lands pop", W(4, "five") + 0.07, "The exact count lands."),
     hold="the field of sessions keeps running while the count lands")
shot(5, "s6a", C[11], C[12], "Crosses out the old deadline and tears it off the wall.",
     "A wall calendar page reading DEC 29 gets a red strike line, then tears off its nail and falls.",
     "The old December 29th bid deadline, struck and torn away.",
     "red strike line", "crosses out the old date", W(5, "step") + 0.1, "step", "insert", "hold",
     "The strike and the tear are the events.", "The falling page carries into the wide office wall.",
     "the next step",
     props=[lab("lbl-old", "the next step", "DEC 29"), lab("lbl-oldtxt", "the next step", "OLD BID DEADLINE")])
shot(5, "s6b", C[12], C[13], "Pays off on the new date: bids to run these tests are due January 4th, 2027.",
     "On the office wall the calendar flips to JAN 4, 2027, the clock hand sweeps to two, and sealed bid envelopes travel into the BIDS DUE box over the strip of photos with two lowered flags.",
     "The 2 PM Alaska Time cutoff on the clock, and sealed bids to run these same webcam tests going in.",
     "wall calendar", "flips to the new date", W(5, "4th") + 0.23, "4th", "wide", "hold",
     "Payoff hold, no camera move.", "The strip and lowered flags match frame 0 for the loop.",
     "when bids are due",
     props=[lab("lbl-date", "January 4th, 2027", "JAN 4, 2027"),
            lab("lbl-box", "bids to run these tests are due", "BIDS DUE", W(5, "bids") + 0.1),
            lab("lbl-time", "bids to run these tests are due", "2 PM ALASKA TIME", W(5, "due") + 0.05)],
     sound=sfx("chime", "payoff chime", W(5, "4th") + 0.23, "The answer lands."),
     hold="payoff hold on the new bid date")

beats_in = json.loads((R / f"out/{E}/room/beats.json").read_text())["beats"]
links = ["BUT", "THEREFORE", "BUT", "THEREFORE", "THEREFORE", "END"]
accent = [("fail", 1), ("recorded", 1), ("photo", 1), ("review", 1), ("five", 1), ("4th", 1)]
beats = []
for i, l in enumerate(L):
    a, occ = accent[i]
    beats.append({"beat_id": f"b{i+1}", "summary": beats_in[i]["summary"], "link_to_next": links[i],
                  "lines": [{"line_id": f"l{i+1}", "text": N["lines"][i], "start_s": l["start_s"], "end_s": l["end_s"],
                             "accent_word": a, "accent_word_s": W(i, a, occ),
                             "claim_ids": N["claims_per_line"][i],
                             "shots": [s for (li, s, _) in SH if li == i]}]})

plan = {"film_id": "the-second-flag", "edition": E, "fps": 30,
        "proposition": "At home, two flags fail an Alaska DMV test, mostly raised by AI, and now a person can review why.",
        "payoff_frame": "The office wall at JAN 4, 2027 and 2 PM, bids going in, over the strip of webcam photos with two lowered flags.",
        "hook_question": "Who decides an at home DMV test failed?",
        "hook_answered_at_s": W(3, "review") + 0.12,
        "voice": {"sha256": T["voice_sha256"], "lead_s": 0.15, "gap_s": 0.3},
        "stake": {"words": "Two violations", "on_screen_s": W(0, "violations") + 0.1, "shot_id": "s1a"},
        "protagonist": {"cast_id": "reader", "named_in_line": "l1",
                        "objective": "Pass the DMV knowledge test at home.",
                        "obstacle": "An AI camera that can flag twice and fail it."},
        "cast": [{"cast_id": "reader", "role": "the Alaskan testing at home", "named_in_line": "l1", "named_words": "Alaskans testing at home"},
                 {"cast_id": "monitor", "role": "the AI webcam monitor", "named_in_line": "l2", "named_words": "AI recorded"},
                 {"cast_id": "official", "role": "the person who can review", "named_in_line": "l4", "named_words": "a person"}],
        "beats": beats,
        "music": {"track_id": "reatch_funk_city", "title": "Funk City", "in_at_frame": 0,
                  "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": True,
                  "bpm": GRID["bpm"], "skip_s": GRID["skip_s"], "fade_s": 0.12, "drop_at_s": None, "real_ending": True,
                  "beats": GRID["beats"], "downbeats": GRID["downbeats"]},
        "ending": {"last_line_id": "l6", "loops_to_frame_0": "The strip of webcam photos and the two lowered flags return to frame 0's place."},
        "length_s": LEN,
        "key_idea_metaphors": {"candidates": ["a strip of film frames with flags", "a referee's two cards", "a balance of camera versus person"]},
        "notes": "Weighed three pictures for the key idea: the photo strip with flags (chosen, it is the state's own process), a referee's cards, a balance (kept for line 2)."}
TR = {"s1b": "hard cut", "s1c": "match cut on the red ink", "s2b": "hard cut", "s3a": "match cut on the lens", "s4a": "hard cut", "s5a": "match cut on the reviewer's screen", "s6a": "hard cut"}
for b in plan["beats"]:
    for l in b["lines"]:
        for s_ in l["shots"]:
            if s_["shot_id"] in TR: s_["transition"] = TR[s_["shot_id"]]
(B / "scene_plan.json").write_text(json.dumps(plan, indent=1))

# kit: one scene, one off-screen chip whose show acts give every shot its peak; V1Film draws everything.
ev = []
for (li, s, pw) in SH:
    w = pw.split()[0].strip(",").lower()
    occ = 1
    ev.append({"prop": "cue", "act": "show", "at": {"line": f"l{li+1}", "word": w}})
kit = {"scenes": {"film": {"set": "office", "set_args": {}, "actors": [],
                           "props": [{"id": "cue", "type": "chip", "x": -900, "y": -900, "args": {"text": "cue"}}],
                           "events": ev}},
       "shots": {s["shot_id"]: {"scene": "film", "component": "V1Film"} for (_, s, _) in SH},
       "captions": False, "tag": "",  # V1Film draws its own 48 px ILLUSTRATION tag in a clean band (T5)
       "grade": {"warmth": 0.05, "vignette": 0.45, "grain": 0.04, "bloom": 0.35}}
(B / "kit.json").write_text(json.dumps(kit, indent=1))
print("ok", len(SH), "shots")
