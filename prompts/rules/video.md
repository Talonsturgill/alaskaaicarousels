# How every Alaska video is planned, checked, voiced and scored

Moved verbatim from `CLAUDE.md` on December 17th, 2026, so that each agent loads only the
rules its work needs. `CLAUDE.md` keeps the house law and a one-line index of every rule
here. Every rule below binds exactly as it did there.

## Director's room and the edit loop (owner, December 8th, 2026, in force December 9th)

Owner, by voice. "actual... producers and directors room where it actually gets planned out. Step
by step, scene by scene, and actually critiqued." "If I have to literally watch every single video
and walk you through all the fixes... what is the really the purpose of you?" "make our automations
so good that I don't have to manually do this shit every goddamn day." "I need a bullshit slideshow
to never be made. I just want it made correctly from the get go... it's not about blocking bad,
it's about creating good." "you need to create editing loops. If something fails, it just needs to
get improved until it passes." "take that dossier and use that to upgrade all of our stuff."

- `knowledge/VIDEO_PLAYBOOK.md` (research in `knowledge/video_playbook/`) is the rubric every Alaska
  video is planned and judged against, in every lane.
- `scripts/scene_plan.py validate plan.json --voice voice_timing.json` enforces voice first. The
  Gemini voice is locked (`scene_plan.py lock`) before a shot is planned, and every shot carries a
  `purpose` and a `camera.angle`, moves on a word, and has its characters act the words they are
  under. Its schema, `config/scene_plan.schema.json`, is the one the kit in `video-kit/` imports.
- `scripts/director_room.py` runs the room as a state machine over `out/<edition>/room/` with the
  agents in `.claude/agents/` (director, critic-swipe, critic-craft, naive-viewer, room-moderator,
  video-judge, fact-checker). `approved <edition>` exits 0 only after the judge passed the plan.
  `cut` is the edit loop. It routes each failure back to the round that owns it and repeats until
  the cut has no hard fail and 85 points or more, up to five review rounds (owner, December 9th),
  three for the deck Reel and velocity (owner, December 16th: "Cap it at three"): at the cap the
  best-scoring cut is released with `released_at_cap`, never held. A plan round with no hard fail
  that can't raise the score (flat, or every lost point in a locked voice) releases the plan at once
  (owner, December 16th: "I need Alaska's reel to be way cheaper").
- `upload_post_rest.upload()` and `scripts/mcp_publish_guard.py` refuse any Alaska video whose
  SHA-256 has no passing verdict. The owner's own ask skips timing and the repeat check, never
  quality. `scripts/motion_check.py` (version 2) holds every Reel, the nightly deck included, to
  the film rules, so a slide Reel fails.
- The nightly deck Reel is a planned coded film through the room, rendered by the kit (see
  `video-kit/README.md` once it is on main) and voiced and mixed by `deck_reel.py --film`, keeping
  the voice, the music rotation, Pinterest silent, the MacLeod credit, the deck format per
  platform, human pace and the story guard. Runs open the room early enough to finish the same day,
  and a blocked video is rebuilt the same day, never skipped.
- `config/owner_rules.json` lists every owner rule with his words, the date, the check and the test
  in `tests/test_owner_rules.py` that replays its failure. A new owner rule lands with its check,
  its registry entry and its test together.
- Self-tests are `python3 scripts/scene_plan.py --self-test`, `python3 scripts/director_room.py --self-test`,
  `python3 tests/test_owner_rules.py`.

## The video is the job, inside a real budget (owner, December 10th, 2026)

