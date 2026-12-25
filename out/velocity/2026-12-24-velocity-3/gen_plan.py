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
    if text and text.endswith("(no text)") or text and "(no text" in text:
        d["drawn"] = text.replace(" (no text)", "").replace("(no text, no sign)", "no sign").strip()
        d["text_on_screen"] = ""
        return d
    if text:
        d["text_on_screen"] = text
        if at is not None:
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

def lead(sid_start):
    return round(max(0.0, sid_start - 0.3), 3)


def ambj(what, cut):
    return {"type": "ambience", "what": what, "at_s": lead(cut),
            "why": "J cut: the next scene's tone starts 0.3 s before its picture, and ducks out under every effect"}


ST = {s[0]: s[2] for s in S}

detail = {
    "s1a": dict(
        purpose="Open on the number and the town under it: the stake is on screen at frame 0, the counter pulses on million",
        sees="A slope cross-section, a small town of lit houses at the foot of a mountain under an orange rock mass, a panel reading 130 MILLION / CUBIC YARDS / HIGMAN'S ESTIMATE from frame 0, spruce and a snow bank in the foreground",
        adds="The cross-section puts the houses directly below the rock and the panel names whose estimate the number is before the voice does",
        action=("the number panel", "pulses on 130 million cubic yards", wt(1, "million"), "million"),
        chars=[ch("town", "View", "lights its windows under the slope", wt(1, "View"), TOWN_OBJ, TOWN_OBS, "the town is on screen from frame 0 with the number over it")],
        props=[lab("mass", "unstable rock", "orange rock mass outline (no text)", 0.0),
               lab("count", "hundred thirty million", "130 MILLION CUBIC YARDS, HIGMAN'S ESTIMATE"),
               lab("town", "Glacier View", "seven unlabeled houses, a road and a river (no text)", 0.0),
               lab("tag", "Glacier View", "ILLUSTRATION", 0.0)],
        carry="the orange rock mass carries into the close view of the rock face",
        sound=[sfx("hit", "low thump", wt(1, "million"), "the number pulses on million")],
        caption="375 PEOPLE BELOW",
        hold="hold the slope while the number pulses and the town lights"),
    "s1b": dict(
        purpose="Make the volume physical as a face of cubic blocks that crack apart on unstable, then flash red on But",
        sees="Close on the rock face cut into a grid of cube blocks with an orange-red core, cracks running between them, the blocks shifting downhill, a red flash and wider cracks on But, the tag A SLUMPING MOUNTAIN",
        adds="The cube grid turns cubic yards into blocks; the tag says the mountain is already slumping, which the voice leaves out",
        action=("the cracks", "split open between the cube blocks", wt(1, "unstable"), "unstable"),
        chars=[],
        props=[lab("face", "rock", "cube block rock face, scree below (no text)", ST["s1b"]),
               lab("slump", "estimate", "A SLUMPING MOUNTAIN", wt(1, "estimate"))],
        carry="the red flash on But carries the cracked orange core into the slide",
        sound=[ambj("grinding rock bed", ST["s1b"])],
        caption="A SLUMPING MOUNTAIN",
        hold="hold the face so the cracks and the tag read"),
    "s2a": dict(
        purpose="Escalate: show what a collapse would do, the orange slab breaking loose down a dashed path toward the valley road and river",
        sees="Side view of the slope, a dashed arrow from the orange rock slab down to the valley road, the slab (rock texture and boulders, no windows) breaking loose and sliding along it in a dust cloud",
        adds="The dashed path shows the direction of travel, straight down onto the road and river in the valley",
        action=("the rock slab", "breaks loose and slides downhill", wt(2, "collapse"), "collapse"),
        chars=[],
        props=[lab("slab", "collapse", "orange rock slab with cracks and boulders (no text)", ST["s2a"]),
               lab("path", "collapse", "dashed slide path arrow (no text)", ST["s2a"]),
               lab("valley", "highway", "road, river, spruce foreground (no text)", ST["s2a"])],
        carry="the dust cloud clears onto the valley seen from above",
        sound=[ambj("wind over the valley", ST["s2a"])],
        caption="IF IT LETS GO"),
    "s2b": dict(
        purpose="Show the road and the power line into town both cut by the debris, then the river blocked",
        sees="Overhead diagram of the valley, one road and one power line running to the town, a debris fan crossing the road, the line snapping, the town lights going dark, spruce below",
        adds="The debris also crosses the river, the flooding risk the voice leaves out",
        action=("the debris fan", "spreads across the road", wt(2, "access"), "access"),
        chars=[ch("town", "utilities", "loses its window lights", wt(2, "utilities"), TOWN_OBJ, TOWN_OBS, "the town returns to show who loses the road and power")],
        props=[lab("road", "highway access", "road and power line poles (no text)", ST["s2b"]),
               lab("fan", "destroy", "debris fan and red X on the road (no text)", wt(2, "access")),
               lab("river", "cut", "COULD BLOCK THE RIVER", wt(2, "and"))],
        carry="the dark town gives way to the year the watching started",
        sound=[ambj("wind over the valley", ST["s2b"])],
        caption="THE WAY IN AND OUT",
        hold="hold the overhead so the cut road and the dark town read"),
    "s3a": dict(
        purpose="Date the turn, the year the geologist reached out",
        sees="A field notebook page on a wooden desk, a red date stamp landing 2023 beside a sketched slope with an orange outline, a pencil and a phone below",
        adds="The notebook sketch shows the year tied to the slope he had been watching",
        action=("the date stamp", "lands 2023 on the notebook page", wt(3, "three"), "three"),
        chars=[],
        props=[lab("book", "twenty twenty three", "notebook page with a slope sketch (no text)", ST["s3a"]),
               lab("stamp", "twenty twenty three", "2023"),
               lab("desk", "geologist", "pencil and phone on the desk (no text)", ST["s3a"])],
        carry="the notebook is in the geologist's hand in the next shot",
        sound=[ambj("paper room tone", ST["s3a"])],
        caption="BACK IN 2023"),
    "s3b": dict(
        purpose="Show the geologist acting, reading the deforming ground and reaching out to the local company",
        sees="Higman (bearded, red beanie, eyes and mouth, blinking) kneeling beside a fresh crack with his notebook, lifting his phone; a signal travels to a building in the valley whose window lights",
        adds="The fresh crack at his feet is the terrain deformation that made him call",
        action=("the signal", "travels from his phone to the valley building", wt(3, "contacted"), "contacted"),
        chars=[ch("higman", "Higman", "kneels by the crack and lifts his phone", wt(3, "Higman"), SCI_OBJ, SCI_OBS, "the geologist enters on his own name")],
        props=[lab("crack", "geologist", "fresh crack in the slope (no text)", ST["s3b"]),
               lab("phone", "contacted", "phone and notebook in his hands, signal rings (no text)", wt(3, "Higman")),
               lab("bldg", "contacted", "small valley building, window lights (no text)", wt(3, "contacted"))],
        carry="the signal lands on the lit window of the building in the next shot",
        sound=[ambj("wind on the slope", ST["s3b"]), sfx("beep", "phone signal ping", wt(3, "contacted"), "the signal leaves his phone on contacted")],
        caption="GROUND ON THE MOVE"),
    "s3c": dict(
        purpose="Introduce the local company and the two people who run it, at work on data, with no drone in sight",
        sees="A plain building in the valley at night, its window lighting on a screen of contour lines, plain caption chips CORAX LLC, BILLMEIER AND YOUNG and GEOSPATIAL DATA; no sign on the building and no drone",
        adds="The chips name Bill Billmeier and Betsy Young as the people who run it and the screen shows the kind of data they make",
        action=("the window", "lights on a screen of contour lines", wt(3, "Corax"), "Corax"),
        chars=[],
        props=[lab("bldg", "Corax", "plain building, lit window, contour-line screen (no text, no sign)", ST["s3c"]),
               lab("name", "Corax", "CORAX LLC", round(wt(3, "Corax") + 0.2, 3)),
               lab("names", "local", "BILLMEIER AND YOUNG", wt(3, "local")),
               lab("kind", "data company", "GEOSPATIAL DATA", wt(3, "company"))],
        carry="the valley carries to the slope where Higman's researchers walk up",
        sound=[ambj("office room tone", ST["s3c"])],
        caption="MAPPERS IN TOWN",
        hold="hold the building so the three chips read"),
    "s4a": dict(
        purpose="Show the researchers Higman recruited walking up the slope with GPS stakes and their own survey drone",
        sees="Two distinct geomorphologists walking up a snow slope: one in a teal shell with long auburn hair carrying a GPS stake and a yellow survey drone, one in an orange shell with a cap and glasses carrying a GPS stake; both have eyes and mouths; tags GEOMORPHOLOGISTS and CONWAY AND MORINO",
        adds="The tags name their field and their names; the drone in their hands makes the surveys theirs",
        action=("the two researchers", "walk up the slope with sensor stakes", wt(4, "recruited"), "recruited"),
        chars=[ch("researchers", "recruited", "walk up the slope carrying stakes and their drone", wt(4, "recruited"), SCI_OBJ, SCI_OBS, "the researchers enter on the word that brings them in")],
        props=[lab("stakes", "GPS sensors", "two GPS stakes with yellow sensor heads (no text)", ST["s4a"]),
               lab("drone", "drone", "yellow and teal survey drone carried by the teal researcher (no text)", ST["s4a"]),
               lab("field", "Researchers", "GEOMORPHOLOGISTS", ST["s4a"]),
               lab("who", "Higman", "CONWAY AND MORINO", wt(4, "Higman"))],
        carry="their yellow sensors and yellow drone go onto the slope seen from above",
        sound=[ambj("wind on the slope", ST["s4a"])],
        caption="CONWAY AND MORINO"),
    "s4b": dict(
        purpose="Answer who watches: the researchers spread sensors over the slope, the arrows show it moving, their drone flies lanes",
        sees="Overhead on the slope, yellow GPS sensors spreading across it, red displacement arrows growing on the sensors inside the orange slump outline (grey and short outside it), the two researchers below with a controller, their yellow drone flying lanes, tag THE SLOPE IS MOVING",
        adds="The arrows show what the voice does not say: the sensors measure the slump moving downhill, faster inside the outline than around it",
        action=("the drone", "flies its survey lanes over the slope", wt(4, "drone"), "drone"),
        chars=[ch("researchers", "covered", "spread sensors across the slope and fly their drone", wt(4, "covered"), SCI_OBJ, SCI_OBS, "the researchers carry over from the walk up"),
               ch("drone", "drone", "flies lanes over the slope from the researchers' controller", wt(4, "drone"), DRONE_OBJ, DRONE_OBS, "the researchers' drone enters on its own word")],
        props=[lab("gps", "GPS sensors", "yellow sensor dots (no text)", wt(4, "covered")),
               lab("arrows", "slopes", "displacement arrows (no text)", round(wt(4, "covered") + 0.6, 3)),
               lab("crew", "Researchers", "two researchers from above, controller (no text)", ST["s4b"]),
               lab("moving", "slopes", "THE SLOPE IS MOVING", round(wt(4, "covered") + 0.9, 3))],
        carry="the measured slope gives way to the man who imagines watching it from a dock",
        sound=[ambj("drone hum", ST["s4b"])],
        caption="MEASURING THE SLIDE",
        hold="hold the overhead while the sensors spread and the arrows grow"),
    "s5a": dict(
        purpose="Show Billmeier acting: he looks up at the mountain through the window, then sketches a dock on the tablet in his hands",
        sees="Billmeier chest up (white hair and beard, eyes, mouth, blinking) holding a tablet at chest height; the window behind shows the mountain and its orange slump with a dashed sight line that stops short of it; he looks up, then draws a box with a drone shape on the tablet with a stylus; a desk and mug below",
        adds="The dashed sight line stopping short of the mountain is his obstacle, and the sketch shows the dock is an idea on a tablet",
        action=("Billmeier", "sketches a drone dock on his tablet", wt(5, "interested"), "interested"),
        chars=[ch("billmeier", "Billmeier", "looks up at the mountain, then sketches a dock on his tablet", wt(5, "interested"), BILL_OBJ, BILL_OBS, "he enters on his own name")],
        props=[lab("tablet", "interested", "tablet with a hand-drawn dock sketch, stylus (no text)", ST["s5a"]),
               lab("window", "unstable mountains", "window view of the mountain, dashed sight line that ends short (no text)", ST["s5a"]),
               lab("desk", "Corax's", "desk and mug (no text)", ST["s5a"]),
               lab("who", "Billmeier", "BILLMEIER, CORAX", wt(5, "Billmeier"))],
        carry="his tablet sketch becomes the concept drawing on blueprint paper",
        sound=[ambj("office room tone", ST["s5a"])],
        caption="RUNS CORAX",
        hold="hold on him while the sketch draws"),
    "s5b": dict(
        purpose="Show the dock as what it is, a concept on paper, and what it would need to run alone",
        sees="A blueprint sheet on a desk tagged CONCEPT SKETCH, a white line drawing of a dock whose lid opens on a drone, then a solar panel, an antenna and a fence drawn in with POWER, CONNECTIVITY and WILDLIFE PROTECTION",
        adds="The three parts name what a dock needs to run alone, the article's own list, and the sheet keeps it a concept",
        action=("the sketched dock lid", "opens on the drone inside", wt(5, "docks"), "docks"),
        chars=[ch("drone", "docks", "rises in the sketched dock as the lid opens", wt(5, "docks"), DRONE_OBJ, DRONE_OBS, "the drone appears inside the concept drawing")],
        props=[lab("sheet", "remote drone docks", "CONCEPT SKETCH", ST["s5b"]),
               lab("dock", "drone docks", "white line drawing of a dock and drone (no text)", ST["s5b"]),
               lab("p1", "near", "POWER", round(wt(5, "unstable") - 0.02, 3)),
               lab("p2", "unstable", "CONNECTIVITY", round(wt(5, "unstable") + 0.42, 3)),
               lab("p3", "mountains", "WILDLIFE PROTECTION", wt(5, "mountains")),
               lab("tools", "remote", "ruler and pencil on the desk (no text)", ST["s5b"])],
        carry="the rule page slides up over the blueprint in the next shot",
        sound=[ambj("paper room tone", ST["s5b"]), sfx("pop", "pencil tap", wt(5, "docks"), "the sketched lid opens on docks")],
        caption="RUN FROM AFAR"),
    "s6a": dict(
        purpose="Show the rule that decides it, slid over the concept and stamped as proposed",
        sees="A plain page slides up over the blueprint: Part 108 highlighted, a small diagram of a pilot's dashed sight circle with a drone flying outside it, a red PROPOSED stamp and the tag NOT YET FINAL; no agency letterhead",
        adds="The diagram shows what beyond line of sight means, a drone outside the pilot's circle, before the voice says it",
        action=("the red stamp", "strikes PROPOSED onto the rule page", wt(6, "proposed"), "proposed"),
        chars=[],
        props=[lab("page", "rule", "plain page, grey text bars, no letterhead (no text)", ST["s6a"]),
               lab("part", "Part", "Part 108", wt(6, "Part")),
               lab("diagram", "rule", "dashed sight circle, pilot icon, drone outside (no text)", wt(6, "rule")),
               lab("stamp", "proposed", "PROPOSED"),
               lab("nf", "could", "NOT YET FINAL", round(wt(6, "oh") - 0.03, 3))],
        carry="the sight circle carries onto the slope where an operator stands",
        sound=[ambj("paper room tone", ST["s6a"]), sfx("stamp", "rubber stamp", wt(6, "proposed"), "the stamp strikes on proposed")],
        caption="FAA, NOT FINAL"),
    "s6b": dict(
        purpose="Payoff on the frame 0 slope: the sensors that watch it today, and the flight the rule could open, a drone passing the end of an operator's sight line",
        sees="The opening slope and town again with yellow GPS sensors pinging on the rock mass; a small operator stands by the town with a dashed line of sight that ends in a bar; a drone lifts above him and flies up past the end of that line toward the rock mass; PROPOSED PART 108 stamped over the range",
        adds="The sensors answer who watches the slope today; the drone passing the end of the sight line shows what the proposed rule could allow, and the stamp keeps it proposed",
        action=("the drone", "flies past the end of the dashed line of sight", wt(6, "beyond"), "beyond"),
        chars=[ch("drone", "open", "lifts above the operator and flies past his line of sight", wt(6, "open"), DRONE_OBJ, DRONE_OBS, "the drone returns as the rule's possibility")],
        props=[lab("mass", "routine flights", "orange rock mass (no text)", ST["s6b"]),
               lab("sensors", "routine", "yellow GPS sensors on the mass (no text)", ST["s6b"]),
               lab("operator", "visual", "small operator figure by the town, dashed sight line with end bar (no text)", ST["s6b"]),
               lab("stamp", "sight", "PROPOSED PART 108", round(wt(6, "line") + 0.0, 3))],
        carry="the slope, the town and the rock mass match frame 0 for the loop",
        sound=[ambj("wind over the valley", ST["s6b"]), sfx("chime", "soft payoff chime", wt(6, "beyond"), "the drone passes the end of the sight line on beyond")],
        caption="FLIGHTS OUT OF SIGHT",
        hold="payoff hold on the drone past the sight line over the slope to the last frame, no camera move"),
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
        "sound": d["sound"], "caption_chunk": d["caption"],
    }
    if "hold" in d:
        shot["hold"] = d["hold"]
    shots_by_line[line].append(shot)

