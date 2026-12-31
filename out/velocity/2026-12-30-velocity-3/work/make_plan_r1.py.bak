"""Builds scene_plan.json and kit.json for 2026-12-30-velocity-3 (SUBZERO YARD AT NIGHT)."""
import json, os

E = "2026-12-30-velocity-3"
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.abspath(os.path.join(D, "..", "..", ".."))
vt = json.load(open(os.path.join(REPO, "out", E, "room", "voice_timing.json")))
narr = json.load(open(os.path.join(D, "narration.json")))
LINES = narr["lines"]
W = vt["words"]


def wt(line, word, occ=1):
    n = 0
    for w in W:
        if w["line"] == line and w["norm"] == word.lower().replace("'", ""):
            n += 1
            if n == occ:
                return round(w["start_s"], 2)
    for w in W:
        if w["line"] == line and w["w"].lower().strip(",.") == word.lower():
            return round(w["start_s"], 2)
    raise SystemExit(f"no word {word} in line {line}")


START = [0.06, 6.67, 11.31, 16.85, 22.63, 28.33]
END = [l["end_s"] for l in vt["lines"]]
LENGTH = 34.95


def snd(kind, what, at, why, gain=-26):
    return {"type": "sfx", "what": what, "at_s": at, "why": why, "kind": kind, "gain_db": gain}


def amb(what, at, why):
    return {"type": "ambience", "what": what, "at_s": at, "why": why}


def lab(i, carries, text=None, at=None):
    d = {"id": i, "carries_words": carries}
    if text:
        d["text_on_screen"] = text
    if at is not None:
        d["at_s"] = at
    return d


def ch(cast, words, verb, peak, objective, obstacle, entrance, why=None):
    d = {"cast_id": cast, "acts_on_words": words, "verb": verb, "peak_s": peak,
         "objective": objective, "obstacle": obstacle, "entrance": entrance}
    if why:
        d["entrance_why"] = why
    return d


COMM_OBJ = "Keep a diesel truck running in subzero weather without an SCR derate."
COMM_OBS = "The NOx upper limit of 200 mg/hp-hr stays where EPA set it."
EPA_OBJ = "Finish the diesel rule and answer every comment on the record."
EPA_OBS = "Commenters asked for more than 200 for extreme conditions."

# (line index, shot dict)
S = []


def shot(li, sid, start, end, framing, angle, purpose, sees, adds, who, verb, peak_word, peak_s,
         move, motivated, carry, caption, props=(), chars=(), sound=(), hold=None, peak_occ=None,
         transition="cut"):
    d = {"shot_id": sid, "start_s": round(start, 3), "duration_s": round(end - start, 3),
         "framing": framing, "scene": sid.split("-")[0] + "-" + sid.split("-")[1][0] if False else sid,
         "purpose": purpose, "what_the_viewer_sees": sees, "what_it_adds_beyond_the_words": adds,
         "action": {"who": who, "verb": verb, "peak_s": peak_s, "peak_word": peak_word},
         "characters": list(chars), "props_and_labels": list(props),
         "camera": {"angle": angle, "move": move, "motivated_by": motivated, "easing": "standard"},
         "carry_into_next_cut": carry, "transition": transition, "sound": list(sound),
         "caption_chunk": caption}
    if hold:
        d["hold"] = hold
    S.append((li, d))


# ---------------- line 1 ----------------
shot(0, "s1-a", 0.0, 1.40, "wide", "wide",
     "Opens in the subzero yard on the truck and the commenter who drives it, lit by one sodium lamp.",
     "Frame 0 is already lit: a low angle on a heavy diesel truck idling under a sodium lamp in a snowed yard at night, exhaust rising amber in the lamp cone, frost on the steel. A hooded driver in a parka stands by the cab and turns toward the truck on \"commenters\".",
     "The cold itself: night, frost on steel and exhaust in the lamp light, the setting the Alaska comments describe.",
     "hooded driver", "turns his head to the truck", "commenters", 0.75,
     "creep", "A slow low push makes the truck loom while the driver turns.",
     "The driver's look carries into the dash he is watching.", "Alaska commenters",
     props=[lab("truck", "Alaska commenters")],
     chars=[ch("commenters", "commenters", "turns his head to the truck", 0.75, COMM_OBJ, COMM_OBS, "E1",
               "He is already in the yard at frame 0, so the film opens on action, not an entrance.")],
     sound=[amb("wind across the yard and a diesel idle", 0.0, "The cold yard is heard before it is explained.")])
