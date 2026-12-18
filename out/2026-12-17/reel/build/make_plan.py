"""Builds scene_plan.json, kit.json and custom/V140Times.ts for the 2026-12-17 deck Reel from the locked voice_timing.json.
--keep-cuts keeps plan.music and the snapped shot starts from an existing scene_plan.json."""
import json, sys
from pathlib import Path
ED = '2026-12-17'
R = Path('/home/user/alaskaaicarousels')
B = R / 'out/2026-12-17/reel'
T = json.loads((R / 'out/2026-12-17/room/voice_timing.json').read_text())
W = T['words']
OFF = 0.04
EV = {}  # key -> (line_id, word, occ, offset)


def norm(s):
    return ''.join(ch for ch in s.lower() if ch.isalnum() or ch in '$.')


def wt(li, word, occ=1, off=OFF):
    n = 0
    for w in W:
        if w['line'] == li and norm(w['w']).strip('.') == norm(word).strip('.'):
            n += 1
            if n == occ:
                return round(w['start_s'] + off, 3)
    raise SystemExit(f'no word {word} in line {li}')


def ev(key, li, word, occ=1, off=OFF):
    EV[key] = (f'l{li+1}', word, occ, off)
    return wt(li, word, occ, off)


def snd(kind, what, at, why):
    return {"type": "sfx", "kind": kind, "what": what, "at_s": at, "why": why}


def lab(i, carries, text=None, at=None):
    d = {"id": i, "carries_words": carries}
    if text is not None:
        d["text_on_screen"] = text
    if at is not None:
        d["at_s"] = at
    return d


AEA = "aea"
HAND_WHY = "The authority's drafting hand is already at the chart table when the cut lands, mid task"


def char(li, word, verb, objective, obstacle, occ=1, off=OFF, key=None):
    t = ev(key, li, word, occ, off) if key else wt(li, word, occ, off)
    return {"cast_id": AEA, "acts_on_words": word, "verb": verb, "peak_s": t,
            "objective": objective, "obstacle": obstacle, "entrance": "E1", "entrance_why": HAND_WHY}


S = []


def shot(li, sid, start, framing, angle, move, motivated, purpose, sees, adds, who, verb, pw, pocc=1, poff=OFF,
         chars=(), labels=(), sound=(), hold=None, carry="", trans="cut", caption=""):
    d = {"shot_id": sid, "start_s": start, "duration_s": None, "scene": "film", "framing": framing,
         "purpose": purpose, "what_the_viewer_sees": sees, "what_it_adds_beyond_the_words": adds,
         "action": {"who": who, "verb": verb, "peak_s": ev(sid + '_peak', li, pw, pocc, poff), "peak_word": pw},
         "characters": list(chars), "props_and_labels": list(labels),
         "camera": {"angle": angle, "move": move, "motivated_by": motivated, "easing": "ease in out"},
         "carry_into_next_cut": carry, "transition": trans, "sound": list(sound), "caption_chunk": caption}
    if hold:
        d["hold"] = hold
    S.append((li, d, pocc))


def mid_pause(li_prev, li_next):
    a = [w for w in W if w['line'] == li_prev][-1]['end_s']
    b = [w for w in W if w['line'] == li_next][0]['start_s']
    return round((a + b) / 2, 2)


def onset(li, word, occ=1):
    return wt(li, word, occ, 0.0)


def word_gap(li, a, b):
    wa = [w for w in W if w['line'] == li and norm(w['w']).strip('.') == norm(a)][0]
    wb = [w for w in W if w['line'] == li and w['start_s'] >= wa['end_s'] and norm(w['w']).strip('.') == norm(b)][0]
    return round((wa['end_s'] + wb['start_s']) / 2, 2)


# ---- line 1 ----
shot(0, "s1", 0.0, "medium", "wide", "slow creep in", "A slow creep toward the empty segment the dividers measure",
     "Opens on the money as a measured length, so the stake has a size before the place is named",
     "A chart sheet: a strip of upper Cook Inlet with the whole magenta cable and Anchorage at the top; under it a dollar bar, dark ink FEDERAL, a gold SECURED length and an empty dashed length; the drafting hand holds brass dividers at the empty length's left end and steps them across it",
     "How big the hole is against the federal award and the money already secured, on one fixed scale, and that the cost share is the authority's",
     "the drafting hand", "steps the brass dividers across the empty segment", "needs", poff=0.27,
     chars=[char(0, "needs", "steps the dividers across the empty segment", "measure how much of the match is missing",
                 "the segment has no money in it", off=0.27, key="s1_div")],
     labels=[lab("need", "$142.3 million", "$142.3 MILLION", 0.0),
             lab("aea", "Alaska's energy authority", "ENERGY AUTHORITY COST SHARE", ev("s1_aea", 0, "energy")),
             lab("fed", "more", "FEDERAL"), lab("sec", "more", "SECURED"),
             lab("anc", "Cook Inlet power link", "ANCHORAGE"),
             lab("more", "more", "STILL TO BE FOUND", ev("s1_more", 0, "more"))],
     sound=[snd("stamp", "divider points land on the far end of the empty segment", wt(0, "needs", 1, 0.27), "The stake landing on its own length is the hook's weight")],
     hold="Moving hold while the dividers step across and the cost share is bracketed", carry="The cable strip at the top becomes the full chart",
     caption="$142.3 million more")
