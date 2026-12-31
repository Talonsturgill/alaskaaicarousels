"""Builds room/scene_plan.json and room/kit.json for deck Reel No.149 (2026-12-30) from voice_timing.json.
Fix after the judge's look 2 (brief 5-4l). Run: python3 out/2026-12-30/room/make_plan.py
(then scene_plan.py validate, video_kit.py music --no-log with --voice, validate again)."""
import json, os, datetime

ROOM = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(ROOM, 'voice_timing.json')))
LENGTH = 37.0
WORDS = T['words']
# Line spans: start within 0.10 of the first word, end within 0.10 of the last word's end, so every take
# laid at its start ends inside end_s + 0.15 (prep) and has its take + 0.30 s before the next start (voice).
SPANS = [(0.15, 5.305), (6.16, 11.555), (11.93, 17.195), (17.62, 24.255), (24.65, 30.375), (31.09, 35.565)]


def w(line, word, occ=1):
    hits = [x for x in WORDS if x['line'] == line and x['norm'] == word.lower()]
    return round(hits[occ - 1]['start_s'], 3)


def fx(what, at, why, kind):
    return {"type": "sfx", "what": what, "at_s": at, "why": why, "kind": kind, "gain_db": -26}


def amb(what, at, dur, why):
    return {"type": "ambience", "what": what, "at_s": at, "duration_s": dur, "why": why}


def cam(angle, move, why):
    return {"angle": angle, "move": move, "motivated_by": why, "easing": "standard"}


def lab(pid, words, text=None, at=None):
    d = {"id": pid, "carries_words": words}
    if text:
        d["text_on_screen"] = text
    if at is not None:
        d["at_s"] = at
    return d


def char(cid, words, verb, peak, objective, obstacle, entrance, why):
    return {"cast_id": cid, "acts_on_words": words, "verb": verb, "peak_s": peak, "objective": objective,
            "obstacle": obstacle, "entrance": entrance, "entrance_why": why}


cuts = {"s1-a": 0.0, "s1-b": 1.5, "s1-c": 3.75, "s2-a": 6.0, "s2-b": 9.0, "s3-a": 12.0, "s3-b": 13.5,
        "s4-a": 17.25, "s4-b": 19.5, "s5-a": 24.75, "s5-b": 26.25, "s5-c": 29.25, "s6-a": 30.75, "s6-b": 33.0}
order = list(cuts)
end = {k: (cuts[order[i + 1]] if i + 1 < len(order) else LENGTH) for i, k in enumerate(order)}
SCENE = {"s1-a": "water", "s1-b": "surface", "s1-c": "desk", "s2-a": "desk", "s2-b": "desk", "s3-a": "desk",
         "s3-b": "water", "s4-a": "desk", "s4-b": "desk", "s5-a": "desk", "s5-b": "desk", "s5-c": "desk",
         "s6-a": "shelf", "s6-b": "shelf"}
FRAMING = {"s1-a": "wide", "s1-b": "medium", "s1-c": "close", "s2-a": "overhead", "s2-b": "insert", "s3-a": "close",
           "s3-b": "wide", "s4-a": "overhead", "s4-b": "medium", "s5-a": "close", "s5-b": "insert", "s5-c": "close",
           "s6-a": "wide", "s6-b": "medium"}


def shot(sid, purpose, sees, adds, who, verb, peak, peak_word, props, camera, carry, caption,
         sound=None, chars=None, hold=None):
    s = {"shot_id": sid, "start_s": cuts[sid], "duration_s": round(end[sid] - cuts[sid], 3),
         "framing": FRAMING[sid], "scene": SCENE[sid], "purpose": purpose, "what_the_viewer_sees": sees,
         "what_it_adds_beyond_the_words": adds,
         "action": {"who": who, "verb": verb, "peak_s": peak, "peak_word": peak_word},
         "characters": chars or [], "props_and_labels": props, "camera": camera,
         "carry_into_next_cut": carry, "transition": "cut", "sound": sound or [], "caption_chunk": caption}
    if hold:
        s["hold"] = hold
    return s


