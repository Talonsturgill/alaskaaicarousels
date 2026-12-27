"""Builds scene_plan.json and kit.json for 2026-12-26-velocity-3 from the locked voice timing."""
import json
from pathlib import Path

ED = "2026-12-26-velocity-3"
B = Path(__file__).resolve().parent
ROOT = B.parents[3]
T = json.load(open(ROOT / f"out/{ED}/room/voice_timing.json"))
LINES = T["lines"]
WORDS = T["words"]
FILM = json.load(open(B / "film.json")) if (B / "film.json").exists() else None
SNAP = json.load(open(B / "starts.json")) if (B / "starts.json").exists() else {}


def norm(x):
    return x.strip(",.'\"").lower()


def est(line, word, occ=1):
    n = 0
    for x in WORDS:
        if x["line"] == line - 1 and norm(x["w"]) == norm(word):
            n += 1
            if n == occ:
                return round(x["start_s"], 3)
    raise SystemExit(f"no word {word} in line {line}")


def w(line, word, occ=1):
    """Real word start from film.json (what the render keys to), clamped near the locked estimate."""
    e = est(line, word, occ)
    if FILM is None:
        return e
    n = 0
    for x in FILM["timing"]["lines"][line - 1]["words"]:
        if norm(x["w"]) == norm(word):
            n += 1
            if n == occ:
                return round(min(max(x["s"], e - 0.45), e + 0.45), 3)
    return e


CU = {"cast_id": "credit-union", "entrance": "E1", "objective": "Win a grant of up to $25,000 for AI work.",
      "obstacle": "Only credit unions with the low-income designation may enter, and the round shuts February 26th, 2027.",
      "entrance_why": "The branch is already on screen when the cut lands, so it acts at once."}


def cu(words, line, verb, word=None):
    c = dict(CU)
    c.update({"acts_on_words": words, "verb": verb, "peak_s": w(line, word or words.split()[0])})
    return c


def lab(i, carries, text, at):
    return {"id": i, "carries_words": carries, "text_on_screen": text, "at_s": round(at, 3)}


def sfx(what, at, why, kind):
    return {"type": "sfx", "what": what, "at_s": at, "why": why, "kind": kind, "gain_db": -26}


S = []


def shot(line, sid, start, comp, angle, framing, move, motivated, purpose, sees, adds, who, verb, peak_word,
         chars=(), props=(), sound=(), caption="", carry="", transition="cut", peak_occ=1, **extra):
    S.append(dict(line=line, shot_id=sid, start_s=SNAP.get(sid, start), component=comp, angle=angle, framing=framing,
                  move=move, motivated=motivated, purpose=purpose, sees=sees, adds=adds, who=who, verb=verb,
                  peak_word=peak_word, peak_s=w(line, peak_word, peak_occ), chars=list(chars), props=list(props),
                  sound=list(sound), caption=caption, carry=carry, transition=transition, extra=extra))


shot(1, "s1-a", 0.0, "V3Meter", "medium", "medium", "slow push in", "The ceiling is the number the film opens on.",
     "Opens on the grant ceiling, the gold column already rising at frame 0.",
     "A gold column on a navy desk rising toward a dashed ceiling marked UP TO $25,000, topping out with a flash.",
     "The figure is a maximum for one grant, a ceiling the column can reach and not pass.",
     "gold column", "tops out on the $25,000 ceiling", "thousand",
     props=[lab("lbl-max", "twenty five thousand dollars", "MAXIMUM PER GRANT", w(1, "dollars"))],
     sound=[sfx("tick as the column locks on the ceiling", w(1, "thousand"), "The column reaching the cap is the hook's event.", "tick")],
     caption="Up to $25,000", carry="The gold of the column carries into the gold edged grant card.")
