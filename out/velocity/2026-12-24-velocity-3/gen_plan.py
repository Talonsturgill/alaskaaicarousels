"""Writes scene_plan.json and kit.json for 2026-12-24-velocity-3 from the locked voice_timing.json.
Run from the worktree root. Keeps an existing plan's music block (video_kit.py music writes it)."""
import json
from pathlib import Path

ED = "2026-12-24-velocity-3"
D = Path("out/velocity") / ED
T = json.load(open(f"out/{ED}/room/voice_timing.json"))
W = T["words"]


def wt(line, word, occ=1):
    n = 0
    for w in W:
        if w["line"] == line - 1 and (w["norm"] == word.lower().replace("'", "") or w["w"].lower().strip(".,") == word.lower()):
            n += 1
            if n == occ:
                return round(w["start_s"], 3)
    raise SystemExit(f"no word {word} in line {line}")


L = {i + 1: l for i, l in enumerate(T["lines"])}

# id, line, start_s, angle, framing, move, scene
S = [
    ("s1a", 1, 0.0, "wide", "wide", "slow push", "slope"),
    ("s1b", 1, wt(1, "cubic"), "insert", "insert", "creep", "rockface"),
    ("s2a", 2, wt(2, "a"), "medium", "medium", "hold", "slide"),
    ("s2b", 2, wt(2, "highway"), "overhead", "overhead", "hold", "roadmap"),
    ("s3a", 3, wt(3, "twenty"), "insert", "insert", "creep", "calendar"),
    ("s3b", 3, wt(3, "geologist"), "medium", "medium", "truck", "field"),
    ("s3c", 3, round(wt(3, "Corax") - 0.10, 3), "wide", "wide", "hold", "hangar"),
    ("s4a", 4, round(L[4]["start_s"] + 0.20, 3), "medium", "medium wide", "truck", "crew"),
    ("s4b", 4, round(wt(4, "covered") - 0.14, 3), "overhead", "overhead", "hold", "survey"),
    ("s5a", 5, round(L[5]["start_s"] + 0.20, 3), "medium", "medium", "slow push", "billmeier"),
    ("s5b", 5, wt(5, "remote"), "close", "close", "creep", "dock"),
    ("s6a", 6, round(L[6]["start_s"] + 0.21, 3), "insert", "insert", "hold", "rule"),
    ("s6b", 6, wt(6, "eight"), "wide", "wide", "hold", "slope"),
]
LEN = round(T["length_s"] + 1.34, 2)  # deck_reel lays the last line only when the film runs 1.3 s past it
starts = [s[2] for s in S] + [LEN]


def sfx(kind, what, at, why):
    return {"type": "sfx", "kind": kind, "what": what, "at_s": at, "why": why, "gain_db": -32}


def amb(what, at):
    return {"type": "ambience", "what": what, "at_s": at, "why": "room tone under the voice, no event"}


def ch(cid, word, verb, peak, obj, obs, why):
    return {"cast_id": cid, "acts_on_words": word, "verb": verb, "peak_s": peak, "objective": obj,
            "obstacle": obs, "entrance": "E1", "entrance_why": why}


def lab(i, words, text=None, at=None):
    d = {"id": i, "carries_words": words}
    if text:
        d["text_on_screen"] = text
        d["at_s"] = at
    return d


TOWN_OBJ = "keep its one way in and out, its power and its homes"
TOWN_OBS = "an estimated 130 million cubic yards of unstable rock on the mountain above it"
SCI_OBJ = "measure how fast the mountain above the town is moving"
SCI_OBS = "a slope too big and too dangerous to walk every week"
DRONE_OBJ = "fly the slope on schedule with nobody on site"
DRONE_OBS = "routine flight out of the pilot's sight is not yet allowed"
BILL_OBJ = "put remotely operated drone docks beside unstable mountains"
BILL_OBS = "routine flights beyond visual line of sight wait on a proposed rule"