shot(0, "s2", onset(0, "build"), "wide", "overhead", "slow creep in", "Settling onto the inlet as the water is named and the cable lights",
     "Puts the link on its real water so the viewer knows where the line runs",
     "The full code drawn chart of upper Cook Inlet from above, relief on the shores, the magenta submarine cable whole between the west shore and the Kenai shore, Anchorage and Kenai marked",
     "Where the link crosses, Anchorage and Kenai for scale, and a note that the route is schematic, not as surveyed",
     "magenta cable", "lights up along its whole length", "link",
     labels=[lab("cook", "Cook Inlet", "Cook Inlet", ev("s2_cook", 0, "Inlet")),
             lab("anc2", "Cook Inlet power link", "ANCHORAGE"), lab("ken", "Cook Inlet power link", "KENAI"),
             lab("note", "power link", "SCHEMATIC ROUTE, NOT AS SURVEYED")],
     hold="Moving hold while the water name lands and the cable lights", carry="A paper slip drops onto this chart",
     caption="the Cook Inlet power link")
# ---- line 2 ----
shot(1, "s3", mid_pause(0, 1), "insert", "insert", "creep in", "Closing on the slip's rows as they are read",
     "Brings the governor's list onto the chart table as a document the viewer can read",
     "A cream paper slip drops onto the chart, headed FY2028 proposed capital projects; its energy authority rows type in and two of them light gold",
     "That the list is the FY2028 proposed capital budget, and what the two lines are: bulk fuel upgrades and Round 19 renewable energy grants",
     "paper slip", "drops onto the chart table", "governor's",
     labels=[lab("hdr", "the governor's December 15th capital list", "FY2028 PROPOSED CAPITAL PROJECTS"),
             lab("rows", "capital list", "ENERGY AUTHORITY", ev("s3_rows", 1, "list")),
             lab("r1", "two energy authority lines", "BULK FUEL UPGRADES"),
             lab("r2", "two energy authority lines", "ROUND 19 RENEWABLE ENERGY GRANTS", ev("s3_two", 1, "two"))],
     sound=[snd("paper", "the slip lands on the chart", wt(1, "governor's"), "The list arriving is the turn against the need")],
     hold="Moving hold while the rows type in", carry="The camera pulls back to the whole slip on the chart",
     trans="J cut under the governor's", caption="the governor's December 15th list")
shot(1, "s4", onset(1, "lines"), "medium", "medium", "pull back", "Pulling back so the empty row sits beside the lit ones",
     "Shows the list has no line for the link by ringing the empty row on the same slip",
     "The whole slip on the chart; under the two gold rows an empty dashed row, and a sepia revision cloud draws itself round it",
     "A chart correction mark round the empty row, so the missing line reads as a correction to the document",
     "sepia revision cloud", "rings the empty row", "none",
     labels=[lab("cloud", "none for the link", "NONE FOR THE LINK", ev("s4_cloud", 1, "link"))],
     carry="The slip lifts off and the empty segment returns close", caption="and none for the link")
# ---- line 3 ----
shot(2, "s5", 12.15, "close", "close", "track right", "Travelling with the pencil as it draws past the empty segment",
     "Shows the authority acting: its course line runs on under the empty money segment and past it",
     "Close on the empty dashed segment of the dollar bar, the secured gold running in off the left frame edge at its true length, a little under half the segment as $64.2 million is to $142.3 million; below it the drafting hand on a brass parallel rule tagged AUTHORITY draws an inked course line forward, under the segment and past it with an arrowhead",
     "That the authority's line goes on while the money segment stays empty, drawn as a course on the chart table",
     "the drafting hand", "draws the course line forward under the empty segment", "wait",
     chars=[char(2, "wait", "draws the course line forward under the empty segment", "keep the cable purchase moving",
                 "the full sum is not there yet", key="s5_pen")],
     labels=[lab("rule", "the authority", "AUTHORITY", ev("s5_rule", 2, "authority")),
             lab("sum", "the full sum", None, ev("s5_sum", 2, "full"))],
     hold="Moving hold while the course line draws", carry="The course line runs on into a cable plant calendar band",
     trans="J cut under Still", caption="it won't wait for the full sum")
