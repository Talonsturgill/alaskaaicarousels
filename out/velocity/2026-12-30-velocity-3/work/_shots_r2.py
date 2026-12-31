START = [l["start_s"] for l in vt["lines"]]
START[5] = 28.33
END = [l["end_s"] for l in vt["lines"]]
LENGTH = 35.8

COMM_OBJ = "Keep a diesel truck safe and running in subzero weather without an SCR derate."
COMM_OBS = "EPA keeps the NOx upper limit at 200 mg/hp-hr."
EPA_OBJ = "Finish the diesel rule on the record and decide it with people, not the tool."
EPA_OBS = "Commenters asked for a looser limit for extreme conditions."
PPL_OBJ = "Check every line the tool helped draft before it goes in the rule."
PPL_OBS = "Some of the text began as tool drafts."

# ---------------- line 1 ----------------
shot(0, "s1-a", 0.0, 2.20, "wide", "wide",
     "Opens in the subzero yard on the truck and the commenter who drives it, under one sodium lamp.",
     "Frame 0 is already lit: a low angle on a heavy diesel truck idling under a sodium lamp in a snowed yard at night, exhaust in the lamp cone, a yard thermometer on its post. On \"zero\" its frost white column drops below the amber 0° mark. On \"commenters\" the hooded driver turns to his truck.",
     "The cold itself, read on a thermometer: night, frost on steel and a column under the zero mark.",
     "yard thermometer", "drops its column below the zero mark", "zero", 0.56,
     "creep", "A slow low push makes the truck loom while the cold reads on the thermometer.",
     "The driver's look carries into the dash he is watching.", "Below zero",
     props=[lab("thermo", "Below zero", "0°"), lab("truck", "truck")],
     chars=[ch("commenters", "commenters", "turns his hood to the truck", 1.69, COMM_OBJ, COMM_OBS, "E1",
               "He is already in the yard at frame 0, so the film opens on action, not an entrance.")],
     sound=[amb("wind across the yard and a diesel idle", 0.0, "The cold yard is heard before it is explained.")])
shot(0, "s1-b", 2.20, 4.10, "insert", "insert",
     "Shows the derate the commenters warn about as the truck's own warning lamp lighting.",
     "Inside the cab, the frosted instrument cluster: an amber engine lamp and the word DERATE light on \"derates\", frost on the glass catching the glow.",
     "What a derate looks like to a driver: the dash lamp that cuts engine power in the cold.",
     "dash warning lamp", "lights amber with DERATE", "derates", 3.33,
     "push", "The lamp is the stake, so the camera pushes into it.",
     "The amber glow carries into the amber highlighter on the letter.", "truck derates",
     props=[lab("dashlamp", "derates", "DERATE")],
     sound=[snd("beep", "warning beep as the derate lamp lights", 3.33, "The stake lands as a sound a driver knows.")])
shot(0, "s1-c", 4.10, 5.90, "close", "close",
     "Turns the cold into the comment itself: a letter to EPA with the safety line marked.",
     "A comment letter on a frosted hood, headed COMMENT TO EPA and FROM ALASKA. On \"safety\" a gloved hand sweeps an amber highlighter across the line SAFETY OF SCR DERATES.",
     "That this is a written comment to EPA from Alaska, and that the derates are SCR derates.",
     "gloved hand", "sweeps the highlighter across the safety line", "safety", 4.36,
     "drift", "A slow drift keeps the letter alive while the line is marked.",
     "The letter carries into the tray on EPA's desk.", "a safety concern",
     props=[lab("letter", "told EPA", "COMMENT TO EPA"), lab("from", "Alaska commenters", "FROM ALASKA"),
            lab("safety", "safety concern", "SAFETY OF SCR DERATES", 4.36)],
     chars=[ch("commenters", "safety", "sweeps the highlighter across the line", 4.36, COMM_OBJ, COMM_OBS, "E3",
               "Only the commenter's gloved hand enters, writing the comment.")])
# ---------------- line 2 ----------------
shot(1, "s2-a", 5.90, 7.45, "medium", "medium",
     "Moves the letters to EPA's desk and lands the final rule they belong to.",
     "EPA's desk under cold light: comment letters drop into a COMMENTS tray, then on \"rule\" the FINAL RULE page slaps down above them, NOx UPPER LIMIT FOR NCP under its title, and 91 FR 87508 sets on \"EPA\".",
     "Where the comments went: the final rule's own pages and its Federal Register citation.",
     "final rule page", "slaps down on the desk", "rule", 6.34,
     "rack", "Focus racks from the tray to the page as the rule is named.",
     "The page carries into the tool panel that opens on its text.", "In the same rule",
     props=[lab("tray", "same rule", "COMMENTS"), lab("rulepage", "rule", "FINAL RULE"),
            lab("citation", "EPA", "91 FR 87508", 6.89)],
     sound=[snd("paper", "paper slap as the rule page lands", 6.34, "The rule lands as a physical page.")])
