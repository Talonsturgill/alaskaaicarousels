# brief: video-judge, plan score for the deck Reel (round 2, after the fact-checker's second look)
round_cap is 1: this score is the last plan review, and it releases the plan to render.
Edition 2026-12-31, deck Reel No.149, lane deck. Room /home/user/alaskaaicarousels/out/2026-12-31/room/ is at round `room`. The debate is accepted, and the changed plan and its animatic are measured. Score after the fact-checker's second look (briefs/7-4-fact-checker.md) is submitted.

- Animatic: /home/user/alaskaaicarousels/out/2026-12-31/film/animatic_a3.mp4, sha256 d64a1fc33635cf20dfaf74876d71d343c40f7c2f7a613f676cbd0b467f3728ca. 36.3 s, music Autumn Day (Kevin MacLeod, real ending). Sound check passes at -16.0 LUFS with the voice 22.4 dB over the music. Motion check passes: 12 compositions, largest 16.4 percent, opening motion 4.05 percent. Contact sheet: /home/user/alaskaaicarousels/out/2026-12-31/film/animatic_a3.mp4.sheet.jpg. Rendered with 1 worker.
- Stills index: /home/user/alaskaaicarousels/out/2026-12-31/film/stills_r3/index.json. 34 full-size frames covering every shot, with f0816, f0820 (27.35 s) and f0822 on the s11 bar before its cut at 27.43 s. Judge type size and edges from the full-size files, not the overview /home/user/alaskaaicarousels/out/2026-12-31/film/stills_r3_sheet.png.
- Plan: /home/user/alaskaaicarousels/out/2026-12-31/film/scene_plan.json (plan_sha 5d0325060bd2a71e8c2b264ac04602c3a78d65d42ded9b4dfb2cf14ed47b7d00). validate passes with 0 notes. film_preflight scores 98 with the animatic; its only miss is length_l3.
- Voice timing (locked): /home/user/alaskaaicarousels/out/2026-12-31/room/voice_timing.json. Narration: /home/user/alaskaaicarousels/out/2026-12-31/narration.json.
- Claims: /home/user/alaskaaicarousels/out/2026-12-31/room/brief.json and /home/user/alaskaaicarousels/out/2026-12-31/claims.json.
- First-look list: /home/user/alaskaaicarousels/out/2026-12-31/room/notes_in/merged.md. Director's answers: /home/user/alaskaaicarousels/out/2026-12-31/room/debate.json.
- Second-look notes: /home/user/alaskaaicarousels/out/2026-12-31/room/notes_in/fact-checker.json (f6, f7, f8).
- Previous animatics, for comparison: /home/user/alaskaaicarousels/out/2026-12-31/film/animatic_a2.mp4 and animatic_a1.mp4.

What changed after the second look (animatic_a3):
- f6: the s11 dashed bar reaches tick 12 at about 27.1 s and holds there to the cut. All 13 ticks are one color on every frame.
- f7: the plan no longer says the pause starts at the January 14th hearing or runs eighteen months. IF ADOPTED stays on screen with no date.
- f8: the plan, the beats and debate.json no longer say Fairbanks has not voted or rank how far each town has gone. The INTRODUCED and FIRST READING DEC 29TH stamps stay.
- s12's January strip is bigger (14 tiles, 48 px wide with 40 px depth, hearing tile rising to 330 px) and centred in the frame.
- s10 is lit: a lighter sea, lighter land and a snow white coastline from the shot's first frame, with the credit on a dark chip.

What changed in round 2 (animatic_a2):
- 23 OF 24 is at 180 px from frame 0 to 7.27 s. The header reads PROPOSED.
- Every word is 48 px or more.
- s3 is overhead: the block unpacks, and on "opposed" the 23 tiles close ranks into one block while the birch tile stays outside it.
- s7 and s7b are one ruler: close on the 2005 end, then a pull back along its full length.
- s9 is a high, wide solid running from IF ADOPTED to JUNE 30TH, 2028.
- s10 is a close tilt down the Southeast coast under RAVEN RADIO (KCAW).
- s11 is split into a dashed bar and s11b, an overhead contrast of two stamped pages.
- JAN 7TH is gone.
- The payoff object is the ordinance page landing on JAN 14TH. It holds 1.8 s with no camera move, in the frame-0 framing, so the film loops on the block of 24.

Known and answered:
- length_l3 is lost. The locked last take plus the voice tool's 1.3 s tail sets 36.3 s as the minimum, and the brief says no new takes.
- b5 to b6 is labelled THEREFORE because the locked word "Then" requires it. The summary calls it a step in sequence, not a cause.
- Notes asking for new spoken words were answered in the picture.

Weak spots to look at honestly:
- The two round 2 weak spots (s12's small, low strip and s10's dark map) are reworked. Judge them from f0945, f0975, f0740 and f0770.

Score with `director_room.py submit 2026-12-31 score <file>`, following knowledge/PRODUCER_KIT.md section 2 (submit score, rubric, hard ids; RENDER_ONLY ids may be n/a at the plan stage). You are not the director or the moderator. End with at most ten lines.
