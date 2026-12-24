"""Builds scene_plan.json for 2026-12-23-velocity-1 from the locked voice timing.
Keeps plan.music (and the snapped cut times, when KEEP_CUTS=1) from an existing plan."""
import json, os
from pathlib import Path
E = "2026-12-23-velocity-1"
ROOT = Path("/home/user/velocity-worktree")
OUT = ROOT / "out/velocity" / E
T = json.loads((ROOT / "out" / E / "room/voice_timing.json").read_text())
W = T["words"]
LINES = T["lines"]


def wt(line, word, occ=1):
    n = 0
    for w in W:
        if w["line"] == line and w["norm"] == word.lower():
            n += 1
            if n == occ:
                return round(w["start_s"], 3)
    raise SystemExit(f"no word {word} in line {line}")


AMB = lambda at, why="a quiet room tone keeps the studio alive under the voice": {"type": "ambience", "what": "room tone", "at_s": at, "why": why}


def sfx(kind, what, at, why):
    return {"type": "sfx", "kind": kind, "what": what, "at_s": at, "why": why, "gain_db": -27}


def ch(cid, words, verb, line, word, ent, obj, obs, why=None, occ=1):
    c = {"cast_id": cid, "acts_on_words": words, "verb": verb, "peak_s": wt(line, word, occ),
         "objective": obj, "obstacle": obs, "entrance": ent}
    if why:
        c["entrance_why"] = why
    return c


ART_OBJ = "get a hand made card entered before December 31st closes"
ART_OBS = "AI art is barred and a mailed entry must beat the close"
OFF_OBJ = "pick one Alaska artist's art for the 2027 holiday card"
OFF_OBS = "only valid, human made entries can be considered"

S = []


def shot(line, sid, start, end, **k):
    S.append((line, sid, start, end, k))


# ---- line 1: the last day, who, what
shot(0, "s1a", 0.00, 2.30, scene="card", framing="overhead", angle="overhead",
     purpose="Open on the deadline as a physical last calendar page beside a card being painted",
     sees="Overhead on a dark desk, a hand paints a half finished card of mountains while the last blank calendar page tears away to reveal 31",
     adds="the card is hand painted with a real brush, the calendar is down to its final page",
     action=("the calendar page", "tears away to show 31", 0, "31st"),
     chars=[], props=[{"id": "cal", "carries_words": "December 31st", "text_on_screen": "31"},
                      {"id": "card", "carries_words": "last day"}],
     camera={"angle": "overhead", "move": "slow creep in", "motivated_by": "the torn page pulls the eye down to the date", "easing": "decel"},
     carry="the painted card carries into the artist at the easel", transition="cut",
     sound=[sfx("paper", "calendar page tear", wt(0, "31st"), "the last page tearing off is the deadline made tactile")],
     cap="THE LAST PAGE")
shot(0, "s1b", 2.30, 3.85, scene="studio", framing="medium wide", angle="wide",
     purpose="Show who the deadline touches, an Alaska artist reaching for the entry notice",
     sees="An artist at an easel reaches up to a notice headed Governor's Holiday Card, Entry, as the voice says artists",
     adds="the entry is a public notice anyone in the state can answer",
     action=("the artist", "reaches for the entry notice", 0, "artists"),
     chars=[("reader", "artists", "reaches for the entry notice", 0, "artists", "E3", ART_OBJ, ART_OBS, "already at the easel, mid task, when we cut in")],
     props=[{"id": "entry", "carries_words": "can enter"}],
     camera={"angle": "wide", "move": "hold", "motivated_by": "the artist's reach leads the eye to the notice", "easing": "standard"},
     carry="the reach carries into the close card face", transition="cut on the reach",
     sound=[AMB(2.30)], cap="OPENED DECEMBER 22ND")
shot(0, "s1c", 3.85, 7.16, scene="card", framing="extreme close", angle="close",
     purpose="Put the prize in view, the card face itself, lettered with its year on the word",
     sees="Close on the card face, the brush letters 2027 under painted mountains as the voice says 2027, then a holly sprig is dabbed in on holiday",
     adds="what the art becomes, the face of the governor's card, hand lettered",
     action=("the brush", "letters 2027 on the card", 0, "2027"),
     chars=[], props=[{"id": "card", "carries_words": "holiday card", "text_on_screen": "2027"}],
     camera={"angle": "close", "move": "push in", "motivated_by": "the brush stroke draws the camera onto the lettering", "easing": "standard"},
     carry="the lettered card carries into the rules notice", transition="cut",
     sound=[AMB(3.85)], cap="THE GOVERNOR'S CARD", hold="hold on the lettering so the year reads")
