"""Builds scene_plan.json and kit.json for deck Reel No.147 (2026-12-28) from voice_timing.json."""
import json, os, sys

ROOM = "/home/user/alaskaaicarousels/out/2026-12-28/room"
BUILD = ROOM + "/build"
vt = json.load(open(ROOM + "/voice_timing.json"))
W = vt["words"]
LEN = round(vt["length_s"] + 1.4, 2)  # deck_reel needs the last line to end 1.3 s before the film ends


def wt(line, word, occ=0):
    n = 0
    for w in W:
        if w["line"] == line and w["w"] == word:
            if n == occ:
                return round(w["start_s"], 3)
            n += 1
    raise SystemExit(f"no word {word} in line {line}")


lines_txt = json.load(open("/home/user/alaskaaicarousels/out/2026-12-28/narration.json"))["lines"]
claims = [["C90", "C86"], ["C108", "C109"], ["C95"], ["C96"], ["C100", "C101"]]
lstart = [min(w["start_s"] for w in W if w["line"] == i) for i in range(5)]
lend = [max(w["end_s"] for w in W if w["line"] == i) for i in range(5)]

# cut points (shot starts); last ends at LEN
CUTS = json.load(open(BUILD + "/cuts.json")) if os.path.exists(BUILD + "/cuts.json") else None


def S(**k):
    return k


def sfx(what, at, why, kind, gain=-26):
    return {"type": "sfx", "what": what, "at_s": at, "why": why, "kind": kind, "gain_db": gain}


def ch(cid, words, verb, peak, obj, obs, ent="E1", why=None):
    c = {"cast_id": cid, "acts_on_words": words, "verb": verb, "peak_s": peak,
         "objective": obj, "obstacle": obs, "entrance": ent}
    if why:
        c["entrance_why"] = why
    return c


def lab(i, words, text=None, at=None):
    d = {"id": i, "carries_words": words}
    if text is not None:
        d["text_on_screen"] = text
    if at is not None:
        d["at_s"] = at
    return d


starts = {
    "s1-a": 0.0, "s1-b": 1.25, "s1-c": 3.85,
    "s2-a": 6.21, "s2-b": 8.85, "s2-c": 10.0,
    "s3-a": 11.95, "s3-b": 14.5, "s3-c": 16.6,
    "s4-a": 18.2, "s4-b": 19.45,
    "s5-a": 23.52, "s5-b": 25.9,
}
if CUTS:
    starts.update(CUTS)
order = list(starts)


def dur(sid):
    i = order.index(sid)
    end = starts[order[i + 1]] if i + 1 < len(order) else LEN
    return round(end - starts[sid], 3)


SH = {}
# ---- line 1
p = wt(0, "Sixty-nine") + 0.3
SH["s1-a"] = S(framing="medium close", scene="board",
    purpose="Opens on the number itself as a needle the viewer watches reach the floor.",
    what_the_viewer_sees="A voltage dial needle sweeps up, a blue arc filling behind it, and stops on a gold 69 kV floor mark as the readout 69 kV lands.",
    what_it_adds_beyond_the_words="The floor is a needle mark on a dial, a threshold you can see crossed.",
    action={"who": "gauge needle", "verb": "swings to the floor mark", "peak_s": p, "peak_word": "Sixty-nine"},
    characters=[],
    props_and_labels=[lab("g69", "Sixty-nine kilovolts", "69 kV")],
    camera={"angle": "close", "move": "hold", "motivated_by": "The needle is the hook and must read at once.", "easing": "standard"},
    carry_into_next_cut="The needle's stop carries into the map's first line.",
    transition="cut on action",
    sound=[sfx("needle tick on the floor mark", p, "The number lands as the needle stops.", "tick")],
    caption_chunk="69 kilovolts or more")
