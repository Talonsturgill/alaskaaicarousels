"""Builds scene_plan.json and kit.json for 2026-12-17-velocity-1 from the locked voice_timing.json.

Run from /home/user/velocity-worktree:  python3 out/velocity/2026-12-17-velocity-1/build/make_plan.py
"""
import json
import re
import sys

E = "2026-12-17-velocity-1"
D = f"out/velocity/{E}"
T = json.load(open(f"out/{E}/room/voice_timing.json"))
NAR = json.load(open(f"{D}/narration.json"))
import math
# deck_reel's film mix needs the last take plus 0.3 s breath to end 1.0 s before the film's end, so the
# payoff hold runs 1.33 s past the last word (L1 allows 2.0 s).
LEN = round(math.ceil((T["length_s"] + 1.32) * 30) / 30, 3)


def norm(s):
    return re.sub(r"[^a-z0-9']", "", s.lower())


def w(line, word, occ=1):
    """start_s of the occ-th spoken `word` in line (1-based line)."""
    n = 0
    for x in T["words"]:
        if x["line"] == line - 1 and norm(x["w"]) == norm(word):
            n += 1
            if n == occ:
                return x["start_s"]
    raise SystemExit(f"no word {word!r} in line {line}")


def r(x):
    return round(x, 3)


# ---------------------------------------------------------------- shots
# (shot_id, line, start_s, framing, angle, move, motivated_by, purpose, sees, adds,
#  action(who, verb, peak_word, peak_offset), characters, labels, sound, caption, extra)
S = []


def shot(sid, line, start, **k):
    S.append(dict(shot_id=sid, line=line, start=start, **k))


GOV = dict(cast_id="governor", objective="Answer the press on data center rules",
           obstacle="No bill and no author for it yet", entrance="E1",
           entrance_why="He is already at work when the shot opens")

shot("s1", 1, 0.0, framing="wide", angle="wide", move="slow push", motivated="The press closing in on the podium",
     purpose="Places the governor at his own house facing the press on the day",
     sees="The white columned Governor's House at night in snow, the governor at a lectern, two reporters' microphones swinging in from both sides.",
     adds="Snow, holiday wreaths and the columned house fix the place and the season.",
     action=("reporters' microphones", "swing in toward the lectern", "15th", 0.08),
     chars=[], labels=[("lbl-house", "Alaska's governor", "GOVERNOR'S HOUSE, JUNEAU", 1.18)],
     sound=[("sfx", "whoosh of the microphone booms swinging in", "whoosh", 0.57, "The press arriving is the first event")],
     caption="December 15th")

shot("s2", 1, 1.62, framing="medium close", angle="medium", move="push in", motivated="Each question lands on him",
     purpose="Shows the governor fielding the two questions put to him",
     sees="The governor close at the lectern catching a card marked DATA CENTERS? and then a second card marked AI?",
     adds="Question marks on the cards show these were questions put to him, not his own words.",
     action=("question cards", "fly at the governor", "data", 0.08),
     chars=[dict(GOV, acts_on_words="fielded", verb="catches the first card", peak_word="fielded", off=0.1)],
     labels=[("lbl-ai", "AI", "AI?", None)],
     sound=[("sfx", "card pop as the data centers question lands", "pop", None, "The stake lands as an object")],
     caption="Data centers and AI", hold="hold on him catching both questions")

shot("s3", 1, 4.55, framing="insert", angle="insert", move="creep", motivated="Reading the reporter's note",
     purpose="Credits the reporting outlet as the source of every line",
     sees="A reporter's notepad, the pen underlining the question it wrote down: data centers plus AI.",
     adds="The notepad shows the outlet's reporters took the question down at the press conference.",
     action=("the reporter's pen", "underlines the question", "reported", 0.05),
     chars=[], labels=[("lbl-outlet", "Juneau Independent", "JUNEAU INDEPENDENT", "Juneau")],
     sound=[], caption="Juneau Independent")

shot("s4", 2, 6.85, framing="overhead", angle="overhead", move="creep", motivated="Looking down at his desk",
     purpose="Turns his interest into a physical object, an unwritten bill",
     sees="From above, the governor's hand sets a blank page on the desk; its heading types in as DATA CENTER RULES.",
     adds="The page is blank under its heading: no text exists yet.",
     action=("the governor's hand", "sets a blank page on the desk", "interested", 0.03),
     chars=[], labels=[("lbl-rules", "legislation", "DATA CENTER RULES", "legislation")],
     sound=[("sfx", "paper slap as the page lands", "paper", None, "The bill becomes an object")],
     caption="Very interested")

