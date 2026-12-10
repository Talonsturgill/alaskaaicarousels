#!/usr/bin/env python3
"""The scene plan's sound effects, mixed into the film at their at_s under the voice.

WHY THIS EXISTS (December 10th, 2026). Every shot in a scene plan carries `sound` entries (what,
at_s, why), and scene_plan.py validates them against the picture (A7) and the voice (A5). But the
kit renders the picture silent and deck_reel.py --film laid only the voice and the music, so not
one planned effect reached the film: the room's judge scored a velocity animatic with 0 of 10
effects audible, and section 8's effects item (4 to 8 per 45s, each with a reason) could not pass.

THE BANK. assets/sfx/ holds the 30 Kenney recordings the film repo (alaska-ai-weekly,
assets/sfx/real/) curated, every one CC0-1.0, with manifest.json carrying each file's source URL,
pack, licence and sha256. Only CC0 material goes in that folder: committing a file redistributes
it, which most "free" libraries forbid. Six kinds: chime, clank, ding, paw (a soft impact), pop and
thud. A plan names an effect descriptively ("chain rattle", "page flip"); its first word maps to a
kind through NAMES (ported from the film repo's sfx_names.py, with the kinds this bank lacks walked
to the nearest one it has), and an unknown word takes the closest known name.

THE MIX. Each effect is peak-normalised to FX_PEAK_DB and laid at its at_s, one stem for the film,
which deck_reel.build_film sums with the voice and the ducked music before the two-pass loudness.
Takes rotate so a kind never plays the same take twice in a row.

    python3 scripts/sfx_mix.py --plan out/<edition>/room/scene_plan.json     (prints the effects)
    python3 scripts/sfx_mix.py --self-test
"""
from __future__ import annotations

import argparse
import array
import difflib
import json
import math
import subprocess
import sys
import tempfile
import wave
import zlib
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
BANK = REPO / "assets" / "sfx"
FX_PEAK_DB = -10.0          # an effect's peak, under a voice stem at -16 LUFS
AMBIENT = ("ambience", "ambient", "room tone", "bed")

# Descriptive name (first word) to a bank kind. The film repo's table, with its kinds this bank has
# no CC0 recording of walked to the nearest one it has: tick, snap and blips to pop; stamp, boom and
# footfalls to thud; chain and klaxon to clank; air, paper and texture sounds to paw (soft impact).
NAMES = {
    "chime": "chime", "bloom": "chime", "shimmer": "chime", "bloop": "chime", "riser": "chime", "swell": "chime",
    "ding": "ding", "ping": "ding", "bell": "ding", "pulse": "ding", "sonar": "ding", "clink": "ding",
    "ching": "ding", "ring": "ding", "glass": "ding", "caw": "ding",
    "clank": "clank", "clunk": "clank", "stop": "clank", "chain": "clank", "rattle": "clank", "ratchet": "clank",
    "coins": "clank", "cascade": "clank", "roll": "clank", "klaxon": "clank", "alarm": "clank", "metal": "clank",
    "pop": "pop", "blip": "pop", "punch": "pop", "drip": "pop", "bubble": "pop", "boing": "pop", "tick": "pop",
    "click": "pop", "tap": "pop", "thock": "pop", "clack": "pop", "tock": "pop", "pebble": "pop", "type": "pop",
    "snap": "pop", "clip": "pop", "crack": "pop", "pin": "pop", "beep": "pop",
    "thud": "thud", "thump": "thud", "knock": "thud", "splat": "thud", "boots": "thud", "step": "thud",
    "footstep": "thud", "door": "thud", "stamp": "thud", "thunk": "thud", "slam": "thud", "press": "thud",
    "boom": "thud", "hit": "thud", "sting": "thud", "stinger": "thud", "rumble": "thud", "heavy": "thud",
    "paw": "paw", "whoosh": "paw", "swoosh": "paw", "swish": "paw", "swing": "paw", "rush": "paw", "whirr": "paw",
    "splash": "paw", "page": "paw", "paper": "paw", "flip": "paw", "fold": "paw", "flap": "paw", "flutter": "paw",
    "rustle": "paw", "scribble": "paw", "pencil": "paw", "tear": "paw", "hiss": "paw", "sizzle": "paw",
    "scratch": "paw", "crunch": "paw", "hush": "paw", "slide": "paw", "creak": "paw", "squeak": "paw",
    "scrape": "paw", "buzz": "paw", "hum": "paw", "drone": "paw", "fade": "paw", "silence": "paw", "soft": "paw",
}


