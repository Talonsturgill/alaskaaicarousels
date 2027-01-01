#!/usr/bin/env python3
"""Refuse a "video" that is really a still picture with a voice laid over it.

WHY THIS EXISTS (owner, December 8th, 2026). On a Reel that was one illustration under a slow push
with narration and music: "I told you to actually like make videos. Why did you take a still image
and add a voice on it and music and call it a video?" And the bar for every post: top-tier work
"that other people can't just easily go over to Claude and say, hey, do this for me."

What it measures, from frames sampled at 2 a second, 96 pixels wide, in grey:
- SHOTS. A cut is a jump between two samples that no small pan or zoom explains,
  over at least 30 percent of the frame. Each run of
  samples between cuts is a shot, and a shot held under 1.5 seconds (a fade, a wipe) or one that is
  near black does not count as a composition.
- DOMINANT SHARE. The longest composition's share of the picture time. One still with an end card
  is about 90 percent one picture.
- LIVE MOTION. For each pair of samples inside a shot, the best global pan and zoom is found and
  removed (a Ken Burns move is only that), and what still changes is the motion of things in the
  picture: walking figures, rain, a line drawing itself. The median share of the frame that moves.

- THE OPENING (December 9th, 2026). Instagram counts how many viewers leave in the first 3 seconds.
  Through November the daily film, coded and moving from its first frame, lost 19 to 46 percent
  there. From December 2nd the deck Reel (the carousel slides held still, a slide counter in the
  corner) and the one-off and velocity posts that were a still under a voice lost 68 to 96 percent,
  and none passed 180 views. The whole-video median above can pass a film that opens on a held title
  card or a fade from black and only starts moving at second 4, so the first 3 seconds are judged
  on their own: the first frame is a picture (not black), something in the picture moves inside the
  first second, and the median live motion over the first 3 seconds is at least 3 percent of the
  frame (a cut counts as change, a pan or zoom alone does not).

Every Reel is held to the film rules (owner, December 8th, 2026: "I need a bullshit slideshow to
never be made"). It fails with fewer than 3 compositions, one composition over half the picture
time, a median live motion under 4 percent of the frame, or an opening that does not move. Until December 9th a SLIDE REEL (the
nightly deck from scripts/deck_reel.py) was held to the first two only. That allowance is gone:
`--kind slides` is still accepted so old callers run, and it is judged as a film. The nightly deck
is now a planned film through scripts/director_room.py like every other video.

Calibration, December 8th, 2026 (out/recut/, the three velocity recuts of December 7th, each one
still under a push, against the daily film /tmp/snd/pete.mp4):
  velocity-1  2 compositions, 92% one picture, live motion 0.3%       FAIL
  velocity-2  2 compositions, 94% one picture, live motion 0.0%       FAIL
  velocity-3  2 compositions, 93% one picture, live motion 0.0%       FAIL
  deck (7 slides)  8 compositions, 18% at most, live motion 0.0%   PASS as slides, FAIL as a film
  daily film (pete)  8 compositions, 20% at most, live motion 8.1%   PASS
(The numbers above are the ones this file's thresholds were set on; run the CLI to see them.)

It also writes a contact sheet, nine frames tiled 3 by 3, so a reviewer agent can look at the cut
before it posts, and records its verdict in <video>.checks.json beside the video with the video's
SHA-256 (scripts/sound_check.py records its own there too). The upload helper and the MCP publish
guard read that file.

Usage:
  python3 scripts/motion_check.py VIDEO [--kind auto|film|slides] [--sheet out.jpg] [--no-record]
  python3 scripts/motion_check.py --self-test
Exit 0 pass, 1 fail, 2 could not read the video.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sound_check  # noqa: E402  (shared sidecar writer)
import frame_flicker  # noqa: E402  (stale frames from a multi-worker render, December 31st, 2026)

VERSION = 3              # 3: the first 3 seconds are judged on their own (December 9th, 2026)
FPS = 2.0
WIDTH = 96
MIN_COMPOSITIONS = 3
MIN_SHOT_SECONDS = 1.5
MAX_DOMINANT_SHARE = 0.5
MIN_LIVE_SHARE = 0.04          # films only: median share of the frame that moves on its own
MOVE_LEVEL = 12.0              # grey levels a pixel must change by, after pan and zoom are removed
CUT_RAW = 14.0                 # mean grey change between two samples that may be a cut
CUT_RESIDUAL = 8.0             # and that no pan or zoom explains
CUT_SHARE = 0.3                # over at least this share of the frame (moving things are not a cut)
BLACK_MEAN, BLACK_STD = 14.0, 6.0
OPEN_SECONDS = 3.0             # the window Instagram's 3 second skip rate counts
OPEN_FIRST_SECOND = 0.02       # something in the picture moves inside the first second
OPEN_MIN_LIVE = 0.03           # median live motion over the first 3 seconds (a cut counts as change)
SCALES = (0.97, 0.98, 0.99, 1.0, 1.01, 1.02, 1.03)
SHIFT = 3
MARGIN = 5


def probe_size(path: Path) -> tuple[int, int, float]:
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height:format=duration", "-of", "json", str(path)],
                         capture_output=True, text=True)
    data = json.loads(out.stdout or "{}")
    streams = data.get("streams") or []
    if not streams:
        raise ValueError("no video stream")
    return int(streams[0]["width"]), int(streams[0]["height"]), float(data["format"]["duration"])


def frames(path: Path, fps: float = FPS, width: int = WIDTH) -> np.ndarray:
    w0, h0, _ = probe_size(path)
    h = max(2, int(round(h0 * width / w0 / 2)) * 2)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vf",
                          f"fps={fps},scale={width}:{h}:flags=area,format=gray", "-f", "rawvideo", "-"],
                         capture_output=True).stdout
    n = len(raw) // (width * h)
    if n < 2:
        raise ValueError("fewer than two frames decoded")
    return np.frombuffer(raw[: n * width * h], np.uint8).reshape(n, h, width).astype(np.float32)


def _zoom(f: np.ndarray, s: float) -> np.ndarray:
    if s == 1.0:
        return f
    h, w = f.shape
    ys = (np.arange(h) - (h - 1) / 2) / s + (h - 1) / 2
    xs = (np.arange(w) - (w - 1) / 2) / s + (w - 1) / 2
    y0 = np.clip(np.floor(ys).astype(int), 0, h - 2)
    x0 = np.clip(np.floor(xs).astype(int), 0, w - 2)
    fy = np.clip(ys - y0, 0, 1)[:, None]
    fx = np.clip(xs - x0, 0, 1)[None, :]
    a, b = f[y0][:, x0], f[y0][:, x0 + 1]
    c, d = f[y0 + 1][:, x0], f[y0 + 1][:, x0 + 1]
    return a * (1 - fy) * (1 - fx) + b * (1 - fy) * fx + c * fy * (1 - fx) + d * fy * fx


def residual(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """|a moved by its best pan and zoom - b|, over the frame less a margin."""
    h, w = a.shape
    m = MARGIN
    target = b[m:h - m, m:w - m]
    best, best_mean = None, None
    for s in SCALES:
        z = _zoom(a, s)
        for dy in range(-SHIFT, SHIFT + 1):
            for dx in range(-SHIFT, SHIFT + 1):
                r = np.abs(z[m + dy:h - m + dy, m + dx:w - m + dx] - target)
                mean = float(r.mean())
                if best_mean is None or mean < best_mean:
                    best, best_mean = r, mean
    return best


def analyse(path: Path, kind: str = "film") -> dict:
    f = frames(path)
    n = len(f)
    step = 1.0 / FPS
    black = [(float(x.mean()) < BLACK_MEAN and float(x.std()) < BLACK_STD) for x in f]
    raw, res, live, cuts = [], [], [], []
    for i in range(n - 1):
        d = float(np.abs(f[i + 1] - f[i]).mean())
        r = residual(f[i], f[i + 1])
        rm = float(r.mean())
        raw.append(d)
        res.append(rm)
        is_cut = d > CUT_RAW and rm > CUT_RESIDUAL and float((r > MOVE_LEVEL).mean()) > CUT_SHARE
        cuts.append(is_cut)
        if not is_cut and not black[i] and not black[i + 1]:
            live.append(float((r > MOVE_LEVEL).mean()))
    # Shots: runs of samples between cuts, near-black samples left out.
    shots, cur = [], []
    for i in range(n):
        if i > 0 and cuts[i - 1]:
            shots.append(cur)
            cur = []
        if not black[i]:
            cur.append(i)
    shots.append(cur)
    held = [len(s) * step for s in shots if len(s) * step >= MIN_SHOT_SECONDS]
    picture = sum(len(s) for s in shots) * step
    longest = max((len(s) * step for s in shots), default=0.0)
    share = longest / picture if picture else 1.0
    live_med = float(np.median(live)) if live else 0.0
    # The opening, judged on its own: the share of the frame that changes between each pair of
    # samples in the first 3 seconds once pan and zoom are taken out. A cut is full change.
    open_pairs = min(int(round(OPEN_SECONDS * FPS)), n - 1)
    opening = []
    for i in range(open_pairs):
        if cuts[i]:
            opening.append(1.0)
        elif black[i] or black[i + 1]:
            opening.append(0.0)
        else:
            opening.append(float((residual(f[i], f[i + 1]) > MOVE_LEVEL).mean()))
    first_second = max(opening[:int(round(FPS))], default=0.0)
    open_med = float(np.median(opening)) if opening else 0.0
    m = {
        "seconds_sampled": round(n * step, 1),
        "samples": n,
        "mean_frame_change": round(float(np.mean(raw)), 2),
        "mean_change_after_pan_zoom": round(float(np.mean(res)), 2),
        "cuts": int(sum(cuts)),
        "compositions": len(held),
        "composition_seconds": [round(x, 1) for x in held],
        "dominant_share": round(share, 3),
        "live_motion_median": round(live_med, 4),
        "live_motion_mean": round(float(np.mean(live)) if live else 0.0, 4),
        "black_seconds": round(sum(black) * step, 1),
        "opening_first_frame_black": bool(black[0]) if n else True,
        "opening_first_second_motion": round(first_second, 4),
        "opening_live_motion_median": round(open_med, 4),
    }
    failures = []
    if len(held) < MIN_COMPOSITIONS:
        failures.append(f"only {len(held)} composition(s) held {MIN_SHOT_SECONDS}s or more, want at least "
                        f"{MIN_COMPOSITIONS}: this is a still picture, not a video")
    if share > MAX_DOMINANT_SHARE:
        failures.append(f"one composition fills {share:.0%} of the picture time, the most allowed is "
                        f"{MAX_DOMINANT_SHARE:.0%}")
    if kind == "film" and live_med < MIN_LIVE_SHARE:
        failures.append(f"once pan and zoom are taken out, a median {live_med:.1%} of the frame moves, want at "
                        f"least {MIN_LIVE_SHARE:.0%}: nothing in the picture is animated")
    if n and black[0]:
        failures.append("opening: the first frame is black, so the Reel opens on nothing; open on the "
                        "picture, never a fade in from black")
    if first_second < OPEN_FIRST_SECOND:
        failures.append(f"opening: nothing in the picture changes in the first second ({first_second:.1%} "
                        f"of the frame, want at least {OPEN_FIRST_SECOND:.0%}); viewers swipe before second 3, "
                        f"so the first shot must already be acting at frame 0")
    if open_med < OPEN_MIN_LIVE:
        failures.append(f"opening: a median {open_med:.1%} of the frame changes in the first "
                        f"{OPEN_SECONDS:.0f} seconds, want at least {OPEN_MIN_LIVE:.0%}; a held title, a held "
                        f"slide or a still under a push loses most viewers before second 3")
    return {"check": "motion_check", "version": VERSION, "file": str(path), "kind": kind,
            "verdict": "fail" if failures else "pass", "failures": failures, "measurements": m,
            "thresholds": {"min_compositions": MIN_COMPOSITIONS, "min_shot_seconds": MIN_SHOT_SECONDS,
                           "max_dominant_share": MAX_DOMINANT_SHARE,
                           "min_live_motion_median_film": MIN_LIVE_SHARE,
                           "opening_seconds": OPEN_SECONDS, "opening_first_second_min": OPEN_FIRST_SECOND,
                           "opening_live_motion_median_min": OPEN_MIN_LIVE}}


def kind_for(path: Path) -> str:
    """Always film (December 9th, 2026). A slide Reel gets no softer rule."""
    return "film"


def contact_sheet(path: Path, out: Path, tiles: int = 9) -> Path:
    _, _, dur = probe_size(path)
    every = max(dur / tiles, 0.05)
    cols = 3
    rows = (tiles + cols - 1) // cols
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(path), "-vf",
                    f"select='isnan(prev_selected_t)+gte(t-prev_selected_t\\,{every:.3f})',"
                    f"scale=240:-2,tile={cols}x{rows}:padding=4:color=black",
                    "-frames:v", "1", "-fps_mode", "vfr", "-q:v", "3", str(out)],
                   capture_output=True, check=True)
    return out


def check(path: Path, kind: str = "auto", sheet: Path | None = None, record: bool = True) -> dict:
    path = Path(path)
    asked = kind
    kind = "film"                      # every Reel is a film (December 9th, 2026)
    report = analyse(path, kind)
    # A render that leaves every other frame holding an old picture still moves and still sounds
    # right, so the film rules above pass it (velocity-1, December 31st, 2026). frame_flicker finds it.
    try:
        flick = frame_flicker.check(path)
    except (subprocess.CalledProcessError, OSError, ValueError) as exc:
        flick = {"pass": False, "error": str(exc)}
    report["flicker"] = flick
    if not flick.get("pass"):
        report["failures"].append(
            "flicker: " + (f"the flicker check could not read the film ({flick['error']})" if "error" in flick else
                           f"{flick['hits']} frames hold an old picture on every other frame (most allowed "
                           f"{flick['max_hits']}), ranges {flick['ranges'][:4]}; render again with one worker"))
        report["verdict"] = "fail"
    if asked == "slides":
        report["note"] = "asked to judge as slides; every Reel is held to the film rules since December 9th, 2026"
    if sheet is not False:
        try:
            report["contact_sheet"] = str(contact_sheet(path, Path(sheet or str(path) + ".sheet.jpg")))
        except (subprocess.CalledProcessError, OSError, ValueError) as exc:
            report["contact_sheet"] = f"not written: {exc}"
    if record:
        sound_check.record(path, "motion_check", report)
    return report


# ------------------------------------------------------------------------------------ self-test

def _write(frames_iter, out: Path, w: int, h: int, fps: int = 10, size: tuple | None = None) -> None:
    scale = ["-vf", f"scale={size[0]}:{size[1]}:flags=bilinear"] if size else []
    proc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "gray",
                             "-s", f"{w}x{h}", "-r", str(fps), "-i", "-", *scale, "-c:v", "libx264",
                             "-pix_fmt", "yuv420p", "-preset", "veryfast", str(out)], stdin=subprocess.PIPE)
    for fr in frames_iter:
        proc.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    proc.stdin.close()
    proc.wait()


def _still(rng, w, h):
    yy, xx = np.mgrid[0:h, 0:w]
    img = 60 + 40 * np.sin(xx / 17.0) * np.cos(yy / 23.0)
    for _ in range(25):
        cx, cy, r = rng.integers(0, w), rng.integers(0, h), rng.integers(10, 40)
        img[(xx - cx) ** 2 + (yy - cy) ** 2 < r * r] = rng.integers(80, 250)
    return img


def make_test_film(out: Path, shots: int = 4, seconds: float = 5.0, size: tuple | None = None,
                   fps: int = 10) -> Path:
    """A synthetic coded film for self-tests: each shot its own scene with things moving in it."""
    w, h = 270, 480
    backs = [_still(np.random.default_rng(11 + k), w, h) for k in range(shots)]
    yy, xx = np.mgrid[0:h, 0:w]

    def film():
        for k, back in enumerate(backs):
            for n in range(int(seconds * fps)):
                i = int(n * 10 / fps)          # the same speed on screen at any frame rate
                fr = back.copy()
                for j in range(14):
                    cx = (37 * j + 2 * i * (1 + j % 3) + 50 * k) % w
                    cy = (61 * j + 2 * i * (1 + j % 2)) % h
                    fr[(xx - cx) ** 2 + (yy - cy) ** 2 < (22 + 3 * (j % 4)) ** 2] = 250 - 9 * j
                fr[((yy + 9 * i) % 40 < 2) & ((xx * 7 + yy) % 23 < 3)] += 70   # falling rain
                yield fr
    _write(film(), out, w, h, fps, size)
    return out


def self_test() -> int:
    w, h, fps = 270, 480, 10
    rng = np.random.default_rng(7)
    results = []
    with tempfile.TemporaryDirectory(prefix="motion_check_") as tmp:
        t = Path(tmp)
        # 1. One still under a slow push (Ken Burns), then an end card: the December 8th failure.
        still = _still(rng, w, h)
        end = np.full((h, w), 30.0)
        end[200:260, 60:210] = 200

        def kb():
            for i in range(20 * fps):
                yield _zoom(still, 1.0 + 0.25 * i / (20 * fps))
            for _ in range(3 * fps):
                yield end
        _write(kb(), t / "kb.mp4", w, h, fps)
        r = check(t / "kb.mp4", "film", sheet=False, record=False)
        results.append((r["verdict"] == "fail" and r["measurements"]["compositions"] < MIN_COMPOSITIONS,
                        f"a still under a slow push fails ({r['measurements']['compositions']} compositions, "
                        f"{r['measurements']['dominant_share']:.0%} one picture)"))
        # 2. A still that pans sideways with a little shimmer still fails as a film.
        wide = _still(rng, w + 200, h)

        def pan():
            for i in range(16 * fps):
                x = int(i * 200 / (16 * fps))
                yield wide[:, x:x + w] + rng.normal(0, 1.5, (h, w))
        _write(pan(), t / "pan.mp4", w, h, fps)
        r = check(t / "pan.mp4", "film", sheet=False, record=False)
        results.append((r["verdict"] == "fail",
                        f"a panned still fails (live motion {r['measurements']['live_motion_median']:.1%})"))
        # 3. A coded film: four shots, each with its own scene and several things moving in it.
        make_test_film(t / "film.mp4")
        r = check(t / "film.mp4", "film", sheet=t / "sheet.jpg", record=False)
        results.append((r["verdict"] == "pass" and Path(t / "sheet.jpg").is_file(),
                        f"a coded film with moving things passes ({r['measurements']['compositions']} "
                        f"compositions, live motion {r['measurements']['live_motion_median']:.1%}) and "
                        f"writes its contact sheet"))
        # 4. A slide Reel: five held slides fail, asked as slides or as a film (December 9th, 2026).

        def slides():
            for k in range(5):
                s = _still(np.random.default_rng(40 + k), w, h)
                for _ in range(5 * fps):
                    yield s
        _write(slides(), t / "slides.mp4", w, h, fps)
        rs = check(t / "slides.mp4", "slides", sheet=False, record=False)
        rf = check(t / "slides.mp4", "film", sheet=False, record=False)
        results.append((rs["verdict"] == "fail" and rf["verdict"] == "fail" and rs["kind"] == "film",
                        "five held slides fail: a slide Reel is held to the film rules"))
        # 5. The opening (December 9th, 2026): the same coded film behind a 3 second held title
        #    card, and behind a 2 second fade in from black, fails; the film itself opens moving.
        film = frames(t / "film.mp4", fps=fps, width=w)
        title = np.full((h, w), 40.0)
        title[180:300, 30:240] = 220

        def held_title():
            for _ in range(3 * fps):
                yield title
            for fr in film:
                yield fr

        def fade_in():
            for i in range(2 * fps):
                yield film[0] * (i / (2 * fps))
            for fr in film:
                yield fr
        _write(held_title(), t / "title.mp4", w, h, fps)
        _write(fade_in(), t / "fade.mp4", w, h, fps)
        rt = check(t / "title.mp4", "film", sheet=False, record=False)
        rk = check(t / "fade.mp4", "film", sheet=False, record=False)
        rg = check(t / "film.mp4", "film", sheet=False, record=False)
        results.append((rt["verdict"] == "fail" and any(x.startswith("opening:") for x in rt["failures"])
                        and rk["verdict"] == "fail" and any(x.startswith("opening:") for x in rk["failures"])
                        and not any(x.startswith("opening:") for x in rg["failures"]),
                        f"a 3 second held title fails the opening (median "
                        f"{rt['measurements']['opening_live_motion_median']:.1%}), a fade from black fails it, "
                        f"and a film moving from frame 0 passes it "
                        f"({rg['measurements']['opening_live_motion_median']:.1%})"))
        # 5b. A stale caption on every other frame (the December 31st two-worker render) fails on
        #     flicker, and the same film with the caption ending cleanly carries no flicker failure.
        fw, fh = frame_flicker.W, frame_flicker.H
        _write(iter(frame_flicker._film(stale_from=31).astype(float)), t / "stale.mp4", fw, fh, 30)
        _write(iter(frame_flicker._film().astype(float)), t / "clean.mp4", fw, fh, 30)
        rs = check(t / "stale.mp4", "film", sheet=False, record=False)
        rc = check(t / "clean.mp4", "film", sheet=False, record=False)
        results.append((rs["verdict"] == "fail" and any(x.startswith("flicker:") for x in rs["failures"])
                        and not any(x.startswith("flicker:") for x in rc["failures"])
                        and not any(x.startswith("flicker:") for x in rg["failures"]),
                        f"a stale caption on every other frame fails on flicker ({rs['flicker'].get('hits')} hits), "
                        f"the clean film and the coded film carry no flicker failure"))
        results.append((sound_check.MOTION_VERSION == VERSION,
                        f"the upload gate asks for this version of the verdict ({VERSION})"))
        # 6. The verdict lands in <video>.checks.json with the video's hash.
        check(t / "film.mp4", "film", sheet=False, record=True)
        side = json.loads(Path(str(t / "film.mp4") + ".checks.json").read_text())
        results.append((side.get("sha256") == sound_check.sha256(t / "film.mp4")
                        and side["motion_check"]["verdict"] == "pass",
                        "the verdict is recorded beside the video with its SHA-256"))
    for ok, line in results:
        print(f"  {'ok' if ok else 'FAIL'}   {line}")
    good = all(ok for ok, _ in results)
    print("motion_check self-test: " + ("passed" if good else "FAILED"))
    return 0 if good else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video", nargs="?", type=Path)
    ap.add_argument("--kind", choices=["auto", "film", "slides"], default="auto")
    ap.add_argument("--sheet", type=Path, help="contact sheet path (default <video>.sheet.jpg)")
    ap.add_argument("--no-record", action="store_true", help="do not write <video>.checks.json")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args(argv)
    if a.self_test:
        return self_test()
    if not a.video:
        ap.error("a video is required")
    try:
        report = check(a.video, a.kind, a.sheet, record=not a.no_record)
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        print(json.dumps({"check": "motion_check", "file": str(a.video), "verdict": "fail",
                          "failures": [f"could not read the video: {exc}"]}, indent=1))
        return 2
    print(json.dumps(report, indent=1))
    return 0 if report["verdict"] == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