shot("s5", 2, 8.75, framing="wide", angle="wide", move="slow push", motivated="From the page out to the whole state",
     purpose="Shows the scope of the rules he wants is the whole state",
     sees="Alaska's outline with a ruled grid laying itself across it from the south coast to the north.",
     adds="The grid covers the entire state map, not one town.",
     action=("a ruled grid", "lays itself across Alaska", "development", 0.02),
     chars=[], labels=[("lbl-state", "Alaska", "STATEWIDE", "Alaska")],
     sound=[], caption="Regulating development", hold="hold on the state while the grid lands")

shot("s6", 3, 12.62, framing="wide", angle="reverse", move="truck", motivated="Following the page between two buildings",
     purpose="Shows the two possible authors of the bill pulling at it",
     sees="The Legislature's chamber on the left, the governor's desk on the right, the blank page swinging between them.",
     adds="The Legislature is the House and Senate, the administration is the executive branch; the page belongs to neither yet.",
     action=("the blank page", "swings toward the Legislature", "Legislature", 0.07),
     chars=[], labels=[("lbl-cap", "Legislature", "HOUSE AND SENATE", 14.133),
                       ("lbl-adm", "administration", "EXECUTIVE BRANCH", "administration")],
     sound=[], caption="Legislature or administration?")

shot("s7", 3, 15.52, framing="close", angle="close", move="hold", motivated="Waiting on the stamp",
     purpose="Lands the answer: the author of the bill is undecided",
     sees="A rubber stamp hovering over the page, then slamming TBD across it in red.",
     adds="TBD is his own word for it, from the quote.",
     action=("a rubber stamp", "slams TBD onto the page", "determined", 0.04),
     chars=[], labels=[("lbl-tbd", "determined", "TBD", None)],
     sound=[("sfx", "stamp thump on the page", "stamp", None, "The undecided answer lands")],
     caption="Still to be determined")

shot("s8", 4, 17.98, framing="medium", angle="medium", move="push in", motivated="The other route opening",
     purpose="Shows the other route, an executive order, as only a possibility",
     sees="A dashed outline of a sealed executive order folder opening beside the blank page.",
     adds="The folder is dashed: an order is only a possibility, not a fact.",
     action=("a dashed executive order folder", "opens beside the page", "executive", 0.05),
     chars=[], labels=[], sound=[],
     caption="An executive order?")

shot("s9", 4, 19.32, framing="wide", angle="wide", move="slow push", motivated="Walking into the meeting",
     purpose="Shows what an order would need first, a talk with DNR",
     sees="The governor and a Natural Resources official at a table, speech bubbles crossing between them.",
     adds="DNR, the department's initials, on its nameplate.",
     action=("the governor and a DNR official", "trade speech bubbles across a table", "conversation", 0.08),
     chars=[dict(cast_id="dnr", objective="Weigh what an order would need", obstacle="No order is on the table yet",
                 entrance="E1", entrance_why="Already seated when we cut in",
                 acts_on_words="Resources", verb="nods across the table", peak_word="Resources", off=0.1)],
     labels=[("lbl-dnr", "Department", "DNR", "Department")],
     sound=[], caption="Talk with Natural Resources", hold="hold on the conversation")

shot("s10", 5, 23.52, framing="medium", angle="medium", move="push in", motivated="Following his arm",
     purpose="Shows the governor pointing at one project as his example",
     sees="The governor at the lectern turning and pointing hard to the right, north.",
     adds="His arm points north, the direction of the project.",
     action=("the governor", "points north off frame", "pointed", 0.08),
     chars=[dict(GOV, acts_on_words="pointed", verb="points north", peak_word="pointed", off=0.08)],
     labels=[], sound=[], caption="He pointed to")

shot("s11", 5, 25.16, framing="wide", angle="overhead", move="slow push", motivated="Following his point north",
     purpose="Places the proposed project far north of Juneau",
     sees="Alaska's map, a pin at Juneau, a dashed line running north to the shaded North Slope, a price tag marked proposed.",
     adds="The line runs from Juneau, where he spoke, to the far north of the state.",
     action=("a price tag marked proposed", "drops onto the North Slope", "million", 0.03),
     chars=[], labels=[("lbl-price", "million", "$500 MILLION, PROPOSED", None)],
     sound=[("sfx", "hit as the price tag lands", "hit", None, "The number lands on its word")],
     caption="$500 million, proposed", hold="hold on the North Slope")