p = wt(0, "Alaska") + 0.2
SH["s1-b"] = S(framing="wide", scene="board",
    purpose="Names the place the rule reaches by drawing Alaska as the needle lands.",
    what_the_viewer_sees="The outline of Alaska traces itself in white on the dark board, then LINES RATED 69 kV AND UP lands below.",
    what_it_adds_beyond_the_words="The whole state drawn, coast first, so Alaska is a shape, not only a word.",
    action={"who": "Alaska outline", "verb": "traces its coastline", "peak_s": p, "peak_word": "Alaska"},
    characters=[],
    props_and_labels=[lab("m", "Alaska"), lab("c69", "power lines", "69 kV AND UP", wt(0, "lines") + 0.05)],
    camera={"angle": "wide", "move": "slow push", "motivated_by": "Toward the state the line names.", "easing": "decel"},
    carry_into_next_cut="The drawn coast hands off to the document that draws it in.",
    transition="cut",
    sound=[],
    caption_chunk="Alaska power lines")
p = wt(0, "draft") + 0.05
SH["s1-c"] = S(framing="medium", scene="doc",
    purpose="Shows the rule as a document still in draft, stamped so nobody reads it as final.",
    what_the_viewer_sees="A DOE official presents a proposed rule page, Securing the U.S. Bulk-Power System, as a DRAFT stamp lands on it.",
    what_it_adds_beyond_the_words="The rule's real title on the page and a stamp that says it is not final.",
    action={"who": "DRAFT stamp", "verb": "strikes the notice", "peak_s": p, "peak_word": "draft"},
    characters=[ch("official", "rule", "presents the page", wt(0, "rule") + 0.1,
                   "Put the grid rule on the table.", "It is only a proposal.", "E3", "Standing at the notice when we cut in.")],
    props_and_labels=[lab("n1", "federal grid rule", "PROPOSED RULE"), lab("n1-stamp", "draft", "DRAFT")],
    camera={"angle": "insert", "move": "push", "motivated_by": "Into the stamp the voice names.", "easing": "decel"},
    carry_into_next_cut="The official's point leads the eye to the map.",
    transition="cut on action",
    sound=[sfx("rubber stamp on paper", p, "The stamp marks the draft.", "stamp")],
    caption_chunk="a new draft federal grid rule")
# ---- line 2
p = wt(1, "Healy") + 0.05
SH["s2-a"] = S(framing="medium close", scene="board",
    purpose="Plants the two ends of AEA's line on the real map so 138 has a place.",
    what_the_viewer_sees="The map pushes in on the Railbelt, pins drop on Willow and then Healy, and an AEA, ALASKA INTERTIE tag lights below.",
    what_it_adds_beyond_the_words="Where the two towns sit on the state, plotted from the gazetteer.",
    action={"who": "Healy pin", "verb": "drops onto the map", "peak_s": p, "peak_word": "Healy"},
    characters=[],
    props_and_labels=[lab("caea", "AEA's Willow to Healy line", "AEA, ALASKA INTERTIE", wt(1, "line") + 0.05), lab("pin-willow", "Willow"), lab("pin-healy", "Healy")],
    camera={"angle": "medium", "move": "push", "motivated_by": "In on the Railbelt where the pins land.", "easing": "standard"},
    carry_into_next_cut="The Healy pin hands off to the gauge reading its line.",
    transition="cut",
    sound=[sfx("pin drop", p, "The second town lands on the map.", "pop")],
    caption_chunk="AEA's Willow to Healy line")
p = wt(1, "thirty-eight") + 0.1
SH["s2-b"] = S(framing="close", scene="board",
    purpose="Reads AEA's own figure for the line as a second needle passing the floor.",
    what_the_viewer_sees="Close on the dial, a gold needle climbs past the 69 floor to a 138 mark and the readout turns to 138 kV, AEA, ALASKA INTERTIE.",
    what_it_adds_beyond_the_words="The unit and the source, kV and AEA, under a needle that climbs.",
    action={"who": "AEA gauge needle", "verb": "climbs to 138", "peak_s": p, "peak_word": "thirty-eight"},
    characters=[],
    props_and_labels=[lab("g138", "one thirty-eight"), lab("c138", "at one thirty-eight", "138 kV")],
    camera={"angle": "close", "move": "hold", "motivated_by": "The figure has to be read, not chased.", "easing": "standard"},
    carry_into_next_cut="The needle's stop carries into the wide of both dials.",
    transition="cut on action",
    sound=[],
    caption_chunk="one thirty-eight sits")
