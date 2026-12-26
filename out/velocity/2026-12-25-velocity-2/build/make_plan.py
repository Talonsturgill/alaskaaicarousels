"""Builds scene_plan.json and kit.json for 2026-12-25-velocity-2 from the locked voice timing."""
import json
from pathlib import Path

E = "2026-12-25-velocity-2"
R = Path("/home/user/velocity-worktree")
T = json.loads((R / f"out/{E}/room/voice_timing.json").read_text())
N = json.loads((R / f"out/velocity/{E}/narration.json").read_text())
B = R / f"out/velocity/{E}/build"
old = {}
if (B / "scene_plan.json").exists():
    old = json.loads((B / "scene_plan.json").read_text()).get("music", {})
    if old.get("downbeats"):
        old["edits_on_downbeats"] = True
CUTS = {}
if (B / "cuts.json").exists():
    CUTS = json.loads((B / "cuts.json").read_text())
L = T["lines"]


def W(line, word, occ=1):
    n = 0
    for w in T["words"]:
        if w["line"] == line and w["norm"] == word.lower():
            n += 1
            if n == occ:
                return round(w["start_s"], 3)
    raise SystemExit(f"no word {word} in line {line}")


def sfx(kind, what, at, why):
    return [{"type": "sfx", "kind": kind, "what": what, "at_s": round(at, 3), "why": why, "gain_db": -34}]


def lab(i, words, text=None, at=None):
    d = {"id": i, "carries_words": words}
    if text:
        d["text_on_screen"] = text
    if at is not None:
        d["at_s"] = round(at, 3)
    return d


DET = ("Find every thaw pond on the Nome imagery.", "Minimal training data, so some ponds slip past it.")


def det(words, verb, peak, why):
    return {"cast_id": "detector", "acts_on_words": words, "verb": verb, "peak_s": round(peak, 3),
            "objective": DET[0], "obstacle": DET[1], "entrance": "E1", "entrance_why": why}


SH = []


def shot(line, sid, a, b, purpose, sees, adds, who, verb, peak, pword, angle, move, mot, carry, cap,
         chars=(), props=(), sound=(), framing=None, hold=None, transition="hard cut"):
    a = CUTS.get(sid + ":a", a)
    b = CUTS.get(sid + ":b", b)
    s = {"shot_id": sid, "start_s": round(a, 3), "duration_s": round(b - a, 3), "purpose": purpose,
         "what_the_viewer_sees": sees, "what_it_adds_beyond_the_words": adds,
         "action": {"who": who, "verb": verb, "peak_s": round(peak, 3), "peak_word": pword},
         "characters": list(chars), "props_and_labels": list(props),
         "camera": {"angle": angle, "move": move, "motivated_by": mot, "easing": "ease in out"},
         "carry_into_next_cut": carry, "transition": transition, "sound": list(sound), "caption_chunk": cap,
         "scene": "film", "framing": framing or angle}
    if hold:
        s["hold"] = hold
    SH.append((line, s, pword))
    return s


LEN = 34.85  # the mixer needs the last line to end 1.3 s before the last frame
p = 0.05  # action lands just after its word starts

shot(0, "s1a", 0.0, 1.45, "Places the story on the Nome coast before anything else is said.",
     "Overhead on polygon tundra by the Norton Sound shore; a locator map of Alaska pulses its Nome pin; a generic diagram card shows a house on piles tilting as the ground thaws beneath it, labelled INFRASTRUCTURE RISK IN ARCTIC REGIONS.",
     "The stake before a word of it is said: what thaw does under a building in the Arctic (a generic diagram, no Nome building), over the Nome coast and its locator map.",
     "Nome pin", "pulses on the locator map", W(0, "nome") + 0.15, "Nome", "overhead", "slow push in",
     "Toward the town the pin names.", "The dark pond under the pin becomes the next close up.",
     "Nome, Alaska",
     props=[lab("pin-nome", "Nome, Alaska"), lab("card-risk", "thaw", "INFRASTRUCTURE RISK IN ARCTIC REGIONS")],
     sound=sfx("drop", "pin drop on the locator map", W(0, "nome") + 0.15, "The place lands first."))
shot(0, "s1b", 1.45, 3.9, "Shows what a thaw pond is, close enough to read its edge.",
     "Close on one dark thaw pond in the tundra; a ripple rings out across its water on ponds.",
     "The pond's slumped, sedge-lined edge and the study window as a year bracket.",
     "pond water", "ripples out from the center", W(0, "ponds") + p, "ponds", "close", "slow drift",
     "The ripple carries the eye across the water.", "The pond's outline drops into the cross section.",
     "2012 to 2023",
     props=[lab("lbl-years", "from 2012 to 2023", "STUDY WINDOW 2012 TO 2023", W(0, "2012") + 0.06)])
