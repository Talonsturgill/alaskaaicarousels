#!/usr/bin/env python3
"""Turn the released deck slides into a vertical Reel people can actually read.

Owner, November 30th, 2026: the daily deck also ships as a short vertical video for Instagram,
Facebook and YouTube Shorts. Thirty days of analytics read that day showed image decks reaching
0 to 10 people each on Instagram and Facebook while Reels from the same accounts reached about
1,200.

Owner, December 2nd, 2026, on the first deck Reels: no background music, and the slides went by
so fast nobody could read them. "If you're going to do that, the videos have to actually be
good." Version 1 held every slide for 3.2 seconds (about 50 words each) under a project-made
synth hum measured at -41 LUFS. This version fixes all three.

What it does:
- READING PACE. Each slide stays up long enough to read it. With --copy (the edition's
  copy.json) the hold comes from the slide's own words at 3.2 words a second plus a second to
  find the text, chart labels counted at 40 percent, 3.5 to 10 seconds a slide, the cover 3 to 5.
  Without it every slide gets 6 seconds. The whole video stays under 88 seconds.
- BIGGER AND STILL. The slide fills the frame at 110 percent of its width (only the outer
  margin is trimmed, never text) and does not move while it is being read. Motion happens only
  between slides, a quick slide-left, so text never shimmers.
- A PROGRESS BAR in the brand gold above the slide shows how much is left.
- ORIGINAL MUSIC. scripts/house_music.py composes a fresh bed for every Reel from the edition
  date and a mood, sized to the video, faded and normalised to -14 LUFS (the level Instagram and
  YouTube play at). Owner, December 3rd, 2026: a deck video on Pinterest was muted for copyright.
  Its bed was a Kevin MacLeod CC BY track, and fingerprint systems on Pinterest, Meta and YouTube
  match his catalogue under other people's claims. No recording, library or third-party track is
  ever used again, so nothing in the audio can match a fingerprint. --track and --music are
  retired and refused.
- AN END CARD with the mark and the site. No follow line (owner, December 3rd, 2026): it made
  the publication read like an automation. No music credit is needed for music we compose.
- It never edits the artwork and never changes a slide's words.

Usage:
  python3 scripts/deck_reel.py --out reel.mp4 --copy runs/<edition>/copy.json slide-01.webp ...
  python3 scripts/deck_reel.py --out reel.mp4 --mood hopeful slide-01.webp ...
  python3 scripts/deck_reel.py --selftest
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import house_music  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
AUDIO_EXT = (".mp3", ".m4a", ".wav", ".ogg", ".aac", ".flac", ".opus")
DECK_MOODS = ("curious", "hopeful", "measured", "curious", "calm")   # rotated by edition date
FONTS = REPO / "assets" / "fonts"

W, H, FPS = 1080, 1920, 30
MAX_SECONDS = 88.0
SCALE = 1.10            # slide width as a share of the frame width; trims 4.5% a side
TOP = 150               # slide top edge, leaves Instagram's top bar clear
BAR_Y, BAR_H, BAR_X = 112, 6, 54
GOLD = (242, 193, 78)
WPS = 3.2               # comfortable on-screen reading speed, words a second
LEAD = 1.0              # seconds to find the text on a new slide
LABEL_WEIGHT = 0.4
HOLD_MIN, HOLD_MAX = 3.5, 10.0
COVER_MIN, COVER_MAX = 3.0, 5.0
DEFAULT_HOLD, DEFAULT_COVER = 6.0, 4.0
TRANSITION = 0.4
END_CARD = 3.2
LUFS = -14.0
FOLLOW = ""  # retired December 3rd, 2026; --follow is accepted and ignored


def run(cmd: list[str]) -> None:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        tail = "\n".join(proc.stderr.strip().splitlines()[-8:])
        raise SystemExit(f"deck_reel: ffmpeg failed\n{tail}")


def probe(path: Path) -> dict:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration:stream=codec_type,width,height", "-of", "json", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def words(text: str | None) -> int:
    return len(re.findall(r"\S+", text or ""))


def holds_from_copy(copy: dict, n: int) -> list[float]:
    """Seconds each slide needs to be read, from the edition's own copy."""
    slides = copy.get("slides") or []
    out = []
    for i in range(n):
        s = slides[i] if i < len(slides) else {}
        core = words(s.get("kicker")) + words(s.get("headline")) + words(s.get("body"))
        labels = sum(words(l) for l in (s.get("labels") or []) if str(l).strip().upper() != "ALASKA.AI")
        need = LEAD + (core + LABEL_WEIGHT * labels) / WPS
        lo, hi = (COVER_MIN, COVER_MAX) if i == 0 else (HOLD_MIN, HOLD_MAX)
        out.append(min(max(need, lo), hi))
    return out