shot(1, "s1-b", 2.25, "V3Grant", "wide", "medium wide", "slow push in", "The branch receiving the card is the subject.",
     "Shows who the money is for, a credit union, taking in one grant.",
     "A columned credit union branch; a grant card edged in gold sails down and lands in its doorway, and the door lights.",
     "Each grant goes to one credit union, and the round is run by NCUA.",
     "grant card", "lands in the credit union doorway", "grant",
     chars=[cu("grant", 1, "takes the grant card in through its lit door")],
     props=[lab("lbl-ncua", "credit union", "NCUA GRANT ROUND", w(1, "union"))],
     caption="Per grant, for AI", carry="The lit doorway hands off to the paper notice that opened the round.")
shot(1, "s1-c", 3.55, "V3Notice", "insert", "close", "slow pull back", "The notice is where the date lives.",
     "Dates the round with the Federal Register notice that opened it.",
     "A Federal Register notice from the National Credit Union Administration; a coral OPEN DECEMBER 22ND stamp slams onto it.",
     "The round opened through a Federal Register notice, at noon Eastern.",
     "OPEN stamp", "slams onto the notice", "December",
     props=[lab("lbl-noon", "opened December 22nd", "NOON EASTERN", w(1, "22nd"))],
     sound=[sfx("rubber stamp on paper", w(1, "December"), "The stamp landing dates the round.", "stamp")],
     caption="Opened December 22nd", carry="The notice paper carries into the close up of the initiative's name.")
shot(2, "s2-a", 5.55, "V3Rename", "close", "insert", "slow track left", "Reading along the initiative's name.",
     "Shows the rename itself, the 2025 name above the 2026 name.",
     "Close on a page: the 2025 round's Technology, Cybersecurity, and Artificial Intelligence above the 2026 line, where Artificial is struck and \"Super Intelligence\" types in, in quotes.",
     "Last year NCUA called the same initiative Artificial Intelligence, with the same cap.",
     "coral strike", "crosses out Artificial as Super Intelligence types in", "Super",
     props=[lab("lbl-cap", "notice", "SAME $25,000 CAP", w(2, "Intelligence"))],
     caption="\"Super Intelligence\"", carry="The quoted term lifts off the page into its own card.",
     hold="The page holds while the new term types in and the old name stays readable above it.")
shot(2, "s2-b", 8.0, "V3Term", "wide", "wide", "slow pull back", "Both terms need to be read at once.",
     "Glosses the federal term as plain AI.",
     "A paper card reading AI above a navy card reading \"Super Intelligence\"; the two pull together and a gold equals sign draws between them.",
     "It is the same technology under a new label, a federal style rule, not a new kind of machine.",
     "gold equals sign", "draws between AI and Super Intelligence", "federal",
     props=[lab("lbl-same", "federal word", "SAME TECHNOLOGY", w(2, "word"))],
     caption="The federal term", carry="The AI card hands off to the first example the notice lists.")
shot(3, "s3-a", 10.7, "V3Examples", "medium", "medium", "slow push in", "The chat window is the example.",
     "Shows the first example the notice lists, a chatbot replying.",
     "A chat window headed CHATBOT; a member's gold bubble, typing dots, then the bot's reply bubble pops open.",
     "These are examples listed in the notice, not any Alaska credit union's project.",
     "reply bubble", "pops open in the chat window", "chatbot",
     props=[lab("lbl-ex", "lists", "EXAMPLES THE NOTICE LISTS", w(3, "lists"))],
     caption="A chatbot", carry="The chat window's sea green carries into the voice line.")
shot(3, "s3-b", 12.35, "V3Examples", "close", "close", "slow pull back", "The sound bars are the answer.",
     "Shows the second listed example, voice response.",
     "A handset in a sea green halo; a row of sound bars swells as it answers, labelled VOICE RESPONSE.",
     "The notice's own term is voice response.",
     "sound bars", "swell as the line answers", "answers",
     caption="A voice that answers", carry="The bars break into a field of data points.")