shot(0, "s1c", 3.9, 7.73, "Shows the ground under the pond, where the permafrost sits.",
     "A cut through the ground: the pond on top, thawed soil, then ice-rich frozen ground; a dotted sight line drops from above onto the pond.",
     "The layers below a pond: water, thawed soil and ice wedges in frozen ground, and that it was watched from above.",
     "sight line", "locks onto the pond from above", W(0, "tracked") + p, "tracked", "medium", "slow pan down",
     "Down from the sight line to the frozen ground.", "The sight line's lock reticle carries into the detector.",
     "over permafrost",
     props=[lab("lbl-pf", "over permafrost", "DISCONTINUOUS PERMAFROST", W(0, "permafrost") + 0.06)],
     hold="hold on the layered cross section while the sight line locks")
shot(1, "s2a", 7.73, 9.2, "Shows the training: example pond chips loaded into the detector.",
     "Inside an ArcGIS Pro window, a few outlined pond chips drop into the detector's scan frame.",
     "The software it was built in, ArcGIS Pro, and outlined example ponds as training chips.",
     "pond chips", "drop into the scan frame", W(1, "trained") + p, "trained", "close", "slow push in",
     "Into the scan frame as it takes the chips.", "The scan frame's corners stay on screen into the next shot.",
     "researchers trained",
     chars=[det("trained", "takes in the example chips", W(1, "trained") + p,
                "The detector is the subject of the training, already in its window.")],
     props=[lab("lbl-arc", "deep learning detector", "ARCGIS PRO", W(1, "a") + 0.05)])
shot(1, "s2b", 9.2, 11.85, "Weighs how little data the detector learned from.",
     "A near-empty tray beside the scan frame: only a thin row of chips, the frame pulses as it takes the last one.",
     "Remote sensing chips as the training data, a short row, not a stack.",
     "scan frame", "absorbs the last chip", W(1, "minimal") + p, "minimal", "medium", "hold",
     "Let the short row of chips carry the meaning.", "The scan frame flies out over the imagery.",
     "minimal data",
     chars=[det("minimal training data", "absorbs the last chip", W(1, "minimal") + p,
                "Same detector, same window.")],
     props=[lab("lbl-rs", "training data", "REMOTE SENSING CHIPS", W(1, "data") + 0.05)])
shot(2, "s3a", 11.85, 13.1, "Shows the detector doing its job on the Nome imagery.",
     "From overhead the scan frame sweeps the tundra and boxes snap onto the ponds it finds.",
     "Teal detection boxes snapping onto individual ponds across the tile.",
     "detector", "snaps boxes onto ponds", W(2, "maps") + p, "maps", "overhead", "truck right",
     "Following the scan frame's sweep.", "One boxed pond is the one we zoom into.",
     "it maps the ponds",
     chars=[det("maps those ponds", "snaps boxes onto ponds", W(2, "maps") + p,
                "It arrives mid sweep from the training window.")],
     sound=sfx("tick", "box snap tick", W(2, "maps") + p, "The detector's first box is its job done."))
shot(2, "s3b", 13.1, 16.45, "Shows how fine the detail is, one pixel at the pond's edge.",
     "Insert on the edge of a boxed pond; a pixel grid lights up and one pixel cell gets a scale bracket.",
     "The pixel grid itself and the size of one pixel against the pond's edge.",
     "pixel cell", "lights up under a scale bracket", W(2, "thirty") + p, "thirty", "insert", "slow push in",
     "Into the single pixel being measured.", "The bracket's teal carries into the score gauge.",
     "30 to 50 cm detail",
     props=[lab("lbl-px", "thirty to fifty centimeter detail", "30 TO 50 CM PIXELS", W(2, "fifty") + 0.05)],
     hold="hold on the pixel scale")
shot(3, "s4a", 16.45, 19.6, "Puts the detector's F1 score on a gauge, exactly as published.",
     "Close on a gauge; its needle swings and stops at 0.70 under the F1 label.",
     "A gauge scale from 0 to 1 and where the F1 score sits on it.",
     "F1 needle", "swings to its mark", W(3, "seven") + p, "seven", "close", "hold",
     "The needle is the event, so the frame holds.", "The gauge slides aside for its twin.",
     "F1 0.70",
     props=[lab("g-f1", "an F1 of zero point seven", "F1 0.70")],
     sound=sfx("pop", "needle stop pop", W(3, "seven") + p, "The exact score lands."))