shot(0, "s1-b", 1.40, 2.40, "insert", "insert",
     "Shows the derate the commenters fear as the truck's own warning lamp lighting.",
     "Inside the cab, the frosted instrument cluster: an amber engine lamp and the word DERATE light on \"derates\", the frost on the glass catching the glow.",
     "What a derate looks like to a driver: the dash lamp that cuts engine power in the cold.",
     "dash warning lamp", "lights amber with DERATE", "derates", 1.55,
     "push", "The lamp is the stake, so the camera pushes into it.",
     "The amber glow carries into the amber needle.", "fear derates",
     props=[lab("dashlamp", "derates", "DERATE")],
     sound=[snd("beep", "warning beep as the derate lamp lights", 1.55, "The stake lands as a sound a driver knows.")])
shot(0, "s1-c", 2.40, 4.86, "insert", "close",
     "Puts the number on a gauge so two hundred reads as the rule's upper limit.",
     "A frosted steel gauge fills the frame. Its amber needle swings up from zero and settles on the 200 mark on \"milligrams\". On \"upper\" the dial's label lights: 200 mg/hp-hr NOx UPPER LIMIT.",
     "The unit, mg/hp-hr of NOx, and that 200 is a ceiling on a dial, not the standard.",
     "amber needle", "swings up and settles on the 200 mark", "milligrams", 3.06,
     "push", "The needle is the number, so the lens closes on it as it settles.",
     "The needle's line carries into the line of the rule's title.", "200 milligrams",
     props=[lab("gauge", "two hundred milligrams", "200"),
            lab("gaugelabel", "upper limit", "200 mg/hp-hr NOx UPPER LIMIT", 4.06)],
     sound=[snd("tick", "tick as the needle settles on 200", 3.06, "The number lands on its mark.")])
shot(0, "s1-d", 4.86, 6.96, "close", "medium",
     "Names the source: the final rule itself, its title and citation, under cold light.",
     "A white page under cold blue light: FINAL RULE, NOx UPPER LIMIT FOR NCP, its rows of text cascading down as a light sweeps across, and 91 FR 87508, DECEMBER 29TH set at the top on \"rule\".",
     "The rule's Federal Register citation and its date, December 29th.",
     "rule page", "cascades its rows under the sweep of light", "rule", 6.06,
     "rack", "Focus racks from the frost to the page as the rule is named.",
     "The page carries into the comment cards that answered it.", "EPA's new diesel rule",
     props=[lab("rulepage", "EPA's new diesel rule", "FINAL RULE"),
            lab("citation", "rule", "91 FR 87508, DECEMBER 29TH", 5.46)])
# ---------------- line 2 ----------------
shot(1, "s2-a", 6.96, 9.08, "overhead", "overhead",
     "Shows the comments asking for a higher limit as a mark pushed past 200.",
     "Overhead on a clipboard of comment cards on a frosted hood. On the top card a limit bar runs to a 200 tick; on \"more\" an amber marker pushes past the 200 tick and on \"hundred\" its tag reads ASKED: ABOVE 200.",
     "That the ask was a number above 200 on a scale, written in comments to EPA.",
     "amber marker", "pushes past the 200 tick", "more", 7.97,
     "drift", "The cards are read from above like the docket they belong to.",
     "The marker's push carries into the wind pushing snow across the yard.", "others asked for more",
     props=[lab("cards", "others asked", "COMMENTS TO EPA"),
            lab("asktag", "more than two hundred", "ASKED: ABOVE 200", 8.58)],
     sound=[])
shot(1, "s2-b", 9.08, 11.60, "wide", "wide",
     "Shows the extreme conditions the comments name: the yard in blowing snow at night.",
     "A high wide of the yard from above the lamp: the truck small in blowing snow, the driver leaning into the wind toward it. On \"conditions\" frost crawls across the windshield and the lamp cone fills with snow. On \"Alaska\" the tag SUBZERO WEATHER sets in the sky.",
     "How the cold works on the truck: frost over glass and steel, and the subzero weather the comments describe.",
     "frost", "crawls across the windshield", "conditions", 9.69,
     "crane down", "The camera comes down into the weather the line names.",
     "The cold yard cuts to the warm room where EPA answers.", "extreme conditions",
     props=[lab("truck", "extreme conditions"), lab("weathertag", "like Alaska", "SUBZERO WEATHER", 10.49)],
     chars=[ch("commenters", "extreme", "leans into the wind toward the truck", 9.28, COMM_OBJ, COMM_OBS, "E1",
               "He is the same driver from the first shot, seen again in the open yard.")])