shot(3, "s3-c", 13.6, "V3Examples", "overhead", "wide", "slow push in", "The field of records is the data.",
     "Shows the third listed example, sifting large data sets for red flags.",
     "A field of data points; a gold bar sweeps across it and a few points lift out as coral flags.",
     "The notice lists finding trends, anomalies and red flags in large data sets.",
     "gold sifting bar", "sweeps the records and lifts out red flags", "sift",
     props=[lab("lbl-flags", "big data", "RED FLAGS AND TRENDS", w(3, "data"))],
     caption="Sifting big data", carry="The coral of the flags carries into the coral gate bar.")
shot(4, "s4-a", 15.65, "V3Gate", "wide", "wide", "slow push in", "The gate is the rule.",
     "Shows the round's door closing to every credit union without the tag.",
     "Credit union branches roll toward a gate; on only a coral bar drops, branches without a gold tag halt behind it, and tagged ones roll through in front.",
     "The round is nationwide, about $3.47 million expected, and the tag decides who may enter.",
     "coral gate bar", "drops across the lane", "only",
     chars=[cu("credit unions", 4, "rolls up to the gate and is stopped or passed", "credit")],
     props=[lab("lbl-pot", "the round", "ABOUT $3.47 MILLION NATIONWIDE, EXPECTED", w(4, "unions"))],
     sound=[sfx("gate bar drops shut", w(4, "only"), "The bar dropping is the rule taking effect.", "hit")],
     caption="Only with the tag", carry="Cut in on one tagged branch.")
shot(4, "s4-b", 18.3, "V3Tag", "close", "close", "slow push in", "The tag on the branch is the subject.",
     "Names the tag, the low-income designation, and marks it required.",
     "Close on one branch; a gold tag reading LOW-INCOME DESIGNATION swings in and hooks onto it.",
     "The designation is required but not enough alone to qualify.",
     "gold tag", "swings in and hooks onto the branch", "low-income",
     chars=[cu("low-income", 4, "takes the tag on its facade")],
     props=[lab("lbl-req", "tag", "REQUIRED, NOT SUFFICIENT", w(4, "tag"))],
     caption="The low-income tag", carry="The gold tag hands off to the calendar that limits the round.")
shot(4, "s4-c", 19.75, "V3Calendar", "medium", "medium close", "slow push in", "The calendar is the deadline.",
     "Shows the window shutting, from opening day to the last day.",
     "A desk calendar; the DECEMBER 22 page flips over to a coral FEBRUARY 2027 page with a big 26, then a ROUND CLOSES bar seals it.",
     "The round closes at 11:59 p.m. Eastern on that day.",
     "calendar page", "flips over to February 26th", "February",
     props=[lab("lbl-time", "February 26th, 2027", "11:59 P.M. EASTERN", w(4, "2027") + 0.67)],
     caption="Shuts February 26th", carry="The coral page hands off to the map of Alaska.",
     hold="The sealed page holds through 2027 and the breath before the last line.")
shot(5, "s5-a", 23.05, "V3Map", "overhead", "wide", "slow push in", "Alaska is drawn as the voice says it.",
     "Places the three credit unions in Alaska.",
     "Alaska from the house geography; three gold pins drop at Anchorage, Palmer and Ketchikan, labelled GLOBAL, MATANUSKA VALLEY and TONGASS.",
     "The three are Global in Anchorage, Matanuska Valley in Palmer and Tongass in Ketchikan.",
     "three gold pins", "drop onto Anchorage, Palmer and Ketchikan", "Alaska",
     sound=[sfx("pins drop on the map", w(5, "Alaska"), "The pins landing put the story in Alaska.", "pop")],
     caption="Three in Alaska", carry="The pin labels hand off to the data rows they come from.")