# ---- line 2: but no AI art
shot(1, "s2a", 7.16, 8.30, scene="rules", framing="medium close", angle="wide",
     purpose="Turn to the governor's office, which points to the competition rules",
     sees="An official of the governor's office points at a rules notice headed Holiday Card Rules as the voice says rules",
     adds="the rules are the office's first annual competition notice",
     action=("the official", "points at the rules notice", 1, "rules"),
     chars=[("official", "rules", "points at the rules notice", 1, "rules", "E3", OFF_OBJ, OFF_OBS, "already beside the notice when we cut in")],
     props=[{"id": "rules", "carries_words": "the rules"}],
     camera={"angle": "wide", "move": "hold", "motivated_by": "the official's point carries the eye", "easing": "standard"},
     carry="the pointed row carries into the close up", transition="cut in on the pointed row",
     sound=[AMB(7.16)], cap="FIRST ANNUAL RULES")
shot(1, "s2b", 8.30, 9.90, scene="rules", framing="medium close", angle="close",
     purpose="Answer the hook, the rule against AI art lights up on prohibited",
     sees="Close on the rules notice, the row AI art is prohibited lights red on prohibited",
     adds="the rule is written in the notice, beside the open date and file types",
     action=("the rules notice", "lights its AI art row", 1, "prohibited"),
     chars=[], props=[{"id": "rules", "carries_words": "AI art is prohibited"}],
     camera={"angle": "close", "move": "push in", "motivated_by": "the lit row pulls the camera", "easing": "standard"},
     carry="the red row carries into the rejected print", transition="cut",
     sound=[AMB(8.30)], cap="IN THE RULES")
shot(1, "s2c", 9.90, 12.21, scene="card", framing="insert", angle="insert",
     purpose="Show what the rule turns away, a generated image stamped invalid on its word",
     sees="A glossy, too perfect generated sunset print shimmers until a red NOT A VALID ENTRY stamp slams onto it on valid and it greys out",
     adds="what a rejected AI picture looks like, slick and machine smooth, set apart from the painted card",
     action=("the red stamp", "slams onto the generated print", 1, "valid"),
     chars=[], props=[{"id": "ai_print", "carries_words": "valid entry", "text_on_screen": "NOT A VALID ENTRY"}],
     camera={"angle": "insert", "move": "hold", "motivated_by": "the stamp lands in frame centre", "easing": "standard"},
     carry="the grey print hands back to the painted card", transition="cut",
     sound=[sfx("stamp", "rubber stamp slam", wt(1, "valid"), "the rejection lands as a physical stamp")],
     cap="NOT A VALID ENTRY")
# ---- line 3: so the art speaks for Alaska
shot(2, "s3a", 12.21, 14.35, scene="guide", framing="medium wide", angle="medium",
     purpose="Bring the artist back to the guidelines that say what the art should carry",
     sees="The artist turns to a guidelines notice and points at its rows as the voice says guidelines",
     adds="the guidelines sit on their own sheet beside the card, with the file types listed",
     action=("the artist", "points at the guidelines", 2, "guidelines"),
     chars=[("reader", "guidelines", "points at the guidelines", 2, "guidelines", "E3", ART_OBJ, ART_OBS, "already working at the studio wall")],
     props=[{"id": "guide", "carries_words": "the guidelines"}],
     camera={"angle": "medium", "move": "truck", "motivated_by": "the artist's turn to the sheet", "easing": "standard"},
     carry="the lit guideline carries into the painted card", transition="cut on the point",
     sound=[AMB(12.21)], cap="THE GUIDELINES")
shot(2, "s3b", 14.35, 17.34, scene="card", framing="extreme close", angle="close",
     purpose="Show the protagonist making the art speak to Alaska, stroke by stroke",
     sees="Close on the card, the brush sweeps a green aurora across the sky on culture, then dabs a row of spruce on values",
     adds="the aurora and spruce, the art itself carrying the place",
     action=("the brush", "sweeps an aurora across the card", 2, "culture"),
     chars=[], props=[{"id": "card", "carries_words": "Alaskan culture and values"}],
     camera={"angle": "close", "move": "track", "motivated_by": "the brush stroke moves across the sky", "easing": "standard"},
     carry="the finished card carries into the envelope", transition="cut",
     sound=[AMB(14.35)], cap="HAND PAINTED", hold="hold on the brush at work while the line is read")