def fit(holds: list[float], end: float) -> list[float]:
    """Shrink the longer holds evenly if the whole would pass the cap; never below the minimum."""
    def total(h):
        return sum(h) + end - TRANSITION * len(h)
    if total(holds) <= MAX_SECONDS:
        return holds
    floor = [COVER_MIN] + [HOLD_MIN] * (len(holds) - 1)
    room = MAX_SECONDS - end + TRANSITION * len(holds) - sum(floor)
    extra = sum(h - f for h, f in zip(holds, floor))
    k = max(room, 0) / extra if extra > 0 else 0
    return [f + (h - f) * k for h, f in zip(holds, floor)]


def pick_track(edition: str | None, mood: str | None = None) -> dict:
    """The score for this edition, composed in house: a seed and a mood, never a recording."""
    seed = (edition or "deck")[:40]
    if mood:
        return {"seed": seed, "mood": house_music.mood_of(mood)}
    try:
        key = dt.date.fromisoformat(seed[:10]).toordinal()
    except ValueError:
        key = int(hashlib.sha1(seed.encode()).hexdigest(), 16)
    return {"seed": seed, "mood": DECK_MOODS[key % len(DECK_MOODS)]}


def third_party_audio() -> list[str]:
    """Audio files under assets/. Every Reel's music is composed, so there must be none."""
    return sorted(str(p.relative_to(REPO)) for p in (REPO / "assets").rglob("*")
                  if p.suffix.lower() in AUDIO_EXT)


def font(name: str, size: int, axes: dict | None = None) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(FONTS / name), size)
    if axes:
        info = f.get_variation_axes()
        names = [a["name"].decode() if isinstance(a["name"], bytes) else a["name"] for a in info]
        f.set_variation_by_axes([axes.get(n, a["default"]) for n, a in zip(names, info)])
    return f


def backdrop(img: Image.Image) -> Image.Image:
    """The slide, cover-scaled to the frame, blurred and darkened."""
    k = max(W / img.width, H / img.height)
    small = img.resize((max(1, int(img.width * k / 8)), max(1, int(img.height * k / 8))), Image.LANCZOS)
    bg = small.filter(ImageFilter.GaussianBlur(6)).resize((int(img.width * k), int(img.height * k)), Image.BICUBIC)
    left, top = (bg.width - W) // 2, (bg.height - H) // 2
    bg = bg.crop((left, top, left + W, top + H))
    return Image.blend(bg, Image.new("RGB", (W, H), (6, 9, 14)), 0.55)


def slide_frame(path: Path, out: Path) -> None:
    img = Image.open(path).convert("RGB")
    frame = backdrop(img)
    sw = round(W * SCALE)
    sh = round(img.height * sw / img.width)
    room = H - TOP - 200                       # keep clear of the caption overlay at the bottom
    if sh > room:                              # a taller-than-4:5 slide is shown whole instead
        sh = room
        sw = round(img.width * sh / img.height)
    fg = img.resize((sw, sh), Image.LANCZOS)
    if sw > W:
        cut = (sw - W) // 2
        fg = fg.crop((cut, 0, cut + W, sh))
        x = 0
    else:
        x = (W - sw) // 2
    frame.paste(fg, (x, TOP))
    frame.save(out)


def wrap(text: str, f: ImageFont.FreeTypeFont, width: int) -> list[str]:
    lines, cur = [], ""
    for w in text.split():
        trial = (cur + " " + w).strip()
        if f.getlength(trial) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def end_frame(last_slide: Path, track: dict, follow: str, out: Path) -> None:
    frame = backdrop(Image.open(last_slide).convert("RGB"))
    frame = Image.blend(frame, Image.new("RGB", (W, H), (6, 9, 14)), 0.35)
    d = ImageDraw.Draw(frame)
    mono_b = font("JetBrainsMono-Bold.ttf", 46)
    mono = font("JetBrainsMono-Medium.ttf", 42)
    y = 520
    mark = "ALASKA.AI"
    star_w = 58
    x0 = (W - d.textlength(mark, font=mono_b) - star_w) / 2
    cx, cy, r = x0 + 20, y + 28, 22            # four-point star, as on the slides
    d.polygon([(cx, cy - r), (cx + r * 0.28, cy - r * 0.28), (cx + r, cy), (cx + r * 0.28, cy + r * 0.28),
               (cx, cy + r), (cx - r * 0.28, cy + r * 0.28), (cx - r, cy), (cx - r * 0.28, cy - r * 0.28)],
              fill=GOLD)
    d.text((x0 + star_w, y), mark, font=mono_b, fill=(240, 240, 236))
    y += 130
    # No follow line on the end card (owner, December 3rd, 2026), whatever --follow says.
    site = "alaskaaihq.com"
    d.text(((W - d.textlength(site, font=mono)) / 2, y), site, font=mono, fill=GOLD)
    frame.save(out)