p = wt(1, "twice") + 0.05
SH["s2-c"] = S(framing="wide", scene="board",
    purpose="Sets the two dials side by side so twice the floor is a visible ratio.",
    what_the_viewer_sees="Wide on the dial, the 0 to 69 span glows and an equal gold span sweeps 69 to 138, then TWICE THE FLOOR lands.",
    what_it_adds_beyond_the_words="Both needles in one frame, one exactly double the other.",
    action={"who": "twice tag", "verb": "lights between the dials", "peak_s": p, "peak_word": "twice"},
    characters=[],
    props_and_labels=[lab("g69b", "that floor"), lab("c2", "twice that floor", "TWICE THE FLOOR")],
    camera={"angle": "wide", "move": "pull back", "motivated_by": "Out to hold both dials at once.", "easing": "decel"},
    carry_into_next_cut="The tag's light hands off to the page of the proposal.",
    transition="cut",
    sound=[],
    caption_chunk="at twice that floor")
# ---- line 3
p = wt(2, "Super") + 0.1
SH["s3-a"] = S(framing="medium", scene="doc2",
    purpose="Shows where the SI language lives, in the proposal's preamble, said by DOE.",
    what_the_viewer_sees="The official speaks beside the proposal's preamble page as its Super Intelligence row lights up.",
    what_it_adds_beyond_the_words="The words sit in DOE's preamble, not the rule text, and read SI application.",
    action={"who": "preamble row", "verb": "lights the SI application row", "peak_s": p, "peak_word": "Super"},
    characters=[ch("official", "says", "talks to the page", wt(2, "says") + 0.05,
                   "Explain what the draft could reach.", "The SI language is only in the preamble.", "E2", "Walks back to the page to speak.")],
    props_and_labels=[lab("n2", "the draft says", "DOE SAYS IN THE PROPOSAL")],
    camera={"angle": "medium", "move": "hold", "motivated_by": "Let the official and the page share the frame.", "easing": "standard"},
    carry_into_next_cut="The lit row's words lead into the control machine.",
    transition="cut",
    sound=[],
    caption_chunk="the draft says Super Intelligence")
p = wt(2, "controls") + 0.05
SH["s3-b"] = S(framing="medium close", scene="board",
    purpose="Draws the case the preamble means, an SI tool inside the controls that run grid gear.",
    what_the_viewer_sees="A grid control console under DOE SAYS IN THE PROPOSAL, an SI APPLICATION tag drops into its slot and the breakers flip and light.",
    what_it_adds_beyond_the_words="The SI sits inside operating equipment, not on a laptop beside it.",
    action={"who": "control machine", "verb": "starts running its gear", "peak_s": p, "peak_word": "controls"},
    characters=[],
    props_and_labels=[lab("csi", "Super Intelligence tools", "SI APPLICATION", wt(2, "tools") + 0.05)],
    camera={"angle": "close", "move": "push", "motivated_by": "In to the machine the tag sits on.", "easing": "standard"},
    carry_into_next_cut="The machine keeps running under the conditions tag.",
    transition="cut on action",
    sound=[],
    caption_chunk="tools built into grid controls")
p = wt(2, "conditions") + 0.1
SH["s3-c"] = S(framing="wide", scene="board",
    purpose="Lands the hedge so the viewer hears may, not is.",
    what_the_viewer_sees="The lit console pulls back and MAY QUALIFY, WITH CONDITIONS lands under it, over IF THE RULE'S OTHER TESTS ARE MET.",
    what_it_adds_beyond_the_words="It may qualify only if the rule's other conditions are met.",
    action={"who": "conditions tag", "verb": "lands under the machine", "peak_s": p, "peak_word": "conditions"},
    characters=[],
    props_and_labels=[lab("cq", "may count too, with conditions", "MAY QUALIFY, WITH CONDITIONS")],
    camera={"angle": "wide", "move": "pull back", "motivated_by": "Out to show the tag under the whole machine.", "easing": "decel"},
    carry_into_next_cut="The tag's text hands off to the list of terms.",
    transition="cut",
    sound=[],
    caption_chunk="may count too, with conditions")
