#!/usr/bin/env python3
"""Every way a velocity film can go wrong still ends in a film that posts (owner, December 10th, 2026).

The owner, after the first standalone velocity night ended with three stills: "there is no excuse
for failure ... The most important thing is outputting a video and not wasting my money ... no
runaway loops ... Exiting the loops without success is not an option here. So you need to close any
potential failure exits that could happen in the automation ... just make sure you do that all now
through simulation."

This drives scripts/director_room.py the way a producer does, through every combination of bad luck
(a judge that fails every plan and every cut, a preflight that never passes, a Gemini budget that is
already spent, a room past its deadline, notes that want a new voice, takes that read too slowly),
and asserts each run reaches a video the upload helper accepts (verdict_problems is empty), in a
bounded number of steps, with paid voicings inside the budget. It also walks THE FALLBACK LADDER of
scripts/velocity.py: no event sequence ends in stop, hold or skip, and a refusal never becomes a still.

  python3 tests/test_velocity_no_exit.py
"""
from __future__ import annotations

import copy
import itertools
import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import director_room as dr  # noqa: E402
import scene_plan  # noqa: E402
import velocity  # noqa: E402

MAX_STEPS = 80


def score(stage: str, passing: bool, sha: str | None = None) -> dict:
    s = dr._good_score(stage, sha)
    if not passing:
        for k in ("hook_test", "pairs_mean", "adds_beyond_words", "links_but_therefore"):
            s["items"][k] = {"pass": False, "evidence": "s1-a at 0.5s"}
        if stage == "cut":
            s["hard_checked"]["T1"] = "fail"
            s["hard_fails"] = [{"id": "T1", "where": "s1-b 1.2s", "evidence": "caption late"}]
    return s


