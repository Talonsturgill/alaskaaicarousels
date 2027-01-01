#!/usr/bin/env python3
"""The producers' and directors' room, and the edit loop, for every Alaska AI video.

WHY THIS EXISTS (owner, December 8th, 2026, by voice).
  "actual... producers and directors room where it actually gets planned out. Step by step,
   scene by scene, and actually critiqued."
  "If I have to literally watch every single video and walk you through all the fixes... what is
   the really the purpose of you?" and "make our automations so good that I don't have to
   manually do this shit every goddamn day."
  "I need a bullshit slideshow to never be made. I just want it made correctly from the get go...
   it's not about blocking bad, it's about creating good."
  On a film that shipped below its bar because review hit a round cap: "you need to create
   editing loops. If something fails, it just needs to get improved until it passes."

The rules are knowledge/VIDEO_PLAYBOOK.md (the owner's dossier, December 9th). This script runs its
section 4 as a state machine over files in out/<edition>/room/, so no round can be skipped and no
video can post without a passing verdict from the loop.

ROUNDS (playbook section 4, plus the edit loop)
  brief     producer writes brief.json, the fact checker signs every claim          submit brief
  beats     director breaks the story, five to eight beats, BUT or THEREFORE        submit beats
  voice     script for the ear, three hook options, Gemini voice locked, word times  submit voice
  plan      scene_plan.json against the locked voice (scripts/scene_plan.py)         submit plan
  animatic  cheap render with the real voice, timing and music, measured checks      submit animatic
  room      independent notes (naive viewer, swipe critic, craft critic, fact
            checker), the moderator's merge and the director's answers, the judge's
            rubric score (section 8)                                     submit notes|debate|score
  render    the plan passed; the kit renders it (`approved` exits 0)
  cut       the edit loop: sound check, motion check (film rules), the slideshow
            detector, transcript against the script and the judge's score of the cut
            produce named fixes routed back to the round that owns them. It repeats
            until the cut passes.                                                     cut
  passed    a final verdict is recorded by the video's SHA-256

FIVE REVIEW ROUNDS, THEN THE BEST CUT SHIPS (owner, December 9th, 2026). Every judge score counts
as one review round, the plan's in the room and each cut's alike, across every attempt. Before the
cap, three debate rounds that still fail send the film back to round 1 or round 3 (rebreak or
replan), and three failing cuts on one plan send it back to round 3. At the fifth review round the
loop stops looping: a plan still under the bar is released to render (`released_at_cap`), and the
first cut scored at or after round five ends the loop. If it passes, it passes; if it doesn't, the
best-scoring cut of the film (fewest hard fails, then most points) is released with
`released_at_cap`. There is no fail or hold path at the cap. The upload helper
(scripts/upload_post_rest.py) and the MCP publish guard (scripts/mcp_publish_guard.py) refuse any
Alaska video whose SHA-256 has neither a passing verdict nor a cap release here, the owner's own
ask included: his ask skips timing and the repeat check, never the room.

Usage:
  python3 scripts/director_room.py init EDITION --lane velocity|deck|agency|roundup|recut|oneoff
  python3 scripts/director_room.py status EDITION
  python3 scripts/director_room.py submit EDITION brief brief.json
  python3 scripts/director_room.py submit EDITION beats beats.json
  python3 scripts/director_room.py submit EDITION voice narration.json result.json [--words W.json]
  python3 scripts/director_room.py submit EDITION plan scene_plan.json
  python3 scripts/director_room.py submit EDITION animatic animatic.mp4 [--stem voice.wav]
  python3 scripts/director_room.py submit EDITION notes ROLE notes.json
  python3 scripts/director_room.py submit EDITION debate debate.json
  python3 scripts/director_room.py submit EDITION score score.json
  python3 scripts/director_room.py approved EDITION                 (the render entry; exit 0 or 1)
  python3 scripts/director_room.py cut EDITION final.mp4 --score cut_score.json [--stem voice.wav]
                                   [--transcript t.json] [--voice-only pinterest.mp4] [--square square.mp4]
  python3 scripts/director_room.py verdict VIDEO                    (exit 0 only with a passing verdict)
  python3 scripts/director_room.py --self-test
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import scene_plan  # noqa: E402

ROOT = Path(os.environ.get("DIRECTOR_ROOM_ROOT") or (REPO / "out"))
INDEX = Path(os.environ.get("DIRECTOR_ROOM_INDEX") or (REPO / "out" / "video_checks" / "room_verdicts.json"))
VERSION = 1
BAR = 85
DEBATE_CAP = 3
CUT_ESCALATE = 3
PACE_WPM = (160, 185)   # playbook A11, refused before the voice locks (December 10th: 138 to 144 cost every film)
VELOCITY_MAX_S = 35.0   # playbook L3 default; a 36.3s take passed on December 10th
ROUND_CAP = 5   # owner, December 9th, 2026: review loops are hard-capped at five rounds; round five ships the best cut
# The Alaska Velocity routine caps its room at three (owner, December 10th, 2026, velocity_standalone_routine.md):
# "At round three the best-scoring cut with its hard fails fixed ships. There is no fourth round."
# The deck Reel caps its room at three too (owner, December 16th, 2026: "Cap it at three").
ROUND_CAPS = {"velocity": 3, "deck": 3}
# THE JUDGE ALONE ON A VELOCITY FILM (owner, December 17th, 2026, picking "Judge alone": the velocity
# film's review is the fact checker and the video-judge, no critic panel, so a judge's second look fits in
# the ten percent). On December 16th one look of the four-reviewer panel cost about a fifth of each film,
# the cap then held every film to one round, and the judges read the shipped cuts 56, 57 and 81. A
# velocity film always gets two judge looks before review spend can close its room; its deadline still
# releases the best work.
ROUND_FLOORS = {"velocity": 2}
PLATEAU_RELEASE = True   # a plan round that can't raise the score releases the plan (plateau_reason)
REVOICE_CAP = 2     # times a film may go back to its voice without a judge round (each re-voice is paid Gemini)
PREFLIGHT_LANES = ("velocity",)   # lanes whose animatic must clear scripts/film_preflight.py before the room


PREFLIGHT_TRIES = 3     # refused animatics before the room takes the film anyway, preflight score recorded
ROOM_HOURS = {"velocity": 3.0}   # a velocity film's room closes this long after init: the best work ships


def past_deadline(state: dict) -> bool:
    dl = state.get("deadline_utc")
    return bool(dl) and datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") >= dl


def review_at_cap(state: dict | None = None) -> bool:
    """True when review has reached the owner's ten percent of what the run has spent so far (December
    10th, 2026: "You can spend no more than like ten percent of runs on review."), read from the run's own
    transcripts by scripts/run_cost.py. A film round stops DECK_REVIEW_RESERVE under the cap while the
    deck's flow review (out/<date>/flow_review.json, the date read from the edition) is unwritten
    (2026-12-24, weekly pass: video judges spent the cap before the deck's flow critic on December 22nd,
    23rd and 24th). Any trouble reading them answers False, so the loop goes on as
    written and nothing ever stops on it. DIRECTOR_ROOM_REVIEW_CHECK=0 turns it off for tests."""
    if os.environ.get("DIRECTOR_ROOM_REVIEW_CHECK") == "0":
        return False
    m = re.match(r"\d{4}-\d{2}-\d{2}", str((state or {}).get("edition") or ""))
    run_dir = (REPO / "out" / m.group(0)) if m else None
    key = (os.environ.get("RUN_COST_REVIEW_SHARE", ""), str(run_dir))
    if key not in _REVIEW_SEEN:   # one read of the transcripts per command
        try:
            import run_cost
            r = run_cost.review_now(role="film", run_dir=run_dir)
            _REVIEW_SEEN[key] = bool(r and r["at_cap"])
        except Exception:  # noqa: BLE001
            _REVIEW_SEEN[key] = False
    return _REVIEW_SEEN[key]


_REVIEW_SEEN: dict = {}
REVIEW_WHY = ("review reached ten percent of the run's spend, or a film round reached it less the deck flow "
              "critic's reserve (owner, December 10th, 2026; reserve 2026-12-24)")


def round_cap(state: dict) -> int:
    """The review rounds this film may use. Past its deadline, or once review has reached ten percent of
    the run's spend, the cap is the round it is on, so the next score releases the best work (owner,
    December 10th, 2026: "Exiting the loops without success is not an option")."""
    cap = ROUND_CAPS.get(state.get("lane"), ROUND_CAP)
    if past_deadline(state):
        return min(cap, max(state.get("review_round", 0), 1))
    if review_at_cap(state):
        floor = ROUND_FLOORS.get(state.get("lane"), 1)
        return min(cap, max(state.get("review_round", 0), floor))
    return cap


def plateau_reason(state: dict, total: int, hard: list, failing: list, upstream: list, best) -> str | None:
    """Why another plan round can't buy points, or None. Only a plan with no hard fail is released early:
    a hard fail is always fixed first. Either every point it lost is in the story or the voice and no
    paid re-voice is left (a replan of the shots can't win them back), or this round scored no higher
    than an earlier one on the same voice."""
    if hard or not PLATEAU_RELEASE:
        return None
    if failing and len(upstream) == len(failing) and state.get("voice_sha") and not can_revoice(state):
        return "every lost point is in the locked voice or story"
    if best is not None and total <= best:
        return f"the score did not rise ({total}, best {best})"
    return None


def voice_budget_left(state: dict) -> int | None:
    """Paid Gemini takes this film may still spend (scripts/reel_voice.py THE GEMINI BUDGET), or None
    when the budget can't be read (a test room)."""
    try:
        import reel_voice
        # reel_voice charges a post under its narration folder's name: out/velocity/<edition>/ for a
        # velocity film, out/<date>/reel/ for the nightly deck (2026-12-16: the deck room read the
        # edition's key, saw 0 of 18 spent while 16 were paid, and so could never lock over budget).
        tags = [state["edition"]] + (["reel"] if state.get("lane") == "deck" else [])
        post = max(reel_voice.spent(t)[0] for t in tags)
        run = reel_voice.spent(tags[0])[1]
        return max(0, min(reel_voice.TAKES_PER_POST - post, reel_voice.TAKES_PER_RUN - run))
    except Exception:
        return None


def can_revoice(state: dict) -> bool:
    """Room for one more voice of every line: under REVOICE_CAP and with the Gemini budget to pay for it."""
    if state.get("revoices", 0) >= REVOICE_CAP:
        return False
    left = voice_budget_left(state)
    lines = int(state.get("voice_lines") or 6)
    return left is None or left >= lines
LANES = ("velocity", "deck", "agency", "roundup", "recut", "oneoff", "film")
ROUNDS = ("brief", "beats", "voice", "plan", "animatic", "room", "render", "cut", "passed")
ROLES = ("naive-viewer", "critic-swipe", "critic-craft", "fact-checker")
# THE PANEL LOOKS ONCE (owner, December 16th, 2026: cost per task is the top metric, review should be
# passed in one or two rounds and three at most, and five is only a safety cap). The full panel of four
# reviewers reads a film once per room. After that first debate the judge's failing items are the fix list,
# and each later look is the fact checker (facts are a hard rule) and the judge. On December 16th the deck
# Reel and the three velocity films called the full panel 16 times, each replan and escalation calling all
# four again on a film they had already read. A new story (escalated back to its brief or beats) gets the
# full panel again, because the panel never read it.
LATER_ROLES = ("fact-checker",)


PANEL_FREE_LANES = ("velocity",)   # owner, December 17th, 2026: "Judge alone" (THE JUDGE ALONE above)
# NO ANIMATIC REVIEW (owner, December 17th, 2026, asked whether velocity films skip the animatic review so
# the judge sees only the finished cut: "Skip it"). A velocity animatic that clears the preflight (92 on
# what a machine can measure) and the motion check goes straight to render, and the judge's first look is
# the finished cut. The cut loop, its three rounds, its floors and its deadline are unchanged.
ROOM_FREE_LANES = {"velocity"}


def round_roles(state: dict) -> tuple:
    """The reviewers this look of the room needs before the debate. A velocity film never gets the critic
    panel: every look is the fact checker and the judge."""
    if state.get("panel") == "judge":
        return LATER_ROLES
    return LATER_ROLES if state.get("panel_done") else ROLES

# Section 8, the 100 points. Every item is yes or no.
RUBRIC = {
    "hook_test": ("Hook", 8, "Passes all four hook-test questions"),
    "hook_concrete_noun": ("Hook", 3, "Concrete noun in the hook line"),
    "hook_answered": ("Hook", 3, "Question answered at the named second"),
    "first_change_1_5s": ("Hook", 3, "First visual change by 1.5s"),
    "nothing_off_hook": ("Hook", 3, "Nothing off-hook in the first 3s"),
    "links_but_therefore": ("Story", 5, "Every link BUT or THEREFORE"),
    "stake_line": ("Story", 3, "Stake line present"),
    "one_fact_per_sentence": ("Story", 3, "One new fact per sentence"),
    "three_metaphors": ("Story", 4, "Key idea chose among three metaphors"),
    "adds_beyond_words": ("Picture and words", 6, "Every shot adds something beyond its words"),
    "no_static_line_over_3s": ("Picture and words", 4, "No line over 3s without a change"),
    "one_signal_per_word": ("Picture and words", 3, "One signal per key word"),
    "pairs_mean": ("Picture and words", 4, "Adjacent pairs carry meaning"),
    "sound_off_ease": ("Picture and words", 3, "Sound-off test passes with ease, not barely"),
    "verb_objective_obstacle": ("Characters", 5, "Every appearance has verb, objective and obstacle that make sense together"),
    "entrances_fit": ("Characters", 3, "Entrances from E1 to E6 and fit their use"),
    "recurring_job": ("Characters", 3, "Recurring character used only for its job"),
    "moving_holds_one_focal": ("Characters", 4, "Moving holds, one focal motion at a time"),
    "lengths_vary_payoff_hold": ("Cuts and motion", 4, "Shot lengths vary, with one named payoff hold"),
    "half_cuts_carry": ("Cuts and motion", 4, "At least half of cuts carry something"),
    "ambient_quarter": ("Cuts and motion", 4, "At most 1 in 4 shots ambient-only"),
    "j_l_cuts": ("Cuts and motion", 3, "J or L cuts at scene changes"),
    "effects_count_reason": ("Sound", 4, "Effects 4 to 8 per 45s, each with a reason"),
    "downbeats_real_ending": ("Sound", 3, "Music edits on downbeats and a real ending"),
    "pace_pause": ("Sound", 3, "Voice pace 160 to 185 wpm with a pause before the payoff"),
    "loops_to_frame_0": ("Ending", 3, "Loops to frame 0"),
    "length_l3": ("Ending", 2, "Length within L3"),
}
assert sum(p for _, p, _ in RUBRIC.values()) == 100
# Section 8 hard fails. D1, D2, D4, D9 are the slideshow detector's items 1, 2, 4 and 9.
HARD = ("H1", "H2", "H3", "S2", "P1", "P2", "P4", "P7", "C1", "C2", "C4", "M1", "A1", "A2", "A3",
        "A5", "A7", "A9", "T1", "T2", "T4", "T5", "L1", "D1", "D2", "D4", "D9", "FACT")
# What a plan and its animatic can't show yet; the judge may mark these n/a only at the plan stage.
RENDER_ONLY = ("A1", "A3", "M1", "T1", "T4", "T5", "D4")
NOTE_RULE = re.compile(r"^(H\d+|S\d+|P\d+|C\d+|M\d+|R\d+|A\d+|T\d+|L\d+|D\d+|FACT|LAW\d+|HOUSE|" +
                       "|".join(RUBRIC) + r")$")

# Where each failed rule goes back to (the edit loop). Earlier rounds win when several fail.
ROUTE_ORDER = ("brief", "beats", "voice", "plan", "retime", "remix", "rerender")


def route_for(rule: str) -> str:
    r = rule.upper()
    if r == "FACT":
        return "brief"
    if r in ("S1", "S2", "S3", "S4", "S5", "D9") or rule in ("links_but_therefore", "stake_line",
                                                              "one_fact_per_sentence", "three_metaphors"):
        return "beats"
    if r in ("A11", "A12", "H4") or rule in ("pace_pause", "hook_concrete_noun"):
        return "voice"
    if r in ("H2", "A7", "T1", "T2", "T3", "T4", "T5", "T6", "T7") or r.startswith("T"):
        return "retime"
    if r.startswith("A") or rule in ("effects_count_reason", "downbeats_real_ending"):
        return "remix"
    return "plan"


FIXES = {
    "brief": "fix the claim with the fact checker against the source sheet, then rebuild from the brief",
    "beats": "rebreak the story (round 1): five to eight beats linked by BUT or THEREFORE, then re-voice and replan",
    "voice": "rewrite and re-voice the line (round 2), relock the word times, then replan its shots",
    "plan": "replan the named shots (round 3) against their words, then animatic and the room again",
    "retime": "re-time the named shots, captions or effects to the word times and render again",
    "remix": "remix the sound (bed from frame 0, voice 18 LU over the music and at least 10 over it between the lines, -16 LUFS, real ending) and render again",
    "rerender": "render the approved plan again",
}


def now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


class RoomError(Exception):
    """A refusal; its message names every reason."""


# -------------------------------------------------------------------------------------- state

def room_dir(edition: str, root: Path | None = None) -> Path:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,80}", edition or ""):
        raise RoomError(f"edition {edition!r} is not a plain id")
    return Path(root or ROOT) / edition / "room"


