#!/usr/bin/env python3
"""Every owner rule in config/owner_rules.json, replayed against the check that enforces it.

The owner, December 8th, 2026: "If I have to literally watch every single video and walk you
through all the fixes... what is the really the purpose of you?" So each rule he set is proved in
code. Each test below replays the failure that prompted a rule as a fixture (media synthesized with
ffmpeg and numpy, or the real render when it is on this machine) and asserts the gate now blocks
it, then asserts a good example passes. Hermetic: no network, no paid call, nothing posted.

Run:  python3 tests/test_owner_rules.py
Optional local replays of real renders: set OWNER_RULES_REPLAY_DIR to a checkout whose out/ holds
recut/2026-12-07-velocity-2/reel.mp4 (the Nail Ridge still Reel). Without it, that replay is skipped
and the synthesized fixture still runs.
"""
from __future__ import annotations

import copy
import json
import os
import re
from unittest import mock
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

REPO = Path(__file__).resolve().parent.parent
# The room's round cap reads the LIVE session's review share (run_cost.review_now), so inside a run
# that is at the ten percent cap three round-cap tests failed for a reason that is not theirs
# (2026-12-23 weekly pass). The rules are tested against an empty review bill unless a caller sets one.
os.environ.setdefault("RUN_COST_REVIEW_SHARE", "0.0")
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "tests"))

import numpy as np  # noqa: E402

import beat_weight  # noqa: E402
import caption_gate  # noqa: E402
import director_room  # noqa: E402
import format_mix  # noqa: E402
import geo_check  # noqa: E402
import human_pace  # noqa: E402
import mcp_publish_guard  # noqa: E402
import motion_check  # noqa: E402
import music_log  # noqa: E402
import paid_outputs  # noqa: E402
import reel_voice  # noqa: E402
import scene_plan  # noqa: E402
import site_build  # noqa: E402
import sound_check  # noqa: E402
import story_guard  # noqa: E402
import upload_post_rest  # noqa: E402
import velocity  # noqa: E402
import voice_mode  # noqa: E402
import word_ban  # noqa: E402
import wrap_run  # noqa: E402

RULES = json.loads((REPO / "config" / "owner_rules.json").read_text())["rules"]
TMP: Path | None = None
MEDIA: dict[str, Path] = {}

# A full LinkedIn post that clears every caption rule (the Kodiak records post, December 7th).
FULL_LI = ("$40 an hour is the Kodiak Island Borough rate for public records research, with the first five "
           "hours free each month. " * 3 + "\n\n" +
           "A deputy clerk said many requests lately look AI generated. Public testimony is set for December "
           "17th and the Assembly voted 4 to 0 to introduce it. " * 2).strip()
SHORT = "$40 an hour for Kodiak records research"


def blocks(platform, text, **kw):
    kw.setdefault("kind", "video")
    return caption_gate.review(platform, text, rewrite=False, **kw).blocks


def setUpModule():
    """Build every media fixture once."""
    global TMP
    if not shutil.which("ffmpeg"):
        raise unittest.SkipTest("ffmpeg is needed for the media fixtures")
    TMP = Path(tempfile.mkdtemp(prefix="owner_rules_"))
    t, music, voice, lines = sound_check._parts()
    secs = len(t) / sound_check.RATE

    def mix(name, **kw):
        x, v = sound_check._mix(t, music, voice, lines, **kw)
        sound_check._wav(TMP / f"{name}.wav", x)
        sound_check._wav(TMP / f"{name}_voice.wav", v)
        sound_check._mux(TMP / f"{name}.wav", TMP / f"{name}.mp4", secs)
        MEDIA[name] = TMP / f"{name}.mp4"
        MEDIA[name + "_voice"] = TMP / f"{name}_voice.wav"
    mix("good")
    mix("buried", under=28.0)          # Petersburg, measured 26 to 30.5 dB under the voice
    mix("lateband", music_gain_early=-30.0)
    mix("late", lead=1.6)

    w, h, fps = 270, 480, 10
    rng = np.random.default_rng(7)
    still = motion_check._still(rng, w, h)

    def push():                        # one painting under a slow push, then a card: Nail Ridge
        for i in range(20 * fps):
            yield motion_check._zoom(still, 1.0 + 0.25 * i / (20 * fps))
        for _ in range(3 * fps):
            yield np.full((h, w), 30.0)
    motion_check._write(push(), TMP / "still_push.mp4", w, h, fps)

    def slides():                      # five slides held on a timer
        for k in range(5):
            s = motion_check._still(np.random.default_rng(40 + k), w, h)
            for _ in range(4 * fps):
                yield s
    motion_check._write(slides(), TMP / "slides.mp4", w, h, fps)
    motion_check.make_test_film(TMP / "film_silent.mp4")
    for name, pic in (("still_voice", "still_push.mp4"), ("film", "film_silent.mp4")):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(TMP / pic), "-i", str(TMP / "good.wav"),
                        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-shortest",
                        str(TMP / f"{name}.mp4")], check=True)
        # A narrated render always ships with its voice stem beside it (deck_reel.keep_stem).
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(TMP / "good_voice.wav"),
                        str(TMP / f"{name}.mp4") + sound_check.STEM_SUFFIX], check=True)
        MEDIA[name] = TMP / f"{name}.mp4"
    MEDIA["still_push"] = TMP / "still_push.mp4"
    MEDIA["slides"] = TMP / "slides.mp4"


def tearDownModule():
    if TMP:
        shutil.rmtree(TMP, ignore_errors=True)


def fresh_copy(name: str) -> Path:
    """A copy with no sidecar, so every check runs from scratch on the bytes."""
    d = Path(tempfile.mkdtemp(dir=TMP))
    out = d / MEDIA[name].name
    shutil.copy(MEDIA[name], out)
    stem = Path(str(MEDIA[name]) + sound_check.STEM_SUFFIX)
    if stem.is_file():
        shutil.copy(stem, Path(str(out) + sound_check.STEM_SUFFIX))
    return out


def replay(rel: str) -> Path | None:
    for base in (os.environ.get("OWNER_RULES_REPLAY_DIR"), str(REPO)):
        if base and (Path(base) / "out" / rel).is_file():
            return Path(base) / "out" / rel
    return None


def timing_and_plan():
    timing = scene_plan.lock_voice(scene_plan.TEST_NARRATION, scene_plan.TEST_TAKES, locked_utc="2026-12-09T00:00:00Z")
    return timing, scene_plan.example(timing)


def hard_ids(report) -> set[str]:
    return {h.split()[0].rstrip(":") for h in report.hard}


