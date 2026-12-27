"""Builds scene_plan.json and kit.json for 2026-12-26-velocity-1 from the locked voice timing."""
import json
from pathlib import Path

ED = "2026-12-26-velocity-1"
B = Path(__file__).resolve().parent
ROOT = B.parents[3]
T = json.load(open(ROOT / f"out/{ED}/room/voice_timing.json"))
N = json.load(open(ROOT / f"out/velocity/{ED}/narration.json"))

LINES = [l for l in T["lines"]]
WORDS = T["words"]


FILM = json.load(open(B / "film.json")) if (B / "film.json").exists() else None


def w(line, word, occ=1):
    """Real (whisper) word start from film.json, which the render keys every animation to."""
    if FILM is None:
        return est(line, word, occ)
    n = 0
    for x in FILM["timing"]["lines"][line - 1]["words"]:
        if x["w"].strip(",.'").lower() == word.lower().strip(",.'"):
            n += 1
            if n == occ:
                e = est(line, word, occ)
                return round(min(max(x["s"], e - 0.45), e + 0.45), 3)
    raise SystemExit(f"no real word {word} in line {line}")


def est(line, word, occ=1):
    n = 0
    for x in WORDS:
        if x["line"] == line - 1 and x["w"].strip(",.'").lower() == word.lower().strip(",.'"):
            n += 1
            if n == occ:
                return round(x["start_s"], 3)
    raise SystemExit(f"no word {word} in line {line}")


AI = {"cast_id": "ai-model", "entrance": "E1", "objective": "Link each report to the ones most like it.",
      "obstacle": "Reports differ in words, photos, places and dates.", "entrance_why": "The reader frame is already at work when the cut lands."}


def ai(words, line, verb, word=None):
    c = dict(AI)
    c.update({"acts_on_words": words, "verb": verb, "peak_s": w(line, word or words.split()[0])})
    return c


def lab(i, carries, text, at):
    return {"id": i, "carries_words": carries, "text_on_screen": text, "at_s": at}


def sfx(what, at, why, kind):
    return {"type": "sfx", "what": what, "at_s": at, "why": why, "kind": kind, "gain_db": -26}


# (line, shot_id, start, component, angle, framing, move, motivated, purpose, sees, adds,
#  who, verb, peak_word, characters, props, sound, caption, carry, transition, extra)
S = []


def shot(line, sid, start, comp, angle, framing, move, motivated, purpose, sees, adds, who, verb, peak_word,
         chars=(), props=(), sound=(), caption="", carry="", transition="cut", peak_occ=1, **extra):
    S.append(dict(line=line, shot_id=sid, start_s=start, component=comp, angle=angle, framing=framing, move=move,
                  motivated=motivated, purpose=purpose, sees=sees, adds=adds, who=who, verb=verb,
                  peak_word=peak_word, peak_s=w(line, peak_word, peak_occ), chars=list(chars), props=list(props),
                  sound=list(sound), caption=caption, carry=carry, transition=transition, extra=extra))


shot(1, "s1-a", 0.0, "V1Wall", "wide", "wide", "slow push in", "The wall of reports is the field the AI works on.",
     "Opens on the wall of field reports the paper is about, one landing.",
     "A research board of nine field report cards, each photo a different event (sea ice breaking, a flood, smoke, a bloom, a thaw slump, a slide), one card dropping in while teal threads shoot from it to two related reports under the AI reading frame.",
     "What the AI does, before the words say it: it links a new event report to related ones, under the label AI LINKS RELATED EVENT REPORTS.",
     "report card", "drops into its slot on the board", "Arizona",
     chars=[ai("Alaska", 1, "locks its reading frame on the new report")],
     props=[lab("lbl-links", "reports of unusual environmental events", "AI LINKS RELATED EVENT REPORTS", w(1, "22nd"))],
     sound=[sfx("paper card drop onto the board", w(1, "Arizona"), "The new report landing is the first event.", "paper")],
     caption="Arizona and Alaska", carry="The reading frame stays on the new card and the cut moves in on it.")
shot(1, "s1-b", 2.55, "V1Scan", "close", "close", "slow push in", "The report under the frame is the subject.",
     "Shows the AI reading one report, photo first and then the notes.",
     "Close on the new report, a bloom staining the water, the teal frame snapping shut around it and a read line passing down the photo while the note lines light teal.",
     "The AI reads both the photo and the written notes of a single report.",
     "AI reading frame", "snaps shut on the report", "aimed",
     chars=[ai("aimed AI", 1, "snaps shut and reads the report")],
     props=[lab("lbl-photo", "reports", "PHOTO AND FIELD NOTES", w(1, "unusual"))],
     caption="AI on event reports", carry="The lit notes hand off to the byline of the paper.",
     hold="The read line takes the whole sentence to pass down the report.")
