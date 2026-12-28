"""Builds out/2026-12-27/reel/scene_plan.json and kit.json from room/voice_timing.json."""
import json, sys

ED = "2026-12-27"
ROOT = "/home/user/alaskaaicarousels/out/2026-12-27"
VT = json.load(open(f"{ROOT}/room/voice_timing.json"))
W = VT["words"]
LINES = VT["lines"]


def wt(line, word, occ=1):
    import re
    nz = lambda x: re.sub(r"[^a-z0-9']", "", x.lower())
    n = 0
    for w in W:
        if w["line"] == line and nz(w["w"]) == nz(word):
            n += 1
            if n == occ:
                return round(w["start_s"], 3)
    raise SystemExit(f"no word {word} in line {line}")


L = lambda i: f"l{i + 1}"

# shot table: (shot_id, line_index, start, end, spec)
# times are cut points; peaks come from words
CUTS = {
    "s1-a": (0, 0.0, 2.49), "s1-b": (0, 2.49, 5.95),
    "s2-a": (1, 5.95, 9.07), "s2-b": (1, 9.07, 10.48),
    "s3-a": (2, 10.48, 14.45), "s3-b": (2, 14.45, 16.05),
    "s4-a": (3, 16.05, 19.15), "s4-b": (3, 19.15, 20.70), "s4-c": (3, 20.70, 21.95),
    "s5-a": (4, 21.95, 25.70), "s5-b": (4, 25.70, 27.40),
    "s6-a": (5, 27.40, 30.69), "s6-b": (5, 30.69, VT["length_s"]),
}
if len(sys.argv) > 1:  # optional cut overrides from a snapped plan
    snapped = json.load(open(sys.argv[1]))
    for b in snapped["beats"]:
        for ln in b["lines"]:
            for s in ln["shots"]:
                li = CUTS[s["shot_id"]][0]
                CUTS[s["shot_id"]] = (li, s["start_s"], round(s["start_s"] + s["duration_s"], 3))

q = lambda x: round(round(x * 30) / 30, 4)
TAIL_END = 35.4  # deck_reel lays the last line and needs 0.3 s breath plus a 1.0 s tail after it
CUTS["s6-b"] = (5, CUTS["s6-b"][1], TAIL_END)
CUTS = {k: (li, q(a), q(b)) for k, (li, a, b) in CUTS.items()}
E1 = "E1"
CLAUSE = "clause"


def ch(acts, verb, line, word, objective, obstacle, occ=1, why="It is already on the map when the cut lands, so the eye starts on it."):
    return {"cast_id": CLAUSE, "acts_on_words": acts, "verb": verb, "peak_s": wt(line, word, occ),
            "objective": objective, "obstacle": obstacle, "entrance": E1, "entrance_why": why}


def lbl(i, carries, text=None, at=None):
    d = {"id": i, "carries_words": carries}
    if text is not None:
        d["text_on_screen"] = text
    if at is not None:
        d["at_s"] = at
    return d


def sfx(what, kind, at, why):
    return {"type": "sfx", "kind": kind, "what": what, "at_s": at, "why": why, "gain_db": -26}


SH = {}
# ---- line 1
SH["s1-a"] = dict(
    purpose="Puts the length of the review on a ruler of days the viewer can count",
    sees="A ruler of day ticks from July 10th already lighting tick by tick as a gold scan head runs right, and 165 lands in large serif type the moment the voice says days.",
    adds="The two dated ends of the review, July 10th received and December 22nd ended, and the empty Federal Register box beyond them.",
    action=dict(who="gold scan head", verb="lights the day ticks and lands the count", word=(0, "days")),
    chars=[], props=[lbl("n165", "One hundred sixty five days", "165"),
                     lbl("ends", "in review", "DECEMBER 22ND", wt(0, "review"))],
    camera=dict(angle="wide", move="slow push", motivated_by="Leaning toward the count as it lands.", easing="standard"),
    carry="The ruler's gold end carries into the map's gold coastline.", transition="cut on action",
    sound=[sfx("dry counter click as 165 lands", "tick", wt(0, "days"), "The number landing is the hook.")],
    cap="165 days", framing="wide", scene="timeline")