def load(edition: str, root: Path | None = None) -> dict:
    p = room_dir(edition, root) / "state.json"
    if not p.is_file():
        raise RoomError(f"no room for {edition}; start one with `director_room.py init {edition} --lane ...`")
    return json.loads(p.read_text())


def save(state: dict, root: Path | None = None) -> None:
    d = room_dir(state["edition"], root)
    d.mkdir(parents=True, exist_ok=True)
    (d / "state.json").write_text(json.dumps(state, indent=1) + "\n")


def log(state: dict, event: str, **kw) -> None:
    state.setdefault("history", []).append(dict(at=now_utc(), round=state["round"], event=event, **kw))


def init(edition: str, lane: str, root: Path | None = None) -> dict:
    if lane not in LANES:
        raise RoomError(f"lane must be one of {LANES}")
    d = room_dir(edition, root)
    if (d / "state.json").is_file():
        return load(edition, root)
    d.mkdir(parents=True, exist_ok=True)
    state = {"kind": "director_room", "version": VERSION, "edition": edition, "lane": lane,
             "round": "brief", "attempt": 1, "debate_round": 0, "cut_round": 0, "suspicious": False,
             "plan_sha": None, "voice_sha": None, "plan_verdict": None, "final": {}, "history": [],
             "review_round": 0, "cuts": [], "panel": "judge" if lane in PANEL_FREE_LANES else "full"}
    if lane in ROOM_HOURS:
        state["deadline_utc"] = (datetime.now(timezone.utc) + timedelta(hours=ROOM_HOURS[lane])).strftime("%Y-%m-%dT%H:%M:%SZ")
    log(state, "init", lane=lane)
    save(state, root)
    return state


def need(state: dict, *rounds: str) -> None:
    if state["round"] not in rounds:
        raise RoomError(f"the room is at round {state['round']!r}; this step belongs to {' or '.join(rounds)} "
                        f"(`director_room.py status {state['edition']}` says what is next)")


def _sentences(text: str) -> int:
    return len([s for s in re.split(r"(?<=[.!?])\s+", str(text or "").strip()) if s])


def archive(state: dict, why: str, root: Path | None = None) -> None:
    """Keep the attempt's files and start the next attempt (an escalation never deletes work)."""
    d = room_dir(state["edition"], root)
    dest = d / "attempts" / str(state["attempt"])
    dest.mkdir(parents=True, exist_ok=True)
    for f in d.iterdir():
        if f.is_file() and f.name != "state.json":
            shutil.copy2(f, dest / f.name)
    notes = d / "notes"
    if notes.is_dir():
        shutil.copytree(notes, dest / "notes", dirs_exist_ok=True)
        shutil.rmtree(notes)
    state["attempt"] += 1
    log(state, "archived", why=why, to=str(dest.relative_to(d)))


def escalate(state: dict, rules: list[str], why: str, root: Path | None = None) -> str:
    """Back to round 1 (rebreak) or round 3 (replan). Never forward."""
    routes = [route_for(r) for r in rules] or ["plan"]
    target = min(routes, key=ROUTE_ORDER.index)
    if target not in ("brief", "beats", "voice"):
        target = "plan"
    if target in ("brief", "beats", "voice") and state.get("voice_sha") and not can_revoice(state):
        # No paid re-voice is left: the film keeps its locked voice and the fix happens in the picture.
        log(state, "voice kept", wanted=target, why="no re-voice left in the Gemini budget or the revoice cap")
        target = "plan"
    archive(state, why, root)
    state["round"] = target
    state["debate_round"] = 0
    state["cut_round"] = 0
    state["suspicious"] = False
    state["plan_verdict"] = None
    if target in ("brief", "beats"):
        state["panel_done"] = False   # a new story: the panel never read it
    if target in ("brief", "beats", "voice"):
        state["best_plan_total"] = None   # a new voice or story starts its own score line
        state["voice_sha"] = None
        state["revoices"] = state.get("revoices", 0) + 1
    state["plan_sha"] = None
    log(state, "escalated", to=target, rules=sorted(set(rules)), why=why)
    return target


# ------------------------------------------------------------------------------------- rounds

def submit_brief(state: dict, brief: dict, root=None) -> list[str]:
    need(state, "brief")
    errs = []
    for k in ("proposition", "viewer", "payoff_frame", "target_runtime_s", "claims", "fact_check"):
        if not brief.get(k):
            errs.append(f"brief.{k} is missing")
    if brief.get("proposition") and _sentences(brief["proposition"]) != 1:
        errs.append("the proposition is one sentence")
    rt = brief.get("target_runtime_s")
    if isinstance(rt, (int, float)) and not 15 <= rt <= 60:
        errs.append("target_runtime_s is 15 to 60 (L3: 20 to 35 by default)")
    claims = brief.get("claims") or []
    fc = brief.get("fact_check") or {}
    signed = set(fc.get("signed") or [])
    for c in claims:
        for k in ("id", "text", "source_url", "quote"):
            if not c.get(k):
                errs.append(f"claim {c.get('id', '?')} has no {k}")
        if c.get("id") not in signed:
            errs.append(f"claim {c.get('id', '?')} is not signed by the fact checker")
    if fc.get("open_flags"):
        errs.append(f"open fact flags: {fc['open_flags']}")
    if fc.get("by") and fc.get("by") == brief.get("producer"):
        errs.append("the fact checker and the producer are the same agent")
    if errs:
        return errs
    (room_dir(state["edition"], root) / "brief.json").write_text(json.dumps(brief, indent=1) + "\n")
    state["round"] = "beats"
    log(state, "brief signed", claims=len(claims))
    return []


def submit_beats(state: dict, beats: dict, root=None) -> list[str]:
    need(state, "beats")
    errs = []
    bl = beats.get("beats") or []
    if not 5 <= len(bl) <= 8:
        errs.append(f"S1: {len(bl)} beats; five to eight, worked backward from the payoff frame")
    links = []
    for i, b in enumerate(bl):
        bid = b.get("beat_id", f"b{i + 1}")
        if _sentences(b.get("summary")) != 1:
            errs.append(f"S1 {bid}: a beat is one sentence of cause")
        if not str(b.get("traces_to") or "").strip():
            errs.append(f"{bid}: traces_to says how the beat serves the proposition")
        lk = str(b.get("link_to_next") or "").upper().strip()
        links.append(lk)
        if i < len(bl) - 1 and lk not in scene_plan.LINKS:
            errs.append(f"S2 {bid}: link {lk!r} must be BUT, THEREFORE or AND THEN")
    inner = links[:-1]
    for i in range(1, len(inner)):
        if inner[i] == inner[i - 1] == "AND THEN":
            errs.append(f"S2 {bl[i].get('beat_id')}: two AND THEN links in a row")
    if inner and inner.count("AND THEN") * 2 > len(inner):
        errs.append("D9: most links read AND THEN; scenes are cards, not causes")
    if not str(beats.get("payoff_frame") or "").strip():
        errs.append("beats.payoff_frame names the image the beats build toward")
    if errs:
        return errs
    (room_dir(state["edition"], root) / "beats.json").write_text(json.dumps(beats, indent=1) + "\n")
    state["round"] = "voice"
    log(state, "beats broken", beats=len(bl))
    return []