shot(2, "s2-a", 7.5, "V1Authors", "medium", "medium", "slow pull back", "Showing the whole author list at once.",
     "Shows who wrote the paper and that Alaska is the smaller part.",
     "Under the paper's real title, seven author badges in a ring; two of them step outward and turn amber.",
     "The paper's full title, and the authors drawn as a ring with no lead.",
     "two author badges", "step out of the ring and turn amber", "two",
     props=[lab("lbl-seven", "seven listed authors", "SEVEN AUTHORS", w(2, "seven"))],
     sound=[sfx("soft pop as two badges step out", w(2, "two"), "The two Alaska authors separate from the rest.", "pop")],
     caption="Two of seven authors", carry="The two amber badges carry into the split.")
shot(2, "s2-b", 8.6, "V1Badge", "insert", "medium close", "creep in", "The split between the two groups is the point.",
     "Separates the five non Alaska authors from the two at the consortium.",
     "Five grey badges move left under ARIZONA STATE AND WOODWELL, the two amber badges hold right under ANCHORAGE, a dashed line between.",
     "The other five authors are at Arizona State and Woodwell, and the consortium sits in Anchorage.",
     "five grey badges", "move left across a dashed divider", "Alaska",
     props=[lab("lbl-az", "authors", "ARIZONA STATE AND WOODWELL", w(2, "Tribal")),
            lab("lbl-anc", "Alaska Native Tribal Health Consortium", "ANCHORAGE", w(2, "Consortium"))],
     caption="Two at ANTHC", carry="The amber of Alaska carries into the highlighted line of the abstract.",
     hold="The split holds while the consortium's full name is said.")
shot(3, "s3-a", 12.45, "V1Abstract", "close", "insert", "slow track left", "Reading along the abstract line.",
     "Shows that the dead whale is the abstract's own example, in its words.",
     "A close-up of the paper's abstract page, an amber highlighter sweeping across the line (e.g., a dead whale washed ashore in Alaska).",
     "It is the paper's own words, an e.g. in the abstract, not a reported event.",
     "highlighter", "sweeps across the example line", "example",
     props=[lab("lbl-abs", "the paper's own example", "FROM THE ABSTRACT", w(3, "paper's"))],
     caption="The paper's example", carry="The word Alaska in the line hands off to the map.")
shot(3, "s3-b", 14.1, "V1Coast", "overhead", "wide", "slow push in", "Alaska is drawn as the voice says it.",
     "Places the example in Alaska without inventing a site for it.",
     "An overhead outline of Alaska tracing itself from the house geography, an example report of a quiet shore dropping onto the map, then lifting off it toward the next frame.",
     "No site is named in the paper, so none is pinned on the map.",
     "Alaska coastline", "traces itself onto the board", "Alaska",
     props=[lab("lbl-site", "washed ashore", "SITE NOT NAMED", w(3, "ashore"))],
     sound=[sfx("card drop on the map", w(3, "ashore"), "The example report lands in Alaska.", "drop")],
     caption="Set in Alaska", carry="The report lifts off the map and lands where the next frame takes it apart.")
shot(4, "s4-a", 17.95, "V1Camera", "insert", "close", "pull back", "Revealing the fused row as it forms.",
     "Shows the first method, CAMERA, fusing a report's text and its photo.",
     "The lifted report splits into its notes card and its photo card, both held in view; on fuses tiles stream from each into the AI frame and build one row made of photo slices and note lines.",
     "The fused result is one row built from both the words and the picture, with both sources still in view.",
     "notes card and photo card", "stream into one row and fuse", "fuses",
     chars=[ai("fuses", 4, "fuses the notes and the photo into one row")],
     props=[lab("lbl-camera", "One method", "CAMERA", w(4, "images"))],
     sound=[sfx("whoosh as the two cards fuse", w(4, "fuses"), "The fusion is the method's single act.", "whoosh")],
     caption="Text plus images", carry="Cut on the finished row to a separate panel, the second method.")
shot(4, "s4-b", 20.7, "V1Astra", "medium", "medium", "slow push in", "The reordering list is the subject.",
     "Shows the second, separate method, ASTRA, reranking by place and time.",
     "A query report with a place pin and a clock beside a list of four candidates; on reranks the two with matching pin and clock rise to the top.",
     "Place and time decide which candidates move up, a separate step from the fusion.",
     "candidate list", "reorders with the near reports rising", "reranks",
     chars=[ai("reranks", 4, "reranks the candidate list")],
     props=[lab("lbl-astra", "another reranks", "ASTRA", w(4, "place"))],
     sound=[sfx("tick as the list reorders", w(4, "reranks"), "The rerank is the method's act.", "tick")],
     caption="Place and time", carry="The top two cards carry into the side by side rankings.")