# ---------------- line 3 ----------------
shot(2, "s3-a", 11.60, 12.90, "medium", "medium",
     "Shows EPA answering the ask by keeping the limit, stamped on the page.",
     "An EPA official, a dark silhouette with no face, brings a stamp down on the rule page on \"kept\": KEPT AT 200 lands in amber ink.",
     "That EPA held the same number it had proposed, a decision on paper.",
     "EPA official", "stamps KEPT AT 200 on the rule page", "kept", 11.99,
     "push", "The stamp is the answer, so the frame tightens with it.",
     "The stamped 200 carries into the 200 line over the engines.", "EPA kept 200",
     props=[lab("stamp", "kept two hundred", "KEPT AT 200")],
     chars=[ch("epa", "kept", "brings the stamp down", 11.99, EPA_OBJ, EPA_OBS, "E3",
               "The official leans into frame with the stamp, the act that answers the comments.")],
     sound=[snd("stamp", "stamp thud as KEPT AT 200 lands", 11.99, "The decision lands as a physical stamp.")])
shot(2, "s3-b", 12.90, 17.05, "close", "close",
     "Shows why EPA kept it: every certified engine already sits at or below the 200 line.",
     "Five steel engine plates in a row under the amber 200 line. On \"certify\" a bar rises on each plate, every one stopping under the line; on \"below\" the line glows and reads ALL AT OR BELOW 200. Small type at the foot: NOT REAL ENGINE DATA.",
     "That the reason is the engines makers already certify, all under the line, drawn as an illustration.",
     "engine bars", "rise and stop under the 200 line", "certify", 14.07,
     "truck", "The camera tracks along the plates as the bars rise.",
     "The 200 line carries into the engine sitting at it.", "every engine at or below",
     props=[lab("plates", "every engine", "NOT REAL ENGINE DATA"),
            lab("linetag", "at or below it", "ALL AT OR BELOW 200", 16.05)],
     hold="Holds on the five plates under the line from \"below\" to the cut so the reason reads.")
# ---------------- line 4 ----------------
shot(3, "s4-a", 17.05, 18.90, "medium", "medium",
     "Shows a maker's heavy engine sitting at that limit on its test stand.",
     "A heavy diesel engine on a test stand in a cold shop, steam off its block. On \"limit\" its readout needle snaps to the amber 200 line and the plate reads AT THE LIMIT.",
     "Which engine the money is about: a heavy engine at the 200 line, not a truck on the road.",
     "heavy engine", "runs up until its needle meets the 200 line", "limit", 18.11,
     "push", "The push follows the engine to its limit.",
     "The engine plate carries into the price tag on it.", "a maker at that limit",
     props=[lab("engine", "a maker at that limit", "AT THE LIMIT")])
shot(3, "s4-b", 18.90, 22.92, "insert", "insert",
     "Puts the exact price on the engine plate, paid per heavy engine by the maker.",
     "Insert on the engine plate. A steel tag swings on its wire, and on \"dollars\" $7,722 stamps onto it in amber. On \"heavy\" the line below sets: PER HEAVY ENGINE (MY 2027). Above it: PAID BY A NONCONFORMING MAKER.",
     "Who pays and for what: the maker, per model year 2027 heavy engine, never a fine on drivers.",
     "price tag", "stamps $7,722 onto the plate", "dollars", 21.05,
     "creep", "The tag must read whole, so the lens only creeps.",
     "The amber ink carries into the amber cursor of the chat tool.", "$7,722 per heavy engine",
     props=[lab("payer", "a maker", "PAID BY A NONCONFORMING MAKER", 19.29),
            lab("price", "seven thousand seven hundred twenty two dollars", "$7,722"),
            lab("pertag", "per heavy engine", "PER HEAVY ENGINE (MY 2027)", 21.64)],
     sound=[snd("hit", "metal hit as the price stamps", 21.05, "The exact number lands on the plate.")],
     hold="Holds the whole price on the tag from \"dollars\" to the cut, no count on the way.")
