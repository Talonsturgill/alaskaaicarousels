#!/usr/bin/env python3
"""Write films/2026-12-06/manifest.json and README.md from each film's own files.

Reads film.json, sources.json, captions.json and qa.json in every film folder, so the manifest
can't say something the files don't. Run after build.py and check_copy.py. Publishes nothing.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
REPO = ROOT.parent.parent
MUSIC = REPO / "out" / "2026-12-06-films" / "music"

NOT_AS_ASKED = [
    {"asked": "Meta Sound Collection music on the Facebook copies",
     "done": "Not done. Meta Sound Collection needs a Facebook login. Loaded in a real browser on December 6th, "
             "facebook.com/sound/collection shows 'Log in or sign up' and no track can be downloaded without an account. "
             "Each facebook.mp4 instead carries an original Google Lyria instrumental made for that film, which is NOT "
             "Meta Sound Collection music. It was chosen because the owner approved Lyria on December 6th after Facebook "
             "flagged library tracks. Each film also ships facebook_voice_only.mp4 (voice, no music, no music credit) and "
             "voice_stem.m4a, and _engine/remix_facebook.py lays a downloaded Sound Collection track under the film with "
             "the same mix in one command."},
    {"asked": "Lyria on about 1 in 4",
     "done": "Done for the Instagram and TikTok copies: 2 of 8 films (04 and 08) carry a Lyria beat, the other 6 a "
             "library track. Because of the line above, all 8 Facebook copies carry Lyria, which is more Lyria than 1 in 4 "
             "on that platform. 11 Lyria calls were made (about 88 cents at 8 cents a call): 8 beats are in the films and "
             "3 were thrown away and composed again because a voice detector heard something like a voice in them."},
    {"asked": "Upbeat pop or dance, a fresh track each film, never two the same in a row",
     "done": "Done with 8 different beds. The 6 library tracks are Kevin MacLeod titles from incompetech.com (CC BY 4.0) "
             "picked for tempo (112 to 129 beats a minute by measurement). They are NOT in assets/reel/music/tracks.json, "
             "whose library is mostly calm, so they are not reserved in Talonsturgill/alaska-ai-weekly "
             "config/music_reserved.json and this session could not write there. If any of these films posts, add its "
             "title to that list. The music log branch claude/music-log-v1 was read and not written, because nothing here "
             "is published and the session may push only to its own branch. Since none of these tracks is in the "
             "nightly rotation's library, no nightly Reel can land on the same track back to back."},
    {"asked": "Listen-check the audio",
     "done": "Checked by measurement, not by ear. Every file was measured for loudness (all within 0.1 of -14 LUFS), the "
             "voice sits 20 to 23 dB over the music while words are spoken, and each finished file was transcribed by a "
             "speech model, which heard 89 to 100 percent of the script's words (the misses are place names it spells "
             "differently, such as Aleutian and Sitkin). A person should still listen once before posting."},
    {"asked": "Stories that are Alaska AI, tech, maritime or science",
     "done": "All 8 are maritime or science, as the brief favored. None is an AI story. Scouts found no AI or tech event "
             "dated December 1st or later that cleared the primary-source bar and had not already been told. One tech "
             "candidate (a $1.6 million UAF energy instructor program, December 3rd) was verified and left out as the "
             "weakest fit."},
    {"asked": "Commit to a new branch, then report",
     "done": "Committed and pushed to tsturg/adoring-dijkstra-t1f6i1 only. No pull request, no merge, no Upload-Post "
             "call, no Gmail draft, no lane ledger written, docs/ not rebuilt."},
]

CAVEATS = {
    "03-bering-two-million": "Proposed numbers. The notice says they can change after the Council's December meeting, which was still under way.",
    "04-survey-30-stations": "NOAA's document, read on the Council's meeting site where it was filed. No noaa.gov copy was found.",
    "05-great-sitkin-dome": "A routine weekly update with no change in alert level.",
    "07-dog-nose-study": "A dated university column that recruits dogs for a pilot. It reports no result.",
    "08-seal-permit-10-years": "The Federal Register issue is dated December 7th and the signature line December 2nd. Read on December 6th Alaska time, when the issue was already online.",
}


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> int:
    films = []
    for d in sorted(p for p in ROOT.iterdir() if (p / "film.json").is_file()):
        spec = json.loads((d / "film.json").read_text())
        src = json.loads((d / "sources.json").read_text())
        qa = json.loads((d / "qa.json").read_text())
        caps = json.loads((d / "captions.json").read_text())
        for role in ("main", "facebook"):                    # keep the Lyria originals with the film
            bed = MUSIC / f"lyria_{d.name}_{role}.mp3"
            if bed.is_file():
                shutil.copy(bed, d / f"music_lyria_{role}.mp3")
        mi, mf = qa["music"]["instagram_tiktok"], qa["music"]["facebook"]

        def music(m: dict) -> dict:
            out = {"kind": "Lyria" if m["source"] == "lyria" else "library", "title": m["title"], "artist": m["artist"],
                   "sha256": m["sha256"], "starts_at_seconds": m.get("start_at_seconds", 0),
                   "voice_over_music_db": m["voice_over_music_db"]}
            if m["source"] == "library":
                out.update(licence="CC BY 4.0", url=m["url"], size_bytes=m["size_bytes"],
                           credit_on_end_card=f'Music "{m["title"]}" by Kevin MacLeod (incompetech.com), licensed under CC BY 4.0')
            else:
                out.update(model=m["model"], lane=m["lane"], credit_on_end_card="Original music made for this video with Google Lyria")
            return out
        films.append({
            "slug": d.name, "headline": spec["headline"],
            "source_date": src["event_date"], "source_date_as_printed": src["date_as_printed"],
            "dated_sentence": src["dated_sentence_verbatim"], "source_url": src["primary_url"],
            "source_owner": src["owner_of_the_news"], "read_on": src["read_on"],
            "seconds": qa["seconds"], "size": "1080x1920",
            "voice": {"status": "Gemini TTS, voice Sulafat, on every line", "model": qa["voice"]["model"],
                      "seconds_spoken": qa["voice"]["seconds"]},
            "music": {"instagram_tiktok": music(mi), "facebook": music(mf), "meta_sound_collection": "not used, needs a Facebook login"},
            "files": {n: {"bytes": f["bytes"], "sha256": f["sha256"], "lufs": f["lufs"], "words_heard_share": f["words_heard_share"]}
                      for n, f in qa["files"].items()},
            "captions": {k: len(v) for k, v in caps.items()},
            "caveat": CAVEATS.get(d.name, ""),
        })
    r = subprocess.run([sys.executable, str(HERE / "check_copy.py")], capture_output=True, text=True)
    copy_line = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else "check_copy did not run"
    manifest = {"build": "One-time film build for Alaska AI, owner approved December 6th, 2026", "published": "nothing",
                "branch": "tsturg/adoring-dijkstra-t1f6i1", "films_ready": len(films), "copy_check": copy_line,
                "story_gate": "event dated December 1st, 2026 or later, with the date read on the primary source",
                "not_done_as_asked": NOT_AS_ASKED, "films": films}
    (ROOT / "manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False) + "\n")

    L = ["# Alaska AI films, built December 6th, 2026", "",
         f"**{len(films)} films ready. Nothing is published.** Every post waits for the owner's yes.", "",
         "Each film is 1080x1920 with a Gemini TTS voiceover (voice Sulafat), a number-first hook on screen and in the",
         "voice, and its own visual treatment. Every story's date was read on the primary source, and every sentence quoted",
         "in a `sources.json` was checked word for word against the fetched document.", "",
         "| # | Headline | Source date | Primary source | Length | Music, Instagram and TikTok | Music, Facebook |",
         "|---|---|---|---|---|---|---|"]
    for i, f in enumerate(films, 1):
        mi, mf = f["music"]["instagram_tiktok"], f["music"]["facebook"]
        tag = lambda m: (f'"{m["title"]}", Kevin MacLeod, library' if m["kind"] == "library" else f'Lyria original ({m["lane"].replace("_", " ")})')
        L.append(f'| {i} | {f["headline"]} | {f["source_date_as_printed"]} | [{f["source_owner"].split(",")[0].split(" (")[0]}]({f["source_url"]}) | '
                 f'{f["seconds"]:.0f}s | {tag(mi)} | {tag(mf)} |')
    L += ["", "## In each film folder", "",
          "- `instagram.mp4`, `tiktok.mp4` (the same file) and `facebook.mp4` (its own music bed and end-card credit)",
          "- `facebook_voice_only.mp4` and `voice_stem.m4a`, for laying a Meta Sound Collection track under the film",
          "- `captions.json` and `caption_<platform>.txt`, one caption written for each platform",
          "- `sources.json`, the primary URL, the date as printed, the verbatim dated sentence, the day it was read and every claim with its quote",
          "- `narration.json`, `film.json`, `film.html` (the film's own art and motion) and `qa.json` (measured loudness, voice over music, what a speech model heard)",
          "- `music_lyria_*.mp3`, the original Lyria beat or beats made for that film", "",
          "## Not done as asked", ""]
    for n in NOT_AS_ASKED:
        L += [f"**{n['asked']}.** {n['done']}", ""]
    L += ["## Things to know about single stories", ""]
    for f in films:
        if f["caveat"]:
            L.append(f"- `{f['slug']}` {f['caveat']}")
    L += ["", "## Checks that ran", "",
          f"- `_engine/check_copy.py`, every caption, narration line and on-screen line through `caption_gate.py`, `voice_mode.py`, "
          f"`velocity.py` copy rules, `word_ban.py`, `reel_voice.py` lint, `style_lint.py` and the house date and comma rules. Result, {copy_line.replace('check_copy: ', '')}.",
          "- Every quoted sentence in every `sources.json` matched the fetched primary document word for word.",
          "- `dedupe_check.py` and `velocity.py check` found no repeat of a story the brand has told.",
          "- Frames were pulled from the finished files and looked at. Diagrams are labelled as diagrams on screen.", "",
          "## Rebuild", "",
          "`python3 films/2026-12-06/_engine/build.py all <slug>` needs `GEMINI_API_KEY`, ffmpeg, Node with Playwright, and the",
          "library tracks downloaded to `out/2026-12-06-films/music/` from the URLs in `manifest.json`.", ""]
    (ROOT / "README.md").write_text("\n".join(L))
    print(f"manifest: {len(films)} films, {copy_line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