accent = {1: "million", 2: "collapse", 3: "Corax", 4: "drone", 5: "docks", 6: "beyond"}
claims = {1: ["C04", "C07"], 2: ["C05", "C06"], 3: ["C03", "C02"], 4: ["C14"], 5: ["C11", "C12"], 6: ["C13"]}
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
    "hook_answered_at_s": wt(4, "covered"),
    "voice": {"sha256": T["voice_sha256"], "timing": f"out/{ED}/room/voice_timing.json", "lead_s": T["lead_s"], "gap_s": T["gap_s"]},
    "stake": {"words": "hundred thirty million", "on_screen_s": wt(1, "million"), "shot_id": "s1a"},
    "protagonist": {"cast_id": "town", "named_in_line": "l1", "objective": TOWN_OBJ, "obstacle": TOWN_OBS},
    "cast": [{"cast_id": "town", "role": "Glacier View, the small town below the slumping mountain", "named_in_line": "l1", "named_words": "Glacier View"},
             {"cast_id": "higman", "role": "geologist Bretwood Higman, who spotted the deforming ground", "named_in_line": "l3", "named_words": "Bretwood Higman"},
             {"cast_id": "researchers", "role": "the geomorphologists Higman recruited, who measure the slope", "named_in_line": "l4", "named_words": "Researchers"},
             {"cast_id": "drone", "role": "a drone: first the researchers' survey drone over the slope, then the out-of-sight flight the proposed rule could open", "named_in_line": "l4", "named_words": "drone"},
             {"cast_id": "billmeier", "role": "Bill Billmeier of Corax, who wants docks near unstable mountains", "named_in_line": "l5", "named_words": "Billmeier"}],
    "beats": beats,
    "music": old or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": False},
    "ending": {"last_line_id": "l6", "loops_to_frame_0": "the slope, the town lights and the rock mass match frame 0 for the loop"},
    "length_s": LEN,
    "key_idea_metaphors": {"candidates": [
        "a slope cross-section with the town at its foot and the rock mass counted in cubic yards",
        "a face of cube blocks cracking apart so the volume reads as blocks",
        "a drone dock on the slope whose drone flies past a dashed line of sight"],
        "chosen": "a slope cross-section with the town at its foot and the rock mass counted in cubic yards",
        "why": "only the cross-section holds the stake and the protagonist in one picture (the rock directly above the houses) and it can return for the payoff and the loop; the cube face only restates the volume, and a dock on the slope would show a dock that does not exist (C11 is an interest)"},
    "notes": "Fix round: chose the cross-section (key_idea_metaphors.why); the dock appears only as a CONCEPT SKETCH on blueprint paper; no Corax drone or Corax label near the surveys. Every slope, town and road drawing is an illustration with no plotted places and no map. Voice locked over budget at 147 wpm and 34.46 s.",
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