shot(5, "s5-a", 24.0, "V1Race", "wide", "wide", "slow pull back", "Showing both rankings side by side.",
     "Sets up the authors' result as one query ranked two ways.",
     "A query report drops in above two columns of candidate reports, headed TEXT ONLY and TEXT AND IMAGES.",
     "The same query is ranked two ways, with no score drawn because the abstract gives none.",
     "query report", "drops in above both columns", "authors",
     props=[lab("lbl-same", "the authors report", "SAME QUERY, TWO RANKINGS", w(5, "report"))],
     caption="The authors report", carry="The cut moves in on the right column, which is about to move.")
shot(5, "s5-b", 25.1, "V1Race", "medium", "medium close", "creep in", "The column that moves is the subject.",
     "Shows the authors' result, the text and images ranking beating text only.",
     "Closer on the TEXT AND IMAGES column as its two amber matching reports rise to the top past a grey one.",
     "The matching reports rise only where the photo is read too.",
     "text and images column", "pulls the matching reports to the top", "outperforms",
     chars=[ai("outperforms", 5, "pulls the matching reports up")],
     caption="Beats text only AI", carry="The top match becomes the close up.")
shot(5, "s5-c", 26.75, "V1Match", "close", "close", "creep in", "The tie between query and match is the subject.",
     "Shows what ranking similar reports means on one pair.",
     "Close on the query report and its top match side by side; the AI frame settles on the match and a teal thread ties the two.",
     "A match is another report of the same kind of event, tied to the query.",
     "teal thread", "ties the query to its top match", "similar",
     chars=[ai("ranking", 5, "settles on the top match")],
     props=[lab("lbl-top", "similar reports", "TOP MATCH", w(5, "reports"))],
     caption="Similar reports", carry="The thread multiplies into the wall of linked reports.")
shot(6, "s6-a", 30.6, "V1Web", "wide", "wide", "hold", "Holding the payoff still so it reads.",
     "Pays off with the wall of reports linked, stamped as a research framework, then settles back to the first frame.",
     "The first frame's wall of report cards, now tied by teal threads, a RESEARCH FRAMEWORK stamp landing over it, then the threads letting go and the card lifting as in frame 0.",
     "It is a framework in a paper, tested on LEO Network data, not a tool in use.",
     "research framework stamp", "lands over the linked wall", "framework",
     props=[lab("lbl-leo", "data from the Local Environmental Observer Network", "TESTED ON LEO NETWORK DATA", w(6, "Local"))],
     sound=[sfx("rubber stamp on the board", w(6, "framework"), "The stamp is the film's verdict.", "stamp")],
     caption="A research framework", carry="The wall settles into frame 0's wall and lifted card, so the film loops.",
     hold="payoff: the stamped, linked wall holds from framework to the last word before it settles.")

ACCENT = {1: "Arizona", 2: "two", 3: "Alaska", 4: "fuses", 5: "outperforms", 6: "framework"}
CLAIMS = {1: ["C01", "C10", "C11", "C13"], 2: ["C12", "C10", "C11"], 3: ["C09"], 4: ["C04", "C05", "C06"],
          5: ["C07"], 6: ["C08", "C18"]}
BEATS = [("b1", "Arizona and Alaska researchers aimed AI at reports of unusual environmental events.", "BUT", [1]),
         ("b2", "Only two of the seven authors work at the consortium.", "BUT", [2]),
         ("b3", "Yet its example is set in Alaska, and its two methods read a report's text, images, place and time.", "THEREFORE", [3, 4]),
         ("b4", "Reading text and images together is why, the authors report, it outperforms text only AI.", "BUT", [5]),
         ("b5", "Still, it is a research framework tested on LEO Network data.", "END", [6])]

TRANS = {"s1-b": "cut on action", "s2-a": "J cut under the voice", "s2-b": "match cut on the amber badges",
         "s3-a": "J cut under the voice", "s3-b": "match cut on the word Alaska", "s4-a": "J cut under the voice",
         "s4-b": "cut on action", "s5-a": "J cut under the voice", "s5-b": "cut on action", "s5-c": "cut on action", "s6-a": "J cut under the voice"}
