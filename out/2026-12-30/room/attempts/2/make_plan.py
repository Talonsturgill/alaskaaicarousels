"""Builds room/scene_plan.json and room/kit.json for deck Reel No.149 (2026-12-30) from voice_timing.json.
Run: python3 out/2026-12-30/room/make_plan.py  (then scene_plan.py validate, video_kit.py music)."""
import json, os, datetime

ROOM = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(ROOM, 'voice_timing.json')))
N = json.load(open(os.path.join(ROOM, 'narration.json')))
LENGTH = 36.5
WORDS = T['words']


def w(line, word, occ=1):
    hits = [x for x in WORDS if x['line'] == line and x['norm'] == word.lower()]
    return round(hits[occ - 1]['start_s'], 3)


def sfx(what, at, why, kind):
    return [{"type": "sfx", "what": what, "at_s": at, "why": why, "kind": kind, "gain_db": -26}]


def cam(angle, move, why):
    return {"angle": angle, "move": move, "motivated_by": why, "easing": "standard"}


def shot(sid, start, end, framing, purpose, sees, adds, who, verb, peak, peak_word, props, camera, carry,
         caption, sound=None, chars=None, hold=None):
    s = {"shot_id": sid, "start_s": start, "duration_s": round(end - start, 3), "framing": framing, "scene": "desk",
         "purpose": purpose, "what_the_viewer_sees": sees, "what_it_adds_beyond_the_words": adds,
         "action": {"who": who, "verb": verb, "peak_s": peak, "peak_word": peak_word},
         "characters": chars or [], "props_and_labels": props, "camera": camera,
         "carry_into_next_cut": carry, "transition": "cut", "sound": sound or [], "caption_chunk": caption}
    if hold:
        s["hold"] = hold
    return s


def char(cid, words, verb, peak, objective, obstacle, entrance, why):
    return {"cast_id": cid, "acts_on_words": words, "verb": verb, "peak_s": peak, "objective": objective,
            "obstacle": obstacle, "entrance": entrance, "entrance_why": why}


L = T['lines']
OBJ = "carry the beluga science into the state's lease decision"
OBS = "the decision finds nothing in it that justifies a supplement"

cuts = {"s1-a": 0.0, "s1-b": 1.5, "s1-c": 3.75, "s2-a": 6.0, "s2-b": 8.25, "s3-a": 11.25, "s3-b": 13.5,
        "s4-a": 18.0, "s4-b": 19.5, "s5-a": 24.0, "s5-b": 28.5, "s6-a": 30.75, "s6-b": 32.25}
order = list(cuts)
end = {k: (cuts[order[i + 1]] if i + 1 < len(order) else LENGTH) for i, k in enumerate(order)}
CM = "The protagonist, the one Fish and Game comment folder, acts here."

S = {}
S["s1-a"] = shot("s1-a", 0.0, end["s1-a"], "wide",
    "Opens in the living water: a large beluga moving through silty Cook Inlet water past a listening mooring.",
    "Frame 0 underwater in warm silt green: a white beluga about 840 px long swims left through drifting silt and light shafts. At right a generic mooring line rises to a manila float with a hydrophone midway, labelled ILLUSTRATIVE MOORING. ONE FISH AND GAME COMMENT types in word by word on One, Fish and comment, and on comment rings spread from the hydrophone as it hears the whale.",
    "That belugas are studied by listening, with a hydrophone on a mooring, drawn as illustrative, before any paper is named.",
    "hydrophone", "hears the beluga, rings spreading", w(0, 'comment'), "comment",
    [{"id": "count_line", "carries_words": "One Fish and Game comment", "text_on_screen": "ONE FISH AND GAME COMMENT"},
     {"id": "mooring_tag", "carries_words": "comment", "text_on_screen": "ILLUSTRATIVE MOORING"},
     {"id": "beluga", "carries_words": "comment"}],
    cam("wide", "push in, creep", "The whale swims toward frame left, so the lens leans in with it."),
    "The whale swims up out of frame; the cut meets it at the surface.", "One Fish and Game",
    sfx("soft sonar ping as the hydrophone hears the call", w(0, 'comment'), "The listening idea lands on frame one.", "beep"))
