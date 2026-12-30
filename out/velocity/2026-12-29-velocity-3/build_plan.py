"""Builds scene_plan.json and kit.json for 2026-12-29-velocity-3 from the locked voice_timing.json."""
import json
import sys
from pathlib import Path

E = Path(__file__).resolve().parent
ROOT = E.parents[2]
T = json.load(open(ROOT / "out/2026-12-29-velocity-3/room/voice_timing.json"))
W = T["words"]
LINES = T["lines"]


def w(li, word, occ=1):
    n = 0
    for x in W:
        if x["line"] == li and x["norm"] == word.lower():
            n += 1
            if n == occ:
                return round(x["start_s"], 3)
    raise KeyError((li, word))


def r(x):
    return round(x, 3)


L = [f"l{i+1}" for i in range(5)]
length = 32.8  # voice ends 31.47; deck_reel needs the last line + 0.3 s + 1.0 s tail
starts = {
    "s1a": 0.0, "s1b": 1.95, "s2a": r(LINES[1]["start_s"] + 0.25), "s2b": 8.0,
    "s3a": r(LINES[2]["start_s"] + 0.22), "s3b": 14.3, "s4a": r(LINES[3]["start_s"] + 0.18),
    "s4b": 22.2, "s5a": r(LINES[4]["start_s"] + 0.24), "s5b": 27.6,
}
order = list(starts)
plan_in = Path(sys.argv[1]) if len(sys.argv) > 1 else None
if plan_in and plan_in.exists():  # keep snapped cuts
    old = json.load(open(plan_in))
    for b in old["beats"]:
        for ln in b["lines"]:
            for s in ln["shots"]:
                starts[s["shot_id"]] = s["start_s"]


def dur(sid):
    i = order.index(sid)
    end = starts[order[i + 1]] if i + 1 < len(order) else length
    return r(end - starts[sid])


def sfx(what, at, why, kind, gain=-26):
    return [{"type": "sfx", "what": what, "at_s": at, "why": why, "kind": kind, "gain_db": gain}]


def lab(i, carries, text=None, at=None):
    d = {"id": i, "carries_words": carries}
    if text is not None:
        d["text_on_screen"] = text
    if at is not None:
        d["at_s"] = r(at)
    return d


def ch(cast, words, verb, peak, obj, obs, why):
    return {"cast_id": cast, "acts_on_words": words, "verb": verb, "peak_s": r(peak), "objective": obj,
            "obstacle": obs, "entrance": "E1", "entrance_why": why}


def shot(sid, purpose, sees, adds, who, verb, word, li, peak=None, chars=(), props=(), angle="medium",
         move="slow push", why_cam="", carry="", sound=(), cap="", hold=None, framing=None, scene="story", occ=1):
    pk = r(peak if peak is not None else w(li, word, occ))
    d = {"shot_id": sid, "start_s": starts[sid], "duration_s": dur(sid), "purpose": purpose,
         "what_the_viewer_sees": sees, "what_it_adds_beyond_the_words": adds,
         "action": {"who": who, "verb": verb, "peak_s": pk, "peak_word": word},
         "characters": list(chars), "props_and_labels": list(props),
         "camera": {"angle": angle, "move": move, "motivated_by": why_cam, "easing": "inOut"},
         "carry_into_next_cut": carry, "transition": "cut", "sound": list(sound), "caption_chunk": cap,
         "scene": scene, "framing": framing or angle}
    if hold:
        d["hold"] = hold
    return d


