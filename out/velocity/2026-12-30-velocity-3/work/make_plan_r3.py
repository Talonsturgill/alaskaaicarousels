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


START = [l["start_s"] for l in vt["lines"]]
START[5] = 27.85
END = [l["end_s"] for l in vt["lines"]]
LENGTH = 35.3

COMM_OBJ = "Keep a diesel truck safe and running in subzero weather without an SCR derate."
COMM_OBS = "EPA keeps the NOx upper limit at 200 mg/hp-hr."
EPA_OBJ = "Finish the diesel rule on the record and decide it with people, not the tool."
EPA_OBS = "Commenters asked for a looser limit for extreme conditions."
PPL_OBJ = "Check every line the tool helped draft before it goes in the rule."
PPL_OBS = "Some of the text began as tool drafts."

# ---------------- line 1 ----------------
shot(0, "s1-a", 0.0, 2.20, "wide", "wide",
     "Opens in the subzero yard on the truck and the commenter who drives it, under one sodium lamp.",
     "Frame 0 is already lit: a low angle on a heavy diesel truck idling under a sodium lamp in a snowed yard at night, exhaust in the lamp cone, a yard thermometer on its post. On \"zero\" its frost white column drops below the amber zero tick. On \"commenters\" the hooded driver turns to the truck.",
     "The cold itself, read on a thermometer: night, frost on steel and a column under the zero mark.",
     "yard thermometer", "drops its column below the zero mark", "zero", 0.55,
     "creep", "A slow low push makes the truck loom while the cold reads on the thermometer.",
     "The driver's look carries into the dash he is watching.", "Below zero",
     props=[lab("thermo", "Below zero"), lab("truck", "truck")],
     chars=[ch("commenters", "commenters", "turns his hood to the truck", 1.63, COMM_OBJ, COMM_OBS, "E1",
               "He is already in the yard at frame 0, so the film opens on action, not an entrance.")],
     sound=[amb("wind across the yard and a diesel idle", 0.0, "The cold yard is heard before it is explained.")])
shot(0, "s1-b", 2.20, 2.97, "insert", "insert",
     "Shows the derate the commenters warn about as the truck's own warning lamp lighting.",
     "Inside the cab, the frosted instrument cluster: an amber engine lamp and the word DERATE light on \"derates\", frost on the glass catching the glow.",
     "What a derate looks like to a driver: the dash lamp that cuts engine power in the cold.",
     "dash warning lamp", "lights amber with DERATE", "derates", 2.62,
     "push", "The lamp is the stake, so the camera pushes into it.",
     "The amber glow carries into the amber highlighter on the letter.", "truck derates",
     props=[lab("dashlamp", "derates", "DERATE")],
     sound=[snd("beep", "warning beep as the derate lamp lights", 2.62, "The stake lands as a sound a driver knows.")])
shot(0, "s1-c", 2.97, 4.80, "close", "close",
     "Turns the cold into the comment itself: a letter to EPA with the safety line marked.",
     "A comment letter on a frosted hood, headed COMMENT TO EPA and FROM ALASKA. On \"safety\" a gloved hand sweeps an amber highlighter across the line SAFETY OF SCR DERATES.",
     "That this is a written comment to EPA from Alaska, and that the derates are SCR derates.",
     "gloved hand", "sweeps the highlighter across the safety line", "safety", 3.60,
     "drift", "A slow drift keeps the letter alive while the line is marked.",
     "The letter carries into the tray on EPA's desk.", "a safety concern",
     props=[lab("letter", "commenters say", "COMMENT TO EPA"), lab("from", "Alaska commenters", "FROM ALASKA"),
            lab("safety", "safety concern", "SAFETY OF SCR DERATES")],
     chars=[ch("commenters", "safety", "sweeps the highlighter across the line", 3.60, COMM_OBJ, COMM_OBS, "E3",
               "Only the commenter's gloved hand enters, writing the comment.")])