S["s1-b"] = shot("s1-b", cuts["s1-b"], end["s1-b"], "medium",
    "Names the stake on screen, the Cook Inlet oil and gas lease sales, over a surfacing beluga.",
    "At the silty surface under a warm sky, the mooring's float bobs; on beluga the whale's white back arcs out of the water. A dark band reads COOK INLET on Cook and OIL AND GAS LEASE SALES just after Inlet; ENDANGERED lands under it after beluga.",
    "That the decision is about oil and gas lease sales in the same water, and that the whale is endangered.",
    "beluga", "surfaces, its back arcing out of the water", w(0, 'beluga'), "beluga",
    [{"id": "stake_place", "carries_words": "Cook Inlet", "text_on_screen": "COOK INLET", "at_s": w(0, 'cook')},
     {"id": "stake_sales", "carries_words": "Cook Inlet", "text_on_screen": "OIL AND GAS LEASE SALES", "at_s": round(w(0, 'inlet') + 0.15, 3)},
     {"id": "endangered", "carries_words": "beluga", "text_on_screen": "ENDANGERED", "at_s": round(w(0, 'beluga') + 0.2, 3)}],
    cam("medium", "creep", "The surface is wide and calm, so the camera barely creeps toward the whale."),
    "The whale dives; the cut drops low onto the desk where the state writes about it.", "Cook Inlet beluga",
    None)
S["s1-c"] = shot("s1-c", cuts["s1-c"], end["s1-c"], "close",
    "Lands the comment folder on the state's decision page, seen from a low angle across the desk.",
    "Low angle across a steel desk: the decision's first page recedes, DIVISION OF OIL AND GAS and Decision across its top. The manila comment folder with its FISH AND GAME tag swings in from above and lands on the page on decision.",
    "Which office decides (the Division of Oil and Gas) and that the comment now physically sits inside its decision.",
    "comment folder", "lands on the decision page", w(0, 'decision'), "decision",
    [{"id": "division", "carries_words": "state lease decision", "text_on_screen": "DIVISION OF OIL AND GAS"},
     {"id": "decision_word", "carries_words": "decision", "text_on_screen": "Decision"},
     {"id": "folder_tag", "carries_words": "decision", "text_on_screen": "FISH AND GAME"}],
    cam("close", "creep", "The folder lands toward the lens, so the camera holds low and creeps."),
    "The folder is on the decision; the cut looks over a reader's shoulder at its list.", "a state lease decision",
    None,
    [char("comment", "decision", "lands on the decision page", w(0, 'decision'), OBJ, OBS, "E3",
          "It falls into frame already tagged, carried from the water.")])
S["s2-a"] = shot("s2-a", cuts["s2-a"], end["s2-a"], "medium",
    "Counts the decision's own list of the comment's publications to fifteen, over a reader's shoulder.",
    "Over a dark shoulder and head in the foreground, a page headed LISTED IN THE DECISION; on lists fifteen rows cascade down it as a red pencil runs down them; on fifteen a red 15 and PUBLICATIONS land in the margin; on cited a band reads CITED IN THE COMMENT.",
    "Whose list it is (the decision's), and that the fifteen are the ones the comment cited.",
    "reader's pencil", "runs down the rows to fifteen", w(1, 'fifteen'), "fifteen",
    [{"id": "list_head", "carries_words": "the decision lists", "text_on_screen": "LISTED IN THE DECISION"},
     {"id": "count", "carries_words": "fifteen publications", "text_on_screen": "15 PUBLICATIONS"},
     {"id": "cited", "carries_words": "cited in it", "text_on_screen": "CITED IN THE COMMENT", "at_s": w(1, 'cited')}],
    cam("pov", "creep", "We read along with the reader, so the camera stays behind the shoulder and creeps."),
    "The pencil stops at the foot of the list; the cut goes eye level on two of its rows.", "fifteen publications",
    None)