S = {}
S["s1-a"] = shot("s1-a",
    "Raises the question at frame 0 and drops the one comment into the whale's own water.",
    "Frame 0 underwater in warm silt: the deck's own beluga (a render of the deck's belugaLive animal, melon, small dark eye, mouth line and back ridge readable) about 900 px long swims left over a rippled sand floor through light shafts and drifting silt, whole in frame, its flukes beating. A dark band at the top asks WHAT WILL THE STATE DO WITH IT? On comment a manila folder with a FISH AND GAME tag sinks into the water beside the whale, one signal. On endangered the whale flicks its flukes and veers down, away from the folder dropping into its path.",
    "Whose comment it is (Fish and Game, on the folder's tag) and an open question the film must answer.",
    "comment folder", "sinks into the water beside the whale", w(0, 'comment'), "comment",
    [lab("question", "One comment", "WHAT WILL THE STATE DO WITH IT?"),
     lab("folder_tag", "comment", "FISH AND GAME")],
    cam("wide", "creep", "The whale swims across a wide frame, so the lens only creeps with it."),
    "The whale swims up out of frame; the cut meets its back at the surface.", "One comment put endangered",
    None,
    [char("comment", "comment", "sinks into the water beside the whale", w(0, 'comment'),
          "reach the whales it speaks for", "the silt current pulls it down and away", "E1",
          "It is already falling at the top of frame as the shot opens, a moving hold that lands on its word."),
     char("beluga", "endangered", "flicks its flukes and veers down", round(w(0, 'endangered') + 0.05, 3),
          "keep swimming its own water on course", "a strange folder sinks into its path", "E1",
          "Already swimming when the shot opens.")])
S["s1-b"] = shot("s1-b",
    "Names the stake on screen, Cook Inlet's areawide lease sales, over the beluga surfacing to breathe at the ice.",
    "The deck's own surface plate, cleaned of its tag: grey water among ice floes off a low far shore, a bare floe in front. On Cook a dark band reads COOK INLET AREAWIDE. On belugas the same beluga breaks the surface between the floes head first, melon and dark eye out of the water, back ridge rolling after it, then slides under again, leaving a ring of wash.",
    "That the decision covers the whole areawide sale tracts in this water, and the whale lives there.",
    "beluga", "surfaces to breathe between the ice floes", w(0, 'belugas'), "belugas",
    [lab("stake_place", "Cook Inlet", "COOK INLET AREAWIDE", w(0, 'cook'))],
    cam("medium", "creep", "The surface is calm and wide, so the camera barely creeps toward the whale."),
    "The back slides under; the cut drops low onto the desk where the state writes about it.", "Cook Inlet belugas",
    [amb("underwater hush from s1-a trails 0.5 s past the cut, alone with voice and music; the surface wash enters only as it ends (L cut)", cuts["s1-b"], 0.5,
         "The water carries across the change of place.")],
    [char("beluga", "belugas", "surfaces to breathe between the ice floes", w(0, 'belugas'),
          "take a breath at the surface", "ice floes crowd the open water", "E1",
          "It is already rising under the water as the shot opens.")])
S["s1-c"] = shot("s1-c",
    "Lands the wet comment folder on the oil and gas division's decision page, low across the desk.",
    "Low angle across a steel desk under one light: the decision's first page recedes, DIVISION OF OIL AND GAS and 2027 LEASE SALES across its top, Decision in large serif. The manila folder, still dripping silt water, swings down from above and lands on the page on decision; three wet spots darken the paper.",
    "Which office decides (the Division of Oil and Gas), the year of the sales, and that the comment came straight from the water.",
    "comment folder", "lands on the decision page, dripping", w(0, 'decision'), "decision",
    [lab("division", "state oil and gas lease decision", "DIVISION OF OIL AND GAS"),
     lab("sale_year", "lease decision", "2027 LEASE SALES"),
     lab("decision_word", "decision", "Decision")],
    cam("close", "creep", "The folder lands toward the lens, so the camera holds low and creeps."),
    "The folder opens on the desk; the cut looks straight down into its drawer of papers.", "a state oil and gas lease decision",
    [amb("surface wash trails 0.5 s past the cut, alone with voice and music; the desk's room tone enters only as it ends (L cut)", cuts["s1-c"], 0.5,
         "The inlet's sound follows the folder indoors."),
     fx("wet folder slaps onto paper", w(0, 'decision'), "The comment arrives in the decision.", "paper")],
    [char("comment", "decision", "lands on the decision page, dripping", w(0, 'decision'),
          "get onto the state's decision page", "the decision is about lease sales, not whales", "E1",
          "It is already swinging down at the top of frame as the shot opens.")])
