"""Round 2 scene_plan.json for 2026-12-23-velocity-1 from the locked voice timing.
Keeps plan.music (and the snapped cut times, when KEEP_CUTS=1) from an existing round 2 plan."""
import json, os
from pathlib import Path
E = "2026-12-23-velocity-1"
ROOT = Path("/home/user/velocity-worktree")
OUT = ROOT / "out/velocity" / E
T = json.loads((ROOT / "out" / E / "room/voice_timing.json").read_text())
W = T["words"]
LINES = T["lines"]
N = json.loads((OUT / "narration.json").read_text())


def wt(line, word, occ=1):
    n = 0
    for w in W:
        if w["line"] == line and w["norm"] == word.lower().replace("'", ""):
            n += 1
            if n == occ:
                return round(w["start_s"], 3)
    raise SystemExit(f"no word {word} in line {line}")


AMB = lambda at, what="room tone": {"type": "ambience", "what": what, "at_s": at, "why": "a quiet room tone keeps the place alive under the voice"}


def sfx(kind, what, at, why):
    return {"type": "sfx", "kind": kind, "what": what, "at_s": at, "why": why, "gain_db": -27}


def ch(cid, words, verb, line, word, ent, obj, obs, why=None):
    c = {"cast_id": cid, "acts_on_words": words, "verb": verb, "peak_s": wt(line, word),
         "objective": obj, "obstacle": obs, "entrance": ent}
    if why:
        c["entrance_why"] = why
    return c


ART_OBJ = "get her hand painted card entered for the governor's 2027 holiday card"
ART_OBS = "the clock to the close on December 31st, which a mailed entry's postmark must beat, and guidelines that ask the art to speak to Alaskan culture and values"
OFF_OBJ = "pick the one card that goes out to thousands of recipients"
OFF_OBS = "a heap of entries from statewide entrants, and only one of them can be the pick"
E1_ART = "her hand is already at work when we cut in, mid task"

S = []


def shot(line, sid, start, end, **k):
    S.append((line, sid, start, end, k))


# ---- line 1: the date, who, the stake, the card
shot(0, "s1a", 0.00, 3.30, scene="desk", framing="overhead", angle="overhead",
     purpose="Open on the deadline and the stake together, the 31 on the calendar and an AI print on the artist's card",
     sees="Overhead on a painter's desk, the calendar already reads DECEMBER 31 beside a half painted card with a glossy AI IMAGE print lying across it; her brush rings the 31 in red on 31st, then sweeps the AI print off the card on without",
     adds="the deadline is a red ring on a calendar and the artist herself pushes the machine made print away from her hand painted card",
     action=("the brush", "rings the 31 in red paint", 0, "31st"),
     chars=[("reader", "without", "sweeps the AI image print off her card", 0, "without", "E1", ART_OBJ, ART_OBS, "already at her desk, brush in hand, when the film opens")],
     props=[{"id": "cal", "carries_words": "December 31st", "text_on_screen": "DECEMBER 31"},
            {"id": "ai_print", "carries_words": "without AI art", "text_on_screen": "AI IMAGE"}],
     camera={"angle": "overhead", "move": "slow creep in", "motivated_by": "the red ring pulls the eye down to the date", "easing": "decel"},
     carry="her hand's sweep to the right carries into the same hand reaching up to the entry notice", transition="cut on the hand's move",
     sound=[sfx("paper", "print swept across the desk", wt(0, "without"), "the AI print scraping off the card is the hook made physical")],
     cap="DECEMBER 31", hold="hold the desk while the ring and the sweep land, so the date and the AI print both read")
shot(0, "s1b", 3.30, 4.90, scene="notice", framing="medium close", angle="medium",
     purpose="Show the last day as the competition notice itself, the artist's finger on its close date",
     sees="The competition notice pinned to her corkboard reads OPENS DEC 22, CLOSES DEC 31, THE 2027 CARD; her finger lands on CLOSES DEC 31 as a yellow marker lights the row on last, and a green tick lands beside THE 2027 CARD on enter",
     adds="the competition opened on December 22nd, so the window is nine days, and the close date is printed on the notice",
     action=("the artist's finger", "lands on CLOSES DEC 31", 0, "last"),
     chars=[("reader", "last day", "taps the close date on the notice", 0, "last", "E1", ART_OBJ, ART_OBS, "her hand is already reaching for the notice as we cut in")],
     props=[{"id": "entry", "carries_words": "last day to enter", "text_on_screen": "CLOSES DEC 31"}],
     camera={"angle": "medium", "move": "slow creep in", "motivated_by": "the finger's tap leads the eye to the row", "easing": "standard"},
     carry="the finger on THE 2027 CARD carries into the brush lettering 2027 on the card", transition="cut on the named card",
     sound=[AMB(3.30)], cap="LAST DAY")