def submit_voice(state: dict, narration: dict, takes: dict, words=None, root=None) -> list[str]:
    need(state, "voice")
    import reel_voice
    lines = [str(x or "") for x in narration.get("lines") or []]
    errs = list(reel_voice.lint(lines)) + list(reel_voice.opener_problems(lines))
    if state.get("lane") in PREFLIGHT_LANES:
        # The fact checker reads the script before Gemini voices it (December 10th, 2026: three films each
        # paid to re-voice lines a room fact-checker later refused: "towns losing spruce", "under Kodiak homes").
        fc = narration.get("fact_check") or {}
        if fc.get("by") in (None, "", "director", "producer") or fc.get("lines_sha256") != scene_plan.sha_of(lines):
            errs.append("the fact-checker signs these exact lines before they are voiced: narration.json fact_check "
                        "{by: <the fact-checker agent>, lines_sha256: scene_plan.sha_of(lines)} (a changed line is "
                        "signed again)")
        if fc.get("open_flags"):
            errs.append(f"open fact flags on the script: {fc['open_flags']}")
    hooks = narration.get("hook_options") or []
    if len(hooks) < 3:
        errs.append("round 2 writes three hook options (narration.json hook_options); the hook test picks one")
    elif lines and lines[0] not in hooks:
        errs.append("the first line is not one of the three hook options")
    try:
        timing = scene_plan.lock_voice(narration, takes, words)
    except ValueError as exc:
        errs.append(f"the voice could not be locked: {exc}")
        timing = None
    d = room_dir(state["edition"], root)
    brief = json.loads((d / "brief.json").read_text()) if (d / "brief.json").is_file() else {}
    notes = []
    if timing:
        n = len(timing["words"])
        wpm = 60.0 * n / max(timing["length_s"] - timing["lead_s"], 0.1)
        if not PACE_WPM[0] <= wpm <= PACE_WPM[1]:
            errs.append(f"A11: the takes read at {wpm:.0f} words a minute; the voice locks only at {PACE_WPM[0]} to "
                        f"{PACE_WPM[1]}. Voice the lines again (reel_voice asks for about 170), never time-stretch")
        rt = brief.get("target_runtime_s")
        if isinstance(rt, (int, float)) and timing["length_s"] > rt * 1.3:
            errs.append(f"the voice runs {timing['length_s']}s against a {rt}s target; cut lines, never speed up")
        if state.get("lane") == "velocity":
            if timing["length_s"] > VELOCITY_MAX_S:
                errs.append(f"L3: the voice runs {timing['length_s']}s; a velocity film is {VELOCITY_MAX_S:.0f}s at most. "
                            "Cut words, never speed up")
            errs += reel_voice.film_problems(narration, timing["words"], timing["lead_s"])
    soft = [e for e in errs if e.startswith(("A11", "L3", "H3"))]
    if soft and timing and not can_revoice(dict(state, voice_lines=len(lines))):
        # Another voicing can't be paid for: lock the takes in hand and let the score carry the miss,
        # never stall the film (owner, December 10th, 2026).
        errs = [e for e in errs if e not in soft]
        notes += [f"locked over budget: {e}" for e in soft]
    if errs:
        return errs
    state["voice_lines"] = len([l for l in lines if l.strip()])
    (d / "narration.json").write_text(json.dumps(narration, indent=1) + "\n")
    (d / "takes_result.json").write_text(json.dumps(takes, indent=1) + "\n")
    (d / "voice_timing.json").write_text(json.dumps(timing, indent=1) + "\n")
    state["voice_sha"] = timing["voice_sha256"]
    state["round"] = "plan"
    log(state, "voice locked", voice_sha=timing["voice_sha256"], seconds=timing["length_s"], notes=notes)
    return []


def timing_of(state: dict, root=None) -> dict | None:
    p = room_dir(state["edition"], root) / "voice_timing.json"
    if not p.is_file():
        return None
    t = json.loads(p.read_text())
    return t if scene_plan.timing_ok(t) and t.get("voice_sha256") == state.get("voice_sha") else None


def submit_plan(state: dict, plan: dict, root=None) -> list[str]:
    # "animatic" too (2026-12-24, weekly pass): a producer whose animatic was refused for something only
    # the plan can change (No.140 velocity-2, an on-screen label not in the signed brief) was refused
    # `submit plan` and resubmitted the same animatic until the three-refusal release. The new plan is
    # validated like any other and its animatic is measured afresh; no review round is spent or skipped.
    need(state, "plan", "animatic", "room", "render", "cut")
    d = room_dir(state["edition"], root)
    rep = scene_plan.validate(plan, timing_of(state, root))
    (d / "notes").mkdir(exist_ok=True)
    (d / "notes" / "plan_validate.json").write_text(json.dumps(rep.as_dict(), indent=1) + "\n")
    if not rep.ok:
        log(state, "plan refused", hard=len(rep.hard))
        return rep.hard
    text = json.dumps(plan, indent=1) + "\n"
    (d / "scene_plan.json").write_text(text)
    state["plan_sha"] = sha256_file(d / "scene_plan.json")
    if state["round"] in ("plan", "render", "cut"):
        # A new or replanned plan goes through the animatic and the room again.
        state["round"] = "animatic"
        state["debate_round"] = 0
        state["plan_verdict"] = None
    log(state, "plan validated", plan_sha=state["plan_sha"], scored_notes=len(rep.scored))
    return []


def submit_animatic(state: dict, video: Path, stem: Path | None = None, root=None, checks=None) -> list[str]:
    need(state, "animatic", "room")
    if state["round"] == "room" and state.get("animatic_plan_sha") == state.get("plan_sha"):
        return ["this plan's animatic is already measured; a new animatic follows a changed plan (submit plan)"]
    checks = checks or CHECKS
    d = room_dir(state["edition"], root)
    plan = json.loads((d / "scene_plan.json").read_text())
    s = checks["sound"](video, stem)
    m = checks["motion"](video)
    errs = [f"sound: {x}" for x in s.get("failures") or []]
    dur = checks["duration"](video)
    if abs(dur - float(plan["length_s"])) > 0.5:
        errs.append(f"the animatic runs {dur:.2f}s and the plan {plan['length_s']}s (render the plan's timing)")
    rec = {"video": str(video), "sha256": sha256_file(video), "sound": s, "motion_info": m, "duration_s": dur}
    (d / "animatic.json").write_text(json.dumps(rec, indent=1) + "\n")
    pf = checks.get("preflight")
    still = [f"motion: {x}" for x in (m or {}).get("failures") or []]
    if still and state.get("lane") in PREFLIGHT_LANES:
        # A picture the final mix's motion check would refuse is caught here, where fixing it costs nothing.
        errs += still
    if pf and state.get("lane") in PREFLIGHT_LANES and not errs:
        timing = timing_of(state, root)
        narration = json.loads((d / "narration.json").read_text()) if (d / "narration.json").is_file() else None
        brief = json.loads((d / "brief.json").read_text()) if (d / "brief.json").is_file() else {}
        claims = {"claims": [{"value": c.get("text"), "verbatim": c.get("quote")} for c in brief.get("claims") or []]}
        r = pf(plan, timing, narration, video, claims)
        rec["preflight"] = {k: r.get(k) for k in ("estimate", "bar", "pass", "hard", "fixes")}
        (d / "animatic.json").write_text(json.dumps(rec, indent=1) + "\n")
        tries = state.get("preflight_refusals", 0)
        if not r.get("pass") and tries >= PREFLIGHT_TRIES:
            log(state, "preflight below the bar, room takes it", estimate=r.get("estimate"), tries=tries)
        elif not r.get("pass"):
            state["preflight_refusals"] = tries + 1
            errs.append(f"preflight: the film scores {r.get('estimate')} on what a machine can measure (bar "
                        f"{r.get('bar')}); the room sees only films that clear it. Fix and measure again:")
            errs += [f"  {x}" for x in (r.get("hard") or []) + (r.get("fixes") or [])]
    if errs and still and state.get("lane") in PREFLIGHT_LANES and not [e for e in errs if not e.startswith("motion")]:
        tries = state.get("preflight_refusals", 0)
        if tries >= PREFLIGHT_TRIES:
            log(state, "motion below the film rules, room takes it", tries=tries)
            errs = []
        else:
            state["preflight_refusals"] = tries + 1
    if errs:
        log(state, "animatic refused", failures=errs)
        return errs
    if state["round"] == "animatic" and state.get("lane") in ROOM_FREE_LANES:
        state["animatic_plan_sha"] = state["plan_sha"]
        state["review_round"] = state.get("review_round", 0)
        state["plan_verdict"] = {"stage": "plan", "pass": True, "room_skipped": True,
                                 "why": "owner, December 17th, 2026: velocity skips the animatic review",
                                 "plan_sha": state["plan_sha"], "voice_sha": state["voice_sha"], "at": now_utc()}
        state["round"] = "render"
        log(state, "animatic measured, renders without a room look (velocity)")
        return []
    if state["round"] == "animatic":
        state["round"] = "room"
        state["debate_round"] = 0
        state["notes_plan_sha"] = state["plan_sha"]
        _new_look(state, root)
    state["animatic_plan_sha"] = state["plan_sha"]
    log(state, "animatic measured")
    return []


def _new_look(state: dict, root=None) -> None:
    """A new plan opens a new look of the room. Notes from an earlier look move under notes/look-<n>/ (kept,
    never deleted), so a later look reads only its own reviewers."""
    notes = room_dir(state["edition"], root) / "notes"
    old = sorted(notes.glob("round-*")) if notes.is_dir() else []
    if old:
        state["look"] = state.get("look", 0) + 1
        dest = notes / f"look-{state['look']}"
        dest.mkdir(parents=True, exist_ok=True)
        for r in old:
            shutil.move(str(r), str(dest / r.name))


def _notes_dir(state: dict, root=None) -> Path:
    p = room_dir(state["edition"], root) / "notes" / f"round-{state['debate_round']}"
    p.mkdir(parents=True, exist_ok=True)
    return p


def note_rule(tag) -> str:
    """A reviewer's rubric tag as the id it names. "detector 2" and "detector item 2" are D2, and an id
    keeps its id through stray case or a trailing gloss ("P2 (clarity)"). A word that names no rule
    ("hook", "clarity") stays as written and is refused, with the accepted form in the refusal: No.137's
    reviewers were refused three times in two rounds on tags the room could have read (December 10th)."""
    t = str(tag or "").strip()
    m = re.match(r"^(?:slideshow\s+)?detector(?:\s+item)?\s*#?(\d+)$", t, re.I)
    if m:
        return "D" + m.group(1)
    head = re.match(r"^([A-Za-z]+\d+|FACT|HOUSE)\b", t)
    if head and NOTE_RULE.match(head.group(1).upper()) and not NOTE_RULE.match(t):
        return head.group(1).upper()
    return t


NOTES_SHAPE = ('The notes file is {"agent": "<your role>", "premortem": "<this film flopped, why>", "notes": '
               '[{"id": "n1", "rubric": "H3", "where": "s1-a t=0.8s", "note": "...", "evidence": "..."}]}: '
               'agent and premortem are keys of the file, never of a note')


def lift_file_keys(notes: dict) -> dict:
    """A reviewer that wrote `premortem` and `agent` inside each note, with none on the file (the deck
    Reel's fact checker, December 31st, 2026, from a brief that showed them there), meant them for the
    file. When every note carries the same value and the file has none, the value moves to the file.
    Notes that disagree are left alone, so the refusal prints the file shape instead."""
    items = [n for n in (notes.get("notes") or []) if isinstance(n, dict)]
    for key in ("premortem", "agent"):
        if str(notes.get(key) or "").strip() or not items:
            continue
        vals = {str(n.get(key) or "").strip() for n in items}
        if len(vals) == 1 and "" not in vals:
            notes[key] = vals.pop()
            for n in items:
                n.pop(key, None)
    return notes


