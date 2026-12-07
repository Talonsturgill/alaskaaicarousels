# Alaska AI films, built December 6th, 2026

**8 films ready. Nothing is published.** Every post waits for the owner's yes.

Each film is 1080x1920 with a Gemini TTS voiceover (voice Sulafat), a number-first hook on screen and in the
voice, and its own visual treatment. Every story's date was read on the primary source, and every sentence quoted
in a `sources.json` was checked word for word against the fetched document.

| # | Headline | Source date | Primary source | Length | Music, Instagram and TikTok | Music, Facebook |
|---|---|---|---|---|---|---|
| 1 | 155 million pounds of spawning halibut, and a survey with holes in it | 1 December 2026 | [International Pacific Halibut Commission](https://www.iphc.int/uploads/2026/12/IPHC-2026-IM102-R-Report-of-the-IM102.pdf) | 42s | "Protofunk", Kevin MacLeod, library | Lyria original (disco pop) |
| 2 | 4 Aleutian islands, no people, and a federal plan to remove every rat | Thursday, December 3, 2026 | [U.S. Fish and Wildlife Service](https://www.govinfo.gov/content/pkg/FR-2026-12-03/html/2026-24474.htm) | 42s | "Stringed Disco", Kevin MacLeod, library | Lyria original (pop dance) |
| 3 | 2 million metric tons, the ceiling on Bering Sea groundfish, and the proposed 2027 limits land right on it | Wednesday, December 2, 2026 | [National Marine Fisheries Service](https://www.govinfo.gov/content/pkg/FR-2026-12-02/html/2026-24399.htm) | 43s | "Raving Energy", Kevin MacLeod, library | Lyria original (warm house) |
| 4 | 30 stations, all one federal longline survey covered this year in the Bering Sea and Aleutians | December 1, 2026 | [NOAA Alaska Fisheries Science Center](https://meetings.npfmc.org/CommentReview/DownloadFile?p=236a8b67-1d21-492b-adca-6398424462d0.pdf&fileName=B8%20Costs%20of%20Survey%20Reductions.pdf) | 43s | Lyria original (pop dance) | Lyria original (pop dance) |
| 5 | 5 years of lava at Great Sitkin, and the dome is still growing | 2026-12-04 21:04:33 UTC | [Alaska Volcano Observatory](https://avo.alaska.edu/activity/great-sitkin) | 36s | "EDM Detection Mode", Kevin MacLeod, library | Lyria original (disco pop) |
| 6 | 659 respondents in Alaska's fishing vessel tracking program, and NOAA wants to keep it running | Thursday, December 3, 2026 | [National Oceanic and Atmospheric Administration](https://www.govinfo.gov/content/pkg/FR-2026-12-03/html/2026-24475.htm) | 42s | "Digital Lemonade", Kevin MacLeod, library | Lyria original (warm house) |
| 7 | 20 dogs wanted for a Fairbanks test of an experimental dog dementia drug | Dec. 3, 2026 | [University of Alaska Fairbanks](https://www.uaf.edu/news/testing-whether-a-dogs-nose-knows.php) | 37s | "Who Likes to Party", Kevin MacLeod, library | Lyria original (pop dance) |
| 8 | 10 years, the research permit NOAA's Marine Mammal Laboratory wants for Alaska seals and sea lions | Monday, December 7, 2026 | [National Marine Fisheries Service](https://www.govinfo.gov/content/pkg/FR-2026-12-07/html/2026-24749.htm) | 43s | Lyria original (disco pop) | Lyria original (disco pop) |

## In each film folder

- `instagram.mp4`, `tiktok.mp4` (the same file) and `facebook.mp4` (its own music bed and end-card credit)
- `facebook_voice_only.mp4` and `voice_stem.m4a`, for laying a Meta Sound Collection track under the film
- `captions.json` and `caption_<platform>.txt`, one caption written for each platform
- `sources.json`, the primary URL, the date as printed, the verbatim dated sentence, the day it was read and every claim with its quote
- `narration.json`, `film.json`, `film.html` (the film's own art and motion) and `qa.json` (measured loudness, voice over music, what a speech model heard)
- `music_lyria_*.mp3`, the original Lyria beat or beats made for that film

## Not done as asked

**Meta Sound Collection music on the Facebook copies.** Not done. Meta Sound Collection needs a Facebook login. Loaded in a real browser on December 6th, facebook.com/sound/collection shows 'Log in or sign up' and no track can be downloaded without an account. Each facebook.mp4 instead carries an original Google Lyria instrumental made for that film, which is NOT Meta Sound Collection music. It was chosen because the owner approved Lyria on December 6th after Facebook flagged library tracks. Each film also ships facebook_voice_only.mp4 (voice, no music, no music credit) and voice_stem.m4a, and _engine/remix_facebook.py lays a downloaded Sound Collection track under the film with the same mix in one command.

**Lyria on about 1 in 4.** Done for the Instagram and TikTok copies: 2 of 8 films (04 and 08) carry a Lyria beat, the other 6 a library track. Because of the line above, all 8 Facebook copies carry Lyria, which is more Lyria than 1 in 4 on that platform. 11 Lyria calls were made (about 88 cents at 8 cents a call): 8 beats are in the films and 3 were thrown away and composed again because a voice detector heard something like a voice in them.

**Upbeat pop or dance, a fresh track each film, never two the same in a row.** Done with 8 different beds. The 6 library tracks are Kevin MacLeod titles from incompetech.com (CC BY 4.0) picked for tempo (112 to 129 beats a minute by measurement). They are NOT in assets/reel/music/tracks.json, whose library is mostly calm, so they are not reserved in Talonsturgill/alaska-ai-weekly config/music_reserved.json and this session could not write there. If any of these films posts, add its title to that list. The music log branch claude/music-log-v1 was read and not written, because nothing here is published and the session may push only to its own branch. Since none of these tracks is in the nightly rotation's library, no nightly Reel can land on the same track back to back.

**Listen-check the audio.** Checked by measurement, not by ear. Every file was measured for loudness (all within 0.1 of -14 LUFS), the voice sits 20 to 23 dB over the music while words are spoken, and each finished file was transcribed by a speech model, which heard 89 to 100 percent of the script's words (the misses are place names it spells differently, such as Aleutian and Sitkin). A person should still listen once before posting.

**Stories that are Alaska AI, tech, maritime or science.** All 8 are maritime or science, as the brief favored. None is an AI story. Scouts found no AI or tech event dated December 1st or later that cleared the primary-source bar and had not already been told. One tech candidate (a $1.6 million UAF energy instructor program, December 3rd) was verified and left out as the weakest fit.

**Commit to a new branch, then report.** Committed and pushed to tsturg/adoring-dijkstra-t1f6i1 only. No pull request, no merge, no Upload-Post call, no Gmail draft, no lane ledger written, docs/ not rebuilt.

## Things to know about single stories

- `03-bering-two-million` Proposed numbers. The notice says they can change after the Council's December meeting, which was still under way.
- `04-survey-30-stations` NOAA's document, read on the Council's meeting site where it was filed. No noaa.gov copy was found.
- `05-great-sitkin-dome` A routine weekly update with no change in alert level.
- `07-dog-nose-study` A dated university column that recruits dogs for a pilot. It reports no result.
- `08-seal-permit-10-years` The Federal Register issue is dated December 7th and the signature line December 2nd. Read on December 6th Alaska time, when the issue was already online.

## Checks that ran

- `_engine/check_copy.py`, every caption, narration line and on-screen line through `caption_gate.py`, `voice_mode.py`, `velocity.py` copy rules, `word_ban.py`, `reel_voice.py` lint, `style_lint.py` and the house date and comma rules. Result, 230 strings checked, 0 problems.
- Every quoted sentence in every `sources.json` matched the fetched primary document word for word.
- `dedupe_check.py` and `velocity.py check` found no repeat of a story the brand has told.
- Frames were pulled from the finished files and looked at. Diagrams are labelled as diagrams on screen.

## Rebuild

`python3 films/2026-12-06/_engine/build.py all <slug>` needs `GEMINI_API_KEY`, ffmpeg, Node with Playwright, and the
library tracks downloaded to `out/2026-12-06-films/music/` from the URLs in `manifest.json`.