S["s2-a"] = shot("s2-a",
    "Counts the comment's papers in the decision's own list: fifteen cards light one by one.",
    "Straight down into the deck's wooden drawer plate: fifteen white cards in rows on cork. On lists the cards light one by one with a warm edge, row by row, until all fifteen glow on fifteen. On publications a band reads PUBLICATIONS / FISH AND GAME CITED above the drawer.",
    "Whose list it is: publications Fish and Game cited, by many authors, which the line's 'cited in it' leaves unnamed.",
    "comment's cards", "light up one by one to fifteen", w(1, 'fifteen'), "fifteen",
    [lab("cards", "fifteen publications"),
     lab("whose", "publications cited", "PUBLICATIONS FISH AND GAME CITED", w(1, 'publications'))],
    cam("overhead", "creep", "All fifteen must stay in frame, so the camera only creeps down on them."),
    "The glowing rows hand over to two of the cards up close.", "the decision lists fifteen publications",
    None,
    [char("comment", "lists", "spreads its fifteen cards and lights them in turn", w(1, 'fifteen'),
          "show the state every paper it cites", "the decision only lists them", "E1",
          "Its cards already lie in the drawer as the shot opens.")])
S["s2-b"] = shot("s2-b",
    "Ticks two kinds of source on the cards, a journal paper and a federal review, at eye level.",
    "Eye level, close on two cards on cork: on journal a red tick marks the card printed Marine Mammal Science in italic; on federal a tick marks a card carrying a round seal. The other cards sit soft behind.",
    "The journal's real name, Marine Mammal Science, which the line does not say.",
    "red tick", "marks the federal review card", round(w(1, 'federal') + 0.05, 3), "federal",
    [lab("journal", "journal papers", "Marine Mammal Science", w(1, 'journal')),
     lab("seal", "federal review")],
    cam("insert", "creep", "Two cards only, so the camera creeps to keep both readable."),
    "The journal card is the one that rises in the next cut.", "from journal papers to a federal review")
S["s3-a"] = shot("s3-a",
    "Lifts one card of the fifteen, different from the rest: its title is about listening to whales.",
    "On one a card rises out of the soft rows toward the lens, tagged ONE OF FIFTEEN. On describes it turns flat to camera: ADAPTIVE ACOUSTIC MONITORING in large type over a small sound picture, where every other card shows plain text.",
    "The paper's real title and that it is about listening, the contrast with fourteen plain papers; one of fifteen, never singled out by DNR.",
    "beluga paper card", "turns to show its title", round(w(2, 'describes') + 0.05, 3), "describes",
    [lab("one_of", "one", "ONE OF FIFTEEN", w(2, 'one')),
     lab("title", "describes", "ADAPTIVE ACOUSTIC MONITORING")],
    cam("close", "push in, creep", "The card comes toward the viewer, so the lens leans in to read it."),
    "The sound picture on the card becomes the real sound underwater in the next cut.", "Yet one describes",
    [amb("water hush leads 0.4 s before the cut back underwater, replacing the desk's room tone, alone with voice and music (J cut)", round(cuts["s3-b"] - 0.4, 3), 0.4,
         "The next place is heard before it is seen.")])
S["s3-b"] = shot("s3-b",
    "Gives the hydrophone its own beat: the framework boxes a beluga call out of vessel noise.",
    "The deck's mooring plate underwater, its foot sunk in silt murk: a caged hydrophone under a yellow float. A cable runs to a dark panel at left where a sound picture scrolls past a red reading line. On hear a manila box snaps around a white beluga whistle, BELUGA CALL under it; a broad noise band passes unboxed; after whales a second box snaps on. ILLUSTRATIVE, NOT STUDY DATA at the top.",
    "What hearing belugas means in practice, a call picked out of noise, and that the picture is illustrative.",
    "framework", "snaps a box around a beluga whistle", w(2, 'hear'), "hear",
    [lab("call_box", "hear", "BELUGA CALL"),
     lab("illus", "built to hear", "ILLUSTRATIVE, NOT STUDY DATA")],
    cam("wide", "creep", "The sound moves past a fixed reading line, so the camera only creeps."),
    "The calls scroll out; the cut rises out of the water to the decision's four pages.", "a framework built to hear beluga whales",
    [fx("soft beep as the box snaps onto the call", w(2, 'hear'), "The framework finds a beluga call.", "beep")],
    [char("framework", "hear", "snaps a box around each beluga call", w(2, 'hear'),
          "pick beluga calls out of a noisy inlet", "vessel noise covers the calls", "E1",
          "It is already scrolling the sound picture as the shot opens.")],
    hold="holds 3.75 s on the detector at work, two calls boxed")