shot(1, "s2-b", 7.45, 9.70, "close", "close",
     "Introduces the chat tool EPA names, open over the rule's text, with no brand.",
     "Close on the rule preamble's rows. On \"Super\" a dark panel opens over the page, titled EPA-APPROVED SI CHAT TOOL, its amber cursor blinking.",
     "The tool's exact name as EPA gives it, approved by EPA, with no product or vendor.",
     "chat tool panel", "opens over the rule text", "Super", 7.77,
     "push", "The push brings the reader to the tool's name.",
     "The blinking cursor carries into the draft lines it types.", "Super Intelligence chat tool",
     props=[lab("tool", "Super Intelligence chat tool", "EPA-APPROVED SI CHAT TOOL")])
shot(1, "s2-c", 9.70, 11.55, "insert", "insert",
     "Shows the tool drafting only some of the rule's text, the rest untouched.",
     "Five text boxes on the RULE PREAMBLE page. On \"draft\" an amber cursor types lines into two of them; the other three stay grey print. On \"some\" the tag SOME, AS FIRST DRAFTS sets above.",
     "How much the tool did: first drafts of some text, most of the page untouched.",
     "chat tool cursor", "types draft lines into two boxes", "draft", 9.98,
     "creep", "The lens creeps so the typing reads line by line.",
     "The drafted boxes carry into the hands that edit them.", "some of its text",
     props=[lab("boxes", "its text", "RULE PREAMBLE"), lab("sometag", "some of its text", "SOME, AS FIRST DRAFTS", 10.2)])
# ---------------- line 3 ----------------
shot(2, "s3-a", 11.55, 14.45, "overhead", "overhead",
     "Shows many people at the page, editing the drafted text by hand.",
     "Overhead on the same page: three reviewers' hands with pencils reach in from three sides on \"many people\". On \"edited\" they strike the amber draft rows and write over them; then the tag SUBSTANTIALLY EDITED sets above.",
     "That the edits were substantial and done by several people at once, as EPA says.",
     "reviewers' pencils", "strike and rewrite the drafted rows", "edited", 13.84,
     "drift", "Read from above, like reviewers around one desk.",
     "The edited rows carry into the check marks.", "many people reviewed",
     props=[lab("edittag", "edited", "SUBSTANTIALLY EDITED", 14.19)],
     chars=[ch("people", "people", "reach in with pencils", 12.66, PPL_OBJ, PPL_OBS, "E3",
               "Only the reviewers' hands enter, the people doing the work.")])
shot(2, "s3-b", 14.45, 17.30, "insert", "insert",
     "Shows every drafted box verified, one check after another, as EPA says.",
     "Insert on three large text boxes, two of them amber drafts. From \"verified\" a green check lands on each box in turn; on \"accurate\" FACTUALLY ACCURATE, sets above and EPA SAYS below.",
     "That the check covered all of it, drafted and not, attributed to EPA.",
     "check marks", "land on every box", "verified", 14.69,
     "creep", "The lens creeps while the checks land.",
     "The checked text carries into the tool, now shut.", "verified all of it",
     props=[lab("acc", "accurate", "FACTUALLY ACCURATE,", 16.19), lab("says", "EPA says", "EPA SAYS", 16.27)],
     sound=[snd("tick", "tick as the first check lands", 14.69, "Each verification lands with a tick.")],
     hold="Holds the three checked boxes from \"accurate\" to the cut so the checks read.")
# ---------------- line 4 ----------------
shot(3, "s4-a", 17.30, 19.10, "close", "close",
     "Shuts the tool out of the decision: its output shuttered, named a writing tool.",
     "Close on the EPA-APPROVED SI CHAT TOOL panel. On \"nothing\" a steel shutter closes over its output and the cursor stops; on \"tool\" the tag USED AS A WRITING TOOL sets below.",
     "What EPA says the tool was for: writing only, never the rationale.",
     "steel shutter", "closes over the tool's output", "nothing", 17.92,
     "push", "A small push makes the shutter final.",
     "The shut panel carries into the official's pen on the rule.", "nothing the tool made",
     props=[lab("toolpanel", "tool", "EPA-APPROVED SI CHAT TOOL"), lab("wtool", "tool", "USED AS A WRITING TOOL", 18.52)])
