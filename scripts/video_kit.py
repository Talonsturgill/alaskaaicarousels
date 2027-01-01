#!/usr/bin/env python3
"""video_kit.py: make an Alaska video from a scene plan with the coded video kit (owner, December 8th,
2026: "create the library and then use code to make videos from the library").

The kit (video-kit/ in this repository) is a Remotion composition, PlanFilm, that reads one
scene_plan.json (PLAYBOOK section 5) and renders every shot from rigged cast, acting props, sets
with real depth and a camera with coverage angles. This script is its driver:

  install  copy the kit into an engine clone (src/kit plus its own entry, src/kit-index.ts), so the
           engine's own Root and episodes stay untouched
  prep     voice timing from the cached Gemini takes: each narration line's words aligned to the take,
           a mouth shape (viseme) and a loudness digit per frame, merged with the plan and the kit
           bindings into one film.json the composition reads; refuses a plan the kit can't render
  still    render chosen frames to PNG, to look before the clip is rendered
  render   render the silent film
  voice    lay the voice and the music under the film with scripts/deck_reel.py --film at the plan's
           own line starts, which also runs motion_check and sound_check and writes <video>.reel.json

Nothing here calls a paid service. prep reads takes from reel_voice's cache and stops with
VoiceUnavailable (exit 3) when a take is missing and no key is set.

Self-test (no browser, no network): python3 scripts/video_kit.py --self-test
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
KIT = REPO / "video-kit"
FPS = 30
NO_VOICE_EXIT = 3
LINE_END_TOL = 0.15   # wider than scene_plan.TOL (0.10), so a plan that validates never fails prep's end_s check
sys.path.insert(0, str(REPO / "scripts"))

# ------------------------------------------------------------------ audio analysis


def read_wav(path: Path) -> tuple[list[float], int]:
    """mono samples in -1..1 and the sample rate (16 bit PCM, any channel count)"""
    import numpy as np
    with wave.open(str(path), "rb") as w:
        n, ch, sw, sr = w.getnframes(), w.getnchannels(), w.getsampwidth(), w.getframerate()
        raw = w.readframes(n)
    if sw != 2:
        raise SystemExit(f"video_kit: {path} is {8 * sw} bit, the kit reads 16 bit takes")
    a = np.frombuffer(raw, dtype="<i2").astype("float32") / 32768.0
    if ch > 1:
        a = a.reshape(-1, ch).mean(axis=1)
    return a, sr


def frame_features(samples, sr: int, fps: int = FPS) -> list[dict]:
    """per video frame: rms, zero crossing rate and spectral centroid (Hz) of the voice"""
    import numpy as np
    hop = sr / fps
    n = int(math.ceil(len(samples) / hop))
    out = []
    for i in range(n):
        a = samples[int(i * hop): int((i + 1) * hop)]
        if len(a) < 8:
            out.append({"rms": 0.0, "zcr": 0.0, "cent": 0.0})
            continue
        rms = float(np.sqrt(np.mean(a * a)))
        zcr = float(np.mean(np.abs(np.diff(np.signbit(a).astype("int8")))))
        spec = np.abs(np.fft.rfft(a * np.hanning(len(a))))
        freqs = np.fft.rfftfreq(len(a), 1.0 / sr)
        cent = float((spec * freqs).sum() / (spec.sum() + 1e-9))
        out.append({"rms": rms, "zcr": zcr, "cent": cent})
    return out


def voiced_mask(feats: list[dict]) -> list[bool]:
    """a frame is voiced when its level is above a floor set from the take's own loud frames"""
    levels = sorted(f["rms"] for f in feats)
    if not levels:
        return []
    loud = levels[int(len(levels) * 0.9)] if len(levels) > 10 else levels[-1]
    floor = max(0.006, loud * 0.1)
    m = [f["rms"] > floor for f in feats]
    # fill one and two frame drops inside speech (plosive closures, not pauses)
    for i in range(1, len(m) - 1):
        if not m[i] and m[i - 1] and (m[i + 1] or (i + 2 < len(m) and m[i + 2])):
            m[i] = True
    return m


def pauses(mask: list[bool], min_frames: int = 4) -> list[tuple[int, int]]:
    """runs of silence at least min_frames long, as (first, last+1) frame pairs, inside the take"""
    out, i = [], 0
    while i < len(mask):
        if not mask[i]:
            j = i
            while j < len(mask) and not mask[j]:
                j += 1
            if j - i >= min_frames and i > 0 and j < len(mask):
                out.append((i, j))
            i = j
        else:
            i += 1
    return out


# ------------------------------------------------------------------ words


def syllables(word: str) -> float:
    """a rough syllable weight: vowel groups, letters said as letters, numbers said as words"""
    w = word.lower().strip(".,;:!?\"'()")
    if not w:
        return 0.0
    if re.fullmatch(r"[a-z]", w):
        return 1.2                      # "A", "I" read as letters
    if re.fullmatch(r"\d+", w):
        return 1.5 * len(w)
    groups = re.findall(r"[aeiouy]+", w)
    n = len(groups)
    if w.endswith("e") and n > 1 and not w.endswith(("le", "ee")):
        n -= 1
    if w.endswith(("ed",)) and n > 1 and not w.endswith(("ted", "ded")):
        n -= 1
    return max(1.0, float(n)) + 0.15 * max(0, len(w) - 6) / 3


BREAK_AFTER = re.compile(r"[.,;:!?]$")


