#!/usr/bin/env python3
"""Builds scene_plan.json and kit.json for 2026-12-24-velocity-2 from the locked voice_timing.json."""
import json, sys
from pathlib import Path

E = Path(__file__).resolve().parent
ROOT = E.parents[2]
T = json.loads((ROOT / "out/2026-12-24-velocity-2/room/voice_timing.json").read_text())
N = json.loads((E / "narration.json").read_text())
WORDS = T["words"]


def wt(line, word, occ=1):
    k = 0
    for w in WORDS:
        if w["line"] == line - 1 and w["norm"] == word.lower().replace("-", "").replace("'", "") or (
                w["line"] == line - 1 and w["w"].lower().strip(".,") == word.lower()):
            k += 1
            if k == occ:
                return round(w["start_s"], 3)
    raise SystemExit(f"no word {word} in line {line}")


# cut points (seconds); music snap may move them
CUTS = {"s1a": 0.0, "s1b": 1.55, "s2a": 5.38, "s2b": 8.4, "s3a": 10.98, "s3b": 12.2,
        "s4a": 16.3, "s4b": 18.9, "s5a": 21.37, "s5b": 22.9, "s6a": 27.66, "s6b": 29.55}
if len(sys.argv) > 1 and Path(sys.argv[1]).exists():  # reuse snapped cuts from an existing plan
    old = json.loads(Path(sys.argv[1]).read_text())
    for b in old["beats"]:
        for l in b["lines"]:
            for s in l["shots"]:
                CUTS[s["shot_id"]] = s["start_s"]
ORDER = list(CUTS)
LEN = round(T["length_s"] + 1.4, 2)


def dur(sid):
    i = ORDER.index(sid)
    end = CUTS[ORDER[i + 1]] if i + 1 < len(ORDER) else LEN
    return round(end - CUTS[sid], 3)


def sound_amb(sid):
    return {"type": "ambience", "what": "room tone under the voice", "at_s": CUTS[sid], "why": "bed only, no event"}


def sfx(kind, what, t, why):
    return {"type": "sfx", "kind": kind, "what": what, "at_s": t, "why": why, "gain_db": -26}


def shot(sid, line, *, purpose, sees, adds, who, verb, word, occ=1, angle, framing, scene, move, motivated,
         chars=(), labels=(), carry, transition="cut", sound=None, caption, hold=None, peak=None):
    p = peak if peak is not None else wt(line, word, occ)
    d = {"shot_id": sid, "start_s": CUTS[sid], "duration_s": dur(sid), "purpose": purpose,
         "what_the_viewer_sees": sees, "what_it_adds_beyond_the_words": adds,
         "action": {"who": who, "verb": verb, "peak_s": p, "peak_word": word},
         "characters": list(chars), "props_and_labels": list(labels),
         "camera": {"angle": angle, "move": move, "motivated_by": motivated, "easing": "ease in out"},
         "carry_into_next_cut": carry, "transition": transition, "sound": [sound] if sound else [sound_amb(sid)],
         "caption_chunk": caption, "framing": framing, "scene": scene}
    if hold:
        d["hold"] = hold
    return d


def lab(i, words, text=None, t=None):
    d = {"id": i, "carries_words": words}
    if text:
        d["text_on_screen"] = text
    if text and t is not None:
        d["at_s"] = round(t, 3)
    return d


CORPS = dict(cast_id="corps", objective="hire a builder to tie the planned reactor into the base grid",
             obstacle="the coal plant and its controls must run in step with it", entrance="E3",
             entrance_why="the contracting officer is already at the record when we cut in")
AF = dict(cast_id="airforce", objective="offer base land for commercial AI data centers",
          obstacle="it is a separate record and must not be read as the reactor's customer", entrance="E3",
          entrance_why="the Air Force officer is already at the April record when we cut in")