S["s4-a"] = shot("s4-a",
    "Lays out the decision's four pages from above and reads them in order with a lens.",
    "Overhead on the steel desk: the decision's four pages in a two by two grid, THE DECISION over them. On read a reading lens lands on the first page and travels across all four in order.",
    "That the document searched is DNR's decision, not the paper, and short enough to read whole.",
    "reading lens", "travels across the four pages", round(w(3, 'read') + 0.05, 3), "read",
    [lab("doc", "four pages", "THE DECISION")],
    cam("overhead", "creep", "All four pages must stay in frame, so the camera only creeps."),
    "The lens finishes on page four; the cut lands on the search card that reports what it found.", "read all four pages",
    [amb("water hush trails 0.5 s past the cut, alone with voice and music; the desk's room tone enters only as it ends (L cut)", cuts["s4-a"], 0.5,
         "The water carries across the change of place.")])
S["s4-b"] = shot("s4-b",
    "Builds one search card: each term searched across all four pages, each one not found.",
    "Eye level on one paper card on twine: four small page icons PAGES ONE TO FOUR along its foot. On find the head THE DECISION'S TEXT lands. On AI the row AI lands with ARTIFICIAL INTELLIGENCE under it, a scan line sweeps the four page icons and NOT FOUND follows in dark red; on machine MACHINE LEARNING, a sweep, NOT FOUND; on deep DEEP LEARNING, a sweep, NOT FOUND. A slow push holds the whole card.",
    "That the long form ARTIFICIAL INTELLIGENCE was searched too, page by page across all four, in DNR's own text.",
    "search card", "fills row by row, each not found", w(3, 'ai'), "AI",
    [lab("pages", "four pages", "PAGES ONE TO FOUR", w(3, 'pages')),
     lab("card_head", "find the words", "THE DECISION'S TEXT", w(3, 'find')),
     lab("row_ai", "AI", "AI, ARTIFICIAL INTELLIGENCE, NOT FOUND"),
     lab("row_ml", "machine learning", "MACHINE LEARNING, NOT FOUND", w(3, 'machine')),
     lab("row_dl", "deep learning", "DEEP LEARNING, NOT FOUND", w(3, 'deep'))],
    cam("medium", "push in, slow", "The card fills as the line runs, so one slow push carries the build."),
    "The finished card hands over to the hand that wrote the decision.", "not find the words AI, machine learning",
    None, None,
    hold="one build, 5.25 s on one card, the last row holds 1.0 s")
S["s5-a"] = shot("s5-a",
    "Shows who answers: the director's drawn hand signs the decision's answer on page four.",
    "Close on page four under the lamp: a drawn hand in a dark sleeve holds a pen over the signature line. On director a band reads HALEY PAINE, DIRECTOR. On wrote the pen runs the signature stroke across the line.",
    "The director's name and office, from the decision itself, and that a person signs it.",
    "director's hand", "writes the signature across the line", round(w(4, 'wrote') + 0.05, 3), "wrote",
    [lab("director_name", "the director", "HALEY PAINE, DIRECTOR", w(4, 'director'))],
    cam("close", "creep", "The pen is the only motion, so the camera creeps toward it."),
    "The signed page cuts to the comment's cards waiting for the answer.", "Instead the director wrote",
    None,
    [char("director", "wrote", "writes the signature across the line", round(w(4, 'wrote') + 0.05, 3),
          "answer the one comment in writing", "only substantial new information can justify a supplement", "E1",
          "The hand already hovers over the line as the shot opens.")])