shot(0, "s1c", 4.90, 8.20, scene="card", framing="extreme close", angle="close",
     purpose="Put the prize in view, the card face itself, lettered with its year on the word",
     sees="Close on the card face, her brush letters 2027 in red under painted mountains on 2027, then dabs a holly sprig on holiday",
     adds="what the art becomes, the face of the governor's card, lettered by hand",
     action=("the brush", "letters 2027 on the card", 0, "2027"),
     chars=[("reader", "2027", "letters 2027 on her card", 0, "2027", "E1", ART_OBJ, ART_OBS, E1_ART)],
     props=[{"id": "card", "carries_words": "2027 holiday card", "text_on_screen": "2027"}],
     camera={"angle": "close", "move": "push in", "motivated_by": "the brush stroke draws the camera onto the lettering", "easing": "standard"},
     carry="the card's rectangle matches the AI print dropping into the entries tray", transition="shape match cut, card to print",
     sound=[AMB(4.90)], cap="THE 2027 CARD", hold="hold on the lettering so the year reads")
# ---- line 2: therefore, AI art is not a valid entry
shot(1, "s2a", 8.20, 9.75, scene="tray", framing="medium", angle="medium",
     purpose="Show AI art arriving like any other entry, dropped into the tray among painted cards",
     sees="A wooden ENTRIES tray full of hand painted cards; a glossy AI IMAGE print drops into it on sent and bounces",
     adds="the AI print gets in the tray on time, beside cards painted by hand",
     action=("the AI image print", "drops into the entries tray", 1, "sent"),
     chars=[], props=[{"id": "tray", "carries_words": "sent in on time", "text_on_screen": "ENTRIES"}],
     camera={"angle": "medium", "move": "slow creep in", "motivated_by": "the falling print pulls the eye into the tray", "easing": "standard"},
     carry="the print that just landed is cut in on, same print, closer", transition="cut in on the print",
     sound=[AMB(8.20)], cap="SENT IN ON TIME")
shot(1, "s2b", 9.75, 13.56, scene="tray", framing="insert", angle="insert",
     purpose="Answer the hook, the AI print is stamped NOT A VALID ENTRY on its word",
     sees="Close on the glossy print, an ON TIME sticker lands on time, the rule AI art is prohibited lights under it on considered, and a red NOT A VALID ENTRY stamp slams on valid as the print greys out",
     adds="the rule's own words, AI art is prohibited, and the print greying out under the stamp",
     action=("the red stamp", "slams onto the AI print", 1, "valid"),
     chars=[], props=[{"id": "sticker", "carries_words": "on time", "text_on_screen": "ON TIME", "at_s": wt(1, "time")},
                      {"id": "rule", "carries_words": "will not be considered", "text_on_screen": "AI art is prohibited", "at_s": wt(1, "considered")},
                      {"id": "stamp", "carries_words": "valid entry", "text_on_screen": "NOT A VALID ENTRY"}],
     camera={"angle": "insert", "move": "slow creep in", "motivated_by": "the stamp lands in frame centre", "easing": "standard"},
     carry="the rule turns to the guidelines, the named topic turn on yet", transition="cut on the turn word yet",
     sound=[sfx("stamp", "rubber stamp slam", wt(1, "valid"), "the rejection lands as a physical stamp")],
     cap="NOT A VALID ENTRY", hold="hold on the stamped print so the rule and the stamp both read")