def takes(bank: Path = BANK) -> dict[str, list[Path]]:
    """kind -> the bank's takes of it, only files manifest.json lists as CC0-1.0 with a matching name."""
    try:
        files = json.loads((bank / "manifest.json").read_text()).get("files") or []
    except (OSError, ValueError):
        return {}
    out: dict[str, list[Path]] = {}
    for f in files:
        p = bank / str(f.get("filename") or "")
        if f.get("license") == "CC0-1.0" and p.is_file() and p.suffix == ".wav":
            out.setdefault(str(f.get("kind")), []).append(p)
    return {k: sorted(v) for k, v in out.items()}


def kind_for(what: str, have: set[str] | None = None) -> str:
    words = [w for w in "".join(c.lower() if c.isalnum() else " " for c in str(what or "")).split() if w]
    have = have or set(NAMES.values())
    for w in words:
        if NAMES.get(w) in have:
            return NAMES[w]
    for w in words:
        near = difflib.get_close_matches(w, list(NAMES), n=1, cutoff=0.75)
        if near and NAMES[near[0]] in have:
            return NAMES[near[0]]
    return "pop" if "pop" in have else sorted(have)[0]


def plan_effects(plan: dict, seed: str = "", bank: Path = BANK) -> list[dict]:
    """Every effect the plan's shots name (ambience excluded), with its kind and the take it plays."""
    bag = takes(bank)
    have = set(bag)
    last: dict[str, Path] = {}
    out = []
    for b in plan.get("beats") or []:
        for ln in b.get("lines") or []:
            for s in ln.get("shots") or []:
                for fx in s.get("sound") or []:
                    if str(fx.get("type", "sfx")).lower() in AMBIENT:
                        continue
                    try:
                        at = float(fx.get("at_s"))
                    except (TypeError, ValueError):
                        continue
                    if not have:
                        continue
                    kind = kind_for(fx.get("what", ""), have)
                    pool = bag[kind]
                    i = zlib.crc32(f"{seed}|{s.get('shot_id')}|{at}".encode()) % len(pool)
                    if len(pool) > 1 and pool[i] == last.get(kind):
                        i = (i + 1) % len(pool)
                    last[kind] = pool[i]
                    out.append({"at_s": round(at, 3), "what": fx.get("what"), "kind": kind,
                                "file": str(pool[i].relative_to(REPO)) if pool[i].is_relative_to(REPO) else str(pool[i]),
                                "path": str(pool[i]), "shot_id": s.get("shot_id")})
    return sorted(out, key=lambda e: e["at_s"])


def peak_db(path: Path) -> float:
    with wave.open(str(path), "rb") as w:
        if w.getsampwidth() != 2:
            return 0.0
        a = array.array("h", w.readframes(w.getnframes()))
    peak = max((abs(x) for x in a), default=0) / 32768.0
    return 20 * math.log10(peak) if peak > 0 else -120.0


def render_stem(effects: list[dict], total: float, out: Path, peak: float = FX_PEAK_DB) -> Path | None:
    """One stereo 48 kHz stem with each effect at its at_s, peak-normalised. None when there are none."""
    fx = [e for e in effects if 0 <= e["at_s"] < total]
    if not fx:
        return None
    cmd = ["ffmpeg", "-y", "-v", "error"]
    parts = []
    for k, e in enumerate(fx):
        cmd += ["-i", e["path"]]
        ms = int(round(e["at_s"] * 1000))
        gain = peak - peak_db(Path(e["path"]))
        parts.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={gain:.2f}dB,"
                     f"adelay={ms}|{ms}[f{k}]")
    parts.append("".join(f"[f{k}]" for k in range(len(fx))) +
                 f"amix=inputs={len(fx)}:normalize=0:dropout_transition=0,"
                 f"apad=whole_dur={total:.3f},atrim=0:{total:.3f}[x]")
    subprocess.run(cmd + ["-filter_complex", ";".join(parts), "-map", "[x]", "-c:a", "pcm_f32le", str(out)],
                   check=True, capture_output=True)
    return out


