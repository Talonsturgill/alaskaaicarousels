#!/usr/bin/env python3
"""Listen to an Alaska video before it goes out, and refuse a bad mix.

WHY THIS EXISTS (owner, December 8th, 2026, about a Reel): "the music doesn't like really come in
until the end, and like the voice is clashing with the music... I need you to make it so that our
automations actually go through sound check... so that this can't happen" and "all I want is for
you to watch and listen to the video before it goes out and make sure it's good."

It decodes the video's sound at 48 kHz, K-weights it the way loudness meters do (ITU-R BS.1770),
reads integrated loudness and true peak from ffmpeg's ebur128 meter, and FAILS when:
- there is no sound at all
- the music is not there from the start: the first second measures under -30 LUFS (skipped for
  the music-free Pinterest cut, --voice-only)
- the finished file's integrated loudness is more than 1 LU off its target, or its true peak is above
  -1 dBTP (owner, December 18th, 2026: "I have to turn my phone down because it's just so fucking
  loud"; the old band ran -16 to -12, so one video could sit 4 dB hotter than the next). A narrated
  video (a voice stem, a reel.json voice map or the voice-only cut) targets -16 LUFS, the level for
  speech over music and the level the Texas Reels check holds, so both brands measure the same in the
  feed. A video with no narration targets -14
- any silence over 1.2 seconds (momentary loudness under -40 LUFS) before the final fade
- the music bed in the pauses of the last 20 percent (before the final fade) sits more than 6 dB
  over the bed in the pauses of the first 80 percent, the "music only comes in at the end" mix
- with the voice stem, the voice does not sit 21 to 26 dB over the music while it speaks, or the
  music comes back closer than 8 dB to the voice level in the pauses between lines (owner,
  December 18th, 2026: "The music is so loud... it's like over the voice"; the old floor of 9 dB
  passed mixes he heard as music over the narration; the Petersburg film of December 8th measured
  26 to 30 and buried the bed; the band moved from 15 to 24 up to 21 to 26 on December 19th, 2026)
- a narrated render (it has a <video>.reel.json with a voice map) has no voice stem: the stem comes
  from --voice or from <video>.voice.flac, which deck_reel.py writes beside every narrated render.
  Until December 18th, 2026 the upload check ran without a stem and never measured the voice
  against the music at all
- with narration.json (--narration) and a voice map, the speech runs under 1.3 or over 4.2 words
  a second, which means lines went missing or were cut

The voice map (where the voice speaks) comes from --voice when given, else from the "voiced" list
deck_reel.py writes in <video>.reel.json, else the bed is read from the quietest tenth of the mix.

It prints a JSON report and records its verdict in <video>.checks.json with the video's SHA-256,
next to scripts/motion_check.py's. The upload helper and the MCP publish guard read that file.

Calibration, December 8th, 2026. The velocity-2 recut of December 7th, the Reel the owner heard,
with its voice stem rebuilt from the cached takes, measures the bed 10.0 dB louder at the end and
the voice 26.5 dB over the music while it speaks. It fails both. The daily film and the deck Reel
of the same week pass.

Usage:
  python3 scripts/sound_check.py VIDEO [--voice stem.wav] [--narration narration.json] [--voice-only] [--no-record]
  python3 scripts/sound_check.py --staged URL VIDEO     (after both checks pass, for the MCP guard)
  python3 scripts/sound_check.py --self-test
Exit 0 pass, 1 fail.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np

VERSION = 3   # December 18th, 2026: narrated videos at -16 LUFS (v2 held every video at -14)
RATE = 48000
LUFS_TARGET = -14.0            # a video with no narration
NARRATED_LUFS_TARGET = -16.0   # speech over music, both brands
LUFS_BAND = 1.0
LUFS_LOW, LUFS_HIGH = LUFS_TARGET - LUFS_BAND, LUFS_TARGET + LUFS_BAND
MAX_TRUE_PEAK = -1.0
START_SECONDS = 1.0
START_MIN_LUFS = -30.0
SILENCE_LUFS = -40.0
MAX_SILENCE = 1.2
FADE_EXEMPT = 2.5          # the last seconds may fade to nothing
BED_SPLIT = 0.8
MAX_BED_JUMP = 6.0
VOICE_OVER_MUSIC = (21.0, 26.0)   # deck_reel.py aims for 23 (December 19th, 2026: 18 still read as
                                  # "the music is just as loud as the voice")
PAUSE_UNDER_VOICE_MIN = 8.0       # the music between the lines stays this far under the voice level
STEM_SUFFIX = ".voice.flac"
WORDS_PER_SECOND = (1.3, 4.2)
SIDECAR = ".checks.json"


# ------------------------------------------------------------------------------- shared sidecar

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def record(video: Path, name: str, report: dict) -> Path:
    """Write report under `name` in <video>.checks.json, starting fresh if the video changed."""
    side = Path(str(video) + SIDECAR)
    digest = sha256(Path(video))
    try:
        data = json.loads(side.read_text())
        if not isinstance(data, dict) or data.get("sha256") != digest:
            data = {}
    except (OSError, ValueError):
        data = {}
    data["sha256"] = digest
    data[name] = report
    side.write_text(json.dumps(data, indent=1) + "\n")
    return side


MOTION_VERSION = 3   # motion_check.VERSION that judges the first 3 seconds; older verdicts are re-run


def sidecar_problem(video: Path, digest: str | None = None, voice_only: bool = False) -> str | None:
    """Why <video>.checks.json does not clear this video to post, or None."""
    side = Path(str(video) + SIDECAR)
    try:
        data = json.loads(side.read_text())
    except (OSError, ValueError):
        return f"no {side.name} beside the video (run scripts/sound_check.py and scripts/motion_check.py)"
    digest = digest or sha256(Path(video))
    if not isinstance(data, dict) or data.get("sha256") != digest:
        return f"{side.name} belongs to another render of this video"
    for name in ("sound_check", "motion_check"):
        rep = data.get(name)
        if not isinstance(rep, dict):
            return f"{side.name} has no {name} verdict"
        if rep.get("verdict") != "pass":
            return f"{name} failed: " + "; ".join(rep.get("failures") or ["no reason recorded"])
    m = data["motion_check"]
    if m.get("kind") != "film" or int(m.get("version") or 0) < 2:
        return "the motion check was judged as a slide Reel; every Reel is held to the film rules (December 9th, 2026)"
    if int(m.get("version") or 0) < MOTION_VERSION:
        return ("the motion check predates the opening rule; run scripts/motion_check.py again so the first "
                "3 seconds are judged (December 9th, 2026)")
    if int(data["sound_check"].get("version") or 0) < VERSION:
        return ("the sound check predates the loudness target and the voice-over-music rule of December 18th, "
                "2026; run scripts/sound_check.py again")
    if not voice_only and data["sound_check"].get("voice_only"):
        return "the sound check was run as a music-free cut; run it on the full mix"
    return None


def video_problems(path: Path, voice_only: bool = False, kind: str = "auto",
                   use_sidecar: bool = True) -> list[str]:
    """Both checks on one video, reusing a matching passing sidecar. Empty list: it may post."""
    import motion_check
    path = Path(path)
    digest = sha256(path)
    recorded = {}
    if use_sidecar:
        if sidecar_problem(path, digest, voice_only=voice_only) is None:
            return []
        try:
            data = json.loads(Path(str(path) + SIDECAR).read_text())
            if isinstance(data, dict) and data.get("sha256") == digest:
                recorded = data
        except (OSError, ValueError):
            pass
    out = []
    # A verdict already recorded for these exact bytes stands, so a render that failed with its
    # voice stem is never cleared by a second listen without it.
    s = recorded.get("sound_check")
    if not (isinstance(s, dict) and s.get("verdict") in ("pass", "fail")
            and int(s.get("version") or 0) >= VERSION
            and (bool(s.get("voice_only")) == voice_only or not s.get("voice_only"))):
        s = check(path, voice_only=voice_only, record_it=use_sidecar)
    out += [f"sound: {x}" for x in s.get("failures") or []]
    m = recorded.get("motion_check")
    if not (isinstance(m, dict) and m.get("verdict") in ("pass", "fail") and m.get("kind") == "film"
            and int(m.get("version") or 0) >= MOTION_VERSION):
        m = motion_check.check(path, kind, sheet=None, record=use_sidecar)
    out += [f"motion: {x}" for x in m.get("failures") or []]
    return out


STAGED = Path(__file__).resolve().parent.parent / "out" / "video_checks" / "staged.json"


def stage(url: str, video: Path, index: Path = STAGED) -> str | None:
    """Record that a URL (an Upload-Post staged media_url) carries this checked local render, so the
    MCP publish guard can clear the URL. Refused (the reason returned) unless both checks passed."""
    problem = sidecar_problem(Path(video))
    if problem:
        return problem
    index.parent.mkdir(parents=True, exist_ok=True)
    try:
        data = json.loads(index.read_text())
    except (OSError, ValueError):
        data = {}
    data[url] = {"path": str(Path(video).resolve()), "sha256": sha256(Path(video))}
    index.write_text(json.dumps(data, indent=1) + "\n")
    return None


# ----------------------------------------------------------------------------------- measuring

def has_audio(path: Path) -> bool:
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries",
                          "stream=index", "-of", "csv=p=0", str(path)], capture_output=True, text=True)
    return bool(out.stdout.strip())


def decode(path: Path, channels: int = 2) -> np.ndarray:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-map", "0:a:0", "-ac", str(channels),
                          "-ar", str(RATE), "-f", "f32le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.float32)
    return a[: len(a) // channels * channels].reshape(-1, channels).astype(np.float64)


def ebur128(path: Path) -> dict:
    proc = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-map", "0:a:0",
                           "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    tail = proc.stderr[proc.stderr.rfind("Summary"):]
    i = re.search(r"I:\s+(-?[\d.]+|-inf) LUFS", tail)
    lra = re.search(r"LRA:\s+(-?[\d.]+) LU", tail)
    tp = re.search(r"True peak:\s+Peak:\s+(-?[\d.]+|-inf) dBFS", tail)
    f = (lambda m: float(m.group(1)) if m and m.group(1) != "-inf" else None)
    return {"integrated_lufs": f(i), "lra": f(lra), "true_peak_dbtp": f(tp)}


def kweight(x: np.ndarray) -> np.ndarray:
    """BS.1770 K-weighting at 48 kHz, applied in the frequency domain (shelf then high-pass)."""
    n = len(x)
    size = 1 << int(np.ceil(np.log2(n + RATE)))
    z = np.exp(-1j * 2 * np.pi * np.fft.rfftfreq(size, 1.0 / RATE) / RATE)

    def resp(b, a):
        return (b[0] + b[1] * z + b[2] * z * z) / (a[0] + a[1] * z + a[2] * z * z)
    hk = resp((1.53512485958697, -2.69169618940638, 1.19839281085285), (1.0, -1.69065929318241, 0.73248077421585)) \
        * resp((1.0, -2.0, 1.0), (1.0, -1.99004745483398, 0.99007225036621))
    spec = np.fft.rfft(x, size, axis=0) * hk[:, None]
    return np.fft.irfft(spec, size, axis=0)[:n]


def power(k: np.ndarray) -> np.ndarray:
    """Per-sample channel-summed power of a K-weighted signal."""
    return (k * k).sum(axis=1)


def lufs_of(p: np.ndarray) -> float:
    m = float(p.mean()) if len(p) else 0.0
    return round(-0.691 + 10 * np.log10(m), 1) if m > 1e-12 else -99.0


def momentary(p: np.ndarray, hop: float = 0.1, win: float = 0.4) -> tuple[np.ndarray, np.ndarray]:
    """(window end times, momentary LUFS) every hop seconds over win-second windows."""
    c = np.concatenate([[0.0], np.cumsum(p)])
    w, h = int(win * RATE), int(hop * RATE)
    ends = np.arange(w, len(p) + 1, h)
    if not len(ends):
        ends = np.array([len(p)])
        w = len(p)
    mean = (c[ends] - c[ends - w]) / max(w, 1)
    return ends / RATE, np.where(mean > 1e-12, -0.691 + 10 * np.log10(np.maximum(mean, 1e-12)), -99.0)


def voiced_spans(stem: np.ndarray) -> list[list[float]]:
    """Where a voice stem speaks: 20 ms frames within 30 dB of its loud frames, pauses under 0.35 s
    joined, blips under 0.15 s dropped."""
    mono = stem.mean(axis=1)
    fr = int(0.02 * RATE)
    n = len(mono) // fr
    if n == 0:
        return []
    rms = np.sqrt((mono[: n * fr].reshape(n, fr) ** 2).mean(axis=1) + 1e-12)
    db = 20 * np.log10(rms)
    loud = np.percentile(db, 95)
    on = db > max(loud - 30.0, -60.0)
    spans, start = [], None
    for i, v in enumerate(on):
        if v and start is None:
            start = i
        if not v and start is not None:
            spans.append([start * 0.02, i * 0.02])
            start = None
    if start is not None:
        spans.append([start * 0.02, n * 0.02])
    merged = []
    for s in spans:
        if merged and s[0] - merged[-1][1] < 0.35:
            merged[-1][1] = s[1]
        else:
            merged.append(s)
    return [[round(a, 2), round(b, 2)] for a, b in merged if b - a >= 0.15]


def _mask(spans, n, pad=0.0):
    m = np.zeros(n, bool)
    for a, b in spans:
        m[max(0, int((a - pad) * RATE)): min(n, int((b + pad) * RATE))] = True
    return m


def _align(mix: np.ndarray, stem: np.ndarray) -> np.ndarray:
    """The stem shifted to line up with the voice inside the mix (encoder delay), same length."""
    a, b = mix.mean(axis=1), stem.mean(axis=1)
    n = min(len(a), len(b), 20 * RATE)
    size = 1 << int(np.ceil(np.log2(2 * n)))
    xc = np.fft.irfft(np.fft.rfft(a[:n], size) * np.conj(np.fft.rfft(b[:n], size)), size)
    lim = int(0.1 * RATE)
    lags = np.concatenate([np.arange(0, lim), np.arange(-lim, 0)])
    vals = np.concatenate([xc[:lim], xc[-lim:]])
    lag = int(lags[int(np.argmax(vals))])
    out = np.zeros_like(mix)
    if lag >= 0:
        k = min(len(mix) - lag, len(stem))
        out[lag:lag + k] = stem[:k]
    else:
        k = min(len(mix), len(stem) + lag)
        out[:k] = stem[-lag:-lag + k]
    return out


def check(path: Path, voice: Path | None = None, narration: Path | None = None,
          voice_only: bool = False, record_it: bool = False) -> dict:
    path = Path(path)
    failures, m = [], {}
    report = {"check": "sound_check", "version": VERSION, "file": str(path), "voice_only": voice_only}
    if not path.is_file() or not has_audio(path):
        failures.append("the video has no sound")
        report.update(verdict="fail", failures=failures, measurements=m)
        if record_it and path.is_file():
            record(path, "sound_check", report)
        return report
    mix = decode(path)
    dur = len(mix) / RATE
    m["seconds"] = round(dur, 2)
    meter = ebur128(path)
    m.update(meter)
    k = kweight(mix)
    p = power(k)
    t, mom = momentary(p)
    # Narrated or not decides the loudness target, so read the voice stem and voice map first.
    facts = None
    try:
        facts = json.loads(Path(str(path) + ".reel.json").read_text())
    except (OSError, ValueError):
        pass
    if not voice and Path(str(path) + STEM_SUFFIX).is_file():
        voice = Path(str(path) + STEM_SUFFIX)
    narrated = bool(voice) or voice_only or (isinstance(facts, dict) and bool(facts.get("voiced")))
    target = NARRATED_LUFS_TARGET if narrated else LUFS_TARGET
    low, high = target - LUFS_BAND, target + LUFS_BAND
    m["narrated"], m["lufs_target"] = narrated, target
    # The loudest 3-second stretch (EBU short-term maximum). Recorded, not judged: it shows whether a
    # mix on its integrated target still has a hot passage that would feel louder than the feed.
    _, short = momentary(p, win=3.0)
    m["short_term_max_lufs"] = round(float(short.max()), 1)
    # Loudness and peak.
    i = meter["integrated_lufs"]
    if i is None or not low <= i <= high:
        failures.append(f"integrated loudness {i} LUFS, want {target:.0f} (within {low:.0f} to "
                        f"{high:.0f}){' for a narrated video' if narrated else ''}, so no video plays "
                        f"louder than the rest")
    tp = meter["true_peak_dbtp"]
    if tp is None or tp > MAX_TRUE_PEAK:
        failures.append(f"true peak {tp} dBTP, want {MAX_TRUE_PEAK:.0f} or lower")
    # Music from the first frame.
    m["first_second_lufs"] = lufs_of(p[: int(START_SECONDS * RATE)])
    m["first_1_5_seconds_lufs"] = lufs_of(p[: int(1.5 * RATE)])
    if not voice_only and m["first_second_lufs"] < START_MIN_LUFS:
        failures.append(f"the first second measures {m['first_second_lufs']} LUFS, under {START_MIN_LUFS:.0f}: "
                        f"the music is not there from the start")
    # Silences before the final fade.
    limit = dur - FADE_EXEMPT
    quiet = (mom < SILENCE_LUFS) & (t <= limit)
    longest, run_start, worst_at = 0.0, None, None
    for ti, q in zip(t, quiet):
        if q and run_start is None:
            run_start = ti
        if (not q or ti == t[-1]) and run_start is not None:
            end_t = ti if q else ti - 0.1
            length = end_t - run_start + 0.4
            if length > longest:
                longest, worst_at = length, round(run_start - 0.4, 1)
            run_start = None
    m["longest_silence_seconds"] = round(longest, 2)
    if longest > MAX_SILENCE:
        failures.append(f"{longest:.1f}s of silence starting at {worst_at}s, the most allowed is {MAX_SILENCE}s")
    # Where the voice speaks.
    spans, source, stem = None, None, None
    if (not voice and not voice_only and isinstance(facts, dict) and facts.get("voiced")):
        failures.append(f"no voice stem beside this narrated video ({path.name}{STEM_SUFFIX}), so the voice "
                        f"over the music can't be measured: render it again with scripts/deck_reel.py")
    if voice:
        stem = _align(mix, _fit(decode(Path(voice)), len(mix)))
        spans, source = voiced_spans(stem), "voice stem"
    else:
        if isinstance(facts, dict) and isinstance(facts.get("voiced"), list) and facts["voiced"]:
            spans, source = facts["voiced"], "reel.json"
    m["voice_map"] = source or "none"
    if spans:
        m["voiced_seconds"] = round(sum(b - a for a, b in spans), 2)
        m["voiced_span"] = [spans[0][0], spans[-1][1]]
    # The bed in the pauses, early against late.
    if not voice_only:
        split = BED_SPLIT * dur
        usable = t <= dur - FADE_EXEMPT
        if spans:
            vm = _mask(spans, len(p), pad=0.1)
            cv = np.concatenate([[0], np.cumsum(vm)])
            ends = (t * RATE).astype(int)
            starts = np.maximum(ends - int(0.4 * RATE), 0)
            clear = (cv[ends] - cv[starts]) == 0
            early = mom[clear & (t <= split) & (t >= 0.4)]
            late = mom[clear & (t > split) & usable]
        else:
            early, late = np.array([]), np.array([])
        if len(early) >= 3 and len(late) >= 3:
            bed_early, bed_late, how = float(np.median(early)), float(np.median(late)), "pauses"
        else:
            e = mom[(t <= split) & (t >= 0.4)]
            lt = mom[(t > split) & usable]
            bed_early = float(np.percentile(e, 10)) if len(e) >= 3 else None
            bed_late = float(np.percentile(lt, 10)) if len(lt) >= 3 else None
            how = "quietest tenth"
        if bed_early is None or bed_late is None:
            m["bed_read_from"] = "too short to compare"
        else:
            m["bed_first_80_lufs"], m["bed_last_20_lufs"] = round(bed_early, 1), round(bed_late, 1)
            m["bed_jump_db"], m["bed_read_from"] = round(bed_late - bed_early, 1), how
            if bed_late - bed_early > MAX_BED_JUMP:
                failures.append(f"the music bed sits at {bed_early:.1f} LUFS in the first 80 percent and "
                                f"{bed_late:.1f} in the last 20, {bed_late - bed_early:.1f} dB louder at the end "
                                f"(most allowed {MAX_BED_JUMP:.0f}): the music only comes in at the end")
    # Voice over music, from the stem.
    if stem is not None and spans and not voice_only:
        # One gain per spoken stretch (the voice chain may ride each line differently), and only the
        # stretches where the stem truly matches the mix are measured.
        scaled, matched = np.zeros_like(stem), []
        for a, b in spans:
            i, j = int(a * RATE), min(int(b * RATE), len(mix))
            v, x = stem[i:j].sum(axis=1), mix[i:j].sum(axis=1)
            vv, xx, vx = float((v * v).sum()), float((x * x).sum()), float((v * x).sum())
            if vv <= 1e-9 or xx <= 1e-9 or vx / np.sqrt(vv * xx) < 0.3:
                continue
            scaled[i:j] = stem[i:j] * (vx / vv)
            matched.append([a, b])
        m["voice_stem_matched_seconds"] = round(sum(b - a for a, b in matched), 2)
        if not matched:
            failures.append("the voice stem does not match the voice in the mix")
        else:
            vm = _mask(matched, len(mix))
            kv = kweight(scaled)
            v_l, m_l = lufs_of(power(kv)[vm]), lufs_of(power(k - kv)[vm])
            m["voice_lufs_while_speaking"], m["music_lufs_while_speaking"] = v_l, m_l
            m["voice_over_music_db"] = round(v_l - m_l, 1)
            lo, hi = VOICE_OVER_MUSIC
            if not lo <= v_l - m_l <= hi:
                failures.append(f"the voice sits {v_l - m_l:.1f} dB over the music while it speaks, want {lo:.0f} "
                                f"to {hi:.0f} ({'the music is over the voice' if v_l - m_l < lo else 'the music is buried'})")
            # Between the lines the music may come up, but never to the voice's level.
            gaps = ~_mask(spans, len(mix), pad=0.4)
            if gaps.sum() > RATE // 2:
                g_l = lufs_of(p[gaps])
                m["music_in_pauses_lufs"] = g_l
                m["pause_music_under_voice_db"] = round(v_l - g_l, 1)
                if v_l - g_l < PAUSE_UNDER_VOICE_MIN:
                    failures.append(f"the music comes back up to {v_l - g_l:.1f} dB under the voice between the lines, "
                                    f"want at least {PAUSE_UNDER_VOICE_MIN:.0f}: it swells over the narration")
    # Narration against what was spoken.
    if narration and spans:
        try:
            lines = json.loads(Path(narration).read_text()).get("lines") or []
        except (OSError, ValueError, AttributeError):
            lines = []
        words = sum(len(str(x).split()) for x in lines)
        m["narration_lines"], m["narration_words"] = len(lines), words
        if words and m["voiced_seconds"]:
            wps = words / m["voiced_seconds"]
            m["words_per_second"] = round(wps, 2)
            lo, hi = WORDS_PER_SECOND
            if not lo <= wps <= hi:
                failures.append(f"{words} narration words over {m['voiced_seconds']}s of voice is {wps:.1f} a second, "
                                f"want {lo} to {hi}: lines are missing or cut")
    report.update(verdict="fail" if failures else "pass", failures=failures, measurements=m,
                  thresholds={"lufs": [low, high], "max_true_peak": MAX_TRUE_PEAK,
                              "first_second_min_lufs": START_MIN_LUFS, "silence_lufs": SILENCE_LUFS,
                              "max_silence_seconds": MAX_SILENCE, "max_bed_jump_db": MAX_BED_JUMP,
                              "voice_over_music_db": list(VOICE_OVER_MUSIC),
                              "pause_music_under_voice_db": PAUSE_UNDER_VOICE_MIN})
    if record_it:
        record(path, "sound_check", report)
    return report


def _fit(a: np.ndarray, n: int) -> np.ndarray:
    if len(a) >= n:
        return a[:n]
    return np.concatenate([a, np.zeros((n - len(a), a.shape[1]))])


# ------------------------------------------------------------------------------------ self-test

def _wav(path: Path, x: np.ndarray) -> None:
    x = np.clip(x, -1, 1)
    if x.ndim == 1:
        x = np.stack([x, x], axis=1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes((x * 32767).astype("<i2").tobytes())


def _mux(wav: Path, out: Path, seconds: float) -> None:
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"color=c=navy:s=320x568:r=10:d={seconds}",
                    "-i", str(wav), "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", str(out)], check=True, capture_output=True)


def _to_lufs(x: np.ndarray, target: float) -> np.ndarray:
    st = np.stack([x, x], axis=1) if x.ndim == 1 else x
    p = power(kweight(st))
    _, mom = momentary(p)
    gate = mom > -70
    if not gate.any():
        return x
    level = -0.691 + 10 * np.log10(np.mean(10 ** ((mom[gate] + 0.691) / 10)))
    gate = gate & (mom > level - 10)          # EBU R128's relative gate, as ffmpeg measures it
    level = -0.691 + 10 * np.log10(np.mean(10 ** ((mom[gate] + 0.691) / 10)))
    return x * 10 ** ((target - level) / 20)


def _parts(seconds=20.0, seed=3):
    rng = np.random.default_rng(seed)
    n = int(seconds * RATE)
    tt = np.arange(n) / RATE
    music = sum(np.sin(2 * np.pi * f * tt) for f in (110, 165, 220, 277)) * 0.2
    music = music + 0.05 * rng.normal(0, 1, n) * (0.6 + 0.4 * np.sin(2 * np.pi * 2 * tt))
    voice = np.zeros(n)
    lines = [(0.6, 3.6), (4.6, 8.4), (9.4, 13.0), (14.0, 16.5)]
    for a, b in lines:
        i, j = int(a * RATE), int(b * RATE)
        seg = tt[i:j] - a
        syll = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 3.5 * seg))
        voice[i:j] = (np.sin(2 * np.pi * 180 * seg) + 0.5 * np.sin(2 * np.pi * 900 * seg)
                      + 0.3 * np.sin(2 * np.pi * 2600 * seg)) * syll * 0.3
    return tt, music, voice, lines


def _mix(t, music, voice, lines, under=23.0, music_gain_early=0.0, hole=None, lead=0.0, swell=5.0, level=-16.0):
    """Voice at -16, music `under` dB below it while it speaks and `swell` dB back up in pauses."""
    v = _to_lufs(voice, -16.0)
    speaking = np.zeros(len(t))
    for a, b in lines:
        speaking[int(a * RATE):int(b * RATE)] = 1.0
    env = np.convolve(speaking, np.ones(int(0.15 * RATE)) / int(0.15 * RATE), mode="same")
    m = _to_lufs(music, -16.0 - under + swell) * 10 ** ((-swell * env) / 20)
    if music_gain_early:
        m = m * np.where(t < 0.8 * t[-1], 10 ** (music_gain_early / 20), 1.0)
    x = v + m
    if lead:
        x[: int(lead * RATE)] = 0.0
    if hole:
        x[int(hole[0] * RATE):int(hole[1] * RATE)] = 0.0
    x = _to_lufs(x, level)
    return np.clip(x, -0.85, 0.85), v


# The sheets a producer or a runner reads restate this gate's band in prose. They said 15 to 24
# for four days after the gate moved to 21 to 26, and No.141's deck Reel was mixed to the sheet and
# failed at 20.5 dB (2026-12-23 weekly pass). The self-test now fails while any of them disagrees.
BAND_SHEETS = ("knowledge/PRODUCER_KIT.md", "prompts/routine_instructions.md", "prompts/run/START.md",
               "prompts/rules/video.md")
_BAND_RE = re.compile(r"(\d+) to (\d+) dB over the music")


def voice_band_drift(texts: dict | None = None) -> list:
    """Name every sheet whose stated voice-over-music band is not VOICE_OVER_MUSIC."""
    root = Path(__file__).resolve().parent.parent
    if texts is None:
        texts = {}
        for rel in BAND_SHEETS:
            p = root / rel
            if p.exists():
                texts[rel] = p.read_text(encoding="utf-8")
        texts["scripts/sound_check.py (docstring)"] = __doc__ or ""
    want = tuple(int(v) for v in VOICE_OVER_MUSIC)
    out = []
    for rel, text in texts.items():
        for m in _BAND_RE.finditer(text):
            got = (int(m.group(1)), int(m.group(2)))
            if got != want:
                out.append("%s says %d to %d, the gate is %d to %d" % ((rel,) + got + want))
    return out


def self_test() -> int:
    results = []
    with tempfile.TemporaryDirectory(prefix="sound_check_") as tmp:
        d = Path(tmp)
        t, music, voice, lines = _parts()
        secs = len(t) / RATE
        cases = {}

        def make(name, **kw):
            x, v = _mix(t, music, voice, lines, **kw)
            _wav(d / f"{name}.wav", x)
            _wav(d / f"{name}_voice.wav", v)
            _mux(d / f"{name}.wav", d / f"{name}.mp4", secs)
            cases[name] = d / f"{name}.mp4"
        make("good")
        r = check(cases["good"], voice=d / "good_voice.wav")
        results.append((r["verdict"] == "pass", f"a good mix passes ({r['measurements'].get('integrated_lufs')} LUFS, "
                        f"voice {r['measurements'].get('voice_over_music_db')} dB over the music) {r['failures']}"))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "color=c=navy:s=320x568:r=10:d=5",
                        "-c:v", "libx264", "-preset", "ultrafast", str(d / "mute.mp4")], check=True)
        r = check(d / "mute.mp4")
        results.append((r["verdict"] == "fail" and "no sound" in r["failures"][0], "a video with no sound fails"))
        make("late", lead=1.6)
        r = check(cases["late"])
        results.append((any("from the start" in f for f in r["failures"]),
                        f"near silence before the voice fails ({r['measurements']['first_second_lufs']} LUFS)"))
        r = check(cases["late"], voice_only=True)
        results.append((not any("from the start" in f for f in r["failures"]),
                        "the music-free cut skips only the from-the-start rule"))
        x, _ = _mix(t, music, voice, lines)
        _wav(d / "quiet.wav", x * 10 ** (-8 / 20))
        _mux(d / "quiet.wav", d / "quiet.mp4", secs)
        r = check(d / "quiet.mp4")
        results.append((any("integrated loudness" in f for f in r["failures"]),
                        f"a mix at {r['measurements']['integrated_lufs']} LUFS fails"))
        _wav(d / "hot.wav", np.clip(x * 10 ** (8 / 20), -1, 1))
        _mux(d / "hot.wav", d / "hot.mp4", secs)
        r = check(d / "hot.mp4")
        results.append((any("true peak" in f for f in r["failures"]),
                        f"a clipped mix fails on true peak ({r['measurements']['true_peak_dbtp']} dBTP)"))
        make("hole", hole=(9.0, 11.2))
        r = check(cases["hole"])
        results.append((any("of silence" in f for f in r["failures"]),
                        f"a {r['measurements']['longest_silence_seconds']}s silence mid-video fails"))
        make("lateband", music_gain_early=-30.0)
        r = check(cases["lateband"], voice=d / "lateband_voice.wav")
        results.append((any("only comes in at the end" in f for f in r["failures"]),
                        f"music that only comes up at the end fails (jump {r['measurements'].get('bed_jump_db')} dB)"))
        make("clash", under=3.0)
        r = check(cases["clash"], voice=d / "clash_voice.wav")
        results.append((any("over the voice" in f for f in r["failures"]),
                        f"music 3 dB under the voice fails ({r['measurements'].get('voice_over_music_db')} dB)"))
        make("hot2", level=-12.4)
        r = check(cases["hot2"], voice=d / "hot2_voice.wav")
        results.append((any("integrated loudness" in f for f in r["failures"]),
                        f"a mix at {r['measurements']['integrated_lufs']} LUFS plays louder than the feed and fails "
                        f"(the old -16 to -12 band passed it)"))
        make("at14", level=-14.0)
        r = check(cases["at14"], voice=d / "at14_voice.wav")
        results.append((any("for a narrated video" in f for f in r["failures"]) and r["measurements"]["lufs_target"] == -16,
                        f"a narrated mix at the old -14 target ({r['measurements']['integrated_lufs']} LUFS) fails, "
                        f"narrated videos sit at -16"))
        r = check(cases["at14"])
        results.append((r["measurements"]["lufs_target"] == -14 and not any("integrated loudness" in f for f in r["failures"]),
                        f"a video with no narration keeps the -14 target ({r['measurements']['integrated_lufs']} LUFS)"))
        r = check(cases["good"], voice=d / "good_voice.wav")
        results.append((r["measurements"].get("short_term_max_lufs") is not None
                        and r["measurements"]["short_term_max_lufs"] >= r["measurements"]["integrated_lufs"],
                        f"the loudest 3 seconds are recorded ({r['measurements'].get('short_term_max_lufs')} LUFS short-term "
                        f"over {r['measurements']['integrated_lufs']} integrated)"))
        make("swell", under=23.0, swell=19.0)
        r = check(cases["swell"], voice=d / "swell_voice.wav")
        results.append((any("between the lines" in f for f in r["failures"]),
                        f"music that swells back to {r['measurements'].get('pause_music_under_voice_db')} dB under the "
                        f"voice between the lines fails"))
        make("old", under=13.5, swell=7.0)
        r = check(cases["old"], voice=d / "old_voice.wav")
        results.append((r["verdict"] == "fail",
                        f"the mix the engine made until December 18th fails ({r['failures']})"))
        make("dec18", under=18.0)
        r = check(cases["dec18"], voice=d / "dec18_voice.wav")
        results.append((any("the music is over the voice" in f for f in r["failures"]),
                        "music 18 dB under the voice, the level posted December 18th, fails (owner: \"just as loud as the voice\")"))
        _wav(d / "stemmed.voice.wav", _to_lufs(voice, -16.0))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(d / "stemmed.voice.wav"),
                        str(cases["good"]) + STEM_SUFFIX], check=True)
        r = check(cases["good"])
        results.append((r["measurements"].get("voice_over_music_db") is not None and r["verdict"] == "pass",
                        f"the stem beside the video is found on its own (voice {r['measurements'].get('voice_over_music_db')} dB over)"))
        Path(str(cases["clash"]) + ".reel.json").write_text(json.dumps({"voiced": [[0.6, 3.6]]}))
        r = check(cases["clash"])
        results.append((any("no voice stem" in f for f in r["failures"]),
                        "a narrated render with no voice stem beside it fails instead of skipping the voice check"))
        make("buried", under=27.0)
        r = check(cases["buried"], voice=d / "buried_voice.wav")
        results.append((any("buried" in f for f in r["failures"]),
                        f"music 27 dB under the voice fails ({r['measurements'].get('voice_over_music_db')} dB)"))
        (d / "narration.json").write_text(json.dumps({"lines": ["word " * 60]}))
        r = check(cases["good"], voice=d / "good_voice.wav", narration=d / "narration.json")
        results.append((any("missing or cut" in f for f in r["failures"]),
                        f"60 words in {r['measurements'].get('voiced_seconds')}s of voice fails"))
        check(cases["good"], voice=d / "good_voice.wav", record_it=True)
        side = json.loads(Path(str(cases["good"]) + SIDECAR).read_text())
        results.append((side["sha256"] == sha256(cases["good"]) and side["sound_check"]["verdict"] == "pass"
                        and "motion_check" in (sidecar_problem(cases["good"]) or ""),
                        "the verdict is recorded with the video's SHA-256, and a missing motion verdict still blocks"))
        refused = stage("https://example.invalid/a.mp4", cases["good"], index=d / "staged.json")
        side["motion_check"] = {"verdict": "pass", "failures": [], "kind": "slides", "version": 1}
        Path(str(cases["good"]) + SIDECAR).write_text(json.dumps(side))
        as_slides = stage("https://example.invalid/a.mp4", cases["good"], index=d / "staged.json")
        results.append((as_slides and "film rules" in as_slides,
                        "a motion pass judged as slides no longer clears a video (December 9th, 2026)"))
        side["motion_check"] = {"verdict": "pass", "failures": [], "kind": "film", "version": 2}
        Path(str(cases["good"]) + SIDECAR).write_text(json.dumps(side))
        stale = stage("https://example.invalid/a.mp4", cases["good"], index=d / "staged.json")
        results.append((stale and "opening rule" in stale,
                        "a motion pass from before the opening rule no longer clears a video"))
        side["motion_check"] = {"verdict": "pass", "failures": [], "kind": "film", "version": MOTION_VERSION}
        Path(str(cases["good"]) + SIDECAR).write_text(json.dumps(side))
        ok = stage("https://example.invalid/a.mp4", cases["good"], index=d / "staged.json")
        entry = json.loads((d / "staged.json").read_text())["https://example.invalid/a.mp4"]
        results.append((refused and ok is None and entry["sha256"] == side["sha256"],
                        "a URL is staged for the publish guard only once both checks have passed"))
        side["sound_check"] = {"verdict": "fail", "voice_only": False, "version": VERSION,
                               "failures": ["the voice sits 26.5 dB over the music (recorded with the stem)"]}
        Path(str(cases["good"]) + SIDECAR).write_text(json.dumps(side))
        stood = video_problems(cases["good"])
        results.append((stood == ["sound: the voice sits 26.5 dB over the music (recorded with the stem)"],
                        "a failure recorded with the voice stem stands, a second listen without it can't clear the video"))
    drift = voice_band_drift()
    results.append((not drift, "every sheet that states the voice-over-music band states VOICE_OVER_MUSIC"
                    + ("" if not drift else ": " + "; ".join(drift))))
    planted = voice_band_drift({"planted.md": "the voice sits 15 to 24 dB over the music while it speaks"})
    results.append((planted == ["planted.md says 15 to 24, the gate is %d to %d" % tuple(int(v) for v in VOICE_OVER_MUSIC)],
                    "a sheet that restates an old band is named by the drift check"))
    for ok, line in results:
        print(f"  {'ok' if ok else 'FAIL'}   {line}")
    good = all(ok for ok, _ in results)
    print("sound_check self-test: " + ("passed" if good else "FAILED"))
    return 0 if good else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video", nargs="?", type=Path)
    ap.add_argument("--voice", type=Path, help="the voice stem, full length and time aligned with the video")
    ap.add_argument("--narration", type=Path, help="narration.json, to compare words against the voice")
    ap.add_argument("--voice-only", action="store_true", help="a music-free cut (Pinterest)")
    ap.add_argument("--no-record", action="store_true", help="do not write <video>.checks.json")
    ap.add_argument("--staged", metavar="URL", help="record that URL carries VIDEO (both checks must have "
                    "passed), for the MCP publish guard")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args(argv)
    if a.self_test:
        return self_test()
    if a.staged:
        if not a.video:
            ap.error("--staged needs the local video")
        why = stage(a.staged, a.video)
        print(json.dumps({"staged": a.staged, "video": str(a.video), "ok": why is None, "why": why}))
        return 0 if why is None else 1
    if not a.video:
        ap.error("a video is required")
    report = check(a.video, a.voice, a.narration, a.voice_only, record_it=not a.no_record)
    print(json.dumps(report, indent=1))
    return 0 if report["verdict"] == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
