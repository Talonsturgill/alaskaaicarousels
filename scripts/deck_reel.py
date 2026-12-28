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
- REAL MUSIC. A Kevin MacLeod track under CC BY 4.0 from assets/reel/music/tracks.json, faded
  and normalised to -14 LUFS (the level Instagram and YouTube play at). Owner, December 5th,
  2026: "start rotating fresh tracks and ... no two posts ever should use like the same track
  back to back." The pick goes through scripts/music_log.py, which every Reel lane shares: the
  longest-unplayed fresh track that differs from the previous Reel, downloaded and checked
  byte for byte against its size. The four files in assets/reel/music are fallbacks for when no
  fresh track downloads. A re-render of the same post keeps its track. The old synth hum
  (assets/reel/signal_bed.m4a) is retired; passing it with --music is ignored.
- A VOICE (owner, December 5th, 2026: "idk why ur not using gemini tts and giving voice to the
  videos"). Every Reel is narrated by Gemini TTS through scripts/reel_voice.py, one line per
  slide from narration.json beside copy.json (or derived from the slides when there is none).
  A slide holds at least as long as its line takes to say plus a breath. THE MIX (owner,
  December 8th, 2026: "the music doesn't like really come in until the end, and like the voice
  is clashing with the music"): the bed plays from the first frame (a track's quiet intro is
  skipped), a sidechain keyed on the voice ducks it about 4 to 5 dB while a word is spoken, a
  4 dB pocket around 2.5 kHz is cut out of it so the words cut through, and it is set so it sits
  18 dB under the voice while the voice speaks (16.5 to 22 allowed) and at least 10 dB under the
  voice in the pauses (owner, December 18th, 2026: "The music is so loud... it's like over the
  voice"), and 2 dB up for the end card. The voice stem is kept beside the render as
  <video>.voice.flac so the sound check at upload measures the voice over the music too. The voice runs through a high-pass at 80 Hz, a small
  presence lift at 3 kHz and light compression. The sum is normalised in two passes to -16 LUFS
  (speech over music, the level the Texas Reels hold too, December 18th, 2026) with the true peak
  under -1.5 dBTP.
- SOUND CHECK AND MOTION CHECK. Every render is listened to by scripts/sound_check.py (with the
  voice stem) and watched by scripts/motion_check.py before it gets a reel.json; any failure exits
  non-zero, so it re-renders and never posts. The verdicts sit in <video>.checks.json. --voice-only-out writes the same video with the voice and no music, for any
  platform that must carry no music (Pinterest, owner, December 3rd, 2026). Every video has a
  Gemini voice (owner, December 6th, 2026): with no key or a failed voice, nothing renders, the
  script exits 3 and the run posts the photo slides in place of the Reel. Beside every Reel it
  writes <video>.reel.json (the video's SHA-256 and its voice), which the upload helper checks.
- AN END CARD with the mark, the site, and the music credit the licence requires. No follow
  line (owner, December 3rd, 2026): it made the publication read like an automation.
- It never edits the artwork and never changes a slide's words.

Usage:
  python3 scripts/deck_reel.py --out reel.mp4 --copy runs/<edition>/copy.json slide-01.webp ...
  python3 scripts/deck_reel.py --out reel.mp4 --lane oneoff --edition 2026-12-05-bitcoin slide-01.webp ...
  python3 scripts/deck_reel.py --out reel.mp4 --copy ... --voice-only-out reel_voice_only.mp4 slide-01.webp ...
  python3 scripts/deck_reel.py --out reel.mp4 --no-voice ...      (previews only)
  python3 scripts/deck_reel.py --selftest
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

REPO = Path(__file__).resolve().parent.parent
MUSIC_DIR = REPO / "assets" / "reel" / "music"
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
NO_VOICE_EXIT = 3        # the Gemini voice failed: no Reel, the photos post instead
TRANSITION = 0.4
END_CARD = 3.2
LUFS = -14.0            # music alone (a preview with no voice)
NARRATED_LUFS = -16.0   # every narrated Reel, velocity and deck (December 18th, 2026: speech over music
                        # sits at -16, the level the Texas Reels hold, so both brands match in the feed)
VOICE_LUFS = -16.0      # the voice stem before the final mix
MUSIC_UNDER_LUFS = -31.0  # retired December 8th, 2026; the bed is set by VOICE_OVER_MUSIC_TARGET
BED_LUFS = -24.0        # the bed before ducking, the level it comes back to in the pauses
# Owner, December 18th, 2026: "The music is so loud... it's like over the voice". 13.5 dB (December
# 8th) with a 6 to 9 dB swell back up in every pause read as music on top of the narration. The
# bed now sits 18 dB under the voice while it speaks and never comes closer than PAUSE_UNDER_VOICE
# between the lines, with a pocket carved out of it where the voice lives (BED_POCKET).
# Owner, December 18th, 2026 (evening): "it feels like the music is just as loud as the voice". The
# posted copies measured 17.5 to 18.3 dB (Demucs, Bluesky), so the bed now sits 23 dB under the voice
# while it speaks (Petersburg's buried bed measured 26 to 30), ducks harder, and stays 13 dB under it
# between the lines.
VOICE_OVER_MUSIC_TARGET = 23.0   # dB the voice sits over the music while it speaks
VOICE_OVER_MUSIC_RANGE = (21.5, 25.5)
PAUSE_UNDER_VOICE = 13.0         # dB the music stays under the voice level in the pauses between lines
STEM_SUFFIX = ".voice.flac"      # the voice stem kept beside every narrated render, for sound_check.py at upload
TRUE_PEAK = -1.5
VOICE_CHAIN = ("highpass=f=80,equalizer=f=3000:t=q:w=1.0:g=2.5,"
               "acompressor=threshold=0.125:ratio=2.5:attack=8:release=120:makeup=1")
BED_EVEN = "acompressor=threshold=0.1:ratio=2:attack=60:release=500:makeup=1"
BED_POCKET = "equalizer=f=2500:t=o:w=1.6:g=-4"   # 4 dB out of the bed where speech is understood
DUCK = "sidechaincompress=threshold=0.05:ratio=3:attack=10:release=350:knee=4:makeup=1"   # about 7 to 9 dB of ducking
START_TOLERANCE = 0.02  # line starts travel rounded to the hundredth; a 20 ms overlap with the 0.3s breath is no clash
VO_LEAD = 0.45          # seconds after a slide lands before its line starts (the swipe is 0.4)
VO_TAIL = 0.7           # seconds of air after the line before the next swipe begins
END_LIFT_DB = 2.0       # the music comes up a touch for the end card (9 dB until December 8th, which
                        # read as "the music doesn't like really come in until the end")
MIN_VOICE_OVER_MUSIC = VOICE_OVER_MUSIC_RANGE[0]
FOLLOW = ""  # retired December 3rd, 2026; --follow is accepted and ignored


def run(cmd: list[str]) -> None:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        tail = "\n".join(proc.stderr.strip().splitlines()[-8:])
        raise SystemExit(f"deck_reel: ffmpeg failed\n{tail}")


def duration(path: Path) -> float:
    try:
        return float(probe(path)["format"]["duration"])
    except (KeyError, ValueError, TypeError):
        return 0.0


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


def fit(holds: list[float], end: float, floor: list[float] | None = None) -> list[float]:
    """Shrink the longer holds evenly if the whole would pass the cap; never below the minimum,
    which for a narrated slide is the time its line takes to say."""
    def total(h):
        return sum(h) + end - TRANSITION * len(h)
    if total(holds) <= MAX_SECONDS:
        return holds
    floor = floor or [COVER_MIN] + [HOLD_MIN] * (len(holds) - 1)
    if total(floor) > MAX_SECONDS:
        raise SystemExit(f"deck_reel: the narration needs {total(floor):.1f}s, over the {MAX_SECONDS:.0f}s cap. "
                         "Shorten the lines in narration.json.")
    room = MAX_SECONDS - end + TRANSITION * len(holds) - sum(floor)
    extra = sum(h - f for h, f in zip(holds, floor))
    k = max(room, 0) / extra if extra > 0 else 0
    return [f + (h - f) * k for h, f in zip(holds, floor)]


def load_tracks() -> list[dict]:
    return json.loads((MUSIC_DIR / "tracks.json").read_text())["tracks"]


def lane_for(copy_path: Path | None, out: Path | None) -> str:
    """deck, agency, roundup, velocity or oneoff, from where the edition lives."""
    where = f"{copy_path or ''} {out or ''}".replace("\\", "/")
    if "-velocity-" in where:
        return "velocity"
    if "/agency/" in where:
        return "agency"
    if "roundup" in where:
        return "roundup"
    if copy_path and copy_path.parent.parent.name == "runs":
        return "deck"
    return "oneoff"


def fetch(track: dict, cache: Path) -> Path | None:
    """The track's audio on disk, or None. Local fallbacks are already here; fresh tracks are
    downloaded from url then mirror and kept only when exactly size_bytes long."""
    if track.get("file"):
        p = MUSIC_DIR / track["file"]
        return p if p.is_file() else None
    cache.mkdir(parents=True, exist_ok=True)
    dst = cache / f"{track['id']}.mp3"
    want = int(track["size_bytes"])
    if dst.is_file() and dst.stat().st_size == want:
        return dst
    for url in [u for u in (track.get("url"), track.get("mirror")) if u]:
        dst.unlink(missing_ok=True)
        origin = "/".join(url.split("/")[:3]) + "/"
        r = subprocess.run(["curl", "-sSL", "--max-time", "120", "-A", "Mozilla/5.0", "-e", origin,
                            "-o", str(dst), url], capture_output=True)
        if r.returncode == 0 and dst.is_file() and dst.stat().st_size == want:
            return dst
        got = dst.stat().st_size if dst.is_file() else 0
        print(f"deck_reel: {track['title']} from {url} gave {got} bytes, want {want}", file=sys.stderr)
    dst.unlink(missing_ok=True)
    return None


def _read_log() -> list[dict]:
    import music_log
    return music_log.read()[1]


def pick_track(tracks: list[dict], edition: str | None, track_id: str | None,
               lane: str = "oneoff", log: bool = True, cache: Path | None = None) -> dict:
    """The track for this post, with its audio on disk at track['path'] and the log outcome at
    track['logged']. Never the previous Reel's track.

    --no-log READS the log and never writes it (2026-12-28 weekly pass). Before, a preview skipped
    the log, so No.144's --no-log animatic mixed Funk City instead of the track the plan had logged
    and its cuts were snapped to. A preview now plays the post's logged track, or the one a real
    pick would choose, and records nothing."""
    import music_log
    edition = edition or "undated"
    cache = cache or REPO / ".tmp" / "reel-music"
    plays, why = [], ""
    try:
        plays = _read_log()
    except music_log.LogUnavailable as e:
        why = str(e)
        if log:
            print(f"deck_reel: music log unreadable ({e}); rotating without it", file=sys.stderr)
    mine = music_log.already(plays, lane, edition) if plays else None
    if mine and mine.startswith("lyria-") and not track_id:
        # The plan-time pick (video_kit.py music) composed this post's Lyria beat already: reuse its file,
        # never pay Lyria twice for one post (December 10th, 2026 spend caps).
        slug = re.sub(r"[^A-Za-z0-9-]+", "-", f"{lane}-{edition}").strip("-")[:80]
        kept = cache / f"lyria-{slug}.mp3"
        if kept.is_file():
            return {"id": mine, "lyria": True, "title": "Original beat", "artist": "Google Lyria", "source": "Lyria",
                    "path": str(kept), "logged": "kept"}
    if not track_id and log and not why and not mine:   # Lyria's turn is read from the log, so no log, no Lyria
        fresh = lyria_track(plays, lane, edition, cache)
        if fresh:
            try:
                fresh["logged"] = music_log.record(lane, edition, fresh["id"])
            except music_log.LogUnavailable as e:
                fresh["logged"] = f"unlogged: {e}"
                print(f"deck_reel: could not record the play ({e})", file=sys.stderr)
            return fresh
    if track_id:
        if not any(t["id"] == track_id for t in tracks):
            raise SystemExit(f"deck_reel: no track {track_id!r} in {MUSIC_DIR / 'tracks.json'}")
        if music_log.previous(plays, lane, edition) == track_id:
            raise SystemExit(f"deck_reel: {track_id} was the previous Reel's track; the owner wants no "
                             "track twice in a row. Leave --track off and let the log pick.")
        order = [t for t in tracks if t["id"] == track_id]
    else:
        order = music_log.choose(tracks, plays, lane, edition)
    misses = 0
    for t in order:
        if not t.get("file") and misses >= 3:
            continue                      # three fresh downloads failed: the network is out, use a fallback
        path = fetch(t, cache)
        if not path:
            misses += 0 if t.get("file") else 1
            continue
        chosen = {**t, "path": str(path), "logged": "off" if not log else ("unlogged: " + why if why else "")}
        if log and not why:
            try:
                chosen["logged"] = music_log.record(lane, edition, t["id"])
            except music_log.StaleChoice:
                return pick_track(tracks, edition, track_id, lane, log, cache)
            except music_log.LogUnavailable as e:
                chosen["logged"] = f"unlogged: {e}"
                print(f"deck_reel: could not record the play ({e})", file=sys.stderr)
        return chosen
    raise SystemExit("deck_reel: no track could be fetched, not even a local fallback")


LYRIA_SECONDS = 90      # asked of Lyria; a shorter beat is looped to the Reel's length in build()


def music_key(lane: str, edition: str | None) -> str:
    """'<YYYY-MM-DD>:<pipeline>' for scripts/fb_music.py, which picks the Lyria sound lane from it."""
    edition = edition or ""
    m = re.search(r"\d{4}-\d{2}-\d{2}", edition)
    day = m.group(0) if m else time.strftime("%Y-%m-%d")
    v = re.search(r"velocity-(\d+)", edition)
    pipeline = f"velocity_{v.group(1)}" if v else lane
    return f"{day}:{pipeline}"


def lyria_track(plays: list[dict], lane: str, edition: str, cache: Path, cfg: dict | None = None,
                maker=None) -> dict | None:
    """A brand new Lyria beat for this post when the rotation says it is Lyria's turn (about one
    Reel in config every), else None. Any failure returns None and a library track plays instead."""
    # Owner, December 17th, 2026: real publicly usable tracks with the attribution in the end credits,
    # never computer-generated backing music. No lane composes a Lyria beat any more (the roundup,
    # deck and agency lanes still drew one in four until December 19th, 2026).
    return None
    import fb_music
    cfg = fb_music.config() if cfg is None else cfg
    if not fb_music.turn(plays, lane, edition, cfg):
        return None
    slug = re.sub(r"[^A-Za-z0-9-]+", "-", f"{lane}-{edition}").strip("-")[:80]
    out = cache / f"lyria-{slug}.mp3"
    rec = (maker or fb_music.make)(music_key(lane, edition), LYRIA_SECONDS, out, cfg=cfg)
    if rec.get("source") != "lyria":
        print(f"deck_reel: Lyria's turn, but {rec.get('why')}; a library track plays instead", file=sys.stderr)
        return None
    digest = hashlib.sha256(out.read_bytes()).hexdigest()[:10]
    return {"id": f"lyria-{slug}-{digest}", "lyria": True, "title": f"Original {rec['lane'].replace('_', ' ')} beat",
            "artist": "Google Lyria", "source": "Lyria", "path": str(out), "lane": rec["lane"],
            "model": rec.get("model"), "seconds": rec.get("seconds"), "cost_usd": rec.get("cost_usd")}


def credit_lines(t: dict) -> list[str]:
    if t.get("lyria"):
        return ["Original music made for this video with Google Lyria"]
    url = t["licence_url"].split("//", 1)[-1].rstrip("/")
    return [f'Music "{t["title"]}" by {t["artist"]} ({t["source"]})',
            f"Licensed under {t['licence']}, {url}",
            "Trimmed and mixed for this video"]


def real_track(track: dict) -> None:
    """Refuse generated music and a track with no licence to credit (owner, December 17th, 2026)."""
    if track.get("lyria") or str(track.get("id", "")).startswith("lyria-"):
        raise SystemExit(f"deck_reel: {track.get('id')} is generated music; every post plays a real, credited track")
    missing = [k for k in ("title", "artist", "source", "licence", "licence_url") if not track.get(k)]
    if missing:
        raise SystemExit(f"deck_reel: track {track.get('id')} has no {', '.join(missing)} to credit")


CREDIT_SECONDS = 3.0    # the film's music credit sits on its last seconds, under the closing bars


def credit_rows(t: dict) -> list[str]:
    """The film's on-screen credit, compact: title, artist, source, licence and the change made
    (the full credit with the licence link rides in every caption and in reel.json)."""
    if t.get("lyria"):
        return credit_lines(t)
    return [f'Music "{t["title"]}" by {t["artist"]}', f"{t['source']}, {t['licence']}, trimmed"]


def credit_strip(track: dict, out: Path) -> None:
    """A transparent 1080x1920 layer with the music credit on a compact dark band at the foot of the
    safe box, laid over the film's closing seconds once the narration is done."""
    # Judge T4 and T5 (2026-12-23-velocity-1, cut round 2): the credit drew 28 px mono at y 1590 to
    # 1700, under the Reels overlay and below reading size. PR #715 moved it to 70 px on a band about
    # y 480 to 1123, which then hid No.141's payoff (the gold cell and its BEDROCK label) from 35.8 s.
    # Now: condensed Archivo at 50 px (about 34 px cap height), two rows, centred in x 120 to 900 and
    # bottom-aligned at y 1248, the foot of the safe box, where the caption rect sits; build_film shows
    # it only after the last caption has cleared, so it covers neither the payoff nor a caption.
    small = font("Archivo-Var.ttf", 50, {"Weight": 650, "Width": 62})
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    left, right, foot, limit = 120, 900, 1248, 750
    def wrap(line: str) -> list[str]:
        out, cur = [], ""
        for word in re.split(r"(?<=/)|\s+", line):
            if not word:
                continue
            joint = "" if cur.endswith("/") or not cur else " "
            if cur and d.textlength(cur + joint + word, font=small) > limit:
                out.append(cur)
                cur = word
            else:
                cur = cur + joint + word
        return out + [cur]

    def keep_names(line: str) -> list[str]:
        # Judge clean_lettering (2026-12-26-velocity-2, cut round 2): a long artist wrapped word by
        # word split "Digi / Hartatak" across rows. A title row that overflows breaks before " by "
        # first, so the artist's name stays on one row.
        if d.textlength(line, font=small) > limit and " by " in line:
            head, tail = line.split(" by ", 1)
            return wrap(head) + wrap("by " + tail)
        return wrap(line)

    rows = [r for line in credit_rows(track) for r in keep_names(line)]
    step = 52
    top = foot - 10 - 46 - step * (len(rows) - 1)   # 46 px: the ascender-to-descender run of a 50 px row
    d.rounded_rectangle([left, top - 4, right, foot], radius=14, fill=(6, 9, 14, 220))
    mid = (left + right) / 2
    for i, row in enumerate(rows):
        d.text((mid - d.textlength(row, font=small) / 2, top - 8 + step * i), row, font=small,
               fill=(232, 235, 240, 255))
    img.save(out)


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
    small = font("JetBrainsMono-Regular.ttf", 26)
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
    y = max(y + 190, 1220)
    for line in credit_lines(track):
        d.text(((W - d.textlength(line, font=small)) / 2, y), line, font=small, fill=(176, 182, 190))
        y += 40
    frame.save(out)


def build(slides: list[Path], out: Path, copy: dict | None = None, track: dict | None = None,
          follow: str = FOLLOW, each: float | None = None, first: float | None = None,
          voice: list[dict] | None = None, voice_note: str = "", narration_source: str = "",
          voice_only_out: Path | None = None) -> dict:
    if not slides:
        raise SystemExit("deck_reel: no slides given")
    Path(str(out) + ".reel.json").unlink(missing_ok=True)   # a failed render leaves no passing facts
    for s in slides:
        if not s.is_file():
            raise SystemExit(f"deck_reel: {s} is missing")
    if copy:
        holds = holds_from_copy(copy, len(slides))
    else:
        holds = [first or DEFAULT_COVER] + [each or DEFAULT_HOLD] * (len(slides) - 1)
    voice = voice if voice and any(v.get("path") for v in voice) else None
    floor = None
    if voice:
        need = [VO_LEAD + v["seconds"] + VO_TAIL if v.get("path") else 0.0 for v in voice]
        need += [0.0] * (len(holds) - len(need))
        holds = [max(h, n) for h, n in zip(holds, need)]
        floor = [max(lo, n) for lo, n in zip([COVER_MIN] + [HOLD_MIN] * (len(holds) - 1), need)]
    holds = fit(holds, END_CARD, floor)
    if track is None:
        track = pick_track(load_tracks(), None, None, log=False)
    real_track(track)
    bed = Path(track["path"]) if track.get("path") else MUSIC_DIR / track["file"]
    with tempfile.TemporaryDirectory(prefix="deck_reel_") as tmp:
        t = Path(tmp)
        reel_seconds = sum(holds) + END_CARD + 2.0
        if track.get("lyria") and duration(bed) < reel_seconds:
            looped = t / "bed_looped.mp3"     # a Lyria beat shorter than the Reel repeats, never cuts out
            run(["ffmpeg", "-y", "-v", "error", "-stream_loop", "-1", "-i", str(bed), "-t",
                 f"{reel_seconds:.3f}", "-c:a", "libmp3lame", "-q:a", "2", str(looped)])
            bed = looped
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
        starts = [0.0]
        for d in durs[:-1]:
            starts.append(starts[-1] + d - TRANSITION)
        level = None
        if voice:
            mix, level = narrated_mix(t, bed, voice, starts, total, reading)
        else:
            mix = music_mix(t, bed, total)
        cmd += ["-i", str(mix)]
        chain.append(f"[{a + 1}:a]anull[a]")
        cmd += ["-filter_complex", ";".join(chain), "-map", "[v]", "-map", "[a]",
                "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                "-tune", "stillimage", "-pix_fmt", "yuv420p", "-r", str(FPS),
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)]
        run(cmd)
        if voice and voice_only_out:
            run(["ffmpeg", "-y", "-v", "error", "-i", str(out), "-i", str(t / "voice_only.wav"),
                 "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                 "-t", f"{total:.3f}", "-movflags", "+faststart", str(voice_only_out)])
        checked = sound_and_motion(out, "film", t / "voice.wav" if voice else None)
        voice_only_check = None
        if voice and voice_only_out:
            # The music-free cut is checked on its own; a failure refuses that cut, not the Reel.
            try:
                sound_and_motion(voice_only_out, "film", voice_only=True)
                voice_only_check = "pass"
            except SystemExit as exc:
                voice_only_check = "fail: " + str(exc).split("\n", 1)[-1].strip()
                print(f"deck_reel: the music-free cut {voice_only_out.name} may not post\n{exc}", file=sys.stderr)
    meta = probe(out)
    v = next(s for s in meta["streams"] if s["codec_type"] == "video")
    dur = float(meta["format"]["duration"])
    facts = {"path": str(out), "seconds": round(dur, 2), "width": v["width"], "height": v["height"],
             "slides": len(slides), "holds": [round(h, 1) for h in holds],
             "audio": any(s["codec_type"] == "audio" for s in meta["streams"]),
             "music": track["title"], "track_id": track["id"], "music_log": track.get("logged", ""),
             "credit": " / ".join(credit_lines(track)), "credit_drawn": True,
             "voice": (f"{voice[0].get('voice') or 'Sulafat'} via {next(v['model'] for v in voice if v.get('path'))}"
                       if voice else ("none: " + (voice_note or "no narration"))),
             "narration_source": narration_source if voice else "",
             "narration": [v.get("line", "") for v in voice] if voice else [],
             "heard": [v.get("heard") for v in voice] if voice else [],
             "voice_seconds": round(sum(v.get("seconds", 0.0) for v in voice), 2) if voice else 0.0}
    facts.update(checked)
    if level:
        facts.update(level)
        mix_problem(level)
    if voice and voice_only_out:
        facts["voice_only_path"] = str(voice_only_out)
        facts["voice_only_check"] = voice_only_check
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


def mix_problem(level: dict) -> None:
    """The music under the voice sits VOICE_OVER_MUSIC_RANGE dB down while it speaks and at least
    PAUSE_UNDER_VOICE dB under the voice level in the pauses, or no Reel."""
    lo, hi = VOICE_OVER_MUSIC_RANGE
    if not lo <= level["voice_over_music_db"] <= hi:
        raise SystemExit(f"deck_reel: the music sits {level['voice_over_music_db']} dB under the voice while it "
                         f"speaks, want {lo:.1f} to {hi:.0f}")
    gap = level.get("pause_under_voice_db")
    if gap is not None and gap < PAUSE_UNDER_VOICE - 0.5:
        raise SystemExit(f"deck_reel: the music comes back up to {gap} dB under the voice between the lines, "
                         f"want at least {PAUSE_UNDER_VOICE:.0f}")


def to_level(src: Path, dst: Path, lufs: float, limit: bool = False) -> None:
    """Measure, then apply one fixed gain so src lands at lufs (no pumping), with a true-peak
    limiter at -1.5 dBTP on a delivery mix. One pass of loudnorm misses by 2 dB on short clips."""
    have = loudness(src)
    gain = (lufs - have) if have is not None else 0.0
    chain = f"volume={gain:.2f}dB"
    if limit:
        chain += ",alimiter=limit=0.84:attack=5:release=60:level=disabled"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-af", chain + ",aresample=48000",
         "-c:a", "pcm_s16le", str(dst)])


def fade_tail(total: float, fade_s) -> str:
    """The bed's closing fade. None is the 2.2 s default; a plan fade of 0 means no fade (2026-12-28
    weekly pass: it read as the default). The bed still gets a 20 ms declick so the cut never clicks."""
    fade = max(2.2 if fade_s is None else float(fade_s), 0.02)
    return f"afade=t=out:st={max(total - fade, 0):.3f}:d={fade:.3f}"


def build_film(film: Path, out: Path, starts: list[float], track: dict, voice: list[dict],
               narration_source: str = "", sfx: list[dict] | None = None, cut: dict | None = None) -> dict:
    """An illustrated film (rendered silent by the Remotion engine, see the velocity lane) with the
    Gemini voice laid at each scene's start and the rotation's music under it. Same mix, same checks
    and the same <video>.reel.json as a slide Reel (owner, December 7th, 2026: velocity posts were
    "very like slideshowy, instead of like illustrative")."""
    if not film.is_file():
        raise SystemExit(f"deck_reel: {film} is missing")
    Path(str(out) + ".reel.json").unlink(missing_ok=True)   # a failed render leaves no passing facts
    meta = probe(film)
    v = next(s for s in meta["streams"] if s["codec_type"] == "video")
    if (v["width"], v["height"]) != (W, H):
        raise SystemExit(f"deck_reel: the film is {v['width']}x{v['height']}, not {W}x{H}")
    total = float(meta["format"]["duration"])
    real_track(track)
    if len(starts) != len(voice):
        raise SystemExit(f"deck_reel: {len(starts)} starts for {len(voice)} narration lines")
    ends = starts[1:] + [total - 1.0]
    short = [f"line {i + 1} needs {round(v_['seconds'] + 0.3, 1)}s, its scene gives {round(e - st, 1)}s"
             for i, (v_, st, e) in enumerate(zip(voice, starts, ends))
             if v_.get("path") and st + v_["seconds"] + 0.3 > e + START_TOLERANCE]
    if short:
        raise SystemExit("deck_reel: re-time the film so every line fits its scene (run --measure for "
                         "each line's length)\n  " + "\n  ".join(short))
    spoken_end = max((st + v_["seconds"] for v_, st in zip(voice, starts) if v_.get("path")), default=0.0)
    reading = min(total - 1.2, spoken_end + 0.5)
    bed = Path(track["path"]) if track.get("path") else MUSIC_DIR / track["file"]
    with tempfile.TemporaryDirectory(prefix="deck_film_") as tmp:
        t = Path(tmp)
        if duration(bed) < total + 1.0:
            looped = t / "bed_looped.mp3"
            run(["ffmpeg", "-y", "-v", "error", "-stream_loop", "-1", "-i", str(bed), "-t",
                 f"{total + 1.0:.3f}", "-c:a", "libmp3lame", "-q:a", "2", str(looped)])
            bed = looped
        if cut is None:
            cut = beat_cut(bed, total)
        strip = t / "credit.png"
        credit_strip(track, strip)
        credited = t / "film_credited.mp4"
        # the credit waits for the last caption to clear (it shares the caption rect; No.141's left at the
        # voice's end + 0.15 s), but holds 1.2 s at least
        credit_from = max(total - CREDIT_SECONDS, min(spoken_end - VO_LEAD + 0.3, total - 1.2), 0.0)
        run(["ffmpeg", "-y", "-v", "error", "-i", str(film), "-i", str(strip), "-filter_complex",
             f"[0:v][1:v]overlay=0:0:enable='gte(t\\,{credit_from:.3f})'[v]", "-map", "[v]", "-an",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", str(credited)])
        source_film, film = film, credited
        mix, level = narrated_mix(t, bed, voice, [st - VO_LEAD for st in starts], total, reading, real_ending=True,
                                  sfx=sfx, cut=cut)
        mux = lambda audio: run(["ffmpeg", "-y", "-v", "error", "-i", str(film), "-i", str(audio), "-map", "0:v",
                                 "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.3f}",
                                 "-movflags", "+faststart", str(out)])
        mux(mix)
        # AAC overshoots a -1.5 dBTP wav on sharp voice transients: by up to a dB on the video kit's
        # first sample, by 2.8 dB on a December 10th film. A plain gain trim that size drops the
        # film under -17 LUFS and sound_check refuses it, so the transients are limited first
        # (oversampled, so the limiter sees inter-sample peaks) and the level is kept. A gain trim
        # is the last resort only when limiting cannot bring the encode under the ceiling.
        peak = true_peak(out)
        if peak is not None and peak > AAC_CEILING:
            limited = t / "mix_limited.wav"
            for ceiling in AAC_LIMITS:
                run(["ffmpeg", "-y", "-v", "error", "-i", str(mix), "-af",
                     f"aresample=192000,alimiter=limit={10 ** (ceiling / 20):.4f}:attack=1:release=40:"
                     f"level=disabled,aresample=48000", "-c:a", "pcm_s16le", str(limited)])
                mux(limited)
                peak = true_peak(out)
                if peak is None or peak <= AAC_CEILING:
                    break
            if peak is not None and peak > AAC_CEILING:
                trimmed = t / "mix_headroom.wav"
                run(["ffmpeg", "-y", "-v", "error", "-i", str(limited), "-af",
                     f"volume={AAC_CEILING - 0.3 - peak:.2f}dB", "-c:a", "pcm_s16le", str(trimmed)])
                mux(trimmed)
        checked = sound_and_motion(out, "film", t / "voice.wav")
    meta = probe(out)
    dur = float(meta["format"]["duration"])
    facts = {"path": str(out), "seconds": round(dur, 2), "width": W, "height": H, "film": str(source_film),
             "slides": 0, "starts": starts,
             "audio": any(s["codec_type"] == "audio" for s in meta["streams"]),
             "music": track["title"], "track_id": track["id"], "music_log": track.get("logged", ""),
             "credit": " / ".join(credit_lines(track)), "credit_drawn": True,
             "credit_from_s": round(credit_from, 2), "credit_drawn_text": " / ".join(credit_rows(track)),
             "voice": f"{voice[0].get('voice') or 'Sulafat'} via {next(x['model'] for x in voice if x.get('path'))}",
             "narration_source": narration_source,
             "narration": [x.get("line", "") for x in voice], "heard": [x.get("heard") for x in voice],
             "voice_seconds": round(sum(x.get("seconds", 0.0) for x in voice), 2)}
    facts.update(level)
    facts.update(checked)
    mix_problem(level)
    if dur > MAX_SECONDS + 0.3:
        raise SystemExit(f"deck_reel: rendered {dur:.1f}s, over the {MAX_SECONDS:.0f}s cap")
    if not facts["audio"]:
        raise SystemExit("deck_reel: the audio did not make it into the film")
    loud = loudness(out)
    facts["lufs"] = loud
    if loud is None or loud < LUFS - 4:
        raise SystemExit(f"deck_reel: the film measured {loud} LUFS, too quiet to hear")
    return facts


def loudnorm_2pass(src: Path, dst: Path, lufs: float = LUFS, tp: float = TRUE_PEAK) -> dict:
    """Two-pass EBU R128 normalisation (owner, December 8th, 2026): measure, then apply the measured
    values in linear mode so the mix keeps its shape and lands on lufs with a true peak under tp."""
    first = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(src), "-af",
                            f"loudnorm=I={lufs}:TP={tp}:LRA=11:print_format=json", "-f", "null", "-"],
                           capture_output=True, text=True)
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", first.stderr)
    if not m:
        raise SystemExit("deck_reel: loudnorm could not measure the mix")
    got = json.loads(m.group(0))
    chain = (f"loudnorm=I={lufs}:TP={tp}:LRA=11:measured_I={got['input_i']}:measured_TP={got['input_tp']}:"
             f"measured_LRA={got['input_lra']}:measured_thresh={got['input_thresh']}:"
             f"offset={got['target_offset']}:linear=true:print_format=summary,aresample=48000")
    run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-af", chain, "-c:a", "pcm_s16le", str(dst)])
    return got


def bed_offset(bed: Path, limit: float = 20.0) -> float:
    """Seconds to skip at the head of a track so the bed is there from the first frame: the first
    moment its momentary loudness comes within 6 dB of the track's median. Some library tracks
    open on a near-silent swell, which is half of how the music read as coming in at the end."""
    import numpy as np
    import sound_check
    x = sound_check.decode(bed)
    if not len(x):
        return 0.0
    head = x[: int((limit + 30.0) * sound_check.RATE)]
    t, mom = sound_check.momentary(sound_check.power(sound_check.kweight(head)))
    audible = mom[mom > -70]
    if not len(audible):
        return 0.0
    want = float(np.median(audible)) - 6.0
    hit = np.nonzero(mom >= want)[0]
    start = float(t[hit[0]]) - 0.4 if len(hit) else 0.0
    return round(min(max(start, 0.0), limit), 2)


def voice_music_levels(voice_wav: Path, music_wav: Path, spans: list) -> dict:
    """K-weighted loudness of the voice and of the music while the voice speaks, and of the music
    in the pauses, from the stems themselves (no estimation)."""
    import sound_check as sc
    v, mu = sc.decode(voice_wav), sc.decode(music_wav)
    n = min(len(v), len(mu))
    v, mu = v[:n], mu[:n]
    speaking = sc._mask(spans, n)
    pauses = ~sc._mask(spans, n, pad=0.4)
    pv, pm = sc.power(sc.kweight(v)), sc.power(sc.kweight(mu))
    pm_pause = pm[pauses]
    return {"voice_lufs": sc.lufs_of(pv[speaking]), "music_under_voice_lufs": sc.lufs_of(pm[speaking]),
            "music_in_pauses_lufs": sc.lufs_of(pm_pause) if len(pm_pause) > sc.RATE // 2 else None}


def ending_offset(bed: Path, total: float) -> float | None:
    """Seconds to skip so the track's own ending lands on the film's last frame (playbook A9, hard:
    "the last 2s hold the track's real ending, never a fade of a sustained section"). The ending is
    the last moment the track is still within 30 dB of its median loudness, so a long reverb tail of
    near silence is not counted. None when the track is too short to cover the film from its head
    offset, and the caller falls back to the fade."""
    import numpy as np
    import sound_check
    x = sound_check.decode(bed)
    if not len(x):
        return None
    t, mom = sound_check.momentary(sound_check.power(sound_check.kweight(x)))
    audible = mom[mom > -70]
    if not len(audible):
        return None
    alive = np.nonzero(mom >= float(np.median(audible)) - 30.0)[0]
    if not len(alive):
        return None
    end = float(t[alive[-1]]) + 0.2
    skip = end - total
    return round(skip, 2) if skip >= bed_offset(bed) else None


DROP_RISE_DB = 3.0       # a downbeat where the next bar is at least this much louder than the last is a drop
KEY_SHARE = 0.4          # with no hook_answered_at_s, the story's line is taken to land 40% of the way in


def track_sections(bed: Path) -> dict:
    """The track's own map, in track seconds: its beats and downbeats, the drops (downbeats where the
    four seconds after are DROP_RISE_DB louder than the four before and sit in the track's loud half),
    where it is first fully in (bed_offset) and where its real ending is."""
    import numpy as np
    import sound_check
    x = sound_check.decode(bed)
    length = len(x) / sound_check.RATE if len(x) else 0.0
    if length < 8:
        return {"length": length, "beats": [], "downbeats": [], "drops": [], "first_in": 0.0, "end": length}
    t, mom = sound_check.momentary(sound_check.power(sound_check.kweight(x)), hop=0.1, win=1.0)
    audible = mom[mom > -70]
    med = float(np.median(audible)) if len(audible) else -99.0
    loud_half = float(np.percentile(audible, 50)) if len(audible) else -99.0
    alive = np.nonzero(mom >= med - 30.0)[0]
    end = float(t[alive[-1]]) + 0.2 if len(alive) else length
    grid = beat_grid(bed, 0.0, length)

    def level(a: float, b: float) -> float:
        m = (t > a) & (t <= b)
        return float(np.mean(mom[m])) if m.any() else -99.0

    drops = []
    for d in grid["downbeats"]:
        if d < 4.0 or d > end - 4.0:
            continue
        after, before = level(d, d + 4.0), level(d - 4.0, d)
        if after - before >= DROP_RISE_DB and after >= loud_half:
            drops.append({"at": round(d, 3), "rise_db": round(after - before, 1)})
    return {"length": round(length, 3), "bpm": grid["bpm"], "beats": grid["beats"], "downbeats": grid["downbeats"],
            "drops": drops, "first_in": bed_offset(bed), "end": round(end, 3), "median_lufs": med,
            "momentary": (t, mom)}


def beat_cut(bed: Path, total: float, key_at: float | None = None) -> dict:
    """How the track is cut to the film (coordinator brief, December 18th, 2026, for T's Gen Z sound
    from free tracks): the film opens on one of the track's beats with the track already in, never a
    fade-up; the track's biggest drop lands on the line that carries the story (the plan's
    hook_answered_at_s, else 40% in); the last bars hold under the end credit and fade out on the
    final frame, or the track's real ending lands there when the cut allows it.
    Returns skip_s (track seconds at the film's first frame), drop_at_s (film seconds, or None),
    real_ending, and fade_s (the closing fade; 0.12 on a real ending)."""
    import numpy as np
    sec = track_sections(bed)
    key = float(key_at) if key_at is not None else round(KEY_SHARE * total, 3)
    beats = sec["beats"]
    bar = 4 * 60.0 / sec["bpm"] if sec.get("bpm") else 2.2
    fade = round(min(max(bar, 1.5), 3.0), 2)

    def opens_in(s: float) -> bool:
        if "momentary" not in sec:
            return True
        t, mom = sec["momentary"]
        m = (t > s) & (t <= s + 1.0)
        return bool(m.any()) and float(np.mean(mom[m])) >= sec["median_lufs"] - 6.0

    def on_beat(s: float) -> float:
        return min(beats, key=lambda b: abs(b - s)) if beats else s

    best = None
    for d in sec["drops"]:
        s = on_beat(d["at"] - key)
        if s < sec["first_in"] - 0.5 or s < 0 or s + total > sec["end"] + 0.5 or not opens_in(s):
            continue
        real = 0.0 <= sec["end"] - (s + total) <= bar
        score = d["rise_db"] + (2.0 if real else 0.0) - abs((d["at"] - s) - key)
        if best is None or score > best[0]:
            best = (score, s, d, real)
    if best:
        _, s, d, real = best
        return {"skip_s": round(s, 3), "drop_at_s": round(d["at"] - s, 3), "drop_rise_db": d["rise_db"],
                "key_at_s": key, "real_ending": real, "fade_s": 0.12 if real else fade, "bpm": sec.get("bpm")}
    # No drop fits: open on the first beat once the track is fully in, and land its real ending when
    # the track is long enough, as before.
    end_skip = ending_offset(bed, total) if sec["length"] >= total + 1.0 else None
    if end_skip is not None:
        return {"skip_s": end_skip, "drop_at_s": None, "key_at_s": key, "real_ending": True, "fade_s": 0.12,
                "bpm": sec.get("bpm")}
    start = sec["first_in"]
    later = [b for b in beats if b >= start - 0.05]
    s = later[0] if later else start
    return {"skip_s": round(s, 3), "drop_at_s": None, "key_at_s": key, "real_ending": False, "fade_s": fade,
            "bpm": sec.get("bpm")}


def narrated_mix(t: Path, bed: Path, voice: list[dict], starts: list[float], total: float,
                 reading: float, real_ending: bool = False, sfx: list[dict] | None = None,
                 cut: dict | None = None) -> tuple[Path, dict]:
    """The voice laid on each slide or scene, the music under it from the first frame, ducked under
    the voice by a sidechain keyed on the voice and back up in the pauses and on the end card, the
    sum normalised in two passes to -16 LUFS with the true peak under -1.5 dBTP (owner, December 8th,
    2026: "the music doesn't like really come in until the end, and like the voice is clashing with
    the music"). Writes voice_only.wav and voice.wav (the stem sound_check.py listens with) too.
    Returns (mix, levels)."""
    import sound_check
    clips = [(v["path"], starts[i] + VO_LEAD) for i, v in enumerate(voice) if v.get("path")]
    cmd = ["ffmpeg", "-y", "-v", "error"]
    for path, _ in clips:
        cmd += ["-i", path]
    parts = []
    for k, (_, at) in enumerate(clips):
        ms = int(round(at * 1000))
        parts.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[c{k}]")
    parts.append("".join(f"[c{k}]" for k in range(len(clips))) +
                 f"amix=inputs={len(clips)}:normalize=0:dropout_transition=0,{VOICE_CHAIN},"
                 f"apad=whole_dur={total:.3f},atrim=0:{total:.3f}[v]")
    raw = t / "voice_raw.wav"
    run(cmd + ["-filter_complex", ";".join(parts), "-map", "[v]", "-c:a", "pcm_f32le", str(raw)])
    voice_wav = t / "voice.wav"
    to_level(raw, voice_wav, VOICE_LUFS)
    spans = sound_check.voiced_spans(sound_check.decode(voice_wav))
    skip = bed_offset(bed)
    tail = f"afade=t=out:st={max(total - 2.2, 0):.3f}:d=2.2"
    if cut is not None:
        # The beat cut (beat_cut): open on a beat, the drop on the story's line, the close on the last frame.
        skip = float(cut["skip_s"])
        tail = fade_tail(total, cut.get("fade_s"))
    elif real_ending:
        end_skip = ending_offset(bed, total)
        if end_skip is not None:
            skip, tail = end_skip, f"afade=t=out:st={max(total - 0.12, 0):.3f}:d=0.12"
    ducked = t / "music_ducked.wav"
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{skip:.3f}", "-stream_loop", "-1", "-i", str(bed), "-i", str(voice_wav), "-filter_complex",
         f"[0:a]atrim=0:{total:.3f},asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo,aresample=48000,"
         f"{BED_EVEN},{BED_POCKET},apad=whole_dur={total:.3f},atrim=0:{total:.3f}[m0];"
         f"[m0]loudnorm=I={BED_LUFS}:TP=-6:LRA=7,aresample=48000[m];"
         f"[m][1:a]{DUCK}[d];"
         f"[d]volume=volume={END_LIFT_DB}dB:enable='gte(t\\,{reading + 0.3:.3f})',"
         f"afade=t=in:d=0.05,{tail}[o]",
         "-map", "[o]", "-c:a", "pcm_f32le", str(ducked)])
    # Set the bed so the voice sits VOICE_OVER_MUSIC_TARGET dB over it while it speaks, measured.
    before = voice_music_levels(voice_wav, ducked, spans)
    gain = (before["voice_lufs"] - before["music_under_voice_lufs"]) - VOICE_OVER_MUSIC_TARGET
    # ...and so the bed never swells closer than PAUSE_UNDER_VOICE to the voice between the lines.
    if before["music_in_pauses_lufs"] is not None:
        gain = min(gain, (before["voice_lufs"] - before["music_in_pauses_lufs"]) - PAUSE_UNDER_VOICE)
    music_wav = t / "music_under.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(ducked), "-af", f"volume={gain:.2f}dB",
         "-c:a", "pcm_f32le", str(music_wav)])
    level = voice_music_levels(voice_wav, music_wav, spans)
    summed = t / "mix_raw.wav"
    if sfx:
        # The plan's sound effects (scripts/sfx_kit.py), each on its visual event, under the voice.
        import sfx_kit
        fx = sfx_kit.track(sfx, total, t / "sfx.wav")
        run(["ffmpeg", "-y", "-v", "error", "-i", str(voice_wav), "-i", str(music_wav), "-i", str(fx), "-filter_complex",
             "[2:a]aresample=48000,aformat=channel_layouts=stereo[f];"
             "[0:a][1:a][f]amix=inputs=3:normalize=0:duration=first[x]", "-map", "[x]", "-c:a", "pcm_f32le", str(summed)])
    else:
        run(["ffmpeg", "-y", "-v", "error", "-i", str(voice_wav), "-i", str(music_wav), "-filter_complex",
             "[0:a][1:a]amix=inputs=2:normalize=0:duration=first[x]", "-map", "[x]", "-c:a", "pcm_f32le", str(summed)])
    mix = t / "mix.wav"
    loudnorm_2pass(summed, mix, NARRATED_LUFS)
    loudnorm_2pass(voice_wav, t / "voice_only.wav", NARRATED_LUFS)
    gap = round(level["voice_lufs"] - level["music_under_voice_lufs"], 1)
    level.update({"voice_over_music_db": gap, "bed_offset_seconds": skip,
                  "real_ending": tail.endswith("d=0.12") or tail.endswith("d=0.120"),
                  "drop_at_s": (cut or {}).get("drop_at_s"),
                  "duck_db": (round(level["music_in_pauses_lufs"] - level["music_under_voice_lufs"], 1)
                              if level["music_in_pauses_lufs"] is not None else None),
                  "pause_under_voice_db": (round(level["voice_lufs"] - level["music_in_pauses_lufs"], 1)
                                           if level["music_in_pauses_lufs"] is not None else None),
                  "voiced": spans, "effects": len(sfx or [])})
    return mix, level