# ---- line 4: still, the mail clock
shot(3, "s4a", 17.34, 18.95, scene="card", framing="insert", angle="insert",
     purpose="Turn the deadline into the mail, the card goes in an envelope and is postmarked",
     sees="The painted card slides into an envelope addressed P.O. Box 110001 and a postmark ring thumps on as the voice says postmarked",
     adds="the address on the envelope and the postmark itself",
     action=("the postmark", "thumps onto the envelope", 3, "postmarked"),
     chars=[], props=[{"id": "env", "carries_words": "mailed entries", "text_on_screen": "P.O. BOX 110001"}],
     camera={"angle": "insert", "move": "hold", "motivated_by": "the postmark lands in frame centre", "easing": "standard"},
     carry="the postmark ring carries into the clock face", transition="match cut on the round postmark",
     sound=[sfx("stamp", "postmark thump", wt(3, "postmarked"), "the postmark is the rule made physical")],
     cap="BY MAIL")
shot(3, "s4b", 18.95, 22.45, scene="card", framing="extreme close", angle="close",
     purpose="Make the close exact, the clock's minute hand lands on 11:59",
     sees="A round wall clock, its second hand ticking and the minute hand climbing, locks at 11:59 on nine and the 11:59 P.M. readout lights",
     adds="the exact minute as a reading on a clock face, and the night setting",
     action=("the minute hand", "locks at 11:59", 3, "nine"),
     chars=[], props=[{"id": "clock", "carries_words": "eleven fifty nine p.m.", "text_on_screen": "11:59 P.M.", "at_s": wt(3, "p.m")}],
     camera={"angle": "close", "move": "slow creep in", "motivated_by": "the minute hand's climb", "easing": "standard"},
     carry="the clock's night carries back to the desk", transition="cut",
     sound=[sfx("tick", "clock tick as the hand locks", wt(3, "nine"), "the last minute lands with a click")],
     cap="CLOSES 11:59 P.M.", hold="hold on the clock while the time is read")
shot(3, "s4c", 22.45, 23.60, scene="card", framing="overhead", angle="overhead",
     purpose="Bring the sealed entry home to the desk beside the last calendar page",
     sees="Back overhead on the desk, the postmarked envelope drops beside the painted card under the 31 page on December",
     adds="the entry and the deadline in one frame, the envelope sealed in time",
     action=("the postmarked envelope", "drops onto the desk", 3, "December"),
     chars=[], props=[{"id": "env", "carries_words": "December 31st"}],
     camera={"angle": "overhead", "move": "hold", "motivated_by": "the envelope's drop", "easing": "standard"},
     carry="the desk hands over to the governor's map", transition="cut",
     sound=[AMB(22.45)], cap="BEFORE THE CLOSE")
# ---- line 5: so the governor picks, thousands receive
shot(4, "s5a", 23.60, 27.18, scene="pick", framing="medium wide", angle="wide",
     purpose="Hand the choice to the governor's office, which draws in the whole state's entries",
     sees="The official presents a map as the voice says select, and the outline of Alaska draws itself on statewide",
     adds="the choice spans the whole state, drawn as Alaska's coastline",
     action=("the official", "presents the map of Alaska", 4, "select"),
     chars=[("official", "select", "presents the map of Alaska", 4, "select", "E2", OFF_OBJ, OFF_OBS, "walks in to the map from the rules wall")],
     props=[{"id": "map", "carries_words": "statewide entrants"}],
     camera={"angle": "wide", "move": "truck", "motivated_by": "the official's walk to the map", "easing": "standard"},
     carry="the map hands back to the card on the desk", transition="J cut under the voice",
     sound=[AMB(23.60)], cap="STATEWIDE ENTRANTS")
