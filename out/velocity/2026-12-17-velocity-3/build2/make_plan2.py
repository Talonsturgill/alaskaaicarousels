"""Cut 2 plan for 2026-12-17-velocity-3: builds scene_plan.json and build2/kit.json from the locked voice_timing.json.
One metaphor, the empty AI OR AUTOMATION row, which is the protagonist."""
import json, sys
from pathlib import Path
E = Path('/home/user/velocity-worktree/out/velocity/2026-12-17-velocity-3')
T = json.loads(Path('/home/user/velocity-worktree/out/2026-12-17-velocity-3/room/voice_timing.json').read_text())
W = T['words']


def wt(li, word, occ=1):
    n = 0
    for w in W:
        if w['line'] == li and w['w'].lower().strip(".,") == word.lower():
            n += 1
            if n == occ:
                return round(w['start_s'] + 0.04, 3)
    raise SystemExit(f'no word {word} in line {li}')


def snd(kind, what, at, why):
    return {"type": "sfx", "kind": kind, "what": what, "at_s": at, "why": why}


AI = "airow"
OBJ = "Win one new FY2028 dollar for AI or automation in the state IT office"
OBS = "Every new dollar on the line goes to salary and AlaskaCare adjustments"


def char(li, word, verb, entrance="E1"):
    return {"cast_id": AI, "acts_on_words": word, "verb": verb, "peak_s": wt(li, word), "objective": OBJ, "obstacle": OBS,
            "entrance": entrance, "entrance_why": "The row is already on the record when the cut lands, the scene starts mid action"}


S = []


def shot(li, sid, start, framing, angle, move, motivated, purpose, sees, adds, who, verb, pw, chars=(), labels=(), sound=(), hold=None, carry="", trans="cut", caption=""):
    d = {"shot_id": sid, "start_s": start, "duration_s": None, "framing": framing,
         "purpose": purpose, "what_the_viewer_sees": sees, "what_it_adds_beyond_the_words": adds,
         "action": {"who": who, "verb": verb, "peak_s": wt(li, pw), "peak_word": pw},
         "characters": list(chars), "props_and_labels": list(labels),
         "camera": {"angle": angle, "move": move, "motivated_by": motivated, "easing": "ease in out"},
         "carry_into_next_cut": carry, "transition": trans, "sound": list(sound), "caption_chunk": caption}
    if hold:
        d["hold"] = hold
    S.append((li, d))


shot(0, "s1", 0.0, "wide", "wide", "slow push", "The eye follows the gold bar filling under the figure",
     "Opens on the exact figure with its bar already filling so frame 0 carries the number and motion",
     "$45,958.1 THOUSAND DOLLARS in gold over a gold bar filling left to right, and under it a dashed coral row marked AI OR AUTOMATION reading NONE",
     "The exact figure in the record's own units and an empty AI row waiting under the money",
     "gold bar", "fills to its full length under the figure", "million",
     labels=[{"id": "figure", "carries_words": "forty six million dollars", "text_on_screen": "$45,958.1 THOUSAND DOLLARS"},
             {"id": "title", "carries_words": "Alaska state IT servers", "text_on_screen": "ALASKA STATE IT"},
             {"id": "airow", "carries_words": "AI", "text_on_screen": "AI OR AUTOMATION NONE"}],
     carry="The figure becomes the FY2028 total on the record page", trans="cut on the figure", caption="Alaska state IT")
shot(0, "s2", 2.3, "insert", "insert", "tilt down", "Following the highlighter down the record to the FY2028 total",
     "Puts the OMB change record on screen so the figure is seen in its source",
     "A cream change record page for OIT servers, FY2028 GOVERNOR $45,958.1 THOUSAND DOLLARS under a yellow highlighter sweep, RELEASED DECEMBER 15TH in red",
     "The record it comes from, the governor's FY2028 column and the December 15th release",
     "yellow highlighter", "sweeps the FY2028 total", "servers",
     labels=[{"id": "fy28", "carries_words": "servers", "text_on_screen": "FY2028 GOVERNOR $45,958.1 THOUSAND DOLLARS"},
             {"id": "released", "carries_words": "adds", "text_on_screen": "RELEASED DECEMBER 15TH"}],
     carry="The highlighted increase lifts off the page as a teal block", caption="servers")