SH["s1-b"] = dict(
    purpose="Shows Alaska under the national rule with its own clause traced in gold",
    sees="Alaska's coast under a clear lifted sheet, a gold dashed line tracing the coast on clause, then the dashes flickering on limbo.",
    adds="Section 1205 of the 2025 draft is the clause, and the dashes mean nobody knows if it survives.",
    action=dict(who="gold dashed trim line", verb="traces Alaska's coast", word=(0, "clause")),
    chars=[ch("Alaska's clause", "traces the coast under the sheet", 0, "clause",
              "Stay in the final drone rule.", "The final text is unpublished.")],
    props=[lbl("draft", "draft drone rule", "2025 DRAFT, SECTION 1205", wt(0, "draft")),
           lbl("limbo", "is in limbo", "KEPT OR CUT, NOT KNOWN", wt(0, "limbo"))],
    camera=dict(angle="overhead", move="drift", motivated_by="Looking down on the whole state the rule covers.", easing="standard"),
    carry="The flicker holds as the cut lands on the review record.", transition="J cut",
    sound=[], cap="Alaska's clause", framing="wide", scene="map")
# ---- line 2
SH["s2-a"] = dict(
    purpose="Shows the White House review record closing with its one label",
    sees="The OIRA review record for the FAA final rule, a REVIEW CONCLUDED stamp striking on finished, then the decision row lighting on reviewing.",
    adds="The decision label Consistent with Change, with no change described anywhere on the record.",
    action=dict(who="review stamp", verb="strikes the record", word=(1, "finished")),
    chars=[], props=[lbl("stamp", "finished", "REVIEW CONCLUDED"),
                     lbl("decision", "reviewing", "CONSISTENT WITH CHANGE", wt(1, "reviewing")),
                     lbl("nochange", "the FAA drone rule", "NO CHANGE DESCRIBED", wt(1, "FAA"))],
    camera=dict(angle="insert", move="push in", motivated_by="Moving onto the stamp as it strikes.", easing="standard"),
    carry="The record's December row leads into the ruler's last tick.", transition="match cut",
    sound=[sfx("stamp thump with a paper slap", "stamp", wt(1, "finished"), "The review closing is the turn.")],
    cap="White House review", framing="insert", scene="record")
SH["s2-b"] = dict(
    purpose="Lands the end date on the ruler's last day tick",
    sees="Close on the ruler's far end, the 165th tick striking gold and growing tall on second, the empty Federal Register box waiting to its right.",
    adds="The last day of review sits right beside an empty publication box.",
    action=dict(who="last day tick", verb="strikes gold", word=(1, "second")),
    chars=[], props=[lbl("dec22", "December twenty second", "DECEMBER 22ND")],
    camera=dict(angle="close", move="creep", motivated_by="Holding on the end of the count.", easing="standard"),
    carry="The empty box carries into the Federal Register page.", transition="cut",
    sound=[], cap="December 22nd", framing="close", scene="timeline")
# ---- line 3
SH["s3-a"] = dict(
    purpose="Shows where the final text would be printed and that the space is empty",
    sees="A Federal Register page for Part 108 whose publication box draws its border on published and stays blank, then the effective date field stays empty on effect.",
    adds="Part 108 is the rule's name, and its effective date field is blank.",
    action=dict(who="publication box", verb="draws its border around nothing", word=(2, "published")),
    chars=[], props=[lbl("frbox", "isn't published", "NOT YET PUBLISHED"),
                     lbl("eff", "in effect", "EFFECTIVE DATE", wt(2, "effect"))],
    camera=dict(angle="medium", move="drift", motivated_by="Letting the empty box sit in the page.", easing="standard"),
    carry="The blank box is where the lens goes next.", transition="J cut",
    sound=[], cap="not published", framing="medium", scene="register")
SH["s3-b"] = dict(
    purpose="Puts the viewer behind a reading lens that finds no text",
    sees="A reading lens crossing the page and stopping on the blank box on read, magnifying nothing.",
    adds="The public's own view is a magnifier over an empty box.",
    action=dict(who="reading lens", verb="stops on the blank box", word=(2, "read")),
    chars=[], props=[lbl("yet", "can't read it yet", "FEDERAL REGISTER, NOT YET", wt(2, "yet"))],
    camera=dict(angle="pov", move="track", motivated_by="Following the lens as a reader would.", easing="standard"),
    carry="The lens lifts off and the 2025 pages fill the frame.", transition="cut on action",
    sound=[], cap="can't read it yet", framing="close", scene="register")