def submit_notes(state: dict, role: str, notes: dict, root=None) -> list[str]:
    need(state, "room")
    if role not in ROLES:
        return [f"role must be one of {ROLES}"]
    if role not in round_roles(state):
        if state.get("panel") == "judge":
            return [f"a velocity film's review is {list(round_roles(state))} and the video-judge, no critic panel "
                    "(owner, December 17th, 2026). The judge's failing items are the fix list. Don't spend a "
                    "reviewer the room won't read"]
        return [f"the full panel already read this film; this look is {list(round_roles(state))} and the judge "
                "(the judge's failing items are the fix list). Don't spend a reviewer the room won't read"]
    errs = []
    lift_file_keys(notes)
    if not str(notes.get("premortem") or "").strip():
        errs.append("each reviewer writes a premortem first: this film flopped, why? " + NOTES_SHAPE)
    if notes.get("agent") in (None, "", "director"):
        errs.append("notes name the agent that wrote them, never the director. " + NOTES_SHAPE)
    for i, n in enumerate(notes.get("notes") or []):
        nid = n.get("id") or f"#{i + 1}"
        n["rubric"] = note_rule(n.get("rubric"))
        if not NOTE_RULE.match(n["rubric"]):
            errs.append(f"note {nid} cites no rubric item or playbook rule: \"{n['rubric']}\" is not an id. Write one "
                        "playbook id, a letter and its number (H2, S2, P4, C1, M1, A7, T4, L3), the slideshow "
                        "detector's item N as DN (D2), FACT, LAW<n>, HOUSE or a section 8 rubric key, and nothing else")
        if not str(n.get("where") or "").strip():
            errs.append(f"note {nid} cites no timestamp or plan field")
        if not str(n.get("evidence") or "").strip() or not str(n.get("note") or "").strip():
            errs.append(f"note {nid} needs the note and its evidence")
        if role == "fact-checker" and n.get("rubric") != "FACT":
            errs.append(f"note {nid}: the fact checker's notes are FACT flags only (no style notes)")
    if errs:
        return errs
    if state.get("suspicious") and role in ("critic-swipe", "critic-craft") and not notes.get("strict"):
        return ["every reviewer passed the plan with zero notes; the critics rerun with strict: true"]
    nd = _notes_dir(state, root)
    (nd / f"{role}.json").write_text(json.dumps(notes, indent=1) + "\n")
    if state.get("suspicious") and role in ("critic-swipe", "critic-craft"):
        done = [r for r in ("critic-swipe", "critic-craft")
                if json.loads((nd / f"{r}.json").read_text()).get("strict")] if all(
            (nd / f"{r}.json").is_file() for r in ("critic-swipe", "critic-craft")) else []
        if len(done) == 2:
            state["suspicious"] = False
            log(state, "strict rerun done")
    log(state, "notes", role=role, count=len(notes.get("notes") or []))
    return []


def _round_notes(state: dict, root=None) -> dict:
    nd = _notes_dir(state, root)
    return {r: json.loads((nd / f"{r}.json").read_text()) for r in round_roles(state) if (nd / f"{r}.json").is_file()}


def submit_debate(state: dict, debate: dict, root=None) -> list[str]:
    need(state, "room")
    notes = _round_notes(state, root)
    roles = round_roles(state)
    missing = [r for r in roles if r not in notes]
    if missing:
        return [f"notes are missing from {missing}; every reviewer writes independently before the debate"]
    if roles == ROLES and state["debate_round"] == 0 and all(not n.get("notes") for n in notes.values()) and not state.get("strict_done"):
        state["suspicious"] = True
        state["strict_done"] = True
        log(state, "suspicious agreement")
        return ["every reviewer passed the plan in the first round with zero notes (suspicious agreement); "
                "rerun critic-swipe and critic-craft with strict: true"]
    if state.get("suspicious"):
        return ["the strict rerun of both critics is still owed"]
    errs = []
    mod, director = debate.get("moderator"), debate.get("director")
    no_notes = not any(doc.get("notes") for doc in notes.values())
    if roles != ROLES:
        # A look read by the fact checker alone has nothing to merge, flag or no flag: no moderator is spent
        # on it (December 16th: a velocity debate named an "orchestrator-passthrough" moderator to get past
        # this, and other looks paid a room-moderator to merge one reviewer's notes).
        if not director:
            errs.append("the director is named")
        elif mod and mod == director:
            errs.append("the moderator and the director are different agents")
    elif not mod or not director or mod == director:
        errs.append("the moderator and the director are different agents, both named")
    all_ids = {f"{r}:{n.get('id')}": n for r, doc in notes.items() for n in doc.get("notes") or []}
    answered = set()
    changed = False
    for item in debate.get("merged") or []:
        resp = str(item.get("response") or "").lower()
        ids = item.get("note_ids") or []
        if not ids:
            errs.append("a merged item names no notes")
        for i in ids:
            if i not in all_ids:
                errs.append(f"merged note {i!r} is not a note of this round (role:id)")
            answered.add(i)
            if all_ids.get(i, {}).get("rubric") == "FACT" and resp == "reject":
                errs.append(f"{i} is a fact flag; a fact flag is fixed, never rejected")
        if resp not in ("accept", "reject", "counter"):
            errs.append(f"{ids}: the director answers accept, reject with a reason, or a counter-proposal")
        if resp == "reject" and not str(item.get("reason") or "").strip():
            errs.append(f"{ids}: a rejection needs a reason")
        if resp in ("accept", "counter"):
            changed = True
            if not str(item.get("change") or "").strip():
                errs.append(f"{ids}: {resp} names the change made to the plan")
    for drop in debate.get("dropped") or []:
        i = drop.get("note_id")
        if all_ids.get(i, {}).get("rubric") == "FACT":
            errs.append(f"{i} is a fact flag; the moderator can't drop it")
        if not str(drop.get("why") or "").strip():
            errs.append(f"dropped {i}: the moderator says why (duplicate or no evidence)")
        answered.add(i)
    left = sorted(set(all_ids) - answered)
    if left:
        errs.append(f"unanswered notes: {left}")
    if not debate.get("decision_log"):
        errs.append("the director logs the decision (decision_log): what was killed, changed and kept")
    if errs:
        return errs
    nd = _notes_dir(state, root)
    (nd / "debate.json").write_text(json.dumps(debate, indent=1) + "\n")
    state["needs_replan"] = changed
    if roles == ROLES:
        state["panel_done"] = True
    state["director"] = director
    state["debate_plan_sha"] = state["plan_sha"]
    log(state, "debated", accepted=changed, notes=len(all_ids))
    return []


def _score(score: dict, stage: str, director: str | None) -> tuple[int, list[str], list[str]]:
    """(total, hard fails, refusals) from the judge's item-by-item score. The total is computed here."""
    refusals, hard = [], []
    judge = score.get("judge")
    if not judge or judge == director or judge in ("director", "room-moderator"):
        refusals.append("the judge is its own agent (video-judge), never the director or the moderator")
    items = score.get("items") or {}
    total = 0
    for k, (_, pts, _) in RUBRIC.items():
        it = items.get(k)
        if not isinstance(it, dict) or not isinstance(it.get("pass"), bool):
            refusals.append(f"rubric item {k} is not scored yes or no")
            continue
        if it["pass"]:
            total += pts
        elif not str(it.get("evidence") or "").strip():
            refusals.append(f"rubric item {k} is a no without its timestamp or plan field")
    checked = score.get("hard_checked") or {}
    for h in HARD:
        v = str(checked.get(h) or "").lower()
        if v not in ("clear", "fail", "n/a"):
            refusals.append(f"hard fail {h} is not checked (clear, fail or n/a)")
        elif v == "n/a" and not (stage == "plan" and h in RENDER_ONLY):
            refusals.append(f"hard fail {h} can't be n/a at the {stage} stage")
        elif v == "fail":
            hard.append(h)
    for f in score.get("hard_fails") or []:
        if f.get("id") not in hard:
            hard.append(str(f.get("id")))
        if not str(f.get("evidence") or "").strip():
            refusals.append(f"hard fail {f.get('id')} needs its evidence")
    return total, hard, refusals


def submit_score(state: dict, score: dict, root=None) -> dict:
    need(state, "room")
    d = room_dir(state["edition"], root)
    if not (_notes_dir(state, root) / "debate.json").is_file():
        raise RoomError("the judge scores after the debate")
    if state.get("needs_replan") and state["plan_sha"] == state.get("debate_plan_sha"):
        raise RoomError("the director accepted notes; resubmit the changed plan (submit plan) before the judge scores")
    if state.get("animatic_plan_sha") and state.get("animatic_plan_sha") != state.get("plan_sha"):
        raise RoomError("the judge watches the animatic of the plan it scores; measure the changed plan's animatic "
                        "(submit animatic) first")
    debate = json.loads((_notes_dir(state, root) / "debate.json").read_text())
    total, hard, refusals = _score(score, "plan", debate.get("director"))
    if refusals:
        raise RoomError("the score can't be used:\n  " + "\n  ".join(refusals))
    rep = scene_plan.validate(json.loads((d / "scene_plan.json").read_text()), timing_of(state, root))
    hard += [h.split()[0] for h in rep.hard]
    fact_open = any(n.get("rubric") == "FACT" for doc in _round_notes(state, root).values() for n in doc.get("notes") or []) \
        and not any(i.get("response") in ("accept", "counter") for i in debate.get("merged") or [])
    if fact_open:
        hard.append("FACT")
    passed = not hard and total >= BAR
    state["review_round"] = state.get("review_round", 0) + 1
    result = {"stage": "plan", "total": total, "bar": BAR, "hard_fails": sorted(set(hard)), "pass": passed,
              "plan_sha": state["plan_sha"], "voice_sha": state["voice_sha"], "judge": score.get("judge"),
              "debate_round": state["debate_round"], "review_round": state["review_round"], "at": now_utc()}
    (d / f"score_plan_round-{state['debate_round']}.json").write_text(json.dumps(dict(score, result=result), indent=1) + "\n")
    if passed:
        state["plan_verdict"] = result
        state["round"] = "render"
        log(state, "plan passed", total=total)
        return result
    failing = sorted(set(hard)) + [k for k, v in (score.get("items") or {}).items() if isinstance(v, dict) and not v.get("pass")]
    upstream = [r for r in failing if route_for(r) in ("beats", "voice")]
    best = state.get("best_plan_total")
    state["best_plan_total"] = total if best is None else max(best, total)
    stop = plateau_reason(state, total, hard, failing, upstream, best)
    if state["review_round"] >= round_cap(state) or stop:
        # The cap: no more replanning. The plan renders as it stands and its first cut ends the loop.
        # December 16th, 2026 (owner: the Alaska Reel "way cheaper"): a round that can't raise the score
        # ends the loop too. That night rounds 2 to 5 all scored 81 with the voice locked.
        result["released_at_cap"] = True
        if not stop and review_at_cap(state):
            stop = REVIEW_WHY
        if stop:
            result["released_why"] = stop
        state["plan_verdict"] = result
        state["round"] = "render"
        log(state, "plan released at the round cap" if not stop else "plan released: " + stop, total=total,
            hard=result["hard_fails"], review_round=state["review_round"])
        return result
    state["debate_round"] += 1
    if upstream:
        # A story or voice failure can't be fixed by replanning shots; it goes back now, not after three debates.
        result["escalated_to"] = escalate(state, upstream, "the judge failed the story or the voice: "
                                          + ", ".join(sorted(set(upstream))), root)
    elif state["debate_round"] >= DEBATE_CAP:
        result["escalated_to"] = escalate(state, failing or ["plan"], f"the room hit its {DEBATE_CAP}-round cap below the bar", root)
    else:
        log(state, "plan below the bar", total=total, hard=result["hard_fails"])
    return result


# ----------------------------------------------------------------------------- render gate

def approved(edition: str, root=None) -> list[str]:
    """[] when the kit may render this edition's plan (playbook law 10)."""
    try:
        state = load(edition, root)
    except RoomError as exc:
        return [str(exc)]
    d = room_dir(edition, root)
    v = state.get("plan_verdict") or {}
    out = []
    if state["round"] not in ("render", "cut", "passed") or not (v.get("pass") or v.get("released_at_cap")):
        out.append(f"the room has not passed this plan (round {state['round']})")
    plan_path = d / "scene_plan.json"
    if not plan_path.is_file():
        return out + ["no scene_plan.json in the room"]
    if v.get("plan_sha") != sha256_file(plan_path):
        out.append("scene_plan.json changed after the room passed it; it goes back through the room")
    timing = timing_of(state, root)
    if timing is None or v.get("voice_sha") != timing.get("voice_sha256"):
        out.append("the voice changed after the room passed the plan")
    else:
        rep = scene_plan.validate(json.loads(plan_path.read_text()), timing)
        out += [f"plan: {h}" for h in rep.hard]
    return out


# ----------------------------------------------------------------------------- the edit loop

def _real_sound(video, stem=None, voice_only=False):
    import sound_check
    return sound_check.check(Path(video), voice=Path(stem) if stem else None, voice_only=voice_only, record_it=True)


def _real_motion(video):
    import motion_check
    return motion_check.check(Path(video), "film", sheet=None, record=True)


def _real_duration(video) -> float:
    import subprocess
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(video)],
                         capture_output=True, text=True)
    return float(json.loads(out.stdout or "{}").get("format", {}).get("duration") or 0)


def _real_transcript(video, root_dir: Path) -> tuple[str | None, str]:
    try:
        from faster_whisper import WhisperModel  # noqa: F401
        model = WhisperModel(os.environ.get("ROOM_WHISPER", "base.en"), device="cpu", compute_type="int8")
        segs, _ = model.transcribe(str(video))
        return " ".join(s.text for s in segs), "faster-whisper on the cut"
    except Exception:  # noqa: BLE001 - fall back to what each take was heard as
        pass
    takes = root_dir / "takes_result.json"
    if takes.is_file():
        heard = []
        for t in json.loads(takes.read_text()).get("takes") or []:
            meta = REPO / ".tmp" / "reel-voice" / str(t.get("file") or "").replace(".wav", ".json")
            if t.get("file") and meta.is_file():
                heard.append(json.loads(meta.read_text()).get("heard") or "")
            elif t.get("line"):
                return None, "no transcript: install faster-whisper (the routine sets it up) or pass --transcript"
        return " ".join(heard), "each take's own transcript (faster-whisper absent)"
    return None, "no transcript"


