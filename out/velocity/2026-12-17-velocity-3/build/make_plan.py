"""Builds scene_plan.json and kit.json for 2026-12-17-velocity-3 from voice_timing.json."""
import json, sys
from pathlib import Path
E = Path('/home/user/velocity-worktree/out/velocity/2026-12-17-velocity-3')
T = json.loads(Path('/home/user/velocity-worktree/out/2026-12-17-velocity-3/room/voice_timing.json').read_text())
W = T['words']
def wt(line, word, occ=1):
    n = 0
    for w in W:
        if w['line'] == line and w['norm'] == word.lower().replace("'", "").replace("’", "") or (w['line'] == line and w['w'].lower().strip(".,") == word.lower()):
            n += 1
            if n == occ:
                return round(w['start_s'] + 0.04, 3)
    raise SystemExit(f'no word {word} in line {line}')
def ws(line, word):
    for w in W:
        if w['line'] == line and w['w'].lower().strip(".,") == word.lower():
            return w['start_s']
    raise SystemExit(word)

LINES = [l['text'] for l in T['lines']]
cuts = json.loads(Path(E/'build/cuts.json').read_text()) if (E/'build/cuts.json').exists() else None

def snd(kind, what, at, why):
    return {"type": "sfx", "kind": kind, "what": what, "at_s": at, "why": why}

OIT = "oit"
def char(word_line, word, verb, entrance="E1"):
    return {"cast_id": OIT, "acts_on_words": word, "verb": verb, "peak_s": wt(word_line, word),
            "objective": "Fund the state's servers and licenses for another year",
            "obstacle": "Its new money covers pay and health care, not new tools",
            "entrance": entrance, "entrance_why": "Already on the ledger mid-action, the scene begins in the middle"}

S = []  # (line_index, shot dict)
def shot(li, sid, start, scene, framing, angle, move, motivated, purpose, sees, adds, who, verb, pw, pw_line=None, chars=(), labels=(), sound=(), hold=None, carry="", trans="cut", caption=""):
    pk = wt(pw_line if pw_line is not None else li, pw)
    d = {"shot_id": sid, "start_s": start, "duration_s": None, "scene": scene, "framing": framing,
         "purpose": purpose, "what_the_viewer_sees": sees, "what_it_adds_beyond_the_words": adds,
         "action": {"who": who, "verb": verb, "peak_s": pk, "peak_word": pw},
         "characters": list(chars), "props_and_labels": list(labels),
         "camera": {"angle": angle, "move": move, "motivated_by": motivated, "easing": "ease in out"},
         "carry_into_next_cut": carry, "transition": trans, "sound": list(sound), "caption_chunk": caption}
    if hold: d["hold"] = hold
    S.append((li, d))

shot(0, "s1", 0.0, "chart", "wide", "wide", "slow creep in", "The eye goes to the longest bar, the one the line names",
     "Opens on the state IT office's four budget parts with the servers bar lit as the money is said",
     "A navy ledger chart of four gold bars, the longest flaring as the figure lands, an empty dashed AI row below",
     "The four parts of the office and how much bigger the servers line is than the other three, plus an empty AI row",
     "servers and licenses bar", "flares gold along its whole length", "million",
     chars=[char(0, "million", "lights its servers line")],
     labels=[{"id": "chart", "carries_words": "state IT office"},
             {"id": "figure", "carries_words": "Forty six million dollars", "text_on_screen": "$45,958.1 THOUSAND", "at_s": wt(0, "dollars")}],
     sound=[snd("tick", "counter tick as the bar flares", wt(0, "million"), "The money lands on the bar that holds it")],
     carry="The lit bar's end becomes the Totals row on the page", trans="match cut on the bar", caption="Forty six million")