length = 36.6  # deck_reel needs the last take plus 0.3s before a 1.0s tail
starts = [s["start_s"] for s in S] + [length]
lines_out = {}
for i, s in enumerate(S):
    dur = round(starts[i + 1] - s["start_s"], 3)
    li = s["line"]
    o = {"shot_id": s["shot_id"], "start_s": s["start_s"], "duration_s": dur, "purpose": s["purpose"],
         "what_the_viewer_sees": s["sees"], "what_it_adds_beyond_the_words": s["adds"],
         "action": {"who": s["who"], "verb": s["verb"], "peak_s": s["peak_s"], "peak_word": s["peak_word"]},
         "characters": s["chars"], "props_and_labels": s["props"],
         "camera": {"angle": s["angle"], "move": s["move"], "motivated_by": s["motivated"], "easing": "ease in out"},
         "carry_into_next_cut": s["carry"], "transition": s["transition"], "sound": s["sound"],
         "caption_chunk": s["caption"], "framing": s["framing"], "scene": "v1"}
    o["transition"] = TRANS.get(s["shot_id"], s["transition"])
    o.update(s["extra"])
    lines_out.setdefault(li, []).append(o)

beats = []
for bid, summ, link, lis in BEATS:
    ls = []
    for li in lis:
        L = LINES[li - 1]
        ls.append({"line_id": f"l{li}", "text": L["text"], "start_s": L["start_s"], "end_s": L["end_s"],
                   "accent_word": ACCENT[li], "accent_word_s": est(li, ACCENT[li]), "claim_ids": CLAIMS[li],
                   "shots": lines_out[li]})
    beats.append({"beat_id": bid, "summary": summ, "link_to_next": link, "lines": ls})

old = {}
pp = B / "scene_plan.json"
if pp.exists():
    old = json.load(open(pp))
plan = {
    "film_id": ED, "edition": ED, "fps": 30, "planned_utc": "2026-12-27T07:30:00Z",
    "proposition": "A journal paper by Arizona and Alaska researchers built AI that links reports of unusual environmental events by meaning, place and time, and it is still a research framework.",
    "payoff_frame": "The wall of field reports tied by teal threads under a RESEARCH FRAMEWORK stamp.",
    "hook_question": "What does this AI actually do with reports of unusual events?",
    "hook_answered_at_s": w(4, "fuses"),
    "voice": {"sha256": T["voice_sha256"], "timing": f"out/{ED}/room/voice_timing.json", "lead_s": T["lead_s"], "gap_s": T["gap_s"]},
    "stake": {"words": "Arizona and Alaska", "on_screen_s": w(1, "Arizona"), "shot_id": "s1-a"},
    "protagonist": {"cast_id": "ai-model", "named_in_line": "l1", "objective": "Link each report to the reports most like it.",
                    "obstacle": "Reports differ in words, photos, places and dates."},
    "cast": [{"cast_id": "ai-model", "role": "the AI framework the paper describes, drawn as a teal reading frame", "named_in_line": "l1", "named_words": "AI"}],
    "beats": beats,
    "music": old.get("music") or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": True, "real_ending": True},
    "ending": {"last_line_id": "l6", "loops_to_frame_0": "The wall of report cards settles back to frame 0, threads released and the same card lifted, under the teal reading frame."},
    "length_s": length,
    "key_idea_metaphors": {"candidates": [
        "A wall of field report cards tied by threads, the AI as a reading frame (chosen: it is the data itself)",
        "A librarian shelving reports by place and time (rejected: a stock person)",
        "A sorting machine with two conveyor belts (rejected: draws one pipeline, the methods are separate)"],
        "chosen": 0},
    "notes": "Weighed three metaphors; chose the report wall. CAMERA and ASTRA are drawn as two separate panels with no arrow between. No whale is drawn; the example is shown as the abstract's own words. No site pinned on the map (the paper names none). No scores, counts or dataset size.",
}
json.dump(plan, open(pp, "w"), indent=1, ensure_ascii=False)

# kit: one scene of invisible markers so every custom shot has a scene event peaking inside it.
events = []
for s in S:
    occ = {}
    events.append({"prop": "mk", "act": "show", "at": {"line": f"l{s['line']}", "word": s["peak_word"]}})
kit = {"scenes": {"v1": {"set": "office", "set_args": {}, "actors": [],
                         "props": [{"id": "mk", "type": "chip", "x": -4000, "y": -4000, "args": {"text": "mark"}}],
                         "events": events}},
       "shots": {s["shot_id"]: {"scene": "v1", "component": s["component"]} for s in S},
       "captions": False, "tag": "",
       "grade": {"warmth": 0.04, "vignette": 0.45, "grain": 0.05, "bloom": 0.35}}
json.dump(kit, open(B / "kit.json", "w"), indent=1)
print("ok", len(S), "shots", length)
