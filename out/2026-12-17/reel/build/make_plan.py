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


def char(li, word, verb, occ=1, entrance="E1", key=None):
    t = ev(key, li, word, occ) if key else wt(li, word, occ)
    return {"cast_id": AEA, "acts_on_words": word, "verb": verb, "peak_s": t,
            "objective": "Build the Cook Inlet power link", "obstacle": "$142.3 million of its match is not yet found",
            "entrance": entrance, "entrance_why": "The authority's drafting hand is already at the chart table when the cut lands, mid task"}


S = []


def shot(li, sid, start, framing, angle, move, motivated, purpose, sees, adds, who, verb, pw, pocc=1,
         chars=(), labels=(), sound=(), hold=None, carry="", trans="cut", caption=""):
    d = {"shot_id": sid, "start_s": start, "duration_s": None, "scene": "film", "framing": framing,
         "purpose": purpose, "what_the_viewer_sees": sees, "what_it_adds_beyond_the_words": adds,
         "action": {"who": who, "verb": verb, "peak_s": ev(sid + '_peak', li, pw, pocc), "peak_word": pw},
         "characters": list(chars), "props_and_labels": list(labels),
         "camera": {"angle": angle, "move": move, "motivated_by": motivated, "easing": "ease in out"},
         "carry_into_next_cut": carry, "transition": trans, "sound": list(sound), "caption_chunk": caption}
    if hold:
        d["hold"] = hold
    S.append((li, d))


# ---- line 1 ----
shot(0, "s1", 0.0, "medium", "wide", "slow creep in", "The eye travels along the dollar scale to the open segment the dividers measure",
     "Opens on the money as a measured length, so the stake has a size before the place is named",
     "A printed chart sheet: the whole magenta cable on a strip of upper Cook Inlet at the top, and below it a dollar scale in the margin, dark federal ink, a gold secured length and an empty dashed length that brass dividers step across",
     "The split of the cost share on one fixed scale: $206.5 million federal, $64.2 million secured in gold, and the empty dashed length still to be found",
     "brass dividers", "step open across the empty dashed segment", "needs",
     chars=[char(0, "needs", "open the brass dividers across the empty segment", key="s1_div")],
     labels=[lab("aea", "Alaska's energy authority", "AEA COST SHARE", ev("s1_aea", 0, "energy")),
             lab("fed", "Alaska's energy authority", "$206.5 MILLION FEDERAL"),
             lab("sec", "Alaska's energy authority", "$64.2 MILLION SECURED"),
             lab("need", "$142.3 million", "$142.3 MILLION", ev("s1_need", 0, "needs", 1, 0.27)),
             lab("more", "more", "STILL TO BE FOUND", ev("s1_more", 0, "more"))],
     sound=[snd("stamp", "the figure is stamped under the empty segment", wt(0, "needs", 1, 0.27), "The stake landing on its own length is the hook's weight")],
     hold="Moving hold while the dividers open and the figure lands", carry="The cable strip at the top becomes the full chart",
     caption="$142.3 million more")
shot(0, "s2", 4.75, "wide", "overhead", "slow creep in", "Settling onto the inlet as the water is named and the cable lights",
     "Puts the link on its real water so the viewer knows where the line runs",
     "The full code drawn chart of upper Cook Inlet from above, relief on the shores, the magenta submarine cable whole between the west shore and the Kenai shore, Anchorage and Kenai marked",
     "Where the link crosses, Anchorage and Kenai for scale, and a note that the route is schematic, not as surveyed",
     "magenta cable", "lights up along its whole length", "link",
     labels=[lab("cook", "Cook Inlet", "Cook Inlet", ev("s2_cook", 0, "Inlet")),
             lab("anc", "Cook Inlet power link", "ANCHORAGE"), lab("ken", "Cook Inlet power link", "KENAI"),
             lab("note", "power link", "SCHEMATIC ROUTE, NOT AS SURVEYED")],
     hold="Moving hold while the water name lands and the cable lights", carry="A paper slip drops onto this chart",
     caption="the Cook Inlet power link")