def beat_grid(bed: Path, skip: float, total: float) -> dict:
    """The track's beats and downbeats in film seconds, given the seconds skipped into the track.
    Tempo from the autocorrelation of an onset envelope (spectral flux, 10 ms hops), 70 to 180 BPM;
    phase from the strongest comb of onsets; the downbeat from the beat of the four with the most
    low end. Owner, December 10th, 2026: the kit could not cut on the music, and every film lost
    downbeats_real_ending."""
    import numpy as np
    import sound_check
    x = sound_check.decode(bed, channels=1)[:, 0]
    sr = sound_check.RATE
    hop = sr // 100
    n = len(x) // hop
    if n < 400:
        return {"bpm": None, "beats": [], "downbeats": []}
    frames = x[: n * hop].reshape(n, hop)
    spec = np.abs(np.fft.rfft(frames * np.hanning(hop), axis=1))
    flux = np.maximum(np.diff(np.log1p(spec), axis=0), 0).sum(axis=1)
    flux = np.concatenate([[0.0], flux])
    flux = flux - np.convolve(flux, np.ones(50) / 50, mode="same")
    flux = np.maximum(flux, 0)
    ac = np.correlate(flux, flux, mode="full")[n - 1:]
    lags = np.arange(len(ac))
    lo, hi = int(100 * 60 / 180), int(100 * 60 / 70)
    lag = int(lo + np.argmax(ac[lo:hi + 1] * (1 + 0.15 * np.exp(-((60 * 100 / lags[lo:hi + 1] - 120) / 40) ** 2))))
    period = lag / 100.0
    phases = np.arange(lag)
    score = [flux[p::lag].sum() for p in phases]
    phase = int(phases[int(np.argmax(score))]) / 100.0
    low = np.abs(np.fft.rfft(frames * np.hanning(hop), axis=1))[:, :max(2, int(150 * hop / sr))].sum(axis=1)
    beat_t = np.arange(phase, n / 100.0, period)
    idx = np.clip((beat_t * 100).astype(int), 0, n - 1)
    weights = [low[idx[k::4]].sum() for k in range(4)]
    first_down = int(np.argmax(weights))
    film = lambda t: round(float(t) - skip, 3)
    beats = [film(t) for t in beat_t if 0 <= t - skip <= total]
    downs = [film(t) for t in beat_t[first_down::4] if 0 <= t - skip <= total]
    return {"bpm": round(60.0 / period, 1), "beats": beats, "downbeats": downs}


