"""Writes scene_plan.json for 2026-12-30-velocity-1 from the locked voice_timing.json."""
import json, sys
ROOT = '/home/user/velocity-worktree'
E = ROOT + '/out/velocity/2026-12-30-velocity-1'
T = json.load(open(ROOT + '/out/2026-12-30-velocity-1/room/voice_timing.json'))
LENGTH = 35.35

def wt(line, word, occ=1):
    n = 0
    for w in T['words']:
        if w['line'] == line and w['norm'] == word.lower():
            n += 1
            if n == occ:
                return w['start_s']
    raise SystemExit('no word %s in line %d' % (word, line))

def snd(what, at, why, kind, gain=-26):
    return {"type": "sfx", "what": what, "at_s": at, "why": why, "kind": kind, "gain_db": gain}

def shot(sid, start, end, purpose, sees, adds, who, verb, peak_line, peak_word, chars, props, angle, move,
         motivated, carry, sound, caption, framing, scene, hold=None, occ=1):
    pk = wt(peak_line, peak_word, occ)
    s = {"shot_id": sid, "start_s": round(start, 3), "duration_s": round(end - start, 3), "framing": framing,
         "scene": scene, "purpose": purpose, "what_the_viewer_sees": sees, "what_it_adds_beyond_the_words": adds,
         "action": {"who": who, "verb": verb, "peak_s": pk, "peak_word": peak_word},
         "characters": chars, "props_and_labels": props,
         "camera": {"angle": angle, "move": move, "motivated_by": motivated, "easing": "standard"},
         "carry_into_next_cut": carry, "transition": "cut", "sound": sound, "caption_chunk": caption}
    if hold:
        s["hold"] = hold
    return s

def tech(acts, verb, line, word, objective, obstacle, entrance, why, occ=1):
    return {"cast_id": "teams", "acts_on_words": acts, "verb": verb, "peak_s": wt(line, word, occ),
            "objective": objective, "obstacle": obstacle, "entrance": entrance, "entrance_why": why}

def lab(i, carries, text=None, at=None):
    d = {"id": i, "carries_words": carries}
    if text:
        d["text_on_screen"] = text
    if at is not None:
        d["at_s"] = at
    return d

L = T['lines']
cut = {}
cut['s1b'] = 1.67
cut['s2a'] = 6.07
cut['s2b'] = 7.67
cut['s3a'] = 12.07
cut['s3b'] = 14.3
cut['s4a'] = 18.07
cut['s4b'] = 19.67
cut['s5a'] = 24.07
cut['s5b'] = 26.07
cut['s6a'] = 29.67
cut['s6b'] = 30.87

OBJ = "Measure the soil by hand, season after season, so the radar and the satellites have ground to check against."
OBS = "Thousands of square miles of tundra and boreal forest, and only a short thaw season each year to probe it."