OBJ = "Score above the ETAS baseline on ground they never trained on."
OBS = "They learned only California quakes from 1990 to 2018."
shots = {
    "l1": [
        shot("s1a", "Puts the Alaska test area and its quake record in front of the viewer first",
             "Alaska drawn dark with the paper's test box dashed in gold and illustrative quake dots that flare, then the count 7,181 seats below.",
             "The test box from 51 to 66 north and the 7,181 forecast points from 2019 to 2026.",
             "quake dots", "flare across the test area", "quakes", 0,
             props=[lab("akmap", "Alaska quakes"), lab("lbl-7181", "Alaska quakes", "7,181 FORECAST POINTS 2019 TO 2026", w(0, "put"))],
             angle="wide", why_cam="Drawing the eye into the test area", carry="The dots fade as the six forecasters take the frame.",
             sound=sfx("soft pop as the quake dots flare", w(0, "quakes"), "The dots are the quake record arriving.", "pop"),
             cap="Alaska quakes"),
        shot("s1b", "Introduces the six models as six forecasters schooled on California ground",
             "Six flat drawn forecasters on sand colored ground lettered CALIFORNIA lift their forecast cards, two of them with node mesh heads.",
             "Two of the six are neural nets, and their schooling ran 1990 to 2018.",
             "six forecasters", "lift their forecast cards as the bars fill", "learned", 0,
             chars=[ch("models", "learned", "lift their forecast cards", w(0, "learned"), OBJ, OBS, "On screen from the cut, standing on the ground they learned")],
             props=[lab("ground-ca", "California"), lab("lbl-years", "California", "LEARNED 1990 TO 2018", w(0, "california")),
                    lab("lbl-nn", "six models", "2 NEURAL NETS", w(0, "data"))],
             angle="medium", why_cam="Moving closer to the six as they are named", carry="The six carry their cards into the exam room.",
             cap="Six models, California data", hold="The six hold their cards up while the two labels seat."),
    ],
    "l2": [
        shot("s2a", "Shows the six sitting California's later test at their desks beside the baseline",
             "Six forecasters at a row of desks with a grey ETAS forecaster at the end; the wall calendar flips from 2018 to 2019 TO 2026 and pencils go down.",
             "The later test ran 2019 to 2026 and the baseline is the standard ETAS model sitting the same test.",
             "wall calendar", "flips from 2018 to 2019 TO 2026", "later", 1,
             chars=[ch("models", "quakes", "put their pencils to the test", w(1, "quakes"), OBJ, OBS, "Already seated when the cut lands")],
             props=[lab("calendar", "later", "2019 TO 2026"), lab("etas-desk", "baseline", "ETAS")],
             angle="medium", why_cam="Holding the row of desks as the test begins", carry="The pencils stop and the ledger takes over.",
             cap="California's later quakes", framing="medium wide"),
        shot("s2b", "Scores the California test so the loss is a picture and not a sentence",
             "A ledger of six rows, each with a forecaster head; the bars run toward a white baseline line, stop short and turn red; SIX OF SIX BELOW stamps across them.",
             "Every one of the six fell short on unseen 2019 to 2026 California data, and the line is the ETAS baseline.",
             "six bars", "stop short of the baseline line and turn red", "lost", 1,
             props=[lab("ledger", "all six models"), lab("hdr-ca", "California's", "CALIFORNIA, 2019 TO 2026"),
                    lab("stamp-ca", "lost", "SIX OF SIX BELOW", w(1, "main")), lab("lbl-etas", "baseline", "ETAS BASELINE", w(1, "baseline"))],
             angle="insert", why_cam="Reading the score row by row", carry="The same ledger returns for Alaska.",
             sound=sfx("low hit as the bars stop short", w(1, "lost"), "The loss lands on the word.", "hit", -27),
             cap="Six of six lost", hold="The red bars hold under the stamp while the baseline is named."),
    ],
    "l3": [
        shot("s3a", "Moves the same six onto Alaska ground for a test they never trained for",
             "The six walk in from the left onto ice blue ground lettered ALASKA and land with a ring rolling out under their feet; their cards lift a little on beat.",
             "The same six forecasters, unchanged, now stand on Alaska ground.",
             "six forecasters", "walk onto Alaska ground and land", "alaska", 2,
             chars=[ch("models", "beat", "lift their cards a little", w(2, "beat"), OBJ, OBS, "They walk in from frame left onto the new ground")],
             props=[lab("ground-ak", "Alaska")],
             angle="wide", why_cam="Showing the whole new ground they walk onto", carry="Their cards become the rows of the Alaska ledger.",
             cap="Yet in Alaska"),
        shot("s3b", "Scores the Alaska test and makes the size of the win visible as a sliver",
             "The same ledger for Alaska; the six bars run and cross the white baseline line by a few pixels, the neural net rows least; a lens lands on the top row's sliver and the ROC pair seats.",
             "No Alaska weight was refit, and the scores moved only from 0.7634 to 0.7689.",
             "magnifier", "lands on the sliver past the baseline line", "sliver", 2,
             props=[lab("ledger", "same baseline"), lab("hdr-ak", "Alaska", "ALASKA, 2019 TO 2026"),
                    lab("lbl-refit", "no retraining", "ZERO WEIGHTS REFIT", w(2, "retraining")),
                    lab("lbl-roc", "only by a sliver", "BASELINE ROC 0.7634 PRIMARY MODEL 0.7689", w(2, "sliver") + 14 / 30)],
             angle="insert", why_cam="Closing on the tip of the top bar", carry="The bars become the lamps on the forecast board.",
             sound=sfx("small tick as the lens lands", w(2, "sliver"), "The sliver is the answer, so it gets one small sound.", "tick", -26),
             cap="Only by a sliver", hold="The lens holds on the sliver while the ROC pair seats."),
    ],
    "l4": [
        shot("s4a", "Shows where the gain came from as lamps turning down on quiet windows",
             "A board of twelve 7 day forecast squares, each with an amber lamp; two hold red quake rings; the lamps of the quiet squares turn down.",
             "Each square asks about an M4 within 7 days and 25 km, and 371 of 7,181 had one.",
             "quiet window lamps", "turn down", "lower", 3,
             props=[lab("board", "false alarm odds"), lab("lbl-rule", "false alarm", "M4 OR MORE, 7 DAYS, 25 KM", w(3, "false")),
                    lab("lbl-371", "odds", "371 OF 7,181 HAD ONE")],
             angle="medium", why_cam="Taking in the whole board of windows", carry="The camera closes on one quake square.",
             cap="Lower false alarm odds", framing="medium wide"),
        shot("s4b", "Shows the author checking a window where a quake did come",
             "Close on one quake square with red rings beside the author, who reaches in with a pen and taps it; its lamp twitches and does not rise.",
             "The windows where an M4 followed did not get higher odds.",
             "author", "taps the quake window with a pen", "came", 3,
             chars=[ch("author", "came", "taps the quake window", w(3, "came"), "Read what the Alaska gain really is.", "A gain that looks like foresight.", "Already at the board when the camera closes in")],
             props=[lab("board", "quakes that came"), lab("lbl-m4", "quakes", "AN M4 FOLLOWED", w(3, "quakes", 1))],
             angle="close", why_cam="Closing on the one window the reading turns on", carry="The board gives way to the paper itself.",
             cap="Not better odds"),
    ],
    "l5": [
        shot("s5a", "Shows the paper itself so the caveats are on the record",
             "A preprint page with its header PREPRINT, DECEMBER 29TH and a 1 AUTHOR byline; NOT PEER REVIEWED stamps across it in red.",
             "Posted December 29th and not peer reviewed.",
             "red stamp", "slams NOT PEER REVIEWED onto the page", "preprint", 4,
             props=[lab("paper", "single author preprint", "PREPRINT DECEMBER 29TH 1 AUTHOR"), lab("stamp-pr", "preprint", "NOT PEER REVIEWED")],
             angle="insert", why_cam="Reading the page header", carry="The page lifts away to the map.",
             sound=sfx("rubber stamp on the page", w(4, "preprint"), "A stamp is a stamp.", "stamp", -24),
             cap="One author preprint"),
        shot("s5b", "Lands the author's own limit on the same Alaska map the film opened on",
             "The Alaska map and test box from the first frame return; an AI note seats, then DESCRIPTIVE ONLY stamps across the map and holds.",
             "AI helped write the code and text, the data came from USGS ComCat, and the result is descriptive only.",
             "stamp", "lands DESCRIPTIVE ONLY on the Alaska map", "descriptive", 4,
             props=[lab("akmap", "Alaska result"), lab("lbl-ai", "AI help", "AI HELPED WRITE THE CODE AND TEXT", w(4, "ai"))],
             angle="wide", why_cam="Pulling back to the whole test area for the verdict", carry="The map is frame 0's map, so the film loops.",
             sound=sfx("stamp on the map", w(4, "descriptive"), "The verdict lands as a stamp.", "stamp", -24),
             cap="Descriptive only", hold="Payoff hold on DESCRIPTIVE ONLY over the Alaska map to the last frame."),
    ],
}
accent = {"l1": ("quakes", 0), "l2": ("lost", 1), "l3": ("sliver", 2), "l4": ("lower", 3), "l5": ("descriptive", 4)}
claims = json.load(open(E / "narration.json"))["claims_by_line"]
beats = []
summ = ["Six California-schooled models face 7,181 Alaska forecast points.",
        "At home on later California data all six lost to the ETAS baseline.",
        "In Alaska all six edged that baseline, by a sliver.",
        "The author reads the gain as lower odds when nothing came.",
        "A one author preprint, AI assisted, calls it descriptive only."]