# ---- line 4
SH["s4-a"] = dict(
    purpose="Opens the only public text, the 2025 draft, on its Alaska sentence",
    sees="The 2025 proposed rule's pages, its date stamping on draft, then a cyan highlighter running across the draft's own Alaska sentence on affect.",
    adds="The draft's date, August 7th, 2025, and its exact words, if adopted.",
    action=dict(who="highlighter", verb="marks the draft's Alaska sentence", word=(3, "affect")),
    chars=[], props=[lbl("aug7", "the twenty twenty five draft", "AUGUST 7TH, 2025", wt(3, "draft")),
                     lbl("quote", "affect intrastate aviation", "COULD, IF ADOPTED, AFFECT")],
    camera=dict(angle="insert", move="push in", motivated_by="Reading closer as the highlight runs.", easing="standard"),
    carry="The highlighted sentence's last word, Alaska, leads to the map.", transition="J cut",
    sound=[sfx("page lifting off the stack", "paper", CUTS["s4-a"][1], "The draft is opened.")],
    cap="the 2025 draft", framing="medium close", scene="draft")
SH["s4-b"] = dict(
    purpose="Shows what intrastate aviation means on Alaska's own map",
    sees="Alaska's map with flight paths drawing out of Anchorage to Bethel, Nome, Kotzebue, Fairbanks, Dillingham and Kodiak on intrastate, the town pins popping on aviation.",
    adds="Places roads don't reach, Bethel, Nome and Kotzebue, tied to Anchorage by air.",
    action=dict(who="flight paths", verb="draw out from Anchorage", word=(3, "intrastate")),
    chars=[], props=[lbl("pins", "aviation in Alaska", "BETHEL", wt(3, "aviation")),
                     lbl("illus", "aviation", "ILLUSTRATIVE ROUTES, NOT FLIGHT DATA")],
    camera=dict(angle="wide", move="drift", motivated_by="Taking in the whole state's air map.", easing="standard"),
    carry="The Bethel route carries into the close on its arrow.", transition="J cut",
    sound=[sfx("short pop as the town pins land", "pop", wt(3, "aviation"), "Each pin is a place that flies.")],
    cap="intrastate aviation", framing="wide", scene="map")
SH["s4-c"] = dict(
    purpose="Follows one flight path from Anchorage to Bethel as the line lands on Alaska",
    sees="Close on Southwest Alaska, a cyan arrowhead running the Anchorage to Bethel path and touching down on Bethel's pin on Alaska, the Kuskokwim coast under it.",
    adds="One real place pair, Anchorage and Bethel, linked only by the air route drawn.",
    action=dict(who="arrowhead on the Bethel path", verb="touches down on Bethel", word=(3, "Alaska")),
    chars=[], props=[lbl("bet", "in Alaska", "BETHEL"), lbl("anc", "in Alaska", "ANCHORAGE")],
    camera=dict(angle="close", move="track", motivated_by="Riding along with the arrowhead.", easing="standard"),
    carry="The routes fade under the sheet's edge in the section.", transition="cut on action",
    sound=[], cap="in Alaska", framing="close", scene="map")
# ---- line 5
SH["s5-a"] = dict(
    purpose="Shows the FAA's question as a sheet that could sit differently over Alaska",
    sees="A cross section of Alaska's mountains and the Lower 48 under one clear rule sheet, a comments tab dropping on asked, then the Alaska part of the sheet hinging to its own level on differently.",
    adds="The question was put out for public comment, and the hinge is where an Alaska version would split off.",
    action=dict(who="Alaska part of the sheet", verb="hinges to its own level", word=(4, "differently")),
    chars=[ch("apply differently", "hinges the sheet at its gold seam", 4, "differently",
              "Fit the rule to Alaska.", "Nobody has seen the final text.")],
    props=[lbl("asked", "the FAA asked", "COMMENTS REQUESTED", wt(4, "asked")),
           lbl("scale", "apply", "LIFT NOT TO SCALE")],
    camera=dict(angle="reverse", move="truck", motivated_by="Sliding along the section to the hinge.", easing="standard"),
    carry="The hinged piece carries into the overhead close on Alaska.", transition="J cut",
    sound=[sfx("soft sweep as the sheet hinges", "whoosh", wt(4, "differently"), "The rule bends for Alaska.")],
    cap="apply differently", framing="medium wide", scene="section")