# ---------------- line 2 ----------------
shot(1, "s2-a", 4.80, 5.70, "medium", "medium",
     "Lands the letters on EPA's desk and EPA's final rule on top of them: the turn to EPA's side.",
     "EPA's desk under cold light: comment letters drop into a COMMENTS tray, then on \"EPA\" the FINAL RULE page slaps down above them, NOx UPPER LIMIT FOR NCP and 91 FR 87508 under its title.",
     "Where the comments went: the final rule's own pages and its Federal Register citation.",
     "final rule page", "slaps down on the desk", "EPA", 5.13,
     "rack", "Focus racks from the tray to the page as EPA is named.",
     "The page carries into the tool panel that opens on its text.", "But EPA says",
     props=[lab("tray", "EPA", "COMMENTS"), lab("rulepage", "EPA", "FINAL RULE"),
            lab("citation", "EPA", "91 FR 87508")],
     sound=[snd("paper", "paper slap as the rule page lands", 5.13, "The rule lands as a physical page.")])
shot(1, "s2-b", 5.70, 7.77, "close", "close",
     "Introduces the chat tool EPA names, open over the new diesel rule's text, with no brand.",
     "Close on the NEW DIESEL RULE page's rows. On \"Super\" a dark panel opens over the page, titled EPA-APPROVED SI CHAT TOOL, its amber cursor blinking.",
     "The tool's exact name as EPA gives it, approved by EPA, with no product or vendor.",
     "chat tool panel", "opens over the rule text", "Super", 6.08,
     "push", "The push brings the reader to the tool's name.",
     "The blinking cursor carries into the draft lines it types.", "Super Intelligence chat tool",
     props=[lab("tool", "Super Intelligence chat tool", "EPA-APPROVED SI CHAT TOOL")])
shot(1, "s2-c", 7.77, 12.40, "insert", "insert",
     "Shows the tool drafting only some of the new diesel rule's text, the rest untouched.",
     "Five text boxes on the page titled NEW DIESEL RULE. On \"draft\" an amber cursor types lines into two of them; the other three stay grey print. On \"some\" the tag SOME, AS FIRST DRAFTS sets above, and on \"diesel\" an amber rule underlines NEW DIESEL RULE.",
     "How much the tool did: first drafts of some text in the rule, most of the page untouched.",
     "chat tool cursor", "types draft lines into two boxes", "draft", 8.47,
     "creep", "The lens creeps so the typing reads line by line.",
     "The drafted boxes carry into the hands that edit them.", "its new diesel rule",
     props=[lab("boxes", "new diesel rule", "NEW DIESEL RULE", 9.66), lab("sometag", "some of its", "SOME, AS FIRST DRAFTS", 8.70)])
SHIFT_FROM = len(S)
# ---------------- line 3 ----------------
shot(2, "s3-a", 12.87, 14.45, "overhead", "overhead",
     "Shows many people at the page, editing the drafted text by hand.",
     "Overhead on the same page: three reviewers' hands with pencils reach in from three sides on \"people\". On \"edited\" the tag SUBSTANTIALLY EDITED has set above on \"reviewed\", and they strike the amber draft rows and write over them.",
     "That the edits were substantial and done by several people at once, as EPA says.",
     "reviewers' pencils", "strike and rewrite the drafted rows", "edited", 13.84,
     "drift", "Read from above, like reviewers around one desk.",
     "The edited rows carry into the check marks.", "many people reviewed",
     props=[lab("edittag", "reviewed", "SUBSTANTIALLY EDITED", 13.09)],
     chars=[ch("people", "edited", "strike and rewrite the drafted rows", 13.84, PPL_OBJ, PPL_OBS, "E3",
               "Only the reviewers' hands enter, the people doing the work.")])
shot(2, "s3-b", 14.45, 17.30, "insert", "insert",
     "Shows every drafted box verified, one check after another, as EPA says.",
     "Insert on three large text boxes, two of them amber drafts. From \"verified\" a green check lands on each box in turn; on \"accurate\" FACTUALLY ACCURATE, sets above and EPA SAYS below.",
     "That the check covered all of it, drafted and not, attributed to EPA.",
     "check marks", "land on every box", "verified", 14.69,
     "hold", "The frame holds still so the checks are the only motion.",
     "The checked text carries into the tool, now shut.", "verified all of it",
     props=[lab("acc", "accurate", "FACTUALLY ACCURATE,", 16.19), lab("says", "EPA says", "EPA SAYS", 16.49)],
     sound=[snd("tick", "tick as the first check lands", 14.69, "Each verification lands with a tick.")],
     hold="Holds the three checked boxes from \"accurate\" to the cut so the checks read.")
