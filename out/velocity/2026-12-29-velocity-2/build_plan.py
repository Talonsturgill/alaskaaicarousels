"""Builds scene_plan.json and kit.json for 2026-12-29-velocity-2 from the locked voice_timing.json.
Usage: python3 build_plan.py [existing_plan.json]  (an existing plan keeps its snapped cuts and music)."""
import json
import sys
from pathlib import Path

ED = "2026-12-29-velocity-2"
E = Path(__file__).resolve().parent
ROOT = E.parents[2]
T = json.load(open(ROOT / f"out/{ED}/room/voice_timing.json"))
W = T["words"]
LINES = T["lines"]


def w(li, word, occ=1):
    n = 0
    for x in W:
        if x["line"] == li and x["norm"] == word.lower():
            n += 1
            if n == occ:
                return round(x["start_s"], 3)
    raise KeyError((li, word))


RT = json.load(open(E / "real_timing.json"))  # prep's word times: the ones the captions and the picture use


def rw(li, word, occ=1):
    """The word's time in the rendered film (prep's timing), used for every action, label and sound."""
    n = 0
    for x in RT["lines"][li]["words"]:
        if x["w"].lower().strip(".,;:!?") == word.lower().replace("sitkas", "sitka's").replace("thats", "that's"):
            n += 1
            if n == occ:
                return round(x["s"], 3)
    raise KeyError(("rt", li, word))


def r(x):
    return round(x, 3)


length = 29.3  # last word ends 27.94; deck_reel needs the last line + 0.3 s + 1.0 s of tail
starts = {"s1a": 0.0, "s1b": 2.30, "s2a": 5.13, "s2b": 6.70, "s3a": 10.70, "s3b": 12.90,
          "s4a": 17.50, "s4b": 19.90, "s5a": 23.55, "s5b": 25.20}
order = list(starts)
plan_in = Path(sys.argv[1]) if len(sys.argv) > 1 else None
old = None
if plan_in and plan_in.exists():
    old = json.load(open(plan_in))
    for b in old["beats"]:
        for ln in b["lines"]:
            for s in ln["shots"]:
                starts[s["shot_id"]] = s["start_s"]


for _k in list(starts):
    starts[_k] = round(round(starts[_k] * 30) / 30, 4)


def dur(sid):
    i = order.index(sid)
    end = starts[order[i + 1]] if i + 1 < len(order) else length
    return round(end - starts[sid], 4)


def sfx(what, at, why, kind, gain=-27):
    return [{"type": "sfx", "what": what, "at_s": r(at), "why": why, "kind": kind, "gain_db": gain}]


def lab(i, carries, text=None, at=None):
    d = {"id": i, "carries_words": carries}
    if text is not None:
        d["text_on_screen"] = text
    if at is not None:
        d["at_s"] = r(at)
    return d


def ch(cast, words, verb, li, obj, obs, why, occ=1, entrance="E1"):
    return {"cast_id": cast, "acts_on_words": words, "verb": verb, "peak_s": rw(li, words.split()[-1], occ),
            "objective": obj, "obstacle": obs, "entrance": entrance, "entrance_why": why}


def shot(sid, purpose, sees, adds, who, verb, word, li, chars=(), props=(), angle="medium", move="slow push",
         why_cam="", carry="", sound=(), cap="", hold=None, framing=None, occ=1):
    d = {"shot_id": sid, "start_s": starts[sid], "duration_s": dur(sid), "purpose": purpose,
         "what_the_viewer_sees": sees, "what_it_adds_beyond_the_words": adds,
         "action": {"who": who, "verb": verb, "peak_s": rw(li, word, occ), "peak_word": word},
         "characters": list(chars), "props_and_labels": list(props),
         "camera": {"angle": angle, "move": move, "motivated_by": why_cam, "easing": "inOut"},
         "carry_into_next_cut": carry, "transition": "cut", "sound": list(sound), "caption_chunk": cap,
         "scene": "story", "framing": framing or angle}
    if hold:
        d["hold"] = hold
    return d


R_OBJ = "Keep her home's heat, light and power running on Sitka's island grid."
R_OBS = "The island's hydro power is all the grid has, and one data center could take what homes need."
K_OBJ = "Apply the draft's pause to every data center filing that reaches her counter."
K_OBS = "The pause is still a draft, so each filing needs its own stamp."
M_OBJ = "Bring the draft to the Assembly's own vote."
M_OBS = "The outcome is not decided, and the final reading is weeks away."