shot(0, "s2", 2.9, "doc", "insert", "insert", "push in", "Following the highlighter to the Totals row",
     "Puts the real OMB change record on screen so the figure is seen in its source",
     "A cream OMB page close up, component and RDU lines in type, a yellow highlighter sweeping the Totals 45,958.1 row",
     "The figure in the document's own units, the component and RDU numbers and the December 15th release stamp",
     "highlighter", "sweeps across the Totals row", "servers",
     labels=[{"id": "units", "carries_words": "licenses", "text_on_screen": "OMB CHANGE RECORD", "at_s": wt(0, "licenses")},
             {"id": "stamp", "carries_words": "new budget", "text_on_screen": "RELEASED DECEMBER 15TH", "at_s": wt(0, "budget")},
             {"id": "totals", "carries_words": "servers", "text_on_screen": "45,958.1"}],
     hold="Moving hold while the highlighter and labels land", carry="The highlighted row pulls back into the bar's tip", trans="J cut under every", caption="servers and licenses")
shot(1, "s3", 6.2, "sliver", "extreme close", "close", "creep", "The camera rides to the tip of the bar where the new money sits",
     "Shows how thin the new money is against the whole servers line",
     "The gold bar runs off the left edge and at its tip a thin teal sliver glows",
     "Scale: the new money is a sliver of the line, a fraction of one percent wide",
     "teal sliver", "glows at the tip of the bar", "dollar",
     chars=[char(1, "dollar", "shows its new money")],
     labels=[{"id": "sliver", "carries_words": "new dollar", "text_on_screen": "NEW IN FY2028", "at_s": wt(1, "line")}] if False else [{"id": "sliver", "carries_words": "new dollar"}],
     carry="The sliver lifts off the bar", caption="every new dollar")
shot(1, "s4", 7.6, "split", "insert", "insert", "tilt up", "Following the sliver as it rises and splits",
     "Opens the sliver to show what the new money buys, pay and health care only",
     "The sliver lifts and splits into a tall teal salary block and a short coral AlaskaCare block with their amounts",
     "The exact amounts, 260.1 and 31.0 thousand, and that salary is most of it",
     "sliver", "splits into a salary block and a health care block", "salaries",
     labels=[{"id": "salary", "carries_words": "salaries", "text_on_screen": "SALARY $260.1"},
             {"id": "care", "carries_words": "health care", "text_on_screen": "ALASKACARE $31.0", "at_s": wt(1, "health")},
             {"id": "units2", "carries_words": "every new dollar", "text_on_screen": "IN THOUSANDS"}],
     sound=[snd("pop", "block lands", wt(1, "salaries"), "The salary block landing is the answer to where the money goes")],
     hold="Moving hold as the two blocks settle", carry="The two blocks drop into the first change record card", trans="J cut under across", caption="salaries and health care")
shot(2, "s5", 11.3, "cards", "overhead", "overhead", "crane down", "Looking down on the desk as the records are dealt",
     "Lays out all four parts of the office as change record cards so the viewer sees the search covers every part",
     "Four cream change record cards dropping onto a navy desk from above, one for each part of the office",
     "Each card's own adjustment rows, salary and AlaskaCare, for every part",
     "change record card", "drops onto the desk as the fourth part", "four",
     labels=[{"id": "cards", "carries_words": "four budget parts", "text_on_screen": "FY2028 CHANGE RECORDS"}],
     carry="The camera lowers into the rows of the cards", caption="four budget parts")
shot(2, "s6", 13.6, "scan", "medium", "medium", "track down", "Following the magnifier down the rows",
     "Searches every change row for AI and lands on the empty slot so the absence is something the viewer watches happen",
     "A magnifier running down eight rows of salary and AlaskaCare adjustments to a dashed empty row that a red NONE stamp hits",
     "That every row is a pay or health adjustment, and the empty slot where an AI line would sit",
     "red stamp", "hits the empty AI row", "AI",
     labels=[{"id": "airow", "carries_words": "AI or automation", "text_on_screen": "AI OR AUTOMATION"},
             {"id": "none", "carries_words": "not one new change", "text_on_screen": "NONE"}],
     sound=[snd("stamp", "rubber stamp", wt(2, "AI"), "The stamp is the finding, no AI line")],
     hold="Holds on the stamped empty row through automation", carry="The stamped row slides up into the page header", caption="not one names AI")
