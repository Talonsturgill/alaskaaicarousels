"""Round 2 scene_plan.json for 2026-12-30-velocity-1 from the locked voice_timing.json."""
import json
ROOT = '/home/user/velocity-worktree'
E = ROOT + '/out/velocity/2026-12-30-velocity-1'
T = json.load(open(ROOT + '/out/2026-12-30-velocity-1/room/voice_timing.json'))
LENGTH = 32.2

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

def lab(i, carries, text=None, at=None):
    d = {"id": i, "carries_words": carries}
    if text: d["text_on_screen"] = text
    if at is not None: d["at_s"] = at
    return d

OBJ = "Measure how wet the ground is by hand at her one spot, so radar and satellites have ground truth to check against."
OBS = "One person can only stand on one spot, and the tundra around every team's flag is far too big for anyone to walk."

def tech(acts, verb, line, word, entrance, why, occ=1, eyeline=None):
    c = {"cast_id": "teams", "acts_on_words": acts, "verb": verb, "peak_s": wt(line, word, occ),
         "objective": OBJ, "obstacle": OBS, "entrance": entrance, "entrance_why": why}
    if eyeline: c["eyeline"] = eyeline
    return c

def shot(sid, start, end, purpose, sees, adds, who, verb, pl, pw, chars, props, angle, move, motivated, carry,
         sound, caption, framing, hold=None, occ=1):
    s = {"shot_id": sid, "start_s": round(start, 3), "duration_s": round(end - start, 3), "framing": framing,
         "scene": "field", "purpose": purpose, "what_the_viewer_sees": sees, "what_it_adds_beyond_the_words": adds,
         "action": {"who": who, "verb": verb, "peak_s": wt(pl, pw, occ), "peak_word": pw},
         "characters": chars, "props_and_labels": props,
         "camera": {"angle": angle, "move": move, "motivated_by": motivated, "easing": "standard"},
         "carry_into_next_cut": carry, "transition": "cut", "sound": sound, "caption_chunk": caption}
    if hold: s["hold"] = hold
    return s

C = {'s1b': 2.32, 's2a': 5.67, 's3a': 8.87, 's3b': 10.62, 's4a': 14.47, 's4b': 17.27, 's5a': 18.87,
     's5b': 22.47, 's6a': 25.27, 's6b': 27.0}
