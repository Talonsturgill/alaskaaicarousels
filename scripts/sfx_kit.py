#!/usr/bin/env python3
"""Sound effects for every Alaska film, synthesized here, so a plan's `sound` entries are heard.

Until December 10th, 2026 the video kit mixed only the voice and the music, so a plan could list no
effect honestly and every film lost the rubric's effects_count_reason (4 points) before a reviewer
looked. The owner, that night: "all of those excuses that you gave, that why you weren't able to make
it happen, I need you to go resolve those in the automation."

Each effect is drawn from numpy, deterministic (a fixed seed per kind), short and quiet, so it costs
nothing, needs no licence and never masks the voice. A plan names an effect in plain words
("stamp lands", "counter ticks", "rupture rumble"); kind_for() maps the words to a KIND.

  python3 scripts/sfx_kit.py track --events events.json --length 33.5 --out sfx.wav
  python3 scripts/sfx_kit.py --self-test
events.json is [{"at_s": 1.2, "what": "pin drop", "gain_db": 0}] (kind may be given instead of what).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import wave
from pathlib import Path

SR = 48000
LEVEL_DB = -18.0       # peak of an effect against a voice stem peaking near -3 dBFS: heard, never over the words

KINDS = {
    "whoosh": "a filtered noise sweep for a fast camera move or a whip cut",
    "hit": "a low thump for a reveal, a slam or a big number landing",
    "stamp": "a thump with a paper slap for a stamp or a seal",
    "tick": "a dry click for a counter, a clock or a cursor mark",
    "pop": "a short bubble pop for a label or a pin appearing",
    "chime": "a soft bell for a payoff or a good result",
    "rumble": "a low rolling noise for an earthquake, an engine or weather",
    "drop": "a falling tone with a ripple for a pin dropping onto a map",
    "riser": "a rising swell into a turn",
    "paper": "a paper rustle for a document, a page or a notice",
    "beep": "a short electronic beep for a machine, a model or a screen",
    "splash": "a water splash for rivers, boats and the sea",
}
WORDS = [
    (r"whoosh|swish|whip|swoop|sweep|fly|zoom", "whoosh"),
    (r"stamp|seal|approve|gavel", "stamp"),
    (r"tick|click|count|counter|clock|cursor|mark|key", "tick"),
    (r"pop|appear|label|chip|bubble", "pop"),
    (r"chime|bell|ding|payoff|resolve", "chime"),
    (r"rumble|quake|earthquake|rupture|thunder|engine|roar|tremor", "rumble"),
    (r"drop|pin|ripple|plop|land on", "drop"),
    (r"rise|riser|swell|build", "riser"),
    (r"paper|page|rustle|notice|document|flip|agenda", "paper"),
    (r"beep|bleep|scan|model|computer|machine|screen|ai\b|data", "beep"),
    (r"splash|water|river|wave|sea", "splash"),
    (r"hit|thump|slam|boom|impact|land|reveal|crash|drum", "hit"),
]


def kind_for(what: str) -> str:
    w = str(what or "").lower()
    if w in KINDS:
        return w
    for pat, kind in WORDS:
        if re.search(pat, w):
            return kind
    return "pop"


def synth(kind: str, seed: int = 0):
    """Mono float samples in -1..1 for one effect, peak normalised to LEVEL_DB."""
    import numpy as np
    rng = np.random.default_rng(sum(map(ord, kind)) * 1000 + seed)   # deterministic across processes

    def env(n, a, d):
        t = np.arange(n) / SR
        return np.minimum(1.0, t / max(a, 1e-4)) * np.exp(-t / max(d, 1e-4))

    def tone(n, f0, f1=None):
        f = np.linspace(f0, f1 if f1 else f0, n)
        return np.sin(2 * np.pi * np.cumsum(f) / SR)

    def lowpass(x, cut):
        a = np.exp(-2 * np.pi * cut / SR)
        y = np.empty_like(x)
        acc = 0.0
        for i, v in enumerate(x):
            acc = (1 - a) * v + a * acc
            y[i] = acc
        return y

    def band(x, lo, hi):
        return lowpass(x, hi) - lowpass(x, lo)

    n = lambda s: int(SR * s)
    if kind == "whoosh":
        m = n(0.45)
        x = rng.standard_normal(m)
        t = np.arange(m) / m
        x = band(x, 300, 3000) * np.sin(np.pi * t) ** 2
    elif kind == "hit":
        m = n(0.5)
        x = tone(m, 110, 45) * env(m, 0.003, 0.12) + 0.3 * lowpass(rng.standard_normal(m), 400) * env(m, 0.001, 0.04)
    elif kind == "stamp":
        m = n(0.35)
        x = tone(m, 90, 50) * env(m, 0.002, 0.08) + 0.6 * band(rng.standard_normal(m), 800, 5000) * env(m, 0.001, 0.03)
    elif kind == "tick":
        m = n(0.06)
        x = band(rng.standard_normal(m), 2000, 9000) * env(m, 0.0005, 0.008) + 0.4 * tone(m, 2400) * env(m, 0.0005, 0.006)
    elif kind == "pop":
        m = n(0.12)
        x = tone(m, 900, 300) * env(m, 0.001, 0.03)
    elif kind == "chime":
        m = n(1.2)
        x = sum(a * tone(m, f) for a, f in ((1.0, 880.0), (0.5, 1320.0), (0.3, 1760.0))) * env(m, 0.004, 0.35)
    elif kind == "rumble":
        m = n(1.1)
        t = np.arange(m) / m
        x = lowpass(rng.standard_normal(m), 120) * np.sin(np.pi * t) ** 0.7 * 6
    elif kind == "drop":
        m = n(0.5)
        x = tone(m, 1200, 240) * env(m, 0.002, 0.09) + 0.4 * tone(m, 420) * env(m, 0.06, 0.18) * \
            (np.arange(m) > n(0.08))
    elif kind == "riser":
        m = n(0.9)
        t = np.arange(m) / m
        x = (band(rng.standard_normal(m), 400, 4000) * 0.6 + 0.4 * tone(m, 200, 800)) * t ** 2
    elif kind == "paper":
        m = n(0.3)
        x = band(rng.standard_normal(m), 1500, 7000) * env(m, 0.01, 0.08) * (1 + 0.5 * np.sin(np.arange(m) / 90))
    elif kind == "beep":
        m = n(0.16)
        x = tone(m, 1046.5) * np.minimum(1, np.minimum(np.arange(m), m - np.arange(m)) / n(0.01))
    elif kind == "splash":
        m = n(0.7)
        x = band(rng.standard_normal(m), 500, 6000) * env(m, 0.005, 0.2)
    else:
        raise ValueError(f"no effect kind {kind!r}")
    peak = float(np.max(np.abs(x))) or 1.0
    return x / peak * (10 ** (LEVEL_DB / 20))


def track(events: list[dict], length: float, out: Path) -> Path:
    """A stereo 48 kHz wav of `length` seconds with each effect at its second."""
    import numpy as np
    total = np.zeros(int(SR * length) + 1)
    for i, e in enumerate(sorted(events, key=lambda e: float(e.get("at_s", 0)))):
        at = float(e.get("at_s", 0))
        if not 0 <= at < length:
            continue
        kind = e.get("kind") or kind_for(e.get("what", ""))
        x = synth(kind, i + 1) * (10 ** (float(e.get("gain_db") or 0) / 20))
        s = int(SR * at)
        seg = x[: len(total) - s]
        total[s: s + len(seg)] += seg
    pcm = (np.clip(total, -1, 1) * 32767).astype("<i2")
    stereo = np.repeat(pcm[:, None], 2, axis=1).tobytes()
    out.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(stereo)
    return out


def events_from_plan(plan: dict) -> list[dict]:
    """Every sound entry of a scene plan that is an effect (ambience and beds are the music's job)."""
    out = []
    for b in plan.get("beats") or []:
        for l in b.get("lines") or []:
            for s in l.get("shots") or []:
                for fx in s.get("sound") or []:
                    if str(fx.get("type", "sfx")).lower() in ("ambience", "ambient", "room tone", "bed"):
                        continue
                    if isinstance(fx.get("at_s"), (int, float)):
                        out.append({"at_s": float(fx["at_s"]), "what": fx.get("what", ""),
                                    "kind": fx.get("kind") or kind_for(fx.get("what", "")),
                                    "gain_db": float(fx.get("gain_db") or 0)})
    return sorted(out, key=lambda e: e["at_s"])


def self_test() -> int:
    import tempfile
    import numpy as np
    ok = True

    def check(c, label):
        nonlocal ok
        ok &= bool(c)
        print(("PASS  " if c else "FAIL  ") + label)
    for k in KINDS:
        x = synth(k)
        check(len(x) > 100 and abs(20 * np.log10(np.max(np.abs(x))) - LEVEL_DB) < 0.5, f"{k} synthesizes at {LEVEL_DB} dB peak")
    check(kind_for("stamp lands") == "stamp" and kind_for("rupture rumble") == "rumble" and
          kind_for("counter ticks") == "tick" and kind_for("pin drop") == "drop", "plain words map to kinds")
    with tempfile.TemporaryDirectory() as d:
        p = track([{"at_s": 0.5, "what": "pin drop"}, {"at_s": 2.0, "kind": "chime"}], 3.0, Path(d) / "s.wav")
        with wave.open(str(p)) as w:
            check(w.getnframes() >= SR * 3 and w.getnchannels() == 2, "a 3s stereo track with two effects")
    plan = {"beats": [{"lines": [{"shots": [{"sound": [{"type": "sfx", "what": "stamp", "at_s": 1.0, "why": "x"},
                                                       {"type": "ambience", "what": "wind", "at_s": 0, "why": "x"}]}]}]}]}
    check(events_from_plan(plan) == [{"at_s": 1.0, "what": "stamp", "kind": "stamp", "gain_db": 0.0}],
          "a plan's effects are read and its ambience left to the music")
    return 0 if ok else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    t = sub.add_parser("track")
    t.add_argument("--events", type=Path, required=True)
    t.add_argument("--length", type=float, required=True)
    t.add_argument("--out", type=Path, required=True)
    sub.add_parser("kinds")
    a = ap.parse_args(argv)
    if a.self_test:
        return self_test()
    if a.cmd == "track":
        print(track(json.loads(a.events.read_text()), a.length, a.out))
    elif a.cmd == "kinds":
        print(json.dumps(KINDS, indent=1))
    else:
        ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