shot(3, "s7", 17.9, "header", "close", "close", "rack focus", "The pen draws the eye to the word on the cover",
     "Shows on the budget's own cover that this is the governor's proposal, not the final budget",
     "The OMB cover header in type, a red pen circling the word PROPOSED",
     "The document calls itself proposed, which is why it is not final",
     "red pen", "circles the word PROPOSED", "final",
     labels=[{"id": "cover", "carries_words": "this plan", "text_on_screen": "GOVERNOR'S PROPOSED BUDGET"}],
     carry="The circled cover drops onto the calendar", trans="cut on action", caption="not final")
shot(3, "s8", 19.2, "calendar", "wide", "wide", "truck right", "Travelling with the marker along the dates",
     "Puts the budget on the calendar so the viewer sees where it goes next and when",
     "Three calendar tiles on a line, December 15th, January 19th and February 17th, a gold marker walking from the first to the second",
     "The dates in order and the first day of session",
     "gold marker", "lands on January 19th", "nineteenth",
     labels=[{"id": "tiles", "carries_words": "January nineteenth", "text_on_screen": "DEC 15 JAN 19 FEB 17"},
             {"id": "opens", "carries_words": "session", "text_on_screen": "SESSION OPENS", "at_s": wt(3, "session")}],
     sound=[snd("drop", "marker drop", wt(3, "nineteenth"), "The budget arrives at the session")],
     hold="Moving hold while the marker travels the calendar", carry="The marker lifts toward February", trans="J cut under on", caption="January nineteenth")
shot(4, "s9", 24.55, "calendar", "medium", "medium", "push in", "Closing on the February tile as the marker lands",
     "Marks February 17th as the day the governor's amended budget is due, day 30 of session",
     "The marker hopping onto the February 17th tile, which lights, and its day count",
     "Day 30 of session and that February 17th sits after January 19th on the line",
     "gold marker", "hops onto February 17th", "seventeenth",
     labels=[{"id": "day", "carries_words": "thirtieth day of session", "text_on_screen": "DAY 30 OF SESSION", "at_s": wt(4, "thirtieth")}],
     sound=[],
     carry="The lit tile shrinks to a tag beside the chart", caption="February seventeenth")
shot(4, "s10", 26.95, "chart", "wide", "wide", "hold", "Static payoff, the chart returns to its opening frame",
     "Returns to the opening chart so the empty AI row is the last thing left open before the amended budget",
     "The four bar chart again, a tag reading AMENDED BUDGET DUE FEB 17 beside the empty AI row as it pulses",
     "The open AI row is the open question for the amended budget, set against the four parts",
     "empty AI row", "pulses open beside the date tag", "amended",
     chars=[char(4, "amended", "waits beside its open AI row")],
     labels=[{"id": "chart", "carries_words": "budget"},
             {"id": "due", "carries_words": "governor's amended budget", "text_on_screen": "AMENDED BUDGET DUE FEB 17", "at_s": wt(4, "governor's")}],
     sound=[snd("chime", "soft chime", wt(4, "amended"), "Payoff, the open row is the question left")],
     hold="Payoff hold on the chart with the empty AI row, 3 seconds, no camera move", carry="The tag fades and the chart is frame 0 again", caption="amended budget due")

LENGTH = float(sys.argv[1]) if len(sys.argv) > 1 else round(T['length_s'] + 0.9, 2)
for i, (li, d) in enumerate(S):
    end = S[i + 1][1]['start_s'] if i + 1 < len(S) else LENGTH
    d['duration_s'] = round(end - d['start_s'], 3)