# ---- line 2 ----
shot(1, "s3", 6.80, "insert", "insert", "push in", "Closing on the slip's rows as they are read",
     "Brings the governor's list onto the chart table as a document the viewer can read",
     "A cream paper slip drops onto the chart, headed with the governor's proposed capital projects; its Alaska Energy Authority rows type in and two of them light gold",
     "That the list is the FY2028 proposed capital budget, and what the two lines are: bulk fuel upgrades and Round 19 renewable energy grants",
     "paper slip", "drops onto the chart table", "governor's",
     labels=[lab("hdr", "the governor's December 15th capital list", "FY2028 PROPOSED CAPITAL PROJECTS"),
             lab("rows", "capital list", "ALASKA ENERGY AUTHORITY", ev("s3_rows", 1, "list")),
             lab("r1", "two energy authority lines", "BULK FUEL UPGRADES"),
             lab("r2", "two energy authority lines", "ROUND 19 RENEWABLE ENERGY GRANTS", ev("s3_two", 1, "two"))],
     sound=[snd("paper", "the slip lands on the chart", wt(1, "governor's"), "The list arriving is the turn against the need")],
     hold="Moving hold while the rows type in", carry="The camera pulls back to the whole slip",
     trans="J cut under the governor's", caption="the governor's December 15th list")
shot(1, "s4", 10.7, "medium", "medium", "pull back", "Pulling back so the empty row sits beside the lit ones",
     "Shows the list has no line for the link by ringing the empty row on the same slip",
     "The whole slip on the chart; under the two gold rows an empty ruled row, and a sepia revision cloud draws itself round it",
     "The name the list leaves out, CIPLink, written by the cloud as a chart correction",
     "sepia revision cloud", "rings the empty row", "none",
     labels=[lab("cloud", "none for the link", "NO CIPLINK LINE")],
     carry="The slip lifts off and the dollar scale returns", caption="and none for the link")
# ---- line 3 ----
shot(2, "s5", 12.45, "medium close", "close", "track right", "Travelling with the pencil as it plots past the empty segment",
     "Shows the authority acting: it keeps plotting procurement while the money segment stays empty",
     "The dollar scale's empty dashed segment in the upper margin; a brass parallel rule and a pencil tagged AEA set down and draw an inked course line forward, under and past the empty segment, above a window of the chart with the whole cable",
     "That the thing moving ahead is procurement, drawn as a course, while the empty segment stays unfilled",
     "the authority's pencil", "draws the course line past the empty segment", "wait",
     chars=[char(2, "wait", "draws the procurement course forward with its pencil", key="s5_pen")],
     labels=[lab("rule", "the authority", "AEA", ev("s5_rule", 2, "authority")),
             lab("proc", "it won't wait", "PROCUREMENT", ev("s5_proc", 2, "says"))],
     hold="Moving hold while the course line draws", carry="The course line runs on into a 2027 calendar band",
     trans="J cut under the authority", caption="it won't wait for the full sum")
shot(2, "s6", 15.55, "close", "insert", "creep", "Creeping toward the slot as the clamp closes on it",
     "Makes the aim concrete: a reserved slot of cable plant time, clamped in pencil as a plan",
     "A chart inset with the whole cable in the corner; below it a hatched band of cable plant time where a coil of magenta submarine cable sits in a dashed reserved slot, and brass clamps close round it",
     "What the slot is, submarine cable manufacturing capacity, and that it is marked as an aim with a dead reckoning circle, not a firm fix",
     "brass clamps", "close round the reserved slot", "lock",
     chars=[char(2, "lock", "clamps the reserved slot with brass clamps", key="s6_clamp")],
     labels=[lab("aim", "It aims", "AEA'S AIM", ev("s6_aim", 2, "aims", 1, 0.24)),
             lab("cap", "a cable plant slot", "SUBMARINE CABLE MANUFACTURING CAPACITY", ev("s6_cap", 2, "plant")),
             lab("yr", "twenty twenty seven", "2027", ev("s6_yr", 2, "seven"))],
     sound=[snd("hit", "brass clamps click shut", wt(2, "lock"), "The lock is a physical click")],
     hold="Moving hold while the clamps close and the year lands", carry="The calendar gives way to the chart and the answers coming in",
     caption="a cable plant slot in 2027")