S["s5-b"] = shot("s5-b",
    "Gives one answer to the whole comment: fifteen loose cards gather and a clip closes on them for the first time.",
    "Eye level on the open manila folder, fifteen cards fanned loose, FISH AND GAME tag swinging. On whole the cards gather square and a black binder clip snaps shut on them for the first time. On strengthen a band reads ALL FIFTEEN, ONE ANSWER.",
    "That the director's answer covers all fifteen together, the beluga paper no more than the rest.",
    "binder clip", "snaps shut on all fifteen cards", w(4, 'whole'), "whole",
    [lab("folder_tag", "whole comment", "FISH AND GAME"),
     lab("together", "whole comment", "ALL FIFTEEN, ONE ANSWER", w(4, 'strengthen'))],
    cam("insert", "creep", "The clip is the answer, so the lens creeps in while it closes."),
    "The clipped comment lies on page four in the next cut.", "the whole comment will strengthen",
    [fx("clip snaps shut on the gathered cards", w(4, 'whole'), "One answer closes over everything at once.", "hit")],
    [char("comment", "whole comment", "gathers its fifteen cards under one clip", w(4, 'whole'),
          "be answered as a whole", "the answer comes as one line for all fifteen", "E3",
          "Hard cut into the close framing as the cards are already sweeping together, the clip landing on whole.")],
    hold="holds 2.9 s on the clipped stack after whole")
S["s5-c"] = shot("s5-c",
    "Answers the hook: the stamp presses NO SUPPLEMENT on page four and lifts clear of a plain gloss naming both findings.",
    "Low angle on page four, the clipped comment folder lying at its top right. On supplement a stamp drops, presses NO SUPPLEMENT in red and lifts clear at once; under it NO SUPPLEMENT TO / EITHER FINAL FINDING lands and holds, all readable.",
    "That the answer covers both areawide final findings the decision names, and neither gets a supplement.",
    "stamp", "presses NO SUPPLEMENT onto page four", w(4, 'supplement'), "supplement",
    [lab("stamp", "no supplement", "NO SUPPLEMENT"),
     lab("gloss", "supplement", "NO SUPPLEMENT TO EITHER FINAL FINDING", round(w(4, 'supplement') + 0.35, 3))],
    cam("close", "creep", "The stamp is the decision, so the camera stays close and low on it."),
    "The stamp is gone; the cut finds the clipped comment at the file shelf.", "but justifies no supplement",
    [fx("rubber stamp press on paper", w(4, 'supplement'), "The decision lands.", "stamp"),
     amb("file room tone leads 0.4 s before the cut to the shelf, replacing the desk's room tone, after the stamp has died (J cut)", round(cuts["s6-a"] - 0.4, 3), 0.4,
         "The next place is heard before it is seen.")])
S["s6-a"] = shot("s6-a",
    "Files the clipped comment at eye level: lowered on its tag twine, it drops into the shelf box.",
    "Eye level at a wooden file shelf of manila boxes; the open box at centre is labelled THE NEXT FINDING. The clipped comment folder hangs on its tag twine over the box, swaying down; on file the twine lets go and it drops in with a small bounce.",
    "That the comment goes in whole, clip and all, kept for the next finding rather than acted on now.",
    "comment folder", "drops into the box", w(5, 'file'), "file",
    [lab("box_label", "file", "THE NEXT FINDING")],
    cam("wide", "creep", "The drop needs a still frame to read as weight, so the camera barely creeps."),
    "The comment is in the box; the cut moves in on the same box.", "So it stays on file",
    [fx("folder drops into the box", w(5, 'file'), "The comment is kept.", "drop")],
    [char("comment", "file", "drops into the box", w(5, 'file'),
          "stay on file until the next finding", "no supplement means it waits in a box", "E1",
          "It is already being lowered on its twine as the shot opens, a moving hold.")])
