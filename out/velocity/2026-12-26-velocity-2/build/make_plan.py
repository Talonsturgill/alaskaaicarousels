"""Builds scene_plan.json and kit.json for 2026-12-26-velocity-2 from the locked voice timing."""
import json
from pathlib import Path

ED = "2026-12-26-velocity-2"
B = Path(__file__).resolve().parent
ROOT = B.parents[3]
T = json.load(open(ROOT / f"out/{ED}/room/voice_timing.json"))
LINES = T["lines"]
WORDS = T["words"]
FILM = json.load(open(B / "film.json")) if (B / "film.json").exists() else None
LENGTH = round(T["length_s"] + 1.33, 2)  # last take + 0.3 s + 1.0 s tail, as deck_reel lays it


def norm(x):
    return x.strip(",.").lower().replace("\u2019", "'")


def est(line, word, occ=1):
    n = 0
    for x in WORDS:
        if x["line"] == line - 1 and norm(x["w"]) == norm(word):
            n += 1
            if n == occ:
                return round(x["start_s"], 3)
    raise SystemExit(f"no word {word} in line {line}")


def w(line, word, occ=1):
    """The render keys every animation to film.json's word starts; keep within 0.45 s of the lock."""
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


UAF = {"cast_id": "uaf", "objective": "Win the right to host a USDA research hub.",
       "obstacle": "The law sets no dollar amount for the hubs; any money waits on Congress."}


def uaf(words, line, verb, word=None, entrance="E3", why="The UAF marker drops in on its own word."):
    c = dict(UAF)
    word = word or words.split()[0]
    c.update({"acts_on_words": words, "verb": verb, "peak_s": w(line, word), "entrance": entrance,
              "entrance_why": why})
    return c


def lab(i, carries, text, at=None):
    o = {"id": i, "carries_words": carries, "text_on_screen": text}
    if at is not None:
        o["at_s"] = at
    return o


def sfx(what, at, why, kind):
    return {"type": "sfx", "what": what, "at_s": at, "why": why, "kind": kind, "gain_db": -32}


S = []


def shot(line, sid, start, comp, angle, framing, move, motivated, purpose, sees, adds, who, verb, peak_word,
         chars=(), props=(), sound=(), caption="", carry="", transition="cut", peak_occ=1, **extra):
    S.append(dict(line=line, shot_id=sid, start_s=start, component=comp, angle=angle, framing=framing, move=move,
                  motivated=motivated, purpose=purpose, sees=sees, adds=adds, who=who, verb=verb,
                  peak_word=peak_word, peak_s=w(line, peak_word, peak_occ), chars=list(chars), props=list(props),
                  sound=list(sound), caption=caption, carry=carry, transition=transition, extra=extra))


# ---- line 1: the hook, on the map, then the law's hub section
shot(1, "s1-a", 0.0, "V2Map", "wide", "wide", "slow push in", "The push closes on Fairbanks, where the story's school is.",
     "Opens on Alaska with UAF already standing on Fairbanks, the law's date stamped and the hub drawn as an empty outline.",
     "A coded Alaska map on a night desk, Fairbanks plotted from the gazetteer, the gold UAF marker standing on the Fairbanks point from frame 0 and hopping on its name, a SIGNED DECEMBER 23RD stamp on the desk from frame 0 that presses again on its date, and a dashed hub ring tracing inside a framed inset off the map, unlit.",
     "The school sits in Fairbanks, and the hub it can compete for is only an outline in a box that marks no ground.",
     "dashed hub ring", "traces inside the inset off the map, unlit", "compete",
     chars=[uaf("UAF", 1, "hops on the Fairbanks point as it is named", entrance="E1", why="The marker is already on Fairbanks at frame 0, so the hook opens on the protagonist.")],
     props=[lab("stamp-date", "December 23rd", "SIGNED DECEMBER 23RD", w(1, "23rd")),
            lab("lbl-hub", "hubs", "HUB"),
            lab("lbl-stake", "can compete", "CAN COMPETE", w(1, "host"))],
     sound=[sfx("rubber stamp on the map", w(1, "23rd"), "The signing date is the first hard fact.", "stamp")],
     caption="Fairbanks, Alaska", carry="The gold of the UAF marker carries into the gold pen on the law's hub section.",
     hold="The map holds while three marks land on their words; the hub ring stays dark.")