shot("s12", 6, 29.2, framing="medium", angle="medium", move="truck", motivated="Across the two groups",
     purpose="Shows the two groups he wants heard on the rules",
     sees="Alaskans in parkas on the left, workers in hard hats on the right, each raising a speech bubble.",
     adds="Parkas and hard hats tell the public from industry without a label.",
     action=("Alaskans in parkas", "raise their speech bubbles", "public", 0.05),
     chars=[dict(cast_id="industry", objective="Be heard on the rules", obstacle="The session has not opened",
                 entrance="E1", entrance_why="Already gathered when we cut in",
                 acts_on_words="industry", verb="raise their own bubbles", peak_word="industry", off=0.05)],
     labels=[], sound=[], caption="Public and industry")

shot("s13", 6, 31.1, framing="wide", angle="wide", move="hold", motivated="Payoff, no move",
     purpose="Pays off where it all meets, the session in January",
     sees="Back at the lectern before the columned house: the bubbles from both groups meet on the page, a calendar turns to January.",
     adds="The calendar shows the month; both groups' voices meet on one page.",
     action=("both groups' speech bubbles", "converge on the page at the lectern", "converge", 0.06),
     chars=[dict(GOV, acts_on_words="session", verb="lifts the page", peak_word="session", off=0.06)],
     labels=[("lbl-jan", "January", "JANUARY", "January")],
     sound=[("sfx", "soft chime as the calendar turns to January", "chime", None, "The payoff lands")],
     caption="The session in January", hold="payoff hold on the meeting page and January, no camera move")

# ---------------------------------------------------------------- build
LINE_IDS = [f"l{i}" for i in range(1, 7)]
lines_t = T["lines"]
ends = [S[i + 1]["start"] for i in range(len(S) - 1)] + [LEN]


def at(line, v, off=0.0):
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return r(v)
    return r(w(line, v) + off)


SND = {}
plan_lines = {lid: [] for lid in LINE_IDS}
kit_events = []
kit_props = []
for i, s in enumerate(S):
    st, en = s["start"], ends[i]
    who, verb, pw, off = s["action"]
    peak = r(w(s["line"], pw) + off)
    chars = []
    for c in s["chars"]:
        cp = r(w(s["line"], c["peak_word"]) + c["off"])
        chars.append({k: v for k, v in dict(c, peak_s=cp).items() if k not in ("peak_word", "off")})
    labels = []
    for lid, carries, text, a in s["labels"]:
        lab = {"id": lid, "carries_words": carries, "text_on_screen": text}
        aa = at(s["line"], a)
        if aa is not None:
            lab["at_s"] = aa
        labels.append(lab)
    sounds = []
    for typ, what, kind, a, why in s["sound"]:
        sounds.append({"type": typ, "what": what, "kind": kind, "at_s": r(a if a is not None else peak), "why": why})
    sh = {
        "shot_id": s["shot_id"], "start_s": r(st), "duration_s": r(en - st),
        "scene": "juneau", "framing": s["framing"],
        "purpose": s["purpose"], "what_the_viewer_sees": s["sees"],
        "what_it_adds_beyond_the_words": s["adds"],
        "action": {"who": who, "verb": verb, "peak_s": peak, "peak_word": pw},
        "characters": chars, "props_and_labels": labels,
        "camera": {"angle": s["angle"], "move": s["move"], "motivated_by": s["motivated"], "easing": "standard"},
        "carry_into_next_cut": "The blank page or the snow carries across the cut.",
        "transition": ["cold open on action", "cut on action", "J cut", "match cut on the page", "hard cut", "J cut", "cut on action",
                       "J cut", "match cut on the page", "J cut", "cut on action", "J cut", "match cut to frame 0"][i],
        "sound": sounds, "caption_chunk": s["caption"],
    }
    if s.get("hold"):
        sh["hold"] = s["hold"]
    plan_lines[LINE_IDS[s["line"] - 1]].append(sh)
    pid = f"k_{s['shot_id']}"
    kit_props.append({"id": pid, "type": "chip", "x": -400, "y": -400, "args": {"text": ".", "fill": "#000"}})
    kit_events.append({"prop": pid, "act": "show",
                       "at": {"line": LINE_IDS[s["line"] - 1], "word": pw, "offset_s": off}})