SH["s5-b"] = dict(
    purpose="Brings the split sheet back over Alaska's map from above",
    sees="Close over Alaska, the sheet's Alaska piece lifting free along the gold dashed coast on Alaska.",
    adds="The gold seam is drawn dashed because the final treatment is unknown.",
    action=dict(who="Alaska sheet piece", verb="lifts free along the seam", word=(4, "Alaska")),
    chars=[ch("inside Alaska", "lifts free along the coast", 4, "Alaska",
              "Stay in the final drone rule.", "The final text is unpublished.")],
    props=[lbl("ifkeep", "inside Alaska", "IF THE FINAL RULE KEEPS IT")],
    camera=dict(angle="overhead", move="hold", motivated_by="Letting the lift read without a move.", easing="standard"),
    carry="The sheet settles as the grant notice cuts in.", transition="hard cut",
    sound=[], cap="inside Alaska", framing="medium", scene="map")
# ---- line 6
SH["s6-a"] = dict(
    purpose="Shows who can apply for the drone grants and what share is paid",
    sees="The USDOT drone inspection grant notice, a check striking the governments row, the Tribal governments row lighting on Tribal, then the federal share row lighting.",
    adds="Only governments apply, the federal share is up to 50 percent unless waived, and the notice never names Alaska.",
    action=dict(who="Tribal governments row", verb="lights as eligible", word=(5, "Tribal")),
    chars=[], props=[lbl("gov", "governments", "GOVERNMENTS ONLY", wt(5, "governments")),
                     lbl("share", "included", "UP TO 50 PERCENT UNLESS WAIVED", wt(5, "included")),
                     lbl("noak", "drone grants", "THE NOTICE NEVER NAMES ALASKA")],
    camera=dict(angle="medium", move="tilt", motivated_by="Reading down the eligibility rows.", easing="standard"),
    carry="The notice's due row carries into the grant clock.", transition="cut",
    sound=[], cap="Tribal governments too", framing="medium", scene="grant")
SH["s6-b"] = dict(
    purpose="Pays off the film with the dated timeline, the blank box and the grant clock",
    sees="The ruler from the open, every step dated, the Federal Register box still blank, and the grant clock beneath it landing February 19th, 2027 on February and holding.",
    adds="One date is fixed and one box is empty, side by side, at 5 p.m. Eastern.",
    action=dict(who="grant clock", verb="lands the due date", word=(5, "February")),
    chars=[], props=[lbl("due", "February nineteenth, twenty twenty seven", "FEBRUARY 19TH, 2027"),
                     lbl("blank", "apply by", "FEDERAL REGISTER")],
    camera=dict(angle="wide", move="hold", motivated_by="The payoff holds still so both dates read.", easing="standard"),
    carry="The scan head returns to July 10th, the opening frame.", transition="hard cut, loop", hold="payoff",
    sound=[sfx("soft bell as the due date lands", "chime", wt(5, "February"), "The fixed date is the payoff.")],
    cap="Feb 19th, 2027", framing="wide", scene="timeline")

ACCENT = {0: "clause", 1: "finished", 2: "published", 3: "intrastate", 4: "differently", 5: "February"}
BEATS = [("b1", "The rule spent 165 days in review and the draft's Alaska clause is in limbo.", "BUT", ["C03", "C01", "C04", "C09", "C10"]),
         ("b2", "The White House finished reviewing the FAA drone rule on December 22nd.", "BUT", ["C01", "C02", "C05"]),
         ("b3", "The final text isn't published or in effect, so nobody can read it.", "THEREFORE", ["C06"]),
         ("b4", "The only public text is the 2025 draft, which said it could affect intrastate aviation in Alaska.", "THEREFORE", ["C08", "C10"]),
         ("b5", "The FAA asked whether the rule should apply differently inside Alaska.", "BUT", ["C11"]),
         ("b6", "The drone grants have a fixed date of February 19th, 2027 and Tribal governments can apply.", "END", ["C14", "C19", "C20", "C22"])]