# ---------------- line 5 ----------------
shot(4, "s5-a", 22.92, 24.40, "close", "close",
     "Introduces the chat tool EPA names, at work on the rule's comment summaries.",
     "Close on the rule's comment response pages. On \"Super\" a small amber panel opens in the margin, titled EPA-APPROVED SI CHAT TOOL, its cursor blinking.",
     "The tool's exact name as EPA gives it, approved by EPA, and where it worked: the margin of the comment pages.",
     "chat tool panel", "opens in the page margin", "Super", 23.78,
     "push", "The push brings the reader to the tool's name.",
     "The blinking cursor carries into the draft lines it writes.", "Super Intelligence chat tool",
     props=[lab("tool", "Super Intelligence chat tool", "EPA-APPROVED SI CHAT TOOL")])
shot(4, "s5-b", 24.40, 28.62, "insert", "insert",
     "Shows the tool drafting, only some of the comment summaries.",
     "Five SUMMARY OF COMMENTS boxes on the page. The cursor types amber draft lines into two of them on \"draft\"; the other three stay in grey print. On \"of\" the tag SOME, AS FIRST DRAFTS sets above them.",
     "How much the tool did: first drafts of some summaries, the rest untouched.",
     "chat tool cursor", "types draft lines into two summary boxes", "draft", 25.91,
     "creep", "The lens creeps so the typing reads line by line.",
     "The drafted boxes carry into the checks that land on them.", "some comment summaries",
     props=[lab("boxes", "comment summaries", "SUMMARY OF COMMENTS"),
            lab("sometag", "some of the comment summaries", "SOME, AS FIRST DRAFTS", 26.33)],
     hold="Holds the two drafted boxes beside the three untouched ones to the cut.")
# ---------------- line 6 ----------------
shot(5, "s6-a", 28.62, 30.80, "overhead", "overhead",
     "Shows people checking the drafted text, every box.",
     "Overhead on the same five boxes. A reviewer's hand with a pencil sweeps down the page and a check mark lands in every box on \"checked\". On \"all\" the line PEOPLE VERIFIED IT ALL, EPA SAYS sets above.",
     "That the check covered all the content, drafted and not, as EPA says, with no claim beyond EPA's word.",
     "reviewer's pencil", "checks every summary box", "checked", 29.82,
     "drift", "Read from above, like a reviewer at the desk.",
     "The last check mark carries back out to the yard.", "people checked it all",
     props=[lab("checks", "people checked it all", "PEOPLE VERIFIED IT ALL, EPA SAYS", 30.47)],
     chars=[ch("epa", "checked", "sweeps the pencil down the page", 29.82, EPA_OBJ, "Some summaries began as tool drafts.", "E3",
               "Only the reviewer's hand enters, the person doing the check.")],
     sound=[])
shot(5, "s6-b", 30.80, LENGTH, "wide", "wide",
     "Pays off in the yard: the date the rule starts, over the truck idling in the cold.",
     "Back on the low angle of frame 0: the truck idling under the sodium lamp, the hooded driver by the cab. On \"March\" the stamp EFFECTIVE MARCH 1ST, 2027 lands in the sky above the lamp and holds still; in the last half second it fades and the yard settles into frame 0.",
     "The date the rule takes effect, March 1st, 2027, set over the same truck the film opened on.",
     "date stamp", "lands EFFECTIVE MARCH 1ST, 2027 over the yard", "March", 31.88,
     "hold", "The answer holds still so the date reads.",
     "The yard settles into frame 0's framing for the loop.", "starts March 1st, 2027",
     props=[lab("truck", "the rule starts"), lab("datestamp", "March first twenty twenty seven", "EFFECTIVE MARCH 1ST, 2027")],
     chars=[ch("commenters", "starts", "looks up from the cab to the date", 31.66, COMM_OBJ, COMM_OBS, "E1",
               "He has stood by this truck since frame 0; the cut returns to him.")],
     sound=[snd("stamp", "stamp as the date lands", 31.88, "The payoff date lands with weight.", -24)],
     hold="payoff hold: the date over the idling truck holds still from 32.1 s to the end, then settles into frame 0.")

ACCENT = [("milligrams", 3.06), ("more", 7.97), ("kept", 11.99), ("dollars", 21.05), ("draft", 25.91), ("March", 31.88)]
BEATS = json.load(open(os.path.join(D, "beats.json")))["beats"]

lines = []
for i, text in enumerate(LINES):
    aw, at = ACCENT[i]
    lines.append({"line_id": f"l{i+1}", "text": text, "start_s": START[i], "end_s": END[i],
                  "accent_word": aw, "accent_word_s": at, "claim_ids": narr["claim_ids"][i],
                  "shots": [s for li, s in S if li == i]})