def run_film(tmp: Path, *, judge_fails: bool, cut_fails: bool, preflight_fails: bool, budget_left: int | None,
             deadline_passed: bool, notes_want_revoice: bool, slow_takes: bool, motion_fails: bool = False) -> dict:
    root, index = tmp / "out", tmp / "index.json"
    ed = "2026-12-11-velocity-1"
    paid = {"voicings": 0}
    budget = {"left": budget_left}

    def left(state):
        return budget["left"]
    dr.voice_budget_left = left

    fake = {"sound": lambda v, stem=None, voice_only=False: {"failures": []},
            "motion": lambda v: {"failures": []},
            "duration": lambda v: float(json.loads((dr.room_dir(ed, root) / "scene_plan.json").read_text())["length_s"]),
            "transcript": lambda v, d: (" ".join(scene_plan.TEST_NARRATION["lines"]), "test"),
            "preflight": lambda plan, timing, nar, video, claims: (
                {"estimate": 70, "bar": 92, "pass": False, "hard": [], "fixes": ["pace_pause: add a pause"]}
                if preflight_fails else {"estimate": 95, "bar": 92, "pass": True, "hard": [], "fixes": []})}
    anim = dict(fake, motion=(lambda v: {"failures": ["only 1 composition held 1.5s"]}) if motion_fails else fake["motion"])
    st = dr.init(ed, "velocity", root)
    if deadline_passed:
        st["deadline_utc"] = "2000-01-01T00:00:00Z"
        dr.save(st, root)
    nar = dict(scene_plan.TEST_NARRATION, hook_options=[scene_plan.TEST_NARRATION["lines"][0], "Ninety thousand tons.",
                                                        "Ninety thousand tons, one camera."],
               hook_who="salmon", hook_stake="ninety thousand tons")
    nar["fact_check"] = {"by": "fact-checker", "lines_sha256": scene_plan.sha_of(nar["lines"])}
    takes = scene_plan.TEST_TAKES
    if slow_takes:
        takes = dict(takes, takes=[dict(t, seconds=t["seconds"] * 1.25) for t in takes["takes"]])
    fast = scene_plan.TEST_TAKES
    brief = {"proposition": "A deck camera now counts the catch.", "viewer": "Alaskans", "payoff_frame": "Two tallies.",
             "mandatories": [], "target_runtime_s": 20,
             "claims": [{"id": "c1", "text": "90,000 tons", "source_url": "https://example.org/a", "quote": "ninety thousand tons"}],
             "fact_check": {"by": "fact-checker", "signed": ["c1"], "open_flags": []}}
    beats = {"payoff_frame": "Two tallies.", "beats": [
        {"beat_id": f"b{i}", "summary": "One cause.", "traces_to": "the count", "link_to_next": lk}
        for i, lk in enumerate(["THEREFORE", "BUT", "BUT", "THEREFORE", "END"], 1)]}
    vid = tmp / "animatic.mp4"
    vid.write_bytes(b"animatic")
    film = tmp / "film.mp4"
    empty = {"premortem": "It flopped by second two.", "notes": []}
    note = {"id": "n1", "rubric": "H3", "where": "s1-a t=0.8s", "note": "Stake is late.", "evidence": "frame 45"}
    fact = {"id": "f1", "rubric": "FACT", "where": "l1", "note": "the line overstates", "evidence": "claim c1"}
    steps, renders, voice_tries = 0, 0, 0
    trail = []
    while steps < MAX_STEPS:
        steps += 1
        st = dr.load(ed, root)
        r = st["round"]
        trail.append(r)
        if r == "passed":
            break
        if r == "brief":
            assert not dr.submit_brief(st, brief, root)
        elif r == "beats":
            assert not dr.submit_beats(st, beats, root)
        elif r == "voice":
            # The producer voices once with whatever reads; a refusal it can pay for is re-voiced faster.
            use = takes if voice_tries == 0 else fast
            voice_tries += 1
            if budget["left"] is not None:
                if budget["left"] <= 0 and voice_tries > 1:
                    use = takes          # no money for new takes: the cached ones are all there is
                elif voice_tries > 1:
                    budget["left"] -= 2
            paid["voicings"] += 1
            errs = dr.submit_voice(st, nar, use, root=root)
            if errs and voice_tries > 6:
                raise AssertionError(f"the voice never locks: {errs}")
        elif r == "plan":
            t = dr.timing_of(st, root)
            assert not dr.submit_plan(st, scene_plan.example(t), root), "the example plan validates"
        elif r == "animatic":
            dr.submit_animatic(st, vid, root=root, checks=anim)
        elif r == "room":
            roles = dr.round_roles(st)      # the full panel once, then the fact checker alone
            for role in roles:
                ns = [dict(fact)] if (role == "fact-checker" and notes_want_revoice) else \
                     ([dict(note)] if role == "critic-craft" else [])
                errs = dr.submit_notes(st, role, dict(empty, agent=role, strict=True, notes=ns), root)
                assert not errs, errs
            st["suspicious"] = False
            merged = [{"note_ids": ["critic-craft:n1"], "response": "reject", "reason": "lands at 0.8s"}] \
                if "critic-craft" in roles else []
            if notes_want_revoice:
                merged.append({"note_ids": ["fact-checker:f1"], "response": "accept", "change": "line 1 rewritten"})
            errs = dr.submit_debate(st, {"moderator": "room-moderator", "director": "director",
                                         "decision_log": ["kept"], "merged": merged}, root)
            assert not errs, errs
            if notes_want_revoice and dr.can_revoice(st):
                dr.revoice(st, "voice", "fact-checker f1 rewrites line 1", root)
                dr.save(st, root)
                continue
            if st.get("needs_replan"):
                t = dr.timing_of(st, root)
                p2 = scene_plan.example(t)
                p2["notes"] = f"changed for the notes, step {steps}"
                assert not dr.submit_plan(st, p2, root)
                dr.submit_animatic(st, vid, root=root, checks=anim)
            dr.submit_score(st, score("plan", not judge_fails), root)
            dr.save(st, root)
        elif r in ("render", "cut"):
            renders += 1
            film.write_bytes(b"film render %d" % renders)
            res = dr.cut(ed, film, score("cut", not cut_fails, dr.sha256_file(film)), root=root, checks=fake, index=index)
            if res.get("released_at_cap"):
                film = Path(res["released"]["video"])
        else:
            raise AssertionError(f"unknown round {r}")
        dr.save(st, root) if r not in ("room", "render", "cut") else None
    final = dr.load(ed, root)
    released = [Path(c["video"]) for c in final.get("cuts") or [] if c.get("sha256") in (final.get("final") or {})]
    ok_video = any(not dr.verdict_problems(v, index) for v in released if v.is_file()) or \
        (film.is_file() and not dr.verdict_problems(film, index))
    return {"round": final["round"], "steps": steps, "renders": renders, "voicings": paid["voicings"],
            "review_rounds": final.get("review_round"), "revoices": final.get("revoices", 0), "video": ok_video,
            "trail": trail}