L = N["lines"]
lines = [
    {"line_id": "l1", "text": L[0], "accent_word": "Eielson", "accent_word_s": wt(1, "Eielson"),
     "claim_ids": ["C31", "C33", "C36"], "shots": [
        shot("s1a", 1, purpose="open on the actual solicitation record so the date is a document not a claim",
             sees="the SAM.gov notice W911KB27RWP09 EIE490 Microreactor Synchronization fills the frame and a red POSTED stamp hits it",
             adds="the record number and its SAM.gov source", who="solicitation notice", verb="takes the POSTED stamp",
             word="third", angle="insert", framing="medium", scene="page", move="hold steady on the notice",
             motivated="the date lands on the page", labels=[lab("stamp1", "December twenty third", "POSTED DEC 23")],
             carry="red stamp ink carries into the map pin", caption="Out to bid",
             sound=sfx("stamp", "rubber stamp hits paper", wt(1, "third"), "the posting date lands on the record")),
        shot("s1b", 1, purpose="place the base on a true map of Alaska so viewers know where Eielson is",
             sees="the Alaska coastline traces and a pin drops on Eielson Air Force Base southeast of Fairbanks",
             adds="where the base sits in Interior Alaska and that the reactor is only planned", who="map pin",
             verb="drops on Eielson", word="Eielson", angle="wide", framing="medium wide", scene="map",
             move="slow push in toward the pin", motivated="the pin names the place",
             labels=[lab("chipR", "nuclear hookup", "PLANNED MICROREACTOR", wt(1, "hookup")),
                     lab("pinE", "Eielson Air Force Base", "EIELSON AFB")],
             carry="the pin's position becomes the panel's center", caption="Eielson AFB",
             hold="the pin holds on Eielson while the line finishes",
             sound=sfx("drop", "pin drop on the map", wt(1, "Eielson"), "the place lands"))]},
    {"line_id": "l2", "text": L[1], "accent_word": "synchronize", "accent_word_s": wt(2, "synchronize"),
     "claim_ids": ["C35"], "shots": [
        shot("s2a", 2, purpose="show the hard part as a machine problem: two waves that must lock in phase",
             sees="a base control panel scope: the amber coal plant wave and the dashed cyan planned reactor wave slide into one, the IN STEP lamp lights",
             adds="that synchronizing means matching phase on one grid", who="control panel",
             verb="locks the reactor wave in phase", word="synchronize", angle="close", framing="close",
             scene="grid", move="slow push in on the scope", motivated="the waves converge",
             labels=[lab("lamp", "synchronize", "IN STEP")],
             carry="amber coal wave color carries into the plant", caption="Controls must change",
             hold="the locked waves hold in step", transition="match cut on amber",
             sound=sfx("beep", "lock tone as the lamp lights", wt(2, "synchronize"), "the two waves lock")),
        shot("s2b", 2, purpose="show the existing coal plant the new work has to match",
             sees="the base's coal-fired plant: coal pile, boiler house windows glow, smoke rises from the stack, the turbine spins and the power line lights",
             adds="that it is steam driven and makes heat and power together", who="coal plant furnace",
             verb="fires up", word="coal-fired", angle="wide", framing="wide", scene="grid",
             move="slow push in on the stack", motivated="the furnace fires",
             labels=[lab("chpp", "heat and power plant", "STEAM DRIVEN CHPP", wt(2, "plant"))],
             carry="the plant becomes the amber node in the next schematic", caption="Coal plant stays")]},
    {"line_id": "l3", "text": L[2], "accent_word": "microgrid", "accent_word_s": wt(3, "microgrid"),
     "claim_ids": ["C31", "C34"], "shots": [
        shot("s3a", 3, purpose="put the Army Corps contracting officer on screen issuing the call",
             sees="the Army Corps officer presents the solicitation on the easel",
             adds="who issued the solicitation, a person doing the job", who="Army Corps officer",
             verb="presents the solicitation", word="call", angle="medium", framing="wide", scene="corps",
             move="slow push in", motivated="the officer presents",
             chars=[dict(CORPS, acts_on_words="call", verb="presents the solicitation", peak_s=wt(3, "call"))],
             labels=[lab("nC", "Army Corps call")], carry="the page's rows become the schematic's nodes",
             caption="Army Corps call"),
        shot("s3b", 3, purpose="build the new grid pieces in the order the line names them",
             sees="a base grid schematic: battery storage drops in beside an inverter building, the microgrid loop closes around coal plant, reactor and battery, a SCADA screen takes control",
             adds="the inverter building and how the pieces connect in one loop", who="microgrid loop",
             verb="closes around the plant, reactor and battery", word="microgrid", angle="wide", framing="wide",
             scene="grid", move="slow push in on the loop", motivated="the loop closes",
             labels=[lab("inv", "battery storage", "INVERTER BUILDING", wt(3, "storage")),
                     lab("scada", "SCADA controls", "SCADA", wt(3, "SCADA"))],
             carry="the reactor node carries to the reactor site on the plan", caption="Battery and microgrid",
             hold="the closed loop holds while SCADA comes on",
             sound=sfx("whoosh", "line trace whoosh as the loop closes", wt(3, "microgrid"), "the microgrid closes"))]},
    {"line_id": "l4", "text": L[3], "accent_word": "utilidor", "accent_word_s": wt(4, "utilidor"),
     "claim_ids": ["C33", "C38"], "shots": [
        shot("s4a", 4, purpose="show the route reactor power and steam would take to the base grid",
             sees="an overhead site plan: a cyan power line and a white steam line trace from the reactor site to the base grid and start to flow",
             adds="an illustrative route from the reactor site to the base grid tie in", who="steam line",
             verb="traces from the reactor site to the grid", word="steam", angle="medium", framing="medium",
             scene="grid", move="slow push in along the route", motivated="the lines trace",
             labels=[lab("illus", "reactor power and steam", "ILLUSTRATIVE LAYOUT")],
             carry="the steam line dives underground into the cross section", caption="Power and steam"),
        shot("s4b", 4, purpose="open the ground to show what a utilidor is",
             sees="a ground cross section: the soil cuts away to a concrete utilidor carrying a steam pipe and power cables, then overhead and underground lines draw",
             adds="that a utilidor is a buried corridor and that lines run both overhead and underground",
             who="soil cutaway", verb="opens on the utilidor", word="utilidor", angle="close", framing="close",
             scene="grid", move="slow push in on the trench", motivated="the cutaway opens",
             labels=[lab("ut", "new utilidor", "NEW UTILIDOR"),
                     lab("ln", "new lines", "OVERHEAD", wt(4, "lines"))],
             carry="the paper record returns in the next room", caption="New utilidor", transition="match cut on the steam line")]},
    {"line_id": "l5", "text": L[4], "accent_word": "Eielson", "accent_word_s": wt(5, "Eielson"),
     "claim_ids": ["C39", "C40"], "shots": [
        shot("s5a", 5, purpose="set a different record apart from the reactor call",
             sees="an Air Force officer presents a separate notice, AFCEC-26-R-0006, and an APRIL 10 stamp hits it",
             adds="the April record's own number and date, a different office", who="April notice",
             verb="takes the APRIL 10 stamp", word="April", angle="medium", framing="wide", scene="april",
             move="slow push in", motivated="the stamp lands",
             chars=[dict(AF, acts_on_words="separate", verb="presents the April record", peak_s=wt(5, "separate"))],
             labels=[lab("stamp2", "April", "APRIL 10")], carry="the notice rows fill the next frame",
             caption="A separate offer"),
        shot("s5b", 5, purpose="show Eielson named among three sites in that separate record",
             sees="close on the April notice rows: Joint Base Elmendorf Richardson, Eielson Air Force Base, Clear Space Force Station, the Eielson row marked",
             adds="that two other installations share that list", who="Eielson row", verb="gets marked",
             word="Eielson", angle="insert", framing="medium wide", scene="april", move="slow push in on the row",
             motivated="the row is marked", labels=[lab("nArow", "Eielson")],
             hold="the marked row holds while the line finishes", carry="paper record carries to the officer",
             caption="AI data centers")]},
    {"line_id": "l6", "text": L[5], "accent_word": "sixth", "accent_word_s": wt(6, "sixth"),
     "claim_ids": ["C32"], "shots": [
        shot("s6a", 6, purpose="return to the Army Corps officer for the deadline",
             sees="the Army Corps officer taps the solicitation on the easel",
             adds="the same office now waits for bids", who="Army Corps officer", verb="taps the solicitation",
             word="due", angle="medium", framing="wide", scene="corps", move="slow push in",
             motivated="the officer taps",
             chars=[dict(CORPS, acts_on_words="due", verb="taps the solicitation", peak_s=wt(6, "due"))],
             labels=[lab("nC2", "bids for that hookup")], carry="the notice fills the frame again as in frame 0",
             caption="Bids due"),
        shot("s6b", 6, purpose="land the deadline on the record and loop to the opening frame",
             sees="the SAM.gov notice from frame 0 again, now with a DUE JAN 6 2 PM AKST stamp beside POSTED DEC 23",
             adds="the year 2027 and the Alaska time zone on the record", who="solicitation notice",
             verb="takes the DUE stamp", word="sixth", angle="insert", framing="medium", scene="page",
             move="hold steady on the notice", motivated="the deadline lands",
             labels=[lab("stamp3", "January sixth at two in the afternoon", "DUE JAN 6, 2027")],
             carry="the solicitation notice W911KB27RWP09 back in frame 0's framing", hold="payoff hold on the deadline stamp",
             caption="Jan 6, 2 PM", transition="match cut to frame 0 framing",
             sound=sfx("stamp", "rubber stamp on the deadline", wt(6, "sixth"), "the deadline lands on the record"))]},
]