# ---- line 3: but the guidelines ask for more
shot(2, "s3a", 13.56, 15.40, scene="notice", framing="medium close", angle="medium",
     purpose="Turn to what the guidelines ask of human art, pinned up by the artist herself",
     sees="On her corkboard the artist's hand pins a GUIDELINES sheet as it unfolds on guidelines; the rows Alaskan culture and values light yellow on ask",
     adds="the guideline is written down, art should speak to Alaskan culture and values, a bar beyond being made by hand",
     action=("the artist's hand", "pins the guidelines sheet", 2, "guidelines"),
     chars=[("reader", "guidelines", "pins the guidelines sheet to her board", 2, "guidelines", "E1", ART_OBJ, ART_OBS, "her hand is already carrying the sheet to the board as we cut in")],
     props=[{"id": "guide", "carries_words": "the guidelines ask", "text_on_screen": "GUIDELINES"}],
     camera={"angle": "medium", "move": "slow creep in", "motivated_by": "the unfolding sheet", "easing": "standard"},
     carry="her hand leaving the sheet carries into her brush on the card, match on action", transition="cut on the hand's move",
     sound=[AMB(13.56)], cap="THE GUIDELINES")
shot(2, "s3b", 15.40, 19.85, scene="card", framing="extreme close", angle="close",
     purpose="Show the protagonist making the art speak to Alaska, stroke by stroke",
     sees="Close on her card, the brush sweeps a green aurora across the sky on culture, dabs a row of spruce on values, then dots the gold Big Dipper and North Star of Alaska's flag on Alaska",
     adds="the aurora, the spruce and the flag's eight gold stars, the art itself carrying the place",
     action=("the brush", "sweeps an aurora across the card", 2, "culture"),
     chars=[("reader", "culture", "sweeps an aurora across her card", 2, "culture", "E1", ART_OBJ, ART_OBS, E1_ART)],
     props=[{"id": "card", "carries_words": "culture and values of Alaska"}],
     camera={"angle": "close", "move": "track", "motivated_by": "the brush stroke moves across the sky", "easing": "standard"},
     carry="the finished card carries into the envelope it goes into", transition="cut on the finished card",
     sound=[AMB(15.40)], cap="CULTURE AND VALUES", hold="hold on the brush at work while the line is read")
# ---- line 4: still, the postmark has to beat the close
shot(3, "s4a", 19.85, 22.35, scene="mail", framing="insert", angle="insert",
     purpose="Turn the deadline into the mail, the card goes in an envelope and is postmarked",
     sees="The painted card slides into an envelope addressed P.O. BOX 110001, the flap closes, and a big red postmark reading POSTMARKED DEC 31 thumps on postmarked",
     adds="the address on the envelope and the date inside the postmark ring",
     action=("the postmark", "thumps onto the envelope", 3, "postmarked"),
     chars=[], props=[{"id": "env", "carries_words": "postmarked", "text_on_screen": "POSTMARKED DEC 31"},
                      {"id": "addr", "carries_words": "by mail", "text_on_screen": "P.O. BOX 110001"}],
     camera={"angle": "insert", "move": "slow creep in", "motivated_by": "the postmark lands in frame centre", "easing": "standard"},
     carry="the round postmark ring matches the round clock face", transition="match cut on the round postmark",
     sound=[sfx("stamp", "postmark thump", wt(3, "postmarked"), "the postmark is the rule made physical")],
     cap="POSTMARKED")
shot(3, "s4b", 22.35, 24.05, scene="mail", framing="extreme close", angle="close",
     purpose="Make the close exact, the clock's minute hand locks at 11:59 and the date flips to DEC 31",
     sees="A round wall clock at night, the minute hand locks at 11:59 and the 11:59 P.M. readout lights on close, then the DEC 31 plate flips on December",
     adds="the exact minute of the close, 11:59 P.M., which the line does not say",
     action=("the minute hand", "locks at 11:59", 3, "close"),
     chars=[], props=[{"id": "clock", "carries_words": "the close", "text_on_screen": "11:59 P.M."},
                      {"id": "date", "carries_words": "December 31st", "text_on_screen": "DEC 31", "at_s": wt(3, "december")}],
     camera={"angle": "close", "move": "slow creep in", "motivated_by": "the minute hand's last step", "easing": "standard"},
     carry="the clock's last minute pushes into her hand rushing the envelope to the mailbox", transition="cut on the clock's lock",
     sound=[AMB(22.35)], cap="BEFORE THE CLOSE")