# ---- line 4
p = wt(3, "list") + 0.1
SH["s4-a"] = S(framing="close", scene="board",
    purpose="Opens the draft's own definitions list so the viewer can scan it.",
    what_the_viewer_sees="A definitions page cascades its real terms, associated article, bulk power system, covered transaction.",
    what_it_adds_beyond_the_words="The actual terms the list does define.",
    action={"who": "definitions list", "verb": "cascades its terms", "peak_s": p, "peak_word": "list"},
    characters=[],
    props_and_labels=[lab("n3", "list of terms", "DEFINITIONS")],
    camera={"angle": "insert", "move": "push", "motivated_by": "Into the list the voice names.", "easing": "decel"},
    carry_into_next_cut="The list's last row carries into the empty row.",
    transition="cut",
    sound=[],
    caption_chunk="the draft's own list")
p = wt(3, "means") + 0.05
SH["s4-b"] = S(framing="medium", scene="defs",
    purpose="Shows the missing entry, the term the preamble uses that the list never defines.",
    what_the_viewer_sees="The official shrugs, a Super Intelligence row opens empty and a NOT DEFINED stamp lands on it.",
    what_it_adds_beyond_the_words="An empty row where a definition would be, stamped not defined.",
    hold="Holds on the empty row so the missing definition reads.",
    action={"who": "NOT DEFINED stamp", "verb": "strikes the empty row", "peak_s": p, "peak_word": "means"},
    characters=[ch("official", "never", "shrugs at the list", wt(3, "never") + 0.1,
                   "Stand behind the draft's terms.", "The list skips the term it uses.", "E2", "Steps back in beside the list.")],
    props_and_labels=[lab("n3-row", "Super Intelligence", "SUPER INTELLIGENCE", wt(3, "Super") + 0.05),
                      lab("n3-stamp", "means", "NOT DEFINED")],
    camera={"angle": "close", "move": "hold", "motivated_by": "The empty row must be read still.", "easing": "standard"},
    carry_into_next_cut="The stamp's mark hands off to the reader who can write in.",
    transition="cut on action",
    sound=[sfx("stamp on the empty row", p, "The missing definition is marked.", "stamp")],
    caption_chunk="what Super Intelligence means")
# ---- line 5
p = wt(4, "sixty") + 0.05
SH["s5-a"] = S(framing="medium", scene="comment",
    purpose="Turns the viewer into the actor, a reader who can write in during the window.",
    what_the_viewer_sees="The reader taps a comment window card as 60 DAYS lands and a gold bar fills from publication to day 60.",
    what_it_adds_beyond_the_words="The clock starts at publication, with no end date printed.",
    action={"who": "comment window tag", "verb": "opens on sixty", "peak_s": p, "peak_word": "sixty"},
    characters=[ch("reader", "write", "taps the comment tag", wt(4, "write") + 0.1,
                   "Write in before the window shuts.", "No end date is printed yet.", "E2", "Walks in to the tag to act.")],
    props_and_labels=[lab("c60", "sixty days", "60 DAYS")],
    camera={"angle": "medium", "move": "hold", "motivated_by": "The reader's tap is the action.", "easing": "standard"},
    carry_into_next_cut="The reader's tap carries back to the dial.",
    transition="cut on action",
    sound=[],
    caption_chunk="60 days to write in")
p = wt(4, "January") + 0.05
SH["s5-b"] = S(framing="medium close", scene="board",
    purpose="Pays off with the one date the viewer can act on, back at the dial from frame 0.",
    what_the_viewer_sees="Back on the 69 kV dial from frame 0, a WEBINAR tag lights under the readout and JANUARY 27TH fills in on the date.",
    what_it_adds_beyond_the_words="The date sits under the same needle that opened the film.",
    hold="payoff hold on the webinar date and the 69 kV needle",
    action={"who": "webinar date", "verb": "fills in on the tag", "peak_s": p, "peak_word": "January"},
    characters=[],
    props_and_labels=[lab("g69", "public webinar"), lab("cweb", "webinar January twenty-seventh", "WEBINAR JANUARY 27TH")],
    camera={"angle": "close", "move": "hold", "motivated_by": "The payoff holds still on the date.", "easing": "standard"},
    carry_into_next_cut="The gauge and the reader settle into frame 0's framing and the film loops.",
    transition="hard cut, loop",
    sound=[sfx("soft chime on the date", p, "The answer lands.", "chime")],
    caption_chunk="webinar January 27th")