def align(text: str, feats: list[dict], start_s: float, fps: int = FPS) -> list[dict]:
    """Words of a line on the film clock: [{"w", "s", "e"}]. Gemini returns no timestamps, so words
    are laid over the take's voiced frames in proportion to their syllables, with every comma and
    full stop in the text pinned to the nearest real pause in the audio. Accurate to a frame or two
    on clean TTS, which is the precision a gesture keyed to a word needs."""
    words = text.split()
    if not words:
        return []
    mask = voiced_mask(feats)
    first = next((i for i, v in enumerate(mask) if v), 0)
    last = len(mask) - next((i for i, v in enumerate(reversed(mask)) if v), 0)
    quiet = [p for p in pauses(mask) if first < p[0] < last]
    weights = [syllables(w) for w in words]
    total_w = sum(weights)
    # anchors: text breaks matched to pauses by their share of the line
    voiced_before = []
    acc = 0
    for i in range(len(mask)):
        voiced_before.append(acc)
        acc += 1 if mask[i] else 0
    total_voiced = max(1, acc)
    breaks = []
    cw = 0.0
    for i, w in enumerate(words[:-1]):
        cw += weights[i]
        if BREAK_AFTER.search(w):
            breaks.append((i, cw / total_w))
    anchors = {}                         # word index -> (end frame of word i, start frame of word i+1)
    used = set()
    for i, frac in sorted(breaks, key=lambda b: -1 if b[0] < 0 else b[0]):
        best, bd = None, 0.12
        for k, (a, b) in enumerate(quiet):
            if k in used:
                continue
            d = abs(voiced_before[a] / total_voiced - frac)
            if d < bd:
                best, bd = k, d
        if best is not None:
            used.add(best)
            anchors[i] = quiet[best]
    # chunks between anchors, words spread over voiced frames only
    out = []
    bounds = [(-1, first)] + sorted((i, ab[1]) for i, ab in anchors.items())
    ends = {i: ab[0] for i, ab in anchors.items()}
    for c, (after, f0) in enumerate(bounds):
        lo = after + 1
        hi = bounds[c + 1][0] if c + 1 < len(bounds) else len(words) - 1
        f1 = ends.get(hi, last) if c + 1 < len(bounds) else last
        idx = list(range(lo, hi + 1))
        frames = [f for f in range(f0, max(f0 + 1, f1)) if f < len(mask) and mask[f]] or list(range(f0, max(f0 + 1, f1)))
        wsum = sum(weights[i] for i in idx) or 1.0
        pos = 0.0
        for i in idx:
            a = frames[min(len(frames) - 1, int(round(pos / wsum * len(frames))))]
            pos += weights[i]
            b_i = min(len(frames) - 1, max(0, int(round(pos / wsum * len(frames))) - 1))
            b = frames[b_i] + 1
            out.append({"w": words[i], "s": round(start_s + a / fps, 3), "e": round(start_s + max(b, a + 1) / fps, 3)})
    out.sort(key=lambda x: x["s"])
    return out


# ------------------------------------------------------------------ visemes (Rhubarb shapes)

VOWEL_SHAPE = {"a": "D", "e": "C", "i": "B", "o": "E", "u": "F", "y": "B"}


def grapheme_shapes(word: str) -> list[str]:
    """the mouth shapes a word passes through, read off its spelling (phoneme-ish)"""
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return []
    if len(w) == 1:                                    # a letter said by name
        return {"a": ["C", "B"], "i": ["D", "B"], "o": ["E", "F"], "u": ["B", "F"]}.get(w, ["B", "C"])
    out = []
    i = 0
    while i < len(w):
        ch, two = w[i], w[i:i + 2]
        if two in ("oo", "ou", "ow", "wh"):
            out.append("F"); i += 2; continue
        if two in ("th",):
            out.append("B"); i += 2; continue
        if two in ("ee", "ea", "ie"):
            out.append("B"); i += 2; continue
        if ch in "mbp":
            out.append("A")
        elif ch in "fv":
            out.append("G")
        elif ch == "l":
            out.append("H")
        elif ch == "w":
            out.append("F")
        elif ch in VOWEL_SHAPE:
            out.append(VOWEL_SHAPE[ch])
        else:
            out.append("B")
        i += 1
    # collapse repeats
    col = [out[0]]
    for s in out[1:]:
        if s != col[-1]:
            col.append(s)
    return col


def visemes(words: list[dict], feats: list[dict], start_s: float, fps: int = FPS) -> str:
    """one shape per take frame: a word's spelled shapes spread over its frames, then the voice
    level decides how open each one gets (a quiet vowel narrows to C or B, a loud one opens to D),
    silence closes the mouth, and every M, B and P lands as a closed A on its own frame"""
    n = len(feats)
    track = ["X"] * n
    mask = voiced_mask(feats)
    levels = sorted(f["rms"] for f in feats if f["rms"] > 0)
    loud = levels[int(len(levels) * 0.9)] if levels else 1.0
    for wd in words:
        a = int(round((wd["s"] - start_s) * fps))
        b = max(a + 1, int(round((wd["e"] - start_s) * fps)))
        shapes = grapheme_shapes(wd["w"]) or ["B"]
        span = max(1, b - a)
        for k in range(span):
            f = a + k
            if f < 0 or f >= n:
                continue
            s = shapes[min(len(shapes) - 1, int(k / span * len(shapes)))]
            lv = feats[f]["rms"] / (loud + 1e-9)
            if s in ("C", "D"):
                s = "D" if lv > 0.75 else "C" if lv > 0.3 else "B"
            if s == "B" and lv > 0.85 and feats[f]["cent"] < 1800:
                s = "C"
            if not mask[f] and s not in ("A",):
                s = "B" if k < span - 1 else "X"
            track[f] = s
    return hold("".join(track), 2)


def hold(raw: str, min_hold: int = 2) -> str:
    """no mouth shape shorter than min_hold frames: a one frame shape takes its neighbour's, except
    a closed A (a lip closure must show or the M reads as a vowel)"""
    t = list(raw)
    i = 0
    while i < len(t):
        j = i
        while j < len(t) and t[j] == t[i]:
            j += 1
        if j - i < min_hold and t[i] != "A" and i > 0:
            for k in range(i, j):
                t[k] = t[i - 1]
        i = j
    return "".join(t)


def loudness_track(feats: list[dict]) -> str:
    levels = sorted(f["rms"] for f in feats if f["rms"] > 0)
    loud = levels[int(len(levels) * 0.95)] if levels else 1.0
    return "".join(str(min(9, int(f["rms"] / (loud + 1e-9) * 9))) for f in feats)