kit_events = []
beats = []
for bi, (bid, summ, link, cids) in enumerate(BEATS):
    ln = LINES[bi]
    shots = []
    for sid, (li, a, b) in CUTS.items():
        if li != bi:
            continue
        s = SH[sid]
        wl, ww = s["action"]["word"]
        pk = wt(wl, ww)
        shot = {"shot_id": sid, "start_s": a, "duration_s": round(b - a, 4),
                "purpose": s["purpose"], "what_the_viewer_sees": s["sees"],
                "what_it_adds_beyond_the_words": s["adds"],
                "action": {"who": s["action"]["who"], "verb": s["action"]["verb"], "peak_s": pk, "peak_word": ww},
                "characters": s["chars"], "props_and_labels": s["props"], "camera": s["camera"],
                "carry_into_next_cut": s["carry"], "transition": s["transition"], "sound": s["sound"],
                "caption_chunk": s["cap"], "framing": s["framing"], "scene": s["scene"]}
        if "hold" in s:
            shot["hold"] = s["hold"]
        shots.append(shot)
        occ = 1
        kit_events.append({"prop": "cue", "act": "show", "at": {"line": L(bi), "word": ww}})
    acc = ACCENT[bi]
    beats.append({"beat_id": bid, "summary": summ, "link_to_next": link,
                  "lines": [{"line_id": L(bi), "text": ln["text"], "start_s": ln["start_s"], "end_s": ln["end_s"],
                             "accent_word": acc, "accent_word_s": wt(bi, acc), "claim_ids": cids, "shots": shots}]})

prev = {}
try:
    prev = json.load(open(f"{ROOT}/reel/scene_plan.json"))
except Exception:
    pass

plan = {
    "film_id": "deck-reel-2026-12-27", "edition": ED, "fps": 30,
    "planned_utc": "2026-12-28T08:30:00Z",
    "proposition": "The FAA drone rule cleared 165 days of White House review on December 22nd, but its text isn't published, so whether it keeps the 2025 draft's Alaska clause is unknown, while the drone grants open to governments including Tribal ones have a fixed date of February 19th, 2027.",
    "payoff_frame": "The rule's timeline with every step dated and the Federal Register publication box still blank, held beside the grant clock reading February 19th, 2027.",
    "hook_question": "Did Alaska's clause survive the drone rule?",
    "hook_answered_at_s": wt(0, "limbo"),
    "voice": {"sha256": VT["voice_sha256"], "timing": "out/2026-12-27/room/voice_timing.json", "lead_s": 0.15, "gap_s": 0.3},
    "stake": {"words": "days in review", "on_screen_s": 1.45, "shot_id": "s1-a"},
    "protagonist": {"cast_id": CLAUSE, "named_in_line": "l1", "objective": "Stay in the final drone rule.",
                    "obstacle": "The final text is unpublished, so nobody can see if it survived."},
    "cast": [{"cast_id": CLAUSE, "role": "the 2025 draft's Alaska clause, drawn as a gold dashed seam on the coast",
              "named_in_line": "l1", "named_words": "Alaska's clause"}],
    "key_idea_metaphors": {"candidates": [
        "a clear sheet lifted over Alaska, the national rule, with a gold dashed seam where an Alaska version would be cut",
        "a ruler of 165 day ticks ending at an empty Federal Register box",
        "a reading lens over a blank page"], "chosen": "the sheet and the ruler, both carried through the film"},
    "notes": "Weighed three metaphors, kept the sheet over the land and the ruler of days. Every frame is a coded illustration; the routes are labelled illustrative. December snow drifts across every frame.",
    "beats": beats,
    "music": prev.get("music") or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": False},
    "ending": {"last_line_id": "l6", "loops_to_frame_0": "The ruler of day ticks and the gold scan head return to the opening frame."},
    "length_s": TAIL_END,
}
json.dump(plan, open(f"{ROOT}/reel/scene_plan.json", "w"), indent=1)

kit = {"scenes": {"film": {"set": "office", "set_args": {}, "actors": [],
                           "props": [{"id": "cue", "type": "chip", "x": -600, "y": -600, "args": {"text": "cue"}}],
                           "events": kit_events}},
       "shots": {sid: {"scene": "film", "component": "V0Rule"} for sid in CUTS},
       "captions": False, "tag": "ILLUSTRATION",
       "grade": {"warmth": -0.03, "vignette": 0.45, "grain": 0.05, "bloom": 0.3}}
json.dump(kit, open(f"{ROOT}/reel/kit.json", "w"), indent=1)
print("ok", len(CUTS), "shots")