shot(3, "s4-b", 19.10, 21.95, "medium", "medium",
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
shot(4, "s5-a", 21.95, 25.40, "overhead", "overhead",
     "Shows the ask as a mark pushed past 200 on a comment card.",
     "Overhead on a comment card, COMMENTS TO EPA, on a frosted hood. A limit bar runs to a big 200 tick marked mg/hp-hr NOx; on \"looser\" an amber marker pushes past the 200 and on \"exhaust\" the tag ASKED: ABOVE 200 sets below.",
     "The unit and the number: the ask was a NOx upper limit above 200 mg/hp-hr.",
     "amber marker", "pushes past the 200 tick", "looser", 23.43,
     "drift", "The card is read from above like the docket it belongs to.",
     "The marker's push carries into the wind pushing snow across the yard.", "a looser limit",
     props=[lab("card", "asked", "COMMENTS TO EPA"), lab("tick", "limit", "200 mg/hp-hr NOx"),
            lab("asktag", "exhaust", "ASKED: ABOVE 200", 24.97)])
shot(4, "s5-b", 25.40, 28.55, "wide", "wide",
     "Shows the extreme conditions the ask names: the yard in blowing snow at night.",
     "A high wide of the yard: the truck small in blowing snow, the driver leaning into the wind. On \"conditions\" frost crawls across the windshield; on \"Alaska\" FOR ENGINE RELIABILITY sets in the sky.",
     "Why they asked: reliability in the cold, which the voice does not say.",
     "frost", "crawls across the windshield", "conditions", 26.18,
     "crane down", "The camera comes down into the weather the line names.",
     "The cold yard cuts to EPA's page where the limit is set.", "extreme conditions",
     props=[lab("truck", "extreme conditions"), lab("relitag", "like Alaska", "FOR ENGINE RELIABILITY", 27.05)],
     chars=[ch("commenters", "extreme", "leans into the wind toward the truck", 25.74, COMM_OBJ, COMM_OBS, "E1",
               "He is the same driver from the first shot, seen again in the open yard.")])
# ---------------- line 6 ----------------
shot(5, "s6-a", 28.55, 30.55, "medium", "medium",
     "Shows EPA answering by setting the limit at 200, stamped under the rule's title.",
     "The FINAL RULE page, its title clear at the top. An official's dark sleeve brings a stamp in from the right at the stamp's own height; on \"set\" it presses and lifts away, leaving UPPER LIMIT 200 mg/hp-hr NOx in amber. On \"standard\" SAME LEVEL AS FOR MY 2026 AND EARLIER sets below.",
     "That 200 is the upper limit and the same level as the standard for MY 2026 and earlier engines.",
     "EPA official", "stamps UPPER LIMIT 200 on the rule page", "set", 29.03,
     "hold", "The frame holds so the stamp is the only move.",
     "The stamped 200 carries into the 200 line over the engines.", "EPA set it",
     props=[lab("stamp", "set it", "UPPER LIMIT 200 mg/hp-hr NOx"), lab("level", "today's standard", "SAME LEVEL AS FOR MY 2026 AND EARLIER", 30.07)],
     chars=[ch("epa", "set", "presses the stamp onto the page", 29.03, EPA_OBJ, EPA_OBS, "E3",
               "The official's sleeve enters with the stamp, the act that answers the comments.")],
     sound=[snd("stamp", "stamp thud as UPPER LIMIT 200 lands", 29.03, "The decision lands as a physical stamp.")])
shot(5, "s6-b", 30.55, 32.30, "close", "close",
     "Shows why: every engine makers certify already sits under the 200 line.",
     "Five steel engine plates under an amber line marked 200 mg/hp-hr NOx. On \"certify\" a bar rises on each plate, every one stopping under the line; then ALL UNDER THE LINE sets above. NOT REAL ENGINE DATA in small type.",
     "That the reason is the engines makers already certify, drawn as an illustration.",
     "engine bars", "rise and stop under the 200 line", "certify", 31.83,
     "truck", "The camera tracks along the plates as the bars rise.",
     "The 200 line carries back out to the truck in the yard.", "makers already certify",
     props=[lab("plates", "makers", "NOT REAL ENGINE DATA"), lab("line200", "certify", "200 mg/hp-hr NOx"),
            lab("under", "certify", "ALL UNDER THE LINE", 32.08)])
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
     hold="payoff hold: the limit over the idling truck holds still from 32.7 s to 35.25 s, then settles into frame 0.")

ACCENT = [("derates", 3.33), ("Super", 7.77), ("edited", 13.84), ("decide", 19.71), ("looser", 23.43), ("set", 29.03)]
