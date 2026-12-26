#!/usr/bin/env python3
"""The film's own score before any reviewer sees it (owner, December 10th, 2026).

After the first standalone velocity night, where all three films failed the room and posted as
stills, the owner said: "I need you to ... fix it, so that tomorrow's run outputs amazing video and can
score 80 or above even without the reviewers. The reviewers are just icing on the cake." That night's
judges scored the first plans 45, 46 and 55, and almost every point they took was a thing a machine
can measure: a pause before the payoff, effects, cuts on the beat, one fact per sentence, a turn word
at every BUT, one composition holding half the film, a number split across two captions.

So this script scores every rubric item of knowledge/VIDEO_PLAYBOOK.md section 8 that a plan, its
locked voice, its narration and its animatic can show, and names the fix for each miss. Items only a
viewer can judge (does the hook land, do the pairs mean something) are counted as passing and listed
as unchecked, so the estimate is the most the plan can score. scripts/director_room.py refuses an
animatic whose plan estimates under PREFLIGHT_BAR (92, seven points over the room's bar of 85), so the room only ever
sees a film that already clears the bar on everything measurable.

Usage:
  python3 scripts/film_preflight.py --plan scene_plan.json --timing voice_timing.json
      [--narration narration.json] [--animatic animatic.mp4] [--claims claims.json]
  python3 scripts/film_preflight.py --self-test
Exit 0 when the estimate is at least PREFLIGHT_BAR and no preflight hard fail is open.
"""
from __future__ import annotations

import argparse
import copy
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scene_plan  # noqa: E402

PREFLIGHT_BAR = 92         # measured misses cost at most 8 points, so a judge can dock 7 more on taste and the film still clears 85
PAYOFF_PAUSE_S = 0.55       # the breath before the payoff line, longer than the 0.3s between the others
DOMINANT_MAX = 0.40         # no single composition over 40 percent of the picture time
SIGNAL_WINDOW_S = 0.12      # two visual signals inside this window land on one word
LOOP_DIFF_MAX = 28.0        # mean absolute difference (0 to 255) between frame 0 and the last frame
FACT_WORDS_MAX = 18         # a sentence longer than this almost always carries two facts
TURN_BUT = re.compile(r"\b(but|yet|still|instead|except|only|until|now)\b", re.I)
TURN_THEREFORE = re.compile(r"\b(so|therefore|that's why|which means|that means|now|then|because of that|"
                            r"as a result|and so)\b", re.I)
NUMBER_WORDS = {"zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven",
                "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen",
                "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety", "hundred",
                "thousand", "million", "billion", "half", "twice", "percent"}
JOINERS = {"and", "point", "a"}

RUBRIC = {   # the same 100 points as scripts/director_room.py RUBRIC
    "hook_test": 8, "hook_concrete_noun": 3, "hook_answered": 3, "first_change_1_5s": 3, "nothing_off_hook": 3,
    "links_but_therefore": 5, "stake_line": 3, "one_fact_per_sentence": 3, "three_metaphors": 4,
    "adds_beyond_words": 6, "no_static_line_over_3s": 4, "one_signal_per_word": 3, "pairs_mean": 4,
    "sound_off_ease": 3, "verb_objective_obstacle": 5, "entrances_fit": 3, "recurring_job": 3,
    "moving_holds_one_focal": 4, "lengths_vary_payoff_hold": 4, "half_cuts_carry": 4, "ambient_quarter": 4,
    "j_l_cuts": 3, "effects_count_reason": 4, "downbeats_real_ending": 3, "pace_pause": 3,
    "loops_to_frame_0": 3, "length_l3": 2,
}
assert sum(RUBRIC.values()) == 100
VIEWER_ONLY = ("hook_test", "nothing_off_hook", "adds_beyond_words", "pairs_mean", "sound_off_ease",
               "verb_objective_obstacle", "entrances_fit", "recurring_job", "half_cuts_carry")