shots = {}
shots['l1'] = [
    shot("s1-a", 0.0, cut['s1b'],
         "Opens on the ground itself with the claimed count already on screen, then the readings spread across the tundra.",
         "Frame 0 is lit: an overhead view of tundra at hand scale under low cool sun, moss, peat hummocks and pale lichen, with a steel thaw probe standing in the middle. At the top: OVER 385,000 in large lichen type, SOIL READINGS under it. Pale reading marks dot the ground. On \"Alaska\" a ring of new marks ripples out from the probe across the moss.",
         "The number at its real size before the voice says it, and that each reading is a point on real ground, probed by hand.",
         "reading marks", "ripple out from the probe across the moss", 0, "Alaska", [],
         [lab("count", "One new set", "OVER 385,000"), lab("unit", "soil readings", "SOIL READINGS")],
         "overhead", "creep", "The count and the ground must read in one look, so the camera only creeps toward the probe.",
         "The probe in the moss carries down into the soil column of the next cut.",
         [snd("tick as the ring of reading marks spreads", wt(0, 'Alaska'), "Each reading lands on the ground.", "tick")],
         "Alaska and northwest Canada", "overhead", "ground"),
    shot("s1-b", cut['s1b'], cut['s2a'],
         "Shows what a soil reading is, a probe in the soil column, and gathers every reading into one place.",
         "Cut to a cross section of the ground: moss on top, dark peat, thawed soil, then grey frozen ground. The probe sinks into the column on \"readings\", sensor rings glowing at its depths. Layer names sit at the right edge. On \"one\" the scattered marks across the column fly into a single stacked core tube on the left.",
         "The layers a reading measures, moss to the frozen ground below, and the thawed layer whose depth the teams record.",
         "scattered reading marks", "fly into one stacked core tube", 0, "one", [],
         [lab("layers", "soil", "MOSS, PEAT, THAWED SOIL, FROZEN GROUND", wt(0, 'now')),
          lab("probe", "readings")],
         "close", "crane down", "The camera follows the probe down from the surface into the soil it measures.",
         "The core tube of readings cuts to the people who gathered them.",
         [],
         "soil readings, one place", "close", "column", hold="hold on the column while the readings gather", occ=2),
]
shots['l2'] = [
    shot("s2-a", cut['s2a'], cut['s2b'],
         "Introduces the field teams at work, a technician driving the probe into the tundra while team flags dot the far ridge.",
         "A wide view at the height of the tundra under a low sun: a field technician in a parka, back lit, leans on a steel probe. Along the far ridge small survey flags plant one after another, eighteen in all. On \"teams\" the technician drives the probe into the moss.",
         "How the readings are taken, by hand with a probe, and how many separate teams spread across the land.",
         "survey flags", "plant along the ridge, one for each team", 1, "eighteen",
         [tech("field teams", "drives the probe into the moss", 1, "teams", OBJ, OBS, "E3",
               "The technician is already at work when the cut lands, mid stride to the probe.")],
         [lab("flags", "eighteen field teams"), lab("probe2", "field teams", "THAW DEPTH PROBE", wt(1, 'field'))],
         "wide", "truck", "The camera tracks along the ridge with the flags as each team plants.",
         "The same technician carries into the seasons that follow.",
         [snd("hit as the probe goes into the ground", wt(1, 'teams'), "The probe strikes the frozen layer.", "hit")],
         "18 field teams", "wide", "field"),
    shot("s2-b", cut['s2b'], cut['s3a'],
         "Shows the years of field seasons passing over one site, then the readings gathered up.",
         "A time lapse over the same tundra plot: the low sun swings across the sky again and again, snow comes and melts, the moss greens and browns. The sun runs faster and faster, and on \"twenty-four\" it stops low on the horizon. On \"gather\" the technician lifts a full field logbook and closes it.",
         "That the work spans many thaw seasons, winter after winter, on the same ground.",
         "the low sun", "stops its last arc low on the horizon", 1, "twenty-four",
         [tech("gather them", "closes the full field logbook", 1, "gather", OBJ, OBS, "E3",
               "The technician stays on the same plot; time moves, not the person.")],
         [lab("seasons", "from two thousand five to two thousand twenty-four", "FIELD SEASONS", wt(1, 'them'))],
         "medium", "hold", "The camera holds so the passing seasons are the only motion.",
         "The closed logbook cuts to the readings seen from the air.",
         [],
         "2005 to 2024", "medium wide", "seasons", hold="hold on the plot while the seasons pass"),
]
shots['l3'] = [
    shot("s3-a", cut['s3a'], cut['s3b'],
         "Shows many readings from above and the radar swath sweeping over them so the match in place reads.",
         "A high overhead of tundra polygons and thaw lakes, reading marks scattered across it. A band of radar orange sweeps across the land. On \"line\" the marks under the band light up together.",
         "Which readings count: the ones inside the radar's path on the day it flew.",
         "radar swath", "sweeps over the marks and lights them", 2, "line", [],
         [lab("swath", "line up in place and time", "RADAR SWATH", wt(2, 'place'))],
         "overhead", "drift", "The camera drifts with the swath so the band stays the focus.",
         "The orange band carries up to the plane that drew it.",
         [],
         "line up in place and time", "extreme wide", "swath"),
    shot("s3-b", cut['s3b'], cut['s4a'],
         "Puts the NASA radar plane overhead from the technician's point of view on the ground.",
         "From the moss looking up at a slate sky: the technician at the probe in the foreground. A small survey plane crosses on \"radar\", its radar beam fanning down over the ground in orange. On \"overhead\" the technician looks up to it.",
         "That the plane flies over the very ground the teams probe, the same patch at the same time.",
         "survey plane", "crosses the sky and fans its radar beam down", 2, "radar",
         [tech("overhead", "looks up to the plane", 2, "overhead", OBJ, OBS, "E3",
               "The technician is at the probe when the plane arrives.")],
         [lab("above", "NASA radar flights", "NASA ABoVE AIRBORNE RADAR", wt(2, 'flights'))],
         "reverse", "tilt up", "The camera tilts up from the probe to follow the plane across.",
         "The radar beam carries into the two numbers it is checked by.",
         [snd("whoosh as the plane crosses", wt(2, 'radar'), "The radar flight passes overhead.", "whoosh")],
         "NASA radar flights", "wide", "flight"),
]
shots['l4'] = [
    shot("s4-a", cut['s4a'], cut['s4b'],
         "Shows calibration as a radar estimate bar moving to meet the ground reading beside it.",
         "An insert on two bars side by side over the soil: RADAR ESTIMATE in orange and GROUND READING in lichen. On \"calibrate\" the orange bar slides down to meet the ground bar and a fine line joins them.",
         "What calibrate means here: the sky's estimate set against a reading taken in the soil.",
         "radar estimate bar", "slides to meet the ground reading", 3, "calibrate", [],
         [lab("bars", "calibrate", "RADAR ESTIMATE, GROUND READING", wt(3, 'authors')),
          lab("truth", "check", "GROUND TRUTH", wt(3, 'it'))],
         "insert", "push", "The camera pushes in as the two bars meet.",
         "The ground reading carries out to the satellite grid.",
         [snd("tick as the bars meet", wt(3, 'calibrate'), "The estimate locks to the ground.", "tick")],
         "the authors say: calibrate", "insert", "gauge"),
    shot("s4-b", cut['s4b'], cut['s5a'],
         "Widens to a satellite and its pixel grid over the land, each pixel checked against the probe marks under it.",
         "A high wide view: the curve of a satellite orbit across the top, a coarse grid of pixels laid over tundra below. The satellite crosses on \"satellite\". On \"sensing\" the pixels holding a reading mark flash one by one.",
         "That one ground reading checks a whole pixel of satellite view, many square meters of land.",
         "satellite", "crosses its orbit and lays its pixel grid", 3, "satellite", [],
         [lab("pixels", "satellite remote sensing", "SATELLITE PIXELS", wt(3, 'sensing'))],
         "wide", "pull", "The camera pulls back to show the grid's reach over the land.",
         "The satellite grid carries up into the climb above the planet.",
         [],
         "airborne and satellite", "medium wide", "pixels", hold="hold wide while the satellite checks the grid"),
]
shots['l5'] = [
    shot("s5-a", cut['s5a'], cut['s5b'],
         "Climbs from the land past the radar plane toward space, so reaching past radar reads as height.",
         "From the tundra the view cranes straight up: the radar plane drops below the camera on \"past\", clouds thin, and the ground turns into the curve of the north.",
         "The scale the data now serves, from a plane's swath to the whole planet.",
         "radar plane", "drops away below the climbing view", 4, "past", [],
         [lab("plane2", "past radar")],
         "high" if False else "overhead", "crane up", "The words reach past radar, so the camera climbs past the plane.",
         "The curve of the north carries into the globe.",
         [],
         "past radar", "wide", "rise"),
    shot("s5-b", cut['s5b'], cut['s6a'],
         "Shows an Earth system model taking its soil settings from the ground readings.",
         "The globe with a grid of model cells over the north. One cell opens into a model column of soil layers beside a dial. On \"tuning\" the dial turns and the model's thawed layer resizes to match the probe marks beside it.",
         "What tuning means: the model's soil layer is set from the measured one.",
         "model dial", "turns and resizes the model's soil layer", 4, "tuning", [],
         [lab("cells", "Earth system models", "MODEL SOIL LAYER", wt(4, 'models'))],
         "wide", "push", "The camera pushes into the one cell the dial tunes.",
         "The model column cuts to the page that carries the data.",
         [],
         "Earth system models", "medium", "model"),
]
shots['l6'] = [
    shot("s6-a", cut['s6a'], cut['s6b'],
         "Stamps the publication date on the paper's first page so the date reads as a record.",
         "A close look at a journal page on a field clipboard: Scientific Data at the top and the paper's title, In situ soil moisture and active layer thickness in Alaska and Northwestern Canada. On \"30th\" a stamp lands: PUBLISHED DECEMBER 30TH.",
         "The journal and the paper's own title, so the source is named on screen.",
         "date stamp", "lands on the page", 5, "30th", [],
         [lab("page", "Scientific Data", "SCIENTIFIC DATA"),
          lab("stamp", "December 30th", "PUBLISHED DECEMBER 30TH")],
         "close", "creep", "The camera creeps so the stamp's landing is the only event.",
         "The page lies down onto the ground of the opening.",
         [snd("stamp on the page", wt(5, '30th'), "The publication date lands.", "stamp")],
         "December 30th", "close", "paper"),
    shot("s6-b", cut['s6b'], LENGTH,
         "The payoff: the probe in the tundra under the radar track, the count held, the page marked open to read.",
         "Back to the overhead of the opening: the probe in the moss, OVER 385,000 at the top, the orange flight line drawn across the ground and the dated page beside the probe. On \"open\" a lichen tag reads OPEN TO READ. In the last half second the flight line, page and tag lift away and the frame settles on the opening picture.",
         "Everything in one frame: the hand probe, the flight's track, the count and the date, and that the data is free to use.",
         "open access tag", "unfolds beside the page", 5, "open", [],
         [lab("count", "published it", "OVER 385,000"), lab("open", "open for anyone to read", "OPEN TO READ", wt(5, 'anyone'))],
         "overhead", "hold", "The camera holds still on the answer, then settles to the opening frame.",
         "The last frame is the opening frame: the probe and the count over the moss.",
         [snd("chime as the open tag unfolds", wt(5, 'open'), "The payoff: the data is open.", "chime", -28)],
         "open for anyone to read", "overhead", "ground", hold="payoff hold on the probe, the count and the open tag"),
]