S["s2-b"] = shot("s2-b", cuts["s2-b"], end["s2-b"], "insert",
    "Ticks two kinds of source on the list, a journal paper and a federal review, at eye level.",
    "Eye level, close on two rows of the list: on journal a red tick marks the row in italic Marine Mammal Science; on federal a tick marks a row carrying a round seal.",
    "The journal's real name, Marine Mammal Science, which the line does not say.",
    "red tick", "marks the federal review row", w(1, 'federal') + 0.05, "federal",
    [{"id": "journal", "carries_words": "journal papers", "text_on_screen": "Marine Mammal Science", "at_s": w(1, 'journal')},
     {"id": "seal", "carries_words": "federal review"}],
    cam("insert", "creep", "Two rows only, so the camera creeps to keep both readable."),
    "The journal row is the one that rises in the next cut.", "from journal papers")
S["s3-a"] = shot("s3-a", cuts["s3-a"], end["s3-a"], "close",
    "Lifts one of the fifteen off the list and shows the paper's own words for what it built.",
    "On describes one card rises off the dimmed list, tagged ONE OF FIFTEEN. On deep a highlighter sweeps the paper's phrase, an open source / deep learning / framework, in large type; a dark band under it reads THE PAPER'S OWN WORDS.",
    "That the phrase is the paper's own, not the state's, and that this card is one of fifteen, never singled out by DNR.",
    "paper card", "rises off the list", w(2, 'describes') + 0.05, "describes",
    [{"id": "one_of", "carries_words": "one", "text_on_screen": "ONE OF FIFTEEN"},
     {"id": "phrase", "carries_words": "open source deep learning framework", "text_on_screen": "an open source deep learning framework", "at_s": w(2, 'deep')},
     {"id": "own_words", "carries_words": "describes", "text_on_screen": "THE PAPER'S OWN WORDS"}],
    cam("close", "push in, creep", "The card comes toward the viewer, so the lens leans in to read it."),
    "The highlighted framework hands over to the framework itself at work underwater.", "deep learning framework")
S["s3-b"] = shot("s3-b", cuts["s3-b"], end["s3-b"], "wide",
    "Shows the framework doing its job underwater: boxing beluga calls inside vessel noise for over two seconds.",
    "Back underwater at the mooring, a smaller beluga swims behind; a hydrophone cable feeds a dark panel where a sound picture scrolls past a red reading line. On hear a manila box snaps around a white beluga whistle, BELUGA CALL; a broad noise band passes unboxed; after whales a second box snaps on. ILLUSTRATIVE, NOT STUDY DATA at the top.",
    "What hearing belugas means in practice, a call picked out of noise, and that the picture is illustrative.",
    "detector box", "snaps around a beluga whistle", w(2, 'hear'), "hear",
    [{"id": "call_box", "carries_words": "hear", "text_on_screen": "BELUGA CALL"},
     {"id": "illus", "carries_words": "built to hear", "text_on_screen": "ILLUSTRATIVE, NOT STUDY DATA"}],
    cam("wide", "hold", "The sound moves past the reading line, so the camera holds to keep the line fixed."),
    "The calls scroll out; the cut rises out of the water to the decision's pages.", "built to hear belugas",
    sfx("soft beep as the detector box snaps onto the call", w(2, 'hear'), "The framework finds a beluga call.", "beep"),
    [char("framework", "hear", "snaps a box around each beluga call", w(2, 'hear'),
          "pick beluga calls out of a noisy inlet", "vessel noise covers the calls", "E3",
          "It is already running when the shot opens, mid scroll.")])
S["s3-b"]["hold"] = "holds 4.5 s on the detector at work, two calls boxed"
S["s4-a"] = shot("s4-a", cuts["s4-a"], end["s4-a"], "overhead",
    "Lays out the decision's four pages under THE DECISION and reads them in order with a lens.",
    "Overhead on the desk: THE DECISION over its four pages in a two by two grid. On read a reading lens lands on the first page and travels across all four in order.",
    "That the document searched is DNR's decision, not the paper, and that it is short enough to read whole.",
    "reading lens", "travels across the four pages", w(3, 'read') + 0.05, "read",
    [{"id": "doc", "carries_words": "four pages", "text_on_screen": "THE DECISION"}],
    cam("overhead", "creep", "All four pages must stay in frame, so the camera only creeps."),
    "The lens finishes on the last page; the cut lands on the search card that reports what it found.", "all four pages")