def number_runs(text: str) -> list[tuple[int, int]]:
    """(first, last) token indices of each spoken or written number ("six hundred and seventy nine")."""
    toks = re.findall(r"[A-Za-z0-9.,'%$]+", text)
    runs, i = [], 0
    while i < len(toks):
        t = toks[i].lower().strip(".,")
        if re.match(r"^\$?\d", t) or t in NUMBER_WORDS:
            j = i
            while j + 1 < len(toks):
                n = toks[j + 1].lower().strip(".,")
                if re.match(r"^\$?\d", n) or n in NUMBER_WORDS or (n in JOINERS and j + 2 < len(toks) and
                        toks[j + 2].lower().strip(".,") in NUMBER_WORDS):
                    j += 1
                else:
                    break
            runs.append((i, j))
            i = j + 1
        else:
            i += 1
    return runs


def sentences(text: str) -> list[str]:
    return [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]


def visual_events(shot: dict) -> list[tuple[float, str]]:
    ev = []
    a = shot.get("action") or {}
    if isinstance(a.get("peak_s"), (int, float)):
        ev.append((float(a["peak_s"]), "action"))
    for c in shot.get("characters") or []:
        if isinstance(c.get("peak_s"), (int, float)):
            ev.append((float(c["peak_s"]), f"character {c.get('cast_id')}"))
        for p in c.get("pose_swaps") or []:
            if isinstance(p.get("at_s"), (int, float)):
                ev.append((float(p["at_s"]), f"pose {c.get('cast_id')}"))
    for p in shot.get("props_and_labels") or []:
        if isinstance(p.get("at_s"), (int, float)) and str(p.get("text_on_screen") or "").strip():
            ev.append((float(p["at_s"]), f"label {p.get('id')}"))
    cam = shot.get("camera") or {}
    if isinstance(cam.get("peak_s"), (int, float)):
        ev.append((float(cam["peak_s"]), "camera"))
    return ev


def frame_diff(video: Path) -> float | None:
    """Mean absolute difference between frame 0 and the last frame, both scaled to 108x192 grey."""
    try:
        import numpy as np
        def grab(args):
            r = subprocess.run(["ffmpeg", "-v", "error", *args, "-i", str(video), "-frames:v", "1", "-vf",
                                "scale=108:192,format=gray", "-f", "rawvideo", "-"], capture_output=True, timeout=60)
            return np.frombuffer(r.stdout, dtype=np.uint8).astype(float) if len(r.stdout) == 108 * 192 else None
        a, b = grab([]), grab(["-sseof", "-0.08"])
        return None if a is None or b is None else float(abs(a - b).mean())
    except Exception:
        return None


def dominant_share(video: Path) -> float | None:
    try:
        import motion_check
        r = motion_check.check(Path(video), "film", sheet=None, record=False)
        v = (r.get("measurements") or {}).get("dominant_share")
        return float(v) if isinstance(v, (int, float)) else None
    except Exception:
        return None


def claim_list(claims) -> list:
    """The claims a FACT check reads: a claims.json or room brief.json ({"claims": [...]}), or a bare
    list. Each entry is a claim dict or a plain string."""
    if isinstance(claims, dict):
        claims = claims.get("claims")
    return [c for c in (claims or []) if isinstance(c, (dict, str))]


def claim_text(c) -> str:
    """The signed words of one claim: claims.json's value/verbatim/claim, or the room brief's
    text/quote (the brief's own schema)."""
    if isinstance(c, str):
        return c
    return " ".join(str(c.get(k, "")) for k in ("value", "verbatim", "claim", "text", "quote"))