shot(3, "s4b", 19.6, 20.95, "Pairs precision with F1 so neither stands alone.",
     "Two gauges side by side; the precision needle swings to 0.88 next to F1 at 0.70.",
     "Both scores on one scale together, the higher precision beside the lower F1.",
     "precision needle", "swings past the F1 mark", W(3, "eight", 2) + p, "eight", "medium", "hold",
     "The second needle is the event.", "The gap between the needles points to the missed ponds.",
     "vs 0.88 precision",
     props=[lab("g-pr", "zero point eight eight precision", "PRECISION 0.88"),
            lab("g-f1b", "an F1 of zero point seven", "F1 0.70")])
shot(3, "s4c", 20.95, 23.7, "Shows what the lower F1 means on the ground: some ponds get no box.",
     "Overhead on the boxed tile; the scan frame passes a pond with no box and a dashed red ring pulses on it.",
     "Which ponds slip through: small, dark ponds left unboxed among the detected ones.",
     "dashed ring", "pulses on an unboxed pond", W(3, "misses") + p, "misses", "overhead", "slow push in",
     "Toward the pond it passed over.", "The unboxed pond stays marked into the authors' words.",
     "misses some ponds",
     chars=[det("misses some ponds", "sweeps past the pond", W(3, "misses") + p,
                "The detector keeps sweeping from the last tile.")],
     props=[lab("lbl-miss", "misses some ponds", "NO BOX", W(3, "ponds") + 0.05)],
     sound=sfx("beep", "soft miss beep", W(3, "misses") + p, "A pond the detector did not find."))
shot(4, "s5a", 23.7, 25.9, "Shows the claim is the authors' own words, from the abstract.",
     "Insert on the abstract's sentence; a highlighter sweeps across a crucial aspect.",
     "The authors' exact words on the page, with the highlight marking whose framing it is.",
     "highlighter", "sweeps across the words", W(4, "crucial") + p, "crucial", "insert", "slow truck right",
     "Following the highlighter.", "The highlighted line drops back into the ground below a pond.",
     "crucial, the authors say",
     props=[lab("lbl-who", "the authors", "FROM THE ABSTRACT", W(4, "authors") + 0.05)],
     sound=[], transition="hard cut")
shot(4, "s5b", 25.9, 29.15, "Shows why ponds read as a warning: they signal thaw below.",
     "A wide cut through the ground under a pond; the thaw bulb beneath it glows amber into the frozen layer.",
     "That a pond is a sign of the frozen ground thawing beneath it.",
     "thaw bulb", "glows into the frozen layer", W(4, "risk") + p, "risk", "wide", "slow pull back",
     "Out to see how far the thaw reaches.", "The amber glow fades back to the overhead tile.",
     "infrastructure risk",
     props=[lab("lbl-ind", "Arctic", "PONDS SIGNAL PERMAFROST MELT", W(4, "arctic") + 0.05)],
     hold="hold on the glowing thaw bulb")
shot(5, "s6a", 29.15, 30.6, "Shows the published record that carries all of this.",
     "Close on a journal record card that flips face up on paper.",
     "The record card itself: journal name, open access look, the study's place in print.",
     "record card", "flips face up", W(5, "paper") + p, "paper", "close", "hold",
     "The flip is the event.", "The card's date line becomes the stamp on the tile.",
     "the paper ran",
     props=[lab("card-j", "Journal of Water and Climate Change", "JOURNAL OF WATER AND CLIMATE CHANGE")])
shot(5, "s6b", 30.6, LEN, "Pays off on the outlined Nome tile with the publication date.",
     "Back on frame 0's overhead Nome tile, every found pond boxed and two left unmarked; a DEC 23 stamp lands.",
     "The whole tile as the detector left it, honest misses included, dated by the paper.",
     "DEC 23 stamp", "lands on the tile", W(5, "23rd") + p, "23rd", "wide", "hold",
     "Payoff hold, no camera move.", "The tile, locator map and Nome pin match frame 0 for the loop.",
     "December 23rd",
     props=[lab("stamp-date", "December 23rd", "DEC 23"), lab("map-loc", "Journal"),
            lab("cite", "the paper ran", "PUBLISHED ONLINE", W(5, "water") + 0.05)],
     sound=sfx("stamp", "date stamp hit", W(5, "23rd") + p, "The answer lands on its date."),
     hold="payoff hold on the outlined Nome tile and DEC 23", framing="overhead")

