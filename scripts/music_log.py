#!/usr/bin/env python3
"""Which licensed track every Alaska AI Reel used, so no two posts in a row share one.

Owner, December 5th, 2026, by voice: "I do want you to start rotating fresh tracks and ... no two
posts ever should use like the same track back to back." Until then deck_reel.py rotated four
Kevin MacLeod files by edition date, so the daily deck, the agency story and the weekly roundup,
which all render through deck_reel.py, got the SAME track whenever they shared a date, and one-off
Reels reached for the same four files by hand (Deep Haze and Echoes of Time v2 on December 4th
and 5th).

The record is one append-only file, plays.json, on the branch claude/music-log-v1 of this
repository, written the same way scripts/upload_post_state.py writes social delivery state:
a commit on top of the branch tip and a normal push, so two lanes rendering at once cannot both
win (the loser re-reads and picks again). Every lane, the daily deck, agency story, weekly
roundup and any one-off Reel, picks through choose() below and records through record().

The film (Talonsturgill/alaska-ai-weekly) draws from its own pool, and every title in
assets/reel/music/tracks.json is listed in that repository's config/music_reserved.json, which its
picker refuses. So a film can never share a track with a Reel, and this log only has to keep the
Reel lanes apart from each other.

Usage:
  python3 scripts/music_log.py show                # the last plays, newest last
  python3 scripts/music_log.py replace --lane deck --edition 2026-12-27 --track lyvo_vice
                                                   # this post played TRACK: its plays become one
  python3 scripts/music_log.py drop --lane velocity --edition 2026-12-27
                                                   # a play filed under the wrong post is removed
  python3 scripts/music_log.py --selftest          # local Git only, no network

CORRECTIONS (2026-12-28 weekly pass). Until then the log had no way to correct itself: No.144's
producer swapped an entry through the private _push, and No.146 left a stray deck play of
cool_hard_facts and its real track filed under lane velocity, so the next Reel's rotation read the
wrong previous track. `replace` puts one play for the post where its last play stood (so the
rotation order holds) and `drop` removes a misfiled post. Both are compare-and-swap commits like
record(), never a force, and both print what they changed.
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

REF = "refs/heads/claude/music-log-v1"
FILE = "plays.json"
SCHEMA = "alaska-music-log/1"
REPO = Path(__file__).resolve().parent.parent
KEEP = 400            # plays kept; far more than any rotation needs


class LogUnavailable(RuntimeError):
    """The log could not be read or written. The Reel still renders; the caller says so."""


def _git(repo: Path, *args: str, data: bytes | None = None, check: bool = True) -> subprocess.CompletedProcess:
    env = {**os.environ, "GIT_AUTHOR_NAME": "Talon Sturgill", "GIT_AUTHOR_EMAIL": "Talon.sturgill@gmail.com",
           "GIT_COMMITTER_NAME": "Talon Sturgill", "GIT_COMMITTER_EMAIL": "Talon.sturgill@gmail.com",
           "GIT_TERMINAL_PROMPT": "0"}
    try:
        r = subprocess.run(["git", "-C", str(repo), *args], input=data, capture_output=True,
                           timeout=60, env=env, check=False)
    except (OSError, subprocess.TimeoutExpired) as e:
        raise LogUnavailable(f"git {args[0]} did not finish: {e}") from None
    if check and r.returncode:
        raise LogUnavailable(f"git {args[0]} failed: {r.stderr.decode(errors='replace').strip()[:300]}")
    return r


def read(repo: Path = REPO) -> tuple[str | None, list[dict]]:
    """(tip commit or None, plays oldest first)."""
    listing = _git(repo, "ls-remote", "--heads", "origin", REF).stdout.decode().strip()
    if not listing:
        return None, []
    tip = listing.split("\t")[0]
    private = "refs/music-log-read/" + uuid4().hex
    try:
        _git(repo, "fetch", "--quiet", "--no-tags", "--no-write-fetch-head", "origin", f"{REF}:{private}")
        commit = _git(repo, "rev-parse", private + "^{commit}").stdout.decode().strip()
        raw = _git(repo, "show", f"{commit}:{FILE}").stdout
    finally:
        r = _git(repo, "rev-parse", "--verify", "--quiet", private, check=False)
        if r.returncode == 0:
            _git(repo, "update-ref", "-d", private, check=False)
    try:
        state = json.loads(raw)
    except ValueError:
        raise LogUnavailable("plays.json is unreadable") from None
    if state.get("schema") != SCHEMA or not isinstance(state.get("plays"), list):
        raise LogUnavailable("plays.json has an unknown shape")
    return commit or tip, state["plays"]


def _push(repo: Path, parent: str | None, plays: list[dict], message: str | None = None) -> bool:
    """True when pushed, False on a compare-and-swap loss. Never forces."""
    body = json.dumps({"schema": SCHEMA, "plays": plays[-KEEP:]}, indent=1, ensure_ascii=False) + "\n"
    blob = _git(repo, "hash-object", "-w", "--stdin", data=body.encode()).stdout.decode().strip()
    tree = _git(repo, "mktree", data=f"100644 blob {blob}\t{FILE}\n".encode()).stdout.decode().strip()
    args = ["commit-tree", tree, "-m", message or f"music: {plays[-1]['lane']} {plays[-1]['edition']} {plays[-1]['track']}"]
    if parent:
        args += ["-p", parent]
    commit = _git(repo, *args).stdout.decode().strip()
    r = _git(repo, "push", "--porcelain", "--quiet", "--no-follow-tags", "origin", f"{commit}:{REF}", check=False)
    if r.returncode == 0:
        return True
    out = r.stdout.decode(errors="replace")
    if "[rejected]" in out or "non-fast-forward" in out or "fetch first" in out:
        return False
    raise LogUnavailable("push failed: " + (r.stderr.decode(errors="replace") or out).strip()[:300])


def previous(plays: list[dict], lane: str, edition: str) -> str | None:
    """The track of the last play that belongs to another post."""
    for p in reversed(plays):
        if (p.get("lane"), p.get("edition")) != (lane, edition):
            return p.get("track")
    return None


# How many of the latest other posts' tracks a new post avoids. Renders don't always run in the order
# the posts go out (a night may render velocity-3 before velocity-1), so avoiding only the single
# previous play could still put one track on two neighbouring posts. Five covers a whole night
# (three velocity posts, the deck and a one-off) in any render order.
RECENT = 5


def recent(plays: list[dict], lane: str, edition: str, n: int = RECENT) -> set:
    """The tracks of the last n other posts, newest first, whatever lane they played in."""
    seen_posts, tracks = [], set()
    for p in reversed(plays):
        post = (p.get("lane"), p.get("edition"))
        if post == (lane, edition) or post in seen_posts:
            continue
        seen_posts.append(post)
        tracks.add(p.get("track"))
        if len(seen_posts) >= n:
            break
    return tracks


def already(plays: list[dict], lane: str, edition: str) -> str | None:
    """The track this same post already used, so a re-render keeps its music."""
    for p in reversed(plays):
        if (p.get("lane"), p.get("edition")) == (lane, edition):
            return p.get("track")
    return None


def choose(library: list[dict], plays: list[dict], lane: str, edition: str) -> list[dict]:
    """Every allowed track for this post, best first.

    The post's own earlier track comes first (a re-render). No track of the last RECENT other posts
    comes before a fresh track outside that window, so neighbouring posts never share one whatever
    order they were rendered in. The very last other post's track is never offered at all. Fresh
    tracks come before fallbacks, then the longest-unplayed first (never played beats everything),
    ties broken by a hash of the edition so lanes don't line up.
    """
    last = previous(plays, lane, edition)
    mine = already(plays, lane, edition)
    seen = {p.get("track"): i for i, p in enumerate(plays)}
    # A track that names its lanes plays only there, and comes first there (owner, December 18th,
    # 2026: the velocity lane plays its own curated Creative Commons tracks, "I want some bangers").
    pool = [t for t in library if t["id"] != last and (not t.get("lanes") or lane in t["lanes"])]
    avoid = recent(plays, lane, edition) - {mine}

    def key(t: dict) -> tuple:
        return (t["id"] != mine, lane not in (t.get("lanes") or []), bool(t.get("fallback")), t["id"] in avoid,
                seen.get(t["id"], -1),
                hashlib.sha1(f"{edition}/{t['id']}".encode()).hexdigest())
    return sorted(pool, key=key)


def record(lane: str, edition: str, track: str, repo: Path = REPO, tries: int = 5) -> str:
    """Append a play unless this post already holds this track. Returns 'recorded' or 'kept'.
    Raises LogUnavailable when the log can't be written, or StaleChoice when another post took
    this track as the newest play meanwhile."""
    for _ in range(tries):
        parent, plays = read(repo)
        if already(plays, lane, edition) == track:
            return "kept"
        if previous(plays, lane, edition) == track:
            raise StaleChoice(track)
        entry = {"at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                 "lane": lane, "edition": edition, "track": track}
        if _push(repo, parent, plays + [entry]):
            return "recorded"
    raise LogUnavailable("lost the compare-and-swap five times")


class StaleChoice(RuntimeError):
    """Another post recorded this track as the newest play between read and write."""


def corrected(plays: list[dict], lane: str, edition: str, track: str | None) -> tuple[list[dict], int]:
    """(plays with every play of this post removed and, when track is given, one play of track put
    where the post's last play stood, or appended when the post had none; the count removed)."""
    post = (lane, edition)
    idx = [i for i, p in enumerate(plays) if (p.get("lane"), p.get("edition")) == post]
    kept = [p for i, p in enumerate(plays) if i not in set(idx)]
    if track is None:
        return kept, len(idx)
    at = (idx[-1] - (len(idx) - 1)) if idx else len(kept)
    entry = {"at": plays[idx[-1]]["at"] if idx and plays[idx[-1]].get("at") else
             datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
             "lane": lane, "edition": edition, "track": track, "corrected":
             datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    return kept[:at] + [entry] + kept[at:], len(idx)


def correct(lane: str, edition: str, track: str | None, repo: Path = REPO, tries: int = 5) -> dict:
    """replace (track given) or drop (track None) this post's plays, compare-and-swap."""
    for _ in range(tries):
        parent, plays = read(repo)
        new, removed = corrected(plays, lane, edition, track)
        if new == plays or (track is None and not removed):
            return {"lane": lane, "edition": edition, "track": track, "removed": removed, "changed": False}
        if not new:
            raise LogUnavailable("a correction may not empty the log")
        tag = f"music: correct {lane} {edition} -> {track or 'dropped'}"
        if _push(repo, parent, new, message=tag):
            return {"lane": lane, "edition": edition, "track": track, "removed": removed, "changed": True}
    raise LogUnavailable("lost the compare-and-swap five times")


def selftest() -> int:
    ok = True

    def check(cond: bool, label: str) -> None:
        nonlocal ok
        ok &= bool(cond)
        print(("PASS  " if cond else "FAIL  ") + label)

    lib = [{"id": x} for x in ("a", "b", "c", "d")] + [{"id": "old", "fallback": True}]
    plays = [{"lane": "deck", "edition": "2026-12-04", "track": "a"},
             {"lane": "agency", "edition": "2026-12-04", "track": "b"}]
    order = [t["id"] for t in choose(lib, plays, "deck", "2026-12-05")]
    check("b" not in order, "the last other post's track is never offered")
    check(order[:2] in (["c", "d"], ["d", "c"]), "never-played tracks come first")
    check(order[-1] == "old", "fallback tracks come last")
    check(choose(lib, plays, "agency", "2026-12-04")[0]["id"] == "b", "a re-render keeps its own track")
    check("a" not in [t["id"] for t in choose(lib, plays, "agency", "2026-12-04")],
          "a re-render still avoids the post before it")
    seq, ps = [], []
    for day in range(1, 31):
        for lane in ("deck", "agency", "roundup"):
            pick = choose(lib, ps, lane, f"2026-12-{day:02d}")[0]["id"]
            ps.append({"lane": lane, "edition": f"2026-12-{day:02d}", "track": pick})
            seq.append(pick)
    check(all(x != y for x, y in zip(seq, seq[1:])), "90 posts across three lanes, no track twice in a row")

    # A real night: three velocity posts rendered in any order but posted 1, 2, 3, then the deck.
    import random
    vel = [{"id": f"v{i}", "lanes": ["velocity"]} for i in range(22)]
    deck = [{"id": f"d{i}"} for i in range(14)] + [{"id": f"f{i}", "fallback": True} for i in range(4)]
    rng, ps, posted = random.Random(7), [], []
    for day in range(1, 61):
        ed = f"2026-{1 + day // 31:02d}-{day % 31 + 1:02d}"
        picks = {}
        for n in rng.sample([1, 2, 3], 3):
            e = f"{ed}-velocity-{n}"
            picks[n] = choose(vel + deck, ps, "velocity", e)[0]["id"]
            ps.append({"lane": "velocity", "edition": e, "track": picks[n]})
        posted += [picks[1], picks[2], picks[3]]
        d = choose(vel + deck, ps, "deck", ed)[0]["id"]
        ps.append({"lane": "deck", "edition": ed, "track": d})
        posted.append(d)
    check(all(x != y for x, y in zip(posted, posted[1:])),
          "60 nights rendered out of order: no two posts in posting order share a track")
    check(all(len(set(posted[i:i + 4])) == 4 for i in range(0, len(posted), 4)),
          "each night's three velocity posts and its deck use four different tracks")
    check(not any(t.startswith("v") for t in posted[3::4]) and all(t.startswith("v") for i, t in enumerate(posted) if i % 4 != 3),
          "velocity plays only its own tracks and the deck never plays them")
    small = [{"id": "x"}, {"id": "y"}]
    sp = [{"lane": "deck", "edition": "e1", "track": "x"}, {"lane": "deck", "edition": "e2", "track": "y"}]
    check([t["id"] for t in choose(small, sp, "deck", "e3")] == ["x"],
          "a lane smaller than the window still gets a track, never the last post's")
    check("old" not in seq, "fallbacks never play while fresh tracks are available")

    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        subprocess.run(["git", "init", "-q", "--bare", str(d / "origin.git")], check=True)
        for name in ("one", "two"):
            subprocess.run(["git", "init", "-q", str(d / name)], check=True)
            subprocess.run(["git", "-C", str(d / name), "remote", "add", "origin", str(d / "origin.git")], check=True)
        check(read(d / "one") == (None, []), "an empty log reads as no plays")
        check(record("deck", "2026-12-05", "a", repo=d / "one") == "recorded", "first play recorded")
        check(record("deck", "2026-12-05", "a", repo=d / "two") == "kept", "the same post recording again is a no-op")
        try:
            record("agency", "2026-12-05", "a", repo=d / "two")
            check(False, "a second post may not record the same track next")
        except StaleChoice:
            check(True, "a second post may not record the same track next")
        check(record("agency", "2026-12-05", "b", repo=d / "two") == "recorded", "a clone that never read the log still appends")
        _, got = read(d / "one")
        check([p["track"] for p in got] == ["a", "b"], "both clones see both plays in order")
        # No.146: the real track filed under the wrong lane, a stray play under the right one.
        record("velocity", "2026-12-27", "lyvo", repo=d / "one")
        record("deck", "2026-12-27", "cool", repo=d / "one")
        record("velocity", "2026-12-27-velocity-1", "v1", repo=d / "one")
        r1 = correct("deck", "2026-12-27", "lyvo", repo=d / "two")
        r2 = correct("velocity", "2026-12-27", None, repo=d / "two")
        _, got = read(d / "one")
        check(r1["changed"] and r1["removed"] == 1 and r2["changed"] and r2["removed"] == 1,
              "replace and drop report what they removed")
        check([(p["lane"], p["edition"], p["track"]) for p in got] ==
              [("deck", "2026-12-05", "a"), ("agency", "2026-12-05", "b"), ("deck", "2026-12-27", "lyvo"),
               ("velocity", "2026-12-27-velocity-1", "v1")],
              "the corrected play keeps its place in the rotation and the misfiled play is gone")
        check(already(got, "deck", "2026-12-27") == "lyvo" and previous(got, "deck", "2026-12-28") == "v1"
              and "lyvo" in recent(got, "deck", "2026-12-28"),
              "after the correction the next post reads the real track")
        check(correct("velocity", "2026-12-27", None, repo=d / "two")["changed"] is False,
              "dropping a post with no plays changes nothing")
    print("music_log selftest: " + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    if sys.argv[1:2] in (["replace"], ["drop"]):
        import argparse
        ap = argparse.ArgumentParser(prog=f"music_log.py {sys.argv[1]}")
        ap.add_argument("--lane", required=True, choices=["deck", "agency", "roundup", "velocity", "oneoff"])
        ap.add_argument("--edition", required=True)
        if sys.argv[1] == "replace":
            ap.add_argument("--track", required=True, help="the track the post really played")
        a = ap.parse_args(sys.argv[2:])
        try:
            print(json.dumps(correct(a.lane, a.edition, getattr(a, "track", None))))
        except LogUnavailable as e:
            print(f"music_log: {e}", file=sys.stderr)
            return 1
        return 0
    if sys.argv[1:2] == ["show"]:
        _, plays = read()
        for p in plays[-20:]:
            print(f"{p['at']}  {p['lane']:<8} {p['edition']:<24} {p['track']}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