shot(0, "s3", 3.9, "close", "close", "creep in", "Closing on the empty row as it stretches up for the new money",
     "Shows the new money arriving and the AI row reaching for it and getting nothing",
     "A teal block reading NEW DOLLARS drops in, the dashed AI OR AUTOMATION row stretches up toward it and a red NONE stamp lands in the row",
     "The new money exists and the AI row's share of it is none",
     "red NONE stamp", "lands in the empty AI row", "AI",
     chars=[char(0, "AI", "stretches up for the new money")],
     labels=[{"id": "increase", "carries_words": "new dollar", "text_on_screen": "NEW DOLLARS", "at_s": round(wt(0, "new") - 0.5, 3)},
             {"id": "zero", "carries_words": "AI", "text_on_screen": "NONE"}],
     sound=[snd("stamp", "rubber stamp", wt(0, "AI"), "NONE lands in the AI row, the finding in one hit")],
     carry="The teal block carries into the next cut and lifts off the servers line", trans="J cut under but", caption="no new AI dollar")
shot(1, "s4", 6.5, "medium", "medium", "track down", "Following the block as it leaves the servers line",
     "Turns the story: the new money leaves the line and heads for pay, past the AI tile",
     "The NEW DOLLARS teal block shakes loose from the gold servers line and drops toward two tiles, PAY in teal and a dashed coral AI tile",
     "Where the money could go, pay or AI, and which way it moves",
     "teal block", "shakes loose from the servers line", "dollar",
     labels=[{"id": "block", "carries_words": "every new dollar", "text_on_screen": "NEW DOLLARS"},
             {"id": "tiles", "carries_words": "goes to", "text_on_screen": "PAY AI"}],
     hold="Moving hold while the block shakes loose and drops", carry="The block breaks into the salary and AlaskaCare rows", trans="J cut under salaries", caption="every new dollar")
shot(1, "s5", 9.9, "insert", "insert", "push", "The rows fill in reading order as the words land",
     "Shows exactly where the new money goes, in dollars, so no muted viewer does arithmetic",
     "Under EVERY NEW DOLLAR, SALARY $260.1 THOUSAND and ALASKACARE $31.0 THOUSAND fill in teal, and the dashed AI row below still reads NONE",
     "The exact split in the record's figures and the AI row still empty",
     "salary row", "fills with $260.1 thousand", "salaries",
     chars=[char(1, "salaries", "holds out its slot as pay takes the money")],
     labels=[{"id": "salary", "carries_words": "salaries", "text_on_screen": "SALARY $260.1 THOUSAND"},
             {"id": "care", "carries_words": "health care", "text_on_screen": "ALASKACARE $31.0 THOUSAND", "at_s": wt(1, "health")},
             {"id": "head", "carries_words": "every new dollar", "text_on_screen": "EVERY NEW DOLLAR"}],
     sound=[snd("pop", "row lands", wt(1, "salaries"), "The salary row landing answers where the money goes")],
     hold="Moving hold while the two rows and the total land", carry="The rows fold into the first of four record cards", trans="J cut under so", caption="pay, health care")
shot(2, "s6", 11.7, "overhead", "overhead", "crane down", "Looking down on the desk as the records are dealt",
     "Lays out all four parts of the office as change record cards so the viewer sees the search covers every part",
     "Four cream change record cards dealt from the right onto a navy desk, SERVERS AND LICENSES, CHIEF INFO OFFICER, STRATEGIC SUPPORT, HELPDESK, each reading PAY, HEALTH CARE",
     "The names of the four parts and that every card's changes are pay and health care",
     "fourth record card", "lands on the desk", "four",
     labels=[{"id": "cards", "carries_words": "four parts", "text_on_screen": "FY2028 CHANGE RECORDS"}],
     carry="The camera drops into the rows of the cards", trans="whip down", caption="all four parts")
shot(2, "s7", 13.6, "close", "close", "track down", "Riding the rows down through the gold scan frame",
     "Searches every change row for AI and lands on the empty row so the absence is something the viewer watches happen",
     "Rows of SALARY PAY and ALASKACARE HEALTH scrolling up through a gold frame until the dashed AI OR AUTOMATION row rises into it empty and a red NONE stamp hits",
     "Every row in the four records is pay or health, and the AI row arrives with nothing in it",
     "red NONE stamp", "hits the empty AI row", "AI",
     chars=[char(2, "AI", "rises into the scan frame and comes up empty")],
     labels=[{"id": "rows", "carries_words": "change", "text_on_screen": "SALARY PAY ALASKACARE HEALTH"},
             {"id": "none", "carries_words": "AI or automation", "text_on_screen": "NONE"}],
     sound=[snd("stamp", "rubber stamp", wt(2, "AI"), "The stamp is the finding, no change names AI")],
     hold="Holds on the stamped empty row through automation", carry="The figures lift out of the rows into a column", caption="none names AI")