links = ["THEREFORE", "THEREFORE", "BUT", "BUT", "THEREFORE", "END"]
accent = [("ponds", 1), ("minimal", 1), ("maps", 1), ("misses", 1), ("crucial", 1), ("23rd", 1)]
beats_in = json.loads((R / f"out/{E}/room/beats.json").read_text())["beats"]
beats = []
for i, l in enumerate(L):
    a, occ = accent[i]
    beats.append({"beat_id": f"b{i+1}", "summary": beats_in[i]["summary"], "link_to_next": links[i],
                  "lines": [{"line_id": f"l{i+1}", "text": N["lines"][i], "start_s": l["start_s"], "end_s": l["end_s"],
                             "accent_word": a, "accent_word_s": W(i, a, occ),
                             "claim_ids": N["claims_per_line"][i],
                             "shots": [s for (li, s, _) in SH if li == i]}]})

plan = {"film_id": "nome-thaw-ponds-detector", "edition": E, "fps": 30,
        "proposition": "In Nome, Alaska, a deep learning detector trained on minimal data maps thaw ponds at 30 to 50 cm, precise but still missing some.",
        "payoff_frame": "The overhead Nome tile with every found pond boxed, two left unmarked, under a DEC 23 stamp.",
        "hook_question": "What finds the thaw ponds over Nome's permafrost?",
        "hook_answered_at_s": W(2, "maps") + p,
        "voice": {"sha256": T["voice_sha256"], "lead_s": 0.15, "gap_s": 0.3},
        "stake": {"words": "thaw ponds", "on_screen_s": round(W(0, "ponds") + p, 3), "shot_id": "s1b"},
        "protagonist": {"cast_id": "detector", "named_in_line": "l2",
                        "objective": DET[0], "obstacle": DET[1]},
        "cast": [{"cast_id": "detector", "role": "the deep learning object detector", "named_in_line": "l2",
                  "named_words": "deep learning detector"}],
        "beats": beats,
        "music": old or {"track_id": "tbd", "in_at_frame": 0, "ending": "real ending", "edits_on_downbeats": False},
        "ending": {"last_line_id": "l6",
                   "loops_to_frame_0": "The overhead Nome tile, the locator map and the Nome pin return to frame 0's framing."},
        "length_s": LEN,
        "key_idea_metaphors": {"candidates": ["a scan frame boxing ponds on the tile", "a fishing net that lets some ponds through",
                                              "two gauges side by side for precision and F1"]},
        "notes": "Weighed three pictures for the key idea: the scan frame boxing ponds (chosen, it is what the detector does), a net with holes, and paired gauges (kept for line 4). Show detection, never change: no pond count, area or trend anywhere."}
TR = {"s1b": "match cut on the pond", "s1c": "cut on action", "s2a": "match cut on the lock reticle",
      "s3a": "whip on the scan frame", "s3b": "match cut on the boxed pond", "s4a": "hard cut", "s4c": "cut on action",
      "s5a": "hard cut", "s5b": "match cut on the highlighted line", "s6a": "hard cut", "s6b": "match cut on the date line"}
for b in plan["beats"]:
    for ln in b["lines"]:
        for s_ in ln["shots"]:
            if s_["shot_id"] in TR:
                s_["transition"] = TR[s_["shot_id"]]
(B / "scene_plan.json").write_text(json.dumps(plan, indent=1))

ev = []
for (li, s, pw) in SH:
    w = pw.split()[0].strip(",").lower()
    e = {"prop": "cue", "act": "show", "at": {"line": f"l{li+1}", "word": w}}
    if s["shot_id"] == "s4b":
        e["at"]["occurrence"] = 2
    ev.append(e)
kit = {"scenes": {"film": {"set": "office", "set_args": {}, "actors": [],
                           "props": [{"id": "cue", "type": "chip", "x": -900, "y": -900, "args": {"text": "cue"}}],
                           "events": ev}},
       "shots": {s["shot_id"]: {"scene": "film", "component": "V2Film"} for (_, s, _) in SH},
       "captions": False, "tag": "",
       "grade": {"warmth": 0.03, "vignette": 0.4, "grain": 0.035, "bloom": 0.3}}
(B / "kit.json").write_text(json.dumps(kit, indent=1))
print("ok", len(SH), "shots")