def music_plan(edition: str, lane: str, total: float, log: bool = True, key_at: float | None = None) -> dict:
    """Pick this post's track now and return what the plan needs to cut on it: track id, BPM, the
    beat cut (beat_cut: where the film enters the track, where its drop lands, how it closes) and the
    beats and downbeats in film seconds. The pick is recorded in the music log, so the final mix
    (pick_track) keeps the same track: a post's own earlier play always comes first. The final mix
    takes skip_s and fade_s from the plan (--music-skip, --music-fade), so it plays this exact cut."""
    track = pick_track(load_tracks(), edition, None, lane=lane, log=log)
    bed = Path(track["path"]) if track.get("path") else MUSIC_DIR / track["file"]
    cut = beat_cut(bed, total, key_at)
    grid = beat_grid(bed, cut["skip_s"], total)
    return {"track_id": track["id"], "title": track.get("title"), "bpm": grid["bpm"], "skip_s": cut["skip_s"],
            "real_ending": cut["real_ending"], "fade_s": cut["fade_s"], "drop_at_s": cut["drop_at_s"],
            "key_at_s": cut["key_at_s"], "beats": grid["beats"], "downbeats": grid["downbeats"],
            "logged": track.get("logged", "")}


def music_mix(t: Path, bed: Path, total: float) -> Path:
    """The music alone (previews with --no-voice): there from the first frame, two-pass to -14 LUFS."""
    skip = bed_offset(bed)
    raw = t / "music_only_raw.wav"
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{skip:.3f}", "-stream_loop", "-1", "-i", str(bed), "-af",
         f"atrim=0:{total:.3f},asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo,aresample=48000,{BED_EVEN},"
         f"apad=whole_dur={total:.3f},atrim=0:{total:.3f},afade=t=in:d=0.05,"
         f"afade=t=out:st={max(total - 2.2, 0):.3f}:d=2.2", "-c:a", "pcm_f32le", str(raw)])
    out = t / "music_only.wav"
    loudnorm_2pass(raw, out)
    return out