shot(3, "s8", 18.25, "wide", "wide", "crane down", "Following the figures down into the plan",
     "Gathers every figure the film has shown into one document so the viewer sees they share one status",
     "$45,958.1K, $260.1K, $31.0K and AI NONE in a column falling one by one into a cream folder marked GOVERNOR'S PLAN FY2028",
     "All the figures belong to one document, the governor's plan",
     "column of figures", "falls into the governor's plan", "numbers",
     labels=[{"id": "nums", "carries_words": "these numbers", "text_on_screen": "$45,958.1K $260.1K $31.0K AI NONE"},
             {"id": "folder", "carries_words": "sits in", "text_on_screen": "GOVERNOR'S PLAN FY2028"}],
     carry="The folder's cover fills the frame", trans="match cut on the folder", caption="every number")
shot(3, "s9", 20.6, "insert", "insert", "push", "The pen's ring draws the eye to the word on the cover",
     "Shows on the plan's own cover that it is proposed, so the viewer reads why it is not final",
     "The cover FY2028 GOVERNOR'S PROPOSED BUDGET, a red pen ring drawing around PROPOSED, then a red NOT FINAL stamp hitting below",
     "The word PROPOSED circled on the cover and a stamp saying the budget is not final",
     "red NOT FINAL stamp", "hits the cover", "final",
     labels=[{"id": "cover", "carries_words": "proposed budget", "text_on_screen": "FY2028 GOVERNOR'S PROPOSED BUDGET", "at_s": wt(3, "proposed")},
             {"id": "notfinal", "carries_words": "not a final one", "text_on_screen": "NOT FINAL"}],
     sound=[snd("stamp", "rubber stamp", wt(3, "final"), "The plan is stamped not final")],
     hold="Moving hold while the ring draws and the stamp lands", carry="The stamped cover slides off toward the lawmakers' desk", caption="not a final one")
shot(4, "s10", 24.35, "medium", "medium", "truck left", "Travelling with the folder to the lawmakers' desk",
     "Hands the stamped plan to the people who decide it",
     "The cream GOVERNOR'S PROPOSED BUDGET folder, still stamped NOT FINAL, swinging across onto a desk under ALASKA LAWMAKERS",
     "The lawmakers receive the same stamped, unfinished plan",
     "stamped plan folder", "swings onto the lawmakers' desk", "lawmakers",
     labels=[{"id": "lawmakers", "carries_words": "Alaska lawmakers", "text_on_screen": "ALASKA LAWMAKERS"}],
     carry="The folder opens into the next cut", trans="cut on action", caption="lawmakers")
shot(4, "s11", 25.9, "insert", "insert", "push", "The pages open toward the camera as the rows fill",
     "Opens the plan so the viewer sees the AI row is still empty in what lawmakers take up",
     "The open plan, THE WHOLE PLAN over SALARY PAY, ALASKACARE HEALTH and the dashed AI OR AUTOMATION row reading NONE",
     "What lawmakers take up still has an empty AI row",
     "plan's pages", "open row by row", "take",
     chars=[char(4, "take", "sits open and empty inside the plan")],
     labels=[{"id": "plan", "carries_words": "whole plan", "text_on_screen": "THE WHOLE PLAN"},
             {"id": "rowpay", "carries_words": "plan", "text_on_screen": "SALARY PAY"},
             {"id": "rowcare", "carries_words": "plan", "text_on_screen": "ALASKACARE HEALTH"},
             {"id": "rowai", "carries_words": "plan", "text_on_screen": "AI OR AUTOMATION NONE"}],
     carry="The open plan's empty row carries into the payoff", trans="J cut under session", caption="the whole plan")
shot(4, "s12", 27.5, "wide", "wide", "hold", "Static payoff, the date lands and the ledger returns to frame 0",
     "Ends on the date the plan is taken up, with the AI row still open, then returns to the opening ledger for the loop",
     "A calendar tile SESSION OPENS JANUARY 19TH dropping above $45,958.1 THOUSAND DOLLARS and the dashed AI row pulsing NONE, then the ledger settling back to its opening frame",
     "When the plan is taken up, January 19th, and that the AI row is still empty going in",
     "January 19th tile", "drops onto the ledger", "nineteenth",
     chars=[char(4, "nineteenth", "pulses empty under the session date")],
     labels=[{"id": "tile", "carries_words": "session that opens on January nineteenth", "text_on_screen": "SESSION OPENS JANUARY 19TH", "at_s": wt(4, "session")},
             {"id": "figure", "carries_words": "whole plan", "text_on_screen": "$45,958.1 THOUSAND DOLLARS"}],
     sound=[snd("drop", "tile drop", wt(4, "nineteenth"), "The date lands, the payoff")],
     hold="payoff hold on the date and the empty AI row, no camera move", carry="The ledger settles back to frame 0 with the AI row empty", caption="session opens")

LENGTH = float(sys.argv[1]) if len(sys.argv) > 1 else 31.4
for i, (li, d) in enumerate(S):
    end = S[i + 1][1]['start_s'] if i + 1 < len(S) else LENGTH
    d['duration_s'] = round(end - d['start_s'], 4)