shot(1, "s1-b", 3.59, "V2Bill", "insert", "insert", "push in", "The pen draws the eye to the hub section.",
     "Shows the hubs are written into the farm bill itself.",
     "A drawn bill page in close insert, tagged ILLUSTRATION: the law's words eligible to host or co-host a research innovation hub, innovation hub underlined by a gold pen stroke, the section number SEC. 7211 lighting gold.",
     "The hubs are a numbered section of a signed act, Sec. 7211.",
     "gold pen stroke", "underlines the hub section heading", "hubs",
     props=[lab("lbl-sec", "farm bill", "SEC. 7211", w(1, "farm", 2)),
            lab("txt-hub", "host new farm research hubs", "eligible to host or co-host a research innovation hub"),
            lab("tag-ill", "under the farm bill", "ILLUSTRATION")],
     sound=[sfx("pen scratch on paper", w(1, "hubs"), "The pen stroke marks the hub section.", "paper")],
     caption="Farm, Food and National Security Act",
     carry="The page tilts into an extreme close on the eligibility line.", transition="cut on action")

# ---- line 2: who may host, and UAF's roots
shot(2, "s2-a", 6.23, "V2Text", "close", "extreme close", "track along the line", "The track follows the reading of the law's line.",
     "Shows the law's own words naming 1862 Institutions as eligible hosts.",
     "An extreme close on the law's sentence: institutions eligible to host or co-host a research innovation hub include, then 1862 Institutions swept by a gold highlighter.",
     "The law's word is include: 1862 schools are one class of eligible hosts among others.",
     "gold highlighter", "sweeps across 1862 Institutions", "1862",
     props=[lab("txt-sec", "The law", "SEC. 7211"),
            lab("txt-law", "host hubs", "Institutions eligible to host or co-host a research innovation hub established under this section include ..."),
            lab("txt-1862", "1862", "1862 Institutions"),
            lab("tag-ill2", "The law", "ILLUSTRATION")],
     caption="Eligible hosts include", carry="The highlighted 1862 carries onto the timeline's first node.",
     transition="J cut under the voice")
shot(2, "s2-b", 7.55, "V2Roots", "wide", "medium wide", "truck left", "The truck follows the root line back in time.",
     "Draws UAF's own claim to the 1862 Morrill Act as a root reaching back on a timeline.",
     "A timeline from an 1862 node to today's farm bill; the gold UAF marker already stands at today's end, hops on its name, and a gold root line runs back under the years and lands on the 1862 node as roots is said.",
     "The tie runs through the Morrill Act, and it is UAF's own account.",
     "UAF marker", "drives a root line back to the 1862 node", "roots",
     chars=[uaf("roots", 2, "drives a root line back to 1862", entrance="E1", why="The marker is already standing at today's end of the timeline when the shot opens.")],
     props=[lab("lbl-1862", "1862", "1862"),
            lab("lbl-farmbill", "The law", "FARM BILL", w(2, "law")),
            lab("lbl-morrill", "land grant", "MORRILL ACT, 1862", w(2, "land")),
            lab("lbl-uaf", "UAF", "UAF", w(2, "UAF")),
            lab("lbl-own", "UAF ties its roots", "UAF'S OWN ACCOUNT", w(2, "ties"))],
     caption="Morrill Act roots", carry="The root line fades as the focus areas fan out.",
     hold="The timeline holds while the root line travels the full span of years.")

# ---- line 3: digital farming, the AI focus area
shot(3, "s3-a", 12.83, "V2Focus", "medium", "medium", "push in", "The push follows the card that lifts.",
     "Shows digital farming as one card among several hub focus areas.",
     "A fan of focus area cards on the desk, most left blank and dim, one card marked DIGITAL AGRICULTURE lifting out of the fan.",
     "It is one category among several in the law, not every hub's job.",
     "digital agriculture card", "lifts out of the fan of focus areas", "one",
     props=[lab("lbl-areas", "focus for the hubs", "HUB FOCUS AREAS"),
            lab("card-dig", "Digital farming", "DIGITAL AGRICULTURE")],
     caption="One of several focus areas", carry="The lifted card turns into the overhead field it names.",
     transition="J cut under the voice")
shot(3, "s3-b", 14.15, "V2Scan", "overhead", "overhead", "slow crane down", "The crane down meets the scan line at the field.",
     "Draws what the category covers: an AI grid reading field rows, a satellite pass sensing from above.",
     "An overhead drawing of generic crop rows tagged ILLUSTRATION; a teal AI grid classifies the rows cell by cell, then a satellite pass sweeps a sensing band across them.",
     "AI and remote sensing are the tools named in the category; the field is an illustration, not an Alaska farm.",
     "teal AI grid", "classifies the field rows cell by cell", "AI",
     props=[lab("lbl-ai", "AI", "AI"),
            lab("lbl-sat", "remote sensing", "SATELLITE PASS", w(3, "sensing")),
            lab("tag-ill3", "takes in", "ILLUSTRATION")],
     caption="AI plus remote sensing", carry="The grid's blank cells become the blank dollar field.",
     hold="Overhead hold while the grid reads the rows.")