def sound_and_motion(video: Path, kind: str, voice_stem: Path | None = None,
                     voice_only: bool = False) -> dict:
    """Listen to and watch the render before anything may post it (owner, December 8th, 2026: "all I
    want is for you to watch and listen to the video before it goes out and make sure it's good").
    Records both verdicts in <video>.checks.json and raises on any failure, so a failed render exits
    non-zero and never gets a reel.json."""
    import motion_check
    import sound_check
    if voice_stem and not voice_only:
        keep_stem(voice_stem, video)
    s = sound_check.check(video, voice=voice_stem, voice_only=voice_only, record_it=True)
    m = motion_check.check(video, kind, sheet=None, record=True)
    problems = [f"sound: {x}" for x in s["failures"]] + [f"motion: {x}" for x in m["failures"]]
    if problems:
        raise SystemExit(f"deck_reel: {video.name} failed its sound and motion check, so it must be re-rendered, "
                         f"never posted:\n  " + "\n  ".join(problems))
    return {"sound_check": "pass", "motion_check": "pass", "contact_sheet": m.get("contact_sheet", ""),
            "motion": m["measurements"], "sound": {k: s["measurements"].get(k) for k in
                                                  ("integrated_lufs", "true_peak_dbtp", "first_second_lufs",
                                                   "longest_silence_seconds", "bed_jump_db", "voice_over_music_db")}}


