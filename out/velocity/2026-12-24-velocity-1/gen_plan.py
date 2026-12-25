"""Writes scene_plan.json and kit.json for 2026-12-24-velocity-1 from the locked voice_timing.json."""
import json, sys
from pathlib import Path

ED = "2026-12-24-velocity-1"
D = Path("out/velocity") / ED
T = json.load(open(f"out/{ED}/room/voice_timing.json"))
W = T["words"]


def wt(line, word, occ=1):
    n = 0
    for w in W:
        if w["line"] == line - 1 and w["norm"] == word.lower().replace("'", ""):
            n += 1
            if n == occ:
                return round(w["start_s"], 3)
    for w in W:
        if w["line"] == line - 1 and w["w"].lower().strip(".,") == word.lower():
            n += 1
            if n == occ:
                return round(w["start_s"], 3)
    raise SystemExit(f"no word {word} in line {line}")


L = {i + 1: l for i, l in enumerate(T["lines"])}

# shot table: id, line, start word (or seconds), angle, framing, move
S = [
    # id, line, start_s, angle, framing, move
    ("s1a", 1, 0.0, "wide", "wide", "slow push"),
    ("s1b", 2 - 1, wt(1, "face"), "insert", "insert", "creep"),
    ("s2a", 2, wt(2, "the"), "close", "close", "hold"),
    ("s2b", 2, wt(2, "filed"), "wide", "wide", "truck"),
    ("s3a", 3, wt(3, "means"), "overhead", "overhead", "hold"),
    ("s3b", 3, wt(3, "vehicles"), "insert", "insert", "creep"),
    ("s4a", 4, wt(4, "the"), "medium", "medium", "slow push"),
    ("s4b", 4, wt(4, "including"), "wide", "wide", "truck"),
    ("s5a", 5, wt(5, "BLM"), "close", "close", "hold"),
    ("s5b", 5, wt(5, "two"), "insert", "insert", "creep"),
    ("s6a", 6, wt(6, "Still") + 0.19, "medium", "medium wide", "truck"),
    ("s6b", 6, wt(6, "comment") - 0.74, "wide", "wide", "hold"),
]
starts = [s[2] for s in S] + [T["length_s"]]


def sfx(kind, what, at, why):
    return {"type": "sfx", "kind": kind, "what": what, "at_s": at, "why": why, "gain_db": -26}


def amb(what, at):
    return {"type": "ambience", "what": what, "at_s": at, "why": "room tone under the voice, no event"}


def ch(cid, word, verb, peak, obj, obs, why, line=None):
    return {"cast_id": cid, "acts_on_words": word, "verb": verb, "peak_s": peak, "objective": obj,
            "obstacle": obs, "entrance": "E1", "entrance_why": why}


def lab(i, words, text=None, at=None):
    d = {"id": i, "carries_words": words}
    if text:
        d["text_on_screen"] = text
        d["at_s"] = at
    return d


RIDER_OBJ = "keep riding the BLM land he has always used"
RIDER_OBS = "a proposed federal rule that redefines what counts as an off-highway vehicle"