# ---------------- line 4 ----------------
shot(3, "s4-a", 17.30, 18.47, "close", "close",
     "Shuts the tool out of the decision: its output shuttered, named a writing tool.",
     "Close on the EPA-APPROVED SI CHAT TOOL panel. On \"says\" the tag USED AS A WRITING TOOL sets below; on \"nothing\" a steel shutter closes over its output and the cursor stops.",
     "What EPA says the tool was for: writing only, never the rationale.",
     "steel shutter", "closes over the tool's output", "nothing", 17.92,
     "push", "A small push makes the shutter final.",
     "The shut panel carries into the official's pen on the rule.", "nothing the tool made",
     props=[lab("toolpanel", "tool", "EPA-APPROVED SI CHAT TOOL"), lab("wtool", "the tool", "USED AS A WRITING TOOL", 17.73)])
shot(3, "s4-b", 18.47, 21.95, "medium", "medium",
     "Puts the decision in a person's hand: the official signs the final rule, the tool set aside.",
     "The FINAL RULE page on the desk, the dark tool pushed to the edge. An EPA official's sleeve and pen enter, a silhouette with no face; on \"decide\" the pen signs across the line. On \"part\" NO SI MATERIAL IN ANY DECISION sets above.",
     "That the decisions are signed by people at EPA, and no SI material went into any of them.",
     "EPA official", "signs the final rule", "decide", 19.71,
     "hold", "The camera holds still so the signature is the only move.",
     "The signed rule carries back to the comment that asked for more.", "used to decide",
     props=[lab("signpage", "rule", "FINAL RULE"), lab("nosi", "any part", "NO SI MATERIAL IN ANY DECISION", 20.5)],
     chars=[ch("epa", "decide", "signs across the line", 19.71, EPA_OBJ, EPA_OBS, "E3",
               "Only the official's sleeve and pen enter, so no likeness is drawn.")])
# ---------------- line 5 ----------------
shot(4, "s5-a", 21.95, 24.10, "overhead", "overhead",
     "Shows the ask as a mark pushed past 200 on a comment card.",
     "Overhead on a comment card, COMMENTS TO EPA, on a frosted hood. A limit bar runs to a big 200 tick marked mg/hp-hr NOx; on \"asked\" the tag ASKED: ABOVE 200 sets below and on \"looser\" an amber marker pushes past the 200.",
     "The unit and the number: the ask was a NOx upper limit above 200 mg/hp-hr.",
     "amber marker", "pushes past the 200 tick", "looser", 23.43,
     "drift", "The card is read from above like the docket it belongs to.",
     "The marker's push carries into the wind pushing snow across the yard.", "a looser limit",
     props=[lab("card", "asked", "COMMENTS TO EPA"), lab("tick", "limit", "200 mg/hp-hr NOx"),
            lab("asktag", "asked", "ASKED: ABOVE 200", 22.56)])
shot(4, "s5-b", 24.10, 28.55, "wide", "wide",
     "Shows the extreme conditions the ask names: the yard in blowing snow at night.",
     "A high wide of the yard: the truck small in blowing snow, the driver leaning into the wind. On \"conditions\" frost crawls across the windshield; on \"Alaska\" FOR ENGINE RELIABILITY sets in the sky.",
     "Why they asked: reliability in the cold, which the voice does not say.",
     "frost", "crawls across the windshield", "conditions", 26.18,
     "crane down", "The camera comes down into the weather the line names.",
     "The cold yard cuts to EPA's page where the limit is set.", "extreme conditions",
     props=[lab("truck", "extreme conditions"), lab("relitag", "like Alaska", "FOR ENGINE RELIABILITY", 27.05)],
     chars=[ch("commenters", "extreme", "leans into the wind toward the truck", 25.74, COMM_OBJ, COMM_OBS, "E1",
               "He is the same driver from the first shot, seen again in the open yard.")],
     hold="Holds the wide yard in the snow from \"exhaust\" to the cut so the cold reads.")