def _real_preflight(plan, timing, narration, video, claims):
    import film_preflight
    return film_preflight.check(plan, timing, narration, Path(video), claims)


CHECKS = {"sound": _real_sound, "motion": _real_motion, "duration": _real_duration, "transcript": _real_transcript,
          "preflight": _real_preflight}


def _fix(rule: str, problem: str) -> dict:
    r = route_for(rule)
    return {"rule": rule, "problem": problem, "route": r, "fix": FIXES[r]}


def _motion_rule(text: str) -> str:
    """An opening that does not move goes back to the plan's first shots (December 9th, 2026: the
    Reels that sat still in their first 3 seconds lost 68 to 96 percent of Instagram viewers there)."""
    if text.startswith("opening:"):
        return "first_change_1_5s"
    return "D4" if "moves" in text else "D2"


def _sound_rule(text: str) -> str:
    t = text.lower()
    if "first second" in t or "from the start" in t or "comes in at the end" in t or "louder" in t:
        return "A2"
    if "voice" in t and "music" in t:
        return "A3"
    if "lufs" in t or "true peak" in t:
        return "A1"
    if "silence" in t:
        return "H2"
    if "words a second" in t:
        return "A11"
    return "A1"


def cut(edition: str, video: Path, score: dict | None, stem: Path | None = None, transcript: str | None = None,
        voice_only: Path | None = None, root=None, checks=None, index: Path | None = None,
        square: Path | None = None) -> dict:
    """One pass of the edit loop on a render. Returns the verdict; a fail names every fix and its round."""
    checks = checks or CHECKS
    state = load(edition, root)
    if state["round"] == "passed":
        state["round"] = "cut"
    need(state, "render", "cut")
    blockers = approved(edition, root)
    if blockers:
        raise RoomError("only a plan the room passed renders:\n  " + "\n  ".join(blockers))
    d = room_dir(edition, root)
    plan = json.loads((d / "scene_plan.json").read_text())
    narration = json.loads((d / "narration.json").read_text())
    state["round"] = "cut"
    state["cut_round"] += 1
    fixes = []
    s = checks["sound"](video, stem)
    fixes += [_fix(_sound_rule(x), f"sound: {x}") for x in s.get("failures") or []]
    m = checks["motion"](video)
    fixes += [_fix(_motion_rule(x), f"motion (film rules, slideshow detector): {x}")
              for x in m.get("failures") or []]
    dur = checks["duration"](video)
    if abs(dur - float(plan["length_s"])) > 0.5:
        fixes.append(_fix("T1", f"the cut runs {dur:.2f}s and the plan {plan['length_s']}s"))
    if transcript is None:
        transcript, how = checks["transcript"](video, d)
    else:
        how = "given"
    script = " ".join(narration.get("lines") or [])
    if transcript is None:
        fixes.append(_fix("T1", f"the cut's words could not be heard back ({how})"))
        heard = 0.0
    else:
        import reel_voice
        heard = reel_voice.match(script, transcript)
        if heard < 0.9:
            fixes.append(_fix("A12", f"transcript holds {heard:.0%} of the script's words ({how}); a line was "
                                     "dropped, garbled or cut"))
    total, hard = 0, []
    if score is None:
        fixes.append({"rule": "JUDGE", "problem": "the video-judge has not scored this cut",
                      "route": "rerender", "fix": "have video-judge score the cut from its contact sheet, "
                      "sampled frames and transcript, then run cut again"})
    else:
        total, hard, refusals = _score(score, "cut", state.get("director"))
        if refusals:
            raise RoomError("the cut score can't be used:\n  " + "\n  ".join(refusals))
        if score.get("video_sha256") != sha256_file(video):
            raise RoomError("the judge scored another render (video_sha256 does not match this file)")
        for h in hard:
            ev = next((f.get("evidence") for f in score.get("hard_fails") or [] if f.get("id") == h), "")
            fixes.append(_fix(h, f"judge hard fail {h}: {ev}"))
        if total < BAR:
            for k, v in (score.get("items") or {}).items():
                if isinstance(v, dict) and not v.get("pass"):
                    fixes.append(_fix(k, f"judge: no on {RUBRIC[k][2]} ({v.get('evidence')})"))
    vo = None
    if voice_only is not None:
        sv = checks["sound"](voice_only, None, True)
        mv = checks["motion"](voice_only)
        vf = [f"pinterest cut sound: {x}" for x in sv.get("failures") or []] + \
             [f"pinterest cut motion: {x}" for x in mv.get("failures") or []]
        if abs(checks["duration"](voice_only) - dur) > 0.3:
            vf.append("pinterest cut is not the same length as the film")
        fixes += [_fix("A1", x) for x in vf]
        vo = sha256_file(voice_only)
    # The square cut LinkedIn, X and Telegram post (December 16th, 2026: the helper refused every square
    # cut because the room never recorded one, so no velocity film could reach those three platforms).
    # Same film, same voice, same mix: it must pass sound and motion and match the film's length.
    sq = None
    if square is not None:
        ss = checks["sound"](square, None)
        ms = checks["motion"](square)
        sf = [f"square cut sound: {x}" for x in ss.get("failures") or []] + \
             [f"square cut motion: {x}" for x in ms.get("failures") or []]
        if abs(checks["duration"](square) - dur) > 0.3:
            sf.append("square cut is not the same length as the film")
        fixes += [_fix("A1", x) for x in sf]
        sq = sha256_file(square)
    digest = sha256_file(video)
    # Only a judge's score spends a review round ("every judge score counts as one review round", ROUNDS).
    # On December 30th, 2026 an unscored check run spent one, so the next look was already the cap.
    if score is not None:
        state["review_round"] = state.get("review_round", 0) + 1
    result = {"stage": "cut", "cut_round": state["cut_round"], "video": str(video), "sha256": digest,
              "voice_only_sha256": vo, "voice_only": str(voice_only) if voice_only is not None else None,
              "square_sha256": sq, "square": str(square) if square is not None else None,
              "plan_sha": state["plan_sha"], "voice_sha": state["voice_sha"],
              "total": total, "bar": BAR, "hard_fails": sorted(set(hard)), "transcript_match": round(heard, 3),
              "fixes": fixes, "pass": not fixes, "review_round": state["review_round"], "at": now_utc()}
    state.setdefault("cuts", []).append({k: result[k] for k in (
        "sha256", "video", "voice_only_sha256", "voice_only", "square_sha256", "square", "plan_sha", "voice_sha",
        "total", "hard_fails", "cut_round", "review_round", "at")} | {"fixes": len(fixes), "scored": score is not None})
    (d / "notes").mkdir(exist_ok=True)
    (d / "notes" / f"cut-{state['cut_round']}.json").write_text(json.dumps(result, indent=1) + "\n")
    if result["pass"]:
        state["final"][digest] = {k: result[k] for k in ("sha256", "plan_sha", "voice_sha", "total", "at", "cut_round")}
        if vo:
            state["final"][vo] = dict(state["final"][digest], sha256=vo, variant="voice_only", film_sha256=digest)
        if sq:
            state["final"][sq] = dict(state["final"][digest], sha256=sq, variant="square", film_sha256=digest)
        state["round"] = "passed"
        log(state, "cut passed", sha256=digest, total=total)
        save(state, root)
        _index(digest, d / "state.json", edition, index)
        if vo:
            _index(vo, d / "state.json", edition, index)
        if sq:
            _index(sq, d / "state.json", edition, index)
        Path(str(video) + ".room.json").write_text(json.dumps(dict(result, state=str(d / "state.json")), indent=1) + "\n")
        return result
    # The cap releases only when this film has a judged cut. A check run with no score is told to get one.
    if state["review_round"] >= round_cap(state) and any(_scored(c) for c in state["cuts"]):
        return _release_at_cap(state, result, edition, d, root, index)
    earliest = min((f["route"] for f in fixes), key=ROUTE_ORDER.index)
    rules = [f["rule"] for f in fixes]
    if earliest in ("brief", "beats", "voice"):
        result["escalated_to"] = escalate(state, rules, f"the cut needs round {earliest}", root)
    elif earliest == "plan":
        result["escalated_to"] = _replan(state, "the cut needs shots replanned: " + "; ".join(rules))
    elif state["cut_round"] >= CUT_ESCALATE:
        result["escalated_to"] = _replan(state, f"{CUT_ESCALATE} cuts of one plan failed; a cap escalates "
                                                "to replanning, never to shipping")
    else:
        log(state, "cut failed", route=earliest, fixes=len(fixes))
    result["next"] = state["round"]
    (d / "notes").mkdir(parents=True, exist_ok=True) or (d / "notes" / f"cut-{result['cut_round']}.json").write_text(json.dumps(result, indent=1) + "\n")
    save(state, root)
    return result


def _scored(cut: dict) -> bool:
    """Whether the video-judge scored this cut. A record from before the `scored` field reads as scored
    when it carries points or a hard fail: an unscored check run wrote 0 points and no hard fails."""
    return bool(cut.get("scored", bool(cut.get("total")) or bool(cut.get("hard_fails"))))


def _best_cut(state: dict) -> dict | None:
    """The best JUDGED cut of this film whose file still holds the bytes that were scored: fewest hard
    fails, then fewest routed fixes, then most points, then the latest. A cut nobody scored is never
    released: on December 30th, 2026 one with a clipped card beat a repaired cut of 80 points because
    having no score read as having no hard fails."""
    alive = []
    for c in state.get("cuts") or []:
        if not _scored(c):
            continue
        try:
            if c.get("video") and sha256_file(Path(c["video"])) == c.get("sha256"):
                alive.append(c)
        except OSError:
            continue
    if not alive:
        return None
    return max(enumerate(alive), key=lambda ic: (-len(ic[1].get("hard_fails") or []), -int(ic[1].get("fixes") or 0),
                                                  int(ic[1].get("total") or 0), ic[0]))[1]


def _release_at_cap(state: dict, result: dict, edition: str, d: Path, root=None, index=None) -> dict:
    """Round five (owner, December 9th, 2026): the best cut ships. No fail or hold path."""
    best = _best_cut(state) or {k: result[k] for k in ("sha256", "video", "voice_only_sha256", "voice_only",
                                                        "square_sha256", "square", "plan_sha", "voice_sha", "total", "hard_fails",
                                                        "cut_round", "review_round", "at")}
    digest = best["sha256"]
    rec = {"sha256": digest, "plan_sha": best.get("plan_sha"), "voice_sha": best.get("voice_sha"),
           "total": best.get("total"), "hard_fails": best.get("hard_fails") or [], "cut_round": best.get("cut_round"),
           "at": now_utc(), "released_at_cap": True, "review_round": state["review_round"]}
    state["final"][digest] = rec
    vo = best.get("voice_only_sha256")
    if vo:
        state["final"][vo] = dict(rec, sha256=vo, variant="voice_only", film_sha256=digest)
    sq = best.get("square_sha256")
    if sq:
        state["final"][sq] = dict(rec, sha256=sq, variant="square", film_sha256=digest)
    state["round"] = "passed"
    if review_at_cap(state):
        result["released_why"] = REVIEW_WHY
    log(state, "released at the round cap" + (": " + REVIEW_WHY if review_at_cap(state) else ""), sha256=digest, total=best.get("total"),
        hard=best.get("hard_fails") or [], review_round=state["review_round"])
    result.update(released_at_cap=True, released={"video": best.get("video"), "sha256": digest,
                                                   "voice_only": best.get("voice_only"), "voice_only_sha256": vo,
                                                   "square": best.get("square"), "square_sha256": sq,
                                                   "total": best.get("total"), "hard_fails": best.get("hard_fails") or []},
                  next="passed")
    (d / "notes").mkdir(parents=True, exist_ok=True) or (d / "notes" / f"cut-{result['cut_round']}.json").write_text(json.dumps(result, indent=1) + "\n")
    save(state, root)
    _index(digest, d / "state.json", edition, index)
    if vo:
        _index(vo, d / "state.json", edition, index)
    if sq:
        _index(sq, d / "state.json", edition, index)
    if best.get("video"):
        Path(str(best["video"]) + ".room.json").write_text(json.dumps(dict(result, state=str(d / "state.json")), indent=1) + "\n")
    return result