def keep_stem(stem: Path, video: Path) -> Path:
    """<video>.voice.flac: the voice stem the mix was built on, kept beside the render so the sound
    check at upload listens to the voice against the music (owner, December 18th, 2026). Before this
    the upload check had no stem and never measured the voice over the music."""
    dst = Path(str(video) + STEM_SUFFIX)
    run(["ffmpeg", "-y", "-v", "error", "-i", str(stem), "-c:a", "flac", str(dst)])
    return dst


AAC_CEILING = -1.2   # dBTP an encoded film may reach before its audio is trimmed and encoded again
AAC_LIMITS = (-3.0, -4.5, -6.0)  # dBTP sample ceilings tried in turn before any gain trim


def true_peak(path: Path) -> float | None:
    proc = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-map", "0:a", "-af",
                           "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    m = re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", proc.stderr)
    return float(m[-1]) if m and m[-1] != "-inf" else None


def loudness(path: Path) -> float | None:
    proc = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-map", "0:a", "-af", "ebur128",
                           "-f", "null", "-"], capture_output=True, text=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", proc.stderr)
    return float(m[-1]) if m else None


def synth_beat(path: Path, bpm: float, drop_at: float | None, intro: float, seconds: float = 90.0) -> None:
    """a fake track for the beat-cut test: kicks on the beat (deeper on the downbeat), hats, a pad, a
    near-silent intro and, from drop_at, everything 6 dB up"""
    import wave
    import numpy as np
    sr, per = 48000, 60.0 / bpm
    t = np.arange(int(seconds * sr)) / sr
    a = np.zeros_like(t)
    rng = np.random.default_rng(1)
    k = 0
    while k * per < seconds:
        st = k * per
        i = int(st * sr)
        seg = np.arange(min(int(0.25 * sr), len(t) - i)) / sr
        lvl = (0.5 if drop_at is not None and st >= drop_at else 0.25) * (0.05 if st < intro else 1.0)
        kick = np.sin(2 * np.pi * (55 if k % 4 == 0 else 80) * seg) * np.exp(-seg * 14) * (1.0 if k % 4 == 0 else 0.6)
        a[i:i + len(seg)] += lvl * (kick + rng.normal(size=len(seg)) * np.exp(-seg * 60) * 0.2)
        k += 1
    up = np.where(t >= drop_at, 1.0, 0.5) if drop_at is not None else 0.5
    a += 0.05 * np.sin(2 * np.pi * 220 * t) * up * np.where(t < intro, 0.05, 1.0)
    pcm = (np.clip(a, -1, 1) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.stack([pcm, pcm], 1).tobytes())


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
        tracks = load_tracks()
        # Every Reel is held to the film rules (December 9th, 2026), so a slide Reel is refused.
        try:
            build(slides, t / "slides_as_film.mp4", copy=copy, track=next(tr for tr in tracks if tr.get("file")))
            slide_refused = False
        except SystemExit as exc:
            slide_refused = "motion:" in str(exc) and not Path(str(t / "slides_as_film.mp4") + ".reel.json").exists()
        results.append((slide_refused, "a slide Reel fails the motion check as a film and never gets a reel.json"))
        # The slide renders below test the mix, pacing and facts with the motion verdict stubbed; the
        # stub is removed before the --film cases, which use the real check.
        import motion_check
        real_motion = motion_check.check

        def stubbed(video, kind="auto", sheet=None, record=True):
            rep = {"check": "motion_check", "version": motion_check.VERSION, "kind": "film", "verdict": "pass",
                   "failures": [], "measurements": {}, "contact_sheet": "", "stub": "deck_reel selftest"}
            if record:
                import sound_check
                sound_check.record(Path(video), "motion_check", rep)
            return rep
        motion_check.check = stubbed
        facts = build(slides, t / "reel.mp4", copy=copy, track=next(tr for tr in tracks if tr.get("file")))
        holds = holds_from_copy(copy, 3)
        want = sum(holds) + END_CARD - TRANSITION * 3
        results.append((abs(facts["seconds"] - want) < 0.3 and facts["audio"],
                        f"three slides render to {W}x{H} with music, {facts['seconds']}s (want {want:.1f}s)"))
        results.append((facts["lufs"] is not None and abs(facts["lufs"] - LUFS) < 2.5,
                        f"music lands near {LUFS:.0f} LUFS (measured {facts['lufs']})"))
        results.append((abs(holds[1] - (LEAD + (26 + LABEL_WEIGHT * 4) / WPS)) < 0.01 and holds[2] == HOLD_MAX,
                        f"a 26-word slide holds {holds[1]:.1f}s and a 64-word slide holds the {HOLD_MAX:.0f}s max"))
        # A narrated Reel: speech-like clips stand in for Gemini takes (the selftest spends nothing).
        clips = []
        for i, secs in enumerate([2.0, 7.5, 3.0]):
            c = t / f"vo{i}.wav"
            run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
                 f"sine=frequency=220:duration={secs},volume='0.6+0.4*sin(2*PI*3*t)':eval=frame",
                 "-ar", "24000", "-ac", "1", str(c)])
            clips.append({"line": f"line {i}", "path": str(c), "seconds": secs, "model": "test", "voice": "Sulafat"})
        clips[2] = {"line": "", "path": None, "seconds": 0.0, "model": ""}
        nf = build(slides, t / "reel_vo.mp4", copy=copy, track=next(tr for tr in tracks if tr.get("file")),
                   voice=clips, narration_source="test", voice_only_out=t / "reel_vo_only.mp4")
        results.append((nf["holds"][1] >= round(VO_LEAD + 7.5 + VO_TAIL, 1) - 0.05,
                        f"a slide holds long enough for its line ({nf['holds'][1]}s for a 7.5s line)"))
        results.append((nf["voice_over_music_db"] >= MIN_VOICE_OVER_MUSIC and abs((nf["lufs"] or 0) - NARRATED_LUFS) < 1.0,
                        f"the music sits {nf['voice_over_music_db']} dB under the voice and the narrated mix lands on "
                        f"{NARRATED_LUFS:.0f} LUFS ({nf['lufs']})"))
        vo_only = probe(t / "reel_vo_only.mp4")
        results.append((abs(float(vo_only["format"]["duration"]) - nf["seconds"]) < 0.3
                        and any(x["codec_type"] == "audio" for x in vo_only["streams"]),
                        "the voice-only copy matches the Reel's length"))
        results.append((str(nf.get("voice_only_check", "")).startswith("fail") and "silence" in nf["voice_only_check"],
                        "a music-free cut with a silent slide fails its own sound check and may not post"))
        results.append((nf["sound_check"] == "pass" and nf["motion_check"] == "pass"
                        and VOICE_OVER_MUSIC_RANGE[0] <= nf["voice_over_music_db"] <= VOICE_OVER_MUSIC_RANGE[1]
                        and (nf.get("duck_db") or 0) >= 3 and nf["voiced"],
                        f"the narrated Reel passes sound_check (motion stubbed for this slide mix test): music {nf['voice_over_music_db']} dB "
                        f"under the voice, ducked {nf.get('duck_db')} dB, back up in the pauses"))
        results.append((nf["voice"].startswith("Sulafat") and nf["narration"][2] == "",
                        f"the facts name the voice ({nf['voice']}) and keep a silent slide silent"))
        side = write_facts(t / "reel_vo.mp4", nf)
        sealed = json.loads(side.read_text())
        import upload_post_rest
        item = {"path": str(t / "reel_vo.mp4"), "sha256": sealed["sha256"]}
        silent = write_facts(t / "reel.mp4", facts)
        quiet = {"path": str(t / "reel.mp4"), "sha256": json.loads(silent.read_text())["sha256"]}
        results.append((side.name == "reel_vo.mp4.reel.json" and upload_post_rest.reel_voice_problem(item) is None
                        and "no Gemini voice" in (upload_post_rest.reel_voice_problem(quiet) or ""),
                        "the facts file beside each Reel lets the helper post a voiced Reel and refuse a silent one"))
        env = {k: v for k, v in __import__("os").environ.items() if k not in ("GEMINI_API_KEY", "GOOGLE_API_KEY")}
        (t / "copy.json").write_text(json.dumps(copy))
        (t / "narration.json").write_text(json.dumps({"lines": [
            "Forty residents asked the Mat-Su Assembly for data center limits on Monday night.",
            "No vote was taken and the borough has no rule of its own on the books yet.",
            "The next Assembly meeting is the place to watch for that first vote."]}))
        cold = subprocess.run([sys.executable, str(Path(__file__).resolve()), "--no-log", "--copy", str(t / "copy.json"),
                               "--out", str(t / "cold.mp4"), *map(str, slides)], env=env, capture_output=True, text=True)
        results.append((cold.returncode == NO_VOICE_EXIT and not (t / "cold.mp4").exists()
                        and '"rendered": false' in cold.stdout and "GEMINI_API_KEY" in cold.stdout,
                        f"with no Gemini voice nothing renders and the script exits {NO_VOICE_EXIT} so the photos post"))
        long = fit([COVER_MAX] + [HOLD_MAX] * 14, END_CARD)
        results.append((sum(long) + END_CARD - TRANSITION * 15 <= MAX_SECONDS + 0.01 and min(long[1:]) >= HOLD_MIN,
                        f"a fifteen-slide deck is held under {MAX_SECONDS:.0f}s without dropping below {HOLD_MIN}s"))
        local = [tr for tr in tracks if tr.get("file")]
        fresh = [tr for tr in tracks if not tr.get("file")]
        files_ok = all((MUSIC_DIR / tr["file"]).is_file() and tr.get("fallback") for tr in local)
        # A full-length track: over 3.4 MB, or, where the entry states its seconds, at least 100 seconds
        # at 128 kbps or more (so a short or thin netlabel file never loops or plays dull under a film).
        full = lambda tr: (int(tr.get("size_bytes") or 0) > 3_400_000 or
                           (float(tr.get("seconds") or 0) >= 100
                            and int(tr.get("size_bytes") or 0) / float(tr["seconds"]) >= 16_000))
        sized = all(tr.get("url") and (tr.get("mirror") or tr.get("archive_item"))
                    and full(tr) and not tr.get("fallback") for tr in fresh)
        curated = [tr for tr in fresh if "velocity" in (tr.get("lanes") or [])]
        credit_ok = all(not re.search(r"[;:\u2014]", " ".join(credit_lines(tr))) for tr in tracks)
        ids_ok = len({tr["id"] for tr in tracks}) == len(tracks)
        results.append((files_ok, f"all {len(local)} local fallback files are in assets/reel/music"))
        results.append((sized and len(fresh) >= 12, f"{len(fresh)} fresh tracks each carry a url, a second source "
                        "or an archive.org item, and a size"))
        results.append((credit_ok, "credit lines carry no colon, semicolon or em dash"))
        results.append((ids_ok, "track ids are unique"))
        import music_log
        ps, seq = [], []
        for d in range(1, 15):
            day = f"2026-12-{d:02d}"
            for lane, edition in (("deck", day), ("agency", day), ("roundup", day),
                                  ("velocity", f"{day}-velocity-1"), ("velocity", f"{day}-velocity-2"),
                                  ("velocity", f"{day}-velocity-3")):
                pick = music_log.choose(tracks, ps, lane, edition)[0]["id"]
                ps.append({"lane": lane, "edition": edition, "track": pick})
                seq.append(pick)
        vel = [x for (x, p) in zip(seq, ps) if p["lane"] == "velocity"]
        rest = [x for (x, p) in zip(seq, ps) if p["lane"] != "velocity"]
        cur_ids = {tr["id"] for tr in curated}
        results.append((all(x != y for x, y in zip(seq, seq[1:])) and set(vel) <= cur_ids
                        and len(set(vel[:len(curated)])) == len(curated) and not (set(rest) & cur_ids)
                        and len(set(rest[:len(fresh) - len(curated)])) == len(fresh) - len(curated),
                        f"{len(seq)} Reels across four lanes never repeat back to back, velocity plays only its "
                        f"{len(curated)} curated tracks and every track plays before any repeats in its lane"))
        results.append((lyria_track([], "velocity", "2026-12-07-velocity-1", t / "cache", cfg={"lyria": True, "every": 2},
                                    maker=lambda *a, **k: {"source": "lyria"}) is None,
                        "a velocity post never gets a generated beat"))
        # --no-log reads the log, never writes it (2026-12-28 weekly pass).
        global _read_log
        real_read, wrote = _read_log, []
        pre = next(tr for tr in tracks if tr.get("file"))["id"]
        _read_log = lambda: [{"lane": "deck", "edition": "2026-12-27", "track": pre}]
        real_record, music_log.record = music_log.record, lambda *a_, **k_: wrote.append(a_) or "recorded"
        try:
            peek = pick_track(tracks, "2026-12-27", None, lane="deck", log=False, cache=t / "cache")
        finally:
            music_log.record = real_record
        results.append((peek["id"] == pre and peek["logged"] == "off" and not wrote,
                        f"a --no-log preview plays the post's logged track ({pre}) and records nothing"))
        _read_log = lambda: (_ for _ in ()).throw(music_log.LogUnavailable("offline test"))
        nolane = [subprocess.run([sys.executable, str(Path(__file__).resolve()), *args], env=env,
                                 capture_output=True, text=True)
                  for args in (["--film", "x.mp4", "--starts", "0.5", "--copy", str(t / "copy.json"), "--out", str(t / "nl.mp4")],
                               ["--music-plan", "30", "--edition", "2026-12-27"])]
        results.append((all(r.returncode and "--lane" in r.stderr for r in nolane) and not (t / "nl.mp4").exists(),
                        "a --film mix and a --music-plan pick with no --lane are refused, never logged under velocity"))
        offline = pick_track([dict(tr, url="https://invalid.invalid/x.mp3", mirror="https://invalid.invalid/y.mp3")
                              if not tr.get("file") else tr for tr in tracks],
                             "2026-12-05", None, log=False, cache=t / "cache")
        results.append((bool(offline.get("fallback")), f"with no network a local fallback plays ({offline['title']})"))
        _read_log = real_read
        # No lane composes a Lyria beat, and a render refuses a generated or uncredited track (owner,
        # December 17th, 2026: real tracks, the attribution in the end credits).
        on = {"lyria": True, "every": 1}
        made = []
        composer = lambda *a, **k: made.append(1) or {"source": "lyria"}
        none_made = all(lyria_track([], lane, "2026-12-07", t / "cache", cfg=on, maker=composer) is None
                        for lane in ("deck", "agency", "roundup", "velocity", "oneoff")) and not made
        refused = []
        for bad in ({"id": "lyria-roundup-x", "lyria": True, "title": "Original beat", "artist": "Google Lyria",
                     "source": "Lyria"}, dict(tracks[0], licence="")):
            try:
                build(slides, t / "reel_refused.mp4", copy=copy, track=bad)
            except SystemExit as e:
                refused.append("generated music" in str(e) or "to credit" in str(e))
        results.append((none_made and refused == [True, True],
                        "no lane composes a Lyria beat, and a generated or uncredited track is refused at render"))
        # --film: an illustrated film keeps its own picture and gets the voice at each scene's start.
        motion_check.check = real_motion
        still = t / "still_film.mp4"
        run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"color=c=navy:s={W}x{H}:r={FPS}:d=9",
             "-c:v", "libx264", "-pix_fmt", "yuv420p", str(still)])
        silent = motion_check.make_test_film(t / "film.mp4", shots=3, seconds=3.0, size=(W, H), fps=FPS)
        lines = []
        for i, sec in enumerate((2.2, 2.6)):
            w = t / f"line{i}.wav"
            run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"sine=f={200 + 90 * i}:d={sec}", "-ar", "24000", str(w)])
            lines.append({"line": f"line {i}", "path": str(w), "seconds": sec, "model": "test", "voice": "Sulafat"})
        local = next(tr for tr in tracks if tr.get("file"))
        try:
            build_film(silent, t / "cramped.mp4", [0.5, 2.0], local, lines)
            cramped = False
        except SystemExit:
            cramped = True
        try:
            build_film(still, t / "still_out.mp4", [0.5, 4.0], local, lines)
            refused = False
        except SystemExit as exc:
            refused = "motion:" in str(exc) and not Path(str(t / "still_out.mp4") + ".reel.json").exists()
        results.append((refused, "a still picture with a voice and music is refused as a film and gets no reel.json"))
        ff = build_film(silent, t / "film_out.mp4", [0.5, 4.0], local, lines)
        # The voice-only cut keeps the voice's own pauses, so its fixture's lines sit 0.3 s apart.
        vo_film = build_film(silent, t / "film_vo_src.mp4", [0.5, 3.0], local, lines)
        vo_check = film_voice_only(silent, t / "film_vo_src.mp4", t / "film_vo.mp4")
        vo_streams = probe(t / "film_vo.mp4")["streams"] if (t / "film_vo.mp4").is_file() else []
        results.append((vo_check == "pass" and any(x["codec_type"] == "audio" for x in vo_streams)
                        and abs(float(probe(t / "film_vo.mp4")["format"]["duration"]) - vo_film["seconds"]) < 0.3,
                        f"--voice-only-out with --film writes the music-free cut from the voice stem and checks it ({vo_check})"))
        square_cut(t / "film_out.mp4", t / "film_sq.mp4")
        sq = next(x for x in probe(t / "film_sq.mp4")["streams"] if x["codec_type"] == "video")
        tag_top, cap_bottom = kit_bands()
        results.append(((tag_top, cap_bottom) == (KIT_TAG_TOP, KIT_CAPTION_BOTTOM)
                        and SQUARE_Y + 40 <= tag_top and cap_bottom + 40 <= SQUARE_Y + SQUARE_H
                        and any(x["codec_type"] == "audio" for x in probe(t / "film_sq.mp4")["streams"]),
                        f"the LinkedIn square (y {SQUARE_Y} to {SQUARE_Y + SQUARE_H}) keeps its sound and holds the kit's tag from y {tag_top} "
                        f"and its captions to y {cap_bottom}"))
        # --square-of (2026-12-28 weekly pass): a square in a custom window, cut from the sealed film.
        write_facts(t / "film_out.mp4", ff)
        import contextlib, io as _io
        with contextlib.redirect_stdout(_io.StringIO()):
            square_of(t / "film_out.mp4", t / "film_sq2.mp4", "200:1180")
        import upload_post_rest
        sq2 = t / "film_sq2.mp4"
        sq2_facts = json.loads(Path(str(sq2) + ".reel.json").read_text())
        h2 = hashlib.sha256(sq2.read_bytes()).hexdigest()
        bad_window = [False, False]
        for i, spec in enumerate(("900:1100", "70:900")):
            try:
                square_window(spec)
            except SystemExit:
                bad_window[i] = True
        (t / "film_bare.mp4").write_bytes((t / "film_out.mp4").read_bytes() + b"x")
        try:
            square_of(t / "film_bare.mp4", t / "film_sq3.mp4", None)
            unsealed = False
        except SystemExit as exc:
            unsealed = "sealed" in str(exc) and not (t / "film_sq3.mp4").exists()
        results.append((upload_post_rest.reel_voice_problem({"path": str(sq2), "sha256": h2}) is None
                        and sq2_facts.get("square_window") == [200, 1180] and sq2_facts.get("voice") == ff.get("voice")
                        and all(bad_window) and unsealed,
                        "--square-of cuts a custom-window square the publish helper accepts, refuses a window outside "
                        "the film or under 1080 rows, and refuses a film deck_reel never sealed"))
        # A plan fade of 0 is a 20 ms declick, not the 2.2 s default.
        f0 = build_film(silent, t / "film_f0.mp4", [0.5, 4.0], local, lines,
                        cut={"skip_s": 0.0, "fade_s": 0, "drop_at_s": None, "real_ending": True})
        results.append((f0["audio"] and abs(f0["seconds"] - 9.0) < 0.3 and fade_tail(9.0, 0).endswith("d=0.020")
                        and fade_tail(9.0, None).endswith("d=2.200") and fade_tail(9.0, 1.5).endswith("d=1.500"),
                        "a plan music fade of 0 renders with a 20 ms declick, not the 2.2 s default"))
        results.append((cramped and (sq["width"], sq["height"]) == (1080, 1080) and ff["audio"] and abs(ff["seconds"] - 9.0) < 0.3
                        and ff["voice_over_music_db"] >= MIN_VOICE_OVER_MUSIC and ff["voice"].startswith("Sulafat")
                        and ff["lufs"] is not None and abs(ff["lufs"] - NARRATED_LUFS) < 1.0,
                        f"--film voices an illustrated film at its scene starts and refuses a line that won't fit ({ff['lufs']} LUFS)"))
        # The beat cut: a 90 BPM track with a near-silent 6 s intro and a drop at 40 s.
        drop_track, flat_track = t / "drop.wav", t / "flat.wav"
        synth_beat(drop_track, 90.0, drop_at=40.0, intro=6.0)
        synth_beat(flat_track, 90.0, drop_at=None, intro=6.0)
        bc = beat_cut(drop_track, 45.0, 20.0)
        beats_ = track_sections(drop_track)["beats"]
        results.append((bc["drop_at_s"] is not None and abs(bc["drop_at_s"] - 20.0) <= 0.4
                        and min(abs(b - bc["skip_s"]) for b in beats_) < 0.01 and bc["skip_s"] >= 6.0
                        and 1.5 <= bc["fade_s"] <= 3.0,
                        f"the drop lands on the story's line (20.0 s, got {bc['drop_at_s']}), the film opens on a beat "
                        f"past the quiet intro ({bc['skip_s']} s) and the close fades over a bar ({bc['fade_s']} s)"))
        early = beat_cut(drop_track, 45.0, 38.0)
        results.append((early["drop_at_s"] is None and early["skip_s"] >= 6.0,
                        "a drop that would put the film's start in the quiet intro is passed over, never a fade-up"))
        flat = beat_cut(flat_track, 45.0, 20.0)
        results.append((flat["drop_at_s"] is None and flat["skip_s"] >= 6.0 and flat["real_ending"],
                        "a track with no drop keeps its real ending on the last frame and still skips the quiet intro"))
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
    ap.add_argument("--edition", help="the post's id in the music log; defaults to the copy.json folder name")
    ap.add_argument("--track", help="track id from assets/reel/music/tracks.json; refused if it was the previous Reel's")
    ap.add_argument("--lane", choices=["deck", "agency", "roundup", "velocity", "oneoff"],
                    help="which lane this Reel is for; guessed from --copy and --out")
    ap.add_argument("--no-log", action="store_true", help="previews only: pick without reading or writing the music log")
    ap.add_argument("--music", type=Path, help="retired; the old synth bed is ignored, tracks come from tracks.json")
    ap.add_argument("--follow", default=FOLLOW, help="retired; the end card carries no follow line")
    ap.add_argument("--first", type=float, help="cover seconds when there is no copy.json")
    ap.add_argument("--each", type=float, help="seconds a slide when there is no copy.json")
    ap.add_argument("--voice-only-out", type=Path,
                    help="also write the video with the voice and no music (for Pinterest)")
    ap.add_argument("--no-voice", action="store_true", help="previews only: render without narration")
    ap.add_argument("--film", type=Path, help="a silent illustrated film (1080x1920) to voice and score "
                    "in place of slides; needs --copy beside narration.json and --starts")
    ap.add_argument("--starts", help="with --film: the second each narration line starts, comma separated")
    ap.add_argument("--measure", action="store_true", help="with --film: voice each line (cached) and "
                    "print its seconds so the scenes can be timed to it; renders nothing")
    ap.add_argument("--square-out", type=Path, help="with --film: also write the 1080x1080 LinkedIn cut, "
                    "the window y 70 to 1290 scaled into a square, which holds the kit's labels, tag and captions (the daily film's LinkedIn deliverable)")
    ap.add_argument("--square-window", metavar="Y:H", help="with --square-out or --square-of: the film rows "
                    "the square shows, e.g. 120:1180 (default 70:1220); at least 1080 tall and inside the film")
    ap.add_argument("--square-of", type=Path, metavar="TALL", help="cut --square-out from a film deck_reel already "
                    "voiced and sealed (TALL.reel.json), in --square-window; pays no voice and logs no music")
    ap.add_argument("--sfx", type=Path, help="with --film: a JSON list of sound effects [{at_s, what|kind, gain_db}] "
                    "(scripts/sfx_kit.py) mixed under the voice")
    ap.add_argument("--music-plan", type=float, metavar="SECONDS",
                    help="pick this post's track now (logged, so the final mix keeps it) and print its beat grid "
                         "for a film of SECONDS; needs --edition and --lane")
    ap.add_argument("--key-at", type=float, help="with --music-plan or --film: the film second of the line that "
                    "carries the story (the plan's hook_answered_at_s); the track's drop lands there")
    ap.add_argument("--music-skip", type=float, help="with --film: the plan's music.skip_s, so the mix plays the "
                    "beat cut the plan was timed to")
    ap.add_argument("--music-fade", type=float, help="with --film: the plan's music.fade_s")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.music_plan:
        if not a.edition or not a.lane:
            # No lane default (2026-12-28 weekly pass): a velocity default logged deck plays under velocity.
            raise SystemExit("deck_reel: --music-plan needs --edition and --lane")
        print(json.dumps(music_plan(a.edition, a.lane, a.music_plan, log=not a.no_log,
                                    key_at=a.key_at)))
        return 0
    if a.square_of:
        if not a.square_out:
            ap.error("--square-of needs --square-out")
        return square_of(a.square_of, a.square_out, a.square_window)
    if not a.out:
        ap.error("--out is required")
    if a.film or a.measure:
        return film_main(a)
    if a.music:
        print("deck_reel: --music is retired, using the licensed track library", file=sys.stderr)
    copy = None
    if a.copy:
        copy = json.loads(a.copy.read_text())
    else:
        guess = a.slides[0].parent / "copy.json" if a.slides else None
        if guess and guess.is_file():
            copy = json.loads(guess.read_text())
    edition = a.edition or (a.copy.parent.name if a.copy else (a.slides[0].parent.name if a.slides else None))
    lane = a.lane or lane_for(a.copy, a.out)
    voice, note, source = None, "turned off with --no-voice", ""
    if not a.no_voice:
        import reel_voice
        copy_path = a.copy or (a.slides[0].parent / "copy.json" if a.slides else None)
        plan = reel_voice.load(copy_path, copy, len(a.slides))
        source = plan["source"]
        why = ""
        try:
            voice = reel_voice.voice_all(plan)
            for v in voice:
                v["voice"] = plan.get("voice")
            note = ""
            if not any(v.get("path") for v in voice):
                why = "no line to speak (write narration.json beside copy.json)"
        except reel_voice.VoiceUnavailable as e:
            why = str(e)
        if why:
            # Every video has a Gemini voice (owner, December 6th, 2026). No silent Reel is made, so
            # no music play is logged for it: the run posts the photo slides where photos go
            # ("fallback": "no_voice" on the nightly deck), YouTube skips it, and the report says why.
            print(json.dumps({"path": str(a.out), "voice": f"none: {why}", "rendered": False,
                              "next": "post the photo slides in place of the Reel and log it"}))
            print(f"deck_reel: NO VOICE ({why}). No Reel was rendered. Post the photo slides on Facebook, "
                  "Instagram and TikTok (the nightly deck manifest carries \"fallback\": \"no_voice\"), "
                  "skip YouTube, and put this in the run report.", file=sys.stderr)
            return NO_VOICE_EXIT
    track = pick_track(load_tracks(), edition, a.track, lane=lane, log=not a.no_log)
    facts = build(a.slides, a.out, copy=copy, track=track, follow=a.follow,
                  each=a.each, first=a.first, voice=voice, voice_note=note,
                  narration_source=source, voice_only_out=a.voice_only_out)
    write_facts(a.out, facts)
    if a.voice_only_out and facts.get("voice_only_path") and facts.get("voice_only_check") == "pass":
        write_facts(a.voice_only_out, dict(facts, path=str(a.voice_only_out), music=""))
    print(json.dumps(facts))
    return 0