def self_test() -> int:
    results = []

    def ok(c, m):
        results.append((bool(c), m))

    bag = takes()
    ok(set(bag) == {"chime", "clank", "ding", "paw", "pop", "thud"} and sum(len(v) for v in bag.values()) == 30,
       f"the bank holds 30 CC0 takes of six kinds ({ {k: len(v) for k, v in bag.items()} })")
    man = json.loads((BANK / "manifest.json").read_text())["files"]
    import hashlib
    ok(all(f["license"] == "CC0-1.0" and hashlib.sha256((BANK / f["filename"]).read_bytes()).hexdigest() == f["sha256"]
           for f in man), "every file is the CC0 take its manifest names, by sha256")
    ok(sorted(p.name for p in BANK.glob("*.wav")) == sorted(f["filename"] for f in man),
       "no wav sits in the bank without a manifest entry (CC0 only)")
    ok(kind_for("chain rattle") == "clank" and kind_for("page flip") == "paw" and kind_for("Ding!") == "ding"
       and kind_for("thumpp") == "thud" and kind_for("zzzq") == "pop",
       "a descriptive name maps by its first known word, a near miss by spelling, the rest to pop")
    plan = {"beats": [{"lines": [{"shots": [
        {"shot_id": "a", "sound": [{"type": "sfx", "what": "chain rattle", "at_s": 0.8, "why": "x"},
                                   {"type": "ambience", "what": "harbour", "at_s": 0.0, "why": "x"}]},
        {"shot_id": "b", "sound": [{"what": "clank", "at_s": 2.1, "why": "x"}, {"what": "clunk", "at_s": 3.4, "why": "x"}]}]}]}]}
    fx = plan_effects(plan, "ed")
    ok([e["at_s"] for e in fx] == [0.8, 2.1, 3.4] and all(e["kind"] == "clank" for e in fx),
       "every sfx entry is placed at its at_s and ambience is left to the bed")
    ok(fx[1]["path"] != fx[2]["path"] and fx[0]["path"] != fx[1]["path"], "a kind never plays one take twice in a row")
    with tempfile.TemporaryDirectory(prefix="sfx_mix_") as d:
        stem = render_stem(fx, 5.0, Path(d) / "fx.wav")
        import numpy as np
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(stem), "-ac", "1", "-ar", "8000", "-f", "s16le", "-"],
                             capture_output=True, check=True).stdout
        a = np.frombuffer(raw, dtype="<i2").astype("float32") / 32768.0

        def rms(t0, t1):
            seg = a[int(t0 * 8000):int(t1 * 8000)]
            return float(np.sqrt(np.mean(seg ** 2))) if len(seg) else 0.0
        ok(len(a) == 40000, "the stem runs the film's length")
        ok(rms(0.0, 0.75) < 1e-4 and rms(0.8, 0.95) > 1e-3 and rms(2.1, 2.25) > 1e-3,
           "silence before an effect, sound on its at_s")
        pk = 20 * np.log10(max(np.abs(a).max(), 1e-9))
        ok(pk <= FX_PEAK_DB + 1.0, f"effects peak near {FX_PEAK_DB} dBFS, under the voice ({pk:.1f})")
        ok(render_stem([], 5.0, Path(d) / "none.wav") is None, "no effects, no stem")
    for good, line in results:
        print(f"  {'ok' if good else 'FAIL'}   {line}")
    passed = all(g for g, _ in results)
    print("sfx_mix self-test: " + ("passed" if passed else "FAILED"))
    return 0 if passed else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--plan", type=Path)
    a = ap.parse_args(argv)
    if a.self_test:
        return self_test()
    if a.plan:
        plan = json.loads(a.plan.read_text())
        print(json.dumps([{k: e[k] for k in ("at_s", "what", "kind", "file", "shot_id")}
                          for e in plan_effects(plan, str(plan.get("edition") or ""))], indent=1))
        return 0
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