def revoice(state: dict, to: str, why: str, root=None, lines: int | None = None) -> str:
    """Back to the voice (or the beats, or the brief) from the room when the debate accepted notes that
    change spoken words. No judge round is spent: on December 10th, 2026 every film had to lose a judge
    round on purpose just to get its fact fixes into the voice, and two of three never got the round back."""
    need(state, "plan", "animatic", "room", "render", "cut")
    if to not in ("brief", "beats", "voice"):
        raise RoomError("revoice goes back to brief, beats or voice")
    if not str(why or "").strip():
        raise RoomError("revoice says why (the accepted notes that change the words)")
    # `lines`: how many lines the accepted notes change. The cached takes of the others cost nothing, so a
    # one-line fact fix needs budget for one take, not six (2026-12-16: a FACT note on the deck Reel's last
    # line was refused with 2 takes left because the check assumed every line is paid again).
    if not can_revoice(dict(state, voice_lines=lines) if lines else state):
        raise RoomError(f"no re-voice left (cap {REVOICE_CAP}, Gemini takes left {voice_budget_left(state)}); the "
                        "voice stays locked. Fix the picture and let the judge score it; the round cap ships the best cut")
    state["revoices"] = state.get("revoices", 0) + 1
    archive(state, f"revoice: {why}", root)
    state.update(round=to, debate_round=0, cut_round=0, suspicious=False, plan_verdict=None, plan_sha=None,
                 voice_sha=None, needs_replan=False, animatic_plan_sha=None)
    log(state, "revoiced", to=to, why=why, revoices=state["revoices"])
    return to


def _replan(state: dict, why: str) -> str:
    state["round"] = "plan"
    state["plan_verdict"] = None
    state["cut_round"] = 0
    log(state, "replan", why=why)
    return "plan"


def _index(digest: str, state_path: Path, edition: str, index: Path | None = None) -> None:
    p = Path(index or INDEX)
    p.parent.mkdir(parents=True, exist_ok=True)
    try:
        data = json.loads(p.read_text())
    except (OSError, ValueError):
        data = {}
    data[digest] = {"state": str(state_path.resolve()), "edition": edition, "at": now_utc()}
    p.write_text(json.dumps(data, indent=1) + "\n")


def verdict_problems(video: Path, index: Path | None = None, digest: str | None = None) -> list[str]:
    """[] when this exact video (by SHA-256) passed the edit loop. Used by the upload helper and the
    MCP publish guard. The owner's own ask does not skip it."""
    try:
        digest = digest or sha256_file(Path(video))
    except OSError as exc:
        return [f"the video can't be read ({exc})"]
    try:
        entry = json.loads(Path(index or INDEX).read_text()).get(digest)
    except (OSError, ValueError):
        entry = None
    if not entry:
        return ["no passing director's room verdict for this video's SHA-256; plan it in the room, render "
                "the approved plan and run `scripts/director_room.py cut` until it passes (playbook section 4)"]
    try:
        state = json.loads(Path(entry["state"]).read_text())
    except (OSError, ValueError, KeyError):
        return ["the room that passed this video is gone, so its verdict can't be read"]
    fin = (state.get("final") or {}).get(digest)
    if not fin:
        return ["the room's state holds no final verdict for this video"]
    if fin.get("total", 0) < BAR and not fin.get("released_at_cap"):
        return [f"the cut scored {fin.get('total')}, under the bar of {BAR}"]
    film = fin.get("film_sha256") or digest
    base = (state.get("final") or {}).get(film) or fin
    if base.get("plan_sha") != fin.get("plan_sha"):
        return ["the verdict's plan does not match"]
    return []


# --------------------------------------------------------------------------------- status

NEXT = {
    "brief": "producer writes brief.json (proposition, viewer, payoff_frame, mandatories, target_runtime_s, "
             "claims with source_url and quote); fact-checker signs every claim. `submit EDITION brief brief.json`",
    "beats": "director breaks the story: beats.json with five to eight beats, each one sentence, link_to_next BUT or "
             "THEREFORE, traces_to, and payoff_frame. `submit EDITION beats beats.json`",
    "voice": "write narration.json for the ear with three hook_options (the hook test picks lines[0]) and, for velocity, "
             "hook_who and hook_stake said by 3.0s and 95 words at most (`reel_voice.py --lint narration.json --film`), "
             "for velocity the fact-checker signs the exact lines first (narration.json fact_check {by, lines_sha256}) "
             "and the last line takes pause_before_s 0.6 to 0.8; voice it ONCE with Gemini Sulafat (reel_voice, "
             "18 paid takes a post, 60 a run) at 160 to 185 words a minute, then "
             "`submit EDITION voice narration.json result.json`",
    "plan": "director writes scene_plan.json against voice_timing.json (knowledge/VIDEO_PLAYBOOK.md section 5), "
            "`scene_plan.py validate` until clean, then `submit EDITION plan scene_plan.json`",
    "animatic": "`video_kit.py music` (track, beats, snapped cuts), `film_preflight.py` until 92, then render a cheap "
                "animatic with the real voice, timing, music and effects; `submit EDITION animatic animatic.mp4 --stem voice.wav`",
    "room": "first look: naive-viewer, critic-swipe, critic-craft and fact-checker each write notes alone (`submit notes ROLE`), "
            "room-moderator merges and the director answers (`submit debate`). Every later look (status `panel`): the "
            "fact-checker alone, the director fixes the judge's failing items, no moderator when there is no flag. Resubmit the plan if notes were "
            "accepted (and its animatic: `submit animatic` again), then video-judge scores (`submit score`). Accepted notes "
            "that change spoken words: `revoice EDITION --why ...` (no judge round spent; twice at most, budget permitting)",
    "render": "`approved EDITION` exits 0; render the approved plan with the kit (video-kit/README.md), then `cut`",
    "cut": "fix what the last cut's notes name, render again and run `cut` until it passes",
    "passed": "a passing verdict (or the round cap release of the best cut: three for velocity, five otherwise) is recorded; the video may go "
              "to the upload helper",
}


def status(edition: str, root=None) -> dict:
    state = load(edition, root)
    return {"edition": edition, "round": state["round"], "attempt": state["attempt"],
            "debate_round": state["debate_round"], "cut_round": state["cut_round"],
            "review_round": state.get("review_round", 0), "round_cap": round_cap(state),
            "revoices": state.get("revoices", 0),
            "suspicious": state.get("suspicious"), "panel": list(round_roles(state)), "next": NEXT[state["round"]],
            "last": (state.get("history") or [{}])[-1]}


# ------------------------------------------------------------------------------- self-test

def _look(state: dict, root, note: dict, empty: dict) -> None:
    """One look of the room in the self-test: the full panel with one craft note on the first look, then the
    fact checker alone with nothing flagged."""
    if round_roles(state) == ROLES:
        for r in ROLES:
            submit_notes(state, r, dict(empty, agent=r, strict=True, notes=[dict(note)] if r == "critic-craft" else []), root)
        submit_debate(state, {"moderator": "room-moderator", "director": "director", "decision_log": ["kept"],
                              "merged": [{"note_ids": ["critic-craft:n1"], "response": "reject",
                                          "reason": "the label lands at 0.8s"}]}, root)
    else:
        submit_notes(state, "fact-checker", dict(empty, agent="fact-checker"), root)
        submit_debate(state, {"director": "director", "decision_log": ["fixed the judge's failing items"], "merged": []}, root)


def _good_score(stage: str, video_sha: str | None = None) -> dict:
    s = {"stage": stage, "judge": "video-judge", "items": {k: {"pass": True, "evidence": "seen"} for k in RUBRIC},
         "hard_checked": {h: "clear" for h in HARD}, "hard_fails": []}
    if video_sha:
        s["video_sha256"] = video_sha
    return s


def cut_refused(edition, video, root, index) -> bool:
    try:
        cut(edition, video, None, root=root, index=index,
            checks={"sound": lambda *a: {"failures": []}, "motion": lambda v: {"failures": []},
                    "duration": lambda v: 0.0, "transcript": lambda v, d: ("", "t")})
    except RoomError:
        return True
    return False