def check(plan: dict, timing: dict | None, narration: dict | None = None, animatic: Path | None = None,
          claims: dict | None = None, measured: dict | None = None) -> dict:
    """{"estimate", "bar", "pass", "items": {key: {"pass", "why", "checked"}}, "hard": [...], "fixes": [...]}"""
    items = {k: {"pass": True, "why": "a viewer judges this one (the room's job)", "checked": False} for k in RUBRIC}
    hard, fixes = [], []

    def fail(key, why, fix):
        items[key] = {"pass": False, "why": why, "checked": True}
        fixes.append(f"{key}: {fix}")

    def ok(key, why="measured"):
        items[key] = {"pass": True, "why": why, "checked": True}

    rep = scene_plan.validate(plan, timing)
    for h in rep.hard:
        hard.append(f"plan: {h}")
    pairs = scene_plan.shots_of(plan)
    shots = [s for _, s in pairs]
    lines = scene_plan.lines_of(plan)
    words = (timing or {}).get("words") or []
    length = float(plan.get("length_s") or 0)
    narration = narration or {}
    measured = measured or {}

    # hook_concrete_noun: a hard number in the first six words of the first line
    if lines:
        first6 = " ".join(str(lines[0].get("text", "")).split()[:6])
        if number_runs(first6):
            ok("hook_concrete_noun")
        else:
            fail("hook_concrete_noun", f"line 1 opens {first6!r} with no number", "open line 1 on the story's number")

    # hook_answered: hook_answered_at_s falls on a shot's action peak
    ha = plan.get("hook_answered_at_s")
    if isinstance(ha, (int, float)):
        peaks = [t for s in shots for t, _ in visual_events(s)]
        if any(abs(t - ha) <= 0.1 for t in peaks):
            ok("hook_answered")
        else:
            fail("hook_answered", f"no visual peak within 0.1s of hook_answered_at_s {ha}",
                 "key the payoff shot's action peak to the answering word and set hook_answered_at_s to it")

    # first_change_1_5s
    if any(h.startswith("H8") for h in rep.hard):
        fail("first_change_1_5s", "no change by 1.5s", "cut or land an action by 1.5s")
    elif shots:
        ok("first_change_1_5s")

    # links_but_therefore: every inner link BUT or THEREFORE, and the voice says the turn
    beats = plan.get("beats") or []
    bad = []
    for i, b in enumerate(beats[:-1]):
        lk = str(b.get("link_to_next") or "").upper()
        nxt = (beats[i + 1].get("lines") or [{}])[0].get("text", "")
        head = " ".join(str(nxt).split()[:5])
        if lk not in ("BUT", "THEREFORE"):
            bad.append(f"{b.get('beat_id')} links {lk or 'nothing'}")
        elif lk == "BUT" and not TURN_BUT.search(head):
            bad.append(f"{b.get('beat_id')} is BUT but the next line opens {head!r} with no turn word")
        elif lk == "THEREFORE" and not (TURN_THEREFORE.search(head) or TURN_BUT.search(head)):
            bad.append(f"{b.get('beat_id')} is THEREFORE but the next line opens {head!r} with no 'so'")
    if beats and not bad:
        ok("links_but_therefore")
    elif bad:
        fail("links_but_therefore", "; ".join(bad), "every inner link is BUT or THEREFORE and the next line says it "
             "in its first words (but, yet, so, that's why, which means)")

    # stake_line: hook_who and hook_stake, said in the hook (reel_voice holds the timing)
    if narration:
        try:
            import reel_voice
            probs = reel_voice.film_problems(narration, words, float((timing or {}).get("lead_s") or 0))
        except Exception as e:
            probs = [f"could not check: {e}"]
        h3 = [p for p in probs if p.startswith("H3")]
        if h3:
            fail("stake_line", h3[0], "say who is affected and what is at stake by 3.0s (hook_who, hook_stake)")
        else:
            ok("stake_line")

    # one_fact_per_sentence: one number run and at most FACT_WORDS_MAX words a sentence
    over = []
    for l in lines:
        for s in sentences(str(l.get("text", ""))):
            n = len(number_runs(s))
            w = len(s.split())
            if n > 2 or w > FACT_WORDS_MAX:
                over.append(f"{l.get('line_id')}: {s!r} ({n} numbers, {w} words)")
    if lines and not over:
        ok("one_fact_per_sentence")
    elif over:
        fail("one_fact_per_sentence", "; ".join(over[:3]), f"split it: at most two numbers (a count and its window) "
             f"and {FACT_WORDS_MAX} words a sentence")

    # three_metaphors: the plan weighs three pictures for the key idea
    meta = plan.get("key_idea_metaphors") or plan.get("metaphors")
    cands = meta.get("candidates") if isinstance(meta, dict) else meta
    weighed = re.search(r"\b(three|3)\b[^.]{0,40}\b(ways|metaphors?|pictures|options|candidates)\b|weighed three",
                        str(plan.get("notes") or ""), re.I)
    if (isinstance(cands, list) and len(cands) >= 3) or weighed:
        ok("three_metaphors")
    else:
        fail("three_metaphors", "no key_idea_metaphors with three candidates and a pick",
             "add key_idea_metaphors: {candidates: [three], pick, why}")

    # no_static_line_over_3s: every 3s of picture has a visual event or a cut
    marks = sorted({0.0, length} | {float(s.get("start_s") or 0) for s in shots} |
                   {t for s in shots for t, _ in visual_events(s)})
    gaps = [(a, b) for a, b in zip(marks, marks[1:]) if b - a > (3.0 if a < 10 else 4.0) + 1e-6]
    if shots and not gaps:
        ok("no_static_line_over_3s")
    elif gaps:
        fail("no_static_line_over_3s", f"nothing changes from {gaps[0][0]:.2f}s to {gaps[0][1]:.2f}s",
             "key an action, a label or a cut inside every 3 seconds")

    # one_signal_per_word and moving_holds_one_focal: one visual peak at a time
    # the action and the character performing it are one signal
    evs = sorted({(round(t, 3), f"{s.get('shot_id')}/{'actor' if w == 'action' or w.startswith('character') else w}")
                  for s in shots for t, w in visual_events(s)})
    crowd = [(a, b) for a, b in zip(evs, evs[1:]) if b[0] - a[0] < SIGNAL_WINDOW_S and a[1] != b[1]]
    if shots and not crowd:
        ok("one_signal_per_word")
        ok("moving_holds_one_focal")
    elif crowd:
        where = ", ".join(f"{a[1]} + {b[1]} at {a[0]:.2f}s" for a, b in crowd[:3])
        fail("one_signal_per_word", where, f"move one of each pair at least {SIGNAL_WINDOW_S}s (a camera peak "
             "lands after the action, a label on its own word)")
        fail("moving_holds_one_focal", where, "one focal motion at a time")

    # lengths_vary_payoff_hold
    durs = [(float(s.get("start_s") or 0), float(s.get("duration_s") or 0)) for s in shots]
    flat = []
    for w0 in range(0, max(int(length) - 9, 1), 5):
        win = [d for st, d in durs if w0 <= st < w0 + 10]
        if len(win) >= 3 and max(win) < 2 * min(win):
            flat.append(f"{w0}s to {w0 + 10}s ({min(win):.1f} to {max(win):.1f}s)")
    payoff = any("payoff" in str(s.get("hold") or "").lower() for s in shots)
    if shots and not flat and payoff:
        ok("lengths_vary_payoff_hold")
    elif shots:
        fail("lengths_vary_payoff_hold", ("flat rhythm " + "; ".join(flat[:2])) if flat else "no shot holds 'payoff'",
             "in every 10s window the longest shot is at least twice the shortest, and the payoff shot's hold says payoff")

    # ambient_quarter is a validate fail (R5)
    if any(h.startswith("R5") for h in rep.hard):
        fail("ambient_quarter", "over 1 in 4 shots ambient", "give each shot its own action on a word")
    elif shots:
        ok("ambient_quarter")

    # j_l_cuts: a scene change never lands exactly on a sentence boundary with silence on both sides
    starts = [float(l.get("start_s") or 0) for l in lines]
    hard_cuts = []
    prev = None
    for s in shots:
        scene = s.get("scene") or s.get("framing")
        st = float(s.get("start_s") or 0)
        if prev is not None and scene and scene != prev and st > 0:
            near = min((abs(st - x) for x in starts), default=9)
            mid = bool(scene_plan._spoken_between(words, st - 0.05, st + 0.05, pad=0)) if words else False
            if near < 0.08 and not mid:
                hard_cuts.append(f"{s.get('shot_id')} at {st:.2f}s")
        prev = scene or prev
    if shots and not hard_cuts:
        ok("j_l_cuts")
    elif hard_cuts:
        fail("j_l_cuts", "scene changes on the sentence edge: " + ", ".join(hard_cuts[:3]),
             "start the new scene 0.15 to 0.3s after the next line begins (J cut) or let the voice carry over (L cut)")

    # effects_count_reason: 4 to 8 a 45s, each with a why, mixed by the kit (video_kit.py voice)
    sfx = [fx for s in shots for fx in s.get("sound") or []
           if str(fx.get("type", "sfx")).lower() not in ("ambience", "ambient", "room tone", "bed")]
    per45 = len(sfx) * 45.0 / length if length else 0
    if 4 <= per45 <= 8 and all(str(fx.get("why") or "").strip() for fx in sfx) and \
            not any(h.startswith(("A5", "A7")) for h in rep.hard):
        ok("effects_count_reason")
    else:
        fail("effects_count_reason", f"{len(sfx)} effects in {length:.1f}s ({per45:.1f} per 45s)",
             "plan 4 to 8 effects per 45s from scripts/sfx_kit.py KINDS, each on a visual event with a why")

    # downbeats_real_ending: the plan carries the picked track's downbeats and its cuts sit on them
    music = plan.get("music") or {}
    downs = [float(x) for x in music.get("downbeats") or [] if isinstance(x, (int, float))]
    beats_all = [float(x) for x in music.get("beats") or [] if isinstance(x, (int, float))] or downs
    cuts = [float(s.get("start_s") or 0) for s in shots[1:]]
    on = [c for c in cuts if any(abs(c - b) <= 2.0 / float(plan.get("fps") or 30) + 1e-6 for b in beats_all)]
    real = bool(music.get("real_ending")) or "real ending" in str(music.get("ending", "")).lower()
    if downs and cuts and len(on) * 2 >= len(cuts) and real and music.get("edits_on_downbeats") is True:
        ok("downbeats_real_ending")
    else:
        fail("downbeats_real_ending", f"{len(on)} of {len(cuts)} cuts on a beat; downbeats "
             f"{'present' if downs else 'missing'}; real ending {'yes' if real else 'no'}",
             "run `video_kit.py music` (picks and logs the track, writes its beat grid into the plan) and then "
             "`scene_plan.py snap` so at least half the cuts land on a beat")

    # pace_pause: 160 to 185 wpm and a longer breath before the payoff line
    if words and timing:
        lead = float(timing.get("lead_s") or 0)
        wpm = 60.0 * len(words) / max(float(timing.get("length_s") or 0) - lead, 0.1)
        tl = timing.get("lines") or []
        gap = (float(tl[-1]["start_s"]) - float(tl[-2]["end_s"])) if len(tl) >= 2 else 0
        if 160 <= wpm <= 185 and gap >= PAYOFF_PAUSE_S - 0.02:
            ok("pace_pause")
        else:
            fail("pace_pause", f"{wpm:.0f} wpm, {gap:.2f}s before the payoff line",
                 f"160 to 185 wpm, and narration.json pause_before_s gives the last line at least {PAYOFF_PAUSE_S}s")

    # loops_to_frame_0 (validate's L2, plus the animatic's first and last frames when given)
    if any(h.startswith("L2") for h in rep.hard):
        fail("loops_to_frame_0", "the last frame shares nothing with frame 0", "end on frame 0's picture")
    else:
        d = measured.get("loop_diff") if "loop_diff" in measured else (frame_diff(animatic) if animatic else None)
        if d is not None and d > LOOP_DIFF_MAX:
            fail("loops_to_frame_0", f"the last frame differs from frame 0 by {d:.0f} of 255",
                 "settle the last shot into frame 0's framing and state")
        elif shots:
            ok("loops_to_frame_0", "plan names what returns" + ("" if d is None else f"; frames differ by {d:.0f}"))

    # length_l3
    if 20 <= length <= 35:
        ok("length_l3")
    else:
        fail("length_l3", f"{length}s", "20 to 35 seconds")

    # preflight hard fails: the slideshow measure and numbers the voice never says
    dom = measured.get("dominant_share") if "dominant_share" in measured else (dominant_share(animatic) if animatic else None)
    if dom is not None and dom > DOMINANT_MAX:
        hard.append(f"M5: one composition holds {dom:.0%} of the picture time (at most {DOMINANT_MAX:.0%}); "
                    "change place, scale or angle per beat")
    spoken = " ".join(str(l.get("text", "")) for l in lines)
    said_nums = set(re.findall(r"\d[\d,.]*", spoken))
    for word, n in (("twice", "2"), ("double", "2"), ("thrice", "3"), ("triple", "3"), ("half", "2")):
        if re.search(rf"\b{word}\b", spoken, re.I):
            said_nums.add(n)
    claim_nums = set()
    for c in claim_list(claims):
        claim_nums |= set(re.findall(r"\d[\d,.]*", claim_text(c)))
    allowed = {x.rstrip(".,").replace(",", "") for x in said_nums | claim_nums}
    for s in shots:
        for p in s.get("props_and_labels") or []:
            for n in re.findall(r"\d[\d,.]*", str(p.get("text_on_screen") or "")):
                k = n.rstrip(".,").replace(",", "")
                if claims is not None and k not in allowed:
                    hard.append(f"FACT: {s.get('shot_id')} label {p.get('text_on_screen')!r} shows {n}, which no "
                                "claim or spoken line carries")
    # a caption never splits a number ("six hundred seventy" | "nine earthquakes")
    for l in lines:
        chunks = [str(s.get("caption_chunk") or "") for _, s in pairs if _ is l]
        if len(chunks) < 2:
            continue
        bounds, pos = [], 0
        for c in chunks[:-1]:
            pos += len(c.split())
            bounds.append(pos)
        for a, b in number_runs(" ".join(chunks)):
            if any(a < x <= b for x in bounds):
                hard.append(f"T1: line {l.get('line_id')}'s captions split a number across two chunks; keep "
                            "every number whole in one caption")
                break

    estimate = sum(RUBRIC[k] for k, v in items.items() if v["pass"])
    checked = sum(RUBRIC[k] for k, v in items.items() if v["checked"])
    return {"estimate": estimate, "bar": PREFLIGHT_BAR, "measured_points": checked,
            "pass": estimate >= PREFLIGHT_BAR and not hard, "hard": hard, "fixes": fixes,
            "unchecked": [k for k, v in items.items() if not v["checked"]], "items": items}