# The LinkedIn square is cut from the 1080x1920 film. It has to hold what the video kit always draws,
# the corner tag (video-kit/src/PlanFilm.tsx Tag, from y 252) and the caption box (Captions, y 1130 to
# 1234), and the story's labels, which the kit's plans and camera moves put as high as y 150 (the
# December 10th Permanent Fund film's CIRCULAR FINANCING chip and its December 31 calendar). That span
# is taller than 1080, so no plain crop holds it: on December 10th, 2026 a crop from y 420 cut the top
# label off every square's first frame. The square takes the window y 70 to 1290 at full width,
# scales it to 956x1080 and centres it on a blurred, dimmed copy of the same frame.
SQUARE_Y = 70
SQUARE_H = 1220
KIT_TAG_TOP = 252
KIT_CAPTION_BOTTOM = 1234
KIT_FILE = REPO / "video-kit" / "src" / "PlanFilm.tsx"


def kit_bands() -> tuple[int, int]:
    """Read the tag top and the caption box bottom from the kit itself, so a kit layout change that
    would fall outside the square fails the selftest instead of a live post."""
    src = KIT_FILE.read_text()
    tag = re.search(r"const Tag[\s\S]*?<rect[^>]*?y=\{(\d+)\}", src)
    cap = re.search(r"const Captions[\s\S]*?<rect[^>]*?y=\{(\d+)\}[^>]*?height=\{(\d+)\}", src)
    if not tag or not cap:
        raise SystemExit(f"deck_reel: could not read the tag and caption bands from {KIT_FILE}")
    return int(tag.group(1)), int(cap.group(1)) + int(cap.group(2))