class Fakes:
    """Measured checks stubbed for the room tests; the media tests above run the real ones."""
    ok = {"sound": lambda v, stem=None, voice_only=False: {"failures": []},
          "motion": lambda v: {"failures": []},
          "duration": lambda v: 5.45,
          "transcript": lambda v, d: (" ".join(scene_plan.TEST_NARRATION["lines"]), "test")}


def room_to_render(root: Path, edition: str, lane: str = "velocity") -> dict:
    """Drive one edition through the room to an approved plan, as the agents would."""
    st = director_room.init(edition, lane, root)
    brief = {"proposition": "A deck camera now counts the catch.", "viewer": "Alaskans on Instagram",
             "payoff_frame": "Two tallies side by side.", "mandatories": [], "target_runtime_s": 20,
             "claims": [{"id": "c1", "text": "90,000 tons", "source_url": "https://example.org/a",
                         "quote": "ninety thousand tons"}],
             "fact_check": {"by": "fact-checker", "signed": ["c1"], "open_flags": []}}
    assert not director_room.submit_brief(st, brief, root)
    beats = {"payoff_frame": "Two tallies.", "beats": [
        {"beat_id": f"b{i}", "summary": "One cause.", "traces_to": "the count", "link_to_next": lk}
        for i, lk in enumerate(["THEREFORE", "BUT", "BUT", "THEREFORE", "END"], 1)]}
    assert not director_room.submit_beats(st, beats, root)
    lines = scene_plan.TEST_NARRATION["lines"]
    nar = dict(scene_plan.TEST_NARRATION, hook_options=[lines[0], "Ninety thousand tons a season.",
                                                        "Ninety thousand tons, one deck camera."],
               hook_who="salmon", hook_stake="ninety thousand tons",
               fact_check={"by": "fact-checker", "lines_sha256": scene_plan.sha_of(lines)})
    assert not director_room.submit_voice(st, nar, scene_plan.TEST_TAKES, root=root)
    plan = scene_plan.example(director_room.timing_of(st, root))
    assert not director_room.submit_plan(st, plan, root)
    vid = root / "animatic.mp4"
    vid.write_bytes(b"animatic")
    assert not director_room.submit_animatic(st, vid, root=root, checks=Fakes.ok)
    if lane in director_room.ROOM_FREE_LANES:   # a velocity animatic goes straight to render (Dec 17)
        assert st["round"] == "render", st["round"]
        director_room.save(st, root)
        return st
    note = {"id": "n1", "rubric": "H3", "where": "s1-a t=0.8s", "note": "Stake is late.", "evidence": "frame 45 is sky"}
    roles = director_room.round_roles(st)   # a velocity film reads with the judge alone (Dec 17)
    for role in roles:
        director_room.submit_notes(st, role, {"agent": role, "premortem": "It flopped at second two.",
                                              "notes": [note] if role == "critic-craft" else []}, root)
    full = "critic-craft" in roles
    assert not director_room.submit_debate(st, {
        "moderator": "room-moderator" if full else "", "director": "director",
        "decision_log": ["kept the stake at 0.8s" if full else "no fact flags"],
        "merged": [{"note_ids": ["critic-craft:n1"], "response": "reject", "reason": "it lands at 0.8s"}]
                  if full else []}, root)
    res = director_room.submit_score(st, director_room._good_score("plan"), root)
    director_room.save(st, root)
    assert res["pass"], res
    return st