S["s6-b"] = shot("s6-b",
    "Closes the same box over the comment and answers frame 0's question in frame 0's own band: retained for review.",
    "Closer on the same box at eye level, the folder's top inside, THE NEXT FINDING on its front. On drafts the lid comes down over the comment, the Fish and Game tag swinging on the lid's front, the same tag that sank into the water at frame 0. Then the dark band frame 0 used for its question lands in the same place with the answer, RETAINED / FOR REVIEW, and holds to the last frame.",
    "The decision's own word for what happens to the comment, retained for review when the next finding is drafted, set in the band that asked the question.",
    "box lid", "closes over the comment", w(5, 'drafts'), "drafts",
    [lab("lid_tag", "it", "FISH AND GAME"),
     lab("answer", "review", "RETAINED FOR REVIEW", round(w(5, 'drafts') + 0.34, 3)),
     lab("box_label", "finding", "THE NEXT FINDING")],
    cam("medium", "creep", "The box is the payoff, so the lens creeps toward it and holds."),
    "The closed box, its Fish and Game tag and the answer band hold to the last frame; the loop goes back to the same tag and the question in the same band at frame 0.",
    "its next Cook Inlet finding",
    [fx("lid thump as the box closes", w(5, 'drafts'), "The comment is filed.", "hit")],
    [char("comment", "drafts", "is shut in under the lid", w(5, 'drafts'),
          "stay whole until the next finding is drafted", "the lid closes it away until then", "E1",
          "It already lies in the open box as the shot opens.")],
    hold="payoff hold, 2.9 s on the closed box after the answer band lands")

acc = [("belugas", 0), ("fifteen", 1), ("hear", 2), ("ai", 3), ("whole", 4), ("file", 5)]
shots_by_line = {0: ["s1-a", "s1-b", "s1-c"], 1: ["s2-a", "s2-b"], 2: ["s3-a", "s3-b"], 3: ["s4-a", "s4-b"],
                 4: ["s5-a", "s5-b", "s5-c"], 5: ["s6-a", "s6-b"]}
claims = [["S01-C01", "S01-C04", "S01-C06", "S01-C07", "S01-C09"], ["S01-C08", "S01-C07", "S01-C09"],
          ["S01-C09", "S01-C10"], ["S01-C18"], ["S01-C12", "S01-C02", "S01-C03"], ["S01-C13"]]
SUMMARY = ["One comment put endangered Cook Inlet belugas in front of a state oil and gas lease decision.",
           "So the decision lists fifteen publications the Fish and Game comment cited, from journal papers to a federal review.",
           "But one of those fifteen is not like the rest: it describes an open source deep learning framework built to hear belugas.",
           "Still the decision itself never uses the words AI, machine learning or deep learning.",
           "Instead the director answers the whole comment at once: it will strengthen future decisions but justifies no supplement.",
           "So the comment stays on file for review when the state drafts its next Cook Inlet finding."]
LINKS = ["THEREFORE", "BUT", "BUT", "BUT", "THEREFORE", "END"]
B = json.load(open(os.path.join(ROOM, 'beats.json')))
beats = []
for i in range(6):
    aw, _ = acc[i]
    st, en = SPANS[i]
    line = {"line_id": f"l{i+1}", "text": T['lines'][i]['text'], "start_s": st, "end_s": en,
            "accent_word": {"ai": "AI"}.get(aw, aw), "accent_word_s": w(i, aw), "claim_ids": claims[i],
            "shots": [S[k] for k in shots_by_line[i]]}
    beats.append({"beat_id": f"b{i+1}", "summary": SUMMARY[i], "link_to_next": LINKS[i], "lines": [line]})

old = {}
pp = os.path.join(ROOM, 'scene_plan.json')
if os.path.exists(pp):
    old = json.load(open(pp)).get('music', {})
