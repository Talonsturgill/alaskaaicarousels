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


