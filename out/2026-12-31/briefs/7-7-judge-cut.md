# brief: video-judge, CUT score for the deck Reel 2026-12-31 (No.149, lane deck). THIS IS THE LAST ROUND.
Work in /home/user/alaskaaicarousels. Score the finished cut against the room rubric (knowledge/PRODUCER_KIT.md section 2, Rubric and HARD ids, including the render-only ids T1, T4, T5, A1, A3, M1 and D4) and review THE AI TELLS (prompts/velocity_routine.md) in the same look. Write the score to /home/user/alaskaaicarousels/out/2026-12-31/room/cut_score.json with `video_sha256` set to the film's sha256 below, and the film review to /home/user/alaskaaicarousels/out/2026-12-31/film_review.json. This is the last review round: the room releases the best cut after it, so score what is on screen.

## The cut (rendered with 1 worker from the approved plan, plan_sha 5d0325060bd2a71e8c2b264ac04602c3a78d65d42ded9b4dfb2cf14ed47b7d00, unchanged)
- Film: /home/user/alaskaaicarousels/out/2026-12-31/film/reel_final.mp4, sha256 0d90785d5f75c8e7bf112355ece65262e4c1ec1a6b2ffa58fc67d03767ecf260. 36.3 s, 1080x1920. Music Autumn Day (Kevin MacLeod, CC BY 4.0, real ending, credit drawn from 34.83 s). Voice Sulafat, the locked takes (no new take; spend still 11 on this post). Sound -16.0 LUFS, true peak -2.9 dBTP, voice 22.4 dB over the music. Motion passes: 12 compositions, largest 16.4 percent, live median 4.75 percent, opening 4.08 percent. Contact sheet /home/user/alaskaaicarousels/out/2026-12-31/film/reel_final.mp4.sheet.jpg.
- Square: /home/user/alaskaaicarousels/out/2026-12-31/film/reel_final_square.mp4, sha256 0a37b7b0d4dda05e6b75425ad384e7f98d94b9c139dc317db1b748d74d092177 (1080x1080, 36.3 s). Sound and motion pass.
- Voice-only (Pinterest, no music): /home/user/alaskaaicarousels/out/2026-12-31/film/reel_final_voiceonly.mp4, sha256 9a7287b7150f5a66ef5ea79de0fb46ec6763be7ebad4ad3d2b75fa0e65c3d95a. Voice-only sound and motion pass.
- Voice stem: /home/user/alaskaaicarousels/out/2026-12-31/film/reel_final.mp4.voice.flac.
- Silent render: /home/user/alaskaaicarousels/out/2026-12-31/film/silent_final3.mp4, sha256 b641c60c504e5325a0ed94cf1444cb5a65b36afaec6ee53a936844e17adb9735. flicker.py: 1 hit, frame 108, the s3 tile unpack at the s2 to s3 cut (present in every render since a2, not a caption frame).
- Pin: /home/user/alaskaaicarousels/out/2026-12-31/film/pin/pin-01.jpg (wordless hero /home/user/alaskaaicarousels/out/2026-12-31/film/pin/pin_art.png, from the last frame). Title "Alaska's Fairbanks data center pause heads to a January 14th hearing", number 23 of 24, label "written comments for the pause or against data centers".
- Cut stills: /home/user/alaskaaicarousels/out/2026-12-31/film/stills_cut/index.json. 59 full-size frames pulled from reel_final.mp4: every shot's first frame, peak and last frame, the first second (f0000, f0010, f0020, f0029), the last second (f1059, f1069, f1079, f1088), and the frames of each fix. Overview only: /home/user/alaskaaicarousels/out/2026-12-31/film/stills_cut_sheet.png. Judge type and edges from the full-size files.
- Plan /home/user/alaskaaicarousels/out/2026-12-31/room/scene_plan.json, voice timing /home/user/alaskaaicarousels/out/2026-12-31/room/voice_timing.json, narration /home/user/alaskaaicarousels/out/2026-12-31/narration.json, claims /home/user/alaskaaicarousels/out/2026-12-31/claims.json. The plan score you gave (74): /home/user/alaskaaicarousels/out/2026-12-31/room/plan_score.json.

## What changed in the picture since your plan score (component only, plan untouched)
- T4: the 2005 and NOW labels on the s7b ruler are drawn at their own size outside the pull back and held inside x 124 to 896. Measured left text edge x 128 to 136 on f0513, f0515, f0520, f0530, f0537.
- T5: both INTRODUCED stamps (s4 and s11b) are dark red #8A1A12 on a clean paper label inside the stamp frame. Measured on the cut frames: s4 6.1 to 1 (ink median against paper median), s11b 8.1 to 1.
- s2 and s10: each pin is on screen from the shot's first frame and falls until it lands on its word (Fairbanks 2.01 s, Sitka 25.49 s). s2's fall is short so it never crosses the header.
- s11: the push is now 1.0 to 1.15 (decelerating), visible across f0780 to f0822.
- s6: COMPREHENSIVE PLAN is set in two columns on the binder spine (f0420, f0439, f0476), clear of the shelf and the caption box.
- s13: the hearing tile stands 330 px tall, as it rose in s12, and the page lands on its top (f1036, f1045, f1088).
- The caption band is repainted every frame (an invisible per-frame layer): the first final render showed a stale caption border flickering at f0404 to f0407, which the still renderer did not show.

## Known
- length_l3 is lost (36.3 s; the locked last take plus the voice tool's 1.3 s tail).
- Plan text that is wrong and must never reach a caption: b2 summary "no vote has happened", s9 action.verb "extrudes from the hearing". The screen never shows the pause starting at the hearing or any vote; it shows IF ADOPTED with no start date.

## The cut command (the orchestrator runs it once, with your score)
```
python3 scripts/director_room.py cut 2026-12-31 /home/user/alaskaaicarousels/out/2026-12-31/film/reel_final.mp4 --score /home/user/alaskaaicarousels/out/2026-12-31/room/cut_score.json --square /home/user/alaskaaicarousels/out/2026-12-31/film/reel_final_square.mp4 --voice-only /home/user/alaskaaicarousels/out/2026-12-31/film/reel_final_voiceonly.mp4 --stem /home/user/alaskaaicarousels/out/2026-12-31/film/reel_final.mp4.voice.flac
```
You are not the director. End with at most ten lines.