shot(2, "s6", word_gap(2, "sum", "It"), "insert", "insert", "creep in", "Creeping toward the slot as the clamp closes on it",
     "Makes the aim concrete: a reserved slot of cable plant time, clamped as a plan",
     "A plain cream calendar band of cable plant time; in it a dashed reserved slot holding a coil of magenta submarine cable; the drafting hand pushes brass clamps shut on the slot, and the year lands inside it",
     "That the slot is cable plant capacity, the year 2027, and that the slot stays dashed, held as an aim rather than filled",
     "the drafting hand", "pushes the brass clamps shut on the slot", "lock",
     chars=[char(2, "lock", "pushes the brass clamps shut on the 2027 slot", "hold a cable plant slot in 2027",
                 "it is only an aim while the money is missing", key="s6_clamp")],
     labels=[lab("aim", "It aims", "THE AUTHORITY'S AIM", ev("s6_aim", 2, "aims")),
             lab("cap", "a cable plant slot", "CABLE PLANT CAPACITY", ev("s6_cap", 2, "plant")),
             lab("yr", "twenty twenty seven", "2027", ev("s6_yr", 2, "twenty", 1))],
     sound=[snd("hit", "brass clamps click shut", wt(2, "lock"), "The lock is a physical click")],
     hold="Moving hold while the clamps close and the year lands", carry="The course line from the slot runs back left to the gold fix and the tray",
     caption="a cable plant slot in 2027")
# ---- line 4 ----
shot(3, "s7", mid_pause(2, 3), "medium", "pov", "tilt", "The sheet tilts as seen from the authority's side of the table, the tray coming toward us",
     "Shows who must answer: two cards resting at the lip of the authority's tray drop in",
     "The chart sheet tilted away from the authority's side of the table: the course line runs from the 2027 slot back to a gold fix; in the foreground a tray marked AUTHORITY with two paper cards, RESPONDENT and RESPONSE, resting at its lip that drop in",
     "That the firms' answers are prequalification responses that go into the authority's tray, on the same course as the 2027 slot",
     "two answer cards", "drop into the authority's tray", "turn",
     labels=[lab("tray", "turn in their answers", "AUTHORITY"),
             lab("resp", "firms", "RESPONDENT"), lab("res", "their answers", "RESPONSE")],
     sound=[snd("drop", "answer cards drop into the tray", wt(3, "turn"), "The answers landing")],
     carry="The gold fix on the course line becomes the subject", trans="J cut under So", caption="firms must turn in")
shot(3, "s8", onset(3, "answers"), "close", "close", "slow push in", "Easing toward the fix as its date is stamped and the course inks on",
     "Fixes the deadline as a firm gold fix on the course while the money segment stays empty above it",
     "Flat and close on a gold chart fix cased in ink on the course line; the date stamps under the fix, then the course inks on past it toward the 2027 slot at the right edge, while the empty $142.3 million segment stays dashed at the top of the frame, the secured gold running in off the left frame edge at its true length, a little under half the segment as $64.2 million is to $142.3 million",
     "That the deadline moves the purchase on while the $142.3 million segment above it is still empty",
     "gold fix", "takes the date stamped under it", "22nd",
     labels=[lab("date", "December 22nd", "DECEMBER 22ND"),
             lab("course", "prequalify", None, ev("s8_course", 3, "prequalify")),
             lab("seg", "for the work", "$142.3 MILLION")],
     sound=[snd("stamp", "the date stamps under the fix", wt(3, "22nd"), "A firm date is stamped, not plotted")],
     hold="Moving hold while the date stamps and the course inks on", carry="The empty segment held at the top of the frame becomes the subject", caption="answers by December 22nd")
# ---- line 5 ----
shot(4, "s9", mid_pause(3, 4), "insert", "insert", "creep in", "Creeping onto the empty segment as the pencil meets it",
     "Starts the answer to the hook: the authority's pencil goes to the empty segment to look for ways to fill it",
     "Close on the empty dashed $142.3 million segment, the secured gold running in off the left frame edge at its true length, a little under half the segment as $64.2 million is to $142.3 million; the drafting hand sets its pencil point on the segment's far end",
     "That the options are measured against that one empty length",
     "the drafting hand", "sets its pencil on the empty segment", "options",
     chars=[char(4, "options", "sets its pencil point on the empty segment", "find money to fill the $142.3 million segment",
                 "none of the options is settled", key="s9_pen")],
     labels=[lab("seg9", "its options", "$142.3 MILLION")],
     carry="The pencil leaves the segment for the first row", trans="J cut under Now", caption="its options include")