plan = {
    "film_id": "deck-2026-12-30-no149", "edition": "2026-12-30", "fps": 30,
    "planned_utc": datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    "proposition": json.load(open(os.path.join(ROOM, 'brief.json')))['proposition'],
    "payoff_frame": "The retained file. The whole clipped comment closed in the box for the next finding, its Fish and Game tag on the lid and RETAINED FOR REVIEW in frame 0's question band, held 2.9 s after the band lands.",
    "hook_question": "One comment about endangered belugas reached the state's oil and gas lease decision: what will the state do with it?",
    "hook_answered_at_s": w(4, 'supplement'),
    "voice": {"sha256": T['voice_sha256'], "timing": "voice_timing.json", "lead_s": T['lead_s'], "gap_s": T['gap_s']},
    "stake": {"words": "Cook Inlet belugas", "on_screen_s": w(0, "cook"), "shot_id": "s1-b"},
    "protagonist": {"cast_id": "comment", "named_in_line": "l1",
                    "objective": "get the belugas' science considered in the state's lease decision",
                    "obstacle": "the decision finds nothing in it that justifies a supplement"},
    "cast": [{"cast_id": "comment", "role": "the one ADF&G comment, a manila folder of fifteen publication cards", "named_in_line": "l1", "named_words": "One comment"},
             {"cast_id": "beluga", "role": "the endangered Cook Inlet beluga the comment speaks for", "named_in_line": "l1", "named_words": "belugas"},
             {"cast_id": "framework", "role": "the paper's open source deep learning framework that listens for belugas", "named_in_line": "l3", "named_words": "deep learning framework"},
             {"cast_id": "director", "role": "the Division of Oil and Gas director who signs the decision, a drawn hand only", "named_in_line": "l5", "named_words": "the director"}],
    "key_idea_metaphors": {"candidates": ["a chain of custody: the comment as a folder carried from the water to the file box",
                                          "a search that comes back empty: one card of terms, each NOT FOUND",
                                          "one clip over fifteen cards: one answer for the whole comment"],
                           "chosen": "a chain of custody",
                           "why_chosen": "The story is where one comment goes and where it ends: from the whales' water, into the decision, answered with no supplement, and filed for the next finding. Only the chain of custody carries that whole path and its end in one object the viewer can follow, the Fish and Game folder. The empty search is one beat inside it (line 4) and the clip is one beat inside it (line 5), so they serve the chain rather than replace it."},
    "notes": "Replan after the judge's look 1 (round room, review round 1 of 3 spent, 2026-12-31): line 1 re-voiced so the stake is spoken; the voice is locked on its heard word times. Weighed three pictures for the key idea (chain of custody, empty search, one clip) and chose the chain of custody because it is the only one that carries the comment's whole path and its end, filed, in one followable object; the search and the clip appear as beats inside that chain. Frame 0 asks the question; the comment arrives as one signal in the water; the hydrophone waits for line 3. Labels add what the voice does not say (Fish and Game, areawide, 2027, who cited the fifteen, Marine Mammal Science, the paper's title, artificial intelligence, Haley Paine, both final findings). Every beluga is a render of the deck's belugaLive animal; the plates' blank tags are painted out. length_l3: 37.0 s is set by the locked voice and stays. The deck's own renders are plates for the surface, the drawer of fifteen cards and the mooring. Scene sound carries across the four place changes (ambience entries, J and L cuts). LIMIT 2: the clip holds all fifteen evenly; no shot shows DNR picking out the beluga card. The mooring and the sound picture are labelled illustrative. Look: SILT NOON, warm silt grounds, paper and beluga carry the light.",
    "beats": beats,
    "music": old or {"track_id": "tbd", "in_at_frame": 0, "ending": "The track's real ending lands on the last frame.", "edits_on_downbeats": True},
    "ending": {"last_line_id": "l6", "loops_to_frame_0": "The last frame holds the Fish and Game tag on the closed box and RETAINED / FOR REVIEW in the dark band at x 150 to 870, y 940 to 1100; frame 0 shows the same tag on the sinking folder and WHAT WILL THE STATE / DO WITH IT? in that same band. The loop runs from the answer back to the question on the same object."},
    "length_s": LENGTH,
}
json.dump(plan, open(pp, 'w'), indent=1, ensure_ascii=False)

kit = {"scenes": {"desk": {"set": "office", "set_args": {}, "actors": [],
                           "props": [{"id": f"m{i}", "type": "chip", "x": 540, "y": 700, "args": {"text": "MARK"}} for i in range(len(order))],
                           "events": []}},
       "shots": {k: {"scene": "desk", "component": "V0Chain"} for k in order},
       "captions": True, "tag": "",
       "grade": {"warmth": 0.07, "vignette": 0.45, "grain": 0.05, "bloom": 0.3}}
for i, k in enumerate(order):
    s = S[k]
    li = int(k[1]) - 1
    kit['scenes']['desk']['events'].append({"prop": f"m{i}", "act": "show", "at": {"line": f"l{li+1}", "word": s['action']['peak_word']}})
json.dump(kit, open(os.path.join(ROOM, 'kit.json'), 'w'), indent=1)
print('plan', pp, 'shots', len(order))