def square_filter(y: int = SQUARE_Y, h: int = SQUARE_H) -> str:
    if not (1080 <= h and 0 <= y and y + h <= H):
        raise SystemExit(f"deck_reel: the LinkedIn window y {y} to {y + h} is not inside the 1080x{H} film")
    fw = round(1080 * 1080 / h / 2) * 2
    return (f"[0:v]split[a][b];[a]crop=1080:{h}:0:{y},scale={fw}:1080:flags=lanczos[fg];"
            f"[b]crop=1080:1080:0:{y + (h - 1080) // 2},boxblur=28:2,eq=brightness=-0.07:saturation=0.85[bg];"
            f"[bg][fg]overlay={(1080 - fw) // 2}:0,format=yuv420p[v]")


def square_window(spec: str | None) -> tuple[int, int]:
    """'Y:H' (the film rows the square shows) or None for the default window y 70 to 1290."""
    if not spec:
        return SQUARE_Y, SQUARE_H
    m = re.fullmatch(r"\s*(\d+)\s*:\s*(\d+)\s*", spec)
    if not m:
        raise SystemExit(f"deck_reel: --square-window wants Y:H in film pixels, e.g. 120:1180, not {spec!r}")
    y, h = int(m.group(1)), int(m.group(2))
    square_filter(y, h)            # refuses a window outside the 1080x1920 film or shorter than 1080
    return y, h