# ---- line 4: BUT no dollar amount, money waits on Congress
shot(4, "s4-a", 18.11, "V2Purse", "insert", "insert", "hold", "The hold lets the blank field read.",
     "Shows the law's hub funding line has no dollar figure.",
     "An insert on a funding ledger line for the hubs: a dollar sign, a long blank field and a cursor that blinks out with no figure typed.",
     "The section carries no figure at all, not a small one.",
     "ledger cursor", "blinks out on a blank dollar field", "no",
     props=[lab("lbl-line", "for hubs", "HUB FUNDING LINE"),
            lab("lbl-amount", "dollar amount for hubs", "Amount for the hubs"),
            lab("lbl-dollar", "dollar", "$")],
     sound=[sfx("cursor tick on the blank field", w(4, "no"), "The blank field is the turn.", "tick")],
     caption="Amount left blank", carry="The blank field slides up into the pipe that feeds it.",
     transition="J cut under the voice")
shot(4, "s4-b", 19.43, "V2Valve", "medium", "medium", "tilt up", "The tilt follows the pipe up to Congress.",
     "Puts the condition on screen in the law's own words: money flows only if Congress appropriates.",
     "A pipe from a box marked CONGRESS down to the dashed hub ring, its gold valve turning shut; the law's words Subject to the availability of appropriations tagged on the valve.",
     "The law's own clause is subject to the availability of appropriations; nothing flows yet.",
     "gold valve", "holds the flow shut below Congress", "Congress",
     props=[lab("lbl-quote", "depends on Congress", "Subject to the availability of appropriations", w(4, "depends")),
            lab("box-congress", "Congress", "CONGRESS")],
     caption="The law's own words", carry="The dashed hub ring at the pipe's end carries back to the map.",
     transition="cut on action", hold="The valve holds shut while the condition reads.")

# ---- line 5: the payoff, back on the map
shot(5, "s5-a", 23.39, "V2Map", "wide", "wide", "hold", "The payoff holds still on the answer.",
     "Lands the answer on the frame 0 map: UAF can only compete, the hub stays an empty outline, no money is promised.",
     "The frame 0 Alaska map: the gold UAF marker stays on the Fairbanks point and reaches a dashed gold line toward the hub inset that stops short, the ring stays unlit, a NO MONEY PROMISED stamp presses over open water below the map, then the marks settle to the opening frame.",
     "Eligible is not funded: the reach stops short, the ring is still an outline, and Fairbanks has nothing lit.",
     "NO MONEY PROMISED stamp", "presses below the map as the reach stops short", "promised",
     chars=[uaf("compete", 5, "reaches toward the hub inset and stops short", entrance="E1", why="The marker is already on Fairbanks from frame 0's map.")],
     props=[lab("lbl-hub5", "hub", "HUB"),
            lab("stamp-none", "no money is promised", "NO MONEY PROMISED")],
     sound=[sfx("soft stamp below the map", w(5, "promised"), "The answer lands as a stamp.", "stamp")],
     caption="Eligible, not funded", carry="The stamp lifts and the marks settle into frame 0's map, so the film loops.",
     hold="payoff: the unlit hub ring and the UAF marker hold from compete to the last frame, no camera move after promised.")

ACCENT = {1: "compete", 2: "roots", 3: "AI", 4: "no", 5: "promised"}
CLAIMS = {1: ["C01", "C09", "C10", "C12"], 2: ["C10", "C16"], 3: ["C11"], 4: ["C09", "C12"], 5: ["C10", "C12"]}
BEATS = [("b1", "UAF can compete to host a farm research hub, as one of the 1862 schools the law lets host, and digital farming with AI is one focus.", "BUT", [1, 2, 3]),
         ("b2", "But the law sets no dollar amount for hubs, and any money depends on Congress.", "THEREFORE", [4]),
         ("b3", "So for now Alaska's school can only compete for a hub and no money is promised.", "END", [5])]