class OwnerRules(unittest.TestCase):

    # ------------------------------------------------------------------ the registry itself

    def test_registry_and_tests_match_one_to_one(self):
        ids = [r["id"] for r in RULES]
        self.assertEqual(len(ids), len(set(ids)), "duplicate rule ids")
        tests = sorted(n for n in dir(self) if n.startswith("test_") and n != "test_registry_and_tests_match_one_to_one")
        named = sorted(r["test"] for r in RULES)
        self.assertEqual(named, tests, "every rule names its test here, and every test here is a rule")
        for r in RULES:
            self.assertTrue(r["words"] or r["basis"], f"{r['id']} carries the owner's words or the basis")
            self.assertRegex(r["date"], r"^\d{4}-\d{2}-\d{2}$")
            self.assertTrue(r["check"], f"{r['id']} names the check that enforces it")
            for c in r["check"]:
                self.assertTrue((REPO / c.split()[0].rstrip(",")).exists(), f"{r['id']}: {c} is not in the repo")

    # ------------------------------------------------------------------ video, sound and picture

    def test_petersburg_sound_clash(self):
        r = sound_check.check(MEDIA["buried"], voice=MEDIA["buried_voice"], record_it=False)
        self.assertEqual(r["verdict"], "fail")
        self.assertTrue(any("buried" in f for f in r["failures"]), r["failures"])
        lo, hi = sound_check.VOICE_OVER_MUSIC
        for measured in (26.2, 30.5):   # what the Petersburg film measured, December 8th
            self.assertGreater(measured, hi)
        good = sound_check.check(MEDIA["good"], voice=MEDIA["good_voice"], record_it=False)
        self.assertEqual(good["verdict"], "pass", good["failures"])
        self.assertTrue(lo <= good["measurements"]["voice_over_music_db"] <= hi)

    def test_late_music(self):
        r = sound_check.check(MEDIA["lateband"], voice=MEDIA["lateband_voice"], record_it=False)
        self.assertTrue(any("only comes in at the end" in f for f in r["failures"]), r["failures"])
        r = sound_check.check(MEDIA["late"], record_it=False)
        self.assertTrue(any("from the start" in f for f in r["failures"]), r["failures"])
        timing, plan = timing_and_plan()
        late = copy.deepcopy(plan)
        late["music"]["in_at_frame"] = 45
        self.assertIn("A2", hard_ids(scene_plan.validate(late, timing)))
        self.assertTrue(scene_plan.validate(plan, timing).ok)

    def test_still_with_voice(self):
        r = motion_check.check(MEDIA["still_voice"], "film", sheet=False, record=False)
        self.assertEqual(r["verdict"], "fail")
        self.assertTrue(any("still picture" in f for f in r["failures"]), r["failures"])
        real = replay("recut/2026-12-07-velocity-2/reel.mp4")
        if real:
            rr = motion_check.check(real, "film", sheet=False, record=False)
            self.assertEqual(rr["verdict"], "fail", "the real Nail Ridge Reel must fail")
        good = motion_check.check(MEDIA["film"], "film", sheet=False, record=False)
        self.assertEqual(good["verdict"], "pass", good["failures"])

    def test_no_slideshow(self):
        for kind in ("slides", "auto", "film"):
            r = motion_check.check(MEDIA["slides"], kind, sheet=False, record=False)
            self.assertEqual((r["verdict"], r["kind"]), ("fail", "film"), f"asked as {kind}")
        timing, plan = timing_and_plan()
        shot = plan["beats"][0]["lines"][0]["shots"][0]
        zoom = copy.deepcopy(plan)
        zoom["beats"][0]["lines"][0]["shots"][0]["action"] = dict(shot["action"], who="camera", verb="zooms in")
        self.assertIn("SLIDESHOW", hard_ids(scene_plan.validate(zoom, timing)))
        timer = copy.deepcopy(plan)
        timer["beats"][0]["lines"][0]["shots"][1]["characters"][0]["then_at"] = 0.55
        self.assertIn("C4", hard_ids(scene_plan.validate(timer, timing)))
        same = copy.deepcopy(plan)
        for _, s in scene_plan.shots_of(same)[:3]:
            s["camera"]["angle"] = "wide"
        self.assertIn("R4", hard_ids(scene_plan.validate(same, timing)))
        self.assertTrue(scene_plan.validate(plan, timing).ok)

    def test_characters_act_the_words(self):
        timing, plan = timing_and_plan()
        for verb in ("slides in", "appears"):
            bad = copy.deepcopy(plan)
            bad["beats"][0]["lines"][0]["shots"][1]["characters"][0]["verb"] = verb
            self.assertIn("C1", hard_ids(scene_plan.validate(bad, timing)), verb)
        elsewhere = copy.deepcopy(plan)
        elsewhere["beats"][0]["lines"][0]["shots"][1]["characters"][0]["acts_on_words"] = "by hand"
        self.assertIn("C2", hard_ids(scene_plan.validate(elsewhere, timing)))
        side = copy.deepcopy(plan)
        side["beats"][0]["lines"][0]["shots"][1]["characters"][0]["entrance"] = "slide-left"
        self.assertIn("C3", hard_ids(scene_plan.validate(side, timing)))
        echo = copy.deepcopy(plan)
        echo["beats"][0]["lines"][0]["shots"][0]["what_it_adds_beyond_the_words"] = "Salmon."
        self.assertIn("P5", hard_ids(scene_plan.validate(echo, timing)))
        self.assertTrue(scene_plan.validate(plan, timing).ok)

    def test_room_before_render(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            st = director_room.init("2026-12-09-rule", "velocity", root)
            self.assertTrue(director_room.approved("2026-12-09-rule", root), "nothing renders before the room")
            with self.assertRaises(director_room.RoomError):
                director_room.submit_plan(st, {}, root)   # a plan before the voice is locked
            timing, plan = timing_and_plan()
            other = scene_plan.lock_voice(scene_plan.TEST_NARRATION, dict(scene_plan.TEST_TAKES, takes=[
                dict(scene_plan.TEST_TAKES["takes"][0], seconds=3.1), scene_plan.TEST_TAKES["takes"][1]]))
            self.assertIn("LAW1", hard_ids(scene_plan.validate(plan, other)))
            self.assertFalse(scene_plan.validate(plan, None).ok)
            room_to_render(root, "2026-12-09-good")
            self.assertEqual(director_room.approved("2026-12-09-good", root), [])

    def test_edit_loop_routes_back_before_the_cap(self):
        with tempfile.TemporaryDirectory() as d:
            root, index = Path(d) / "out", Path(d) / "index.json"
            ed = "2026-12-09-loop"
            room_to_render(root, ed, "film")           # the five-round lanes; velocity caps at three
            film = Path(d) / "film.mp4"
            buried = dict(Fakes.ok, sound=lambda v, stem=None, voice_only=False: {
                "failures": ["the voice sits 28.0 dB over the music while it speaks (9 to 20): the music is buried"]})
            outs = []
            for n in range(1, 4):
                film.write_bytes(b"cut %d" % n)
                outs.append(director_room.cut(ed, film, director_room._good_score("cut", director_room.sha256_file(film)),
                                              root=root, checks=buried, index=index))
                self.assertTrue(director_room.verdict_problems(film, index), f"failing cut {n} has no verdict")
            self.assertFalse(any(o["pass"] for o in outs))
            self.assertEqual(outs[0]["fixes"][0]["route"], "remix")
            self.assertEqual(outs[2].get("escalated_to"), "plan", "the cap sends it back, never out")
            # The loop goes on: replan, room, render, cut again until it passes.
            st = director_room.load(ed, root)
            _, plan = timing_and_plan()
            director_room.submit_plan(st, scene_plan.example(director_room.timing_of(st, root)), root)
            director_room.submit_animatic(st, root / "animatic.mp4", root=root, checks=Fakes.ok)
            director_room._look(st, root, {"id": "n1", "rubric": "H3", "where": "0.8s", "note": "Late.", "evidence": "sky"},
                               {"premortem": "Flopped at two.", "agent": "x", "notes": []})
            self.assertTrue(director_room.submit_score(st, director_room._good_score("plan"), root)["pass"])
            director_room.save(st, root)
            low = director_room._good_score("cut")
            film.write_bytes(b"cut 4")
            low["video_sha256"] = director_room.sha256_file(film)
            for k in ("hook_test", "pairs_mean", "adds_beyond_words"):
                low["items"][k] = {"pass": False, "evidence": "s1-a"}
            # That plan score was review round five, so this cut is past the cap: it ends the loop.
            self.assertEqual(director_room.load(ed, root)["review_round"], 5)
            r = director_room.cut(ed, film, low, root=root, checks=Fakes.ok, index=index)
            self.assertFalse(r["pass"])
            self.assertEqual(r["total"], 82, "82 is under the bar of 85")
            self.assertTrue(r.get("released_at_cap"), "past round five the best cut ships, no hold")
            self.assertEqual(director_room.verdict_problems(film, index), [])

    def test_review_five_round_cap_ships_best(self):
        with tempfile.TemporaryDirectory() as d:
            root, index = Path(d) / "out", Path(d) / "index.json"
            ed = "2026-12-09-cap"
            room_to_render(root, ed, "film")               # review round 1, the plan passed (a five-round lane)
            low = director_room._good_score("cut")
            for k in ("hook_test", "pairs_mean", "adds_beyond_words"):
                low["items"][k] = {"pass": False, "evidence": "s1-a"}
            worse = director_room._good_score("cut")
            for k in ("hook_test", "pairs_mean", "adds_beyond_words", "stake_line", "pace_pause"):
                worse["items"][k] = {"pass": False, "evidence": "s1-a"}
            buried = dict(Fakes.ok, sound=lambda v, stem=None, voice_only=False: {
                "failures": ["the voice sits 28.0 dB over the music while it speaks (9 to 20): the music is buried"]})
            films, outs = [], []
            for n, (score, checks) in enumerate(((low, buried), (low, Fakes.ok), (worse, buried)), 2):
                f = Path(d) / f"cut{n}.mp4"
                f.write_bytes(b"cut %d" % n)
                films.append(f)
                st = director_room.load(ed, root)
                if st["round"] == "plan":                  # round two replanned it; through the room again
                    director_room.submit_plan(st, scene_plan.example(director_room.timing_of(st, root)), root)
                    director_room.submit_animatic(st, root / "animatic.mp4", root=root, checks=Fakes.ok)
                    director_room._look(st, root, {"id": "n1", "rubric": "H3", "where": "0.8s", "note": "Late.", "evidence": "sky"},
                                       {"premortem": "Flopped at two.", "agent": "x", "notes": []})
                    self.assertTrue(director_room.submit_score(st, director_room._good_score("plan"), root)["pass"])
                    director_room.save(st, root)
                sc = dict(score, video_sha256=director_room.sha256_file(f))
                outs.append(director_room.cut(ed, f, sc, root=root, checks=checks, index=index))
                if n < 4:
                    self.assertTrue(director_room.verdict_problems(f, index), f"{f.name} does not ship before the cap")
            self.assertFalse(any(o.get("released_at_cap") for o in outs[:-1]), "nothing ships before round five")
            self.assertTrue(director_room.verdict_problems(films[0], index), "a worse earlier cut stays unreleased")
            last = outs[-1]
            self.assertEqual(last["review_round"], 6)
            self.assertTrue(last["released_at_cap"] and not last["pass"])
            # The best cut is the one with no routed sound fix and 82 points (cut3), not the last one.
            self.assertEqual(last["released"]["sha256"], director_room.sha256_file(films[1]))
            self.assertEqual(director_room.verdict_problems(films[1], index), [])
            self.assertTrue(director_room.verdict_problems(films[-1], index), "the worse cut is not released")
            self.assertEqual(director_room.load(ed, root)["round"], "passed")

    def test_watch_and_listen_before_posting(self):
        still = fresh_copy("still_voice")
        m = {"media_type": "video", "user": "alaska_ai", "platform": "facebook",
             "media": [{"path": str(still)}]}
        probs = upload_post_rest.video_check_problems(m)
        self.assertTrue(any("motion:" in p for p in probs), probs)
        self.assertTrue(upload_post_rest.room_verdict_problems(m))
        film = fresh_copy("film")
        self.assertEqual(upload_post_rest.video_check_problems(dict(m, media=[{"path": str(film)}])), [])
        with tempfile.TemporaryDirectory() as d, mock.patch.object(director_room, "INDEX", Path(d) / "none.json"):
            args = {"user": "alaska_ai", "platforms": ["instagram"], "title": "$40 an hour for Kodiak records. " * 3,
                    "videoPathOrUrl": str(still)}
            mcp = mcp_publish_guard.check_call("mcp__Upload-Post__upload_video", args)
            self.assertTrue(any("sound and motion check" in p for p in mcp), mcp)
            self.assertTrue(any("director's room" in p for p in mcp), mcp)

    def test_owner_ask_never_skips_quality(self):
        film = fresh_copy("film")
        m = {"media_type": "video", "user": "alaska_ai", "platform": "facebook", "media": [{"path": str(film)}],
             "operator": {"message_id": "cmsg_test", "words": "get it out now"}}
        with tempfile.TemporaryDirectory() as d, mock.patch.object(director_room, "INDEX", Path(d) / "none.json"):
            self.assertTrue(upload_post_rest.room_verdict_problems(m), "his ask still needs the room's verdict")
            args = {"user": "alaska_ai", "platforms": ["instagram"], "videoPathOrUrl": str(film),
                    "title": "$40 an hour for Kodiak records. " * 3, "_operator": {"message_id": "cmsg_test"}}
            mcp = mcp_publish_guard.check_call("mcp__Upload-Post__upload_video", args)
            self.assertTrue(any("director's room" in p for p in mcp), mcp)
        still = fresh_copy("still_voice")
        self.assertTrue(upload_post_rest.video_check_problems(dict(m, media=[{"path": str(still)}])))
        # The ask still skips what it is meant to skip: the repeat check and the format mix.
        self.assertIsNone(format_mix.check("facebook", "photos", [], [], operator=True))

    # ------------------------------------------------------------------ captions

    def test_thin_captions(self):
        self.assertTrue(any("full post needs 400" in b for b in blocks("linkedin", SHORT, kind="photos")))
        call = {"user": "alaska_ai", "photosPathsOrUrls": ["https://x/a.jpg"], "title": SHORT,
                "platforms": ["linkedin", "facebook", "telegram", "instagram"],
                "platformOptions": {"linkedinTitle": FULL_LI, "instagramTitle": SHORT}}
        probs = mcp_publish_guard.check_call("mcp__Upload-Post__upload_photos", call)
        self.assertTrue(any("linkedinTitle is ignored" in p for p in probs), probs)
        self.assertTrue(any("on telegram" in p and "needs 150" in p for p in probs), probs)
        self.assertEqual(blocks("linkedin", FULL_LI, kind="photos"), [])
        good = mcp_publish_guard.check_call("mcp__Upload-Post__upload_photos",
                                            dict(call, platforms=["linkedin"], title=FULL_LI, platformOptions={}))
        self.assertFalse(any("needs 400" in p or "ignored" in p for p in good), good)

    def test_sources_in_first_comment(self):
        for tail in ("Sources: Kodiak Island Borough agenda packet, December 4th.", "https://kodiakak.us/agenda"):
            r = caption_gate.review("linkedin", FULL_LI + "\n\n" + tail, kind="photos")
            self.assertNotIn(tail, r.text)
            self.assertIn(tail, r.sources)
        r = caption_gate.review("linkedin", FULL_LI, kind="photos")
        self.assertEqual(r.sources, [])
        self.assertTrue(r.text.strip().endswith("introduce it."))

    def test_seven_day_story_rule(self):
        items = [{"at": "2026-12-06T20:15:00+00:00", "kind": "live", "platform": "x", "job_id": "g1",
                  "text": "Alaska isn't alone. Nine states elected governors who back a pause on new data centers. "
                          "Texas, Georgia, Ohio, Michigan, New Mexico and Alaska. Governor-elect Jonathan "
                          "Kreiss-Tomkins ran on a moratorium."}]
        again = {"text": "Nine incoming governors back a pause on new data centers. Alaska's is one of them. "
                         "Kreiss-Tomkins, Texas, Georgia, Ohio."}
        when = datetime(2026, 12, 7, 16, 0, tzinfo=timezone.utc)
        self.assertEqual(story_guard.judge(again, items, when=when)["verdict"], "repeat")
        later = when + timedelta(days=4)
        self.assertEqual(story_guard.judge(again, items, when=later)["verdict"], "repeat", "inside the week")
        fresh = {"text": "Petersburg Borough adopts a 90-day moratorium on cryptocurrency mining and names a task force."}
        self.assertEqual(story_guard.judge(fresh, items, when=when, pick=True)["verdict"], "clear")

    def test_per_platform_dedup(self):
        items = [{"at": "2026-12-06T20:15:00+00:00", "kind": "live", "platform": "x", "job_id": "g1",
                  "text": "Nine states elected governors who back a pause on new data centers. Texas, Georgia, "
                          "Ohio, Michigan, New Mexico and Alaska. Kreiss-Tomkins ran on a moratorium."}]
        again = {"text": "Nine incoming governors back a pause on new data centers. Alaska's is one of them. "
                         "Kreiss-Tomkins, Texas, Georgia, Ohio."}
        when = datetime(2026, 12, 7, 16, 0, tzinfo=timezone.utc)
        self.assertEqual(story_guard.judge(again, items, when=when, platform="x")["verdict"], "repeat")
        self.assertEqual(story_guard.judge(again, items, when=when, platform="facebook")["verdict"], "clear")

    def test_human_pace(self):
        t0 = datetime(2026, 12, 9, 18, 0, tzinfo=timezone.utc)
        burst = [t0 + timedelta(seconds=20 * k) for k in range(3)]
        slot = human_pace.next_slot("instagram", t0 + timedelta(seconds=30), burst)
        self.assertGreaterEqual(slot - max(burst), timedelta(minutes=20))
        yt = human_pace.next_slot("youtube", t0 + timedelta(minutes=30), [t0])
        self.assertGreaterEqual(yt - t0, timedelta(minutes=120))
        quiet = t0 + timedelta(hours=3)
        self.assertEqual(human_pace.next_slot("instagram", quiet, burst), quiet)

    def test_banned_words(self):
        self.assertEqual(len(word_ban.hits("Nine governors and the gap that matters, a pattern.")), 3)
        self.assertEqual(word_ban.hits("Singapore has no matter of patterned fabric."), [])
        timing, plan = timing_and_plan()
        bad = copy.deepcopy(plan)
        bad["beats"][0]["lines"][0]["shots"][0]["props_and_labels"][0]["text_on_screen"] = "The gap"
        self.assertIn("HOUSE", hard_ids(scene_plan.validate(bad, timing)))

    def test_no_dashes(self):
        self.assertTrue(any("dash" in b for b in blocks("facebook", FULL_LI.replace(", with", " — with"))))
        self.assertTrue(any("dash" in b for b in blocks("facebook", FULL_LI.replace(", with", " – with"))))
        timing, plan = timing_and_plan()
        bad = copy.deepcopy(plan)
        bad["beats"][0]["lines"][0]["shots"][0]["props_and_labels"][0]["text_on_screen"] = "90,000 — tons"
        self.assertIn("HOUSE", hard_ids(scene_plan.validate(bad, timing)))
        self.assertEqual(blocks("facebook", FULL_LI), [])

    def test_no_follow_lines(self):
        for line in ("Follow Alaska AI for more daily stories.", "Follow for a new Alaska AI story every day."):
            self.assertTrue(any("follow-for line" in b for b in blocks("linkedin", FULL_LI + "\n\n" + line)), line)
            self.assertTrue(reel_voice.lint(["$40 an hour for Kodiak records.", line]), line)
        self.assertEqual(blocks("linkedin", FULL_LI + "\n\nCrews follow the river every day."), [])
        timing, plan = timing_and_plan()
        outro = copy.deepcopy(plan)
        outro["beats"][1]["lines"][0]["shots"][1]["what_the_viewer_sees"] = "The end card with follow for more."
        self.assertIn("L1", hard_ids(scene_plan.validate(outro, timing)))

    def test_no_disclosures(self):
        for line in ("Our one person newsroom built this with AI agents.", "This post was written by AI."):
            self.assertTrue(voice_mode.problems(line), line)
            self.assertTrue(blocks("linkedin", FULL_LI + " " + line), line)
        self.assertEqual(voice_mode.problems("One person was hurt when the state's AI agents misrouted a call."), [])

    def test_number_first(self):
        self.assertTrue(any("hard number" in b for b in blocks("linkedin", FULL_LI.replace("$40 an hour is", "The hourly rate is", 1))))
        self.assertTrue(any("question" in b for b in blocks("facebook", "Why do nine governors back a pause on data centers? " * 3)))
        self.assertTrue(reel_voice.opener_problems(["The hourly rate for records research went up.", "It is $40."]))
        self.assertEqual(blocks("linkedin", FULL_LI), [])

    def test_short_instagram(self):
        short = "$40 an hour for records in Kodiak. The first five hours stay free and the Assembly votes December 17th."
        self.assertTrue(any("at most 55" in b for b in blocks("instagram", short + " More detail on the rate. " * 20)))
        self.assertEqual(blocks("instagram", short), [])

    def test_no_brand_claims(self):
        claim = "$40 an hour for Kodiak records. Alaska AI is the fastest newsroom in the state on this. " * 2
        self.assertTrue(any("unsourced claim about Alaska AI" in b for b in blocks("facebook", claim)))
        story = "$40 an hour makes Kodiak the first borough in Alaska to charge for records research. " * 2
        self.assertFalse(any("unsourced claim" in b for b in blocks("facebook", story)))

    def test_music_never_back_to_back(self):
        lib = [{"id": "a"}, {"id": "b"}, {"id": "c"}]
        plays = [{"lane": "deck", "edition": "2026-12-08", "track": "a"},
                 {"lane": "velocity", "edition": "2026-12-08-velocity-1", "track": "b"}]
        order = [t["id"] for t in music_log.choose(lib, plays, "velocity", "2026-12-09-velocity-1")]
        self.assertEqual(order, ["c", "a"], "the last track is never offered, the never played one comes first")
        for n in range(6):
            pick = music_log.choose(lib, plays, "velocity", f"2026-12-09-velocity-{n}")[0]["id"]
            self.assertNotEqual(pick, plays[-1]["track"], "no two posts in a row share a track")
            plays.append({"lane": "velocity", "edition": f"2026-12-09-velocity-{n}", "track": pick})

    def test_every_video_has_a_voice(self):
        film = fresh_copy("film")
        digest = sound_check.sha256(film)
        item = {"path": str(film), "sha256": digest}
        self.assertIn("no ", upload_post_rest.reel_voice_problem(item))
        facts = Path(str(film) + upload_post_rest.REEL_FACTS_SUFFIX)
        facts.write_text(json.dumps({"sha256": digest, "voice": "none (no GEMINI_API_KEY)"}))
        self.assertIn("no Gemini voice", upload_post_rest.reel_voice_problem(item))
        facts.write_text(json.dumps({"sha256": digest, "voice": "gemini-2.5-pro-preview-tts Sulafat"}))
        self.assertIsNone(upload_post_rest.reel_voice_problem(item))

    def test_video_first(self):
        base = datetime(2026, 12, 9, 0, 0, tzinfo=timezone.utc)
        hist = [{"profile_username": "alaska_ai", "platform": "facebook", "media_type": "photos",
                 "upload_timestamp": (base - timedelta(hours=k)).isoformat()} for k in (1, 2)]
        why = format_mix.check("facebook", "photos", hist, [], when=base)
        self.assertTrue(why and "video first" in why)
        self.assertIsNone(format_mix.check("facebook", "video", hist, [], when=base))
        self.assertIsNone(format_mix.check("facebook", "photos", hist, [], when=base, fallback="render_failed"))

    def test_no_paid_video(self):
        with self.assertRaises(paid_outputs.Refused):
            paid_outputs.refuse("veo-3.0-generate-preview")
        with self.assertRaises(paid_outputs.Refused):
            paid_outputs.refuse_request("https://generativelanguage.googleapis.com/v1beta/models/x:generateContent",
                                        {"generationConfig": {"responseModalities": ["VIDEO"]}})
        paid_outputs.refuse("gemini-2.5-pro-preview-tts")

    # ------------------------------------------------------------------ the velocity lane

    def test_three_posts_no_exit(self):
        # The replay: December 8th's night logged a cause (Gemini TTS 402) and the wrap took it as
        # done. Now a logged cause with fewer than three delivered is refused, whatever the cause.
        night = {"posts": [{"edition_id": "2026-12-09-velocity-1"}],
                 "runs": [{"at": "2026-12-10T07:40:00Z", "outcome": "partial", "cause": "outage",
                           "note": "Gemini TTS HTTP 402 Payment Required on every model"}]}
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump(night, f)
        why = wrap_run.velocity_gate("2026-12-09", f.name)
        self.assertTrue(why and "exit 4" in why and "1 of 3" in why)
        night["posts"] += [{"edition_id": f"2026-12-09-velocity-{n}"} for n in (2, 3)]
        Path(f.name).write_text(json.dumps(night))
        self.assertIsNone(wrap_run.velocity_gate("2026-12-09", f.name))
        # Every failure has a next step that still posts the story today.
        self.assertEqual(velocity.next_step("gate_refused", [])["step"], "rebuild")
        # A refusal is never a photo post (owner, December 10th, 2026): the room's cap ships the best cut.
        self.assertEqual(velocity.next_step("gate_refused", ["gate_refused"] * 4)["step"], "rebuild")
        self.assertEqual(velocity.next_step("voice_failed", [])["fallback"], "no_voice")
        for event in velocity.LADDER_EVENTS:
            self.assertIn(velocity.next_step(event, [], "x")["step"],
                          {"rebuild", "photo_post", "defer_platform", "replace_story", "fix_photo", "keep_voice"})
        # The December 8th X copy blocked at 10 of 10 now moves to a later online time.
        base = datetime(2026, 12, 6, 6, 5, tzinfo=timezone.utc)
        full = [{"profile_username": "alaska_ai", "platforms": ["x"],
                 "scheduled_date": (datetime(2026, 12, 6, 12, 0, tzinfo=timezone.utc)
                                    + timedelta(minutes=50 * i)).strftime("%Y-%m-%dT%H:%M:%SZ")}
                for i in range(12)]
        room = velocity.x_room([], full, 2, now=base)
        self.assertTrue(room["room"] and room.get("deferred") and room.get("not_before"))
        # The photo rung is a post the helper takes, never a refusal.
        m = {"repository": "Talonsturgill/alaskaaicarousels", "edition_id": "2026-12-05-velocity-2", "user": "alaska_ai",
             "platform": "facebook", "placement": "feed", "segment_index": 0, "media_type": "photos",
             "slot": "velocity_2", "fallback": "no_voice", "title": FULL_LI,
             "options": {"facebook_page_id": "2003130316607965"},
             "media": [{"path": str(TMP / "photo_post.jpg"), "sha256": ""}]}
        from PIL import Image
        Image.new("RGB", (1080, 1350), (30, 60, 90)).save(TMP / "photo_post.jpg")
        m["media"][0]["sha256"] = sound_check.sha256(TMP / "photo_post.jpg")
        self.assertIsNone(format_mix.check("facebook", "photos", [{"profile_username": "alaska_ai",
                          "platform": "facebook", "media_type": "photos",
                          "upload_timestamp": base.isoformat()}], [], when=base, fallback="gate_refused"))
        with mock.patch.object(upload_post_rest, "CLOCK", return_value=base):
            fields = upload_post_rest.build(m)[1]
        self.assertTrue(fields.get("scheduled_date"))

    def test_story_matters(self):
        # The replay: the governor story (48 views) and Kodiak (57), abstract policy with no stated
        # local stake, are refused at record and never lead the velocity pick.
        base = {"edition_id": "2026-12-10-velocity-2", "platforms": ["x"], "source_date": "2026-12-09",
                "lands": {"x": "2026-12-11T14:15:00Z"}}
        governor = dict(base, stakes=[], who="The governor talked about AI policy.")
        problems = velocity.story_problems(governor, "2026-12-10")
        self.assertTrue(any("stakes" in p for p in problems))
        self.assertTrue(any("who must" in p for p in problems))
        power = dict(base, stakes=["power"],
                     who="Kenai Peninsula and Anchorage households pay more for power when Cook Inlet gas runs short.")
        self.assertEqual(velocity.story_problems(power, "2026-12-10"), [])
        self.assertTrue(velocity.story_problems(dict(power, source_date="2026-11-30"), "2026-12-10"))
        self.assertTrue(velocity.story_problems(dict(power, lands={"x": "2026-12-11T09:00:00Z"}), "2026-12-10"))
        # The picker: the energy beat's 0.36 never pushes a local-stakes power story under the
        # governor story, which has no stake and can't lead the velocity lane at all.
        table = beat_weight.weights({"overall": {"beat": {
            "energy_data_centers": {"n": 30, "weighted_lift": 0.36},
            "government_policy": {"n": 65, "weighted_lift": 0.30}}}})
        lists = {"energy_data_centers": ["power", "gas"], "government_policy": ["governor", "policy"]}
        cands = [{"id": "governor", "headline": "The governor names 1 AI adviser", "editorial": 8.5,
                  "verified": True, "source_date": "2026-12-08"},
                 {"id": "cook-inlet", "headline": "A 70 mile power link under Cook Inlet", "editorial": 7.0,
                  "verified": True, "source_date": "2026-12-07", "stakes": ["power"]}]
        out = beat_weight.rank(cands, date(2026, 12, 9), table, lists, velocity_lane=True)
        self.assertEqual(out[0]["id"], "cook-inlet")
        self.assertFalse(out[1]["can_lead"])
        self.assertGreaterEqual(out[0]["score"], 7.0)

    def test_velocity_before_film(self):
        # The replay: the lane ran last (PHASE 13.6) and run No.136 never reached it. Now the
        # routine makes the three right after selection, before the Directors Room.
        text = (REPO / "prompts" / "routine_instructions.md").read_text()
        p4 = text.index("\n## PHASE 4 — SELECTION")
        p46 = text.index("\n## PHASE 4.6 — VELOCITY LANE, BEFORE THE FILM")
        p5 = text.index("\n## PHASE 5 — DIRECTORS ROOM")
        self.assertTrue(p4 < p46 < p5)
        body = text[p46:p5]
        self.assertIn("prompts/velocity_routine.md", body)
        self.assertIn("git worktree add --detach", body)
        self.assertIn("--reserve carousel", body)
        backstop = text[text.index("\n## PHASE 13.6 — VELOCITY BACKSTOP"):]
        self.assertIn("velocity.py owed", backstop[:1500])
        # The lane merges its ledger to main from its worktree, so the wrap counts main's copy.
        eds = [{"edition_id": f"2026-12-09-velocity-{n}"} for n in (1, 2, 3)]
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump({"posts": [], "runs": []}, f)
        self.assertIsNone(wrap_run.velocity_gate("2026-12-09", f.name, main={"posts": eds, "runs": []}))
        self.assertTrue(wrap_run.velocity_gate("2026-12-09", f.name, main={"posts": eds[:2], "runs": []}))
        # Before the deck schedules its X post, its window is counted in the X room.
        base = datetime(2026, 12, 6, 6, 5, tzinfo=timezone.utc)
        free = velocity.x_room([], [], 1, now=base)
        held = velocity.x_room([], [], 1, now=base, reserve=("carousel",))
        self.assertEqual(held["counted"], free["counted"] + 1)

    def test_video_is_done(self):
        # December 10th, 2026: every bad-luck path of a velocity film ends in a film that can post, inside
        # the review cap and the Gemini budget, and no refusal becomes a still.
        import test_velocity_no_exit as sim
        real_left = director_room.voice_budget_left
        try:
            for combo in ((True, True, True, 0, False, True, True, True), (True, True, False, 40, True, True, False, False),
                          (False, False, False, None, False, False, False, False)):
                judge, cutf, pre, bud, late, revo, slow, mot = combo
                with tempfile.TemporaryDirectory() as d:
                    res = sim.run_film(Path(d), judge_fails=judge, cut_fails=cutf, preflight_fails=pre, budget_left=bud,
                                       deadline_passed=late, notes_want_revoice=revo, slow_takes=slow, motion_fails=mot)
                self.assertEqual(res["round"], "passed", combo)
                self.assertTrue(res["video"], combo)
        finally:
            director_room.voice_budget_left = real_left
        self.assertEqual(director_room.ROUND_CAPS.get("velocity"), 3)
        self.assertEqual(velocity.next_step("gate_refused", ["gate_refused"] * 5)["step"], "rebuild")
        self.assertEqual(velocity.next_step("budget_spent", [])["step"], "keep_voice")
        import reel_voice
        self.assertLessEqual(reel_voice.TAKES_PER_POST, 18)
        self.assertTrue(issubclass(reel_voice.BudgetSpent, reel_voice.VoiceUnavailable))
        import film_preflight
        self.assertGreaterEqual(film_preflight.PREFLIGHT_BAR, 85)

    def test_ask_is_the_focal_point(self):
        # The replay: on December 12th the front page's ask box was the last thing in the hero,
        # under the buttons, the signup and the stats, and a question that got no pass from the
        # human check was posted with none after 15 seconds, which the worker refuses every time.
        home = (REPO / "docs" / "index.html").read_text()
        self.assertEqual(site_build.home_ask_problems(home), [], "the published front page")
        a = home.index('<div class="hask"')
        b = home.index('<div class="ctarow">', a)
        block, rest = home[a:b], home[:a] + home[b:]
        k = rest.index("</div>", rest.index('class="statrow"')) + len("</div>")
        buried = site_build.home_ask_problems(rest[:k] + block + rest[k:])
        for under in ("under the buttons", "under the signup", "under the stats"):
            self.assertTrue(any(under in p for p in buried), f"{under}: {buried}")
        gave_up = "end(); reject(humanErr('slow'));"
        self.assertIn(gave_up, home)
        empty = site_build.home_ask_problems(home.replace(gave_up, "end(); resolve('');"))
        self.assertTrue(any("empty pass" in p for p in empty), empty)
        self.assertTrue(site_build.home_ask_problems(home.replace('id="hask"', 'id="gone"')))
        blind = site_build.home_ask_problems(home.replace("before-interactive-callback", "x"))
        self.assertTrue(any("wants a tap" in p for p in blind), blind)

    def test_maps_geographically_correct(self):
        # The replay: a map put Nikiski on the west shore of Cook Inlet. GNIS puts it on the east
        # shore, on the Kenai Peninsula, at 60.69 N 151.29 W (feature 1416651).
        nikiski = geo_check.lookup("Nikiski")
        self.assertEqual(nikiski["gnis_id"], 1416651)
        self.assertEqual(nikiski["county"], "Kenai Peninsula")
        self.assertAlmostEqual(nikiski["lat"], 60.69, places=2)
        self.assertAlmostEqual(nikiski["lon"], -151.29, places=2)
        self.assertIn("GNIS", geo_check.gazetteer()["_source"]["name"])
        # Cook Inlet zoomed to read, the house projection (d3.geoConicEqualArea, 55/65, 154 W)
        proj = {"type": "conicEqualArea", "parallels": [55, 65], "rotate": [154, 0], "scale": 15000,
                "translate": [0, 0]}
        fwd, _ = geo_check.projector(proj)
        kx, ky = fwd(-151.2583333, 60.5544444)
        proj["translate"] = [540 - kx, 675 - ky]
        fwd, _ = geo_check.projector(proj)
        west = fwd(-151.80, 60.70)                 # across the inlet, toward the West Foreland
        right = geo_check.plot(proj, ["Nikiski"])[0]
        wrong = {"projection": proj, "labels": [{"place": "Nikiski", "text": "NIKISKI", "x": west[0], "y": west[1]}]}
        problems = geo_check.map_problems(wrong)
        self.assertTrue(problems and "Nikiski is drawn" in problems[0] and "W of where USGS GNIS" in problems[0])
        good = {"projection": proj, "labels": [{"place": "Nikiski", "text": "NIKISKI", "x": right["x"], "y": right["y"]}]}
        self.assertEqual(geo_check.map_problems(good), [])
        # the same map on every route a map is made
        post = {"edition_id": "2026-12-10-velocity-1", "map": wrong}
        self.assertTrue(velocity.map_problems(post))
        self.assertEqual(velocity.map_problems(dict(post, map=good)), [])
        self.assertTrue(velocity.map_problems({"edition_id": "2026-12-10-velocity-1"}))
        rec = {"map": {"projection": proj, "places": [{"place": "Nikiski", "at": list(west), "label": "NIKISKI"}]},
               "text_nodes": [{"text": "NIKISKI"}], "geo_loaded": True}
        self.assertTrue(geo_check.deck_problems(rec))
        rec["map"]["places"][0]["at"] = [right["x"], right["y"]]
        self.assertEqual(geo_check.deck_problems(rec), [])
        rec["text_nodes"].append({"text": "Beluga"})              # printed by hand, never declared
        self.assertTrue(any("Beluga" in p for p in geo_check.deck_problems(rec)))
        kit = {"scenes": {"s": {"props": [{"id": "m", "type": "map"}], "events": [
            {"prop": "m", "act": "pin", "at": {"s": 1}, "args": {"place": "Nikiski", "lon": -151.80, "lat": 60.70}}]}}}
        self.assertTrue(geo_check.kit_problems(kit))
        del kit["scenes"]["s"]["events"][0]["args"]["lon"], kit["scenes"]["s"]["events"][0]["args"]["lat"]
        self.assertEqual(geo_check.kit_problems(kit, resolve=True), [])
        self.assertEqual(kit["scenes"]["s"]["events"][0]["args"]["lon"], nikiski["lon"])
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" data-map=\'{json.dumps({"projection": proj})}\'>'
               f'<text data-place="Nikiski" x="{west[0]}" y="{west[1]}">NIKISKI</text></svg>')
        self.assertTrue(geo_check.svg_problems(svg))
        # a painted map is refused before any money is spent
        with self.assertRaises(paid_outputs.Refused):
            paid_outputs.refuse_request(
                "https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-image:generateContent",
                {"contents": [{"parts": [{"text": "A painted map of Cook Inlet with Nikiski on its shore"}]}]})
        # and no hand-typed place in the repo's own tables sits off GNIS
        self.assertEqual(geo_check.tables_problems(), [])

    # ------------------------------------------------------------------ cost per task

    def test_every_agent_runs_on_opus_medium(self):
        for f in sorted((REPO / ".claude" / "agents").glob("*.md")):
            head = f.read_text().split("---")[1]
            models = re.findall(r"^model:\s*(\S+)", head, re.M)
            self.assertTrue(all(m == "claude-opus-5-5" for m in models), f"{f.name} names {models}, not Opus 5.5")
        settings = json.loads((REPO / ".claude" / "settings.json").read_text())
        self.assertEqual(settings.get("effortLevel"), "medium")
        self.assertIn(settings.get("model", "claude-opus-5-5"), ("claude-opus-5-5", "opus"))
        for prompt in ("prompts/routine_instructions.md", "prompts/velocity_standalone_routine.md", "CLAUDE.md"):
            self.assertNotIn("claude-fable-5-2", (REPO / prompt).read_text(), f"{prompt} still names Fable")

    def test_review_panel_reads_once(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "out"
            room_to_render(root, "2026-12-16-panel", "deck")
            st = director_room.load("2026-12-16-panel", root)
            self.assertTrue(st.get("panel_done"))
            # the cut fails and the film is replanned: the next look is the fact checker alone
            st["round"] = "plan"
            director_room.submit_plan(st, scene_plan.example(director_room.timing_of(st, root)), root)
            director_room.submit_animatic(st, root / "animatic.mp4", root=root, checks=Fakes.ok)
            self.assertEqual(director_room.round_roles(st), ("fact-checker",))
            empty = {"premortem": "Flopped at two.", "notes": []}
            self.assertTrue(director_room.submit_notes(st, "critic-craft", dict(empty, agent="critic-craft"), root))
            self.assertFalse(director_room.submit_notes(st, "fact-checker", dict(empty, agent="fact-checker"), root))
            self.assertFalse(director_room.submit_debate(st, {"director": "director", "decision_log": ["fixed"],
                                                              "merged": []}, root), "no moderator without a flag")
            self.assertTrue(director_room.submit_score(st, director_room._good_score("plan"), root)["pass"])
            # a new story is a film the panel never read
            with mock.patch.object(director_room, "voice_budget_left", lambda state: None):
                director_room.escalate(st, ["S2"], "test: the story itself fails", root)
            self.assertEqual(st["round"], "beats")
            self.assertEqual(director_room.round_roles(st), director_room.ROLES)


    def test_deck_reel_three_rounds(self):
        # Owner, December 16th, 2026: "Cap it at three". The deck Reel's room stops at round three
        # like velocity's, and its third score releases the best cut.
        self.assertEqual(director_room.round_cap({"lane": "deck"}), 3)
        self.assertEqual(director_room.round_cap({"lane": "velocity"}), 3)
        self.assertLessEqual(director_room.round_cap({"lane": "deck", "review_round": 2,
                                                      "deadline_utc": "2000-01-01T00:00:00Z"}), 3)

    def test_reel_stops_when_flat(self):
        # Owner, December 16th, 2026: "I need Alaska's reel to be way cheaper". That night rounds 2 to 5
        # of the deck Reel all scored 81 on a locked voice. A round that can't raise the score ends the loop.
        pr = director_room.plateau_reason
        st = {"voice_sha": "v"}
        self.assertIsNone(pr(st, 81, [], ["hook_test"], [], None), "the first failing round goes on")
        self.assertIn("did not rise", pr(st, 81, [], ["hook_test"], [], 81))
        self.assertIsNone(pr(st, 81, ["P4"], ["P4"], [], 81), "a hard fail is always fixed first")
        self.assertIsNone(pr(st, 83, [], ["hook_test"], [], 81), "a rising score goes on")
        with mock.patch.object(director_room, "can_revoice", lambda state: False):
            self.assertIn("locked voice", pr(st, 81, [], ["S2"], ["S2"], None))
        with mock.patch.object(director_room, "can_revoice", lambda state: True):
            self.assertIsNone(pr(st, 81, [], ["S2"], ["S2"], None), "a voice fix is still possible")

if __name__ == "__main__":
    unittest.main(verbosity=2)