After the first standalone velocity night (three stills, 96 paid Gemini takes): "the purpose of this
automation is to make a damn video ... The definition of done is amazing videos, nothing less", "96 Gemini
calls sounds crazy", and "Exiting the loops without success is not an option." So: the kit mixes plan
effects (`scripts/sfx_kit.py`), cuts on the music (`video_kit.py music`, `scene_plan.py snap`), and gives
the payoff its pause (narration.json `pause_before_s`); a velocity film clears `scripts/film_preflight.py`
(92 on everything measurable) before reviewers see it; the room has `revoice`, re-measures a changed
plan's animatic, caps velocity at three rounds and three hours and then releases the best cut; Gemini
takes are capped at 18 a post and 60 a run (`scripts/reel_voice.py`, exit 5 keeps the locked voice); a
gate refusal never becomes a still (`velocity.py ladder`). Films are made by `velocity-producer` agents
from `knowledge/VELOCITY_FILM_CRAFT.md`, and the orchestrator runs every reviewer. Owner rule
`video-is-done`; `tests/test_velocity_no_exit.py` simulates 512 bad-luck runs, each ending in a film.

## Video first and every platform (owner, December 8th, 2026)

"I want, like, video first... here and there is okay" and "No post should ever. skip platforms."
Every Alaska post defaults to a coded, voiced video from the painted library. `scripts/format_mix.py`
lets at most 1 of the last 5 Alaska feed posts on a platform be a still; `upload_post_rest.upload()`
and `velocity.py record` refuse the next one unless a real fallback (no_voice, render_failed) is
named. The nightly deck is the voiced Reel on every feed platform and a pin on Pinterest.
`scripts/platform_coverage.py` reads the delivery claims, history and schedule, and lists every
edition of the last 7 days missing, failed or unknown on any platform, plus each daily film from
`docs/videos/videos.json`, matched to its posts by story. PHASE 13.85 heals the gaps
every run, through the helper, so each lands paced in its own window. A still that is only scheduled
can be replaced by its Reel as a recut (segment 90, `recut.replaces`), only after the still is
cancelled, through `upload_post_rest.py recut-cancel` (the one `DELETE /uploadposts/schedule/<job_id>` this
repository may call, and only for that edition's own scheduled still). A daytime fix is fired with the first
line `COVERAGE FIRING`. Self-tests:
`python3 scripts/format_mix.py --self-test`, `python3 scripts/platform_coverage.py --self-test`.

## Sound check and motion check (owner, December 8th, 2026)

About a Reel the owner said "the music doesn't like really come in until the end, and like the
voice is clashing with the music... I need you to make it so that our automations actually go
through sound check... so that this can't happen" and "all I want is for you to watch and listen
to the video before it goes out and make sure it's good." About a still with a voice laid over it
he said "Why did you take a still image and add a voice on it and music and call it a video?"
Every Alaska video passes `scripts/sound_check.py` (loudness -16 LUFS for a narrated video and -14
with no narration, plus or minus 1 LU, true peak at most -1 dBTP, music there from the first second, no silence over 1.2 seconds, no bed that only comes up at
the end, the voice 15 to 24 dB over the music while it speaks) and `scripts/motion_check.py` (at
least 3 compositions, none over half the picture time, and at least 4 percent of the frame moving
once pan and zoom are removed, so a still under a push fails, and since December 9th every Reel is
held to these film rules, the deck included) plus the video-judge's scored look at the contact sheet
`<video>.sheet.jpg` and a transcript against script comparison, through the director's room, before
it posts. `scripts/deck_reel.py` runs both on every render and exits non-zero on a fail,
`upload_post_rest.upload()` and `scripts/mcp_publish_guard.py` run them before any Alaska video goes
out, and the verdicts sit in `<video>.checks.json` with the video's SHA-256. The mix in
`deck_reel.py` plays the bed from frame 0, ducks it by a sidechain on the voice to about 18 dB under
the voice while it speaks, and normalises in two passes to -16 LUFS at -1.5 dBTP
(-14 for a preview with no voice). A fail re-renders,
never posts. Self-tests `python3 scripts/sound_check.py --self-test`,
`python3 scripts/motion_check.py --self-test`.

## Reel voice (owner, December 5th, 2026)

"idk why ur not using gemini tts and giving voice to the videos." Every Reel `scripts/deck_reel.py`
renders (deck, agency story, weekly roundup, one-off posts) is narrated by Gemini TTS through
`scripts/reel_voice.py`, voice Sulafat, from a `narration.json` the run writes beside the
edition's copy.json. See THE VOICE in `prompts/routine_instructions.md`. The key is
`GEMINI_API_KEY` in the Alaska routine environment. Every video has a voice (owner, December 6th,
2026): with no key or a failed voice deck_reel.py renders nothing and exits 3, the photo slides post
in place of the Reel (the nightly deck manifest says `"fallback": "no_voice"`), YouTube skips it,
and the run report says why. The helper refuses any Reel whose `<video>.reel.json` (written by
deck_reel.py) names no voice. Music stays under the voice. Pinterest gets no music
(`--voice-only-out`). Self-test: `python3 scripts/reel_voice.py --selftest`.

## Reel music rotation (owner, December 5th, 2026)

"I do want you to start rotating fresh tracks and ... no two posts ever should use like the same
track back to back." Every Alaska Reel (daily deck, agency story, weekly roundup, velocity post, any one-off)
takes its music from `scripts/deck_reel.py`, which picks through `scripts/music_log.py`: the
longest-unplayed fresh track in `assets/reel/music/tracks.json` that differs from the previous
Reel, recorded on the branch `claude/music-log-v1`. Never pass `--track`, never mix a Reel's audio
by hand. Fresh tracks download at render time and must match `size_bytes`; the four local files
are fallbacks. Every title in tracks.json is reserved in `Talonsturgill/alaska-ai-weekly`
`config/music_reserved.json` so the film never shares a track with a Reel; add a title there
whenever one is added here. MacLeod credit stays on every platform, Pinterest stays silent.
Self-tests: `python3 scripts/music_log.py --selftest`, `python3 scripts/deck_reel.py --selftest`.

## Lyria in the rotation (owner, December 6th, 2026)

Facebook flagged a MacLeod bed now and then, not every post. The owner heard a Lyria sample and
said "Yeah, it's approved. I don't want to use it for every single post." So about one Reel in
`every` (`config/facebook_music.json`, 4) gets a brand new instrumental that Google Lyria composes
for that one post through `scripts/fb_music.py` (GEMINI_API_KEY, about 8 cents), in one of the
owner's sound lanes, pop dance by default, never trapsoul on a file that reaches LinkedIn. Each beat
gets its own id in the music log, so it is never reused and no track plays twice in a row. A
missing key or a failed call falls back to the next library track. Every platform, Facebook
included, gets the same released Reel with its music. Pinterest stays silent. Set `"lyria": false`
to stop. The film in `Talonsturgill/alaska-ai-weekly` keeps its MacLeod pick.
Self-test: `python3 scripts/fb_music.py --self-test`.

## Maps are geographically correct (owner, December 9th, 2026)

A map put Nikiski on the wrong shore of Cook Inlet. Nikiski is on the east shore, on the Kenai
Peninsula, at 60.69 N 151.29 W (USGS GNIS feature 1416651). Every labeled place on any map, in a
carousel slide, a velocity still, a video-kit film or an SVG, now comes from
`assets/geo/ak-gazetteer.json`, built by `scripts/gazetteer_build.py` from USGS GNIS Domestic Names
(Alaska) and never edited by hand. A place that isn't there is added from GNIS before it is
labeled. Every place is plotted through the map's declared projection, never placed by eye:
`AKGeo.place` in slide code (it writes `window.__akMap`, which `qa.py` checks), a map pin's
`place` in the video kit (prep fills its lon and lat), `geo_check.py plot` for anything else, and a
velocity post records its map in `post.json`'s `map`. `scripts/geo_check.py` refuses a label drawn
away from its projected point, a place not in the gazetteer and a place label printed without its
declaration, and `paid_outputs.refuse_request` refuses an image model asked to paint a map. A map
is code. Owner rule `maps-geographically-correct`, test `test_maps_geographically_correct`.
