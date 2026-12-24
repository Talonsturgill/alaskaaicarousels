# Handoff: deck Reel 2026-12-22 (No.142), animatic stage done

Stage: build to the animatic (brief `out/2026-12-22/briefs/5-room-animatic-producer-1.md`). Nothing
published, committed or pushed. No model setting touched. Voice not re-recorded.

## Done and locked
- Animatic: `out/2026-12-22/room/film/animatic.mp4` (29.3 s, 1080x1920). Stem
  `out/2026-12-22/room/film/animatic.mp4.voice.flac`. Reel facts `animatic.mp4.reel.json`, checks
  `animatic.mp4.checks.json` (sound pass, motion pass, film v3).
- `director_room.py submit 2026-12-22 animatic ...` ACCEPTED: event "animatic measured", round now `room`.
- `film_preflight.py --animatic`: estimate 92, bar 92, pass true, hard []. The two lost items are the
  locked voice's (links_but_therefore, pace_pause).
- Track `bathed_in_the_light` (Bathed in the Light, Kevin MacLeod), music_log "kept" (no new play).
  Voice over music 22.3 dB, -16.0 LUFS, true peak -3.1 dBTP. Motion: 9 compositions, dominant 30.5 percent,
  live motion median 5.5 percent.
- Gemini paid takes: 15 of 18, unchanged (every line from cache).
- Kit: `out/2026-12-22/room/film/kit.json` (each plan scene bound to a hidden chip event at the shot's
  peak word; every shot drawn by custom `out/2026-12-22/room/film/custom/D142Film.tsx`, installed with
  `video_kit.py install`). film.json: `out/2026-12-22/room/film/film.json`.
- Panel files: contact sheet `out/2026-12-22/room/film/animatic.sheet.jpg`; frames every 0.5 s
  (0,15,...,870, 878) in `out/2026-12-22/room/film/stills/` with `stills/index.json`.
- Map: s1c locator inset (Alaska outline through akProject, pin at the gazetteer Beaufort Sea point).
  Declaration `out/2026-12-22/room/film/map.json`, `geo_check.py check` says OK.

## Next (what `director_room.py status` prints)
First look: naive-viewer, critic-swipe, critic-craft and fact-checker each write notes alone
(`submit notes ROLE`), room-moderator merges, the director answers (`submit debate`), then the plan is
resubmitted if notes were accepted (and its animatic), then the video-judge scores (`submit score`).

## Open notes (read these)
1. LENGTH, a refusal the kit sheet does not list. `deck_reel` (`build_film`) needs each line's take
   plus 0.3 s to end by the film's length minus 1.0 s. With the room plan's 28.9 s it refused:
   "deck_reel: re-time the film so every line fits its scene (run --measure for each line's length)
   / line 5 needs 5.6s, its scene gives 5.2s". `submit plan` is refused in round animatic ("the room is
   at round 'animatic'; this step belongs to plan or room or render or cut"), so the animatic was built
   from `out/2026-12-22/room/film/scene_plan_29p3.json`: the room plan with ONLY two changes, s5b
   `duration_s` 3.4 to 3.8 (the payoff hold runs 0.4 s longer) and `length_s` 28.9 to 29.3, plus
   change 2 below. It validates clean (0 hard, 0 notes) and preflights at 92. The room is still at
   plan_sha 24f5c539... (28.9 s); `submit animatic` accepted the 29.3 s cut (within 0.5 s). In room
   round, `submit 2026-12-22 plan out/2026-12-22/room/film/scene_plan_29p3.json` (together with any
   accepted notes) before the final render, or the final `voice` step refuses again.
2. SFX GAIN. The first mix measured "the voice sits 20.1 dB over the music while it speaks, want 21 to
   26". Fix: `gain_db: -26` on the four sfx (s1b whoosh, s4a tick, s4b hit, s5b chime) in
   scene_plan_29p3.json. It then measured 22.3 dB. Carry this into the room plan.
3. LOOP. The first animatic lost loops_to_frame_0 (first and last frame differed by about 30, limit 28).
   Fixed in the picture: s1a's road is narrower and lighter, and its sky is lighter, so the loop diff is
   now about 22.
4. `--no-log` left OFF on the voice step on purpose (showrunner and brief). With `--no-log` deck_reel
   skips the log and picks a different track from the one the plan's beat grid was cut to. Without it,
   the log returns this post's own track (`record` answers "kept", no new play). The kit sheet says
   `--no-log` for animatics: it should be corrected for any plan whose music was already logged.
5. Gemini transcript `heard` for line 5 reads "suspected layer" for "lair" (locked voice, same take as
   before). Captions and on-screen text say lair. Flag for the fact-checker's listen, no re-voice taken.
6. For the panel to judge: on the last frames the burned caption shows a seam where two chunks overlap
   ("a lair must stay d" on the sheet's last cell). That is the kit's caption layer, not the art. The s4a
   foreground hood is out of focus on purpose (over the shoulder). The drift (s3d) is a cutaway section
   with a dim hollow, and no on-screen word names it.
7. Hard calls held on screen: 60 M / 120 M on a ruler with no surface and no zero tick (C05). COMMISSION
   ASKED, EVERY 3 DAYS, KEPT WEEKLY only (C16, nothing about impracticable). Operator flies, observer's
   gloved finger finds the seal, no box, tag or overlay on any screen. No drone shadow. Gold only on the
   50 m and 150 m rings and the stake top. The 150 m ring is solved in code so the new route's centerline
   touches it exactly (ROUTE_A in D142Film.tsx). Vehicles and seals are drawn larger than true scale
   under the ILLUSTRATION tag. The 50 m to 150 m ring ratio is exact.

## Gemini takes left
3 for this post (15 of 18 spent). None spent at this stage.