detail = {
    "s1a": dict(
        purpose="Open on the number and the place, the rider who stands to lose, by three seconds",
        sees="A coded Alaska map over a grid of seventy acre squares that light on seventy, a snowmachine rider rolling in below",
        adds="The seventy squares make the acreage countable and BLM's own count is named as the source",
        action=("the acreage grid", "lights square by square to seventy", wt(1, "seventy"), "seventy"),
        chars=[ch("rider", "riders", "throttles forward", wt(1, "riders"), RIDER_OBJ, RIDER_OBS, "the rider is on screen from frame 0 so the first frame reads as a still")],
        props=[lab("map", "Alaska"), lab("acres", "seventy million acres", "70 MILLION ACRES BY BLM'S COUNT", wt(1, "acres"))],
        carry="the orange acreage grid carries into the rule document",
        sound=sfx("whoosh", "snowmachine pass", wt(1, "riders"), "the rider throttles forward on riders"),
        caption="ALASKA RIDERS",
        hold="hold the map while the grid counts to seventy and the stake label lands"),
    "s1b": dict(
        purpose="Show the rule itself, a real Federal Register heading with its RIN",
        sees="The top of a Federal Register page, Off-Highway Vehicles, a red PROPOSED RULE stamp landing on proposed",
        adds="The page shows the RIN 1004-AF55 and that it is the Interior Department's Bureau of Land Management",
        action=("the red stamp", "strikes PROPOSED RULE onto the page", wt(1, "proposed"), "proposed"),
        chars=[],
        props=[lab("page", "rule"), lab("rin", "federal", "RIN 1004-AF55", wt(1, "federal"))],
        carry="the page stays as the camera closes on its definition",
        sound=sfx("stamp", "rubber stamp", wt(1, "proposed"), "the stamp strikes on proposed"),
        caption="A PROPOSED FEDERAL RULE",
        hold="hold the page heading so the RIN reads"),
    "s2a": dict(
        purpose="Put the definition paragraph in front of the reader with its filing date",
        sees="The definition paragraph of the rule, a yellow highlight sweeping its first words and a FILED DEC 23 stamp",
        adds="The quoted paragraph is the rule's own text and the filing stamp dates it",
        action=("the highlighter", "sweeps across the definition paragraph", wt(2, "definition"), "definition"),
        chars=[],
        props=[lab("para", "definition"), lab("filed", "filed December twenty third", "FILED DEC 23", wt(2, "filed"))],
        carry="the highlighted words become the machines on the tundra",
        sound=sfx("stamp", "filing stamp", wt(2, "filed"), "the filing stamp lands on filed"),
        caption="FILED DECEMBER 23RD"),
    "s2b": dict(
        purpose="Show the definition reaching both kinds of machine on the same tundra line",
        sees="A twilight tundra line, the rider on a snowmachine, then a driverless ground robot rolling in, then a drone lifting off",
        adds="Rider, ground robot and drone share one ground line under the label on or immediately over land",
        action=("the ground robot", "rolls onto the tundra line beside the rider", wt(2, "unmanned"), "unmanned"),
        chars=[ch("rider", "manned", "rides into the line", wt(2, "manned"), RIDER_OBJ, RIDER_OBS, "the rider returns so the viewer sees who the rule touches"),
               ch("robot", "unmanned", "rolls up beside the rider", wt(2, "unmanned"), "do its survey run on the tundra", "nobody is aboard to answer for it", "the robot is the new machine the definition names")],
        props=[lab("drone", "motorized vehicle"), lab("over", "vehicle", "ON OR IMMEDIATELY OVER LAND", wt(2, "vehicle"))],
        carry="the robot carries into the overhead view",
        sound=amb("wind over snow", wt(2, "filed")),
        caption="MANNED OR UNMANNED",
        hold="hold the three machines on one line so the viewer reads them together"),
    "s3a": dict(
        purpose="Show the self-driving machine doing its own job with nobody aboard",
        sees="Overhead, the ground robot alone on snow, its sensor rings sweeping out as it steers itself along a track",
        adds="The empty seat and the sensor sweep show there is no driver at all",
        action=("the ground robot", "sweeps its sensors and steers itself", wt(3, "self-driving"), "self-driving"),
        chars=[ch("robot", "self-driving", "steers itself along its track", wt(3, "self-driving"), "do its survey run on the tundra", "nobody is aboard to answer for it", "the robot carries over from the tundra line")],
        props=[lab("track", "vehicles")],
        carry="the robot's track becomes the underline in the rule text",
        sound=amb("motor hum", wt(3, "means")),
        caption="NO DRIVER ABOARD"),
    "s3b": dict(
        purpose="Show the exact phrase the proposal uses so the claim is the document's own",
        sees="The rule text again, the phrase including unmanned and self-driving vehicles underlined in orange",
        adds="The underline marks the phrase as quoted Federal Register text, never a stated reason",
        action=("the orange underline", "draws under the quoted phrase", wt(3, "proposal"), "proposal"),
        chars=[],
        props=[lab("quote", "proposal"), lab("fr", "machines", "FEDERAL REGISTER TEXT", wt(3, "machines"))],
        carry="the page turns to its list of exclusions",
        sound=amb("paper room tone", wt(3, "vehicles")),
        caption="NAMED IN THE PROPOSAL"),
    "s4a": dict(
        purpose="Count the seven exclusions so the turn has a number the eye can check",
        sees="A panel of seven rows dropping in on seven, each taking a grey EXCLUDED tab, two rows named emergency use and powered wheelchairs",
        adds="Two more exclusions the voice skips, official use and qualifying e-bikes, are named on the rows",
        action=("the seven rows", "drop into the exclusions panel", wt(4, "seven"), "seven"),
        chars=[],
        props=[lab("rows", "seven exclusions"), lab("head", "definition", "EXCLUDED FROM THE DEFINITION", wt(4, "definition"))],
        carry="the emergency row becomes the ambulance",
        sound=sfx("tick", "rows clicking in", wt(4, "seven"), "the rows drop in on seven"),
        caption="SEVEN EXCLUSIONS"),
    "s4b": dict(
        purpose="Show two excluded machines on the same ground the rule covers",
        sees="An ambulance on the tundra road with its lights flashing, then a powered wheelchair rolling on, each ringed as excluded",
        adds="The ring marks both as outside the vehicle definition while the rider's machines are inside it",
        action=("the ambulance", "flashes its lights on the road", wt(4, "emergency", 2), "emergency"),
        chars=[],
        props=[lab("ambulance", "emergency vehicles"), lab("chair", "powered wheelchairs"), lab("not", "use", "NOT COUNTED AS OHVS", wt(4, "and"))],
        carry="the road leads to the agency's email",
        sound=amb("wind and siren far off", wt(4, "including")),
        caption="EMERGENCY USE, WHEELCHAIRS",
        hold="hold the road so the ambulance and the wheelchair both read"),
    "s5a": dict(
        purpose="Show the agency acting, its email leaving for the corporations",
        sees="A sealed envelope with the BLM seal folding shut and launching upward",
        adds="The seal names the sender as the agency and the launch shows the offer going out",
        action=("the BLM envelope", "seals and launches upward", wt(5, "email"), "email"),
        chars=[],
        props=[lab("envelope", "email")],
        carry="the envelope becomes one of two hundred lights",
        sound=sfx("paper", "envelope launch", wt(5, "email"), "the envelope seals and launches on email"),
        caption="BY EMAIL"),
    "s5b": dict(
        purpose="Make about two hundred corporations countable as a grid that lights up",
        sees="A grid of two hundred dots lighting one by one as envelopes reach them, ABOUT 200 above it",
        adds="The grid shows the scale of the outreach, each dot one corporation, the dots illustrative",
        action=("the dot grid", "lights as the envelopes land", wt(5, "Corporations"), "Corporations"),
        chars=[],
        props=[lab("grid", "Alaska Native Corporations"), lab("about", "about two hundred", "ABOUT 200", wt(5, "hundred"))],
        carry="the lit grid gives way to the riders who can answer too",
        sound=amb("soft room tone", wt(5, "two")),
        caption="ABOUT 200 CORPORATIONS",
        hold="hold the lit grid so the count reads"),
    "s6a": dict(
        purpose="Show who can comment, a rider, a drone flyer and a field worker acting on the land",
        sees="The rider rides, a drone flies over the ridge, a field worker in a hard hat walks the line with a survey staff",
        adds="Three different users of the same BLM ground, each acting on its own word",
        action=("the rider", "rides along the tundra line", wt(6, "rides"), "rides"),
        chars=[ch("rider", "rides", "rides along the line", wt(6, "rides"), RIDER_OBJ, RIDER_OBS, "the rider returns as one of the people who can answer"),
               ch("worker", "works", "walks the line with a survey staff", wt(6, "works"), "finish the survey before dark", "the same rule covers the ground she works", "the worker is named in this line")],
        props=[lab("drone2", "flies")],
        carry="the rider parks where the film began, on the map",
        sound=amb("wind over snow", wt(6, "Still") + 0.19),
        caption="RIDE, FLY OR WORK HERE"),
    "s6b": dict(
        purpose="Answer the hook with the dated next step on the same map the film opened on",
        sees="The opening Alaska map and acreage grid, the comment window bar filling, FEB 26 stamped over it, the rider parked below",
        adds="The stamp gives the deadline year and the map returns to frame 0 for the loop",
        action=("the comment stamp", "lands FEB 26 on the comment window", wt(6, "February"), "February"),
        chars=[ch("rider", "February", "looks up at the stamp", wt(6, "February"), RIDER_OBJ, RIDER_OBS, "the rider is back where frame 0 has him")],
        props=[lab("window", "comment"), lab("map", "land")],
        carry="the map and grid match frame 0 for the loop",
        sound=sfx("stamp", "deadline stamp", wt(6, "February"), "the deadline stamp lands on February"),
        caption="COMMENT BY FEBRUARY 26TH",
        hold="payoff hold on the comment window and FEB 26 stamp to the last frame, no camera move"),
}