for i, lid in enumerate(L):
    ln = LINES[i]
    aw, li = accent[lid]
    beats.append({"beat_id": f"b{i+1}", "summary": summ[i], "link_to_next": "BUT" if i < 4 else "END",
                  "lines": [{"line_id": lid, "text": ln["text"], "start_s": ln["start_s"], "end_s": ln["end_s"],
                             "accent_word": aw, "accent_word_s": w(li, aw), "claim_ids": claims[i], "shots": shots[lid]}]})
music = {"track_id": "pending", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": False}
if plan_in and plan_in.exists():
    music = old["music"]
plan = {
    "film_id": "2026-12-29-velocity-3", "edition": "2026-12-29-velocity-3", "fps": 30,
    "proposition": "Six quake models schooled on California lost there, then edged the same baseline in Alaska by a sliver the author reads as lower false alarm odds.",
    "payoff_frame": "DESCRIPTIVE ONLY stamped over the Alaska test area map the film opened on.",
    "hook_question": "How do six California schooled quake models do on Alaska data?",
    "hook_answered_at_s": w(2, "sliver"),
    "voice": {"sha256": T["voice_sha256"], "timing": "out/2026-12-29-velocity-3/room/voice_timing.json", "lead_s": T["lead_s"], "gap_s": T["gap_s"]},
    "stake": {"words": "Alaska quakes", "on_screen_s": w(0, "quakes"), "shot_id": "s1a"},
    "protagonist": {"cast_id": "models", "named_in_line": "l1", "objective": OBJ, "obstacle": OBS},
    "cast": [{"cast_id": "models", "role": "Six forecasting models frozen on California data, four feature models and two neural nets", "named_in_line": "l1", "named_words": "six models"},
             {"cast_id": "author", "role": "The preprint's single author, drawn without a likeness", "named_in_line": "l4", "named_words": "author"}],
    "beats": beats, "music": music,
    "ending": {"last_line_id": "l5", "loops_to_frame_0": "The Alaska map with its test box and quake dots returns, as in frame 0."},
    "length_s": length, "kit": "out/velocity/2026-12-29-velocity-3/kit.json",
    "key_idea_metaphors": {"candidates": ["Six forecasters schooled on one ground sit the same exam on another",
                                          "A ledger with one white baseline line and six bars",
                                          "Forecast lamps turned down on windows where nothing came"],
                           "chosen": "all three, one per beat"},
    "notes": "Weighed three pictures for the key idea and used each where it fits. Every label is 48 px or more; key numbers 92 to 132 px.",
}
json.dump(plan, open(E / "scene_plan.json", "w"), indent=1)

# kit: one scene, one chip per shot action keyed to its word, every shot drawn by a V3 component
evs = [("c1", "l1", "quakes"), ("c2", "l1", "learned"), ("c3", "l2", "later"), ("c4", "l2", "lost"), ("c5", "l3", "Alaska"),
       ("c6", "l3", "sliver"), ("c7", "l4", "lower"), ("c8", "l4", "came"), ("c9", "l5", "preprint"), ("c10", "l5", "descriptive")]
kit = {"scenes": {"story": {"set": "office", "set_args": {}, "actors": [],
                            "props": [{"id": c, "type": "chip", "x": 540, "y": 1500, "args": {"text": wd.upper()}} for c, _, wd in evs],
                            "events": [{"prop": c, "act": "show", "at": {"line": li, "word": wd}} for c, li, wd in evs]}},
       "shots": {"s1a": {"scene": "story", "component": "V3Map"}, "s1b": {"scene": "story", "component": "V3Ground"},
                 "s2a": {"scene": "story", "component": "V3Desks"}, "s2b": {"scene": "story", "component": "V3Ledger"},
                 "s3a": {"scene": "story", "component": "V3Ground"}, "s3b": {"scene": "story", "component": "V3Ledger"},
                 "s4a": {"scene": "story", "component": "V3Windows"}, "s4b": {"scene": "story", "component": "V3Windows"},
                 "s5a": {"scene": "story", "component": "V3Paper"}, "s5b": {"scene": "story", "component": "V3Map"}},
       "captions": False, "tag": "",
       "grade": {"warmth": 0.04, "vignette": 0.45, "grain": 0.04, "bloom": 0.35}}
json.dump(kit, open(E / "kit.json", "w"), indent=1)
print("ok", length)
