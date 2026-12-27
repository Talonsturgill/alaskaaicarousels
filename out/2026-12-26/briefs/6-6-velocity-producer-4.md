# Deck Reel, edition 2026-12-26: apply the plan judge's fixes, then render the final cut
Repo /home/user/alaskaaicarousels, run folder out/2026-12-26. Kit sheet knowledge/PRODUCER_KIT.md. New agent, one stage, then end. Never publish, commit, push or start agents. Voice locked: no Gemini takes, no re-voice.
Read: tail of room/handoff.md, room/plan_score.json (all evidence and fixes), room/r2_fact-checker.json (clean).
1. Submit the fact-checker's notes and the plan score exactly as `director_room.py status 2026-12-26` asks. round_cap is 1, so the score releases the plan. Never edit state.json by hand. If the room then wants the changed plan re-submitted, do that by its own route, and don't spend a review round without a judge's score.
2. Fix every item in the judge's list that isn't voice (H3, A7, A9, T4, T5, sound_off_ease, LED freeze, s2b tag, s4c obstacle, hook_answered_at_s, carry fields). Note:
   - H3 opening text must be true with the sound off AND name the audit: "27%" over "OF ACTIVE OFFSHORE RIGS HAD A SEMS AUDIT IN THREE YEARS" (claims.json C-ids for the 27%), 48 px or more, inside x 120 to 900, y 240 or lower. No year on it. This replaces the "OFFSHORE DRILLING RIGS" header.
   - ILLUSTRATION tag: the kit default is too small and too high (y 108). Use your own tag, 48 px or more, below y 240, clear of other text.
   - Small panel lettering that can't be 48 px: drop it rather than keep it tiny, unless dropping it makes a picture untrue, then enlarge it.
   - Locks still hold: PROPOSED, not AI, 64 operators never with a dollar figure, docket number not on screen, no Beaufort/Chukchi label, no year on 27% or 50%.
3. `approved` must exit 0, then render the final Reel with the logged music track comfortable_mystery (check the printed track_id; the animatic wrongly had "Unreal"), its real ending on the last frame. Make reel.mp4, the square cut and the voice-only Pinterest cut. Sound check, motion check, transcript.
4. Do NOT run `cut` without a score. Extract full-size frames of the final cut (every shot, 0, 0.5, 1, 1.5, 2, 3 s, the date plate, the true last frame, the square's frame 0) into film/cutframes/ and make index.json list every one (count above zero).
5. Append to room/handoff.md with the exact `cut` command for the next runner. Hand back at most ten lines: file, sha, length, checks, each judge item fixed or not, track.