links = ["BUT", "THEREFORE", "THEREFORE", "BUT", "BUT", None]
summ = json.loads((E / "beats.json").read_text())["beats"]
beats = [{"beat_id": f"b{i+1}", "summary": summ[i]["summary"], "link_to_next": links[i] or "END", "lines": [lines[i]]}
         for i in range(6)]
for b, l in zip(beats, lines):
    l["start_s"] = T["lines"][int(l["line_id"][1:]) - 1]["start_s"]
    l["end_s"] = T["lines"][int(l["line_id"][1:]) - 1]["end_s"]

plan = {
    "film_id": "2026-12-24-velocity-2", "edition": "2026-12-24-velocity-2", "fps": 30,
    "proposition": "The Army Corps put the work of tying Eielson's planned microreactor into the base grid out to bid, and it has to run in step with the coal plant.",
    "payoff_frame": "The SAM.gov solicitation from frame 0 with POSTED DEC 23 and DUE JAN 6, 2027 stamped on it.",
    "hook_question": "What has to change before a reactor can feed Eielson's grid?",
    "hook_answered_at_s": wt(2, "synchronize"),
    "voice": {"sha256": T["voice_sha256"], "timing": "voice_timing.json", "lead_s": T["lead_s"], "gap_s": T["gap_s"]},
    "stake": {"words": "nuclear", "on_screen_s": wt(1, "hookup"), "shot_id": "s1b"},
    "protagonist": {"cast_id": "corps", "named_in_line": "l3", "objective": CORPS["objective"], "obstacle": CORPS["obstacle"]},
    "cast": [{"cast_id": "corps", "role": "Army Corps contracting officer, no real likeness", "named_in_line": "l3", "named_words": "Army Corps"},
             {"cast_id": "airforce", "role": "Air Force officer for the separate April offer, no real likeness", "named_in_line": "l5", "named_words": "Air Force"}],
    "beats": beats,
    "music": {"track_id": "tbd", "in_at_frame": 0, "ending": "real ending on the last frame", "edits_on_downbeats": False, "real_ending": True},
    "ending": {"last_line_id": "l6", "loops_to_frame_0": "the solicitation notice W911KB27RWP09 returns in frame 0's framing"},
    "length_s": LEN,
    "key_idea_metaphors": {"candidates": ["two waves locking in phase on a control scope", "a loop closing around plant, reactor and battery", "a cutaway trench showing the buried corridor"]},
    "notes": "Weighed three pictures for synchronize: a handshake, two gears meshing, two waves locking in phase; chose the waves because grid synchronization is phase matching.",
}
old_music = None
if len(sys.argv) > 1 and Path(sys.argv[1]).exists():
    old_music = json.loads(Path(sys.argv[1]).read_text()).get("music")