def self_test() -> int:
    global PLATEAU_RELEASE
    import copy as _copy
    import tempfile
    results = []
    os.environ["DIRECTOR_ROOM_REVIEW_CHECK"] = "0"   # the flows below run on the round caps alone

    def expect(ok, line):
        results.append((bool(ok), line))

    def refused(fn, *a, **kw):
        try:
            out = fn(*a, **kw)
        except RoomError as exc:
            return str(exc)
        return out if isinstance(out, list) and out else None

    with tempfile.TemporaryDirectory(prefix="director_room_") as tmp:
        root, index = Path(tmp) / "out", Path(tmp) / "index.json"
        fake = {"sound": lambda v, stem=None, voice_only=False: {"failures": []},
                "motion": lambda v: {"failures": []},
                "duration": lambda v: 5.45,
                "transcript": lambda v, d: (" ".join(scene_plan.TEST_NARRATION["lines"]), "test")}
        ed = "2026-12-09-test"
        caps_saved = dict(ROUND_CAPS)
        PLATEAU_RELEASE = False     # the long flows below repeat one failing score on purpose; tested last
        ROUND_CAPS.clear()          # the long flows below exercise the five-round default; the velocity cap is tested last
        free_saved = set(ROOM_FREE_LANES)
        ROOM_FREE_LANES.clear()     # the long flows below walk the room; velocity's skip of it is tested last
        st = init(ed, "velocity", root)
        expect(st.get("panel") == "judge", "a velocity room starts with the judge alone, no critic panel")
        st["panel"] = "full"        # the flows below walk the full panel, as the deck Reel's room runs it
        brief = {"proposition": "A deck camera now counts the catch.", "viewer": "Alaskans on Instagram",
                 "payoff_frame": "Two tallies side by side.", "mandatories": [], "target_runtime_s": 20,
                 "claims": [{"id": "c1", "text": "90,000 tons", "source_url": "https://example.org/a",
                             "quote": "ninety thousand tons"}],
                 "fact_check": {"by": "fact-checker", "signed": [], "open_flags": []}}
        expect(refused(submit_brief, st, brief, root), "a brief with an unsigned claim is refused")
        brief["fact_check"]["signed"] = ["c1"]
        expect(not submit_brief(st, brief, root), "a signed brief opens the beats round")
        beats = {"payoff_frame": "Two tallies.", "beats": [
            {"beat_id": f"b{i}", "summary": "One cause.", "traces_to": "the count", "link_to_next": lk}
            for i, lk in enumerate(["AND THEN", "AND THEN", "BUT", "THEREFORE", "END"], 1)]}
        expect(any("S2" in e for e in submit_beats(st, beats, root)), "two AND THEN links in a row are refused")
        beats["beats"][0]["link_to_next"] = "THEREFORE"
        expect(not submit_beats(st, beats, root), "beats linked by BUT and THEREFORE pass")
        nar = dict(scene_plan.TEST_NARRATION, hook_options=[scene_plan.TEST_NARRATION["lines"][0], "Ninety thousand tons a season.",
                                                            "Ninety thousand tons, one deck camera."],
                   hook_who="salmon", hook_stake="ninety thousand tons")
        expect(any("fact-checker signs" in e for e in submit_voice(st, nar, scene_plan.TEST_TAKES, root=root)),
               "a velocity script the fact checker has not signed is refused before Gemini voices it")
        nar["fact_check"] = {"by": "fact-checker", "lines_sha256": scene_plan.sha_of(nar["lines"])}
        expect(refused(submit_plan, st, {}, root), "a scene plan before the voice is refused (voice first)")
        slow = dict(scene_plan.TEST_TAKES, takes=[dict(t, seconds=t["seconds"] * 1.25) for t in scene_plan.TEST_TAKES["takes"]])
        expect(any("A11" in e for e in submit_voice(st, nar, slow, root=root) or []),
               "takes read under 160 words a minute are refused before the voice locks")
        longer = dict(scene_plan.TEST_TAKES, takes=[dict(t, seconds=t["seconds"] * 8) for t in scene_plan.TEST_TAKES["takes"]])
        expect(any("L3" in e for e in submit_voice(st, nar, longer, root=root)),
               "a velocity voice over 35 seconds is refused")
        expect(any("hook_who" in e for e in submit_voice(st, dict(nar, hook_who="crew"), scene_plan.TEST_TAKES, root=root)),
               "a velocity hook whose who is said after 3 seconds is refused before the voice locks")
        expect(not submit_voice(st, nar, scene_plan.TEST_TAKES, root=root), "the voice locks")
        timing = timing_of(st, root)
        plan = scene_plan.example(timing)
        bad = _copy.deepcopy(plan)
        bad["beats"][0]["lines"][0]["shots"][1]["characters"][0]["verb"] = "slides in"
        expect(refused(submit_plan, st, bad, root), "a plan with a sliding character is refused")
        expect(not submit_plan(st, plan, root), "the plan validates against the locked voice")
        expect(approved(ed, root), "the kit may not render before the room passes the plan")
        sha0 = st["plan_sha"]
        plan_a = _copy.deepcopy(plan)
        plan_a["notes"] = "the label the signed brief lacks is dropped"
        expect(st["round"] == "animatic" and not submit_plan(st, plan_a, root) and st["round"] == "animatic"
               and st["plan_sha"] != sha0 and st["review_round"] == 0,
               "a plan changed before its animatic is measured is accepted in round animatic, no round spent")
        vid = Path(tmp) / "animatic.mp4"
        vid.write_bytes(b"animatic")
        expect(not submit_animatic(st, vid, root=root, checks=fake), "the animatic is measured")
        empty = {"premortem": "It flopped because nobody cared by second two.", "agent": "x", "notes": []}
        for r in ROLES:
            submit_notes(st, r, dict(empty, agent=r), root)
        expect("suspicious" in str(refused(submit_debate, st, {"moderator": "m", "director": "d"}, root)),
               "zero notes from every reviewer is suspicious agreement")
        expect(refused(submit_notes, st, "critic-swipe", dict(empty, agent="critic-swipe"), root),
               "the critics rerun strict")
        note = {"id": "n1", "rubric": "H3", "where": "s1-a t=0.8s", "note": "Stake is late.", "evidence": "frame 45 shows only sky"}
        expect(note_rule("detector item 2") == "D2" and note_rule("Detector 9") == "D9" and note_rule("p2 (clarity)") == "P2"
               and note_rule("H2") == "H2" and note_rule("hook") == "hook",
               "a note tagged 'detector item 2' is read as D2, and a word that names no rule stays a word")
        worded = submit_notes(st, "critic-swipe", dict(empty, agent="critic-swipe", strict=True, notes=[dict(note, rubric="hook")]), root)
        expect(len(worded) == 1 and "cites no rubric item" in worded[0] and "DN (D2)" in worded[0],
               "a note tagged with a word is refused, and the refusal names the accepted ids")
        submit_notes(st, "critic-swipe", dict(empty, agent="critic-swipe", strict=True, notes=[note]), root)
        # December 31st, 2026: premortem and agent written inside every note, none on the file.
        inside = [dict(note, id=f"n{k}", premortem="It flopped at second two.", agent="critic-craft") for k in (1, 2)]
        lifted = {"strict": True, "notes": _copy.deepcopy(inside)}
        took = submit_notes(st, "critic-craft", lifted, root)
        expect(not took and lifted.get("premortem") == "It flopped at second two." and lifted.get("agent") == "critic-craft"
               and not any("premortem" in n or "agent" in n for n in lifted["notes"]),
               "premortem and agent written the same inside every note are lifted to the file")
        mixed = _copy.deepcopy(inside)
        mixed[1]["premortem"] = "Another reason."
        got = refused(submit_notes, st, "critic-craft", {"strict": True, "notes": mixed}, root)
        expect(got and any("premortem" in g and '"agent": "<your role>"' in g for g in got),
               "notes that disagree are refused, and the refusal prints the file shape")
        submit_notes(st, "critic-craft", dict(empty, agent="critic-craft", strict=True), root)
        expect(refused(submit_notes, st, "critic-craft", dict(empty, agent="critic-craft", notes=[{"id": "x", "note": "meh"}]), root),
               "a note without a rubric item, a place and evidence is refused")
        same = {"moderator": "director", "director": "director", "merged": [], "decision_log": ["kept"]}
        expect(refused(submit_debate, st, same, root), "the moderator and the director can't be one agent")
        debate = {"moderator": "room-moderator", "director": "director", "decision_log": ["changed s1-a"],
                  "merged": [{"note_ids": ["critic-swipe:n1"], "response": "accept", "change": "stake label at 0.8s"}]}
        expect(not submit_debate(st, debate, root), "every note answered, the debate is logged")
        expect(st.get("panel_done") and round_roles(st) == LATER_ROLES,
               "after the first debate the full panel has read the film; later looks are the fact checker alone")
        expect(refused(submit_notes, st, "critic-craft", dict(empty, agent="critic-craft", strict=True), root),
               "a critic the room won't read again is refused, so the run never pays for it")
        expect(refused(submit_score, st, _good_score("plan"), root), "an accepted note means the plan is resubmitted first")
        plan2 = _copy.deepcopy(plan)
        plan2["notes"] = "stake label moved to 0.8s"
        expect(not submit_plan(st, plan2, root) and st["round"] == "room", "the changed plan is resubmitted inside the room")
        expect(refused(submit_score, st, _good_score("plan"), root),
               "the judge won't score a changed plan until its animatic is measured")
        expect(not submit_animatic(st, vid, root=root, checks=fake) and st["round"] == "room",
               "the changed plan's animatic is measured inside the room")
        expect(any("already measured" in e for e in submit_animatic(st, vid, root=root, checks=fake)),
               "one animatic per plan")
        low = _good_score("plan")
        for k in ("hook_test", "adds_beyond_words", "pairs_mean"):
            low["items"][k] = {"pass": False, "evidence": "s1-a"}
        r1 = submit_score(st, low, root)
        expect(not r1["pass"] and r1["total"] == 82 and st["round"] == "room", "82 points is under the bar and stays in the room")
        # Two more failing rounds hit the cap, which escalates back and never passes.
        for _ in range(2):
            _look(st, root, note, empty)
            rr = submit_score(st, low, root)
        expect(not rr["pass"] and rr.get("escalated_to") == "plan" and st["round"] == "plan" and st["plan_verdict"] is None,
               "under the cap, the third failing room round of shot notes escalates to replanning")
        expect(approved(ed, root), "after an escalation nothing may render")
        # A story failure goes back to the beats on its first round, not after three debates.
        submit_plan(st, plan, root)
        submit_animatic(st, vid, root=root, checks=fake)
        _look(st, root, note, empty)
        story = _good_score("plan")
        story["items"]["three_metaphors"] = {"pass": False, "evidence": "b2 uses the first metaphor that came"}
        story["items"]["hook_test"] = {"pass": False, "evidence": "the hook names no stake"}
        story["items"]["adds_beyond_words"] = {"pass": False, "evidence": "s2-a repeats its words"}
        rs = submit_score(st, story, root)
        expect(not rs["pass"] and rs.get("escalated_to") == "beats" and st["round"] == "beats",
               "a judge's story failure goes back to the beats on the first round")
        expect(round_roles(st) == ROLES, "a new story gets the full panel again, because the panel never read it")
        # Second attempt, straight through.
        submit_beats(st, beats, root)
        submit_voice(st, nar, scene_plan.TEST_TAKES, root=root)

        def through_room():
            s_ = load(ed, root)
            submit_plan(s_, plan, root)
            submit_animatic(s_, vid, root=root, checks=fake)
            _look(s_, root, note, empty)
            res = submit_score(s_, _good_score("plan"), root)
            save(s_, root)
            return res
        save(st, root)

        def fresh_count():
            # The routing scenarios below each test a loop under the cap; the cap has its own scenario.
            s_ = load(ed, root)
            s_["review_round"] = 0
            save(s_, root)
        fresh_count()
        r2 = through_room()
        expect(r2["pass"] and not approved(ed, root), "a passing plan is approved for the kit")
        film = Path(tmp) / "film.mp4"
        film.write_bytes(b"film v1")
        expect(verdict_problems(film, index), "a render with no verdict may not post")
        motion_fail = dict(fake, motion=lambda v: {"failures": ["only 1 composition(s) held 1.5s or more: this is a "
                                                                "still picture, not a video"]})
        c1 = cut(ed, film, _good_score("cut", sha256_file(film)), root=root, checks=motion_fail, index=index)
        expect(not c1["pass"] and c1["fixes"][0]["route"] == "plan" and load(ed, root)["round"] == "plan",
               "a still in the cut routes back to replanning the shots")
        expect(_motion_rule("opening: nothing in the picture changes in the first second") == "first_change_1_5s"
               and route_for(_motion_rule("opening: a median 0.0% of the frame changes")) == "plan"
               and _motion_rule("once pan and zoom are taken out, a median 0.0% of the frame moves") == "D4",
               "an opening that does not move routes back to replanning the first shots")
        expect(verdict_problems(film, index), "the failed cut has no verdict")
        expect(cut_refused(ed, film, root, index), "a replanned film can't be cut before the room passes it again")
        fresh_count()
        through_room()
        sound_fail = dict(fake, sound=lambda v, stem=None, voice_only=False: {
            "failures": ["the voice sits 27.0 dB over the music while it speaks (9 to 20)"]})
        outs = []
        for n in (2, 3, 4):
            film.write_bytes(b"film v%d" % n)
            outs.append(cut(ed, film, _good_score("cut", sha256_file(film)), root=root, checks=sound_fail, index=index))
        expect(not outs[0]["pass"] and outs[0]["fixes"][0]["route"] == "remix" and outs[0]["next"] == "cut",
               "a buried bed routes to a remix and a new render of the same plan")
        expect(not outs[2]["pass"] and outs[2].get("escalated_to") == "plan",
               "under the cap, three failing cuts escalate to replanning")
        fresh_count()
        through_room()
        film.write_bytes(b"film v5")
        low_cut = _good_score("cut", sha256_file(film))
        for k, ev in (("hook_test", "frame 0 is sky"), ("pairs_mean", "s2-a with s2-b"), ("adds_beyond_words", "s1-b")):
            low_cut["items"][k] = {"pass": False, "evidence": ev}
        c5 = cut(ed, film, low_cut, root=root, checks=fake, index=index)
        expect(not c5["pass"] and c5["total"] == 82 and c5["next"] == "plan", "a cut scored 82 goes back to the plan")
        fresh_count()
        through_room()
        film.write_bytes(b"film v6")
        pin = Path(tmp) / "pin.mp4"
        pin.write_bytes(b"pin v6")
        expect(refused(cut, ed, film, dict(_good_score("cut", "0" * 64)), root=root, checks=fake, index=index),
               "a judge's score of another render is refused")
        sqf = Path(tmp) / "square.mp4"
        sqf.write_bytes(b"square v6")
        c6 = cut(ed, film, _good_score("cut", sha256_file(film)), root=root, checks=fake, voice_only=pin, index=index,
                 square=sqf)
        expect(c6["pass"] and not verdict_problems(film, index) and not verdict_problems(pin, index),
               "a cut with zero hard fails and 85 or more passes, and so does its Pinterest cut, by SHA-256")
        expect(not verdict_problems(sqf, index),
               "the square cut LinkedIn, X and Telegram post passes with its film (December 16th, 2026)")
        film.write_bytes(b"film v6, edited after the verdict")
        expect(verdict_problems(film, index), "a byte changed after the verdict means no verdict")

        # The round cap (owner, December 9th, 2026, five; December 10th, three for velocity): the best cut ships.
        ROUND_CAPS.update(caps_saved)
        s_ = load(ed, root)
        s_.update(round="plan", plan_verdict=None, cut_round=0, review_round=0, cuts=[])
        save(s_, root)
        through_room()                                                     # round 1, plan passes
        cuts_ = []
        for n, (sc_, chk) in enumerate(((low_cut, fake), (low_cut, sound_fail), (low_cut, sound_fail)), 1):
            f = Path(tmp) / f"cap{n}.mp4"
            f.write_bytes(b"cap cut %d" % n)
            if load(ed, root)["round"] == "passed":
                break
            if load(ed, root)["round"] == "plan":
                through_room()
            cuts_.append((f, cut(ed, f, dict(sc_, video_sha256=sha256_file(f)), root=root, checks=chk, index=index)))
        rounds = [c[1]["review_round"] for c in cuts_]
        capped = [c for c in cuts_ if c[1].get("released_at_cap")]
        cap_ = ROUND_CAPS["velocity"]
        expect(len(capped) == 1 and capped[0][1]["review_round"] >= cap_ and not capped[0][1]["pass"],
               f"the first cut at or past round {cap_} ends the loop with released_at_cap (rounds {rounds})")
        expect(capped and capped[0][1]["released"]["sha256"] == sha256_file(cuts_[0][0])
               and not verdict_problems(cuts_[0][0], index) and verdict_problems(capped[0][0], index),
               "the cap releases the best-scoring cut of the film (fewest fixes), not the last one")
        expect(load(ed, root)["round"] == "passed", "after the cap release the room is at passed")
        # December 30th, 2026: a check run nobody scored was released over a judged 80 point cut.
        raw_, judged_ = Path(tmp) / "raw.mp4", Path(tmp) / "judged.mp4"
        raw_.write_bytes(b"never judged")
        judged_.write_bytes(b"judged, one hard fail")
        pair_ = [{"video": str(raw_), "sha256": sha256_file(raw_), "total": 0, "hard_fails": [], "fixes": 1},
                 {"video": str(judged_), "sha256": sha256_file(judged_), "total": 80, "hard_fails": ["T5"], "fixes": 6}]
        expect(_best_cut({"cuts": pair_})["sha256"] == sha256_file(judged_) and _best_cut({"cuts": pair_[:1]}) is None,
               "a cut the judge never scored is never the best cut")
        s_ = load(ed, root)
        s_.update(round="room", plan_verdict=None, review_round=ROUND_CAPS["velocity"] - 1)
        save(s_, root)
        _look(s_, root, note, empty)
        rp = submit_score(s_, low, root)
        save(s_, root)
        expect(rp.get("released_at_cap") and not rp["pass"] and s_["round"] == "render" and not approved(ed, root),
               "a plan still under the bar at round five is released to render, never sent back")

        # December 16th, 2026: a round that can't raise the score ends the loop (owner: the Reel "way cheaper").
        PLATEAU_RELEASE = True
        ROUND_CAPS.clear()
        s_.update(round="room", plan_verdict=None, review_round=0, best_plan_total=None)
        _look(s_, root, note, empty)
        first = submit_score(s_, low, root)
        expect(not first.get("released_at_cap") and s_["round"] == "room",
               "the first failing plan round with no hard fail goes on to another round")
        _look(s_, root, note, empty)
        flat = submit_score(s_, low, root)
        expect(flat.get("released_at_cap") and "did not rise" in flat.get("released_why", "") and s_["round"] == "render",
               "a second round that scores no higher releases the plan instead of paying for a third")
        s_.update(round="room", plan_verdict=None, review_round=0, best_plan_total=None)
        _look(s_, root, note, empty)
        hard_low = _copy.deepcopy(low)
        hard_low["hard_checked"] = dict(hard_low["hard_checked"], P4="fail")
        submit_score(s_, hard_low, root)
        _look(s_, root, note, empty)
        hr = submit_score(s_, hard_low, root)
        expect(not hr.get("released_why"), "a plan with a hard fail is never released early, even with a flat score")
        ROUND_CAPS.update(caps_saved)
        ROOM_FREE_LANES.update(free_saved)
        # No animatic review for velocity (owner, December 17th, 2026: "Skip it").
        ed3 = "2026-12-17-skip-test"
        s3 = init(ed3, "velocity", root)
        submit_brief(s3, brief, root)
        beats["beats"][0]["link_to_next"] = "THEREFORE"
        submit_beats(s3, beats, root)
        expect(not submit_voice(s3, nar, scene_plan.TEST_TAKES, root=root), "the skip test's voice locks")
        expect(not submit_plan(s3, scene_plan.example(timing_of(s3, root)), root), "the skip test's plan validates")
        expect(approved(ed3, root), "a velocity plan does not render before its animatic is measured")
        expect(not submit_animatic(s3, vid, root=root, checks=fake) and s3["round"] == "render",
               "a velocity animatic that clears the checks goes straight to render, no room look")
        save(s3, root)
        expect(not approved(ed3, root), "the kit may render it")
        expect((s3.get("plan_verdict") or {}).get("room_skipped"), "the verdict records that the room was skipped")
        expect(s3.get("review_round", 0) == 0, "no review round is spent before the finished cut")
        # Revoice (December 10th, 2026): accepted notes that change the words go back to the voice with no
        # judge round spent, at most REVOICE_CAP times a film.
        ed2 = "2026-12-10-revoice-test"
        sv = init(ed2, "velocity", root)
        sv.update(round="room", review_round=1, plan_sha="x", voice_sha="y")
        expect(revoice(sv, "voice", "fact-checker f1 changes line 1", root) == "voice" and sv["round"] == "voice"
               and sv["review_round"] == 1 and sv["voice_sha"] is None, "revoice sends the room to the voice, no round spent")
        expect(refused(revoice, sv, "voice", "", root), "revoice says why")
        sv["round"] = "room"
        revoice(sv, "beats", "the turn needs a new beat", root)
        sv["round"] = "room"
        expect(refused(revoice, sv, "voice", "again", root), f"a film goes back to its voice at most {REVOICE_CAP} times")
    os.environ["DIRECTOR_ROOM_REVIEW_CHECK"] = "1"
    os.environ["RUN_COST_REVIEW_SHARE"] = "0.12"
    expect(round_cap({"lane": "deck", "review_round": 1}) == 1,
           "review at ten percent of the run makes this round the cap, so the next score ships the best work")
    expect(round_cap({"lane": "velocity", "review_round": 1}) == 2,
           "a velocity film still gets its second judge look at the review cap (owner, December 17th)")
    expect(round_cap({"lane": "velocity", "review_round": 2}) == 2,
           "a velocity film at the review cap ships after its second look")
    expect(round_cap({"lane": "velocity", "review_round": 1, "deadline_utc": "2000-01-01T00:00:00Z"}) == 1,
           "a velocity film past its deadline ships the best work now")
    expect(round_roles({"lane": "velocity", "panel": "judge"}) == LATER_ROLES,
           "a velocity film's every look is the fact checker and the judge, no critic panel")
    expect(round_roles({"lane": "deck", "panel": "full"}) == ROLES, "the deck Reel keeps the full panel on its first look")
    os.environ["RUN_COST_REVIEW_SHARE"] = "0.05"
    expect(round_cap({"lane": "velocity", "review_round": 1}) == ROUND_CAPS.get("velocity", ROUND_CAP),
           "review under ten percent keeps the lane's round cap")
    os.environ["RUN_COST_REVIEW_SHARE"] = "not a number"
    expect(round_cap({"lane": "velocity", "review_round": 1}) == ROUND_CAPS.get("velocity", ROUND_CAP),
           "a share that can't be read never stops the loop")
    # The deck flow critic's reserve (2026-12-24): at 8 percent a film of a night whose deck flow review is
    # unwritten is at its cap; a date with the review written keeps the lane's cap.
    os.environ["RUN_COST_REVIEW_SHARE"] = "0.08"
    expect(round_cap({"lane": "velocity", "review_round": 1, "edition": "1999-01-01-velocity-1"}) == 2,
           "a film at 8 percent stops while the deck's flow review is owed (the reserve)")
    import run_cost as _rc
    _owed = _rc.flow_review_owed
    _rc.flow_review_owed = lambda run_dir=None: False
    _REVIEW_SEEN.clear()
    expect(round_cap({"lane": "velocity", "review_round": 1, "edition": "1999-01-02-velocity-1"})
           == ROUND_CAPS.get("velocity", ROUND_CAP),
           "once the deck's flow review is written a film at 8 percent keeps the lane's cap")
    _rc.flow_review_owed = _owed
    _REVIEW_SEEN.clear()
    del os.environ["RUN_COST_REVIEW_SHARE"]
    # The judge's brief and the playbook's A1 row say what the code reads (December 17th, 2026: a judge
    # wrote 18 ids of its own and was refused, and two judges hard-failed A1 on a correct -16 LUFS mix
    # because the playbook still said -14).
    judge_md = REPO / ".claude" / "agents" / "video-judge.md"
    if judge_md.exists():
        jt = judge_md.read_text()
        expect(all(f"`{k}`" in jt for k in RUBRIC) and all(re.search(rf"\b{h}\b", jt) for h in HARD),
               "the video-judge brief lists every rubric id and every hard fail id the room reads")
    playbook = REPO / "knowledge" / "VIDEO_PLAYBOOK.md"
    if playbook.exists():
        row = next((ln for ln in playbook.read_text().splitlines() if ln.startswith("| A1 |")), "")
        try:
            sys.path.insert(0, str(REPO / "scripts"))
            import sound_check as _sc
            want = (f"{_sc.NARRATED_LUFS_TARGET:g} LUFS", f"{_sc.LUFS_TARGET:g} with no narration")
        except Exception:
            want = ("-16 LUFS", "-14 with no narration")
        expect(all(w in row for w in want),
               "the playbook's A1 loudness row names the sound check's narrated and music-only targets")
    for ok, line in results:
        print(f"  {'ok' if ok else 'FAIL'}   {line}")
    good = all(ok for ok, _ in results)
    print("director_room self-test: " + ("passed" if good else "FAILED"))
    return 0 if good else 1


