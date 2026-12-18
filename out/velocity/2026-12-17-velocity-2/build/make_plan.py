"""Builds scene_plan.json and kit.json for 2026-12-17-velocity-2 from the locked voice_timing.json.
Keeps plan.music (written by video_kit.py music) and the snapped shot starts when re-run with --keep-cuts."""
import json, sys
from pathlib import Path
ED = '2026-12-17-velocity-2'
E = Path('/home/user/velocity-worktree/out/velocity') / ED
T = json.loads(Path(f'/home/user/velocity-worktree/out/{ED}/room/voice_timing.json').read_text())
W = T['words']


def wt(line, word, occ=1, off=0.04):
    n = 0
    for w in W:
        if w['line'] == line and w['w'].lower().strip(".,'") == word.lower():
            n += 1
            if n == occ:
                return round(w['start_s'] + off, 3)
    raise SystemExit(f'no word {word} in line {line}')


def snd(kind, what, at, why):
    return {"type": "sfx", "kind": kind, "what": what, "at_s": at, "why": why}


WP = "wp"


def char(li, word, verb, entrance="E1"):
    return {"cast_id": WP, "acts_on_words": word, "verb": verb, "peak_s": wt(li, word),
            "objective": "Find out how AIDEA's recent decisions were made",
            "obstacle": "Four days in, with no conclusions yet and a folder of commitments already made",
            "entrance": entrance, "entrance_why": "She is already at the review board when the cut lands, mid task"}


S = []


def shot(li, sid, start, scene, framing, angle, move, motivated, purpose, sees, adds, who, verb, pw,
         chars=(), labels=(), sound=(), hold=None, carry="", trans="cut", caption=""):
    d = {"shot_id": sid, "start_s": start, "duration_s": None, "scene": scene, "framing": framing,
         "purpose": purpose, "what_the_viewer_sees": sees, "what_it_adds_beyond_the_words": adds,
         "action": {"who": who, "verb": verb, "peak_s": wt(li, pw), "peak_word": pw},
         "characters": list(chars), "props_and_labels": list(labels),
         "camera": {"angle": angle, "move": move, "motivated_by": motivated, "easing": "ease in out"},
         "carry_into_next_cut": carry, "transition": trans, "sound": list(sound), "caption_chunk": caption}
    if hold:
        d["hold"] = hold
    S.append((li, d))


# line 1
shot(0, "s1", 0.0, "table", "wide", "overhead", "slow creep in", "The eye goes to the AIDEA folder as the cash lands around it",
     "Opens on the review table with AIDEA's folder as the money is said, so the stake has a place",
     "Looking down on a dark review table, a manila folder tabbed AIDEA, four stacks of banded cash dropping beside it",
     "Whose money it is (AIDEA, the state development bank) and the figure written out as $200 MILLION",
     "cash stacks", "drop onto the review table beside the folder", "million",
     labels=[{"id": "folder", "carries_words": "Alaska state money", "text_on_screen": "AIDEA"},
             {"id": "figure", "carries_words": "Two hundred million dollars", "text_on_screen": "$200 MILLION", "at_s": wt(0, "dollars")}],
     sound=[snd("drop", "cash stacks thud on the table", wt(0, "million"), "The money landing is the hook's weight")],
     carry="The cash stacks become the gold bar on the commitments sheet", trans="match cut on the gold", caption="$200 million")
shot(0, "s2", 2.9, "timeline", "medium", "medium", "truck right", "Travelling with the gold bar as it runs from October to December",
     "Puts the commitments on a calendar line so the viewer sees how fast the money went out",
     "A cream sheet with an October, November, December line; a gold bar runs along it and a flag plants at October",
     "The span is about ten weeks on a calendar, the board as the one that committed it, and a statement slip from the governor's office",
     "gold commitment bar", "runs from October to December", "committed",
     labels=[{"id": "board", "carries_words": "AIDEA's board", "text_on_screen": "AIDEA BOARD", "at_s": wt(0, "board")},
             {"id": "oct", "carries_words": "since October", "text_on_screen": "OCT NOV DEC", "at_s": wt(0, "October")},
             {"id": "stmt", "carries_words": "the governor says", "text_on_screen": "WRITTEN STATEMENT, GOVERNOR'S OFFICE", "at_s": wt(0, "says")}],
     hold="Moving hold while the bar runs and the flag and slip land", carry="The calendar line narrows to the tally card on a desk",
     caption="committed since October")
