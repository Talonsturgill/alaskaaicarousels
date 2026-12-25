#!/usr/bin/env python3
"""Round 2: builds scene_plan.json and kit.json for 2026-12-24-velocity-2 from the locked voice_timing.json.
Run `python3 build_plan.py scene_plan.json` to keep the snapped cuts and the music of an existing plan."""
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
        if w["line"] == line - 1 and (w["norm"] == word.lower() or w["w"].lower().strip(".,") == word.lower()):
            k += 1
            if k == occ:
                return round(w["start_s"], 3)
    raise SystemExit(f"no word {word} in line {line}")


CUTS = {"s1a": 0.0, "s1b": 1.64, "s2a": 6.2, "s2b": 8.6, "s3a": 11.65, "s3b": 13.4,
        "s4a": 17.0, "s4b": 19.2, "s5a": 23.7, "s5b": 25.6}
OLD = None
if len(sys.argv) > 1 and Path(sys.argv[1]).exists():
    OLD = json.loads(Path(sys.argv[1]).read_text())
    if OLD.get("voice", {}).get("sha256") == T["voice_sha256"]:
        for b in OLD["beats"]:
            for l in b["lines"]:
                for s in l["shots"]:
                    if s["shot_id"] in CUTS:
                        CUTS[s["shot_id"]] = s["start_s"]
    else:
        OLD = None
ORDER = list(CUTS)
LEN = 31.1


def dur(sid):
    i = ORDER.index(sid)
    end = CUTS[ORDER[i + 1]] if i + 1 < len(ORDER) else LEN
    return round(end - CUTS[sid], 3)


def amb(sid):
    return {"type": "ambience", "what": "room tone under the voice", "at_s": CUTS[sid], "why": "bed only, no event"}


def sfx(kind, what, t, why):
    return {"type": "sfx", "kind": kind, "what": what, "at_s": t, "why": why, "gain_db": -24}


JCUT = {"s2a", "s3a", "s4a", "s5a"}


def shot(sid, line, *, purpose, sees, adds, who, verb, word, angle, framing, move, motivated, chars=(), labels=(),
         carry, transition="cut", sound=None, caption, hold=None):
    p = wt(line, word)
    d = {"shot_id": sid, "start_s": CUTS[sid], "duration_s": dur(sid), "purpose": purpose,
         "what_the_viewer_sees": sees, "what_it_adds_beyond_the_words": adds,
         "action": {"who": who, "verb": verb, "peak_s": p, "peak_word": word},
         "characters": list(chars), "props_and_labels": list(labels),
         "camera": {"angle": angle, "move": move, "motivated_by": motivated, "easing": "ease in out"},
         "carry_into_next_cut": carry,
         "transition": "J cut, the new line starts under the old picture" if sid in JCUT else transition, "sound": [sound] if sound else [amb(sid)],
         "caption_chunk": caption, "framing": framing, "scene": "corps" if sid == "s3a" else "grid"}
    if hold:
        d["hold"] = hold
    seen = [p]
    for lb in d["props_and_labels"]:  # one visual signal per word: a label on the action's word is the action
        if "at_s" in lb and any(abs(lb["at_s"] - t) < 0.15 for t in seen):
            del lb["at_s"]
        elif "at_s" in lb:
            seen.append(lb["at_s"])
    return d


def lab(i, words, text, line, word):
    return {"id": i, "carries_words": words, "text_on_screen": text, "at_s": wt(line, word)}


CORPS = dict(cast_id="corps", objective="hire a builder to tie the planned reactor into the base grid",
             obstacle="the base's coal plant runs in the same frame and the new work has to run in step with it",
             entrance="E1", entrance_why="already holding up the call mid-action when we cut in, a moving hold")