def build(slides: list[Path], out: Path, copy: dict | None = None, track: dict | None = None,
          follow: str = FOLLOW, each: float | None = None, first: float | None = None) -> dict:
    if not slides:
        raise SystemExit("deck_reel: no slides given")
    for s in slides:
        if not s.is_file():
            raise SystemExit(f"deck_reel: {s} is missing")
    if copy:
        holds = holds_from_copy(copy, len(slides))
    else:
        holds = [first or DEFAULT_COVER] + [each or DEFAULT_HOLD] * (len(slides) - 1)
    holds = fit(holds, END_CARD)
    if track is None:
        track = pick_track(None)
    with tempfile.TemporaryDirectory(prefix="deck_reel_") as tmp:
        t = Path(tmp)
        bed = t / "score.wav"
        planned = sum(holds) + END_CARD - TRANSITION * len(holds)
        score = house_music.render(bed, planned + 1.0, track["seed"], track["mood"])
        frames = []
        for i, s in enumerate(slides):
            p = t / f"f{i:02d}.png"
            slide_frame(s, p)
            frames.append(p)
        endp = t / "end.png"
        end_frame(slides[-1], track, follow, endp)
        frames.append(endp)
        durs = holds + [END_CARD]
        cmd = ["ffmpeg", "-y", "-v", "error"]
        for p, d in zip(frames, durs):
            cmd += ["-loop", "1", "-framerate", str(FPS), "-t", f"{d:.3f}", "-i", str(p)]
        cmd += ["-i", str(bed)]
        a = len(frames)
        chain, last, offset = [], "0:v", 0.0
        for i in range(1, len(frames)):
            offset += durs[i - 1] - TRANSITION
            kind = "fade" if i == len(frames) - 1 else "slideleft"
            chain.append(f"[{last}][{i}:v]xfade=transition={kind}:duration={TRANSITION:.3f}:offset={offset:.3f}[x{i}]")
            last = f"x{i}"
        total = sum(durs) - TRANSITION * (len(frames) - 1)
        reading = offset                           # the end card starts to fade in here
        bw = W - 2 * BAR_X
        chain.append(f"color=c=0x{GOLD[0]:02X}{GOLD[1]:02X}{GOLD[2]:02X}@1.0:s={bw}x{BAR_H}:r={FPS},format=rgba[gold]")
        chain.append(f"color=c=black@0.0:s={bw}x{BAR_H}:r={FPS},format=rgba[clear]")
        chain.append("[gold][clear]hstack=inputs=2[track]")
        chain.append(f"[track]crop=w={bw}:h={BAR_H}:x='{bw}-{bw}*min(t/{reading:.3f}\\,1)':y=0[bar]")
        chain.append(f"[{last}]drawbox=x={BAR_X}:y={BAR_Y}:w={bw}:h={BAR_H}:color=0x464C56:t=fill:"
                     f"enable='lt(t\\,{reading:.3f})'[base]")
        chain.append(f"[base][bar]overlay=x={BAR_X}:y={BAR_Y}:eval=frame:shortest=1:"
                     f"enable='lt(t\\,{reading:.3f})',format=yuv420p[v]")
        chain.append(f"[{a}:a]atrim=0:{total:.3f},asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo,"
                     f"afade=t=in:d=0.8,afade=t=out:st={max(total - 2.2, 0):.3f}:d=2.2,"
                     f"loudnorm=I={LUFS}:TP=-1.5:LRA=11,aresample=48000[a]")
        cmd += ["-filter_complex", ";".join(chain), "-map", "[v]", "-map", "[a]",
                "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                "-tune", "stillimage", "-pix_fmt", "yuv420p", "-r", str(FPS),
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)]
        run(cmd)
    meta = probe(out)
    v = next(s for s in meta["streams"] if s["codec_type"] == "video")
    dur = float(meta["format"]["duration"])
    facts = {"path": str(out), "seconds": round(dur, 2), "width": v["width"], "height": v["height"],
             "slides": len(slides), "holds": [round(h, 1) for h in holds],
             "audio": any(s["codec_type"] == "audio" for s in meta["streams"]),
             "music": score["title"], "music_source": "composed", "mood": score["mood"],
             "credit": score["credit"]}
    if (v["width"], v["height"]) != (W, H):
        raise SystemExit(f"deck_reel: rendered {v['width']}x{v['height']}, not {W}x{H}")
    if dur > MAX_SECONDS + 0.3:
        raise SystemExit(f"deck_reel: rendered {dur:.1f}s, over the {MAX_SECONDS:.0f}s cap")
    if not facts["audio"]:
        raise SystemExit("deck_reel: the music did not make it into the file")
    loud = loudness(out)
    facts["lufs"] = loud
    if loud is None or loud < LUFS - 4:
        raise SystemExit(f"deck_reel: music measured {loud} LUFS, too quiet to hear")
    return facts