# line 2
shot(1, "s3", 6.9, "desk", "close", "close", "push in", "Closing on the tally card as the marks are drawn",
     "Shows how new she is by counting the days as marks, without a date that would contradict the report",
     "A desk corner with a fresh card headed DAYS ON THE JOB, four ink tally marks drawn one after another, a KTUU news slip landing",
     "The days counted as marks on her desk and the source, KTUU on December 16th",
     "ink tally marks", "draw themselves on the card", "four",
     labels=[{"id": "ktuu", "carries_words": "KTUU reports", "text_on_screen": "KTUU, DECEMBER 16TH", "at_s": wt(1, "reports")}],
     sound=[snd("tick", "pen ticks", wt(1, "four"), "Each mark is a day on the job")],
     carry="The desk card leads into her review board", trans="J cut under four", caption="four days in")
shot(1, "s4", 8.5, "office", "medium wide", "wide", "creep", "Following her as she leans to the decision list",
     "Introduces the protagonist acting, the new director at a board of recent AIDEA decisions",
     "The new director beside an easel list of recent AIDEA decisions, her nameplate landing, then leaning in to read",
     "Her title and the items on the list: the data center investments, the Houston land transfer, a seismic program, fiber decisions",
     "the new director", "leans in to read the decision list", "looking",
     chars=[char(1, "looking", "leans in to the list of decisions")],
     labels=[{"id": "nameplate", "carries_words": "Becky Windt Pearson", "text_on_screen": "BECKY WINDT PEARSON", "at_s": wt(1, "Becky")},
             {"id": "list", "carries_words": "how decisions were made", "text_on_screen": "RECENT DECISIONS"}],
     hold="Moving hold while she leans to the list", carry="Her eyeline drops to the calendar strip", trans="cut on her look", caption="Becky Windt Pearson")
shot(1, "s5", 11.8, "days14", "insert", "insert", "tilt down", "Following the red flags as they fall onto the tiles",
     "Shows the decisions she is checking were crowded into the old administration's final two weeks",
     "A strip of fourteen calendar tiles headed THE LAST 14 DAYS, red flags dropping onto most of them",
     "When the decisions were made, the last 14 days of the Dunleavy administration, per KTUU",
     "red flags", "drop onto the last fourteen days", "decisions",
     labels=[{"id": "strip", "carries_words": "how decisions were made", "text_on_screen": "DUNLEAVY'S LAST 14 DAYS"}],
     carry="The flagged strip pulls up to the station microphone", caption="how decisions were made")
# line 3
shot(2, "s6", 13.75, "station", "close", "close", "tilt up", "The microphone flag swings into view as the station is said",
     "Places the source, so the viewer knows this came from an interview with the station",
     "A news microphone; its cube flag swings round to face the camera reading KTUU",
     "That this is reported speech to one station, not an agency release",
     "microphone flag", "swings round to face camera", "station",
     carry="The microphone lowers to the review table", trans="J cut under she", caption="told the station")
shot(2, "s7", 14.85, "table2", "wide", "overhead", "crane down", "Lowering to the table as a second folder lands",
     "Shows the agency's review joined by the Attorney General's Office as two folders clipped together",
     "AIDEA's manila folder on the table; a navy folder marked ATTORNEY GENERAL'S OFFICE drops beside it and a steel clip snaps them together",
     "The two offices as two physical files joined into one review, and the source line saying it was told to KTUU",
     "navy folder", "drops beside AIDEA's folder", "Attorney",
     labels=[{"id": "ag", "carries_words": "Attorney General's Office", "text_on_screen": "ATTORNEY GENERAL'S OFFICE"},
             {"id": "src", "carries_words": "on that review", "text_on_screen": "AS TOLD TO KTUU", "at_s": wt(2, "review")}],
     sound=[snd("paper", "folder slaps the table", wt(2, "Attorney"), "The second office arriving is the turn")],
     hold="Moving hold while the clip closes on the two folders", carry="The camera drops into the open AIDEA folder",
     caption="Attorney General's Office")