shot(3, "s4c", 24.05, 25.90, scene="mail", framing="medium close", angle="medium",
     purpose="Show the artist beating the clock, her envelope goes into the mailbox on mail",
     sees="A blue MAIL box in falling snow; her hand pushes the postmarked envelope up into the slot on mail and the slot flap swings, then settles through the pause",
     adds="the entry leaving her hands at a snowy street box, in the dark before the close",
     action=("the artist's hand", "pushes the envelope into the slot", 3, "mail"),
     chars=[("reader", "mail", "pushes her envelope into the mailbox slot", 3, "mail", "E1", ART_OBJ, ART_OBS, "her hand is already lifting the envelope to the slot as we cut in")],
     props=[{"id": "box", "carries_words": "goes by mail", "text_on_screen": "MAIL"}],
     camera={"angle": "medium", "move": "slow creep in", "motivated_by": "the envelope's push into the slot", "easing": "standard"},
     carry="the envelope dropping into the box matches the heap of entries it lands among", transition="J cut, the heap opens under the word just",
     sound=[sfx("paper", "envelope into the mailbox slot", wt(3, "mail"), "the entry is gone, a paper slip into the box")],
     cap="BY MAIL")
# ---- line 5: but one entry, the governor's pick, goes to thousands
shot(4, "s5a", 25.90, 29.60, scene="pick", framing="wide", angle="wide",
     purpose="Reveal the governor's office choosing one card from a heap of statewide entries",
     sees="Close on a table heaped with entry cards, the camera pulls back and over to the governor's office official on governor's; he lifts one card on pick as the Alaska outline draws on the wall on statewide",
     adds="the heap of entries from across the state and the single card lifted out of it",
     action=("the official", "lifts one card from the heap", 4, "pick"),
     chars=[("official", "pick", "lifts one entry from the heap", 4, "pick", "E2", OFF_OBJ, OFF_OBS, "camera reveal from the heap of entries to the official on the word governor's")],
     props=[{"id": "heap", "carries_words": "statewide entrants"}, {"id": "map", "carries_words": "statewide"}],
     camera={"angle": "wide", "move": "reveal", "motivated_by": "the word governor's names the man the heap is waiting on", "easing": "standard", "peak_s": wt(4, "governors")},
     carry="the one lifted card carries back to the painted card on her desk", transition="cut on the lifted card",
     sound=[AMB(25.90)], cap="THE GOVERNOR'S PICK")
shot(4, "s5b", 29.60, 32.93, scene="desk", framing="overhead", angle="overhead",
     purpose="Pay off with one card multiplying into envelopes that fly off to thousands, then the desk of frame 0",
     sees="Overhead on her desk, envelopes stream off the painted card on thousands and fly out of frame, then her brush drifts back to hover over the ringed 31 beside the AI IMAGE print, the desk of the first frame",
     adds="the reach of one card, many envelopes, and the desk returning to where it began",
     action=("the envelopes", "stream off the card", 4, "thousands"),
     chars=[], props=[{"id": "card", "carries_words": "thousands of recipients"}, {"id": "cal", "carries_words": "recipients"}],
     camera={"angle": "overhead", "move": "hold", "motivated_by": "the payoff holds still for the stream", "easing": "standard"},
     carry="the desk, the card, the AI print and the 31 page return to the opening frame", transition="loop to frame 0",
     sound=[sfx("chime", "soft chime as the envelopes fly", wt(4, "thousands"), "the payoff lands with a chime")],
     cap="TO THOUSANDS", hold="payoff hold on the desk, 2.7 s with no camera move, the brush drifting back to the 31 as in frame 0")

ACCENT = ["31st", "valid", "culture", "postmarked", "thousands"]
B = json.loads((OUT / "build/beats_r2.json").read_text())["beats"]

TAIL = 1.42
LENGTH = round(T["length_s"] + TAIL, 2)
old = {}
pp = OUT / "scene_plan.json"
if pp.exists():
    old = json.loads(pp.read_text())
keep = {}
if os.environ.get("KEEP_CUTS") and old:
    for b in old["beats"]:
        for l in b["lines"]:
            for s in l["shots"]:
                keep[s["shot_id"]] = (s["start_s"], s["duration_s"])