lines = []
ids = ['l1', 'l2', 'l3', 'l4', 'l5', 'l6']
accents = [('place', 0), ('eighteen', 1), ('radar', 2), ('calibrate', 3), ('tuning', 4), ('open', 5)]
claims = [["S02-C02"], ["S02-C02"], ["S02-C03"], ["S02-C04"], ["S02-C05"], ["S02-C01"]]
for i, lid in enumerate(ids):
    ln = L[i]
    aw, ai = accents[i]
    lines.append({"line_id": lid, "text": ln['text'], "start_s": ln['start_s'], "end_s": ln['end_s'],
                  "accent_word": aw, "accent_word_s": wt(ai, aw), "claim_ids": claims[i], "shots": shots[lid]})

beats = [
    {"beat_id": "b1", "summary": "Over 385,000 soil readings from Alaska and northwest Canada now sit in one place.", "link_to_next": "BUT", "lines": [lines[0]]},
    {"beat_id": "b2", "summary": "It took eighteen field teams, 2005 to 2024, to gather them.", "link_to_next": "THEREFORE", "lines": [lines[1]]},
    {"beat_id": "b3", "summary": "Many readings line up with NASA radar flights overhead.", "link_to_next": "THEREFORE", "lines": [lines[2]]},
    {"beat_id": "b4", "summary": "The authors say it can calibrate and check remote sensing algorithms.", "link_to_next": "BUT", "lines": [lines[3]]},
    {"beat_id": "b5", "summary": "Yet its use reaches past radar to tuning Earth system models.", "link_to_next": "THEREFORE", "lines": [lines[4]]},
    {"beat_id": "b6", "summary": "Scientific Data published it on December 30th, open to read.", "link_to_next": "END", "lines": [lines[5]]},
]