S["s4-b"] = shot("s4-b", cuts["s4-b"], end["s4-b"], "medium",
    "Builds one search card, term by term on its word, each term not found in the decision's text.",
    "Eye level on one manila card on twine headed IN THE DECISION'S TEXT; on AI the row AI lands and NOT FOUND follows in red; on machine MACHINE LEARNING lands, NOT FOUND; on deep DEEP LEARNING lands, NOT FOUND, while the camera pushes slowly in on the whole card.",
    "That each term was looked for separately in DNR's own text, and the paper's own term is the last one missing.",
    "search card", "fills row by row, each not found", w(3, 'ai'), "AI",
    [{"id": "card_head", "carries_words": "find the words", "text_on_screen": "IN THE DECISION'S TEXT", "at_s": round(w(3, 'find') - 0.1, 3)},
     {"id": "row_ai", "carries_words": "AI", "text_on_screen": "AI NOT FOUND"},
     {"id": "row_ml", "carries_words": "machine learning", "text_on_screen": "MACHINE LEARNING NOT FOUND", "at_s": w(3, 'machine')},
     {"id": "row_dl", "carries_words": "deep learning", "text_on_screen": "DEEP LEARNING NOT FOUND", "at_s": w(3, 'deep')}],
    cam("medium", "push in, slow", "The card fills as the line runs, so one slow push carries the build."),
    "The finished card hands over to what the director did write.", "not find the words",
    None,
    hold="one build, 4.6 s on one card, the last row holds 1.1 s")
S["s5-a"] = shot("s5-a", cuts["s5-a"], end["s5-a"], "medium",
    "Shows one answer laid over the whole comment: fifteen loose cards gathered under one clip for the first time.",
    "Eye level on the open manila folder, fifteen cards fanned loose, FISH AND GAME tag swinging. On director a band reads DIRECTOR, DIVISION OF OIL AND GAS. On whole the cards gather square and a black binder clip closes on them for the first time. On strengthen a strip reads \"will strengthen future decisions\".",
    "Who the director is (the Division of Oil and Gas's), and that the answer covers all fifteen together, in the decision's own words.",
    "binder clip", "closes on all fifteen cards", w(4, 'whole'), "whole",
    [{"id": "director_gloss", "carries_words": "the director", "text_on_screen": "DIRECTOR, DIVISION OF OIL AND GAS", "at_s": w(4, 'director')},
     {"id": "folder_tag", "carries_words": "whole comment", "text_on_screen": "FISH AND GAME"},
     {"id": "quote", "carries_words": "strengthen future decisions", "text_on_screen": "\"will strengthen future decisions\"", "at_s": w(4, 'strengthen')}],
    cam("medium", "creep", "The clip is the answer, so the lens creeps in while it closes."),
    "The clipped comment is carried to page four in the next cut.", "the whole comment",
    sfx("clip snaps shut on the gathered cards", w(4, 'whole'), "One answer closes over everything at once.", "hit"),
    [char("comment", "whole comment", "gathers under one clip", w(4, 'whole'), OBJ, OBS, "E3",
          "The same folder, open on the desk.")])
S["s5-a"]["hold"] = "holds 2.2 s on the clipped stack and the quote after whole"
S["s5-b"] = shot("s5-b", cuts["s5-b"], end["s5-b"], "close",
    "Lands the decision on page four: the stamp NO SUPPLEMENT beside the clipped comment, then lifts clear.",
    "Low angle on page four headed THE DECISION, the clipped comment folder lying at its top right. On supplement a stamp drops, presses NO SUPPLEMENT in red, jolting the folder, and lifts clear in 0.2 s; under it TO THE FINAL BEST INTEREST FINDING lands and holds, all readable.",
    "What a supplement would have been, a change to the final best interest finding, and that the comment is the thing it lands on.",
    "stamp", "presses NO SUPPLEMENT onto page four", w(4, 'supplement'), "supplement",
    [{"id": "page_head", "carries_words": "justifies", "text_on_screen": "THE DECISION"},
     {"id": "stamp", "carries_words": "no supplement", "text_on_screen": "NO SUPPLEMENT"},
     {"id": "gloss", "carries_words": "supplement", "text_on_screen": "TO THE FINAL BEST INTEREST FINDING", "at_s": round(w(4, 'supplement') + 0.35, 3)}],
    cam("close", "creep", "The stamp is the answer to the hook, so the camera stays close and low on it."),
    "The stamp is gone; the cut finds the clipped comment at the file shelf.", "no supplement",
    sfx("rubber stamp press on paper", w(4, 'supplement'), "The decision lands, the hook is answered.", "stamp"),
    [char("comment", "supplement", "is jolted flat under the stamp's press", w(4, 'supplement'), OBJ, OBS, "E3",
          "It lies on the page already, carried from the folder.")])