detail = {
    "s1a": dict(
        purpose="Open on the number and the town under it, the stake said and counted by three seconds",
        sees="A slope cross-section, a small town of lit houses at the foot of a mountain, an orange rock mass outlined above it with a volume counter landing on 130 MILLION CU YD",
        adds="The cross-section puts the houses directly below the rock and the counter gives the unit in cubic yards",
        action=("the volume counter", "lands on 130 million cubic yards", wt(1, "million"), "million"),
        chars=[ch("town", "View", "lights its windows under the slope", wt(1, "View"), TOWN_OBJ, TOWN_OBS, "the town is on screen from frame 0 so the first frame reads as a still")],
        props=[lab("mass", "unstable rock"), lab("count", "hundred thirty million")],
        carry="the orange rock mass carries into the close view of the rock face",
        sound=sfx("hit", "low thump", wt(1, "million"), "the counter lands on the rock mass on million"),
        caption="375 PEOPLE BELOW",
        hold="hold the slope while the counter lands and the town lights"),
    "s1b": dict(
        purpose="Make the volume physical as a face of cubic blocks that crack apart on unstable",
        sees="Close on the rock face cut into a grid of cube blocks, cracks running between them and the blocks shifting downhill, a tag naming whose estimate it is",
        adds="The cube grid turns cubic yards into blocks the eye can see and the tag names Higman as the source of the estimate",
        action=("the cracks", "split open between the cube blocks", wt(1, "unstable"), "unstable"),
        chars=[],
        props=[lab("face", "rock"), lab("est", "estimate", "HIGMAN'S ESTIMATE", wt(1, "estimate"))],
        carry="the cracked blocks let go in the next shot",
        sound=amb("grinding rock bed", wt(1, "cubic")),
        caption="A SLUMPING MOUNTAIN",
        hold="hold the face so the cracks and the source tag read"),
    "s2a": dict(
        purpose="Show what a collapse would do, the rock mass sliding off the slope toward the valley",
        sees="Side view of the slope, the orange rock mass breaking loose and sliding down toward the valley floor in a dust cloud",
        adds="The slide shows the direction of travel, down into the valley where the road and river run",
        action=("the rock mass", "breaks loose and slides downhill", wt(2, "collapse"), "collapse"),
        chars=[],
        props=[lab("slab", "collapse")],
        carry="the dust cloud clears onto the valley seen from above",
        sound=amb("wind over the valley", wt(2, "a")),
        caption="IF IT LETS GO"),
    "s2b": dict(
        purpose="Show the road and the power line into town both cut by the debris, then the river blocked",
        sees="Overhead diagram of the valley, one road and one power line running to the town, a debris fan crossing the road, the line snapping and the town lights going dark",
        adds="The debris also crosses the river, the flooding risk the voice leaves out",
        action=("the debris fan", "spreads across the road", wt(2, "access"), "access"),
        chars=[ch("town", "utilities", "loses its window lights", wt(2, "utilities"), TOWN_OBJ, TOWN_OBS, "the town returns to show who loses the road and power")],
        props=[lab("road", "highway access"), lab("river", "cut", "COULD BLOCK THE RIVER", wt(2, "and"))],
        carry="the dark town gives way to the year the watching started",
        sound=amb("wind over the valley", wt(2, "highway")),
        caption="THE WAY IN AND OUT",
        hold="hold the overhead so the cut road and the dark town read"),
    "s3a": dict(
        purpose="Date the turn, the year the geologist reached out",
        sees="A field notebook page, a red ink date stamp landing 2023 beside a sketched slope",
        adds="The notebook sketch shows the year tied to the slope he had been watching",
        action=("the date stamp", "lands 2023 on the notebook page", wt(3, "three"), "three"),
        chars=[],
        props=[lab("book", "twenty twenty three")],
        carry="the notebook is in the geologist's hand in the next shot",
        sound=amb("paper room tone", wt(3, "in")),
        caption="BACK IN 2023"),
    "s3b": dict(
        purpose="Show the geologist acting, reading the deforming ground and reaching out to the local company",
        sees="The geologist kneeling on the slope beside a fresh crack with his notebook, then a signal arc leaving his phone toward a building in the valley",
        adds="The fresh crack at his feet is the terrain deformation that made him call",
        action=("the signal arc", "travels from his phone to the valley", wt(3, "contacted"), "contacted"),
        chars=[ch("higman", "Higman", "kneels by the crack and lifts his phone", wt(3, "Higman"), SCI_OBJ, SCI_OBS, "the geologist enters on his own name")],
        props=[lab("crack", "geologist"), lab("phone", "contacted")],
        carry="the arc lands on the hangar in the next shot",
        sound=sfx("beep", "phone signal ping", wt(3, "contacted"), "the signal arc leaves his phone on contacted"),
        caption="GROUND ON THE MOVE"),
    "s3c": dict(
        purpose="Introduce the local company and the two people who run it",
        sees="A small hangar in the valley with a drone on its bench, the sign CORAX LLC lighting, two names tagging the door",
        adds="The tag names Bill Billmeier and Betsy Young as the people who run the company",
        action=("the CORAX LLC sign", "lights over the hangar door", wt(3, "Corax"), "Corax"),
        chars=[],
        props=[lab("sign", "Corax"), lab("names", "local", "BILLMEIER AND YOUNG", wt(3, "local")), lab("kind", "data company", "GEOSPATIAL DATA", wt(3, "company"))],
        carry="the hangar's valley carries to the slope where the crew works",
        sound=amb("hangar room tone", round(wt(3, "Corax") - 0.10, 3)),
        caption="MAPPERS IN TOWN",
        hold="hold the hangar so the sign and both tags read"),
    "s4a": dict(
        purpose="Show the researchers the geologist recruited walking onto the slope with sensor stakes",
        sees="Two geomorphologists in orange shells walking up the slope carrying GPS stakes, the mountain behind them",
        adds="The tag names their field, geomorphology, and the caption names Conway and Morino",
        action=("the two researchers", "walk up the slope with sensor stakes", wt(4, "recruited"), "recruited"),
        chars=[ch("researchers", "recruited", "walk up the slope carrying stakes", wt(4, "recruited"), SCI_OBJ, SCI_OBS, "the researchers enter on the word that brings them in")],
        props=[lab("stakes", "researchers"), lab("field", "Higman", "GEOMORPHOLOGISTS", wt(4, "Higman"))],
        carry="their stakes go into the slope seen from above",
        sound=amb("wind on the slope", round(L[4]["start_s"] + 0.20, 3)),
        caption="CONWAY AND MORINO"),
    "s4b": dict(
        purpose="Show the measuring itself, sensors spreading over the slope and a drone flying survey lanes",
        sees="Overhead on the slope, GPS sensor dots spreading across it, then a drone flying back and forth in lanes and a point cloud filling in behind it",
        adds="The point cloud behind the drone is what repeat surveys compare to measure how the ground moves",
        action=("the drone", "flies its survey lanes over the slope", wt(4, "drone"), "drone"),
        chars=[ch("researchers", "covered", "plant sensors across the slope", wt(4, "covered"), SCI_OBJ, SCI_OBS, "the researchers carry over from the walk up"),
               ch("drone", "drone", "flies lanes over the slope", wt(4, "drone"), DRONE_OBJ, DRONE_OBS, "the drone enters on its own word")],
        props=[lab("gps", "GPS sensors"), lab("cloud", "surveys", "3D POINT CLOUDS", round(wt(4, "surveys") + 0.23, 3))],
        carry="the drone's lanes become the man who wants them flown from a dock",
        sound=amb("drone hum", round(wt(4, "covered") - 0.14, 3)),
        caption="MEASURING THE SLIDE",
        hold="hold the overhead while the sensors spread and the cloud fills"),
    "s5a": dict(
        purpose="Show Billmeier acting, looking up at the mountain and sketching a dock on his tablet",
        sees="Billmeier at the hangar window, the mountain outside, he looks up from his tablet and sketches a box with a drone on it",
        adds="The sketch on his tablet shows the docking station idea before the voice names it",
        action=("Billmeier", "sketches a drone dock on his tablet", wt(5, "interested"), "interested"),
        chars=[ch("billmeier", "Billmeier", "looks up from his tablet at the mountain", wt(5, "Billmeier"), BILL_OBJ, BILL_OBS, "he enters on his own name")],
        props=[lab("tablet", "interested")],
        carry="his sketch becomes the real dock on the slope",
        sound=amb("hangar room tone", round(L[5]["start_s"] + 0.20, 3)),
        caption="RUNS CORAX",
        hold="hold on him while the sketch draws"),
    "s5b": dict(
        purpose="Show the dock itself on the slope and what it needs to run alone",
        sees="Close on a drone dock below the mountain, its lid opening on the drone inside, three tags lighting one after another for power, connectivity and wildlife protection",
        adds="The three tags name what a dock needs to run alone, the article's own list",
        action=("the dock lid", "opens on the drone inside", wt(5, "docks"), "docks"),
        chars=[ch("drone", "docks", "sits ready in the opening dock", wt(5, "docks"), DRONE_OBJ, DRONE_OBS, "the drone returns inside its dock")],
        props=[lab("dock", "drone docks"), lab("p1", "near", "POWER", round(wt(5, "unstable") - 0.02, 3)),
               lab("p2", "unstable", "CONNECTIVITY", round(wt(5, "unstable") + 0.42, 3)),
               lab("p3", "mountains", "WILDLIFE PROTECTION", wt(5, "mountains"))],
        carry="the dock waits on the rule in the next shot",
        sound=sfx("pop", "dock lid latch", wt(5, "docks"), "the dock lid opens on docks"),
        caption="RUN FROM AFAR"),
    "s6a": dict(
        purpose="Show the rule that decides it, stamped as proposed",
        sees="An FAA rule page headed Part 108, a red PROPOSED stamp landing on it and a tag that it is not yet final",
        adds="The page names the FAA as the agency and the tag says the rule is not final",
        action=("the red stamp", "strikes PROPOSED onto the rule page", wt(6, "proposed"), "proposed"),
        chars=[],
        props=[lab("page", "rule"), lab("part", "Part", "FAA PART 108", wt(6, "Part")), lab("nf", "could", "NOT YET FINAL", round(wt(6, "oh") - 0.03, 3))],
        carry="the stamp carries onto the slope where the drone waits",
        sound=sfx("stamp", "rubber stamp", wt(6, "proposed"), "the stamp strikes on proposed"),
        caption="FAA, NOT FINAL"),
    "s6b": dict(
        purpose="Answer the hook, the drone lifting off its dock and flying past the line of sight over the slope, back on the frame 0 slope",
        sees="The opening slope and town again, the drone lifting from its dock and flying past a dashed line of sight toward the rock mass, PROPOSED PART 108 stamped over the range",
        adds="The dashed sight line shows where a pilot's view ends and the stamp keeps the rule proposed",
        action=("the drone", "flies past the dashed line of sight", wt(6, "beyond"), "beyond"),
        chars=[ch("drone", "open", "lifts off its dock", wt(6, "open"), DRONE_OBJ, DRONE_OBS, "the drone returns from its dock on the slope")],
        props=[lab("mass", "routine flights"), lab("stamp", "sight", "PROPOSED PART 108", round(wt(6, "line") + 0.0, 3))],
        carry="the slope, the town and the docked drone match frame 0 for the loop",
        sound=sfx("chime", "soft payoff chime", wt(6, "beyond"), "the drone crosses the line of sight on beyond"),
        caption="FLIGHTS OUT OF SIGHT",
        hold="payoff hold on the drone crossing the sight line over the slope to the last frame, no camera move"),
}