line_of = {"s1": 0, "s2": 1, "s3": 2, "s4": 3, "s5": 4}
accent = [("Sixty-nine", 0), ("twice", 1), ("Super", 2), ("means", 3), ("sixty", 4)]
summaries = [
    "Sixty-nine kilovolts or more would put Alaska power lines under DOE's new draft grid rule.",
    "So AEA's Willow to Healy line, at 138 kV by AEA's figure, sits at twice that floor.",
    "But DOE says in the proposal some Super Intelligence tools built into grid controls may qualify, with conditions.",
    "Yet the draft's own list of terms never says what Super Intelligence means.",
    "So comments run sixty days after publication, and DOE's public webinar is January 27th.",
]
links = ["THEREFORE", "BUT", "BUT", "THEREFORE", "END"]
beats = []
for i in range(5):
    shots = []
    for sid in order:
        if line_of[sid[:2]] != i:
            continue
        s = dict(SH[sid])
        s = {"shot_id": sid, "start_s": round(starts[sid], 3), "duration_s": dur(sid), **s}
        shots.append(s)
    aw, li = accent[i]
    beats.append({"beat_id": f"b{i+1}", "summary": summaries[i], "link_to_next": links[i],
                  "lines": [{"line_id": f"l{i+1}", "text": lines_txt[i], "start_s": round(lstart[i], 3),
                             "end_s": round(lend[i], 3), "accent_word": aw, "accent_word_s": wt(li, aw),
                             "claim_ids": claims[i], "shots": shots}]})

old = json.load(open(ROOM + "/scene_plan.json")) if os.path.exists(ROOM + "/scene_plan.json") else {}
plan = {
    "film_id": "alaska-2026-12-28-deck-reel",
    "edition": "2026-12-28",
    "fps": 30,
    "planned_utc": vt["locked_utc"],
    "proposition": "A draft DOE grid rule writes Alaska in at 69 kV, AEA's Intertie runs at twice that, and DOE's preamble says some SI tools may qualify though the rule never defines SI.",
    "payoff_frame": "The webinar January 27th tag lit under the 69 kV dial, after the 60 days after publication window.",
    "hook_question": "Which Alaska lines does the draft reach?",
    "hook_answered_at_s": SH["s2-a"]["action"]["peak_s"],
    "voice": {"sha256": vt["voice_sha256"], "timing": "room/voice_timing.json", "lead_s": 0.15, "gap_s": 0.3},
    "stake": {"words": "Alaska", "on_screen_s": wt(0, "Alaska") + 0.2, "shot_id": "s1-b"},
    "protagonist": {"cast_id": "official", "named_in_line": "l1", "objective": "Write Alaska's lines into a grid security rule.",
                    "obstacle": "The SI term it leans on is never defined."},
    "cast": [{"cast_id": "official", "role": "DOE, the agency writing the draft (no likeness)", "named_in_line": "l1", "named_words": "federal grid rule"},
             {"cast_id": "reader", "role": "the Alaskan who can comment", "named_in_line": "l1", "named_words": "Alaska"}],
    "key_idea_metaphors": {"candidates": ["a needle crossing a floor mark on a dial", "a stamp on a draft page", "an empty row in a definitions list"],
                           "chosen": "the dial needle, opened and closed on"},
    "notes": "Weighed three pictures for the floor (dial needle, ruler, water line); the dial carries 69 and 138 on one scale. No route, towers or substations are drawn: Willow and Healy are pins only. SI strings are preamble language.",
    "beats": beats,
    "music": dict(old.get("music", {}), edits_on_downbeats=True),
    "ending": {"last_line_id": "l5", "loops_to_frame_0": "The 69 kV gauge in frame 0's framing returns."},
    "length_s": LEN,
}
json.dump(plan, open(ROOM + "/scene_plan.json", "w"), indent=1)

# ---- kit
def at(line, word, off=None):
    d = {"line": f"l{line+1}", "word": word}
    if off:
        d["offset_s"] = off
    return d

