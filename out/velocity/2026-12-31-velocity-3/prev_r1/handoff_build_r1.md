# handoff: 2026-12-31-velocity-3 (Alaska Airlines 2026 review), BUILD stage done, PRE-JUDGE fix done (brief 4.6-4-fix), STOPPED for the judge

Room: out/2026-12-31-velocity-3/room/. Round `cut`, review_round 0, round_cap 3, revoices 0 used.

## Done and locked
- Voice: signed narration.json (sha_of(lines) 1d65e416...1f2f = fact_check.lines_sha256, checked before voicing). Lint --film clean, 82 words. Measured once: lines 1 and 5 cached, lines 2 to 4 paid (3 takes). takes_result.json rebuilt from cache digests (10e62158.., 98090397.., cfac1401.., 8bf30aca.., 26473a50..). Scratch lock gave 29.97 s, 164 wpm, then `submit voice` locked (voice sha e425bcf3...).
- beats.json summaries now equal the signed lines word for word (the links in the room are unchanged).
- Plan: scene_plan.json (14 shots, built by build/make_plan.py, starts in build/starts.json), kit build/kit.json, custom component custom/V3Air.tsx (installed in out/velocity/engine/video-engine). validate PASS with 0 notes. Music `rexlambo_stay_with_me` ("Stay With Me", Rexlambo, CC BY 4.0), logged once, snapped (10 of 13 cuts on the beat). Preflight 92 (pass).
- Animatic build/animatic_a1.mp4: sound and motion pass. Submitted plan and animatic; `approved` exits 0.
- Final (pre-judge fix, rendered on the reinstalled kit with the 48 px ILLUSTRATION tag): build/silent_f2.mp4 -> build/final.mp4 (sha 4c60905f...f4cc), square build/final_square.mp4 (window 168:1080, sha 0626cf23...05f7), Pinterest cut build/final_pinterest.mp4 (sha 86a39b15...959a), all three sound+motion pass. Music log "kept" (no new play). Pin build/pin.jpg (sha b4a471e3...bf07) recomposed from a fresh wordless build/pin_art.png (film_pin.json frame 500, crop 40,300,1040,1150); title "Alaska Airlines says employees still make the final call on AI", number "Nearly half", label "of guest chat questions resolved, the airline says", kicker "Alaska Airlines year in review".
- `director_room.py cut` re-run without --score on the fixed cut: no hard fails, transcript match 0.963, only fix is JUDGE.
- Stills of the final cut: build/cut_stills/index.json (30 frames resampled from the new final.mp4, index rebuilt).

## Pre-judge fix (brief 4.6-4-fix-velocity-3), all in custom/V3Air.tsx; plan, words, voice, track unchanged
- Tag box (y 252 to 318, x 500 to 900) cleared: chat window (s2) now y 362 to 1060, document page (s3) y 360 to 1105 with a sideways track instead of a tilt, tablet (s1, s13) y 390 to 1030, cockpit window (s8) and route iPad (s9) lowered, log box (s11) 352 to 1108, s1 label moved under the tablet (y 1100), s5 label to y 432.
- Every component word is now 48 px or more: RESOLVED, CHAT ASSISTANT, Pick a new time, Guest chat, WEB CHAT, HALF, bubbles (48, three visible instead of five), ALASKA AIRLINES NEWSROOM, DECEMBER 29TH (48), the quote (56, verbatim, reflowed to four lines), month tiles (52), PART rows in s11, s12, s13 (48, seven rows on the tablets). The music credit is deck_reel's own, Archivo condensed 50 px (about 38 px cap height); producers can't change it.
- s12: the crude black glove blob is replaced by a drawn gloved hand (index finger, three curled fingers, thumb, cuff, sleeve) that presses each row on review, results, and; the blob 'hand' holding the part is gone, the part now rests on the bench. s13's stamp fist is redrawn the same way. s10 and s12 floors now run to the frame foot (no hard edge at y 1300).
- Known leftovers: s8 pilot's hand is still a simple round fist on the throttle; the stamp in s13 covers two PART rows by design.

## Points given up (accepted)
- links_but_therefore (5): three fact-checkers refused the joins "But", "So", "Yet", "Now" on lines 2 to 4 because the source lists these as separate items. We accept the loss and put no false join back.
- one_fact_per_sentence (3): the signed line 3 is 19 words (the preflight caps a line at 18). Lint --film passed it. Changing it would need a new signature and a paid take, so it stays.
- So the preflight's ceiling is 92, and the plan hits 92.

## Next (status prints "cut")
The orchestrator briefs the video-judge (brief at /home/user/alaskaaicarousels/out/2026-12-31/briefs/4.6-4-judge-velocity-3.md), then runs:
python3 scripts/director_room.py cut 2026-12-31-velocity-3 out/velocity/2026-12-31-velocity-3/build/final.mp4 --score <judge cut_score.json> --stem out/velocity/2026-12-31-velocity-3/build/final.mp4.voice.flac --square out/velocity/2026-12-31-velocity-3/build/final_square.mp4 --voice-only out/velocity/2026-12-31-velocity-3/build/final_pinterest.mp4

## Open notes
- Map (s6) has no labels. It shows unlabeled dots at Juneau, Fairbanks, Bethel, Nome, Kotzebue and Dillingham, plotted with akProject from the gazetteer. Map declaration (w 780 at local origin, K = 1362.6470143):
  {"projection": {"type": "conicEqualArea", "parallels": [55, 65], "rotate": [154, 0], "center": [0, 50], "scale": 1362.6470143, "translate": [461.9363057, 508.1898479]}, "labels": []}
- Screen rules followed: "nearly half" is a meter stopped short of a HALF tick, with no percent. The chat is labelled CHAT ASSISTANT and never AI. The header reads ALASKA AND HAWAIIAN. Cargo is labelled BOTH AIRLINES, TOGETHER. The payoff is attributed with THE AIRLINE'S REVIEW, DECEMBER 29TH. There is no logo, livery or tail, no savings number and no airfield named.
- The people are stylized flat figures (pilot, mechanic). The gloved hand in s12 is crude, so watch no_generic_people and polish.
- Caption writers must not claim: a percent, that the chat is AI, Alaska-only chat or AI, Alaska Airlines alone moving the cargo, any fuel savings, any hub or airfield, or that "its planes" means planes in Alaska.
- Gemini takes: 10 spent for this post (8 left), 26 in the run (34 left). The fix paid no takes.