if old_music and old_music.get("track_id") not in (None, "tbd"):
    plan["music"] = old_music
(E / "scene_plan.json").write_text(json.dumps(plan, indent=1))

NOTICE_P = {"ref": "W911KB27RWP09", "title": "EIE490 MICROREACTOR",
            "subtitle": "SYNCHRONIZATION  EIELSON AFB 99702",
            "rows": ["NUCLEAR POWER AND STEAM", "BATTERY STORAGE", "MICROGRID, SCADA", "NEW UTILIDOR"]}
NOTICE_A = {"ref": "AFCEC-26-R-0006", "title": "AI DATA CENTERS",
            "subtitle": "DEPT OF THE AIR FORCE",
            "rows": ["JB ELMENDORF RICHARDSON", "EIELSON AFB", "CLEAR SFS"]}
kit = {
    "scenes": {
        "page": {"set": "office", "set_args": {},
                 "actors": [],
                 "props": [{"id": "nP", "type": "notice", "x": 540, "y": 700, "args": NOTICE_P}],
                 "events": [
                     {"prop": "nP", "act": "stamp", "at": {"line": "l1", "word": "third"},
                      "args": {"text": "POSTED", "sub": "DEC 23", "rot": -8, "x": 290, "y": 140}},
                     {"prop": "nP", "act": "stamp", "at": {"line": "l6", "word": "sixth"},
                      "args": {"text": "DUE JAN 6", "sub": "2 PM AKST, 2027", "rot": 6, "x": 285, "y": 200}}]},
        "map": {"set": "office", "set_args": {},
                "actors": [],
                "props": [{"id": "m", "type": "map", "x": 240, "y": 560, "args": {"w": 600}},
                          {"id": "chipR", "type": "chip", "x": 540, "y": 520, "args": {"text": "PLANNED MICROREACTOR"}}],
                "events": [
                    {"prop": "m", "act": "draw", "at": {"s": CUTS["s1b"]}},
                    {"prop": "chipR", "act": "show", "at": {"line": "l1", "word": "hookup"}},
                    {"prop": "m", "act": "pin", "at": {"line": "l1", "word": "Eielson"},
                     "args": {"place": "Eielson Air Force Base", "label": "EIELSON AFB"}}]},
        "corps": {"set": "office", "set_args": {},
                  "actors": [{"id": "corps", "cast": "official", "x": 330, "y": 1280, "facing": 1, "speaks": False, "emotion": "neutral"}],
                  "props": [{"id": "nC", "type": "notice", "x": 640, "y": 760, "scale": 1.2, "args": NOTICE_P}],
                  "events": [
                      {"actor": "corps", "gesture": "present", "at": {"line": "l3", "word": "call"}, "target": "prop:nC.center", "hold_s": 0.8},
                      {"actor": "corps", "gesture": "tap", "at": {"line": "l6", "word": "due"}, "target": "prop:nC.row3"}]},
        "april": {"set": "office", "set_args": {},
                  "actors": [{"id": "af", "cast": "official", "x": 330, "y": 1280, "facing": 1, "speaks": False, "emotion": "neutral"}],
                  "props": [{"id": "nA", "type": "notice", "x": 640, "y": 760, "scale": 1.2, "args": NOTICE_A}],
                  "events": [
                      {"actor": "af", "gesture": "present", "at": {"line": "l5", "word": "separate"}, "target": "prop:nA.center", "hold_s": 0.6},
                      {"prop": "nA", "act": "stamp", "at": {"line": "l5", "word": "April"},
                       "args": {"text": "APRIL 10", "sub": "AIR FORCE", "rot": -6}},
                      {"prop": "nA", "act": "highlight", "at": {"line": "l5", "word": "Eielson"}, "args": {"row": 2}}]},
        "grid": {"set": "office", "set_args": {},
                 "actors": [],
                 "props": [{"id": "g", "type": "chip", "x": 540, "y": 600, "args": {"text": "GRID"}}],
                 "events": [
                     {"prop": "g", "act": "show", "at": {"line": "l2", "word": "synchronize"}},
                     {"prop": "g", "act": "show", "at": {"line": "l2", "word": "coal-fired"}},
                     {"prop": "g", "act": "show", "at": {"line": "l3", "word": "microgrid"}},
                     {"prop": "g", "act": "show", "at": {"line": "l4", "word": "steam"}},
                     {"prop": "g", "act": "show", "at": {"line": "l4", "word": "utilidor"}}]},
    },
    "shots": {
        "s1a": {"scene": "page", "subject": "prop:nP.center", "camera": [{"dy": 90}]},
        "s1b": {"scene": "map", "subject": "prop:m.center", "camera": [{"dx": 90, "zoom": 1.8}]},
        "s2a": {"scene": "grid", "component": "V2Sync"},
        "s2b": {"scene": "grid", "component": "V2Plant"},
        "s3a": {"scene": "corps", "subject": "actor:corps.medium", "camera": [{"dx": 200}]},
        "s3b": {"scene": "grid", "component": "V2Grid"},
        "s4a": {"scene": "grid", "component": "V2Route"},
        "s4b": {"scene": "grid", "component": "V2Utilidor"},
        "s5a": {"scene": "april", "subject": "actor:af.medium", "camera": [{"dx": 200}]},
        "s5b": {"scene": "april", "subject": "prop:nA.center", "camera": [{"dx": -40, "dy": 120}]},
        "s6a": {"scene": "corps", "subject": "actor:corps.medium", "camera": [{"dx": 200}]},
        "s6b": {"scene": "page", "subject": "prop:nP.center", "camera": [{"dy": 90}]},
    },
    "captions": True, "tag": "ILLUSTRATION",
    "grade": {"warmth": 0.03, "vignette": 0.4, "grain": 0.04, "bloom": 0.3},
}
(E / "kit.json").write_text(json.dumps(kit, indent=1))
print("wrote", E / "scene_plan.json", E / "kit.json", "length", LEN)