# ---- line 4 ----
shot(3, "s7", 19.50, "medium wide", "medium", "push in", "Pushing toward the cable as the answers set off",
     "Shows who must answer: two answer cards, a cable supplier and an installer, travel in across the chart toward the authority",
     "The chart closer on the whole magenta cable; two paper answer cards marked CABLE SUPPLIER and INSTALLER travel in from the edges of the sheet",
     "That the answers come from two kinds of firm and head to the authority as prequalification responses",
     "answer cards", "travel in across the chart", "installers",
     labels=[lab("sup", "cable suppliers", "CABLE SUPPLIER", ev("s7_sup", 3, "suppliers")),
             lab("ins", "installers", "INSTALLER")],
     carry="The cards travel on into the tray beside the gold fix", trans="J cut under cable", caption="cable suppliers and installers")
shot(3, "s8", 21.2, "close", "close", "hold", "Still frame so the tray, the fix and its notes are the only motion",
     "Lands the answers in the authority's tray and fixes the deadline as a firm gold fix on the course",
     "Under a window of the chart with the whole cable, the answer cards drop into a tray marked AEA beside a gold chart fix cased in ink on the course line; the date stamps under the fix, then two short notes in mono type",
     "That this step is an expression of interest, and that a limited request for proposals follows for those who qualify",
     "gold fix", "stamps the date onto the course", "22nd",
     labels=[lab("tray", "turn in their answers", "AEA", ev("s8_tray", 3, "answers")),
             lab("date", "December 22nd", "DECEMBER 22ND"),
             lab("eoi", "prequalify", "EXPRESSION OF INTEREST", ev("s8_eoi", 3, "prequalify")),
             lab("rfp", "for the work", "THEN A LIMITED RFP", ev("s8_rfp", 3, "work"))],
     sound=[snd("drop", "answer cards drop into the tray", wt(3, "answers"), "The answers landing"),
            snd("stamp", "the date stamps beside the fix", wt(3, "22nd"), "A firm date is stamped, not plotted")],
     hold="Moving hold while the cards drop, the date stamps and the notes land", carry="The course runs back to the dollar scale", caption="answers by December 22nd")
# ---- line 5 ----
shot(4, "s9", 26.45, "insert", "insert", "creep", "Creeping along the empty segment as the options are listed",
     "Starts the answer to the hook: the open list of ways the empty segment could be filled",
     "Close on the empty dashed segment of the dollar scale; a bracket drops from it to an open list whose first two rows type in",
     "The options by name: state capital appropriations, and USDA and DOE loan programs",
     "options list", "opens under the empty segment", "options",
     labels=[lab("opt", "its options include", "OPTIONS INCLUDE"),
             lab("o1", "more state money", "STATE CAPITAL APPROPRIATIONS", ev("s9_o1", 4, "state", 1)),
             lab("o2", "federal loan programs", "USDA AND DOE LOAN PROGRAMS", ev("s9_o2", 4, "federal"))],
     hold="Moving hold while the list opens and its first rows type in", carry="The camera returns to frame 0's dollar scale", trans="J cut under its", caption="its options include")
shot(4, "s10", 30.75, "medium", "wide", "hold", "No move, the payoff holds on the scale and its open list",
     "Payoff: the empty $142.3 million segment beside the four options, an open list with a blank row",
     "Back on frame 0's chart sheet: the whole cable strip, the dollar scale with its empty dashed segment, and under it the open list completing with a blank ruled row",
     "AEA's own bonding authority and general obligation bonds by name, and the blank row that keeps the list open",
     "open list", "completes under the empty segment", "own",
     labels=[lab("o3", "more of its own bonds", "AEA BONDING AUTHORITY"),
             lab("o4", "state bonds", "GENERAL OBLIGATION BONDS", ev("s10_o4", 4, "state", 2))],
     sound=[snd("chime", "soft chime as the list completes", wt(4, "state", 2), "Payoff, the options sit beside the need")],
     hold="Payoff hold on the dollar scale and the open list, over 3 seconds, no camera move",
     carry="The dollar scale and the cable strip are frame 0's; the loop returns to them",
     caption="its own bonds and state bonds")

LENGTH = round(T['length_s'] + 1.3, 2)
KEEP = '--keep-cuts' in sys.argv
pp = B / 'scene_plan.json'
old = json.loads(pp.read_text()) if pp.exists() else {}
if KEEP and old:
    starts = {s['shot_id']: s['start_s'] for b in old['beats'] for l in b['lines'] for s in l['shots']}
    for li, d in S:
        d['start_s'] = starts.get(d['shot_id'], d['start_s'])