shot(4, "s10", onset(4, "more", 1), "medium", "medium", "creep in", "Following the pencil down to each row as it is named",
     "Lists the first two options as the hand draws a pencil leader from the empty segment to each",
     "The empty segment at the top with the secured gold running in off the left frame edge at its true length, a little under half the segment as $64.2 million is to $142.3 million, the drafting hand drawing a pencil leader from it down to a row, STATE MONEY, then a second leader to USDA AND DOE LOANS",
     "Who the federal loans come from: the USDA and DOE programs",
     "the drafting hand", "draws a pencil leader from the empty segment to the first row", "state",
     chars=[char(4, "state", "draws a pencil leader from the empty segment to each option", "find money to fill the $142.3 million segment",
                 "none of the options is settled", key="s10_pen")],
     labels=[lab("o1", "more state money", "STATE MONEY"),
             lab("o2", "federal loan programs", "USDA AND DOE LOANS", ev("s10_o2", 4, "federal"))],
     carry="The leaders drawn close stay as the camera returns to frame 0's framing", caption="more state money and federal loans")
shot(4, "s11", onset(4, "include", 2), "medium", "wide", "hold", "No move, the payoff holds on frame 0's sheet and its open list",
     "Payoff: four pencil leaders fan from the one empty $142.3 million segment to four options, none inked in",
     "Back on frame 0's chart sheet: the cable strip, the dollar bar with its empty dashed segment and $142.3 MILLION, and under it the hand drawing leaders to ITS OWN BONDS and STATE BONDS, then lifting the pencil clear, a blank dashed row left under the list",
     "Four ways in, none settled: the segment stays dashed and empty and the list stays open with a blank row",
     "the drafting hand", "lifts the pencil clear of the sheet", "state", pocc=2, poff=-0.02,
     chars=[char(4, "state", "draws leaders to its own bonds and state bonds, then lifts the pencil", "fill the segment",
                 "the list stays open, nothing is inked in", occ=2, off=-0.02, key="s11_lift")],
     labels=[lab("o3", "more of its own bonds", "ITS OWN BONDS", ev("s11_o3", 4, "own")),
             lab("o4", "state bonds", "STATE BONDS"),
             lab("blank", "state bonds", None)],
     sound=[snd("chime", "soft chime as the pencil lifts", wt(4, "state", 2, -0.02), "Payoff, the options sit beside the empty segment")],
     hold="Payoff hold from the pencil lift to the last frame, no camera move, named emotional hold",
     carry="The dollar bar, $142.3 MILLION, the cable strip and the drafting hand are frame 0's; the loop returns to them",
     caption="its own bonds and state bonds")

LENGTH = round(min(35.0, T['length_s'] + 1.99), 2)  # L1: at most 2.0 s after the last word
KEEP = '--keep-cuts' in sys.argv
pp = B / 'scene_plan.json'
old = json.loads(pp.read_text()) if pp.exists() else {}
if KEEP and old:
    starts = {s['shot_id']: s['start_s'] for b in old['beats'] for l in b['lines'] for s in l['shots']}
    for li, d, _ in S:
        d['start_s'] = starts.get(d['shot_id'], d['start_s'])
for i, (li, d, _) in enumerate(S):
    end = S[i + 1][1]['start_s'] if i + 1 < len(S) else LENGTH
    d['duration_s'] = round(end - d['start_s'], 3)

accents = [("needs", 1), ("none", 1), ("wait", 1), ("22nd", 1), ("options", 1)]
claims = [["C49", "C47", "C48"], ["C61", "C78"], ["C51"], ["C44", "C45"], ["C50"]]
summ = ["Alaska's energy authority needs $142.3 million more in matching money for the Cook Inlet power link.",
        "The governor's December 15th capital list carries two energy authority lines and no line for the link.",
        "The authority says it won't wait for full funding and aims to secure cable plant capacity in 2027.",
        "Firms' answers to the prequalification are due December 22nd.",
        "The authority's options include more state money, federal loans, more of its own bonds and state bonds."]
links = ["BUT", "BUT", "THEREFORE", "BUT", "END"]
beats = []
for b in range(5):
    tl = T['lines'][b]
    beats.append({"beat_id": f"b{b+1}", "summary": summ[b], "link_to_next": links[b],
                  "lines": [{"line_id": f"l{b+1}", "text": tl['text'], "start_s": tl['start_s'], "end_s": tl['end_s'],
                             "accent_word": accents[b][0], "accent_word_s": wt(b, accents[b][0], 1, 0.0), "claim_ids": claims[b],
                             "shots": [d for li, d, _ in S if li == b]}]})