# line 4
shot(3, "s8", 18.3, "pull", "insert", "insert", "push in", "Pushing in as the first sheet comes out of the folder",
     "Pulls the first item out of the review folder: the subsidiary's data center investments",
     "The AIDEA folder open, a sheet headed DATA CENTER INVESTMENTS rising out of it, then a tab clipped on naming the subsidiary",
     "The subsidiary's purpose, formed to attract data centers, printed on its tab",
     "first sheet", "rises out of the AIDEA folder", "investments",
     labels=[{"id": "sheet1", "carries_words": "data center investments", "text_on_screen": "DATA CENTER INVESTMENTS"},
             {"id": "tab", "carries_words": "Alaska Data Corporation subsidiary", "text_on_screen": "FORMED TO ATTRACT DATA CENTERS", "at_s": wt(3, "Corporation")}],
     hold="Moving hold while the sheet rises and the tab clips on", carry="The sheet lays flat under the lamp",
     caption="data center investments")
shot(3, "s9", 22.3, "stamp", "medium", "medium", "hold", "Still frame so the stamp is the only motion",
     "Marks the investments sheet as under review with a stamp the viewer sees land",
     "The investments sheet flat under a desk lamp; a red UNDER REVIEW stamp slams onto it",
     "The stamp's small print: with the Attorney General's Office, no conclusions yet",
     "red stamp", "slams onto the investments sheet", "review",
     labels=[{"id": "stamp", "carries_words": "under review", "text_on_screen": "UNDER REVIEW"},
             {"id": "noconc", "carries_words": "are under review", "text_on_screen": "NO CONCLUSIONS YET"}],
     sound=[snd("stamp", "rubber stamp", wt(3, "review"), "The stamp is the review made visible")],
     carry="The stamped sheet slides aside for a second sheet", trans="J cut under the", caption="under review")
# line 5
shot(4, "s10", 24.7, "pull2", "insert", "insert", "tilt up", "Rising with the second sheet out of the folder",
     "Pulls a second, different item out of the same review folder: state land in Houston",
     "A second sheet rising from the AIDEA folder, headed STATE LAND, HOUSTON, with a surveyor's outline on it",
     "That the review is a folder of several items, and this one is land, not an investment",
     "second sheet", "rises out of the AIDEA folder", "also",
     labels=[{"id": "sheet2", "carries_words": "state land in Houston", "text_on_screen": "STATE LAND, HOUSTON"}],
     carry="The sheet's outline becomes a grid of square miles", trans="J cut under the", caption="state land")
shot(4, "s11", 26.4, "map", "close", "close", "pull back", "Pulling back from the parcel grid until Alaska is in frame",
     "Gives the parcel its size in square miles and then its place on the Alaska map",
     "Thirty one-mile squares filling a grid, then the camera pulls back as the grid shrinks into a pin at Houston on a coded Alaska map with Anchorage for scale",
     "The parcel's size as thirty squares, Houston's place north of Anchorage, and an honest note that the grid shows scale, not the parcel's shape",
     "one mile squares", "fill the parcel grid", "thirty",
     labels=[{"id": "size", "carries_words": "thirty square miles", "text_on_screen": "30 SQUARE MILES", "at_s": wt(4, "miles")},
             {"id": "note", "carries_words": "square miles", "text_on_screen": "SCALE ONLY, NOT THE PARCEL'S SHAPE"},
             {"id": "pin", "carries_words": "Houston", "text_on_screen": "HOUSTON", "at_s": wt(4, "Houston")}],
     sound=[snd("pop", "pin lands on Houston", wt(4, "Houston"), "The place lands on the map")],
     hold="Moving hold while the grid fills and the map arrives", carry="The map gives way to her raised hand",
     caption="30 square miles")
# line 6
shot(5, "s13", 30.1, "office", "medium close", "close", "push in", "Pushing in on her raised hand",
     "Shows the protagonist acting on the pause, a raised palm at the decision board",
     "The new director at the decision list raising a flat palm, the list behind her",
     "That the pause is her agency's own choice, made while the list is checked",
     "the new director", "raises a flat palm to halt the list", "reviews",
     chars=[char(5, "reviews", "raises a flat palm to halt the list", entrance="E3")],
     labels=[{"id": "list", "carries_words": "while it reviews", "text_on_screen": "RECENT DECISIONS"}],
     carry="Her palm cuts to the folder seen from above", trans="J cut under while", caption="while it reviews")