S["s6-a"] = shot("s6-a", cuts["s6-a"], end["s6-a"], "wide",
    "Files the clipped comment at eye level: it drops into the shelf box marked for the next finding.",
    "Eye level at a file shelf of manila boxes; the open box at centre is labelled NEW BEST INTEREST FINDING. The clipped comment folder drops into it on file and settles with a small bounce.",
    "That the next document is a new best interest finding, and that the comment is kept whole.",
    "comment folder", "drops into the box", w(5, 'file'), "file",
    [{"id": "box_label", "carries_words": "file", "text_on_screen": "NEW BEST INTEREST FINDING"}],
    cam("wide", "creep", "The drop needs a still frame to read as weight, so the camera barely creeps."),
    "The comment is in the box; the cut moves in on the same box.", "stays on file",
    sfx("folder drops into the box", w(5, 'file'), "The comment is kept.", "drop"),
    [char("comment", "file", "drops into the box", w(5, 'file'), OBJ, OBS, "E3",
          "It falls in from the top of frame, already clipped.")])
S["s6-b"] = shot("s6-b", cuts["s6-b"], end["s6-b"], "medium",
    "Closes the same box over the comment and holds the payoff: retained and reviewed for the next finding.",
    "Closer on the same box at eye level, the folder's top inside. On drafts the lid comes down and closes the box over the comment; a tag on the lid reads RETAINED AND REVIEWED and the frame holds on the closed box and its label NEW BEST INTEREST FINDING.",
    "The decision's own words for what happens to the comment, retained and reviewed, shut in one box.",
    "box lid", "closes over the comment", w(5, 'drafts'), "drafts",
    [{"id": "lid_tag", "carries_words": "review", "text_on_screen": "RETAINED AND REVIEWED", "at_s": round(w(5, 'drafts') + 0.2, 3)},
     {"id": "box_label", "carries_words": "finding", "text_on_screen": "NEW BEST INTEREST FINDING"}],
    cam("medium", "creep", "The box is the payoff, so the lens creeps toward it and holds."),
    "The closed box holds to the last frame; the loop goes back to the water the comment came from.", "its next Cook Inlet finding",
    sfx("lid thump as the box closes", w(5, 'drafts'), "The comment is filed.", "hit"),
    [char("comment", "drafts", "is shut in the box under its lid", w(5, 'drafts'), OBJ, OBS, "E3",
          "It is already in the box from the drop.")],
    hold="payoff hold, 3.25 s on the closed box after the lid lands")

acc = [("beluga", 0), ("fifteen", 1), ("hear", 2), ("ai", 3), ("whole", 4), ("file", 5)]
shots_by_line = {0: ["s1-a", "s1-b", "s1-c"], 1: ["s2-a", "s2-b"], 2: ["s3-a", "s3-b"], 3: ["s4-a", "s4-b"],
                 4: ["s5-a", "s5-b"], 5: ["s6-a", "s6-b"]}
claims = [["S01-C01", "S01-C04", "S01-C06", "S01-C07"], ["S01-C08", "S01-C07", "S01-C09"], ["S01-C09", "S01-C10"], ["S01-C18"],
          ["S01-C12", "S01-C02", "S01-C03"], ["S01-C13"]]