beats = []
for bi, bd in enumerate(B):
    ln = LINES[bi]
    shots = []
    for (li, sid, a, b, k) in S:
        if li != bi:
            continue
        who, verb, al, aw = k["action"]
        start, dur = keep.get(sid, (a, round(b - a, 3)))
        sh = {"shot_id": sid, "start_s": start, "duration_s": dur, "purpose": k["purpose"],
              "what_the_viewer_sees": k["sees"], "what_it_adds_beyond_the_words": k["adds"],
              "action": {"who": who, "verb": verb, "peak_s": wt(al, aw), "peak_word": aw},
              "characters": [ch(*c) for c in k["chars"]], "props_and_labels": k["props"],
              "camera": k["camera"], "carry_into_next_cut": k["carry"], "transition": k["transition"],
              "sound": k["sound"], "caption_chunk": k["cap"], "framing": k["framing"], "scene": k["scene"]}
        if "hold" in k:
            sh["hold"] = k["hold"]
        if sid == "s5b":
            sh["duration_s"] = round(LENGTH - sh["start_s"], 3)
        shots.append(sh)
    aw = ACCENT[bi]
    beats.append({"beat_id": f"b{bi+1}", "summary": bd["summary"], "link_to_next": bd.get("link_to_next") or "END",
                  "lines": [{"line_id": f"l{bi+1}", "text": ln["text"], "start_s": ln["start_s"], "end_s": ln["end_s"],
                             "accent_word": aw, "accent_word_s": wt(bi, aw), "claim_ids": N["claim_ids"][bi], "shots": shots}]})

plan = {"film_id": E, "edition": E, "fps": 30,
        "proposition": "Alaska artists have until December 31st to enter the governor's 2027 holiday card, and AI art will not be considered a valid entry.",
        "payoff_frame": "Envelopes stream off the hand painted card on her desk toward thousands of recipients, then the brush drifts back to the ringed 31 beside the AI IMAGE print, the desk of frame 0.",
        "hook_question": "Can AI art end up on the governor's 2027 holiday card?",
        "hook_answered_at_s": wt(1, "valid"),
        "voice": {"sha256": T["voice_sha256"], "timing": "out/" + E + "/room/voice_timing.json", "lead_s": T["lead_s"], "gap_s": T["gap_s"]},
        "stake": {"words": "December 31st", "on_screen_s": wt(0, "31st"), "shot_id": "s1a"},
        "protagonist": {"cast_id": "reader", "named_in_line": "l1", "objective": ART_OBJ, "obstacle": ART_OBS},
        "cast": [{"cast_id": "reader", "role": "an Alaska artist painting her entry by hand, seen as her hand and brush", "named_in_line": "l1", "named_words": "artists"},
                 {"cast_id": "official", "role": "the governor's office that runs the competition, no real likeness", "named_in_line": "l1", "named_words": "governor's"}],
        "beats": beats,
        "music": old.get("music") or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": False},
        "ending": {"last_line_id": "l5", "loops_to_frame_0": "the last frame settles on the same desk as frame 0, the painted card, the AI IMAGE print, the DECEMBER 31 calendar and the brush hovering over the 31"},
        "length_s": LENGTH,
        "key_idea_metaphors": {
            "key_idea": "AI art can't be an entry for the governor's card",
            "candidates": ["a red NOT A VALID ENTRY stamp slamming onto a glossy AI IMAGE print",
                           "an AI print bounced back out of the entries tray",
                           "the artist's brush sweeping an AI print off her own card"],
            "chosen": "a red NOT A VALID ENTRY stamp slamming onto a glossy AI IMAGE print",
            "reason": "the stamp says the rule's own words on the word valid and answers the hook in one physical act; the sweep opens the film as its setup, and the bounce was cut as a slapstick repeat of the stamp"},
        "notes": "Weighed three pictures for the one key idea (AI art is not a valid entry): the stamp, the tray bounce and the brush sweep; chose the stamp. Illustration, no real likeness of the governor or any artist; the AI print is drawn as an obvious illustration."}
pp.write_text(json.dumps(plan, indent=1) + "\n")
print("plan written", sum(len(l["shots"]) for b in beats for l in b["lines"]), "shots, length", LENGTH)