S[-1]  # noqa
plan_lines["l6"][-1]["carry_into_next_cut"] = "The lectern before the columned house in snow, the same frame the film opens on, so it loops."

ACCENT = {"l1": "data", "l2": "interested", "l3": "determined", "l4": "conversation", "l5": "million", "l6": "converge"}
CLAIMS = {"l1": ["C04", "C05"], "l2": ["C07"], "l3": ["C07"], "l4": ["C09"], "l5": ["C10"], "l6": ["C12"]}
BEATS = json.load(open(f"{D}/beats.json"))["beats"]

beats = []
for bi, lid in enumerate(LINE_IDS):
    L = lines_t[bi]
    line = {"line_id": lid, "text": L["text"], "start_s": L["start_s"], "end_s": L["end_s"],
            "accent_word": ACCENT[lid], "accent_word_s": w(bi + 1, ACCENT[lid]),
            "claim_ids": CLAIMS[lid], "shots": plan_lines[lid]}
    beats.append({"beat_id": f"b{bi + 1}", "summary": BEATS[bi]["summary"].replace(" that opens January 19th", " that opens in January"),
                  "link_to_next": BEATS[bi].get("link_to_next"), "lines": [line]})
beats[-1]["link_to_next"] = "END"

plan = {
    "film_id": E, "edition": E, "fps": 30,
    "planned_utc": "2026-12-18T08:30:00Z",
    "proposition": "Alaska's governor wants a data center law, but who writes it is still to be determined, the Juneau Independent reported.",
    "payoff_frame": "Back at the lectern, the public's and industry's speech bubbles meet on the one page as the calendar turns to January.",
    "hook_question": "What did Alaska's governor say about data centers?",
    "hook_answered_at_s": r(w(2, "legislation")),
    "voice": {"sha256": T["voice_sha256"], "lead_s": T["lead_s"], "gap_s": T["gap_s"]},
    "stake": {"words": "data", "on_screen_s": r(w(1, "data") + 0.08), "shot_id": "s2"},
    "protagonist": {"cast_id": "governor", "named_in_line": "l1",
                    "objective": "Get data center development regulated by law",
                    "obstacle": "Nobody has decided who writes the bill"},
    "cast": [
        {"cast_id": "governor", "role": "Alaska's governor, at the press conference", "named_in_line": "l1", "named_words": "Alaska's governor"},
        {"cast_id": "dnr", "role": "the Department of Natural Resources", "named_in_line": "l4", "named_words": "Department of Natural Resources"},
        {"cast_id": "industry", "role": "industry voices", "named_in_line": "l6", "named_words": "industry voices"},
    ],
    "key_idea_metaphors": {"candidates": [
        "a blank page that travels between the people who could write it",
        "a fork in the road between the Capitol and the governor's office",
        "a relay baton nobody has taken yet"], "chosen": "a blank page that travels"},
    "notes": "Weighed three metaphors for the undecided bill; the blank page carries the film from the lectern to January.",
    "beats": beats,
    "music": {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.",
              "edits_on_downbeats": True, "real_ending": True},
    "ending": {"last_line_id": "l6",
               "loops_to_frame_0": "The lectern before the columned Governor's House in snow, the governor and the page, the same frame as frame 0."},
    "length_s": LEN,
    "kit": f"{D}/build/kit.json",
}
old = None
try:
    old = json.load(open(f"{D}/scene_plan.json"))
except Exception:
    pass
if old and old.get("music", {}).get("track_id") not in (None, "tbd"):
    plan["music"] = old["music"]

kit = {"scenes": {"juneau": {"set": "office", "set_args": {}, "actors": [], "props": kit_props, "events": kit_events}},
       "shots": {s["shot_id"]: {"scene": "juneau", "component": "V1Film"} for s in S},
       "captions": True, "tag": "ILLUSTRATION",
       "grade": {"warmth": 0.04, "vignette": 0.3, "grain": 0.03, "bloom": 0.25}}
json.dump(plan, open(f"{D}/scene_plan.json", "w"), indent=1)
json.dump(kit, open(f"{D}/build/kit.json", "w"), indent=1)
if plan["music"].get("track_id") != "tbd":
    import subprocess
    subprocess.run([sys.executable, "scripts/scene_plan.py", "snap", f"{D}/scene_plan.json", "--voice",
                    f"out/{E}/room/voice_timing.json", "--out", f"{D}/scene_plan.json"], check=True)
print("shots", [(s["shot_id"], s["start"]) for s in S], "len", LEN)