shot(5, "s14", 31.4, "table3", "wide", "overhead", "hold", "Static payoff, back to the opening table so the loop closes",
     "Ends on the payoff: the same AIDEA folder from the opening, now held shut by a pause band",
     "Looking down on the review table and AIDEA's closed folder; a red band wraps it reading PAUSED, ALL DISCRETIONARY ACTION",
     "The pause as a band on the very folder the money opened on, tagged as AIDEA's pledge, not a finished act",
     "red pause band", "wraps the AIDEA folder shut", "pause",
     labels=[{"id": "folder", "carries_words": "the agency", "text_on_screen": "AIDEA"},
             {"id": "band", "carries_words": "pause all discretionary action", "text_on_screen": "PAUSED, ALL DISCRETIONARY ACTION"},
             {"id": "pledge", "carries_words": "has pledged", "text_on_screen": "AIDEA'S PLEDGE"}],
     sound=[snd("chime", "soft chime", wt(5, "pause"), "Payoff, the pause lands on the folder")],
     hold="Payoff hold on the banded folder, 3.6 seconds, no camera move", carry="The banded folder is frame 0's folder; the loop returns to it",
     caption="pause all discretionary action")

LENGTH = 35.0
KEEP = '--keep-cuts' in sys.argv
pp = E / 'scene_plan.json'
old = json.loads(pp.read_text()) if pp.exists() else {}
if KEEP and old:
    starts = {s['shot_id']: s['start_s'] for b in old['beats'] for l in b['lines'] for s in l['shots']}
    for li, d in S:
        d['start_s'] = starts.get(d['shot_id'], d['start_s'])
for i, (li, d) in enumerate(S):
    end = S[i + 1][1]['start_s'] if i + 1 < len(S) else LENGTH
    d['duration_s'] = round(end - d['start_s'], 3)

accents = ["million", "looking", "Attorney", "investments", "thirty", "pause"]
claims = [["C12", "C11"], ["C01", "C02", "C14", "C04"], ["C02"], ["C03", "C13", "C10"], ["C05"], ["C15"]]
summ = ["The governor's office says AIDEA's board made $200 million in commitments since October.",
        "Four days in, per KTUU, new director Becky Windt Pearson is looking at how decisions were made.",
        "She told KTUU the agency is working with the Attorney General's Office on that review.",
        "The review covers the data center investments of AIDEA's Alaska Data Corporation subsidiary.",
        "The review also takes in thirty square miles of state land in Houston.",
        "While it reviews, AIDEA has pledged to pause all discretionary agency action."]
links = ["BUT", "THEREFORE", "THEREFORE", "BUT", "THEREFORE", "END"]
beats = []
for b in range(6):
    tl = T['lines'][b]
    beats.append({"beat_id": f"b{b+1}", "summary": summ[b], "link_to_next": links[b],
                  "lines": [{"line_id": f"l{b+1}", "text": tl['text'], "start_s": tl['start_s'], "end_s": tl['end_s'],
                             "accent_word": accents[b], "accent_word_s": wt(b, accents[b]), "claim_ids": claims[b],
                             "shots": [d for li, d in S if li == b]}]})
plan = {
    "film_id": ED, "edition": ED, "fps": 30,
    "planned_utc": "2026-12-18T07:50:00Z",
    "proposition": "AIDEA committed $200 million since October; its new director is now reviewing those decisions with the Attorney General's Office and has pledged a pause.",
    "payoff_frame": "AIDEA's folder from the opening, held shut by a red band reading PAUSED, ALL DISCRETIONARY ACTION.",
    "hook_question": "Who is checking how two hundred million dollars of state money was committed?",
    "hook_answered_at_s": wt(1, "Becky"),
    "voice": {"sha256": T['voice_sha256'], "timing": f"out/{ED}/room/voice_timing.json", "lead_s": 0.15, "gap_s": 0.3},
    "stake": {"words": "Alaska state money", "on_screen_s": wt(0, "dollars"), "shot_id": "s1"},
    "protagonist": {"cast_id": WP, "named_in_line": "l2", "objective": "Find out how AIDEA's recent decisions were made",
                    "obstacle": "The commitments are already made and she has no conclusions yet"},
    "cast": [{"cast_id": WP, "role": "Becky Windt Pearson, AIDEA's new executive director, drawn as the house's agency figure, no likeness",
              "named_in_line": "l2", "named_words": "Becky Windt Pearson"}],
    "key_idea_metaphors": {"candidates": ["a review folder whose items are pulled out one by one",
                                          "a red stamp landing on each item under review",
                                          "a band that holds the folder shut while the review runs"],
                           "chosen": "all three, the folder carries the film, the stamp marks the review, the band is the payoff"},
    "notes": "Weighed three pictures for the review: the folder, the stamp and the band. The folder is the review, not the subsidiary, so Houston is never drawn inside a data center file. Map: Alaska outline from AK_GEO_PATH, Houston and Anchorage placed with akProject from the gazetteer.",
    "beats": beats,
    "music": old.get('music') or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": False},
    "ending": {"last_line_id": "l6", "loops_to_frame_0": "AIDEA's folder on the review table from above returns to frame 0's framing and state."},
    "length_s": LENGTH,
}
pp.write_text(json.dumps(plan, indent=1) + "\n")