plan = {
    "film_id": ED + "-deck-reel", "edition": ED, "fps": 30,
    "planned_utc": "2026-12-18T10:45:00Z",
    "proposition": "Alaska's energy authority still needs $142.3 million of its match for the Cook Inlet power link, the December 15th capital list has no line for it, and it is buying ahead anyway.",
    "payoff_frame": "Frame 0's sheet: four pencil leaders fan from the one empty $142.3 million segment to the four options the authority names, the pencil lifted, a blank dashed row under the list.",
    "hook_question": "Where would the rest of the money for the Cook Inlet power link come from?",
    "hook_answered_at_s": EV and wt(4, "options"),
    "voice": {"sha256": T['voice_sha256'], "timing": "out/2026-12-17/room/voice_timing.json", "lead_s": 0.15, "gap_s": 0.3},
    "stake": {"words": "Alaska's energy authority needs", "on_screen_s": 0.0, "shot_id": "s1"},
    "protagonist": {"cast_id": AEA, "named_in_line": "l1", "objective": "Build the Cook Inlet power link",
                    "obstacle": "$142.3 million of its match is not yet found and the December 15th list has no line for it"},
    "cast": [{"cast_id": AEA, "role": "The Alaska Energy Authority, shown as the drafting hand at the chart table (brass dividers, parallel rule and pencil, brass clamps), never a person or likeness",
              "named_in_line": "l1", "named_words": "Alaska's energy authority"}],
    "key_idea_metaphors": {"candidates": ["a dollar scale in the chart margin whose last length is an empty dashed segment",
                                          "a correction slip pasted on the chart with a revision cloud round the missing line",
                                          "a course line plotted ahead past the empty segment, with a dead reckoning aim and a firm gold fix"],
                           "chosen": "all three on one chart sheet; the money never touches the cable, which is drawn whole on every shot"},
    "notes": "Weighed three pictures for the money: a partitioned cable, a separate dollar scale, a ledger bar. The cable stays whole on every shot and the money lives only on the dollar scale in the margin, so no stretch of water reads as the unfunded part. Map: raster relief and coast from assets/geo/ak-cookinlet-dem.json in the house projection, Anchorage, Kenai and Cook Inlet placed from the gazetteer (build/map.json, geo_check OK). Route is schematic and labelled so.",
    "beats": beats,
    "music": old.get('music') or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": False},
    "ending": {"last_line_id": "l5", "loops_to_frame_0": "The last frame is frame 0's framing and layout: the same cable strip, dollar bar, empty dashed segment, $142.3 MILLION figure and drafting hand. Only the pencil leaders and option rows, on bare paper at frame 0, differ, so the replay reads as the same sheet with the question reopened."},
    "length_s": LENGTH,
}
plan["hook_answered_at_s"] = wt(4, "options")  # s9 action peak: the pencil meets the empty segment
pp.write_text(json.dumps(plan, indent=1) + "\n")

props, events = [], []
for li, d, occ in S:
    pid = 'k_' + d['shot_id']
    props.append({"id": pid, "type": "chip", "x": -400, "y": -400, "args": {"text": ".", "fill": "#000"}})
    at = {"line": f"l{li+1}", "word": d['action']['peak_word'] if d['action']['peak_word'] != '22nd' else 'December'}
    at["occurrence"] = occ
    events.append({"prop": pid, "act": "show", "at": at})
kit = {"scenes": {"film": {"set": "office", "set_args": {}, "actors": [], "props": props, "events": events}},
       "shots": {d['shot_id']: {"scene": "film", "component": "V140Film"} for li, d, _ in S},
       "captions": True, "tag": "",
       "grade": {"warmth": 0.02, "vignette": 0.18, "grain": 0.02, "bloom": 0.08}}
(B / 'build/kit.json').write_text(json.dumps(kit, indent=1) + "\n")
ts = ["// Event keys for V140Film, written by build/make_plan.py from the plan (line, word, occurrence, offset_s)."]
ts.append("export const EV: Record<string, {line: string; word: string; occurrence: number; offset_s: number}> = {")
for k, (l, w, o, f) in EV.items():
    ts.append(f"  {json.dumps(k)}: {{line: {json.dumps(l)}, word: {json.dumps(w)}, occurrence: {o}, offset_s: {f}}},")
ts.append("};")
(B / 'build/custom/V140Times.ts').write_text("\n".join(ts) + "\n")
print('ok', LENGTH, len(S), 'shots', len(EV), 'events')