shots_by_line = {i: [] for i in range(1, 7)}
for k, (sid, line, st, angle, framing, move, scene) in enumerate(S):
    dur = round(starts[k + 1] - st, 3)
    d = detail[sid]
    who, verb, pk, pw = d["action"]
    shot = {
        "shot_id": sid, "start_s": round(st, 3), "duration_s": dur, "purpose": d["purpose"],
        "what_the_viewer_sees": d["sees"], "what_it_adds_beyond_the_words": d["adds"],
        "action": {"who": who, "verb": verb, "peak_s": pk, "peak_word": pw},
        "characters": d["chars"], "props_and_labels": d["props"],
        "camera": {"angle": angle, "move": move, "motivated_by": "follows the action toward its peak word", "easing": "inOut"},
        "framing": framing, "scene": scene,
        "carry_into_next_cut": d["carry"], "transition": "match cut" if sid in ("s2a", "s4b", "s5b", "s6b") else "cut",
        "sound": [d["sound"]], "caption_chunk": d["caption"],
    }
    if "hold" in d:
        shot["hold"] = d["hold"]
    shots_by_line[line].append(shot)

accent = {1: "million", 2: "collapse", 3: "Corax", 4: "drone", 5: "docks", 6: "beyond"}
claims = {1: ["C04", "C07"], 2: ["C05", "C06"], 3: ["C03", "C02"], 4: ["C14", "C09"], 5: ["C11", "C12"], 6: ["C13"]}
# plan beats: lines 3 and 4 share one beat (the watching begins), so every inner link has its turn word
groups = [([1], "BUT"), ([2], "THEREFORE"), ([3, 4], "BUT"), ([5], "BUT"), ([6], "END")]
summ = {
    1: "Above Glacier View an estimated 130 million cubic yards of unstable rock sit on a slumping mountain.",
    2: "But a collapse could destroy the town's highway access and cut its utilities.",
    3: "So in 2023 geologist Bretwood Higman contacted Corax and researchers he recruited began measuring the slope.",
    5: "Still, Corax's Bill Billmeier is interested in remotely operated drone docks near unstable mountains.",
    6: "But routine flight beyond visual line of sight depends on the proposed Part 108 rule.",
}
beats = []
for bi, (ls, link) in enumerate(groups):
    lines = []
    for i in ls:
        l = L[i]
        lines.append({"line_id": f"l{i}", "text": l["text"], "start_s": l["start_s"], "end_s": l["end_s"],
                      "accent_word": accent[i], "accent_word_s": wt(i, accent[i]), "claim_ids": claims[i],
                      "shots": shots_by_line[i]})
    beats.append({"beat_id": f"b{bi + 1}", "summary": summ[ls[0]], "link_to_next": link, "lines": lines})