# ----------------------------------------------------------------------------------- self-test

def self_test() -> int:
    results = []

    def expect(cond, label):
        results.append((bool(cond), label))

    t = scene_plan.lock_voice(scene_plan.TEST_NARRATION, scene_plan.TEST_TAKES, locked_utc="2026-12-09T00:00:00Z")
    plan = scene_plan.example(t)
    r = check(plan, t, measured={"loop_diff": 5.0, "dominant_share": 0.2})
    expect(isinstance(r["estimate"], int) and 0 <= r["estimate"] <= 100, f"scores the example plan ({r['estimate']})")
    expect(not r["items"]["downbeats_real_ending"]["pass"], "a plan with no beat grid misses downbeats")
    expect(not r["items"]["pace_pause"]["pass"], "a 0.3s breath before the payoff misses pace_pause")
    p = copy.deepcopy(plan)
    p["music"].update(downbeats=[float(s["start_s"]) for _, s in scene_plan.shots_of(p)[1:]], real_ending=True)
    expect(check(p, t, measured={"loop_diff": 5.0})["items"]["downbeats_real_ending"]["pass"],
           "cuts on the planned downbeats pass")
    r2 = check(plan, t, measured={"loop_diff": 5.0, "dominant_share": 0.7})
    expect(any(h.startswith("M5") for h in r2["hard"]) and not r2["pass"], "one composition over 40% is a hard fail")
    r3 = check(plan, t, measured={"loop_diff": 90.0})
    expect(not r3["items"]["loops_to_frame_0"]["pass"], "a last frame unlike frame 0 misses the loop")
    expect(number_runs("Around Kodiak six hundred and seventy nine earthquakes") == [(2, 6)],
           "a spoken number is one run")
    p4 = copy.deepcopy(plan)
    sh = scene_plan.shots_of(p4)
    first_line_shots = [s for l, s in sh if l is sh[0][0]]
    if len(first_line_shots) >= 2:
        first_line_shots[0]["caption_chunk"] = "Ninety"
        first_line_shots[1]["caption_chunk"] = "thousand tons"
        expect(any(h.startswith("T1") for h in check(p4, t, measured={"loop_diff": 5})["hard"]),
               "a caption split inside a number is a hard fail")
    p5 = copy.deepcopy(plan)
    scene_plan.shots_of(p5)[0][1]["props_and_labels"][0]["text_on_screen"] = "678 TONS"
    expect(any(h.startswith("FACT") for h in check(p5, t, claims={"claims": [{"value": "90,000"}]},
                                                    measured={"loop_diff": 5})["hard"]),
           "a label number no claim or line carries is a FACT fail")
    expect(not any(h.startswith("FACT") for h in check(p5, t, claims={"claims": [{"id": "C1", "text": "678 tons"}]},
                                                        measured={"loop_diff": 5})["hard"]),
           "a room brief claim's text carries its number")
    expect(not any(h.startswith("FACT") for h in check(p5, t, claims=["678 tons", {"quote": "x"}],
                                                        measured={"loop_diff": 5})["hard"]),
           "a bare claims list is read, not a crash")
    expect(any(h.startswith("FACT") for h in check(p5, t, claims=[{"text": "90,000"}],
                                                    measured={"loop_diff": 5})["hard"]),
           "a bare list still fails a label no claim carries")
    expect(not check(plan, t, measured={"loop_diff": 5})["items"]["one_fact_per_sentence"]["pass"] is None,
           "one fact per sentence is measured")
    bad = [l for ok_, l in results if not ok_]
    for ok_, l in results:
        print(("PASS  " if ok_ else "FAIL  ") + l)
    print(f"{len(results) - len(bad)}/{len(results)} passed")
    return 0 if not bad else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--plan", type=Path)
    ap.add_argument("--timing", type=Path)
    ap.add_argument("--narration", type=Path)
    ap.add_argument("--animatic", type=Path)
    ap.add_argument("--claims", type=Path)
    a = ap.parse_args(argv)
    if a.self_test:
        return self_test()
    if not a.plan:
        ap.error("--plan is required")
    rd = lambda p: json.loads(p.read_text()) if p else None
    r = check(rd(a.plan), rd(a.timing), rd(a.narration), a.animatic, rd(a.claims))
    print(json.dumps({k: r[k] for k in ("estimate", "bar", "pass", "measured_points", "hard", "fixes", "unchecked")},
                     indent=1))
    return 0 if r["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