class NoExit(unittest.TestCase):
    def test_every_bad_luck_still_posts_a_film(self):
        real_left = dr.voice_budget_left
        try:
            for combo in itertools.product([False, True], [False, True], [False, True], [None, 0, 40],
                                           [False, True], [False, True], [False, True], [False, True]):
                judge, cutf, pre, bud, late, revo, slow, mot = combo
                with tempfile.TemporaryDirectory(prefix="noexit_") as d:
                    res = run_film(Path(d), judge_fails=judge, cut_fails=cutf, preflight_fails=pre, budget_left=bud,
                                   deadline_passed=late, notes_want_revoice=revo, slow_takes=slow, motion_fails=mot)
                label = (f"judge_fails={judge} cut_fails={cutf} preflight_fails={pre} budget={bud} late={late} "
                         f"revoice_notes={revo} slow={slow} motion_fails={mot}")
                self.assertEqual(res["round"], "passed", f"{label}: stuck at {res['round']} after {res['steps']} steps "
                                 f"({' > '.join(res['trail'][-12:])})")
                self.assertTrue(res["video"], f"{label}: ended without a video the upload helper accepts")
                self.assertLess(res["steps"], MAX_STEPS, f"{label}: a runaway loop")
                self.assertLessEqual(res["revoices"], dr.REVOICE_CAP, f"{label}: re-voiced past the cap")
                self.assertLessEqual(res["voicings"], 1 + dr.REVOICE_CAP + 3, f"{label}: voiced {res['voicings']} times")
                self.assertLessEqual(res["renders"], 6, f"{label}: {res['renders']} renders")
        finally:
            dr.voice_budget_left = real_left

    def test_ladder_never_stops_and_never_stills_a_refusal(self):
        events = sorted(velocity.LADDER_EVENTS)
        for seq in itertools.product(events, repeat=3):
            hist = []
            for ev in seq:
                step = velocity.next_step(ev, hist, "youtube" if ev == "platform_cap" else None)
                self.assertNotIn(step["step"], ("stop", "hold", "skip", "none"), f"{seq}: {step}")
                if ev in ("gate_refused", "budget_spent"):
                    self.assertNotEqual(step["step"], "photo_post", f"{seq}: a refusal or a spent budget became a still")
                hist.append(ev)

    def test_reviewed_twice_posts_with_its_open_items(self):
        with tempfile.TemporaryDirectory() as d:
            rev = Path(d) / "film_review.json"
            checks = {k: "pass" for k in velocity.AI_TELLS}
            checks["polish"] = "fail"
            post = {"format": "film", "film_review": str(rev), "made_by": {"art": "a", "copy": "b"},
                    "readback": {}, "platforms": []}
            rev.write_text(json.dumps({"checks": checks, "rounds": 1}))
            self.assertTrue(any("polish" in e for e in velocity.quality_problems(post)),
                            "a first-round fail is a work order")
            rev.write_text(json.dumps({"checks": checks, "rounds": velocity.REVIEW_ROUNDS}))
            self.assertFalse(any("polish" in e for e in velocity.quality_problems(post)),
                             "at the last review round the film posts with its open items recorded")


if __name__ == "__main__":
    unittest.main(verbosity=1)
