#!/usr/bin/env python3
"""Build one December 6th film: voice, timing, frames, music, mix, checks.

One-time build, owner approved December 6th, 2026. PUBLISHES NOTHING. It reuses the repo's own
tools where they serve a film: scripts/reel_voice.py for the Gemini voice (Sulafat) and its
writing lint, scripts/deck_reel.py for the voice-over-music mix and loudness, and
scripts/fb_music.py for Lyria. It never reads or writes the music log, any lane ledger or
Upload-Post.

  python3 build.py voice  <slug>     voice every line, write timing.json
  python3 build.py stills <slug>     one frame per beat plus a contact sheet (fast look)
  python3 build.py film   <slug>     frames, music, mixes, the mp4 files and qa.json
  python3 build.py audio  <slug>     redo the music, mixes and mp4 files over frames already rendered
  python3 build.py all    <slug>

Files: films/2026-12-06/<slug>/{film.json, film.html} are the inputs. Scratch goes to
out/2026-12-06-films/work/<slug>/ (gitignored). The finished mp4 files land beside film.json.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent                       # films/2026-12-06
REPO = ROOT.parent.parent
OUT = REPO / "out" / "2026-12-06-films"
MUSIC = OUT / "music"
sys.path.insert(0, str(REPO / "scripts"))
import deck_reel      # noqa: E402
import fb_music       # noqa: E402
import reel_voice     # noqa: E402

FPS = 30
PAD, VO_IN, TAIL, LAST_TAIL, END = 0.20, 0.30, 0.60, 0.85, 3.0
CC = ['Music "{title}" by Kevin MacLeod (incompetech.com)',
      "Licensed under CC BY 4.0, creativecommons.org/licenses/by/4.0",
      "Trimmed and faded for this video"]
LYRIA_CREDIT = ["Original music made for this video with Google Lyria"]


def sh(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode:
        raise SystemExit(f"build: {' '.join(map(str, cmd[:4]))} failed\n{r.stderr[-1500:]}")
    return r


def paths(slug: str):
    film = ROOT / slug
    work = OUT / "work" / slug
    work.mkdir(parents=True, exist_ok=True)
    return film, work, json.loads((film / "film.json").read_text())


_ASR = []


def heard(path: Path) -> str:
    """What a listener hears, by faster-whisper (base). Audio is decoded by ffmpeg."""
    if not _ASR:
        from faster_whisper import WhisperModel
        _ASR.append(WhisperModel("base", device="cpu", compute_type="int8"))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    segs, _ = _ASR[0].transcribe(np.frombuffer(raw, dtype=np.float32), language="en")
    return " ".join(s.text.strip() for s in segs).strip()


def voice(slug: str) -> dict:
    film, work, spec = paths(slug)
    lines = [b["say"] for b in spec["beats"]]
    problems = reel_voice.lint(lines)
    if problems:
        raise SystemExit("build: rewrite the narration\n  " + "\n  ".join(problems))
    takes, t = [], PAD
    beats = []
    for i, b in enumerate(spec["beats"]):
        wav, secs, model = reel_voice.take(b["say"], spec.get("pronunciations") or {}, "Sulafat", OUT / "voice-cache")
        meta = Path(wav).with_suffix(".json")
        m = json.loads(meta.read_text())
        if m.get("heard") is None:
            m["heard"] = heard(Path(wav))
            m["heard_match"] = round(reel_voice.match(b["say"], m["heard"]), 2)
            meta.write_text(json.dumps(m))
        takes.append({"line": b["say"], "path": str(wav), "seconds": secs, "model": model,
                      "heard": m["heard"], "heard_match": m["heard_match"]})
        tail = b.get("tail", LAST_TAIL if i == len(spec["beats"]) - 1 else TAIL)
        vs = t + VO_IN
        ve = vs + secs
        end = max(ve + tail, t + b.get("min", 0))
        beats.append({"start": round(t, 3), "vs": round(vs, 3), "ve": round(ve, 3), "end": round(end, 3)})
        t = end
    timing = {"beats": beats, "endStart": round(t, 3), "total": round(t + END, 3)}
    (work / "timing.json").write_text(json.dumps(timing, indent=1))
    (work / "takes.json").write_text(json.dumps(takes, indent=1))
    (film / "narration.json").write_text(json.dumps(
        {"voice": "Sulafat", "pronunciations": spec.get("pronunciations") or {}, "lines": lines}, indent=1) + "\n")
    for k, tk in enumerate(takes):
        print(f"  beat {k}: {tk['seconds']:.2f}s  match {tk['heard_match']}  heard: {tk['heard']}")
    print(f"  total {timing['total']:.2f}s, words {sum(reel_voice.words(l) for l in lines)}")
    return timing


def stills(slug: str) -> None:
    film, work, spec = paths(slug)
    d = work / "stills"
    shutil.rmtree(d, ignore_errors=True)
    sh(["node", str(HERE / "render.js"), str(film / "film.html"), str(work / "timing.json"), str(d),
        "--stills", "--credit", "|".join(credit(spec["music"]["main"]))], cwd=str(HERE))
    files = sorted(d.glob("still_*.jpg"))
    from PIL import Image
    cols = 6
    rows = -(-len(files) // cols)
    sheet = Image.new("RGB", (cols * 360, rows * 640), (20, 20, 20))
    for i, f in enumerate(files):
        sheet.paste(Image.open(f).resize((360, 640), Image.LANCZOS), ((i % cols) * 360, (i // cols) * 640))
    sheet.save(work / "contact.jpg", quality=88)
    print(f"  {len(files)} stills, {work / 'contact.jpg'}")


def credit(m: dict) -> list[str]:
    if m.get("kind") == "lyria":
        return LYRIA_CREDIT
    if m.get("kind") == "library":
        return [CC[0].format(title=m["title"]), CC[1], CC[2]]
    return []


def bed_for(slug: str, role: str, m: dict, work: Path, need: float) -> tuple[Path, dict]:
    """The music file for this copy, cut to start where the groove does, and its record."""
    if m["kind"] == "library":
        src = MUSIC / m["file"]
        rec = {"source": "library", "title": m["title"], "artist": "Kevin MacLeod", "licence": "CC BY 4.0",
               "url": m["url"], "size_bytes": src.stat().st_size,
               "sha256": hashlib.sha256(src.read_bytes()).hexdigest(), "start_at_seconds": m.get("offset", 0)}
    else:
        src = MUSIC / f"lyria_{slug}_{role}.mp3"
        meta = src.with_suffix(".json")
        if not src.is_file():
            text = fb_music.prompt(m["lane"], 45)
            if m.get("extra"):
                text = fb_music.LANES[m["lane"]] + " " + m["extra"].strip() + " " + fb_music.COMMON.format(seconds=45)
            key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
            if not key:
                raise SystemExit("build: no GEMINI_API_KEY, Lyria can't compose")
            err = ""
            for model in fb_music.MODELS:
                try:
                    src.write_bytes(fb_music.call_lyria(model, text, key))
                    if fb_music.seconds_of(src) >= 15:
                        meta.write_text(json.dumps({"model": model, "lane": m["lane"],
                                                    "prompt_sha": hashlib.sha256(text.encode()).hexdigest()[:16]}))
                        break
                    err = f"{model}: short audio"
                except Exception as e:      # noqa: BLE001
                    err = f"{model}: {type(e).__name__} {str(e)[:120]}"
            else:
                src.unlink(missing_ok=True)
                raise SystemExit(f"build: Lyria failed ({err})")
        info = json.loads(meta.read_text())
        rec = {"source": "lyria", "title": f"Original {m['lane'].replace('_', ' ')} instrumental",
               "artist": "Google Lyria", "model": info["model"], "lane": info["lane"],
               "seconds": round(fb_music.seconds_of(src), 2), "sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
               "start_at_seconds": m.get("offset", 0), "cost_usd": fb_music.COST_USD}
    cut = work / f"bed_{role}.wav"
    off = float(m.get("offset", 0))
    have = fb_music.seconds_of(src) - off
    loop = ["-stream_loop", "-1"] if have < need + 1 else []
    sh(["ffmpeg", "-y", "-v", "error", *loop, "-ss", f"{off}", "-i", str(src), "-t", f"{need + 1:.2f}",
        "-ac", "2", "-ar", "48000", str(cut)])
    return cut, rec


def mix(work: Path, bed: Path, takes: list[dict], timing: dict, name: str) -> dict:
    """deck_reel's own narrated mix: voice at -16 LUFS, music under and ducked, lifted for the end
    card, the whole thing to -14 LUFS. Writes <name>.wav and voice_only.wav into work."""
    tmp = work / f"mix_{name}"
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir()
    starts = [b["vs"] - deck_reel.VO_LEAD for b in timing["beats"]]
    out, level = deck_reel.narrated_mix(tmp, bed, takes, starts, timing["total"], timing["endStart"])
    shutil.copy(out, work / f"{name}.wav")
    shutil.copy(tmp / "voice_only.wav", work / "voice_only.wav")
    if level["voice_over_music_db"] < deck_reel.MIN_VOICE_OVER_MUSIC:
        raise SystemExit(f"build: music only {level['voice_over_music_db']} dB under the voice")
    return level


def encode(frames: Path, audio: Path, out: Path, total: float) -> None:
    sh(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", str(frames / "%05d.jpg"), "-i", str(audio),
        "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-pix_fmt", "yuv420p",
        "-r", str(FPS), "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", str(out)])


def variant_frames(work: Path, main: Path, tail: Path, name: str) -> Path:
    d = work / f"frames_{name}"
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir()
    own = {p.name for p in tail.glob("*.jpg")}
    for p in main.glob("*.jpg"):
        os.symlink(tail / p.name if p.name in own else p, d / p.name)
    return d


def film(slug: str, reuse: bool = False) -> None:
    fdir, work, spec = paths(slug)
    timing = json.loads((work / "timing.json").read_text())
    takes = json.loads((work / "takes.json").read_text())
    total = timing["total"]
    main_m, fb_m = spec["music"]["main"], spec["music"]["facebook"]
    same_fb = fb_m == "same"
    html, tj = str(fdir / "film.html"), str(work / "timing.json")
    main = work / "frames_main"
    n_frames = round(total * FPS)
    if not (reuse and len(list(main.glob("*.jpg"))) == n_frames):
        shutil.rmtree(main, ignore_errors=True)
        sh(["node", str(HERE / "render.js"), html, tj, str(main), "--credit", "|".join(credit(main_m))], cwd=str(HERE))
    tail_from = f"{timing['endStart'] - 0.2:.3f}"
    tails = {}
    for name, cr in ([] if same_fb else [("fb", credit(fb_m))]) + [("vo", [])]:
        d = work / f"tail_{name}"
        if not (reuse and any(d.glob("*.jpg"))):
            shutil.rmtree(d, ignore_errors=True)
            sh(["node", str(HERE / "render.js"), html, tj, str(d), "--from", tail_from, "--credit", "|".join(cr)], cwd=str(HERE))
        tails[name] = d
    bed, rec_main = bed_for(slug, "main", main_m, work, total)
    lv_main = mix(work, bed, takes, timing, "mix_main")
    encode(main, work / "mix_main.wav", fdir / "instagram.mp4", total)
    shutil.copy(fdir / "instagram.mp4", fdir / "tiktok.mp4")
    if same_fb:
        shutil.copy(fdir / "instagram.mp4", fdir / "facebook.mp4")
        rec_fb, lv_fb = rec_main, lv_main
    else:
        bed_fb, rec_fb = bed_for(slug, "facebook", fb_m, work, total)
        lv_fb = mix(work, bed_fb, takes, timing, "mix_fb")
        encode(variant_frames(work, main, tails["fb"], "fb"), work / "mix_fb.wav", fdir / "facebook.mp4", total)
    encode(variant_frames(work, main, tails["vo"], "vo"), work / "voice_only.wav", fdir / "facebook_voice_only.mp4", total)
    sh(["ffmpeg", "-y", "-v", "error", "-i", str(work / "voice_only.wav"), "-c:a", "aac", "-b:a", "128k",
        str(fdir / "voice_stem.m4a")])
    qa = {"slug": slug, "seconds": total, "beats": timing["beats"], "end_card_at": timing["endStart"],
          "voice": {"voice": "Sulafat", "model": sorted({t["model"] for t in takes}),
                    "seconds": round(sum(t["seconds"] for t in takes), 2),
                    "takes": [{"line": t["line"], "heard": t["heard"], "match": t["heard_match"]} for t in takes]},
          "music": {"instagram_tiktok": {**rec_main, **lv_main}, "facebook": {**rec_fb, **lv_fb}},
          "files": {}}
    script = " ".join(t["line"] for t in takes)
    for name in ("instagram.mp4", "tiktok.mp4", "facebook.mp4", "facebook_voice_only.mp4"):
        p = fdir / name
        meta = deck_reel.probe(p)
        v = next(s for s in meta["streams"] if s["codec_type"] == "video")
        got = heard(p)
        qa["files"][name] = {"bytes": p.stat().st_size, "seconds": round(float(meta["format"]["duration"]), 2),
                             "width": v["width"], "height": v["height"], "lufs": deck_reel.loudness(p),
                             "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                             "heard_in_final_mix": got, "words_heard_share": round(reel_voice.match(script, got), 2)}
    (fdir / "qa.json").write_text(json.dumps(qa, indent=1) + "\n")
    for n, f in qa["files"].items():
        print(f"  {n}: {f['bytes'] / 1e6:.1f} MB, {f['seconds']}s, {f['width']}x{f['height']}, {f['lufs']} LUFS, "
              f"heard {f['words_heard_share']:.0%}")
    print(f"  voice over music: main {lv_main['voice_over_music_db']} dB, facebook {lv_fb['voice_over_music_db']} dB")


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    cmd, slug = sys.argv[1], sys.argv[2]
    if cmd in ("voice", "all"):
        voice(slug)
    if cmd in ("stills", "all"):
        stills(slug)
    if cmd in ("film", "all"):
        film(slug)
    if cmd == "audio":               # new music or mix over frames already rendered
        film(slug, reuse=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
