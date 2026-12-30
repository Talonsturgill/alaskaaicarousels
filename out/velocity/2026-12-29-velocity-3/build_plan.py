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


OBJ = "Score above the paper's baseline on ground they never trained on."
OBS = "They learned only California quakes from 1990 to 2018."
AOBJ = "Read what the Alaska gain really is."
AOBS = "A gain that looks like foresight."
shots = {
    "l1": [
        shot("s1a", "Puts the Alaska test area, its 7,181 forecast points and what each one asks in front of the viewer first",
             "Alaska drawn dark with the paper's test box dashed in gold and illustrative quake dots that flare; 7,181 ALASKA FORECAST POINTS seats below, then AN M4 WITHIN 7 DAYS, OR A FALSE ALARM?",
             "The test box, the 7,181 forecast points, and the stake for Alaska: each forecast is an M4 within 7 days or a false alarm.",
             "quake dots", "flare across the test area", "quakes", 0,
             props=[lab("akmap", "Alaska quakes", "TEST AREA"), lab("lbl-7181", "Alaska quakes", "7,181 ALASKA FORECAST POINTS", w(0, "put")),
                    lab("lbl-stake", "models", "AN M4 WITHIN 7 DAYS, OR A FALSE ALARM?", w(0, "models"))],
             angle="wide", why_cam="Drawing the eye into the test area", carry="The camera's slow push carries into the six forecasters, who already hold their cards.",
             sound=sfx("soft pop as the quake dots flare", w(0, "quakes"), "The dots are the quake record arriving.", "pop"),
             cap="Alaska quakes"),
        shot("s1b", "Introduces the six models as six forecasters schooled on California ground",
             "Six big flat drawn forecasters stand on gold California ground under dry hills and raise their forecast cards on 'learned', the bars filling; two have node mesh heads.",
             "Two of the six are neural nets, and their schooling ran 1990 to 2018.",
             "six forecasters", "raise their forecast cards as the bars fill", "learned", 0,
             chars=[ch("models", "learned", "raise their forecast cards", w(0, "learned"), OBJ, OBS, "In frame from the cut, standing on the ground they learned, cards at the chest")],
             props=[lab("ground-ca", "California", "CALIFORNIA"), lab("lbl-years", "California", "LEARNED 1990 TO 2018", w(0, "california")),
                    lab("lbl-nn", "six models", "2 NEURAL NETS", w(0, "data"))],
             angle="medium", why_cam="Moving closer to the six as they are named", carry="The six hold their cards high across the cut and lower them onto their desks.",
             cap="Six models, California data", hold="The six hold their cards up while the two labels seat."),
    ],
    "l2": [
        shot("s2a", "Shows the six sitting California's later test at their desks beside the paper's baseline",
             "The six lower their raised cards onto desks on California ground, a grey forecaster tagged PAPER'S BASELINE at the front desk; the wall calendar flips from 2018 to 2019 TO 2026 and the pencils write.",
             "The later test ran 2019 to 2026 and the baseline sits the very same test.",
             "wall calendar", "flips from 2018 to 2019 TO 2026", "later", 1,
             chars=[ch("models", "quakes", "lower their cards and write", w(1, "quakes"), OBJ, OBS, "Already seated, cards still up from the cut")],
             props=[lab("calendar", "later", "2019 TO 2026"), lab("base-desk", "California's", "PAPER'S BASELINE")],
             angle="medium", why_cam="Holding the room as the test begins", carry="The six cards fly up out of the desks into the columns of the score board.",
             cap="California's later quakes", framing="medium wide"),
        shot("s2b", "Scores the California test so the loss is a direction you see and not a sentence",
             "The six forecast cards fly up into six columns of a board and hang on one white line; on 'lost' all six drop to the same step below it and turn red; SIX OF SIX BELOW stamps under them.",
             "All six fell below the line on unseen 2019 to 2026 California data, drawn as a direction with no size.",
             "six cards", "drop below the line and turn red", "lost", 1,
             props=[lab("board", "all six models"), lab("hdr-ca", "California's", "CALIFORNIA, 2019 TO 2026"),
                    lab("stamp-ca", "lost", "SIX OF SIX BELOW", w(1, "main")), lab("lbl-base", "baseline", "PAPER'S BASELINE", w(1, "baseline"))],
             angle="insert", why_cam="Reading the board column by column", carry="The six carry their cards onto new ground.",
             sound=sfx("low hit as the cards drop", w(1, "lost"), "The loss lands on the word.", "hit", -27),
             cap="Six of six lost", hold="The red cards hold under the stamp while the baseline is named."),
    ],
    "l3": [
        shot("s3a", "Moves the same six, still holding their California cards, onto Alaska ground for a test they never trained for",
             "Mid-stride in frame from the cut, the six stop on snowy Alaska ground under white peaks and spruce, a ring rolling out under their feet; FROZEN, 1990 TO 2018 seats; on 'beat' their cards jump.",
             "Their cards still carry the California bars: the models stay frozen on 1990 to 2018 data.",
             "six forecasters", "stop on Alaska ground", "alaska", 2,
             chars=[ch("models", "beat", "jump their cards up", w(2, "beat"), OBJ, OBS, "Already in frame mid-stride at the cut; they stop on the new ground on 'Alaska'")],
             props=[lab("ground-ak", "Alaska", "ALASKA"), lab("lbl-frozen", "all six", "FROZEN, 1990 TO 2018", w(2, "all"))],
             angle="wide", why_cam="Showing the whole new ground they stop on", carry="They raise their cards high, and the cards rise into the Alaska board.",
             cap="Yet in Alaska"),
        shot("s3b", "Scores the Alaska test and makes the size of the win visible as a sliver",
             "The same board for Alaska; the six cards rise from below and settle one small step above the white line on 'baseline'; a lens lands on the primary model's card on 'sliver' and its ROC pair seats.",
             "No Alaska weight was refit, and the primary model's ROC moved only from 0.7634 to 0.7689.",
             "magnifier", "lands on the sliver between the card and the line", "sliver", 2,
             props=[lab("board", "same baseline", "PAPER'S BASELINE"), lab("hdr-ak", "Alaska", "ALASKA, 2019 TO 2026"),
                    lab("lbl-refit", "no retraining", "ZERO WEIGHTS REFIT", w(2, "retraining")),
                    lab("lbl-roc", "only by a sliver", "BASELINE ROC 0.7634 PRIMARY MODEL 0.7689", w(2, "sliver") + 14 / 30)],
             angle="insert", why_cam="Closing on the step between card and line", carry="The gold of the cards becomes the lamps on the forecast board.",
             sound=sfx("small tick as the lens lands", w(2, "sliver"), "The sliver is the answer, so it gets one small sound.", "tick", -26),
             cap="Only by a sliver", hold="The lens holds on the sliver while the ROC pair seats."),
    ],
    "l4": [
        shot("s4a", "Shows where the gain came from as the author points at lamps turning down on quiet windows",
             "A board of twelve 7 day forecast windows on Alaska ground, each with an amber lamp; two hold red quake rings; the author points on 'lower' and the quiet lamps turn down; NO M4: ODDS DOWN seats.",
             "Each window asks about an M4 within 7 days and 25 km, and the odds fell where none came.",
             "quiet window lamps", "turn down", "lower", 3,
             chars=[ch("author", "lower", "points at the dimming lamps", w(3, "lower"), AOBJ, AOBS, "Already standing at the board when the cut lands")],
             props=[lab("board", "false alarm odds"), lab("lbl-rule", "reads", "M4 WITHIN 7 DAYS, 25 KM", w(3, "reads")),
                    lab("lbl-down", "false alarm odds", "NO M4: ODDS DOWN", w(3, "false"))],
             angle="medium", why_cam="Taking in the whole board and the author", carry="The camera closes on one quake window and the author's pen hand.",
             cap="Lower false alarm odds", framing="medium wide"),
        shot("s4b", "Shows the author checking a window where a quake did come",
             "Close on one quake window with red rings; the author's pen touches the quake on 'came'; its lamp twitches and does not rise; NO BETTER ODDS HERE seats.",
             "The windows where an M4 followed did not get higher odds.",
             "author", "taps the quake window with a pen", "came", 3,
             chars=[ch("author", "came", "taps the quake window", w(3, "came"), AOBJ, AOBS, "Carried across the cut at the board, pen in hand")],
             props=[lab("tile", "quakes that came"), lab("lbl-m4", "quakes", "AN M4 FOLLOWED", w(3, "quakes", 1)),
                    lab("lbl-nobetter", "not better odds", "NO BETTER ODDS HERE", w(3, "came") + 9 / 30)],
             angle="close", why_cam="Closing on the one window the reading turns on", carry="The author's hand comes back holding a rubber stamp over the paper.",
             cap="Not better odds"),
    ],
    "l5": [
        shot("s5a", "Shows the paper itself so the caveats are on the record",
             "A preprint page with its header PREPRINT, DECEMBER 29TH and a 1 AUTHOR byline; the author's arm brings a rubber stamp down on 'preprint' and NOT PEER REVIEWED prints in red.",
             "Posted December 29th and not peer reviewed.",
             "author", "brings the rubber stamp down on the page", "preprint", 4,
             chars=[ch("author", "preprint", "brings the stamp down", w(4, "preprint"), AOBJ, AOBS, "The arm is already raised over the page at the cut, the pen hand from the last shot")],
             props=[lab("paper", "single author preprint", "PREPRINT DECEMBER 29TH 1 AUTHOR"), lab("stamp-pr", "preprint", "NOT PEER REVIEWED")],
             angle="insert", why_cam="Reading the page header", carry="The Alaska map rises into frame from below.",
             sound=sfx("rubber stamp on the page", w(4, "preprint"), "A stamp is a stamp.", "stamp", -24),
             cap="One author preprint"),
        shot("s5b", "Lands the author's own limit on the same Alaska map the film opened on",
             "The Alaska map and test box from the first frame rise into place; an AI note seats, then DESCRIPTIVE ONLY stamps across the map and holds.",
             "AI helped write the code and text, the data came from USGS ComCat, and the result is descriptive only.",
             "stamp", "lands DESCRIPTIVE ONLY on the Alaska map", "descriptive", 4,
             props=[lab("akmap", "Alaska result", "TEST AREA"), lab("lbl-ai", "AI help", "AI HELPED WRITE THE CODE AND TEXT", w(4, "ai")),
                    lab("stamp-d", "descriptive", "DESCRIPTIVE ONLY")],
             angle="wide", why_cam="Settling on the whole test area for the verdict", carry="The map is frame 0's map, so the film loops.",
             sound=sfx("stamp on the map", w(4, "descriptive"), "The verdict lands as a stamp.", "stamp", -24),
             cap="Descriptive only", hold="Payoff hold on DESCRIPTIVE ONLY over the Alaska map to the last frame."),
    ],
}
accent = {"l1": ("quakes", 0), "l2": ("lost", 1), "l3": ("sliver", 2), "l4": ("lower", 3), "l5": ("descriptive", 4)}
claims = json.load(open(E / "narration.json"))["claims_by_line"]
beats = []
summ = ["Six California-schooled models face 7,181 Alaska forecast points.",
        "At home on later California data all six lost to the paper's baseline.",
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
             {"cast_id": "author", "role": "The preprint's single author, drawn without a likeness, who reads the board and stamps the paper", "named_in_line": "l4", "named_words": "author"}],
    "beats": beats, "music": music,
    "ending": {"last_line_id": "l5", "loops_to_frame_0": "The Alaska map with its test box and quake dots returns, as in frame 0."},
    "length_s": length, "kit": "out/velocity/2026-12-29-velocity-3/kit.json",
    "key_idea_metaphors": {"candidates": ["Six forecasters schooled on one ground sit the same exam on another",
                                          "A score board with one white line, the paper's baseline, and six cards that sit below or above it",
                                          "Forecast lamps turned down on windows where nothing came"],
                           "chosen": "A score board with one white line, the paper's baseline, and six cards that sit below or above it",
                           "why": "The key idea is a direction across one line, below in California and a sliver above in Alaska, and the claims give direction for all six but sizes for only one model. Cards that sit one fixed step below or above the line show exactly that and nothing more; a bar chart would invent sizes. The forecasters carry the cards to the board, and the lamps explain the gain afterwards."},
    "notes": "Every label is 48 px or more and sits inside x 120 to 900, y 240 to 1248 on every frame, the square window 168:1080 included; key numbers 100 to 120 px. No size is drawn that the claims do not give.",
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
       "captions": True, "tag": "",
       "grade": {"warmth": 0.04, "vignette": 0.45, "grain": 0.04, "bloom": 0.35}}
json.dump(kit, open(E / "kit.json", "w"), indent=1)
print("ok", length)