# ------------------------------------------------------------------ plan


def plan_lines(plan: dict) -> list[dict]:
    return [l for b in plan.get("beats") or [] for l in b.get("lines") or []]


def plan_problems(plan: dict, kit: dict) -> list[str]:
    """what the composition would refuse, checked before a render starts: shots tile the film from
    frame 0, each names a scene and has its action's peak inside it, the shot carries purpose and
    camera.angle, and no binding keys anything to a timer"""
    out = []
    shots = []
    for l in plan_lines(plan):
        for s in l.get("shots") or []:
            shots.append(s)
            if not str(s.get("purpose") or "").strip():
                out.append(f"shot {s.get('shot_id')} has no purpose")
            if not str((s.get("camera") or {}).get("angle") or "").strip():
                out.append(f"shot {s.get('shot_id')} has no camera.angle")
            bind = {**(kit.get("shots") or {}).get(s.get("shot_id"), {}), **(s.get("kit") or {})}
            scene = bind.get("scene") or next(iter(kit.get("scenes") or {}), "")
            if not bind.get("component") and scene not in (kit.get("scenes") or {}):
                out.append(f"shot {s.get('shot_id')} names no scene the kit knows")
            pk = (s.get("action") or {}).get("peak_s")
            st, du = float(s.get("start_s", 0)), float(s.get("duration_s", 0))
            if pk is None or not (st <= float(pk) < st + du):
                out.append(f"shot {s.get('shot_id')} has its action peak outside the shot")
    shots.sort(key=lambda s: float(s.get("start_s", 0)))
    if shots and round(float(shots[0].get("start_s", 0)) * FPS) != 0:
        out.append("the first shot does not start at frame 0")
    for a, b in zip(shots, shots[1:]):
        fa = round((float(a["start_s"]) + float(a["duration_s"])) * FPS)
        fb = round(float(b["start_s"]) * FPS)
        if fa != fb:
            out.append(f"shots {a['shot_id']} and {b['shot_id']} leave {fb - fa} frames between them")
    out += timer_problems(kit)
    # a map pin names its place in assets/geo/ak-gazetteer.json and takes GNIS lon and lat from it
    # (owner, December 9th, 2026: maps must be geographically correct)
    import geo_check
    out += geo_check.kit_problems(kit, resolve=True)
    return out


TIMER_KEYS = re.compile(r"^(then_at|at_fraction|fraction|delay|stagger|at_frame|frac)$")


def timer_problems(kit, path: str = "kit") -> list[str]:
    out = []
    if isinstance(kit, list):
        for i, x in enumerate(kit):
            out += timer_problems(x, f"{path}[{i}]")
    elif isinstance(kit, dict):
        for k, v in kit.items():
            if TIMER_KEYS.match(k):
                out.append(f"{path}.{k}: key it to a word or a second, never a fraction of a shot or a frame count")
            out += timer_problems(v, f"{path}.{k}")
    return out


def event_words(kit: dict) -> list[tuple[str, str, int, bool]]:
    """every (line, word, occurrence, occurrence given) the bindings key an event to"""
    out = []

    def walk(v):
        if isinstance(v, dict):
            if "line" in v and "word" in v:
                out.append((v["line"], v["word"], int(v.get("occurrence") or 1), "occurrence" in v))
            for x in v.values():
                walk(x)
        elif isinstance(v, list):
            for x in v:
                walk(x)
    walk(kit)
    return out


def bare(w: str) -> str:
    return re.sub(r"[^a-z0-9']", "", w.lower())


def word_at(timing: dict, line: str, word: str, occ: int = 1) -> float | None:
    lt = next((x for x in timing["lines"] if x["line_id"] == line), None)
    if not lt:
        return None
    want = [bare(x) for x in word.split() if bare(x)]
    seen = 0
    for i in range(len(lt["words"]) - len(want) + 1):
        if all(bare(lt["words"][i + j]["w"]) == want[j] for j in range(len(want))):
            seen += 1
            if seen == occ:
                return lt["words"][i]["s"]
    return None


def line_end_problems(pl: dict, start: float, seconds: float) -> list[str]:
    """[] when the take, laid at the line's start, ends by the plan's end_s (within LINE_END_TOL)."""
    if start + seconds > float(pl.get("end_s", start + seconds)) + LINE_END_TOL:
        return [f"line {pl.get('line_id')} runs {seconds}s from {start}s, past its end_s {pl.get('end_s')}"]
    return []