shot(4, "s5b", 27.18, 29.88, scene="card", framing="overhead", angle="overhead",
     purpose="Pay off with the card multiplying into envelopes that fly off to thousands, then settle",
     sees="Overhead on the desk, envelopes stream off the painted card and out of frame on thousands, leaving the card and the 31 page as at the start",
     adds="the reach of one card, many envelopes, and the desk returning to where it began",
     action=("the envelopes", "stream off the card", 4, "thousands"),
     chars=[], props=[{"id": "card", "carries_words": "thousands of recipients"}],
     camera={"angle": "overhead", "move": "hold", "motivated_by": "the payoff holds still for the stream", "easing": "standard"},
     carry="the desk, card and 31 page return to the opening frame", transition="cut",
     sound=[sfx("chime", "soft chime as the envelopes fly", wt(4, "thousands"), "the payoff lands with a chime")],
     cap="SENT TO THOUSANDS", hold="payoff hold on the desk, 4 s with no camera move, the envelopes gone and the desk back to frame 0")

ACCENT = [("31st", 1), ("prohibited", 1), ("culture", 1), ("postmarked", 1), ("thousands", 1)]
LINE_CLAIMS = [["V05", "V10", "V09", "V01"], ["V03"], ["V12"], ["V07", "V06", "V05"], ["V10", "V08"]]
BEATS = [("b1", "December 31st is the last day for Alaska artists to enter the governor's 2027 holiday card art.", "BUT"),
         ("b2", "The rules prohibit AI art and will not count it as a valid entry.", "THEREFORE"),
         ("b3", "The guidelines ask that the art speak to Alaskan culture and values.", "BUT"),
         ("b4", "Mailed entries must be postmarked before the close at the last minute of December 31st.", "THEREFORE"),
         ("b5", "The governor picks a winner from statewide entrants for a card sent to thousands.", "END")]

TAIL = 1.42  # deck_reel wants the last line done 1.3 s before the film ends; L1 allows 2.0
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
for bi, (bid, summ, link) in enumerate(BEATS):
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
    aw, occ = ACCENT[bi]
    beats.append({"beat_id": bid, "summary": summ, "link_to_next": link,
                  "lines": [{"line_id": f"l{bi+1}", "text": ln["text"], "start_s": ln["start_s"], "end_s": ln["end_s"],
                             "accent_word": aw, "accent_word_s": wt(bi, aw, occ), "claim_ids": LINE_CLAIMS[bi], "shots": shots}]})

plan = {"film_id": E, "edition": E, "fps": 30,
        "proposition": "Alaska artists have until the last minute of December 31st to enter art for the governor's 2027 holiday card, and AI art is not a valid entry.",
        "payoff_frame": "Envelopes stream off the hand painted card on the desk toward thousands of recipients, then the desk settles back to the card and the 31 page, held.",
        "hook_question": "Can AI art end up on the governor's 2027 holiday card?",
        "hook_answered_at_s": wt(1, "prohibited"),
        "voice": {"sha256": T["voice_sha256"], "timing": "out/" + E + "/room/voice_timing.json", "lead_s": T["lead_s"], "gap_s": T["gap_s"]},
        "stake": {"words": "last day", "on_screen_s": wt(0, "last"), "shot_id": "s1a"},
        "protagonist": {"cast_id": "reader", "named_in_line": "l1", "objective": ART_OBJ, "obstacle": ART_OBS},
        "cast": [{"cast_id": "reader", "role": "an Alaska artist making a hand painted entry", "named_in_line": "l1", "named_words": "artists"},
                 {"cast_id": "official", "role": "the governor's office that runs the competition, no real likeness", "named_in_line": "l1", "named_words": "governor's"}],
        "beats": beats,
        "music": old.get("music") or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": False},
        "ending": {"last_line_id": "l5", "loops_to_frame_0": "the last frame settles on the same desk, painted card and 31 calendar page as frame 0"},
        "length_s": LENGTH,
        "key_idea_metaphors": {"candidates": ["the last calendar page tearing away", "a red stamp on a glossy generated print", "a postmark racing a clock at 11:59"],
                               "chosen": "the hand painted card on the desk, opened and closed on"},
        "notes": "Weighed three pictures for the key idea, the last page, the stamped print and the postmark against the clock. Illustration, no real likeness of the governor or any artist; the generated print is drawn as an obvious illustration."}
pp.write_text(json.dumps(plan, indent=1) + "\n")
print("plan written", sum(len(l["shots"]) for b in beats for l in b["lines"]), "shots")