def square_of(tall: Path, dst: Path, spec: str | None) -> int:
    """--square-of (2026-12-28 weekly pass): cut the LinkedIn square from a film deck_reel already
    voiced, in any window, and seal it with that film's facts. No voice is paid and no music play is
    logged. Before this a custom window meant a square made beside deck_reel with no sidecar of its
    own (No.145 velocity-1: refused on LinkedIn, X and Telegram until it was re-rendered), or a
    second --film run that logged a stray play (No.146)."""
    import upload_post_rest
    h = hashlib.sha256()
    with open(tall, "rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    why = upload_post_rest.reel_voice_problem({"path": str(tall), "sha256": h.hexdigest()})
    if why:
        raise SystemExit(f"deck_reel: --square-of needs a voiced film deck_reel sealed: {why}")
    facts = json.loads(Path(str(tall) + ".reel.json").read_text())
    facts.pop("sha256", None)
    win = square_window(spec)
    square_cut(tall, dst, *win)
    if Path(str(tall) + STEM_SUFFIX).is_file():
        shutil.copyfile(str(tall) + STEM_SUFFIX, str(dst) + STEM_SUFFIX)
    write_facts(dst, dict(facts, path=str(dst), width=1080, height=1080, square_window=list(win),
                          square_of=str(tall)))
    print(json.dumps({"square": str(dst), "of": str(tall), "window": list(win)}))
    return 0


def film_voice_only(film: Path, out: Path, dst: Path) -> str:
    """--voice-only-out with --film (2026-12-27): the Pinterest cut, the silent film under the voice
    stem the mix kept (<out>.voice.flac), no music, no sound effects and no credit. Before this the
    flag wrote nothing in --film mode, so a producer ran --film a second time to get the cut and that
    run logged a music play the shipped film never used. Returns "pass" or "fail: <why>"; a failure
    refuses this cut, never the Reel."""
    stem = Path(str(out) + STEM_SUFFIX)
    if not stem.is_file():
        return f"fail: no voice stem at {stem.name}"
    dur = float(probe(out)["format"]["duration"])
    run(["ffmpeg", "-y", "-v", "error", "-i", str(film), "-i", str(stem), "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}", "-movflags", "+faststart", str(dst)])
    try:
        sound_and_motion(dst, "film", voice_only=True)
        return "pass"
    except SystemExit as exc:
        print(f"deck_reel: the music-free cut {dst.name} may not post\n{exc}", file=sys.stderr)
        return "fail: " + str(exc).split("\n", 1)[-1].strip()


def square_cut(src: Path, dst: Path, y: int = SQUARE_Y, h: int = SQUARE_H) -> None:
    """LinkedIn routes any video taller than square into its Video tab; square lands in the home
    feed (alaska-ai-weekly dispatch_routine.md, PLATFORMS). The square shows the film's window
    y 70 to 1290, which holds the kit's labels, its tag and its captions (SQUARE_Y above)."""
    run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-filter_complex", square_filter(y, h),
         "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
         "-c:a", "copy", "-movflags", "+faststart", str(dst)])
    v = next(s for s in probe(dst)["streams"] if s["codec_type"] == "video")
    if (v["width"], v["height"]) != (1080, 1080):
        raise SystemExit(f"deck_reel: the LinkedIn cut is {v['width']}x{v['height']}, not 1080x1080")


def film_main(a) -> int:
    """--film and --measure: an illustrated film's voice and music. Never a silent film."""
    import reel_voice
    if not a.measure and not a.lane:
        # No lane default for a mix (2026-12-28 weekly pass). It defaulted to velocity, and the deck
        # runbook's --film line passed none, so No.144's and No.146's deck Reels logged their tracks
        # under lane velocity and the next Reel's rotation read the wrong previous play.
        raise SystemExit("deck_reel: --film needs --lane (deck, agency, roundup, velocity or oneoff), the lane "
                         "the plan-time pick (video_kit.py music) logged this post under")
    if not a.copy:
        raise SystemExit("deck_reel: --film needs --copy (narration.json sits beside it)")
    narration = a.copy.parent / "narration.json"
    if not narration.is_file():
        raise SystemExit(f"deck_reel: write {narration} first, one line per scene")
    n = len(json.loads(narration.read_text()).get("lines") or [])
    plan = reel_voice.load(a.copy, None, n)
    try:
        voice = reel_voice.voice_all(plan)
    except reel_voice.BudgetSpent as e:
        print(f"deck_reel: GEMINI BUDGET SPENT ({e}). Put narration.json back to the locked lines (cached, free) "
              "and run again; ladder event budget_spent. Never a photo post for this.", file=sys.stderr)
        return reel_voice.BUDGET_EXIT
    except reel_voice.VoiceUnavailable as e:
        print(f"deck_reel: NO VOICE ({e}). No film was made; every video has the voice.", file=sys.stderr)
        return NO_VOICE_EXIT
    for v in voice:
        v["voice"] = plan.get("voice")
    if a.measure:
        print(json.dumps({"lines": [{"line": v["line"], "seconds": round(v["seconds"], 2), "heard": v.get("heard")}
                                    for v in voice]}, indent=1))
        return 0
    if not a.starts:
        raise SystemExit("deck_reel: --film needs --starts, one second mark per narration line")
    starts = [float(x) for x in a.starts.split(",") if x.strip()]
    edition = a.edition or a.copy.parent.name
    track = pick_track(load_tracks(), edition, a.track, lane=a.lane, log=not a.no_log)
    sfx = json.loads(a.sfx.read_text()) if a.sfx else None
    cut = None
    if a.music_skip is not None:
        cut = {"skip_s": a.music_skip, "fade_s": 2.2 if a.music_fade is None else a.music_fade, "drop_at_s": None,
               "real_ending": bool(a.music_fade is not None and a.music_fade <= 0.2)}
    elif a.key_at is not None:
        bed = Path(track["path"]) if track.get("path") else MUSIC_DIR / track["file"]
        cut = beat_cut(bed, float(probe(a.film)["format"]["duration"]), a.key_at)
    facts = build_film(a.film, a.out, starts, track, voice, plan["source"], sfx=sfx, cut=cut)
    write_facts(a.out, facts)
    if a.square_out:
        win = square_window(a.square_window)
        square_cut(a.out, a.square_out, *win)
        if Path(str(a.out) + STEM_SUFFIX).is_file():
            shutil.copyfile(str(a.out) + STEM_SUFFIX, str(a.square_out) + STEM_SUFFIX)
        write_facts(a.square_out, dict(facts, path=str(a.square_out), width=1080, height=1080,
                                       square_window=list(win)))
        facts["square_path"] = str(a.square_out)
    if a.voice_only_out:
        Path(str(a.voice_only_out) + ".reel.json").unlink(missing_ok=True)
        facts["voice_only_check"] = film_voice_only(a.film, a.out, a.voice_only_out)
        facts["voice_only_path"] = str(a.voice_only_out)
        if facts["voice_only_check"] == "pass":
            write_facts(a.voice_only_out, dict(facts, path=str(a.voice_only_out), music="", track_id="",
                                               credit="", credit_drawn=False))
    print(json.dumps(facts))
    return 0


def write_facts(video: Path, facts: dict) -> Path:
    """<video>.reel.json beside the video: its SHA-256 and the voice it carries. The upload helper
    (scripts/upload_post_rest.py) refuses a Reel without it or without a voice."""
    h = hashlib.sha256()
    with open(video, "rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    out = Path(str(video) + ".reel.json")
    out.write_text(json.dumps(dict(facts, sha256=h.hexdigest()), indent=2) + "\n")
    return out


if __name__ == "__main__":
    sys.exit(main())
