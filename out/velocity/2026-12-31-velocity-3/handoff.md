# handoff: 2026-12-31-velocity-3, BUILD stage done (brief 4.6-9, new story), STOPPED for the judge

Room: out/2026-12-31-velocity-3/room/. Round `render` (review_round 1, round_cap 2, revoices 1 used). `approved` exits 0.
This is the LAST cut (cap 2). The round 1 files are kept: build/final_r1.mp4, final_square_r1.mp4, final_pinterest_r1.mp4
(+ sidecars), pin_r1.jpg, pin_art_r1.png, cut_stills_r1/, beats_r1b_old.json, takes_result_old.json, build/scene_plan_old.json,
prev_r1/ (round 1 narration, beats, handoff; the rebreak script handoff is prev_r1/handoff_rebreak_script.md).

## Story (only this)
AI finds repeat aircraft issues for Alaska Airlines maintenance crews, and people review the results and make the final
decisions. The cargo line is the hook. No chat, no pilots, no route tool, no map.

## Done and locked
- beats.json: the five signed lines word for word, links BUT, BUT, BUT, BUT (said as Now, But, Instead, still), hook_question
  "Who gets the final say on the aircraft that carry this cargo?", key idea with three candidate pictures (A object chain, B
  two-key console, C workbench clock), pick A with the reason. Submitted (beats broken, 5).
- Voice: signed lines (sha 9c1685aa... = fact_check.lines_sha256), pause_before_s 0.7 on line 5. Measured once: 5 paid takes.
  `submit voice` locked 26.03 s, voice sha 32774e92.... The room locked it over budget with this note:
  "locked over budget: A11: the takes read at 151 words a minute; the voice locks only at 160 to 185. Voice the lines again
  (reel_voice asks for about 170), never time-stretch". The brief asked for 160 to 185. It could not be met: line 1 alone
  reads 7.52 s for 16 words, and the 3 takes left can't pay for five lines. So pace_pause (3 points) is lost. It is the only
  preflight fix.
- Plan: scene_plan.json (11 shots, built by build2/make_plan.py, snapped starts in build2/starts.json). The kit is
  build2/kit.json. The component is custom/V3Crew.tsx, installed in out/velocity/engine/video-engine. validate PASS with 0 notes.
  Preflight 97, pass (animatic included).
- Music: rexlambo_stay_with_me (the play already logged for this post, log "kept", no new play). The real ending is
  placed by hand: skip_s 201.4 of a 231.2 s track, so the track's own last bar stops at about 26.2 s, just after the last
  word (25.98 s voiced), and rings out to 27.6 s. fade_s 0.12 is a declick, with no mid-track fade. real_ending true,
  beats and downbeats come from the track's own grid, 9 of 10 cuts are on the beat, and edits_on_downbeats is true.
- Animatic build2/animatic_a1.mp4: sound and motion pass. `submit plan` and `submit animatic` done. It moved to render with no
  room look (velocity).
- Final, rendered with 1 worker: build2/silent_f2.mp4 (flicker.py 0 hits) -> build/final.mp4 (27.6 s).
  sha 1772bbc803e21829e6cd8ba82cdfcefd72cc0fb6abd7c3ef37ff13345be94822. Sound and motion pass. Voice over music 23.0 dB,
  -15.9 LUFS, 4 sfx.
  - Square build/final_square.mp4 (window 168:1080) sha 0c10ba4807f6ec902cb3384103f33af3e496c38a91c917e428389b885f78ccaf.
    Sound and motion pass. flicker.py flags 717 to 718. I checked those frames: the stamp is lifting away fast. They are not
    stale frames, and the tall cut shows 0 hits there.
  - Voice-only build/final_pinterest.mp4 sha ab5bbd573359b133da6c51c45fe73fefd75585adf3d9bb1e233cdf1c8125231f. Sound and
    motion pass.
  - Voice stem build/final.mp4.voice.flac.
  - Pin build/pin.jpg sha e2d3c3e051d279429152189287edf8162a2d2274dd75ddc9084e2cd70bcc95e6, from a new wordless
    build/pin_art.png (the mechanic's flashlight on the flagged brake, build2/film_pin.json frame 572, crop 0,0.19,1,0.62).
    Title "Alaska Airlines maintenance AI finds repeat issues, people decide". Number "69.7 million", label "pounds of
    cargo, Alaska and Hawaiian". Kicker "Alaska Airlines year in review".
  - Stills: build/cut_stills/index.json has 49 full-size frames of final.mp4, moves included, and the last frame.
- Judge brief: /home/user/alaskaaicarousels/out/2026-12-31/briefs/4.6-10-judge-velocity-3.md

## The picture (one chain, each cut carries an object)
s1 cargo boxes ride a belt loader into a plain jet, with an empty FINAL SAY sign-off in front and "WHO HAS THE FINAL SAY?"
at 1.0 s. s2 close on the door, 69.7 MILLION POUNDS / BOTH AIRLINES, TOGETHER stamps on "million". s3 a box tips in on
"from". s4 low wide on the wing and gear, snow mountains, the beacon flashes on "Alaska". s5 match cut on the wheel into the
hangar, lights on "teams", IN THE HANGAR. s6 the AI scan sweeps the brake, three old write-up tags light, and the REPEAT flag
pins on "repeat", with SAME SPOT, THIRD TIME. s7 the flag rides onto the sign-off and docks in FOUND BY AI on "final", while
FINAL SAY stays empty (FLAGGED, NOT DECIDED). s8 the mechanic, both arms attached, one holding the clipboard, raises her
flashlight onto the flagged brake on "review". s9 over her shoulder, her pen ticks REVIEWED (THE AIRLINE'S REVIEW /
DECEMBER 29TH). s10 her arm brings the stamp down and an opaque DECIDED BY CREW lands on "final". s11 back to the opening
wide, the sheet now stamped, a 2.6 s payoff hold, and it loops to frame 0.

## Next (status prints render; `cut` follows)
The orchestrator runs the video-judge on the brief, then:
python3 scripts/director_room.py cut 2026-12-31-velocity-3 out/velocity/2026-12-31-velocity-3/build/final.mp4 --score <judge cut_score.json> --stem out/velocity/2026-12-31-velocity-3/build/final.mp4.voice.flac --square out/velocity/2026-12-31-velocity-3/build/final_square.mp4 --voice-only out/velocity/2026-12-31-velocity-3/build/final_pinterest.mp4

## Open notes
- No map in this film, so there is no map declaration.
- copy.json is still the round 1 chat story ("Nearly half of guest chats resolved..."). It was left alone so the sealed
  sidecars stay valid. The caption writer must not use it. Write the caption from this story.
- Caption writers must not claim any of these. That the AI checks cargo flights in particular. Any airfield or hub. A
  percent, or any savings figure. The chat, the pilots or the route tool. That AI makes decisions. That the cargo is Alaska
  Airlines' alone (it is Alaska and Hawaiian together). Give the facts as "the airline says".
- The people are stylized flat figures. The mechanic's arms run from her shoulders by two-bone IK in every frame, and her
  gloves are drawn with fingers and a thumb.
- Gemini takes: 15 spent for this post (3 left), 31 in the run (29 left). This stage paid 5.