for i, (li, d) in enumerate(S):
    end = S[i + 1][1]['start_s'] if i + 1 < len(S) else LENGTH
    d['duration_s'] = round(end - d['start_s'], 3)

accents = [("needs", 1), ("none", 1), ("wait", 1), ("22nd", 1), ("options", 1)]
claims = [["C49", "C47", "C48"], ["C61", "C78"], ["C51"], ["C44", "C45"], ["C50"]]
summ = ["Alaska's energy authority needs $142.3 million more in matching money for the Cook Inlet power link.",
        "The governor's December 15th capital list carries two AEA lines and no line for the link.",
        "AEA says it won't wait for full funding and aims to secure cable plant capacity in 2027.",
        "Cable suppliers' and installers' prequalification answers are due December 22nd.",
        "AEA's options include more state money, federal loans, more AEA bonds and state bonds."]
links = ["BUT", "BUT", "THEREFORE", "THEREFORE", "END"]
beats = []
for b in range(5):
    tl = T['lines'][b]
    beats.append({"beat_id": f"b{b+1}", "summary": summ[b], "link_to_next": links[b],
                  "lines": [{"line_id": f"l{b+1}", "text": tl['text'], "start_s": tl['start_s'], "end_s": tl['end_s'],
                             "accent_word": accents[b][0], "accent_word_s": wt(b, accents[b][0], 1, 0.0), "claim_ids": claims[b],
                             "shots": [d for li, d in S if li == b]}]})
plan = {
    "film_id": ED + "-deck-reel", "edition": ED, "fps": 30,
    "planned_utc": "2026-12-18T10:30:00Z",
    "proposition": "Alaska's energy authority still needs $142.3 million of its match for the Cook Inlet power link, the December 15th capital list has no line for it, and it is buying ahead anyway.",
    "payoff_frame": "The dollar scale's empty $142.3 million segment beside the open list of options AEA names, under the whole cable on the chart.",
    "hook_question": "Where would the rest of the money for the Cook Inlet power link come from?",
    "hook_answered_at_s": EV and wt(4, "options"),
    "voice": {"sha256": T['voice_sha256'], "timing": "out/2026-12-17/room/voice_timing.json", "lead_s": 0.15, "gap_s": 0.3},
    "stake": {"words": "Alaska's energy authority needs", "on_screen_s": wt(0, "needs", 1, 0.27), "shot_id": "s1"},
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
    "ending": {"last_line_id": "l5", "loops_to_frame_0": "The dollar scale with its empty dashed segment and the whole cable strip return to frame 0's framing and state."},
    "length_s": LENGTH,
}
plan["hook_answered_at_s"] = wt(4, "options")
pp.write_text(json.dumps(plan, indent=1) + "\n")

props, events = [], []
for li, d in S:
    pid = 'k_' + d['shot_id']
    props.append({"id": pid, "type": "chip", "x": -400, "y": -400, "args": {"text": ".", "fill": "#000"}})
    events.append({"prop": pid, "act": "show", "at": {"line": f"l{li+1}", "word": d['action']['peak_word'] if d['action']['peak_word'] != '22nd' else 'December'}})
kit = {"scenes": {"film": {"set": "office", "set_args": {}, "actors": [], "props": props, "events": events}},
       "shots": {d['shot_id']: {"scene": "film", "component": "V140Film"} for li, d in S},
       "captions": True, "tag": "ILLUSTRATION",
       "grade": {"warmth": 0.02, "vignette": 0.18, "grain": 0.02, "bloom": 0.08}}
(B / 'build/kit.json').write_text(json.dumps(kit, indent=1) + "\n")
ts = ["// Event keys for V140Film, written by build/make_plan.py from the plan (line, word, occurrence, offset_s)."]
ts.append("export const EV: Record<string, {line: string; word: string; occurrence: number; offset_s: number}> = {")
for k, (l, w, o, f) in EV.items():
    ts.append(f"  {json.dumps(k)}: {{line: {json.dumps(l)}, word: {json.dumps(w)}, occurrence: {o}, offset_s: {f}}},")
ts.append("};")
(B / 'build/custom/V140Times.ts').write_text("\n".join(ts) + "\n")
print('ok', LENGTH, len(S), 'shots', len(EV), 'events')