def prep(plan_path: Path, kit_path: Path | None, copy: Path, out: Path) -> dict:
    import reel_voice
    plan = json.loads(plan_path.read_text())
    kit = json.loads(kit_path.read_text()) if kit_path else plan.get("kit") or {}
    narration = copy.parent / "narration.json"
    if not narration.is_file():
        raise SystemExit(f"video_kit: write {narration} first, one line per plan line")
    lines = plan_lines(plan)
    n = len(json.loads(narration.read_text()).get("lines") or [])
    if n != len(lines):
        raise SystemExit(f"video_kit: narration.json has {n} lines, the plan has {len(lines)}")
    vplan = reel_voice.load(copy, None, n)
    try:
        takes = reel_voice.voice_all(vplan)
    except reel_voice.BudgetSpent as e:
        print(f"video_kit: GEMINI BUDGET SPENT ({e}). Put narration.json back to the locked lines (cached, free); "
              "ladder event budget_spent.", file=sys.stderr)
        raise SystemExit(reel_voice.BUDGET_EXIT)
    except reel_voice.VoiceUnavailable as e:
        print(f"video_kit: NO VOICE ({e}). Nothing to time the film to.", file=sys.stderr)
        raise SystemExit(NO_VOICE_EXIT)
    timing = {"lines": []}
    total_f = int(round(float(plan.get("length_s", 0)) * FPS))
    vis = ["X"] * total_f
    loud = ["0"] * total_f
    problems = []
    for pl, tk, said in zip(lines, takes, vplan["lines"]):
        if not tk.get("path"):
            timing["lines"].append({"line_id": pl["line_id"], "start_s": pl["start_s"], "end_s": pl["start_s"], "words": []})
            continue
        if bare(" ".join(pl["text"].split())) != bare(" ".join(said.split())):
            problems.append(f"line {pl['line_id']}: the plan's text and narration.json differ")
        samples, sr = read_wav(Path(tk["path"]))
        feats = frame_features(samples, sr)
        st = float(pl["start_s"])
        words = align(pl["text"], feats, st)
        timing["lines"].append({"line_id": pl["line_id"], "start_s": st, "end_s": round(st + tk["seconds"], 3), "words": words})
        f0 = int(round(st * FPS))
        v = visemes(words, feats, st)
        lt = loudness_track(feats)
        for k in range(len(v)):
            if 0 <= f0 + k < total_f:
                vis[f0 + k] = v[k]
                loud[f0 + k] = lt[k]
        # The plan's end_s is the last word's end, which scene_plan.validate holds to within TOL of the
        # take (start plus its seconds); the breath between lines is the voice's gap, not part of end_s.
        # Asking for end_s plus 0.3s here contradicted validate on every line (December 10th, 2026).
        problems += line_end_problems(pl, st, tk["seconds"])
    problems += plan_problems(plan, kit)
    for line, word, occ, given in event_words(kit):
        if word_at(timing, line, word, occ) is None:
            problems.append(f"an event is keyed to \"{word}\" in line {line}, which the voice never says")
        elif not given and word_at(timing, line, word, 2) is not None:
            problems.append(f"\"{word}\" is said more than once in line {line}: give the event an occurrence")
    film = {"plan": plan, "kit": kit, "timing": timing,
            "visemes": {"fps": FPS, "start_frame": 0, "track": "".join(vis)},
            "loudness": {"start_frame": 0, "track": "".join(loud)},
            "starts": [float(l["start_s"]) for l in lines]}
    if problems:
        raise SystemExit("video_kit: the plan can't render yet\n  " + "\n  ".join(problems))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(film))
    return film


# ------------------------------------------------------------------ engine


ENTRY = "import {registerRoot} from 'remotion';\nimport {KitRoot} from './kit/KitRoot';\n\nregisterRoot(KitRoot);\n"


def install(engine: Path, custom: Path | None = None) -> Path:
    """copy video-kit/src into <engine>/src/kit and write src/kit-index.ts. Never touches Root.tsx.
    A custom shot component directory (escape hatch) is copied to src/kit/custom."""
    src = engine / "src"
    if not (src / "lib" / "lighting.tsx").is_file():
        raise SystemExit(f"video_kit: {engine} is not the video-engine (no src/lib/lighting.tsx)")
    dst = src / "kit"
    # Every edition's custom shot files survive a reinstall: three producers share one engine on a
    # velocity night, and a wipe of src/kit deleted the others' scenes (December 10th, 2026).
    keep = {}
    if (dst / "custom").is_dir():
        keep = {f.name: f.read_bytes() for f in (dst / "custom").iterdir()
                if f.is_file() and f.name != "index.ts" and not (KIT / "src" / "custom" / f.name).exists()}
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(KIT / "src", dst)
    for name, data in keep.items():
        (dst / "custom" / name).write_bytes(data)
    if custom:
        for f in custom.glob("*.ts"):
            if f.name != "index.ts":
                shutil.copy2(f, dst / "custom" / f.name)
        for f in custom.glob("*.tsx"):
            shutil.copy2(f, dst / "custom" / f.name)
    (dst / "custom" / "index.ts").write_text(custom_index(dst / "custom"))
    (src / "kit-index.ts").write_text(ENTRY)
    return dst


def custom_index(d: Path) -> str:
    names = sorted(p.stem for p in d.glob("*.tsx"))
    lines = ["// written by scripts/video_kit.py install: the escape hatch's registry", "import type React from 'react';"]
    lines += [f"import {{default as C{i}}} from './{n}';" for i, n in enumerate(names)]
    lines.append("export const CUSTOM: Record<string, React.FC<any>> = {" + ", ".join(f"'{n}': C{i}" for i, n in enumerate(names)) + "};")
    return "\n".join(lines) + "\n"


def browser_env() -> dict:
    env = dict(os.environ)
    if not env.get("REMOTION_BROWSER_EXECUTABLE"):
        for c in sorted(Path("/home/user/eng-browser").glob("**/chrome-headless-shell"), reverse=True) if Path("/home/user/eng-browser").is_dir() else []:
            if c.is_file():
                env["REMOTION_BROWSER_EXECUTABLE"] = str(c)
                break
    return env


def remotion(engine: Path, args: list[str]) -> None:
    subprocess.run(["npx", "remotion", *args], cwd=engine, env=browser_env(), check=True)


def stills_index(out_dir: Path, film: Path | dict | None = None) -> Path:
    """Write <out_dir>/index.json: every full-size still in the folder by absolute path, with its frame,
    its second, its pixel size and the words under it.

    The room's reviewers and the judge hold Read and Write and nothing else, so they can't list a folder.
    Handed a stills directory they fell back to the contact sheet, whose cells are 240 px wide, and scored
    type sizes (T4, T5) from those (No.138, December 15th, 2026). One named file lists the frames, so a
    brief carries one path and every size is read off a full frame."""
    out_dir = Path(out_dir)
    data = film if isinstance(film, dict) else (json.loads(Path(film).read_text()) if film else {})
    fps = int((data.get("visemes") or {}).get("fps") or (data.get("plan") or {}).get("fps") or FPS)
    lines = (data.get("timing") or {}).get("lines") or []
    frames = []
    for p in sorted(out_dir.glob("f*.png")):
        if not p.stem[1:].isdigit():
            continue
        n = int(p.stem[1:])
        t = round(n / fps, 3)
        with p.open("rb") as fh:
            head = fh.read(24)
        row = {"frame": n, "t_s": t, "file": str(p.resolve())}
        if len(head) == 24 and head[:8] == b"\x89PNG\r\n\x1a\n":
            row["width"], row["height"] = int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")
        for ln in lines:
            if float(ln.get("start_s", 0)) <= t <= float(ln.get("end_s", 0)):
                row["line_id"] = ln.get("line_id")
                near = [w for w in ln.get("words") or [] if w["s"] - 0.6 <= t <= w["e"] + 0.6]
                row["words"] = " ".join(w["w"] for w in near)
                break
        frames.append(row)
    index = out_dir / "index.json"
    index.write_text(json.dumps({
        "note": "Full-size frames. Open `file` to judge type size, edges and detail; a contact sheet cell is "
                "a thumbnail and is never evidence of a pixel size.",
        "dir": str(out_dir.resolve()), "fps": fps, "count": len(frames), "frames": frames}, indent=1) + "\n")
    return index