def loudness(path: Path) -> float | None:
    proc = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-map", "0:a", "-af", "ebur128",
                           "-f", "null", "-"], capture_output=True, text=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", proc.stderr)
    return float(m[-1]) if m else None


def selftest() -> int:
    if not shutil.which("ffmpeg"):
        print("deck_reel selftest: ffmpeg missing")
        return 1
    results = []
    with tempfile.TemporaryDirectory(prefix="deck_reel_test_") as tmp:
        t = Path(tmp)
        slides = []
        for i, colour in enumerate([(160, 30, 30), (20, 30, 90), (20, 90, 40)]):
            p = t / f"s{i}.png"
            Image.new("RGB", (1080, 1350), colour).save(p)
            slides.append(p)
        copy = {"slides": [{"kicker": "A", "headline": "one two three", "body": ""},
                           {"headline": "x " * 6, "body": "word " * 20, "labels": ["a b c d"]},
                           {"headline": "x " * 4, "body": "word " * 60}]}
        facts = build(slides, t / "reel.mp4", copy=copy, track=pick_track("2026-12-03"))
        holds = holds_from_copy(copy, 3)
        want = sum(holds) + END_CARD - TRANSITION * 3
        results.append((abs(facts["seconds"] - want) < 0.3 and facts["audio"],
                        f"three slides render to {W}x{H} with music, {facts['seconds']}s (want {want:.1f}s)"))
        results.append((facts["lufs"] is not None and abs(facts["lufs"] - LUFS) < 2.5,
                        f"music lands near {LUFS:.0f} LUFS (measured {facts['lufs']})"))
        results.append((abs(holds[1] - (LEAD + (26 + LABEL_WEIGHT * 4) / WPS)) < 0.01 and holds[2] == HOLD_MAX,
                        f"a 26-word slide holds {holds[1]:.1f}s and a 64-word slide holds the {HOLD_MAX:.0f}s max"))
        long = fit([COVER_MAX] + [HOLD_MAX] * 14, END_CARD)
        results.append((sum(long) + END_CARD - TRANSITION * 15 <= MAX_SECONDS + 0.01 and min(long[1:]) >= HOLD_MIN,
                        f"a fifteen-slide deck is held under {MAX_SECONDS:.0f}s without dropping below {HOLD_MIN}s"))
        stray = third_party_audio()
        results.append((not stray, "no recorded or library audio under assets/, every bed is composed"
                        + (f" (found {', '.join(stray)})" if stray else "")))
        results.append((facts["music_source"] == "composed", f"the Reel's music is composed in house ({facts['music']})"))
        days = [pick_track(f"2026-12-0{d}")["mood"] for d in range(1, 5)]
        results.append((len(set(days)) >= 3, f"four days in a row get varied moods ({', '.join(days)})"))
    for ok, line in results:
        print(f"  {'ok' if ok else 'FAIL'}   {line}")
    good = all(ok for ok, _ in results)
    print("deck_reel selftest: " + ("clean" if good else "FAILED"))
    return 0 if good else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slides", nargs="*", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--copy", type=Path, help="the edition's copy.json, sets reading time per slide")
    ap.add_argument("--edition", help="edition date, seeds the score; defaults to the copy.json folder name")
    ap.add_argument("--mood", help="hopeful, curious, measured or calm; defaults to a rotation by date")
    ap.add_argument("--track", help="retired and ignored; music is composed in house")
    ap.add_argument("--music", type=Path, help="retired and ignored; music is composed in house")
    ap.add_argument("--follow", default=FOLLOW, help="retired; the end card carries no follow line")
    ap.add_argument("--first", type=float, help="cover seconds when there is no copy.json")
    ap.add_argument("--each", type=float, help="seconds a slide when there is no copy.json")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.out:
        ap.error("--out is required")
    if a.music or a.track:
        print("deck_reel: --music and --track are retired. Third-party music gets videos muted for "
              "copyright (Pinterest, December 3rd, 2026). The score is composed in house.", file=sys.stderr)
    copy = None
    if a.copy:
        copy = json.loads(a.copy.read_text())
    else:
        guess = a.slides[0].parent / "copy.json" if a.slides else None
        if guess and guess.is_file():
            copy = json.loads(guess.read_text())
    edition = a.edition or (a.copy.parent.name if a.copy else (a.slides[0].parent.name if a.slides else None))
    track = pick_track(edition, a.mood)
    print(json.dumps(build(a.slides, a.out, copy=copy, track=track, follow=a.follow,
                           each=a.each, first=a.first)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