accents = [("million", 0), ("salaries", 1), ("AI", 2), ("nineteenth", 3), ("seventeenth", 4)]
claims = [["C06", "C01", "C19"], ["C13", "C14"], ["C12"], ["C05"], ["C02", "C04"]]
summ = ["About $46 million funds the state IT office's servers and licenses line.",
        "Every new dollar on that line is salary or AlaskaCare.",
        "Across all four OIT parts, no FY2028 change names AI or automation.",
        "The plan is not final; lawmakers open session January 19th.",
        "The governor's amended budget is due February 17th, day 30 of session."]
links = ["BUT", "THEREFORE", "BUT", "THEREFORE", "END"]
beats = []
for b in range(5):
    tl = T['lines'][b]
    aw, _ = accents[b]
    beats.append({"beat_id": f"b{b+1}", "summary": summ[b].replace(';', ','), "link_to_next": links[b],
                  "lines": [{"line_id": f"l{b+1}", "text": tl['text'], "start_s": tl['start_s'], "end_s": tl['end_s'],
                             "accent_word": aw, "accent_word_s": wt(b, aw), "claim_ids": claims[b],
                             "shots": [d for li, d in S if li == b]}]})
old = {}
pp = E / 'scene_plan.json'
if pp.exists():
    old = json.loads(pp.read_text()).get('music', {})
plan = {
 "film_id": "2026-12-17-velocity-3", "edition": "2026-12-17-velocity-3", "fps": 30,
 "planned_utc": "2026-12-18T07:40:00Z",
 "proposition": "Alaska's state IT office gets about $46 million for servers and licenses, and its only new money is pay and health care, with no AI line.",
 "payoff_frame": "The four bar chart with its empty AI row pulsing beside AMENDED BUDGET DUE FEB 17.",
 "hook_question": "What does the state IT office's new money buy?",
 "hook_answered_at_s": wt(1, "salaries"),
 "voice": {"sha256": T['voice_sha256'], "timing": "out/2026-12-17-velocity-3/room/voice_timing.json", "lead_s": 0.15, "gap_s": 0.3},
 "stake": {"words": "Forty six million dollars", "on_screen_s": wt(0, "dollars"), "shot_id": "s1"},
 "protagonist": {"cast_id": OIT, "named_in_line": "l1", "objective": "Fund the state's servers and licenses for another year",
                 "obstacle": "Its new money covers pay and health care and names no AI"},
 "cast": [{"cast_id": OIT, "role": "the state IT office's budget line, drawn as the long gold servers bar", "named_in_line": "l1", "named_words": "state IT office"}],
 "key_idea_metaphors": {"candidates": ["a thin sliver at the tip of a long bar", "an empty dashed row on the ledger", "a magnifier that finds no AI row"], "chosen": "all three, one per beat"},
 "notes": "Weighed three pictures for the absence: the sliver, the empty row and the search. Map: none, no place is labelled.",
 "beats": beats,
 "music": old or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": False},
 "ending": {"last_line_id": "l5", "loops_to_frame_0": "The four bar chart with the empty AI row returns to frame 0's framing and state."},
 "length_s": LENGTH,
}
pp.write_text(json.dumps(plan, indent=1) + "\n")

# kit: one hidden ledger scene whose chip events mark each shot's peak, custom components draw every shot
props, events = [], []
for li, d in S:
    pid = 'k_' + d['shot_id']
    props.append({"id": pid, "type": "chip", "x": -400, "y": -400, "args": {"text": ".", "fill": "#000"}})
    pw = d['action']['peak_word']
    events.append({"prop": pid, "act": "show", "at": {"line": f"l{li+1}", "word": pw}})
kit = {"scenes": {"ledger": {"set": "office", "set_args": {}, "actors": [], "props": props, "events": events}},
       "shots": {d['shot_id']: {"scene": "ledger", "component": "V3Film"} for li, d in S},
       "captions": True, "tag": "FROM OMB BUDGET RECORDS",
       "grade": {"warmth": 0.03, "vignette": 0.35, "grain": 0.03, "bloom": 0.25}}
(E / 'build/kit.json').write_text(json.dumps(kit, indent=1) + "\n")
print('ok', LENGTH)