# ---------------- line 6 ----------------
shot(5, "s6-a", 28.55, 29.70, "medium", "medium",
     "Shows EPA answering by setting the limit at 200, stamped under the rule's title.",
     "The FINAL RULE page, its title clear at the top. An official's dark sleeve brings a stamp in from the right at the stamp's own height; on \"set\" it presses and lifts away, leaving UPPER LIMIT 200 mg/hp-hr NOx in amber.",
     "That 200 is the upper limit, set by a person on the rule page, in the unit mg/hp-hr NOx.",
     "EPA official", "stamps UPPER LIMIT 200 on the rule page", "set", 29.03,
     "hold", "The frame holds so the stamp is the only move.",
     "The stamped 200 carries into the 200 line over the engines.", "EPA set it",
     props=[lab("stamp", "set it", "UPPER LIMIT 200 mg/hp-hr NOx")],
     chars=[ch("epa", "set", "presses the stamp onto the page", 29.03, EPA_OBJ, EPA_OBS, "E3",
               "The official's sleeve enters with the stamp, the act that answers the comments.")],
     sound=[snd("stamp", "stamp thud as UPPER LIMIT 200 lands", 29.03, "The decision lands as a physical stamp.")])
shot(5, "s6-b", 29.70, 32.30, "close", "close",
     "Shows why: every engine makers certify already sits under the 200 line.",
     "Five steel engine plates under an amber line marked 200 mg/hp-hr NOx. On \"standard\" MY 2026 STANDARD LEVEL sets above. On \"certify\" a bar rises on each plate, every one stopping under the line as the line glows. NOT REAL ENGINE DATA in small type.",
     "That today's standard means the MY 2026 and earlier level, and the reason is the engines makers already certify, drawn as an illustration.",
     "engine bars", "rise and stop under the 200 line", "certify", 31.83,
     "truck", "The camera tracks along the plates as the bars rise.",
     "The 200 line carries back out to the truck in the yard.", "makers already certify",
     props=[lab("plates", "makers", "NOT REAL ENGINE DATA"), lab("line200", "certify", "200 mg/hp-hr NOx"),
            lab("level", "today's standard", "MY 2026 STANDARD LEVEL", 30.07)])
shot(5, "s6-c", 32.30, LENGTH, "wide", "wide",
     "Pays off in the yard: the kept limit over the truck the commenters drive.",
     "Back on the low angle of frame 0: the truck idling under the sodium lamp, the driver by the cab. On \"every\" a panel lands in the sky, 200, mg/hp-hr NOx, UPPER LIMIT, and holds still; in the last half second it fades and the thermometer and driver settle into frame 0.",
     "The answer to the cold warning, set over the same truck the film opened on.",
     "limit panel", "lands 200 mg/hp-hr NOx UPPER LIMIT over the yard", "every", 32.45,
     "hold", "The answer holds still so the number reads.",
     "The yard settles into frame 0's framing for the loop.", "every engine",
     props=[lab("truck", "engine"), lab("payoff", "every engine", "200 mg/hp-hr NOx UPPER LIMIT")],
     chars=[ch("commenters", "every", "looks up from the cab to the limit", 32.45, COMM_OBJ, COMM_OBS, "E1",
               "He has stood by this truck since frame 0; the cut returns to him.")],
     sound=[snd("chime", "low chime as the limit lands", 32.45, "The payoff lands with weight.", -24)],
     hold="payoff hold: the limit over the idling truck holds still from 32.25 s to 34.75 s, then settles into frame 0.")

D3 = -0.47
for k, (li, d) in enumerate(S):
    if k < SHIFT_FROM:
        continue
    d["start_s"] = round(d["start_s"] + D3, 3)
    d["action"]["peak_s"] = round(d["action"]["peak_s"] + D3, 2)
    for c in d["characters"]:
        c["peak_s"] = round(c["peak_s"] + D3, 2)
    for p in d["props_and_labels"]:
        if "at_s" in p:
            p["at_s"] = round(p["at_s"] + D3, 2)
    for so in d["sound"]:
        if so.get("type") == "sfx":
            so["at_s"] = round(so["at_s"] + D3, 2)
S[-1][1]["duration_s"] = round(LENGTH - S[-1][1]["start_s"], 3)
for k in range(len(S) - 1):
    S[k][1]["duration_s"] = round(S[k + 1][1]["start_s"] - S[k][1]["start_s"], 3)

ACCENT = [("derates", 2.62), ("Super", 6.08), ("edited", 13.37), ("decide", 19.24), ("looser", 22.96), ("set", 28.56)]
LINKS = ["BUT", "BUT", "AND THEN", "BUT", "BUT", "END"]
BEATS = json.load(open(os.path.join(D, "beats.json")))["beats"]