shots = {}
shots['l1'] = [
  shot("s1-a", 0.0, C['s1b'], "Opens on one field technician pushing a steel probe into the tundra moss at her one spot.",
       "Frame 0 is lit: a side view at low sun, a field technician in a parka at a steel soil probe on mossy tundra under a slate sky. On \"Eighteen\" the plate 18 FIELD TEAMS lands, on \"measured\" she leans and drives the probe down, on \"wet\" a SOIL WATER bar fills beside her.",
       "What one reading physically is: a person with a steel probe in the moss, and that it reads soil water at that point.",
       "the technician", "drives the probe into the moss", 0, "measured",
       [tech("measured", "drives the probe into the moss", 0, "measured", "E1",
             "She is already at her spot at frame 0; the film opens mid task on the person, not on a title.")],
       [lab("teams", "Eighteen field teams", "18 FIELD TEAMS", 0.15), lab("water", "wet", "SOIL WATER", 1.92)],
       "medium", "creep", "A slow creep keeps her and the probe the one subject while the plate and bar land.",
       "Her spot, the probe in the moss, carries into the overhead of the same spot.",
       [], "Eighteen field teams", "medium"),
  shot("s1-b", C['s1b'], C['s2a'], "Cranes up from her spot to show the other seventeen teams' flags landing across the ground.",
       "Overhead of the same spot: the probe handle, her hood and her flag in the moss. The camera cranes up and from \"Alaska\" to \"Canada\" seventeen more flags drop onto the tundra one by one, eighteen in all. On \"years\" ONE FLAG, ONE TEAM lands low in frame.",
       "That eighteen teams means eighteen separate spots spread far apart, each flag a team on its own ground.",
       "team flags", "drop onto the tundra one by one", 0, "Alaska", [],
       [lab("flags", "field teams"), lab("each", "years", "ONE FLAG, ONE TEAM", wt(0, 'years'))],
       "overhead", "crane up", "Craning up from her one spot is how the other teams come into view.",
       "The pull back keeps going into the wide country of the next cut.",
       [snd("tick as the first team flag drops on the tundra", wt(0, 'Alaska'), "Each team lands on its own spot.", "tick")],
       "in Alaska and northwest Canada", "overhead"),
]
shots['l2'] = [
  shot("s2-a", C['s2a'], C['s3a'], "Shows the obstacle: the pull back to how much ground nobody is standing on.",
       "The camera keeps pulling up until the eighteen flags are small rings in a huge spread of tundra and ponds. On \"spots\" everything outside the rings goes dark; on \"stood\" UNMEASURED GROUND lands at the top.",
       "How small the measured spots are against the ground between them, which no reading covers.",
       "the ground outside the rings", "goes dark around the eighteen rings", 1, "spots", [],
       [lab("rings", "the spots where they stood"), lab("unmeasured", "stood", "UNMEASURED GROUND", wt(1, 'stood'))],
       "wide", "pull", "The pull back is the argument: the wider it gets, the smaller the known spots.",
       "The dark country and the rings hold into the swath shot from the same height.",
       [], "only the spots where they stood", "extreme wide"),
]
shots['l3'] = [
  shot("s3-a", C['s3a'], C['s3b'], "The radar swath sweeps across the same wide country and lights the teams' spots it crosses.",
       "Same height over the dark country and rings. An orange radar swath sweeps in from the left and on \"line\" settles across the ground; the flags inside it turn orange with a ring. RADAR SWATH lands at the top as it enters, on \"of\".",
       "Which spots matter to the radar: only the ones its strip crosses at the same time the team was there.",
       "the radar swath", "sweeps across and lights the flags under it", 2, "line", [],
       [lab("swath", "line up in place and time", "RADAR SWATH", wt(2, 'of'))],
       "overhead", "drift", "The swath does the moving, so the camera only drifts.",
       "The orange of the swath carries into the radar beam under the plane.",
       [snd("whoosh as the radar swath sweeps across the ground", wt(2, 'line'), "The strip the flight sees arrives.", "whoosh")],
       "line up in place and time", "wide"),
  shot("s3-b", C['s3b'], C['s4a'], "Puts her under the flight: the radar plane passes over and she looks up at it.",
       "Low angle side view: the technician at her probe, big slate sky. A symmetric twin engine radar plane seen from below crosses left to right, its orange beam sweeping the ground on \"radar\"; on \"overhead\" she turns her head up toward the plane. NASA AIRBORNE RADAR lands on \"NASA\".",
       "That the same moment ties her reading to the plane's: she and the flight see the same ground at the same time.",
       "the radar plane", "crosses overhead and sweeps its beam over her spot", 2, "radar",
       [tech("overhead", "looks up at the plane passing over her", 2, "overhead", "E1",
             "Same person at the same spot as the opening; only the sky changes, so she does not re-enter.", eyeline="up and right, at the plane")],
       [lab("nasa", "NASA radar flights", "NASA AIRBORNE RADAR", wt(2, 'nasa'))],
       "close", "tilt up", "Tilting up from her to the sky follows her eyeline to the plane.",
       "The orange beam on the ground becomes the orange radar bar of the next cut.",
       [], "NASA radar flights overhead", "medium"),
]
shots['l4'] = [
  shot("s4-a", C['s4a'], C['s4b'], "Shows what checking means: the radar estimate bar tuned down to match her ground reading.",
       "Close on the moss with the probe handle, dimmed. THE AUTHORS SAY sits at the top. A RADAR ESTIMATE bar reads high; on \"check\" a GROUND READING bar fills below it; on \"tune\" the radar bar slides back to match the ground bar.",
       "The direction of the fix: the sky's estimate is corrected to the ground, never the other way.",
       "the radar estimate bar", "slides to match the ground reading", 3, "tune", [],
       [lab("say", "the authors say", "THE AUTHORS SAY"), lab("radar", "check", "RADAR ESTIMATE"),
        lab("ground", "check", "GROUND READING", wt(3, 'check') - 0.25)],
       "insert", "drift", "The two bars carry the meaning, so the camera only drifts on the moss.",
       "The matched bars give way to the satellite that the same readings check.",
       [], "check and tune", "insert"),
  shot("s4-b", C['s4b'], C['s5a'], "The satellite crosses and its pixel grid fills over the ground it reads.",
       "A darker slate sky over the tundra horizon. A satellite with two panels crosses on \"satellites\", a pale cone below it; on \"see\" a five by five grid of pixels fills on the ground in shades of wet. SATELLITE PIXELS lands at the top on \"above\".",
       "That a satellite reads the ground in squares much larger than one person's spot.",
       "the satellite", "crosses and fills its pixel grid on the ground", 3, "satellites", [],
       [lab("pixels", "see from above", "SATELLITE PIXELS", wt(3, 'above'))],
       "wide", "crane down", "Craning down from the sky lands the eye on the pixels.",
       "The ground of the pixels becomes the soil column of the next cut.",
       [], "satellites see from above", "wide"),
]
shots['l5'] = [
  shot("s5-a", C['s5a'], C['s5b'], "Cuts into the soil column as readings fill it, and the count lands as the voice says it.",
       "A cross section of the ground: moss, dark peat, thawed soil, grey frozen ground, the steel probe in it. From \"over\" readings dot the column faster and faster. On \"thousand\" the plate OVER 385,000 lands at the top and stays there into the next cut.",
       "That each of the readings is a measurement in the soil layers above the frozen ground.",
       "the count plate", "lands at the top of the column", 4, "thousand", [],
       [lab("count", "over three hundred eighty-five thousand", "OVER 385,000", wt(4, 'thousand') - 0.2)],
       "close", "push", "The slow push follows the column filling.",
       "The reading dots fly on into the dataset sheet.",
       [snd("hit as the count plate lands", wt(4, 'thousand'), "The number lands on its word.", "hit")],
       "over 385,000 readings", "medium close"),
  shot("s5-b", C['s5b'], C['s6a'], "The readings gather into one sheet, and the publication stamp lands on its word.",
       "OVER 385,000 held at the top; below it a paper dataset sheet with a SCIENTIFIC DATA header on peat. Reading dots stream in from the left and on \"one\" the last of them settle into the rows. On \"dataset\" a stamp PUBLISHED DECEMBER 30TH lands on the sheet.",
       "The journal and the day it was published, December 30th, which the line does not say.",
       "the publication stamp", "lands on the dataset sheet", 4, "dataset", [],
       [lab("sheet", "one open dataset", "SCIENTIFIC DATA"), lab("countkeep", "readings", "OVER 385,000"),
        lab("stamp", "dataset", "PUBLISHED DECEMBER 30TH")],
       "insert", "truck", "A small truck keeps the sheet alive while the dots arrive.",
       "The sheet's grid of rows gives way to the satellite map's grid.",
       [snd("stamp as the publication stamp lands", wt(4, 'dataset'), "The stamp lands on the sheet.", "stamp")],
       "sit in one open dataset", "insert"),
]
shots['l6'] = [
  shot("s6-a", C['s6a'], C['s6b'], "The satellite map tile drops out of the sky onto her own spot and lands on her reading.",
       "Overhead of her spot again: probe, hood, flag in the moss. A five by five satellite map tile descends from above and shrinks onto the ground, its centre pixel orange, landing exactly over her probe on \"maps\". SATELLITE MAP lands low on \"Alaska's\".",
       "Which pixel her reading checks: the one square of the map that holds her spot.",
       "the satellite map tile", "lands over her probe", 5, "maps", [],
       [lab("map", "satellite maps", "SATELLITE MAP", wt(5, 'alaskas'))],
       "overhead", "push", "The push follows the tile down onto her spot.",
       "Her spot under the orange pixel carries into the side view at ground level.",
       [],
       "satellite maps of Alaska's", "overhead"),
  shot("s6-b", C['s6b'], LENGTH, "The payoff returns to her on the ground, the map pixel and her reading agree, and it settles into frame 0.",
       "The opening frame again: the technician at her probe at low sun, an orange square of ground at her feet. MAP PIXEL and HER READING bars sit beside her at the same level; on \"checked\" a check mark draws. On \"stood\" she presses the probe down again. The bars fade and the frame settles back to frame 0.",
       "That the check works both ways: a map value from orbit next to the value she measured with her own hands.",
       "the check mark", "draws between the map pixel and her reading", 5, "checked",
       [tech("stood", "presses the probe down again", 5, "stood", "E1",
             "Same person, same spot and framing as frame 0; the payoff returns to her, it does not re-enter her.")],
       [lab("mapbar", "satellite maps", "MAP PIXEL"), lab("herbar", "people who stood on it", "HER READING")],
       "medium", "pull", "The small pull back settles to the exact framing of frame 0 for the loop.",
       "The last frame is frame 0: the technician, the probe in the moss, the same sky.",
       [snd("chime as the check mark draws", wt(5, 'checked'), "The map and her reading agree.", "chime")],
       "against people who stood on it", "medium", hold="payoff hold from \"checked\" to the end on her and the agreeing bars."),
]