old = {}
try:
    old = json.load(open(E + '/scene_plan.json')).get('music', {})
except Exception:
    pass
plan = {
    "film_id": "velocity-2026-12-30-1-ground-truth",
    "edition": "2026-12-30-velocity-1",
    "fps": 30,
    "planned_utc": "2026-12-31T07:40:00Z",
    "proposition": "Over 385,000 soil readings that eighteen field teams took by hand across Alaska and northwest Canada now sit in one open dataset, and the authors say it can check the radar and satellites flying over the same ground.",
    "payoff_frame": "The overhead of the opening: the steel probe in the moss under the orange radar flight line, OVER 385,000 held at the top, the page stamped PUBLISHED DECEMBER 30TH beside it and the OPEN TO READ tag, held from \"open\" before it settles back to frame 0.",
    "hook_question": "Where do over 385,000 soil readings now sit?",
    "hook_answered_at_s": wt(0, 'one', 2),
    "voice": {"sha256": T['voice_sha256'], "timing": "room/voice_timing.json", "lead_s": T['lead_s'], "gap_s": T['gap_s']},
    "stake": {"words": "soil", "on_screen_s": wt(0, 'soil'), "shot_id": "s1-a" if wt(0, 'soil') < cut['s1b'] else "s1-b"},
    "protagonist": {"cast_id": "teams", "named_in_line": "l2", "objective": OBJ, "obstacle": OBS},
    "cast": [{"cast_id": "teams", "role": "the field teams who probe the soil by hand (engineer cast, back lit, no likeness)",
              "named_in_line": "l2", "named_words": "field teams"}],
    "key_idea_metaphors": {"candidates": [
        "a steel thaw probe in the moss as the single reading, multiplied across the ground",
        "the radar plane's orange swath lighting up the readings under it, ground truth for the sky",
        "two bars, the radar estimate sliding to meet the ground reading"],
        "chosen": "the probe in the moss is the reading; the swath and the bars show what it checks"},
    "notes": "Weighed three pictures for the key idea (key_idea_metaphors). Field season, low sun: every shot is a custom V1Field component. Word times are the room's lock (whisper onsets, measured speech ends).",
    "beats": beats,
    "music": old or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": True},
    "ending": {"last_line_id": "l6", "loops_to_frame_0": "The last frame settles on the opening overhead: the probe in the moss and OVER 385,000 at the top, the same marks as frame 0."},
    "length_s": LENGTH,
}
json.dump(plan, open(E + '/scene_plan.json', 'w'), indent=1)
print('wrote', E + '/scene_plan.json')