shots_by_line = {i: [] for i in range(1, 7)}
for k, (sid, line, st, angle, framing, move) in enumerate(S):
    dur = round(starts[k + 1] - st, 3)
    d = detail[sid]
    who, verb, pk, pw = d["action"]
    shot = {
        "shot_id": sid, "start_s": round(st, 3), "duration_s": dur, "purpose": d["purpose"],
        "what_the_viewer_sees": d["sees"], "what_it_adds_beyond_the_words": d["adds"],
        "action": {"who": who, "verb": verb, "peak_s": pk, "peak_word": pw},
        "characters": d["chars"], "props_and_labels": d["props"],
        "camera": {"angle": angle, "move": move, "motivated_by": "follows the action toward its peak word", "easing": "inOut"},
        "framing": framing, "scene": {"s1a": "map", "s6b": "map", "s1b": "doc", "s2a": "doc", "s3b": "doc"}.get(sid, sid),
        "carry_into_next_cut": d["carry"], "transition": {"s2b": "match cut", "s3a": "match cut", "s4b": "match cut", "s5b": "match cut", "s6b": "match cut"}.get(sid, "cut"), "sound": [d["sound"]], "caption_chunk": d["caption"],
    }
    if "hold" in d:
        shot["hold"] = d["hold"]
    shots_by_line[line].append(shot)