shot(5, "s5-b", 25.6, "V3Rows", "insert", "close", "slow track left", "Reading across the data rows.",
     "Shows where the three come from, NCUA's own data rows.",
     "A data table with three rows, GLOBAL, MATANUSKA VALLEY and TONGASS with their towns; a gold sweep lights each row's flag of 1.",
     "The flag is NCUA's low-income field in its September data, one source.",
     "gold sweep", "lights each row's low-income flag", "September",
     props=[lab("lbl-flag", "September federal data", "NCUA LOW-INCOME FLAG", w(5, "in"))],
     caption="September data", carry="The three rows rise into three gold columns.")
shot(5, "s5-c", 26.95, "V3Bars", "medium", "medium", "hold", "Holding still on the payoff so it reads.",
     "Pays off with the three clearing the first bar, the others still ahead, then settles back to frame 0.",
     "Three gold columns named GLOBAL, MATANUSKA VALLEY and TONGASS push up through a LOW-INCOME DESIGNATION bar and tick it; SAM REGISTRATION and 12 CFR PART 705 RULES stay above, unlit; then the columns gather into frame 0's single gold column under the $25,000 ceiling.",
     "Clearing the first bar is not winning: registration and federal rules still stand above.",
     "three gold columns", "push through the first bar", "clear",
     chars=[cu("clear", 5, "pushes its column through the first bar")],
     props=[lab("lbl-ahead", "first bar", "MORE CONDITIONS AHEAD", w(5, "bar"))],
     sound=[sfx("soft chime as the first bar is cleared", w(5, "clear"), "The chime marks the payoff.", "chime")],
     caption="First bar cleared", carry="The columns gather into frame 0's gold column under the $25,000 ceiling, so the film loops.",
     hold="payoff: the three ticked columns hold from clear to the last word before they gather into frame 0.")

ACCENT = {1: "thousand", 2: "Super", 3: "chatbot", 4: "only", 5: "three"}
CLAIMS = {1: ["C01", "C03", "C07", "C08"], 2: ["C07", "C09", "C12", "C13"], 3: ["C10", "C11"],
          4: ["C04", "C05", "C06", "C17"], 5: ["C06", "C14", "C15", "C16", "C17"]}
BEATS = [("b1", "On December 22nd a grant round opened with up to $25,000 per credit union grant for AI.", "BUT", [1]),
         ("b2", "But the notice calls AI \"Super Intelligence\", the new federal word for it.", "THEREFORE", [2]),
         ("b3", "So it lists a chatbot, a voice that answers and tools that sift big data.", "BUT", [3]),
         ("b4", "But the round is only for low-income designated credit unions and shuts February 26th, 2027.", "THEREFORE", [4]),
         ("b5", "So three Alaska credit unions carry the tag in September federal data and clear that first bar.", "END", [5])]
TRANS = {"s1-b": "cut on action", "s1-c": "cut on action", "s2-a": "J cut under the voice", "s2-b": "match cut on the quoted term",
         "s3-a": "J cut under the voice", "s3-b": "cut on action", "s3-c": "match cut on the sound bars",
         "s4-a": "J cut under the voice", "s4-b": "cut in on the tagged branch", "s4-c": "cut on action",
         "s5-a": "J cut under the voice", "s5-b": "cut on action", "s5-c": "match cut rows into columns"}
length = 30.1
starts = [s["start_s"] for s in S] + [length]
lines_out = {}
for i, s in enumerate(S):
    o = {"shot_id": s["shot_id"], "start_s": s["start_s"], "duration_s": round(starts[i + 1] - s["start_s"], 4),
         "purpose": s["purpose"], "what_the_viewer_sees": s["sees"], "what_it_adds_beyond_the_words": s["adds"],
         "action": {"who": s["who"], "verb": s["verb"], "peak_s": s["peak_s"], "peak_word": s["peak_word"]},
         "characters": s["chars"], "props_and_labels": s["props"],
         "camera": {"angle": s["angle"], "move": s["move"], "motivated_by": s["motivated"], "easing": "ease in out"},
         "carry_into_next_cut": s["carry"], "transition": TRANS.get(s["shot_id"], s["transition"]), "sound": s["sound"],
         "caption_chunk": s["caption"], "framing": s["framing"], "scene": "v3"}
    o.update(s["extra"])
    lines_out.setdefault(s["line"], []).append(o)