accents = ["million", "salaries", "AI", "final", "nineteenth"]
claims = [["C06", "C13", "C12", "C19"], ["C13", "C14"], ["C12"], ["C01", "C03"], ["C05"]]
summ = ["Nearly $46 million, exactly $45,958.1 thousand, funds state IT servers and adds no new dollar for AI.",
        "Every new dollar on that line is salary and AlaskaCare.",
        "Across all four OIT parts, no FY2028 change names AI or automation.",
        "Every one of these numbers is in the governor's proposed budget, not a final one.",
        "Lawmakers take up the whole plan when session opens January 19th."]
links = ["BUT", "THEREFORE", "BUT", "THEREFORE", "END"]
beats = []
for b in range(5):
    tl = T['lines'][b]
    beats.append({"beat_id": f"b{b+1}", "summary": summ[b], "link_to_next": links[b],
                  "lines": [{"line_id": f"l{b+1}", "text": tl['text'], "start_s": tl['start_s'], "end_s": tl['end_s'],
                             "accent_word": accents[b], "accent_word_s": wt(b, accents[b]), "claim_ids": claims[b],
                             "shots": [d for li, d in S if li == b]}]})
old_music = {}
pp = E / 'scene_plan.json'
if pp.exists():
    cur = json.loads(pp.read_text())
    if cur.get('voice', {}).get('sha256') == T['voice_sha256']:
        old_music = cur.get('music', {})
plan = {
 "film_id": "2026-12-17-velocity-3", "edition": "2026-12-17-velocity-3", "fps": 30,
 "planned_utc": "2026-12-18T08:30:00Z",
 "proposition": "Alaska's state IT office gets $45,958.1 thousand for servers and licenses, its only new money is pay and health care, and its AI row stays empty going into session.",
 "payoff_frame": "The SESSION OPENS JANUARY 19TH tile over $45,958.1 THOUSAND DOLLARS and the dashed AI row pulsing NONE.",
 "hook_question": "What does the state IT office's new money buy?",
 "hook_answered_at_s": wt(1, "salaries"),
 "voice": {"sha256": T['voice_sha256'], "timing": "out/2026-12-17-velocity-3/room/voice_timing.json", "lead_s": 0.15, "gap_s": 0.3},
 "stake": {"words": "forty six million dollars", "on_screen_s": 0.0, "shot_id": "s1"},
 "protagonist": {"cast_id": AI, "named_in_line": "l1", "objective": OBJ, "obstacle": OBS},
 "cast": [{"cast_id": AI, "role": "the empty AI OR AUTOMATION row in the state IT office's FY2028 change records, the film's one metaphor and its protagonist",
           "named_in_line": "l1", "named_words": "AI"}],
 "key_idea_metaphors": {"candidates": ["the empty AI OR AUTOMATION row in the change record table", "a thin sliver at the tip of the servers bar", "a calendar the budget walks along"],
                        "chosen": "the empty AI OR AUTOMATION row in the change record table",
                        "why": "It IS the finding (C12 is an absence in the four OIT components' FY2028 change records), so the picture shows the evidence itself; the sliver and calendar are dropped as metaphors and appear only as plain data."},
 "notes": "One metaphor, the empty AI row, carried from frame 0 to the last frame. Figures on screen are the claims' exact values with their unit on the number (film_preflight FACT refuses $45,958,100 and $291,100, which no brief claim carries). All text inside x 140 to 880, y 260 to 1100. Map: none, no place is labelled.",
 "beats": beats,
 "music": old_music or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": False},
 "ending": {"last_line_id": "l5", "loops_to_frame_0": "The ledger with $45,958.1 THOUSAND DOLLARS, the gold bar and the empty AI row settles back to frame 0's framing."},
 "length_s": LENGTH,
}
pp.write_text(json.dumps(plan, indent=1) + "\n")

props, events = [], []
for li, d in S:
    pid = 'k_' + d['shot_id']
    props.append({"id": pid, "type": "chip", "x": -400, "y": -400, "args": {"text": ".", "fill": "#000"}})
    events.append({"prop": pid, "act": "show", "at": {"line": f"l{li+1}", "word": d['action']['peak_word']}})
kit = {"scenes": {"ledger": {"set": "office", "set_args": {}, "actors": [], "props": props, "events": events}},
       "shots": {d['shot_id']: {"scene": "ledger", "component": "V3Ledger"} for li, d in S},
       "captions": True, "tag": "",
       "grade": {"warmth": 0.03, "vignette": 0.3, "grain": 0.03, "bloom": 0.2}}
(E / 'build2/kit.json').write_text(json.dumps(kit, indent=1) + "\n")
print('ok', LENGTH)