def still(engine: Path, film: Path, frames: list[int], out_dir: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    got = []
    for f in frames:
        p = out_dir / f"f{f:04d}.png"
        remotion(engine, ["still", "src/kit-index.ts", "PlanFilm", str(p.resolve()), f"--frame={f}", f"--props={film.resolve()}"])
        got.append(p)
    stills_index(out_dir, film)
    return got


# One worker (December 31st, 2026): a two-worker render of velocity-1 left every other frame from 935 on
# holding the last caption card, and sound_check and motion_check passed it until frame_flicker went in.
RENDER_WORKERS = 1


def render(engine: Path, film: Path, out: Path, concurrency: int = RENDER_WORKERS) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    remotion(engine, ["render", "src/kit-index.ts", "PlanFilm", str(out.resolve()), f"--props={film.resolve()}",
                      "--codec=h264", "--crf=18", f"--concurrency={concurrency}", "--muted"])
    return out


def voice(film: Path, silent: Path, copy: Path, out: Path, lane: str, edition: str, no_log: bool, square: Path | None,
          voice_only: Path | None = None, square_window: str | None = None) -> int:
    data = json.loads(film.read_text())
    starts = ",".join(f"{s:.3f}" for s in data["starts"])
    cmd = [sys.executable, str(REPO / "scripts" / "deck_reel.py"), "--film", str(silent), "--starts", starts,
           "--copy", str(copy), "--out", str(out), "--lane", lane, "--edition", edition]
    import sfx_kit
    events = sfx_kit.events_from_plan(data.get("plan") or {})
    if events:
        fx = Path(str(out) + ".sfx.json")
        fx.write_text(json.dumps(events, indent=1))
        cmd += ["--sfx", str(fx)]
    if no_log:
        cmd.append("--no-log")
    music_ = (data.get("plan") or {}).get("music") or {}
    if music_.get("skip_s") is not None:
        # The mix plays the exact cut the plan was timed to: the drop on the story's line.
        cmd += ["--music-skip", f"{float(music_['skip_s']):.3f}"]
        if music_.get("fade_s") is not None:        # a fade of 0 is no fade, never the default (2026-12-28)
            cmd += ["--music-fade", f"{float(music_['fade_s']):.3f}"]
    if square:
        cmd += ["--square-out", str(square)]
        if square_window:
            cmd += ["--square-window", square_window]
    if voice_only:
        # The Pinterest cut in the same mix (2026-12-27), so no second --film run logs a music play.
        cmd += ["--voice-only-out", str(voice_only)]
    return subprocess.run(cmd).returncode


def music(plan_path: Path, edition: str, lane: str, voice: list[Path] | None, no_log: bool) -> dict:
    """Pick the post's track now (recorded in the music log, so the final mix keeps it), write its
    BPM, beats, downbeats and real ending into plan.music, and with --voice snap the cuts onto the
    beats (scene_plan.snap). Run it after the plan is written and before the animatic."""
    import scene_plan
    plan = json.loads(plan_path.read_text())
    length = float(plan.get("length_s") or 0)
    if length <= 0:
        raise SystemExit("video_kit: the plan has no length_s")
    base = [sys.executable, str(REPO / "scripts" / "deck_reel.py"), "--music-plan", f"{length:.3f}",
            "--edition", edition, "--lane", lane]
    cmd = base + (["--no-log"] if no_log else [])
    keyed = plan.get("hook_answered_at_s") is not None
    if keyed:
        cmd += ["--key-at", f"{float(plan['hook_answered_at_s']):.3f}"]   # the track's drop lands on the answer

    def pick(c: list[str]) -> dict:
        r = subprocess.run(c, capture_output=True, text=True)
        if r.returncode:
            raise SystemExit(f"video_kit: the music pick failed: {r.stderr.strip()[-400:]}")
        return json.loads(r.stdout.strip().splitlines()[-1])
    m = pick(cmd)
    if keyed and not m.get("real_ending"):
        # A9 is hard: the last 2 s hold the track's real ending. Keying the drop on the answer made
        # velocity-2 and velocity-3 fade a sustained section on December 31st, 2026 when the real
        # ending fit the length. So when it fits, the real ending wins over the keyed drop. The second
        # pick reads the same logged track and writes nothing (queue item 2026-12-17).
        free = pick(base + ["--no-log"])
        if free.get("real_ending") and free.get("track_id") == m.get("track_id"):
            m = free
    music_ = dict(plan.get("music") or {})
    if music_.get("track_id") != m["track_id"]:
        music_.pop("credit", None)        # a hand-written credit belongs to the old track
    # The title follows every pick (2026-12-28 weekly pass: it stayed stale after a swap).
    if m.get("title"):
        music_["title"] = m["title"]
    else:
        music_.pop("title", None)
    music_.update(track_id=m["track_id"], in_at_frame=0, bpm=m["bpm"] or 0, skip_s=m["skip_s"],
                  fade_s=m.get("fade_s"), drop_at_s=m.get("drop_at_s"),
                  real_ending=bool(m["real_ending"]), beats=m["beats"], downbeats=m["downbeats"],
                  ending=("The track's real ending lands on the last frame." if m["real_ending"]
                          else "The bed plays to the last frame (the track is too short for its real ending)."))
    music_.setdefault("edits_on_downbeats", False)
    plan["music"] = music_
    report = {"track_id": m["track_id"], "bpm": m["bpm"], "beats": len(m["beats"]), "real_ending": m["real_ending"]}
    if voice:
        timing = scene_plan.load_voice([str(v) for v in voice])
        plan, snapped = scene_plan.snap(plan, timing)
        report.update(snapped)
    plan_path.write_text(json.dumps(plan, indent=1) + "\n")
    return report


# ------------------------------------------------------------------ self-test


def synth_take(path: Path, words: list[tuple[float, float]], seconds: float, sr: int = 24000) -> None:
    """a fake take: a vowel-ish tone for each (start, end) and silence between"""
    import numpy as np
    t = np.arange(int(seconds * sr)) / sr
    a = np.zeros_like(t)
    for s, e in words:
        m = (t >= s) & (t < e)
        env = np.sin(np.pi * (t[m] - s) / max(1e-3, e - s))
        a[m] = 0.4 * env * (np.sin(2 * np.pi * 180 * t[m]) + 0.5 * np.sin(2 * np.pi * 720 * t[m]))
    pcm = (np.clip(a, -1, 1) * 32767).astype("<i2").tobytes()
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm)