L = N["lines"]
lines = [
    {"line_id": "l1", "text": L[0], "accent_word": "Eielson", "accent_word_s": wt(1, "Eielson"),
     "claim_ids": ["C31", "C32", "C33", "C36"], "shots": [
        shot("s1a", 1, purpose="stop the thumb on the number: fourteen days, a bid window, the base and the job",
             sees="a huge 14 DAYS TO BID over EIELSON AFB and REACTOR GRID HOOKUP; the 14 day bar from DEC 23 fills to JAN 6 and the deadline dot lights",
             adds="the record number W911KB27RWP09 and the calendar dates DEC 23 and JAN 6",
             who="fourteen day bar", verb="fills to the deadline dot", word="bid", angle="insert", framing="medium",
             move="hold steady on the number", motivated="the bar fills to the dot",
             labels=[lab("n14", "Fourteen days", "14 DAYS TO BID", 1, "Fourteen"),
                     lab("rec", "bid", "W911KB27RWP09", 1, "bid")],
             carry="the reactor words carry into the dashed reactor site", caption="14 days to bid"),
        shot("s1b", 1, purpose="show the base, where the planned reactor would sit and the hookup that is missing",
             sees="an overhead of the base: runway, buildings and the coal plant; a dashed SMR site outlines, a pin drops on EIELSON AFB, the base grid lights and a dashed HOOKUP? line crawls from the reactor site to the grid",
             adds="runway, buildings and coal plant layout, and that the hookup line does not exist yet",
             who="map pin", verb="drops on Eielson", word="Eielson", angle="overhead", framing="wide",
             move="slow push in on the base", motivated="the pin names the place",
             labels=[lab("smr", "planned reactor", "PLANNED REACTOR", 1, "reactor"),
                     lab("pin", "Eielson Air Force Base", "EIELSON AFB", 1, "Eielson"),
                     lab("hk", "grid hookup", "HOOKUP?", 1, "hookup")],
             hold="the pin holds on the base while the hookup line crawls",
             carry="the reactor and the coal plant become the two waves", caption="Eielson AFB",
             sound=sfx("drop", "pin drop on the base", wt(1, "Eielson"), "the place lands"))]},
    {"line_id": "l2", "text": L[1], "accent_word": "step", "accent_word_s": wt(2, "step"),
     "claim_ids": ["C35"], "shots": [
        shot("s2a", 2, purpose="show the hard part as a machine problem: two waves that must lock in phase",
             sees="the base grid scope: the dashed cyan reactor wave drifts against the amber coal plant wave and locks onto it, the IN STEP lamp lights green",
             adds="that running in step means matching phase on one grid scope",
             who="reactor wave", verb="locks onto the coal plant wave", word="step", angle="close", framing="close",
             move="slow push in on the scope", motivated="the waves converge",
             labels=[lab("lamp", "run in step", "IN STEP", 2, "step")],
             carry="the amber wave color carries into the coal plant", caption="Run in step",
             sound=sfx("beep", "lock tone as the lamp lights", wt(2, "step"), "the two waves lock")),
        shot("s2b", 2, purpose="name the stake: the coal plant is what heats and powers the base today",
             sees="the coal plant fires, smoke rises; a steam header to the base buildings glows BASE HEAT, then the power line lights their windows BASE POWER",
             adds="the stake on screen: base buildings warmed and lit by that plant, a steam header and a power line",
             who="coal plant", verb="fires and feeds the base", word="coal", angle="wide", framing="wide",
             move="slow push in on the plant", motivated="the furnace fires",
             labels=[lab("coal", "coal plant", "COAL PLANT", 2, "coal"),
                     lab("heat", "heat", "BASE HEAT", 2, "heat"),
                     lab("pow", "power", "BASE POWER", 2, "power")],
             carry="the coal plant stands beside the officer in the next room", caption="Base heat and power",
             transition="match cut on the amber wave to the amber plant", hold="the plant holds while heat and power light the base")]},
    {"line_id": "l3", "text": L[2], "accent_word": "microgrid", "accent_word_s": wt(3, "microgrid"),
     "claim_ids": ["C31", "C34"], "shots": [
        shot("s3a", 3, purpose="put the Army Corps contracting officer on screen issuing the call",
             sees="the Army Corps officer holds up the BID CALL EIE490 card beside the running coal plant",
             adds="the call's project code EIE490 and the coal plant in the officer's way",
             who="Army Corps officer", verb="holds up the bid call", word="call", angle="medium", framing="medium wide",
             move="slow push in on the officer", motivated="the officer holds up the call",
             chars=[dict(CORPS, acts_on_words="call", verb="holds up the bid call", peak_s=wt(3, "call"))],
             labels=[lab("card", "call", "BID CALL EIE490", 3, "call")],
             carry="the card's pieces become the schematic's nodes", caption="Army Corps call"),
        shot("s3b", 3, purpose="build the new grid pieces in the order the line names them",
             sees="the grid schematic: COAL and a dashed SMR node; BATTERY drops in with its inverter building, the MICROGRID loop closes around them, a SCADA node takes the loop",
             adds="the inverter building beside the battery and how the pieces close in one loop",
             who="microgrid loop", verb="closes around coal, reactor and battery", word="microgrid", angle="wide",
             framing="wide", move="slow push in on the loop", motivated="the loop closes",
             labels=[lab("bat", "battery storage", "BATTERY", 3, "storage"),
                     lab("inv", "battery storage", "+ INVERTER BLDG", 3, "storage"),
                     lab("mg", "microgrid", "MICROGRID", 3, "microgrid"),
                     lab("sc", "SCADA controls", "SCADA", 3, "SCADA")],
             hold="the closed loop holds while SCADA comes on", carry="the SMR node carries into the side view",
             caption="Battery and microgrid",
             transition="cut on the card's pieces to the nodes")]},
    {"line_id": "l4", "text": L[3], "accent_word": "utilidor", "accent_word_s": wt(4, "utilidor"),
     "claim_ids": ["C33", "C38"], "shots": [
        shot("s4a", 4, purpose="show the obstacle in frame: open frozen ground between reactor and base",
             sees="side view: the dashed SMR on the left, base buildings on the right; a POWER line and then a STEAM line leave the reactor and stop dead at a red break, NO PATH",
             adds="the open frozen ground between the reactor site and the base where nothing runs yet",
             who="steam line", verb="runs out and stops at the break", word="steam", angle="medium", framing="medium",
             move="slow push in on the break", motivated="the lines stop",
             labels=[lab("pw", "reactor electricity", "POWER", 4, "electricity"),
                     lab("stm", "steam", "STEAM", 4, "steam"),
                     lab("np", "would still need", "NO PATH", 4, "would")],
             carry="the ground at the break opens into the cross section", caption="Power and steam"),
        shot("s4b", 4, purpose="open the ground to show what a utilidor is and the lines above it",
             sees="the soil cuts away to a concrete utilidor carrying a steam pipe and power cables, then an OVERHEAD line strings across three poles and the steam starts to flow",
             adds="that a utilidor is a buried concrete corridor and that the new lines also run overhead on poles",
             who="utilidor", verb="cuts into the soil", word="utilidor", angle="close", framing="close",
             move="slow push in on the trench", motivated="the cutaway opens",
             labels=[lab("ut", "new utilidor", "NEW UTILIDOR", 4, "utilidor"),
                     lab("oh", "new power lines", "OVERHEAD", 4, "lines")],
             carry="the steam pipe's flow carries into the bids dropping", caption="New utilidor",
             hold="the open trench holds while the overhead line strings",
             transition="cut into the ground at the break",
             sound=sfx("rumble", "soil gives way as the utilidor cuts in", wt(4, "utilidor"), "the ground opens"))]},
    {"line_id": "l5", "text": L[4], "accent_word": "sixth", "accent_word_s": wt(5, "sixth"),
     "claim_ids": ["C32", "C37"], "shots": [
        shot("s5a", 5, purpose="show the builders' move: sealed bids going into the solicitation's box",
             sees="three sealed BID envelopes drop one by one into a slot box marked W911KB27RWP09, the third lands and the lamp lights",
             adds="the solicitation number on the box the bids go into",
             who="third sealed bid", verb="drops into the slot", word="bid", angle="insert", framing="medium",
             move="slow push in on the slot", motivated="the bids drop",
             labels=[lab("env", "bid", "BID", 5, "bid")],
             carry="the slot's lamp hands off to the deadline dot", caption="Builders must bid",
             sound=sfx("hit", "envelope thump into the box", wt(5, "bid"), "the bid lands")),
        shot("s5b", 5, purpose="land the deadline at key number size and loop to the opening frame",
             sees="frame 0's layout again with the bar full: JAN 6 slams in huge, 2 PM and AK TIME follow, JANUARY 6TH, 2027 under them, then the bar drains back to frame 0's empty state",
             adds="the year 2027 and the full fourteen day bar from DEC 23",
             who="deadline", verb="slams onto the full bar", word="sixth", angle="close", framing="medium",
             move="hold steady on the deadline", motivated="the deadline lands",
             labels=[lab("due", "January sixth", "JAN 6", 5, "sixth"),
                     lab("two", "two in the afternoon", "2 PM", 5, "two"),
                     lab("ak", "Alaska time", "AK TIME", 5, "Alaska")],
             hold="payoff hold on JAN 6, 2 PM AK TIME", transition="cut back to frame 0 framing",
             carry="the fourteen day bar and W911KB27RWP09 in frame 0's framing", caption="Jan 6, 2 PM",
             sound=sfx("chime", "payoff chime as the deadline lands", wt(5, "sixth"), "the deadline lands"))]},
]