lines = []
for i, text in enumerate(LINES):
    aw, at = ACCENT[i]
    lines.append({"line_id": f"l{i+1}", "text": text, "start_s": START[i], "end_s": END[i],
                  "accent_word": aw, "accent_word_s": at, "claim_ids": narr["claim_ids"][i],
                  "shots": [s for li, s in S if li == i]})
beats = []
for i, b in enumerate(BEATS):
    beats.append({"beat_id": b["id"], "summary": b["summary"], "link_to_next": LINKS[i],
                  "lines": [lines[i]]})

old = {}
pp = os.path.join(D, "scene_plan.json")
if os.path.exists(pp):
    old = json.load(open(pp))

plan = {
    "film_id": "velocity-3-subzero-yard-r3", "edition": E, "fps": 30,
    "proposition": "Alaska commenters warned EPA that derates are a safety concern below zero, and EPA, whose chat tool only helped draft some text that people checked and that decided nothing, still set the NOx upper limit at 200 mg/hp-hr because every engine makers certify is already at or below it.",
    "payoff_frame": "The panel 200 mg/hp-hr NOx UPPER LIMIT held in the sky over the truck idling under the sodium lamp in the subzero yard.",
    "hook_question": "Below zero, Alaska commenters warned EPA about derates: what did EPA do with that warning?",
    "hook_answered_at_s": 28.56,
    "voice": {"sha256": vt["voice_sha256"], "timing": "room/voice_timing.json", "lead_s": 0.15, "gap_s": 0.3},
    "stake": {"words": "Below zero", "on_screen_s": 0.55, "shot_id": "s1-a"},
    "protagonist": {"cast_id": "commenters", "named_in_line": "l1",
                    "objective": COMM_OBJ, "obstacle": COMM_OBS},
    "cast": [{"cast_id": "commenters", "role": "an Alaska commenter, drawn as a hooded driver by his truck in the subzero yard",
              "named_in_line": "l1", "named_words": "Alaska commenters"},
             {"cast_id": "epa", "role": "the EPA official who signs and sets the rule, a silhouette sleeve with no likeness",
              "named_in_line": "l2", "named_words": "EPA"},
             {"cast_id": "people", "role": "the people at EPA who reviewed and edited the drafted text, hands only",
              "named_in_line": "l3", "named_words": "many people"}],
    "key_idea_metaphors": {"candidates": [
        "a comment letter that travels from a cold cab to EPA's desk, the warning as a physical object",
        "a steel shutter closing over the tool's output while a person signs the rule, the decision kept in human hands",
        "a stamp UPPER LIMIT 200 landing under the rule's title, the answer as a physical act"],
        "chosen": "the letter carries the warning to the desk, the shutter and the pen keep the tool out of the decision, and the stamp and the plates carry the answer"},
    "notes": "SUBZERO YARD AT NIGHT, look 2. Every shot is drawn by the custom component V3Yard. The engine's 24 px tag is hidden (kit tag empty) and V3Yard draws ILLUSTRATION at 48 px at x 130 to 530, y 250 to 316, off the lamp head. 200 is only ever the NCP UPPER LIMIT, with the unit mg/hp-hr NOx printed on lines 5 and 6 at 110 to 150 px digits. The tool is named as EPA names it, with no brand, drafts only some of the rule's text and never touches the Alaska letters. No price and no date. No map. Line 6 starts 0.08 s before its locked word so the last take keeps its 1.3 s tail.",
    "beats": beats,
    "music": old.get("music", {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": False}),
    "ending": {"last_line_id": "l6", "loops_to_frame_0": "The last shot returns to frame 0's low angle on the truck under the sodium lamp with the driver by the cab and the yard thermometer on its post; the panel fades and the column rises in the last half second so the yard matches frame 0."},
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
       "shots": {}, "captions": True, "tag": "",
       "grade": {"warmth": -0.06, "vignette": 0.55, "grain": 0.04, "bloom": 0.55}}
for sid, (li, word) in PEAK.items():
    kit["scenes"]["yard"]["events"].append({"prop": "g", "act": "show", "at": {"line": f"l{li+1}", "word": word}})
    kit["shots"][sid] = {"scene": "yard", "component": "V3Yard"}
json.dump(kit, open(os.path.join(D, "kit.json"), "w"), indent=1)
print("ok", len(S), "shots")