L = T['lines']
ids = ['l1', 'l2', 'l3', 'l4', 'l5', 'l6']
accents = [('measured', 0), ('spots', 1), ('radar', 2), ('tune', 3), ('thousand', 4), ('checked', 5)]
claims = [["S02-C02"], ["S02-C02"], ["S02-C03"], ["S02-C04"], ["S02-C02", "S02-C01"], ["S02-C04"]]
lines = []
for i, lid in enumerate(ids):
    ln = L[i]
    aw, ai = accents[i]
    lines.append({"line_id": lid, "text": ln['text'], "start_s": ln['start_s'], "end_s": ln['end_s'],
                  "accent_word": aw, "accent_word_s": wt(ai, aw), "claim_ids": claims[i], "shots": shots[lid]})
B = json.load(open(E + '/beats.json'))['beats']
links = [b.get('link_to_next') or 'END' for b in B]
beats = [{"beat_id": B[i]['id'], "summary": B[i]['summary'], "link_to_next": links[i], "lines": [lines[i]]} for i in range(6)]
old = {}
try:
    p = json.load(open(E + '/scene_plan.json'))
    if p.get('length_s') == LENGTH: old = p.get('music', {})
except Exception:
    pass
plan = {
  "film_id": "velocity-2026-12-30-1-people-who-stood-on-it",
  "edition": "2026-12-30-velocity-1", "fps": 30, "planned_utc": "2026-12-31T08:40:00Z",
  "proposition": "Eighteen field teams measured Alaska's wet ground by hand at single spots, and now over 385,000 of those readings, many timed with NASA radar flights, sit in one open dataset the authors say can check what planes and satellites see.",
  "payoff_frame": "The technician back at her one spot at low sun, the MAP PIXEL and HER READING bars level beside her and the check mark drawn, held from \"checked\" and settling into frame 0.",
  "hook_question": "Why would satellites need eighteen teams standing on wet ground?",
  "hook_answered_at_s": wt(5, 'checked'),
  "voice": {"sha256": T['voice_sha256'], "timing": "room/voice_timing.json", "lead_s": T['lead_s'], "gap_s": T['gap_s']},
  "stake": {"words": "the ground", "on_screen_s": wt(0, "ground"), "shot_id": "s1-a"},
  "protagonist": {"cast_id": "teams", "named_in_line": "l1", "objective": OBJ, "obstacle": OBS},
  "cast": [{"cast_id": "teams", "role": "a field technician for the field teams (engineer cast, back lit, no likeness)",
            "named_in_line": "l1", "named_words": "field teams"}],
  "key_idea_metaphors": {"candidates": [
      "one person at one spot against a huge dark country: the reading as a pinprick",
      "the radar swath lighting the spots it crosses: the flight and the team on the same ground at the same time",
      "a satellite map tile landing on her own reading: the map checked against the person"],
      "chosen": "the person at her spot is the reading; the dark country is the obstacle; the tile landing on her is the payoff"},
  "notes": "Round 2 rebuild on the re-signed lines. Every shot is a custom V1Field component. No map, no globe, no land shape: the wide country is moss and ponds with no coastline. Kit tag off; the film draws its own 48 px ILLUSTRATION tag on every frame. Word times are the room's lock.",
  "beats": beats,
  "music": old or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": True},
  "ending": {"last_line_id": "l6", "loops_to_frame_0": "The last frame settles on frame 0: the technician at her probe in the moss under the same slate sky, the bars gone."},
  "length_s": LENGTH,
}
for l in lines:
    for s_ in l['shots']:
        if s_['shot_id'] in ('s6-b', 's1-a'): s_['transition'] = 'match cut'
        if s_['shot_id'] == 's2-a': s_['transition'] = 'continuous pull'
json.dump(plan, open(E + '/scene_plan.json', 'w'), indent=1)
# kit: one scene event at every shot's action peak and character peak
pk = sorted({s['action']['peak_s'] for l in lines for s in l['shots']} | {c['peak_s'] for l in lines for s in l['shots'] for c in s['characters']})
kit = {"scenes": {"field": {"set": "office", "set_args": {}, "actors": [],
        "props": [{"id": "beat", "type": "chip", "x": -400, "y": -400, "args": {"text": " ", "fill": "#000000"}}],
        "events": [{"prop": "beat", "act": "show", "at": {"s": p}} for p in pk]}},
       "shots": {s['shot_id']: {"scene": "field", "component": "V1Field"} for l in lines for s in l['shots']},
       "captions": True, "tag": "",
       "grade": {"warmth": 0.0, "vignette": 0.35, "grain": 0.06, "bloom": 0.25}}
json.dump(kit, open(E + '/kit.json', 'w'), indent=1)
print('wrote plan and kit')