links = ["BUT", "THEREFORE", "BUT", "THEREFORE", None]
summ = json.loads((E / "beats.json").read_text())["beats"]
beats = [{"beat_id": f"b{i+1}", "summary": summ[i]["summary"], "link_to_next": links[i] or "END", "lines": [lines[i]]}
         for i in range(5)]
for l in lines:
    i = int(l["line_id"][1:]) - 1
    l["start_s"] = T["lines"][i]["start_s"]
    l["end_s"] = T["lines"][i]["end_s"]

plan = {
    "film_id": "2026-12-24-velocity-2", "edition": "2026-12-24-velocity-2", "fps": 30,
    "proposition": "Builders have fourteen days to bid on tying Eielson's planned reactor into a base grid that its own coal plant heats and powers.",
    "payoff_frame": "Frame 0's layout with the fourteen day bar full and JAN 6, 2 PM AK TIME at key number size.",
    "hook_question": "What has to be built before a planned reactor can feed Eielson's grid?",
    "hook_answered_at_s": wt(3, "microgrid"),
    "voice": {"sha256": T["voice_sha256"], "timing": "voice_timing.json", "lead_s": T["lead_s"], "gap_s": T["gap_s"]},
    "stake": {"words": "reactor", "on_screen_s": wt(1, "reactor"), "shot_id": "s1b"},
    "protagonist": {"cast_id": "corps", "named_in_line": "l3", "objective": CORPS["objective"], "obstacle": CORPS["obstacle"]},
    "cast": [{"cast_id": "corps", "role": "Army Corps contracting officer, no real likeness", "named_in_line": "l3",
              "named_words": "Army Corps"}],
    "beats": beats,
    "music": {"track_id": "tbd", "in_at_frame": 0, "ending": "real ending on the last frame", "edits_on_downbeats": False},
    "ending": {"last_line_id": "l5", "loops_to_frame_0": "the fourteen day bar and W911KB27RWP09 return to frame 0's framing and empty state"},
    "length_s": LEN,
    "key_idea_metaphors": {"candidates": ["two waves locking in phase on a grid scope", "a loop closing around plant, reactor and battery",
                                          "power and steam stopping dead at open ground", "a cutaway trench showing the buried corridor"]},
    "notes": "Round 2. One officer, one office. Every text is drawn by the shot at 64 px or more inside x 120 to 900, y 240 to 1248; the kit tag is hidden and each illustrative shot draws ILLUSTRATION at 64 px.",
}
if OLD and OLD.get("music", {}).get("track_id") not in (None, "tbd"):
    plan["music"] = OLD["music"]