starts = [s["start_s"] for s in S] + [LENGTH]
lines_out = {}
for i, s in enumerate(S):
    dur = round(starts[i + 1] - s["start_s"], 3)
    o = {"shot_id": s["shot_id"], "start_s": s["start_s"], "duration_s": dur, "purpose": s["purpose"],
         "what_the_viewer_sees": s["sees"], "what_it_adds_beyond_the_words": s["adds"],
         "action": {"who": s["who"], "verb": s["verb"], "peak_s": s["peak_s"], "peak_word": s["peak_word"]},
         "characters": s["chars"], "props_and_labels": s["props"],
         "camera": {"angle": s["angle"], "move": s["move"], "motivated_by": s["motivated"], "easing": "ease in out"},
         "carry_into_next_cut": s["carry"], "transition": s["transition"], "sound": s["sound"],
         "caption_chunk": s["caption"], "framing": s["framing"], "scene": "v2"}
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
    "film_id": ED, "edition": ED, "fps": 30, "planned_utc": "2026-12-27T08:40:00Z",
    "proposition": "The farm bill signed December 23rd lets Alaska's land-grant university compete to host USDA research hubs, one focus of which is digital agriculture including AI, but it sets no dollar amount for the hubs and any money depends on Congress.",
    "payoff_frame": "The Alaska map with the gold UAF marker on Fairbanks reaching toward a dashed hub ring in an inset off the map that stays unlit, a NO MONEY PROMISED stamp below the map.",
    "hook_question": "Does the farm bill send UAF money for AI farm research?",
    "hook_answered_at_s": w(5, "promised"),
    "voice": {"sha256": T["voice_sha256"], "timing": f"out/{ED}/room/voice_timing.json", "lead_s": T["lead_s"], "gap_s": T["gap_s"]},
    "stake": {"words": "can compete", "on_screen_s": w(1, "host"), "shot_id": "s1-a"},
    "protagonist": {"cast_id": "uaf", "named_in_line": "l1", "objective": UAF["objective"], "obstacle": UAF["obstacle"]},
    "cast": [{"cast_id": "uaf", "role": "Alaska's land-grant university, drawn as a gold UAF marker that acts on the map and the timeline", "named_in_line": "l1", "named_words": "UAF"}],
    "beats": beats,
    "music": old.get("music") or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": True, "real_ending": True},
    "ending": {"last_line_id": "l5", "loops_to_frame_0": "The Alaska map settles back to frame 0: the UAF marker on the Fairbanks point, the inset, the reach and the NO MONEY PROMISED stamp fading out and the SIGNED DECEMBER 23RD stamp back, as at the start."},
    "length_s": LENGTH,
    "key_idea_metaphors": {"candidates": [
        "An unlit dashed hub ring beside Fairbanks on a coded Alaska map (chosen: it is the law's hub, plotted where the school is, and it stays dark)",
        "A starting line with no prize at the finish (rejected: a race implies a set contest and a prize amount)",
        "An empty trophy pedestal (rejected: generic, and an award metaphor the law does not make)"],
        "chosen": 0},
    "notes": "Weighed three metaphors; chose the unlit hub ring. Beats grouped as setup, BUT, THEREFORE for the plan (the room's five beats map to the five lines). No Sec. 7207 grant on screen. No hub lit or built, no money arrow reaching Alaska. The field in s3-b is a labelled illustration of the category, not an Alaska farm. Fairbanks plotted from the gazetteer through akProject. Line 5's ending is shown as NO MONEY PROMISED (C12). The hub ring sits in a framed inset off the map, so it marks no ground. Every word on screen is 52 px or more and inside x 120 to 900; the ILLUSTRATION tag is drawn at 56 px on the drawn bill page, the law close and the field, and the kit's small chip is off.",
}
json.dump(plan, open(pp, "w"), indent=1, ensure_ascii=False)

events = []
for s in S:
    events.append({"prop": "mk", "act": "show", "at": {"line": f"l{s['line']}", "word": s["peak_word"]}})
kit = {"scenes": {"v2": {"set": "office", "set_args": {}, "actors": [],
                         "props": [{"id": "mk", "type": "chip", "x": -4000, "y": -4000, "args": {"text": "mark"}}],
                         "events": events}},
       "shots": {s["shot_id"]: {"scene": "v2", "component": s["component"]} for s in S},
       "captions": True, "tag": "",
       "grade": {"warmth": 0.05, "vignette": 0.45, "grain": 0.05, "bloom": 0.3}}
json.dump(kit, open(B / "kit.json", "w"), indent=1)
print("ok", len(S), "shots", LENGTH)