shots = {
    "l1": [
        shot("s1a", "Puts a Sitka home and what it runs on in front of the viewer first",
             "A Sitka street of wooden houses at dusk under a spruce ridge; the notice by her door reads SITKA DRAFT LAW, DATA CENTER PAUSE from frame 0; the resident reaches over and flips her porch switch up on 'homes', her porch lamp and windows bloom, her heat pump fan spins, and the glow runs down the street; 100 TO 300 HOMES seats.",
             "Whose story and what is at stake before the number lands: a Sitka draft law to pause data centers, and the heat, light and power of the home it protects.",
             "resident", "flips her porch switch", "homes", 0,
             chars=[ch("resident", "homes", "flips her porch switch", 0, R_OBJ, R_OBS,
                       "Already on her porch with her hand at the switch when the film opens")],
             props=[lab("notice0", "homes", "SITKA DRAFT LAW, DATA CENTER PAUSE"),
                    lab("lbl-range", "one hundred to three hundred homes", "100 TO 300 HOMES", rw(0, "three")),
                    lab("street", "homes")],
             angle="wide", move="slow push", why_cam="Drawing the eye to her lit door",
             carry="The glow keeps running down the street across the cut into the rows of homes.",
             sound=sfx("light switch click", rw(0, "homes"), "Her switch is the first thing that acts.", "tick", -26),
             cap="100 to 300 homes"),
        shot("s1b", "Shows the unit the draft measures in: one megawatt block feeding a whole neighborhood",
             "Rows of lit homes recede toward the ridge, seen from above; one power block marked 1 MW drops toward the camera into its slot on 'megawatt', clear of the 100 TO 300 HOMES label, and its glow runs out along the lines through every row; SITKA DRAFT LAW, DATA CENTER PAUSE holds at the foot of the frame from the cut.",
             "What one block feeds, and that the number comes from the draft law that would pause data centers.",
             "1 MW block", "drops into its slot and lights the rows", "megawatt", 0,
             props=[lab("block", "one megawatt", "1 MW"), lab("lbl-range2", "one hundred to three hundred homes", "100 TO 300 HOMES"),
                    lab("lbl-src", "Sitka's draft law finds", "SITKA DRAFT LAW, DATA CENTER PAUSE")],
             angle="overhead", move="slow crane down", why_cam="Following the glow from the block out to the rows",
             carry="The warm glow of the rows becomes the lamp over her kitchen table.",
             cap="One megawatt", framing="wide"),
    ],
    "l2": [
        shot("s2a", "Shows the resident reading the draft's own reason, with AI named in its words",
             "At her kitchen table under the lamp she holds the draft up by its edges; artificial intelligence (AI) is set in red and pulses on 'AI', machine learning is marked in highlighter, and she draws the page in toward us on 'learning'.",
             "The reason is the ordinance's own sentence, quoted, not ours: ORDINANCE 2026-32, PURPOSE.",
             "resident", "draws the page in toward her", "learning", 1,
             chars=[ch("resident", "learning", "draws the page in toward her", 1, R_OBJ, R_OBS,
                       "Already seated with the page held up when the cut lands")],
             props=[lab("page", "AI and machine learning", "ORDINANCE 2026-32"), lab("hl", "machine learning", "MACHINE LEARNING")],
             angle="medium", move="slow push", why_cam="Leaning in toward the line she marks",
             carry="The page is still coming toward us at the cut, and the horizon's cranes are already slewing.",
             cap="AI and machine learning", framing="medium close"),
        shot("s2b", "Shows the data center growth already reaching Alaska towns that paused it",
             "Alaska drawn in code, its coast still tracing as the cut lands; a gold pin with a pause mark drops on Houston on 'growth' and another on Petersburg on 'building', each with its gazetteer label; the source line SPONSORS' MEMO seats over PAUSES ADOPTED on 'data' and NO SITKA PROJECT NAMED on 'draft'; the map pushes in toward Southeast.",
             "The sponsors' memo (C15) notes that Petersburg and Houston recently adopted temporary moratoriums, so Sitka would not be the first Alaska town to pause, and the screen credits the memo; the draft names no Sitka project.",
             "map pins", "drop on Houston and Petersburg", "building", 1,
             props=[lab("akmap2", "building data centers"), lab("pin-houston", "rapid growth", "HOUSTON", rw(1, "growth")),
                    lab("pin-petersburg", "building data centers", "PETERSBURG"),
                    lab("lbl-memo", "data centers", "SPONSORS' MEMO"),
                    lab("lbl-adopted", "data centers", "PAUSES ADOPTED", rw(1, "data")),
                    lab("lbl-none", "the draft says", "NO SITKA PROJECT NAMED", rw(1, "draft"))],
             angle="overhead", move="slow push", why_cam="Pushing toward Southeast, where the next shot finds Sitka",
             carry="The same map and the same push carry straight into the Sitka pin.",
             cap="Rapid growth, the draft says", framing="overhead",
             hold="The map keeps pushing while the pins and labels seat."),
    ],
    "l3": [
        shot("s3a", "Places Sitka on the Alaska map and closes its grid into an island loop",
             "Alaska drawn in code; a pin drops on Sitka on 'Sitka's', then a closed ring draws around it on 'island' with no line leaving it; ISLANDED MICROGRID seats.",
             "Where Sitka sits, in Southeast Alaska, and that its grid ties to no other: the draft's own word, microgrid.",
             "grid ring", "closes around Sitka", "island", 2,
             props=[lab("akmap", "Sitka's grid"), lab("pin-sitka", "Sitka's", "SITKA", rw(2, "sitkas")),
                    lab("lbl-iso", "grid", "ISLANDED MICROGRID", rw(2, "grid"))],
             angle="overhead", move="slow push", why_cam="Closing on Sitka as the ring draws",
             carry="The ring's glow carries into the loop line that runs from the dam.",
             cap="Sitka's grid, an island", framing="overhead"),
        shot("s3b", "Shows the whole island grid fed by hydro and the data center that could draw from it",
             "A dam spills and its powerhouse turbine spins on 'hydro'; one closed line loops from it around the town's lit homes; a dashed, empty outline of one data center draws on the loop on 'center', COULD seats on 'could', dashed sparks drift toward it on 'take', and A POSSIBILITY, NOT A PROJECT seats on 'need'.",
             "All the power comes from the dam on one loop, and the data center is a dashed possibility, not a building.",
             "dam turbine", "spins as the spillway pours", "hydro", 2,
             props=[lab("dam", "all on hydro"), lab("loop", "Sitka's grid"),
                    lab("outline", "one data center"), lab("lbl-could", "could", "COULD", rw(2, "could")),
                    lab("lbl-poss", "what homes need", "A POSSIBILITY, NOT A PROJECT", rw(2, "need"))],
             angle="wide", move="slow pull back", why_cam="Widening from the dam to take in the loop and the homes it feeds",
             carry="The drifting sparks run toward the right edge as the cut lands on the clerk's counter.",
             sound=sfx("turbine hum swells", rw(2, "hydro"), "The dam is the island's only power.", "rumble", -29),
             cap="All on hydro", hold="The loop holds while the dashed outline draws and the sparks drift.",
             framing="wide"),
    ],
    "l4": [
        shot("s4a", "Shows the pause as an act: the clerk stamps a data center permit",
             "At the city counter a clerk brings her rubber stamp down on a DATA CENTER PERMIT form on 'pause', PAUSED printing inside its border; on 'permit' she slides it onto the tray.",
             "The pause stops the paperwork at the counter, before anything is built.",
             "clerk", "brings her stamp down on the permit", "pause", 3,
             chars=[ch("clerk", "pause", "brings her stamp down on the permit", 3, K_OBJ, K_OBS,
                       "Already at her counter with the stamp raised when the cut lands, the draft's reason still in the air")],
             props=[lab("form1", "data center permit", "DATA CENTER PERMIT"), lab("stamp1", "pause", "PAUSED")],
             angle="medium", move="slow push", why_cam="Moving in on her hands as the stamp falls",
             carry="The stamped form slides right across the counter as the cut lands closer on her.",
             sound=sfx("rubber stamp on paper", rw(3, "pause"), "The pause lands as a stamp.", "stamp", -25),
             cap="Pause each permit"),
        shot("s4b", "Shows the pause reaching even a request for power, and how long it runs",
             "Closer on the clerk: an ELECTRIC SERVICE REQUEST form; her stamp comes down on 'power', PAUSED inside its border; behind her a twelve-part ring fills on 'twelve' and 12 MONTHS seats.",
             "Even a hookup request would wait, and the ring shows the 12 months its sponsors' memo proposes (C05).",
             "clerk", "stamps the electric service request", "power", 3,
             chars=[ch("clerk", "power", "stamps the electric service request", 3, K_OBJ, K_OBS,
                       "Carried across the cut at the same counter, the next form already under her hand")],
             props=[lab("form2", "a request for power", "ELECTRIC SERVICE REQUEST"), lab("stamp2", "power", "PAUSED"),
                    lab("ring", "twelve months", "12 MONTHS", rw(3, "twelve"))],
             angle="close", move="slow push", why_cam="Holding close on her hands and the ring behind",
             carry="The ring's last segment lights as the cut opens on the chamber.",
             sound=sfx("second stamp", rw(3, "power"), "The second filing gets its own stamp.", "stamp", -26),
             cap="Even a request for power", hold="The ring fills and holds on 12 MONTHS."),
    ],
    "l5": [
        shot("s5a", "Shows who decides: an Assembly member takes up the draft at the dais",
             "The Assembly chamber dais under its windows; an agenda card DEC. 29 AGENDA, FIRST READING seats; the member lifts the draft on 'decides', the gavel resting unstruck.",
             "It was on the December 29th agenda for first reading, and no outcome is shown.",
             "member", "lifts the draft off the dais", "decides", 4,
             chars=[ch("member", "decides", "lifts the draft off the dais", 4, M_OBJ, M_OBS,
                       "Already seated at the dais with a hand on the draft when the cut lands")],
             props=[lab("agenda", "the Assembly", "DEC. 29 AGENDA, FIRST READING", rw(4, "assembly")), lab("gavel", "decides")],
             angle="medium", move="slow push", why_cam="Leaning toward the draft in the member's hands",
             carry="The draft's page lifts out of frame and the cut lands on the paper on her door.",
             cap="The Assembly decides"),
        shot("s5b", "Lands the date on the same street the film opened on, then holds",
             "Back on her porch on the lit street from the first frame; the notice by her door now reads JAN. 12, with FINAL READING printing above it on 'final'; she reaches over, her fingertip lands on the 12 on 'twelfth' as a ring draws round the date, then she lowers her hand and the street holds.",
             "The final reading is scheduled, not decided, and the homes are the same ones the film began with.",
             "resident", "taps the date on her notice", "twelfth", 4,
             chars=[ch("resident", "twelfth", "taps the date on her notice", 4, R_OBJ, R_OBS,
                       "Already on her porch beside the notice when the cut lands, as in frame 0")],
             props=[lab("street", "the draft"), lab("lbl-final", "final reading", "FINAL READING", rw(4, "final")),
                    lab("notice", "January twelfth", "JAN. 12")],
             angle="wide", move="hold", why_cam="Holding still on the street for the payoff",
             carry="The street, the porch and her lit house are frame 0's, so the film loops.",
             sound=sfx("marker squeak and chime", rw(4, "twelfth"), "The circled date is the answer the film ends on.", "chime", -27),
             cap="Final reading, January 12th", hold="Payoff hold on the circled date and the lit street to the last frame."),
    ],
}
accent = {"l1": ("homes", 0), "l2": ("learning", 1), "l3": ("island", 2), "l4": ("pause", 3), "l5": ("decides", 4)}
narr = json.load(open(E / "narration.json"))
claims = narr["claims_by_line"]
summ = ["Sitka's draft law finds one megawatt can run 100 to 300 homes.",
        "But the draft says AI and machine learning spurred rapid growth in data center building.",
        "So on Sitka's islanded, all hydro grid, one data center could take what homes need.",
        "That's why the draft would pause each data center permit, a power request included, for the 12 months its sponsors' memo proposes.",
        "Now the Assembly decides, with the final reading set for January 12th."]