# kit: one hidden scene whose chip events mark each custom shot's peak; the office scene is the kit's own world.
props, events = [], []
for li, d in S:
    if d['scene'] == 'office':
        continue
    pid = 'k_' + d['shot_id']
    props.append({"id": pid, "type": "chip", "x": -400, "y": -400, "args": {"text": ".", "fill": "#000"}})
    events.append({"prop": pid, "act": "show", "at": {"line": f"l{li+1}", "word": d['action']['peak_word']}})
office = {"set": "office", "set_args": {"easel_x": 730, "easel_y0": 585, "easel_y1": 1385, "easel_w": 500},
          "actors": [{"id": "wp", "cast": "official", "x": 300, "y": 1560, "scale": 1.5, "speaks": False, "emotion": "neutral", "look_at": "prop:list"}],
          "props": [{"id": "list", "type": "notice", "x": 510, "y": 640,
                     "args": {"ref": "AIDEA  /  UNDER REVIEW", "title": "Recent decisions",
                              "subtitle": "Reported by KTUU, December 16th",
                              "rows": ["Alaska Data Corporation data center investments",
                                       "Houston state land transfer",
                                       "Proposed 3D seismic exploration program",
                                       "Fiber project decisions, last month",
                                       "How gains and losses were accounted"]}},
                    {"id": "nameplate", "type": "chip", "x": 300, "y": 1120, "args": {"text": "BECKY WINDT PEARSON", "fill": "#1f3346"}}],
          "events": [{"prop": "list", "act": "cascade", "at": {"s": 0}, "until": {"s": 8.3}},
                     {"prop": "nameplate", "act": "show", "at": {"line": "l2", "word": "Becky"}},
                     {"actor": "wp", "gesture": "lean", "at": {"line": "l2", "word": "looking"}, "target": "prop:list.row1"},
                     {"prop": "list", "act": "highlight", "at": {"line": "l2", "word": "decisions"}, "args": {"row": 1}},
                     {"actor": "wp", "gesture": "holdup", "at": {"line": "l6", "word": "reviews"}, "hold_s": 1.0},
                     {"prop": "list", "act": "dim", "at": {"line": "l6", "word": "agency"}, "args": {"except": -1}}]}
kit = {"scenes": {"film": {"set": "office", "set_args": {}, "actors": [], "props": props, "events": events},
                  "office": office},
       "shots": {d['shot_id']: ({"scene": "office", "subject": "actor:wp.chest"} if d['scene'] == 'office'
                                else {"scene": "film", "component": "V2Film"}) for li, d in S},
       "captions": True, "tag": "ILLUSTRATION",
       "grade": {"warmth": 0.04, "vignette": 0.35, "grain": 0.03, "bloom": 0.2}}
# plan shots name the kit scene they render with
for li, d in S:
    d['scene'] = 'office' if d['scene'] == 'office' else 'film'
plan_text = json.loads(pp.read_text())
for b in plan_text['beats']:
    for l in b['lines']:
        for s in l['shots']:
            s['scene'] = 'office' if s['scene'] == 'office' else 'film'
            s['framing_tag'] = None
            del s['framing_tag']
pp.write_text(json.dumps(plan_text, indent=1) + "\n")
(E / 'build/kit.json').write_text(json.dumps(kit, indent=1) + "\n")
print('ok', LENGTH, len(S), 'shots')