old = {}
if (D / "scene_plan.json").exists():
    old = json.load(open(D / "scene_plan.json")).get("music") or {}
brief = json.load(open(D / "brief.json"))
plan = {
    "film_id": ED, "edition": ED, "fps": 30,
    "proposition": brief["proposition"], "payoff_frame": brief["payoff_frame"],
    "hook_question": "Who watches a mountain of unstable rock hanging over an Alaska town?",
    "hook_answered_at_s": wt(6, "beyond"),
    "voice": {"sha256": T["voice_sha256"], "timing": f"out/{ED}/room/voice_timing.json", "lead_s": T["lead_s"], "gap_s": T["gap_s"]},
    "stake": {"words": "hundred thirty million", "on_screen_s": wt(1, "million"), "shot_id": "s1a"},
    "protagonist": {"cast_id": "town", "named_in_line": "l1", "objective": TOWN_OBJ, "obstacle": TOWN_OBS},
    "cast": [{"cast_id": "town", "role": "Glacier View, the small town below the slumping mountain", "named_in_line": "l1", "named_words": "Glacier View"},
             {"cast_id": "higman", "role": "geologist Bretwood Higman, who spotted the deforming ground", "named_in_line": "l3", "named_words": "Bretwood Higman"},
             {"cast_id": "researchers", "role": "the geomorphologists Higman recruited, who measure the slope", "named_in_line": "l4", "named_words": "Researchers"},
             {"cast_id": "drone", "role": "the survey drone that measures the slope", "named_in_line": "l4", "named_words": "drone"},
             {"cast_id": "billmeier", "role": "Bill Billmeier of Corax, who wants docks near unstable mountains", "named_in_line": "l5", "named_words": "Billmeier"}],
    "beats": beats,
    "music": old or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": False},
    "ending": {"last_line_id": "l6", "loops_to_frame_0": "the slope, the town lights and the rock mass match frame 0 for the loop"},
    "length_s": LEN,
    "key_idea_metaphors": {"candidates": [
        "a slope cross-section with the town at its foot and the rock mass counted in cubic yards",
        "a face of cube blocks cracking apart so the volume reads as blocks",
        "a drone dock on the slope whose drone flies past a dashed line of sight"],
        "chosen": "all three, the cross-section opening and closing the film, the dock carrying the turn"},
    "notes": "Weighed three pictures for the key idea. Every slope, town and road drawing is an illustration with no plotted places and no map. Voice locked over budget at 147 wpm and 34.46 s.",
}
json.dump(plan, open(D / "scene_plan.json", "w"), indent=1)

# kit: one scene per composition, an offscreen chip whose show events mark each shot's peak
ev_by_scene = {}
for line, shots in shots_by_line.items():
    for s in shots:
        ev_by_scene.setdefault(s["scene"], []).append(
            {"prop": "mark", "act": "show", "at": {"line": f"l{line}", "word": s["action"]["peak_word"]}})
scenes = {sc: {"set": "office", "set_args": {}, "actors": [],
               "props": [{"id": "mark", "type": "chip", "x": -600, "y": -600, "args": {"text": "SLOPE", "fill": "#E2563E"}}],
               "events": evs} for sc, evs in ev_by_scene.items()}
kit = {"scenes": scenes,
       "shots": {s["shot_id"]: {"scene": s["scene"], "component": "V3Slope"} for ss in shots_by_line.values() for s in ss},
       "captions": True, "tag": "",
       "grade": {"warmth": 0.04, "vignette": 0.4, "grain": 0.04, "bloom": 0.3}}
json.dump(kit, open(D / "kit.json", "w"), indent=1)
print("ok", len(S), "shots", [(s[0], s[2], round(starts[i + 1] - s[2], 2)) for i, s in enumerate(S)])