accent = {1: ("seventy", 1), 2: ("unmanned", 1), 3: ("self-driving", 1), 4: ("seven", 1), 5: ("email", 1), 6: ("February", 1)}
claims = {1: ["C23"], 2: ["C15", "C16"], 3: ["C17"], 4: ["C18"], 5: ["C19"], 6: ["C20"]}
links = ["BUT", "THEREFORE", "BUT", "BUT", "BUT", "END"]
beats_src = json.load(open(D / "beats.json"))["beats"]
beats = []
for i in range(1, 7):
    l = L[i]
    aw, occ = accent[i]
    beats.append({"beat_id": f"b{i}", "summary": beats_src[i - 1]["summary"], "link_to_next": links[i - 1],
                  "lines": [{"line_id": f"l{i}", "text": l["text"], "start_s": l["start_s"], "end_s": l["end_s"],
                             "accent_word": aw, "accent_word_s": wt(i, aw, occ), "claim_ids": claims[i],
                             "shots": shots_by_line[i]}]})

old = {}
if (D / "scene_plan.json").exists():
    old = json.load(open(D / "scene_plan.json")).get("music") or {}
plan = {
    "film_id": ED, "edition": ED, "fps": 30,
    "proposition": json.load(open(D / "brief.json"))["proposition"],
    "payoff_frame": json.load(open(D / "brief.json"))["payoff_frame"],
    "hook_question": "What does a new federal vehicle rule mean for Alaska riders on BLM land?",
    "hook_answered_at_s": wt(6, "February"),
    "voice": {"sha256": T["voice_sha256"], "timing": f"out/{ED}/room/voice_timing.json", "lead_s": T["lead_s"], "gap_s": T["gap_s"]},
    "stake": {"words": "seventy million acres", "on_screen_s": wt(1, "acres"), "shot_id": "s1a"},
    "protagonist": {"cast_id": "rider", "named_in_line": "l1", "objective": RIDER_OBJ, "obstacle": RIDER_OBS},
    "cast": [{"cast_id": "rider", "role": "an Alaska snowmachine rider on BLM land", "named_in_line": "l1", "named_words": "riders"},
             {"cast_id": "robot", "role": "a driverless ground robot, the unmanned vehicle", "named_in_line": "l2", "named_words": "unmanned"},
             {"cast_id": "worker", "role": "a field worker on BLM land", "named_in_line": "l6", "named_words": "works"}],
    "beats": beats,
    "music": old or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": False},
    "ending": {"last_line_id": "l6", "loops_to_frame_0": "the Alaska map, the acreage grid and the rider parked below match frame 0"},
    "length_s": T["length_s"],
    "key_idea_metaphors": {"candidates": [
        "one tundra line where a rider, a ground robot and a drone stand together under one definition",
        "a rule page with the definition highlighted and its exclusions counted out",
        "a map that fills with BLM's own acreage count and ends with the comment deadline stamped on it"],
        "chosen": "all three, one per beat group, the tundra line carrying the turn"},
    "notes": "Weighed three pictures for the key idea. Map and acreage grid are illustrative, no BLM boundaries drawn. Voice locked over budget at 145 wpm and 37.28 s.",
}
json.dump(plan, open(D / "scene_plan.json", "w"), indent=1)

# kit: one scene per composition, a chip offscreen whose show events mark each shot's peak
scenes = {}
ev_by_scene = {}
for line, shots in shots_by_line.items():
    for s in shots:
        sc = s["scene"]
        pw = s["action"]["peak_word"]
        occ = 2 if s["shot_id"] == "s4b" else 1
        ev_by_scene.setdefault(sc, []).append({"prop": "mark", "act": "show", "at": {"line": f"l{line}", "word": pw, **({"occurrence": occ} if occ > 1 else {})}})
for sc, evs in ev_by_scene.items():
    scenes[sc] = {"set": "office", "set_args": {}, "actors": [],
                  "props": [{"id": "mark", "type": "chip", "x": -600, "y": -600, "args": {"text": "OHV", "fill": "#E2563E"}}],
                  "events": evs}
kit = {"scenes": scenes,
       "shots": {s["shot_id"]: {"scene": s["scene"], "component": "V1Ohv"} for ss in shots_by_line.values() for s in ss},
       "captions": True, "tag": "ILLUSTRATION",
       "grade": {"warmth": 0.04, "vignette": 0.4, "grain": 0.04, "bloom": 0.3}}
json.dump(kit, open(D / "kit.json", "w"), indent=1)
print("ok", len(S), "shots")