# ------------------------------------------------------------------------------------ CLI

def _read(p) -> dict:
    return json.loads(Path(p).read_text())


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ["--self-test"]:
        return self_test()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    i = sub.add_parser("init")
    i.add_argument("edition")
    i.add_argument("--lane", required=True, choices=LANES)
    for name in ("status", "approved"):
        sub.add_parser(name).add_argument("edition")
    s = sub.add_parser("submit")
    s.add_argument("edition")
    s.add_argument("what", choices=("brief", "beats", "voice", "plan", "animatic", "notes", "debate", "score"))
    s.add_argument("files", nargs="+")
    s.add_argument("--words")
    s.add_argument("--stem")
    c = sub.add_parser("cut")
    c.add_argument("edition")
    c.add_argument("video", type=Path)
    c.add_argument("--score")
    c.add_argument("--stem")
    c.add_argument("--transcript")
    c.add_argument("--voice-only", type=Path)
    c.add_argument("--square", type=Path)
    rv = sub.add_parser("revoice", help="back to the voice after an accepted debate changes spoken words")
    rv.add_argument("edition")
    rv.add_argument("--to", default="voice", choices=("brief", "beats", "voice"))
    rv.add_argument("--why", required=True)
    rv.add_argument("--lines", type=int, default=None, help="lines whose words change (default: all)")
    v = sub.add_parser("verdict")
    v.add_argument("video", type=Path)
    a = ap.parse_args(argv)
    try:
        if a.cmd == "init":
            print(json.dumps(status(init(a.edition, a.lane)["edition"]), indent=1))
            return 0
        if a.cmd == "status":
            print(json.dumps(status(a.edition), indent=1))
            return 0
        if a.cmd == "approved":
            probs = approved(a.edition)
            print("approved: the kit may render this plan" if not probs else "NOT APPROVED\n  " + "\n  ".join(probs))
            return 0 if not probs else 1
        if a.cmd == "revoice":
            st_ = load(a.edition)
            to = revoice(st_, a.to, a.why, lines=a.lines)
            save(st_)
            print(json.dumps(status(a.edition), indent=1))
            return 0
        if a.cmd == "verdict":
            probs = verdict_problems(a.video)
            print("pass" if not probs else "NO VERDICT\n  " + "\n  ".join(probs))
            return 0 if not probs else 1
        if a.cmd == "cut":
            tr = None
            if a.transcript:
                raw = Path(a.transcript).read_text()
                try:
                    j = json.loads(raw)
                    tr = j.get("text") if isinstance(j, dict) else " ".join(x.get("word", "") for x in j)
                except ValueError:
                    tr = raw
            res = cut(a.edition, a.video, _read(a.score) if a.score else None, Path(a.stem) if a.stem else None, tr,
                      a.voice_only, square=a.square)
            print(json.dumps(res, indent=1))
            return 0 if res["pass"] or res.get("released_at_cap") else 1
        state = load(a.edition)
        f = a.files
        if a.what == "brief":
            errs = submit_brief(state, _read(f[0]))
        elif a.what == "beats":
            errs = submit_beats(state, _read(f[0]))
        elif a.what == "voice":
            if len(f) != 2:
                raise RoomError("voice takes narration.json and the takes result.json")
            errs = submit_voice(state, _read(f[0]), _read(f[1]), _read(a.words) if a.words else None)
        elif a.what == "plan":
            errs = submit_plan(state, _read(f[0]))
        elif a.what == "animatic":
            errs = submit_animatic(state, Path(f[0]), Path(a.stem) if a.stem else None)
        elif a.what == "notes":
            if len(f) != 2:
                raise RoomError("notes takes ROLE and the notes file")
            errs = submit_notes(state, f[0], _read(f[1]))
        elif a.what == "debate":
            errs = submit_debate(state, _read(f[0]))
        else:
            res = submit_score(state, _read(f[0]))
            save(state)
            print(json.dumps(res, indent=1))
            return 0 if res["pass"] or res.get("released_at_cap") else 1
        save(state)
        if errs:
            print("REFUSED\n  " + "\n  ".join(errs))
            return 1
        print(json.dumps(status(a.edition), indent=1))
        return 0
    except RoomError as exc:
        print(f"REFUSED\n  {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