B = json.load(open(os.path.join(ROOM, 'beats.json')))['beats']
beats = []
for i, b in enumerate(B):
    Ln = L[i]
    aw, _ = acc[i]
    line = {"line_id": f"l{i+1}", "text": Ln['text'], "start_s": Ln['start_s'], "end_s": Ln['end_s'],
            "accent_word": {"ai": "AI"}.get(aw, aw), "accent_word_s": w(i, aw), "claim_ids": claims[i],
            "shots": [S[k] for k in shots_by_line[i]]}
    beats.append({"beat_id": f"b{i+1}", "summary": b['summary'], "link_to_next": b.get('link_to_next') or "END",
                  "lines": [line]})

old = {}
pp = os.path.join(ROOM, 'scene_plan.json')
if os.path.exists(pp):
    old = json.load(open(pp)).get('music', {})
plan = {
    "film_id": "deck-2026-12-30-no149", "edition": "2026-12-30", "fps": 30,
    "planned_utc": datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    "proposition": json.load(open(os.path.join(ROOM, 'brief.json')))['proposition'],
    "payoff_frame": B and json.load(open(os.path.join(ROOM, 'beats.json')))['payoff_frame'],
    "hook_question": "What did one beluga science comment change in the state's Cook Inlet lease decision?",
    "hook_answered_at_s": w(4, 'supplement'),
    "voice": {"sha256": T['voice_sha256'], "timing": "voice_timing.json", "lead_s": T['lead_s'], "gap_s": T['gap_s']},
    "stake": {"words": "Cook Inlet", "on_screen_s": w(0, "cook"), "shot_id": "s1-b"},
    "protagonist": {"cast_id": "comment", "named_in_line": "l1", "objective": OBJ, "obstacle": OBS},
    "cast": [{"cast_id": "comment", "role": "the one ADF&G comment, a clipped stack of fifteen publications", "named_in_line": "l1", "named_words": "Fish and Game comment"},
             {"cast_id": "framework", "role": "the paper's open source deep learning framework that listens for belugas", "named_in_line": "l3", "named_words": "deep learning framework"}],
    "key_idea_metaphors": {"candidates": ["a chain of custody: the comment as a clipped evidence stack carried from the water to the file box",
                                          "a search that comes back empty: three slips marked NOT FOUND",
                                          "one clip over fifteen cards: one answer for the whole comment"],
                           "chosen": "a chain of custody"},
    "notes": "Replan after the panel (round room, 2026-12-31): out of the overhead desk into the water, the surface, low angles, over a shoulder and the file shelf; 13 shots, 36.5 s (the last take needs 1.3 s after it). Weighed three pictures for the key idea (chain of custody, empty searches, one clip); the film uses all three in order. LIMIT 2: the clip holds all fifteen evenly; no shot shows DNR picking out the beluga card. The mooring and spectrogram are labelled illustrative. Look: SILT NOON, warm silt grounds, paper and beluga carry the light.",
    "beats": beats,
    "music": old or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": True},
    "ending": {"last_line_id": "l6", "loops_to_frame_0": "The closed box holds the comment that frame 0 introduced in the water: the film loops from the filed comment back to the beluga and the mooring that heard it."},
    "length_s": LENGTH,
}
json.dump(plan, open(pp, 'w'), indent=1, ensure_ascii=False)

kit = {"scenes": {"desk": {"set": "office", "set_args": {}, "actors": [],
                           "props": [{"id": f"m{i}", "type": "chip", "x": 540, "y": 700, "args": {"text": "MARK"}} for i in range(len(order))],
                           "events": []}},
       "shots": {k: {"scene": "desk", "component": "V0Chain"} for k in order},
       "captions": True, "tag": "",
       "grade": {"warmth": 0.07, "vignette": 0.45, "grain": 0.05, "bloom": 0.3}}
# one acting mark per shot, keyed to that shot's peak word, so every shot has an event inside it
for i, k in enumerate(order):
    s = S[k]
    li = int(k[1]) - 1
    word = s['action']['peak_word']
    kit['scenes']['desk']['events'].append({"prop": f"m{i}", "act": "show", "at": {"line": f"l{li+1}", "word": word}})
json.dump(kit, open(os.path.join(ROOM, 'kit.json'), 'w'), indent=1)
print('plan', pp, 'shots', len(order))