links = ["BUT", "THEREFORE", "THEREFORE", "BUT", "END"]
beats = []
for i in range(5):
    lid = f"l{i+1}"
    ln = LINES[i]
    aw, li = accent[lid]
    beats.append({"beat_id": f"b{i+1}", "summary": summ[i], "link_to_next": links[i],
                  "lines": [{"line_id": lid, "text": ln["text"], "start_s": ln["start_s"], "end_s": ln["end_s"],
                             "accent_word": aw, "accent_word_s": w(li, aw), "claim_ids": claims[i] + (["C15"] if lid == "l2" and "C15" not in claims[i] else []), "shots": shots[lid]}]})
music = {"track_id": "pending", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": False}
if old:
    music = old["music"]
plan = {
    "film_id": ED, "edition": ED, "fps": 30,
    "proposition": "Sitka's draft law finds one megawatt runs 100 to 300 homes, so on an island grid run all on hydro it would pause data center permits for 12 months, and the Assembly decides.",
    "payoff_frame": "The resident taps JAN. 12 on the notice by her door on the lit street from frame 0, and the street holds.",
    "hook_question": "Why would Sitka pause data centers?",
    "hook_answered_at_s": rw(2, "could"),
    "voice": {"sha256": T["voice_sha256"], "timing": f"out/{ED}/room/voice_timing.json", "lead_s": T["lead_s"], "gap_s": T["gap_s"]},
    "stake": {"words": "one hundred to three hundred homes", "on_screen_s": rw(0, "homes"), "shot_id": "s1a"},
    "protagonist": {"cast_id": "resident", "named_in_line": "l1", "objective": R_OBJ, "obstacle": R_OBS},
    "cast": [{"cast_id": "resident", "role": "A Sitka resident whose home runs on the island's hydro grid, drawn for this story without a likeness", "named_in_line": "l1", "named_words": "homes"},
             {"cast_id": "clerk", "role": "A Sitka city clerk who would apply the draft's pause at the counter, no real likeness", "named_in_line": "l4", "named_words": "permit"},
             {"cast_id": "member", "role": "An Assembly member at the dais, no real likeness", "named_in_line": "l5", "named_words": "Assembly"}],
    "beats": beats, "music": music,
    "ending": {"last_line_id": "l5", "loops_to_frame_0": "The resident's porch on the lit street returns in frame 0's framing, homes lit, so the film loops."},
    "length_s": length, "kit": f"out/velocity/{ED}/kit.json",
    "key_idea_metaphors": {"candidates": ["One power block feeding rows of homes, the unit the draft counts in",
                                          "A closed loop line around the island, fed only by the dam, with a dashed outline that could draw from it",
                                          "A counter stamp that stops each filing, a power request included"],
                           "chosen": "A closed loop line around the island, fed only by the dam, with a dashed outline that could draw from it",
                           "why": "The draft's key idea is a fixed island supply that one large load could take from. A closed loop with one source shows the limit without inventing a size, and the outline stays dashed because no Sitka data center is proposed. The block and the stamp carry the number and the act around it."},
    "notes": "Weighed three pictures for the key idea (above). Every label is 48 px or more and sits inside x 124 to 896 and y 300 to 1230 on every frame, inside the square window y 160 to 1240. On-screen numbers are only those spoken (100 TO 300, 1 MW, 12 MONTHS, JAN. 12) plus DEC. 29 from the agenda and the ordinance number. No size, bar length or house count is drawn as data.",
}
json.dump(plan, open(E / "scene_plan.json", "w"), indent=1)

evs = [("c1", "l1", "homes"), ("c2", "l1", "megawatt"), ("c3", "l2", "learning"), ("c4", "l2", "building"),
       ("c5", "l3", "island"), ("c6", "l3", "hydro"), ("c7", "l4", "pause"), ("c8", "l4", "power"),
       ("c9", "l5", "decides"), ("c10", "l5", "twelfth")]
comp = {"s1a": "V2Street", "s1b": "V2Block", "s2a": "V2Page", "s2b": "V2Paused", "s3a": "V2Map",
        "s3b": "V2Hydro", "s4a": "V2Clerk", "s4b": "V2Clerk", "s5a": "V2Chamber", "s5b": "V2Street"}
kit = {"scenes": {"story": {"set": "office", "set_args": {}, "actors": [],
                            "props": [{"id": c, "type": "chip", "x": 540, "y": 1700, "args": {"text": wd.upper()}} for c, _, wd in evs],
                            "events": [{"prop": c, "act": "show", "at": {"line": li, "word": wd}} for c, li, wd in evs]}},
       "shots": {k: {"scene": "story", "component": v} for k, v in comp.items()},
       "captions": True, "tag": "",
       "grade": {"warmth": 0.05, "vignette": 0.4, "grain": 0.035, "bloom": 0.35}}
json.dump(kit, open(E / "kit.json", "w"), indent=1)
print("ok", length)