beats = []
for bid, summ, link, lis in BEATS:
    ls = []
    for li in lis:
        L = LINES[li - 1]
        ls.append({"line_id": f"l{li}", "text": L["text"], "start_s": L["start_s"], "end_s": L["end_s"],
                   "accent_word": ACCENT[li], "accent_word_s": est(li, ACCENT[li]), "claim_ids": CLAIMS[li],
                   "shots": lines_out[li]})
    beats.append({"beat_id": bid, "summary": summ, "link_to_next": link, "lines": ls})

pp = B / "scene_plan.json"
old = json.load(open(pp)) if pp.exists() else {}
plan = {
    "film_id": ED, "edition": ED, "fps": 30, "planned_utc": "2026-12-27T08:00:00Z",
    "proposition": "NCUA opened a grant round of up to $25,000 per grant for AI, which it calls Super Intelligence, only for low-income designated credit unions, and three Alaska credit unions hold that designation.",
    "payoff_frame": "Three gold columns named Global, Matanuska Valley and Tongass ticked through the LOW-INCOME DESIGNATION bar, with registration and federal rules still above.",
    "hook_question": "Who can reach for up to $25,000 in federal AI grant money in Alaska?",
    "hook_answered_at_s": w(5, "clear"),
    "voice": {"sha256": T["voice_sha256"], "timing": f"out/{ED}/room/voice_timing.json", "lead_s": T["lead_s"], "gap_s": T["gap_s"]},
    "stake": {"words": "twenty five thousand dollars", "on_screen_s": w(1, "thousand"), "shot_id": "s1-a"},
    "protagonist": {"cast_id": "credit-union", "named_in_line": "l1", "objective": CU["objective"], "obstacle": CU["obstacle"]},
    "cast": [{"cast_id": "credit-union", "role": "the credit union that may seek the grant, drawn as a columned branch", "named_in_line": "l1", "named_words": "credit union"}],
    "beats": beats,
    "music": old.get("music") or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": True, "real_ending": True},
    "ending": {"last_line_id": "l5", "loops_to_frame_0": "The three gold columns gather into frame 0's single gold column under the dashed $25,000 ceiling, at frame 0's fill."},
    "length_s": length,
    "key_idea_metaphors": {"candidates": [
        "A gold column under a $25,000 ceiling, with the conditions as bars to clear (chosen: the ceiling and the first bar are the story's own words)",
        "A bank vault door opening (rejected: implies money is already flowing to Alaska)",
        "A robot teller (rejected: draws AI as a sci-fi machine and invents a project)"],
        "chosen": 0},
    "notes": "Weighed three metaphors; chose the column, ceiling and bars. $25,000 is always a per grant ceiling; $3.47 million only as about, nationwide, expected. The three only clear the first bar; registration and 12 CFR part 705 stay above. Super Intelligence only in quotes as NCUA's term; never drawn as a mind. Examples are the notice's list, never an Alaska project. Pins from the gazetteer through akProject.",
}
json.dump(plan, open(pp, "w"), indent=1, ensure_ascii=False)

events = [{"prop": "mk", "act": "show", "at": {"line": f"l{s['line']}", "word": s["peak_word"]}} for s in S]
kit = {"scenes": {"v3": {"set": "office", "set_args": {}, "actors": [],
                         "props": [{"id": "mk", "type": "chip", "x": -4000, "y": -4000, "args": {"text": "mark"}}],
                         "events": events}},
       "shots": {s["shot_id"]: {"scene": "v3", "component": s["component"]} for s in S},
       "captions": True, "tag": "",
       "grade": {"warmth": 0.05, "vignette": 0.42, "grain": 0.05, "bloom": 0.35}}
json.dump(kit, open(B / "kit.json", "w"), indent=1)
print("ok", len(S), "shots", length)