beats = []
for i, b in enumerate(BEATS):
    beats.append({"beat_id": b["id"], "summary": b["summary"], "link_to_next": b.get("link_to_next") or "END",
                  "lines": [lines[i]]})

old = {}
pp = os.path.join(D, "scene_plan.json")
if os.path.exists(pp):
    old = json.load(open(pp))

plan = {
    "film_id": "velocity-3-subzero-yard", "edition": E, "fps": 30,
    "proposition": "Alaska commenters fear subzero derates, yet EPA kept the 200 mg/hp-hr NOx upper limit, in a rule whose comment summaries an EPA-approved SI chat tool helped draft and people verified, starting March 1st, 2027.",
    "payoff_frame": "The stamp EFFECTIVE MARCH 1ST, 2027 held over the truck idling under the sodium lamp in the subzero yard, after the checks land on every summary box.",
    "hook_question": "Alaska commenters fear derates: did EPA move the 200 upper limit for them?",
    "hook_answered_at_s": 11.99,
    "voice": {"sha256": vt["voice_sha256"], "timing": "room/voice_timing.json", "lead_s": 0.15, "gap_s": 0.3},
    "stake": {"words": "derates", "on_screen_s": 1.55, "shot_id": "s1-b"},
    "protagonist": {"cast_id": "commenters", "named_in_line": "l1",
                    "objective": COMM_OBJ, "obstacle": COMM_OBS},
    "cast": [{"cast_id": "commenters", "role": "an Alaska commenter, drawn as a hooded driver by his truck in the subzero yard",
              "named_in_line": "l1", "named_words": "Alaska commenters"},
             {"cast_id": "epa", "role": "the EPA official who finalizes the rule, a silhouette with no likeness",
              "named_in_line": "l3", "named_words": "EPA"}],
    "key_idea_metaphors": {"candidates": [
        "a dash gauge whose needle settles on 200 as the ceiling, the limit as something a driver can read",
        "a stamp KEPT AT 200 landing on the rule page, the decision as a physical act",
        "five engine plates with bars stopping under one amber line, the reason as a picture"],
        "chosen": "the gauge carries the number, the stamp the decision and the plates the reason"},
    "notes": "Weighed three pictures for the key idea (see key_idea_metaphors). SUBZERO YARD AT NIGHT: ice, frost, steel and night slate with sodium amber as the one warm light. Every shot is drawn by the custom component V3Yard. 200 is only ever the NCP UPPER LIMIT, $7,722 is paid by a nonconforming maker per MY 2027 heavy engine, the tool is named as EPA names it and only helped draft some summaries. No map. Line starts sit up to 0.09 s before the locked words so every take has its 0.30 s breath and the last line its 1.3 s tail inside 35 s.",
    "beats": beats,
    "music": old.get("music", {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": False}),
    "ending": {"last_line_id": "l6", "loops_to_frame_0": "The last shot returns to frame 0's low angle on the truck under the sodium lamp with the hooded driver by the cab; the date fades in the last half second so the yard matches frame 0."},
    "length_s": LENGTH,
}

# keep snapped shot times from a previous music pass if asked
if os.environ.get("KEEP_SNAP") and old:
    ot = {s["shot_id"]: (s["start_s"], s["duration_s"]) for b in old["beats"] for l in b["lines"] for s in l["shots"]}
    for b in plan["beats"]:
        for l in b["lines"]:
            for s in l["shots"]:
                if s["shot_id"] in ot:
                    s["start_s"], s["duration_s"] = ot[s["shot_id"]]

json.dump(plan, open(pp, "w"), indent=1, ensure_ascii=False)

# ---------------- kit ----------------
PEAK = {s["shot_id"]: (li, s["action"]["peak_word"]) for li, s in S}
kit = {"scenes": {"yard": {"set": "office", "set_args": {}, "actors": [],
                           "props": [{"id": "g", "type": "chip", "x": -400, "y": -400, "args": {"text": " "}}],
                           "events": []}},
       "shots": {}, "captions": True, "tag": "ILLUSTRATION",
       "grade": {"warmth": -0.06, "vignette": 0.55, "grain": 0.04, "bloom": 0.55}}
for sid, (li, word) in PEAK.items():
    kit["scenes"]["yard"]["events"].append({"prop": "g", "act": "show", "at": {"line": f"l{li+1}", "word": word}})
    kit["shots"][sid] = {"scene": "yard", "component": "V3Yard"}
json.dump(kit, open(os.path.join(D, "kit.json"), "w"), indent=1)
print("ok", len(S), "shots")