(E / "scene_plan.json").write_text(json.dumps(plan, indent=1))

grid_events = [{"prop": "g", "act": "show", "at": {"line": f"l{ln}", "word": w}}
               for ln, w in [(1, "bid"), (1, "Eielson"), (2, "step"), (2, "coal"), (3, "microgrid"), (4, "steam"),
                             (4, "utilidor"), (5, "bid"), (5, "sixth")]]
kit = {
    "scenes": {
        "grid": {"set": "office", "set_args": {}, "actors": [],
                 "props": [{"id": "g", "type": "chip", "x": 540, "y": 600, "args": {"text": "GRID"}}],
                 "events": grid_events},
        "corps": {"set": "office", "set_args": {},
                  "actors": [{"id": "corps", "cast": "official", "x": 300, "y": 1280, "facing": 1, "speaks": False,
                              "emotion": "neutral"}],
                  "props": [],
                  "events": [{"actor": "corps", "gesture": "holdup", "at": {"line": "l3", "word": "call"}, "hold_s": 0.8}]},
    },
    "shots": {
        "s1a": {"scene": "grid", "component": "V2Cal"},
        "s1b": {"scene": "grid", "component": "V2Base"},
        "s2a": {"scene": "grid", "component": "V2Sync"},
        "s2b": {"scene": "grid", "component": "V2Plant"},
        "s3a": {"scene": "corps", "subject": "actor:corps.medium", "component": "V2Corps"},
        "s3b": {"scene": "grid", "component": "V2Grid"},
        "s4a": {"scene": "grid", "component": "V2Gap"},
        "s4b": {"scene": "grid", "component": "V2Utilidor"},
        "s5a": {"scene": "grid", "component": "V2Bid"},
        "s5b": {"scene": "grid", "component": "V2Cal"},
    },
    "captions": True, "tag": "",
    "grade": {"warmth": 0.03, "vignette": 0.35, "grain": 0.04, "bloom": 0.3},
}
(E / "kit.json").write_text(json.dumps(kit, indent=1))
print("wrote", E / "scene_plan.json", E / "kit.json", "length", LEN)