kit = {
    "scenes": {
        "meter": {"set": "office", "set_args": {},
                  "actors": [{"id": "r", "cast": "reader", "x": 250, "facing": 1, "emotion": "neutral", "speaks": False}],
                  "props": [{"id": "g69", "type": "gauge", "x": 680, "y": 620, "args": {"min": 0, "max": 150, "value": 69, "label": "69 kV FLOOR"}},
                            {"id": "cweb", "type": "chip", "x": 600, "y": 960, "args": {"text": "WEBINAR JANUARY 27TH"}}],
                  "events": [{"prop": "g69", "act": "swing", "at": at(0, "Sixty-nine", 0.3)},
                             {"actor": "r", "gesture": "look", "at": at(0, "kilovolts", 0.1), "target": "prop:g69.center"},
                             {"actor": "r", "gesture": "nod", "at": at(4, "webinar", 0.05)},
                             {"prop": "cweb", "act": "show", "at": at(4, "January", 0.05)}]},
        "map": {"set": "office", "set_args": {},
                "actors": [],
                "props": [{"id": "m", "type": "map", "x": 200, "y": 520, "args": {"w": 680}},
                          {"id": "c69", "type": "chip", "x": 540, "y": 960, "args": {"text": "69 kV AND UP"}},
                          {"id": "caea", "type": "chip", "x": 540, "y": 960, "args": {"text": "AEA"}}],
                "events": [{"prop": "m", "act": "draw", "at": at(0, "Alaska", 0.2)},
                           {"prop": "c69", "act": "show", "at": at(0, "lines", 0.05), "until": at(1, "So")},
                           {"prop": "caea", "act": "show", "at": at(1, "line", 0.05)},
                           {"prop": "m", "act": "pin", "at": at(1, "Willow", 0.05), "args": {"place": "Willow"}},
                           {"prop": "m", "act": "pin", "at": at(1, "Healy", 0.05), "args": {"place": "Healy"}}]},
        "doc": {"set": "office", "set_args": {},
                "actors": [{"id": "o", "cast": "official", "x": 230, "facing": 1, "emotion": "neutral", "speaks": False}],
                "props": [{"id": "n1", "type": "notice", "x": 600, "y": 430,
                           "args": {"ref": "DOE", "title": "PROPOSED RULE", "subtitle": "Securing the United States Bulk-Power System",
                                    "rows": ["Transmission lines", "69 kV or more", "Alaska, Hawaii, Territories"]}}],
                "events": [{"prop": "n1", "act": "cascade", "at": at(0, "lines")},
                           {"prop": "n1", "act": "stamp", "at": at(0, "draft", 0.05), "args": {"text": "DRAFT", "sub": "NOT FINAL", "rot": -8}},
                           {"actor": "o", "gesture": "point", "at": at(0, "rule", 0.1), "target": "prop:n1.center"}]},
        "compare": {"set": "office", "set_args": {},
                    "actors": [],
                    "props": [{"id": "g69b", "type": "gauge", "x": 300, "y": 640, "args": {"min": 0, "max": 150, "value": 69, "label": "69 kV FLOOR"}},
                              {"id": "g138", "type": "gauge", "x": 770, "y": 640, "args": {"min": 0, "max": 150, "value": 138, "label": "138 kV, AEA"}},
                              {"id": "c2", "type": "chip", "x": 540, "y": 960, "args": {"text": "TWICE THE FLOOR"}}],
                    "events": [{"prop": "g69b", "act": "swing", "at": at(1, "So")},
                               {"prop": "g138", "act": "swing", "at": at(1, "thirty-eight", 0.45)},
                               {"prop": "c2", "act": "show", "at": at(1, "twice", 0.05)}]},
        "doc2": {"set": "office", "set_args": {},
                 "actors": [{"id": "o", "cast": "official", "x": 230, "facing": 1, "emotion": "neutral", "speaks": False}],
                 "props": [{"id": "n2", "type": "notice", "x": 600, "y": 430,
                            "args": {"ref": "PREAMBLE", "title": "DOE SAYS IN THE PROPOSAL", "subtitle": "SI is Super Intelligence",
                                     "rows": ["SI application", "inside control systems", "may qualify, with conditions"]}}],
                 "events": [{"prop": "n2", "act": "cascade", "at": at(2, "draft")},
                            {"actor": "o", "gesture": "talk", "at": at(2, "says", 0.05)},
                            {"prop": "n2", "act": "highlight", "at": at(2, "Super", 0.1), "args": {"row": 0}}]},
        "grid": {"set": "office", "set_args": {},
                 "actors": [],
                 "props": [{"id": "mc", "type": "machine", "x": 540, "y": 640, "args": {"color": "#3B5A8C"}},
                           {"id": "csi", "type": "chip", "x": 540, "y": 380, "args": {"text": "SI APPLICATION"}},
                           {"id": "cq", "type": "chip", "x": 540, "y": 960, "args": {"text": "MAY QUALIFY, WITH CONDITIONS"}}],
                 "events": [{"prop": "csi", "act": "show", "at": at(2, "tools", 0.05)},
                            {"prop": "mc", "act": "run", "at": at(2, "controls", 0.05)},
                            {"prop": "cq", "act": "show", "at": at(2, "conditions", 0.1)}]},
        "defs": {"set": "office", "set_args": {},
                 "actors": [{"id": "o", "cast": "official", "x": 230, "facing": 1, "emotion": "neutral", "speaks": False}],
                 "props": [{"id": "n3", "type": "notice", "x": 600, "y": 430,
                            "args": {"ref": "RULE TEXT", "title": "DEFINITIONS", "subtitle": "the draft's own list",
                                     "rows": ["Associated article", "Bulk-power system", "Covered transaction", ""]}}],
                 "events": [{"prop": "n3", "act": "cascade", "at": at(3, "list", 0.1)},
                            {"actor": "o", "gesture": "shrug", "at": at(3, "never", 0.1)},
                            {"prop": "n3", "act": "open", "at": at(3, "Super", 0.05), "args": {"row": 3, "text": "Super Intelligence"}},
                            {"prop": "n3", "act": "stamp", "at": at(3, "means", 0.05), "args": {"text": "NOT DEFINED", "sub": "NO SI ENTRY", "rot": -6}}]},
        "comment": {"set": "office", "set_args": {},
                    "actors": [{"id": "r", "cast": "reader", "x": 250, "facing": 1, "emotion": "neutral", "speaks": False}],
                    "props": [{"id": "c60", "type": "chip", "x": 640, "y": 700, "args": {"text": "60 DAYS AFTER PUBLICATION"}}],
                    "events": [{"prop": "c60", "act": "show", "at": at(4, "sixty", 0.05)},
                               {"actor": "r", "gesture": "tap", "at": at(4, "write", 0.1), "target": "prop:c60.center"}]},
    },
    "shots": {
        "s1-a": {"scene": "meter", "subject": "prop:g69.center"},
        "s1-b": {"scene": "map", "subject": "prop:m.center"},
        "s1-c": {"scene": "doc", "subject": "prop:n1.center"},
        "s2-a": {"scene": "map", "subject": "prop:m.center"},
        "s2-b": {"scene": "compare", "subject": "prop:g138.center"},
        "s2-c": {"scene": "compare", "subject": "prop:c2.center"},
        "s3-a": {"scene": "doc2", "subject": "prop:n2.center"},
        "s3-b": {"scene": "grid", "subject": "prop:mc.center"},
        "s3-c": {"scene": "grid", "subject": "prop:mc.center"},
        "s4-a": {"scene": "defs", "subject": "prop:n3.center"},
        "s4-b": {"scene": "defs", "subject": "prop:n3.center"},
        "s5-a": {"scene": "comment", "subject": "actor:r.chest"},
        "s5-b": {"scene": "meter", "subject": "prop:g69.center"},
    },
    "captions": True, "tag": "ILLUSTRATION",
    "grade": {"warmth": 0.02, "vignette": 0.5, "grain": 0.05, "bloom": 0.35},
}
json.dump(kit, open(BUILD + "/kit.json", "w"), indent=1)
print("ok", LEN, [(s, starts[s], dur(s)) for s in order])