def selftest() -> int:
    results = []

    def ok(cond, msg):
        results.append((bool(cond), msg))

    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        # two clauses with a real pause between them, so the comma must land in the pause
        wav = d / "take.wav"
        synth_take(wav, [(0.0, 0.5), (0.55, 1.1), (1.15, 1.6), (2.2, 2.7), (2.75, 3.3)], 3.4)
        s, sr = read_wav(wav)
        feats = frame_features(s, sr)
        ok(len(feats) == int(math.ceil(3.4 * FPS)), f"one feature row per video frame ({len(feats)})")
        words = align("One two three, four five.", feats, 1.0)
        ok([w["w"] for w in words] == ["One", "two", "three,", "four", "five."], "align keeps every word in order")
        four = next(w for w in words if w["w"] == "four")
        ok(abs(four["s"] - 3.2) <= 0.1, f"the word after the comma starts after the pause ({four['s']}s, voice at 3.2s)")
        ok(all(a["e"] <= b["s"] + 0.04 for a, b in zip(words, words[1:])), "aligned words don't overlap")
        ok(words[0]["s"] >= 1.0 and words[-1]["e"] <= 1.0 + 3.4 + 0.05, "aligned words sit on the film clock inside the take")
        track = visemes(words, feats, 1.0)
        ok(len(track) == len(feats) and set(track) <= set("XABCDEFGH"), "one Rhubarb shape per frame")
        runs = re.findall(r"((.)\2*)", track)
        ok(all(len(r[0]) >= 2 or r[1] == "A" for r in runs[1:-1]), "no mouth shape holds a single frame (A excepted)")
        ok("X" in track[int(1.7 * FPS):int(2.1 * FPS)] and track[int(0.3 * FPS)] != "X", "the mouth closes in the pause and opens on the words")
        ok(grapheme_shapes("Fifteen")[0] == "G" and "A" in grapheme_shapes("map"), "F starts on teeth on lip, M B P close the lips")
        ok(hold("XXBXXCCDD") == "XXXXXCCDD", "a one frame shape takes its neighbour's")
        ok(loudness_track(feats).isdigit(), "loudness is one digit per frame")
        # plan checks
        plan = {"length_s": 4.0, "beats": [{"lines": [{"line_id": "l1", "text": "One two.", "start_s": 0.2, "end_s": 3.9, "shots": [
            {"shot_id": "a", "start_s": 0.0, "duration_s": 2.0, "purpose": "hook", "camera": {"angle": "front", "move": "push"}, "action": {"peak_s": 0.5}},
            {"shot_id": "b", "start_s": 2.0, "duration_s": 2.0, "purpose": "proof", "camera": {"angle": "reverse", "move": "hold"}, "action": {"peak_s": 2.4}}]}]}]}
        kit = {"scenes": {"office": {"set": "office", "actors": [], "props": [], "events": []}}}
        ok(plan_problems(plan, kit) == [], "a tiled plan with purposes, angles and peaks passes")
        import scene_plan
        tm = scene_plan.lock_voice(scene_plan.TEST_NARRATION, scene_plan.TEST_TAKES)
        agree = all(not line_end_problems({"line_id": f"l{n}", "end_s": ln["end_s"] + dt}, ln["start_s"], ln["seconds"])
                    for n, ln in enumerate(tm["lines"]) for dt in (-scene_plan.TOL, 0.0, scene_plan.TOL))
        ok(agree and LINE_END_TOL > scene_plan.TOL and line_end_problems({"line_id": "l1", "end_s": 1.0}, 0.2, 1.5),
           "prep's end_s check agrees with scene_plan validate (any end_s validate takes, prep takes) and still "
           "refuses a take that runs past its line")
        bad = json.loads(json.dumps(plan))
        bad["beats"][0]["lines"][0]["shots"][1]["start_s"] = 2.2
        bad["beats"][0]["lines"][0]["shots"][0]["purpose"] = ""
        bad["beats"][0]["lines"][0]["shots"][1]["action"]["peak_s"] = 3.95 + 0.4
        got = plan_problems(bad, kit)
        ok(any("leave" in p for p in got) and any("purpose" in p for p in got) and any("peak" in p for p in got),
           "a hole between shots, a missing purpose and a peak outside its shot are refused")
        mkit = {"scenes": {"office": {"set": "office", "actors": [], "props": [{"id": "m", "type": "map", "x": 0, "y": 0}],
                                      "events": [{"prop": "m", "act": "pin", "at": {"s": 1}, "args": {"place": "Nikiski"}}]}}}
        ok(plan_problems(plan, mkit) == [] and mkit["scenes"]["office"]["events"][0]["args"]["lat"] == 60.6902778,
           "a map pin named Nikiski takes its GNIS lon and lat (60.69 N, east shore of Cook Inlet)")
        mkit["scenes"]["office"]["events"][0]["args"] = {"place": "Nikiski", "lon": -151.8, "lat": 60.7}
        ok(any("Nikiski" in p for p in plan_problems(plan, mkit)), "a map pin typed on the west shore is refused")
        ok(timer_problems({"scenes": {"x": {"events": [{"prop": "n", "act": "slide", "at_fraction": 0.5}]}}}),
           "a binding keyed to a fraction of a shot is refused")
        t = {"lines": [{"line_id": "l1", "words": [{"w": "One", "s": 0.2}, {"w": "of", "s": 0.4}, {"w": "them", "s": 0.5}, {"w": "One.", "s": 0.9}]}]}
        ok(word_at(t, "l1", "one", 2) == 0.9 and word_at(t, "l1", "of them") == 0.4 and word_at(t, "l1", "nine") is None,
           "word lookup by occurrence and by phrase, None for a word never said")
        # install into a fake engine
        eng = d / "engine"
        (eng / "src" / "lib").mkdir(parents=True)
        (eng / "src" / "lib" / "lighting.tsx").write_text("export const INK = '#101423';\n")
        (eng / "src" / "Root.tsx").write_text("// engine root\n")
        install(eng)
        ok((eng / "src" / "kit" / "PlanFilm.tsx").is_file() and (eng / "src" / "kit-index.ts").read_text() == ENTRY
           and (eng / "src" / "Root.tsx").read_text() == "// engine root\n", "install copies the kit beside the engine and leaves Root.tsx alone")
        ok("CUSTOM" in (eng / "src" / "kit" / "custom" / "index.ts").read_text(), "install writes the custom shot registry")
    # the TypeScript half: plan normalising, timing math, rig tables, camera, no-slideshow guards
    node = shutil.which("node")
    if node:
        r = subprocess.run([node, "--experimental-strip-types", "--no-warnings", "--import", str(KIT / "test" / "register.mjs"),
                            str(KIT / "test" / "selftest.mjs")], capture_output=True, text=True)
        sys.stdout.write(r.stdout)
        if r.returncode:
            sys.stdout.write(r.stderr)
        ok(r.returncode == 0, "video-kit/test/selftest.mjs passes")
    else:
        ok(False, "node is on the PATH (the kit's TypeScript self-test needs Node 22.6 or later)")
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        png = b"\x89PNG\r\n\x1a\n" + (13).to_bytes(4, "big") + b"IHDR" + (1080).to_bytes(4, "big") + (1920).to_bytes(4, "big")
        for n in (0, 75, 300):
            (d / f"f{n:04d}.png").write_bytes(png)
        (d / "fnotes.png").write_bytes(png)
        fake = {"visemes": {"fps": 30}, "timing": {"lines": [
            {"line_id": "l1", "start_s": 0.1, "end_s": 4.0, "words": [{"w": "Six", "s": 2.3, "e": 2.6}, {"w": "thousand", "s": 2.6, "e": 3.0},
                                                                    {"w": "late", "s": 3.7, "e": 4.0}]}]}}
        ix = json.loads(stills_index(d, fake).read_text())
        rows = {r["frame"]: r for r in ix["frames"]}
        ok(ix["count"] == 3 and sorted(rows) == [0, 75, 300], "the stills index lists every fNNNN.png and nothing else")
        ok(all(Path(r["file"]).is_absolute() and Path(r["file"]).is_file() for r in rows.values()),
           "each still is named by an absolute path a reviewer can open without listing the folder")
        ok(rows[75]["t_s"] == 2.5 and (rows[75]["width"], rows[75]["height"]) == (1080, 1920),
           "a still carries its second and its full pixel size")
        ok(rows[75].get("line_id") == "l1" and rows[75]["words"] == "Six thousand" and "line_id" not in rows[300],
           "a still carries the words under it, and none when the voice is silent")
        (d / "f0900.png").write_bytes(png)
        ok(json.loads(stills_index(d).read_text())["count"] == 4, "the index is rebuilt for a folder with no film.json")
        # music (2026-12-28 weekly pass): the title follows a swap, a stale credit goes, fade 0 reaches the mix
        pl = d / "scene_plan.json"
        pl.write_text(json.dumps({"length_s": 30, "music": {"track_id": "old", "title": "Old Song", "credit": "Old Song by X",
                                                         "fade_s": 0, "skip_s": 1.0}}))
        real_run, seen = subprocess.run, []

        class _R:
            returncode, stderr = 0, ""
            stdout = json.dumps({"track_id": "new", "title": "New Song", "bpm": 100, "skip_s": 2.0, "fade_s": 0,
                                 "drop_at_s": None, "real_ending": False, "beats": [], "downbeats": []})
        subprocess.run = lambda cmd, **k: seen.append(cmd) or _R()
        try:
            music(pl, "2026-12-27", "deck", None, True)
            got = json.loads(pl.read_text())["music"]
            (d / "film.json").write_text(json.dumps({"starts": [0.5], "plan": json.loads(pl.read_text())}))
            voice(d / "film.json", d / "s.mp4", d / "copy.json", d / "o.mp4", "deck", "2026-12-27", True, d / "sq.mp4",
                  None, "120:1180")
        finally:
            subprocess.run = real_run
        ok(got["title"] == "New Song" and "credit" not in got and got["track_id"] == "new",
           "music rewrites music.title on every pick and drops a credit written for the old track")
        # music ending (December 31st, 2026): a keyed drop that fades loses to a real ending that fits
        def fake_pick(real_when_free: bool, real_when_keyed: bool = False):
            calls = []

            class _P:
                returncode, stderr = 0, ""

            def run(cmd, **k):
                calls.append(cmd)
                keyed_ = "--key-at" in cmd
                r = _P()
                r.stdout = json.dumps({"track_id": "new", "title": "New Song", "bpm": 100, "beats": [], "downbeats": [],
                                       "skip_s": 50.0 if keyed_ else 136.0, "fade_s": 2.52 if keyed_ and not real_when_keyed else 0.12,
                                       "drop_at_s": 12.0 if keyed_ else None,
                                       "real_ending": real_when_keyed if keyed_ else real_when_free})
                return r
            return calls, run
        for free_real, keyed_real, want_skip, want_calls, why in (
                (True, False, 136.0, 2, "the real ending that fits wins over a keyed drop that fades"),
                (False, False, 50.0, 2, "with no real ending that fits, the keyed drop stays"),
                (True, True, 50.0, 1, "a keyed drop that lands the real ending is kept with one pick")):
            pk = d / "keyed.json"
            pk.write_text(json.dumps({"length_s": 35.6, "hook_answered_at_s": 12.0, "music": {}}))
            calls, fake = fake_pick(free_real, keyed_real)
            subprocess.run = fake
            try:
                music(pk, "2026-12-31-velocity-2", "velocity", None, False)
            finally:
                subprocess.run = real_run
            mu = json.loads(pk.read_text())["music"]
            ok(mu["skip_s"] == want_skip and len(calls) == want_calls and "--key-at" in calls[0]
               and (want_calls == 1 or ("--key-at" not in calls[1] and "--no-log" in calls[1])), f"music: {why}")
        import inspect
        ok(RENDER_WORKERS == 1 and inspect.signature(render).parameters["concurrency"].default == 1,
           "render uses one worker unless asked (a two-worker render flickered on December 31st, 2026)")
        vc = seen[-1]
        ok("--lane" in seen[0] and seen[0][seen[0].index("--lane") + 1] == "deck"
           and vc[vc.index("--music-fade") + 1] == "0.000" and vc[vc.index("--square-window") + 1] == "120:1180",
           "voice passes a music fade of 0 and the square window through to deck_reel")
        for sub_ in (["music", "--plan", str(pl), "--edition", "e"],
                     ["voice", "--film", "f", "--silent", "s", "--copy", "c", "--out", "o", "--edition", "e"]):
            r = real_run([sys.executable, str(Path(__file__).resolve()), *sub_], capture_output=True, text=True)
            ok(r.returncode == 2 and "--lane" in r.stderr, f"video_kit {sub_[0]} refuses to run with no --lane")
    bad = [m for good, m in results if not good]
    for good, m in results:
        print(("ok   " if good else "FAIL ") + m)
    print(f"video_kit self-test: {len(results) - len(bad)}/{len(results)} passed")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    p = sub.add_parser("install"); p.add_argument("--engine", type=Path, required=True); p.add_argument("--custom", type=Path)
    p = sub.add_parser("prep")
    p.add_argument("--plan", type=Path, required=True); p.add_argument("--kit", type=Path)
    p.add_argument("--copy", type=Path, required=True, help="copy.json, narration.json sits beside it")
    p.add_argument("--out", type=Path, required=True)
    p = sub.add_parser("timing"); p.add_argument("--film", type=Path, required=True)
    p = sub.add_parser("still")
    p.add_argument("--engine", type=Path, required=True); p.add_argument("--film", type=Path, required=True)
    p.add_argument("--frames", required=True, help="comma separated frame numbers"); p.add_argument("--out", type=Path, required=True)
    p = sub.add_parser("index", help="(re)write index.json for a folder of fNNNN.png stills, for the room's reviewers")
    p.add_argument("--dir", type=Path, required=True); p.add_argument("--film", type=Path)
    p = sub.add_parser("render")
    p.add_argument("--engine", type=Path, required=True); p.add_argument("--film", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True); p.add_argument("--concurrency", type=int, default=RENDER_WORKERS)
    p = sub.add_parser("voice")
    p.add_argument("--film", type=Path, required=True); p.add_argument("--silent", type=Path, required=True)
    p.add_argument("--copy", type=Path, required=True); p.add_argument("--out", type=Path, required=True)
    # --lane has no default (2026-12-28 weekly pass): a velocity default filed deck Reels' plays under velocity.
    p.add_argument("--lane", required=True, choices=["deck", "agency", "roundup", "velocity", "oneoff"]); p.add_argument("--edition", required=True)
    p.add_argument("--no-log", action="store_true", help="previews: reads the post's logged track, writes nothing")
    p.add_argument("--square-out", type=Path)
    p.add_argument("--square-window", metavar="Y:H", help="with --square-out: the film rows the square shows (default 70:1220)")
    p.add_argument("--voice-only-out", type=Path, help="also write the music-free Pinterest cut")
    p = sub.add_parser("music", help="pick and log the post's track, write its beat grid into the plan, snap cuts")
    p.add_argument("--plan", type=Path, required=True); p.add_argument("--edition", required=True)
    p.add_argument("--lane", required=True, choices=["deck", "agency", "roundup", "velocity", "oneoff"]); p.add_argument("--voice", type=Path, nargs="+")
    p.add_argument("--no-log", action="store_true", help="previews only: reads the post's logged track, writes nothing")
    a = ap.parse_args()
    if a.self_test:
        return selftest()
    if a.cmd == "install":
        print(install(a.engine, a.custom))
    elif a.cmd == "prep":
        f = prep(a.plan, a.kit, a.copy, a.out)
        print(json.dumps({"film": str(a.out), "frames": len(f["visemes"]["track"]), "starts": f["starts"]}))
    elif a.cmd == "timing":
        f = json.loads(a.film.read_text())
        for l in f["timing"]["lines"]:
            print(l["line_id"], " ".join(f"{w['w']}@{w['s']:.2f}" for w in l["words"]))
    elif a.cmd == "still":
        for p_ in still(a.engine, a.film, [int(x) for x in a.frames.split(",")], a.out):
            print(p_)
        print(a.out / "index.json")
    elif a.cmd == "index":
        print(stills_index(a.dir, a.film))
    elif a.cmd == "render":
        print(render(a.engine, a.film, a.out, a.concurrency))
    elif a.cmd == "music":
        print(json.dumps(music(a.plan, a.edition, a.lane, a.voice, a.no_log)))
    elif a.cmd == "voice":
        return voice(a.film, a.silent, a.copy, a.out, a.lane, a.edition, a.no_log, a.square_out, a.voice_only_out,
                     a.square_window)
    else:
        ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
